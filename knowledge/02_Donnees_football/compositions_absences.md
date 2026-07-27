---
schema: rag-football-v1
id: 02-donnees/compositions-absences
title: Compositions et Absences
summary: Analyse des compositions et absences : poste, statut, matchs joués, rotations.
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
  - compositions
  - absences
  - blessures
source_refs:
  - https://www.pariezmieux.com/methode_statistique.html
dependencies: []
related:
  - 02-donnees/contexte-motivation
contradictions: []
---

# Compositions d'équipe et absences

## Objectif

Analyser l'impact des absences (blessures, suspensions, rotations) sur la qualité du onze probable d'une équipe pour ajuster l'évaluation d'un match.

## Définition

> Pour le football, il faut étudier les informations essentielles, telles que **joueurs blessés ou suspendus**, motivation des équipes, derniers matchs, pour préparer vos pronostics.

> Il faut se tenir au courant régulièrement des moindres changements (**joueurs blessés, transferts, suspensions**) dans la presse sportive ou dans les forums.

## Périmètre

### Inclus

- Analyse des absences par poste, statut et impact
- Évaluation de l'ancienneté de l'absence et des solutions de remplacement testées
- Rotations annoncées et mises au repos de titulaires
- Comparaison du 11 probable au meilleur 11 théorique

### Exclu

- Outils ou sites spécifiques pour obtenir les compositions probables
- Analyse tactique des schémas de jeu
- Impact des changements d'entraîneur
- Données chiffrées sur l'impact statistique d'une absence

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Joueurs absents | Liste des blessés, suspendus, transférés | Texte (nom, poste, statut) | Presse sportive, forums | Oui |
| Poste du joueur absent | DEF, MIL, ATT, G | Texte | Presse sportive | Oui |
| Statut titulaire/remplaçant | Titulaire ou remplaçant habituel | Booléen | Presse sportive | Oui |
| Matchs joués dans la saison | Nombre de matchs disputés | Entier | Sites de statistiques | Oui |
| Buts marqués | Impact offensif | Entier | Sites de statistiques | Non |
| Ancienneté de l'absence | Nombre de matchs manqués consécutifs | Entier | Presse sportive | Oui |
| Rotations annoncées | Joueurs mis au repos par le coach | Texte | Presse sportive, conférences de presse | Non |

## Méthode

D'après l'exemple, les critères à analyser sont :
1. **Poste du joueur absent** (DEF, MIL, ATT…)
2. **Statut titulaire/remplaçant**
3. **Nombre de matchs joués** dans la saison
4. **Impact offensif** (nombre de buts)
5. **Ancienneté de l'absence** — le coach a-t-il eu le temps de tester des remplaçants ?
6. **Rotations / mises au repos** de titulaires
7. **Qualité du 11 probable** vs meilleur 11 théorique

## Formules

Non applicable à cette fiche.

## Règles de décision

### Acceptation

- Une absence ancienne (≥ 3 matchs) est moins pénalisante car le coach a eu le temps de tester des solutions de remplacement.
- Une absence de titulaire à un poste clé est pénalisante si le remplaçant n'a pas été testé.

### Rejet

- Ne pas surpondérer l'absence d'un joueur si son poste est déjà bien doublé dans l'effectif.

### Mise en attente

- Si les compositions probables ne sont pas disponibles, attendre les annonces officielles avant de valider l'analyse.

## Exemple pédagogique

> Exemple pédagogique fictif.

**Match** : Manchester United / Chelsea — FA Cup, 19/07/2020

### Absences recensées

| Équipe | Joueur | Poste | Matchs joués | Buts | Contexte |
|--------|--------|-------|-------------|------|----------|
| Manchester United | Shawn | DEF | 24 | 0 | **Titulaire** |
| Manchester United | Williams | DEF | 15 | 1 | |
| Chelsea | Kanté | MIL | 22 | 3 | Déjà absent depuis 3 matchs |

1. **Entrées** : Absences des deux côtés, rotations annoncées pour MU
2. **Raisonnement** :
   - Chelsea : privé de Kanté mais absent depuis 3 matchs → coach a testé des solutions → assez bonne compo
   - Manchester United : privé d'un titulaire (Shawn) + 2-3 joueurs importants au repos → 11 assez diminué
3. **Résultat** : Léger avantage Chelsea sur les compos d'équipe.
4. **Interprétation** : L'ancienneté de l'absence et les rotations pèsent plus lourd que le nombre brut d'absents.
5. **Limites** : L'analyse repose sur des informations de presse dont la fiabilité peut varier.

## Limites

La page source ne mentionne pas d'outil ou de site spécifique pour obtenir les compositions probables. Le parieur doit se référer à « la presse sportive ou les forums ».

## Erreurs fréquentes

Non applicable à cette fiche.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Analyse des absences par poste, statut et ancienneté | hypothesis-to-test | Source unique (pariezmieux.com), exemple isolé | Analyse qualitative uniquement |
| Une absence ≥ 3 matchs est moins pénalisante | hypothesis-to-test | Source unique (pariezmieux.com), un seul exemple | Règle empirique, à valider |
| Les rotations affaiblissent le 11 de départ | hypothesis-to-test | Source unique (pariezmieux.com) | Analyse qualitative uniquement |

## Intégration dans le workflow

Non applicable à cette fiche.

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| pariezmieux.com — Méthode statistique | Définition, méthode, exemple | Définition, Méthode, Exemple pédagogique | Source unique, non recoupée ; pas d'outil concret cité |

## Voir aussi

- [Contexte et Motivation](../02_Donnees_football/contexte_motivation.md)

## Historique des versions

### 0.2.0 — 2026-07-26

- Restructuration selon les sections canoniques (modèle 01-modele-canonique-md.md)
- Ajout des sections manquantes : Objectif, Périmètre, Données nécessaires, Formules, Règles de décision, Erreurs fréquentes, Statut des connaissances, Intégration dans le workflow, Voir aussi, Historique des versions
- Ajout source_refs depuis INDEX.md
- Ajout related
- Incrément version

### 0.1.0 — 2026-07-25

- Version initiale avec contenu extrait de pariezmieux.com.
