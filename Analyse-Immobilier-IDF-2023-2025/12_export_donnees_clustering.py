# Importation des bibliothèques
from pymongo import MongoClient
from urllib.parse import quote_plus
from getpass import getpass
from pathlib import Path
import pandas as pd

# 1. Connexion à MongoDB Atlas
utilisateur = "VOTRE_UTILISATEUR"
mot_de_passe = quote_plus(getpass("Mot de passe MongoDB Atlas : "))

uri = (
    f"mongodb+srv://{utilisateur}:{mot_de_passe}"
    "@VOTRE_CLUSTER.mongodb.net/"
)

client = MongoClient(uri, serverSelectionTimeoutMS=10000)

# Vérification de la connexion
client.admin.command("ping")

print("CONNEXION MONGODB ATLAS REUSSIE")

# 2. Sélection de la base et de la collection
db = client["immobilier_idf"]
collection = db["transactions_dvf"]

# 3. Pipeline de préparation des données
pipeline = [

    # Filtrer les prix au m² retenus
    {
        "$match": {
            "vente_ambigue": False,
            "prix_m2": {
                "$gte": 612.13,
                "$lte": 18391.34
            }
        }
    },

    # Regrouper les données par commune
    {
        "$group": {
            "_id": "$code_insee",
            "nom_commune": {"$first": "$nom_commune"},
            "code_departement": {
                "$first": "$code_departement"
            },
            "nombre_documents": {"$sum": 1},
            "prix_moyen_m2": {"$avg": "$prix_m2"},
            "prix_median_m2": {
                "$median": {
                    "input": "$prix_m2",
                    "method": "approximate"
                }
            },
            "surface_moyenne": {
                "$avg": "$surface_reelle_bati"
            },
            "nombre_appartements": {
                "$sum": {
                    "$cond": [
                        {"$eq": ["$type_local", "Appartement"]},
                        1,
                        0
                    ]
                }
            }
        }
    },

    # Conserver les communes avec au moins 30 documents
    {
        "$match": {
            "nombre_documents": {"$gte": 30}
        }
    },

    # Sélectionner les indicateurs nécessaires
    {
        "$project": {
            "_id": 0,
            "code_insee": "$_id",
            "nom_commune": 1,
            "code_departement": 1,
            "nombre_documents": 1,
            "prix_moyen_m2": {
                "$round": ["$prix_moyen_m2", 2]
            },
            "prix_median_m2": {
                "$round": ["$prix_median_m2", 2]
            },
            "surface_moyenne": {
                "$round": ["$surface_moyenne", 2]
            },
            "pourcentage_appartements": {
                "$round": [
                    {
                        "$multiply": [
                            {
                                "$divide": [
                                    "$nombre_appartements",
                                    "$nombre_documents"
                                ]
                            },
                            100
                        ]
                    },
                    2
                ]
            }
        }
    },

    # Trier les résultats par code INSEE
    {
        "$sort": {"code_insee": 1}
    }
]

# 4. Exécution du pipeline MongoDB
print("\nRECUPERATION DES DONNEES")
print("-" * 40)

resultats = list(collection.aggregate(pipeline))

# 5. Transformation des résultats en DataFrame
df = pd.DataFrame(resultats)

# Vérifier que le pipeline a retourné des données
if df.empty:
    client.close()
    raise ValueError("Aucune donnée récupérée.")

# 6. Vérification des données récupérées
print("Nombre de zones :", len(df))
print("Nombre de colonnes :", len(df.columns))

print("\nAPERÇU DES DONNEES")
print(df.head().to_string(index=False))

print("\nVALEURS MANQUANTES")
print(df.isnull().sum())

# 7. Définition du dossier de destination
dossier = Path(__file__).resolve().parent / "Data_resultats"

dossier.mkdir(exist_ok=True)

fichier = dossier / "communes_clustering.csv"

# 8. Exportation des données au format CSV
df.to_csv(
    fichier,
    index=False,
    encoding="utf-8-sig"
)

print("\nEXPORTATION TERMINEE")
print("-" * 40)
print("Fichier créé :", fichier)

# 9. Fermeture de la connexion MongoDB
client.close()

print("\nConnexion MongoDB fermée.")
