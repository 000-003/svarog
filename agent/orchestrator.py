"""Orchestrateur central : coordonne Router, Model Manager, Toolkit et Memory."""
import time
import logging
import re
from typing import Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
from router import Router
from models.manager import ModelManager
from memory import Memory
from toolkit.filesystem import FileSystemToolkit
from toolkit.executor import ExecutorToolkit
from toolkit.validator import ValidatorToolkit
from toolkit.terminal import Terminal
from darwin.store import DarwinStore

logger = logging.getLogger("svarog.orchestrator")

RATE_LIMIT_REQUETES: int = 10
RATE_LIMIT_FENETRE: float = 60.0
MAX_ITERATIONS_OUTILS: int = 5


class Orchestrator:
    def __init__(self, model_manager: ModelManager, memory: Memory, config: dict):
        self.models: ModelManager = model_manager
        self.memory: Memory = memory
        self.router: Router = Router()
        self.fs: FileSystemToolkit = FileSystemToolkit(config)
        self.executor: ExecutorToolkit = ExecutorToolkit(config.get("max_exec_timeout_ms", 30000))
        self.terminal: Terminal = Terminal(config.get("max_exec_timeout_ms", 30000) / 1000)
        self.validator: ValidatorToolkit = ValidatorToolkit(config)
        self.darwin_store: DarwinStore = DarwinStore()
        self.max_workers: int = config.get("max_parallel_models", 3)
        self._requetes_minute: list[float] = []

    def _verifier_rate_limit(self) -> None:
        maintenant = time.time()
        self._requetes_minute = [t for t in self._requetes_minute if t > maintenant - RATE_LIMIT_FENETRE]
        if len(self._requetes_minute) >= RATE_LIMIT_REQUETES:
            raise RuntimeError(f"Rate limit dépassé ({RATE_LIMIT_REQUETES} req/{RATE_LIMIT_FENETRE}s)")
        self._requetes_minute.append(maintenant)

    def traiter(self, requete: str) -> str:
        self._verifier_rate_limit()

        type_tache = self.router.router(requete)
        modeles = self.router.selectionner_modeles(type_tache)
        id_tache = self.memory.creer_tache(type_tache, requete)

        logger.info(f"Tâche #{id_tache} [{type_tache}] → {modeles}")
        self.memory.logger("info", "orchestrator", f"Traitement: {requete[:100]}", {"id_tache": id_tache})

        contexte = self.memory.rechercher(requete, limit=3)
        contexte_texte = "\n".join([c["donnees"] for c in contexte]) if contexte else ""
        reponses = self._inferer_parallele(modeles, requete, contexte_texte)
        reponse_finale = self._fusionner(reponses, type_tache)

        modele_nom = modeles[0] if modeles else "gemma"

        for iteration in range(MAX_ITERATIONS_OUTILS):
            resultat_exec = self._executer_si_besoin(reponse_finale, id_tache)
            if not resultat_exec:
                break

            reponse_finale += f"\n\n[Résultat #{iteration + 1}]\n{resultat_exec}"

            # Vérifier si le résultat contient une erreur bloquante (permission, not found)
            if iteration > 0 and any(e in resultat_exec.lower() for e in ["n'est pas installé", "command not found", "permission denied", "operation not permitted"]):
                break

            suite = self._inferer_simple(modele_nom, reponse_finale)
            if not suite:
                break

            if "```" not in suite:
                reponse_finale += f"\n\n{suite}"
                break

            reponse_finale += f"\n\n{suite}"

        self.memory.completer_tache(id_tache, reponse_finale)
        self.memory.sauvegarder_contexte("conversation", f"tache_{id_tache}", f"Q: {requete}\nR: {reponse_finale}")
        self.memory.logger("info", "orchestrator", "Tâche terminée", {"id_tache": id_tache})

        return reponse_finale

    def _inferer_simple(self, nom_modele: str, prompt: str) -> Optional[str]:
        try:
            modele = self.models.obtenir_ou_fallback(nom_modele)
            if modele is None:
                return None
            resultat = modele.inferer(prompt)
            if resultat["succes"] and resultat["reponse"]:
                return resultat["reponse"]
        except Exception as e:
            logger.warning(f"Erreur réinférence {nom_modele}: {e}")
        return None

    def _inferer_parallele(self, modeles: list[str], requete: str, contexte: str) -> dict:
        prompt = f"Contexte pertinent:\n{contexte}\n\n---\n\n{requete}" if contexte else requete
        resultats = {}

        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            futurs = {}
            for nom in modeles:
                try:
                    modele = self.models.obtenir_ou_fallback(nom)
                    if modele is None:
                        continue
                    genome = self.darwin_store.genome_actif(0)
                    if genome:
                        modele.charger_system_prompt(genome)
                    futurs[pool.submit(modele.inferer, prompt)] = nom
                except Exception as e:
                    logger.warning(f"Impossible d'utiliser {nom}: {e}")

            for futur in as_completed(futurs):
                nom = futurs[futur]
                try:
                    resultats[nom] = futur.result()
                except Exception as e:
                    resultats[nom] = {"reponse": None, "succes": False, "erreur": str(e)}

        return resultats

    def _fusionner(self, reponses: dict, type_tache: str) -> str:
        if not reponses:
            return "Aucun modèle disponible pour répondre."
        valides = {n: r for n, r in reponses.items() if r["succes"] and r["reponse"]}
        if not valides:
            erreurs = {n: r.get("erreur", "inconnue") for n, r in reponses.items()}
            return f"Erreur: {erreurs}"
        if len(valides) == 1:
            nom, r = next(iter(valides.items()))
            return f"[Svarog/{nom}]\n{r['reponse']}"
        return "\n\n".join(
            f"[Svarog/{nom}]\n{r['reponse']}" for nom, r in valides.items()
        )

    def _executer_si_besoin(self, reponse: str, id_tache: int) -> str:
        if "```" not in reponse:
            return ""
        blocs = re.findall(r"```(?:bash|sh)?\n(.*?)```", reponse, re.DOTALL)
        if not blocs:
            return ""

        resultats = []
        for cmd in blocs[:3]:
            cmd = cmd.strip()
            if not cmd:
                continue
            self.memory.logger("info", "toolkit", f"Exécution: {cmd[:100]}", {"id_tache": id_tache})
            resultat = self.terminal.executer(cmd)
            sortie = resultat["sortie"] or ""
            erreur = resultat["erreur"] or ""
            bloc = f"$ {cmd}"
            if sortie:
                bloc += f"\n{sortie[:2000]}"
            if erreur and not sortie:
                bloc += f"\n[Erreur] {erreur}"
            resultats.append(bloc)

        return "\n".join(resultats) if resultats else ""
