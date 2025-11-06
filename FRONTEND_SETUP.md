# Guide de Démarrage - Interface Web

## Installation

### 1. Installer les dépendances Python

```bash
cd "/Users/soufianelemqari/Sites/paris innovation"
pip3 install -r backend/requirements.txt
```

### 2. Démarrer le serveur backend

```bash
python3 backend/app.py
```

Le serveur sera accessible sur `http://localhost:5000`

### 3. Ouvrir l'interface web

Ouvrez simplement le fichier `frontend/index.html` dans votre navigateur, ou utilisez un serveur local :

```bash
# Option 1: Python simple server
cd frontend
python3 -m http.server 8000

# Puis ouvrez http://localhost:8000 dans votre navigateur
```

## Utilisation

1. **Collez votre contenu** : Dans la zone de texte, collez le contenu de vos slides, votre proposition, ou la description de votre solution.

2. **Cliquez sur "Analyser l'innovation"** : Le système va analyser le texte et déterminer si votre solution est innovante selon le cadre français.

3. **Consultez les résultats** :
   - Score global et statut d'innovation
   - Scores par dimension (4 dimensions)
   - Recommandations pour améliorer votre score
   - Détails de l'analyse (réponses aux questions)

## Fonctionnalités

- ✅ Analyse automatique du texte
- ✅ Scoring basé sur le Faisceau d'Indices de la DAJ
- ✅ Interface moderne et responsive
- ✅ Visualisations graphiques des scores
- ✅ Recommandations personnalisées

## Dépannage

### Le serveur ne démarre pas
- Vérifiez que Python 3.8+ est installé
- Vérifiez que toutes les dépendances sont installées
- Vérifiez que le port 5000 n'est pas déjà utilisé

### L'interface ne se connecte pas au backend
- Vérifiez que le serveur backend est bien démarré
- Vérifiez la console du navigateur pour les erreurs
- Assurez-vous que CORS est activé (déjà fait dans le code)

### L'analyse ne fonctionne pas
- Vérifiez que le texte contient au moins 10 caractères
- Essayez avec un texte plus détaillé contenant des mots-clés liés à l'innovation

