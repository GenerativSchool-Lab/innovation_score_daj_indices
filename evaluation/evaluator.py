"""
Évaluateur d'Innovation pour les Achats Publics Français
Basé sur le Faisceau d'Indices de la DAJ
"""

import json
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class Question:
    """Représente une question du faisceau d'indices"""
    id: str
    question: str
    type: str
    weight: float
    answer: Optional[bool] = None


@dataclass
class Dimension:
    """Représente une dimension d'évaluation"""
    id: str
    label: str
    questions: List[Question] = field(default_factory=list)
    
    def get_score(self) -> Dict[str, float]:
        """Calcule le score pour cette dimension"""
        if not self.questions:
            return {"score": 0.0, "max_score": 0.0, "percentage": 0.0}
        
        total_weight = sum(q.weight for q in self.questions)
        answered_weight = sum(q.weight for q in self.questions if q.answer is True)
        
        return {
            "score": answered_weight,
            "max_score": total_weight,
            "percentage": (answered_weight / total_weight * 100) if total_weight > 0 else 0.0
        }


@dataclass
class EvaluationResult:
    """Résultat d'une évaluation d'innovation"""
    total_score: float
    max_score: float
    percentage: float
    is_innovative: bool
    is_highly_innovative: bool
    dimension_scores: Dict[str, Dict[str, float]]
    recommendations: List[str] = field(default_factory=list)


class InnovationEvaluator:
    """Évaluateur principal basé sur le Faisceau d'Indices"""
    
    def __init__(self, criteria_path: Optional[str] = None):
        """Initialise l'évaluateur avec les critères du faisceau d'indices"""
        if criteria_path is None:
            criteria_path = Path(__file__).parent.parent / "criteria" / "faisceau_indices.json"
        
        with open(criteria_path, 'r', encoding='utf-8') as f:
            self.criteria_data = json.load(f)
        
        self.dimensions = self._load_dimensions()
    
    def _load_dimensions(self) -> List[Dimension]:
        """Charge les dimensions depuis le fichier JSON"""
        dimensions = []
        for dim_data in self.criteria_data["faisceau_indices"]["dimensions"]:
            questions = [
                Question(
                    id=q["id"],
                    question=q["question"],
                    type=q["type"],
                    weight=q["weight"]
                )
                for q in dim_data["questions"]
            ]
            dimensions.append(
                Dimension(
                    id=dim_data["id"],
                    label=dim_data["label"],
                    questions=questions
                )
            )
        return dimensions
    
    def evaluate(self, answers: Dict[str, bool]) -> EvaluationResult:
        """
        Évalue une solution en fonction des réponses fournies
        
        Args:
            answers: Dictionnaire {question_id: answer} avec les réponses
            
        Returns:
            EvaluationResult avec le score et les recommandations
        """
        # Applique les réponses aux questions
        for dimension in self.dimensions:
            for question in dimension.questions:
                if question.id in answers:
                    question.answer = answers[question.id]
        
        # Calcule les scores par dimension
        dimension_scores = {}
        total_score = 0.0
        max_score = 0.0
        
        for dimension in self.dimensions:
            dim_score = dimension.get_score()
            dimension_scores[dimension.id] = {
                "label": dimension.label,
                **dim_score
            }
            total_score += dim_score["score"]
            max_score += dim_score["max_score"]
        
        # Calcule le pourcentage
        percentage = (total_score / max_score * 100) if max_score > 0 else 0.0
        
        # Détermine si la solution est innovante
        threshold = self.criteria_data["scoring"]["threshold"]
        is_innovative = percentage >= (threshold["innovative"] * 100)
        is_highly_innovative = percentage >= (threshold["highly_innovative"] * 100)
        
        # Génère des recommandations
        recommendations = self._generate_recommendations(dimension_scores, percentage)
        
        return EvaluationResult(
            total_score=total_score,
            max_score=max_score,
            percentage=percentage,
            is_innovative=is_innovative,
            is_highly_innovative=is_highly_innovative,
            dimension_scores=dimension_scores,
            recommendations=recommendations
        )
    
    def _generate_recommendations(self, dimension_scores: Dict, percentage: float) -> List[str]:
        """Génère des recommandations basées sur les scores"""
        recommendations = []
        
        if percentage < 40:
            recommendations.append(
                "La solution présente peu d'indices d'innovation. "
                "Envisagez de renforcer les aspects innovants ou de clarifier leur caractère novateur."
            )
        elif percentage < 60:
            recommendations.append(
                "La solution présente certains indices d'innovation mais pourrait être renforcée. "
                "Concentrez-vous sur les dimensions avec les scores les plus faibles."
            )
        elif percentage < 80:
            recommendations.append(
                "La solution présente un caractère innovant significatif. "
                "Elle peut être considérée comme innovante selon le cadre d'évaluation."
            )
        else:
            recommendations.append(
                "La solution présente un caractère hautement innovant. "
                "Elle répond clairement aux critères d'innovation du Code de la commande publique."
            )
        
        # Recommandations par dimension
        for dim_id, dim_data in dimension_scores.items():
            if dim_data["percentage"] < 50:
                dim_label = dim_data["label"]
                recommendations.append(
                    f"Renforcer la dimension '{dim_label}' : "
                    f"actuellement à {dim_data['percentage']:.1f}%"
                )
        
        return recommendations
    
    def get_questions(self) -> List[Dict]:
        """Retourne toutes les questions du faisceau d'indices"""
        questions = []
        for dimension in self.dimensions:
            for question in dimension.questions:
                questions.append({
                    "id": question.id,
                    "dimension": dimension.id,
                    "dimension_label": dimension.label,
                    "question": question.question,
                    "type": question.type,
                    "weight": question.weight
                })
        return questions
    
    def export_evaluation_report(self, result: EvaluationResult, output_path: str):
        """Exporte un rapport d'évaluation au format JSON"""
        report = {
            "evaluation_date": str(Path(output_path).stat().st_mtime) if Path(output_path).exists() else None,
            "total_score": result.total_score,
            "max_score": result.max_score,
            "percentage": result.percentage,
            "is_innovative": result.is_innovative,
            "is_highly_innovative": result.is_highly_innovative,
            "dimension_scores": result.dimension_scores,
            "recommendations": result.recommendations
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        return report


def main():
    """Exemple d'utilisation de l'évaluateur"""
    evaluator = InnovationEvaluator()
    
    # Exemple de réponses (à remplacer par les vraies réponses)
    example_answers = {
        "char_1": True,
        "char_2": True,
        "char_3": False,
        "char_4": True,
        "obj_1": True,
        "obj_2": True,
        "obj_3": True,
        "obj_4": False,
        "op_1": True,
        "op_2": True,
        "op_3": True,
        "op_4": False,
        "comp_1": True,
        "comp_2": True,
        "comp_3": False,
        "comp_4": True
    }
    
    result = evaluator.evaluate(example_answers)
    
    print("=" * 60)
    print("RÉSULTAT DE L'ÉVALUATION D'INNOVATION")
    print("=" * 60)
    print(f"\nScore total: {result.total_score:.2f} / {result.max_score:.2f}")
    print(f"Pourcentage: {result.percentage:.1f}%")
    print(f"\nInnovante: {'Oui' if result.is_innovative else 'Non'}")
    print(f"Hautement innovante: {'Oui' if result.is_highly_innovative else 'Non'}")
    
    print("\n" + "=" * 60)
    print("SCORES PAR DIMENSION")
    print("=" * 60)
    for dim_id, dim_data in result.dimension_scores.items():
        print(f"\n{dim_data['label']}:")
        print(f"  Score: {dim_data['score']:.2f} / {dim_data['max_score']:.2f}")
        print(f"  Pourcentage: {dim_data['percentage']:.1f}%")
    
    print("\n" + "=" * 60)
    print("RECOMMANDATIONS")
    print("=" * 60)
    for i, rec in enumerate(result.recommendations, 1):
        print(f"{i}. {rec}")


if __name__ == "__main__":
    main()

