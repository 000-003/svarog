#!/usr/bin/env python3
"""Module CLI Svarog — `python -m svarog_cli` ou `svarog`."""
import sys
import os
import json
import logging
import readline

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.manager import ModelManager
from memory import Memory
from orchestrator import Orchestrator
from db.connection import init_schema
from taskqueue import get_queue

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("svarog")


def charger_config() -> dict:
    """Charge la configuration depuis paths.json ou variables d'environnement."""
    config_path = os.environ.get(
        "SVAROG_CONFIG",
        os.path.join(os.path.dirname(__file__), "config", "paths.json"),
    )
    defaut = {
        "allowed_dirs": [os.path.expanduser("~"), "/tmp"],
        "max_file_size_mb": 10,
        "max_exec_timeout_ms": 30000,
        "max_parallel_models": 3,
    }
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return {**defaut, **json.load(f)}
    return defaut


def banner() -> None:
    """Affiche la bannière de démarrage."""
    print(r"""
    ╔═══════════════════════════════════════════════╗
    ║               SVAROG v2.0                     ║
    ║        Agent IA Multi-LLM Autonome            ║
    ║    "Forgé par Darwin — Créé par Altheos"      ║
    ╚═══════════════════════════════════════════════╝
    """)


def init() -> tuple[ModelManager, Memory, Orchestrator, dict]:
    """Initialise tous les composants."""
    config = charger_config()
    logger.info("Initialisation de Svarog...")

    try:
        init_schema()
        logger.info("✓ Base PostgreSQL initialisée")
    except Exception as e:
        logger.warning(f"PostgreSQL non disponible: {e} (mode dégradé)")

    logger.info("Chargement des modèles...")
    manager = ModelManager()
    manager.charger_tous()

    memory = Memory(manager.embedder)
    memory.init_session()

    orchestrateur = Orchestrator(manager, memory, config)

    queue = get_queue(max_workers=2)
    logger.info("✓ File d'attente asynchrone prête (2 workers)")

    return manager, memory, orchestrateur, config


def repl(orchestrateur: Orchestrator, manager: ModelManager) -> None:
    """Boucle interactive REPL."""
    logger.info("✓ Svarog prêt. Tape 'quit' ou Ctrl+C pour sortir.\n")
    while True:
        try:
            requete = input("svarog> ").strip()
            if not requete:
                continue
            if requete.lower() in ("quit", "exit", "/quit"):
                print("Au revoir.")
                break
            if requete.lower() == "/models":
                for nom, modele in manager.modeles.items():
                    etat = "✓" if modele._model else "✗"
                    print(f"  {etat} {nom} [{modele.role}]")
                continue
            if requete.lower() == "/darwin":
                from darwin.engine import DarwinEngine
                darwin = DarwinEngine(manager.modeles)
                darwin.run(max_generations=20)
                continue
            if requete.lower().startswith("/load "):
                nom = requete[6:].strip()
                try:
                    manager.charger_si_besoin(nom)
                    print(f"✓ {nom} chargé")
                except Exception as e:
                    print(f"✗ {nom}: {e}")
                continue
            reponse = orchestrateur.traiter(requete)
            print(f"\n{reponse}\n")
        except KeyboardInterrupt:
            print("\nAu revoir.")
            break
        except Exception as e:
            logger.error(f"Erreur: {e}", exc_info=True)
            print(f"\n⚠ Erreur: {e}\n")


def main() -> None:
    """Point d'entrée : TUI (défaut), REPL (--repl) ou one-shot (args)."""
    if "--tui" in sys.argv:
        sys.argv.remove("--tui")
    if "--repl" in sys.argv or os.environ.get("SVAROG_REPL"):
        banner()
        manager, _, orchestrateur, _ = init()
        repl(orchestrateur, manager)
    elif len(sys.argv) > 1:
        manager, _, orchestrateur, _ = init()
        requete = " ".join(sys.argv[1:])
        reponse = orchestrateur.traiter(requete)
        print(reponse)
    else:
        from tui import SvarogTUI
        app = SvarogTUI()
        app.run()


if __name__ == "__main__":
    main()
