---
schema: rag-football-v1
id: 03-marches/marche_dnb
title: Marché Draw No Bet (DNB — Mise remboursée si nul)
summary: Pari qui annule la possibilité du match nul : si le match est nul, la mise est intégralement remboursée. Cotes plus basses que le 1N2 mais risque réduit. Intéressant pour les matchs indécis et en combiné.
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
aliases: [draw-no-bet, DNB, mise-remboursée-si-nul, DN0]
tags: [marché, dnb, draw-no-bet, risque]
source_refs:
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
  - https://www.pariezmieux.com/methode_statistique.html
  - https://www.pariezmieux.com/handicaps-asiatiques.html
dependencies: []
related:
  - 03-marches/marche_1n2
  - 03-marches/handicaps_asiatiques
  - 03-marches/match_nul
contradictions: []
---

# Marché Draw No Bet (DNB)

## Définition

Le Draw No Bet (DNB, aussi appelé « mise remboursée en cas de match nul » ou « face-à-face hors match nul ») est un pari qui consiste à annuler la possibilité d'un match nul : si le résultat est un nul, la mise est intégralement remboursée. La cote est plus basse qu'en 1N2 car le bookmaker répercute la baisse du risque.

Équivalent au **Handicap Asiatique 0 (AH 0)**.

---

## Règles

Exemple : Toulouse DNB @ 2,42, mise 10€.
- Toulouse gagne → gain = 10 × 2,42 = 24,20€
- Match nul → remboursement = 0€ (gains/pertes)
- Toulouse perd → perte = -10€

---

## Quand l'utiliser

### Match indécis avec léger avantage

Deux équipes assez proches en niveau, mais plusieurs indices laissent penser qu'une des deux pourrait s'imposer en cas de circonstances favorables. Le DNB permet de prendre position sans risque sur le match nul.

### En combiné

Le DNB est un excellent pari pour les combinés. Si le match se termine par un nul, ce pari est payé à une cote de **1,00 dans le combiné** (il ne fait pas perdre le combiné, il est neutralisé). Cela permet d'augmenter la cote finale tout en minimisant les risques.

Exemple d'application dans le cas Chelsea/Manchester United (analyse pariezmieux.com) : Chelsea DNB (ou handicap +1) recommandé avec mise principale de 3U, car l'analyse contredisait les cotes (Manchester favori à 1,90 alors que l'analyse donnait avantage Chelsea).

---

## Relation avec la méthode statistique

La même formule s'applique : `cote_min = 1 / probabilité_estimée`.

Cependant, la probabilité à estimer est celle de la victoire seule (le nul étant neutralisé). Si on estime P_victoire = 45% et P_nul = 25%, la cote DNB minimum est 1/0,45 = 2,22.

---

## Avantages et inconvénients

| Avantages | Inconvénients |
|-----------|--------------|
| Risque réduit (nul = remboursé) | Cotes plus basses que le 1N2 |
| Idéal en combiné (cote 1 si nul) | Pas de gain si match nul |
| Simple à comprendre | Moins rentable si l'équipe gagne souvent |
| Correspond au AH 0 | |

---

## Formules

- `cote_dnb = (cote_1n2 × (1 − probabilité_nul)) / (1 − probabilité_nul × cote_1n2)` — approximation
- `gain_brut = mise × cote_dnb` si victoire
- `gain = 0` (remboursement) si match nul
