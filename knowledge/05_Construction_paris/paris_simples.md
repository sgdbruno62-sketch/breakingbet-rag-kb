---
schema: rag-football-v1
id: 05-construction-paris/paris-simples
title: Paris Simples — Méthode statistique de sélection
summary: Comment construire un pari simple gagnant en appliquant la méthode statistique : estimation de probabilité, calcul de la cote-seuil et comparaison avec la cote bookmaker pour détecter la value.
document_type: method
lifecycle: stable
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p1
version: 1.0.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: 2026-07-26
aliases: []
tags:
  - pari-simple
  - methode-statistique
  - value
  - cote-seuil
  - probabilite
source_refs:
  - SRC-PARIEZMIEUX-METHODE-STAT
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 01-fondamentaux/value-betting
related:
  - 04-modelisation/estimation-probabilites
  - 04-modelisation/calcul-edge-ev
contradictions: []
---

# Paris Simples — Méthode statistique de sélection

## Objectif

Définir la procédure de construction d'un pari simple (une seule sélection) selon la méthode statistique de pariezmieux.com, en s'appuyant sur l'estimation de probabilité réelle et la comparaison avec la cote bookmaker.

## Définition

Un **pari simple** est un pari portant sur une unique sélection (ex : victoire de Marseille). La méthode statistique consiste à allier rigueur mathématique et connaissance sportive pour ne retenir que les paris offrant une **espérance de gain positive** (value).

## Périmètre

### Inclus

- Paris simples 1N2 (victoire domicile, nul, victoire extérieur)
- Application de la règle cote-seuil
- Pondération des facteurs d'évaluation de probabilité

### Exclu

- Paris combinés (plusieurs sélections)
- Paris à handicap
- Paris over/under
- Cashout

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Probabilité estimée (P_est) | Estimation par le parieur de la probabilité réelle du résultat | Pourcentage (0 à 1) | Analyse sportive + statistiques | Oui |
| Cote bookmaker (C_book) | Cote proposée par l'opérateur | Nombre décimal > 1 | Bookmaker | Oui |
| Résultats 6 derniers matchs | Forme actuelle des équipes | Liste victoires/nuls/défaites | Sites stats, presse sportive | Oui |
| Joueurs absents | Blessés, suspendus | Liste nominative | Presse sportive | Oui |
| Confrontations antérieures | Historique face-à-face | Résultats passés | Sites stats | Oui |

## Méthode

### Étape 1 : Estimation de la probabilité

Évaluer la probabilité réelle du résultat en pondérant quatre facteurs :

| Facteur | Poids | Détail |
|---|---|---|
| **Forme actuelle** | 50 % | Résultats des 6 derniers matchs (sports collectifs) ou 6 dernières performances (sports individuels). Pour le tennis, tenir compte de la surface. |
| **Analyse statistique** | 25 % | Historique des confrontations, tendances. En tennis : face-à-face. |
| **Feeling** | 25 % | Ajustement subjectif du parieur basé sur l'expérience. |

### Étape 2 : Calcul de la cote-seuil

```
C_seuil = 1 / P_est
```

- `C_seuil` : cote minimale requise (nombre décimal)
- `P_est` : probabilité estimée (entre 0 et 1)

### Étape 3 : Décision

```
Si C_book > C_seuil → pari statistiquement gagnant (value)
Si C_book ≤ C_seuil → pas de value, ne pas parier
```

## Formules

| Formule | Usage |
|---|---|
| `C_seuil = 1 / P_est` | Cote minimale pour value |
| `C_book > C_seuil` | Condition de value |

### Table de conversion probabilité → cote-seuil

| Probabilité | 10 % | 20 % | 30 % | 40 % | 50 % | 60 % | 70 % | 80 % | 90 % |
|---|---|---|---|---|---|---|---|---|---|
| Cote-seuil | 10,00 | 5,00 | 3,33 | 2,50 | 2,00 | 1,67 | 1,43 | 1,25 | 1,11 |

> Note : le calcul exact pour 30 % est 1/0,30 = 3,33. Le site source indique 3,03 (arrondi).

## Règles de décision

### Acceptation

- La cote bookmaker est strictement supérieure à la cote-seuil
- L'estimation de probabilité repose sur une analyse documentée (pas d'intuition seule)
- Le sport est bien maîtrisé par le parieur (spécialisation)

### Rejet

- La cote bookmaker est inférieure ou égale à la cote-seuil
- L'estimation de probabilité est approximative ou non justifiée
- Le sport n'est pas maîtrisé

### Mise en attente

- Informations insuffisantes sur les compositions d'équipe
- Incertitude majeure sur un facteur clé (blessure de dernière minute, conditions météo extrêmes)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Énoncé** : Match Marseille / Saint-Étienne. On estime la probabilité de victoire de Marseille à 60 %. Winamax propose Marseille à 1,80.

**Entrées** :
- P_est = 0,60
- C_book = 1,80

**Calcul** :
- C_seuil = 1 / 0,60 = 1,67
- Comparaison : 1,80 > 1,67

**Résultat** : Le pari est statistiquement gagnant. La value est confirmée.

**Interprétation** : Sur un grand nombre de paris présentant ce même écart, le parieur est gagnant.

**Limites** : L'estimation de probabilité à 60 % dépend de la qualité de l'analyse. Si la vraie probabilité était de 55 %, C_seuil = 1,82 et le pari ne serait plus gagnant.

## Limites

- « Statistiquement gagnant » ne garantit pas le gain à chaque pari individuel. La rentabilité s'observe sur un grand nombre de paris (loi des grands nombres).
- La qualité du jugement humain (estimation de probabilité) est critique. Une surestimation systématique conduit à des pertes.
- La méthode suppose que le parieur peut estimer les probabilités avec une précision suffisante, ce qui nécessite une spécialisation dans 1 à 3 sports maximum.

## Erreurs fréquentes

1. **Confondre probabilité estimée et probabilité implicite** : l'estimation doit provenir de l'analyse sportive, pas de l'inverse de la cote bookmaker.
2. **Surestimer ses capacités d'analyse** : le biais de surconfiance conduit à des estimations trop optimistes.
3. **Négliger la spécialisation** : parier sur trop de sports différents dégrade la qualité des estimations.
4. **Ignorer la variance court terme** : abandonner la méthode après quelques pertes consécutives.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Méthode statistique (cote-seuil) | validated-principle | Source experte pariezmieux.com, confirmé par la théorie des probabilités | Oui |
| Pondération 50/25/25 | hypothesis-to-test | Heuristique proposée par la source, non validée empiriquement | Avec prudence |
| Table de conversion probabilité → cote | validated-principle | Découle de la formule 1/P | Oui |
| Spécialisation 1 à 3 sports | hypothesis-to-test | Recommandation experte, non quantifiée | Avec prudence |

## Intégration dans le workflow

1. Analyse pré-match : collecte des données (forme, absences, confrontations)
2. Estimation de probabilité pour chaque issue possible
3. Calcul de la cote-seuil
4. Comparaison multi-bookmakers pour la meilleure cote
5. Décision : parier si C_book > C_seuil
6. Enregistrement du pari pour suivi de performance

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-METHODE-STAT` | Méthode statistique complète, pondération, exemples | Toutes | Source unique, validation empirique externe non disponible |

## Voir aussi

- [Probabilités et Cotes](../01_Fondamentaux/probabilites_et_cotes.md)
- [Value Betting](../01_Fondamentaux/value_betting.md)
- [Estimation des probabilités](../04_Modelisation/estimation_probabilites.md)
- [Calcul Edge / EV](../04_Modelisation/calcul_edge_ev.md)
- [Gestion des mises](../06_Risque/bankroll.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/methode_statistique.html.
