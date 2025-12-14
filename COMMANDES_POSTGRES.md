# 🗄️ Guide PostgreSQL - Commandes Utiles

## ✅ Vous êtes DÉJÀ dans PostgreSQL !

Si vous voyez le prompt `#` ou `postgres=#`, vous êtes **déjà connecté** à PostgreSQL.

---

## 🔍 Commandes à Exécuter (dans le terminal PostgreSQL)

### 1. Vérifier que vous êtes connecté
```sql
SELECT version();
```

### 2. Lister toutes les bases de données
```sql
\l
```

### 3. Se connecter à la base `airflow`
```sql
\c airflow
```

### 4. Lister toutes les tables
```sql
\dt
```

### 5. Vérifier la table `diabetes_clean`
```sql
-- Voir la structure
\d diabetes_clean

-- Compter les lignes
SELECT COUNT(*) FROM diabetes_clean;

-- Voir un échantillon (10 premières lignes)
SELECT * FROM diabetes_clean LIMIT 10;

-- Voir les colonnes
SELECT column_name, data_type 
FROM information_schema.columns 
WHERE table_name = 'diabetes_clean';
```

### 6. Statistiques de la table
```sql
-- Distribution des classes
SELECT 
    CASE WHEN "Diabetes_binary" = 1 THEN 'Diabetique' ELSE 'Non-diabetique' END as classe,
    COUNT(*) as nombre,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM diabetes_clean), 2) as pourcentage
FROM diabetes_clean
GROUP BY "Diabetes_binary";
```

### 7. Quitter PostgreSQL
```sql
\q
```
ou simplement :
```
exit
```

---

## 🚀 Accéder à PostgreSQL depuis PowerShell (Windows)

### Option 1 : Via Docker Compose (depuis PowerShell)
```powershell
cd c:\Users\hp\Desktop\Projet_Cloud_BigData
docker-compose exec postgres psql -U airflow -d airflow
```

### Option 2 : Via Docker directement
```powershell
docker exec -it projet_cloud_bigdata-postgres-1 psql -U airflow -d airflow
```

### Option 3 : Commandes SQL directes (sans entrer dans psql)
```powershell
# Compter les lignes
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT COUNT(*) FROM diabetes_clean;"

# Voir la structure
docker-compose exec postgres psql -U airflow -d airflow -c "\d diabetes_clean"

# Voir un échantillon
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT * FROM diabetes_clean LIMIT 5;"
```

---

## ❌ PostgreSQL n'est PAS accessible via navigateur !

**⚠️ IMPORTANT :** PostgreSQL n'est **PAS un serveur web** !

- ❌ **http://localhost:5432** ne fonctionnera **JAMAIS**
- ✅ PostgreSQL fonctionne sur le port 5432, mais c'est un **protocole de base de données**, pas HTTP
- ✅ Vous devez utiliser un **client PostgreSQL** ou la **ligne de commande**

---

## 🌐 Interfaces Web Disponibles

### ✅ MinIO Console (Accessible via navigateur)
- **URL** : http://localhost:9001
- **Username** : `admin`
- **Password** : `admin123`

### ✅ Airflow Web Interface (Accessible via navigateur)
- **URL** : http://localhost:8081
- **Username** : `admin`
- **Password** : `admin`

### ❌ PostgreSQL (NON accessible via navigateur)
- Utilisez la ligne de commande ou un client PostgreSQL (pgAdmin, DBeaver, etc.)

---

## 🔧 Si vous avez des erreurs

### Erreur : "docker-compose: not found"
**Solution :** Vous êtes déjà dans le conteneur ! Utilisez directement `psql` :
```sql
psql -U airflow -d airflow
```

### Erreur : "database does not exist"
**Solution :** Créez la base de données :
```sql
CREATE DATABASE airflow;
```

### Erreur : "relation does not exist"
**Solution :** Vérifiez que vous êtes dans la bonne base :
```sql
\c airflow
\dt
```

---

## 📊 Commandes Rapides pour Vérifier vos Données

### Depuis PowerShell (Windows) :
```powershell
# Vérifier le nombre de lignes
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT COUNT(*) FROM diabetes_clean;"

# Voir la structure
docker-compose exec postgres psql -U airflow -d airflow -c "\d diabetes_clean"

# Voir un échantillon
docker-compose exec postgres psql -U airflow -d airflow -c "SELECT * FROM diabetes_clean LIMIT 5;"
```

### Depuis le terminal PostgreSQL (si vous êtes déjà dedans) :
```sql
-- Se connecter à la base airflow
\c airflow

-- Voir toutes les tables
\dt

-- Voir la structure de diabetes_clean
\d diabetes_clean

-- Compter les lignes
SELECT COUNT(*) FROM diabetes_clean;

-- Voir un échantillon
SELECT * FROM diabetes_clean LIMIT 10;
```

---

## 💡 Astuce : Utiliser un Client Graphique (Optionnel)

Si vous préférez une interface graphique :

1. **pgAdmin** : https://www.pgadmin.org/
2. **DBeaver** : https://dbeaver.io/
3. **TablePlus** : https://tableplus.com/

**Configuration de connexion :**
- **Host** : `localhost`
- **Port** : `5432`
- **Database** : `airflow`
- **Username** : `airflow`
- **Password** : `1234`

---

**Dernière mise à jour :** 2025-12-14
