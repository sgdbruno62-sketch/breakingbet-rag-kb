---
schema: rag-football-v1
id: 05-construction-paris/paris-equivalents
title: Paris Équivalents — Maximiser les gains à risque constant
summary: Technique consistant à identifier les paris aboutissant au même résultat pour sélectionner systématiquement la cote la plus élevée, sans risque supplémentaire.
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
  - paris-equivalents
  - cotes
  - optimisation
  - handicap
  - chance-double
source_refs:
  - SRC-PARIEZMIEUX-EQUIVALENTS
dependencies:
  - 01-fondamentaux/probabilites-et-cotes
  - 03-marches/handicaps-europeens
related:
  - 05-construction-paris/paris-simples
  - 03-marches/marche-dnb
  - 03-marches/score-exact
contradictions: []
---

# Paris Équivalents — Maximiser les gains à risque constant

## Objectif

Définir et répertorier les paires de paris équivalents afin de sélectionner systématiquement la cote la plus élevée à risque identique, augmentant ainsi les profits sans prise de risque supplémentaire.

## Définition

Deux paris sont dits **équivalents** lorsqu'ils aboutissent au **même résultat** (gagnant ou perdant), quel que soit le score ou l'issue du match. La technique consiste à comparer les cotes de ces paris équivalents et à choisir systématiquement la plus rémunératrice.

**Principe fondamental** : à risque identique, choisir le pari qui rapporte le plus.

## Périmètre

### Inclus

- Équivalences football (résultat final et mi-temps)
- Équivalences tennis (2 sets gagnants)
- Comparaison multi-bookmakers des cotes

### Exclu

- Paris dont l'équivalence n'est pas mathématiquement démontrée
- Équivalences approximatives (« presque pareil »)
- Tennis en 5 sets (non traité par la source)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Cote pari A | Cote du 1er pari équivalent | Nombre décimal > 1 | Bookmaker | Oui |
| Cote pari B | Cote du 2e pari équivalent | Nombre décimal > 1 | Même bookmaker ou autre | Oui |
| Marché disponible | Vérification que les 2 marchés sont proposés | Booléen | Bookmaker | Oui |

## Méthode

### Procédure

1. Identifier les paris équivalents applicables au match
2. Relever les cotes des deux marchés (éventuellement sur plusieurs bookmakers)
3. Comparer les cotes
4. Sélectionner le pari offrant la cote la plus élevée
5. Placer la mise

### Tableau des paris équivalents (football)

| Pari A | Pari B |
|---|---|
| Chance double 1/N ou N/2 | Handicap +1 |
| Victoire équipe A | Handicap −0,5 équipe A |
| Moins de 0,5 buts | Score exact 0-0 |
| Équipe A cage inviolée OUI | Moins de 0,5 but équipe B |
| Équipe A cage inviolée NON | Plus de 0,5 but équipe B |
| Victoire par 2 buts d'écart ou plus | Handicap −1,5 |
| Victoire par 3 buts d'écart ou plus | Handicap −2,5 |

> Ces équivalences sont valables pour le résultat final ET la mi-temps, ce qui double les opportunités.

### Tableau des paris équivalents (tennis, 2 sets gagnants)

| Pari A | Pari B |
|---|---|
| Les 2 joueurs gagnent 1 set NON | Nombre de sets = 2 |
| Les 2 joueurs gagnent 1 set OUI | Nombre de sets = 3 |
| Victoire par 2 sets d'écart | Score exact 2-0 |

## Formules

Aucune formule spécifique. La méthode repose sur la comparaison directe des cotes :

```
Si C_A > C_B → choisir le pari A
Si C_B > C_A → choisir le pari B
```

**Gain supplémentaire** (pour une mise M) :

```
Δprofit = M × (C_max - C_min)
```

## Règles de décision

### Acceptation

- L'équivalence est mathématiquement certaine (pas d'ambiguïté)
- La cote la plus élevée est au moins supérieure de 0,02 (seuil de significativité)
- Le pari sous-jacent est validé par la méthode statistique (value)

### Rejet

- Équivalence approximative ou conditionnelle
- Écart de cote inférieur à 0,02
- Le pari n'a pas de value selon la méthode statistique

### Mise en attente

- Le marché offrant la meilleure cote n'est pas disponible chez le bookmaker consulté (chercher un autre bookmaker)

## Exemple pédagogique

> Exemple pédagogique fictif.

**Énoncé** : Match Marseille / Saint-Étienne. Le pari chance double « Saint-Étienne ou Nul » est coté à 1,95 chez PokerStars Sports. Le pari « Saint-Étienne Handicap +1 » est coté à 2,05.

**Analyse** : Les deux paris sont strictement équivalents. Dans les deux cas, le pari est gagnant si Saint-Étienne fait match nul ou gagne. Le risque est identique.

**Calcul** : Pour une mise de 100 € :
- Chance double N2 à 1,95 → gain net = 95 €
- Handicap +1 à 2,05 → gain net = 105 €

**Résultat** : En choisissant le handicap +1, le profit supplémentaire est de 10 € pour le même risque.

**Limite** : L'écart de cote peut varier selon les bookmakers. Toujours vérifier plusieurs opérateurs.

## Limites

- Les bookmakers ajustent les cotes : l'écart favorable peut disparaître si le marché devient plus efficient
- La liste des équivalences n'est pas exhaustive : les bookmakers créent régulièrement de nouveaux intitulés de paris
- Le volume de mises peut être limité sur les marchés moins populaires

## Erreurs fréquentes

1. **Supposer une équivalence sans vérification mathématique** : certains paris se ressemblent sans être strictement équivalents.
2. **Négliger la comparaison multi-bookmakers** : l'écart peut être encore plus important en changeant d'opérateur.
3. **Oublier que l'équivalence s'applique aussi à la mi-temps** : les opportunités sont doublées au football.
4. **Parier sans value sous-jacente** : même avec la meilleure cote, un pari sans value reste perdant à long terme.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Équivalences du tableau football | validated-principle | Démontrable mathématiquement | Oui |
| Équivalences du tableau tennis | validated-principle | Démontrable mathématiquement | Oui |
| Écart de cote dû à la popularité des marchés | hypothesis-to-test | Observation empirique de la source | Avec prudence |
| Gain significatif sur 100+ paris | hypothesis-to-test | Logique statistique, non backtesté | Avec prudence |

## Intégration dans le workflow

1. Après avoir sélectionné un pari via la méthode statistique
2. Identifier tous les paris équivalents au pari choisi
3. Relever les cotes sur 3 à 5 bookmakers pour chaque marché équivalent
4. Sélectionner la cote la plus élevée parmi tous les marchés équivalents
5. Placer le pari chez le bookmaker offrant cette cote

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-EQUIVALENTS` | Tableau des équivalences, exemples, explications | Toutes | Source unique, liste non exhaustive |

## Voir aussi

- [Paris à Handicap](../03_Marches/handicaps_europeens.md)
- [Marché DNB](../03_Marches/marche_dnb.md)
- [Score Exact](../03_Marches/score_exact.md)
- [Paris Simples](paris_simples.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/paris-equivalents.html et paris_a_handicap.html.
