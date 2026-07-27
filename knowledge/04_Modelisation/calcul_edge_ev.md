---
schema: rag-football-v1
id: 04-modelisation/calcul-edge-ev
title: Calcul de l'edge et de l'espérance de valeur (EV)
summary: Formules de calcul du rendement d'un pari (R = C - 1), de l'espérance mathématique (EV = P_estimée × C - 1), et de l'edge (avantage du parieur). Condition de value bet et relation rendement/confiance.
document_type: formula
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
  - edge
  - ev
  - esperance
  - rendement
  - value-bet
  - profit
source_refs:
  - SRC-PARIEZMIEUX-RENDEMENT
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 01-fondamentaux/value-betting
  - 04-modelisation/estimation-probabilites
related:
  - 04-modelisation/correction-marge
  - 04-modelisation/calibration
  - 06-risque/bankroll
contradictions:
  - La source pariezmieux.com ne distingue pas edge brut et edge corrigé de la marge
---

# Calcul de l'edge et de l'espérance de valeur (EV)

## Objectif

Définir les formules permettant de quantifier l'avantage mathématique (edge) d'un pari par rapport aux cotes du bookmaker, et de calculer l'espérance de gain (EV) pour déterminer si un pari est profitable à long terme.

## Définition

- **Rendement (R)** : gain net par unité misée, exprimé en pourcentage de la mise.
- **Espérance de valeur (EV)** : gain moyen attendu par unité misée, tenant compte de la probabilité réelle estimée.
- **Edge** : avantage mathématique du parieur sur le bookmaker. Un edge positif signifie que le pari est statistiquement gagnant à long terme.

## Périmètre

### Inclus

- Calcul du rendement brut d'un pari simple
- Calcul de l'espérance mathématique (EV)
- Calcul de l'edge comme pourcentage d'avantage
- Condition de value bet
- Relation entre rendement, confiance et mise

### Exclu

- Calcul de l'EV pour les paris combinés
- Calcul de l'EV pour les paris de couverture (couverture, cashout)
- Modèles de mise dynamique (Kelly criterion, etc.)
- Backtest et validation empirique

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Cote bookmaker ($C$) | Cote décimale proposée par le bookmaker | Décimal, $C > 1$ | Bookmaker, comparateur de cotes | Oui |
| Probabilité estimée ($P_{estimée}$) | Probabilité réelle estimée par le parieur | Décimal, $0 < P < 1$ | Fiche estimation_probabilites | Oui |
| Mise ($M$) | Montant misé sur le pari | Décimal, en euros (€) | Gestion de bankroll | Non (requis pour profit) |

## Méthode

### Étape 1 : Calculer la cote-seuil

À partir de la probabilité estimée $P_{estimée}$, calculer la cote minimale requise :

```
C_seuil = 1 / P_estimée
```

Si $C_{bookmaker} > C_{seuil}$, le pari présente une value potentielle.

### Étape 2 : Calculer l'espérance de valeur (EV)

```
EV = P_estimée × C - 1
```

Où $C$ est la cote décimale proposée par le bookmaker.

### Étape 3 : Interpréter l'EV

- $EV > 0$ → espérance positive, pari statistiquement gagnant à long terme
- $EV = 0$ → espérance nulle, point mort
- $EV < 0$ → espérance négative, pari perdant à long terme

### Étape 4 : Calculer le profit espéré

```
Profit_espéré = EV × M
```

## Formules

### Rendement brut d'un pari

```
R = C - 1
```

**Variables :**
- $R$ : rendement brut (décimal, $R > -1$)
- $C$ : cote décimale ($C > 1$)

**Unité :** pourcentage de la mise (ex. $R = 0{,}85$ → 85 % de la mise)

**Profit réalisé si gain :**
```
Profit = R × M = (C - 1) × M
```

**Exemple de calcul :**
- Cote Chelsea : $C = 1{,}85$
- Rendement : $R = 1{,}85 - 1 = 0{,}85$ soit **85 %**
- Mise de 10 € → Profit = $0{,}85 \times 10 = 8{,}50$ €
- Gain total = mise + profit = $10 + 8{,}50 = 18{,}50$ €

**Domaine de validité :**
- $C$ strictement supérieur à 1
- $M > 0$

### Espérance de valeur unitaire (EV)

```
EV = P_estimée × C - 1
```

**Variables :**
- $EV$ : espérance de valeur par unité misée (décimal)
- $P_{estimée}$ : probabilité réelle estimée par le parieur ($0 < P_{estimée} < 1$)
- $C$ : cote décimale ($C > 1$)

**Unité :** multiple de la mise. $EV = 0{,}125$ → +12,5 % d'espérance par euro misé.

**Dérivation (forme développée) :**

```
EV = P_estimée × (C - 1) - (1 - P_estimée) × 1
EV = P_estimée × C - P_estimée - 1 + P_estimée
EV = P_estimée × C - 1
```

- Premier terme : gain probable en cas de succès
- Second terme : perte probable en cas d'échec (on perd la mise de 1)

**Exemple de calcul :**
- Real Madrid, $P_{estimée} = 75~\% = 0{,}75$
- Cote bookmaker : $C = 1{,}50$
- $EV = 0{,}75 \times 1{,}50 - 1 = 1{,}125 - 1 = 0{,}125$

Interprétation : espérance positive de **+12,5 %** par euro misé. Chaque euro misé rapporte en moyenne 1,125 €.

**Domaine de validité :**
- $0 < P_{estimée} < 1$
- $C > 1$
- Si $P_{estimée} = 0$, $EV = -1$ (perte certaine)
- Si $P_{estimée} = 1$, $EV = C - 1$ (gain certain)

### Condition de value bet (formulation cote)

```
C_bookmaker > C_seuil
```

Soit :
```
C_bookmaker > 1 / P_estimée
```

**Exemple :** $P_{estimée} = 70~\%$, $C_{seuil} = 1 / 0{,}70 = 1{,}43$.
Si $C_{bookmaker} = 1{,}80$, alors $1{,}80 > 1{,}43$ → **value bet**.

### Condition de value bet (formulation probabilité)

```
P_estimée > P_implicite
```

Soit :
```
P_estimée > 1 / C_bookmaker
```

**Exemple :** $C = 1{,}50$, $P_{implicite} = 1 / 1{,}50 = 0{,}667$.
Si $P_{estimée} = 0{,}75$, alors $0{,}75 > 0{,}667$ → **value bet**.

### Edge (avantage du parieur)

```
edge = EV = P_estimée × C - 1
```

L'edge est identique à l'EV. Il représente l'avantage mathématique du parieur sur le bookmaker.

```
edge = (P_estimée / P_implicite) - 1
```

**Exemple :** $P_{estimée} = 0{,}75$, $C = 1{,}50$, $P_{implicite} = 0{,}667$
- $edge = (0{,}75 / 0{,}667) - 1 = 1{,}125 - 1 = 0{,}125$ → **12,5 % d'edge**

### Tableau de conversion probabilité → cote-seuil

| $P_{estimée}$ | $C_{seuil}$ | La cote doit être strictement supérieure à |
|---|---|---|
| 10 % | 10,00 | 10,00 |
| 20 % | 5,00 | 5,00 |
| 30 % | 3,33 | 3,33 |
| 40 % | 2,50 | 2,50 |
| 50 % | 2,00 | 2,00 |
| 60 % | 1,67 | 1,67 |
| 70 % | 1,43 | 1,43 |
| 80 % | 1,25 | 1,25 |
| 90 % | 1,11 | 1,11 |

Note : pariezmieux.com indique 3,03 pour 30 %, mais $1 / 0{,}30 = 3{,}333...$ La valeur correcte est 3,33.

### Relation rendement / confiance

D'après pariezmieux.com, c'est la **combinaison rendement / confiance** qui permet d'identifier et d'exploiter les value bets :

- **Rendement élevé + confiance élevée** → value bet optimal
- **Rendement élevé + confiance faible** → value bet spéculatif, mise modérée
- **Rendement faible + confiance élevée** → value bet conservateur
- **Rendement faible + confiance faible** → pas de pari

## Règles de décision

### Acceptation

- Parier si $EV > 0$ (edge positif)
- Plus l'EV est élevé, plus le pari est attractif
- L'EV doit être calculé avec $P_{estimée}$ issue d'une analyse documentée

### Rejet

- Ne pas parier si $EV \leq 0$
- Rejeter si $P_{estimée}$ est une valeur arbitraire sans analyse
- Rejeter si $C \leq 1$ (cote invalide)

### Mise en attente

- Mettre en attente si $EV > 0$ mais inférieur à 5 % (edge faible, chercher de meilleures cotes)
- Mettre en attente si l'écart entre plusieurs bookmakers est important (vérifier la meilleure cote)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Entrées :**
- Match : Équipe A vs Équipe B
- $P_{estimée}(A) = 59~\% = 0{,}59$ (issu de l'analyse qualitative + Poisson)
- Cote bookmaker A : $C = 2{,}10$
- Cote bookmaker B : $C = 3{,}50$
- Cote bookmaker Nul : $C = 3{,}20$

**Calcul pour l'équipe A :**
1. $C_{seuil} = 1 / 0{,}59 = 1{,}695$
2. $2{,}10 > 1{,}695$ → value bet
3. $EV = 0{,}59 \times 2{,}10 - 1 = 1{,}239 - 1 = 0{,}239$
4. $edge = 23{,}9~\%$

**Calcul pour l'équipe B :**
1. $P_{estimée}(B) = 20~\% = 0{,}20$
2. $C_{seuil} = 1 / 0{,}20 = 5{,}00$
3. $3{,}50 < 5{,}00$ → pas de value
4. $EV = 0{,}20 \times 3{,}50 - 1 = 0{,}70 - 1 = -0{,}30$

**Résultat :** seul le pari sur A présente un edge positif (+23,9 %).
**Interprétation :** pour une mise de 10 €, profit espéré = $0{,}239 \times 10 = 2{,}39$ €.
**Limites :** l'edge calculé dépend entièrement de la qualité de $P_{estimée}$ ; si $P_{estimée}$ est surévaluée de 5 points, l'EV réel pourrait être proche de zéro.

## Limites

- L'EV dépend directement de la qualité de $P_{estimée}$ ; une erreur d'estimation invalide le calcul
- L'EV ne tient pas compte de la variance : un EV positif ne garantit pas un gain à court terme
- La formule suppose une mise unitaire ; les mises réelles nécessitent une gestion de bankroll
- L'edge ne tient pas compte de la marge du bookmaker dans cette formulation simple (voir correction_marge.md)
- Le rendement brut $R = C - 1$ ne tient pas compte de la probabilité : un rendement de 150 % sur un événement à 5 % de chances n'est pas équivalent à un rendement de 10 % sur un événement à 90 %

## Erreurs fréquentes

- Confondre rendement ($R = C - 1$) et espérance ($EV = P \times C - 1$)
- Utiliser $P_{implicite}$ au lieu de $P_{estimée}$ dans le calcul de l'EV (donne toujours $EV = 0$ avant marge)
- Confondre profit brut et bénéfice net
- Confondre ROI (retour sur investissement total) et yield (rendement par pari)
- Oublier que $EV > 0$ est une condition nécessaire mais pas suffisante (variance, bankroll, liquidité)
- Négliger la marge du bookmaker dans l'interprétation de l'edge

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Formule EV = P × C - 1 | validated-principle | Standard mathématique universel | Calcul décisionnel |
| Condition C > 1/P pour value | validated-principle | Standard mathématique universel | Calcul décisionnel |
| Combinaison rendement/confiance | hypothesis-to-test | Source unique, heuristique | Ajustement qualitatif |
| Seuil d'edge à 5 % pour mise en attente | hypothesis-to-test | Non validé empiriquement | Règle de prudence |

## Intégration dans le workflow

1. **Entrée** : $P_{estimée}$ fournie par la fiche estimation_probabilites
2. **Calcul** : $EV = P_{estimée} \times C - 1$
3. **Décision** : si $EV > 0$, le pari est candidat
4. **Transmission** : $EV$ transmis à la fiche de décision et à la gestion de bankroll

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-RENDEMENT` | Formule rendement, relation cote/probabilité, notion de value, combinaison rendement/confiance | Définition, Formules, Règles de décision | Source unique, exemples avec bookmakers sponsorisés |

## Voir aussi

- [Estimation des probabilités](estimation-probabilites.md)
- [Correction de la marge](correction-marge.md)
- [Value Betting](../01_Fondamentaux/value-betting.md)
- [Probabilités et Cotes](../01_Fondamentaux/probabilites-et-cotes.md)
- [Bankroll](../06_Risque/bankroll.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version (draft), rédigée à partir de pariezmieux.com/rendement_dun_pari.html
- Formules EV et edge : standards mathématiques universels
