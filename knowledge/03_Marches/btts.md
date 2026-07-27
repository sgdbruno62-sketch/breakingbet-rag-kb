---
schema: rag-football-v1
id: 03-marches/btts
title: Marché BTTS (Both Teams To Score — Les 2 équipes marquent)
summary: Pari à 2 issues (OUI/NON) sur le fait que les deux équipes marquent au moins un but. Analyse statistique par championnat, style de jeu et profils offensifs/défensifs.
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
aliases: [both-teams-to-score, les-2-equipes-marquent, BTTS]
tags: [marché, btts, buts, statistiques, football]
source_refs:
  - https://www.pariezmieux.com/les-2-equipes-marquent.html
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
dependencies: []
related:
  - 03-marches/over_under
  - 03-marches/score_exact
contradictions: []
---

# Marché BTTS (Both Teams To Score)

## Définition

Pari à 2 issues :
- **OUI** : les deux équipes marquent au moins un but → gagnant
- **NON** : une seule ou aucune équipe ne marque → gagnant

Dans l'absolu théorique, 1 chance sur 2 de gagner. En réalité, les probabilités sont différentes et dépendent fortement des équipes.

---

## Données statistiques (9430 matchs, 5 saisons, 5 grands championnats)

| Championnat | % matchs où les 2 éqs marquent |
|-------------|-------------------------------|
| Ligue 1 | 48,4% |
| Premier League | 50,4% |
| Liga | 50,4% |
| Serie A | 53,2% |
| Bundesliga | 54,6% |

- **Moyenne** : 51,4% des matchs → cote de référence = 1,94 pour le OUI
- **NON** : 48,6% des matchs → cote de référence = 2,06

La Bundesliga est le championnat le plus propice au OUI (54,6%).

---

## Critères d'analyse

### Style de jeu des équipes

Questions à se poser pour chaque équipe :
1. Jeu fermé basé sur la défense ou jeu ouvert porté sur l'attaque ?
2. Bonne défense ou bonne attaque ?
3. Capable de « bétonner » une fois le score acquis ?
4. Joue-t-elle repliée en défense pour placer des contres ?

### Statistiques de nombre de buts

Comparer les valeurs de chaque équipe à la moyenne de la ligue :
- Nombre de buts marqués par match
- Nombre de buts concédés par match
- % de matchs où les 2 équipes ont marqué

Exemple (Nice/Rennes) : 53% et 59% de BTTS, buts marqués+concédés = 2,56 et 2,78 → scénario de match plutôt ouvert.

---

## Stratégie OUI

Pour 2 équipes pratiquant un football ouvert, porté sur l'attaque, peu axé sur le jeu défensif.

**Attention** : Vérifier les compositions. Si des attaquants/buteurs sont absents (blessure, suspension), le rendement offensif baisse et l'équipe peut adopter un style plus prudent → s'abstenir.

---

## Stratégie NON

Moins intuitive mais tout aussi valable. Sélectionner des équipes plus fortes que la moyenne défensivement.

Exemple (Amiens/Montpellier) :
- Potentiel offensif faible : 0,80 et 0,85 buts marqués/match
- Montpellier solide défensivement : 0,65 but encaissé/match
- Conclusion : profil propice au NON

**Attention** : Vérifier l'absence de défenseurs importants (suspendus/blessés).

---

## Note : impact du huis clos

Le huis clos diminue le nombre de buts marqués → à prendre en compte dans l'analyse (source : pariezmieux.com).

---

## Formules

- Cote référence OUI : `1 / 0,514 ≈ 1,94`
- Cote référence NON : `1 / 0,486 ≈ 2,06`
- `gain_brut = mise × cote`
