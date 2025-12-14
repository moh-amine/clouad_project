# Utilise l'image Python slim
FROM python:3.11-slim

# Définit le répertoire de travail
WORKDIR /app

# Copie les fichiers du backend
COPY . /app

# Installe FastAPI et Uvicorn pour exécuter le serveur
RUN pip install --no-cache-dir fastapi uvicorn psycopg2-binary boto3

# Expose le port 8000
EXPOSE 8000

# Commande pour lancer le serveur FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
