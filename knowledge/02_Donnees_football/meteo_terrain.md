---
schema: rag-football-v1
id: 02-donnees/meteo-terrain
title: Météo et Terrain
summary: Influence des conditions météo et du type de terrain sur les performances sportives.
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: medium
priority: p1
version: 0.2.0
language: fr
created: 2026-07-25
updated: 2026-07-26
last_verified: null
aliases: []
tags:
  - meteo
  - terrain
  - conditions
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/domicile-exterieur
contradictions: []
---

# Météo et état du terrain

## Objectif

Évaluer l'influence des conditions météorologiques et de l'état du terrain sur les performances sportives, et intégrer ces facteurs dans l'analyse d'un match.

## Définition

> ⚠️ **La source ne couvre pas le sujet météo/terrain pour le football.**

La seule mention relative aux conditions de jeu dans la source concerne le **tennis**, pas le football :

> Attention au tennis le principe de forme actuelle reste valable. Mais la **surface de jeu** (terre battue, gazon, dure…) modifie considérablement les performances des joueurs. Il faut donc suivre ces performances sur la même surface que le tournoi en cours.

## Périmètre

### Inclus

- Principe général : les conditions de jeu modifient les performances (illustré par le tennis)

### Exclu

La source ne traite **aucun** des aspects suivants pour le football :
- Impact de la pluie, du vent, de la neige sur le jeu
- Température et ses effets sur la performance
- État de la pelouse (grasse, sèche, synthétique, dégradée)
- Altitude du stade
- Conditions climatiques extrêmes

## Données nécessaires

*Information non disponible dans la source. Les éléments ci-dessous sont des notes contextuelles, pas du contenu extrait de pariezmieux.com.*

Pour le football, les facteurs météo/terrain pouvant influencer un match incluent généralement :
- Pluie → pelouse glissante, jeu plus lent, favorise les défenses
- Vent fort → perturbe les trajectoires, défavorise le jeu aérien
- Chaleur extrême → pauses hydratation, rythme ralenti
- Pelouse synthétique → rebonds différents, peut désavantager l'équipe visiteuse

Ces informations devront être sourcées depuis d'autres références que pariezmieux.com.

## Méthode

Non applicable à cette fiche.

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Prendre en compte la surface de jeu pour le tennis (terre battue, gazon, dur) en analysant les performances sur la même surface.

### Rejet

- Ne pas extrapoler les observations tennis au football sans source dédiée.

### Mise en attente

- Mettre en attente toute décision basée sur la météo/terrain pour le football tant que des sources complémentaires n'ont pas été intégrées.

## Exemple pédagogique

Non applicable à cette fiche.

## Limites

La source pariezmieux.com ne couvre pas le sujet météo/terrain pour le football. L'intégralité des informations de cette fiche relatives au football provient de notes contextuelles non sourcées et nécessite une validation par des sources externes.

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| La surface de jeu modifie les performances au tennis | hypothesis-to-test | Source unique (pariezmieux.com) | Analyse tennis uniquement |
| Facteurs météo pour le football (pluie, vent, chaleur) | hypothesis-to-test | Non sourcé (notes contextuelles) | Interdit en l'état — sources externes requises |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Méthode statistique | Mention surface de jeu (tennis) | Définition | Ne couvre pas le football ; source unique |

## Voir aussi

- [Avantage Domicile et Extérieur](../02_Donnees_football/domicile_exterieur.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Méthode, Formules, Règles de décision, Exemple pédagogique, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- source_refs déjà présent, conservé
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
