# 🚀 Guide de Démarrage Rapide

## Installation et Lancement en 3 étapes

### 1️⃣ Installer les dépendances

```bash
pip install -r backend/requirements.txt
```

Ou avec npm :
```bash
npm install
```

### 2️⃣ Lancer le serveur de développement

```bash
npm run dev
```

Ou avec make :
```bash
make dev
```

Ou directement :
```bash
./run_dev.sh
```

### 3️⃣ Ouvrir l'interface

Ouvrez `frontend/index.html` dans votre navigateur, ou utilisez :

```bash
npm run serve:frontend
```

Puis ouvrez http://localhost:8000

## 📋 Commandes Disponibles

### Avec npm
```bash
npm install              # Installe les dépendances Python
npm run dev              # Lance le serveur de développement
npm start                # Lance le serveur (production)
npm run serve:frontend   # Lance un serveur pour le frontend
npm test                 # Lance les exemples de test
```

### Avec make
```bash
make install             # Installe les dépendances
make dev                 # Lance le serveur de développement
make start               # Lance le serveur (production)
make test                # Lance les tests
make clean               # Nettoie les fichiers temporaires
```

### Directement
```bash
pip install -r backend/requirements.txt
python3 backend/app.py
```

## 🌐 URLs

- **Backend API** : http://localhost:5000
- **Frontend** : Ouvrez `frontend/index.html` ou http://localhost:8000 (si vous utilisez `npm run serve:frontend`)

## ✅ Vérification

Pour vérifier que le serveur fonctionne :

```bash
curl http://localhost:5000/api/health
```

Vous devriez recevoir :
```json
{
  "status": "healthy",
  "service": "Innovation Evaluator API"
}
```

## 🎯 Utilisation

1. Collez le contenu de vos slides dans la zone de texte
2. Cliquez sur "Analyser l'innovation"
3. Consultez les résultats détaillés

## 🐛 Dépannage

### Le serveur ne démarre pas
- Vérifiez que Python 3.8+ est installé : `python3 --version`
- Vérifiez que Flask est installé : `pip3 list | grep Flask`
- Vérifiez que le port 5000 n'est pas utilisé

### L'interface ne se connecte pas
- Vérifiez que le serveur backend est bien démarré
- Ouvrez la console du navigateur (F12) pour voir les erreurs
- Vérifiez que CORS est activé (déjà fait dans le code)

