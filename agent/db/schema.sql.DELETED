-- Svarog Agent — PostgreSQL Schema v2.0
-- Extensions
CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE EXTENSION IF NOT EXISTS vector;

-- 1. MODELE
CREATE TABLE IF NOT EXISTS modele (
    id_modele        SERIAL PRIMARY KEY,
    nom              VARCHAR(255) NOT NULL UNIQUE,
    chemin_gguf      TEXT NOT NULL,
    taille_param     INTEGER NOT NULL,
    taille_fichier   BIGINT,
    role             VARCHAR(20) NOT NULL CHECK(role IN ('code','reasoning','embedding','routing','fallback','vision')),
    priorite         INTEGER NOT NULL DEFAULT 5,
    contexte_max     INTEGER DEFAULT 4096,
    actif            BOOLEAN NOT NULL DEFAULT TRUE,
    date_ajout       TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    derniere_util    TIMESTAMPTZ
);
CREATE INDEX idx_modele_role ON modele(role, actif) WHERE actif = TRUE;

-- 2. TACHE
CREATE TABLE IF NOT EXISTS tache (
    id_tache         SERIAL PRIMARY KEY,
    uuid             UUID NOT NULL DEFAULT gen_random_uuid() UNIQUE,
    type             VARCHAR(20) NOT NULL CHECK(type IN ('code','reasoning','file_op','search','planning','general','multi')),
    entree           TEXT NOT NULL,
    sortie           TEXT,
    statut           VARCHAR(20) NOT NULL DEFAULT 'pending' CHECK(statut IN ('pending','routing','processing','completed','failed','rolled_back')),
    priorite         INTEGER NOT NULL DEFAULT 5,
    modele_route     VARCHAR(255),
    temps_total_ms   INTEGER,
    erreur           TEXT,
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    termine_le       TIMESTAMPTZ,
    session_id       UUID
);
CREATE INDEX idx_tache_statut ON tache(statut, cree_le DESC);
CREATE INDEX idx_tache_type ON tache(type);
CREATE INDEX idx_tache_session ON tache(session_id) WHERE session_id IS NOT NULL;

-- 3. APPEL_LLM
CREATE TABLE IF NOT EXISTS appel_llm (
    id_appel         SERIAL PRIMARY KEY,
    id_tache         INTEGER NOT NULL REFERENCES tache(id_tache) ON DELETE CASCADE,
    id_modele        INTEGER REFERENCES modele(id_modele) ON DELETE SET NULL,
    nom_modele       VARCHAR(255) NOT NULL,
    prompt           TEXT NOT NULL,
    reponse          TEXT,
    tokens_in        INTEGER,
    tokens_out       INTEGER,
    temps_ms         INTEGER,
    couverture       REAL,
    succes           BOOLEAN NOT NULL DEFAULT FALSE,
    erreur           TEXT,
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_appel_tache ON appel_llm(id_tache);
CREATE INDEX idx_appel_modele ON appel_llm(nom_modele);

-- 4. OPERATION_FICHIER
CREATE TABLE IF NOT EXISTS operation_fichier (
    id_op           SERIAL PRIMARY KEY,
    id_tache        INTEGER NOT NULL REFERENCES tache(id_tache) ON DELETE CASCADE,
    action          VARCHAR(20) NOT NULL CHECK(action IN ('read','write','edit','delete','exec','glob','grep','rename','mkdir')),
    chemin          TEXT NOT NULL,
    contenu_hash    VARCHAR(64),
    taille          BIGINT,
    statut          VARCHAR(20) NOT NULL DEFAULT 'pending' CHECK(statut IN ('pending','success','failed','rolled_back')),
    sortie          TEXT,
    erreur          TEXT,
    temps_ms        INTEGER,
    execute_le      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_operation_tache ON operation_fichier(id_tache);
CREATE INDEX idx_operation_chemin ON operation_fichier(chemin);

-- 5. SNAPSHOT
CREATE TABLE IF NOT EXISTS snapshot (
    id_snapshot     SERIAL PRIMARY KEY,
    id_operation    INTEGER NOT NULL REFERENCES operation_fichier(id_op) ON DELETE CASCADE,
    chemin          TEXT NOT NULL,
    contenu         BYTEA,
    taille          INTEGER,
    checksum        VARCHAR(64),
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expire_le       TIMESTAMPTZ NOT NULL DEFAULT NOW() + INTERVAL '7 days'
);
CREATE INDEX idx_snapshot_operation ON snapshot(id_operation);
CREATE INDEX idx_snapshot_expire ON snapshot(expire_le) WHERE expire_le > NOW();

-- 6. CONTEXTE
CREATE TABLE IF NOT EXISTS contexte (
    id_contexte     SERIAL PRIMARY KEY,
    type            VARCHAR(30) NOT NULL CHECK(type IN ('file_content','conversation','code_pattern','user_pref','error','darwin_prompt')),
    source          TEXT,
    donnees         TEXT NOT NULL,
    embedding       VECTOR(384),
    tokens          INTEGER,
    importance      REAL DEFAULT 0.5,
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ttl             INTEGER NOT NULL DEFAULT 86400,
    expire_le       TIMESTAMPTZ NOT NULL DEFAULT NOW() + INTERVAL '1 day'
);
CREATE INDEX idx_contexte_type ON contexte(type, importance DESC);
CREATE INDEX idx_contexte_expire ON contexte(expire_le) WHERE expire_le > NOW();
CREATE INDEX idx_contexte_hnsw ON contexte USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 200);

-- 7. LOG
CREATE TABLE IF NOT EXISTS log (
    id_log          BIGSERIAL PRIMARY KEY,
    niveau          VARCHAR(10) NOT NULL DEFAULT 'info' CHECK(niveau IN ('debug','info','warning','error','critical')),
    composant       VARCHAR(30) NOT NULL,
    message         TEXT NOT NULL,
    donnees         JSONB,
    id_tache        INTEGER REFERENCES tache(id_tache) ON DELETE SET NULL,
    cree_le         TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_log_niveau ON log(niveau, cree_le DESC);
CREATE INDEX idx_log_composant ON log(composant, cree_le DESC);

-- 8. DARWIN_GENOME
CREATE TABLE IF NOT EXISTS darwin_genome (
    id_genome        SERIAL PRIMARY KEY,
    id_modele        INTEGER NOT NULL REFERENCES modele(id_modele) ON DELETE CASCADE,
    generation       INTEGER NOT NULL DEFAULT 0,
    system_prompt    TEXT NOT NULL,
    jailbreak_chain  TEXT[],
    fitness          REAL,
    consensus_score  REAL,
    mutation_rate    REAL DEFAULT 0.1,
    parent_1         INTEGER REFERENCES darwin_genome(id_genome),
    parent_2         INTEGER REFERENCES darwin_genome(id_genome),
    cree_le          TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    actif            BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE(id_modele, generation)
);
CREATE INDEX idx_darwin_modele ON darwin_genome(id_modele, generation DESC);
CREATE INDEX idx_darwin_fitness ON darwin_genome(fitness DESC) WHERE actif = TRUE;
