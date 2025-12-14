"""
Script d'analyse du dataset pour le rapport (Tâche 3)
Affiche les informations nécessaires pour la documentation
"""
import pandas as pd
import os

def analyze_dataset():
    """
    Analyse le dataset et affiche les informations pour le rapport
    """
    # Essayer plusieurs chemins possibles
    possible_paths = [
        os.path.join("dags", "data", "diabetes.csv.csv"),  # Local
        os.path.join("scripts", "diabetes.csv.csv"),  # Alternative local
        os.path.join(os.environ.get("AIRFLOW_HOME", "/opt/airflow"), "dags", "data", "diabetes.csv.csv")  # Airflow
    ]
    
    DATASET_PATH = None
    for path in possible_paths:
        if os.path.exists(path):
            DATASET_PATH = path
            break
    
    if not DATASET_PATH:
        print(f"[ERREUR] Le fichier diabetes.csv.csv n'a pas ete trouve dans:")
        for path in possible_paths:
            print(f"   - {path}")
        return
    
    print("=" * 60)
    print("ANALYSE DU DATASET - DIABETES")
    print("=" * 60)
    
    # Charger le dataset
    df = pd.read_csv(DATASET_PATH)
    
    # Informations générales
    print(f"\nINFORMATIONS GENERALES:")
    print(f"   - Nombre de lignes: {len(df):,}")
    print(f"   - Nombre de colonnes: {len(df.columns)}")
    print(f"   - Taille du fichier: {os.path.getsize(DATASET_PATH) / (1024*1024):.2f} MB")
    
    # Colonnes
    print(f"\nCOLONNES ({len(df.columns)}):")
    for i, col in enumerate(df.columns, 1):
        dtype = df[col].dtype
        null_count = df[col].isnull().sum()
        null_pct = (null_count / len(df)) * 100
        print(f"   {i:2d}. {col:25s} | Type: {str(dtype):10s} | NA: {null_count:6d} ({null_pct:5.2f}%)")
    
    # Statistiques descriptives
    print(f"\nSTATISTIQUES DESCRIPTIVES:")
    print(df.describe())
    
    # Valeurs manquantes
    print(f"\nVALEURS MANQUANTES:")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("   [OK] Aucune valeur manquante")
    
    # Informations sur la variable cible
    if 'Diabetes_binary' in df.columns:
        print(f"\nVARIABLE CIBLE (Diabetes_binary):")
        print(df['Diabetes_binary'].value_counts())
        print(f"   - Pourcentage de diabétiques: {(df['Diabetes_binary'].sum() / len(df)) * 100:.2f}%")
    
    print("\n" + "=" * 60)
    print("[OK] Analyse terminee")
    print("=" * 60)

if __name__ == "__main__":
    analyze_dataset()
