# 🇲🇦 L'Économie au Cœur de la Diaspora : Modélisation des Recettes MRE

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-orange.svg)
![Statsmodels](https://img.shields.io/badge/Statsmodels-Econometrics-green.svg)

## 📌 Présentation du Projet
Les Marocains Résidant à l'Étranger (MRE) transfèrent chaque année des milliards de dirhams vers le Maroc. Ce projet de **Data Science & Économétrie** vise à comprendre comment la conjoncture macroéconomique du Maroc influence ces transferts de fonds. 

Nous avons conçu un modèle mathématique rigoureux (Régression Linéaire OLS) qui permet de mesurer l'impact :
- De l'**Inflation** (Alimentaire et Santé).
- De la **Bourse de Casablanca** (MASI).
- Des **Prix de l'Immobilier**.

Le projet aboutit à un **Dashboard interactif de Stress Test**, permettant de simuler l'impact d'un choc macroéconomique sur les recettes MRE.

---

## 🛠️ Fonctionnalités & Architecture

1. **Ingénierie des Données (Data Wrangling)** : 
   - Nettoyage et fusion de bases de données hétérogènes (fichiers mensuels et trimestriels).
   - Application de techniques d'Upsampling (Forward-Fill) pour traiter les séries temporelles de l'immobilier.
2. **Recherche Économétrique (Jupyter Notebooks)** : 
   - Désaisonnalisation de la variable cible (Recettes MRE).
   - Traitement de la multicolinéarité via le test VIF.
   - Validation du modèle ($R^2$ de 89%) et analyse des résidus.
3. **Application de Production (Streamlit)** : 
   - Dashboard métier "Serverless" recalculant l'algorithme à la volée.
   - Interface de simulation permettant de générer des variations (ex: hausse de 10% de l'immobilier).

---

## 🚀 Comment Lancer le Projet Localement ?

### 1. Prérequis
Assurez-vous d'avoir Python d'installé sur votre machine.

### 2. Installation
Clonez le dépôt (ou téléchargez-le) et installez les dépendances requises :
```bash
pip install -r requirements.txt
```

### 3. Lancer l'Application Streamlit
Pour ouvrir le tableau de bord interactif dans votre navigateur, lancez la commande suivante à la racine du projet :
```bash
streamlit run app.py
```
*(Si la commande `streamlit` n'est pas reconnue, essayez : `python -m streamlit run app.py`)*

---

## 📈 Principales Découvertes (Insights)
- **Effet d'Éviction de la Pierre** : L'explosion des prix de l'immobilier a un impact fortement négatif sur les transferts globaux. La diaspora renonce à envoyer de l'argent quand la brique devient inabordable.
- **Effet de Richesse** : Une bourse dynamique (MASI) stimule la confiance économique et augmente proportionnellement les envois de devises.

---
**Auteur :** Projet de Fin d'Études (PFE)
