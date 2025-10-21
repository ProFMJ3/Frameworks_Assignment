# analysis.py - VERSION OPTIMISÉE
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter

class CORD19Analyzer:
    def __init__(self, file_path, sample_size=None):
        """Charge le dataset avec optimisation mémoire"""
        print("Chargement des données...")
        
        # Définir les types pour optimiser la mémoire
        dtype_dict = {
            'cord_uid': 'string',
            'sha': 'string',
            'source_x': 'string',
            'title': 'string',
            'doi': 'string',
            'pmcid': 'string',
            'pubmed_id': 'string',
            'license': 'string',
            'abstract': 'string',
            'publish_time': 'string',
            'authors': 'string',
            'journal': 'string',
            'who_covidence_id': 'string',
            'arxiv_id': 'string',
            'pdf_json_files': 'string',
            'pmc_json_files': 'string',
            'url': 'string'
        }
        
        try:
            if sample_size:
                # Échantillon pour tests rapides
                self.df = pd.read_csv(file_path, nrows=sample_size, low_memory=False)
            else:
                # Dataset complet avec types optimisés
                self.df = pd.read_csv(file_path, dtype=dtype_dict, low_memory=False)
                
            self.clean_df = None
            print(f"✅ Données chargées : {self.df.shape}")
            
        except Exception as e:
            print(f"❌ Erreur de chargement : {e}")
            raise
    
    def basic_exploration(self):
        """Exploration basique des données"""
        print("\n=== EXPLORATION BASIQUE ===")
        print(f"Dimensions : {self.df.shape}")
        print(f"Colonnes : {list(self.df.columns)}")
        
        # Afficher uniquement les colonnes importantes
        important_cols = ['title', 'abstract', 'publish_time', 'journal', 'source_x']
        available_cols = [col for col in important_cols if col in self.df.columns]
        
        print(f"\nColonnes importantes disponibles : {available_cols}")
        return self.df
    
    def check_missing_values(self):
        """Vérifier les valeurs manquantes pour les colonnes importantes"""
        important_cols = ['title', 'abstract', 'publish_time', 'journal', 'authors']
        available_cols = [col for col in important_cols if col in self.df.columns]
        
        print("\n=== VALEURS MANQUANTES (Colonnes importantes) ===")
        missing_data = self.df[available_cols].isnull().sum()
        missing_percent = (missing_data / len(self.df)) * 100
        
        missing_df = pd.DataFrame({
            'Valeurs manquantes': missing_data,
            'Pourcentage': missing_percent
        }).sort_values('Valeurs manquantes', ascending=False)
        
        print(missing_df)
        return missing_df
    
    def clean_data(self):
        """Nettoyer et préparer les données - Version optimisée"""
        print("\n=== NETTOYAGE DES DONNEES ===")
        
        # Créer une copie pour le nettoyage
        self.clean_df = self.df.copy()
        
        # 1. Supprimer les lignes sans titre
        initial_count = len(self.clean_df)
        self.clean_df = self.clean_df.dropna(subset=['title'])
        print(f"Lignes après suppression des titres manquants : {len(self.clean_df)}/{initial_count}")
        
        # 2. Traiter les dates
        if 'publish_time' in self.clean_df.columns:
            self.clean_df['publish_time'] = pd.to_datetime(
                self.clean_df['publish_time'], errors='coerce'
            )
            self.clean_df['year'] = self.clean_df['publish_time'].dt.year
            print(f"Années disponibles : {self.clean_df['year'].min()} - {self.clean_df['year'].max()}")
        
        # 3. Nettoyer les abstracts
        if 'abstract' in self.clean_df.columns:
            self.clean_df['abstract'] = self.clean_df['abstract'].fillna('')
            self.clean_df['abstract_word_count'] = self.clean_df['abstract'].apply(
                lambda x: len(str(x).split())
            )
            print(f"Abstracts traités : {len(self.clean_df)}")
        
        # 4. Nettoyer les journaux
        if 'journal' in self.clean_df.columns:
            self.clean_df['journal'] = self.clean_df['journal'].fillna('Inconnu')
        
        print(f"✅ Données après nettoyage : {self.clean_df.shape}")
        return self.clean_df

class DataVisualizer:
    def __init__(self, clean_df):
        self.df = clean_df
    
    def plot_publications_over_time(self):
        """Graphique des publications par année"""
        if 'year' not in self.df.columns:
            print("❌ Colonne 'year' non disponible")
            return None
            
        plt.figure(figsize=(12, 6))
        year_counts = self.df['year'].value_counts().sort_index()
        
        # Filtrer les années None et les outliers
        year_counts = year_counts[year_counts.index.notna()]
        year_counts = year_counts[year_counts.index > 1900]
        
        plt.bar(year_counts.index, year_counts.values)
        plt.title('Nombre de publications par année')
        plt.xlabel('Année')
        plt.ylabel('Nombre de publications')
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        
        return plt.gcf()
    
    def plot_top_journals(self, top_n=10):
        """Graphique des journaux les plus actifs"""
        if 'journal' not in self.df.columns:
            print("❌ Colonne 'journal' non disponible")
            return None
            
        plt.figure(figsize=(12, 8))
        journal_counts = self.df['journal'].value_counts().head(top_n)
        
        # Exclure les valeurs vides
        journal_counts = journal_counts[journal_counts.index != '']
        journal_counts = journal_counts[journal_counts.index != 'Inconnu']
        
        plt.barh(range(len(journal_counts)), journal_counts.values)
        plt.yticks(range(len(journal_counts)), journal_counts.index)
        plt.title(f'Top {top_n} des journaux les plus actifs')
        plt.xlabel('Nombre de publications')
        plt.tight_layout()
        
        return plt.gcf()
    
    def create_wordcloud(self, column='title'):
        """Nuage de mots des titres"""
        if column not in self.df.columns:
            print(f"❌ Colonne '{column}' non disponible")
            return None
            
        # Prendre un échantillon pour les performances
        sample_text = ' '.join(self.df[column].dropna().astype(str).sample(min(10000, len(self.df))))
        
        # Nettoyer le texte
        text = re.sub(r'[^\w\s]', '', sample_text.lower())
        
        wordcloud = WordCloud(
            width=800, 
            height=400, 
            background_color='white',
            max_words=100,
            collocations=False
        ).generate(text)
        
        plt.figure(figsize=(12, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title(f'Nuage de mots - {column}')
        
        return plt.gcf()