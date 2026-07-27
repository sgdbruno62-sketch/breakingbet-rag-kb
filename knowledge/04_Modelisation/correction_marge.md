---
schema: rag-football-v1
id: 04-modelisation/correction-marge
title: Correction de la marge du bookmaker
summary: Méthode de correction de la marge du bookmaker pour extraire les probabilités réelles (fair odds). Formule de normalisation proportionnelle, calcul du taux de marge (overround), et impact sur l'espérance de gain.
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
  - marge
  - overround
  - correction
  - bookmaker
  - probabilité-corrigée
  - fair-odds
source_refs:
  - SRC-PARIEZMIEUX-METHODE-STAT
dependencies:
  - 01-fondamentaux/marge-bookmaker
  - 01-fondamentaux/probabilites-et-cotes
  - 04-modelisation/estimation-probabilites
related:
  - 04-modelisation/calcul-edge-ev
  - 04-modelisation/calibration
contradictions:
  - Hypothèse de répartition proportionnelle non démontrée pour tous les marchés
---

# Correction de la marge du bookmaker

## Objectif

Définir la méthode de correction de la marge bénéficiaire intégrée par le bookmaker dans ses cotes, afin d'extraire les probabilités « réelles » (fair probabilities) estimées par le marché et de les comparer aux estimations du parieur.

## Définition

La **marge du bookmaker** (ou *overround*) est l'écart entre la somme des probabilités implicites des cotes et 100 %. Le bookmaker ajuste les cotes pour que $\sum 1/C_i > 1$, garantissant un profit structurel quel que soit le résultat. La **correction de marge** consiste à normaliser ces probabilités pour qu'elles somment à 1, obtenant ainsi une estimation des probabilités « réelles » selon le marché.

## Périmètre

### Inclus

- Calcul du taux de marge (overround)
- Normalisation proportionnelle des probabilités implicites
- Comparaison entre probabilités corrigées du marché et probabilités estimées
- Impact de la marge sur l'EV

### Exclu

- Méthodes de répartition non proportionnelle (Shin, additive, etc.)
- Modèles de prédiction des mouvements de cotes
- Arbitrage de marge entre bookmakers (surebets)
- Marchés à plus de 3 issues (ex. score exact)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Cotes 1N2 ($C_1, C_N, C_2$) | Cotes décimales pour les trois issues d'un match de football | Décimal, $C_i > 1$ | Bookmaker ou comparateur | Oui |
| Probabilité estimée ($P_{estimée}$) | Probabilité estimée par le parieur pour l'issue considérée | Décimal, $0 < P < 1$ | Fiche estimation_probabilites | Oui (pour comparaison) |

## Méthode

### Procédure pas à pas

1. Collecter les cotes $C_1, C_N, C_2$ pour le match
2. Calculer les probabilités implicites brutes : $P_i^{brute} = 1 / C_i$
3. Sommer les probabilités implicites : $S = \sum P_i^{brute}$
4. Calculer le taux de marge : $m = S - 1$
5. Normaliser chaque probabilité : $P_i^{corrigée} = P_i^{brute} / S$
6. Vérifier que $\sum P_i^{corrigée} = 1$
7. Comparer $P_{corrigée}$ avec $P_{estimée}$ pour chaque issue

## Formules

### Probabilité implicite brute

```
P_i^brute = 1 / C_i
```

**Variables :**
- $P_i^{brute}$ : probabilité implicite brute (incluant la marge)
- $C_i$ : cote décimale de l'issue $i$ ($C_i > 1$)
- $i \in \{1, N, 2\}$ (domicile, nul, extérieur)

**Unité :** décimale ($0 < P_i^{brute} < 1$)

**Exemple :** $C_1 = 1{,}90 \Rightarrow P_1^{brute} = 1/1{,}90 = 0{,}5263$

### Somme des probabilités implicites (booksum)

```
S = Σ(i=1 à n) (1 / C_i)
```

**Variables :**
- $S$ : somme des probabilités implicites ($S > 1$ en présence de marge)
- $n$ : nombre d'issues (3 pour le marché 1N2)

**Unité :** sans dimension

### Taux de marge (overround)

```
m = S - 1
```

Ou en pourcentage :
```
m_% = (S - 1) × 100
```

**Variables :**
- $m$ : taux de marge (décimal, $m > 0$)
- $m_\%$ : taux de marge en pourcentage

**Exemple :** $S = 1{,}0629 \Rightarrow m = 0{,}0629 \Rightarrow m_\% = 6{,}29~\%$

### Probabilité corrigée (fair probability)

```
P_i^corrigée = (1 / C_i) / S
```

Soit :
```
P_i^corrigée = P_i^brute / Σ(j=1 à n) P_j^brute
```

**Variables :**
- $P_i^{corrigée}$ : probabilité corrigée de la marge (décimal, $0 < P_i^{corrigée} < 1$)
- $S$ : somme des probabilités implicites

**Propriété :** $\sum_{i=1}^n P_i^{corrigée} = 1$

**Hypothèse de la normalisation proportionnelle :**
- La marge est répartie proportionnellement entre toutes les issues
- Hypothèse implicite : le bookmaker applique la même marge relative à chaque issue
- Cette hypothèse est raisonnable pour les marchés liquides (football, tennis) mais peut être inexacte pour les marchés à faible volume où le bookmaker peut biaiser certaines cotes

**Domaine de validité :**
- $S > 1$ (présence de marge)
- Si $S \leq 1$, il n'y a pas de marge (cas rare, situation d'arbitrage ou erreur)
- L'hypothèse de proportionnalité est la plus simple mais pas nécessairement la plus précise

### Cote corrigée (fair odd)

```
C_i^corrigée = 1 / P_i^corrigée
```

Soit :
```
C_i^corrigée = S / (1 / C_i) × S⁻¹ = S × C_i⁻¹
```

Non applicable à cette fiche.

### Exemple complet de correction

Match avec les cotes :
- Victoire domicile (1) : $C_1 = 1{,}90$
- Match nul (N) : $C_N = 3{,}35$
- Victoire extérieur (2) : $C_2 = 4{,}20$

**Étape 1** : Probabilités implicites brutes

| Issue | Cote | $P_i^{brute} = 1/C_i$ |
|---|---|---|
| 1 | 1,90 | $1/1{,}90 = 0{,}5263$ (52,63 %) |
| N | 3,35 | $1/3{,}35 = 0{,}2985$ (29,85 %) |
| 2 | 4,20 | $1/4{,}20 = 0{,}2381$ (23,81 %) |

**Étape 2** : Somme
$S = 0{,}5263 + 0{,}2985 + 0{,}2381 = 1{,}0629$

**Étape 3** : Taux de marge
$m = 1{,}0629 - 1 = 0{,}0629$ → **6,29 %**

**Étape 4** : Probabilités corrigées

| Issue | $P_i^{corrigée}$ |
|---|---|
| 1 | $0{,}5263 / 1{,}0629 = 0{,}4952$ (49,52 %) |
| N | $0{,}2985 / 1{,}0629 = 0{,}2808$ (28,08 %) |
| 2 | $0{,}2381 / 1{,}0629 = 0{,}2240$ (22,40 %) |

**Vérification :** $0{,}4952 + 0{,}2808 + 0{,}2240 = 1{,}0000$ ✓

### Impact de la marge sur l'EV

Sans correction de marge, l'EV calculé est biaisé négativement :

```
EV_brut = P_estimée × C - 1
```

Avec correction de marge, on peut utiliser la probabilité corrigée comme référence de marché :

```
EV_corrigé = P_estimée × C - (1 + m)
```

Ou comparer directement :
```
P_estimée > P_corrigée → value bet selon le marché
```

### Comparaison avec l'estimation du parieur

Pour détecter une value, comparer la probabilité estimée avec la probabilité corrigée de la marge :

```
value = P_estimée - P_corrigée
```

Si $value > 0$, l'estimation du parieur est supérieure à celle du marché (corrigée de la marge). C'est un indicateur de value bet plus conservateur que la comparaison directe avec $P^{brute}$.

**Exemple :** si le parieur estime $P_1 = 59~\%$ et que $P_1^{corrigée} = 49{,}5~\%$, l'écart est de $+9{,}5$ points, confirmant une value potentielle.

## Règles de décision

### Acceptation

- La correction est applicable si $S > 1$ (marge positive)
- La correction est fiable si la marge est comprise entre 2 % et 15 % (valeurs typiques du marché)
- Utiliser $P^{corrigée}$ comme référence de marché pour la comparaison avec $P_{estimée}$

### Rejet

- Rejeter la correction si $S \leq 1$ (absence de marge ou erreur de données)
- Rejeter si une cote est manquante
- Rejeter si la marge est anormalement élevée ($m > 20~\%$, signe d'un marché peu liquide ou d'une erreur)

### Mise en attente

- Mettre en attente si la marge est très faible ($m < 2~\%$, possible erreur de cotation)
- Mettre en attente si les cotes proviennent d'un seul bookmaker (comparer plusieurs sources)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Entrées :**
- Cotes : $C_1 = 2{,}10$, $C_N = 3{,}20$, $C_2 = 3{,}50$
- $P_{estimée}(1) = 59~\%$ (issue de l'analyse)

**Calcul de correction :**
1. $P_1^{brute} = 1/2{,}10 = 0{,}4762$
2. $P_N^{brute} = 1/3{,}20 = 0{,}3125$
3. $P_2^{brute} = 1/3{,}50 = 0{,}2857$
4. $S = 0{,}4762 + 0{,}3125 + 0{,}2857 = 1{,}0744$
5. $m = 7{,}44~\%$
6. $P_1^{corrigée} = 0{,}4762 / 1{,}0744 = 0{,}4432$ (44,32 %)
7. $P_N^{corrigée} = 0{,}3125 / 1{,}0744 = 0{,}2909$ (29,09 %)
8. $P_2^{corrigée} = 0{,}2857 / 1{,}0744 = 0{,}2659$ (26,59 %)

**Comparaison :**
- $P_{estimée}(1) = 59~\% > P_1^{corrigée} = 44{,}3~\%$
- Écart de $+14{,}7$ points → **value bet confirmée**

**Résultat :** le marché (corrigé de la marge) estime A à 44 %, le parieur à 59 %. L'écart est significatif.
**Interprétation :** même après correction conservatrice de la marge, la value est confirmée.
**Limites :** l'hypothèse de répartition proportionnelle de la marge peut surestimer ou sous-estimer la probabilité corrigée selon les biais du bookmaker.

## Limites

- L'hypothèse de répartition proportionnelle de la marge est simplificatrice ; la marge réelle peut être concentrée sur les issues à faible probabilité
- La méthode ne tient pas compte du biais favori-outider (favorite-longshot bias) où les bookmakers surévaluent les outsiders
- La marge peut varier dynamiquement avant le match (mouvements de cotes)
- La correction n'améliore pas la précision si les cotes du bookmaker sont elles-mêmes biaisées
- Pour les marchés peu liquides, la marge peut être élevée et la correction peu fiable

## Erreurs fréquentes

- Oublier de corriger la marge avant de comparer $P_{estimée}$ et $P_{implicite}$
- Utiliser $P^{brute}$ comme référence de marché (la marge pénalise systématiquement le parieur)
- Appliquer la correction proportionnelle à des marchés où le biais favori-outsider est connu
- Comparer $EV$ calculé avec $P^{brute}$ et conclure à tort à l'absence de value
- Négliger l'impact de la marge sur l'EV (un edge brut de +5 % peut devenir nul ou négatif après correction)

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Formule de marge $m = \sum 1/C_i - 1$ | validated-principle | Standard mathématique universel | Calcul décisionnel |
| Normalisation proportionnelle | hypothesis-to-test | Hypothèse standard, validée sur marchés liquides | Correction exploratoire |
| Comparaison $P_{estimée} > P^{corrigée}$ | hypothesis-to-test | Approche conservatrice, dépend de l'hypothèse de proportionnalité | Filtre de value |

## Intégration dans le workflow

1. **Entrée** : cotes 1N2 du bookmaker, $P_{estimée}$ du parieur
2. **Correction** : calculer $P^{corrigée}$ pour les trois issues
3. **Comparaison** : $P_{estimée}$ vs $P^{corrigée}$
4. **Transmission** : écart $P_{estimée} - P^{corrigée}$ transmis au calcul d'EV

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-METHODE-STAT` | Mention de la marge d'environ 10 % et du principe de base | Définition | Source unique, ne détaille pas la méthode de correction |

## Voir aussi

- [Marge du Bookmaker](../01_Fondamentaux/marge-bookmaker.md)
- [Estimation des probabilités](estimation-probabilites.md)
- [Calcul Edge et EV](calcul-edge-ev.md)
- [Probabilités et Cotes](../01_Fondamentaux/probabilites-et-cotes.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version (draft), rédigée à partir de pariezmieux.com/methode_statistique.html
- Formules de normalisation : standards mathématiques académiques
