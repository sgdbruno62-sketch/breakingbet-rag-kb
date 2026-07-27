---
schema: rag-football-v1
id: 05-construction-paris/paris-combines
title: Paris Combinés — Stratégies de construction et optimisation
summary: Comment construire des paris combinés (2 à 3 sélections) en privilégiant les petites cotes, le DNB, le chance double et l'over 1.5 buts pour optimiser le rapport risque/rendement.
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
  - pari-combine
  - multiple
  - petites-cotes
  - dnb
  - over-1-5
  - chance-double
source_refs:
  - SRC-PARIEZMIEUX-COMBINES
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 01-fondamentaux/value-betting
related:
  - 03-marches/marche-dnb
  - 03-marches/over-under
  - 06-risque/bankroll
contradictions: []
---

# Paris Combinés — Stratégies de construction et optimisation

## Objectif

Définir les règles de construction des paris combinés (2 à 3 sélections) pour optimiser le rapport risque/rendement en s'appuyant sur les stratégies validées par pariezmieux.com.

## Définition

Un **pari combiné** (ou multiple) consiste à regrouper plusieurs sélections issues de matchs différents au sein d'un seul pari. Les gains sont obtenus en **multipliant les cotes** entre elles :

```
C_combiné = C_1 × C_2 × ... × C_n
```

Toutes les sélections doivent être gagnantes pour que le combiné soit gagnant.

## Périmètre

### Inclus

- Combinés à 2 ou 3 sélections maximum
- Stratégies : petites cotes (~1,30), DNB, chance double, over 1.5 buts
- Matchs de football des championnats du top 5 européen

### Exclu

- Combinés à 4 sélections ou plus (non recommandés par la source)
- Paris système (combinaisons partielles)
- Combinés cross-sports sans analyse dédiée par sport

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Cote de chaque sélection | Cote bookmaker pour chaque match | Nombre décimal > 1 | Bookmaker | Oui |
| Probabilité estimée par sélection | Estimation de la probabilité réelle | Pourcentage (0 à 1) | Analyse sportive | Oui |
| Statistiques offensives/défensives | Buts marqués/encaissés (pour over 1.5) | Nombre moyen par match | Sites stats | Oui (pour over) |
| Compositions probables | Joueurs attendus, absents | Liste nominative | Presse sportive | Oui |
| Enjeu du match | Importance de la rencontre | Qualitatif | Actualité sportive | Oui |

## Méthode

### Stratégie 1 : Deux cotes autour de 1,30

Sélectionner 2 matchs avec des cotes d'environ 1,30. Le combiné atteint une cote totale autour de 1,70-1,80.

- 1,30 × 1,30 = 1,69
- Chaque sélection a une probabilité implicite d'environ 75-80 %
- **Condition** : choisir des matchs du top 5 européen (Bundesliga, Ligue 1, Premier League, Serie A, Liga) où les bookmakers sont les plus compétitifs

> **Effet Long Shot Bias** : les bookmakers ont tendance à surévaluer légèrement les petites cotes sur les matchs très populaires, créant des opportunités de value.

### Stratégie 2 : Combiné avec over 1.5 buts

Insérer un ou plusieurs paris « plus de 1.5 buts » (over 1.5) dans le combiné.

- Cotes over 1.5 typiques : 1,15 à 1,30
- En simple peu rentable, mais l'effet multiplicatif du combiné améliore le rendement
- **Critères de sélection** :
  1. Analyser les statistiques de buts marqués/encaissés des deux équipes
  2. Évaluer le scénario probable du match (compositions, enjeu, calendrier)
  3. Éviter les matchs de maintien où la prudence domine

### Stratégie 3 : Combiné avec Draw No Bet (DNB)

Insérer un DNB (mise remboursée si nul) dans le combiné.

- Si le match se solde par un nul, la cote de cette sélection devient 1 (le reste du combiné reste actif)
- Cotes DNB idéales : 1,15 à 1,30 (correspondant à des cotes victoire sèche de 1,70 à 2,00)
- **Probabilité de perte** ≈ 1 / cote_victoire_adverse

> Exemple : Caen/Marseille, cotes : Caen 4,90 / Nul 3,25 / Marseille 1,85. Marseille DNB = 1,25. Probabilité de perte ≈ 1/4,90 ≈ 20 %.

### Stratégie 4 : Combiné avec chance double

Utiliser le chance double (2 issues sur 3 gagnantes) pour sécuriser le combiné.

- Cotes chance double cibles : 1,20 à 1,40
- Privilégier les équipes mieux classées avec de bons résultats à l'extérieur
- Le rendement est obtenu par l'effet multiplicatif, la sécurité par le marché

## Formules

```
C_combiné = C_1 × C_2 × ... × C_n
Probabilité_combiné = P_1 × P_2 × ... × P_n (indépendance supposée)
Rendement = (C_combiné - 1) × 100 (%)
```

## Règles de décision

### Acceptation

- Maximum 3 sélections
- Chaque sélection individuelle présente une value (C_book > C_seuil)
- Matchs issus de championnats du top 5 européen
- Cotes individuelles comprises entre 1,15 et 1,40 pour les stratégies DNB/chance double/over 1.5

### Rejet

- 4 sélections ou plus
- Au moins une sélection sans value démontrable
- Matchs de championnats secondaires à faible visibilité
- Cotes inférieures à 1,10 (marge bookmaker trop élevée)

### Mise en attente

- Incertitude sur les compositions d'équipe
- Doute sur l'enjeu réel du match (équipe déjà qualifiée ou sans objectif)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Stratégie 1 — Deux cotes autour de 1,30** :

| Sélection | Match | Cote |
|---|---|---|
| 1 | PSG gagne contre Nantes | 1,28 |
| 2 | Bayern Munich gagne contre Augsburg | 1,32 |

**Calcul** : C_combiné = 1,28 × 1,32 = 1,69

**Interprétation** : Avec une mise de 50 €, gain potentiel = 84,50 € (profit net = 34,50 €). Les deux équipes sont largement favorites, évoluant à domicile dans des championnats majeurs.

**Limites** : Une seule surprise (match nul du PSG ou du Bayern) suffit à faire perdre l'intégralité du combiné. La multiplication des probabilités de gain (0,78 × 0,76 ≈ 59 %) montre que le risque augmente avec chaque sélection ajoutée.

## Limites

- La multiplication des probabilités réduit la probabilité globale de gain
- À partir de 4 sélections, le risque augmente plus vite que le rendement (source : pariezmieux.com)
- Les bookmakers ajustent moins finement les cotes sur les championnats secondaires
- L'hypothèse d'indépendance entre les matchs n'est pas toujours vérifiée (ex : matchs de la même journée avec enjeux liés)

## Erreurs fréquentes

1. **Ajouter trop de sélections** : passer de 3 à 4 sélections augmente le risque de façon disproportionnée.
2. **Mélanger des cotes très basses et très hautes** : une cote à 5,00 dilue la sécurité des petites cotes.
3. **Négliger l'enjeu des matchs** : un favori sans objectif (maintien assuré, qualification acquise) peut sous-performer.
4. **Ignorer le calendrier** : une équipe qui joue tous les 3 jours peut connaître une baisse de régime.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Maximum 3 sélections recommandé | hypothesis-to-test | Source experte pariezmieux.com | Avec prudence |
| Cotes ~1,30 optimales pour combinés | hypothesis-to-test | Source experte, théorie du Long Shot Bias | Avec prudence |
| Priorité top 5 européen | hypothesis-to-test | Logique de marché, non quantifié | Avec prudence |
| DNB en combiné (remboursement si nul) | validated-principle | Mécanique des paris DNB confirmée | Oui |

## Intégration dans le workflow

1. Pour chaque match candidat : appliquer la méthode statistique (paris simples)
2. Sélectionner 2-3 matchs avec value confirmée
3. Vérifier que toutes les cotes sont optimales (multi-bookmakers)
4. Calculer la cote combinée
5. Appliquer le staking management (flat betting ou unités)
6. Ne pas dépasser la mise prévue par le plan de bankroll

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-COMBINES` | Stratégies de combinés, exemples, recommandations | Toutes | Source unique, recommandations empiriques |

## Voir aussi

- [Paris Simples](paris_simples.md)
- [Marché DNB](../03_Marches/marche_dnb.md)
- [Over/Under](../03_Marches/over_under.md)
- [Gestion des mises](../06_Risque/bankroll.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/paris-combines.html.
