---
schema: rag-football-v1
id: 02-donnees/domicile-exterieur
title: Avantage Domicile et Extérieur
summary: Impact du lieu de jeu sur les performances, analyse terrain neutre et huis clos.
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
  - domicile
  - exterieur
  - avantage
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/resultats-forme
  - 02-donnees/contexte-motivation
contradictions: []
---

# Domicile / Extérieur

## Objectif

Évaluer l'impact du lieu de jeu (domicile, extérieur, terrain neutre, huis clos) sur les performances des équipes et ajuster l'analyse en conséquence.

## Définition

> ⚠️ **Note** : La page source ne contient **pas** de section dédiée à l'analyse domicile/extérieur. Les seules mentions pertinentes sont extraites de l'exemple détaillé.

### Terrain neutre

Extrait de l'analyse du match Manchester United / Chelsea (FA Cup, Wembley) :

> Le fait que le match se déroule sur **terrain neutre**, sans spectateurs, **enlève tout avantage** à Manchester United. Sur ce plan les 2 équipes sont à égalité.

### Huis clos / absence de public

> Match à **huis clos** (Covid-19). Le fait que le match se déroule sur terrain neutre, **sans spectateurs**, enlève tout avantage à Manchester United.

## Périmètre

### Inclus

- Identification d'un match sur terrain neutre
- Annulation de l'avantage domicile en cas de huis clos
- Égalité des conditions lorsque le public est absent

### Exclu

- Méthodologie systématique pour pondérer l'avantage domicile
- Statistiques domicile vs extérieur
- Calcul de cotes ajustées selon le lieu
- Analyse de l'impact du public (affluence, ambiance)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Lieu du match | Domicile, extérieur ou terrain neutre | Texte | Calendrier officiel | Oui |
| Présence de public | Huis clos ou public présent | Booléen | Annonces officielles | Oui |

## Méthode

> Le fait que le match se déroule sur terrain neutre, sans spectateurs, enlève tout avantage à [l'équipe théoriquement à domicile]. Sur ce plan les 2 équipes sont à égalité.

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Si le match est à domicile avec public, conserver l'avantage domicile dans l'évaluation.
- Si le match est sur terrain neutre, considérer les équipes à égalité sur le critère du lieu.

### Rejet

Non applicable à cette fiche.

### Mise en attente

- Si l'information sur la présence ou l'absence de public n'est pas confirmée, mentionner l'incertitude dans l'analyse.

## Exemple pédagogique

> Exemple pédagogique fictif.

**Match** : Manchester United / Chelsea — FA Cup, Wembley, 19/07/2020

1. **Entrées** : Terrain neutre (Wembley), huis clos (Covid-19)
2. **Raisonnement** : Le terrain neutre et l'absence de public annulent l'avantage domicile de Manchester United.
3. **Résultat** : Égalité sur le critère du lieu.
4. **Interprétation** : Le lieu ne peut pas être utilisé pour départager les équipes.
5. **Limites** : L'exemple ne couvre pas les cas avec public ou vrai match à domicile.

## Limites

La page source ne traite pas :
- De méthodologie systématique pour pondérer l'avantage domicile
- De statistiques domicile vs extérieur
- De calcul de cotes ajustées selon le lieu

Ces éléments devront être complétés par d'autres sources (ex. Fbref, Footystats, Datafoot).

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Le terrain neutre annule l'avantage domicile | hypothesis-to-test | Source unique (pariezmieux.com), exemple isolé | Règle simple, en l'absence de méthode systématique |
| Le huis clos renforce l'égalité des conditions | hypothesis-to-test | Source unique (pariezmieux.com), contexte Covid-19 | Contexte potentiellement obsolète |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Méthode statistique | Définition, exemple | Définition, Méthode, Exemple pédagogique | Pas de section dédiée, extrait d'un exemple unique |

## Voir aussi

- [Résultats et Forme](../02_Donnees_football/resultats_forme.md)
- [Contexte et Motivation](../02_Donnees_football/contexte_motivation.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Formules, Règles de décision, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- source_refs déjà présent, conservé
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
