# test_analysis.py
from matplotlib import pyplot as plt
from analysis import CORD19Analyzer, DataVisualizer

# Test basique
try:
    analyzer = CORD19Analyzer('data/metadata.csv')
    analyzer.basic_exploration()
    analyzer.check_missing_values()
    clean_df = analyzer.clean_data()
    print("✅ Analyse basique fonctionne !")
    
    # Tester les visualisations
    visualizer = DataVisualizer(clean_df)
    fig = visualizer.plot_publications_over_time()
    if fig:
        plt.show()
    print("✅ Visualisations fonctionnent !")
    
except FileNotFoundError:
    print("❌ Fichier non trouvé - Placez metadata.csv dans data/")
except Exception as e:
    print(f"❌ Erreur: {e}")