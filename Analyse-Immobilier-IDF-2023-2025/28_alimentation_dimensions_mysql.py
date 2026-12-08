# Importation des bibliothèques
import pandas as pd
import mysql.connector
from mysql.connector import Error
from pathlib import Path
from getpass import getpass

print("ALIMENTATION DES DIMENSIONS MYSQL")
print("-" * 50)

# 1. Localisation du fichier CSV final
racine = Path(__file__).resolve().parent

fichier = (
    racine / "Data_resultats"
    / "dvf_idf_final_2023_2025.csv"
)

# 2. Lecture des informations géographiques
df = pd.read_csv(
    fichier,
    encoding="utf-8-sig",
    usecols=[
        "code_insee",
        "nom_commune",
        "code_departement"
    ],
    dtype=str
)

# 3. Préparation de la dimension département
departements = [
    ("75", "Paris"),
    ("77", "Seine-et-Marne"),
    ("78", "Yvelines"),
    ("91", "Essonne"),
    ("92", "Hauts-de-Seine"),
    ("93", "Seine-Saint-Denis"),
    ("94", "Val-de-Marne"),
    ("95", "Val-d'Oise")
]

# 4. Préparation de la dimension commune
# Suppression des lignes géographiques incomplètes
communes = df.dropna().copy()

# Conservation d'un seul nom par code INSEE
# On privilégie le nom le plus fréquent
communes = (
    communes.groupby(
        ["code_insee", "nom_commune", "code_departement"]
    )
    .size()
    .reset_index(name="frequence")
    .sort_values("frequence", ascending=False)
    .drop_duplicates(subset=["code_insee"])
    .sort_values("code_insee")
)

# Conversion des données en liste de tuples
donnees_communes = list(
    communes[
        ["code_insee", "nom_commune", "code_departement"]
    ].itertuples(index=False, name=None)
)

# 5. Préparation de la dimension temps
annees = [
    (2023,),
    (2024,),
    (2025,)
]

# 6. Préparation de la dimension type de logement
types_logement = [
    (1, "Maison"),
    (2, "Appartement")
]

# 7. Saisie sécurisée du mot de passe
mot_de_passe = getpass("Mot de passe MySQL : ")

connexion = None

try:
    # 8. Connexion à notre base MySQL
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=mot_de_passe,
        database="immobilier_idf_dw"
    )

    curseur = connexion.cursor()

    print("\nConnexion MySQL reussie !")

    # 9. Insertion des départements
    curseur.executemany("""
        INSERT INTO dim_departement (
            code_departement,
            nom_departement
        )
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE
            nom_departement = VALUES(nom_departement)
    """, departements)

    print("Dimension departement : OK")

    # 10. Insertion des communes
    curseur.executemany("""
        INSERT INTO dim_commune (
            code_insee,
            nom_commune,
            code_departement
        )
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
            nom_commune = VALUES(nom_commune),
            code_departement = VALUES(code_departement)
    """, donnees_communes)

    print("Dimension commune : OK")

    # 11. Insertion des années
    curseur.executemany("""
        INSERT INTO dim_temps (annee)
        VALUES (%s)
        ON DUPLICATE KEY UPDATE
            annee = VALUES(annee)
    """, annees)

    print("Dimension temps : OK")

    # 12. Insertion des types de logements
    curseur.executemany("""
        INSERT INTO dim_type_logement (
            id_type,
            type_logement
        )
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE
            type_logement = VALUES(type_logement)
    """, types_logement)

    print("Dimension type logement : OK")

    # 13. Enregistrement des données
    connexion.commit()

    # 14. Vérification du nombre de lignes
    print("\nVERIFICATION DES DIMENSIONS")
    print("-" * 50)

    tables = [
        "dim_departement",
        "dim_commune",
        "dim_temps",
        "dim_type_logement"
    ]

    for table in tables:
        curseur.execute(f"SELECT COUNT(*) FROM {table}")
        nombre = curseur.fetchone()[0]

        print(f"{table} : {nombre} lignes")

    # 15. Affichage de cinq communes
    print("\nEXEMPLE DE COMMUNES")
    print("-" * 50)

    curseur.execute("""
        SELECT
            code_insee,
            nom_commune,
            code_departement
        FROM dim_commune
        ORDER BY code_insee
        LIMIT 5
    """)

    for ligne in curseur.fetchall():
        print(ligne)

    curseur.close()

except Error as erreur:
    print("Erreur MySQL :", erreur)

    # Annulation des insertions en cas d'erreur
    if connexion is not None:
        connexion.rollback()

finally:
    # 16. Fermeture de la connexion
    if connexion is not None and connexion.is_connected():
        connexion.close()
        print("\nConnexion MySQL fermee.")