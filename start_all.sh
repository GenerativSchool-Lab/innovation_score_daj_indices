#!/bin/bash

# Script pour lancer le backend et le frontend ensemble

echo "🚀 Démarrage des serveurs..."
echo ""

# Vérifie que Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé."
    exit 1
fi

# Vérifie les dépendances
if ! python3 -c "import flask" 2>/dev/null; then
    echo "📦 Installation des dépendances..."
    pip3 install -r backend/requirements.txt
    echo ""
fi

# Fonction pour nettoyer les processus à la sortie
cleanup() {
    echo ""
    echo "🛑 Arrêt des serveurs..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    exit
}

trap cleanup SIGINT SIGTERM

# Démarre le backend
echo "📊 Démarrage du backend sur http://localhost:5000..."
cd "$(dirname "$0")"
python3 backend/app.py &
BACKEND_PID=$!

# Attend que le backend démarre
sleep 2

# Démarre le frontend
echo "🌐 Démarrage du frontend sur http://localhost:3030..."
cd frontend
python3 -m http.server 3030 &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Serveurs démarrés!"
echo "📊 Backend API: http://localhost:5000"
echo "🌐 Frontend: http://localhost:3030"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter les serveurs"
echo ""

# Attend que les processus se terminent
wait

