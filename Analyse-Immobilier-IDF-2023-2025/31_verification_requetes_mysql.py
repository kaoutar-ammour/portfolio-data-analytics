# Importation des bibliothèques
import mysql.connector
import pandas as pd
import sys
from getpass import getpass

print("VERIFICATION GLOBALE MYSQL")
print("-" * 60)

# 1. Saisie sécurisée du mot de passe
mot_de_passe = getpass("Mot de passe MySQL : ")

connexion = None

try:
    # 2. Connexion à la base de données
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=mot_de_passe,
        database="immobilier_idf_dw"
    )

    curseur = connexion.cursor()

    print("\nConnexion MySQL reussie !")

    # 3. Fonction pour exécuter et afficher une requête SQL
    def afficher_requete(titre, requete):

        print("\n" + titre)
        print("-" * 60)

        curseur.execute(requete)

        resultats = curseur.fetchall()

        # Récupération des noms des colonnes
        colonnes = [
            colonne[0]
            for colonne in curseur.description
        ]

        # Transformation des résultats en DataFrame
        df = pd.DataFrame(
            resultats,
            columns=colonnes
        )

        print(df.to_string(index=False))

    # 4. Vérification du nombre de lignes des tables
    print("\nVOLUMETRIE DES TABLES")
    print("-" * 60)

    tables = [
        "dim_departement",
        "dim_commune",
        "dim_temps",
        "dim_type_logement",
        "fait_immobilier",
        "profils_clusters",
        "resultats_clustering"
    ]

    for table in tables:

        curseur.execute(
            f"SELECT COUNT(*) FROM {table}"
        )

        nombre = curseur.fetchone()[0]

        print(f"{table} : {nombre}")

    # 5. Indicateurs immobiliers globaux
    afficher_requete(
        "INDICATEURS GLOBAUX",
        """
        SELECT
            COUNT(*) AS nombre_observations,
            ROUND(AVG(prix_m2), 2)
                AS prix_moyen_m2,
            ROUND(MIN(prix_m2), 2)
                AS prix_minimum_m2,
            ROUND(MAX(prix_m2), 2)
                AS prix_maximum_m2,
            ROUND(AVG(surface_reelle_bati), 2)
                AS surface_moyenne
        FROM fait_immobilier
        """
    )

    # 6. Evolution des prix par année
    afficher_requete(
        "EVOLUTION ANNUELLE DES PRIX",
        """
        SELECT
            annee,
            COUNT(*) AS nombre_observations,
            ROUND(AVG(prix_m2), 2)
                AS prix_moyen_m2
        FROM fait_immobilier
        GROUP BY annee
        ORDER BY annee
        """
    )

    # 7. Analyse des prix par département
    afficher_requete(
        "ANALYSE PAR DEPARTEMENT",
        """
        SELECT
            d.code_departement,
            d.nom_departement,
            COUNT(*) AS nombre_observations,
            ROUND(AVG(f.prix_m2), 2)
                AS prix_moyen_m2
        FROM fait_immobilier f
        INNER JOIN dim_commune c
            ON f.code_insee = c.code_insee
        INNER JOIN dim_departement d
            ON c.code_departement = d.code_departement
        GROUP BY
            d.code_departement,
            d.nom_departement
        ORDER BY prix_moyen_m2 DESC
        """
    )

    # 8. Comparaison maisons et appartements
    afficher_requete(
        "ANALYSE PAR TYPE DE LOGEMENT",
        """
        SELECT
            t.type_logement,
            COUNT(*) AS nombre_observations,
            ROUND(AVG(f.prix_m2), 2)
                AS prix_moyen_m2,
            ROUND(AVG(f.surface_reelle_bati), 2)
                AS surface_moyenne
        FROM fait_immobilier f
        INNER JOIN dim_type_logement t
            ON f.id_type = t.id_type
        GROUP BY t.type_logement
        ORDER BY prix_moyen_m2 DESC
        """
    )

    # 9. Analyse des profils immobiliers K-means
    afficher_requete(
        "RESULTATS DU CLUSTERING K-MEANS",
        """
        SELECT
            cluster,
            profil_immobilier,
            nombre_communes,
            nombre_documents,
            prix_median_m2_moyen,
            surface_moyenne,
            pourcentage_appartements
        FROM profils_clusters
        ORDER BY cluster
        """
    )

    # 10. Vérification des zones classées
    afficher_requete(
        "VERIFICATION DES ZONES CLASSEES",
        """
        SELECT
            COUNT(*) AS nombre_zones,
            SUM(nombre_documents)
                AS observations_representees
        FROM resultats_clustering
        """
    )

    print("\nVERIFICATION TERMINEE AVEC SUCCES")

    curseur.close()

except Exception as erreur:

    print("Erreur :", erreur)

    # Signalement de l'erreur au pipeline principal
    # Le code 1 indique que le script a échoué
    sys.exit(1)

finally:

    # 11. Fermeture de la connexion
    if connexion is not None:
        connexion.close()
        print("\nConnexion MySQL fermee.")