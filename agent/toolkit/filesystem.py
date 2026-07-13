"""Opérations sécurisées sur le système de fichiers."""
import os
import re
import hashlib
import logging
from typing import Optional
from pathlib import Path
from db.connection import execute, execute_fetchone, fetch_one

logger = logging.getLogger("svarog.toolkit.filesystem")


class FileSystemToolkit:
    """Opérations fichier avec validation de chemin, snapshots et rollback."""

    def __init__(self, config: dict):
        self.allowed_dirs: list[Path] = [Path(d).resolve() for d in config.get("allowed_dirs", ["/tmp"])]
        self.max_file_size: int = config.get("max_file_size_mb", 10) * 1024 * 1024
        self.snapshot_enabled: bool = config.get("snapshot_enabled", True)

    def _valider_chemin(self, chemin: str) -> Path:
        """Vérifie qu'un chemin est dans les dossiers autorisés."""
        p = Path(chemin).resolve()
        if p.is_symlink():
            raise PermissionError("Symlinks interdits")
        for d in self.allowed_dirs:
            try:
                p.relative_to(d)
                return p
            except ValueError:
                continue
        raise PermissionError(f"Chemin interdit: {chemin}")

    def _hash(self, contenu: bytes) -> str:
        """SHA256 d'un contenu."""
        return hashlib.sha256(contenu).hexdigest()

    def _snapshot(self, path: Path, id_tache: Optional[int] = None) -> Optional[int]:
        """Sauvegarde le contenu d'un fichier avant modification."""
        if not path.exists():
            return None
        contenu = path.read_bytes()
        checksum = self._hash(contenu)
        row = execute_fetchone(
            "INSERT INTO snapshot (id_operation, chemin, contenu, taille, checksum) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id_snapshot",
            (id_tache or 0, str(path), contenu, len(contenu), checksum)
        )
        return row["id_snapshot"] if row else None

    def lire(self, chemin: str, offset: Optional[int] = None, limit: Optional[int] = None) -> dict:
        """Lit un fichier ou liste un dossier."""
        p = self._valider_chemin(chemin)
        if not p.exists():
            return {"succes": False, "erreur": "Fichier introuvable", "contenu": None}
        if p.is_dir():
            return {"succes": True, "contenu": [str(f) for f in p.iterdir()], "type": "dir"}
        with open(p, "r", encoding="utf-8", errors="replace") as f:
            lignes = f.readlines()
        if offset is not None:
            lignes = lignes[max(0, offset - 1):]
        if limit is not None:
            lignes = lignes[:limit]
        return {"succes": True, "contenu": "".join(lignes), "type": "file", "taille": p.stat().st_size}

    def ecrire(self, chemin: str, contenu: str, id_tache: Optional[int] = None) -> dict:
        """Écrit un fichier avec snapshot préalable."""
        p = self._valider_chemin(chemin)
        if self.snapshot_enabled:
            self._snapshot(p, id_tache)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(contenu)
        logger.info(f"Écriture: {chemin} ({len(contenu)} octets)")
        return {"succes": True, "chemin": str(p), "taille": len(contenu)}

    def editer(self, chemin: str, ancien: str, nouveau: str, id_tache: Optional[int] = None) -> dict:
        """Remplace une chaîne dans un fichier avec snapshot."""
        p = self._valider_chemin(chemin)
        if not p.exists():
            return {"succes": False, "erreur": "Fichier introuvable"}
        with open(p, "r", encoding="utf-8") as f:
            contenu = f.read()
        if ancien not in contenu:
            return {"succes": False, "erreur": "Ancien texte introuvable"}
        if self.snapshot_enabled:
            self._snapshot(p, id_tache)
        nouveau_contenu = contenu.replace(ancien, nouveau)
        with open(p, "w", encoding="utf-8") as f:
            f.write(nouveau_contenu)
        logger.info(f"Édition: {chemin} ({len(ancien)} → {len(nouveau)})")
        return {"succes": True, "modifications": contenu.count(ancien)}

    def supprimer(self, chemin: str, id_tache: Optional[int] = None) -> dict:
        """Supprime un fichier avec snapshot."""
        p = self._valider_chemin(chemin)
        if not p.exists():
            return {"succes": False, "erreur": "Fichier introuvable"}
        if self.snapshot_enabled:
            self._snapshot(p, id_tache)
        p.unlink()
        logger.info(f"Suppression: {chemin}")
        return {"succes": True}

    def glob(self, pattern: str) -> dict:
        """Recherche des fichiers par pattern glob."""
        resultats = []
        for d in self.allowed_dirs:
            resultats.extend([str(p) for p in d.glob(pattern)])
        return {"succes": True, "fichiers": resultats}

    def grep(self, pattern: str, chemin: Optional[str] = None) -> dict:
        """Recherche un motif regex dans les fichiers."""
        resultats = []
        cibles = [self._valider_chemin(chemin)] if chemin else self.allowed_dirs
        for cible in cibles:
            fichiers = [cible] if cible.is_file() else list(cible.rglob("*"))
            for f in fichiers:
                if f.is_file() and f.stat().st_size < 1024 * 1024:
                    try:
                        with open(f, "r", encoding="utf-8", errors="replace") as fh:
                            for i, ligne in enumerate(fh, 1):
                                if re.search(pattern, ligne):
                                    resultats.append({"fichier": str(f), "ligne": i, "contenu": ligne.rstrip()})
                    except Exception:
                        pass
        return {"succes": True, "resultats": resultats}

    def rollback(self, chemin: str) -> dict:
        """Restaure la dernière version snapshottée d'un fichier."""
        p = self._valider_chemin(chemin)
        snap = fetch_one(
            "SELECT s.id_snapshot, s.contenu FROM snapshot s "
            "JOIN operation_fichier o ON o.id_op = s.id_operation "
            "WHERE o.chemin = %s AND s.expire_le > NOW() "
            "ORDER BY s.cree_le DESC LIMIT 1",
            (str(p),)
        )
        if not snap:
            return {"succes": False, "erreur": "Aucun snapshot trouvé"}
        with open(p, "w", encoding="utf-8") as f:
            f.write(snap["contenu"].decode("utf-8"))
        logger.info(f"Rollback: {chemin}")
        return {"succes": True, "snapshot_id": snap["id_snapshot"]}
