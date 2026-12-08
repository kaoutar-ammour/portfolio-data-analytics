# Importation des bibliothèques
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime

print("=" * 60)
print("PIPELINE ETL - PROJET BIG DATA IMMOBILIER IDF")
print("=" * 60)

# 1. Localisation du dossier principal du projet
racine = Path(__file__).resolve().parent

# 2. Enregistrement de l'heure de démarrage
debut = time.time()

print("Date :", datetime.now().strftime("%d/%m/%Y"))
print("Heure :", datetime.now().strftime("%H:%M:%S"))

# 3. Définition des étapes principales du projet
etapes = [
    ("Extraction des données",
     "01_extraction_lecture_dvf.py"),

    ("Filtrage géographique",
     "02_filtrage_geographique_dvf.py"),

    ("Diagnostic des données",
     "03_diagnostic_dvf.py"),

    ("Nettoyage et transformation",
     "04_nettoyage_transformation_dvf.py"),

    ("Vérification des données",
     "05_verification_donnees.py"),

    ("Vérification des anomalies",
     "06_verification_anomalies.py"),

    ("Préparation du prix au m2",
     "07_preparation_finale_prix_m2.py"),

    ("Connexion MongoDB Atlas",
     "08_connexion_mongodb_atlas.py"),

    ("Insertion MongoDB Atlas",
     "09_insertion_mongodb_atlas.py"),

    ("Export des données clustering",
     "12_export_donnees_clustering.py"),

    ("Standardisation des données",
     "13_standardisation_donnees.py"),

    ("Choix du nombre de clusters",
     "14_choix_nombre_clusters.py"),

    ("Clustering K-means",
     "15_clustering_kmeans.py"),

    ("Visualisation des clusters",
     "16_visualisation_clusters.py"),

    ("Connexion MySQL",
     "25_connexion_mysql.py"),

    ("Création de la base MySQL",
     "26_creation_base_mysql.py"),

    ("Création des tables MySQL",
     "27_creation_tables_mysql.py"),

    ("Alimentation des dimensions",
     "28_alimentation_dimensions_mysql.py"),

    ("Transfert MongoDB vers MySQL",
     "29_alimentation_faits_mysql.py"),

    ("Insertion des résultats K-means",
     "30_insertion_clustering_mysql.py"),

    ("Vérification globale MySQL",
     "31_verification_requetes_mysql.py")
]

# 4. Vérification de l'existence des scripts
print("\nVERIFICATION DES SCRIPTS")
print("-" * 60)

nombre_ok = 0
nombre_absents = 0

for nom, script in etapes:

    chemin = racine / script

    if chemin.exists():
        print(f"[OK] {nom}")
        nombre_ok += 1

    else:
        print(f"[ABSENT] {script}")
        nombre_absents += 1

print("\nScripts disponibles :", nombre_ok)
print("Scripts absents :", nombre_absents)

# 5. Sélection du mode d'exécution
print("\nMODE D'EXECUTION")
print("-" * 60)

print("1 - Verification uniquement")
print("2 - Execution automatique des controles")

choix = input("Votre choix (1 ou 2) : ").strip()

# 6. Sélection des scripts de contrôle
# Aucun script d'insertion n'est exécuté
controles = [
    "05_verification_donnees.py",
    "06_verification_anomalies.py",
    "30_verification_fichiers_clustering.py",
    "31_verification_requetes_mysql.py"
]

# 7. Exécution automatique des contrôles
if choix == "2":

    print("\nDEMARRAGE DES CONTROLES")
    print("-" * 60)

    for script in controles:

        chemin = racine / script

        if not chemin.exists():
            print("Script introuvable :", script)
            break

        print("\nExecution :", script)

        # Exécution avec le même interpréteur Python
        resultat = subprocess.run(
            [sys.executable, str(chemin)],
            cwd=str(racine)
        )

        # Arrêt si le script retourne une erreur
        if resultat.returncode != 0:
            print("Erreur : pipeline interrompu.")
            break

        print("Fin du script :", script)

    else:
        print("\nTous les scripts de controle ont ete executes.")

elif choix == "1":

    print("\nVerification uniquement.")
    print("Aucune donnee modifiee.")

else:

    print("\nChoix invalide.")

# 8. Calcul de la durée totale
duree = time.time() - debut

print("\n" + "=" * 60)
print("FIN DU PROGRAMME")
print("=" * 60)

print(f"Duree totale : {duree:.2f} secondes")