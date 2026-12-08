\# Analyse du marché immobilier en Île-de-France (2023-2025)



\## 1. Présentation du projet



Ce projet Big Data porte sur l'analyse du marché immobilier résidentiel en Île-de-France entre 2023 et 2025, à partir des données publiques DVF (Demandes de valeurs foncières).



Il couvre l'ensemble de la chaîne de traitement des données, depuis la collecte des fichiers bruts jusqu'à la visualisation des résultats et la formulation de recommandations métier.



\## 2. Contexte et problématique



Le marché immobilier francilien présente d'importantes disparités de prix selon la localisation géographique et les caractéristiques des logements.



\*\*Problématique :\*\*



Comment exploiter un volume important de données immobilières afin de comprendre l'évolution des prix, identifier les disparités territoriales et segmenter le marché immobilier en Île-de-France ?



\## 3. Objectifs du projet



\- Analyser l'évolution des prix immobiliers entre 2023 et 2025.

\- Calculer les prix moyens et médians au m².

\- Comparer les maisons et les appartements.

\- Identifier les zones les plus chères et les plus accessibles.

\- Comparer Paris avec le reste de l'Île-de-France.

\- Segmenter le marché immobilier avec l'algorithme K-means.

\- Construire des tableaux de bord interactifs.

\- Formuler des recommandations métier.



\## 4. Périmètre géographique et temporel



Période étudiée : 2023, 2024 et 2025.



| Code | Département |

|---|---|

| 75 | Paris |

| 77 | Seine-et-Marne |

| 78 | Yvelines |

| 91 | Essonne |

| 92 | Hauts-de-Seine |

| 93 | Seine-Saint-Denis |

| 94 | Val-de-Marne |

| 95 | Val-d'Oise |



\## 5. Sources des données



Les données proviennent de la Direction générale des Finances publiques (DGFiP).



Source officielle :

https://www.data.gouv.fr/



Jeu de données : Demandes de valeurs foncières (DVF).



| Année | Lignes France | Lignes Île-de-France |

|---|---:|---:|

| 2023 | 3 819 188 | 456 657 |

| 2024 | 3 505 340 | 421 790 |

| 2025 | 3 793 113 | 453 364 |

| Total | 11 117 641 | 1 331 811 |



Les trois fichiers sources au format TXT contiennent chacun 43 colonnes.



Les fichiers bruts ne sont pas inclus dans ce dépôt en raison de leur volumétrie.



\## 6. Architecture technique



```mermaid

flowchart TD

&#x20;   A\["Données DVF - TXT"] --> B\["Python - PyCharm - Pandas"]

&#x20;   B --> C\["Extraction, nettoyage et transformation"]

&#x20;   C --> D\["MongoDB Atlas"]

&#x20;   D --> E\["Pipelines d'agrégation"]

&#x20;   E --> F\["Machine Learning - K-means"]

&#x20;   E --> G\["MySQL - Entrepôt de données"]

&#x20;   F --> G

&#x20;   C --> G

&#x20;   G --> H\["Power BI"]

&#x20;   H --> I\["Analyse et recommandations métier"]

```



\## 7. Technologies utilisées



| Technologie | Utilisation |

|---|---|

| Python | Traitement et automatisation |

| PyCharm | Environnement de développement |

| Pandas | Manipulation et nettoyage des données |

| NumPy | Calcul numérique |

| PyMongo | Connexion Python à MongoDB |

| MongoDB Atlas | Stockage NoSQL dans le cloud |

| Scikit-learn | Machine Learning |

| Matplotlib | Visualisation des résultats ML |

| MySQL | Entrepôt de données relationnel |

| MySQL Connector | Connexion Python à MySQL |

| Power BI | Business Intelligence |

| Power Query | Préparation des données |

| DAX | Calcul des indicateurs |

| Trello | Gestion et suivi du projet |

| GitHub | Documentation et partage du projet |



\## 8. Extraction, nettoyage et transformation



Les fichiers DVF ont été traités par blocs de 100 000 lignes afin de limiter la consommation de mémoire.



Principales opérations réalisées :



\- Lecture des fichiers TXT.

\- Vérification de la structure des données.

\- Filtrage des huit départements franciliens.

\- Sélection des maisons et des appartements.

\- Sélection des ventes.

\- Contrôle des valeurs foncières.

\- Contrôle des surfaces habitables.

\- Normalisation des codes géographiques.

\- Transformation des dates.

\- Identification des ventes potentiellement ambiguës.

\- Calcul du prix au m².



\### Résultats du traitement



| Étape | Nombre de lignes |

|---|---:|

| Données brutes France | 11 117 641 |

| Données Île-de-France | 1 331 811 |

| Données nettoyées | 475 517 |

| Lignes potentiellement ambiguës | 124 374 |

| Lignes avec prix au m² calculé | 351 143 |

| Lignes avec prix au m² strictement positif | 351 136 |

| Observations retenues pour l'analyse | 344 117 |



Le prix au m² est calculé selon la formule :



Prix au m² = Valeur foncière / Surface réelle bâtie



Les ventes potentiellement ambiguës sont conservées pour assurer la traçabilité, mais exclues du calcul des indicateurs de prix.



Un filtrage complémentaire des valeurs extrêmes est appliqué à partir des percentiles 1 et 99.



Bornes retenues : 612,13 €/m² et 18 391,34 €/m².



Les volumes correspondent à des lignes ou observations DVF et non nécessairement à des transactions immobilières uniques.



\## 9. Stockage et analyse avec MongoDB Atlas



Base de données : `immobilier\_idf`



Collection : `transactions\_dvf`



\- Nombre de documents stockés : 475 517.

\- Nombre de champs métier : 15.

\- Insertion par lots de 5 000 documents.

\- Taille BSON estimée avant insertion : 169,64 Mio.

\- Utilisation d'un cluster cloud MongoDB Atlas.



\### Pipelines d'agrégation



Onze pipelines ont été réalisés :



1\. Évolution annuelle des prix.

2\. Diagnostic des valeurs extrêmes.

3\. Analyse globale après filtrage.

4\. Évolution annuelle après filtrage.

5\. Analyse par département.

6\. Comparaison Paris et Île-de-France hors Paris.

7\. Comparaison maisons et appartements.

8\. Classement des zones par prix médian.

9\. Identification des zones chères et accessibles.

10\. Évolution des prix par département.

11\. Préparation des données pour le clustering.



Les agrégations utilisent notamment les opérateurs `$match`, `$group`, `$project`, `$sort` et `$facet`.



\## 10. Machine Learning : K-means



L'objectif du Machine Learning est de segmenter les zones immobilières selon leurs caractéristiques.



\### Préparation des données



\- 689 zones géographiques : communes et arrondissements parisiens.

\- 336 983 observations représentées.

\- Minimum de 30 observations par zone.



Trois variables ont été sélectionnées :



\- Prix médian au m².

\- Surface moyenne des logements.

\- Pourcentage d'appartements.



Les variables ont été standardisées avec StandardScaler.



\### Choix du nombre de clusters



Plusieurs valeurs de K, de 2 à 10, ont été testées.



Le choix repose sur la méthode du coude et le score de silhouette.



\- Nombre de clusters retenu : 3.

\- Inertie : 630,72.

\- Score de silhouette : 0,4623.



\### Méthode du coude



!\[Méthode du coude](Data\_resultats/methode\_du\_coude.png)



\### Score de silhouette



!\[Score de silhouette](Data\_resultats/score\_silhouette.png)



\### Résultats du clustering



| Profil immobilier | Zones | Prix médian moyen au m² | Surface moyenne | Appartements |

|---|---:|---:|---:|---:|

| Marché accessible - Maisons | 352 | 3 147,29 € | 92,43 m² | 19,58 % |

| Marché intermédiaire | 287 | 3 708,47 € | 72,27 m² | 63,15 % |

| Marché cher - Appartements | 50 | 8 457,38 € | 57,05 m² | 95,31 % |



Les indicateurs des profils correspondent aux moyennes des statistiques calculées par zone.



Les noms des profils ont été attribués après interprétation des résultats de K-means.



!\[Répartition des clusters](Data\_resultats/repartition\_clusters.png)



!\[Comparaison des prix](Data\_resultats/comparaison\_prix\_clusters.png)



!\[Visualisation K-means](Data\_resultats/visualisation\_kmeans.png)



\## 11. Entrepôt de données MySQL



Base de données : `immobilier\_idf\_dw`



Le modèle relationnel repose sur une structure en flocon pour la dimension géographique.



| Table | Nombre de lignes |

|---|---:|

| dim\_departement | 8 |

| dim\_commune | 1 281 |

| dim\_temps | 3 |

| dim\_type\_logement | 2 |

| fait\_immobilier | 344 117 |

| profils\_clusters | 3 |

| resultats\_clustering | 689 |



Les données de la table de faits proviennent de MongoDB Atlas.



Les dimensions sont alimentées à partir des données préparées et des référentiels du projet.



Les résultats du Machine Learning sont importés depuis les fichiers CSV générés par Python.



Des requêtes SQL permettent de vérifier les volumes, les indicateurs et la cohérence des résultats entre MongoDB et MySQL.



\## 12. Business Intelligence avec Power BI



Quatre tableaux de bord interactifs ont été réalisés.



\### Page 1 - Vue générale



\- Indicateurs clés du marché immobilier.

\- Évolution annuelle des prix.

\- Répartition des maisons et des appartements.

\- Filtres par année, département et type de logement.



\### Page 2 - Analyse territoriale



\- Comparaison des huit départements.

\- Évolution des prix par département.

\- Top 10 des zones les plus chères.

\- Top 10 des zones les plus accessibles.



\### Page 3 - Analyse comparative des logements



\- Comparaison des prix moyens et médians.

\- Comparaison des surfaces moyennes.

\- Nombre d'observations par type de logement.

\- Évolution annuelle des prix.



\### Page 4 - Segmentation du marché immobilier



\- Répartition des zones par profil.

\- Comparaison des surfaces moyennes.

\- Comparaison des prix médians moyens.

\- Visualisation des trois clusters.



\## 13. Principaux résultats



\### Indicateurs globaux



| Indicateur | Résultat |

|---|---:|

| Nombre d'observations | 344 117 |

| Prix moyen au m² | 5 794,44 € |

| Prix médian au m² | 4 756,10 € |

| Surface moyenne | 67,39 m² |

| Nombre de départements | 8 |

| Évolution du prix moyen 2023-2025 | -3,70 % |



\### Évolution annuelle



| Année | Observations | Prix moyen au m² |

|---|---:|---:|

| 2023 | 117 076 | 5 955,98 € |

| 2024 | 103 831 | 5 682,02 € |

| 2025 | 123 210 | 5 735,68 € |



Le prix moyen diminue de 4,60 % entre 2023 et 2024, puis augmente légèrement de 0,94 % entre 2024 et 2025.



\### Comparaison par département



| Département | Prix moyen au m² |

|---|---:|

| Paris | 9 955,69 € |

| Hauts-de-Seine | 6 903,61 € |

| Val-de-Marne | 5 252,97 € |

| Yvelines | 4 329,97 € |

| Seine-Saint-Denis | 4 329,95 € |

| Val-d'Oise | 3 570,85 € |

| Essonne | 3 338,58 € |

| Seine-et-Marne | 3 188,27 € |



\### Comparaison par type de logement



| Type | Observations | Prix moyen au m² | Surface moyenne |

|---|---:|---:|---:|

| Appartement | 249 382 | 6 397,02 € | 55,75 m² |

| Maison | 94 735 | 4 208,19 € | 98,03 m² |



Les appartements présentent un prix moyen au m² plus élevé, tandis que les maisons offrent une surface moyenne plus importante.



\## 14. Recommandations métier



\- Adapter les recherches immobilières au budget et aux besoins de surface.

\- Étudier les départements présentant des prix relativement accessibles.

\- Utiliser les profils K-means pour mieux comprendre les différents marchés locaux.

\- Privilégier les prix médians pour limiter l'influence des valeurs extrêmes.

\- Suivre régulièrement l'évolution des prix par département.

\- Utiliser les tableaux de bord comme outils d'aide à la décision.



\## 15. Limites et perspectives



\### Limites



\- Périmètre limité à l'Île-de-France.

\- Période d'analyse limitée à trois années.

\- Absence d'identifiant unique de mutation exploitable dans les fichiers sources.

\- Identification des ventes ambiguës fondée sur une règle heuristique.

\- Exclusion de certaines observations extrêmes potentiellement valides.

\- Absence de certaines caractéristiques comme l'état du logement ou sa performance énergétique.

\- Séparation modérée des clusters.

\- Les évolutions des prix moyens ne constituent pas un indice immobilier à qualité constante.



\### Perspectives d'amélioration



\- Étendre l'analyse à d'autres régions.

\- Intégrer de nouvelles années de données.

\- Enrichir les données avec des indicateurs socio-économiques.

\- Intégrer les données de performance énergétique.

\- Améliorer l'identification des mutations complexes.

\- Automatiser davantage le pipeline ETL.

\- Tester d'autres méthodes de segmentation.



\## 16. Gestion de projet



Le suivi du projet est structuré dans Trello à travers les catégories suivantes :



\- Vision et objectifs du projet.

\- To Do.

\- In Progress inférieur à 20 %.

\- In Progress supérieur à 20 %.

\- Blocked / À vérifier.

\- Done.



Cette organisation permet de documenter les tâches réalisées, les contrôles et les étapes restantes.



\## 17. Structure du projet



```text

Analyse-Immobilier-IDF-2023-2025/

|

|-- Data\_source/

|-- Data\_resultats/

|-- documentation/

|-- mongodb/

|-- mysql/

|-- power\_bi/

|-- presentation/

|-- Scripts Python (.py)

|-- README.md

|-- requirements.txt

|-- .gitignore

```



Les scripts Python sont conservés à la racine afin de respecter les chemins utilisés lors du développement.



\## 18. Installation et exécution



\### Prérequis



\- Python

\- Un compte MongoDB Atlas

\- Un serveur MySQL

\- Power BI Desktop

\- Les fichiers sources DVF 2023, 2024 et 2025



\### Installation des dépendances



```bash

pip install -r requirements.txt

```



\### Préparation des données



Télécharger les fichiers DVF et les placer dans le dossier `Data\_source`.



Exécuter les scripts dans leur ordre logique :



1\. Scripts 01 à 07 : extraction et préparation.

2\. Scripts 08 et 09 : connexion et chargement MongoDB.

3\. Scripts 12 à 16 : préparation et clustering.

4\. Scripts 25 à 31 : création et alimentation MySQL.

5\. Script 32 : orchestration des vérifications.



Pour les scripts 09, réaliser l'estimation avant l'insertion.



Pour les scripts 30, vérifier les fichiers de clustering avant leur insertion.



Les identifiants MongoDB Atlas ont été anonymisés dans la version publique.



Configurer ses propres paramètres de connexion avant l'exécution.



Les mots de passe sont demandés à l'exécution avec getpass().



Utiliser des bases de données dédiées au projet.



Le script 32 orchestre les contrôles de vérification. Il ne relance pas automatiquement l'intégralité des traitements ETL.



\## 19. Compétences mobilisées



\- Data Analysis

\- Big Data

\- Data Cleaning

\- ETL

\- SQL et NoSQL

\- Modélisation de données

\- Machine Learning non supervisé

\- Business Intelligence

\- Data Visualization

\- Gestion de projet

\- Analyse et interprétation des résultats



\## 20. Auteur



\*\*Kaoutar Ammour\*\*



Master Systèmes d'Information et Pilotage des Entreprises.



Projet réalisé dans le cadre d'une formation Data Analyst et Big Data.



Décembre 2026.



\---



Projet de portfolio professionnel Data Analytics et Big Data.


---

## Aperçu des tableaux de bord Power BI

### Page 1 - Vue générale du marché immobilier

![Vue générale](power_bi/01_vue_generale.png)

### Page 2 - Analyse territoriale et évolution des prix

![Analyse territoriale](power_bi/02_analyse_territoriale.png)

### Page 3 - Comparaison des maisons et des appartements

![Comparaison des logements](power_bi/03_comparaison_logements.png)

### Page 4 - Segmentation du marché immobilier avec K-means

![Segmentation K-means](power_bi/04_segmentation_kmeans.png)

---

## Aperçu de la gestion de projet avec Trello

Le tableau Trello permet de visualiser les différentes étapes
du projet, les tâches réalisées et les tâches restantes.

![Gestion de projet Trello](documentation/gestion_projet_trello.png)

