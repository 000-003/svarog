"""Toolkit web : navigation et recherche en temps réel."""
import re
import logging
from typing import Optional
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger("svarog.toolkit.web")

WEB_TIMEOUT = 15
MAX_PAGE_SIZE = 50000
USER_AGENT = "Mozilla/5.0 (compatible; Svarog/2.0; Agent IA)"
RESULTATS_RECHERCHE = 5


class WebToolkit:
    """Accès internet : fetch de pages, recherche web."""

    def fetch(self, url: str) -> dict:
        """Télécharge et extrait le texte d'une page web."""
        url = url.strip().strip("'\"")
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            parsed = urlparse(url)
            if not parsed.netloc:
                return {"succes": False, "erreur": "URL invalide", "contenu": ""}

            logger.info(f"🌐 Fetch: {url}")
            resp = requests.get(
                url,
                headers={"User-Agent": USER_AGENT},
                timeout=WEB_TIMEOUT,
                allow_redirects=True,
            )
            resp.raise_for_status()

            content_type = resp.headers.get("content-type", "")
            if "text" not in content_type and "html" not in content_type and "json" not in content_type and "xml" not in content_type:
                return {
                    "succes": True,
                    "contenu": f"[Contenu binaire] {content_type}, {len(resp.content)} bytes",
                    "url": url,
                    "status": resp.status_code,
                }

            try:
                soup = BeautifulSoup(resp.text, "html.parser")
                for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
                    tag.decompose()
                texte = soup.get_text(separator="\n", strip=True)
            except Exception:
                texte = resp.text[:MAX_PAGE_SIZE]

            texte = re.sub(r'\n{3,}', '\n\n', texte)
            if len(texte) > MAX_PAGE_SIZE:
                texte = texte[:MAX_PAGE_SIZE] + "\n… [tronqué]"

            return {
                "succes": True,
                "contenu": texte,
                "url": resp.url,
                "status": resp.status_code,
                "titre": soup.title.string.strip() if soup and soup.title else "",
            }

        except requests.Timeout:
            return {"succes": False, "erreur": f"Timeout ({WEB_TIMEOUT}s)", "contenu": ""}
        except requests.RequestException as e:
            return {"succes": False, "erreur": str(e), "contenu": ""}
        except Exception as e:
            logger.warning(f"Fetch error {url}: {e}")
            return {"succes": False, "erreur": str(e), "contenu": ""}

    def search(self, query: str) -> dict:
        """Recherche web via DuckDuckGo."""
        query = query.strip().strip("'\"")
        if not query:
            return {"succes": False, "erreur": "Requête vide", "resultats": []}

        logger.info(f"🔍 Search: {query}")
        try:
            from ddgs import DDGS

            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=RESULTATS_RECHERCHE))

            if not results:
                return {"succes": True, "resultats": [], "message": "Aucun résultat"}

            nettoyes = []
            for r in results:
                nettoyes.append({
                    "titre": r.get("title", ""),
                    "url": r.get("href", ""),
                    "extrait": r.get("body", "")[:500],
                })

            return {"succes": True, "resultats": nettoyes, "total": len(nettoyes)}

        except Exception as e:
            logger.warning(f"Search error: {e}")
            return self._search_fallback(query)

    def wayback(self, url: str) -> dict:
        """Récupère l'historique d'une URL via l'API Wayback Machine (archive.org)."""
        url = url.strip().strip("'\"")
        if not url:
            return {"succes": False, "erreur": "URL vide", "contenu": ""}

        cdx_api = f"https://web.archive.org/cdx/search/cdx?url={url}&output=json&limit=20"
        logger.info(f"🕰️ Wayback CDX: {url}")
        try:
            resp = requests.get(cdx_api, headers={"User-Agent": USER_AGENT}, timeout=WEB_TIMEOUT)
            resp.raise_for_status()
            data = resp.json()
            if len(data) < 2:
                return {"succes": True, "contenu": f"Aucun snapshot trouvé pour {url}", "snapshots": []}

            snapshots = []
            for row in data[1:]:  # skip header row
                snapshots.append({
                    "timestamp": row[1] if len(row) > 1 else "",
                    "original": row[2] if len(row) > 2 else "",
                    "status_code": row[4] if len(row) > 4 else "",
                    "archive_url": f"https://web.archive.org/web/{row[1]}/{row[2]}" if len(row) > 2 else "",
                })

            return {
                "succes": True,
                "contenu": f"{len(snapshots)} snapshots trouvés pour {url}",
                "snapshots": snapshots,
                "url": url,
            }
        except Exception as e:
            logger.warning(f"Wayback error: {e}")
            return {"succes": False, "erreur": str(e), "contenu": ""}

    def _search_fallback(self, query: str) -> dict:
        """Fallback: recherche via une requête HTTP directe à DuckDuckGo."""
        try:
            url = f"https://html.duckduckgo.com/html/?q={query.replace(' ', '+')}"
            resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=WEB_TIMEOUT)
            resp.raise_for_status()

            soup = BeautifulSoup(resp.text, "html.parser")
            results = []
            for r in soup.select(".result")[:RESULTATS_RECHERCHE]:
                title_el = r.select_one(".result__title a")
                snippet_el = r.select_one(".result__snippet")
                if title_el:
                    results.append({
                        "titre": title_el.get_text(strip=True),
                        "url": title_el.get("href", ""),
                        "extrait": snippet_el.get_text(strip=True)[:500] if snippet_el else "",
                    })

            return {"succes": bool(results), "resultats": results, "total": len(results)}

        except Exception as e:
            return {"succes": False, "erreur": str(e), "resultats": []}


# Singleton
_instance: Optional[WebToolkit] = None


def get_web() -> WebToolkit:
    global _instance
    if _instance is None:
        _instance = WebToolkit()
    return _instance
