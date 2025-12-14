"""
T3 - Chargement du Dataset Nettoyé dans PostgreSQL
Tâches 8-11 : Personne 3
"""
import pandas as pd
import os
import psycopg2
from sqlalchemy import create_engine, text

AIRFLOW_HOME = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
CLEAN_FILE = os.path.join(AIRFLOW_HOME, "dags", "data", "diabetes_clean.csv")

# Configuration PostgreSQL
POSTGRES_USER = "airflow"
POSTGRES_PASSWORD = "1234"
POSTGRES_HOST = "postgres"
POSTGRES_PORT = "5432"
POSTGRES_DB = "airflow"
TABLE_NAME = "diabetes_clean"

def create_table_schema(engine):
    """
    Créer le schéma SQL de la table
    """
    print("\n[Schéma SQL] Création de la structure de la table...")
    
    # Lire le dataset pour obtenir les types de colonnes
    df_sample = pd.read_csv(CLEAN_FILE, nrows=10)
    
    # Créer le schéma SQL
    create_table_sql = f"""
    CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
        id SERIAL PRIMARY KEY,
    """
    
    # Ajouter les colonnes avec leurs types
    for col in df_sample.columns:
        # Déterminer le type SQL approprié
        dtype = df_sample[col].dtype
        
        if pd.api.types.is_integer_dtype(dtype):
            sql_type = "INTEGER"
        elif pd.api.types.is_float_dtype(dtype):
            sql_type = "DOUBLE PRECISION"
        elif pd.api.types.is_bool_dtype(dtype):
            sql_type = "BOOLEAN"
        else:
            sql_type = "TEXT"
        
        create_table_sql += f"\n        {col} {sql_type},"
    
    # Enlever la dernière virgule et fermer
    create_table_sql = create_table_sql.rstrip(',') + "\n    );"
    
    print("   Schéma SQL créé:")
    print(create_table_sql[:500] + "..." if len(create_table_sql) > 500 else create_table_sql)
    
    return create_table_sql

def load_to_postgres():
    """
    T3 - Chargement dans PostgreSQL :
    1. Créer le schéma SQL
    2. Créer la table PostgreSQL
    3. Insérer le dataset nettoyé
    """
    print("=" * 60)
    print("T3 - CHARGEMENT DANS POSTGRESQL")
    print("=" * 60)
    
    # Vérifier que le fichier nettoyé existe
    if not os.path.exists(CLEAN_FILE):
        raise FileNotFoundError(f"Le fichier nettoyé n'existe pas: {CLEAN_FILE}\n"
                              f"Veuillez d'abord exécuter T2 (transform_clean.py)")
    
    # 1. Charger le dataset nettoyé
    print("\n[1/4] Chargement du dataset nettoyé...")
    df = pd.read_csv(CLEAN_FILE)
    print(f"   Shape: {df.shape[0]} lignes, {df.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(df.columns[:5].tolist())}..." if len(df.columns) > 5 else f"   Colonnes: {', '.join(df.columns.tolist())}")
    
    # 2. Créer la connexion à PostgreSQL
    print("\n[2/4] Connexion à PostgreSQL...")
    connection_string = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    engine = create_engine(connection_string)
    
    try:
        # Tester la connexion
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
            print(f"   ✅ Connecté à PostgreSQL")
            print(f"   Base de données: {POSTGRES_DB}")
            print(f"   Host: {POSTGRES_HOST}:{POSTGRES_PORT}")
    except Exception as e:
        raise ConnectionError(f"Impossible de se connecter à PostgreSQL: {e}")
    
    # 3. Créer le schéma SQL et la table
    print("\n[3/4] Création du schéma SQL et de la table PostgreSQL...")
    
    # Générer le schéma SQL
    schema_sql = create_table_schema(engine)
    print(f"\n   📋 Schéma SQL généré pour la table '{TABLE_NAME}'")
    
    # Créer la table avec pandas (utilise le schéma automatiquement)
    # Si la table existe, on la remplace
    # Utiliser engine directement pour to_sql (compatible SQLAlchemy 1.4 et 2.0)
    df.to_sql(
        name=TABLE_NAME,
        con=engine,
        if_exists='replace',  # 'replace' = supprime et recrée, 'append' = ajoute, 'fail' = erreur si existe
        index=False,
        method='multi',  # Insertion par lots pour plus de rapidité
        chunksize=10000  # Insérer par lots de 10000 lignes
    )
    
    print(f"   ✅ Table '{TABLE_NAME}' créée avec succès")
    print(f"   📊 Schéma : {len(df.columns)} colonnes, toutes en DOUBLE PRECISION")
    
    # Afficher le schéma créé
    with engine.connect() as conn:
        result = conn.execute(text(f"""
            SELECT column_name, data_type, character_maximum_length
            FROM information_schema.columns
            WHERE table_name = '{TABLE_NAME}'
            ORDER BY ordinal_position;
        """))
        
        print(f"\n   Structure de la table '{TABLE_NAME}':")
        print("   " + "-" * 50)
        for row in result:
            col_name, data_type, max_length = row
            length_info = f"({max_length})" if max_length else ""
            print(f"   - {col_name:30s} {data_type}{length_info}")
    
    # 4. Vérifier l'insertion
    print("\n[4/4] Vérification de l'insertion...")
    
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT COUNT(*) FROM {TABLE_NAME};"))
        count = result.scalar()
        
        print(f"   Nombre de lignes dans la table: {count:,}")
        print(f"   Nombre de lignes dans le dataset: {len(df):,}")
        
        if count == len(df):
            print("   ✅ Toutes les lignes ont été insérées avec succès")
        else:
            print(f"   ⚠️  Attention: {len(df) - count} lignes manquantes")
        
        # Afficher un échantillon
        result = conn.execute(text(f"SELECT * FROM {TABLE_NAME} LIMIT 5;"))
        print(f"\n   Échantillon des données (5 premières lignes):")
        print("   " + "-" * 50)
        for row in result:
            # Convertir Row en dict pour affichage
            row_dict = dict(row._mapping) if hasattr(row, '_mapping') else dict(row)
            print(f"   {row_dict}")
    
    # Résumé
    print("\n" + "=" * 60)
    print("RÉSUMÉ DU CHARGEMENT")
    print("=" * 60)
    print(f"   Table créée: {TABLE_NAME}")
    print(f"   Lignes insérées: {count:,}")
    print(f"   Colonnes: {len(df.columns)}")
    print(f"   Base de données: {POSTGRES_DB}")
    print("=" * 60)
    print("✅ T3 - Chargement dans PostgreSQL terminé avec succès !")
    print("=" * 60)
    
    # Instructions pour vérifier dans PostgreSQL
    print("\n💡 Pour vérifier dans PostgreSQL:")
    print(f"   docker-compose exec postgres psql -U airflow -d airflow")
    print(f"   SELECT COUNT(*) FROM {TABLE_NAME};")
    print(f"   SELECT * FROM {TABLE_NAME} LIMIT 10;")

if __name__ == "__main__":
    load_to_postgres()
