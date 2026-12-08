# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path

# Localiser le dossier principal du projet
projet = Path(__file__).resolve().parent

# Localiser les fichiers sources
dossier = projet / "Data_source"
fichiers = sorted(dossier.glob("*.txt"))

# Créer un dossier pour les données nettoyées
resultats = projet / "Data_resultats"
resultats.mkdir(exist_ok=True)

# Définir le fichier de sortie
sortie = resultats / "dvf_idf_nettoye_2023_2025.csv"

# Définir les départements de l'Ile-de-France
departements_idf = [
    "75", "77", "78", "91",
    "92", "93", "94", "95"
]

# Définir les types de biens à conserver
types_biens = ["Maison", "Appartement"]

# Initialiser les compteurs
total_idf = 0
total_nettoye = 0

# Indiquer que le premier bloc doit contenir les en-têtes
premier_bloc = True

print("NETTOYAGE ET TRANSFORMATION DVF")
print("-" * 40)

# Vérifier la présence des trois fichiers sources
if len(fichiers) != 3:
    raise ValueError("Les trois fichiers TXT sont nécessaires.")

# Parcourir les trois fichiers sources
for fichier in fichiers:

    print("\nTraitement :", fichier.name)

    nb_idf = 0
    nb_nettoye = 0

    # Lire les données par blocs pour économiser la RAM
    for bloc in pd.read_csv(
        fichier,
        sep="|",
        encoding="utf-8",
        dtype=str,
        chunksize=100000
    ):

        # Corriger le format du code département
        bloc["Code departement"] = (
            bloc["Code departement"].str.strip().str.zfill(2)
        )

        # Sélectionner uniquement l'Ile-de-France
        df = bloc[
            bloc["Code departement"].isin(departements_idf)
        ].copy()

        # Compter les lignes avant nettoyage
        nb_idf += len(df)

        # Conserver uniquement les maisons et appartements
        df = df[df["Type local"].isin(types_biens)].copy()

        # Conserver uniquement les ventes classiques
        df = df[df["Nature mutation"] == "Vente"].copy()

        # Convertir les prix en nombres décimaux
        df["Valeur fonciere"] = pd.to_numeric(
            df["Valeur fonciere"].str.replace(",", "."),
            errors="coerce"
        )

        # Convertir les surfaces en nombres
        df["Surface reelle bati"] = pd.to_numeric(
            df["Surface reelle bati"].str.replace(",", "."),
            errors="coerce"
        )

        # Conserver les prix et les surfaces positifs
        df = df[
            (df["Valeur fonciere"] > 0) &
            (df["Surface reelle bati"] > 0)
        ].copy()

        # Corriger le code postal sur 5 chiffres
        df["Code postal"] = (
            df["Code postal"].str.strip().str.zfill(5)
        )

        # Corriger le code commune sur 3 chiffres
        df["Code commune"] = (
            df["Code commune"].str.strip().str.zfill(3)
        )

        # Vérifier le format du code postal
        postal_valide = df["Code postal"].str.fullmatch(
            r"[0-9]{5}", na=False
        )

        # Remplacer les codes postaux incorrects
        # par des valeurs manquantes
        df.loc[~postal_valide, "Code postal"] = pd.NA

        # Vérifier le format du code commune
        commune_valide = df["Code commune"].str.fullmatch(
            r"[0-9]{3}", na=False
        )

        df.loc[~commune_valide, "Code commune"] = pd.NA

        # Créer le code INSEE complet sur 5 chiffres
        df["Code INSEE"] = (
            df["Code departement"] + df["Code commune"]
        )

        # Convertir la date de mutation
        df["Date mutation"] = pd.to_datetime(
            df["Date mutation"],
            format="%d/%m/%Y",
            errors="coerce"
        )

        # Supprimer les dates invalides
        df = df.dropna(subset=["Date mutation"]).copy()

        # Extraire l'année de la date de mutation
        df["Annee"] = df["Date mutation"].dt.year

        # Conserver uniquement la période 2023-2025
        df = df[df["Annee"].isin([2023, 2024, 2025])]

        # Compter les lignes après nettoyage
        nb_nettoye += len(df)

        # Enregistrer progressivement les données nettoyées
        df.to_csv(
            sortie,
            mode="w" if premier_bloc else "a",
            header=premier_bloc,
            index=False,
            encoding="utf-8-sig"
        )

        premier_bloc = False

    # Afficher les résultats pour chaque année
    print("Lignes IDF avant nettoyage :", nb_idf)
    print("Lignes apres nettoyage :", nb_nettoye)
    print("Lignes exclues :", nb_idf - nb_nettoye)

    # Additionner les résultats des trois années
    total_idf += nb_idf
    total_nettoye += nb_nettoye

# Afficher le bilan global du nettoyage
print("\nRESULTAT GLOBAL DU NETTOYAGE")
print("-" * 40)

print("Total avant nettoyage :", total_idf)
print("Total apres nettoyage :", total_nettoye)
print("Total lignes exclues :", total_idf - total_nettoye)

print("\nFichier cree :", sortie)
print("\nNETTOYAGE TERMINE")