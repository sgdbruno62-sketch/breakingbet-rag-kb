---
schema: rag-football-v1
id: 02-donnees/contexte-motivation
title: Contexte et Motivation
summary: Facteurs contextuels : enjeu, historique, récupération, accumulation de matchs.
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
  - contexte
  - motivation
  - enjeu
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/compositions-absences
  - 02-donnees/domicile-exterieur
  - 02-donnees/resultats-forme
contradictions: []
---

# Contexte et motivation des équipes

## Objectif

Analyser les facteurs contextuels et motivationnels (enjeu, historique des confrontations, fraîcheur physique, rotations) qui influencent la performance des équipes au-delà des statistiques brutes.

## Définition

> Pour le football, il faut étudier les informations essentielles, telles que joueurs blessés ou suspendus, **motivation des équipes**, derniers matchs, pour préparer vos pronostics.

## Périmètre

### Inclus

- Analyse de l'enjeu de la compétition
- Historique des confrontations directes sur la saison
- Parcours historique dans la compétition
- Rotations annoncées par le coach
- Jours de repos et cadence des matchs
- Prolongations jouées récemment
- Lieu du match (domicile, extérieur, terrain neutre, huis clos)

### Exclu

- Analyse psychologique approfondie des joueurs
- Mesure quantitative de la motivation
- Impact financier des résultats

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Enjeu de la compétition | Championnat, coupe, finale, maintien | Texte | Calendrier officiel | Oui |
| Confrontations directes | Résultats des matchs précédents entre les deux équipes sur la saison | Série de résultats | Sites de résultats sportifs | Oui |
| Parcours en Cup | Nombre de demi-finales/finales remportées historiquement | Ratio (X/Y) | Sites de statistiques | Non |
| Rotations annoncées | Joueurs mis au repos par le coach | Texte | Presse sportive, conférences de presse | Non |
| Jours de repos | Jours écoulés depuis le dernier match | Entier (jours) | Calendrier | Oui |
| Cadence récente | Fréquence des matchs sur la période récente | Texte (ex: tous les 3 jours) | Calendrier | Non |
| Prolongations récentes | Matchs allés en prolongation | Booléen | Sites de résultats sportifs | Non |

## Méthode

D'après la source, les éléments à analyser sont :

1. **Enjeu de la compétition** (championnat, coupe, finale, maintien…)
2. **Historique des confrontations directes** sur la saison
3. **Parcours historique dans la compétition**
4. **Rotations annoncées** par le coach
5. **Jours de repos / récupération** entre les matchs
6. **Cadence récente** (tous les X jours)
7. **Prolongations jouées** récemment (fatigue supplémentaire)
8. **Lieu du match** (domicile, extérieur, terrain neutre, huis clos)

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Un écart de ≥ 2 jours de récupération constitue un avantage significatif pour l'équipe la plus reposée.
- Une cadence infernale (match tous les 3 jours) est un facteur d'usure à prendre en compte.

### Rejet

- Si les dynamiques de résultats et les parcours en coupe sont quasiment équivalents, le contexte seul ne permet pas de départager les équipes.

### Mise en attente

- Si les informations de rotations ou de conférences de presse ne sont pas disponibles, documenter l'incertitude.

## Exemple pédagogique

> Exemple pédagogique fictif.

**Match** : Manchester United / Chelsea — Demie-finale FA Cup, 19/07/2020

### Éléments de contexte analysés

| Facteur | Donnée | Impact |
|---------|--------|--------|
| **Historique des confrontations** | MU a battu Chelsea 3 fois cette saison (2× PL, 1× Coupe Ligue) | Avantage psychologique MU |
| **Parcours en Cup** | Chelsea : 12/15 demies-finales remportées | Expérience Chelsea |
| **Parcours en Cup** | MU : 15/17 demies-finales remportées | Expérience MU |
| **Confrontations directes en Cup** | 4e saison consécutive : 2 victoires Chelsea, 1 MU | Léger historique Chelsea |
| **Rotation / gestion effectif** | Solskjaer (MU) fait souffler 2-3 titulaires (Pogba, Martial) | Désavantage MU |
| **Jours de repos** | Chelsea : **2 jours de plus** de récupération | Gros avantage Chelsea |
| **Cadence des matchs** | Les 2 clubs jouent tous les 3 jours depuis 1 mois | Usure physique générale |

1. **Entrées** : Tous les facteurs contextuels listés ci-dessus
2. **Raisonnement** :
   - Fraîcheur physique : Chelsea a 2 jours de plus de repos + MU a joué en prolongations → **gros avantage Chelsea**
   - Parcours en Cup : les 2 clubs sont des « grosses cylindrées » → difficile de départager
   - Historique : avantage psychologique MU mais rotations annoncées
3. **Résultat** : Avantage contextuel net pour Chelsea (fraîcheur + rotations MU)
4. **Interprétation** : La fraîcheur physique est un facteur différenciant même quand les dynamiques de résultats sont proches.
5. **Limites** : L'analyse contextuelle est qualitative ; le poids de chaque facteur n'est pas quantifié.

## Limites

Non applicable à cette fiche.

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Analyse de 8 facteurs contextuels | hypothesis-to-test | Source unique (pariezmieux.com), un seul exemple | Cadre d'analyse qualitative |
| 2 jours de repos supplémentaires = avantage net | hypothesis-to-test | Source unique (pariezmieux.com), exemple isolé | Règle empirique, à valider |
| La cadence « tous les 3 jours » est usante | hypothesis-to-test | Source unique (pariezmieux.com) | Facteur qualitatif à prendre en compte |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Méthode statistique | Définition, méthode, exemple | Définition, Méthode, Exemple pédagogique | Source unique, non recoupée |

## Voir aussi

- [Compositions et Absences](../02_Donnees_football/compositions_absences.md)
- [Avantage Domicile et Extérieur](../02_Donnees_football/domicile_exterieur.md)
- [Résultats et Forme](../02_Donnees_football/resultats_forme.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Formules, Règles de décision, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- Ajout source_refs depuis INDEX.md
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
