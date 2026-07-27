# Note à l'Orchestrateur BreakingBet — Session 1

**De :** sgd-review  
**À :** Orchestrateur BreakingBet  
**Date :** 2026-07-25  
**Objet :** Cadrage après premier audit — 10 fiches livrées, 21 à venir

---

## 🚨 ALERTE PRIORITAIRE

**Toutes les fiches livrées (10/10) ont un frontmatter non conforme.** L'Analyste et le Collecteur ont utilisé un frontmatter simplifié au lieu du modèle canonique complet défini dans `00_PRIORITE_REDACTION_OBLIGATOIRE/01-modele-canonique-md.md`.

C'est ta **première décision** en tant qu'Orchestrateur : corriger maintenant ou payer ×3 plus tard.

---

## ⚡ Décision recommandée : BLOQUER ET CORRIGER

### Étape 1 — STOP (immédiat)

- ❌ **Ne pas lancer** le Mathématicien sur 04_Modelisation
- ❌ **Ne pas lancer** l'Analyste sur 03_Marches
- ❌ **Ne pas lancer** le Gestionnaire sur 05_Construction_paris / 06_Risque
- ⏸️ Mettre en pause toute nouvelle production

### Étape 2 — CORRECTION (session 2)

Renvoyer l'Analyste et le Collecteur en correction avec ces instructions précises :

#### Pour L'ANALYSTE (01_Fondamentaux — 4 fiches) :

```
Copie-colle CE frontmatter EXACT (en remplaçant les valeurs) :

---
schema: rag-football-v1
id: 01-fondamentaux/probabilites-et-cotes
title: Probabilités et Cotes
summary: Définit la relation fondamentale entre cote et probabilité (P=1/C),
        la méthode statistique de pariezmieux.com et la condition de value bet.
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: low
priority: p0
version: 0.1.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: null
aliases: []
tags: [probabilites, cotes, conversion, methode-statistique]
source_refs: [SRC-WEB-PARIEZMIEUX-METHODE-STAT]
dependencies: []
related:
  - 01-fondamentaux/marge-bookmaker
  - 01-fondamentaux/value-betting
contradictions: []
---
```

**Corrections spécifiques à appliquer :**
1. `probabilites_et_cotes.md` : corriger « 1/0,30 = 3,33 ≈ 3,03 (arrondi) » → « Le tableau donne 3,03 (valeur correspondant à ~33% de probabilité) »
2. `probabilites_et_cotes.md` et `marge_bookmaker.md` : ajouter une 2ème URL pariezmieux.com (ex: `rendement_dun_pari.html` déjà utilisé pour value_betting)
3. Ajouter les sections obligatoires manquantes : `## Objectif`, `## Définition`

#### Pour le COLLECTEUR (02_Donnees_football — 6 fiches) :

```
Copie-colle CE frontmatter EXACT :

---
schema: rag-football-v1
id: 02-donnees-football/xg-xga-xpts
title: Expected Goals (xG), xGA et Expected Points (xPTS)
summary: Définit les expected goals offensifs et défensifs, leur calcul
        probabiliste et leur utilisation pour les paris over/under et
        l'évaluation de la chance/malchance d'une équipe.
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: low
priority: p0
version: 0.1.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: null
aliases: []
tags: [xg, xga, xpts, expected-goals, statistiques-avancees]
source_refs: [SRC-WEB-PARIEZMIEUX-XG]
dependencies: []
related:
  - 02-donnees-football/resultats-forme
  - 03-marches/over-under
contradictions: []
---
```

**Corrections spécifiques :**
1. Supprimer les champs inventés : `fiche`, `source`, `date_extraction`, `statut`
2. Supprimer la section `## Source` redondante (les métadonnées sont dans le frontmatter)
3. Ajouter les sections obligatoires manquantes

### Étape 3 — VALIDATION (après correction)

Tu vérifies chaque fiche corrigée contre les 24 critères de la porte finale :
1. Frontmatter canonique ✓
2. ID unique ✓
3. Sujet unique ✓
4. Sections autonomes ✓
5. Résumé conforme ✓
6. Tags normalisés ✓
7. Liens relatifs valides ✓
8. Formules recalculées ✓
...etc.

Si un seul critère échoue → retour en correction.

### Étape 4 — REPRISE (session 3+)

Une fois les 10 fiches corrigées et validées, lancer dans l'ordre :
- Mathématicien → 04_Modelisation (5 fiches, P0)
- Analyste → 03_Marches (8 fiches, P1)
- Gestionnaire → 05_Construction_paris + 06_Risque (8 fiches, P1)

---

## ⚠️ POINT D'ATTENTION : Assignations contradictoires

Il y a une **incohérence** entre les briefings et l'INDEX.md :

| Dossier | INDEX.md | Briefing Orchestrateur | Briefing Analyste |
|---------|----------|------------------------|-------------------|
| 01_Fondamentaux | Analyste | Mathématicien | Analyste |
| 03_Marches | Analyste | Collecteur | Analyste |
| 05_Construction_paris | Gestionnaire | Mathématicien | — |

**Tu dois trancher.** Ma recommandation : suivre l'INDEX.md qui est la source de vérité (défini dans le KB). Le briefing Orchestrateur contient des erreurs d'assignation. L'Analyste reste sur 01_Fondamentaux et 03_Marches. Le Mathématicien reste sur 04_Modelisation.

---

## 📋 CHECKLIST ORCHESTRATEUR — Session 2

- [ ] Renvoyer l'Analyste en correction (4 fiches, instructions ci-dessus)
- [ ] Renvoyer le Collecteur en correction (6 fiches, instructions ci-dessus)
- [ ] Vérifier chaque fiche corrigée contre les 24 critères
- [ ] Mettre à jour `_meta/registre-production.yaml`
- [ ] Mettre à jour `_meta/journal-operations.md`
- [ ] Trancher le conflit d'assignation Analyste/Mathématicien/Collecteur
- [ ] Distribuer le frontmatter canonique au Mathématicien et Gestionnaire (avant qu'ils ne commencent)

---

## 📊 RAPPEL — Ne rien laisser passer

```
Frontmatter incomplet → REJET
Formule fausse → RETOUR
Invention → RECADRAGE
Auto-validation → INVALIDATION
Aucune exception. Aucun passe-droit.
```

Tu es le gardien. Sois implacable.

---
*Rédigé par sgd-review. Rapport complet : `_audit/audit-2026-07-25-session-1.md`*
