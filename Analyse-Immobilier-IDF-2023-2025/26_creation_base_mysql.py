# Importation du connecteur MySQL
import mysql.connector

# Importation de la gestion des erreurs
from mysql.connector import Error

# Saisie sécurisée du mot de passe
from getpass import getpass

print("CREATION DE LA BASE DE DONNEES MYSQL")
print("-" * 50)

# 1. Paramètres de connexion
host = "localhost"
port = 3306
utilisateur = "root"

mot_de_passe = getpass("Mot de passe MySQL : ")

# 2. Nom de notre nouvelle base de données
nom_base = "immobilier_idf_dw"

connexion = None

try:
    # 3. Connexion au serveur MySQL
    connexion = mysql.connector.connect(
        host=host,
        port=port,
        user=utilisateur,
        password=mot_de_passe
    )

    print("\nConnexion MySQL reussie !")

    # 4. Création du curseur SQL
    curseur = connexion.cursor()

    # 5. Création de la base de données
    curseur.execute("""
        CREATE DATABASE IF NOT EXISTS immobilier_idf_dw
        CHARACTER SET utf8mb4
        COLLATE utf8mb4_unicode_ci
    """)

    # 6. Vérification de l'existence de la base
    curseur.execute(
        "SHOW DATABASES LIKE %s",
        (nom_base,)
    )

    resultat = curseur.fetchone()

    if resultat:
        print("\nBASE DE DONNEES DISPONIBLE")
        print("-" * 50)
        print("Nom de la base :", resultat[0])
        print("Statut : OK")

    # 7. Sélection de la nouvelle base
    curseur.execute("USE immobilier_idf_dw")

    # 8. Vérification de la base sélectionnée
    curseur.execute("SELECT DATABASE()")

    print("Base active :", curseur.fetchone()[0])

    # Fermeture du curseur
    curseur.close()

except Error as erreur:
    print("Erreur MySQL :", erreur)

finally:
    # 9. Fermeture de la connexion
    if connexion is not None and connexion.is_connected():
        connexion.close()
        print("\nConnexion MySQL fermee.")