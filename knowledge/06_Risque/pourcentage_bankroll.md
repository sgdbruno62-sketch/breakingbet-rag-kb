---
schema: rag-football-v1
id: 06-risque/pourcentage-bankroll
title: Pourcentage de Bankroll — Mise ajustée à la BK effective
summary: Système où la mise est un pourcentage de la bankroll réévaluée avant chaque pari. Amplifie les séries gagnantes, amortit les séries perdantes. Utilisé pour le suivi de tipsters.
document_type: process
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
  - pourcentage-bankroll
  - staking
  - gestion-risque
  - variance
  - tipsters
source_refs:
  - SRC-PARIEZMIEUX-GESTION-MISES
dependencies:
  - 06-risque/bankroll
related:
  - 06-risque/flat-betting
  - 06-risque/unites
contradictions: []
---

# Pourcentage de Bankroll — Mise ajustée à la BK effective

## Objectif

Définir le système de gestion de mises par pourcentage de bankroll (%BK), ses règles d'application, ses avantages et ses limites, notamment pour le suivi de tipsters.

## Définition

Le système de **pourcentage de bankroll** (%BK) consiste à ajuster chaque mise en fonction de la **bankroll effective au moment du pari** (et non de la BK initiale). La mise est un pourcentage fixe de la BK actuelle.

**Différence clé avec le système par unités** : dans le %BK, la BK varie à chaque pari (les gains augmentent les mises futures, les pertes les réduisent), tandis que le système par unités réévalue périodiquement (ex : mensuellement).

### Gamme de valeurs typiques

| Mise | % de la BK effective |
|---|---|
| Minimale | 0,25 % |
| Standard basse | 1 % |
| Standard haute | 3 % |
| Maximale | 5 % |

## Périmètre

### Inclus

- Calcul de la mise en fonction de la BK effective
- Effet d'amortissement des variations
- Adaptation aux séries gagnantes et perdantes

### Exclu

- Critère de Kelly (système distinct basé sur la value)
- Unité flottante (variante du système par unités)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| BK actuelle | Bankroll disponible avant le pari | Euros | Comptes bookmakers (tous) | Oui |
| Pourcentage choisi (%BK) | Part de la BK à miser | % (0,25 à 5) | Décision du parieur | Oui |

## Méthode

### Calcul de la mise

```
Mise = BK_actuelle × %_BK_choisi
```

> **Exemple** : BK = 1 000 €, %BK = 2 % → mise = 20 €. Si le pari est gagnant à 2,00, BK passe à 1 020 € → prochaine mise = 1 020 × 0,02 = 20,40 €.

### Effet amplificateur sur les séries gagnantes

| Pari | BK avant | Mise (2 %) | Résultat | BK après |
|---|---|---|---|---|
| 1 | 1 000,00 € | 20,00 € | Gagné (×2) | 1 020,00 € |
| 2 | 1 020,00 € | 20,40 € | Gagné (×2) | 1 040,40 € |
| 3 | 1 040,40 € | 20,81 € | Gagné (×2) | 1 061,21 € |
| 4 | 1 061,21 € | 21,22 € | Gagné (×2) | 1 082,43 € |

Après 4 gains consécutifs : BK = 1 082,43 € (vs 1 080 € en flat betting à 20 € fixe). La différence s'accentue avec la longueur de la série.

### Effet amortisseur sur les séries perdantes

| Pari | BK avant | Mise (2 %) | Résultat | BK après |
|---|---|---|---|---|
| 1 | 1 000,00 € | 20,00 € | Perdu | 980,00 € |
| 2 | 980,00 € | 19,60 € | Perdu | 960,40 € |
| 3 | 960,40 € | 19,21 € | Perdu | 941,19 € |
| 4 | 941,19 € | 18,82 € | Perdu | 922,37 € |

Après 4 pertes : BK = 922,37 € (perte = 77,63 €), vs 920 € en flat betting (perte = 80 €). La perte est légèrement moindre car les mises diminuent.

## Formules

```
Mise_i = BK_i × r
BK_{i+1} = BK_i + Mise_i × (C_i − 1) si gagné
BK_{i+1} = BK_i − Mise_i si perdu
```

Où `r` est le pourcentage choisi (ex : 0,02 pour 2 %).

## Règles de décision

### Acceptation (utiliser le %BK si)

- Le parieur suit un tipster ou est lui-même tipster
- Le parieur est averse au risque (l'amortissement protège des drawdowns)
- Le parieur dispose d'un outil de suivi précis (Bettingtracker recommandé)
- Le parieur accepte la complexité de calcul avant chaque pari

### Rejet (ne pas utiliser si)

- Le parieur utilise de nombreux bookmakers et ne peut connaître sa BK exacte en temps réel
- Le parieur fait du live-betting (pas le temps de calculer)
- Le parieur préfère la simplicité

### Mise en attente

- Non applicable

## Exemple pédagogique

> Exemple pédagogique fictif.

**Suivi de tipster en %BK** :

Un tipster publie des pronostics. Le suiveur applique 2 %BK.

| Jour | BK avant | Mise (2 %) | Cote | Résultat | BK après |
|---|---|---|---|---|---|
| 1 | 1 000 € | 20,00 € | 1,80 | Gagné | 1 016,00 € |
| 2 | 1 016 € | 20,32 € | 2,10 | Perdu | 995,68 € |
| 3 | 995,68 € | 19,91 € | 1,65 | Gagné | 1 008,62 € |
| 4 | 1 008,62 € | 20,17 € | 1,90 | Gagné | 1 026,77 € |
| 5 | 1 026,77 € | 20,54 € | 2,50 | Gagné | 1 057,58 € |

ROI sur 5 paris : +5,76 %.

## Limites

- **Complexité** : nécessite de connaître la BK exacte avant chaque pari. Difficile avec de nombreux bookmakers sans logiciel.
- **Calculs fréquents** : source potentielle d'erreurs si fait manuellement.
- **Paris long terme** : la BK effective est « artificiellement » diminuée car une partie du capital est immobilisée sur des PLT.
- **Petites variations** : les ajustements sont marginaux à court terme (quelques centimes par pari).

## Erreurs fréquentes

1. **Estimer la BK au lieu de la calculer** : une approximation conduit à des mises incorrectes.
2. **Oublier les fonds sur un bookmaker** : la BK doit inclure tous les comptes.
3. **Utiliser un % trop élevé** : 5 %BK en série perdante peut encore éroder rapidement le capital.
4. **Confondre %BK et unités** : le %BK s'ajuste à chaque pari, les unités périodiquement.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Mise = BK_actuelle × % | validated-principle | Définition standard | Oui |
| Amplification des séries gagnantes | validated-principle | Démontrable mathématiquement | Oui |
| Amortissement des séries perdantes | validated-principle | Démontrable mathématiquement | Oui |
| Adapté aux tipsters et suiveurs | hypothesis-to-test | Usage rapporté par la source | Avec prudence |
| Nécessite un logiciel de suivi | validated-principle | Contrainte pratique réelle | Oui |

## Intégration dans le workflow

1. Initialiser la BK et choisir le % (ex : 2 %BK)
2. Avant chaque pari : relever le solde de tous les bookmakers → BK_actuelle
3. Calculer la mise = BK_actuelle × %
4. Placer le pari
5. Mettre à jour le suivi
6. Recommencer pour le pari suivant

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-GESTION-MISES` | Définition, avantages, inconvénients, gamme de % | Toutes | Source unique, pas de backtest quantitatif |

## Voir aussi

- [Bankroll](bankroll.md)
- [Flat Betting](flat_betting.md)
- [Système par Unités](unites.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/gestion-des-mises-les-principaux-systemes-utilises.html.
