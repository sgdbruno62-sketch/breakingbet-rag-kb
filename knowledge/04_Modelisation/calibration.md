---
schema: rag-football-v1
id: 04-modelisation/calibration
title: Calibration des estimations de probabilité
summary: Méthode de calibration pour évaluer et améliorer la justesse des probabilités estimées. Comparaison entre probabilités prédites et fréquences observées, fiabilité par tranche, recalibration des estimations.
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
  - calibration
  - fiabilite
  - backtest
  - probabilites
  - estimation
  - justesse
source_refs:
  - SRC-PARIEZMIEUX-FIABILITE
dependencies:
  - 04-modelisation/estimation-probabilites
  - 04-modelisation/niveau-confiance
related:
  - 04-modelisation/calcul-edge-ev
  - 04-modelisation/correction-marge
contradictions:
  - Recalibration heuristique non validée empiriquement ; méthodes plus rigoureuses existent (Platt scaling, régression isotonique)
---

# Calibration des estimations de probabilité

## Objectif

Définir une méthode de calibration permettant de vérifier et d'améliorer la justesse des estimations de probabilité : un pronostic annoncé avec une probabilité $P$ doit se réaliser avec une fréquence $f \approx P$ sur un échantillon suffisant. La calibration mesure l'écart entre les probabilités prédites et les fréquences observées.

## Définition

La **calibration** est le processus par lequel on évalue la qualité des estimations de probabilité d'un modèle ou d'un parieur. Une estimation est dite **bien calibrée** si, parmi tous les événements auxquels on a attribué une probabilité de $X~\%$, environ $X~\%$ se sont effectivement réalisés.

**Exemple :** si un parieur annonce « 70 % de chances » sur 100 matchs, une bonne calibration signifie qu'environ 70 de ces matchs ont vu l'événement se réaliser.

La calibration est distincte de la **discrimination** (capacité à séparer les événements qui se réaliseront de ceux qui ne se réaliseront pas).

## Périmètre

### Inclus

- Définition de la calibration et de la fiabilité
- Méthode de vérification par tranches de probabilité
- Tableau de calibration (probabilité annoncée vs fréquence observée)
- Détection des biais de calibration (sur-estimation, sous-estimation)
- Recalibration heuristique

### Exclu

- Métriques avancées de scoring (Brier score, log-loss)
- Courbes de calibration et diagrammes de fiabilité
- Backtest automatisé sur base de données historiques
- Calibration de modèles de machine learning

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Probabilités estimées | Liste des $P_{estimée}$ pour chaque pronostic émis | Décimal, $0 < P < 1$ | Journal de paris personnel | Oui |
| Résultats observés | Issue réelle de chaque événement pronostiqué | Binaire (1 = gagné, 0 = perdu) | Résultats officiels | Oui |
| Nombre de pronostics | Taille de l'échantillon pour chaque tranche | Entier, $n \geq 1$ | Journal de paris | Oui |

## Méthode

### Procédure de calibration

1. **Collecter** l'historique des pronostics avec leurs probabilités estimées et leurs résultats
2. **Regrouper** les pronostics par tranches de probabilité (ex. : 0-10 %, 10-20 %, ..., 90-100 %)
3. **Calculer** pour chaque tranche la fréquence observée de succès
4. **Comparer** la probabilité moyenne estimée avec la fréquence observée
5. **Identifier** les biais systématiques (sur-estimation ou sous-estimation)
6. **Recalibrer** les estimations futures en corrigeant les biais identifiés

### Seuil minimal d'échantillon

La calibration n'est fiable que si chaque tranche contient un nombre suffisant de pronostics. En dessous de 10 pronostics par tranche, la fréquence observée est trop volatile pour être interprétée.

D'après pariezmieux.com, l'historique des résultats passés du parieur dans une ligue donnée est essentiel pour évaluer la fiabilité.

## Formules

### Fréquence observée par tranche

```
f_t = N_succès_t / N_total_t
```

**Variables :**
- $f_t$ : fréquence observée dans la tranche $t$ (décimal, $0 \leq f_t \leq 1$)
- $N_{succès_t}$ : nombre de pronostics gagnés dans la tranche $t$
- $N_{total_t}$ : nombre total de pronostics dans la tranche $t$

**Unité :** décimale ou pourcentage

**Domaine de validité :**
- $N_{total_t} \geq 10$ pour une interprétation fiable
- Si $N_{total_t} < 10$, la fréquence est indicative mais non fiable

### Probabilité moyenne estimée par tranche

```
P̄_t = (1 / N_total_t) × Σ P_i
```

Où $P_i$ sont les probabilités estimées des pronostics de la tranche $t$.

### Écart de calibration

```
Δ_t = f_t - P̄_t
```

**Interprétation :**
- $\Delta_t > 0$ : sous-estimation (les événements se réalisent plus souvent que prévu)
- $\Delta_t < 0$ : sur-estimation (les événements se réalisent moins souvent que prévu)
- $\Delta_t \approx 0$ : bonne calibration

### Erreur absolue moyenne de calibration

```
MAE = (1 / T) × Σ(t=1 à T) |f_t - P̄_t|
```

**Variables :**
- $MAE$ : Mean Absolute Error de calibration
- $T$ : nombre de tranches
- Plus $MAE$ est proche de 0, meilleure est la calibration

### Recalibration heuristique

Si un biais systématique est détecté, appliquer une correction avant utilisation :

```
P_recalibrée = P_estimée + α × Δ
```

Où :
- $P_{recalibrée}$ : probabilité après correction
- $\alpha$ : facteur d'atténuation ($0 < \alpha \leq 1$, typiquement 0,5 par prudence)
- $\Delta$ : écart moyen historique ($f - \bar{P}$) pour la tranche correspondante

**Exemple :** si historiquement on sur-estime de 5 points les probabilités autour de 60 %, et qu'on utilise $\alpha = 0{,}5$ :
- $P_{brute} = 65~\% \Rightarrow P_{recalibrée} = 65 + 0{,}5 \times (-5) = 62{,}5~\%$

### Tableau de calibration (format standard)

| Tranche de P estimée | Nombre de pronostics | P moyenne estimée | Fréquence observée | Écart ($\Delta$) | Interprétation |
|---|---|---|---|---|---|
| 0-10 % | $n$ | $\bar{P}$ | $f$ | $\Delta$ | sous/sur/bonne |
| 10-20 % | ... | ... | ... | ... | ... |
| ... | ... | ... | ... | ... | ... |
| 90-100 % | ... | ... | ... | ... | ... |

## Règles de décision

### Acceptation

- La calibration est exploitable si le nombre total de pronostics dépasse 100
- La calibration par tranche est exploitable si chaque tranche contient au moins 10 pronostics
- Un écart $|\Delta_t| < 5$ points est considéré comme une bonne calibration pour la tranche

### Rejet

- Ne pas utiliser la calibration si l'échantillon total est inférieur à 30 pronostics
- Ne pas recalibrer si les écarts ne sont pas systématiques (signes alternés entre tranches)
- Rejeter la recalibration si elle aggrave l'erreur sur un échantillon de validation

### Mise en attente

- Mettre en attente la recalibration si le nombre de pronostics par tranche est insuffisant ($N_{total_t} < 10$)
- Accumuler davantage de données avant d'appliquer une correction
- Mettre en attente si un changement de méthode d'estimation est en cours (les données historiques ne sont plus représentatives)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Contexte :** un parieur a émis 200 pronostics sur une saison de football, en notant sa probabilité estimée et le résultat.

**Données agrégées par tranche :**

| Tranche de P estimée | Nombre | P̄ estimée | Succès | f observée | Δ |
|---|---|---|---|---|---|
| 50-59 % | 45 | 54,2 % | 28 | 62,2 % | +8,0 |
| 60-69 % | 52 | 63,8 % | 36 | 69,2 % | +5,4 |
| 70-79 % | 38 | 74,1 % | 28 | 73,7 % | −0,4 |
| 80-89 % | 25 | 83,5 % | 17 | 68,0 % | −15,5 |
| 90-100 % | 8 | 92,0 % | 6 | 75,0 % | −17,0 |

**Analyse :**
- **Tranches 50-69 %** : sous-estimation systématique (les événements arrivent plus souvent que prévu). Le parieur est trop pessimiste sur ces matchs.
- **Tranche 70-79 %** : bonne calibration (écart de −0,4 points).
- **Tranches 80-100 %** : sur-estimation marquée (les événements arrivent moins souvent que prévu). Le parieur est trop optimiste sur les « certitudes ».
- **Tranche 90-100 %** : échantillon trop faible (8 pronostics), non fiable.

**Recalibration proposée ($\alpha = 0{,}5$) :**
- Pronostics à 55 % → $55 + 0{,}5 \times 8 = 59~\%$
- Pronostics à 85 % → $85 + 0{,}5 \times (-15{,}5) = 77{,}25~\%$

**Résultat :** le parieur doit réduire ses estimations pour les probabilités élevées (biais de sur-confiance) et les augmenter pour les probabilités modérées.
**Limites :** les tranches 80-100 % et 90-100 % ont des échantillons modestes ; la recalibration doit être prudente et réévaluée après 50 nouveaux pronostics.

## Limites

- La calibration nécessite un grand nombre de pronostics pour être fiable (plusieurs centaines)
- La calibration mesure la justesse globale mais pas la discrimination (un modèle peut être bien calibré mais peu discriminant)
- La recalibration heuristique est une approximation ; des méthodes plus rigoureuses existent (régression isotonique, Platt scaling)
- La calibration est spécifique à un parieur/une méthode/une ligue ; elle n'est pas transférable
- Un changement de méthode d'estimation invalide la calibration historique
- La calibration ne corrige pas un modèle fondamentalement mauvais

## Erreurs fréquentes

- Confondre calibration (justesse des probabilités) et discrimination (capacité à classer)
- Appliquer une recalibration basée sur un échantillon trop petit
- Utiliser des tranches trop larges (ex. 0-50 % vs 50-100 %) qui masquent les biais
- Ignorer les tranches avec peu de données au lieu de les signaler comme non fiables
- Recalibrer mécaniquement sans vérifier la stabilité du biais dans le temps
- Interpréter un écart de calibration comme une preuve que la méthode ne fonctionne pas (un biais systématique peut être corrigé)

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Définition de la calibration | validated-principle | Standard en théorie des probabilités et scoring | Évaluation de performance |
| Calcul de fréquence par tranche | validated-principle | Standard statistique | Évaluation de performance |
| Recalibration heuristique ($\alpha = 0{,}5$) | hypothesis-to-test | Heuristique simplifiée, non optimale | Correction exploratoire |
| Seuil de 10 pronostics par tranche | hypothesis-to-test | Règle empirique de significativité statistique | Filtre de fiabilité |

## Intégration dans le workflow

1. **Collecte** : enregistrer chaque pronostic avec $P_{estimée}$ et le résultat dans le journal de paris
2. **Évaluation périodique** : tous les 50 à 100 pronostics, produire le tableau de calibration
3. **Détection** : identifier les tranches avec un biais systématique ($|\Delta| > 5$ points sur $n \geq 10$)
4. **Correction** : appliquer une recalibration prudente ($\alpha = 0{,}5$) pour les estimations futures
5. **Validation** : vérifier après 50 nouveaux pronostics que la recalibration améliore effectivement la calibration
6. **Itération** : répéter le cycle à chaque nouvelle vague de pronostics

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-FIABILITE` | Importance de l'historique des résultats passés pour évaluer la fiabilité, lien entre résultats passés et niveau de confiance | Définition, Méthode | Source unique, ne fournit pas de méthode quantitative de calibration |

## Voir aussi

- [Estimation des probabilités](estimation-probabilites.md)
- [Niveau de confiance](niveau-confiance.md)
- [Calcul Edge et EV](calcul-edge-ev.md)
- [Correction de la marge](correction-marge.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version (draft), rédigée à partir de pariezmieux.com/fiabilite-pronostics-bien-levaluer.html
- Méthode de calibration par tranches : standard statistique académique
- Formules de recalibration : heuristiques, non issues de la source
