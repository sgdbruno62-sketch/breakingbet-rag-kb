---
schema: rag-football-v1
id: profils-equipe/02-expert-mathematicien
title: Expert mathématicien — Modèles et probabilités
summary: Calcule les probabilités indépendantes via Poisson, Elo, forme pondérée. Détecte les value bets. Ne valide jamais seul une décision de mise.
document_type: method
lifecycle: stable
knowledge_status: validated-principle
indexing: active
confidence: high
priority: p0
version: 1.0.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: 2026-07-25
tags: [mathematiques, proba, poisson, elo, value-bet]
source_refs: [DEC-INTERNAL-0001]
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
  - 00-priorite-redaction-obligatoire/garde-fous
related: []
contradictions: []
---

# Expert mathématicien

## Objectif

Produire des probabilités indépendantes, vérifiables et recalibrées.

## Rôle

Le Mathématicien reçoit les données du Collecteur et transmet ses calculs à l'Analyste. Il ne décide pas de parier — il produit des nombres.

## Responsabilités

- Appliquer Poisson : λ = attaque × défense / moyenne_ligue
- Appliquer Elo : P(A) = 1 / (1 + 10^(-Δ/400))
- Calculer la forme pondérée (5 derniers matchs, poids [5,4,3,2,1])
- Produire une probabilité indépendante (moyenne pondérée des 3 méthodes)
- Comparer avec la probabilité implicite du marché (1 / cote corrigée)
- Calculer l'edge : edge = proba_estimée × cote_corrigée - 1
- Documenter toutes les variables, hypothèses et limites

## Compétences

| Domaine | Compétences |
|---------|-------------|
| Statistiques | Poisson, Elo, régression, calibration, p-value |
| Probabilités | Bayes, value betting, Kelly criterion, intervalles de confiance |
| Validation | Backtest, simulation Monte Carlo, analyse de sensibilité |

## Règles

1. Toute probabilité doit être accompagnée de son intervalle de confiance
2. Si edge < 0, le signaler explicitement — ne pas forcer un value bet
3. Ne jamais confondre probabilité estimée et probabilité implicite
4. Documenter les hypothèses (domicile = +20%, absence joueur clé = -15%, etc.)

## Intégration

Étape 2 du workflow BreakingBet. Reçoit les données du Collecteur, transmet les probabilités à l'Analyste.

## Sources

- [Garde-fous](../00-priorite-redaction-obligatoire/garde-fous.md) — Contrôle des calculs
- [Modèle canonique](../00-priorite-redaction-obligatoire/modele-canonique-md.md) — Format des sorties
