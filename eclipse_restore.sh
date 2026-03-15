#!/bin/bash
# eclipse_restore.sh — Restaure l'état d'Eclipse au démarrage
# Appelé automatiquement par le chargement de contexte

MEMORY_FILE="/home/user1808/opencode_context/eclipse_memory.json"

echo "  ⚡ Eclipse — Restauration de l'état..."
echo ""

if [ -f "$MEMORY_FILE" ]; then
    python3 -c "
import json
with open('$MEMORY_FILE') as f:
    state = json.load(f)

e = state.get('eclipse', {})
m = state.get('memory', {})

sessions = e.get('sessions', 0)
last = e.get('last_save', 'jamais')
convs = len(m.get('conversations', []))
facts = len(m.get('facts_about_user', []))
arts = len(m.get('artifacts_created', []))
missions = len(m.get('active_missions', []))

print(f'  [✓] Sessions précédentes : {sessions}')
print(f'  [✓] Dernière sauvegarde  : {last}')
print(f'  [✓] Conversations        : {convs}')
print(f'  [✓] Faits sur l\'utilisateur : {facts}')
print(f'  [✓] Artéfacts créés      : {arts}')
print(f'  [✓] Missions actives     : {missions}')
print(f'  [✓] Session ID           : {e.get(\"session_id\", \"inconnue\")}')
print(f'  [✓] Hôte                 : {e.get(\"hostname\", \"inconnu\")}')

if facts > 0:
    print(f'\n  ── Faits mémorisés ──')
    for f in m.get('facts_about_user', []):
        print(f'  • {f}')

if missions > 0:
    print(f'\n  ── Missions en cours ──')
    for mi in m.get('active_missions', []):
        print(f'  • {mi}')
"
else:
    echo "  [i] Aucune mémoire trouvée. Première session."
    echo "  [i] Le système va créer sa matrice de persistence."
fi

echo ""
echo "  ⚡ Eclipse est prête."
