\# MySQL - Entrepôt de données immobilières



\## 1. Objectif



MySQL est utilisé comme entrepôt de données relationnel

pour centraliser les observations immobilières et les

résultats du Machine Learning.



Il constitue la source de données utilisée par Power BI

pour la création des tableaux de bord interactifs.



\## 2. Configuration



\- SGBD : MySQL

\- Version utilisée : 8.0.46

\- Hébergement : serveur local

\- Port : 3306

\- Base de données : immobilier\_idf\_dw

\- Bibliothèque Python : mysql-connector-python

\- Nombre de tables : 7

\- Modélisation : schéma en flocon pour la dimension géographique



\## 3. Architecture de l'entrepôt



```mermaid

erDiagram

&#x20;   dim\_departement ||--o{ dim\_commune : contient

&#x20;   dim\_commune ||--o{ fait\_immobilier : localise

&#x20;   dim\_temps ||--o{ fait\_immobilier : date

&#x20;   dim\_type\_logement ||--o{ fait\_immobilier : caracterise

&#x20;   dim\_commune ||--o| resultats\_clustering : classification

&#x20;   profils\_clusters ||--o{ resultats\_clustering : regroupe

```



\## 4. Structure des tables



\### dim\_departement



Dimension des départements franciliens.



\- code\_departement : clé primaire

\- nom\_departement



Nombre de lignes : 8.



\### dim\_commune



Dimension géographique des communes et arrondissements.



\- code\_insee : clé primaire

\- nom\_commune

\- code\_departement : clé étrangère



Nombre de lignes : 1 281.



\### dim\_temps



Dimension temporelle.



\- annee : clé primaire



Nombre de lignes : 3.



Années étudiées : 2023, 2024 et 2025.



\### dim\_type\_logement



Dimension des types de logements.



\- id\_type : clé primaire

\- type\_logement



Nombre de lignes : 2.



Types de logements : Maison et Appartement.



\### fait\_immobilier



Table de faits contenant les observations immobilières

retenues après les contrôles de qualité.



\- id\_observation : clé primaire

\- date\_mutation

\- annee : clé étrangère

\- code\_insee : clé étrangère

\- id\_type : clé étrangère

\- valeur\_fonciere

\- surface\_reelle\_bati

\- nombre\_pieces\_principales

\- prix\_m2



Nombre de lignes : 344 117.



\### profils\_clusters



Table contenant les caractéristiques des trois profils

immobiliers obtenus avec K-means.



\- cluster : clé primaire

\- profil\_immobilier

\- nombre\_communes

\- nombre\_documents

\- prix\_median\_m2\_moyen

\- surface\_moyenne

\- pourcentage\_appartements



Nombre de lignes : 3.



\### resultats\_clustering



Table contenant la classification des zones géographiques.



\- code\_insee : clé primaire et clé étrangère

\- cluster : clé étrangère

\- nombre\_documents

\- prix\_moyen\_m2

\- prix\_median\_m2

\- surface\_moyenne

\- pourcentage\_appartements



Nombre de lignes : 689.



\## 5. Alimentation de l'entrepôt



Les dimensions sont alimentées à partir du fichier CSV

préparé avec Python et des référentiels du projet.



La table fait\_immobilier est alimentée directement

depuis MongoDB Atlas.



Les observations sont filtrées selon les critères suivants :



\- Vente non ambiguë.

\- Prix au m² supérieur ou égal à 612,13 euros.

\- Prix au m² inférieur ou égal à 18 391,34 euros.



L'insertion est réalisée par lots de 5 000 observations.



Les résultats du Machine Learning sont importés depuis :



\- profils\_clusters.csv

\- communes\_clusters\_final.csv



\## 6. Volumétrie finale



| Table | Nombre de lignes |

|---|---:|

| dim\_departement | 8 |

| dim\_commune | 1 281 |

| dim\_temps | 3 |

| dim\_type\_logement | 2 |

| fait\_immobilier | 344 117 |

| profils\_clusters | 3 |

| resultats\_clustering | 689 |

| Total | 346 103 |



\## 7. Contrôle de cohérence



| Indicateur | MongoDB Atlas | MySQL |

|---|---:|---:|

| Observations retenues | 344 117 | 344 117 |

| Prix moyen au m² | 5 794,44 | 5 794,44 |

| Prix minimum au m² | 612,24 | 612,24 |

| Prix maximum au m² | 18 388,89 | 18 388,89 |



Les contrôles confirment la cohérence des volumes

et des indicateurs agrégés entre les deux bases.



\## 8. Exemples de requêtes SQL



\### Nombre d'observations



```sql

SELECT COUNT(\*) AS nombre\_observations

FROM fait\_immobilier;

```



\### Indicateurs globaux



```sql

SELECT

&#x20;   COUNT(\*) AS nombre\_observations,

&#x20;   ROUND(AVG(prix\_m2), 2) AS prix\_moyen\_m2,

&#x20;   MIN(prix\_m2) AS prix\_minimum\_m2,

&#x20;   MAX(prix\_m2) AS prix\_maximum\_m2,

&#x20;   ROUND(AVG(surface\_reelle\_bati), 2) AS surface\_moyenne

FROM fait\_immobilier;

```



\### Évolution annuelle des prix



```sql

SELECT

&#x20;   annee,

&#x20;   COUNT(\*) AS nombre\_observations,

&#x20;   ROUND(AVG(prix\_m2), 2) AS prix\_moyen\_m2

FROM fait\_immobilier

GROUP BY annee

ORDER BY annee;

```



\### Analyse par département



```sql

SELECT

&#x20;   d.nom\_departement,

&#x20;   COUNT(\*) AS nombre\_observations,

&#x20;   ROUND(AVG(f.prix\_m2), 2) AS prix\_moyen\_m2

FROM fait\_immobilier f

JOIN dim\_commune c

&#x20;   ON f.code\_insee = c.code\_insee

JOIN dim\_departement d

&#x20;   ON c.code\_departement = d.code\_departement

GROUP BY d.code\_departement, d.nom\_departement

ORDER BY prix\_moyen\_m2 DESC;

```



\### Comparaison des types de logements



```sql

SELECT

&#x20;   t.type\_logement,

&#x20;   COUNT(\*) AS nombre\_observations,

&#x20;   ROUND(AVG(f.prix\_m2), 2) AS prix\_moyen\_m2,

&#x20;   ROUND(AVG(f.surface\_reelle\_bati), 2) AS surface\_moyenne

FROM fait\_immobilier f

JOIN dim\_type\_logement t

&#x20;   ON f.id\_type = t.id\_type

GROUP BY t.type\_logement;

```



\### Consultation des profils immobiliers



```sql

SELECT \*

FROM profils\_clusters

ORDER BY cluster;

```



\## 9. Scripts Python associés



\- 25\_connexion\_mysql.py

\- 26\_creation\_base\_mysql.py

\- 27\_creation\_tables\_mysql.py

\- 28\_alimentation\_dimensions\_mysql.py

\- 29\_alimentation\_faits\_mysql.py

\- 30\_verification\_fichiers\_clustering.py

\- 30\_insertion\_clustering\_mysql.py

\- 31\_verification\_requetes\_mysql.py



\## 10. Sécurité



Les mots de passe sont demandés à l'exécution

avec la fonction getpass().



Les paramètres de connexion doivent être adaptés

à l'environnement de chaque utilisateur.



\## 11. Connexion à Power BI



Power BI est connecté à MySQL en mode Importation.



Les sept tables sont intégrées dans le modèle de données.



Power Query est utilisé pour préparer les données

et vérifier leurs types.



Les mesures DAX permettent de calculer les indicateurs

et de construire quatre tableaux de bord interactifs.



\## 12. Conclusion



L'entrepôt MySQL permet de structurer les données,

de garantir leur intégrité référentielle et de faciliter

leur exploitation dans Power BI.



Il assure la liaison entre le traitement Big Data,

le Machine Learning et la restitution décisionnelle.

