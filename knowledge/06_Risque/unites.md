---
schema: rag-football-v1
id: 06-risque/unites
title: Système par Unités — Mise proportionnelle à la confiance
summary: Modèle où la bankroll est divisée en unités (1U = 1% BK). La mise varie de 0,25U à 5U selon la confiance et les résultats passés. Inclut la variante unité flottante.
document_type: process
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
  - unites
  - staking
  - confiance
  - betting-syndicates
  - unite-flottante
source_refs:
  - SRC-PARIEZMIEUX-GESTION-MISES
dependencies:
  - 06-risque/bankroll
  - 04-modelisation/niveau-confiance
related:
  - 06-risque/flat-betting
  - 06-risque/pourcentage-bankroll
contradictions: []
---

# Système par Unités — Mise proportionnelle à la confiance

## Objectif

Définir le système de gestion de mises par unités (U), ses règles d'application, et sa variante « unité flottante » utilisée par la team Pariezmieux.

## Définition

Le **système par unités** consiste à diviser la bankroll en unités et à faire varier la mise (en nombre d'unités) en fonction de la confiance dans le pari et des résultats passés.

**Valeur de référence** : `1U = 1 % BK`

La mise s'échelonne de **0,25U à 5U** selon :
- L'indice de confiance dans le pronostic
- Le pourcentage de réussite historique dans le sport/la ligue concerné
- Les informations particulières disponibles

> Utilisé par les parieurs professionnels asiatiques et les betting syndicates.

## Périmètre

### Inclus

- Système par unités standard
- Variante « unité flottante » (0,75 %BK à 1,25 %BK par unité)
- Échelle de mise de 0,25U à 5U

### Exclu

- Critère de Kelly (basé sur la value, pas sur la confiance subjective)
- Comparaison quantitative entre systèmes (non disponible)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Bankroll (BK) | Capital total alloué | Euros | Comptes bookmakers | Oui |
| Taux de réussite par sport/ligue | % de paris gagnants historiquement | % | Historique de paris | Oui |
| Indice de confiance | Évaluation subjective de la qualité du pari | 0,25 à 5 | Analyse du parieur | Oui |
| Cote du pari | Cote proposée | Nombre décimal > 1 | Bookmaker | Oui |

## Méthode

### Système standard

1. Déterminer la valeur de l'unité : `1U = 1 % × BK`
2. Pour chaque pari, choisir le nombre d'unités à miser en fonction de la confiance
3. Calculer la mise : `Mise = N_U × 1U`

### Échelle de mise

| Nombre d'unités | Confiance | % de la BK | Exemple (BK = 1 000 €) |
|---|---|---|---|
| 0,25U | Très faible | 0,25 % | 2,50 € |
| 0,5U | Faible | 0,5 % | 5,00 € |
| 1U | Standard basse | 1 % | 10,00 € |
| 2U | Standard | 2 % | 20,00 € |
| 3U | Bonne | 3 % | 30,00 € |
| 4U | Élevée | 4 % | 40,00 € |
| 5U | Très élevée | 5 % | 50,00 € |

> **Exemple concret** (tiré de la source) : Manchester United / Chelsea. Pari Chelsea +1 avec une mise de **3U**, soit 3 % de la BK. Un pari additionnel de 0,25U ou 0,5U sur la victoire sèche de Chelsea est également envisagé.

### Variante : unité flottante (Team Pariezmieux)

Dans cette variante, la valeur de l'unité varie selon les résultats historiques :

| Performance dans la ligue/le sport | Valeur de 1U |
|---|---|
| Excellente (meilleurs résultats) | 1,25 % BK |
| Standard | 1,00 % BK |
| Faible (moins bons résultats) | 0,75 % BK |

**Mise maximale** : 5U × 1,25 %BK = **6,25 % BK**

> Cette variante est utilisée par la team Pariezmieux depuis de nombreuses années.

## Formules

### Système standard

```
1U = 0,01 × BK
Mise = N_U × 1U
Mise_max = 5U = 5 % BK
```

### Unité flottante

```
1U = k × BK  où k ∈ {0,0075 ; 0,01 ; 0,0125}
Mise_max = 5U × 1,25 %BK = 6,25 % BK
```

## Règles de décision

### Acceptation (utiliser le système par unités si)

- Le parieur est expérimenté (historique de résultats significatif)
- Le parieur peut évaluer objectivement sa confiance
- Le parieur accepte une variance élevée
- Le parieur est capable d'ajuster finement ses mises

### Rejet (ne pas utiliser si)

- Le parieur est débutant (manque d'historique pour calibrer les unités)
- Le parieur est très averse au risque (variance importante)
- Le parieur fait du live-betting intensif (décision trop lente)
- Le parieur n'a pas de suivi de performance fiable

### Mise en attente

- Historique de résultats insuffisant pour calibrer les unités → accumuler des données

## Exemple pédagogique

> Exemple pédagogique fictif.

**Application du système par unités** :

BK = 1 000 € → 1U = 10 €.

Le parieur a identifié 3 paris pour le week-end :

| Match | Type de pari | Cote | Confiance | Unités | Mise |
|---|---|---|---|---|---|
| PSG / Nantes | PSG gagne | 1,30 | Très élevée | 5U | 50 € |
| Lyon / Marseille | Over 2.5 buts | 1,80 | Bonne | 3U | 30 € |
| Lille / Monaco | Lille DNB | 1,50 | Standard | 2U | 20 € |

**Total misé** : 100 € (10 % de la BK, répartis sur 3 matchs différents).

**Application de l'unité flottante** :

Le parieur a 75 % de réussite en Ligue 1 (1U = 1,25 %BK) mais seulement 40 % en Ligue 2 (1U = 0,75 %BK).

| Match | Confiance | Unités | Valeur 1U | Mise |
|---|---|---|---|---|
| Ligue 1 | 3U | 3 | 1,25 % BK = 12,50 € | 37,50 € |
| Ligue 2 | 3U | 3 | 0,75 % BK = 7,50 € | 22,50 € |

Même confiance (3U), mais mise différente selon l'historique de performance.

## Limites

- **Complexité élevée** : le choix du nombre d'unités est une décision supplémentaire qui ralentit la prise de pari
- **Dépendance à l'historique** : nécessite un volume de paris significatif pour calibrer correctement
- **Variance élevée** : avec une mise max à 5-6,25 % BK, les drawdowns peuvent être importants
- **Subjectivité** : l'évaluation de la confiance peut être biaisée (surconfiance après une série gagnante, sous-confiance après une série perdante)

## Erreurs fréquentes

1. **Systématiquement miser 5U** : revient à un flat betting à 5 %, sans l'avantage de la modulation.
2. **Surestimer sa confiance après une série gagnante** : biais de récence.
3. **Appliquer l'unité flottante sans historique** : impossible de déterminer les ligues où 1U = 1,25 %BK.
4. **Confondre confiance et cote** : une cote élevée ne justifie pas mécaniquement plus d'unités.
5. **Négliger la variance** : une série de 5 pertes à 4U (−20 % BK) peut être difficile à encaisser psychologiquement.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| 1U = 1 % BK | validated-principle | Convention standard | Oui |
| Échelle 0,25U à 5U | hypothesis-to-test | Recommandation experte | Avec prudence |
| Unité flottante 0,75 %-1,25 %BK | hypothesis-to-test | Pratique rapportée par la team Pariezmieux | Avec prudence |
| Meilleure rentabilité théorique | hypothesis-to-test | Affirmation de la source, non backtestée | Avec prudence |
| Réservé aux parieurs expérimentés | validated-principle | Consensus pour systèmes complexes | Oui |

## Intégration dans le workflow

1. Initialiser la BK et définir 1U = 1 % BK
2. Si utilisation de l'unité flottante : calibrer k par ligue/sport selon l'historique
3. Pour chaque pari validé :
   - Évaluer la confiance (0,25U à 5U)
   - Déterminer la valeur de l'unité (standard ou flottante)
   - Calculer la mise = N_U × 1U
4. Enregistrer le pari
5. Réévaluer périodiquement la valeur de l'unité (BK ayant évolué)

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-GESTION-MISES` | Définition, échelle, variante flottante, avantages/inconvénients | Toutes | Source unique, pas de backtest quantitatif |

## Voir aussi

- [Bankroll](bankroll.md)
- [Flat Betting](flat_betting.md)
- [Pourcentage de Bankroll](pourcentage_bankroll.md)
- [Niveau de Confiance](../04_Modelisation/niveau_confiance.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/gestion-des-mises-les-principaux-systemes-utilises.html.
