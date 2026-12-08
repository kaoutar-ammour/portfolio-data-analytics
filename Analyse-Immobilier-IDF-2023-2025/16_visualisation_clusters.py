# Importation des bibliothèques
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Définition du dossier des résultats
dossier = Path(__file__).resolve().parent / "Data_resultats"

# 2. Lecture des fichiers créés par le script 15
df = pd.read_csv(
    dossier / "communes_clusters.csv",
    dtype={
        "code_insee": str,
        "code_departement": str
    }
)

profils = pd.read_csv(
    dossier / "profils_clusters.csv"
).sort_values("cluster")

print("VISUALISATION DES CLUSTERS K-MEANS")
print("-" * 45)

print("Nombre de zones :", len(df))
print("Nombre de clusters :", df["cluster"].nunique())

# 3. Attribution des noms aux clusters
noms_clusters = {
    0: "Marché accessible - Maisons",
    1: "Marché intermédiaire",
    2: "Marché cher - Appartements"
}

# 4. Attribution des couleurs aux clusters
couleurs = {
    0: "#26966b",
    1: "#3979ad",
    2: "#e69a35"
}

df["profil_immobilier"] = df["cluster"].map(noms_clusters)

# 5. Graphique 1 : répartition des zones
repartition = df["cluster"].value_counts().sort_index()

plt.figure(figsize=(9, 6))

plt.pie(
    repartition.values,
    labels=[
        noms_clusters[k]
        for k in repartition.index
    ],
    colors=[
        couleurs[k]
        for k in repartition.index
    ],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Répartition des zones par cluster")
plt.tight_layout()

plt.savefig(
    dossier / "repartition_clusters.png",
    dpi=300
)

print("Graphique 1 créé : repartition_clusters.png")

# 6. Graphique 2 : comparaison des prix
plt.figure(figsize=(10, 6))

barres = plt.bar(
    profils["cluster"].map(noms_clusters),
    profils["prix_median_m2_moyen"],
    color=profils["cluster"].map(couleurs)
)

# Afficher les prix au-dessus des barres
plt.bar_label(
    barres,
    fmt="%.0f €",
    padding=4
)

plt.title("Comparaison des prix immobiliers par cluster")
plt.ylabel("Prix médian moyen au m² (€)")
plt.xticks(rotation=10)
plt.ylim(
    0,
    profils["prix_median_m2_moyen"].max() * 1.15
)

plt.tight_layout()

plt.savefig(
    dossier / "comparaison_prix_clusters.png",
    dpi=300
)

print("Graphique 2 créé : comparaison_prix_clusters.png")

# 7. Graphique 3 : nuage de points des clusters
plt.figure(figsize=(11, 7))

# Parcourir les trois groupes
for cluster in range(3):

    # Sélectionner les zones du cluster
    groupe = df[df["cluster"] == cluster]

    # Représenter chaque zone par un point
    plt.scatter(
        groupe["surface_moyenne"],
        groupe["prix_median_m2"],
        color=couleurs[cluster],
        label=noms_clusters[cluster],
        alpha=0.7,
        s=35
    )

plt.title("Segmentation du marché immobilier - K-means")
plt.xlabel("Surface moyenne des biens (m²)")
plt.ylabel("Prix médian au m² (€)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    dossier / "visualisation_kmeans.png",
    dpi=300
)

print("Graphique 3 créé : visualisation_kmeans.png")

# 8. Exportation des zones avec les noms des profils
df.to_csv(
    dossier / "communes_clusters_final.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nVISUALISATION TERMINEE")
print("-" * 45)
print("Nombre de zones :", len(df))
print("Nombre de graphiques créés : 3")
print("Fichier créé : communes_clusters_final.csv")

# 9. Affichage des graphiques dans PyCharm
plt.show()