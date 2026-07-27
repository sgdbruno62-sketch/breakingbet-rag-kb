---
schema: rag-football-v1
id: 01-fondamentaux/marge-bookmaker
title: Marge du Bookmaker
summary: Principe de l'overround, calcul de la marge bookmaker, correction des probabilités implicites.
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
tags: [marge, bookmaker, overround]
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
related:
  - 01-fondamentaux/value-betting
contradictions: []
---
# Marge du Bookmaker

## Objectif

Comprendre comment le bookmaker intègre sa marge bénéficiaire dans les cotes, savoir la calculer, et pouvoir corriger les probabilités implicites pour obtenir une estimation non biaisée.

## Définition

Le bookmaker établit ses cotes en fonction des probabilités de résultat, mais il intègre systématiquement une **marge bénéficiaire**. Concrètement, il ajuste les cotes de façon à ce que la somme des probabilités implicites de chaque issue possible ne fasse **pas exactement 100 %**.

> D'après pariezmieux.com : « Il établira ces cotes, de façon à ce que la somme des probabilités de chaque possibilité ne fasse pas exactement 100 %. Ainsi, quel que soit le résultat de la rencontre, il obtiendra 10 % de profit. »

C'est la **marge du bookmaker**, ou *overround* en anglais.

## Périmètre

### Inclus

- Définition et principe de l'overround
- Formule de calcul de la marge sur un événement à $n$ issues
- Calcul détaillé pas à pas sur un exemple football (1, N, 2)
- Tableau de conversion probabilité → cote (sans marge)
- Correction des probabilités implicites (normalisation)
- Impact de la marge sur l'espérance de gain

### Exclu

- Détection de value bets (cf. [Value Betting](value_betting.md))
- Estimation des probabilités réelles (cf. [Probabilités et Cotes](probabilites_et_cotes.md))
- Systèmes de mises et gestion de bankroll

## Données nécessaires

- Les cotes proposées par le bookmaker pour toutes les issues d'un événement : $C_1, C_2, ..., C_n$
- Pour un match de football 1N2 : $C_1$, $C_N$, $C_2$

## Méthode

### Calcul de la marge en 3 étapes

**Étape 1** : Calculer les probabilités implicites pour chaque issue

$$P_i = 1/C_i$$

**Étape 2** : Sommer les probabilités implicites

$$S = \sum_{i=1}^{n} \frac{1}{C_i}$$

**Étape 3** : Calculer la marge

$$\text{Marge} = (S - 1) \times 100$$

### Correction des probabilités (normalisation)

Pour obtenir la probabilité réelle estimée par le bookmaker (sans sa marge) :

$$P_{corrigée}(i) = \frac{1/C_i}{\sum_{j=1}^{n} 1/C_j}$$

Cette formule répartit proportionnellement la marge entre toutes les issues.

## Formules

| Concept | Formule |
|---|---|
| Probabilité implicite | $P = 1/C$ |
| Marge | $\text{Marge} = (\sum 1/C_i - 1) \times 100$ |
| Probabilité corrigée | $P_{corrigée}(i) = \frac{1/C_i}{\sum 1/C_j}$ |

### Tableau de conversion probabilité → cote (sans marge)

Rappel : $C = 1/P$

| Probabilité estimée | Cote minimale pour pari statistiquement gagnant |
|---|---|
| 10 % | 10,00 |
| 20 % | 5,00 |
| 30 % | 3,33 |
| 40 % | 2,50 |
| 50 % | 2,00 |
| 60 % | 1,67 |
| 70 % | 1,43 |
| 80 % | 1,25 |
| 90 % | 1,11 |

## Règles de décision

### Acceptation

La marge calculée est un indicateur de la compétitivité du bookmaker sur l'événement. Une marge **inférieure à 8 %** est considérée comme compétitive.

### Rejet

Une marge **supérieure à 15 %** signale un bookmaker peu compétitif sur cet événement. Les paris sur ces événements sont structurellement désavantageux, même en cas de value détectée.

### Mise en attente

Pour une marge entre 8 % et 15 %, le pari peut être étudié mais nécessite un edge (avantage) plus important pour compenser le prélèvement du bookmaker.

## Exemple pédagogique

> Exemple pédagogique (issu de la source).

Soit un match avec les cotes suivantes :
- Victoire domicile (1) : $C_1 = 1{,}90$
- Match nul (N) : $C_N = 3{,}35$
- Victoire extérieur (2) : $C_2 = 4{,}20$

**Étape 1** : Calculer les probabilités implicites

| Issue | Cote | Probabilité implicite $P = 1/C$ |
|---|---|---|
| 1 | 1,90 | $1/1{,}90 = 0{,}5263 = 52{,}63\%$ |
| N | 3,35 | $1/3{,}35 = 0{,}2985 = 29{,}85\%$ |
| 2 | 4,20 | $1/4{,}20 = 0{,}2381 = 23{,}81\%$ |

**Étape 2** : Sommer les probabilités implicites

$0{,}5263 + 0{,}2985 + 0{,}2381 = 1{,}0629$

**Étape 3** : Calculer la marge

$\text{Marge} = (1{,}0629 - 1) \times 100 = 6{,}29\%$

Le bookmaker prélève donc une marge d'environ **6,3 %** sur ce match. Sur 100 € misés par l'ensemble des parieurs, le bookmaker conserve structurellement environ 6,30 € quel que soit le résultat.

## Limites

- La marge varie selon le sport (le football étant très suivi, les marges y sont souvent plus faibles)
- Elle varie selon la compétition (ligues majeures vs. mineures)
- Elle varie selon le type de pari (les paris simples ont des marges plus faibles que les paris spéciaux)
- Elle varie selon le bookmaker lui-même (les comparateurs de bookmakers permettent d'identifier les plus compétitifs)
- La correction par normalisation ($P_{corrigée}$) suppose que la marge est répartie uniformément, ce qui n'est pas toujours le cas (certains bookmakers biaisent les cotes sur les favoris/outsiders)

## Erreurs fréquentes

- **Oublier de corriger la marge** avant de comparer sa probabilité estimée à la probabilité implicite : utiliser $P_{corrigée}$ et non $P = 1/C$ pour la comparaison.
- **Additionner les cotes au lieu des inverses** : la marge se calcule sur les probabilités ($1/C$), pas sur les cotes brutes.
- **Confondre marge et commission** : sur les exchanges (Betfair), la commission est prélevée sur les gains, pas intégrée dans les cotes.

## Statut des connaissances

`hypothesis-to-test` — Les formules de calcul de marge et de correction sont mathématiquement exactes et vérifiées. La typologie des marges (10 % standard, variation par sport/compétition) provient de la source et nécessite une validation empirique sur les bookmakers actuels.

## Intégration dans le workflow

1. **Phase Maths** : pour chaque événement analysé, calcul de la marge du bookmaker
2. **Phase Analyse** : correction des probabilités implicites avant comparaison avec $P_{estimée}$
3. **Phase Risque** : ajustement du seuil d'acceptation en fonction de la marge (une marge élevée nécessite un edge plus important)

## Sources

- [pariezmieux.com — La méthode statistique](https://www.pariezmieux.com/methode_statistique.html)

## Voir aussi

- [Probabilités et Cotes](probabilites_et_cotes.md) — Relation fondamentale cote↔proba et méthode d'estimation
- [Value Betting et Rendement](value_betting.md) — Condition de value et espérance de gain

## Historique des versions

| Version | Date | Auteur | Modifications |
|---|---|---|---|
| 0.1.0 | 2026-07-25 | Analyste | Création initiale |
| 0.2.0 | 2026-07-26 | Agent | Restructuration en sections canoniques, ajout source_refs, dependencies, related |
