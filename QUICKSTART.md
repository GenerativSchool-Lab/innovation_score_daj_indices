# Guide de Démarrage Rapide

## Vue d'Ensemble

Ce projet implémente le cadre d'évaluation de l'innovation défini par le gouvernement français pour les achats publics, basé sur le **Faisceau d'Indices** de la DAJ.

## Structure du Projet

```
paris innovation/
├── README.md                    # Documentation principale
├── QUICKSTART.md               # Ce guide
├── framework/                  # Définition du cadre
│   └── definition.json         # Structure du cadre
├── criteria/                   # Critères d'évaluation
│   └── faisceau_indices.json   # Questions et pondérations
├── evaluation/                 # Outils d'évaluation
│   ├── evaluator.py           # Évaluateur principal
│   └── requirements.txt       # Dépendances
├── examples/                   # Exemples d'utilisation
│   └── example_evaluation.py  # Scripts d'exemple
└── docs/                      # Documentation
    └── references.md          # Références officielles
```

## Utilisation Rapide

### 1. Évaluation Simple (Python)

```python
from evaluation.evaluator import InnovationEvaluator

# Initialise l'évaluateur
evaluator = InnovationEvaluator()

# Prépare les réponses (exemple)
answers = {
    "char_1": True,   # Fonctionnalités nouvelles
    "char_2": True,   # Technologies nouvelles
    "char_3": False,  # Pas de rupture
    # ... autres questions
}

# Évalue
result = evaluator.evaluate(answers)

# Affiche les résultats
print(f"Score: {result.percentage:.1f}%")
print(f"Innovante: {result.is_innovative}")
```

### 2. Mode Interactif

Lancez l'évaluation interactive pour répondre aux questions une par une :

```bash
python3 examples/example_evaluation.py --mode interactive
```

### 3. Exemples Pré-définis

Testez avec des exemples :

```bash
# Solution hautement innovante
python3 examples/example_evaluation.py --mode example1

# Solution modérément innovante
python3 examples/example_evaluation.py --mode example2

# Solution peu innovante
python3 examples/example_evaluation.py --mode example3

# Tous les exemples
python3 examples/example_evaluation.py --mode all
```

## Les 4 Dimensions d'Évaluation

1. **Caractéristiques de la solution** (4 questions)
   - Fonctionnalités nouvelles
   - Technologies utilisées
   - Rupture avec le marché
   - Propriété intellectuelle

2. **Objectifs poursuivis** (4 questions)
   - Besoin non satisfait
   - Performance supérieure
   - Contribution au développement durable
   - Amélioration organisationnelle

3. **État d'avancement opérationnel** (4 questions)
   - Stade de développement
   - Tests et validations
   - Prêt au déploiement
   - Références disponibles

4. **Statut de l'entreprise** (4 questions)
   - Type d'entreprise (start-up, PME)
   - Activité R&D
   - Financements/labels innovation
   - Place dans la stratégie

## Seuils d'Évaluation

- **≥ 60%** : Solution considérée comme **innovante**
- **≥ 80%** : Solution considérée comme **hautement innovante**

## Personnalisation

### Modifier les Questions

Éditez `criteria/faisceau_indices.json` pour :
- Ajouter/modifier des questions
- Ajuster les pondérations (weights)
- Modifier les dimensions

### Modifier les Seuils

Dans `criteria/faisceau_indices.json`, section `scoring` :

```json
"threshold": {
    "innovative": 0.6,      // 60%
    "highly_innovative": 0.8 // 80%
}
```

## Export des Résultats

```python
# Exporte un rapport JSON
evaluator.export_evaluation_report(result, "rapport_evaluation.json")
```

## Ressources Officielles

- **Site DAJ**: https://www.economie.gouv.fr/daj/commande-publique/achats-publics-durables-et-dinnovation/achat-public-de-solutions-innovantes
- **Guide 2024**: Disponible sur le site de la DAJ
- **Innov'score**: Questionnaire en ligne officiel

## Support

Pour toute question sur le cadre d'évaluation, consultez :
- `docs/references.md` - Références officielles
- `README.md` - Documentation complète
- Le guide officiel de la DAJ (édition 2024)

