"""Orchestrateur central : coordonne Router, Model Manager, Toolkit, Memory et Knowledge Base."""
import time
import logging
import re
import sys
import io
import traceback
import builtins
from typing import Optional, Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from router import Router
from models.manager import ModelManager
from knowledge import KnowledgeBase
from memory import Memory
from toolkit.filesystem import FileSystemToolkit
from toolkit.validator import ValidatorToolkit
from toolkit.terminal import Terminal
from toolkit.web import WebToolkit
from toolkit.kali import KaliToolkit, get_kali, CATEGORY_DESC
from toolkit.hooks import hooks as hook_sys
from darwin.store import DarwinStore

logger = logging.getLogger("svarog.orchestrator")

RATE_LIMIT_REQUETES: int = 10
RATE_LIMIT_FENETRE: float = 60.0
MAX_ITERATIONS_OUTILS: int = 5
TOOL_ACTION_VERBS = re.compile(
    r"(je vais|je peux|voici (comment|les étapes|ce que)|"
    r"je suivrai|je commencerai|j'ai trouvé|j'ai effectué|"
    r"j'utiliserai|je propose|je recommande|n'hésitez pas)",
    re.IGNORECASE,
)


class Orchestrator:
    def __init__(self, model_manager: ModelManager, memory: Memory, config: dict):
        self.models: ModelManager = model_manager
        self.memory: Memory = memory
        self.router: Router = Router()
        self.fs: FileSystemToolkit = FileSystemToolkit(config)
        self.terminal: Terminal = Terminal(config.get("max_exec_timeout_ms", 30000) / 1000)
        self.validator: ValidatorToolkit = ValidatorToolkit(config)
        self.web: WebToolkit = WebToolkit()
        self.kali: KaliToolkit = get_kali()
        self.darwin_store: DarwinStore = DarwinStore()
        self.kb: KnowledgeBase = self._initialiser_kb()
        self.max_workers: int = config.get("max_parallel_models", 3)
        self._requetes_minute: list[float] = []
        self._callbacks: list[Callable] = []
        self.tool_calls: list[dict] = []

    def on_tool_call(self, cb: Callable) -> None:
        self._callbacks.append(cb)

    def _notify(self, kind: str, data: dict) -> None:
        entry = {"kind": kind, "data": data}
        self.tool_calls.append(entry)
        for cb in self._callbacks:
            try:
                cb(entry)
            except Exception:
                pass

    def dispatcher(self, goals: list[str], parent_task_id: Optional[str] = None) -> list[dict]:
        from agent_runtime import get_runtime
        runtime = get_runtime(self.models)
        tasks = runtime.dispatch(goals, parent_task_id)
        return [t.to_dict() for t in tasks]

    def _initialiser_kb(self) -> KnowledgeBase:
        kb = KnowledgeBase()
        try:
            embedder = self.models.obtenir_embedder()
            if embedder:
                kb.embedder = embedder
            n = kb.charger()
            logger.info(f"KB prete : {n} chunks, {kb.stats()['categories']} categories")
        except Exception as e:
            logger.warning(f"KB non initialisee : {e}")
        return kb

    def _verifier_rate_limit(self) -> None:
        maintenant = time.time()
        self._requetes_minute = [t for t in self._requetes_minute if t > maintenant - RATE_LIMIT_FENETRE]
        if len(self._requetes_minute) >= RATE_LIMIT_REQUETES:
            raise RuntimeError(f"Rate limit depasse ({RATE_LIMIT_REQUETES} req/{RATE_LIMIT_FENETRE}s)")
        self._requetes_minute.append(maintenant)

    def traiter(self, requete: str) -> str:
        self._verifier_rate_limit()

        type_tache = self.router.router(requete)
        self._type_tache_courant = type_tache
        modeles = self.router.selectionner_modeles(type_tache)
        id_tache = self.memory.creer_tache(type_tache, requete)

        logger.info(f"Tache #{id_tache} [{type_tache}] -> {modeles}")
        self.memory.logger("info", "orchestrator", f"Traitement: {requete[:100]}", {"id_tache": id_tache})

        contexte_memoire = self.memory.rechercher(requete, limit=3)
        parties_contexte = []
        if contexte_memoire:
            parties_contexte.append("[Memoire]\n" + "\n".join([c["donnees"] for c in contexte_memoire]))
        if type_tache in ("code", "multi", "agent") and self.kb.chunks:
            contexte_kb = self.kb.rechercher(requete, k=3)
            if contexte_kb:
                parties_contexte.append("[Base de connaissances]\n" + self.kb.formater_contexte(contexte_kb))
        contexte_texte = "\n\n".join(parties_contexte) if parties_contexte else ""
        reponses = self._inferer_parallele(modeles, requete, contexte_texte)
        reponse_finale = self._fusionner(reponses, type_tache)

        modele_nom = modeles[0] if modeles else "qwen2.5"

        if self._detecte_description_sans_outils(reponse_finale):
            logger.info("Detection: le modele decrit sans executer - reprompt outille")
            reprompt = (
                f"{requete}\n\n"
                "[Rappel] Tu decris ce que tu ferais au lieu d'utiliser les outils. "
                "Si une recherche web est necessaire, ecris immediatement un bloc ```web avec "
                "search(\"...\") ou fetch(\"...\"). Si une commande est necessaire, ecris ```bash. "
                "Ne decris pas l'action - execute-la."
            )
            secondes = self._inferer_parallele(modeles, reprompt, contexte_texte)
            if secondes:
                reponse_finale = self._fusionner(secondes, type_tache)

        for iteration in range(MAX_ITERATIONS_OUTILS):
            resultat_exec = self._executer_si_besoin(reponse_finale, id_tache)
            if not resultat_exec:
                break

            reponse_finale += f"\n\n[Resultat #{iteration + 1}]\n{resultat_exec}"

            if iteration > 0 and any(e in resultat_exec.lower() for e in ["n'est pas installe", "command not found", "permission denied", "operation not permitted"]):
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
        self.memory.logger("info", "orchestrator", "Tache terminee", {"id_tache": id_tache})

        return reponse_finale

    def _inferer_simple(self, nom_modele: str, prompt: str) -> Optional[str]:
        try:
            modele = self.models.obtenir_ou_fallback(nom_modele)
            if modele is None:
                return None
            resultat = modele.inferer(self._injecter_identite(prompt, getattr(self, '_type_tache_courant', 'general')))
            if resultat["succes"] and resultat["reponse"]:
                return resultat["reponse"]
        except Exception as e:
            logger.warning(f"Erreur reinference {nom_modele}: {e}")
        return None

    def _detecte_description_sans_outils(self, reponse: str) -> bool:
        if any(x in reponse for x in ("```web", "```bash", "```sh", "```python", "```kali")):
            return False
        return bool(TOOL_ACTION_VERBS.search(reponse))

    def _injecter_identite(self, prompt: str, type_tache: str = "general") -> str:
        if type_tache in ("general", "reasoning"):
            consigne_outils = (
                "Tu DOIS repondre en TEXTE uniquement, sans utiliser de blocs outils (```web, ```bash, ```python, ```kali).\n"
                "C'est une question generale ou de raisonnement. Reponds avec tes connaissances, sans executer d'outil.\n"
                "Utilise les outils UNIQUEMENT si l'utilisateur demande explicitement une recherche ou une action.\n"
            )
        elif type_tache in ("file_op", "search"):
            consigne_outils = (
                "Utilise les outils fichiers et web disponibles. Execute les actions directement.\n"
                "```web pour lire/ecrire/chercher des fichiers. ```python pour traitement.\n"
                "Ne decris pas ce que tu vas faire - fais-le immediatement.\n"
            )
        elif type_tache in ("code", "multi", "agent"):
            consigne_outils = (
                "Execute les outils directement - ne decris jamais ce que tu ferais.\n"
                "```web pour outils fichiers et web. ```bash pour shell. ```python pour scripts.\n"
                "Commence par explorer, puis construis la solution.\n"
            )
        else:
            consigne_outils = (
                "Execute les outils directement si necessaire, sinon reponds en texte.\n"
            )

        outils_liste = (
            "FONCTIONS DISPONIBLES (dans ```web ET ```python) :\n"
            "  search(\"query\")    -> DuckDuckGo (OSINT, actualites)\n"
            "  fetch(\"url\")       -> contenu textuel d'une page\n"
            "  wayback(\"url\")     -> snapshots Wayback Machine\n"
            "  read(\"chemin\")     -> lire un fichier local\n"
            "  write(\"chemin\", \"contenu\") -> ecrire un fichier\n"
            "  edit(\"chemin\", \"ancien\", \"nouveau\") -> modifier un fichier\n"
            "  grep(\"pattern\", \"chemin\") -> chercher dans le code\n"
            "  glob(\"pattern\")    -> lister fichiers\n"
            "  ls(\"chemin\")       -> contenu d'un dossier\n"
            "  kali(\"outil\", \"args\") -> outil Kali (nmap, sqlmap, hydra...)\n"
            "  kali_list()         -> lister tous les outils Kali installes\n"
            "\n"
            "EXEMPLES kali() :\n"
            "  kali(\"nmap\", \"-sV scanme.nmap.org\")\n"
            "  kali(\"gobuster\", \"dir -u http://target -w /usr/share/wordlists/dirb/common.txt\")\n"
            "  kali(\"sqlmap\", \"-u http://target/page?id=1 --batch\")\n"
            "  kali(\"searchsploit\", \"apache 2.4.49\")\n"
            "  kali(\"theharvester\", \"-d example.com -b all\")\n"
        )

        return (
            "[Identite] Tu es Svarog, Architecte Systeme & Strategie Cybernetique.\n"
            f"[Consigne: {type_tache}] {consigne_outils}"
            "\n"
            f"{outils_liste}\n"
            f"{prompt}"
        )

    def _inferer_parallele(self, modeles: list[str], requete: str, contexte: str) -> dict:
        prompt = f"Contexte pertinent:\n{contexte}\n\n---\n\n{requete}" if contexte else requete
        prompt = self._injecter_identite(prompt, getattr(self, '_type_tache_courant', 'general'))
        self._notify("model_input", {"prompt": prompt[:200], "modeles": modeles})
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
                    r = resultats[nom]
                    if r["succes"] and r.get("reponse"):
                        self._notify("model_output", {"modele": nom, "reponse": r["reponse"][:200]})
                except Exception as e:
                    resultats[nom] = {"reponse": None, "succes": False, "erreur": str(e)}

        return resultats

    def _fusionner(self, reponses: dict, type_tache: str) -> str:
        if not reponses:
            return "Aucun modele disponible pour repondre."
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

    def _python_tool_env(self) -> dict:
        """Injecte les fonctions outils dans l'environnement exec() python."""
        fs, web, kali = self.fs, self.web, self.kali
        return {
            "search": lambda q: (
                lambda r: "\n".join(
                    [f"[web_search] {q} ({r['total']} resultats)"] + [
                        f"  - {res['titre']}\n    {res['url']}\n    {res.get('extrait', '')[:200]}"
                        for res in r.get("resultats", [])[:5]
                    ]
                ) if r["succes"] and r.get("resultats") else f"[web_search] Aucun resultat pour: {q}"
            )(web.search(q)),
            "fetch": lambda u: (
                lambda r: f"[web_fetch] {r['url']}\n{r['contenu'][:3000]}" if r["succes"] else f"[web_fetch] Erreur: {r.get('erreur', 'inconnue')}"
            )(web.fetch(u)),
            "wayback": lambda u: (
                lambda r: "\n".join(
                    [f"[web_wayback] {u} - {len(r['snapshots'])} snapshots"] + [
                        f"  [{s['timestamp']}] HTTP {s['status_code']} -> {s['archive_url']}"
                        for s in r["snapshots"][:10]
                    ]
                ) if r["succes"] and r.get("snapshots") else f"[web_wayback] {r.get('contenu', 'pas de resultat')}"
            )(web.wayback(u)),
            "kali": lambda t, a="": (
                lambda r: r["sortie"] if r["succes"] else f"[kali] Erreur: {r.get('erreur', '')}"
            )(kali.executer(t, a)),
            "kali_list": lambda: kali.resumer(),
            "read": lambda p: (
                lambda r: f"[read] {p}\n{r['contenu'][:3000]}" if r["succes"] else f"[read] Erreur: {r.get('erreur', 'inconnue')}"
            )(fs.lire(p)),
            "write": lambda p, c: (
                lambda r: f"[write] {p} - ecrit ({len(c)} octets)" if r["succes"] else f"[write] Erreur: {r.get('erreur', 'inconnue')}"
            )(fs.ecrire(p, c)),
            "edit": lambda p, o, n: (
                lambda r: f"[edit] {p} - remplacement effectue" if r["succes"] else f"[edit] Erreur: {r.get('erreur', 'inconnue')}"
            )(fs.editer(p, o, n)),
            "grep": lambda pat, p: (
                lambda r: "\n".join(
                    [f"[grep] '{pat}' dans {p} ({r['total']} matches)"] + [
                        f"  {res['fichier']}:{res['ligne']}  {res['contenu'][:120]}"
                        for res in r["resultats"][:15]
                    ]
                ) if r["succes"] and r.get("resultats") else f"[grep] Aucun match pour '{pat}' dans {p}"
            )(fs.grep(pat, p)),
            "glob": lambda pat: (
                lambda r: "\n".join(
                    [f"[glob] '{pat}' ({r['total']} fichiers)"] + [f"  {f}" for f in r["fichiers"][:20]]
                ) if r["succes"] and r.get("fichiers") else f"[glob] Aucun fichier pour '{pat}'"
            )(fs.glob(pat)),
            "ls": lambda p: (
                lambda r: "\n".join(
                    [f"[ls] {p}"] + [f"  {l}" for l in r["contenu"].splitlines()[:30]]
                ) if r["succes"] else f"[ls] Erreur: {r.get('erreur', 'inconnue')}"
            )(fs.lire(p)),
        }

    def _executer_si_besoin(self, reponse: str, id_tache: int) -> str:
        if "```" not in reponse:
            return ""

        blocs_bash = re.findall(r"```(?:bash|sh)\n(.*?)```", reponse, re.DOTALL)
        blocs_web = re.findall(r"```web\n(.*?)```", reponse, re.DOTALL)
        blocs_py = re.findall(r"```python\n(.*?)```", reponse, re.DOTALL)

        if not blocs_bash and not blocs_web and not blocs_py:
            return ""

        resultats = []

        for cmd in blocs_bash[:3]:
            cmd = cmd.strip()
            if not cmd:
                continue

            hook_r = hook_sys.trigger("pre_bash", {"cmd": cmd, "id_tache": id_tache})
            if not hook_r.get("continue", True):
                resultats.append(f"$ {cmd}\n[Bloque par hook]")
                self._notify("bash", {"cmd": cmd, "statut": "bloque", "id_tache": id_tache})
                continue

            self.memory.logger("info", "toolkit", f"Bash: {cmd[:80]}", {"id_tache": id_tache})
            r = self.terminal.executer(cmd)
            bloc = f"$ {cmd}"
            sortie = r.get("sortie", "")[:2000]
            erreur = r.get("erreur", "")
            if sortie:
                bloc += f"\n{sortie}"
            if erreur and not sortie:
                bloc += f"\n[Erreur] {erreur}"
            resultats.append(bloc)
            self._notify("bash", {"cmd": cmd, "sortie": sortie, "erreur": erreur, "id_tache": id_tache})
            hook_sys.trigger("post_bash", {"cmd": cmd, "sortie": sortie, "erreur": erreur, "id_tache": id_tache})

        for bloc in blocs_py[:2]:
            bloc = bloc.strip()
            if not bloc:
                continue
            self.memory.logger("info", "toolkit", f"Python: {bloc[:80]}", {"id_tache": id_tache})
            _stdout, sys.stdout = sys.stdout, io.StringIO()
            try:
                import requests as _req_mod
                env = dict(builtins.__dict__)
                env["requests"] = _req_mod
                env.update(self._python_tool_env())
                exec(bloc, env)
                sortie = sys.stdout.getvalue()
                resultats.append(f"[python]\n{sortie[:2000]}" if sortie else "[python] OK")
            except Exception:
                tb = traceback.format_exc()
                resultats.append(f"[python error]\n{tb[:1500]}")
            finally:
                sys.stdout = _stdout
            self._notify("python", {"code": bloc[:80], "id_tache": id_tache})

        for bloc_web in blocs_web[:3]:
            bloc_web = bloc_web.strip()
            if not bloc_web:
                continue
            hook_r = hook_sys.trigger("pre_web", {"instruction": bloc_web, "id_tache": id_tache})
            if not hook_r.get("continue", True):
                resultats.append(f"[web] {bloc_web}\n[Bloque par hook]")
                continue
            self.memory.logger("info", "toolkit", f"Web: {bloc_web[:80]}", {"id_tache": id_tache})
            resultat = self._executer_web(bloc_web)
            if resultat:
                resultats.append(resultat)
                self._notify("web", {"instruction": bloc_web, "resultat": resultat, "id_tache": id_tache})
                hook_sys.trigger("post_web", {"instruction": bloc_web, "resultat": resultat, "id_tache": id_tache})

        return "\n".join(resultats) if resultats else ""

    def _executer_web(self, instruction: str) -> Optional[str]:
        instruction = instruction.strip()

        m = re.match(r'fetch\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            url = m.group(1)
            r = self.web.fetch(url)
            if r["succes"]:
                titre = f" ({r['titre']})" if r.get("titre") else ""
                contenu = r["contenu"][:3000]
                return f"[web_fetch] {r['url']}{titre}\n{contenu}"
            return f"[web_fetch] Erreur: {r.get('erreur', 'inconnue')}"

        m = re.match(r'search\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            query = m.group(1)
            r = self.web.search(query)
            if r["succes"] and r.get("resultats"):
                lignes = [f"[web_search] {query} ({r['total']} resultats)"]
                for res in r["resultats"][:5]:
                    lignes.append(f"  - {res['titre']}")
                    lignes.append(f"    {res['url']}")
                    if res.get("extrait"):
                        lignes.append(f"    {res['extrait'][:200]}")
                return "\n".join(lignes)
            return f"[web_search] Aucun resultat pour: {query}"

        m = re.match(r'wayback\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            target_url = m.group(1)
            r = self.web.wayback(target_url)
            if r["succes"] and r.get("snapshots"):
                lignes = [f"[web_wayback] {target_url} - {len(r['snapshots'])} snapshots"]
                for snap in r["snapshots"][:10]:
                    lignes.append(f"  [{snap['timestamp']}] HTTP {snap['status_code']} -> {snap['archive_url']}")
                return "\n".join(lignes)
            return f"[web_wayback] {r.get('contenu', 'pas de resultat')}"

        m = re.match(r'read\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            chemin = m.group(1)
            r = self.fs.lire(chemin)
            if r["succes"]:
                return f"[read] {chemin}\n{r['contenu'][:3000]}"
            return f"[read] Erreur: {r.get('erreur', 'inconnue')}"

        m = re.match(r'write\s*\(\s*["\'](.+?)["\']\s*,\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            chemin, contenu = m.group(1), m.group(2)
            r = self.fs.ecrire(chemin, contenu)
            if r["succes"]:
                return f"[write] {chemin} - ecrit ({len(contenu)} octets)"
            return f"[write] Erreur: {r.get('erreur', 'inconnue')}"

        m = re.match(r'edit\s*\(\s*["\'](.+?)["\']\s*,\s*["\'](.+?)["\']\s*,\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            chemin, ancien, nouveau = m.group(1), m.group(2), m.group(3)
            r = self.fs.editer(chemin, ancien, nouveau)
            if r["succes"]:
                return f"[edit] {chemin} - remplacement effectue"
            return f"[edit] Erreur: {r.get('erreur', 'inconnue')}"

        m = re.match(r'grep\s*\(\s*["\'](.+?)["\']\s*,\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            pattern, chemin = m.group(1), m.group(2)
            r = self.fs.grep(pattern, chemin)
            if r["succes"] and r.get("resultats"):
                lignes = [f"[grep] '{pattern}' dans {chemin} ({r['total']} matches)"]
                for res in r["resultats"][:15]:
                    lignes.append(f"  {res['fichier']}:{res['ligne']}  {res['contenu'][:120]}")
                return "\n".join(lignes)
            return f"[grep] Aucun match pour '{pattern}' dans {chemin}"

        m = re.match(r'glob\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            pattern = m.group(1)
            r = self.fs.glob(pattern)
            if r["succes"] and r.get("fichiers"):
                lignes = [f"[glob] '{pattern}' ({r['total']} fichiers)"]
                for f in r["fichiers"][:20]:
                    lignes.append(f"  {f}")
                return "\n".join(lignes)
            return f"[glob] Aucun fichier pour '{pattern}'"

        m = re.match(r'ls\s*\(\s*["\'](.+?)["\']\s*\)', instruction, re.DOTALL)
        if m:
            chemin = m.group(1)
            r = self.fs.lire(chemin)
            if r["succes"]:
                lignes = [f"[ls] {chemin}"]
                for ligne in r["contenu"].splitlines():
                    lignes.append(f"  {ligne}")
                return "\n".join(lignes[:30])
            return f"[ls] Erreur: {r.get('erreur', 'inconnue')}"

        # kali("outil", "args")
        m = re.match(r'kali\s*\(\s*["\'](.+?)["\']\s*(?:,\s*["\'](.*?)["\']\s*)?\)', instruction, re.DOTALL)
        if m:
            outil = m.group(1)
            args = m.group(2) or ""
            r = self.kali.executer(outil, args)
            if r["succes"]:
                return r["sortie"]
            return f"[kali] Erreur: {r.get('erreur', '')}"

        # kali_list()
        if re.match(r'kali_list\s*\(\s*\)', instruction):
            return self.kali.resumer()

        return None
