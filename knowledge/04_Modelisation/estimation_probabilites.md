---
schema: rag-football-v1
id: 04-modelisation/estimation-probabilites
title: Estimation des probabilités pour les paris sportifs
summary: Méthode statistique d'estimation des probabilités réelles d'un événement sportif par pondération forme/statistiques/feeling (50/25/25). Introduction au modèle de Poisson pour la distribution de buts au football et au modèle Elo.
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
  - probabilites
  - estimation
  - poisson
  - elo
  - methode-statistique
  - forme
source_refs:
  - SRC-PARIEZMIEUX-METHODE-STAT
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 01-fondamentaux/marge-bookmaker
related:
  - 04-modelisation/calcul-edge-ev
  - 04-modelisation/correction-marge
contradictions:
  - Pondération 50/25/25 non validée empiriquement par la source
---

# Estimation des probabilités pour les paris sportifs

## Objectif

Définir une méthode reproductible d'estimation de la probabilité réelle d'un résultat sportif, indépendante des cotes du bookmaker. Cette estimation est la première étape indispensable à la détection de value bets.

## Définition

L'estimation de probabilité consiste à attribuer une valeur numérique $P_{estimée} \in [0,1]$ à chaque issue possible d'un événement sportif, en se basant sur l'analyse des données disponibles (forme, statistiques, contexte) et non sur les cotes proposées par les bookmakers.

## Périmètre

### Inclus

- Estimation des probabilités pour le marché 1N2 (victoire domicile / nul / victoire extérieur)
- Estimation des probabilités de buts (modèle de Poisson)
- Pondération des facteurs : forme actuelle, statistiques, feeling

### Exclu

- Estimation pour les marchés spéciaux (score exact, BTTS, handicaps)
- Modèles avancés de machine learning (xgBoost, réseaux de neurones)
- Données de tracking, GPS, données physiques avancées

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Résultats 6 derniers matchs | Résultats bruts des 6 dernières rencontres de chaque équipe | V, N, D (victoire/nul/défaite) | Sites de statistiques football, Datafoot | Oui |
| Historique confrontations | Résultats des matchs antérieurs entre les deux équipes | V, N, D | Sites de statistiques | Oui |
| Blessures et suspensions | Liste des joueurs absents, poste, importance | Texte structuré | Actualité sportive, presse | Oui |
| Motivation et contexte | Enjeu du match, compétition, calendrier | Texte qualitatif | Actualité sportive | Oui |
| Buts marqués/encaissés | Moyenne de buts par match sur la saison | Nombre décimal | Sites statistiques | Non (requis pour Poisson) |

## Méthode

### Approche qualitative : pondération pariezmieux.com

D'après la méthode statistique de pariezmieux.com, l'estimation de la probabilité d'un résultat se décompose en trois facteurs pondérés :

1. **Forme actuelle (50 %)** : analyser les résultats des 6 dernières rencontres disputées par chaque équipe. En sports individuels (tennis, boxe), tenir compte des 6 dernières performances et de la surface de jeu pour le tennis.

2. **Analyse statistique (25 %)** : se référer aux confrontations antérieures entre les deux adversaires. Pour les sports collectifs, utiliser les résultats antérieurs pour dégager une tendance générale.

3. **Feeling du parieur (25 %)** : ajustement subjectif basé sur l'expérience, qui permet d'ajouter ou retrancher de la probabilité au résultat estimé. Ce facteur s'acquiert avec la pratique et constitue ce qui différencie un parieur gagnant sur le long terme.

### Procédure pas à pas

1. Attribuer une probabilité de victoire à domicile $P_1$ basée sur la forme récente (50 % du jugement)
2. Ajuster $P_1$ selon l'historique des confrontations (25 %)
3. Ajuster $P_1$ selon le feeling et le contexte (25 %)
4. Répéter pour l'équipe extérieure $P_2$
5. Déduire $P_N = 1 - P_1 - P_2$ (probabilité du match nul)
6. Vérifier que $P_1 + P_N + P_2 = 1$

### Approche quantitative : modèle de Poisson pour les buts

Pour estimer la probabilité qu'une équipe marque $k$ buts dans un match, on utilise la loi de Poisson.

## Formules

### Loi de Poisson

```
P(X = k) = (λ^k × e^(-λ)) / k!
```

**Variables :**
- $k$ : nombre de buts marqués (entier, $k \geq 0$)
- $\lambda$ (lambda) : nombre moyen de buts attendus pour l'équipe (décimal, $\lambda > 0$)
- $e$ : constante d'Euler ($\approx 2{,}71828$)
- $k!$ : factorielle de $k$

**Hypothèses :**
- Les buts surviennent indépendamment les uns des autres
- Le taux moyen $\lambda$ est constant sur la durée du match
- Le modèle néglige les corrélations entre équipes (but marqué → changement de dynamique)

**Domaine de validité :**
- $k$ entier naturel
- $\lambda$ typiquement entre 0,5 et 3,5 pour une équipe de football sur 90 minutes
- La qualité de l'estimation dépend directement de la qualité du paramètre $\lambda$

**Contrôle d'erreur :**
- Si $\lambda \leq 0$, le modèle n'est pas applicable
- Si $\lambda > 5$, le modèle reste mathématiquement valide mais perd en précision pour le football
- La somme des probabilités pour tous les $k$ doit converger vers 1

### Distribution jointe (deux équipes)

Pour un match opposant l'équipe A (moyenne $\lambda_A$) à l'équipe B (moyenne $\lambda_B$) :

```
P(score = (i, j)) = P(X_A = i) × P(X_B = j)
```

Avec indépendance supposée entre les buts des deux équipes.

**Probabilité de victoire de A :**

```
P(A gagne) = Σ(i=1 à ∞) Σ(j=0 à i-1) P(X_A = i) × P(X_B = j)
```

**Probabilité de match nul :**

```
P(Nul) = Σ(i=0 à ∞) P(X_A = i) × P(X_B = i)
```

### Estimation du paramètre λ

```
λ_équipe = (buts_marqués_moyens_équipe + buts_encaissés_moyens_adversaire) / 2
```

Ou plus simplement :
```
λ_équipe = moyenne_buts_marqués_par_match
```

**Sources du paramètre $\lambda$ :**
- Moyenne de buts marqués à domicile pour l'équipe recevant
- Moyenne de buts marqués à l'extérieur pour l'équipe visiteuse
- Ajustement selon la force défensive adverse

### Modèle Elo (estimation directe de probabilité)

Le modèle Elo, initialement développé pour les échecs, estime directement la probabilité de victoire :

```
E_A = 1 / (1 + 10^((R_B - R_A) / 400))
```

**Variables :**
- $E_A$ : probabilité estimée de victoire de l'équipe A (décimal, $0 < E_A < 1$)
- $R_A$ : classement Elo de l'équipe A (nombre réel)
- $R_B$ : classement Elo de l'équipe B (nombre réel)
- $400$ : facteur d'échelle standard (un écart de 400 points ≈ probabilité de 0,91)

**Calcul réciproque :**

Si on connaît $E_A$, on peut exprimer $E_B = 1 - E_A$ (hors match nul). Pour le football, une variante intègre le nul via un modèle à trois issues.

**Mise à jour du classement après résultat :**

```
R'_A = R_A + K × (S_A - E_A)
```

- $R'_A$ : nouveau classement Elo
- $K$ : facteur d'apprentissage (typiquement 20 à 40 pour le football)
- $S_A$ : résultat observé (1 = victoire, 0,5 = nul, 0 = défaite)
- $E_A$ : résultat attendu (issu de la formule ci-dessus)

**Domaine de validité :**
- Nécessite un historique de classements Elo pour les deux équipes
- Le facteur $K$ doit être calibré selon la volatilité du sport
- Ne tient pas compte des absences, de la forme récente, du contexte
- Avantage domicile : ajouter typiquement 100 points Elo à l'équipe à domicile

**Exemple de calcul Elo :**
Si $R_A = 1800$, $R_B = 1700$, avantage domicile +100 → $R_A$ effectif = 1900 :
- $E_A = 1 / (1 + 10^{((1700-1900)/400)}) = 1 / (1 + 10^{-0,5}) = 1 / (1 + 0{,}316) = 0{,}76$
- Probabilité estimée de victoire de A : **76 %**

## Règles de décision

### Acceptation

- L'estimation est utilisable si toutes les données obligatoires sont disponibles
- L'estimation est utilisable si $P_1 + P_N + P_2 = 1$ (à $\pm 0{,}01$ près)
- Le modèle de Poisson est utilisable si $\lambda$ est calculé sur au moins 10 matchs

### Rejet

- Rejeter l'estimation si elle est basée sur moins de 3 matchs de forme récente
- Rejeter si une absence majeure (meilleur buteur, capitaine) n'est pas intégrée
- Rejeter si $\lambda$ est estimé sur moins de 5 matchs

### Mise en attente

- Mettre en attente si les données de composition d'équipe ne sont pas confirmées à J-1
- Mettre en attente si un événement climatique extrême peut affecter le match
- Mettre en attente si l'écart entre estimation qualitative et modèle Poisson dépasse 15 %

## Exemple pédagogique

> Exemple pédagogique fictif.

**Entrées :**
- Match : Équipe A (domicile) vs Équipe B (extérieur)
- 6 derniers matchs de A : V, V, N, V, V, D → 4V/1N/1D, bonne forme
- 6 derniers matchs de B : D, N, V, D, D, N → 1V/2N/3D, forme médiocre
- Confrontations : 3 victoires A, 1 nul, 1 victoire B sur les 5 dernières
- $\lambda_A = 1{,}8$ buts/match à domicile
- $\lambda_B = 0{,}9$ buts/match à l'extérieur

**Estimation qualitative (méthode 50/25/25) :**
1. Forme : avantage net A → $P_1$ initial = 55 %
2. Statistiques confrontations : confirme avantage A → $P_1$ = 58 %
3. Feeling : A joue à domicile, B a des absences → $P_1$ final = 60 %
4. $P_2$ estimé = 20 %, $P_N = 20$ %

**Modèle de Poisson (indépendant) :**
- $P(\text{A gagne}) \approx 58{,}4~\%$ (calcul numérique)
- $P(\text{Nul}) \approx 21{,}8~\%$
- $P(\text{B gagne}) \approx 19{,}8~\%$

**Résultat :** convergence entre les deux méthodes ($\approx 58{-}60~\%$ pour A).
**Interprétation :** l'estimation est cohérente, on retient $P_{estimée}(A) = 59~\%$.
**Limites :** les deux méthodes supposent l'indépendance des buts ; le modèle de Poisson sous-estime légèrement les nuls.

## Limites

- La pondération 50/25/25 est empirique, non validée statistiquement par la source
- Le modèle de Poisson suppose l'indépendance des buts, ce qui n'est pas toujours vérifié (un but change la dynamique du match)
- Le modèle Elo ne tient pas compte de la forme récente sans ajustements supplémentaires
- Les absences de joueurs sont difficiles à quantifier objectivement
- La qualité de l'estimation dépend fortement de l'expertise du parieur (facteur « feeling »)
- Aucun de ces modèles ne capture les événements rares (carton rouge, penalty, blessure en cours de match)

## Erreurs fréquentes

- Confondre probabilité estimée et probabilité implicite de la cote
- Utiliser le modèle de Poisson sans vérifier les hypothèses d'indépendance
- Négliger l'avantage du terrain dans l'estimation (vaut ~0,3 but en moyenne en football)
- Surestimer la précision du feeling sans backtest
- Appliquer le même $\lambda$ pour toutes les équipes sans tenir compte de la force adverse
- Oublier de vérifier que $P_1 + P_N + P_2 = 1$

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Pondération 50/25/25 | hypothesis-to-test | Source unique, non validée empiriquement | Estimation exploratoire |
| Modèle de Poisson pour buts | hypothesis-to-test | Standard académique, calibration dépendante du $\lambda$ | Estimation exploratoire |
| Modèle Elo football | hypothesis-to-test | Large utilisation, calibration variable selon $K$ | Estimation exploratoire |
| Indépendance des buts dans Poisson | hypothesis-to-test | Hypothèse simplificatrice, souvent violée | Avec réserve |

## Intégration dans le workflow

1. **Collecte** : récupérer résultats récents, statistiques de buts, classement Elo
2. **Estimation** : appliquer les formules Poisson et/ou Elo
3. **Validation** : comparer les estimations qualitatives et quantitatives
4. **Transmission** : fournir $P_{estimée}$ à la fiche calcul_edge_ev pour détection de value

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-METHODE-STAT` | Méthode de pondération 50/25/25 et principe général d'estimation | Méthode, Définition | Source unique, non peer-reviewed, contient des contenus promotionnels |

## Voir aussi

- [Probabilités et Cotes](../01_Fondamentaux/probabilites-et-cotes.md)
- [Calcul Edge et EV](calcul-edge-ev.md)
- [Correction de la marge](correction-marge.md)
- [Calibration des estimations](calibration.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version (draft), rédigée à partir de pariezmieux.com/methode_statistique.html
- Formules Poisson et Elo : standards mathématiques académiques, non issues de la source pariezmieux
