---
schema: rag-football-v1
id: 03-marches/handicaps_asiatiques
title: Marché Handicaps Asiatiques (AH)
summary: Paris qui annulent la possibilité du match nul via des quarts de buts (0, ±0,25, ±0,5, ±0,75). Permettent de détecter les values sur le Moneyline. Très peu de bookmakers français les proposent (VBet).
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
aliases: [AH, asian handicap, handicap asiatique]
tags: [marché, handicap-asiatique, AH, value, cote]
source_refs:
  - https://www.pariezmieux.com/handicaps-asiatiques.html
dependencies: []
related:
  - 03-marches/handicaps_europeens
  - 03-marches/marche_dnb
  - 03-marches/marche_1n2
contradictions: []
---

# Marché Handicaps Asiatiques (AH)

## Définition

Les handicaps asiatiques sont les paris qui attirent le plus de mises dans le monde (particulièrement en Asie). Leur particularité : ils annulent la possibilité du match nul grâce à des quarts de buts. Très peu de bookmakers français les proposent (VBet uniquement sur le marché français selon pariezmieux.com).

---

## Les lignes de handicap

### Handicap 0 (AH 0)

Équivalent au **Draw No Bet** (DNB) ou mise remboursée si nul.
- Équipe A +0 : pari gagnant si A gagne, remboursé si nul, perdant si A perd
- Cotes proches de 2 (ex : 1,92 / 2,00)

### Handicap ±0,5

- **Équipe -0,5** : doit obligatoirement gagner → pari gagnant
- **Équipe +0,5** : gagne ou fait nul → pari gagnant

Exemple : Monaco -0,5 @ 1,884, mise 549,10€.
- Si Monaco gagne → profit = +485,93€
- Si nul ou défaite de Monaco → perte = -549,10€

### Handicap ±0,25 (noté aussi 0, ±0,5)

Ligne intermédiaire entre 0 et ±0,5. Équivaut à placer **la moitié de la mise sur AH 0 et l'autre moitié sur AH ±0,5**.

Exemple : Rodez +0,25 @ 2,01, mise 300€.
- Victoire de Cholet → perte intégrale : -300€
- Match nul → moitié gagnée : profit = (300 × 1,01) / 2 = +151,50€
- Victoire de Rodez → gain intégral : profit = 300 × 1,01 = +303€

### Handicap ±0,75 (noté aussi ±0,5, 1)

Ligne intermédiaire entre ±0,5 et ±1. Moitié sur ±0,5, moitié sur ±1.

Exemple : Angers -0,75 @ 2,06, mise 150€.
- Angers gagne par ≥2 buts d'écart → gain intégral : +159€
- Angers gagne par 1 but d'écart → moitié gagnée : +79,50€
- Nul ou défaite d'Angers → perte intégrale : -150€

### Handicap ±1, ±2, ±3… (nombres entiers)

- Équipe -1 : doit gagner par ≥2 buts d'écart pour gain ; victoire par 1 but → **remboursé** ; nul ou défaite → perdu
- Équipe +1 : nul ou victoire → gain ; défaite par 1 but → **remboursé** ; défaite par ≥2 buts → perdu

Exemple : Las Palmas +1 @ 2,123, mise 100€.
- Valence gagne par ≥2 buts → perte : -100€
- Valence gagne par 1 but → remboursé : +0€
- Nul ou victoire Las Palmas → gain : +112,30€

---

## Ligne principale (Main Line)

La ligne principale est celle dont les cotes s'approchent le plus de 2 (entre 1,80 et 2,15). Le mode « Asian View » des bookmakers la fait apparaître en première position.

---

## Correspondance AH → Moneyline (ML)

| Ligne principale | Cote ML éq 1 | Cote ML éq 2 |
|-----------------|-------------|-------------|
| AH 0 | 2,50–3,10 | 2,50–3,10 |
| ±0,25 | 2,10–2,50 | 3,10–3,80 |
| ±0,5 | 1,80–2,10 | 3,80–4,60 |
| ±0,75 | 1,60–1,80 | 4,60–6,20 |
| ±1 | 1,45–1,60 | 6,20–9,20 |

Ce tableau permet de détecter des cotes Moneyline anormales (values potentielles). Ne permet pas de détecter des values sur le match nul (le AH annule cette possibilité).

---

## Application : raisonner en écart de buts

Convertir la cote Moneyline en écart de buts via le AH rend la value plus concrète. Exemple : si l'analyse pré-match indique que Monaco devrait gagner par 2 buts d'écart alors que la ligne principale est ±0,5, la cote ML de Monaco @ 1,80 est une value.

---

## Formules clés

- AH ±0,25 : `gain = (mise/2 × cote_ah0) + (mise/2 × cote_ah0,5)`
- AH ±0,75 : `gain = (mise/2 × cote_ah0,5) + (mise/2 × cote_ah1)`
- AH entier : remboursement si résultat = pile le handicap
