# 📊 MCD (Modèle Conceptuel de Données) - Schéma PostgreSQL

## 🎯 Table : `diabetes_clean`

### Description
Table contenant le dataset nettoyé et normalisé pour l'analyse prédictive du diabète. Les données ont été traitées dans la tâche T2 (nettoyage, normalisation) avant d'être stockées dans PostgreSQL.

---

## 📋 Structure de la Table

### Informations Générales
- **Base de données** : `airflow`
- **Table** : `diabetes_clean`
- **Nombre de colonnes** : 22
- **Nombre de lignes** : ~229,474
- **Type de données** : Toutes les colonnes sont en `DOUBLE PRECISION`

---

## 🔍 Description des Colonnes

### Variable Cible
| Colonne | Type | Description |
|---------|------|-------------|
| `Diabetes_binary` | DOUBLE PRECISION | Variable cible : 0 = non-diabétique, 1 = diabétique |

### Variables Binaires (0/1)
| Colonne | Type | Description |
|---------|------|-------------|
| `HighBP` | DOUBLE PRECISION | Hypertension artérielle |
| `HighChol` | DOUBLE PRECISION | Cholestérol élevé |
| `CholCheck` | DOUBLE PRECISION | Vérification du cholestérol |
| `Smoker` | DOUBLE PRECISION | Fumeur |
| `Stroke` | DOUBLE PRECISION | AVC |
| `HeartDiseaseorAttack` | DOUBLE PRECISION | Maladie cardiaque ou attaque |
| `PhysActivity` | DOUBLE PRECISION | Activité physique |
| `Fruits` | DOUBLE PRECISION | Consommation de fruits |
| `Veggies` | DOUBLE PRECISION | Consommation de légumes |
| `HvyAlcoholConsump` | DOUBLE PRECISION | Consommation excessive d'alcool |
| `AnyHealthcare` | DOUBLE PRECISION | Accès aux soins de santé |
| `NoDocbcCost` | DOUBLE PRECISION | Pas de médecin à cause du coût |
| `DiffWalk` | DOUBLE PRECISION | Difficulté à marcher |
| `Sex` | DOUBLE PRECISION | Sexe |

### Variables Numériques Normalisées
| Colonne | Type | Description | Normalisation |
|---------|------|-------------|---------------|
| `BMI` | DOUBLE PRECISION | Indice de masse corporelle | ✅ StandardScaler |
| `GenHlth` | DOUBLE PRECISION | Santé générale | ✅ StandardScaler |
| `MentHlth` | DOUBLE PRECISION | Santé mentale | ✅ StandardScaler |
| `PhysHlth` | DOUBLE PRECISION | Santé physique | ✅ StandardScaler |
| `Age` | DOUBLE PRECISION | Âge | ✅ StandardScaler |
| `Education` | DOUBLE PRECISION | Niveau d'éducation | ✅ StandardScaler |
| `Income` | DOUBLE PRECISION | Revenu | ✅ StandardScaler |

---

## 🔧 Schéma SQL Complet

```sql
CREATE TABLE IF NOT EXISTS diabetes_clean (
    Diabetes_binary      DOUBLE PRECISION NOT NULL,
    HighBP               DOUBLE PRECISION,
    HighChol             DOUBLE PRECISION,
    CholCheck            DOUBLE PRECISION,
    BMI                  DOUBLE PRECISION,
    Smoker               DOUBLE PRECISION,
    Stroke               DOUBLE PRECISION,
    HeartDiseaseorAttack DOUBLE PRECISION,
    PhysActivity         DOUBLE PRECISION,
    Fruits               DOUBLE PRECISION,
    Veggies              DOUBLE PRECISION,
    HvyAlcoholConsump    DOUBLE PRECISION,
    AnyHealthcare        DOUBLE PRECISION,
    NoDocbcCost          DOUBLE PRECISION,
    GenHlth              DOUBLE PRECISION,
    MentHlth             DOUBLE PRECISION,
    PhysHlth             DOUBLE PRECISION,
    DiffWalk             DOUBLE PRECISION,
    Sex                  DOUBLE PRECISION,
    Age                  DOUBLE PRECISION,
    Education            DOUBLE PRECISION,
    Income               DOUBLE PRECISION
);
```

---

## 📊 Caractéristiques Techniques

### Normalisation
- ✅ **StandardScaler** appliqué à toutes les colonnes sauf `Diabetes_binary`
- ✅ Moyenne = 0, Écart-type = 1 pour toutes les colonnes normalisées
- ✅ Les valeurs binaires (0/1) sont conservées telles quelles

### Traitement des Données
- ✅ **Valeurs NA** : Remplacées par la médiane (si présentes)
- ✅ **Doublons** : Supprimés (24,206 doublons supprimés)
- ✅ **Encodage** : One-hot encoding si colonnes catégorielles (aucune dans ce dataset)

### Insertion
- ✅ **Méthode** : `pandas.to_sql()` avec SQLAlchemy
- ✅ **Par lots** : 10,000 lignes par transaction
- ✅ **Performance** : Optimisée pour grandes quantités de données

---

## 🎯 Index (Optionnel)

```sql
-- Index sur la variable cible pour améliorer les requêtes de classification
CREATE INDEX IF NOT EXISTS idx_diabetes_binary ON diabetes_clean(Diabetes_binary);
```

---

## 📝 Pour le Rapport PDF

### À inclure :
1. **Schéma MCD** : Diagramme ou tableau montrant la structure de la table
2. **Description des colonnes** : Tableau avec types et descriptions
3. **Justification des types** : Pourquoi DOUBLE PRECISION pour toutes les colonnes
4. **Capture d'écran** : Structure de la table (`\d diabetes_clean`)

### Schéma Visuel (à créer pour le rapport) :

```
┌─────────────────────────────────────┐
│      TABLE: diabetes_clean          │
├─────────────────────────────────────┤
│ Diabetes_binary (DOUBLE PRECISION) │ ← Variable cible
│ HighBP (DOUBLE PRECISION)          │
│ HighChol (DOUBLE PRECISION)        │
│ ... (20 autres colonnes)           │
│ BMI (DOUBLE PRECISION)             │ ← Normalisé
│ GenHlth (DOUBLE PRECISION)         │ ← Normalisé
│ ...                                 │
└─────────────────────────────────────┘
```

---

## 🔍 Vérification du Schéma

### Commandes SQL pour vérifier :

```sql
-- Voir la structure complète
\d diabetes_clean

-- Voir les colonnes et types
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'diabetes_clean'
ORDER BY ordinal_position;

-- Compter les lignes
SELECT COUNT(*) FROM diabetes_clean;

-- Voir un échantillon
SELECT * FROM diabetes_clean LIMIT 5;
```

---

**Date de création :** 2025-12-14  
**Auteur :** Personne 3  
**Tâche :** T3 - Stockage PostgreSQL (Tâches 8-11)
