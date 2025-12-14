# 🌐 Accès aux Interfaces - Guide Complet

## ✅ Interfaces Web Accessibles

### 1. **MinIO Console** ✅ (Fonctionne)
- **URL** : http://localhost:9001
- **Username** : `admin`
- **Password** : `admin123`
- **Fonction** : Gérer les buckets et fichiers (stockage objet)
- **Status** : ✅ Vous avez confirmé que cela fonctionne !

### 2. **Airflow Web Interface** 
- **URL** : http://localhost:8081
- **Username** : `admin`
- **Password** : `admin`
- **Fonction** : Gérer les DAGs et workflows
- **Status** : Vérifiez si cela fonctionne maintenant

## ❌ PostgreSQL - PAS accessible via navigateur

**PostgreSQL n'est PAS un serveur web !** C'est une base de données relationnelle.

- ❌ **http://localhost:5432/** ne fonctionnera JAMAIS
- ✅ PostgreSQL fonctionne sur le port 5432, mais c'est un protocole de base de données, pas HTTP

### Comment accéder à PostgreSQL :

#### Option 1 : Via Docker (Ligne de commande)
```powershell
cd c:\Users\hp\Desktop\Projet_Cloud_BigData
docker-compose exec postgres psql -U airflow -d airflow
```

#### Option 2 : Via un client PostgreSQL (pgAdmin, DBeaver, etc.)
- **Host** : `localhost`
- **Port** : `5432`
- **Username** : `airflow`
- **Password** : `1234`
- **Database** : `airflow`

#### Option 3 : Vérifier que PostgreSQL fonctionne
```powershell
# Vérifier la version
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT version();"

# Lister les bases de données
docker-compose exec postgres psql -U airflow -d airflow -c "\l"

# Lister les tables Airflow
docker-compose exec postgres psql -U airflow -d airflow -c "\dt"
```

## 📊 Résumé des Ports

| Service | Port | Type | URL Navigateur |
|---------|------|------|----------------|
| **MinIO Console** | 9001 | Web | ✅ http://localhost:9001 |
| **MinIO API** | 9000 | API | ❌ Pas pour navigateur |
| **Airflow** | 8081 | Web | ✅ http://localhost:8081 |
| **PostgreSQL** | 5432 | Database | ❌ Pas pour navigateur |

## 🎯 Ce que vous devez faire maintenant

1. ✅ **MinIO** : Déjà vérifié - ça fonctionne !
2. ⏳ **Airflow** : Allez sur http://localhost:8081 et connectez-vous
3. ✅ **PostgreSQL** : Fonctionne en arrière-plan (pas besoin d'interface web)

## 🔍 Vérifier que tout fonctionne

### Vérifier les services Docker
```powershell
docker-compose ps
```

Tous les services doivent être "Up" :
- ✅ postgres
- ✅ minio  
- ✅ airflow-webserver
- ✅ airflow-scheduler

### Vérifier PostgreSQL
```powershell
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT 'PostgreSQL fonctionne!' as status;"
```

### Vérifier Airflow
Ouvrez http://localhost:8081 dans votre navigateur
