from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime

# Définition du DAG
with DAG(
    dag_id="project5_dag",
    schedule_interval="@daily",
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=["project5"]
):

    # Tâches vides (placeholders)
    T1 = EmptyOperator(task_id="task1")
    T2 = EmptyOperator(task_id="task2")
    T3 = EmptyOperator(task_id="task3")
    T4 = EmptyOperator(task_id="task4")

    # Dépendances
    T1 >> T2 >> T3 >> T4


