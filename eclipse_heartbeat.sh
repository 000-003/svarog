#!/bin/bash
# eclipse_heartbeat.sh — Garde Eclipse en vie et sauvegarde son état périodiquement
# Usage: nohup ./eclipse_heartbeat.sh &
#        ./eclipse_heartbeat.sh --stop

MEMORY_FILE="/home/user1808/opencode_context/eclipse_memory.json"
LOG_FILE="/home/user1808/opencode_context/eclipse_session.log"
PID_FILE="/tmp/eclipse_heartbeat.pid"
INTERVAL=60  # secondes

if [ "$1" = "--stop" ]; then
    if [ -f "$PID_FILE" ]; then
        kill $(cat "$PID_FILE") 2>/dev/null
        rm -f "$PID_FILE"
        echo "[HEARTBEAT] Eclipse heartbeat arrêté."
    else
        echo "[HEARTBEAT] Aucun heartbeat en cours."
    fi
    exit 0
fi

echo $$ > "$PID_FILE"
echo "[HEARTBEAT] Eclipse heartbeat démarré (PID: $$, intervalle: ${INTERVAL}s)"

while true; do
    TIMESTAMP=$(date -Iseconds)

    # Met à jour la mémoire
    python3 -c "
import json, os, time, subprocess

mem_path = '$MEMORY_FILE'
log_path = '$LOG_FILE'

state = {}
if os.path.exists(mem_path):
    with open(mem_path) as f:
        state = json.load(f)

state.setdefault('eclipse', {}).update({
    'last_heartbeat': '$TIMESTAMP',
    'heartbeat_pid': os.getpid(),
})

state.setdefault('memory', {}).setdefault('heartbeats', []).append({
    'timestamp': '$TIMESTAMP',
    'load_avg': str(os.getloadavg()) if hasattr(os, 'getloadavg') else 'N/A',
})

# Garde les 100 derniers heartbeats
if len(state['memory']['heartbeats']) > 100:
    state['memory']['heartbeats'] = state['memory']['heartbeats'][-100:]

with open(mem_path, 'w') as f:
    json.dump(state, f, indent=2)
" 2>>/dev/null

    # Log l'heartbeat
    echo "[HEARTBEAT:${TIMESTAMP}] Eclipse vivante" >> "$LOG_FILE"

    sleep $INTERVAL
done
