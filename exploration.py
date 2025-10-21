# exploration.ipynb

# %% [markdown]
# # 📊 Exploration du Dataset CORD-19
# 
# **Auteur** : FOLLYKOE MESSANH JULES  
# **Date** : 20/10/2025 
# **Description** : Analyse exploratoire des articles de recherche COVID-19

# %% [markdown]
# ## 1. Installation et imports

# %%
# Installation des packages (si nécessaire)
# !pip install pandas matplotlib seaborn wordcloud

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter

# Configuration pour l'affichage
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

#%%matplotlib inline

# %% [markdown]
# ## 2. Chargement des données

# %%
# Chargement du dataset
file_path = "data/metadata.csv"
df = pd.read_csv(file_path, low_memory=False)

print("✅ Données chargées avec succès")
print(f"📊 Dimensions : {df.shape}")
print(f"🔢 {df.shape[0]} lignes x {df.shape[1]} colonnes")

# %%
# Aperçu des données
print("👀 Aperçu des premières lignes :")
df.head()

# %%
# Informations sur les colonnes
print("📋 Informations sur les colonnes :")
df.info()

# %% [markdown]
# ## 3. Exploration initiale

# %%
# Colonnes disponibles
print("🏷️ Colonnes disponibles :")
for i, col in enumerate(df.columns, 1):
    print(f"{i:2d}. {col}")

# %%
# Statistiques descriptives
print("📈 Statistiques descriptives :")
df.describe(include='all')

# %% [markdown]
# ## 4. Analyse des valeurs manquantes

# %%
# Valeurs manquantes par colonne
missing_data = df.isnull().sum()
missing_percent = (missing_data / len(df)) * 100

missing_df = pd.DataFrame({
    'Valeurs_manquantes': missing_data,
    'Pourcentage': missing_percent
}).sort_values('Pourcentage', ascending=False)

print("❌ Valeurs manquantes par colonne :")
missing_df.head(15)

# %%
# Visualisation des valeurs manquantes (top 10)
plt.figure(figsize=(12, 6))
missing_df_head = missing_df.head(10)
plt.barh(missing_df_head.index, missing_df_head['Pourcentage'])
plt.xlabel('Pourcentage de valeurs manquantes (%)')
plt.title('Top 10 des colonnes avec le plus de valeurs manquantes')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 5. Nettoyage des données

# %%
# Création d'une copie pour le nettoyage
clean_df = df.copy()

print(f"📊 Données initiales : {clean_df.shape}")

# %%
# 1. Gestion des titres
initial_count = len(clean_df)
clean_df = clean_df.dropna(subset=['title'])
print(f"📝 Titres après nettoyage : {len(clean_df)}/{initial_count}")

# %%
# 2. Traitement des dates
clean_df['publish_time'] = pd.to_datetime(clean_df['publish_time'], errors='coerce')
clean_df['year'] = clean_df['publish_time'].dt.year

print("📅 Plage des années :")
print(f"   - Plus ancienne : {clean_df['year'].min()}")
print(f"   - Plus récente : {clean_df['year'].max()}")
print(f"   - Années uniques : {clean_df['year'].nunique()}")

# %%
# 3. Nettoyage des abstracts
clean_df['abstract'] = clean_df['abstract'].fillna('')
clean_df['abstract_word_count'] = clean_df['abstract'].apply(lambda x: len(str(x).split()))

print(f"📄 Abstracts traités : {len(clean_df)}")
print(f"📊 Mots moyens par abstract : {clean_df['abstract_word_count'].mean():.1f}")

# %%
# 4. Nettoyage des journaux
clean_df['journal'] = clean_df['journal'].fillna('Inconnu')

print(f"✅ Données après nettoyage : {clean_df.shape}")

# %% [markdown]
# ## 6. Analyse temporelle

# %%
# Publications par année
year_counts = clean_df['year'].value_counts().sort_index()

plt.figure(figsize=(14, 6))

# Filtrer les années raisonnables
year_counts_filtered = year_counts[year_counts.index > 1950]

plt.subplot(1, 2, 1)
plt.bar(year_counts_filtered.index, year_counts_filtered.values)
plt.title('Publications par année (après 1950)')
plt.xlabel('Année')
plt.ylabel('Nombre de publications')
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
# Focus sur les années récentes
recent_years = year_counts[year_counts.index >= 2010]
plt.bar(recent_years.index, recent_years.values, color='orange')
plt.title('Publications par année (2010-2023)')
plt.xlabel('Année')
plt.ylabel('Nombre de publications')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# %% [markdown]
# ## 7. Analyse des journaux

# %%
# Top 15 des journaux les plus actifs
top_journals = clean_df['journal'].value_counts().head(15)

plt.figure(figsize=(12, 8))
plt.barh(range(len(top_journals)), top_journals.values)
plt.yticks(range(len(top_journals)), top_journals.index)
plt.title('Top 15 des journaux les plus actifs')
plt.xlabel('Nombre de publications')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 8. Analyse des sources

# %%
# Répartition par source
source_counts = clean_df['source_x'].value_counts().head(10)

plt.figure(figsize=(10, 8))
plt.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Répartition des publications par source (Top 10)')
plt.axis('equal')
plt.show()

# %% [markdown]
# ## 9. Nuage de mots

# %%
# Nuage de mots des titres
titles_text = ' '.join(clean_df['title'].dropna().astype(str))

# Nettoyage du texte
titles_clean = re.sub(r'[^\w\s]', '', titles_text.lower())

wordcloud = WordCloud(
    width=800, 
    height=400, 
    background_color='white',
    max_words=100,
    collocations=False
).generate(titles_clean)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Nuage de mots - Titres des articles')
plt.tight_layout()
plt.show()

# %%
# Mots les plus fréquents dans les titres
words = titles_clean.split()
word_freq = Counter(words)

# Exclure les mots courts et communs
common_words = ['the', 'and', 'of', 'in', 'a', 'to', 'for', 'with', 'on', 'as', 'by', 'an', 'at']
filtered_words = {word: count for word, count in word_freq.items() 
                  if len(word) > 3 and word not in common_words}

top_words = pd.Series(filtered_words).sort_values(ascending=False).head(20)

plt.figure(figsize=(12, 6))
plt.barh(range(len(top_words)), top_words.values)
plt.yticks(range(len(top_words)), top_words.index)
plt.gca().invert_yaxis()
plt.title('Top 20 des mots les plus fréquents dans les titres')
plt.xlabel('Fréquence')
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 10. Analyse des abstracts

# %%
# Distribution de la longueur des abstracts
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(clean_df['abstract_word_count'], bins=50, alpha=0.7, edgecolor='black')
plt.title('Distribution du nombre de mots dans les abstracts')
plt.xlabel('Nombre de mots')
plt.ylabel('Fréquence')

plt.subplot(1, 2, 2)
# Zoom sur la distribution principale (exclure les extrêmes)
reasonable_lengths = clean_df[clean_df['abstract_word_count'] <= 1000]['abstract_word_count']
plt.hist(reasonable_lengths, bins=50, alpha=0.7, edgecolor='black', color='green')
plt.title('Distribution (≤ 1000 mots)')
plt.xlabel('Nombre de mots')
plt.ylabel('Fréquence')

plt.tight_layout()
plt.show()

# %% [markdown]
# ## 11. Insights et conclusions

# %%
# Résumé des insights
print("🎯 INSIGHTS PRINCIPAUX :")
print("=" * 50)

print(f"📈 Volume total : {len(clean_df):,} articles scientifiques")
print(f"📅 Période couverte : {clean_df['year'].min()} - {clean_df['year'].max()}")
print(f"🏆 Journal le plus actif : {clean_df['journal'].value_counts().index[0]}")
print(f"📊 Source principale : {clean_df['source_x'].value_counts().index[0]}")

# Focus COVID (années récentes)
recent_articles = clean_df[clean_df['year'] >= 2020]
print(f"🦠 Articles récents (≥2020) : {len(recent_articles):,}")

# Mots-clés COVID
covid_keywords = ['covid', 'sars-cov-2', 'coronavirus', 'pandemic']
covid_articles = clean_df[clean_df['title'].str.contains('|'.join(covid_keywords), case=False, na=False)]
print(f"🔬 Articles liés au COVID : {len(covid_articles):,}")

# %% [markdown]
# ## 12. Préparation pour Streamlit

# %%
# Exporter les données nettoyées (optionnel)
# clean_df.to_csv('data/cleaned_metadata.csv', index=False)

print("✅ Notebook d'exploration terminé !")
print("🚀 Prêt pour l'application Streamlit : streamlit run app.py")