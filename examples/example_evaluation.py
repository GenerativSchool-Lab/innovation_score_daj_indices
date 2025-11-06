#!/usr/bin/env python3
"""
Exemple d'utilisation de l'évaluateur d'innovation
"""

import sys
from pathlib import Path

# Ajoute le répertoire parent au path pour importer l'évaluateur
sys.path.insert(0, str(Path(__file__).parent.parent))

from evaluation.evaluator import InnovationEvaluator


def example_evaluation_1():
    """Exemple 1: Solution hautement innovante"""
    print("\n" + "=" * 70)
    print("EXEMPLE 1: Solution hautement innovante (Start-up tech)")
    print("=" * 70)
    
    evaluator = InnovationEvaluator()
    
    # Réponses pour une solution très innovante
    answers = {
        # Caractéristiques - toutes positives
        "char_1": True,   # Fonctionnalités nouvelles
        "char_2": True,   # Technologies nouvelles
        "char_3": True,   # Rupture significative
        "char_4": True,   # Propriété intellectuelle
        
        # Objectifs - tous positifs
        "obj_1": True,    # Besoin non satisfait
        "obj_2": True,    # Performance supérieure
        "obj_3": True,    # Développement durable
        "obj_4": True,    # Amélioration organisationnelle
        
        # État opérationnel - avancé
        "op_1": True,     # Développement avancé
        "op_2": True,     # Tests réalisés
        "op_3": True,     # Prête à déployer
        "op_4": True,     # Références disponibles
        
        # Statut entreprise - start-up innovante
        "comp_1": True,   # Start-up
        "comp_2": True,   # R&D significative
        "comp_3": True,   # Financements innovation
        "comp_4": True    # Solution au cœur de l'activité
    }
    
    result = evaluator.evaluate(answers)
    print_result(result)


def example_evaluation_2():
    """Exemple 2: Solution modérément innovante"""
    print("\n" + "=" * 70)
    print("EXEMPLE 2: Solution modérément innovante (Amélioration incrémentale)")
    print("=" * 70)
    
    evaluator = InnovationEvaluator()
    
    # Réponses pour une solution modérément innovante
    answers = {
        # Caractéristiques - partiellement positives
        "char_1": True,   # Fonctionnalités améliorées
        "char_2": False,  # Pas de technologies nouvelles
        "char_3": False,  # Pas de rupture
        "char_4": False,  # Pas de PI spécifique
        
        # Objectifs - majoritairement positifs
        "obj_1": True,    # Besoin partiellement satisfait
        "obj_2": True,    # Performance améliorée
        "obj_3": True,    # Contribue au DD
        "obj_4": True,    # Amélioration organisationnelle
        
        # État opérationnel - en développement
        "op_1": True,     # Prototype
        "op_2": True,     # Tests en cours
        "op_3": False,    # Pas encore prête
        "op_4": False,    # Peu de références
        
        # Statut entreprise - PME établie
        "comp_1": False,  # PME établie
        "comp_2": True,   # R&D modérée
        "comp_3": False,  # Pas de labels spécifiques
        "comp_4": True    # Solution importante
    }
    
    result = evaluator.evaluate(answers)
    print_result(result)


def example_evaluation_3():
    """Exemple 3: Solution peu innovante"""
    print("\n" + "=" * 70)
    print("EXEMPLE 3: Solution peu innovante (Solution standard)")
    print("=" * 70)
    
    evaluator = InnovationEvaluator()
    
    # Réponses pour une solution peu innovante
    answers = {
        # Caractéristiques - majoritairement négatives
        "char_1": False,  # Pas de fonctionnalités nouvelles
        "char_2": False,  # Technologies standard
        "char_3": False,  # Pas de rupture
        "char_4": False,  # Pas de PI
        
        # Objectifs - partiellement positifs
        "obj_1": False,   # Besoin déjà satisfait
        "obj_2": True,    # Performance correcte
        "obj_3": False,   # Pas d'impact DD spécifique
        "obj_4": False,   # Pas d'amélioration majeure
        
        # État opérationnel - mature
        "op_1": True,     # Solution mature
        "op_2": True,     # Bien testée
        "op_3": True,     # Déployable
        "op_4": True,     # Nombreuses références
        
        # Statut entreprise - grande entreprise
        "comp_1": False,  # Grande entreprise
        "comp_2": False,  # R&D limitée
        "comp_3": False,  # Pas de labels innovation
        "comp_4": False   # Solution parmi d'autres
    }
    
    result = evaluator.evaluate(answers)
    print_result(result)


def print_result(result):
    """Affiche les résultats de l'évaluation"""
    print(f"\n📊 SCORE GLOBAL")
    print(f"   {result.total_score:.2f} / {result.max_score:.2f} points")
    print(f"   {result.percentage:.1f}%")
    
    print(f"\n✅ ÉVALUATION")
    print(f"   Innovante: {'✓ OUI' if result.is_innovative else '✗ NON'}")
    print(f"   Hautement innovante: {'✓ OUI' if result.is_highly_innovative else '✗ NON'}")
    
    print(f"\n📈 SCORES PAR DIMENSION")
    for dim_id, dim_data in result.dimension_scores.items():
        status = "✓" if dim_data['percentage'] >= 60 else "⚠" if dim_data['percentage'] >= 40 else "✗"
        print(f"   {status} {dim_data['label']}")
        print(f"      {dim_data['score']:.2f} / {dim_data['max_score']:.2f} ({dim_data['percentage']:.1f}%)")
    
    if result.recommendations:
        print(f"\n💡 RECOMMANDATIONS")
        for i, rec in enumerate(result.recommendations, 1):
            print(f"   {i}. {rec}")
    
    print()


def interactive_evaluation():
    """Mode interactif pour évaluer une solution"""
    print("\n" + "=" * 70)
    print("ÉVALUATION INTERACTIVE D'INNOVATION")
    print("=" * 70)
    print("\nRépondez aux questions suivantes (o/n pour oui/non)\n")
    
    evaluator = InnovationEvaluator()
    questions = evaluator.get_questions()
    answers = {}
    
    current_dimension = None
    for q in questions:
        # Affiche le titre de la dimension si changement
        if q['dimension'] != current_dimension:
            current_dimension = q['dimension']
            print(f"\n{'=' * 70}")
            print(f"{q['dimension_label'].upper()}")
            print(f"{'=' * 70}\n")
        
        # Pose la question
        while True:
            response = input(f"❓ {q['question']}\n   Réponse (o/n): ").strip().lower()
            if response in ['o', 'oui', 'y', 'yes', '1', 'true']:
                answers[q['id']] = True
                break
            elif response in ['n', 'non', 'no', '0', 'false']:
                answers[q['id']] = False
                break
            else:
                print("   Veuillez répondre par 'o' (oui) ou 'n' (non)")
    
    # Évalue
    result = evaluator.evaluate(answers)
    print_result(result)
    
    # Propose d'exporter
    export = input("\n💾 Exporter le rapport ? (o/n): ").strip().lower()
    if export in ['o', 'oui', 'y', 'yes']:
        output_path = input("   Nom du fichier (défaut: evaluation_report.json): ").strip()
        if not output_path:
            output_path = "evaluation_report.json"
        evaluator.export_evaluation_report(result, output_path)
        print(f"   ✓ Rapport exporté dans {output_path}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Évaluateur d'innovation pour les achats publics")
    parser.add_argument(
        "--mode",
        choices=["example1", "example2", "example3", "interactive", "all"],
        default="all",
        help="Mode d'exécution"
    )
    
    args = parser.parse_args()
    
    if args.mode == "example1":
        example_evaluation_1()
    elif args.mode == "example2":
        example_evaluation_2()
    elif args.mode == "example3":
        example_evaluation_3()
    elif args.mode == "interactive":
        interactive_evaluation()
    else:
        example_evaluation_1()
        example_evaluation_2()
        example_evaluation_3()
        print("\n" + "=" * 70)
        print("Pour une évaluation interactive, utilisez: python examples/example_evaluation.py --mode interactive")
        print("=" * 70)

