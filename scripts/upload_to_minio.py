import boto3
import os

def upload_dataset_to_minio():
    """
    Tâche 3-4: Upload du dataset dans MinIO (bucket "datasets")
    """
    # Configuration MinIO (utilise localhost si exécuté localement, minio si dans Docker)
    import socket
    try:
        socket.gethostbyname('minio')
        endpoint = "http://minio:9000"  # Dans Docker
    except socket.gaierror:
        endpoint = "http://localhost:9000"  # Local
    
    # Configuration MinIO
    client = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id="admin",
        aws_secret_access_key="admin123"
    )
    
    BUCKET_NAME = "datasets"
    FILE_NAME = "diabetes.csv.csv"
    
    # Essayer plusieurs chemins possibles
    possible_paths = [
        os.path.join("dags", "data", FILE_NAME),  # Local
        os.path.join("scripts", FILE_NAME),  # Alternative local
        os.path.join(os.environ.get("AIRFLOW_HOME", "/opt/airflow"), "dags", "data", FILE_NAME)  # Airflow
    ]
    
    LOCAL_FILE_PATH = None
    for path in possible_paths:
        if os.path.exists(path):
            LOCAL_FILE_PATH = path
            break
    
    if not LOCAL_FILE_PATH:
        raise FileNotFoundError(f"Le fichier {FILE_NAME} n'a pas ete trouve dans: {possible_paths}")
    
    try:
        # Créer le bucket s'il n'existe pas
        try:
            client.head_bucket(Bucket=BUCKET_NAME)
            print(f"[OK] Bucket '{BUCKET_NAME}' existe deja")
        except client.exceptions.ClientError:
            # Le bucket n'existe pas, on le crée
            client.create_bucket(Bucket=BUCKET_NAME)
            print(f"[OK] Bucket '{BUCKET_NAME}' cree avec succes")
        
        # Upload du fichier
        print(f"[UPLOAD] Upload du dataset '{FILE_NAME}' vers MinIO...")
        print(f"        Source: {LOCAL_FILE_PATH}")
        client.upload_file(
            Filename=LOCAL_FILE_PATH,
            Bucket=BUCKET_NAME,
            Key=FILE_NAME
        )
        
        # Vérifier l'upload
        response = client.head_object(Bucket=BUCKET_NAME, Key=FILE_NAME)
        file_size = response['ContentLength']
        print(f"[OK] Upload termine avec succes !")
        print(f"     Bucket: {BUCKET_NAME}")
        print(f"     Fichier: {FILE_NAME}")
        print(f"     Taille: {file_size / (1024*1024):.2f} MB")
        
    except Exception as e:
        print(f"[ERREUR] Erreur lors de l'upload vers MinIO : {e}")
        raise e

if __name__ == "__main__":
    upload_dataset_to_minio()
