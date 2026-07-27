---
schema: rag-football-v1
id: 03-marches/match_nul
title: Marché Match Nul
summary: Pari sur le résultat nul d'un match. Stratégie pré-match (profils de matchs) et stratégie live (« parier sur le nul en live » après ouverture du score). ROI de 2,77% testé sur 143 paris par l'équipe pariezmieux.com.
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
aliases: [draw, nul, match-nul]
tags: [marché, match-nul, live-betting, stratégie, statistiques]
source_refs:
  - https://www.pariezmieux.com/match-nul-en-live.html
  - https://www.pariezmieux.com/match_nul.html
dependencies: []
related:
  - 03-marches/marche_1n2
  - 03-marches/marche_dnb
  - 03-marches/score_exact
contradictions: []
---

# Marché Match Nul

## Données statistiques (9430 matchs, 5 saisons, 5 grands championnats)

| Championnat | % moyen de nul |
|-------------|----------------|
| Ligue 1 | 26,1% |
| Premier League | 23,8% |
| Liga | 24,6% |
| Serie A | 25,6% |
| Bundesliga | 25,1% |

- **Moyenne** : 25,1% des matchs → **cote de value théorique = 1 / 0,251 ≈ 3,98**
- En théorie 1N2 donne 1/3 (33%) de nuls, mais la réalité est plus basse (~25%)
- Les bookmakers augmentent « artificiellement » les cotes du nul car les parieurs négligent cette option

PMU et Netbet sont recommandés par pariezmieux.com pour les meilleures cotes sur le match nul.

---

## Stratégie pré-match : profils de matchs à nul

### Matchs à faible motivation

Fin de saison, équipes dans le « ventre mou » du classement : maintien assuré, top 4 impossible. Peu de pression, aucune équipe ne cherche à se faire violence. Matchs nuls très fréquents.

### Matchs amicaux internationaux

Enjeu faible. Joueurs déjà très sollicités en club, s'économisent pour éviter les blessures. Jouer pour ne pas perdre devient la seule ambition.

### Matchs à vocation défensive

Deux équipes qui pratiquent la contre-attaque et jouent regroupées en défense (ex : Auxerre, Reims). Utiliser les statistiques de Datafoot pour déterminer le style de jeu.

---

## Stratégie live : « Parier sur le nul en live »

### Principe

25% des matchs de foot se terminent par un nul (cote 4,00). Pour les matchs spécifiques, la probabilité du nul augmente. L'idée : sélectionner ces matchs puis placer un pari en live sur le nul **quand le score est 1-0 ou 0-1**.

L'ouverture du score perturbe la cotation et crée des erreurs → la cote du nul monte → value.

### Bilan de l'équipe pariezmieux.com (9 mois de test)

- **143 paris**, profit de **3,96U**, **ROI de 2,77%** en mise fixe de 1U
- Aucune analyse sportive nécessaire, uniquement analyse de cotes et du moment opportun

### Sélection des matchs (pré-match)

Critères obligatoires :
1. Cotes de victoire éq1 et éq2 très proches → **écart maximal de 0,2 pt** (ex : 3,00 / 2,90)
2. Cotes du DNB (remboursé si nul) quasi égales → **écart maximal de 0,1 pt** (ex : 1,85 / 1,85)

Les cotes pré-match du nul sont généralement entre 2,95 et 3,20 pour ces matchs → pas encore values.

### Déclenchement (live)

- Attendre l'ouverture du score (1-0 ou 0-1)
- La cote du nul grimpe : 3,80–4,10 si but avant 55', 4,50–5,00 si but après 55'
- **Cote minimale requise : 3,70** (seuil fixé par l'équipe)
- **Éliminer les matchs toujours à 0-0 après la 75ème minute** (même si un but est marqué ensuite)

### Option : statistiques de domination

Utiliser les stats de domination fournies par les bookmakers (tirs, possession, attaques dangereuses). Éliminer les matchs où l'équipe menant au score a des statistiques très nettement supérieures.

### Exemple : Sampdoria/Spezia

- Cotes DNB pré-match : 1,91 / 1,95 → critères OK
- Cote du nul pré-match : 3,10 → pas value
- Spezia ouvre le score à la 15' → cote du nul monte à 4,05 → pari à 1U
- Score final : 2-2 → pari gagnant

---

## En live : autres signaux

- **Équipe trop sûre d'elle** : mène 1-0, joue repliée, laisse des espaces → risque d'égalisation
- **Équipe dominatrice qui manque de tuer le match** : nombreuses occasions manquées, frustration, défense qui se découvre → contre assassin

---

## Formules

- Cote référence nul : `1 / 0,251 ≈ 3,98`
- En live après but : `cote_nul_live > 3,70` pour entrer
- `gain_brut = mise × cote_nul_live`
