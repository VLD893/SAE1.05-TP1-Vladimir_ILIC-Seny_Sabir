# SAE-105-Traitement-des-donnees

Dans le cadre de la SAÉ 105 – Traitement des données, nous étudions l’évolution de la population totale en Île-de-France. L’objectif est de sélectionner les données de la région dans les fichiers de recensement et de les représenter sur un graphique.

**Comment la population totale de l’Île-de-France évolue-t-elle d’après les quatre fichiers fournis ?**

Pour mener cette étude, nous utilisons les données de l’Insee fournies dans les fichiers `donnees_2008.csv`, `donnees_2016.csv`, `donnees_2021.csv` et `donnees_2023.csv`. Les années affichées reprennent les noms des fichiers. Les fichiers nommés `2021` et `2023` correspondent aux recensements de 2019 et de 2021.

Nous avons écrit un script Python que nous exécutons dans Spyder. Pour chaque fichier, le script garde le code région et la population totale. Il sélectionne les lignes de code `11`, qui désigne l’Île-de-France, puis additionne les populations. Enfin, il trace une courbe avec Matplotlib pour comparer les quatre valeurs.

La population totale augmente d’un fichier au suivant. Elle passe de **11 802 493** dans le fichier `2008` à **12 427 975** dans le fichier `2023`, soit une hausse de **625 482 (+5,30 %)** entre les deux fichiers.

Pour lancer le programme, il faut placer le script et les quatre CSV dans le même dossier. Ouvrir `TP1-Script.py` dans Spyder6, sélectionner ce dossier comme répertoire de travail, puis lancer le script.
