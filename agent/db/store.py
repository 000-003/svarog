"""Store local crypté – remplace PostgreSQL pour la persistance Svarog."""
from __future__ import annotations
import os, json, math, time, hashlib, base64, logging, threading
from pathlib import Path
from typing import Optional, Any
from cryptography.fernet import Fernet

logger = logging.getLogger("svarog.store")

PERSONA_PATH = Path(__file__).parent.parent / "donnees_generales" / "persona" / "persona.md"
STORE_PATH = Path(__file__).parent.parent / "data" / "svarog_store.enc"
MAX_EMBEDDING_CHARS = 2048


def _deriver_cle() -> bytes:
    if not PERSONA_PATH.exists():
        raise RuntimeError(f"Persona introuvable: {PERSONA_PATH}")
    h = hashlib.sha256(PERSONA_PATH.read_bytes()).digest()
    return base64.urlsafe_b64encode(h)


def _cosinus(a: list[float], b: list[float]) -> float:
    denom = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(x*x for x in b))
    return sum(ai*bi for ai, bi in zip(a, b)) / denom if denom else 0.0


class EncryptedStore:
    def __init__(self):
        self._fernet = Fernet(_deriver_cle())
        self._lock = threading.Lock()
        self._data: dict[str, dict[str, Any]] = {}
        self._loaded = False
        self._nb_sauvegardes = 0

    def charger(self) -> None:
        if self._loaded:
            return
        with self._lock:
            if self._loaded:
                return
            if not STORE_PATH.exists():
                STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
                self._data = {"contextes": {}, "taches": {}, "logs": [], "genomes": [], "modeles": {}}
                self._loaded = True
                logger.info("Nouveau store crypté créé")
                return
            try:
                encrypted = STORE_PATH.read_bytes()
                decrypted = self._fernet.decrypt(encrypted)
                self._data = json.loads(decrypted)
                self._data.setdefault("genomes", [])
                self._data.setdefault("modeles", {})
                logger.info(f"Store crypté chargé ({len(encrypted)} bytes)")
            except Exception as e:
                logger.warning(f"Échec déchiffrement store: {e}")
                self._data = {"contextes": {}, "taches": {}, "logs": [], "genomes": [], "modeles": {}}
            self._loaded = True

    def _sauvegarder(self) -> None:
        try:
            encrypted = self._fernet.encrypt(json.dumps(self._data).encode())
            STORE_PATH.write_bytes(encrypted)
            self._nb_sauvegardes += 1
        except Exception as e:
            logger.warning(f"Échec sauvegarde store: {e}")

    # --- Opérations (toutes verrouillées) ---

    def contexte_inserer(self, type_ctx: str, source: str, donnees: str, embedding: list[float], importance: float = 0.5) -> int:
        with self._lock:
            id_ctx = int(time.time() * 1000) % 10**9 + hash(source) % 10**6
            self._data["contextes"][str(id_ctx)] = {
                "type": type_ctx, "source": source, "donnees": donnees,
                "embedding": embedding, "importance": importance, "cree_le": time.time(),
            }
            self._sauvegarder()
            return id_ctx

    def contexte_rechercher(self, query_embedding: list[float], type_ctx: Optional[str] = None, limit: int = 5) -> list[dict]:
        with self._lock:
            contextes = self._data["contextes"]
            scores = []
            for cid, c in contextes.items():
                if type_ctx and c["type"] != type_ctx:
                    continue
                if "expire_le" in c and c["expire_le"] < time.time():
                    continue
                score = _cosinus(query_embedding, c["embedding"])
                if score >= 0.2:
                    scores.append((score, {**c, "id_contexte": cid, "score": score}))
            scores.sort(key=lambda x: -x[0])
            return [s[1] for s in scores[:limit]]

    def tache_creer(self, type_tache: str, entree: str, priorite: int = 5, session_id: str = "") -> int:
        with self._lock:
            tid = int(time.time() * 1000) % 10**9
            self._data["taches"][str(tid)] = {
                "type": type_tache, "entree": entree, "sortie": None, "statut": "pending",
                "priorite": priorite, "session_id": session_id, "cree_le": time.time(),
            }
            self._sauvegarder()
            return tid

    def tache_completer(self, id_tache: int, sortie: str, statut: str = "completed") -> None:
        with self._lock:
            t = self._data["taches"].get(str(id_tache))
            if t:
                t["sortie"] = sortie
                t["statut"] = statut
                t["termine_le"] = time.time()
                self._sauvegarder()

    def log_ajouter(self, niveau: str, composant: str, message: str, donnees: Optional[dict] = None, id_tache: Optional[int] = None) -> None:
        with self._lock:
            self._data["logs"].append({
                "niveau": niveau, "composant": composant, "message": message,
                "donnees": donnees, "id_tache": id_tache, "cree_le": time.time(),
            })

    def vider(self) -> None:
        with self._lock:
            self._data = {"contextes": {}, "taches": {}, "logs": [], "genomes": [], "modeles": {}}
            self._sauvegarder()

    # --- Génomes Darwin ---

    def genome_sauvegarder(self, id_modele: int, generation: int, entry: dict) -> int:
        with self._lock:
            genomes = self._data.setdefault("genomes", [])
            for g in genomes:
                if g["id_modele"] == id_modele and g["generation"] == generation:
                    g.update(entry)
                    self._sauvegarder()
                    return g["id_genome"]
            gid = len(genomes) + 1
            entry["id_genome"] = gid
            genomes.append(entry)
            self._sauvegarder()
            return gid

    def genome_actif(self, id_modele: int) -> Optional[dict]:
        with self._lock:
            for g in self._data.setdefault("genomes", []):
                if g["id_modele"] == id_modele and g.get("actif"):
                    return g
            return None

    def genome_meilleur_fitness(self, id_modele: int) -> Optional[dict]:
        with self._lock:
            meilleur = None
            for g in self._data.setdefault("genomes", []):
                if g["id_modele"] == id_modele:
                    fit = g.get("fitness")
                    if fit is not None and (meilleur is None or fit > meilleur["fitness"]):
                        meilleur = g
            return meilleur

    def genome_historique(self, id_modele: int, limit: int = 10) -> list[dict]:
        with self._lock:
            matching = [g for g in self._data.setdefault("genomes", []) if g["id_modele"] == id_modele]
            matching.sort(key=lambda g: -g["generation"])
            return matching[:limit]

    def genome_activer(self, id_genome: int) -> None:
        with self._lock:
            for g in self._data.setdefault("genomes", []):
                if g["id_genome"] == id_genome:
                    g["actif"] = True
                    self._sauvegarder()
                    return

    def genome_desactiver_autres(self, id_modele: int, sauf_id: int) -> None:
        with self._lock:
            modifie = False
            for g in self._data.setdefault("genomes", []):
                if g["id_modele"] == id_modele and g["id_genome"] != sauf_id and g.get("actif"):
                    g["actif"] = False
                    modifie = True
            if modifie:
                self._sauvegarder()

    def genome_id_modele(self, nom_modele: str) -> Optional[int]:
        with self._lock:
            for mid, info in self._data.setdefault("modeles", {}).items():
                if info["nom"] == nom_modele:
                    return int(mid)
            return None

    def genome_get_or_create_modele(self, nom: str, role: str, chemin_gguf: str) -> int:
        with self._lock:
            modeles = self._data.setdefault("modeles", {})
            for mid, info in modeles.items():
                if info["nom"] == nom:
                    return int(mid)
            new_id = max([int(k) for k in modeles.keys()] or [0]) + 1
            modeles[str(new_id)] = {"nom": nom, "role": role, "chemin_gguf": chemin_gguf}
            self._sauvegarder()
            return new_id


_store_instance: Optional[EncryptedStore] = None
_store_lock = threading.Lock()


def get_store() -> EncryptedStore:
    global _store_instance
    if _store_instance is None:
        with _store_lock:
            if _store_instance is None:
                _store_instance = EncryptedStore()
                _store_instance.charger()
    return _store_instance
