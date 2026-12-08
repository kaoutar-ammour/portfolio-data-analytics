# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser le dossier des résultats
dossier = (
    Path(__file__).resolve().parent
    / "Data_resultats"
)

# Définir le fichier source et le fichier final
source = dossier / "dvf_idf_nettoye_2023_2025.csv"
sortie = dossier / "dvf_idf_final_2023_2025.csv"

# Lire les données nettoyées
df = pd.read_csv(
    source,
    encoding="utf-8-sig",
    dtype=str
)

print("PREPARATION FINALE DES DONNEES")
print("-" * 40)

print("Nombre de lignes initiales :", len(df))

# Corriger les codes postaux d'Issy-les-Moulineaux
condition = (
    df["Code postal"].isna() &
    (df["Code INSEE"] == "92040")
)

print("Codes postaux corriges :", condition.sum())

df.loc[condition, "Code postal"] = "92130"

# Vérifier les codes postaux encore manquants
print(
    "Codes postaux manquants restants :",
    df["Code postal"].isna().sum()
)

# Convertir les prix en nombres
df["Valeur fonciere"] = pd.to_numeric(
    df["Valeur fonciere"],
    errors="coerce"
)

# Convertir les surfaces en nombres
df["Surface reelle bati"] = pd.to_numeric(
    df["Surface reelle bati"],
    errors="coerce"
)

# Définir une clé de rapprochement approximative
# pour identifier les ventes potentiellement complexes
colonnes_vente = [
    "Date mutation",
    "Code INSEE",
    "Valeur fonciere"
]

# Identifier toutes les lignes des groupes répétés
df["vente_ambigue"] = df.duplicated(
    subset=colonnes_vente,
    keep=False
)

# Afficher le nombre de lignes ambiguës
print(
    "Lignes potentiellement ambigues :",
    df["vente_ambigue"].sum()
)

# Calculer le prix au mètre carré
df["prix_m2"] = (
    df["Valeur fonciere"] /
    df["Surface reelle bati"]
).round(2)

# Ne pas retenir le prix au m2 des lignes ambiguës
df.loc[df["vente_ambigue"], "prix_m2"] = float("nan")

# Sélectionner les colonnes utiles au projet
colonnes = [
    "Date mutation",
    "Annee",
    "Nature mutation",
    "Valeur fonciere",
    "Code postal",
    "Code departement",
    "Code commune",
    "Code INSEE",
    "Commune",
    "Type local",
    "Surface reelle bati",
    "Nombre pieces principales",
    "Surface terrain",
    "vente_ambigue",
    "prix_m2"
]

df = df[colonnes].copy()

# Renommer les colonnes pour MongoDB et MySQL
df.columns = [
    "date_mutation",
    "annee",
    "nature_mutation",
    "valeur_fonciere",
    "code_postal",
    "code_departement",
    "code_commune",
    "code_insee",
    "nom_commune",
    "type_local",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "surface_terrain",
    "vente_ambigue",
    "prix_m2"
]

# Afficher le bilan final
print("\nRESULTAT FINAL")
print("-" * 40)

print("Nombre total de lignes :", len(df))

print(
    "Prix au m2 calcules :",
    df["prix_m2"].notna().sum()
)

print(
    "Prix au m2 non retenus :",
    df["prix_m2"].isna().sum()
)

print("Nombre de colonnes :", len(df.columns))

# Afficher 10 exemples de prix au m2
print("\nEXEMPLES DE PRIX AU M2")

print(
    df[df["prix_m2"].notna()][[
        "nom_commune",
        "type_local",
        "valeur_fonciere",
        "surface_reelle_bati",
        "prix_m2"
    ]].head(10).to_string(index=False)
)

# Enregistrer le fichier final
df.to_csv(
    sortie,
    index=False,
    encoding="utf-8-sig"
)

print("\nFichier cree :", sortie)
print("PREPARATION FINALE TERMINEE")