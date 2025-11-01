"""
Analyse COVID-19 - Bénin
Auteur: Freud GUEDOU
Date: Octobre 2024

Analyse des données COVID-19 du Bénin avec visualisations des tendances
et comparaisons régionales.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

# Configuration des graphiques
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

def charger_donnees():
    """
    Charge les données COVID-19 depuis Our World in Data ou depuis un fichier local
    """
    # Essayer d'abord de charger depuis un fichier local
    fichiers_locaux = ['owid-covid-data.csv', 'data/owid-covid-data.csv']
    
    for fichier in fichiers_locaux:
        try:
            print(f"📂 Recherche du fichier local: {fichier}")
            df = pd.read_csv(fichier, parse_dates=['date'])
            print(f"✅ Données chargées depuis le fichier local: {fichier}")
            return df
        except FileNotFoundError:
            continue
        except Exception as e:
            print(f"⚠️  Erreur lors du chargement de {fichier}: {e}")
            continue
    
    # Si pas de fichier local, essayer de télécharger
    print("📥 Tentative de téléchargement des données COVID-19...")
    url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
    
    try:
        df = pd.read_csv(url, parse_dates=['date'])
        print("✅ Données téléchargées avec succès!")
        # Sauvegarder les données localement pour une utilisation future
        df.to_csv('owid-covid-data.csv', index=False)
        print("💾 Données sauvegardées localement: owid-covid-data.csv")
        return df
    except Exception as e:
        print(f"❌ Erreur lors du téléchargement: {e}")
        print("\n⚠️  INSTRUCTIONS:")
        print("   1. Téléchargez manuellement les données depuis:")
        print("      https://covid.ourworldindata.org/data/owid-covid-data.csv")
        print("   2. Placez le fichier dans le même dossier que ce script")
        print("   3. Relancez le script")
        return None

def nettoyer_donnees(df):
    """
    Nettoie et filtre les données pour le Bénin et pays voisins
    """
    print("\n🧹 Nettoyage des données...")
    
    # Sélection des pays d'intérêt
    pays_selection = ['Benin', 'Togo', 'Niger', 'Nigeria']
    df_filtre = df[df['location'].isin(pays_selection)].copy()
    
    # Sélection des colonnes importantes
    colonnes = ['date', 'location', 'total_cases', 'new_cases', 
                'total_deaths', 'new_deaths', 'total_cases_per_million']
    
    df_final = df_filtre[colonnes].copy()
    
    print(f"✅ Données nettoyées: {len(df_final)} enregistrements")
    return df_final

def visualiser_cas_benin(df):
    """
    Crée un graphique des cas confirmés au Bénin
    """
    print("\n📊 Création du graphique: Évolution des cas au Bénin...")
    
    benin = df[df['location'] == 'Benin'].copy()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(benin['date'], benin['total_cases'], 
            linewidth=2, color='#e74c3c', label='Cas totaux')
    
    ax.set_title('Évolution des cas confirmés COVID-19 au Bénin', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Nombre de cas confirmés', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend()
    
    # Format de la date
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('/mnt/user-data/outputs/evolution_cas_benin.png', dpi=300, bbox_inches='tight')
    print("✅ Graphique sauvegardé: evolution_cas_benin.png")
    plt.close()

def visualiser_deces_benin(df):
    """
    Crée un graphique des décès au Bénin
    """
    print("\n📊 Création du graphique: Évolution des décès au Bénin...")
    
    benin = df[df['location'] == 'Benin'].copy()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(benin['date'], benin['total_deaths'], 
            linewidth=2, color='#34495e', label='Décès totaux')
    
    ax.set_title('Évolution des décès COVID-19 au Bénin', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Nombre de décès', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend()
    
    # Format de la date
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('/mnt/user-data/outputs/evolution_deces_benin.png', dpi=300, bbox_inches='tight')
    print("✅ Graphique sauvegardé: evolution_deces_benin.png")
    plt.close()

def comparer_pays_voisins(df):
    """
    Compare le Bénin avec les pays voisins
    """
    print("\n📊 Création du graphique: Comparaison régionale...")
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    couleurs = {'Benin': '#e74c3c', 'Togo': '#3498db', 
                'Niger': '#2ecc71', 'Nigeria': '#f39c12'}
    
    for pays in ['Benin', 'Togo', 'Niger', 'Nigeria']:
        data_pays = df[df['location'] == pays]
        ax.plot(data_pays['date'], data_pays['total_cases_per_million'], 
                linewidth=2, label=pays, color=couleurs[pays])
    
    ax.set_title('Comparaison régionale: Cas COVID-19 par million d\'habitants', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Cas par million d\'habitants', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left')
    
    # Format de la date
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('/mnt/user-data/outputs/comparaison_regionale.png', dpi=300, bbox_inches='tight')
    print("✅ Graphique sauvegardé: comparaison_regionale.png")
    plt.close()

def generer_statistiques(df):
    """
    Génère des statistiques descriptives pour le Bénin
    """
    print("\n📈 Génération des statistiques...")
    
    benin = df[df['location'] == 'Benin'].dropna(subset=['total_cases', 'total_deaths'])
    
    if len(benin) > 0:
        stats = {
            'Total des cas': benin['total_cases'].max(),
            'Total des décès': benin['total_deaths'].max(),
            'Cas moyens par jour': benin['new_cases'].mean(),
            'Date des données': benin['date'].max().strftime('%d/%m/%Y')
        }
        
        print("\n" + "="*50)
        print("STATISTIQUES COVID-19 - BÉNIN")
        print("="*50)
        for cle, valeur in stats.items():
            if isinstance(valeur, float):
                print(f"{cle}: {valeur:,.0f}")
            else:
                print(f"{cle}: {valeur}")
        print("="*50)
        
        return stats
    return None

def main():
    """
    Fonction principale du programme
    """
    print("\n" + "="*60)
    print("  ANALYSE COVID-19 - BÉNIN")
    print("  Auteur: Freud GUEDOU | Octobre 2024")
    print("="*60)
    
    # 1. Chargement des données
    df = charger_donnees()
    if df is None:
        return
    
    # 2. Nettoyage
    df_clean = nettoyer_donnees(df)
    
    # 3. Génération des statistiques
    generer_statistiques(df_clean)
    
    # 4. Visualisations
    visualiser_cas_benin(df_clean)
    visualiser_deces_benin(df_clean)
    comparer_pays_voisins(df_clean)
    
    print("\n" + "="*60)
    print("✅ Analyse terminée avec succès!")
    print("📁 Les graphiques sont disponibles dans le dossier outputs/")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
