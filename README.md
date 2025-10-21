Voici un \*\*README.md complet et adapté\*\* avec vos informations :



```markdown

\# 📊 Analyse du Dataset CORD-19 - COVID-19 Research



\## 📋 Description

Ce projet analyse le dataset CORD-19 contenant des articles de recherche académique sur la COVID-19. L'objectif est d'explorer les tendances de publication, les journaux les plus actifs et les thèmes de recherche principaux.



\*\*Cadre\*\* : Devoir Frameworks Python - PLP July 2025



\## 🚀 Installation



\### Prérequis

\- Python 3.7+

\- pip (gestionnaire de packages Python)



\### Étapes d'installation

```bash

\# Cloner le repository

git clone https://github.com/ProFMJ3/Frameworks\_Assignment.git

cd Frameworks\_Assignment



\# Installer les dépendances

pip install -r requirements.txt

```



\### Téléchargement des données

1\. Téléchargez le fichier `metadata.csv` depuis \[Kaggle CORD-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

2\. Placez-le dans le dossier `data/`

3\. Structure finale :

```

Frameworks\_Assignment/

├── data/

│   └── metadata.csv

├── app.py

├── analysis.py

├── requirements.txt

└── README.md

```



\## 🎯 Utilisation



\### Lancer l'application Streamlit

```bash

streamlit run app.py

```



L'application sera accessible à l'adresse : `http://localhost:8501`



\### Fonctionnalités de l'application

\- \*\*Dashboard interactif\*\* avec visualisations

\- \*\*Filtres par année\*\* de publication

\- \*\*Sélection de graphiques\*\* : publications par année, top journaux, nuage de mots

\- \*\*Exploration des données\*\* : affichage des articles avec filtres

\- \*\*Téléchargement\*\* des données filtrées



\### Utiliser les scripts d'analyse

```python

from analysis import CORD19Analyzer, DataVisualizer



\# Charger et analyser les données

analyzer = CORD19Analyzer('data/metadata.csv')

clean\_df = analyzer.clean\_data()



\# Créer des visualisations

visualizer = DataVisualizer(clean\_df)

fig = visualizer.plot\_publications\_over\_time()

```



\## 📁 Structure du Projet



```

Frameworks\_Assignment/

│

├── app.py                 # Application Streamlit principale

├── analysis.py            # Classes d'analyse et visualisation

├── requirements.txt       # Dépendances Python

├── README.md             # Documentation du projet

├── test\_analysis.py      # Script de test des fonctionnalités

└── data/                 # Dossier pour les données

&nbsp;   └── metadata.csv      # Dataset CORD-19 (à télécharger)

```



\## 🔧 Fonctionnalités Implémentées



\### ✅ Partie 1 : Exploration des données

\- Chargement du dataset CORD-19 avec pandas

\- Analyse des dimensions (1,056,660 articles, 19 colonnes)

\- Vérification des valeurs manquantes par colonne

\- Statistiques descriptives des données numériques

\- Inspection des types de données



\### ✅ Partie 2 : Nettoyage des données

\- Gestion des valeurs manquantes avec `dropna()` et `fillna()`

\- Conversion des dates de publication avec `pd.to\_datetime()`

\- Extraction de l'année de publication avec `.dt.year`

\- Nettoyage des textes (titres, abstracts)

\- Création de colonnes calculées (nombre de mots dans les abstracts)



\### ✅ Partie 3 : Analyse et visualisations

\- \*\*Publications par année\*\* : Évolution temporelle des recherches

\- \*\*Top journaux\*\* : Revues scientifiques les plus actives

\- \*\*Nuage de mots\*\* : Thèmes principaux dans les titres d'articles

\- \*\*Répartition par source\*\* : Origine des publications



\### ✅ Partie 4 : Application Streamlit Interactive

\- Interface utilisateur avec sidebar de contrôle

\- Filtres interactifs par plage d'années

\- Sélection dynamique des visualisations

\- Affichage tabulaire des données avec `st.dataframe()`

\- Téléchargement des données filtrées en CSV



\## 📊 Résultats et Insights



\### Principales découvertes

\- \*\*Volume des données\*\* : 1,056,660 articles de recherche sur la COVID-19

\- \*\*Période couverte\*\* : Publications sur plusieurs décennies avec concentration récente

\- \*\*Diversité des sources\*\* : Données provenant de multiples bases de données académiques

\- \*\*Complétude des données\*\* : Analyse détaillée des taux de remplissage par colonne



\### Visualisations principales

1\. \*\*Évolution temporelle\*\* : Nombre de publications par année

2\. \*\*Acteurs scientifiques\*\* : Journaux académiques les plus prolifiques

3\. \*\*Thématiques de recherche\*\* : Mots-clés fréquents dans les titres

4\. \*\*Sources des données\*\* : Répartition par base de données source



\## 🛠️ Stack Technologique



\- \*\*Python 3.7+\*\* - Langage de programmation principal

\- \*\*Pandas\*\* - Manipulation et analyse des données tabulaires

\- \*\*Matplotlib/Seaborn\*\* - Création de visualisations statiques

\- \*\*Streamlit\*\* - Framework pour applications web interactives

\- \*\*WordCloud\*\* - Génération de nuages de mots pour l'analyse textuelle



\## 📋 Dépendances



Les packages Python requis sont listés dans `requirements.txt` :

```txt

pandas>=1.3.0

matplotlib>=3.5.0

seaborn>=0.11.0

streamlit>=1.12.0

wordcloud>=1.8.0

numpy>=1.21.0

```



\## 👨‍💻 Auteur



\*\*FOLLYKOE MESSANH JULES (ProFMJ3)\*\*  

\- Étudiant en Programmation - PLP July 2025

\- GitHub : \[ProFMJ3](https://github.com/ProFMJ3)



\## 📝 Licence



Ce projet est réalisé dans le cadre académique. Le dataset CORD-19 est fourni par l'Allen Institute for AI.



\## 🔗 Références



\- \[Dataset CORD-19 sur Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

\- \[Documentation Streamlit](https://docs.streamlit.io/)

\- \[Documentation Pandas](https://pandas.pydata.org/docs/)

\- \[Documentation Matplotlib](https://matplotlib.org/stable/contents.html)



---



\*\*Note\*\* : Ce projet a été développé pour l'évaluation du module "Frameworks Python" dans le cadre du programme PLP July 2025.

```





