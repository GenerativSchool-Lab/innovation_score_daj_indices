#!/bin/bash

# Script de démarrage du serveur d'évaluation d'innovation

echo "🚀 Démarrage du serveur d'évaluation d'innovation..."
echo ""

# Vérifie que Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifie que les dépendances sont installées
echo "📦 Vérification des dépendances..."
if ! python3 -c "import flask" 2>/dev/null; then
    echo "⚠️  Flask n'est pas installé. Installation en cours..."
    pip3 install -r backend/requirements.txt
fi

echo ""
echo "✅ Démarrage du serveur..."
echo "📊 API disponible sur http://localhost:5000"
echo "🌐 Ouvrez frontend/index.html dans votre navigateur"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter le serveur"
echo ""

# Démarre le serveur
cd "$(dirname "$0")"
python3 backend/app.py

