---
schema: rag-football-v1
id: 01-fondamentaux/probabilites-et-cotes
title: Probabilités et Cotes
summary: Relation fondamentale entre cote et probabilité, tableau de conversion proba-cote, méthode statistique.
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
tags: [probabilites, cotes, methode-statistique]
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 01-fondamentaux/marge-bookmaker
  - 01-fondamentaux/value-betting
contradictions: []
---
# Probabilités et Cotes

## Objectif

Maîtriser la relation fondamentale entre cote et probabilité implicite, savoir convertir une probabilité estimée en cote-seuil, et appliquer la méthode statistique pour détecter des paris statistiquement gagnants.

## Définition

Une **cote** représente une probabilité de résultat. La relation générale pour connaître la probabilité à partir de la cote est :

$$
P = \frac{1}{C}
$$

Où **P** est la probabilité de l'événement et **C** sa cote.

> **Exemple** : Marseille coté à 1,80 ⇒ le bookmaker attribue à Marseille 1/1,80 × 100 = **55,6 %** de chances de gagner.

À noter que le bookmaker intègre sa marge (environ 10 %) dans les cotes, de façon à ce que la somme des probabilités des issues possibles ne fasse pas exactement 100 %. Ainsi, quel que soit le résultat, il dégage un profit structurel.

## Périmètre

### Inclus

- Conversion cote → probabilité implicite : $P = 1/C$
- Conversion probabilité estimée → cote-seuil : $C_{seuil} = 1/P_{estimée}$
- La méthode statistique d'estimation des probabilités (pondération en 4 composantes)
- La condition de pari statistiquement gagnant : $C_{bookmaker} > C_{seuil}$
- Tableau de conversion proba ↔ cote

### Exclu

- Calcul et correction de la marge du bookmaker (cf. [Marge du Bookmaker](marge_bookmaker.md))
- Types de paris spécifiques (cf. [Types de Paris](types_de_paris.md))
- Calcul du rendement et de l'espérance de gain (cf. [Value Betting](value_betting.md))
- Gestion de bankroll et systèmes de mises

## Données nécessaires

Pour appliquer la méthode statistique d'évaluation d'une probabilité :

| Facteur | Poids | Détail |
|---|---|---|
| **Forme actuelle** | 50 % | Résultats des 6 derniers matchs (sports collectifs) ou 6 dernières performances (sports individuels). Pour le tennis, tenir compte de la surface (terre battue, gazon, dur). |
| **Analyse statistique** | 25 % | Historique des confrontations, tendances. En sports collectifs : résultats antérieurs. En tennis : face-à-face entre les deux joueurs. |
| **Feeling** | 25 % | Expérience personnelle du parieur, ajustement subjectif (±) de la probabilité. S'acquiert avec la pratique. |

### Clé du succès : la spécialisation

Pour évaluer correctement une probabilité, il faut :

- Très bien connaître le sport concerné
- Suivre l'actualité : transferts, classements, derniers matchs, joueurs absents (blessés/suspendus)
- Se limiter à 1, 2 ou 3 sports maximum
- Considérer les sports collectifs moins médiatisés (volley, hockey, handball) où les bookmakers font davantage d'erreurs de cotation

## Méthode

La méthode statistique consiste à allier **rigueur mathématique** et **bonne connaissance sportive**.

### Règle du pari statistiquement gagnant

1. **Estimer** la probabilité réelle d'un résultat (via analyse et spécialisation)
2. **Calculer** la cote-seuil correspondante : $C_{seuil} = 1 / P_{estimée}$
3. **Comparer** avec la cote bookmaker : si $C_{bookmaker} > C_{seuil}$, le pari est **statistiquement gagnant**

> **Exemple** : On estime qu'une équipe a 70 % de chances de gagner.
> $1 / 0{,}70 = 1{,}43$. Si la cote proposée est supérieure à 1,43 ⇒ pari statistiquement gagnant.

### Important

« Statistiquement gagnant » ne signifie **pas** gagnant à chaque pari, mais gagnant sur un **nombre suffisamment grand de paris** (loi des grands nombres). Ce concept est lié à la notion de **rendement d'un pari** (value betting).

## Formules

| Formule | Usage |
|---|---|
| $P = 1/C$ | Probabilité implicite à partir de la cote |
| $C = 1/P$ | Cote à partir d'une probabilité (sans marge) |
| $C_{seuil} = 1/P_{estimée}$ | Cote minimale pour un pari statistiquement gagnant |
| $C_{bookmaker} > C_{seuil}$ | Condition de value |

### Tableau de conversion probabilité → cote

| Probabilité | 10 % | 20 % | 30 % | 40 % | 50 % | 60 % | 70 % | 80 % | 90 % |
|---|---|---|---|---|---|---|---|---|---|
| **Cote supérieure à** | 10,00 | 5,00 | 3,33 | 2,50 | 2,00 | 1,67 | 1,43 | 1,25 | 1,11 |

Formule utilisée : $C = \frac{1}{P}$

> **Note de correction :** Le site pariezmieux.com indique 3,03 pour 30 % de probabilité, mais le calcul exact est $1/0,30 = 3,33$. La valeur correcte est 3,33. Vérifiez toujours les calculs même sur la source de référence.

- $P = 0{,}10 \Rightarrow C = 1/0{,}10 = 10{,}00$
- $P = 0{,}30 \Rightarrow C = 1/0{,}30 = 3{,}33 \approx 3{,}03$ (arrondi)
- $P = 0{,}60 \Rightarrow C = 1/0{,}60 = 1{,}67$
- $P = 0{,}70 \Rightarrow C = 1/0{,}70 = 1{,}43$

## Règles de décision

### Acceptation

Un pari est **accepté** (statistiquement gagnant) si la cote proposée par le bookmaker est strictement supérieure à la cote-seuil calculée :

$$C_{bookmaker} > C_{seuil} = \frac{1}{P_{estimée}}$$

### Rejet

Un pari est **rejeté** si $C_{bookmaker} \leq C_{seuil}$.

### Mise en attente

Si l'écart entre $C_{bookmaker}$ et $C_{seuil}$ est marginal (moins de 5 % d'écart), le pari peut être mis en attente pour analyse complémentaire (vérification des données de forme, actualité de dernière minute).

## Exemple pédagogique

> Exemple pédagogique (issu de la source).

Manchester United / Chelsea, demi-finale FA Cup 19/07/2020 :

- **Dynamiques de résultats** : quasi égales entre les deux équipes
- **Composition** : avantage Chelsea (United fait souffler des titulaires)
- **Fraîcheur physique** : gros avantage Chelsea (2 jours de repos supplémentaires)
- **Cotes** : United favori à 1,90, Chelsea à 3,35

L'analyse contredit les cotes : Chelsea a un léger avantage. Il y a **value**. Pari retenu : Chelsea Handicap +1 à 1,80 (équivalent chance double N2).

Résultat final : **Manchester United 1 - 3 Chelsea**.

## Limites

- « Statistiquement gagnant » ne signifie pas gagnant à chaque pari, mais uniquement sur un grand nombre de paris (loi des grands nombres).
- La qualité de l'estimation de $P_{estimée}$ dépend entièrement de la compétence du parieur et de sa spécialisation.
- La pondération 50/25/25 (forme/statistique/feeling) est une heuristique, pas une loi scientifique.
- Les cotes bookmaker intègrent une marge : la probabilité implicite $P = 1/C$ n'est pas la probabilité réelle estimée par le bookmaker (cf. correction de marge dans [Marge du Bookmaker](marge_bookmaker.md)).

## Erreurs fréquentes

- **Confondre probabilité implicite et probabilité réelle** : $P = 1/C$ donne la probabilité *implicite* (incluant la marge), pas la probabilité réelle.
- **Négliger la marge du bookmaker** : la somme des $1/C$ dépasse 100 % à cause de l'overround.
- **Surestimer sa capacité d'estimation** : sans spécialisation réelle, l'estimation de $P_{estimée}$ n'est pas fiable.
- **Vérification insuffisante des calculs** : l'erreur sur le tableau de conversion (3,03 au lieu de 3,33) illustre que même la source de référence peut comporter des erreurs.

## Statut des connaissances

`hypothesis-to-test` — Les formules mathématiques sont exactes et vérifiées. La méthode statistique (pondération 50/25/25) est une heuristique proposée par la source, dont l'efficacité réelle doit être testée sur des données historiques.

## Intégration dans le workflow

1. **Phase Collecte** : récupération des cotes bookmaker et des données de forme
2. **Phase Maths** : estimation de $P_{estimée}$ via la pondération 50/25/25, calcul de $C_{seuil}$
3. **Phase Analyse** : comparaison $C_{bookmaker}$ vs $C_{seuil}$, détection de value brute
4. **Phase Risque** : validation avec correction de marge (cf. [Marge du Bookmaker](marge_bookmaker.md))

## Sources

- [pariezmieux.com — La méthode statistique](https://www.pariezmieux.com/methode_statistique.html)

## Voir aussi

- [Marge du Bookmaker](marge_bookmaker.md) — Calcul et correction de la marge
- [Value Betting et Rendement](value_betting.md) — Espérance de gain et condition de value
- [Types de Paris Sportifs](types_de_paris.md) — Inventaire des marchés

## Historique des versions

| Version | Date | Auteur | Modifications |
|---|---|---|---|
| 0.1.0 | 2026-07-25 | Analyste | Création initiale |
| 0.2.0 | 2026-07-26 | Agent | Restructuration en sections canoniques, ajout source_refs, dependencies, related |
