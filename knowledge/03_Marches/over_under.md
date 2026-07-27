---
schema: rag-football-v1
id: 03-marches/over_under
title: Marché Over/Under (Plus/Moins de buts)
summary: Pari sur le nombre total de buts marqués dans un match. Stratégies selon le profil du match (fermé, ouvert, grosses cylindrées) et le sport (football, basket, volley). Cotes généralement plus élevées que le 1N2.
lifecycle: draft
document_type: concept
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p1
version: 0.1.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: null
aliases: [plus-moins, over-under, over/under, total buts]
tags: [marché, over-under, buts, football, stratégie]
source_refs:
  - https://www.pariezmieux.com/overunder_et_chance_double.html
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
dependencies: []
related:
  - 03-marches/btts
  - 03-marches/score_exact
contradictions: []
---

# Marché Over/Under (Plus/Moins de buts)

## Définition

Le pari Over/Under consiste à parier sur le nombre total de buts (ou points) marqués par les deux équipes. Pour éviter toute ambiguïté, les bookmakers utilisent des demi-buts (0,5 / 1,5 / 2,5 / 3,5…).

- **Over 2,5 buts** → gagnant si 3 buts ou plus
- **Under 2,5 buts** → gagnant si 0, 1 ou 2 buts
- **Over 3,5 buts** → gagnant si 4 buts ou plus

---

## Stratégies football

### 1. Le match fermé → Under

Se produit quand les deux équipes se concentrent sur la défense, avec des intentions offensives faibles. Cas typiques :

- Équipes de bas de classement qui se rencontrent (objectif : ne pas perdre contre un concurrent direct)
- Matchs de Ligue 2 ou de fin de saison en Ligue 1
- Deux équipes en série de défaites (≥2-3) qui « jouent la peur au ventre » et bloquent le jeu

**Pari conseillé** : Under 1,5 ou Under 2,5 buts. Cotes de 1,75 à 1,90, risque minimisé par rapport au pari sur le nul.

### 2. Les grosses cylindrées → Over

Équipes habituées au haut du classement et aux coupes d'Europe (PSG, Barcelone, Manchester City…) qui affrontent des équipes plus faibles défensivement. Le nombre de buts peut grimper car :

- Les grosses équipes veulent soigner leur goal-average
- Elles peuvent se découvrir et offrir des contres à l'équipe faible

**Pari conseillé** : Over 3,5 buts. Cotes de 2,50 à 3,25, plus rentable que le 1N2 (1,20-1,40) ou le handicap (1,60-1,80).

**Condition** : l'indice de forme (matchs précédents) doit confirmer la bonne dynamique.

### 3. Sports à nombre de points élevés

Sports comme le basket (150+ points), le volley (140+ points), le handball, le water-polo. Quand les équipes sont de niveau équivalent, le match est serré et le nombre de points explose.

**Pari conseillé** : Over. Les bookmakers analysent moins bien ces sports → cotes plus values (« Unibet laisse souvent passer des cotes à 1,80 sur des over au volley »).

---

## Cas particulier : ligne Over/Under 2 buts (nombre entier)

Certains bookmakers proposent une ligne « plus ou moins 2 buts » (sans le ,5). Si le match finit avec exactement 2 buts, tous les paris de cette ligne sont **remboursés**. Cette sécurisation est rentable sur le long terme.

Pariezmieux recommande Winamax pour les Over/Under (cotes les plus hautes) et PMU (meilleures cotes moyennes).

---

## Formules

- Pour un match avec N buts : Over X,5 gagnant si N > X
- Pour un match avec N buts : Under X,5 gagnant si N < X+1
- `gain_brut = mise × cote` (comme tout pari simple)
