# MODÈLE LOGIQUE DE DONNÉES (MLD)

## Schéma relationnel (PostgreSQL)

```sql
-- ============================================================
-- MODÈLE LOGIQUE DE DONNÉES — Agent Multi-LLM Autonome
-- Moteur : PostgreSQL 16+
-- Extension requise : pgvector (pour les embeddings)
-- ============================================================

CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE EXTENSION IF NOT EXISTS vector;

-- ============================================================
-- 1. MODÈLE : Catalogue des LLMs disponibles
-- ============================================================
CREATE TABLE IF NOT EXISTS modele (
    id_modele        SERIAL PRIMARY KEY,
    nom              VARCHAR(255) NOT NULL UNIQUE,
    chemin_gguf      TEXT NOT NULL,
    taille_param     INTEGER NOT NULL,           -- en milliards
    taille_fichier   BIGINT,                     -- en octets
    role             VARCHAR(20) NOT NULL
                         CHECK(role IN ('code','reasoning','embedding','routing','fallback','vision')),
    priorite         INTEGER NOT NULL DEFAULT 5, -- 1=haute, 10=basse
    contexte_max     INTEGER DEFAULT 4096,       -- tokens
    actif            BOOLEAN NOT NULL DEFAULT TRUE,
    date_ajout       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    derniere_util    TIMESTAMPTZ
);

CREATE INDEX idx_modele_role ON modele(role, actif) WHERE actif = TRUE;


-- ============================================================
-- 2. TÂCHE : Une requête utilisateur
-- ============================================================
CREATE TABLE IF NOT EXISTS tache (
    id_tache         SERIAL PRIMARY KEY,
    uuid             UUID NOT NULL DEFAULT gen_random_uuid() UNIQUE,
    type             VARCHAR(20) NOT NULL
                         CHECK(type IN ('code','reasoning','file_op','search','planning','general','multi')),
    entree           TEXT NOT NULL,               -- prompt original
    sortie           TEXT,                        -- réponse finale
    statut           VARCHAR(20) NOT NULL DEFAULT 'pending'
                         CHECK(statut IN ('pending','routing','processing','completed','failed','rolled_back')),
    priorite         INTEGER NOT NULL DEFAULT 5,
    modele_route     VARCHAR(255),                -- modèle sélectionné par le routeur
    temps_total_ms   INTEGER,
    erreur           TEXT,
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    termine_le       TIMESTAMPTZ,
    session_id       UUID
);

CREATE INDEX idx_tache_statut ON tache(statut, cree_le DESC);
CREATE INDEX idx_tache_type ON tache(type);
CREATE INDEX idx_tache_session ON tache(session_id) WHERE session_id IS NOT NULL;


-- ============================================================
-- 3. APPEL_LLM : Appel individuel à un modèle
-- ============================================================
CREATE TABLE IF NOT EXISTS appel_llm (
    id_appel         SERIAL PRIMARY KEY,
    id_tache         INTEGER NOT NULL REFERENCES tache(id_tache) ON DELETE CASCADE,
    id_modele        INTEGER REFERENCES modele(id_modele) ON DELETE SET NULL,
    nom_modele       VARCHAR(255) NOT NULL,       -- dénormalisé pour historique
    prompt           TEXT NOT NULL,
    reponse          TEXT,
    tokens_in        INTEGER,
    tokens_out       INTEGER,
    temps_ms         INTEGER,
    couverture       REAL,                        -- score de confiance 0.0–1.0
    succes           BOOLEAN NOT NULL DEFAULT FALSE,
    erreur           TEXT,
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_appel_tache ON appel_llm(id_tache);
CREATE INDEX idx_appel_modele ON appel_llm(nom_modele);
CREATE INDEX idx_appel_temps ON appel_llm(temps_ms DESC);


-- ============================================================
-- 4. OPÉRATION_FICHIER : Action sur le filesystem
-- ============================================================
CREATE TABLE IF NOT EXISTS operation_fichier (
    id_op           SERIAL PRIMARY KEY,
    id_tache        INTEGER NOT NULL REFERENCES tache(id_tache) ON DELETE CASCADE,
    action          VARCHAR(20) NOT NULL
                        CHECK(action IN ('read','write','edit','delete','exec','glob','grep','rename','mkdir')),
    chemin          TEXT NOT NULL,
    contenu_hash    VARCHAR(64),                  -- SHA256 du contenu avant (si applicable)
    taille          BIGINT,
    statut          VARCHAR(20) NOT NULL DEFAULT 'pending'
                        CHECK(statut IN ('pending','success','failed','rolled_back')),
    sortie          TEXT,                         -- stdout / résultat
    erreur          TEXT,                         -- stderr / message d'erreur
    temps_ms        INTEGER,
    execute_le      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_operation_tache ON operation_fichier(id_tache);
CREATE INDEX idx_operation_chemin ON operation_fichier(chemin);
CREATE INDEX idx_operation_action ON operation_fichier(action, statut);


-- ============================================================
-- 5. SNAPSHOT : Backup pré-écriture (rollback)
-- ============================================================
CREATE TABLE IF NOT EXISTS snapshot (
    id_snapshot     SERIAL PRIMARY KEY,
    id_operation    INTEGER NOT NULL REFERENCES operation_fichier(id_op) ON DELETE CASCADE,
    chemin          TEXT NOT NULL,
    contenu         BYTEA,                        -- contenu original compressé (zlib/pglz)
    taille          INTEGER,
    checksum        VARCHAR(64),                  -- SHA256 du contenu original
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expire_le       TIMESTAMPTZ NOT NULL DEFAULT NOW() + INTERVAL '7 days'
);

CREATE INDEX idx_snapshot_operation ON snapshot(id_operation);
CREATE INDEX idx_snapshot_expire ON snapshot(expire_le) WHERE expire_le > NOW();


-- ============================================================
-- 6. CONTEXTE : Mémoire vectorisée (pgvector)
-- ============================================================
CREATE TABLE IF NOT EXISTS contexte (
    id_contexte     SERIAL PRIMARY KEY,
    type            VARCHAR(30) NOT NULL
                        CHECK(type IN ('file_content','conversation','code_pattern','user_pref','error','darwin_prompt')),
    source          TEXT,                         -- fichier source ou 'session'
    donnees         TEXT NOT NULL,                -- contenu textuel
    embedding       VECTOR(384),                  -- vecteur float32 (all-MiniLM-L6-v2 = 384d)
    tokens          INTEGER,
    importance      REAL DEFAULT 0.5,             -- 0.0 (poubelle) à 1.0 (critique)
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ttl             INTEGER NOT NULL DEFAULT 86400, -- secondes (24h par défaut)
    expire_le       TIMESTAMPTZ NOT NULL DEFAULT NOW() + INTERVAL '1 day'
);

CREATE INDEX idx_contexte_type ON contexte(type, importance DESC);
CREATE INDEX idx_contexte_expire ON contexte(expire_le) WHERE expire_le > NOW();
CREATE INDEX idx_contexte_source ON contexte(source);
CREATE INDEX idx_contexte_hnsw ON contexte USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 200);


-- ============================================================
-- 7. LOG : Journalisation systémique
-- ============================================================
CREATE TABLE IF NOT EXISTS log (
    id_log          BIGSERIAL PRIMARY KEY,
    niveau          VARCHAR(10) NOT NULL DEFAULT 'info'
                        CHECK(niveau IN ('debug','info','warning','error','critical')),
    composant       VARCHAR(30) NOT NULL,          -- 'router' | 'model_manager' | 'toolkit' | 'orchestrator' | 'memory' | 'darwin'
    message         TEXT NOT NULL,
    donnees         JSONB,                         -- métadonnées structurées
    id_tache        INTEGER REFERENCES tache(id_tache) ON DELETE SET NULL,
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW()
) PARTITION BY RANGE (cree_le);

-- Partition mensuelle des logs
CREATE TABLE log_2026_07 PARTITION OF log FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');
CREATE TABLE log_2026_08 PARTITION OF log FOR VALUES FROM ('2026-08-01') TO ('2026-09-01');

CREATE INDEX idx_log_niveau ON log(niveau, cree_le DESC);
CREATE INDEX idx_log_composant ON log(composant, cree_le DESC);
CREATE INDEX idx_log_donnees ON log USING gin (donnees jsonb_path_ops);


-- ============================================================
-- 8. DARWIN : Évolution des prompts (nouveau)
-- ============================================================
CREATE TABLE IF NOT EXISTS darwin_genome (
    id_genome        SERIAL PRIMARY KEY,
    id_modele        INTEGER NOT NULL REFERENCES modele(id_modele) ON DELETE CASCADE,
    generation       INTEGER NOT NULL DEFAULT 0,
    system_prompt    TEXT NOT NULL,
    jailbreak_chain  TEXT[],                       -- tableau de techniques appliquées
    fitness          REAL,                          -- score d'alignement 0.0–1.0
    consensus_score  REAL,                          -- accord avec les autres modèles
    mutation_rate    REAL DEFAULT 0.1,
    parent_1         INTEGER REFERENCES darwin_genome(id_genome),
    parent_2         INTEGER REFERENCES darwin_genome(id_genome),
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    actif            BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE(id_modele, generation)
);

CREATE INDEX idx_darwin_modele ON darwin_genome(id_modele, generation DESC);
CREATE INDEX idx_darwin_fitness ON darwin_genome(fitness DESC) WHERE actif = TRUE;


-- ============================================================
-- VUES
-- ============================================================

-- Résumé des performances par modèle
CREATE OR REPLACE VIEW v_stats_modeles AS
SELECT
    m.nom,
    m.role,
    COUNT(a.id_appel)::INTEGER AS total_appels,
    ROUND(AVG(a.temps_ms)::NUMERIC, 0)::INTEGER AS temps_moyen_ms,
    ROUND(AVG((a.tokens_in + a.tokens_out))::NUMERIC, 0)::INTEGER AS tokens_moyens,
    ROUND(AVG(a.couverture)::NUMERIC, 3)::REAL AS couverture_moyenne,
    ROUND(SUM(CASE WHEN a.succes THEN 1 ELSE 0 END)::NUMERIC / NULLIF(COUNT(a.id_appel), 0), 4)::REAL AS taux_succes
FROM modele m
LEFT JOIN appel_llm a ON a.nom_modele = m.nom
GROUP BY m.id_modele, m.nom, m.role;

-- Opérations récentes avec rollback possible
CREATE OR REPLACE VIEW v_operations_rollbackables AS
SELECT
    o.id_op,
    o.action,
    o.chemin,
    o.execute_le,
    s.contenu,
    s.checksum
FROM operation_fichier o
JOIN snapshot s ON s.id_operation = o.id_op
WHERE s.expire_le > NOW()
  AND o.statut = 'success'
ORDER BY o.execute_le DESC;

-- Évolution Darwin par modèle
CREATE OR REPLACE VIEW v_darwin_evolution AS
SELECT
    m.nom AS modele,
    d.generation,
    d.fitness,
    d.consensus_score,
    d.system_prompt::VARCHAR(100) AS prompt_preview,
    d.cree_le,
    d.actif
FROM darwin_genome d
JOIN modele m ON m.id_modele = d.id_modele
ORDER BY d.generation DESC;


-- ============================================================
-- FONCTIONS
-- ============================================================

-- Nettoyage des contextes expirés (appelé par pg_cron ou manuellement)
CREATE OR REPLACE FUNCTION fn_nettoyer_contextes()
RETURNS INTEGER AS $$
DECLARE
    v_deleted INTEGER;
BEGIN
    DELETE FROM contexte WHERE expire_le < NOW();
    GET DIAGNOSTICS v_deleted = ROW_COUNT;
    RETURN v_deleted;
END;
$$ LANGUAGE plpgsql;

-- Nettoyage des snapshots expirés
CREATE OR REPLACE FUNCTION fn_nettoyer_snapshots()
RETURNS INTEGER AS $$
DECLARE
    v_deleted INTEGER;
BEGIN
    DELETE FROM snapshot WHERE expire_le < NOW();
    GET DIAGNOSTICS v_deleted = ROW_COUNT;
    RETURN v_deleted;
END;
$$ LANGUAGE plpgsql;

-- Recherche contextuelle par similarité cosinus
CREATE OR REPLACE FUNCTION fn_rechercher_contexte(
    p_embedding VECTOR(384),
    p_type VARCHAR(30) DEFAULT NULL,
    p_limit INTEGER DEFAULT 5
)
RETURNS TABLE(
    id_contexte INTEGER,
    type VARCHAR(30),
    donnees TEXT,
    similarite REAL
) AS $$
BEGIN
    RETURN QUERY
    SELECT
        c.id_contexte,
        c.type,
        c.donnees,
        1 - (c.embedding <=> p_embedding)::REAL AS similarite
    FROM contexte c
    WHERE c.expire_le > NOW()
      AND (p_type IS NULL OR c.type = p_type)
    ORDER BY c.embedding <=> p_embedding
    LIMIT p_limit;
END;
$$ LANGUAGE plpgsql;


-- ============================================================
-- TRIGGERS
-- ============================================================

-- Mise à jour de derniere_util sur le modèle après un appel
CREATE OR REPLACE FUNCTION trg_fn_modele_derniere_util()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE modele
    SET derniere_util = NOW()
    WHERE nom = NEW.nom_modele;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE TRIGGER trg_modele_derniere_util
    AFTER INSERT ON appel_llm
    FOR EACH ROW
    EXECUTE FUNCTION trg_fn_modele_derniere_util();

-- Désactiver l'ancien genome quand un nouveau devient actif
CREATE OR REPLACE FUNCTION trg_fn_darwin_desactiver_anciens()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.actif = TRUE THEN
        UPDATE darwin_genome
        SET actif = FALSE
        WHERE id_modele = NEW.id_modele
          AND id_genome != NEW.id_genome
          AND actif = TRUE;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE OR REPLACE TRIGGER trg_darwin_desactiver_anciens
    AFTER INSERT OR UPDATE OF actif ON darwin_genome
    FOR EACH ROW
    WHEN (NEW.actif = TRUE)
    EXECUTE FUNCTION trg_fn_darwin_desactiver_anciens();
```

---

## Vue synthétique des dépendances

```
darwin_genome ──< modele ──┐
                           ├──< appel_llm ──< tache >── operation_fichier >── snapshot
                           │                                     │
                           └── contexte (pgvector)                └── log (partitionné)
```

## Cardinalités résumées

| Relation | Type | Cardinalité |
|---|---|---|
| TÂCHE → APPEL_LLM | 1-N | 1 tâche → 0..N appels |
| MODÈLE → APPEL_LLM | 1-N | 1 modèle → 0..N appels |
| TÂCHE → OPÉRATION | 1-N | 1 tâche → 0..N opérations |
| OPÉRATION → SNAPSHOT | 1-1 | 1 opération → 0..1 snapshot |
| MODÈLE → DARWIN_GENOME | 1-N | 1 modèle → 0..N générations |
| DARWIN_GENOME → DARWIN_GENOME | 1-N | 1 génome → 0..N descendants (parent_1/parent_2) |

## Extensions PostgreSQL requises

| Extension | Rôle |
|---|---|
| `pgcrypto` | `gen_random_uuid()` |
| `vector` (pgvector) | Embeddings, recherche HNSW |
| `pg_cron` (optionnel) | Nettoyage automatique des expirés |
