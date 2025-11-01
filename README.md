# 🦠 Analyse COVID-19 Bénin

**Auteur:** Freud GUEDOU  
**Date:** Octobre 2024

## 📋 Description

Projet d'analyse des données COVID-19 du Bénin utilisant Python, Pandas et Matplotlib. Ce projet permet d'extraire, nettoyer et visualiser les données publiques de la pandémie COVID-19 pour le Bénin, avec des comparaisons régionales.

## 🎯 Objectifs

- ✅ Extraction automatique des données COVID-19 depuis Our World in Data
- ✅ Nettoyage et traitement des données avec Pandas
- ✅ Visualisation des tendances épidémiologiques au Bénin
- ✅ Comparaisons avec les pays voisins (Niger, Togo, Nigeria)

## 🛠️ Technologies utilisées

- **Python 3.8+**
- **Pandas** - Manipulation et analyse de données
- **Matplotlib** - Visualisation de données

## 📊 Visualisations générées

Le script produit trois graphiques :

1. **evolution_cas_benin.png** - Évolution du nombre total de cas au Bénin
2. **evolution_deces_benin.png** - Évolution du nombre de décès au Bénin
3. **comparaison_regionale.png** - Comparaison des cas par million d'habitants entre le Bénin et ses voisins

## 🚀 Installation

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le dépôt**
```bash
git clone https://github.com/votre-username/covid19-benin-analysis.git
cd covid19-benin-analysis
```

2. **Créer un environnement virtuel (recommandé)**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## 📊 Obtention des données

### Option 1: Données réelles (recommandé)

Téléchargez les données COVID-19 réelles depuis Our World in Data :

1. Visitez https://covid.ourworldindata.org/data/owid-covid-data.csv
2. Téléchargez le fichier CSV
3. Placez-le dans le dossier du projet avec le nom `owid-covid-data.csv`

Le script essaiera automatiquement de télécharger les données. Si cela ne fonctionne pas, utilisez cette méthode manuelle.

### Option 2: Données d'exemple (pour tester rapidement)

Générez des données d'exemple basées sur les tendances réelles :

```bash
python generer_donnees_exemple.py
```

Ce script créera un fichier `owid-covid-data.csv` avec des données simulées mais réalistes pour le Bénin, le Togo, le Niger et le Nigeria.

## 💻 Utilisation

Exécuter le script d'analyse :

```bash
python analyse_covid_benin.py
```

Le script va :
1. Télécharger automatiquement les données COVID-19 depuis Our World in Data
2. Nettoyer et filtrer les données pour le Bénin et les pays voisins
3. Générer des statistiques descriptives dans le terminal
4. Créer les graphiques dans le dossier `outputs/`

## 📁 Structure du projet

```
covid19-benin-analysis/
│
├── analyse_covid_benin.py        # Script principal d'analyse
├── generer_donnees_exemple.py    # Générateur de données d'exemple
├── requirements.txt               # Dépendances Python
├── README.md                      # Documentation du projet
├── .gitignore                     # Fichiers à ignorer par Git
├── owid-covid-data.csv           # Données COVID-19 (à télécharger ou générer)
└── outputs/                       # Dossier des graphiques générés
    ├── evolution_cas_benin.png
    ├── evolution_deces_benin.png
    └── comparaison_regionale.png
```

## 📈 Exemple de sortie

Le script affiche des statistiques dans le terminal :

```
==================================================
STATISTIQUES COVID-19 - BÉNIN
==================================================
Total des cas: 28,000
Total des décès: 165
Cas moyens par jour: 45
Date des données: 30/10/2024
==================================================
```

## 📚 Source des données

Les données proviennent de **Our World in Data**, une base de données open source maintenue par l'Université d'Oxford :
- Source : https://ourworldindata.org/coronavirus
- Dataset : https://github.com/owid/covid-19-data

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Ouvrir une issue pour signaler un bug
- Proposer des améliorations
- Soumettre une pull request

## 📝 Licence

Ce projet est sous licence MIT. Vous êtes libre de l'utiliser, le modifier et le distribuer.

## 👤 Auteur

**Freud GUEDOU**
- Projet personnel de Business Intelligence
- Octobre 2024

## 🙏 Remerciements

- Our World in Data pour les données COVID-19
- La communauté Python pour les bibliothèques open source
- L'équipe de Pandas et Matplotlib

---

*Projet réalisé dans le cadre d'un apprentissage en Business Intelligence et analyse de données*
