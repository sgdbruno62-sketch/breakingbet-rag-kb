# Rapport d'Audit BreakingBet — Session 1

- **Date** : 2026-07-25
- **Auditeur** : sgd-review
- **Périmètre** : 31 fiches RAG (01_Fondamentaux → 06_Risque)
- **Source unique autorisée** : pariezmieux.com

---

## 📊 ÉTAT GLOBAL

| Dossier | Fiches | Remplies | Vides | Agent | Statut |
|---------|:------:|:--------:|:-----:|-------|:------:|
| 01_Fondamentaux | 4 | **4** ✅ | 0 | Analyste | Livré |
| 02_Donnees_football | 6 | **6** ✅ | 0 | Collecteur | Livré |
| 03_Marches | 8 | 0 | **8** ❌ | Analyste | Non livré |
| 04_Modelisation | 5 | 0 | **5** ❌ | Mathématicien | Non livré |
| 05_Construction_paris | 4 | 0 | **4** ❌ | Gestionnaire | Non livré |
| 06_Risque | 4 | 0 | **4** ❌ | Gestionnaire | Non livré |
| **TOTAL** | **31** | **10** | **21** | — | 32% |

---

## 🔴 PROBLÈME BLOQUANT — Frontmatter non conforme (TOUTES les fiches)

**Toutes les fiches** des dossiers 01_Fondamentaux et 02_Donnees_football utilisent un frontmatter simplifié qui **ne respecte pas le modèle canonique** défini dans `00_PRIORITE_REDACTION_OBLIGATOIRE/01-modele-canonique-md.md`.

### Ce qui est exigé (modèle canonique) :

```yaml
---
schema: rag-football-v1
id: domaine/nom-canonique
title: Titre clair et autonome
summary: Résumé autonome de 60 mots maximum
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: low
priority: p1
version: 0.1.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: null
aliases: []
tags: []
source_refs: []
dependencies: []
related: []
contradictions: []
---
```

### Comparaison par dossier

#### 01_Fondamentaux (Analyste) — Frontmatter utilisé :

```yaml
---
title: "..."
date: 2026-07-25
tags: [...]
urls:
  - "..."
---
```

**Champs manquants** : `schema`, `id`, `summary`, `document_type`, `lifecycle`, `knowledge_status`, `indexing`, `confidence`, `priority`, `version`, `language`, `created`, `updated`, `last_verified`, `aliases`, `source_refs`, `dependencies`, `related`, `contradictions`.

**Erreur** : `urls` au lieu de `source_refs`, pas d'identifiant source dans le registre central.

#### 02_Donnees_football (Collecteur) — Frontmatter utilisé :

```yaml
---
title: "..."
fiche: "..."
source: "..."
date_extraction: "2026-07-25"
statut: "..."
tags: [...]
---
```

**Champs manquants** : identiques à 01_Fondamentaux + champs inventés (`fiche`, `source`, `date_extraction`, `statut`) non prévus par le modèle canonique.

### Décision : 🔴 REJET — Correction obligatoire avant tout avancement

Toutes les fiches doivent être mises à jour avec le frontmatter canonique complet. C'est la **première porte de validation** définie dans le cycle qualité.

---

## 🔴 DÉFAUTS BLOQUANTS PAR FICHE

### 01_Fondamentaux/probabilites_et_cotes.md
| ID | Gravité | Description |
|----|---------|-------------|
| F01 | 🔴 | Frontmatter non conforme — utiliser le modèle canonique complet |
| F02 | 🔴 | Une seule URL (`methode_statistique.html`) — INDEX.md exige ≥2 URLs |
| F03 | ⚠️ | Erreur dans l'exemple : « 1/0,30 = 3,33 ≈ 3,03 (arrondi) » est incorrect. 1/0,30 = 3,33, pas 3,03. Le tableau source utilise probablement 1/0,33 ≈ 3,03. Corriger en : « le tableau donne 3,03 (valeur arrondie correspondant à une probabilité de ~33%) » |
| F04 | ⚠️ | Pas de section `## Objectif`, `## Définition`, `## Périmètre`, `## Limites` — structure obligatoire incomplète |
| F05 | ⚠️ | Pas de `summary` (résumé de routage 60 mots) |

### 01_Fondamentaux/marge_bookmaker.md
| ID | Gravité | Description |
|----|---------|-------------|
| F06 | 🔴 | Frontmatter non conforme |
| F07 | 🔴 | Une seule URL — ≥2 exigées |
| F08 | ⚠️ | Structure obligatoire incomplète (manque Objectif, Définition, Périmètre, etc.) |
| F09 | ✅ | Formules correctes : Marge = (Σ 1/Ci - 1) × 100, P_corrigée vérifiée |
| F10 | ✅ | Exemple recalculé : 1/1,90 + 1/3,35 + 1/4,20 = 0,5263 + 0,2985 + 0,2381 = 1,0629 → marge 6,29% ✓ |

### 01_Fondamentaux/value_betting.md
| ID | Gravité | Description |
|----|---------|-------------|
| F11 | 🔴 | Frontmatter non conforme |
| F12 | 🔴 | Une seule URL (`rendement_dun_pari.html`) — ≥2 exigées |
| F13 | ⚠️ | Structure obligatoire incomplète |
| F14 | ✅ | Formules vérifiées : R=C-1, Profit=(C-1)×M, E=P_réelle×C-1 — correctes |
| F15 | ✅ | Exemple Real Madrid : E = 0,75×1,50-1 = 0,125 → +12,5% ✓ |

### 01_Fondamentaux/types_de_paris.md
| ID | Gravité | Description |
|----|---------|-------------|
| F16 | 🔴 | Frontmatter non conforme |
| F17 | 🔴 | Une seule URL (`les_differents_types_de_paris.html`) — ≥2 exigées |
| F18 | ⚠️ | Structure obligatoire incomplète — bien que le contenu soit exhaustif et fidèle à la source |
| F19 | ✅ | Contenu fidèle à la source, 15 types de paris bien classés |
| F20 | ✅ | Pas d'invention détectée |

### 02_Donnees_football/xg_xga_xpts.md
| ID | Gravité | Description |
|----|---------|-------------|
| F21 | 🔴 | Frontmatter non conforme (champs inventés : `fiche`, `source`, `date_extraction`, `statut`) |
| F22 | 🔴 | URL dans le champ `source` au lieu de `source_refs` — pas d'identifiant dans le registre central |
| F23 | ⚠️ | Structure obligatoire incomplète |
| F24 | ✅ | Contenu fidèle à la source `expected-goals.html` |
| F25 | ✅ | Exemple Monaco/Lyon bien retranscrit |

### 02_Donnees_football/resultats_forme.md
| ID | Gravité | Description |
|----|---------|-------------|
| F26 | 🔴 | Frontmatter non conforme |
| F27 | ⚠️ | Un peu court (51 lignes) — pourrait bénéficier d'exemples supplémentaires |
| F28 | ✅ | Extrait fidèle de la source `methode_statistique.html` |
| F29 | ✅ | Pondération 50% / 25% / 25% correctement retranscrite |

### 02_Donnees_football/domicile_exterieur.md
| ID | Gravité | Description |
|----|---------|-------------|
| F30 | 🔴 | Frontmatter non conforme + statut "partiel" non standard |
| F31 | ✅ | **Excellent** : signale correctement que la source ne couvre pas le sujet (« information non disponible ») |
| F32 | ⚠️ | Très court (41 lignes) — mais justifié par l'absence de contenu dans la source |

### 02_Donnees_football/compositions_absences.md
| ID | Gravité | Description |
|----|---------|-------------|
| F33 | 🔴 | Frontmatter non conforme |
| F34 | ✅ | Contenu riche et bien structuré, fidèle à l'exemple Man Utd/Chelsea |
| F35 | ✅ | Les 7 critères d'analyse sont correctement extraits de la source |
| F36 | ✅ | Signale « information non disponible » pour les outils de composition |

### 02_Donnees_football/contexte_motivation.md
| ID | Gravité | Description |
|----|---------|-------------|
| F37 | 🔴 | Frontmatter non conforme |
| F38 | ✅ | Excellent travail d'extraction : 8 facteurs de contexte identifiés |
| F39 | ✅ | Tableau des éléments de contexte détaillé et fidèle à la source |

### 02_Donnees_football/meteo_terrain.md
| ID | Gravité | Description |
|----|---------|-------------|
| F40 | 🔴 | Frontmatter non conforme + statut "non_couvert" non standard |
| F41 | ✅ | **Excellent** : signale honnêtement que la source ne couvre pas le sujet football |
| F42 | ⚠️ | La section « Pistes » contient du contenu non sourcé depuis pariezmieux.com — acceptable car clairement signalé comme tel, mais à isoler plus explicitement |

---

## 🟢 CE QUI EST BIEN

1. **Pas d'invention** — Aucun chiffre, formule, date ou affirmation inventé détecté. Les deux agents respectent la règle absolue.
2. **Extraction fidèle** — Le contenu correspond aux pages sources de pariezmieux.com.
3. **Honnêteté intellectuelle** — Le Collecteur signale correctement quand la source ne couvre pas un sujet (domicile_exterieur → "information non disponible", meteo_terrain → "source ne couvre pas").
4. **Formules correctes** — Les formules mathématiques sont correctement retranscrites et recalculées (marge 6,29%, espérance +12,5%).
5. **Qualité rédactionnelle** — Français clair, synthétique, bien structuré.
6. **Pas de doublon** — Aucun doublon détecté entre les fiches existantes.
7. **Respect des URLs** — Tous les liens pointent bien vers pariezmieux.com.

---

## 📋 PLAN DE CORRECTION

### Priorité P0 — Avant toute nouvelle fiche

**Pour l'Analyste (01_Fondamentaux) :**
1. Reprendre les 4 fiches et appliquer le frontmatter canonique complet
2. Ajouter au moins une 2ème URL pariezmieux.com par fiche
3. Corriger l'erreur mathématique dans `probabilites_et_cotes.md` (1/0,30 ≠ 3,03)
4. Ajouter les sections obligatoires manquantes (Objectif, Définition, Limites, etc.)

**Pour le Collecteur (02_Donnees_football) :**
1. Reprendre les 6 fiches et appliquer le frontmatter canonique complet
2. Remplacer les champs inventés (`fiche`, `source`, `date_extraction`, `statut`) par les champs canoniques
3. Supprimer la section `## Source` redondante (les métadonnées sont dans le frontmatter)
4. Ajouter les sections obligatoires manquantes

### Pour l'Orchestrateur — Instructions

1. **BLOQUER immédiatement** toute production de nouvelles fiches
2. **Renvoyer en correction** les 10 fiches livrées avec le présent rapport
3. **Distribuer le modèle canonique** à TOUS les agents — ils doivent imprimer le frontmatter exact
4. **Ne pas lancer** 03_Marches, 04_Modelisation, 05_Construction_paris, 06_Risque tant que les corrections P0 ne sont pas validées
5. Vérifier que le Mathématicien et le Gestionnaire ont bien lu la gouvernance AVANT de commencer

---

## 📊 MÉTRIQUES DE QUALITÉ

| Critère | 01_Fondamentaux | 02_Donnees_football |
|---------|:---:|:---:|
| Frontmatter conforme | ❌ 0/4 | ❌ 0/6 |
| ≥2 URLs sources | ❌ 0/4 | ❌ 0/6 |
| Contenu fidèle source | ✅ 4/4 | ✅ 6/6 |
| Pas d'invention | ✅ 4/4 | ✅ 6/6 |
| Formules correctes | ✅ 3/3 | N/A |
| Structure canonique | ❌ 0/4 | ❌ 0/6 |
| Signalement lacunes | N/A | ✅ 2/2 |
| Français clair | ✅ 4/4 | ✅ 6/6 |
| Pas de doublon | ✅ 4/4 | ✅ 6/6 |

---

## 🔮 PROCHAINES ÉTAPES (Recommandations à l'Orchestrateur)

1. **Session 2 — Correction** : Analyste et Collecteur corrigent leurs 10 fiches (frontmatter + structure)
2. **Session 3 — Reprise** : Après validation des corrections, lancer le Mathématicien sur 04_Modelisation
3. **Session 4 — Parallélisation** : Analyste sur 03_Marches + Gestionnaire sur 05_Construction_paris
4. **Session 5 — Finalisation** : Gestionnaire sur 06_Risque

**Risque identifié** : Si le frontmatter n'est pas corrigé maintenant, les 21 fiches restantes seront produites avec le même défaut → coût de correction multiplié par 3.

---

*Rapport généré automatiquement par sgd-review. Prochaine vérification après correction.*
