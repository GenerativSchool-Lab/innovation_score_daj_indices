# Vue d'Ensemble du Projet

## 🎯 Objectif

Interface web moderne pour analyser automatiquement le contenu de slides/propositions et déterminer si une solution est innovante selon le cadre français d'évaluation de l'innovation (DAJ).

## 📁 Structure Complète

```
paris innovation/
├── 📄 README.md                    # Documentation principale
├── 📄 QUICKSTART.md                # Guide de démarrage rapide
├── 📄 FRONTEND_SETUP.md            # Guide d'installation frontend
├── 🚀 start_server.sh              # Script de démarrage
│
├── 🎨 frontend/                    # Interface Web
│   ├── index.html                  # Page principale
│   ├── styles.css                  # Styles modernes
│   ├── app.js                      # Logique JavaScript
│   └── example_text.txt            # Exemple de texte
│
├── ⚙️ backend/                      # API Flask
│   ├── app.py                      # Serveur Flask principal
│   ├── text_analyzer.py            # Analyseur de texte
│   └── requirements.txt            # Dépendances Python
│
├── 📊 evaluation/                  # Moteur d'évaluation
│   ├── evaluator.py                # Évaluateur principal
│   └── requirements.txt
│
├── 📋 criteria/                     # Critères d'évaluation
│   └── faisceau_indices.json       # 16 questions du faisceau
│
├── 🏗️ framework/                    # Définition du cadre
│   └── definition.json             # Structure du cadre
│
├── 📚 docs/                         # Documentation
│   └── references.md               # Références officielles
│
└── 💡 examples/                     # Exemples
    └── example_evaluation.py      # Scripts d'exemple
```

## ✨ Fonctionnalités

### Interface Web
- ✅ Design moderne et responsive
- ✅ Zone de texte pour coller le contenu des slides
- ✅ Analyse en temps réel
- ✅ Visualisations graphiques des scores
- ✅ Scores par dimension (4 dimensions)
- ✅ Recommandations personnalisées
- ✅ Détails de l'analyse (réponses aux 16 questions)

### Backend API
- ✅ Endpoint `/api/analyze` pour analyser du texte
- ✅ Endpoint `/api/questions` pour récupérer les questions
- ✅ Endpoint `/api/health` pour vérifier l'état
- ✅ Analyse automatique basée sur des mots-clés
- ✅ Scoring pondéré selon le faisceau d'indices

### Analyse de Texte
- ✅ Détection automatique des indicateurs d'innovation
- ✅ 16 questions analysées automatiquement
- ✅ 4 dimensions évaluées :
  - Caractéristiques de la solution
  - Objectifs poursuivis
  - État d'avancement opérationnel
  - Statut de l'entreprise

## 🎨 Design

- **Couleurs** : Dégradé violet/bleu moderne
- **Typographie** : Inter (Google Fonts)
- **Responsive** : Adapté mobile et desktop
- **Animations** : Transitions fluides
- **Accessibilité** : Contraste et lisibilité optimisés

## 🔧 Technologies

- **Frontend** : HTML5, CSS3, JavaScript (vanilla)
- **Backend** : Python 3.8+, Flask, Flask-CORS
- **Analyse** : Regex et mots-clés (extensible vers NLP/ML)

## 📊 Scoring

- **Seuil innovante** : ≥ 60%
- **Seuil hautement innovante** : ≥ 80%
- **Méthode** : Somme pondérée des réponses positives

## 🚀 Utilisation

1. Installer : `pip3 install -r backend/requirements.txt`
2. Démarrer : `./start_server.sh`
3. Ouvrir : `frontend/index.html` dans le navigateur
4. Analyser : Coller le texte et cliquer sur "Analyser"

## 📝 Exemple de Texte

Voir `frontend/example_text.txt` pour un exemple de texte à analyser.

## 🔗 Références

- Site DAJ : https://www.economie.gouv.fr/daj/commande-publique/achats-publics-durables-et-dinnovation/achat-public-de-solutions-innovantes
- Guide 2024 : Disponible sur le site de la DAJ
- Innov'score : Questionnaire en ligne officiel

