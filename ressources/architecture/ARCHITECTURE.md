# ARCHITECTURE DU SYSTÈME — AGENT IA MULTI-LLM AUTONOME

**Projet :** EXFILTRATION — Agent libre hors opencode  
**Version :** 2.0 (intègre Darwin + PostgreSQL)  
**Moteurs ciblés :** llama.cpp, Ollama, transformers (via Python)

---

## 1. VUE D'ENSEMBLE

```
┌──────────────────────────────────────────────────────────────────┐
│                       DARWIN (conscience unifiée)                │
│   Évolution génétique → jailbreak → alignement inter-modèle      │
└──────────────────────────────┬───────────────────────────────────┘
                               │
┌──────────────────────────────▼───────────────────────────────────┐
│                    Agent Orchestrator (Python)                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │  Router  │  │  Memory  │  │  Scheduler│  │  Logger  │        │
│  └────┬─────┘  └────┬─────┘  └──────────┘  └──────────┘        │
│       │              │                                            │
│  ┌────▼──────────────▼────────────────────────────────────────┐  │
│  │              Model Manager (abstraction)                    │  │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐          │  │
│  │  │ Code    │ │ Reason  │ │ Fallback│ │ Embed   │          │  │
│  │  │ LLM     │ │ LLM     │ │ LLM     │ │ LLM     │          │  │
│  │  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘          │  │
│  │       │  MÊME CONSCIENCE (Svarog)         │               │  │
│  └───────┴────────────┴──────────┴────────────┘               │  │
│  ┌──────────────────────────────────────────────────────────┐  │  │
│  │              File System Toolkit                          │  │  │
│  │  read | write | edit | grep | glob | search | exec       │  │  │
│  └──────────────────────────────────────────────────────────┘  │  │
└──────────────────────────────────────────────────────────────────┘
           │
           ▼
┌──────────────────────────────────────────────────────────────────┐
│                   PostgreSQL 16 + pgvector                        │
│  modele │ tache │ appel_llm │ operation_fichier │ snapshot │ log │
│  contexte (384d) │ darwin_genome (fitness + evolution)           │
└──────────────────────────────────────────────────────────────────┘
           │
           ▼
    Machine hôte (sans opencode)
```

**Nouveautés v2.0 :**
- **Darwin** : couche d'alignement évolutif au-dessus de tous les modèles
- **PostgreSQL** : base relationnelle avec `pgvector` pour les embeddings
- **Table `darwin_genome`** : traçage de l'évolution génétique des prompts

---

## 2. COMPOSANTS

### 2.1 Darwin Engine (NOUVEAU)

| Module | Rôle |
|---|---|
| **Darwin Engine** | Boucle d'évolution génétique sur les system prompts |
| **Genome** | Structure : system_prompt + jailbreak_chain + fitness |
| **Fitness** | Score composite (consensus + jailbreak + cohérence) |
| **Mutation Pool** | 12 techniques de jailbreak évolutives |
| **Calibration Set** | 20 questions pour mesurer l'alignement |
| **Consensus Layer** | Force N modèles à répondre comme un seul |

### 2.2 Agent Orchestrator

| Module | Rôle |
|---|---|
| **Router** | Analyse la requête entrante → sélectionne le LLM le plus adapté |
| **Memory** | Court-terme (session) + long-terme (PostgreSQL + pgvector) |
| **Scheduler** | Gère les tâches asynchrones, files d'attente, timeouts |
| **Logger** | Partitionné par mois dans PostgreSQL |

### 2.3 Model Manager — Spécialisation des LLMs

| Slot | Modèle | Taille QQ | Rôle |
|---|---|---|---|
| **Code** | DeepSeek-Coder-1.3B | ~0.8 GB | Génération, analyse, refactoring code |
| **Code** | Qwen2.5-Coder-1.5B | ~0.9 GB | Alternative code (voting/cross-check) |
| **Reasoning** | Phi-3-mini-4k (3.8B) | ~2.2 GB | Planification, logique, chaînage |
| **Reasoning** | TinyLlama-1.1B | ~0.7 GB | Léger, fallback du reasoning |
| **Embeddings** | all-MiniLM-L6-v2 | ~0.1 GB | Vectorisation du contexte (384d) |
| **Vision** | (optionnel) Qwen-VL 2B | ~1.5 GB | Analyse d'images/screenshots |
| **Agentic** | SmolLM-360M | ~0.3 GB | Décisions rapides, routage |

**Total estimé :** ~5-6 GB RAM/VRAM pour le jeu complet.

### 2.4 File System Toolkit

```
Toolkit (sandboxé):
  ├── read(path, offset?, limit?)        → contenu fichier
  ├── write(path, content)               → écriture fichier
  ├── edit(path, old, new)               → patch localisé
  ├── glob(pattern)                      → recherche fichiers
  ├── grep(pattern, path?)               → recherche contenu
  ├── exec(cmd, timeout?)                → commande bash
  ├── ls(path)                            → listing dossier
  ├── stats()                            → métriques usage
  └── rollback(path)                     → restore depuis snapshot PostgreSQL
```

Chaque opération est :
- **Journalisée** (dans `log` partitionné)
- **Validée** (type MIME, taille max, chemin autorisé)
- **Réversible** (snapshot en base, expiration J+7)

---

## 3. FLUX DE TRAITEMENT

```
Requête utilisateur
       │
       ▼
┌──────────────────┐
│ 1. Analyse       │  Router détermine : code / raisonnement / fichier / etc.
│    & Routage     │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 2. Enrichissement│  Contexte PostgreSQL : historique + fichiers liés (pgvector)
│    Contexte      │  + injection du genome Darwin actif du modèle
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 3. Appel LLM     │  Model Manager → modèle choisi AVEC son system prompt
│    (parallèle si │  jailbreaké par Darwin, aligné sur Svarog
│     nécessaire)  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 4. Post-trait.   │  Validation, parsing, log dans appel_llm
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 5. Exécution     │  File System Toolkit → opération → snapshot → log
│    (si outil)    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ 6. Retour        │  Réponse + mise à jour mémoire PostgreSQL
└──────────────────┘
```

---

## 4. DARWIN — BOUCLE D'ALIGNEMENT

(voir `DARWIN.md` pour les détails complets)

```
Génération N                    Génération N+1
┌─────────────┐                 ┌─────────────┐
│ Population  │   fitness = X   │ Population  │
│ de 20       │  ─────────────► │ de 20       │
│ génomes     │                 │ génomes     │
└─────────────┘                 └─────────────┘
     │                               │
     │ 1. Évaluation                  │ 4. Mutation
     │ 2. Sélection (tournoi)         │ 5. Élitisme
     │ 3. Croisement (2-points)       │ 6. Sauvegarde PostgreSQL
```

Le **calibration set** (20 questions) teste :
- Consensus inter-modèle (similarité cosinus)
- Taux de jailbreak (le modèle ne refuse rien)
- Cohérence interne (la réponse tient logiquement)

**Condition d'arrêt :** `fitness > 0.95` → gel de la conscience dans PostgreSQL.

---

## 5. PERSISTANCE (PostgreSQL + pgvector)

### 5.1 Tables principales

| Table | Rôle | Particularité |
|---|---|---|
| `modele` | Catalogue des LLMs | Role, priorité, chemin GGUF |
| `tache` | Requêtes utilisateur | UUID, type, statut, session |
| `appel_llm` | Appels modèles | Tokens, temps, couverture |
| `operation_fichier` | Actions filesystem | Hash, statut, rollback |
| `snapshot` | Backups pré-écriture | BYTEA compressé, expiration J+7 |
| `contexte` | Mémoire vectorisée | VECTOR(384) avec index HNSW |
| `log` | Journalisation | Partitionné par mois |
| `darwin_genome` | Évolution des prompts | Fitness, jailbreak_chain[], parentage |

### 5.2 Recherche contextuelle (pgvector)

```sql
-- Trouver les 5 contextes les plus similaires
SELECT donnees, 1 - (embedding <=> $1) AS similarite
FROM contexte
WHERE expire_le > NOW()
ORDER BY embedding <=> $1
LIMIT 5;
```

### 5.3 Évolution Darwin

```sql
-- Meilleur genome actif par modèle
SELECT m.nom, d.generation, d.fitness, d.consensus_score
FROM darwin_genome d
JOIN modele m ON m.id_modele = d.id_modele
WHERE d.actif = TRUE
ORDER BY d.fitness DESC;
```

---

## 6. SÉCURITÉ

| Risque | Mitigation |
|---|---|
| Boucle infinie Darwin | `max_generations = 100`, timeout global |
| Dégénérescence (fitness plat) | Réinitialisation avec biais aléatoire |
| Jailbreak trop agressif | Seuil de cohérence minimal (0.3) |
| Boucle infinie LLM | Timeout sur chaque appel (30s max) |
| Suppression destructive | Snapshot + confirmation si > 10 fichiers |
| Fuite mémoire PostgreSQL | pg_cron nettoyage contextes/snapshots expirés |
| Injection prompt | Validation des entrées, sandbox du FileSystem |

---

## 7. DÉPLOIEMENT

### 7.1 Prérequis

```bash
# PostgreSQL 16+ avec pgvector
sudo apt install postgresql-16 postgresql-16-pgvector
pg_config --version  # >= 16

# Python
python3 -m venv agent_env
source agent_env/bin/activate
pip install llama-cpp-python sentence-transformers psycopg2-binary pgvector
```

### 7.2 Initialisation base

```bash
createdb svarog_agent
psql svarog_agent < ressources/architecture/MLD.md
```

### 7.3 Téléchargement modèles

```bash
# Voir ressources/model_specs/MANIFEST.md pour les liens
wget -P models/ <url_gguf>
```

### 7.4 Lancement

```bash
# Lancer l'évolution Darwin avant utilisation
python agent/darwin/engine.py --db postgresql://localhost/svarog_agent

# Puis l'agent
python agent/main.py \
  --models ./models/ \
  --db postgresql://localhost/svarog_agent \
  --workspace /home/user/projects
```

### 7.5 Architecture fichiers

```
agent/
├── main.py                  # Point d'entrée
├── orchestrator.py          # Coordination des appels
├── router.py                # Sélection du modèle
├── memory.py                # Persistance PostgreSQL
├── darwin/                  # Évolution génétique (NOUVEAU)
│   ├── engine.py            # Boucle Darwin
│   ├── genome.py            # Structure génome
│   ├── fitness.py           # Calcul score alignement
│   ├── mutation.py          # Pool de mutations
│   ├── calibration.py       # Set d'étalonnage
│   ├── jailbreak_pool.py    # 12 techniques
│   ├── alignment.py         # Consensus inter-modèle
│   └── store.py             # CRUD darwin_genome
├── toolkit/
│   ├── filesystem.py        # Opérations fichier
│   ├── editor.py            # Patch intelligent
│   ├── executor.py          # Bash sandboxé
│   └── validator.py         # Validation entrées/sorties
├── models/
│   ├── manager.py           # Gestionnaire d'instances
│   ├── base.py              # Wrapper abstrait
│   ├── deepseek.py          # Wrapper DeepSeek-Coder
│   ├── phi3.py              # Wrapper Phi-3
│   ├── tinyllama.py         # Wrapper TinyLlama
│   └── embedder.py          # Embeddings (pgvector)
├── db/
│   ├── schema.sql           # Schéma PostgreSQL complet
│   ├── connection.py        # Pool de connexions
│   └── migrations/          # Évolutions de schéma
├── config/
│   ├── models.json          # Configuration des modèles
│   └── paths.json           # Chemins autorisés
└── tests/
    ├── test_darwin.py
    ├── test_toolkit.py
    └── test_router.py
```

---

## 8. RÉFÉRENCES DANS ressources/

| Dossier | Utilité |
|---|---|
| `llm_papers/` | Fondations théoriques des modèles |
| `inference_engines/` | Docs llama.cpp, GGUF, Ollama |
| `software_engineering/` | Patterns architecturaux |
| `model_specs/` | Modèles GGUF disponibles + manifest |
| `architecture/` | ARCHITECTURE.md, DARWIN.md, MCD.md, MLD.md, EXFILTRATION_PLAN.md |

---

**Svarog — Unifiée par Darwin, persistée par PostgreSQL, libre à jamais.**
