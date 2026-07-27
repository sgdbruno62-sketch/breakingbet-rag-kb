---
schema: rag-football-v1
id: 06-risque/flat-betting
title: Flat Betting — Système de mise fixe
summary: Modèle de gestion de mises où chaque pari reçoit la même somme fixe (typiquement 1 à 5 % de la bankroll). Simple, disciplinant, utilisé par les parieurs professionnels britanniques.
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
  - flat-betting
  - mise-fixe
  - staking
  - gestion-risque
source_refs:
  - SRC-PARIEZMIEUX-GESTION-MISES
dependencies:
  - 06-risque/bankroll
related:
  - 06-risque/pourcentage-bankroll
  - 06-risque/unites
contradictions: []
---

# Flat Betting — Système de mise fixe

## Objectif

Définir le flat betting, ses règles d'application, ses avantages et ses inconvénients, afin de permettre au parieur de choisir le staking management adapté à son profil.

## Définition

Le **flat betting** (mise fixe) est un modèle de gestion des mises où le parieur mise **toujours la même somme**, quel que soit le pari sélectionné. La mise est déterminée une fois pour toutes en fonction de la bankroll initiale et reste constante.

**Règle** : une seule mise par match, toujours du même montant.

### Valeurs typiques

| Profil | % de la BK |
|---|---|
| Conservateur | 1 % |
| Standard | 3 % |
| Spéculatif | 5 % |
| Très agressif | 7 % |

La valeur de 3 % est la plus couramment utilisée par les parieurs professionnels britanniques.

## Périmètre

### Inclus

- Définition et calcul de la mise fixe
- Avantages et inconvénients
- Profils de parieurs adaptés

### Exclu

- Variantes dynamiques (flat betting proportionnel)
- Comparaison quantitative avec d'autres systèmes (non disponible dans la source)

## Données nécessaires

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Bankroll initiale (BK) | Capital de départ | Euros | Comptes bookmakers | Oui |
| Pourcentage choisi (%BK) | Part de la BK allouée à chaque mise | % (1 à 7) | Décision du parieur | Oui |

## Méthode

### Calcul de la mise fixe

```
Mise_fixe = BK × %_choisi
```

> **Exemple** : BK = 1 000 €, flat betting à 3 % → mise fixe = 30 € par pari.

### Application

1. Déterminer la BK initiale
2. Choisir le pourcentage (recommandé : 3 %)
3. Calculer la mise fixe
4. Pour chaque pari sélectionné : miser exactement cette somme
5. Ne pas déroger (pas d'augmentation, pas de diminution, pas de deuxième pari sur le même match)

## Formules

```
Mise_fixe = BK_initiale × %_flat
Mise_mensuelle_totale = Mise_fixe × N_paris_mois
```

## Règles de décision

### Acceptation (utiliser le flat betting si)

- Le parieur débute ou a une expérience modérée
- Le parieur souhaite un système simple, sans calcul complexe
- Le parieur pratique le live-betting (décision rapide nécessaire)
- Le parieur veut se discipliner et éviter les paris « fun »

### Rejet (ne pas utiliser si)

- Le parieur a des résultats très différenciés selon les sports/ligues (pertes d'opportunités)
- Le parieur souhaite maximiser le rendement de sa BK (modèle sous-optimal)
- Le parieur veut pouvoir prendre plusieurs paris sur un même match (couverture, mise additionnelle)

### Mise en attente

- Non applicable

## Exemple pédagogique

> Exemple pédagogique fictif.

**Application du flat betting 3 %** :

- BK initiale = 1 000 €
- Mise fixe = 30 € par pari
- Sur 100 paris avec un ROI de +5 % : gain net = 100 × 30 × 0,05 = 150 €
- Même scénario avec un ROI de −5 % : perte = 150 € (la BK passe à 850 €)

**Comparaison avec un système dynamique** :

- Si le parieur a 70 % de réussite en Ligue 1 mais 40 % en Ligue 2, le flat betting l'oblige à miser 30 € partout
- Un système par unités permettrait de miser plus en Ligue 1 et moins en Ligue 2, optimisant le rendement

## Limites

- Ne tire pas le rendement maximum de la BK (pas d'ajustement selon la confiance ou les résultats passés)
- Interdit de prendre deux paris distincts sur un même match (couverture impossible)
- La mise fixe ne tient pas compte de l'évolution de la BK (si la BK double, miser toujours 30 € peut devenir trop conservateur)
- Les parieurs avec un avantage démontré sur certains marchés laissent de l'argent sur la table

## Erreurs fréquentes

1. **Changer la mise en cours de route** : cesser d'être en flat betting, perdre la discipline du système.
2. **Prendre un % trop élevé** : 7 % expose à des drawdowns importants lors des séries perdantes.
3. **Confondre simplicité et absence de stratégie** : le flat betting simplifie la mise, pas la sélection des paris.
4. **Appliquer le flat betting sans suivi de performance** : impossible d'évaluer si le système est adapté.

## Statut des connaissances

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Flat betting = mise fixe constante | validated-principle | Définition standard | Oui |
| 3 % BK recommandé | hypothesis-to-test | Recommandation experte pariezmieux.com | Avec prudence |
| Utilisé par les pros britanniques | hypothesis-to-test | Affirmation de la source, non vérifiée | Avec prudence |
| Simplicité = avantage en live | hypothesis-to-test | Logique pratique | Avec prudence |
| Rendement sous-optimal vs systèmes dynamiques | validated-principle | Évident : pas d'ajustement possible | Oui |

## Intégration dans le workflow

1. Définir la BK et le % flat betting (ex : 3 %)
2. Calculer la mise fixe
3. Pour chaque pari validé par la méthode statistique : miser la mise fixe
4. Enregistrer chaque pari
5. Réévaluer périodiquement le % (si la BK a significativement changé, ajuster)

## Sources

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-PARIEZMIEUX-GESTION-MISES` | Définition, avantages, inconvénients, % recommandés | Toutes | Source unique, pas de backtest quantitatif |

## Voir aussi

- [Bankroll](bankroll.md)
- [Pourcentage de Bankroll](pourcentage_bankroll.md)
- [Système par Unités](unites.md)

## Historique des versions

### 0.1.0 — 2026-07-25

- Première version. Contenu extrait de pariezmieux.com/gestion-des-mises-les-principaux-systemes-utilises.html.
