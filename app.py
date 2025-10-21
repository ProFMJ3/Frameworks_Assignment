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