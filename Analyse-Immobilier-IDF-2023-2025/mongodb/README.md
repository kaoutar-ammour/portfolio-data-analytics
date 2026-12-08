\# MongoDB Atlas - Stockage et agrégation des données



\## 1. Objectif



MongoDB Atlas est utilisé comme base de données NoSQL

pour stocker et analyser les données immobilières préparées

avec Python.



\## 2. Configuration de la base de données



\- Solution : MongoDB Atlas

\- Hébergement : Cloud

\- Type de base : NoSQL orientée documents

\- Base de données : immobilier\_idf

\- Collection : transactions\_dvf

\- Capacité du cluster : 512 Mo

\- Bibliothèque de connexion : PyMongo



\## 3. Chargement des données



| Indicateur | Résultat |

|---|---:|

| Documents insérés | 475 517 |

| Champs métier | 15 |

| Taille moyenne BSON estimée | 374,07 octets |

| Volume BSON estimé | 169,64 Mio |

| Taille des lots d'insertion | 5 000 |



Les données sont importées depuis le fichier CSV préparé

avec Python et stockées sous forme de documents BSON.



\## 4. Structure des documents



| Champ | Description |

|---|---|

| date\_mutation | Date de la vente |

| annee | Année de la vente |

| nature\_mutation | Nature de la mutation |

| valeur\_fonciere | Montant de la vente |

| code\_postal | Code postal |

| code\_departement | Code du département |

| code\_commune | Code de la commune |

| code\_insee | Identifiant géographique |

| nom\_commune | Nom de la commune |

| type\_local | Maison ou appartement |

| surface\_reelle\_bati | Surface bâtie |

| nombre\_pieces\_principales | Nombre de pièces |

| surface\_terrain | Surface du terrain |

| vente\_ambigue | Indicateur de vente potentiellement ambiguë |

| prix\_m2 | Prix calculé au mètre carré |



MongoDB ajoute automatiquement un identifiant technique \_id.



\## 5. Contrôle qualité des données



| Indicateur | Nombre de documents |

|---|---:|

| Documents stockés | 475 517 |

| Ventes potentiellement ambiguës | 124 374 |

| Prix au m² calculés | 351 143 |

| Prix au m² strictement positifs | 351 136 |

| Valeurs extrêmes écartées | 7 019 |

| Observations retenues pour l'analyse | 344 117 |



Les documents exclus de l'analyse sont conservés dans

la collection afin d'assurer la traçabilité.



\## 6. Filtrage analytique



Le filtrage retient les observations non ambiguës

dont le prix au m² se situe entre les bornes suivantes :



\- Borne inférieure : 612,13 euros/m².

\- Borne supérieure : 18 391,34 euros/m².



Exemple de filtre MongoDB :



```json

{

&#x20;   "vente\_ambigue": false,

&#x20;   "prix\_m2": {

&#x20;       "$gte": 612.13,

&#x20;       "$lte": 18391.34

&#x20;   }

}

```



Ces bornes sont issues d'une analyse des percentiles

1 et 99.



\## 7. Pipelines d'agrégation



Onze pipelines d'agrégation ont été réalisés dans MongoDB Atlas.



| Pipeline | Objectif |

|---|---|

| 01 | Évolution annuelle des prix |

| 02 | Diagnostic des valeurs extrêmes |

| 03 | Analyse globale après filtrage |

| 04 | Évolution annuelle après filtrage |

| 05 | Analyse des prix par département |

| 06 | Comparaison Paris et IDF hors Paris |

| 07 | Comparaison maisons et appartements |

| 08 | Classement des zones par prix médian |

| 09 | Classement des zones chères et accessibles |

| 10 | Évolution des prix par département |

| 11 | Préparation des données pour K-means |



\## 8. Principaux opérateurs MongoDB



| Opérateur | Utilité |

|---|---|

| $match | Filtrer les documents |

| $group | Regrouper les observations |

| $project | Sélectionner et transformer les champs |

| $sort | Trier les résultats |

| $limit | Limiter le nombre de résultats |

| $avg | Calculer une moyenne |

| $median | Estimer une médiane |

| $sum | Calculer une somme ou un effectif |

| $percentile | Estimer des percentiles |

| $facet | Réaliser plusieurs analyses dans un pipeline |



\## 9. Principaux résultats



| Indicateur | Résultat |

|---|---:|

| Observations analysées | 344 117 |

| Prix moyen au m² | 5 794,44 euros |

| Prix minimum au m² | 612,24 euros |

| Prix maximum au m² | 18 388,89 euros |

| Zones retenues pour K-means | 689 |

| Observations représentées dans le clustering | 336 983 |



\## 10. Scripts Python associés



\- 08\_connexion\_mongodb\_atlas.py

\- 09\_estimation\_stockage.py

\- 09\_insertion\_mongodb\_atlas.py

\- 12\_export\_donnees\_clustering.py

\- 29\_alimentation\_faits\_mysql.py



\## 11. Sécurité et confidentialité



Les identifiants MongoDB Atlas ont été anonymisés

dans la version publique du projet.



Les mots de passe sont demandés à l'exécution

avec la fonction getpass().



Chaque utilisateur doit configurer son propre cluster

et ses paramètres de connexion.



\## 12. Intégration dans l'architecture



MongoDB Atlas constitue la couche de stockage NoSQL

et d'analyse intermédiaire du projet.



Les résultats des agrégations alimentent le Machine Learning.



Les observations filtrées sont transférées vers MySQL

pour alimenter l'entrepôt de données utilisé par Power BI.

