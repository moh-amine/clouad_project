# 🚀 Projet Cloud & Big Data - Pipeline ETL avec Airflow

## 📋 Description du Projet

Pipeline ETL complet pour l'analyse prédictive du diabète utilisant :
- **MinIO** : Stockage objet (compatible S3)
- **Apache Airflow** : Orchestration des workflows
- **PostgreSQL** : Base de données relationnelle
- **Machine Learning** : Modèles prédictifs

## 🏗️ Architecture

```
MinIO (Stockage) → Airflow (Orchestration) → PostgreSQL (Base de données) → ML Model
```

## 📦 Services Docker

- **PostgreSQL** : Port 5432
- **MinIO** : Ports 9000 (API), 9001 (Console)
- **Airflow Webserver** : Port 8081
- **Airflow Scheduler** : Service en arrière-plan

## 🚀 Démarrage Rapide

### 1. Démarrer les services
```bash
docker-compose up -d
```

### 2. Accéder aux interfaces
- **Airflow** : http://localhost:8081 (admin/admin)
- **MinIO** : http://localhost:9001 (admin/admin123)

### 3. Exécuter le pipeline
Dans Airflow, activez et déclenchez le DAG `project5_dag`

## 📁 Structure du Projet

```
Projet_Cloud_BigData/
├── dags/                    # DAGs Airflow
│   ├── project5_dag.py     # DAG principal
│   └── data/               # Datasets
├── scripts/                 # Scripts Python
│   ├── extract_from_minio.py    # T1: Extraction
│   ├── transform_clean.py       # T2: Nettoyage
│   └── load_to_postgres.py      # T3: Chargement PostgreSQL
├── docker-compose.yml       # Configuration Docker
├── schema_postgresql.sql    # Schéma SQL
└── MCD_SCHEMA.md           # Documentation MCD
```

## 🎯 Tâches du Pipeline

- **T1** : Extraction du dataset depuis MinIO
- **T2** : Nettoyage et normalisation (StandardScaler)
- **T3** : Chargement dans PostgreSQL
- **T4** : Entraînement du modèle ML

## 📊 Dataset

- **Nom** : Diabetes Dataset
- **Lignes** : ~229,474
- **Colonnes** : 22
- **Variable cible** : `Diabetes_binary`

## 🛠️ Technologies

- Python 3.12
- Apache Airflow 2.9.0
- PostgreSQL 15
- MinIO (S3-compatible)
- Docker & Docker Compose
- Pandas, Scikit-learn, SQLAlchemy

## 📝 Documentation

Voir les fichiers de documentation dans le projet :
- `MCD_SCHEMA.md` : Schéma de la base de données
- `COMMANDES_POSTGRES.md` : Guide PostgreSQL
- `VERIFICATION_TACHES.md` : Checklist des tâches

## 👥 Auteurs

Projet réalisé dans le cadre d'un cours Cloud & Big Data

## 📄 Licence

Ce projet est à des fins éducatives.
