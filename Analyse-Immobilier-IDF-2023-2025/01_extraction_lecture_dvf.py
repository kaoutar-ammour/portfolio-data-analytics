# Importer pandas pour lire et manipuler les données
import pandas as pd

# Importer Path pour localiser les fichiers
from pathlib import Path

# Indiquer le chemin du dossier contenant les fichiers TXT
dossier = Path(__file__).resolve().parent / "Data_source"

# Récupérer tous les fichiers TXT et les classer par nom
fichiers = sorted(dossier.glob("*.txt"))

# Afficher le titre du programme
print("EXTRACTION DES DONNEES DVF")
print("-" * 40)

# Afficher le nombre de fichiers trouvés
print("Nombre de fichiers :", len(fichiers))

# Parcourir les fichiers un par un
for fichier in fichiers:

    # Afficher le nom du fichier en cours de lecture
    print("\nFichier :", fichier.name)

    # Lire les cinq premières lignes du fichier
    df = pd.read_csv(
        fichier,
        sep="|",           # Séparateur des colonnes
        encoding="utf-8",  # Encodage des caractères
        nrows=5,           # Limiter la lecture à 5 lignes
        dtype=str          # Lire les données comme du texte
    )

    # Afficher le nombre de colonnes
    print("Nombre de colonnes :", len(df.columns))

    # Afficher les noms de toutes les colonnes
    print("\nListe des colonnes :")
    print(df.columns.tolist())

    # Afficher un aperçu des cinq premières lignes
    print("\nAperçu des données :")
    print(df.head())

# Confirmer la fin de la lecture des fichiers
print("\nLECTURE TERMINEE")