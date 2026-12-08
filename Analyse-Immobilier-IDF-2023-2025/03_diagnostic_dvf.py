# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser les fichiers sources
dossier = Path(__file__).resolve().parent / "Data_source"

# Récupérer les trois fichiers TXT
fichiers = sorted(dossier.glob("*.txt"))

# Définir les départements de l'Ile-de-France
departements_idf = [
    "75", "77", "78", "91",
    "92", "93", "94", "95"
]

# Sélectionner les colonnes utiles au diagnostic
colonnes = [
    "Code departement",
    "Code postal",
    "Nature mutation",
    "Type local",
    "Valeur fonciere",
    "Surface reelle bati"
]

# Initialiser les compteurs
total = 0
prix_invalides = 0
surfaces_invalides = 0
types_manquants = 0
codes_postaux_manquants = 0

# Créer des dictionnaires pour compter les catégories
types_biens = {}
natures_mutation = {}

print("DIAGNOSTIC DES DONNEES DVF IDF")
print("-" * 40)

# Parcourir les trois fichiers
for fichier in fichiers:

    print("\nTraitement :", fichier.name)

    # Lire les données par blocs pour économiser la RAM
    for bloc in pd.read_csv(
        fichier,
        sep="|",
        encoding="utf-8",
        dtype=str,
        usecols=colonnes,
        chunksize=100000
    ):

        # Conserver uniquement l'Ile-de-France
        df = bloc[
            bloc["Code departement"].isin(departements_idf)
        ].copy()

        # Compter les lignes sélectionnées
        total += len(df)

        # Convertir les prix en nombres
        # Remplacer la virgule décimale par un point
        prix = pd.to_numeric(
            df["Valeur fonciere"].str.replace(",", "."),
            errors="coerce"
        )

        # Convertir les surfaces en nombres
        surface = pd.to_numeric(
            df["Surface reelle bati"].str.replace(",", "."),
            errors="coerce"
        )

        # Compter les prix manquants, nuls ou négatifs
        prix_invalides += (
            prix.isna() | (prix <= 0)
        ).sum()

        # Compter les surfaces manquantes, nulles ou négatives
        surfaces_invalides += (
            surface.isna() | (surface <= 0)
        ).sum()

        # Compter les types de biens manquants
        types_manquants += df["Type local"].isna().sum()

        # Compter les codes postaux manquants
        codes_postaux_manquants += (
            df["Code postal"].isna().sum()
        )

        # Compter les différents types de biens
        for nom, nombre in df["Type local"].fillna(
            "Non renseigne"
        ).value_counts().items():

            types_biens[nom] = (
                types_biens.get(nom, 0) + nombre
            )

        # Compter les différentes natures de mutation
        for nom, nombre in df["Nature mutation"].fillna(
            "Non renseigne"
        ).value_counts().items():

            natures_mutation[nom] = (
                natures_mutation.get(nom, 0) + nombre
            )

# Afficher les résultats du diagnostic
print("\nRESULTATS DU DIAGNOSTIC")
print("-" * 40)

print("Total lignes IDF :", total)
print("Prix invalides :", prix_invalides)
print("Surfaces invalides :", surfaces_invalides)
print("Types de biens manquants :", types_manquants)
print("Codes postaux manquants :", codes_postaux_manquants)

# Afficher la répartition des types de biens
print("\nREPARTITION PAR TYPE DE BIEN")

for nom, nombre in types_biens.items():
    print(nom, ":", nombre)

# Afficher la répartition des natures de mutation
print("\nREPARTITION PAR NATURE DE MUTATION")

for nom, nombre in natures_mutation.items():
    print(nom, ":", nombre)

print("\nDIAGNOSTIC TERMINE")