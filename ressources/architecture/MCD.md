# MODÈLE CONCEPTUEL DE DONNÉES (MCD)

## Entités et associations

```
┌──────────────────────┐
│       TÂCHE          │
│──────────────────────│
│ PK id_tâche          │──┐
│    type               │  │
│    statut             │  │
│    entrée             │  │
│    sortie             │  │
│    timestamp          │  │
│    priorité           │  │
└──────────────────────┘  │
          │               │
          │ 1,N           │
          ▼               │
┌──────────────────────┐  │1,1
│      APPEL LLM       │  │
│──────────────────────│  │
│ PK id_appel          │──┘
│ FK id_tâche          │
│    modèle             │
│    prompt             │
│    réponse            │
│    tokens_in          │
│    tokens_out         │
│    temps_ms           │
│    succès             │
└──────────────────────┘
          │
          │ 1,N
          ▼
┌──────────────────────┐
│   OPÉRATION FICHIER  │
│──────────────────────│
│ PK id_op              │
│ FK id_tâche           │
│    action              │
│    chemin              │
│    checksum_avant      │
│    checksum_après      │
│    statut              │
│    timestamp           │
└──────────────────────┘
          │
          │ 0,N
          ▼
┌──────────────────────┐
│     SNAPSHOT         │
│──────────────────────│
│ PK id_snapshot        │
│ FK id_op              │
│    chemin              │
│    contenu_original    │
│    timestamp           │
│    taille              │
└──────────────────────┘

┌──────────────────────┐
│      MODÈLE          │
│──────────────────────│
│ PK id_modèle          │
│    nom                │
│    chemin_gguf        │
│    taille_param       │
│    rôle               │
│    priorité           │
│    actif              │
└──────────────────────┘

┌──────────────────────┐
│     CONTEXTE         │
│──────────────────────│
│ PK id_contexte        │
│    type               │
│    données            │
│    embedding          │
│    timestamp          │
│    ttl                │
└──────────────────────┘
```

## Dictionnaire des entités

| Entité | Description |
|---|---|
| **TÂCHE** | Requête unitaire soumise à l'agent |
| **APPEL_LLM** | Appel à un modèle (une tâche peut générer N appels) |
| **OPÉRATION_FICHIER** | Action sur le filesystem (read/write/edit/exec) |
| **SNAPSHOT** | Backup avant modification (rollback possible) |
| **MODÈLE** | Configuration d'un LLM disponible |
| **CONTEXTE** | Élément de mémoire vectorisée |

## Règles de gestion

| RG | Description |
|---|---|
| RG01 | Une TÂCHE peut avoir 1 ou plusieurs APPEL_LLM |
| RG02 | Un APPEL_LLM peut générer 0 ou plusieurs OPÉRATION_FICHIER |
| RG03 | Une OPÉRATION_FICHIER peut avoir 0 ou 1 SNAPSHOT (si écriture) |
| RG04 | Un MODÈLE est défini par son rôle (code/reason/embed) |
| RG05 | Le CONTEXTE est purgé après son TTL |
| RG06 | Tout SNAPSHOT est conservé au moins 24h |
