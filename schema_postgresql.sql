-- =====================================================
-- SCHÉMA SQL / MCD - Table diabetes_clean
-- Tâche 3 : Personne 3 - Stockage PostgreSQL
-- =====================================================

-- Base de données : airflow
-- Table : diabetes_clean
-- Description : Table contenant le dataset nettoyé et normalisé pour l'analyse du diabète

-- =====================================================
-- CRÉATION DE LA TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS diabetes_clean (
    -- Colonnes du dataset (22 colonnes)
    Diabetes_binary      DOUBLE PRECISION NOT NULL,  -- Variable cible (0 = non-diabétique, 1 = diabétique)
    HighBP               DOUBLE PRECISION,           -- Hypertension artérielle (0/1)
    HighChol             DOUBLE PRECISION,           -- Cholestérol élevé (0/1)
    CholCheck            DOUBLE PRECISION,           -- Vérification du cholestérol (0/1)
    BMI                  DOUBLE PRECISION,           -- Indice de masse corporelle (normalisé)
    Smoker               DOUBLE PRECISION,           -- Fumeur (0/1)
    Stroke               DOUBLE PRECISION,           -- AVC (0/1)
    HeartDiseaseorAttack DOUBLE PRECISION,           -- Maladie cardiaque ou attaque (0/1)
    PhysActivity         DOUBLE PRECISION,           -- Activité physique (0/1)
    Fruits               DOUBLE PRECISION,           -- Consommation de fruits (0/1)
    Veggies              DOUBLE PRECISION,           -- Consommation de légumes (0/1)
    HvyAlcoholConsump    DOUBLE PRECISION,           -- Consommation excessive d'alcool (0/1)
    AnyHealthcare        DOUBLE PRECISION,           -- Accès aux soins de santé (0/1)
    NoDocbcCost          DOUBLE PRECISION,           -- Pas de médecin à cause du coût (0/1)
    GenHlth              DOUBLE PRECISION,           -- Santé générale (normalisé)
    MentHlth             DOUBLE PRECISION,           -- Santé mentale (normalisé)
    PhysHlth             DOUBLE PRECISION,           -- Santé physique (normalisé)
    DiffWalk             DOUBLE PRECISION,           -- Difficulté à marcher (0/1)
    Sex                  DOUBLE PRECISION,           -- Sexe (0/1)
    Age                  DOUBLE PRECISION,           -- Âge (normalisé)
    Education            DOUBLE PRECISION,           -- Niveau d'éducation (normalisé)
    Income               DOUBLE PRECISION            -- Revenu (normalisé)
);

-- =====================================================
-- COMMENTAIRES SUR LES COLONNES
-- =====================================================

COMMENT ON TABLE diabetes_clean IS 'Dataset nettoyé et normalisé pour l''analyse prédictive du diabète';
COMMENT ON COLUMN diabetes_clean.Diabetes_binary IS 'Variable cible : 0 = non-diabétique, 1 = diabétique';
COMMENT ON COLUMN diabetes_clean.BMI IS 'Indice de masse corporelle (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.GenHlth IS 'Santé générale (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.MentHlth IS 'Santé mentale (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.PhysHlth IS 'Santé physique (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.Age IS 'Âge (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.Education IS 'Niveau d''éducation (normalisé avec StandardScaler)';
COMMENT ON COLUMN diabetes_clean.Income IS 'Revenu (normalisé avec StandardScaler)';

-- =====================================================
-- INDEX (optionnel, pour améliorer les performances)
-- =====================================================

-- Index sur la variable cible pour les requêtes de classification
CREATE INDEX IF NOT EXISTS idx_diabetes_binary ON diabetes_clean(Diabetes_binary);

-- =====================================================
-- STATISTIQUES
-- =====================================================

-- Nombre de lignes attendu : ~229,474
-- Nombre de colonnes : 22
-- Toutes les colonnes sont de type DOUBLE PRECISION (valeurs normalisées)
-- Toutes les valeurs sont normalisées avec StandardScaler (moyenne=0, écart-type=1)
-- Aucune valeur NULL (traitement des NA effectué dans T2)

-- =====================================================
-- NOTES TECHNIQUES
-- =====================================================

-- 1. Toutes les colonnes sont normalisées (sauf Diabetes_binary qui est la variable cible)
-- 2. Les valeurs binaires (0/1) sont stockées en DOUBLE PRECISION pour cohérence
-- 3. Pas de clé primaire auto-incrémentée car le dataset est déjà complet
-- 4. Les données sont insérées par lots de 10,000 lignes pour optimiser les performances
