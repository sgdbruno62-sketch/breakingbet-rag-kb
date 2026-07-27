---
schema: rag-football-v1
id: 02-donnees/resultats-forme
title: Résultats et Forme
summary: Analyse des 6 derniers résultats pour évaluer la forme d une équipe, pondération 50%.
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
  - forme
  - resultats
  - performance
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/xg-xga-xpts
  - 02-donnees/contexte-motivation
contradictions: []
---

# Résultats et forme récente

## Objectif

Évaluer la forme actuelle d'une équipe en analysant ses 6 derniers résultats, pour alimenter un pronostic avec un poids de 50 % dans l'évaluation finale.

## Définition

La forme actuelle d'une équipe est déterminée par l'analyse des **6 dernières rencontres** disputées. Ce principe s'applique également aux sports individuels :
- **Boxe** : 6 derniers combats
- **Formule 1** : 6 derniers Grand Prix
- **Tennis** : principe de forme actuelle valable, mais il faut suivre les performances **sur la même surface** que le tournoi en cours (terre battue, gazon, dur…)

> La forme actuelle de l'équipe ou du joueur **compte pour moitié** (50%) dans l'évaluation finale de la probabilité.

## Périmètre

### Inclus

- Analyse des 6 dernières rencontres toutes compétitions confondues (selon la source)
- Pondération à 50 % dans l'évaluation globale
- Application aux sports collectifs et individuels

### Exclu

- Pondération différenciée selon la compétition (championnat vs coupe)
- Analyse de la qualité de l'adversaire dans les 6 derniers matchs
- Métriques avancées (xG, possession) dans l'analyse de forme
- Calcul automatisé d'un score de forme

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| 6 derniers résultats | Victoire, nul, défaite sur les 6 derniers matchs | Série de 6 résultats (V/N/D) | Sites de résultats sportifs | Oui |
| Surface de jeu (tennis) | Surface des 6 derniers matchs et du tournoi en cours | Texte (terre battue, gazon, dur) | Sites de tennis | Oui (tennis) |

## Méthode

> Dans un sport collectif, le résultat des **6 dernières rencontres** disputées par les 2 équipes va pouvoir donner une idée précise de leurs formes actuelles.

### Pondération globale

| Composante | Poids dans l'évaluation |
|------------|------------------------|
| **Forme actuelle** (6 derniers matchs) | **50%** |
| Analyse statistique de la compétition | 25% |
| « Feeling » du parieur | 25% |

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Utiliser la forme comme composante majoritaire (50 %) de l'évaluation.
- Comparer les dynamiques de résultats des deux équipes pour détecter un avantage.

### Rejet

- Ne pas conclure si les dynamiques de résultats sont quasiment équivalentes entre les deux équipes.

### Mise en attente

- Si moins de 6 matchs sont disponibles (début de saison, trêve), réduire la fenêtre d'analyse et documenter l'ajustement.

## Exemple pédagogique

> Exemple pédagogique fictif.

**Match** : Manchester United / Chelsea — Demie-finale FA Cup, 19/07/2020

1. **Entrées** : Chelsea 7V, 2D sur 9 matchs ; Manchester United 6V, 3N
2. **Raisonnement** : Deux équipes en forme avec des dynamiques quasiment équivalentes.
3. **Résultat** : Cet indicateur ne permet pas de trancher nettement en faveur de l'une ou l'autre équipe.
4. **Interprétation** : La forme seule ne suffit pas ; il faut croiser avec d'autres facteurs (compositions, contexte).
5. **Limites** : Les dynamiques peuvent masquer des différences qualitatives (adversaires faibles vs forts).

## Limites

- La méthode ne pondère pas la qualité des adversaires rencontrés dans les 6 derniers matchs.
- En début de saison, l'échantillon de 6 matchs peut ne pas être disponible.
- Le poids de 50 % est empirique et non validé statistiquement.
- La distinction championnat/coupe n'est pas prise en compte dans l'analyse de forme.

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| La forme compte pour 50 % de l'évaluation | hypothesis-to-test | Source unique (pariezmieux.com) | Cadre d'analyse, pas de règle absolue |
| Fenêtre de 6 matchs pour évaluer la forme | hypothesis-to-test | Source unique (pariezmieux.com) | Appliquer avec ajustement si < 6 matchs |
| Analyse de forme sans pondération adversaire | hypothesis-to-test | Source unique (pariezmieux.com) | Limitation documentée, à compléter |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Méthode statistique | Définition, méthode, exemple | Définition, Méthode, Exemple pédagogique | Source unique, non recoupée |

## Voir aussi

- [xG, xGA, xPTS](../02_Donnees_football/xg_xga_xpts.md)
- [Contexte et Motivation](../02_Donnees_football/contexte_motivation.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Formules, Règles de décision, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- Ajout source_refs depuis INDEX.md
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
