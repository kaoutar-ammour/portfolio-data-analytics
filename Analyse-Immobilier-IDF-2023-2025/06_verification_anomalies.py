# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser le fichier contenant les données nettoyées
fichier = (
    Path(__file__).resolve().parent
    / "Data_resultats"
    / "dvf_idf_nettoye_2023_2025.csv"
)

# Lire le fichier en conservant les codes au format texte
df = pd.read_csv(
    fichier,
    encoding="utf-8-sig",
    dtype=str
)

print("VERIFICATION DES ANOMALIES")
print("-" * 40)

# Identifier les codes postaux invalides ou manquants
codes_invalides = df[
    ~df["Code postal"].str.fullmatch(
        r"[0-9]{5}", na=False
    )
]

# Afficher les informations des lignes concernées
print("\nCODES POSTAUX A VERIFIER")

print(codes_invalides[[
    "Code departement",
    "Code postal",
    "Code commune",
    "Code INSEE",
    "Commune",
    "Voie",
    "Type local"
]].to_string(index=False))

# Compter les lignes entièrement identiques
# sur toutes les colonnes du fichier
print("\nREPETITIONS SUR TOUTES LES COLONNES")

print("Nombre :", df.duplicated().sum())

# Identifier les lignes entièrement identiques
repetitions = df[
    df.duplicated(keep=False)
]

# Sélectionner les colonnes utiles à l'examen
colonnes = [
    "Date mutation",
    "No disposition",
    "Valeur fonciere",
    "No voie",
    "Voie",
    "Commune",
    "Section",
    "No plan",
    "Type local",
    "Surface reelle bati",
    "1er lot"
]

# Afficher un échantillon de 20 lignes répétées
print("\nEXEMPLES DE REPETITIONS")

print(
    repetitions[colonnes]
    .head(20)
    .to_string(index=False)
)

# Vérifier si les identifiants de document sont renseignés
print("\nVERIFICATION DES IDENTIFIANTS")

print(
    "Identifiants de document renseignes :",
    df["Identifiant de document"].notna().sum()
)

print(
    "References document renseignees :",
    df["Reference document"].notna().sum()
)

# Confirmer la fin de la vérification
print("\nVERIFICATION TERMINEE")