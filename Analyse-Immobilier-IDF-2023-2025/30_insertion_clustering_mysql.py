# Importation des bibliothèques
import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

print("INSERTION DES RESULTATS K-MEANS DANS MYSQL")
print("-" * 50)

# 1. Localisation des fichiers CSV
racine = Path(__file__).resolve().parent
dossier = racine / "Data_resultats"

# 2. Lecture des profils des clusters
profils = pd.read_csv(
    dossier / "profils_clusters.csv",
    encoding="utf-8-sig"
)

# 3. Lecture des résultats par commune
communes = pd.read_csv(
    dossier / "communes_clusters_final.csv",
    encoding="utf-8-sig",
    dtype={"code_insee": str}
)

print("Nombre de profils :", len(profils))
print("Nombre de zones :", len(communes))

# 4. Récupération des noms des profils immobiliers
noms_profils = communes[
    ["cluster", "profil_immobilier"]
].drop_duplicates()

# 5. Ajout des noms des profils
profils = profils.merge(
    noms_profils,
    on="cluster",
    validate="one_to_one"
)

# 6. Adaptation du nom de la colonne à MySQL
profils = profils.rename(
    columns={
        "nombre_zones": "nombre_communes"
    }
)

# 7. Préparation des données des profils
donnees_profils = list(
    profils[
        [
            "cluster",
            "profil_immobilier",
            "nombre_communes",
            "nombre_documents",
            "prix_median_m2_moyen",
            "surface_moyenne",
            "pourcentage_appartements"
        ]
    ].itertuples(index=False, name=None)
)

# 8. Préparation des résultats par commune
donnees_communes = list(
    communes[
        [
            "code_insee",
            "cluster",
            "nombre_documents",
            "prix_moyen_m2",
            "prix_median_m2",
            "surface_moyenne",
            "pourcentage_appartements"
        ]
    ].itertuples(index=False, name=None)
)

# 9. Saisie sécurisée du mot de passe MySQL
mot_de_passe = getpass("Mot de passe MySQL : ")

connexion = None

try:
    # 10. Connexion à notre base MySQL
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=mot_de_passe,
        database="immobilier_idf_dw"
    )

    curseur = connexion.cursor()

    print("\nConnexion MySQL reussie !")

    # 11. Vérification des tables avant insertion
    for table in [
        "profils_clusters",
        "resultats_clustering"
    ]:
        curseur.execute(
            f"SELECT COUNT(*) FROM {table}"
        )

        if curseur.fetchone()[0] > 0:
            raise ValueError(
                f"La table {table} contient deja "
                "des donnees. Insertion annulee."
            )

    # 12. Insertion des trois profils immobiliers
    curseur.executemany("""
        INSERT INTO profils_clusters (
            cluster,
            profil_immobilier,
            nombre_communes,
            nombre_documents,
            prix_median_m2_moyen,
            surface_moyenne,
            pourcentage_appartements
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, donnees_profils)

    print("Insertion des profils : OK")

    # 13. Insertion des résultats par commune
    curseur.executemany("""
        INSERT INTO resultats_clustering (
            code_insee,
            cluster,
            nombre_documents,
            prix_moyen_m2,
            prix_median_m2,
            surface_moyenne,
            pourcentage_appartements
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, donnees_communes)

    print("Insertion des zones : OK")

    # 14. Vérification du nombre de lignes
    curseur.execute(
        "SELECT COUNT(*) FROM profils_clusters"
    )

    nombre_profils = curseur.fetchone()[0]

    curseur.execute(
        "SELECT COUNT(*) FROM resultats_clustering"
    )

    nombre_zones = curseur.fetchone()[0]

    # 15. Contrôle avant validation
    if nombre_profils != 3 or nombre_zones != 689:
        raise ValueError(
            "Nombre de lignes incorrect."
        )

    # 16. Validation définitive des insertions
    connexion.commit()

    print("\nVERIFICATION DES INSERTIONS")
    print("-" * 50)
    print("Profils clusters :", nombre_profils)
    print("Zones classees :", nombre_zones)

    # 17. Vérification avec une jointure SQL
    print("\nREPARTITION DES CLUSTERS")
    print("-" * 50)

    curseur.execute("""
        SELECT
            p.cluster,
            p.profil_immobilier,
            COUNT(r.code_insee) AS nombre_zones,
            SUM(r.nombre_documents) AS observations
        FROM profils_clusters p
        INNER JOIN resultats_clustering r
            ON p.cluster = r.cluster
        GROUP BY
            p.cluster,
            p.profil_immobilier
        ORDER BY p.cluster
    """)

    for ligne in curseur.fetchall():
        print(ligne)

    print("\nINSERTION TERMINEE AVEC SUCCES")

    curseur.close()

except Exception as erreur:

    print("Erreur :", erreur)

    # Annulation des opérations non validées
    if connexion is not None:
        connexion.rollback()

finally:

    # 18. Fermeture de la connexion
    if connexion is not None:
        connexion.close()
        print("\nConnexion MySQL fermee.")