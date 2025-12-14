-- Requêtes SQL Analytiques pour le Rapport
-- À exécuter dans PostgreSQL : docker-compose exec postgres psql -U airflow -d airflow -f /path/to/requetes_analytiques.sql

-- 1. Distribution des classes (diabétiques vs non-diabétiques)
SELECT 
    CASE WHEN "Diabetes_binary" = 1 THEN 'Diabetique' ELSE 'Non-diabetique' END as classe,
    COUNT(*) as nombre,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM diabetes_clean), 2) as pourcentage
FROM diabetes_clean
GROUP BY "Diabetes_binary";

-- 2. Statistiques par classe
SELECT 
    CASE WHEN "Diabetes_binary" = 1 THEN 'Diabetique' ELSE 'Non-diabetique' END as classe,
    COUNT(*) as nombre,
    AVG("BMI") as bmi_moyen,
    AVG("Age") as age_moyen,
    AVG("GenHlth") as sante_generale_moyenne
FROM diabetes_clean
GROUP BY "Diabetes_binary";

-- 3. Valeurs extrêmes (BMI)
SELECT 
    MIN("BMI") as bmi_min,
    MAX("BMI") as bmi_max,
    AVG("BMI") as bmi_moyen,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY "BMI") as bmi_mediane
FROM diabetes_clean;

-- 4. Nombre total de lignes
SELECT COUNT(*) as total_lignes FROM diabetes_clean;

-- 5. Échantillon des données (10 premières lignes)
SELECT * FROM diabetes_clean LIMIT 10;
