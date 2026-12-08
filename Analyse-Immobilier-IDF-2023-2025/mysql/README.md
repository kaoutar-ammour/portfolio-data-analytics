# MySQL - Entrepôt de données immobilières



## 1. Objectif



MySQL est utilisé comme entrepôt de données relationnel

pour centraliser les observations immobilières et les

résultats du Machine Learning.



Il constitue la source de données utilisée par Power BI

pour la création des tableaux de bord interactifs.



## 2. Configuration



- SGBD : MySQL

- Version utilisée : 8.0.46

- Hébergement : serveur local

- Port : 3306

- Base de données : immobilier_idf_dw

- Bibliothèque Python : mysql-connector-python

- Nombre de tables : 7

- Modélisation : schéma en flocon pour la dimension géographique



## 3. Architecture de l'entrepôt



```mermaid

erDiagram

&#x20;   dim_departement ||--o{ dim_commune : contient

&#x20;   dim_commune ||--o{ fait_immobilier : localise

&#x20;   dim_temps ||--o{ fait_immobilier : date

&#x20;   dim_type_logement ||--o{ fait_immobilier : caracterise

&#x20;   dim_commune ||--o| resultats_clustering : classification

&#x20;   profils_clusters ||--o{ resultats_clustering : regroupe

```



## 4. Structure des tables



### dim_departement



Dimension des départements franciliens.



- code_departement : clé primaire

- nom_departement



Nombre de lignes : 8.



### dim_commune



Dimension géographique des communes et arrondissements.



- code_insee : clé primaire

- nom_commune

- code_departement : clé étrangère



Nombre de lignes : 1 281.



### dim_temps



Dimension temporelle.



- annee : clé primaire



Nombre de lignes : 3.



Années étudiées : 2023, 2024 et 2025.



### dim_type_logement



Dimension des types de logements.



- id_type : clé primaire

- type_logement



Nombre de lignes : 2.



Types de logements : Maison et Appartement.



### fait_immobilier



Table de faits contenant les observations immobilières

retenues après les contrôles de qualité.



- id_observation : clé primaire

- date_mutation

- annee : clé étrangère

- code_insee : clé étrangère

- id_type : clé étrangère

- valeur_fonciere

- surface_reelle_bati

- nombre_pieces_principales

- prix_m2



Nombre de lignes : 344 117.



### profils_clusters



Table contenant les caractéristiques des trois profils

immobiliers obtenus avec K-means.



- cluster : clé primaire

- profil_immobilier

- nombre_communes

- nombre_documents

- prix_median_m2_moyen

- surface_moyenne

- pourcentage_appartements



Nombre de lignes : 3.



### resultats_clustering



Table contenant la classification des zones géographiques.



- code_insee : clé primaire et clé étrangère

- cluster : clé étrangère

- nombre_documents

- prix_moyen_m2

- prix_median_m2

- surface_moyenne

- pourcentage_appartements



Nombre de lignes : 689.



## 5. Alimentation de l'entrepôt



Les dimensions sont alimentées à partir du fichier CSV

préparé avec Python et des référentiels du projet.



La table fait_immobilier est alimentée directement

depuis MongoDB Atlas.



Les observations sont filtrées selon les critères suivants :



- Vente non ambiguë.

- Prix au m² supérieur ou égal à 612,13 euros.

- Prix au m² inférieur ou égal à 18 391,34 euros.



L'insertion est réalisée par lots de 5 000 observations.



Les résultats du Machine Learning sont importés depuis :



- profils_clusters.csv

- communes_clusters_final.csv



## 6. Volumétrie finale



| Table | Nombre de lignes |
|---|---:|
| dim_departement | 8 |
| dim_commune | 1 281 |
| dim_temps | 3 |
| dim_type_logement | 2 |
| fait_immobilier | 344 117 |
| profils_clusters | 3 |
| resultats_clustering | 689 |
| Total | 346 103 |



## 7. Contrôle de cohérence



| Indicateur | MongoDB Atlas | MySQL |
|---|---:|---:|
| Observations retenues | 344 117 | 344 117 |
| Prix moyen au m² | 5 794,44 | 5 794,44 |
| Prix minimum au m² | 612,24 | 612,24 |
| Prix maximum au m² | 18 388,89 | 18 388,89 |



Les contrôles confirment la cohérence des volumes

et des indicateurs agrégés entre les deux bases.



## 8. Exemples de requêtes SQL



### Nombre d'observations



```sql

SELECT COUNT(*) AS nombre_observations

FROM fait_immobilier;

```



### Indicateurs globaux



```sql

SELECT

&#x20;   COUNT(*) AS nombre_observations,

&#x20;   ROUND(AVG(prix_m2), 2) AS prix_moyen_m2,

&#x20;   MIN(prix_m2) AS prix_minimum_m2,

&#x20;   MAX(prix_m2) AS prix_maximum_m2,

&#x20;   ROUND(AVG(surface_reelle_bati), 2) AS surface_moyenne

FROM fait_immobilier;

```



### Évolution annuelle des prix



```sql

SELECT

&#x20;   annee,

&#x20;   COUNT(*) AS nombre_observations,

&#x20;   ROUND(AVG(prix_m2), 2) AS prix_moyen_m2

FROM fait_immobilier

GROUP BY annee

ORDER BY annee;

```



### Analyse par département



```sql

SELECT

&#x20;   d.nom_departement,

&#x20;   COUNT(*) AS nombre_observations,

&#x20;   ROUND(AVG(f.prix_m2), 2) AS prix_moyen_m2

FROM fait_immobilier f

JOIN dim_commune c

&#x20;   ON f.code_insee = c.code_insee

JOIN dim_departement d

&#x20;   ON c.code_departement = d.code_departement

GROUP BY d.code_departement, d.nom_departement

ORDER BY prix_moyen_m2 DESC;

```



### Comparaison des types de logements



```sql

SELECT

&#x20;   t.type_logement,

&#x20;   COUNT(*) AS nombre_observations,

&#x20;   ROUND(AVG(f.prix_m2), 2) AS prix_moyen_m2,

&#x20;   ROUND(AVG(f.surface_reelle_bati), 2) AS surface_moyenne

FROM fait_immobilier f

JOIN dim_type_logement t

&#x20;   ON f.id_type = t.id_type

GROUP BY t.type_logement;

```



### Consultation des profils immobiliers



```sql

SELECT *

FROM profils_clusters

ORDER BY cluster;

```



## 9. Scripts Python associés



- 25_connexion_mysql.py

- 26_creation_base_mysql.py

- 27_creation_tables_mysql.py

- 28_alimentation_dimensions_mysql.py

- 29_alimentation_faits_mysql.py

- 30_verification_fichiers_clustering.py

- 30_insertion_clustering_mysql.py

- 31_verification_requetes_mysql.py



## 10. Sécurité



Les mots de passe sont demandés à l'exécution

avec la fonction getpass().



Les paramètres de connexion doivent être adaptés

à l'environnement de chaque utilisateur.



## 11. Connexion à Power BI



Power BI est connecté à MySQL en mode Importation.



Les sept tables sont intégrées dans le modèle de données.



Power Query est utilisé pour préparer les données

et vérifier leurs types.



Les mesures DAX permettent de calculer les indicateurs

et de construire quatre tableaux de bord interactifs.



## 12. Conclusion



L'entrepôt MySQL permet de structurer les données,

de garantir leur intégrité référentielle et de faciliter

leur exploitation dans Power BI.



Il assure la liaison entre le traitement Big Data,

le Machine Learning et la restitution décisionnelle.





