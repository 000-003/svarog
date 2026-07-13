#!/bin/bash
# Svarog Agent — Installation
set -e

echo "=== Installation d'Svarog v2.0 ==="

# 1. Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "✗ Python3 requis"
    exit 1
fi
echo "✓ Python $(python3 --version)"

# 2. Environnement virtuel
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Environnement virtuel créé"
fi
source venv/bin/activate

# 3. Dépendances
echo "Installation des dépendances..."
pip install --upgrade pip -q
pip install llama-cpp-python sentence-transformers psycopg2-binary pgvector -q
echo "✓ Dépendances installées"

# 4. Dossiers
mkdir -p models data logs
echo "✓ Dossiers créés"

# 5. Base PostgreSQL
if command -v psql &> /dev/null; then
    if psql -lqt | cut -d \| -f 1 | grep -qw svarog_agent; then
        echo "✓ Base svarog_agent existe déjà"
    else
        createdb svarog_agent 2>/dev/null && echo "✓ Base svarog_agent créée" || echo "⚠ Créer la base: createdb svarog_agent"
    fi
    psql svarog_agent < db/schema.sql 2>/dev/null && echo "✓ Schéma importé" || echo "⚠ Importer: psql svarog_agent < db/schema.sql"
else
    echo "⚠ PostgreSQL non trouvé. Installer: sudo apt install postgresql postgresql-16-pgvector"
fi

echo ""
echo "=== Installation terminée ==="
echo "Lancement: source venv/bin/activate && python main.py"
