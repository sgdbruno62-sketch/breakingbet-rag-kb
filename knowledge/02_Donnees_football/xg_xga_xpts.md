---
schema: rag-football-v1
id: 02-donnees/xg-xga-xpts
title: xG, xGA, xPTS
summary: Définition et interprétation des métriques xG, xGA et xPTS pour l analyse des performances.
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p1
version: 0.2.0
language: fr
created: 2026-07-25
updated: 2026-07-26
last_verified: null
aliases: []
tags:
  - xg
  - statistiques
  - analyse
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/resultats-forme
  - 02-donnees/domicile-exterieur
contradictions: []
---

# Expected Goals (xG), xGA et xPTS

## Objectif

Définir et interpréter les métriques de performance avancée xG (expected goals), xGA (expected goals against) et xPTS (expected points) pour évaluer les performances réelles des équipes au-delà des résultats bruts.

## Définition

> L'expected goal offensif (noté xG) est le nombre de buts qu'aurait dû marquer une équipe selon un calcul de probabilités.

Les analystes utilisent une base de données de **plusieurs dizaines de milliers de matchs**. Ils extraient les occasions de buts similaires pour en déduire un expected goal relatif à chaque situation.

**Exemple** : une occasion avec un xG de 0.50 signifie que sur 10 situations quasi-identiques, on s'attend à 5 buts inscrits. En additionnant les xG de chaque occasion créée par une équipe, on obtient son xG global pour le match.

> Le xGA (« expected goal against ») est le nombre de buts qu'une équipe aurait dû encaisser, suivant le même calcul que le xG.

C'est le symétrique du xG pour le secteur défensif, avec quelques nuances marginales (placement défensif, qualité du gardien).

**Exemple** : une équipe encaisse 3 buts avec un xGA de 1.28 → soit malchance, soit très mauvaise défense.

> Le Xpts d'un club représente le nombre de points qu'il devrait avoir, en ne tenant compte que des xG (en faisant abstraction de la chance/malchance).

- Si **xPTS > points réels** → équipe malchanceuse (sous-performe)
- Si **xPTS < points réels** → équipe chanceuse (sur-performe)

**Exemple cité** (Monaco/Lyon, 35e journée L1) :
- Monaco : 71 pts réels, xPTS de 66.72 → +4.28 pts (chanceux)
- Lyon : 67 pts réels, xPTS de 71.50 → −4.50 pts (malchanceux)
- Résultat : Lyon gagne 2-3 (la chance a tourné)

## Périmètre

### Inclus

- Calcul du xG offensif par sommation des occasions créées
- Calcul du xGA défensif (symétrique du xG)
- Calcul du xPTS comme dérivation théorique des points
- Interprétation des écarts entre valeurs attendues et valeurs réelles
- Application aux paris over/under

### Exclu

- Les modèles mathématiques sous-jacents au calcul du xG (propriété des data providers)
- Les différences méthodologiques entre fournisseurs de données (Statsbomb, Opta, etc.)
- L'analyse comparative détaillée des plateformes de données

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| xG | Expected goals offensifs par match | Nombre décimal | Fbref (Statsbomb), Footystats | Oui |
| xGA | Expected goals contre par match | Nombre décimal | Fbref (Statsbomb), Footystats | Oui |
| Points réels | Points actuels au classement | Entier | Classement officiel | Oui |
| xPTS | Points théoriques attendus | Nombre décimal | Fbref (Statsbomb) | Oui |

Sites gratuits recommandés :

| Site | Avis Pariezmieux |
|------|------------------|
| **Fbref** (données Statsbomb) | ✅ Principalement utilisé. Interface en français, présentation claire. |
| **Footystats** | ❌ Pas de version française, présentation "trop brouillonne" |

## Méthode

### Différence xG − xGA

| Situation | Interprétation |
|-----------|----------------|
| (xG − xGA) nettement **positif** | Équipe malchanceuse OU attaquants peu efficaces |
| (xG − xGA) nettement **négatif** | Équipe chanceuse OU très mauvaise défensivement |

C'est l'analyse du parieur et sa connaissance de l'effectif qui orientent vers le pari.

### Application aux over/under

- **Pari Over** : 2 équipes avec xG et xGA **supérieurs** à la moyenne de la ligue
- **Pari Under** : 2 équipes avec xG et xGA **inférieurs** à la moyenne de la ligue

Interprétation :
- Faible xG → difficulté à créer des occasions dangereuses
- Faible xGA → défense solide, concède peu d'occasions

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Utiliser les métriques xG comme indicateur **complémentaire** des statistiques réelles, jamais comme unique critère de décision.
- Croiser xG, xGA et xPTS avec les compos probables et les informations de dernière minute.

### Rejet

- Ne pas utiliser le xG seul pour trancher un pari, car il est « très théorique » et « pas d'une très grande fiabilité ».
- Ne pas se fier à un seul data provider sans comparer les valeurs.

### Mise en attente

- Si les données xG/xGA/xPTS ne sont pas disponibles pour les deux équipes, mettre l'analyse en attente jusqu'à obtention des données.

## Exemple pédagogique

> Exemple pédagogique fictif.

**Match** : Monaco / Lyon, 35e journée L1

1. **Entrées** : Monaco 71 pts réels, xPTS 66.72 ; Lyon 67 pts réels, xPTS 71.50
2. **Raisonnement** : Monaco sur-performe (+4.28 pts), Lyon sous-performe (−4.50 pts). Lyon est malchanceux et pourrait voir la chance tourner.
3. **Résultat** : Lyon gagne 2-3
4. **Interprétation** : L'écart xPTS-points réels a prédit un retournement de situation.
5. **Limites** : Un seul match ne valide pas la métrique ; le xPTS est une probabilité, pas une certitude.

## Limites

1. Issu d'un calcul de probabilités → **relatif** (valeurs différentes selon les data providers)
2. Très **théorique**, pas de réalité concrète sur le terrain
3. Pas d'une très grande fiabilité, ne peut servir de "juge de paix" infaillible

> **Recommandation** : utiliser le xG en **complément** des statistiques réelles, compos probables et infos de dernière minute. C'est ainsi que le parieur gagnant en tire le maximum de bénéfice.

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Le xG mesure la qualité des occasions créées | hypothesis-to-test | Source unique (pariezmieux.com) | Analyse complémentaire uniquement |
| Le xGA est le symétrique défensif du xG | hypothesis-to-test | Source unique (pariezmieux.com) | Analyse complémentaire uniquement |
| Le xPTS prédit un retournement de performance | hypothesis-to-test | Exemple anecdotique (Monaco/Lyon) | Indicateur de tendance, pas de décision |
| Sélection over/under basée sur xG/xGA vs moyenne ligue | hypothesis-to-test | Source unique (pariezmieux.com) | Filtrage préliminaire uniquement |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Comprendre le xG | Définition, exemples, limites | Définition, Méthode, Exemple pédagogique, Limites | Source unique, non recoupée |
| pariezmieux.com — Méthode statistique | Analyse statistique | Méthode | Pas de détail méthodologique sur le calcul |

## Voir aussi

- [Résultats et Forme](../02_Donnees_football/resultats_forme.md)
- [Avantage Domicile et Extérieur](../02_Donnees_football/domicile_exterieur.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Formules, Règles de décision, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- Ajout source_refs depuis INDEX.md
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
