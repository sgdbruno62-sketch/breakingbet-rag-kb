---
schema: rag-football-v1
id: 01-fondamentaux/value-betting
title: Value Betting et Rendement
summary: Calcul du rendement R=C-1, espérance EV=P×C-1, condition de value bet et cote-seuil.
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
tags: [value-bet, rendement, edge]
source_refs:
  - https://www.pariezmieux.com/rendement_dun_pari.html
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 01-fondamentaux/marge-bookmaker
related: []
contradictions: []
---
# Value Betting et Rendement d'un Pari

## Objectif

Maîtriser le calcul du rendement d'un pari, comprendre la notion de value bet (espérance positive), et savoir appliquer le test de value pour identifier des paris profitables à long terme.

## Définition

### Rendement d'un pari

Le rendement mesure le gain potentiel d'un pari par rapport à la mise. Avec une cote notée $C$, le rendement $R$ vaut :

$$R = C - 1$$

### Value Bet

Une cote est **value** lorsque le parieur estime que la **probabilité réelle** d'un résultat est **supérieure** à la probabilité implicite déduite de la cote du bookmaker.

$$P_{réelle} > P_{implicite}$$

Où :
- $P_{réelle}$ = probabilité estimée par le parieur (via son analyse)
- $P_{implicite} = 1/C$ (probabilité extraite de la cote)

En ne prenant que des cotes *value*, sur le long terme, le parieur est **certain d'être profitable** (espérance mathématique positive).

## Périmètre

### Inclus

- Calcul du rendement $R = C - 1$ et du profit associé
- L'indice de confiance du parieur
- Relation cote ↔ probabilité implicite $P = 1/C$
- Condition de value bet : $P_{réelle} > 1/C$
- Espérance mathématique unitaire $E = P_{réelle} \times C - 1$
- Variante cote-seuil : $C_{seuil} = 1/P_{réelle}$
- Importance de l'analyse personnelle pour l'estimation des probabilités

### Exclu

- Gestion de bankroll et systèmes de mises (Kelly, pourcentage, etc.)
- Paris combinés et leur rendement composé
- Correction de la marge du bookmaker dans le calcul de value (cf. [Marge du Bookmaker](marge_bookmaker.md))

## Données nécessaires

- **Cotes bookmaker** : $C$ pour l'issue analysée
- **Probabilité estimée par le parieur** : $P_{réelle}$, issue de l'analyse personnelle
- **Mise** : $M$ (pour le calcul du profit)
- **Indice de confiance** : pourcentage subjectif attribué par le parieur à son pronostic

## Méthode

### Test de value (3 étapes)

1. **Estimer** la probabilité réelle $P_{réelle}$ (via analyse, spécialisation)
2. **Calculer** la probabilité implicite $P_{implicite} = 1/C$
3. **Comparer** : si $P_{réelle} > P_{implicite}$ ⇒ **value bet**

### Variante avec cote-seuil

1. Calculer $C_{seuil} = 1 / P_{réelle}$
2. Si $C_{bookmaker} > C_{seuil}$ ⇒ value bet

### Calcul du profit

Avec une mise $M$ :

$$\text{Profit} = R \times M = (C - 1) \times M$$

## Formules

| Formule | Usage |
|---|---|
| $R = C - 1$ | Rendement du pari |
| $\text{Profit} = (C - 1) \times M$ | Profit net |
| $P = 1/C$ | Probabilité implicite d'une cote |
| $E = P_{réelle} \times C - 1$ | Espérance mathématique unitaire |
| $P_{réelle} > 1/C$ | Condition de value bet |
| $C_{seuil} = 1/P_{réelle}$ | Cote minimale pour value |

### Tableau cote-seuil

| $P_{réelle}$ | $C_{seuil}$ | La cote doit être > |
|---|---|---|
| 70 % | 1,43 | 1,43 |
| 60 % | 1,67 | 1,67 |
| 50 % | 2,00 | 2,00 |
| 40 % | 2,50 | 2,50 |
| 30 % | 3,33 | 3,33 |

## Règles de décision

### Acceptation

Un pari est **value** (et donc acceptable) si :

$$E = P_{réelle} \times C - 1 > 0$$

Ou de manière équivalente :

$$C_{bookmaker} > C_{seuil} = \frac{1}{P_{réelle}}$$

L'indice de confiance permet d'**adapter les mises** :
- **Confiance élevée** → mise plus importante
- **Confiance faible** → mise modérée

### Rejet

Un pari est rejeté si $E \leq 0$, c'est-à-dire si la cote proposée est inférieure ou égale à la cote-seuil.

### Mise en attente

Si $E$ est marginalement positif (par exemple $0 < E < 0{,}05$), le pari peut être mis en attente pour :
- Vérifier la robustesse de l'estimation de $P_{réelle}$
- Corriger la probabilité implicite de la marge bookmaker avant comparaison (cf. [Marge du Bookmaker](marge_bookmaker.md))
- Vérifier l'actualité de dernière minute (blessure, changement de composition)

## Exemple pédagogique

> Exemple pédagogique (issu de la source).

### Exemple rendement

- Cote Chelsea : $C = 1{,}85$
- Rendement : $R = 1{,}85 - 1 = 0{,}85$ soit **85 %**
- Mise de 10 € ⇒ Profit = $0{,}85 \times 10 = 8{,}50 \text{ €}$
- Gain total = mise + profit = $10 + 8{,}50 = 18{,}50 \text{ €}$

> Un rendement plus élevé implique un risque plus important. Les rendements de 150 % ou plus correspondent à des événements nettement plus risqués (probabilités faibles).

### Exemple value bet

Vous estimez que le Real Madrid a 75 % de chances de gagner. Le bookmaker propose une cote de 1,50.

- $P_{implicite} = 1 / 1{,}50 \times 100 = 66{,}7\%$
- $P_{réelle} = 75\% > 66{,}7\%$
- **Value bet confirmé**

### Vérification de l'espérance

Real Madrid, $P_{réelle} = 75\%$, $C = 1{,}50$ :

$$E = 0{,}75 \times 1{,}50 - 1 = 1{,}125 - 1 = 0{,}125$$

Espérance positive de **+12,5 %** par euro misé. À long terme, chaque euro misé rapporte en moyenne 1,125 €.

### Exemple avec probabilité implicite

Marseille coté à 1,80 ⇒ probabilité implicite = $1 / 1{,}80 \times 100 = 55{,}6\%$

## Limites

- La détection de value dépend **entièrement** de la qualité de l'estimation de $P_{réelle}$, qui elle-même repose sur l'expertise du parieur.
- La formule $E = P_{réelle} \times C - 1$ suppose que la probabilité implicite $1/C$ reflète la probabilité réelle estimée par le bookmaker, ce qui n'est pas le cas (la marge n'est pas corrigée). Pour une analyse plus précise, utiliser $P_{corrigée}$ (cf. [Marge du Bookmaker](marge_bookmaker.md)).
- Le value betting est une stratégie de **long terme** : l'espérance positive ne garantit pas un gain à chaque pari.

## Erreurs fréquentes

- **Confondre rendement élevé et value** : une cote de 10,00 peut être non-value si la probabilité réelle est inférieure à 10 %.
- **Négliger la marge du bookmaker** : utiliser $P = 1/C$ directement pour le test de value sans corriger la marge.
- **Surestimer son indice de confiance** : un indice de confiance de 80 % sur un pronostic hasardeux conduit à des mises excessives.
- **Raisonner sur un seul pari** : le value betting n'a de sens que sur un grand nombre de paris (loi des grands nombres).

## Statut des connaissances

`hypothesis-to-test` — Les formules de rendement, d'espérance et de cote-seuil sont mathématiquement exactes et vérifiées. La condition de value ($P_{réelle} > 1/C$) est correcte en théorie mais sa mise en pratique dépend de la capacité à estimer $P_{réelle}$ avec précision — ce qui reste à valider empiriquement.

## Intégration dans le workflow

1. **Phase Maths** : estimation de $P_{réelle}$ (cf. [Probabilités et Cotes](probabilites_et_cotes.md)), calcul de $E$
2. **Phase Analyse** : test de value, calcul de l'espérance
3. **Phase Risque** : ajustement de la mise en fonction de l'indice de confiance et de l'edge détecté
4. **Phase Suivi** : tracking du ROI pour valider que les value bets identifiés sont effectivement profitables

## Sources

- [pariezmieux.com — Le rendement d'un pari](https://www.pariezmieux.com/rendement_dun_pari.html)

## Voir aussi

- [Probabilités et Cotes](probabilites_et_cotes.md) — Estimation de $P_{réelle}$ et méthode statistique
- [Marge du Bookmaker](marge_bookmaker.md) — Correction de la marge pour un test de value plus précis
- [Types de Paris Sportifs](types_de_paris.md) — Choisir le type de pari adapté au value bet détecté

## Historique des versions

| Version | Date | Auteur | Modifications |
|---|---|---|---|
| 0.1.0 | 2026-07-25 | Analyste | Création initiale |
| 0.2.0 | 2026-07-26 | Agent | Restructuration en sections canoniques, ajout source_refs, dependencies, related |
