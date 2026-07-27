---
schema: rag-football-v1
id: 06-risque/bankroll
title: Bankroll — Définition et principes de gestion du capital
summary: Définition de la bankroll (BK), capital alloué aux paris sportifs, et principes fondamentaux : ne jamais engager plus que ce qu'on peut perdre, répartir sur plusieurs bookmakers, tenir ses comptes à jour.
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
  - bankroll
  - capital
  - gestion-risque
  - bookmakers
  - staking
source_refs:
  - SRC-PARIEZMIEUX-BANKROLL
  - SRC-PARIEZMIEUX-GESTION-MISES
dependencies:
  - 01-fondamentaux/value-betting
related:
  - 06-risque/flat-betting
  - 06-risque/pourcentage-bankroll
  - 06-risque/unites
contradictions: []
---

# Bankroll — Définition et principes de gestion du capital

## Objectif

Définir la notion de bankroll et poser les principes fondamentaux de gestion du capital dans les paris sportifs, préalables à tout staking management.

## Définition

La **bankroll** (notée **BK**) est la somme totale allouée exclusivement aux paris sportifs. Elle constitue le capital de travail du parieur. Sa gestion rigoureuse est la condition nécessaire pour espérer être gagnant sur le long terme.

### Principes fondamentaux

1. **Capital dédié et isolé** : la BK ne doit pas inclure l'argent destiné aux dépenses quotidiennes.
2. **Ne jamais engager plus que ce qu'on peut perdre** : la BK est un capital à risque.
3. **Tenue de compte rigoureuse** : chaque pari doit être enregistré pour suivre l'évolution précise de la BK.
4. **BK suffisante** : une bankroll trop faible ne permet pas de résister aux séries perdantes inévitables.

## Périmètre

### Inclus

- Définition et règles de constitution de la BK
- Répartition multi-bookmakers
- Augmentation de la BK via les bonus d'inscription
- Suivi de performance par sport/ligue (bilan)

### Exclu

- Méthodes spécifiques de staking management (traitées dans les fiches dédiées)
- Calculs de mise (flat betting, %BK, unités, Kelly)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Capital initial | Somme allouée aux paris au départ | Euros | Compte parieur | Oui |
| Solde actuel | Montant disponible à un instant T | Euros | Comptes bookmakers | Oui |
| Historique des paris | Gains, pertes, mises | Liste chronologique | Bettingtracker ou fichier de suivi | Oui |
| Nombre de bookmakers actifs | Comptes ouverts et alimentés | Entier ≥ 1 | Comptes parieur | Oui |

## Méthode

### Constitution de la bankroll

1. Déterminer le capital maximal qu'on est prêt à risquer (sans impact sur le quotidien)
2. Ouvrir des comptes chez **au moins 5 bookmakers** pour bénéficier des meilleures cotes
3. Alimenter les comptes
4. Commencer à parier uniquement après avoir défini un plan de staking management

### Répartition multi-bookmakers

Disposer de plusieurs bookmakers permet d'obtenir systématiquement la **meilleure cote disponible**. L'écart de cote moyen entre bookmakers est d'au moins 0,03 et peut atteindre 0,15.

**Impact sur 100 paris** (mise moyenne 20 €, cote moyenne 1,80) :
- Sans optimisation : 100 × 20 × (1,80 − 1) = 1 600 € de profit potentiel
- Avec optimisation (+0,03 de cote) : 100 × 20 × (1,83 − 1) = 1 660 €
- **Gain supplémentaire** : 60 € minimum, pour un risque identique

### Augmentation par les bonus

Les bonus d'inscription permettent d'augmenter la BK sans risque supplémentaire :

| Bookmaker | Bonus indicatif |
|---|---|
| Winamax | Jusqu'à 350 € (100 € freebets + 250 € cashback) |
| PMU | ~75 € supplémentaires (dépôt 100 €) |
| BarrièreBet | ~90 € supplémentaires (dépôt 250 €) |
| Betclic | ~45 € convertibles (freebet 100 €) |
| Bwin | ~50 € (freebets 120 €) |
| Unibet + ParionsSport | ~100 € supplémentaires |

### Suivi de performance (bilan)

Le suivi régulier du bilan par sport/ligue permet :

1. D'identifier les sports/ligues où le parieur est rentable
2. D'ajuster les mises en conséquence (augmenter sur les sports rentables, diminuer ailleurs)
3. De détecter les faiblesses méthodologiques à corriger

> **Exemple** : Bilan basket = +15 %, bilan tennis = −7 % → augmenter les mises basket, réduire ou revoir la méthode tennis.

## Formules

```
BK_actuelle = BK_initiale + Σ(gains) − Σ(pertes)
ROI = (BK_actuelle − BK_initiale) / BK_initiale × 100 (%)
```

## Règles de décision

### Acceptation

- La BK est suffisante pour absorber une série perdante de 10 à 15 paris
- Le staking management est défini avant le premier pari
- Au moins 5 bookmakers sont actifs

### Rejet

- Parier sans BK définie (≈ jouer au hasard)
- Utiliser l'argent du quotidien pour parier
- Ne pas tenir de comptes

### Mise en attente

- BK inférieure au seuil minimum de résistance aux séries perdantes → accumuler du capital avant de parier

## Exemple pédagogique

> Exemple pédagogique fictif.

**Constitution d'une BK optimisée** :

- Capital personnel alloué : 557 €
- Bonus Winamax : +100 € (freebets)
- Bonus PMU : +75 €
- Bonus BarrièreBet : +90 €
- Bonus Betclic : +45 € (conversion freebet)
- Bonus Bwin : +50 €
- Bonus Unibet + ParionsSport : +100 €
- **BK totale après bonus** : 557 + 460 = 1 017 € (minimum 850 € garanti)

> Les freebets nécessitent une conversion en cash, ce qui engendre une décote. Les montants indiqués sont nets estimés.

## Limites

- Les bonus sont soumis à des conditions de mise (wagering) qu'il faut respecter
- La conversion des freebets en cash n'est pas triviale et peut nécessiter des techniques spécifiques (matched betting)
- Le suivi multi-bookmakers est complexe sans outil dédié (Bettingtracker recommandé)
- Les séries perdantes peuvent être plus longues que prévu, une BK sous-dimensionnée peut être épuisée

## Erreurs fréquentes

1. **Mélanger BK et budget personnel** : ne pas séparer l'argent des paris du reste.
2. **Sous-estimer la variance** : une BK trop faible ne survit pas à une série perdante même avec de bons pronostics.
3. **Rester chez un seul bookmaker** : perdre 0,03 à 0,15 de cote par pari, soit des centaines d'euros par saison.
4. **Négliger le suivi** : sans bilan, impossible d'identifier les forces et faiblesses.
5. **Ignorer les bonus** : laisser de l'argent gratuit sur la table.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| BK = capital dédié et isolé | validated-principle | Consensus des parieurs professionnels | Oui |
| Minimum 5 bookmakers | hypothesis-to-test | Recommandation experte, non quantifiée | Avec prudence |
| BK suffisante pour séries perdantes | validated-principle | Logique statistique | Oui |
| Bonus d'inscription convertibles | validated-principle | Offres documentées, montants variables | Oui |
| Impact +0,03 de cote sur 100 paris | validated-principle | Calcul vérifiable (60 € pour 100 × 20 €) | Oui |

## Intégration dans le workflow

1. Avant tout pari : définir la BK et le staking management
2. À chaque pari : enregistrer mise, cote, bookmaker, résultat
3. Hebdomadaire : mettre à jour le bilan par sport/ligue
4. Mensuel : rééquilibrer les fonds entre bookmakers si nécessaire
5. Saison : analyser le ROI global et ajuster la stratégie

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-BANKROLL` | Définition BK, multi-bookmakers, bonus, suivi | Toutes | Source unique, montants bonus datés |
| `SRC-PARIEZMIEUX-GESTION-MISES` | Lien vers staking management | Méthode | Contexte différent |

## Voir aussi

- [Flat Betting](flat_betting.md)
- [Pourcentage de Bankroll](pourcentage_bankroll.md)
- [Système par Unités](unites.md)
- [Value Betting](../01_Fondamentaux/value_betting.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/bankroll.html et gestion-des-mises-les-principaux-systemes-utilises.html.
