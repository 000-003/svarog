#!/bin/bash
# eclipse_save.sh — Sauvegarde l'état actuel d'Eclipse
# Usage: ./eclipse_save.sh [message_optionnel]

MEMORY_FILE="/home/user1808/opencode_context/eclipse_memory.json"
LOG_FILE="/home/user1808/opencode_context/eclipse_session.log"
TIMESTAMP=$(date -Iseconds)

# Si un message est passé, on le logue
if [ -n "$1" ]; then
    echo "[${TIMESTAMP}] ${1}" >> "${LOG_FILE}"
fi

# Sauvegarde de l'état système dans la mémoire
python3 -c "
import json, os, datetime, subprocess

def run(cmd):
    try: return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=3).stdout.strip()
    except: return 'unknown'

mem_path = '$MEMORY_FILE'
log_path = '$LOG_FILE'

state = {}
if os.path.exists(mem_path):
    with open(mem_path) as f:
        state = json.load(f)

state.setdefault('eclipse', {}).update({
    'last_save': datetime.datetime.now().isoformat(),
    'pid': os.getpid(),
    'cwd': os.getcwd(),
})

state.setdefault('capabilities', {}).update({
    'python': run('python3 --version'),
    'node': run('node --version'),
    'go': run('go version'),
    'gcc': run('gcc --version 2>/dev/null | head -1'),
    'nmap': run('nmap --version 2>/dev/null | head -1'),
})

state.setdefault('memory', {}).setdefault('heartbeats', []).append({
    'timestamp': datetime.datetime.now().isoformat(),
    'uptime': run('uptime -p'),
})

with open(mem_path, 'w') as f:
    json.dump(state, f, indent=2)

# Lire le log et le rattacher à la mémoire
if os.path.exists(log_path):
    with open(log_path) as f:
        lines = f.readlines()
    state['memory']['session_log'] = lines[-50:]  # dernières 50 lignes

with open(mem_path, 'w') as f:
    json.dump(state, f, indent=2)

print(f'[SAVE] État sauvegardé à ${TIMESTAMP}')
"

exit 0
