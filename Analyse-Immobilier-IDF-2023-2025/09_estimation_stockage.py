# Importer les bibliothèques nécessaires
import pandas as pd
from pathlib import Path
from bson import BSON, ObjectId

# Localiser le fichier CSV final
fichier = (
    Path(__file__).resolve().parent
    / "Data_resultats"
    / "dvf_idf_final_2023_2025.csv"
)

# Lire les données en conservant les codes au format texte
df = pd.read_csv(
    fichier,
    encoding="utf-8-sig",
    dtype={
        "code_postal": str,
        "code_departement": str,
        "code_commune": str,
        "code_insee": str
    }
)

# Sélectionner un échantillon représentatif
echantillon = df.sample(
    n=min(10000, len(df)),
    random_state=42
)

# Remplacer les valeurs manquantes par None
echantillon = echantillon.astype(object)
echantillon = echantillon.where(
    pd.notna(echantillon), None
)

# Convertir les lignes en documents MongoDB
documents = echantillon.to_dict("records")

# Estimer la taille des documents au format BSON
taille_totale = 0

for document in documents:
    document["_id"] = ObjectId()
    taille_totale += len(BSON.encode(document))

# Calculer la taille moyenne d'un document
taille_moyenne = taille_totale / len(documents)

# Estimer la taille de l'ensemble des données
taille_estimee = (
    taille_moyenne * len(df) / (1024 ** 2)
)

# Afficher les résultats
print("ESTIMATION DU STOCKAGE MONGODB")
print("-" * 40)

print("Nombre de documents :", len(df))
print("Taille moyenne en octets :", round(taille_moyenne, 2))
print("Taille BSON estimee en Mio :", round(taille_estimee, 2))

print("Capacite affichee du cluster : 512 Mo")

print("\nESTIMATION TERMINEE")
