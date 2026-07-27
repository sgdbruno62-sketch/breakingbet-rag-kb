# Audit Mathématique — Fiches RAG BreakingBet

**Date** : 2026-07-25  
**Auditeur** : Agent vérification calculs  
**Périmètre** : Toutes les fiches des dossiers 01 à 06  
**Source unique** : pariezmieux.com  

---

## 1. État des lieux — inventaire

| Dossier | Fiches totales | Remplies | Vides |
|---------|:-----------:|:--------:|:-----:|
| 01_Fondamentaux | 4 | 4 | 0 |
| 02_Donnees_football | 6 | 6 | 0 |
| 03_Marches | 8 | 0 | 8 |
| 04_Modelisation | 5 | 0 | 5 |
| 05_Construction_paris | 4 | 0 | 4 |
| 06_Risque | 4 | 0 | 4 |
| **TOTAL** | **31** | **10** | **21** |

### Fiches contenant des formules mathématiques (4/31)

Seules les 4 fiches du dossier `01_Fondamentaux` contiennent des formules :

1. `probabilites_et_cotes.md`
2. `marge_bookmaker.md`
3. `value_betting.md`
4. `types_de_paris.md`

Les 6 fiches du dossier `02_Donnees_football` sont remplies mais contiennent uniquement du contenu qualitatif (pas de formules).

Les fiches des dossiers **03, 04, 05, 06** sont **toutes vides** (21 fiches).

---

## 2. Vérification détaillée par fiche

### 2.1 `01_Fondamentaux/probabilites_et_cotes.md`

| # | Formule / Calcul | Emplacement | Attendu | Obtenu | Statut |
|---|-----------------|-------------|---------|--------|:------:|
| 1 | `P = 1/C` | Lignes 16-17 | — | — | ✅ |
| 2 | `1/1.80 × 100` | Ligne 21 | 55.556% | 55.6% | ✅ |
| 3 | `C = 1/P` | Ligne 31 | — | — | ✅ |
| 4 | P=10% → C=10.00 | Ligne 29 (tableau) | 10.0000 | 10.00 | ✅ |
| 5 | P=20% → C=5.00 | Ligne 29 (tableau) | 5.0000 | 5.00 | ✅ |
| 6 | **P=30% → C=3.03** | **Lignes 29, 33-34** | **3.3333** | **3.03** | **❌ ERREUR** |
| 7 | P=40% → C=2.50 | Ligne 29 (tableau) | 2.5000 | 2.50 | ✅ |
| 8 | P=50% → C=2.00 | Ligne 29 (tableau) | 2.0000 | 2.00 | ✅ |
| 9 | P=60% → C=1.67 | Ligne 29 (tableau) | 1.6667 | 1.67 | ✅ |
| 10 | P=70% → C=1.43 | Ligne 29 (tableau) | 1.4286 | 1.43 | ✅ |
| 11 | P=80% → C=1.25 | Ligne 29 (tableau) | 1.2500 | 1.25 | ✅ |
| 12 | P=90% → C=1.11 | Ligne 29 (tableau) | 1.1111 | 1.11 | ✅ |
| 13 | `1/0.70 = 1.43` | Ligne 49 | 1.4286 | 1.43 | ✅ |
| 14 | `C_seuil = 1/P_estimée` | Ligne 45 | — | — | ✅ |
| 15 | `C_bookmaker > C_seuil` | Ligne 46 | — | — | ✅ |

**🔴 Erreur critique — Ligne 33-34** :
```markdown
- $P = 0{,}30 \Rightarrow C = 1/0{,}30 = 3{,}33 \approx 3{,}03$ (arrondi)
```

Ce texte affirme que **3.33 ≈ 3.03** par arrondi, ce qui est mathématiquement **faux**.
- `1/0.30 = 3.3333…`
- La valeur correcte est **3.33**, pas **3.03**.
- L'erreur est propagée dans le tableau de la ligne 29 à la colonne P=30%.
- **Correction** : remplacer `3,03` par `3,33` dans le tableau (ligne 29) et supprimer la ligne 33-34 qui tente de justifier l'erreur.

### 2.2 `01_Fondamentaux/marge_bookmaker.md`

| # | Formule / Calcul | Emplacement | Attendu | Obtenu | Statut |
|---|-----------------|-------------|---------|--------|:------:|
| 1 | `Marge = (Σ 1/C_i − 1) × 100` | Lignes 23-25 | — | — | ✅ |
| 2 | P=1/1.90=0.5263 | Lignes 40-41 | 0.5263 | 0.5263 | ✅ |
| 3 | P=1/3.35=0.2985 | Lignes 40-41 | 0.2985 | 0.2985 | ✅ |
| 4 | P=1/4.20=0.2381 | Lignes 40-41 | 0.2381 | 0.2381 | ✅ |
| 5 | Σ = 0.5263+0.2985+0.2381 | Ligne 46 | 1.0629 | 1.0629 | ✅ |
| 6 | Marge = (1.0629−1)×100 | Ligne 50 | 6.29% | 6.29% | ✅ |
| 7 | `P_corrigée = (1/C_i) / Σ(1/C_j)` | Lignes 89-91 | — | — | ✅ |
| 8 | **P=30% → C=3.03** | **Lignes 77 (tableau)** | **3.3333** | **3.03** | **❌ ERREUR** |
| 9 | P=10% → C=10.00 | Lignes 75 (tableau) | 10.0000 | 10.00 | ✅ |
| 10 | P=20% → C=5.00 | Lignes 76 (tableau) | 5.0000 | 5.00 | ✅ |
| 11 | P=40% → C=2.50 | Lignes 78 (tableau) | 2.5000 | 2.50 | ✅ |
| 12 | P=50% → C=2.00 | Lignes 79 (tableau) | 2.0000 | 2.00 | ✅ |
| 13 | P=60% → C=1.67 | Lignes 80 (tableau) | 1.6667 | 1.67 | ✅ |
| 14 | P=70% → C=1.43 | Lignes 81 (tableau) | 1.4286 | 1.43 | ✅ |
| 15 | P=80% → C=1.25 | Lignes 82 (tableau) | 1.2500 | 1.25 | ✅ |
| 16 | P=90% → C=1.11 | Lignes 83 (tableau) | 1.1111 | 1.11 | ✅ |

**🔴 Erreur — Ligne 77** : Même erreur que dans `probabilites_et_cotes.md`. Le tableau copié contient `3,03` pour P=30% au lieu de `3,33`. **Correction** : remplacer `3,03` par `3,33`.

### 2.3 `01_Fondamentaux/value_betting.md`

| # | Formule / Calcul | Emplacement | Attendu | Obtenu | Statut |
|---|-----------------|-------------|---------|--------|:------:|
| 1 | `R = C − 1` | Ligne 20 | — | — | ✅ |
| 2 | `Profit = (C−1) × M` | Ligne 28 | — | — | ✅ |
| 3 | R=1.85−1=0.85=85% | Ligne 34 | 0.85 | 0.85 | ✅ |
| 4 | Profit=0.85×10=8.50€ | Ligne 35 | 8.50 | 8.50 | ✅ |
| 5 | `P = 1/C` | Ligne 56 | — | — | ✅ |
| 6 | 1/1.80×100=55.6% | Ligne 62 | 55.556% | 55.6% | ✅ |
| 7 | `E = P_réelle × (C−1) − (1−P_réelle) × 1` | Ligne 98 | — | — | ✅ |
| 8 | `E = P_réelle × C − 1` (simplifiée) | Ligne 104 | — | — | ✅ |
| 9 | E=0.75×1.50−1=0.125 | Lignes 114-115 | 0.125 | 0.125 | ✅ |
| 10 | `C_seuil = 1/P_réelle` | Ligne 124 | — | — | ✅ |
| 11 | P=70% → C=1.43 | Ligne 131 | 1.4286 | 1.43 | ✅ |
| 12 | P=60% → C=1.67 | Ligne 132 | 1.6667 | 1.67 | ✅ |
| 13 | P=50% → C=2.00 | Ligne 133 | 2.0000 | 2.00 | ✅ |
| 14 | P=40% → C=2.50 | Ligne 134 | 2.5000 | 2.50 | ✅ |
| 15 | **P=30% → C=3.33** | **Ligne 135** | **3.3333** | **3.33** | **✅ CORRECT** |
| 16 | `P_réelle > 1/C` | Ligne 156 | — | — | ✅ |

**✅ Aucune erreur** dans cette fiche. Note : le tableau `C_seuil` (lignes 129-135) donne la valeur correcte `3,33` pour P=30%, ce qui contraste avec l'erreur dans les deux fiches précédentes. **Cohérence interne à corriger.**

**Vérification de la dérivation algébrique** :
```
E = P × (C − 1) − (1 − P) × 1
  = P×C − P − 1 + P
  = P×C − 1  ✓
```
La simplification est mathématiquement correcte.

### 2.4 `01_Fondamentaux/types_de_paris.md`

| # | Formule / Calcul | Emplacement | Attendu | Obtenu | Statut |
|---|-----------------|-------------|---------|--------|:------:|
| 1 | Pari simple: 10×2.15=21.50€ | Lignes 23 | 21.50 | 21.50 | ✅ |
| 2 | Profit net: 21.50−10=11.50€ | Ligne 23 | 11.50 | 11.50 | ✅ |
| 3 | `Gain = M × C1 × C2 × … × Cn` | Ligne 49 | — | — | ✅ |
| 4 | Combiné: 10×3.00×2.80×3.00 | Ligne 51 | 252€ | 252€ | ✅ |
| 5 | Mi-Temps/Fin: 3×3=9 | Ligne 133 | 9 | 9 | ✅ |

**✅ Aucune erreur.** Calculs arithmétiques simples, tous vérifiés.

---

## 3. Fiches sans mathématiques (qualitatives uniquement)

### 3.1 `02_Donnees_football/` — 6 fiches

| Fiche | Contenu | Calculs |
|-------|---------|:-------:|
| `xg_xga_xpts.md` | Définitions xG/xGA/xPTS, interprétation | Aucun |
| `resultats_forme.md` | Méthode 6 derniers matchs, pondération 50% | Aucun |
| `domicile_exterieur.md` | Terrain neutre, huis clos (partiel) | Aucun |
| `compositions_absences.md` | Analyse blessures/suspensions | Aucun |
| `contexte_motivation.md` | Facteurs de motivation, fraîcheur | Aucun |
| `meteo_terrain.md` | Non couvert par la source | Aucun |

**Statut** : Pas de formules à vérifier. Contenu qualitatif conforme à la source.

---

## 4. Fiches vides — formules attendues mais ABSENTES

Ces formules sont listées dans la mission d'audit mais **ne peuvent pas être vérifiées** car les fiches correspondantes sont vides :

| Formule attendue | Fiche prévue | Dossier | Statut |
|-----------------|-------------|---------|:------:|
| **Poisson** : λ = attaque × défense / moyenne_ligue | (à créer) | `04_Modelisation/` | ⚠️ Fiche vide |
| **Elo** : P(A) = 1 / (1 + 10^(−Δ/400)) | (à créer) | `04_Modelisation/` | ⚠️ Fiche vide |
| **Kelly** : f* = (p×c − 1) / (c − 1) | (à créer) | `05_Construction_paris/` ou `06_Risque/` | ⚠️ Fiche vide |
| **Marge combinée** : 1 − ∏(1 − marge_i) | (à créer) | `04_Modelisation/` | ⚠️ Fiche vide |
| **Flat betting** | `flat_betting.md` | `06_Risque/` | ⚠️ Fiche vide |
| **Pourcentage bankroll** | `pourcentage_bankroll.md` | `06_Risque/` | ⚠️ Fiche vide |
| **Système d'unités** | `unites.md` | `06_Risque/` | ⚠️ Fiche vide |
| **Bankroll management** | `bankroll.md` | `06_Risque/` | ⚠️ Fiche vide |

**Conséquence** : Les formules 6 à 9 du cahier des charges d'audit (Poisson, Elo, Kelly, Marge combinée) sont **INVÉRIFIABLES** en l'état. Elles devront être vérifiées lorsque les fiches des dossiers 04, 05 et 06 seront remplies.

---

## 5. Synthèse des erreurs

### 🔴 Erreur critique (blocage selon garde-fous § « formule mathématique fausse »)

| ID | Fiche | Emplacement | Erreur | Correction |
|----|-------|-------------|--------|------------|
| **E-001** | `probabilites_et_cotes.md` | Lignes 29, 33-34 | P=30% → C=3.03 au lieu de 3.33 | Remplacer `3,03` par `3,33` dans le tableau ; supprimer/corriger la ligne `3,33 ≈ 3,03` |
| **E-002** | `marge_bookmaker.md` | Ligne 77 | P=30% → C=3.03 au lieu de 3.33 | Remplacer `3,03` par `3,33` dans le tableau |

### 🟡 Incohérence interne

| ID | Description |
|----|-------------|
| **I-001** | `value_betting.md` (ligne 135) donne la valeur **correcte** `3,33` pour P=30%, tandis que `probabilites_et_cotes.md` et `marge_bookmaker.md` donnent `3,03`. La même formule `C = 1/P` produit deux valeurs différentes dans le même RAG. |

### 📊 Statistiques

| Résultat | Nombre |
|----------|:------:|
| Formules vérifiées | **28** |
| ✅ Correctes | **26** (92.9%) |
| ❌ Erronées | **2** (7.1%) |
| ⚠️ Invérifiables (fiches vides) | **8 formules attendues** |

---

## 6. Conformité au modèle canonique

Les 4 fiches remplies du dossier `01_Fondamentaux` utilisent un **frontmatter simplifié** (5-7 champs) qui ne respecte **pas** le modèle canonique défini dans `00_PRIORITE_REDACTION_OBLIGATOIRE/01-modele-canonique-md.md` (22 champs obligatoires). Champs manquants : `schema`, `id`, `summary`, `document_type`, `lifecycle`, `knowledge_status`, `indexing`, `confidence`, `priority`, `version`, `aliases`, `source_refs`, `dependencies`, `related`, `contradictions`.

⚠️ Ce point concerne la structure documentaire, pas les calculs, mais il est relevé pour conformité avec les garde-fous.

---

## 7. Recommandations

1. **Corriger immédiatement** E-001 et E-002 : remplacer `3,03` par `3,33` dans les deux tableaux de conversion.
2. **Supprimer** la ligne 33-34 de `probabilites_et_cotes.md` qui tente de justifier l'erreur (`3,33 ≈ 3,03`).
3. **Remplir en priorité P0** les dossiers `04_Modelisation` et `06_Risque` pour permettre la vérification des formules Poisson, Elo, Kelly et bankroll.
4. **Mettre à jour** le frontmatter des 4 fiches `01_Fondamentaux` vers le modèle canonique.
5. **Ré-auditer** après correction et après remplissage des dossiers 03-06.

---

*Rapport généré automatiquement. Toute valeur marquée `INFORMATION NON VÉRIFIABLE` correspond à une fiche vide ou à une information absente de la source.*
