# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# from analysis import CORD19Analyzer, DataVisualizer
# import sys
# import os

# # Configuration de la page
# st.set_page_config(
#     page_title="Explorateur CORD-19",
#     page_icon="",
#     layout="wide"
# )

# # Titre principal
# st.title("Explorateur de données CORD-19")
# st.markdown("""
# Cette application permet d'explorer les données de recherche sur la COVID-19 
# provenant du dataset CORD-19.
# """)

# # Sidebar pour les contrôles
# st.sidebar.header("Paramètres d'analyse")

# # Chargement des données
# @st.cache_data
# def load_data():
#     try:
#         analyzer = CORD19Analyzer('data/metadata.csv')
#         analyzer.basic_exploration()
#         analyzer.check_missing_values()
#         clean_df = analyzer.clean_data()
#         return analyzer, clean_df
#     except FileNotFoundError:
#         st.error("Fichier 'data/metadata.csv' non trouvé. Veuillez vérifier le chemin.")
#         return None, None

# analyzer, clean_df = load_data()

# if clean_df is not None:
#     visualizer = DataVisualizer(clean_df)
    
#     # Section 1: Aperçu des données
#     st.header("Aperçu des données")
    
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         st.metric("Nombre total d'articles", clean_df.shape[0])
#     with col2:
#         st.metric("Nombre de colonnes", clean_df.shape[1])
#     with col3:
#         if 'year' in clean_df.columns:
#             st.metric("Année la plus récente", int(clean_df['year'].max()))
    
#     # Section 2: Visualisations
#     st.header("📈 Visualisations")
    
#     # Sélecteur de visualisation
#     viz_option = st.selectbox(
#         "Choisir une visualisation:",
#         ["Publications par année", "Top journaux", "Nuage de mots", "Répartition par source"]
#     )
    
#     col_viz1, col_viz2 = st.columns(2)
    
#     with col_viz1:
#         if viz_option == "Publications par année":
#             fig = visualizer.plot_publications_over_time()
#             if fig:
#                 st.pyplot(fig)
#             else:
#                 st.warning("Données d'année non disponibles")
                
#         elif viz_option == "Top journaux":
#             top_n = st.slider("Nombre de journaux à afficher:", 5, 20, 10)
#             fig = visualizer.plot_top_journals(top_n)
#             if fig:
#                 st.pyplot(fig)
#             else:
#                 st.warning("Données de journaux non disponibles")
    
#     with col_viz2:
#         if viz_option == "Nuage de mots":
#             column = st.selectbox("Colonne pour le nuage de mots:", ["title", "abstract"])
#             fig = visualizer.create_wordcloud(column)
#             if fig:
#                 st.pyplot(fig)
                
#         elif viz_option == "Répartition par source":
#             fig = visualizer.plot_source_distribution()
#             if fig:
#                 st.pyplot(fig)
#             else:
#                 st.warning("Données de source non disponibles")
    
#     # Section 3: Exploration des données
#     st.header("🔍 Exploration des données")
    
#     # Filtres interactifs
#     st.subheader("Filtres")
    
#     col_filter1, col_filter2 = st.columns(2)
    
#     with col_filter1:
#         if 'year' in clean_df.columns:
#             year_range = st.slider(
#                 "Plage d'années:",
#                 int(clean_df['year'].min()),
#                 int(clean_df['year'].max()),
#                 (2020, 2021)
#             )
    
#     with col_filter2:
#         show_columns = st.multiselect(
#             "Colonnes à afficher:",
#             clean_df.columns.tolist(),
#             default=['title', 'journal', 'year', 'abstract']
#         )
    
#     # Appliquer les filtres
#     filtered_df = clean_df.copy()
#     if 'year' in clean_df.columns:
#         filtered_df = filtered_df[
#             (filtered_df['year'] >= year_range[0]) & 
#             (filtered_df['year'] <= year_range[1])
#         ]
    
#     # Afficher les données filtrées
#     st.subheader("Données filtrées")
#     st.dataframe(filtered_df[show_columns].head(100))
    
#     # Téléchargement des données filtrées
#     csv = filtered_df[show_columns].to_csv(index=False)
#     st.download_button(
#         label="📥 Télécharger les données filtrées (CSV)",
#         data=csv,
#         file_name="cord19_filtered_data.csv",
#         mime="text/csv"
#     )
    
#     # Section 4: Statistiques
#     st.header("📊 Statistiques")
    
#     col_stat1, col_stat2 = st.columns(2)
    
#     with col_stat1:
#         st.subheader("Résumé statistique")
#         if 'abstract_word_count' in filtered_df.columns:
#             st.write(filtered_df['abstract_word_count'].describe())
    
#     with col_stat2:
#         st.subheader("Valeurs manquantes")
#         missing_data = filtered_df.isnull().sum()
#         st.write(missing_data[missing_data > 0])

# else:
#     st.error("""
#     Impossible de charger les données. Veuillez :
#     1. Télécharger le fichier metadata.csv depuis Kaggle
#     2. Le placer dans le dossier 'data/'
#     3. Vérifier qu'il se nomme bien 'metadata.csv'
#     """)

# # Footer
# st.markdown("---")
# st.markdown("**Devoir Frameworks Python - Analyse CORD-19**")



import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analysis import CORD19Analyzer, DataVisualizer

st.set_page_config(page_title="CORD-19 Analysis", layout="wide")
st.title("📊 Analyse CORD-19 - Articles COVID-19")

# Chargement avec cache
@st.cache_data
def load_data():
    analyzer = CORD19Analyzer('data/metadata.csv')
    clean_df = analyzer.clean_data()
    return analyzer, clean_df

analyzer, clean_df = load_data()
visualizer = DataVisualizer(clean_df)

# Widgets interactifs
st.sidebar.header("Paramètres")
year_range = st.sidebar.slider("Plage d'années", 
                              int(clean_df['year'].min()), 
                              int(clean_df['year'].max()), 
                              (2020, 2021))

# Visualisations
col1, col2 = st.columns(2)
with col1:
    st.subheader("Publications par année")
    fig1 = visualizer.plot_publications_over_time()
    st.pyplot(fig1)

with col2:
    st.subheader("Top journaux")
    fig2 = visualizer.plot_top_journals(10)
    st.pyplot(fig2)

# Données
st.subheader("Échantillon des données")
st.dataframe(clean_df[['title', 'journal', 'year', 'abstract']].head(100))