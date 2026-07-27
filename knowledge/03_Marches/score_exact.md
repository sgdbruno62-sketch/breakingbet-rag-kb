---
schema: rag-football-v1
id: 03-marches/score_exact
title: Marché Score Exact
summary: Pari sur le score exact d'un match. Stratégie spécifique sur le score 1-1 exploitant une faille dans la cotation des bookmakers. ROI de 4,51% obtenu par l'équipe pariezmieux.com sur 167 paris.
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
aliases: [correct-score, score-final]
tags: [marché, score-exact, 1-1, stratégie, value, live-betting]
source_refs:
  - https://www.pariezmieux.com/score-exact-1-1.html
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 03-marches/match_nul
  - 03-marches/handicaps_asiatiques
  - 03-marches/over_under
contradictions: []
---

# Marché Score Exact

## Définition

Pari consistant à trouver le score exact d'une rencontre à la fin du temps réglementaire (ou à la mi-temps). Pari très difficile à pronostiquer → cotes élevées. Les bookmakers ont également des difficultés à établir de bonnes cotes → errors de cotation exploitables.

---

## Stratégie Score Exact 1-1

### Bilan de l'équipe pariezmieux.com

- **167 paris**, **ROI de 4,51%** en mise fixe de 1U
- Stratégie complémentaire au betting classique, applicable de manière quasi-automatisée
- Ne nécessite aucune connaissance ou info sur les matchs → stratégie « automatisée »

### Théorie

Le modèle de cotation des bookmakers présente une **faille sur le score exact 1-1** dans certaines conditions. Les bookmakers analysent mal deux facteurs : le temps restant à jouer et l'ouverture ou non du score.

### Détection des matchs éligibles

Critères via les handicaps asiatiques (même sans bookmaker AH, seule la connaissance des cotes est nécessaire) :

1. **Ligne principale de handicap = AH 0** (cotes DNB quasi équiprobables, typiquement 1,90–1,90)
2. **Ligne principale d'over/under = 2 buts** (cotes équiprobables, typiquement 1,90–1,90)

→ Les bookmakers prédisent implicitement un match nul avec 2 buts inscrits → le 1-1 est l'unique score couvrant ces deux hypothèses.

### Données de référence

- Le score 1-1 est le plus fréquent dans les championnats européens : **13% des matchs** (devant 1-0 à 11%)
- Cote de value théorique générale : `1 / 0,13 ≈ 7,69`
- Sur 460 matchs répondant aux critères ci-dessus (2 ans d'observation) : 68 se sont terminés 1-1 (**14,8%**)
- **Cote de value théorique spécifique : `1 / 0,148 ≈ 6,67`**

En pré-match, les bookmakers français proposent 5,50–6,00 → pas encore value. Il faut attendre le live.

### Deux moments pour entrer

#### 1. Score 0-0 à la mi-temps

La cote du 1-1 grimpe progressivement :
- 30ème minute (0-0) : ~6,50
- Mi-temps (0-0) : **7,00–7,50 → value (cote > 6,67)**

Moment idéal car le jeu est arrêté, le pari est accepté automatiquement.

#### 2. Score 1-0 ou 0-1 après la 70ème minute

Après ouverture du score, la cote baisse (3,50–4,50). Si le score n'évolue pas, après la 70ème minute la cote remonte autour de 7,00 → à nouveau value.

Si 0-2 ou 2-0 → stratégie caduque.

### Exemple : Caen/Nice

- Critères d'équiprobabilité OK
- Cote pré-match 1-1 : 5,50 (pas value)
- Mi-temps 0-0 → cote 1-1 = 7,50 (value > 6,67) → pari placé
- Caen marque 52' → cote redescend
- 75'–81' : cote remonte à 7,50 → 2ème fenêtre de value
- Nice égalise 81' → pari gagnant

---

## Intérêt de Betfair

Betfair (betting exchange, interdit en France mais accessible à l'étranger) permet de bloquer une cote souhaitée (ex : 7,50) en « in-running » : le pari reste proposé pendant le match et est « matché » automatiquement au bon moment.

---

## Résumé de la méthode

1. Repérer les matchs avec DNB équiprobables (~1,90/1,90) et O/U 2 équiprobable
2. Attendre la mi-temps avec 0-0 → parier 1-1 si cote > 6,67
3. OU attendre 1-0/0-1, puis la 70ème minute → parier 1-1 si cote > 6,67
4. Mise fixe (1U), pas de montante

---

## Formules

- Cote value 1-1 générale : `1 / 0,13 ≈ 7,69`
- Cote value 1-1 spécifique (matchs éligibles) : `1 / 0,148 ≈ 6,67`
- Condition d'entrée : `cote_1_1_live > 6,67`
- `gain_brut = mise × cote_1_1`
- `ROI = (profit_total / mise_totale) × 100`
