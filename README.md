# Cadre d'Évaluation de l'Innovation - Achat Public Français

Ce projet implémente le cadre d'évaluation de l'innovation défini par le gouvernement français pour les achats publics, basé sur les ressources de la Direction des Affaires Juridiques (DAJ).

## Source
- **Site officiel**: https://www.economie.gouv.fr/daj/commande-publique/achats-publics-durables-et-dinnovation/achat-public-de-solutions-innovantes
- **Guide**: Guide de l'achat public de solutions innovantes (édition 2024)
- **Outil en ligne**: Innov'score

## Définition de l'Innovation

Selon le Code de la commande publique, une solution est considérée comme **innovante** si elle consiste en des travaux, fournitures ou services **nouveaux ou sensiblement améliorés**.

Le caractère innovant peut se manifester par :
1. **Nouveaux procédés de production ou de construction**
2. **Nouvelles méthodes de commercialisation**
3. **Nouvelles méthodes organisationnelles** dans les pratiques, l'organisation du lieu de travail ou les relations extérieures de l'entreprise

## Faisceau d'Indices

Le faisceau d'indices est un outil d'évaluation sous forme de questions portant sur :

1. **Les caractéristiques de la solution envisagée**
2. **Les objectifs poursuivis par cette solution**
3. **Son état d'avancement opérationnel**
4. **Le statut de l'entreprise qui la propose**

## Structure du Projet

- `framework/` - Structure du cadre d'évaluation
- `criteria/` - Critères et questions du faisceau d'indices
- `evaluation/` - Outils d'évaluation et scoring
- `backend/` - API Flask pour l'analyse de texte
- `frontend/` - Interface web moderne pour l'analyse
- `docs/` - Documentation et références
- `examples/` - Exemples d'utilisation

## 🚀 Démarrage Rapide

### Installation et Lancement

```bash
# Installer les dépendances Python
pip install -r backend/requirements.txt

# Ou avec npm (script d'installation)
npm install

# Lancer le serveur de développement
npm run dev
# ou
./run_dev.sh
```

### Utilisation

1. **Démarrer le backend** :
   ```bash
   npm run dev
   ```
   Le serveur backend sera disponible sur `http://localhost:5000`

2. **Démarrer le frontend** (dans un autre terminal) :
   ```bash
   npm run serve:frontend
   ```
   Le frontend sera disponible sur `http://localhost:3030`

   Ou lancez les deux ensemble :
   ```bash
   ./start_all.sh
   ```

3. **Utiliser l'interface** :
   - Collez le contenu de vos slides dans la zone de texte
   - Cliquez sur "Analyser l'innovation"
   - Consultez les résultats détaillés

### Commandes Disponibles

```bash
npm install              # Installe les dépendances Python
npm run dev              # Lance le backend sur http://localhost:5000
npm run serve:frontend   # Lance le frontend sur http://localhost:3030
npm start                # Lance le serveur backend (production)
./start_all.sh           # Lance backend + frontend ensemble
npm test                 # Lance les exemples de test
```

### Utilisation en Ligne de Commande

```bash
python3 examples/example_evaluation.py --mode interactive
```

Voir `QUICKSTART.md` pour plus de détails.

