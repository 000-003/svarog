#!/usr/bin/env python3
"""Télécharge les modèles manquants via Ollama. Vérifie l'état."""
import subprocess, sys, json, os

OLLAMA = "/usr/local/bin/ollama"
REQUIS = ["smollm:360m", "tinyllama:1.1b", "deepseek-coder:1.3b",
           "qwen2.5-coder:1.5b", "phi3:mini", "nomic-embed-text"]

def check():
    result = subprocess.run([OLLAMA, "list"], capture_output=True, text=True, timeout=30)
    disponibles = []
    for line in result.stdout.strip().split("\n")[1:]:
        if line.strip():
            disponibles.append(line.split()[0])
    
    print(f"Modèles disponibles via Ollama ({len(disponibles)}):")
    for m in disponibles:
        print(f"  ✓ {m}")
    
    manquants = [m for m in REQUIS if not any(d.startswith(m.split(":")[0]) for d in disponibles)]
    if manquants:
        print(f"\nModèles manquants ({len(manquants)}):")
        for m in manquants:
            print(f"  ✗ {m}")
        return manquants
    return []

def pull_manquants():
    manquants = check()
    if not manquants:
        print("\n✅ Tous les modèles sont disponibles !")
        return
    for m in manquants:
        print(f"\n⬇  Téléchargement de {m}...")
        subprocess.run([OLLAMA, "pull", m], timeout=1800)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        manquants = check()
        if not manquants:
            print("\n✅ Tous les modèles sont disponibles !")
    else:
        pull_manquants()
