#!/usr/bin/env python3
"""Point d'entrée legacy — délègue à svarog_cli."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    from svarog_cli import main
    main()
