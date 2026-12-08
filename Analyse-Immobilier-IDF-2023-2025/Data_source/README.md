\# Données sources - DVF



\## Source officielle



Demandes de valeurs foncières (DVF).



Producteur : Direction générale des Finances publiques (DGFiP).



Portail : https://www.data.gouv.fr/



\## Fichiers utilisés



| Fichier | Nombre de lignes |

|---|---:|

| ValeursFoncieres-2023.txt | 3 819 188 |

| ValeursFoncieres-2024.txt | 3 505 340 |

| ValeursFoncieres-2025.txt | 3 793 113 |

| Total | 11 117 641 |



\## Caractéristiques des fichiers



\- Format : TXT

\- Séparateur : pipe (|)

\- Encodage utilisé : UTF-8

\- Nombre de colonnes : 43

\- Période : 2023-2025

\- Périmètre source : France

\- Périmètre analysé : Île-de-France



\## Instructions de téléchargement



1\. Accéder au portail data.gouv.fr.

2\. Rechercher le jeu de données Demandes de valeurs foncières.

3\. Télécharger les fichiers des années 2023, 2024 et 2025.

4\. Décompresser les fichiers si nécessaire.

5\. Placer les trois fichiers TXT dans le dossier Data\_source.

6\. Respecter les noms des fichiers indiqués ci-dessus.



\## Traitement des données



Les fichiers sont lus avec Python et Pandas.



Le traitement par blocs de 100 000 lignes permet de limiter

la consommation de mémoire.



Le filtrage géographique permet de retenir les huit

départements de l'Île-de-France.



\## Volumétrie et publication



Les fichiers sources ne sont pas inclus dans le dépôt GitHub

en raison de leur volumétrie.



Le fichier .gitignore permet d'exclure ces données du dépôt.



Les utilisateurs doivent télécharger les données directement

depuis la source officielle et respecter leurs conditions de réutilisation.

