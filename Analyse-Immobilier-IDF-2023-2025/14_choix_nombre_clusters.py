# Importation des bibliothèques
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 1. Définition du dossier des résultats
dossier = Path(__file__).resolve().parent / "Data_resultats"

# 2. Lecture des données standardisées
df = pd.read_csv(
    dossier / "communes_standardisees.csv",
    dtype={
        "code_insee": str,
        "code_departement": str
    }
)

# 3. Sélection des variables du clustering
variables = [
    "prix_median_m2",
    "surface_moyenne",
    "pourcentage_appartements"
]

X = df[variables]

# 4. Initialisation des listes de résultats
inerties = []
silhouettes = []
resultats = []

print("CHOIX DU NOMBRE DE CLUSTERS")
print("-" * 45)

print("Nombre de zones :", len(X))

# 5. Tester différents nombres de clusters
for k in range(2, 11):

    # Création du modèle K-means
    modele = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    # Entraînement du modèle
    labels = modele.fit_predict(X)

    # Calcul de l'inertie
    inertie = modele.inertia_

    # Calcul du score de silhouette
    silhouette = silhouette_score(X, labels)

    # Conservation des résultats
    inerties.append(inertie)
    silhouettes.append(silhouette)

    resultats.append({
        "nombre_clusters": k,
        "inertie": inertie,
        "score_silhouette": silhouette
    })

    print(
        f"K = {k} | "
        f"Inertie = {inertie:.2f} | "
        f"Silhouette = {silhouette:.4f}"
    )

# 6. Identifier le meilleur score de silhouette
meilleur_k = list(range(2, 11))[
    silhouettes.index(max(silhouettes))
]

print("\nMEILLEUR SCORE DE SILHOUETTE")
print("Nombre de clusters :", meilleur_k)
print("Score :", round(max(silhouettes), 4))

# 7. Exporter les résultats statistiques
df_resultats = pd.DataFrame(resultats)

df_resultats.to_csv(
    dossier / "evaluation_clusters.csv",
    index=False,
    encoding="utf-8-sig"
)

# 8. Créer le graphique de la méthode du coude
plt.figure(figsize=(9, 5))

plt.plot(range(2, 11), inerties, marker="o")

plt.title("Méthode du coude - Immobilier IDF")
plt.xlabel("Nombre de clusters (K)")
plt.ylabel("Inertie")
plt.xticks(range(2, 11))
plt.grid(True)
plt.tight_layout()

plt.savefig(
    dossier / "methode_du_coude.png",
    dpi=300
)

# 9. Créer le graphique du score de silhouette
plt.figure(figsize=(9, 5))

plt.plot(range(2, 11), silhouettes, marker="o")

plt.title("Score de silhouette - Immobilier IDF")
plt.xlabel("Nombre de clusters (K)")
plt.ylabel("Score de silhouette")
plt.xticks(range(2, 11))
plt.grid(True)
plt.tight_layout()

plt.savefig(
    dossier / "score_silhouette.png",
    dpi=300
)

print("\nANALYSE TERMINEE")
print("Les résultats et graphiques ont été enregistrés.")

# 10. Afficher les graphiques
plt.show()