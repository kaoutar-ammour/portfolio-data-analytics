# Importation des bibliothèques
from pymongo import MongoClient
from urllib.parse import quote_plus
import mysql.connector
from getpass import getpass

print("TRANSFERT MONGODB ATLAS VERS MYSQL")
print("-" * 50)

# 1. Paramètres de connexion MongoDB Atlas
utilisateur_atlas = "VOTRE_UTILISATEUR"

mot_de_passe_atlas = quote_plus(
    getpass("Mot de passe MongoDB Atlas : ")
)

uri = (
    f"mongodb+srv://{utilisateur_atlas}:"
    f"{mot_de_passe_atlas}"
    "@VOTRE_CLUSTER.mongodb.net/"
)

# 2. Mot de passe MySQL
mot_de_passe_mysql = getpass(
    "Mot de passe MySQL : "
)

client = None
connexion = None

try:
    # 3. Connexion à MongoDB Atlas
    client = MongoClient(
        uri,
        serverSelectionTimeoutMS=10000
    )

    client.admin.command("ping")

    collection = client[
        "immobilier_idf"
    ]["transactions_dvf"]

    print("\nConnexion MongoDB Atlas reussie !")

    # 4. Connexion à MySQL
    connexion = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=mot_de_passe_mysql,
        database="immobilier_idf_dw"
    )

    curseur = connexion.cursor()

    print("Connexion MySQL reussie !")

    # 5. Vérification que la table est vide
    # Cette vérification évite une double insertion
    curseur.execute(
        "SELECT COUNT(*) FROM fait_immobilier"
    )

    nombre_existant = curseur.fetchone()[0]

    if nombre_existant > 0:
        raise ValueError(
            "La table contient deja des donnees. "
            "Insertion annulee pour eviter les doublons."
        )

    # 6. Filtrage des observations exploitables
    filtre = {
        "vente_ambigue": False,
        "prix_m2": {
            "$gte": 612.13,
            "$lte": 18391.34
        }
    }

    # 7. Sélection des champs nécessaires
    projection = {
        "_id": 0,
        "date_mutation": 1,
        "annee": 1,
        "code_insee": 1,
        "type_local": 1,
        "valeur_fonciere": 1,
        "surface_reelle_bati": 1,
        "nombre_pieces_principales": 1,
        "prix_m2": 1
    }

    total = collection.count_documents(filtre)

    print("\nEXTRACTION DES DONNEES")
    print("-" * 50)
    print("Documents a transferer :", total)

    # 8. Correspondance des types de logements
    types_logement = {
        "Maison": 1,
        "Appartement": 2
    }

    # 9. Préparation de la requête SQL
    requete = """
        INSERT INTO fait_immobilier (
            date_mutation,
            annee,
            code_insee,
            id_type,
            valeur_fonciere,
            surface_reelle_bati,
            nombre_pieces_principales,
            prix_m2
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s, %s
        )
    """

    # 10. Lecture et insertion par lots
    taille_lot = 5000
    lot = []
    nombre_insere = 0

    print("\nDEMARRAGE DU TRANSFERT")
    print("-" * 50)

    documents = collection.find(
        filtre,
        projection
    ).batch_size(taille_lot)

    for document in documents:

        # Transformation de la date MongoDB
        date_mutation = document[
            "date_mutation"
        ].date()

        # Transformation du type de logement
        id_type = types_logement[
            document["type_local"]
        ]

        # Préparation d'une ligne MySQL
        ligne = (
            date_mutation,
            int(document["annee"]),
            document["code_insee"],
            id_type,
            document["valeur_fonciere"],
            document["surface_reelle_bati"],
            document.get(
                "nombre_pieces_principales"
            ),
            document["prix_m2"]
        )

        lot.append(ligne)

        # Insertion lorsque le lot est complet
        if len(lot) >= taille_lot:

            curseur.executemany(requete, lot)

            nombre_insere += len(lot)

            print(
                f"Progression : "
                f"{nombre_insere} / {total}"
            )

            lot.clear()

    # 11. Insertion du dernier lot
    if lot:

        curseur.executemany(requete, lot)

        nombre_insere += len(lot)

    # 12. Vérification avant validation
    curseur.execute(
        "SELECT COUNT(*) FROM fait_immobilier"
    )

    total_mysql = curseur.fetchone()[0]

    if total_mysql != total:
        raise ValueError(
            "Difference entre MongoDB et MySQL."
        )

    # 13. Validation définitive des insertions
    connexion.commit()

    print("\nTRANSFERT TERMINE")
    print("-" * 50)
    print("Documents MongoDB :", total)
    print("Lignes MySQL :", total_mysql)
    print("Difference :", total - total_mysql)
    print("Statut : OK")

    curseur.close()

except Exception as erreur:

    print("\nErreur :", erreur)

    # Annulation des insertions non validées
    if connexion is not None:
        connexion.rollback()
        print("Insertions annulees.")

finally:

    # 14. Fermeture des connexions
    if client is not None:
        client.close()
        print("\nConnexion MongoDB fermee.")

    if connexion is not None:
        connexion.close()
        print("Connexion MySQL fermee.")
