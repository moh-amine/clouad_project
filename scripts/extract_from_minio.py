import boto3
import os

AIRFLOW_HOME = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
LOCAL_DATA_DIR = os.path.join(AIRFLOW_HOME, "dags", "data")
LOCAL_FILE_PATH = os.path.join(LOCAL_DATA_DIR, "diabetes.csv.csv")

def extract_dataset():
    client = boto3.client(
        "s3",
        endpoint_url="http://minio:9000",
        aws_access_key_id="admin",
        aws_secret_access_key="admin123"
    )
    
    BUCKET_NAME = "datasets"  # ✅ Nom exact du bucket (cohérent avec upload)
    FILE_NAME_IN_MINIO = "diabetes.csv.csv"

    os.makedirs(LOCAL_DATA_DIR, exist_ok=True)

    try:
        client.download_file(
            Bucket=BUCKET_NAME,
            Key=FILE_NAME_IN_MINIO,
            Filename=LOCAL_FILE_PATH
        )
        print(f"Dataset '{FILE_NAME_IN_MINIO}' téléchargé vers {LOCAL_FILE_PATH}")
        
    except Exception as e:
        print(f"🛑 Erreur Fatale lors du téléchargement MinIO : {e}")
        raise e

if __name__ == "__main__":
    extract_dataset()
