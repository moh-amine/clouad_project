import sys
sys.path.append('/opt/airflow/scripts')  # Pour trouver les scripts

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta
from extract_from_minio import extract_dataset
from transform_clean import transform_and_clean
from load_to_postgres import load_to_postgres

default_args = {
    'owner': 'personne3',
    'start_date': datetime(2025, 12, 11),
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

dag = DAG(
    'project5_dag',
    default_args=default_args,
    schedule_interval='@once',
    description='Pipeline ETL: Extraction MinIO -> Nettoyage -> PostgreSQL -> ML Model',
    catchup=False,
    tags=['project5', 'etl', 'ml']
)

# T1 - Extraction depuis MinIO
T1_extract = PythonOperator(
    task_id='T1_extract',
    python_callable=extract_dataset,
    dag=dag
)

# T2 - Nettoyage et Transformation
T2_transform = PythonOperator(
    task_id='T2_transform',
    python_callable=transform_and_clean,
    dag=dag
)

# T3 - Chargement dans PostgreSQL
T3_load = PythonOperator(
    task_id='T3_load',
    python_callable=load_to_postgres,
    dag=dag
)

# T4 - Modèle ML (placeholder - sera implémenté par Personne 4)
T4_train = EmptyOperator(
    task_id='T4_train',
    dag=dag
)

# Définir les dépendances : T1 -> T2 -> T3 -> T4
T1_extract >> T2_transform >> T3_load >> T4_train
