# Importation des bibliothèques
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler

# 1. Définition du dossier des résultats
dossier = Path(__file__).resolve().parent / "Data_resultats"

# 2. Lecture du fichier CSV
fichier = dossier / "communes_clustering.csv"

df = pd.read_csv(
    fichier,
    dtype={
        "code_insee": str,
        "code_departement": str
    }
)

print("PREPARATION DES DONNEES POUR K-MEANS")
print("-" * 45)

print("Nombre de zones :", len(df))

# 3. Vérification de la corrélation entre les indicateurs
print("\nCORRELATION ENTRE LES VARIABLES")

variables_analyse = [
    "prix_moyen_m2",
    "prix_median_m2",
    "surface_moyenne",
    "pourcentage_appartements",
    "nombre_documents"
]

print(df[variables_analyse].corr().round(2))

# 4. Sélection des variables pour K-means
variables = [
    "prix_median_m2",
    "surface_moyenne",
    "pourcentage_appartements"
]

X = df[variables].copy()

print("\nVARIABLES SELECTIONNEES")
print(variables)

# 5. Affichage des données avant standardisation
print("\nAVANT STANDARDISATION")
print(X.head())

# 6. Création de l'objet StandardScaler
scaler = StandardScaler()

# 7. Standardisation des variables
X_standardise = scaler.fit_transform(X)

# 8. Transformation en DataFrame
df_standardise = pd.DataFrame(
    X_standardise,
    columns=variables
)

# 9. Affichage après standardisation
print("\nAPRES STANDARDISATION")
print(df_standardise.head().round(4))

# 10. Vérification de la standardisation
print("\nMOYENNES")
print(df_standardise.mean().round(6))

print("\nECARTS-TYPES")
print(df_standardise.std(ddof=0).round(6))

# 11. Conservation des identifiants géographiques
df_final = pd.concat(
    [
        df[[
            "code_insee",
            "nom_commune",
            "code_departement"
        ]],
        df_standardise
    ],
    axis=1
)

# 12. Exportation des données standardisées
fichier_sortie = dossier / "communes_standardisees.csv"

df_final.to_csv(
    fichier_sortie,
    index=False,
    encoding="utf-8-sig"
)

print("\nSTANDARDISATION TERMINEE")
print("-" * 45)
print("Nombre de zones :", len(df_final))
print("Fichier créé :", fichier_sortie)