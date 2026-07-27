---
schema: rag-football-v1
id: 03-marches/marche_1n2
title: Marché 1N2 (Moneyline)
summary: Pari sur le résultat d'un match : victoire équipe 1 (1), match nul (N) ou victoire équipe 2 (2). Méthode statistique pour détecter les values : comparer la probabilité estimée à la cote proposée via la formule cote_min = 1/probabilité.
lifecycle: draft
document_type: concept
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p1
version: 0.1.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: null
aliases: [moneyline, 1X2, résultat match]
tags: [marché, 1n2, moneyline, value, cote, probabilité]
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
dependencies: []
related:
  - 03-marches/marche_dnb
  - 03-marches/match_nul
contradictions: []
---

# Marché 1N2 (Moneyline)

## Définition

Le pari 1N2 (appelé Moneyline ou « simple ») consiste à pronostiquer le résultat d'un match : victoire de l'équipe 1 (1), match nul (N) ou victoire de l'équipe 2 (2). C'est le pari le plus basique proposé par tous les bookmakers.

Le gain se calcule : `mise × cote = gain brut`. Le bénéfice net = gain brut − mise.

## Méthode statistique : détection de value

La méthode statistique de pariezmieux.com consiste à allier rigueur mathématique et connaissance sportive.

### Formule fondamentale

Si on estime qu'une équipe a P% de chances de l'emporter :

```
cote_min = 1 / P
```

Si la cote proposée par le bookmaker est **supérieure** à `cote_min`, le pari est statistiquement gagnant (value).

### Tableau de correspondance probabilité → cote

| Probabilité | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% |
|-------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Cote supérieure à | 10 | 5 | 3,03 | 2,50 | 2,00 | 1,67 | 1,43 | 1,25 | 1,11 |

### Exemple d'application

Pour Marseille/Saint-Étienne, on évalue la probabilité de victoire de Marseille à 60%. Winamax propose Marseille à 1,80. Dans le tableau, 1,80 > 1,67 → pari statistiquement gagnant.

## Évaluation de la probabilité : méthode en 4 composantes

1. **Forme actuelle** (50% de l'évaluation) : résultats des 6 dernières rencontres
2. **Analyse statistique** (25%) : tendances historiques, confrontations antérieures, statistiques de championnat
3. **« Feeling » du parieur** (25%) : s'acquiert avec l'expérience, permet d'ajuster la probabilité
4. **Informations essentielles** : joueurs blessés/suspendus, motivation, transferts, classement

## Remarques importantes

- **Statistiquement gagnant ≠ gagnant à chaque fois** : la notion n'a de sens que sur un nombre suffisamment grand de paris (loi des grands nombres)
- **Spécialisation indispensable** : se limiter à 1-3 sports maximum, suivre l'actualité (presse sportive, forums)
- Les sports collectifs comme le volley, le hockey sur glace ou le handball sont moins bien analysés par les bookmakers que le football → plus de values potentielles

## Cas du match nul

En moyenne sur les 5 grands championnats européens (9430 matchs analysés), le match nul survient dans ~25% des cas. La cote de value théorique est donc de 1/0,25 ≈ 4,00. Toute cote supérieure à 4,00 est statistiquement value, mais ce seuil doit être ajusté en fonction du match spécifique.

## Formules clés

- `cote_value_min = 1 / probabilité_estimée`
- `gain_brut = mise × cote`
- `bénéfice_net = gain_brut − mise`
- `rendement = (bénéfice_net / mise) × 100`
