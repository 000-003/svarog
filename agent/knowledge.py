"""Knowledge Base RAG locale — indexation et recherche vectorielle sans PostgreSQL."""
import re
import math
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger("svarog.knowledge")

BASE_DIR = Path(__file__).parent / "donnees_generales" / "donnees_transformees"
CHUNK_MIN_CHARS = 200
CHUNK_MAX_CHARS = 3000
PRE_FILTER_N = 100
STOP_WORDS = {
    "le", "la", "les", "de", "du", "des", "un", "une", "dans", "pour",
    "sur", "avec", "par", "est", "sont", "ce", "cette", "ces", "qui",
    "que", "pas", "the", "a", "an", "is", "are", "was", "were", "be",
    "been", "in", "on", "at", "to", "for", "of", "and", "or", "by",
    "with", "from", "it", "its", "this", "that", "these", "those",
}


class Chunk:
    __slots__ = ("texte", "source", "categorie", "embedding", "_mots")

    def __init__(self, texte: str, source: str, categorie: str, embedding: Optional[list[float]] = None):
        self.texte = texte
        self.source = source
        self.categorie = categorie
        self.embedding = embedding
        self._mots: Optional[set[str]] = None

    @property
    def mots(self) -> set[str]:
        if self._mots is None:
            raw = re.sub(r"[^a-zA-Z0-9\-\_]", " ", self.texte.lower())
            self._mots = {w for w in raw.split() if len(w) > 2 and w not in STOP_WORDS}
        return self._mots

    def __repr__(self):
        return f"<Chunk {self.source} [{self.categorie}] ({len(self.texte)}c)>"


class KnowledgeBase:
    """Indexe les documents .md et permet la recherche hybride (keyword + vectoriel paresseux)."""

    def __init__(self, embedder=None):
        self.embedder = embedder
        self.chunks: list[Chunk] = []
        self._loaded = False

    def charger(self) -> int:
        """Charge et indexe tous les documents .md du dossier donnees_transformees."""
        md_files = sorted(BASE_DIR.rglob("*.md"))
        if not md_files:
            logger.warning(f"Aucun fichier .md trouvé dans {BASE_DIR}")
            return 0

        logger.info(f"Indexation de {len(md_files)} fichiers Markdown...")
        total_chunks = 0

        for path in md_files:
            try:
                texte = path.read_text(encoding="utf-8")
            except Exception:
                continue

            categorie = path.parent.name
            source = f"{categorie}/{path.name}"

            blocs = self._decouper(texte, source)
            for bloc in blocs:
                self.chunks.append(Chunk(bloc, source, categorie))
                total_chunks += 1

        logger.info(f"✓ {total_chunks} chunks extraits de {len(md_files)} fichiers")
        self._loaded = True
        return total_chunks

    def _decouper(self, texte: str, source: str) -> list[str]:
        """Découpe un document en chunks par titres et taille."""
        lignes = texte.split("\n")
        blocs: list[str] = []
        courant: list[str] = []
        taille_courant = 0

        for ligne in lignes:
            est_titre = ligne.startswith("##") or ligne.startswith("# ")
            if est_titre and courant and taille_courant >= CHUNK_MIN_CHARS:
                blocs.append("\n".join(courant).strip())
                courant = []
                taille_courant = 0

            courant.append(ligne)
            taille_courant += len(ligne) + 1

            if taille_courant >= CHUNK_MAX_CHARS:
                blocs.append("\n".join(courant).strip())
                courant = []
                taille_courant = 0

        if courant and taille_courant >= CHUNK_MIN_CHARS:
            blocs.append("\n".join(courant).strip())

        return blocs if blocs else [texte[:CHUNK_MAX_CHARS].strip()]

    def _extraire_mots_requete(self, requete: str) -> list[str]:
        raw = re.sub(r"[^a-zA-Z0-9\-\_]", " ", requete.lower())
        return [w for w in raw.split() if len(w) > 2 and w not in STOP_WORDS]

    def _pre_filtrer(self, mots_requete: list[str], n: int = PRE_FILTER_N) -> list[Chunk]:
        """Filtre les chunks par score de recouvrement lexical."""
        if not mots_requete:
            return self.chunks[:n]

        scores: list[tuple[float, Chunk]] = []
        q_set = set(mots_requete)
        for chunk in self.chunks:
            overlap = len(chunk.mots & q_set)
            if overlap > 0:
                scores.append((overlap / max(len(q_set), 1), chunk))

        scores.sort(key=lambda x: -x[0])
        candidats = [c for _, c in scores[:n]]

        if not candidats:
            candidats = self.chunks[:n]

        return candidats

    def rechercher(self, requete: str, k: int = 5, seuil: float = 0.25) -> list[Chunk]:
        """Recherche hybride : pré-filtre par mots-clés, puis score vectoriel (paresseux)."""
        if not self.chunks:
            return []

        mots_q = self._extraire_mots_requete(requete)
        candidats = self._pre_filtrer(mots_q, PRE_FILTER_N * 2)

        if not self.embedder:
            logger.debug("Pas d'embedder — retour candidats lexicaux")
            return candidats[:k]

        try:
            q_emb = self.embedder.encoder(requete)
        except Exception as e:
            logger.warning(f"Erreur encodage requête: {e}")
            return candidats[:k]

        scores: list[tuple[float, Chunk]] = []
        for chunk in candidats:
            if chunk.embedding is None:
                try:
                    chunk.embedding = self.embedder.encoder(chunk.texte[:2048])
                except Exception:
                    continue
            score = self._cosinus(q_emb, chunk.embedding)
            if score >= seuil:
                scores.append((score, chunk))

        scores.sort(key=lambda x: -x[0])
        return [c for _, c in scores[:k]]

    def rechercher_par_categorie(self, requete: str, categorie: str, k: int = 3) -> list[Chunk]:
        """Recherche dans une seule catégorie."""
        cibles = [c for c in self.chunks if c.categorie == categorie]
        if not cibles:
            return []

        mots_q = self._extraire_mots_requete(requete)
        scores: list[tuple[float, Chunk]] = []
        q_set = set(mots_q)

        for chunk in cibles:
            overlap = len(chunk.mots & q_set)
            if overlap > 0:
                scores.append((overlap / max(len(q_set), 1), chunk))

        if not scores:
            return cibles[:k]

        scores.sort(key=lambda x: -x[0])
        return [c for _, c in scores[:k]]

    @staticmethod
    def _cosinus(a: list[float], b: list[float]) -> float:
        denom = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(x*x for x in b))
        return sum(ai*bi for ai, bi in zip(a, b)) / denom if denom else 0.0

    def stats(self) -> dict:
        cats = {}
        for c in self.chunks:
            cats[c.categorie] = cats.get(c.categorie, 0) + 1
        return {
            "total_chunks": len(self.chunks),
            "categories": len(cats),
            "par_categorie": dict(sorted(cats.items())),
        }

    def formater_contexte(self, chunks: list[Chunk], max_car: int = 8000) -> str:
        parties = []
        total = 0
        for c in chunks:
            bloc = f"[{c.categorie}] {c.source}\n{c.texte[:2000]}"
            if total + len(bloc) > max_car:
                break
            parties.append(bloc)
            total += len(bloc)
        return "\n\n---\n\n".join(parties)
