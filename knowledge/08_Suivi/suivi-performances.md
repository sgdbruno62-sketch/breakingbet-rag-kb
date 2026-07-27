---
schema: rag-football-v1
id: 08-suivi/suivi-performances
title: Suivi des performances — Tracking et analyse des résultats de paris
summary: Principes de suivi des performances extraits de pariezmieux.com : nécessité d'un historique de résultats, connaissance précise de la bankroll, ajustement des mises basé sur les performances passées par sport/ligue, et outils de tracking.
document_type: method
lifecycle: stable
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p2
version: 1.0.0
language: fr
created: 2026-07-26
updated: 2026-07-26
last_verified: 2026-07-26
aliases: []
tags:
  - suivi
  - tracking
  - performance
  - historique
  - bankroll
  - resultats
source_refs:
  - SRC-PARIEZMIEUX-GESTION-MISES
dependencies: []
related:
  - 06-risque/bankroll
  - 06-risque/flat-betting
  - 06-risque/unites
  - 06-risque/pourcentage-bankroll
contradictions: []
---

# Suivi des performances — Tracking et analyse des résultats de paris

## Objectif

Rassembler les principes de suivi des performances mentionnés ou sous-entendus dans la page de pariezmieux.com sur les systèmes de gestion de mises, afin de poser les bases d'une fiche qui sera enrichie ultérieurement par des sources dédiées au tracking.

## Définition

Le suivi des performances désigne l'ensemble des pratiques permettant au parieur de conserver un **historique de ses résultats**, de connaître l'état exact de sa bankroll, et d'évaluer sa performance par sport, par ligue ou par type de pari. Ce suivi est présenté comme un prérequis à plusieurs systèmes de gestion de mises (unités, unité flottante, %BK).

La source ne donne pas de définition formelle du suivi des performances en tant que tel, mais en expose les usages indirectement à travers les systèmes de staking.

## Périmètre

### Inclus

- Nécessité d'un historique de résultats pour le staking par unités et unité flottante
- Connaissance précise et régulière de la bankroll pour le %BK
- Ajustement des mises basé sur les performances passées par sport/ligue
- Mention de l'outil Bettingtracker
- Mention du suivi de tipsters
- Discipline de suivi rigoureux

### Exclu

- Formules de calcul du ROI ou du yield (non présentes sur la page source)
- Structure d'un journal de bord (non présente sur la page source)
- Méthodologie détaillée de tracking (non présente sur la page source)
- Indicateurs de performance chiffrés (non présents sur la page source)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Bankroll effective (BK) | Montant total disponible au moment du pari | Euros | Comptes bookmakers | Oui |
| Historique de résultats | Ensemble des paris passés avec leur issue | Liste datée (gain/perte, mise, cote, sport, ligue) | Suivi manuel ou logiciel | Oui (système par unités) |
| Performance par sport/ligue | Taux de réussite par segment | % | Historique | Oui (unité flottante) |
| Fiabilité des pronostics | Évaluation de la justesse des pronostics | Qualitative ou quantitative | Analyse rétrospective | Oui (système par unités) |

## Méthode

La page source ne décrit pas de méthode formelle de suivi des performances. Elle mentionne les pratiques suivantes de manière dispersée :

### 1. Suivi de la bankroll

Le système de **pourcentage de bankroll (%BK)** impose de « connaitre très régulièrement, et très précisément, le montant exact de sa BK ». Ce suivi est jugé difficile lorsqu'on utilise de nombreux bookmakers. La source recommande l'usage de logiciels comme **Bettingtracker** pour faciliter ce suivi.

### 2. Historique pour évaluation segmentée

Le système par **unités** et le système d'**unité flottante** exigent un historique suffisamment long pour déterminer les sports et ligues où le parieur est le plus performant. La source précise : « Il nécessite d'avoir un historique assez ancien pour avoir une juste évaluation des sports/ligues où le parieur est performant. »

### 3. Ajustement basé sur les résultats passés

Le système d'**unité flottante** (utilisé par la team Pariezmieux) ajuste la valeur de l'unité entre 0,75 % BK et 1,25 % BK en fonction de critères incluant l'historique de résultats et le degré d'expertise par ligue. La source indique : « L'ajustement des mises en fonction des résultats passés permet d'optimiser les gains. »

### 4. Discipline de suivi

La source insiste sur l'importance de suivre rigoureusement le plan de staking établi : « Il faut vraiment éviter de déroger à ces règles. C'est important, à la fois pour maximiser les profits mais également pour éviter de commettre des erreurs pouvant se révéler très onéreuses sur le long terme. »

### 5. Suivi de tipsters

Le modèle %BK est mentionné comme étant « utilisé principalement pour le suivi de tipsters et par les tipsters eux-mêmes », suggérant que le suivi de performance est essentiel dans un contexte de suivi de pronostiqueurs tiers.

## Formules

Non applicable à cette fiche.

La page source ne contient aucune formule de calcul de performance (ROI, yield, ratio de profitabilité, etc.). Les formules de staking (Kelly criterion, flat betting) sont traitées dans leurs fiches respectives.

## Règles de décision

### Acceptation

- Le parieur souhaitant utiliser un système de mises par unités ou unité flottante **doit** disposer d'un historique de résultats exploitable
- Le parieur utilisant le %BK **doit** connaître précisément sa BK à tout moment
- L'usage d'un outil de tracking (type Bettingtracker) est recommandé pour le %BK lorsque plusieurs bookmakers sont utilisés

### Rejet

- Information non disponible sur la page source (aucun critère de rejet explicite concernant le suivi des performances)

### Mise en attente

- Information non disponible sur la page source

## Exemple pédagogique

> Exemple pédagogique fictif.

**Contexte** : un parieur utilise le système d'unité flottante comme la team Pariezmieux.

- BK = 2 000 €
- Après analyse de son historique sur 200 paris, il constate :
  - Ligue 1 : 65 % de réussite → son U vaut 1,25 % BK = 25 €
  - Ligue 2 : 45 % de réussite → son U vaut 0,75 % BK = 15 €
- Pour un pari Ligue 1 avec confiance 3U : mise = 3 × 25 € = 75 €
- Pour un pari Ligue 2 avec confiance 3U : mise = 3 × 15 € = 45 €

**Interprétation** : le suivi de performance par ligue permet d'ajuster la valeur de l'unité, optimisant les mises sur les segments les plus rentables.

**Limites** : cet exemple suppose que l'historique est fiable et que la performance passée est prédictive de la performance future, ce qui n'est pas garanti.

## Limites

- La page source ne traite pas spécifiquement du suivi des performances mais des systèmes de gestion de mises : les informations sont indirectes et dispersées
- Aucune méthodologie concrète de tracking n'est fournie (fréquence, format, indicateurs)
- Les notions de ROI et de yield ne sont pas abordées
- La source date de 2020 et peut ne plus refléter les outils actuels
- La fiche devra être substantiellement enrichie par des sources dédiées au tracking

## Erreurs fréquentes

1. **Négliger le suivi de la BK** : utiliser un système %BK sans connaître précisément sa bankroll effective au moment de chaque pari
2. **Absence d'historique segmenté** : vouloir utiliser les unités flottantes sans disposer d'un historique suffisant par sport/ligue
3. **Changer de système sans données** : passer d'un staking à un autre sans avoir les données de performance nécessaires au nouveau système
4. **Suivi inexact avec plusieurs bookmakers** : ne pas consolider les soldes de tous les comptes, faussant le calcul de la BK réelle

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| L'historique de résultats est nécessaire pour les systèmes par unités | hypothesis-to-test | Affirmation de la source | Avec prudence |
| Le %BK exige une connaissance précise de la BK | validated-principle | Logique structurelle du système | Oui |
| L'ajustement par ligue/sport optimise les gains (unité flottante) | hypothesis-to-test | Affirmation de l'équipe Pariezmieux, sans données publiques | Avec prudence |
| Bettingtracker est un outil recommandé pour le suivi %BK | hypothesis-to-test | Recommandation commerciale de la source | Avec prudence |
| Le suivi de tipsters utilise principalement le %BK | hypothesis-to-test | Affirmation de la source | Avec prudence |

## Intégration dans le workflow

1. **Avant toute mise** : vérifier le montant exact de la BK (tous bookmakers confondus)
2. **Après chaque pari** : enregistrer le résultat (gain/perte, mise, cote, sport, ligue, type de pari)
3. **Périodiquement** : analyser l'historique pour déterminer les segments (sports, ligues) les plus performants
4. **Lors du choix du staking** : sélectionner un système compatible avec la qualité et la granularité de l'historique disponible
5. **En continu** : maintenir la discipline de suivi, ne pas déroger au plan établi

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-GESTION-MISES` | Principes de suivi extraits indirectement de la page sur les systèmes de gestion de mises | Toutes | La page ne traite pas spécifiquement du suivi des performances ; informations dispersées et incomplètes |

## Voir aussi

- [Bankroll](../06_Risque/bankroll.md)
- [Flat Betting](../06_Risque/flat_betting.md)
- [Système par Unités](../06_Risque/unites.md)
- [Pourcentage de Bankroll](../06_Risque/pourcentage_bankroll.md)

## Historique des versions

### 0.1.0 — 2026-07-26

- Première version. Contenu extrait de pariezmieux.com/gestion-des-mises-les-principaux-systemes-utilises.html. Fiche à enrichir avec des sources dédiées au tracking (ROI, yield, journal de bord).
