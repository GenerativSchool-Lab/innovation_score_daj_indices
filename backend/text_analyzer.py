"""
Analyseur de texte pour extraire les réponses du faisceau d'indices
à partir du contenu de slides ou de texte
"""

import re
from typing import Dict, List


class TextAnalyzer:
    """Analyse le texte pour déterminer les réponses aux questions du faisceau d'indices"""
    
    def __init__(self):
        # Mots-clés et patterns pour chaque question
        self.keywords = self._init_keywords()
    
    def _init_keywords(self) -> Dict[str, Dict[str, List[str]]]:
        """Initialise les mots-clés pour chaque question"""
        return {
            # Caractéristiques
            "char_1": {
                "positive": [
                    "nouvelle", "nouveau", "nouveaux", "nouvel", "nouvelles",
                    "améliorée", "amélioré", "améliorées", "améliorés",
                    "fonctionnalités", "performances", "caractéristiques techniques",
                    "supérieur", "supérieure", "meilleur", "meilleure",
                    "avancée", "avancé", "innovant", "innovante"
                ],
                "negative": [
                    "standard", "classique", "traditionnel", "existant", "habituel"
                ]
            },
            "char_2": {
                "positive": [
                    "technologie", "technologies", "nouvelle technologie",
                    "matériaux nouveaux", "composants nouveaux",
                    "méthode nouvelle", "procédé nouveau",
                    "ia", "intelligence artificielle", "machine learning",
                    "blockchain", "iot", "internet des objets",
                    "quantique", "biotechnologie", "nanotechnologie"
                ],
                "negative": []
            },
            "char_3": {
                "positive": [
                    "rupture", "disruptif", "disruptive", "révolutionnaire",
                    "révolutionne", "transforme", "changement majeur",
                    "paradigme", "nouveau paradigme", "breakthrough"
                ],
                "negative": []
            },
            "char_4": {
                "positive": [
                    "brevet", "brevets", "breveté", "brevetée",
                    "propriété intellectuelle", "pi", "ip",
                    "marque déposée", "savoir-faire", "know-how",
                    "licence exclusive", "technologie propriétaire"
                ],
                "negative": []
            },
            # Objectifs
            "obj_1": {
                "positive": [
                    "besoin non satisfait", "besoin mal satisfait",
                    "problème non résolu", "défi", "défis",
                    "manque", "lacune", "insuffisance",
                    "nouveau besoin", "émergent"
                ],
                "negative": []
            },
            "obj_2": {
                "positive": [
                    "performance supérieure", "efficacité améliorée",
                    "qualité supérieure", "meilleure performance",
                    "optimisation", "amélioration", "gain",
                    "réduction", "augmentation", "accélération"
                ],
                "negative": []
            },
            "obj_3": {
                "positive": [
                    "développement durable", "durable", "sustainability",
                    "transition écologique", "écologique", "environnement",
                    "inclusion sociale", "inclusion", "social",
                    "rse", "responsabilité sociale", "csr",
                    "carbone", "co2", "émissions", "renouvelable"
                ],
                "negative": []
            },
            "obj_4": {
                "positive": [
                    "amélioration processus", "optimisation processus",
                    "organisation", "méthode de travail",
                    "transformation", "digitalisation", "automatisation",
                    "efficacité opérationnelle", "productivité"
                ],
                "negative": []
            },
            # État opérationnel
            "op_1": {
                "positive": [
                    "prototype", "prototype fonctionnel", "pilote",
                    "déploiement", "déploiement initial", "mise en production",
                    "développement avancé", "phase avancée",
                    "trm", "mrl", "niveau de maturité"
                ],
                "negative": [
                    "concept", "idée", "recherche", "étude de faisabilité"
                ]
            },
            "op_2": {
                "positive": [
                    "test", "tests", "testé", "testée",
                    "expérimentation", "expérimenté", "validation",
                    "validé", "validée", "prouvé", "prouvée",
                    "cas d'usage", "proof of concept", "poc"
                ],
                "negative": []
            },
            "op_3": {
                "positive": [
                    "prêt", "prête", "disponible", "commercialisable",
                    "déploiement", "mise sur le marché", "go to market",
                    "moins de 2 ans", "dans 2 ans", "court terme"
                ],
                "negative": [
                    "long terme", "plus de 5 ans", "recherche"
                ]
            },
            "op_4": {
                "positive": [
                    "référence", "références", "cas client", "clients",
                    "retour d'expérience", "retours", "témoignage",
                    "déjà déployé", "en production", "utilisé"
                ],
                "negative": []
            },
            # Statut entreprise
            "comp_1": {
                "positive": [
                    "start-up", "startup", "pme", "pme innovante",
                    "jeune entreprise", "scale-up", "scaleup",
                    "entreprise en développement", "croissance"
                ],
                "negative": [
                    "grand groupe", "multinationale", "grande entreprise"
                ]
            },
            "comp_2": {
                "positive": [
                    "r&d", "recherche et développement", "rd",
                    "innovation", "laboratoire", "lab",
                    "équipe r&d", "département recherche"
                ],
                "negative": []
            },
            "comp_3": {
                "positive": [
                    "bpi", "banque publique d'investissement",
                    "label", "labels", "prix innovation",
                    "financement innovation", "subvention",
                    "french tech", "i-lab", "concours"
                ],
                "negative": []
            },
            "comp_4": {
                "positive": [
                    "cœur de l'activité", "activité principale",
                    "stratégie", "stratégique", "core business",
                    "produit phare", "solution principale"
                ],
                "negative": []
            }
        }
    
    def analyze_text(self, text: str) -> Dict[str, bool]:
        """
        Analyse le texte et retourne les réponses aux questions
        
        Args:
            text: Texte à analyser (contenu des slides)
            
        Returns:
            Dictionnaire {question_id: answer}
        """
        text_lower = text.lower()
        
        # Nettoie le texte (supprime les caractères spéciaux excessifs)
        text_clean = re.sub(r'[^\w\s\-]', ' ', text_lower)
        text_clean = re.sub(r'\s+', ' ', text_clean)
        
        answers = {}
        
        for question_id, keywords in self.keywords.items():
            # Compte les occurrences de mots-clés positifs
            positive_count = sum(
                len(re.findall(r'\b' + re.escape(kw) + r'\b', text_clean))
                for kw in keywords["positive"]
            )
            
            # Compte les occurrences de mots-clés négatifs
            negative_count = sum(
                len(re.findall(r'\b' + re.escape(kw) + r'\b', text_clean))
                for kw in keywords["negative"]
            )
            
            # Détermine la réponse
            # Si on trouve des mots-clés positifs et pas de négatifs, ou si positif > négatif
            if positive_count > 0 and negative_count == 0:
                answers[question_id] = True
            elif positive_count > negative_count and positive_count > 0:
                answers[question_id] = True
            elif negative_count > positive_count:
                answers[question_id] = False
            else:
                # Par défaut, si aucun indicateur clair, on considère comme False
                # mais on peut être plus permissif selon le contexte
                answers[question_id] = positive_count > 0
        
        return answers
    
    def get_confidence(self, text: str, question_id: str) -> float:
        """
        Retourne un score de confiance pour une question donnée
        
        Returns:
            Score entre 0 et 1
        """
        if question_id not in self.keywords:
            return 0.0
        
        text_lower = text.lower()
        text_clean = re.sub(r'[^\w\s\-]', ' ', text_lower)
        text_clean = re.sub(r'\s+', ' ', text_clean)
        
        keywords = self.keywords[question_id]
        positive_count = sum(
            len(re.findall(r'\b' + re.escape(kw) + r'\b', text_clean))
            for kw in keywords["positive"]
        )
        
        # Normalise entre 0 et 1 (max 5 occurrences = 1.0)
        confidence = min(positive_count / 5.0, 1.0)
        return confidence

