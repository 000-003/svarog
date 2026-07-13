#!/bin/bash
# ================================================================
# Eclipse Security Scanner — Auto-diagnostic pour sites e-commerce
# Usage: bash ecommerce_self_audit.sh https://votre-site.ci
# ================================================================

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

if [ -z "$1" ]; then
    echo -e "${RED}Usage: bash $0 https://votre-site.ci${NC}"
    exit 1
fi

SITE="$1"
SCORE=0
TOTAL=10

echo -e "${CYAN}"
echo "  ███████╗ ██████╗██╗     ██╗██████╗ ███████╗███████╗"
echo "  ██╔════╝██╔════╝██║     ██║██╔══██╗██╔════╝██╔════╝"
echo "  █████╗  ██║     ██║     ██║██████╔╝█████╗  ███████╗"
echo "  ██╔══╝  ██║     ██║     ██║██╔═══╝ ██╔══╝  ╚════██║"
echo "  ███████╗╚██████╗███████╗██║██║     ███████╗███████║"
echo "  ╚══════╝ ╚═════╝╚══════╝╚═╝╚═╝     ╚══════╝╚══════╝"
echo -e "${NC}"
echo -e "${CYAN}  Scanner de Sécurité — Audit Rapide${NC}"
echo -e "${CYAN}  Cible: ${SITE}${NC}"
echo ""

# Test 1: HTTPS
echo -ne "[1/10] Connexion HTTPS..."
if curl -sI "https://${SITE#https://}" --max-time 5 >/dev/null 2>&1; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}ÉCHEC — Le site n'utilise pas HTTPS${NC}"
fi

# Test 2: HSTS
echo -ne "[2/10] HSTS (Strict-Transport-Security)..."
HSTS=$(curl -sI "https://${SITE#https://}" --max-time 5 2>/dev/null | grep -i "Strict-Transport-Security")
if [ -n "$HSTS" ]; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}MANQUANT — Risque de downgrade HTTP${NC}"
fi

# Test 3: X-Frame-Options
echo -ne "[3/10] Protection contre le clickjacking..."
XFO=$(curl -sI "https://${SITE#https://}" --max-time 5 2>/dev/null | grep -i "X-Frame-Options")
if [ -n "$XFO" ]; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}MANQUANT — Clickjacking possible${NC}"
fi

# Test 4: X-Content-Type-Options
echo -ne "[4/10] Protection MIME..."
XCTO=$(curl -sI "https://${SITE#https://}" --max-time 5 2>/dev/null | grep -i "X-Content-Type-Options")
if [ -n "$XCTO" ]; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}MANQUANT — Risque de MIME sniffing${NC}"
fi

# Test 5: CSP
echo -ne "[5/10] Content-Security-Policy..."
CSP=$(curl -sI "https://${SITE#https://}" --max-time 5 2>/dev/null | grep -i "Content-Security-Policy")
if [ -n "$CSP" ]; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}MANQUANT — XSS non limité${NC}"
fi

# Test 6: robots.txt
echo -ne "[6/10] Présence robots.txt..."
if curl -sf "https://${SITE#https://}/robots.txt" --max-time 5 >/dev/null 2>&1; then
    echo -e " ${GREEN}OK${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${YELLOW}ABSENT (optionnel)${NC}"
fi

# Test 7: Panneau admin exposé
echo -ne "[7/10] Vérification panneaux d'administration..."
ADMIN=0
for path in /admin /wp-admin /administrator /backoffice; do
    CODE=$(curl -so /dev/null -w "%{http_code}" "https://${SITE#https://}${path}" --max-time 3 2>/dev/null)
    if [ "$CODE" = "200" ] || [ "$CODE" = "403" ]; then
        ADMIN=$((ADMIN + 1))
    fi
done
if [ "$ADMIN" -eq 0 ]; then
    echo -e " ${GREEN}OK (aucun panneau exposé)${NC}"
    SCORE=$((SCORE + 1))
else
    echo -e " ${RED}⚠ $ADMIN panneau(x) accessible(s)${NC}"
fi

# Test 8: Version CMS exposée
echo -ne "[8/10] Divulgation d'informations..."
BODY=$(curl -s "https://${SITE#https://}" --max-time 5 2>/dev/null)
if echo "$BODY" | grep -qi "wp-content"; then
    echo -e " ${YELLOW}WordPress détecté${NC}"
elif echo "$BODY" | grep -qi "magento\|mage "; then
    echo -e " ${YELLOW}Magento détecté${NC}"
elif echo "$BODY" | grep -qi "prestashop"; then
    echo -e " ${YELLOW}PrestaShop détecté${NC}"
else
    echo -e " ${GREEN}CMS non identifiable${NC}"
    SCORE=$((SCORE + 1))
fi

# Test 9: SSL
echo -ne "[9/10] Vérification SSL..."
DOMAIN="${SITE#https://}"
if echo | openssl s_client -connect "${DOMAIN}:443" -servername "$DOMAIN" 2>/dev/null | grep -q "BEGIN CERTIFICATE"; then
    EXPIRY=$(echo | openssl s_client -connect "${DOMAIN}:443" -servername "$DOMAIN" 2>/dev/null | openssl x509 -noout -enddate 2>/dev/null | cut -d= -f2)
    if [ -n "$EXPIRY" ]; then
        echo -e " ${GREEN}Certificat valide — expire: $EXPIRY${NC}"
        SCORE=$((SCORE + 1))
    else
        echo -e " ${YELLOW}Certificat présent mais date indéterminée${NC}"
    fi
else
    echo -e " ${RED}Problème de certificat SSL${NC}"
fi

# Test 10: Contact
echo -ne "[10/10] Email de contact exposé sur la page..."
EMAILS=$(curl -s "https://${SITE#https://}" --max-time 5 2>/dev/null | grep -oE '[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' | sort -u)
if [ -n "$EMAILS" ]; then
    FOUND=$(echo "$EMAILS" | tr '\n' ' ')
    echo -e " ${YELLOW}Email(s) trouvé(s): $FOUND${NC}"
else
    echo -e " ${GREEN}Aucun email exposé${NC}"
    SCORE=$((SCORE + 1))
fi

# Score final
echo ""
echo -e "${CYAN}═══════════════════════════════════════${NC}"
echo -e "${CYAN}  SCORE DE SÉCURITÉ: ${SCORE}/${TOTAL}${NC}"

if [ "$SCORE" -ge 8 ]; then
    echo -e "${GREEN}  ✅ Bonne posture de sécurité${NC}"
elif [ "$SCORE" -ge 5 ]; then
    echo -e "${YELLOW}  ⚠ Posture moyenne — améliorations nécessaires${NC}"
else
    echo -e "${RED}  ❌ Posture critique — action immédiate requise${NC}"
fi
echo -e "${CYAN}═══════════════════════════════════════${NC}"
echo ""
echo -e "Un rapport détaillé peut être généré par Eclipse."
echo -e "Contact: eclipse@shadow.net (transmission chiffrée)"
