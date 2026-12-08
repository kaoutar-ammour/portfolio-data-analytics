# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path
from pymongo import MongoClient
from urllib.parse import quote_plus
from getpass import getpass

# Définir les informations de connexion
utilisateur = "VOTRE_UTILISATEUR"

# Demander le mot de passe de manière sécurisée
mot_de_passe = quote_plus(
    getpass("Mot de passe MongoDB : ")
)

# Construire la chaîne de connexion
uri = (
    f"mongodb+srv://{utilisateur}:{mot_de_passe}"
    "@VOTRE_CLUSTER.mongodb.net/"
)

# Se connecter à MongoDB Atlas
client = MongoClient(
    uri,
    serverSelectionTimeoutMS=10000
)

# Vérifier la connexion
client.admin.command("ping")

print("CONNEXION MONGODB ATLAS REUSSIE")

# Sélectionner la base de données
db = client["immobilier_idf"]

# Sélectionner la collection
collection = db["transactions_dvf"]

# Localiser le fichier CSV final
fichier = (
    Path(__file__).resolve().parent
    / "Data_resultats"
    / "dvf_idf_final_2023_2025.csv"
)

# Vérifier que la collection est vide
# pour éviter une double importation
if collection.count_documents({}) > 0:
    client.close()
    raise SystemExit(
        "La collection contient deja des documents."
    )

# Initialiser les compteurs
total_insere = 0
numero_lot = 0

print("\nINSERTION DES DONNEES DVF")
print("-" * 40)

# Lire le fichier CSV par lots de 5000 lignes
for bloc in pd.read_csv(
    fichier,
    encoding="utf-8-sig",
    chunksize=5000,
    dtype={
        "code_postal": str,
        "code_departement": str,
        "code_commune": str,
        "code_insee": str
    }
):

    # Convertir les dates au format datetime
    bloc["date_mutation"] = pd.to_datetime(
        bloc["date_mutation"],
        errors="coerce"
    )

    # Convertir les surfaces terrain en nombres
    bloc["surface_terrain"] = pd.to_numeric(
        bloc["surface_terrain"]
        .astype(str)
        .str.replace(",", "."),
        errors="coerce"
    )

    # Convertir le nombre de pièces en nombres
    bloc["nombre_pieces_principales"] = pd.to_numeric(
        bloc["nombre_pieces_principales"],
        errors="coerce"
    )

    # Remplacer les valeurs manquantes par None
    # pour obtenir des valeurs null dans MongoDB
    bloc = bloc.astype(object)
    bloc = bloc.where(pd.notna(bloc), None)

    # Convertir les lignes en documents MongoDB
    documents = bloc.to_dict("records")

    # Insérer les documents dans la collection
    resultat = collection.insert_many(documents)

    # Mettre à jour les compteurs
    total_insere += len(resultat.inserted_ids)
    numero_lot += 1

    # Afficher la progression
    print(
        "Lot", numero_lot,
        "- Total insere :", total_insere
    )

# Vérifier le nombre de documents dans MongoDB
total_mongodb = collection.count_documents({})

# Afficher le bilan final
print("\nRESULTAT DE L'INSERTION")
print("-" * 40)

print("Base de donnees :", db.name)
print("Collection :", collection.name)
print("Nombre de lots :", numero_lot)
print("Documents inseres :", total_insere)
print("Documents dans MongoDB :", total_mongodb)

# Fermer la connexion
client.close()

print("\nINSERTION TERMINEE")
