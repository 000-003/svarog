#!/bin/bash
# eclipse_torify.sh — Lance une commande à travers Tor via Eclipse hardened config
# Usage: ./eclipse_torify.sh curl -s https://example.com
#        ./eclipse_torify.sh python3 scanner.py

PROXYCHAIN_CONF="/home/user1808/opencode_context/proxychains-eclipse.conf"

if [ $# -eq 0 ]; then
    echo "Usage: $0 <commande> [arguments...]"
    echo "Exemple: $0 curl -s https://ecoshop.ci"
    exit 1
fi

# Vérifier que Tor tourne
if ! ss -tlnp | grep -q 9050; then
    echo "[!] Tor ne semble pas actif sur le port 9050."
    echo "    Lance: sudo systemctl start tor@default"
    exit 1
fi

echo "[Eclipse-Tor] 🔒 Connexion anonymisée via Tor"
echo "[Eclipse-Tor]   Avant: $(curl -s https://httpbin.org/ip 2>/dev/null | grep -oP '\d+\.\d+\.\d+\.\d+')"

# Exécution via proxychains
proxychains -f "$PROXYCHAIN_CONF" "$@"

echo "[Eclipse-Tor] ✅ Commande terminée"
