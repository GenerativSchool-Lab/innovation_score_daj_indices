#!/bin/bash

# Script de développement - Lance le serveur backend

echo "🚀 Démarrage du serveur de développement..."
echo ""

# Vérifie que Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifie et installe les dépendances si nécessaire
if ! python3 -c "import flask" 2>/dev/null; then
    echo "📦 Installation des dépendances Python..."
    pip3 install -r backend/requirements.txt
    echo ""
fi

echo "✅ Démarrage du serveur Flask..."
echo ""
echo "📊 API Backend: http://localhost:5000"
echo "🌐 Frontend: Ouvrez frontend/index.html dans votre navigateur"
echo "   Ou utilisez: npm run serve:frontend"
echo ""
echo "💡 Endpoints disponibles:"
echo "   - GET  http://localhost:5000/api/health"
echo "   - GET  http://localhost:5000/api/questions"
echo "   - POST http://localhost:5000/api/analyze"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter"
echo ""

# Démarre le serveur
cd "$(dirname "$0")"
python3 backend/app.py

