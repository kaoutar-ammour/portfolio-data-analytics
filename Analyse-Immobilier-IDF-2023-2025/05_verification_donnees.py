# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser le fichier CSV nettoyé
fichier = (
    Path(__file__).resolve().parent
    / "Data_resultats"
    / "dvf_idf_nettoye_2023_2025.csv"
)

# Sélectionner les colonnes utiles à la vérification
colonnes = [
    "Date mutation",
    "Nature mutation",
    "Valeur fonciere",
    "Code postal",
    "Code departement",
    "Code commune",
    "Code INSEE",
    "Commune",
    "Type local",
    "Surface reelle bati",
    "Annee"
]

# Lire les données nettoyées
# Conserver les codes géographiques au format texte
df = pd.read_csv(
    fichier,
    encoding="utf-8-sig",
    usecols=colonnes,
    dtype={
        "Code postal": str,
        "Code departement": str,
        "Code commune": str,
        "Code INSEE": str
    }
)

print("VERIFICATION DES DONNEES NETTOYEES")
print("-" * 40)

# Vérifier le nombre total de lignes
print("Nombre de lignes :", len(df))

# Vérifier les prix invalides
print("Prix invalides :", (
    df["Valeur fonciere"].isna() |
    (df["Valeur fonciere"] <= 0)
).sum())

# Vérifier les surfaces invalides
print("Surfaces invalides :", (
    df["Surface reelle bati"].isna() |
    (df["Surface reelle bati"] <= 0)
).sum())

# Vérifier les codes département sur 2 chiffres
print("Codes departement invalides :", (
    ~df["Code departement"].str.fullmatch(
        r"[0-9]{2}", na=False
    )
).sum())

# Vérifier les codes postaux sur 5 chiffres
print("Codes postaux invalides ou manquants :", (
    ~df["Code postal"].str.fullmatch(
        r"[0-9]{5}", na=False
    )
).sum())

# Vérifier les codes commune sur 3 chiffres
print("Codes commune invalides ou manquants :", (
    ~df["Code commune"].str.fullmatch(
        r"[0-9]{3}", na=False
    )
).sum())

# Vérifier les codes INSEE sur 5 chiffres
print("Codes INSEE invalides ou manquants :", (
    ~df["Code INSEE"].str.fullmatch(
        r"[0-9]{5}", na=False
    )
).sum())

# Afficher la répartition par département
print("\nREPARTITION PAR DEPARTEMENT")
print(df["Code departement"].value_counts().sort_index())

# Afficher la répartition par année
print("\nREPARTITION PAR ANNEE")
print(df["Annee"].value_counts().sort_index())

# Afficher la répartition par type de bien
print("\nREPARTITION PAR TYPE DE BIEN")
print(df["Type local"].value_counts())

# Identifier les répétitions sur les colonnes sélectionnées
print("\nREPETITIONS POTENTIELLES")
print("Nombre :", df.duplicated().sum())

# Afficher 10 lignes pour vérifier les codes géographiques
print("\nAPERCU DES CODES GEOGRAPHIQUES")

print(df[[
    "Code departement",
    "Code postal",
    "Code commune",
    "Code INSEE",
    "Commune"
]].head(10).to_string(index=False))

print("\nVERIFICATION TERMINEE")