# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser le dossier contenant les fichiers sources
dossier = Path(__file__).resolve().parent / "Data_source"

# Récupérer les trois fichiers TXT
fichiers = sorted(dossier.glob("*.txt"))

# Définir les huit départements de l'Ile-de-France
departements_idf = [
    "75", "77", "78", "91",
    "92", "93", "94", "95"
]

# Initialiser les compteurs pour les trois années
total_france = 0
total_idf = 0
total_paris = 0

# Afficher le titre du programme
print("FILTRAGE GEOGRAPHIQUE DVF")
print("-" * 40)

# Parcourir les fichiers un par un
for fichier in fichiers:

    # Initialiser les compteurs pour chaque fichier
    nb_france = 0
    nb_idf = 0
    nb_paris = 0

    # Afficher le nom du fichier en cours de traitement
    print("\nTraitement :", fichier.name)

    # Lire le fichier par blocs de 100 000 lignes
    # pour éviter de saturer la mémoire RAM
    for bloc in pd.read_csv(
        fichier,
        sep="|",
        encoding="utf-8",
        dtype=str,
        usecols=["Code departement"],
        chunksize=100000
    ):

        # Compter toutes les lignes de France
        nb_france += len(bloc)

        # Sélectionner uniquement l'Ile-de-France
        df_idf = bloc[
            bloc["Code departement"].isin(departements_idf)
        ]

        # Compter les lignes de l'Ile-de-France
        nb_idf += len(df_idf)

        # Compter uniquement les lignes de Paris
        nb_paris += (
        df_idf["Code departement"] == "75"
        ).sum()

    # Afficher les résultats de chaque fichier
    print("Nombre de lignes France :", nb_france)
    print("Nombre de lignes IDF :", nb_idf)
    print("Nombre de lignes Paris :", nb_paris)

    # Additionner les résultats des trois années
    total_france += nb_france
    total_idf += nb_idf
    total_paris += nb_paris

# Afficher les résultats globaux
print("\nRESULTAT GLOBAL 2023-2025")
print("-" * 40)

print("Total France :", total_france)
print("Total Ile-de-France :", total_idf)
print("Total Paris :", total_paris)

# Calculer le nombre de lignes IDF hors Paris
print("Total IDF hors Paris :", total_idf - total_paris)

# Confirmer la fin du traitement
print("\nFILTRAGE TERMINE")