"""
Flask Backend API pour l'évaluation d'innovation
Analyse le contenu de slides et détermine si une solution est innovante
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
from pathlib import Path

# Ajoute le répertoire parent au path
sys.path.insert(0, str(Path(__file__).parent.parent))

from evaluation.evaluator import InnovationEvaluator
from backend.text_analyzer import TextAnalyzer

app = Flask(__name__)
# Configure CORS pour autoriser les requêtes depuis le frontend
# Configuration plus permissive pour le développement
CORS(app, 
     origins=["http://localhost:3030", "http://127.0.0.1:3030"],
     methods=["GET", "POST", "OPTIONS"],
     allow_headers=["Content-Type", "Authorization", "X-Requested-With"],
     supports_credentials=True)

# Initialise les composants
evaluator = InnovationEvaluator()
text_analyzer = TextAnalyzer()


@app.route('/')
def index():
    """Route racine - redirige vers le frontend"""
    return jsonify({
        "status": "ok",
        "message": "API d'évaluation d'innovation - Utilisez /analyze pour analyser du contenu"
    })


@app.route('/api/analyze', methods=['POST'])
def analyze():
    """
    Analyse le contenu de slides/text et détermine si la solution est innovante
    
    Body JSON attendu:
    {
        "content": "texte des slides..."
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'content' not in data:
            return jsonify({
                "error": "Le champ 'content' est requis"
            }), 400
        
        content = data['content']
        
        if not content or len(content.strip()) < 10:
            return jsonify({
                "error": "Le contenu doit contenir au moins 10 caractères"
            }), 400
        
        # Analyse le texte pour extraire les réponses
        answers = text_analyzer.analyze_text(content)
        
        # Évalue avec l'évaluateur
        result = evaluator.evaluate(answers)
        
        # Prépare la réponse
        response = {
            "success": True,
            "score": {
                "total": round(result.total_score, 2),
                "max": round(result.max_score, 2),
                "percentage": round(result.percentage, 1)
            },
            "is_innovative": result.is_innovative,
            "is_highly_innovative": result.is_highly_innovative,
            "dimensions": {
                dim_id: {
                    "label": dim_data["label"],
                    "score": round(dim_data["score"], 2),
                    "max_score": round(dim_data["max_score"], 2),
                    "percentage": round(dim_data["percentage"], 1)
                }
                for dim_id, dim_data in result.dimension_scores.items()
            },
            "recommendations": result.recommendations,
            "answers": answers  # Retourne aussi les réponses détectées
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            "error": f"Erreur lors de l'analyse: {str(e)}"
        }), 500


@app.route('/api/questions', methods=['GET'])
def get_questions():
    """Retourne toutes les questions du faisceau d'indices"""
    try:
        questions = evaluator.get_questions()
        return jsonify({
            "success": True,
            "questions": questions
        })
    except Exception as e:
        return jsonify({
            "error": f"Erreur: {str(e)}"
        }), 500


@app.route('/api/health', methods=['GET', 'OPTIONS'])
def health():
    """Health check endpoint"""
    if request.method == 'OPTIONS':
        return '', 200
    return jsonify({
        "status": "healthy",
        "service": "Innovation Evaluator API"
    })


@app.after_request
def after_request(response):
    """Ajoute les headers CORS à toutes les réponses"""
    origin = request.headers.get('Origin')
    if origin in ['http://localhost:3030', 'http://127.0.0.1:3030']:
        response.headers.add('Access-Control-Allow-Origin', origin)
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization,X-Requested-With')
        response.headers.add('Access-Control-Allow-Methods', 'GET,POST,OPTIONS')
        response.headers.add('Access-Control-Allow-Credentials', 'true')
    return response


if __name__ == '__main__':
    print("🚀 Démarrage du serveur d'évaluation d'innovation...")
    print("📊 API Backend disponible sur http://localhost:5001")
    print("🌐 Frontend disponible sur http://localhost:3030")
    print("   Lancez: npm run serve:frontend dans un autre terminal")
    app.run(debug=True, port=5001)

