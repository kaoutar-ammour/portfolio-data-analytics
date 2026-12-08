# Importation du connecteur MySQL
import mysql.connector

# Importation de la gestion des erreurs
from mysql.connector import Error

# Importation de getpass pour protéger le mot de passe
from getpass import getpass

print("CONNEXION A MYSQL")
print("-" * 50)

# 1. Paramètres de connexion au serveur MySQL
host = "localhost"
port = 3306
utilisateur = "root"

# 2. Saisie sécurisée du mot de passe MySQL
mot_de_passe = getpass("Mot de passe MySQL : ")

connexion = None

try:
    # 3. Connexion au serveur MySQL
    connexion = mysql.connector.connect(
        host=host,
        port=port,
        user=utilisateur,
        password=mot_de_passe
    )

    # 4. Vérification de la connexion
    if connexion.is_connected():

        print("\nConnexion MySQL reussie !")

        # Affichage de la version du serveur
        print(
            "Version MySQL :",
            connexion.server_info
        )

        # 5. Création d'un curseur SQL
        curseur = connexion.cursor()

        # 6. Affichage des bases existantes
        curseur.execute("SHOW DATABASES")

        print("\nBASES DE DONNEES EXISTANTES")
        print("-" * 50)

        for base in curseur.fetchall():
            print(base[0])

        # Fermeture du curseur
        curseur.close()

except Error as erreur:

    # Affichage des erreurs éventuelles
    print("Erreur de connexion :", erreur)

finally:

    # 7. Fermeture de la connexion
    if connexion is not None and connexion.is_connected():
        connexion.close()
        print("\nConnexion MySQL fermee.")