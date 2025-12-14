"""
T2 - Nettoyage et Transformation du Dataset
Tâches 8-11 : Personne 3
"""
import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import StandardScaler

AIRFLOW_HOME = os.environ.get("AIRFLOW_HOME", "/opt/airflow")
INPUT_FILE = os.path.join(AIRFLOW_HOME, "dags", "data", "diabetes.csv.csv")
OUTPUT_FILE = os.path.join(AIRFLOW_HOME, "dags", "data", "diabetes_clean.csv")

def transform_and_clean():
    """
    T2 - Nettoyage du dataset :
    1. Gérer les valeurs NA
    2. Supprimer les doublons
    3. Normalisation avec StandardScaler
    4. Encodage si nécessaire
    5. Sauvegarder le dataset propre
    """
    print("=" * 60)
    print("T2 - NETTOYAGE ET TRANSFORMATION DU DATASET")
    print("=" * 60)
    
    # 1. Charger le dataset
    print("\n[1/5] Chargement du dataset...")
    df = pd.read_csv(INPUT_FILE)
    print(f"   Shape initial: {df.shape[0]} lignes, {df.shape[1]} colonnes")
    
    # 2. Gérer les valeurs NA
    print("\n[2/5] Gestion des valeurs manquantes (NA)...")
    na_before = df.isnull().sum().sum()
    print(f"   Valeurs NA avant: {na_before}")
    
    if na_before > 0:
        # Remplacer les NA par la médiane pour les colonnes numériques
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df[col].isnull().sum() > 0:
                median_value = df[col].median()
                df[col].fillna(median_value, inplace=True)
                print(f"   Colonne '{col}': NA remplacés par médiane ({median_value:.2f})")
    else:
        print("   Aucune valeur NA trouvée - dataset déjà propre")
    
    na_after = df.isnull().sum().sum()
    print(f"   Valeurs NA après: {na_after}")
    
    # 3. Supprimer les doublons
    print("\n[3/5] Suppression des doublons...")
    duplicates_before = df.duplicated().sum()
    print(f"   Doublons trouvés: {duplicates_before}")
    
    if duplicates_before > 0:
        df = df.drop_duplicates()
        print(f"   Doublons supprimés: {duplicates_before}")
        print(f"   Shape après suppression: {df.shape[0]} lignes")
    else:
        print("   Aucun doublon trouvé")
    
    # 4. Normalisation avec StandardScaler
    print("\n[4/5] Normalisation avec StandardScaler...")
    
    # Identifier les colonnes à normaliser (toutes sauf la variable cible)
    target_col = 'Diabetes_binary'
    if target_col in df.columns:
        feature_cols = [col for col in df.columns if col != target_col]
        # S'assurer que les colonnes sont numériques
        feature_cols = [col for col in feature_cols if pd.api.types.is_numeric_dtype(df[col])]
    else:
        # Si pas de target, normaliser toutes les colonnes numériques
        feature_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(feature_cols) == 0:
        print("   ⚠️  Aucune colonne numérique à normaliser")
        df_scaled = df.copy()
    else:
        print(f"   Colonnes à normaliser: {len(feature_cols)}")
        print(f"   Colonnes: {', '.join(feature_cols[:5])}..." if len(feature_cols) > 5 else f"   Colonnes: {', '.join(feature_cols)}")
        
        # Appliquer StandardScaler
        scaler = StandardScaler()
        df_scaled = df.copy()
        df_scaled[feature_cols] = scaler.fit_transform(df[feature_cols])
    
    print("   Normalisation terminée (moyenne=0, écart-type=1)")
    
    # Afficher quelques statistiques après normalisation
    print("\n   Statistiques après normalisation (échantillon):")
    for col in feature_cols[:3]:
        print(f"     {col}: mean={df_scaled[col].mean():.4f}, std={df_scaled[col].std():.4f}")
    
    df = df_scaled
    
    # 5. Encodage (si nécessaire)
    print("\n[5/5] Vérification de l'encodage...")
    
    # Vérifier les colonnes catégorielles
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    if len(categorical_cols) > 0:
        print(f"   Colonnes catégorielles trouvées: {categorical_cols}")
        # Encoder avec one-hot encoding si nécessaire
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
        print("   Encodage one-hot appliqué")
    else:
        print("   Aucune colonne catégorielle - encodage non nécessaire")
        print("   (Toutes les colonnes sont déjà numériques)")
    
    # 6. Sauvegarder le dataset propre
    print("\n[Sauvegarde] Enregistrement du dataset nettoyé...")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)
    
    file_size = os.path.getsize(OUTPUT_FILE) / (1024 * 1024)
    print(f"   Fichier sauvegardé: {OUTPUT_FILE}")
    print(f"   Taille: {file_size:.2f} MB")
    print(f"   Shape final: {df.shape[0]} lignes, {df.shape[1]} colonnes")
    
    # Résumé
    print("\n" + "=" * 60)
    print("RÉSUMÉ DU NETTOYAGE")
    print("=" * 60)
    print(f"   Lignes initiales: {df.shape[0] + duplicates_before if duplicates_before > 0 else df.shape[0]}")
    print(f"   Lignes finales: {df.shape[0]}")
    print(f"   Doublons supprimés: {duplicates_before}")
    print(f"   Valeurs NA traitées: {na_before}")
    print(f"   Normalisation: StandardScaler appliqué")
    print(f"   Colonnes finales: {df.shape[1]}")
    print("=" * 60)
    print("✅ T2 - Nettoyage terminé avec succès !")
    print("=" * 60)
    
    return df

if __name__ == "__main__":
    transform_and_clean()
