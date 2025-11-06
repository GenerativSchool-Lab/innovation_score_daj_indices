.PHONY: install dev start test clean help

help:
	@echo "Commandes disponibles:"
	@echo "  make install  - Installe les dépendances Python"
	@echo "  make dev      - Lance le serveur de développement"
	@echo "  make start    - Lance le serveur (production)"
	@echo "  make test     - Lance les tests/exemples"
	@echo "  make clean    - Nettoie les fichiers temporaires"

install:
	@echo "📦 Installation des dépendances..."
	pip3 install -r backend/requirements.txt

dev:
	@echo "🚀 Démarrage du serveur de développement..."
	python3 backend/app.py

start:
	@echo "🚀 Démarrage du serveur..."
	python3 backend/app.py

test:
	@echo "🧪 Lancement des tests..."
	python3 examples/example_evaluation.py --mode all

clean:
	@echo "🧹 Nettoyage..."
	find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true

