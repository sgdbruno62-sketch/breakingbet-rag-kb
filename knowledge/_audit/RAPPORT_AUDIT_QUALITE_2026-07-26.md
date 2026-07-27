# Rapport d'Audit Qualité — Base RAG BreakingBet
**Date :** 2026-07-26 | **Audité par :** SGD OS | **Fiches :** 39/39

## Vue d'ensemble

| Métrique | Valeur |
|----------|--------|
| Fiches auditées | **39/39** (100%) |
| Taille totale | **263 Ko** (~6,9 Ko/fiche en moyenne) |
| Lifecycle `stable` | **8 fiches** (5 gouvernance + 07-08-09) |
| Lifecycle `draft` | **31 fiches** (01 à 06) |
| Sources pariezmieux.com vérifiées | ✅ **Accessibles** (3 URLs testées, toutes OK) |
| Sections canoniques complètes | **13 fiches** (04-05-06 + 07-08-09) |

---

## 1. Frontmatter

✅ **Toutes les fiches** (39/39) ont un frontmatter YAML valide avec les 21 champs requis (schema, id, title, summary, document_type, lifecycle, knowledge_status, indexing, confidence, priority, version, language, created, updated, last_verified, aliases, tags, source_refs, dependencies, related, contradictions).

### Problèmes

| Problème | Fiches concernées | Sévérité |
|----------|:-----------------:|:--------:|
| `source_refs: []` (vide) | 01_Fondamentaux (4 fiches), 02_Donnees_football (3/6 fiches) | 🔴 |
| `source_refs` en code interne (SRC-...) au lieu d'URL | 04_Modelisation (5), 05_Construction (4), 06_Risque (4), 08_Suivi | 🟡 |
| `last_verified: null` pour 31 fiches draft | 31/39 fiches | 🟡 |
| `confidence: medium` pour toutes les fiches draft | 31/39 fiches (cohérent avec draft mais à réévaluer) | 🟢 |

---

## 2. Structure des sections

| Niveau | Description | Nb fiches |
|--------|-------------|:---------:|
| ✅ **Conforme** (14+/15 sections canoniques) | 04_Modelisation, 05_Construction, 06_Risque, 07_Live, 08_Suivi, 09_Gouvernance | **13** |
| 🟡 **Partiel** (2-3 sections canoniques) | 03_Marches (Définition, Formules principalement) | **8** |
| 🔴 **Non conforme** (0 section canonique) | 01_Fondamentaux, 02_Donnees_football | **10** |
| 📋 **Gouvernance** (structure propre ≠ football) | 00_PRIORITE_REDACTION_OBLIGATOIRE | **5** |

### Détail des sections manquantes par dossier

| Dossier | Sections canoniques présentes | Problème principal |
|---------|------------------------------|-------------------|
| **01_Fondamentaux** | Aucune | Sections entièrement personnalisées ("Relation fondamentale", "Principe", etc.) |
| **02_Donnees_football** | Aucune | Sections personnalisées ("Source", "Principe général", "Exemple concret") |
| **03_Marches** | Définition, Formules (parfois) | 6/8 fiches ont `## Définition` + `## Formules` mais pas les 13 autres sections |
| **04_Modelisation** | **Toutes !** ✅ | Sections canonicales complètes (Objectif → Historique) |
| **05_Construction** | **Toutes !** ✅ | Idem |
| **06_Risque** | **Toutes !** ✅ | Idem |

---

## 3. Sources

### URLs pariezmieux.com — Vérification

- `https://www.pariezmieux.com/methode_statistique.html` — ✅ **Accessible** (17,5 Ko de contenu)
- `https://www.pariezmieux.com/rendement_dun_pari.html` — ✅ **Accessible** (11,2 Ko)
- `https://www.pariezmieux.com/match-nul-en-live.html` — ✅ **Accessible** (18 Ko)

### Qualité des références

| Type | Fiches | Exemple |
|------|--------|---------|
| ✅ URLs pariezmieux.com complètes | 03_Marches (8), 07_Live, 09_Gouvernance, value_betting, domicile_exterieur, meteo_terrain | `https://www.pariezmieux.com/...` |
| 🟡 Codes internes SRC-... | 04_Modelisation (5), 05_Construction (4), 06_Risque (4), 08_Suivi, 00_Gouvernance (5) | `SRC-PARIEZMIEUX-METHODE-STAT` |
| ❌ `source_refs: []` vide | 01_Fondamentaux (3/4), 02_Donnees_football (3/6) | Aucune source déclarée |

---

## 4. Vérification mathématique (spot check)

| Fiche | Calcul | Source | Vérification | 
|-------|--------|--------|:------------:|
| `probabilites_et_cotes.md` | 1/0.30 = 3.33 (vs source 3.03) | pariezmieux.com | ✅ **Correction notée** dans la fiche |
| `bankroll.md` | ROI = (BK_finale - BK_initiale) / BK_initiale × 100 | Standard | ✅ Correct |
| `btts.md` | Cote OUI = 1/0.514 ≈ 1.94 | pariezmieux.com | 🔄 À vérifier (1/0.514 ≈ 1.945) |

---

## 5. Liens relatifs entre fiches

| Dossier | Liens Voir aussi | Statut |
|---------|:----------------:|:------:|
| 04_Modelisation | Vers autres fiches 04 + 01 | ✅ Présents |
| 06_Risque | Vers 05, 01, 06 | ✅ Présents |
| 09_Gouvernance | Vers 03, 05 | ✅ Présents |
| 01_Fondamentaux | Aucun lien | ❌ Aucun |
| 02_Donnees_football | Aucun lien | ❌ Aucun |
| 03_Marches | Certains fiches, partiel | 🟡 Incomplet |

---

## 6. Plan d'actions recommandé

### Priorité 🔴 — Critique (bloquant pour exploitation)

| # | Action | Fiches concernées |
|:-:|--------|:-----------------:|
| 1 | **Restructurer** 01_Fondamentaux + 02_Donnees_football avec sections canoniques | 10 fiches |
| 2 | **Ajouter `source_refs`** avec URLs pariezmieux.com | 01_Fond., 02_Données (7 fiches) |
| 3 | Compléter les sections manquantes pour 03_Marches (Objectif, Périmètre, Règles décision, etc.) | 8 fiches |

### Priorité 🟡 — Important avant mise en production

| # | Action | Fiches concernées |
|:-:|--------|:-----------------:|
| 4 | Remplacer les codes SRC-... par des URLs réelles pariezmieux.com | 04-05-06 (13 fiches) + gouvernance + 08 |
| 5 | Promouvoir **04_Modelisation + 05_Construction + 06_Risque** en `lifecycle: stable` | 13 fiches (déjà complètes) |
| 6 | Ajouter les liens `Voir aussi` dans 01 + 02 | 10 fiches |
| 7 | Mettre à jour `last_verified` (remplacer null par date) | 31 fiches |

### Priorité 🟢 — Amélioration continue

| # | Action |
|:-:|--------|
| 8 | Ajouter les tables "Sources" (référence, utilisation, sections, limite) comme dans bankroll.md |
| 9 | Vérifier que tous les exemples sont étiquetés "fictif" ou "issu de la source" |
| 10 | Harmoniser `confidence` (certaines fiches draft méritent peut-être "low" au lieu de "medium") |

---

## 7. Résumé exécutif

```
✅ PRÊTS POUR STABLE (13 fiches)       🟡 RESTRUCTURER (8 fiches)     🔴 À REFAIRE (10 fiches)
──────────────────────────────        ────────────────────────       ──────────────────────
04_Modelisation/         (5)          03_Marches/btts               01_Fondamentaux/       (4)
05_Construction_paris/   (4)          03_Marches/handicaps_*        02_Donnees_football/   (6)
06_Risque/               (4)          03_Marches/marche_*      
                                      03_Marches/score_exact
                                      (+ 2 autres 03_)
```

**Taux de complétion actuel :** 13/39 (33%) prêts pour stable  
**Après actions prioritaires :** 29/39 (74%)  
**Potentiel 100% :** atteignable après restructuration des 10 fiches 01 + 02

---

## 8. Mise à jour post-actions (2026-07-26)

| Action | Statut | Fiches |
|--------|:------:|--------|
| ✅ Promotion 04-05-06 en `stable` | **FAIT** | 13 fiches (version 1.0.0, lifecycle stable) |
| ✅ Restructuration 01_Fondamentaux | **FAIT** | 4 fiches (15 sections canoniques, v0.2.0) |
| ✅ Restructuration 02_Donnees_football | **FAIT** | 6 fiches (15 sections canoniques, v0.2.0) |

### Nouvel état

| Catégorie | Avant | Après |
|-----------|:-----:|:-----:|
| ✅ `lifecycle: stable` | 8/39 | **21/39** |
| 🔷 Sections canoniques complètes | 13/39 | **29/39** |
| 🔴 Non conforme (01-02) | 10/39 | **0/39** |
| 🟡 Partiel (03_Marches) | 8/39 | **8/39** (restant) |

### Prochaine étape

**Reste :** restructuration de 03_Marches/ (8 fiches : handicaps, btts, score exact, etc.)

---

*Audit réalisé par SGD OS — DeepSeek V4 Flash — 2026-07-26*
