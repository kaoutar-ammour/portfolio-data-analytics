# Importer les bibliothèques nécessaires
from pymongo import MongoClient
from urllib.parse import quote_plus
from getpass import getpass

# Définir le nom de l'utilisateur MongoDB
utilisateur = "VOTRE_UTILISATEUR"

# Demander le mot de passe sans l'enregistrer dans le code
mot_de_passe = getpass("Mot de passe MongoDB : ")

# Encoder le mot de passe pour la connexion
mot_de_passe = quote_plus(mot_de_passe)

# Construire la chaîne de connexion MongoDB Atlas
uri = (
    f"mongodb+srv://{utilisateur}:{mot_de_passe}"
    "@VOTRE_CLUSTER.mongodb.net/"
)

print("CONNEXION A MONGODB ATLAS")
print("-" * 40)

# Tester la connexion
try:
    client = MongoClient(
        uri,
        serverSelectionTimeoutMS=10000
    )

    # Vérifier la communication avec le serveur
    client.admin.command("ping")

    print("Connexion MongoDB Atlas reussie !")

    # Sélectionner la future base de données
    db = client["immobilier_idf"]

    # Sélectionner la future collection
    collection = db["transactions_dvf"]

    print("Base de donnees :", db.name)
    print("Collection :", collection.name)

    # Fermer la connexion
    client.close()

except Exception as erreur:
    print("Erreur de connexion :", erreur)
