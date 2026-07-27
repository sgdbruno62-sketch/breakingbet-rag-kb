---
schema: rag-football-v1
id: 01-fondamentaux/types-de-paris
title: Types de Paris Sportifs
summary: Inventaire des 15 principaux types de paris sportifs avec règles et adéquation risque/rendement.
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
tags: [types, paris, marches]
source_refs:
  - https://www.pariezmieux.com/les_differents_types_de_paris.html
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
related:
  - 01-fondamentaux/marge-bookmaker
  - 01-fondamentaux/value-betting
contradictions: []
---
# Les Différents Types de Paris Sportifs

Synthèse des types de paris expliqués sur pariezmieux.com, classés par risque croissant.

## Objectif

Recenser et décrire les principaux types de paris sportifs disponibles chez les bookmakers, avec leurs règles, leur niveau de risque, et leur rendement potentiel, afin d'orienter le choix du type de pari en fonction de l'analyse.

## Définition

Un **type de pari** (ou marché) définit la règle selon laquelle un pari est gagnant ou perdant. Chaque type présente un couple risque/rendement spécifique et nécessite une analyse adaptée.

## Périmètre

### Inclus

Les 15 types de paris suivants, classés par risque croissant :

#### 1. Le Pari Simple (1N2)

Pari sur un **seul événement** avec 2 facteurs : la cote (gain potentiel) et le résultat officiel.

**2 issues** (tennis) ou **3 issues** (football : 1, N, 2).

> **Risque** : assez faible (1 chance sur 2 ou 3). Rendement modéré.

#### 2. Simple Mi-Temps

Même principe que le simple, mais le résultat pris en compte est le score à la **mi-temps** (temps additionnel inclus).

> Particularité : la cote du **match nul à la mi-temps** est plus basse qu'en fin de match, car le nul à la mi-temps est statistiquement plus fréquent.

#### 3. Le Pari Combiné (ou Multiple)

Combine **au minimum 2 rencontres** pour augmenter le rendement total. Tous les paris individuels doivent être corrects pour gagner. Un seul mauvais pronostic = perte totale.

- Peut combiner plusieurs sports (foot, tennis, boxe...)
- Ne peut **pas** combiner des paris sur un même match
- Netbet : meilleur bookmaker pour les combinés avec son combo booster (jusqu'à +100 %)

> **Risque** : beaucoup plus important que le simple malgré le gain majoré.

#### 4. Les 2 Équipes Marquent (Both Teams to Score)

- **OUI** : les 2 équipes marquent au moins 1 but chacune
- **NON** : une ou aucune équipe ne marque

L'analyse des statistiques et des profils de jeu est fondamentale.

#### 5. Tie-Break (Tennis)

- **OUI** : un tie-break a lieu dans le match
- **NON** : aucun tie-break

#### 6. Mise Remboursée si Match Nul (Draw No Bet — DNB)

Supprime la possibilité du match nul : la mise est **intégralement remboursée** en cas de nul.

- **Cotes moins rémunératrices** que le 1N2 classique (le bookmaker répercute la baisse du risque)
- Idéal quand 2 équipes sont proches mais une a des circonstances favorables
- Très bon pour les **combinés** : si match nul, le pari est payé à une cote de 1 dans le combi (neutre)
- Appelé *Face-à-face hors match nul* par certains sites

#### 7. Le Handicap

Ajoute 1 ou plusieurs buts/points à une équipe au coup d'envoi pour rétablir l'équilibre entre adversaires de niveaux différents.

- **Cotes plus attractives** qu'en 1N2 quand une équipe est nettement favorite.
- ParionsSport : meilleures cotes moyennes pour les handicaps au football.

#### 8. Mi-Temps / Fin de Match

Pronostiquer le résultat à la fois à la mi-temps **et** à la fin du match. Les **deux** résultats doivent être justes.

Nombre de combinaisons : $3 \times 3 = 9$ possibilités.

> **Risque** : théoriquement 1 chance sur 9. Cotes alléchantes mais risque d'erreur multiplié.

#### 9. Chance Double

Réduit le risque en couvrant **2 issues sur 3** :

| Pari | Couvre |
|---|---|
| 1N | Victoire domicile ou nul |
| N2 | Nul ou victoire extérieur |
| 12 | Victoire domicile ou extérieur |

- Cotes plus basses (probabilité de gain plus élevée)
- Intéressant en **combinés** et sur matchs **très indécis**

#### 10. Score Exact — Tennis

- Match en 5 sets : **6** issues possibles (3-0, 3-1, 3-2, et symétriques)
- Match en 3 sets : **4** issues possibles (2-0, 2-1, et symétriques)

#### 11. Score Exact — Football

Trouver le score exact à la mi-temps ou en fin de match.

- Très difficile à pronostiquer (**beaucoup d'aléas**)
- Cotes généralement **très élevées**
- Faible taux de paris gagnants
- Des **erreurs de cotation** existent chez les bookmakers sur ce type de pari (ex. faille identifiée sur le 1-1)

#### 12. Over/Under — Football

Parier sur le nombre total de buts/points marqués par les deux équipes.

Les bookmakers comptent en **demi-buts** pour éviter toute ambiguïté.

| Pari | Gagnant si |
|---|---|
| Over 2.5 buts | 3 buts ou plus |
| Under 1.5 buts | 0 ou 1 but |
| Over 0.5 buts | Au moins 1 but |

**Cas particulier : over/under 2 buts exacts** — Sur la ligne « plus ou moins 2 buts », si exactement 2 buts sont marqués, le bookmaker **rembourse tous les paris** de cette ligne. Technique jugée rentable sur le long terme.

> PMU : meilleures cotes pour les over/under.

#### 13. Over/Under — Tennis

Pari sur le **nombre de jeux**, de **sets** ou de **points** dans un match.

- Exemple : over/under 22,5 jeux.
- Matchs indécis et équilibrés → **over** souvent intéressant (matchs serrés, beaucoup de jeux disputés).
- Certains bookmakers proposent aussi des over/under sur les jeux remportés par un joueur spécifique.

#### 14. Over/Under — Aces (Tennis)

Pari sur le nombre d'aces dans le match.

L'analyse du profil de jeu des joueurs est déterminante.

#### 15. Paris sur les Compétitions (Outrights)

Paris du type « vainqueur de l'EURO », « vainqueur de Roland Garros », « champion de Ligue 1 ».

- Nombreuses issues possibles (ex. EURO = 32 équipes → 32 issues)
- La cotation est essentiellement **manuelle**
- Risque d'erreurs de cotation des traders ⇒ **opportunités de value**

> **Principe** : plus grande complexité ⇒ plus grand risque d'erreur de cotation ⇒ value possible.

### Exclu

- Paris en direct (live betting) — traités dans le dossier `07_Live/`
- Paris sur les exchanges (Betfair) — règles spécifiques de commission
- Paris systèmes (Lucky 15, Yankee, etc.) — traités dans `05_Construction_paris/`

## Données nécessaires

Selon le type de pari :

| Type de pari | Données clés |
|---|---|
| Simple 1N2 | Forme, classement, cotes |
| Both Teams to Score | Statistiques offensives/défensives, profils de jeu |
| Tie-Break (Tennis) | Stats sur points décisifs, style de jeu |
| Handicap | Écart de niveau entre équipes |
| Over/Under | Moyennes de buts/jeux, style de jeu |
| Score exact | Données historiques de scores |
| Compétitions | Analyse des forces en présence |

## Méthode

### Calcul du gain pour un pari combiné

Multiplication des cotes entre elles × mise :

$$\text{Gain} = M \times C_1 \times C_2 \times ... \times C_n$$

> **Exemple** : 10 € × 3,00 × 2,80 × 3,00 = **252 €** pour un combiné de 3 matchs.

### Astuce : paris équivalents (Score Exact Tennis)

Pour un match en 3 sets, « Djokovic gagne 2-0 » et « Djokovic gagne par 2 sets d'écart » sont **équivalents** (mêmes conditions gagnant/perdant). Comparer les cotes permet de prendre la meilleure à risque identique.

## Formules

| Formule | Usage |
|---|---|
| $\text{Gain} = M \times C_1 \times C_2 \times ... \times C_n$ | Gain d'un pari combiné |
| $3 \times 3 = 9$ combinaisons | Nombre d'issues Mi-Temps/Fin de match |

## Règles de décision

### Tableau récapitulatif : risque vs. rendement

| Type de pari | Risque | Rendement | Idéal pour |
|---|---|---|---|
| Simple | Faible | Modéré | Base, débutant |
| Chance Double | Très faible | Faible | Combinés, matchs indécis |
| DNB | Faible | Modéré | Combinés, favoris incertains |
| Over/Under | Moyen | Modéré | Live betting, matchs typés |
| Les 2 équipes marquent | Moyen | Modéré | Matchs ouverts |
| Handicap | Moyen | Élevé | Favoris nets, recherche de cotes |
| Simple Mi-Temps | Moyen | Modéré | Analyse 1ère période |
| Mi-Temps / Fin de match | Élevé | Très élevé | Conviction forte |
| Combiné | Élevé | Très élevé | Multiples sécurisés |
| Score exact | Très élevé | Très élevé | Erreurs de cotation |
| Compétitions | Variable | Variable | Détection de value |

### Stratégies par type

**Both Teams to Score :**

| Profil de match | Pari recommandé |
|---|---|
| 2 équipes joueuses, jeu ouvert, défenses faibles | **OUI** |
| Bas de classement, fin de saison, équipes défensives | **NON** |

**Tie-Break (Tennis) :**

| Situation | Pari recommandé |
|---|---|
| Joueurs performants sur points décisifs (ex. Federer) | **OUI** |
| 2 joueurs moins bons sur points importants | **NON** |
| Styles opposés (service-volée vs. fond de court) | **NON** |

**Over/Under — Aces (Tennis) :**

| Situation | Pari recommandé |
|---|---|
| 2 bons serveurs | **Over** |
| Excellent serveur vs. mauvais receveur | **Over** |
| 2 mauvais serveurs | **Under** |
| 2 bons receveurs | **Under** |

**Over/Under — Football (stratégie live) :**

- **Under** : matchs fermés, peu d'occasions
- **Over** : matchs ouverts, occasions des deux côtés

### Acceptation

Choisir le type de pari **adapté au niveau de confiance** de l'analyse :
- Confiance modérée → Simple, DNB, Chance Double
- Conviction forte → Handicap, Mi-Temps/Fin de match
- Détection d'erreur de cotation → Score exact, Compétitions

### Rejet

Éviter les paris combinés avec plus de 3 sélections sans edge fort sur chaque sélection. Éviter les scores exacts sans analyse statistique approfondie.

### Mise en attente

Un type de pari peut être mis en attente si l'analyse ne permet pas de trancher entre deux types (ex. hésitation entre DNB et Handicap -1). Approfondir l'analyse des données avant de décider.

## Exemple pédagogique

> Exemple pédagogique (issu de la source).

### Exemple tennis — Pari Simple

Mise 10 € sur Gaston @2,15. Gain = 10 × 2,15 = **21,50 €**, bénéfice net = **11,50 €**.

### Exemple football — Pari Simple

Mise 10 € sur Manchester City @2,00. Si City gagne ⇒ gain 20 € (bénéfice 10 €). Si Chelsea gagne ⇒ perte 10 €.

### Exemple DNB

Mise 10 € sur Toulouse DNB @2,42 :
- Toulouse gagne ⇒ 24,20 €
- Match nul ⇒ remboursé (0 €)
- Toulouse perd ⇒ -10 €

### Exemple Handicap

Flamengo/Bahia, handicap -1. Flamengo -1 = Flamengo part avec un déficit de 1 but (score virtuel 0-1) :

| Score final | Pari gagnant |
|---|---|
| 0-0 | Bahia +1 |
| 1-0 | Égalité |
| 2-0 | Flamengo -1 |

### Exemple Over/Under — Football

Liverpool 1-2 Lyon (3 buts au total) :

| Ligne | Over | Under |
|---|---|---|
| 0.5 | ✅ Gagnant | ❌ Perdant |
| 1.5 | ✅ Gagnant | ❌ Perdant |
| 2.5 | ✅ Gagnant | ❌ Perdant |
| 3.5 | ❌ Perdant | ✅ Gagnant |
| 4.5 | ❌ Perdant | ✅ Gagnant |

## Limites

- Les cotes et conditions varient selon les bookmakers (Netbet pour combinés, PMU pour over/under, ParionsSport pour handicaps — ces recommandations sont issues de la source et peuvent évoluer)
- Les types de paris exotiques (score exact, Mi-Temps/Fin de match) ont un fort aléa même avec une bonne analyse
- Les paris sur les compétitions (outrights) immobilisent la mise sur une longue durée

## Erreurs fréquentes

- **Utiliser un type de pari inadapté à son analyse** : par exemple, prendre un score exact quand l'analyse ne porte que sur le vainqueur.
- **Combiner trop de sélections** : au-delà de 3-4 matchs, la probabilité de gain s'effondre.
- **Négliger l'impact du type de pari sur la marge du bookmaker** : les paris spéciaux ont des marges plus élevées.
- **Confondre Paris Équivalents et Paris Identiques** : même si les conditions gagnant/perdant sont identiques, les cotes peuvent différer — toujours comparer.

## Statut des connaissances

`hypothesis-to-test` — L'inventaire des 15 types est complet et fidèle à la source. Les associations bookmaker/type (Netbet pour combinés, PMU pour over/under, ParionsSport pour handicaps) sont issues de la source et doivent être vérifiées (offres susceptibles d'évoluer).

## Intégration dans le workflow

1. **Phase Analyse** : après estimation des probabilités, choix du type de pari adapté au niveau de confiance
2. **Phase Construction** : si combiné, sélection des matchs et calcul du gain potentiel
3. **Phase Risque** : validation que le type de pari est cohérent avec la bankroll et le niveau de risque accepté

## Sources

- [pariezmieux.com — Les différents types de paris](https://www.pariezmieux.com/les_differents_types_de_paris.html)

## Voir aussi

- [Probabilités et Cotes](probabilites_et_cotes.md) — Estimation des probabilités pour choisir le bon type de pari
- [Value Betting et Rendement](value_betting.md) — Détection de value quel que soit le type de pari
- [Marge du Bookmaker](marge_bookmaker.md) — Impact du type de pari sur la marge

## Historique des versions

| Version | Date | Auteur | Modifications |
|---|---|---|---|
| 0.1.0 | 2026-07-25 | Analyste | Création initiale |
| 0.2.0 | 2026-07-26 | Agent | Restructuration en sections canoniques, ajout source_refs, dependencies, related |
