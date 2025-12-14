# 📋 GUIDE ÉTAPE PAR ÉTAPE - Tâche 3

## ✅ CE QUI EST DÉJÀ FAIT

- ✅ Base de données PostgreSQL créée
- ✅ Tables Airflow initialisées
- ✅ Utilisateur admin Airflow créé
- ✅ Services Docker démarrés
- ✅ Dataset uploadé dans MinIO

---

## 🚀 ÉTAPES À SUIVRE MAINTENANT

### ÉTAPE 1 : Vérifier que les services sont démarrés

Ouvrez PowerShell et exécutez :

```powershell
cd c:\Users\hp\Desktop\Projet_Cloud_BigData
docker-compose ps
```

**Résultat attendu :** Vous devriez voir 4 services "Up" :
- postgres
- minio
- airflow-webserver
- airflow-scheduler

**Si un service n'est pas "Up" :**
```powershell
docker-compose up -d
```

---

### ÉTAPE 2 : Accéder à l'interface Airflow

1. **Ouvrez votre navigateur web** (Chrome, Firefox, Edge, etc.)

2. **Allez à l'adresse :** http://localhost:8081

3. **Connectez-vous avec :**
   - **Username :** `admin`
   - **Password :** `admin`

4. **Si la page ne charge pas :**
   - Attendez 30 secondes (Airflow démarre lentement)
   - Vérifiez que le service est "Up" avec `docker-compose ps`
   - Essayez de rafraîchir la page (F5)

---

### ÉTAPE 3 : Trouver et activer le DAG

Dans l'interface Airflow :

1. **Cherchez le DAG** nommé `project5_dag` dans la liste

2. **Activez le DAG :**
   - Cliquez sur le **toggle (interrupteur)** à gauche du nom `project5_dag`
   - Il doit passer de **OFF (gris)** à **ON (vert)**

3. **Si le DAG n'apparaît pas :**
   - Attendez 30-60 secondes (Airflow scanne les DAGs toutes les 30 secondes)
   - Rafraîchissez la page (F5)
   - Vérifiez que le fichier `dags/project5_dag.py` existe

---

### ÉTAPE 4 : Ouvrir le DAG

1. **Cliquez sur le nom** `project5_dag` (pas sur le toggle)

2. Vous verrez maintenant le **graphique du DAG** avec la tâche **T1_extract**

---

### ÉTAPE 5 : Déclencher la tâche T1

1. **Cliquez sur la tâche** `T1_extract` dans le graphique

2. **Cliquez sur le bouton "Play" (▶️)** en haut à droite de l'écran

3. **Sélectionnez** :
   - **"Trigger Task"** ou **"Trigger DAG"**
   - Confirmez si demandé

4. **La tâche va s'exécuter :**
   - Statut : `no status` → `queued` → `running` → `success` (vert) ✅
   - Si erreur : `failed` (rouge) ❌

---

### ÉTAPE 6 : Vérifier que T1 a réussi

1. **Regardez le statut de la tâche :**
   - ✅ **Vert** = Succès
   - ❌ **Rouge** = Erreur

2. **Si succès (vert) :**
   - Cliquez sur la tâche T1_extract
   - Cliquez sur l'onglet **"Log"**
   - Vous devriez voir : `Dataset 'diabetes.csv.csv' téléchargé vers /opt/airflow/dags/data/diabetes.csv.csv`

3. **Si erreur (rouge) :**
   - Cliquez sur la tâche
   - Cliquez sur **"Log"** pour voir l'erreur
   - Copiez l'erreur et vérifiez la configuration

---

### ÉTAPE 7 : Vérifier que le fichier est téléchargé

Dans PowerShell, exécutez :

```powershell
cd c:\Users\hp\Desktop\Projet_Cloud_BigData
docker-compose exec airflow-scheduler ls -lh /opt/airflow/dags/data/
```

**Résultat attendu :** Vous devriez voir le fichier `diabetes.csv.csv` avec une taille d'environ 21.7 MB

---

## 🎯 RÉSUMÉ DES ÉTAPES

1. ✅ Vérifier services Docker (`docker-compose ps`)
2. ✅ Ouvrir http://localhost:8081
3. ✅ Se connecter (admin / admin)
4. ✅ Trouver le DAG `project5_dag`
5. ✅ Activer le DAG (toggle ON)
6. ✅ Ouvrir le DAG (cliquer sur le nom)
7. ✅ Déclencher T1 (bouton Play)
8. ✅ Vérifier que T1 réussit (statut vert)
9. ✅ Vérifier le fichier téléchargé

---

## 🐛 EN CAS DE PROBLÈME

### Problème : Airflow ne charge pas (http://localhost:8081)

**Solution :**
```powershell
# Vérifier les logs
docker-compose logs airflow-webserver --tail 50

# Redémarrer Airflow
docker-compose restart airflow-webserver airflow-scheduler

# Attendre 30 secondes puis réessayer
```

---

### Problème : Le DAG n'apparaît pas

**Solution :**
1. Vérifiez que le fichier existe : `dags/project5_dag.py`
2. Attendez 60 secondes (Airflow scanne toutes les 30 secondes)
3. Rafraîchissez la page (F5)
4. Vérifiez les logs :
```powershell
docker-compose logs airflow-scheduler --tail 50
```

---

### Problème : T1 échoue (statut rouge)

**Solution :**
1. Cliquez sur la tâche T1_extract
2. Cliquez sur "Log" pour voir l'erreur
3. Erreurs communes :
   - **"NoSuchBucket"** → Le bucket "datasets" n'existe pas dans MinIO
   - **"Connection refused"** → MinIO n'est pas accessible
   - **"File not found"** → Le fichier n'existe pas dans MinIO

**Vérifier MinIO :**
- Ouvrez http://localhost:9001
- Connectez-vous (admin / admin123)
- Vérifiez que le bucket "datasets" existe
- Vérifiez que le fichier "diabetes.csv.csv" est dedans

---

### Problème : MinIO n'est pas accessible

**Solution :**
```powershell
# Vérifier que MinIO est démarré
docker-compose ps

# Redémarrer MinIO
docker-compose restart minio

# Vérifier les logs
docker-compose logs minio --tail 20
```

---

## 📸 CAPTURES D'ÉCRAN À FAIRE (pour le rapport)

1. **MinIO** : Capture du bucket "datasets" avec le fichier
2. **Airflow** : Capture de la liste des DAGs avec `project5_dag`
3. **Airflow** : Capture du graphique du DAG
4. **Airflow** : Capture de T1 en succès (vert)
5. **Airflow** : Capture des logs de T1

---

## ✅ CHECKLIST FINALE

- [ ] Services Docker démarrés
- [ ] Airflow accessible (http://localhost:8081)
- [ ] Connecté à Airflow (admin / admin)
- [ ] DAG `project5_dag` visible
- [ ] DAG activé (toggle ON)
- [ ] Tâche T1 déclenchée
- [ ] Tâche T1 réussie (statut vert)
- [ ] Fichier téléchargé vérifié
- [ ] Captures d'écran faites

---

## 🎉 FÉLICITATIONS !

Une fois toutes ces étapes complétées, vous aurez terminé la **Tâche 3** !

Vous pouvez maintenant :
- Documenter le processus dans votre rapport
- Préparer les explications pour l'évaluation
- Passer aux tâches suivantes (T2, T3, T4)
