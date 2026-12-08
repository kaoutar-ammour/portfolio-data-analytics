# Importation des bibliothèques
import pandas as pd
from pathlib import Path

print("VERIFICATION DES FICHIERS CLUSTERING")
print("-" * 50)

# 1. Localisation du dossier des résultats
racine = Path(__file__).resolve().parent
dossier = racine / "Data_resultats"

# 2. Liste des fichiers à vérifier
fichiers = [
    "profils_clusters.csv",
    "communes_clusters_final.csv"
]

# 3. Lecture et vérification des fichiers
for nom_fichier in fichiers:

    fichier = dossier / nom_fichier

    print("\nFICHIER :", nom_fichier)
    print("-" * 50)

    # Vérification de l'existence du fichier
    if not fichier.exists():
        print("Fichier introuvable")
        continue

    # Lecture du fichier CSV
    df = pd.read_csv(
        fichier,
        encoding="utf-8-sig",
        dtype={"code_insee": str}
    )

    # Affichage du nombre de lignes
    print("Nombre de lignes :", len(df))

    # Affichage du nombre de colonnes
    print("Nombre de colonnes :", len(df.columns))

    # Affichage des noms des colonnes
    print("\nLISTE DES COLONNES")

    for colonne in df.columns:
        print("-", colonne)

    # Vérification des valeurs manquantes
    print("\nVALEURS MANQUANTES")
    print(df.isna().sum())

    # Affichage des cinq premières lignes
    print("\nAPERCU DES DONNEES")
    print(df.head().to_string(index=False))

print("\nVERIFICATION TERMINEE")