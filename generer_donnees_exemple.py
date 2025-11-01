"""
Générateur de données d'exemple COVID-19
Ce script crée un fichier de données simplifié pour tester l'analyse
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generer_donnees_exemple():
    """
    Génère des données d'exemple basées sur les tendances réelles COVID-19
    """
    print("🔧 Génération de données d'exemple...")
    
    # Dates de mars 2020 à octobre 2024
    dates = pd.date_range(start='2020-03-01', end='2024-10-30', freq='D')
    
    donnees = []
    
    pays_config = {
        'Benin': {'cas_max': 28000, 'deces_max': 165, 'population': 13352864},
        'Togo': {'cas_max': 42000, 'deces_max': 300, 'population': 8848699},
        'Niger': {'cas_max': 10000, 'deces_max': 350, 'population': 26207977},
        'Nigeria': {'cas_max': 266000, 'deces_max': 3155, 'population': 223804632}
    }
    
    for pays, config in pays_config.items():
        cas_cumules = 0
        deces_cumules = 0
        
        for i, date in enumerate(dates):
            # Simulation de courbe épidémique avec plusieurs vagues
            jours = i
            
            # Vague 1 (2020)
            vague1 = np.exp(-((jours-100)**2)/(2*50**2)) * config['cas_max'] * 0.1
            # Vague 2 (2021)
            vague2 = np.exp(-((jours-400)**2)/(2*60**2)) * config['cas_max'] * 0.3
            # Vague 3 (2022)
            vague3 = np.exp(-((jours-700)**2)/(2*50**2)) * config['cas_max'] * 0.4
            # Déclin progressif
            vague4 = np.exp(-((jours-900)**2)/(2*100**2)) * config['cas_max'] * 0.2
            
            progression = min(vague1 + vague2 + vague3 + vague4, config['cas_max'])
            
            # Nouveaux cas avec un peu de bruit
            if jours < 30:  # Début lent
                nouveaux_cas = max(0, int(np.random.poisson(1)))
            else:
                diff = progression - cas_cumules
                nouveaux_cas = max(0, int(diff + np.random.normal(0, max(1, diff*0.1))))
            
            cas_cumules = min(cas_cumules + nouveaux_cas, config['cas_max'])
            
            # Décès (environ 0.5-1% des cas avec délai)
            taux_mortalite = config['deces_max'] / config['cas_max']
            nouveaux_deces = max(0, int(nouveaux_cas * taux_mortalite * (1 + np.random.normal(0, 0.2))))
            deces_cumules = min(deces_cumules + nouveaux_deces, config['deces_max'])
            
            # Cas par million
            cas_par_million = (cas_cumules / config['population']) * 1000000
            
            donnees.append({
                'date': date,
                'location': pays,
                'total_cases': cas_cumules,
                'new_cases': nouveaux_cas,
                'total_deaths': deces_cumules,
                'new_deaths': nouveaux_deces,
                'total_cases_per_million': cas_par_million
            })
    
    df = pd.DataFrame(donnees)
    df.to_csv('owid-covid-data.csv', index=False)
    
    print(f"✅ Fichier généré: owid-covid-data.csv")
    print(f"   - {len(df)} enregistrements")
    print(f"   - {len(pays_config)} pays")
    print(f"   - Période: {dates[0].strftime('%d/%m/%Y')} - {dates[-1].strftime('%d/%m/%Y')}")
    
    return df

if __name__ == "__main__":
    print("\n" + "="*60)
    print("  GÉNÉRATEUR DE DONNÉES D'EXEMPLE COVID-19")
    print("="*60 + "\n")
    
    df = generer_donnees_exemple()
    
    print("\n📊 Aperçu des données (Bénin):")
    benin = df[df['location'] == 'Benin']
    print(f"   Total des cas: {benin['total_cases'].max():,.0f}")
    print(f"   Total des décès: {benin['total_deaths'].max():,.0f}")
    
    print("\n" + "="*60)
    print("✅ Génération terminée! Vous pouvez maintenant exécuter:")
    print("   python analyse_covid_benin.py")
    print("="*60 + "\n")
