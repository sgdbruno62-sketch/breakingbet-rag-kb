---
schema: rag-football-v1
id: 07-live/paris-en-direct
title: Paris en direct — Stratégie « parier sur le nul en live »
summary: Stratégie de pari en direct consistant à miser sur le match nul après l'ouverture du score (1-0 ou 0-1), en exploitant la montée de cote consécutive au but. Testée sur 143 paris, ROI de 2,77 %. Basée uniquement sur l'analyse de cotes et le timing, sans analyse sportive préalable.
document_type: experimental-strategy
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
  - live-betting
  - match-nul
  - strategie
  - cotes
  - draw-no-bet
  - football
source_refs:
  - https://www.pariezmieux.com/match-nul-en-live.html
dependencies:
  - 03-marches/match_nul
  - 03-marches/marche_dnb
related:
  - 03-marches/marche_1n2
  - 05-construction-paris/paris_simples
contradictions: []
---

# Paris en direct — Stratégie « parier sur le nul en live »

## Objectif

Décrire la stratégie de pari en direct qui consiste à miser sur le match nul après l'ouverture du score (1-0 ou 0-1), en exploitant la variation des cotes provoquée par le but. Cette fiche documente les critères de sélection des matchs, les seuils de déclenchement et les règles de gestion issues du test mené par l'équipe Pariezmieux.com.

## Définition

Le « pari sur le nul en live » est une stratégie de live-betting appliquée au football. Elle repose sur le principe suivant : lorsque deux équipes de force équivalente s'affrontent, la probabilité d'un match nul est plus élevée que la moyenne (~25 %). Plutôt que de miser en pré-match — où les cotes du nul ne sont pas values (entre 2,95 et 3,20) — le parieur attend l'ouverture du score pour placer son pari au moment où la cote du nul remonte significativement (souvent au-dessus de 3,70).

L'équipe Pariezmieux.com a testé cette stratégie durant 9 mois avec les résultats suivants : 143 paris placés, 3,96 unités de profit, ROI de 2,77 % en mise fixe de 1 unité par pari.

## Périmètre

### Inclus

- Paris en direct sur le marché « Match Nul » (1X2) en football.
- Matchs de football répondant aux critères de sélection définis ci-dessous.
- Paris déclenchés exclusivement après un score de 1-0 ou 0-1.
- Cotes du nul en direct supérieures ou égales à 3,70.

### Exclu

- Paris pré-match sur le match nul.
- Matchs dont le score est encore de 0-0 après la 75ᵉ minute.
- Matchs où l'écart entre les cotes de victoire des deux équipes dépasse 0,2 point.
- Matchs où l'écart entre les cotes Draw No Bet (DNB) dépasse 0,1 point.
- Autres marchés que le 1X2 (pas de Double Chance, pas de handicaps, etc.).
- Autres sports que le football.

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Cote victoire équipe 1 (pré-match) | Cote 1X2 pour la victoire à domicile | Décimal | Bookmaker | Oui |
| Cote victoire équipe 2 (pré-match) | Cote 1X2 pour la victoire à l'extérieur | Décimal | Bookmaker | Oui |
| Cote DNB équipe 1 (pré-match) | Cote Draw No Bet pour l'équipe 1 | Décimal | Bookmaker | Oui |
| Cote DNB équipe 2 (pré-match) | Cote Draw No Bet pour l'équipe 2 | Décimal | Bookmaker | Oui |
| Cote du nul en direct | Cote 1X2 du match nul après ouverture du score | Décimal | Bookmaker (live) | Oui |
| Score en direct | Score courant du match | Chaîne (ex: « 1-0 ») | Bookmaker (live) | Oui |
| Minute du premier but | Minute à laquelle le premier but a été inscrit | Entier (minutes) | Bookmaker (live) | Oui |
| Statistiques de domination (optionnel) | Tirs cadrés, possession, attaques dangereuses | Pourcentages, entiers | Bookmaker ou Statisticsports | Non |

## Méthode

1. **Sélection pré-match** : identifier les matchs dont les cotes de victoire des deux équipes sont quasi égales (écart maximal de 0,2 point) et dont les cotes Draw No Bet sont quasi égales (écart maximal de 0,1 point).

2. **Surveillance en direct** : attendre l'ouverture du score (1-0 ou 0-1). Ne pas intervenir tant que le score est de 0-0.

3. **Déclenchement** : dès qu'un but est inscrit, consulter la cote du nul en direct. Si elle est supérieure ou égale à 3,70, le pari est éligible.

4. **Élimination temporelle** : si le score est toujours de 0-0 à la 75ᵉ minute, abandonner le match, même en cas de but ultérieur.

5. **Filtrage par domination (optionnel)** : si les statistiques de domination montrent que l'équipe qui mène au score domine très nettement l'équipe menée, le match peut être écarté pour renforcer la sélectivité.

6. **Placement du pari** : miser 1 unité en mise fixe sur le match nul.

## Formules

Non applicable à cette fiche.

> La stratégie ne comporte pas de formule mathématique propre. Elle repose sur une heuristique de comparaison de cotes et de seuils temporels. Le calcul du ROI mentionné (2,77 %) est un simple ratio profit / mise totale, sans modélisation probabiliste sous-jacente documentée sur la page source.

## Règles de décision

### Acceptation

- Le match satisfait les deux critères de sélection pré-match (écart cotes victoire ≤ 0,2 pt ET écart cotes DNB ≤ 0,1 pt).
- Un but a été inscrit (score 1-0 ou 0-1) avant la 75ᵉ minute.
- La cote du nul en direct après le but est ≥ 3,70.

### Rejet

- Le score est toujours de 0-0 après la 75ᵉ minute (même si un but survient ensuite).
- La cote du nul en direct après le but est < 3,70.
- Les cotes de victoire pré-match présentent un écart > 0,2 point.
- Les cotes DNB pré-match présentent un écart > 0,1 point.
- (Optionnel) Les statistiques de domination montrent une supériorité écrasante de l'équipe qui mène.

### Mise en attente

- Le match satisfait les critères de sélection pré-match mais le score est encore de 0-0 : surveillance continue jusqu'à la 75ᵉ minute.
- Un but est inscrit mais la cote du nul tarde à se stabiliser : attendre la stabilisation de la cote (quelques secondes après le but) avant de décider.

## Exemple pédagogique

> Exemple pédagogique (issu de la source Pariezmieux.com).

**Match** : Sampdoria vs Spezia (Serie A italienne).

**Entrées pré-match** :
- Cotes 1X2 : victoire Sampdoria ~2,90 / nul ~3,10 / victoire Spezia ~2,85 → écart cotes victoire = 0,05 pt ✅
- Cotes DNB : Sampdoria 1,91 / Spezia 1,95 → écart = 0,04 pt ✅

**Déroulement en direct** :
- 15ᵉ minute : Spezia ouvre le score (0-1).
- Juste après le but, la cote du nul passe de 3,10 (pré-match) à 4,05.

**Décision** :
- Score 0-1 avant la 75ᵉ minute ✅
- Cote du nul = 4,05 ≥ 3,70 ✅
- Pari placé : 1 unité sur le match nul à 4,05.

**Résultat** : score final 2-2. Pari gagnant.

**Interprétation** : l'ouverture du score par Spezia a fait grimper la cote du nul de 3,10 à 4,05, offrant une value absente en pré-match. Le match s'est conclu sur un nul, validant l'hypothèse que deux équipes de force équivalente ont une probabilité de nul supérieure à la moyenne.

**Limites** : cet exemple est un cas favorable. Tous les matchs sélectionnés ne se terminent pas par un nul. Le ROI global de 2,77 % montre que la stratégie dégage un profit modeste sur un grand nombre de paris, avec une variance significative.

## Limites

- La stratégie repose sur l'hypothèse que les bookmakers commettent des erreurs de cotation significatives après l'ouverture du score. Cette hypothèse n'est pas vérifiée indépendamment.
- Le test (143 paris, ROI 2,77 %) constitue un échantillon modeste. La profitabilité à long terme n'est pas démontrée statistiquement.
- Les critères de seuil (cote ≥ 3,70, élimination à la 75ᵉ minute) sont des choix arbitraires de l'équipe Pariezmieux.com, possiblement trop contraignants selon leurs propres dires.
- La stratégie ne tient pas compte de la qualité des équipes, des absences, de la météo ou d'autres facteurs contextuels.
- Elle dépend de la disponibilité des cotes Draw No Bet et de la réactivité du parieur en direct.

## Erreurs fréquentes

- **Miser avant l'ouverture du score** : placer un pari sur le nul alors que le score est encore de 0-0 revient à prendre une cote sans value (proche de la cote pré-match entre 2,95 et 3,20).
- **Ignorer le seuil minimal de cote (3,70)** : certains matchs voient leur cote du nul rester anormalement basse malgré le but, en raison d'un afflux de mises des parieurs sur cette éventualité. L'équipe Pariezmieux.com a rencontré ce cas 5 fois durant son test.
- **Parier après la 75ᵉ minute** : le temps de jeu restant est trop faible, l'incertitude devient excessive.
- **Sélectionner des matchs déséquilibrés** : si les cotes de victoire ou de DNB sont trop écartées, la probabilité de nul est insuffisante pour que la stratégie fonctionne.
- **Confondre corrélation et causation** : un match avec des cotes serrées n'implique pas un nul garanti, seulement une probabilité plus élevée.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| La cote du nul monte après l'ouverture du score | hypothesis-to-test | Observation empirique rapportée par la source | Backtest uniquement |
| Les cotes DNB proches indiquent une probabilité de nul élevée | hypothesis-to-test | Heuristique de la source, sans validation statistique indépendante | Backtest uniquement |
| ROI de 2,77 % sur 143 paris | hypothesis-to-test | Test unique sur 9 mois par une seule équipe | Backtest uniquement |
| Seuil de cote minimale à 3,70 | experimental-strategy | Choix arbitraire de l'équipe Pariezmieux.com | Backtest uniquement |
| Élimination des matchs après 75ᵉ minute de 0-0 | experimental-strategy | Choix arbitraire de l'équipe Pariezmieux.com | Backtest uniquement |

## Intégration dans le workflow

Cette fiche est destinée à un usage exploratoire dans le cadre du module « Live » de BreakingBet. Elle ne doit pas alimenter des paris réels sans backtest préalable.

Position dans le workflow BreakingBet :
1. **Collecte** : récupération des cotes pré-match 1X2 et DNB pour les matchs du jour.
2. **Filtrage** : application des critères de sélection (écart cotes victoire ≤ 0,2, écart DNB ≤ 0,1).
3. **Surveillance live** : monitoring des matchs filtrés jusqu'à ouverture du score ou 75ᵉ minute.
4. **Déclenchement** : alerte si conditions réunies (but + cote ≥ 3,70).
5. **Décision** : validation manuelle ou automatisée du pari (1 unité).

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `https://www.pariezmieux.com/match-nul-en-live.html` | Source unique de cette fiche | Toutes | Article non académique, test non répliqué, données brutes non publiées |

## Voir aussi

- [Marché Match Nul](../03_Marches/match_nul.md) — stratégies pré-match et données statistiques sur le match nul.
- [Marché Draw No Bet](../03_Marches/marche_dnb.md) — définition et fonctionnement du DNB.
- [Marché 1N2](../03_Marches/marche_1n2.md) — marché sous-jacent.

## Historique des versions

### 0.1.0 — 2026-07-26

- Rédaction initiale à partir de la page https://www.pariezmieux.com/match-nul-en-live.html.
- Extraction et mise en forme de la stratégie « parier sur le nul en live » selon le modèle canonique.
