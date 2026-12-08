# Importation des bibliothèques
import mysql.connector
from mysql.connector import Error
from getpass import getpass

print("CREATION DES TABLES MYSQL")
print("-" * 50)

# 1. Paramètres de connexion
mot_de_passe = getpass("Mot de passe MySQL : ")

connexion = None

try:
    # 2. Connexion à notre base de données
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=mot_de_passe,
        database="immobilier_idf_dw"
    )

    curseur = connexion.cursor()

    print("\nConnexion MySQL reussie !")

    # 3. Création de la dimension département
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS dim_departement (
            code_departement CHAR(2) PRIMARY KEY,
            nom_departement VARCHAR(100) NOT NULL
        )
    """)

    print("Table dim_departement : OK")

    # 4. Création de la dimension commune
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS dim_commune (
            code_insee CHAR(5) PRIMARY KEY,
            nom_commune VARCHAR(150) NOT NULL,
            code_departement CHAR(2) NOT NULL,

            FOREIGN KEY (code_departement)
                REFERENCES dim_departement(code_departement)
        )
    """)

    print("Table dim_commune : OK")

    # 5. Création de la dimension temps
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS dim_temps (
            annee SMALLINT PRIMARY KEY
        )
    """)

    print("Table dim_temps : OK")

    # 6. Création de la dimension type de logement
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS dim_type_logement (
            id_type INT PRIMARY KEY,
            type_logement VARCHAR(50) NOT NULL UNIQUE
        )
    """)

    print("Table dim_type_logement : OK")

    # 7. Création de la table de faits immobiliers
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS fait_immobilier (
            id_observation BIGINT AUTO_INCREMENT PRIMARY KEY,
            date_mutation DATE NOT NULL,
            annee SMALLINT NOT NULL,
            code_insee CHAR(5) NOT NULL,
            id_type INT NOT NULL,
            valeur_fonciere DECIMAL(15,2) NOT NULL,
            surface_reelle_bati DECIMAL(10,2) NOT NULL,
            nombre_pieces_principales INT,
            prix_m2 DECIMAL(12,2) NOT NULL,

            FOREIGN KEY (annee)
                REFERENCES dim_temps(annee),

            FOREIGN KEY (code_insee)
                REFERENCES dim_commune(code_insee),

            FOREIGN KEY (id_type)
                REFERENCES dim_type_logement(id_type)
        )
    """)

    print("Table fait_immobilier : OK")

    # 8. Création de la table des profils K-means
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS profils_clusters (
            cluster INT PRIMARY KEY,
            profil_immobilier VARCHAR(100) NOT NULL,
            nombre_communes INT,
            nombre_documents INT,
            prix_median_m2_moyen DECIMAL(12,2),
            surface_moyenne DECIMAL(10,2),
            pourcentage_appartements DECIMAL(6,2)
        )
    """)

    print("Table profils_clusters : OK")

    # 9. Création de la table des résultats K-means
    curseur.execute("""
        CREATE TABLE IF NOT EXISTS resultats_clustering (
            code_insee CHAR(5) PRIMARY KEY,
            cluster INT NOT NULL,
            nombre_documents INT,
            prix_moyen_m2 DECIMAL(12,2),
            prix_median_m2 DECIMAL(12,2),
            surface_moyenne DECIMAL(10,2),
            pourcentage_appartements DECIMAL(6,2),

            FOREIGN KEY (code_insee)
                REFERENCES dim_commune(code_insee),

            FOREIGN KEY (cluster)
                REFERENCES profils_clusters(cluster)
        )
    """)

    print("Table resultats_clustering : OK")

    # 10. Validation des opérations
    connexion.commit()

    # 11. Vérification des tables créées
    curseur.execute("SHOW TABLES")

    tables = curseur.fetchall()

    print("\nVERIFICATION DES TABLES")
    print("-" * 50)

    for table in tables:
        print(table[0])

    print("\nNombre total de tables :", len(tables))

    curseur.close()

except Error as erreur:
    print("Erreur MySQL :", erreur)

finally:
    # 12. Fermeture de la connexion
    if connexion is not None and connexion.is_connected():
        connexion.close()
        print("\nConnexion MySQL fermee.")