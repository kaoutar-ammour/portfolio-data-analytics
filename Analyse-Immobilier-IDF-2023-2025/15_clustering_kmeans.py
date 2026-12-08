# Importation des bibliothèques
import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Définition du dossier des résultats
dossier = Path(__file__).resolve().parent / "Data_resultats"

# 2. Lecture des données originales
df = pd.read_csv(
    dossier / "communes_clustering.csv",
    dtype={
        "code_insee": str,
        "code_departement": str
    }
)

# 3. Lecture des données standardisées
df_standardise = pd.read_csv(
    dossier / "communes_standardisees.csv",
    dtype={
        "code_insee": str,
        "code_departement": str
    }
)

# 4. Sélection des variables du clustering
variables = [
    "prix_median_m2",
    "surface_moyenne",
    "pourcentage_appartements"
]

X = df_standardise[variables]

print("CLUSTERING K-MEANS")
print("-" * 45)

print("Nombre de zones :", len(X))
print("Nombre de clusters : 3")

# 5. Création du modèle K-means
modele = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# 6. Entraînement et attribution des clusters
df_standardise["cluster"] = modele.fit_predict(X)

# 7. Association des clusters aux données originales
# Utilisation du code INSEE pour identifier chaque zone
df = df.merge(
    df_standardise[["code_insee", "cluster"]],
    on="code_insee",
    how="inner",
    validate="one_to_one"
)

# 8. Vérification du nombre de zones
print("\nNombre de zones classées :", len(df))

# 9. Evaluation du modèle
score = silhouette_score(
    X,
    df_standardise["cluster"]
)

print("Inertie :", round(modele.inertia_, 2))
print("Score de silhouette :", round(score, 4))

# 10. Répartition des zones par cluster
print("\nREPARTITION DES CLUSTERS")

print(
    df["cluster"]
    .value_counts()
    .sort_index()
)

# 11. Calcul des caractéristiques de chaque cluster
profils = df.groupby("cluster").agg(
    nombre_zones=("code_insee", "count"),
    nombre_documents=("nombre_documents", "sum"),
    prix_median_m2_moyen=("prix_median_m2", "mean"),
    surface_moyenne=("surface_moyenne", "mean"),
    pourcentage_appartements=(
        "pourcentage_appartements", "mean"
    )
).round(2).reset_index()

print("\nPROFILS DES CLUSTERS")
print("-" * 45)

print(profils.to_string(index=False))

# 12. Affichage de quelques communes par cluster
for cluster in range(3):

    print(f"\nEXEMPLES DU CLUSTER {cluster}")

    exemples = df[df["cluster"] == cluster]

    print(
        exemples[[
            "nom_commune",
            "code_departement",
            "prix_median_m2",
            "surface_moyenne",
            "pourcentage_appartements"
        ]].head(10).to_string(index=False)
    )

# 13. Exportation des communes avec leur cluster
df.to_csv(
    dossier / "communes_clusters.csv",
    index=False,
    encoding="utf-8-sig"
)

# 14. Exportation des profils des clusters
profils.to_csv(
    dossier / "profils_clusters.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCLUSTERING TERMINE")
print("-" * 45)
print("Fichier créé : communes_clusters.csv")
print("Fichier créé : profils_clusters.csv")