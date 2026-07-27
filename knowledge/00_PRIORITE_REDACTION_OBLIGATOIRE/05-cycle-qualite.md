---
schema: rag-football-v1
id: 00-priorite-redaction-obligatoire/cycle-qualite
title: Cycle qualité des fiches RAG
summary: Définit les rôles, états, transitions, livrables d’audit, corrections et critères uniques de validation finale des fiches.
document_type: process
lifecycle: stable
knowledge_status: validated-principle
indexing: active
confidence: high
priority: p0
version: 1.0.0
language: fr
created: 2026-07-25
updated: 2026-07-25
last_verified: 2026-07-25
aliases: []
tags:
  - rag
  - audit
  - quality
  - workflow
  - governance
source_refs:
  - DEC-INTERNAL-0001
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
  - 00-priorite-redaction-obligatoire/regles-rag
  - 00-priorite-redaction-obligatoire/garde-fous
  - 00-priorite-redaction-obligatoire/controle-des-sources
related: []
contradictions: []
---

# Cycle qualité des fiches RAG

## Objectif

Garantir qu’aucune fiche ne devienne `stable` et `active` sans :

- rédaction complète ;
- audit indépendant ;
- réaudit orchestrateur ;
- correction par le rédacteur initial ;
- vérification finale ;
- traçabilité des décisions.

Ce document contient l’unique porte de validation finale.

## Rôles

### Rédacteur

Le rédacteur :

- collecte les sources autorisées ;
- rédige la fiche ;
- applique le modèle canonique ;
- effectue l’autocontrôle ;
- corrige les défauts ;
- documente son apprentissage.

Il ne valide pas définitivement sa propre fiche.

### Auditeur

L’auditeur est différent du rédacteur.

Il :

- contrôle les faits ;
- recalcule les formules ;
- vérifie les sources ;
- contrôle le format RAG ;
- détecte les doublons et contradictions ;
- produit un rapport ;
- ne réécrit pas directement la fiche.

### Orchestrateur

L’orchestrateur :

- vérifie la fiche et l’audit ;
- arbitre les remarques ;
- contrôle la cohérence du corpus ;
- classe les défauts ;
- autorise ou refuse la progression ;
- effectue la validation finale ;
- met à jour le registre de production.

## Registres et emplacements

Arborescence recommandée :

```text
00-priorite-redaction-obligatoire/
_meta/
  registre-production.yaml
  registre-sources.yaml
  registre-contradictions.md
  journal-operations.md
_raw/
_reports/
_archive/
```

Le registre de production conserve :

- identifiant de la fiche ;
- version ;
- rédacteur ;
- auditeur ;
- orchestrateur ;
- état ;
- dates ;
- blocages ;
- décision finale.

Les rapports détaillés sont conservés dans `_reports/`, pas dans les fiches métier.

## États documentaires

Séquence nominale :

```text
draft
→ peer-review
→ orchestrator-review
→ correction
→ final-review
→ stable
```

États complémentaires :

```text
deprecated
archived
```

## Transitions autorisées

| État actuel | État suivant autorisé |
|---|---|
| `draft` | `peer-review` ou `correction` |
| `peer-review` | `orchestrator-review` ou `correction` |
| `orchestrator-review` | `correction` ou `final-review` |
| `correction` | `peer-review`, `orchestrator-review` ou `final-review` selon l’importance des changements |
| `final-review` | `stable`, `correction` ou `archived` |
| `stable` | `correction`, `deprecated` ou `archived` |
| `deprecated` | `archived` ou `correction` |
| `archived` | aucune sans décision explicite de restauration |

## Transitions interdites

Il est interdit de passer :

```text
draft → stable
draft → active
peer-review → stable
peer-review → active
orchestrator-review → active
correction → active
final-review → active sans décision finale
```

Il est également interdit d’activer :

- une hypothèse ;
- une stratégie expérimentale ;
- une information obsolète ;
- un contenu commercial exclu ;
- une fiche soutenue par une source rejetée ;
- une fiche avec un blocage ouvert.

## Étape 1 — Rédaction

### Entrée

- titre de fiche validé ;
- emplacement défini ;
- sources disponibles ou lacunes déclarées.

### Actions

Le rédacteur :

1. applique le modèle canonique ;
2. rédige une fiche autonome ;
3. renseigne `source_refs` ;
4. attribue les statuts ;
5. vérifie les liens ;
6. effectue les calculs ;
7. documente les limites ;
8. applique les garde-fous ;
9. réalise l’autocontrôle.

### Sortie

```yaml
lifecycle: draft
indexing: quarantine
version: 0.x.0
```

## Autocontrôle du rédacteur

Avant transmission :

- [ ] modèle canonique respecté ;
- [ ] sujet unique ;
- [ ] sections remplies ;
- [ ] formules recalculées ;
- [ ] sources référencées ;
- [ ] hypothèses signalées ;
- [ ] limites présentes ;
- [ ] liens contrôlés ;
- [ ] aucun blocage absolu connu ;
- [ ] statuts compatibles.

Un échec impose une correction avant l’audit.

## Étape 2 — Audit collègue

### Principe

L’auditeur inspecte la fiche sans la modifier.

### Contrôles

Il vérifie :

- exactitude des définitions ;
- exactitude des formules ;
- reproductibilité des exemples ;
- concordance des sources ;
- fraîcheur ;
- autonomie ;
- atomicité ;
- vocabulaire ;
- liens ;
- doublons ;
- contradictions ;
- statuts ;
- sécurité.

### Rapport d’audit

Format obligatoire :

```markdown
# Rapport d’audit

## Identification

- Fiche :
- Version :
- Auditeur :
- Date :

## Décision proposée

- [ ] Acceptable
- [ ] Correction mineure
- [ ] Correction majeure
- [ ] Rejet

## Défauts bloquants

| ID | Section | Défaut | Preuve | Correction attendue |
|---|---|---|---|---|

## Défauts importants

| ID | Section | Défaut | Conséquence | Correction attendue |
|---|---|---|---|---|

## Améliorations

- Proposition.

## Contrôle spécialisé

- Format canonique :
- Règles RAG :
- Garde-fous :
- Sources :
- Cohérence du corpus :

## Conclusion

Décision argumentée.
```

### Sortie

```yaml
lifecycle: peer-review
```

Le rapport est enregistré dans `_reports/`.

## Étape 3 — Réaudit orchestrateur

L’orchestrateur examine :

- la fiche ;
- le rapport d’audit ;
- les sources déterminantes ;
- les fiches liées ;
- les contradictions ;
- les règles de gouvernance.

Il vérifie également si l’auditeur :

- a oublié un défaut ;
- a demandé une correction injustifiée ;
- a mal interprété une source ;
- a créé une contradiction avec le corpus.

### Classification des remarques

```text
BLOQUANT
IMPORTANT
AMELIORATION
OPTIONNEL
```

Un point `BLOQUANT` interdit la progression vers `final-review`.

### Sortie

```yaml
lifecycle: orchestrator-review
```

L’orchestrateur produit une liste consolidée de corrections.

## Étape 4 — Correction

Le rédacteur initial corrige la fiche.

Il doit :

1. traiter tous les points bloquants ;
2. traiter les points importants ;
3. documenter les corrections ;
4. justifier toute remarque non appliquée ;
5. incrémenter la version ;
6. vérifier qu’aucune régression n’a été introduite.

### Journal d’apprentissage

Format :

```markdown
# Journal d’apprentissage du rédacteur

## Erreurs identifiées

| Erreur | Cause | Impact |
|---|---|---|

## Corrections appliquées

| Correction | Section | Référence d’audit |
|---|---|---|

## Règles préventives

- Règle à appliquer aux prochaines fiches.

## Remarques non appliquées

| Remarque | Justification |
|---|---|
```

### Choix de la prochaine étape

- modification mineure et ciblée : `final-review` ;
- modification importante : nouvel `orchestrator-review` ;
- réécriture substantielle : nouveau `peer-review`.

## Étape 5 — Validation finale

L’orchestrateur effectue un contrôle complet de la version corrigée.

Il ne se limite pas à vérifier les remarques précédentes.

### Décisions finales

```text
VALIDÉ
VALIDÉ EN QUARANTAINE
RETOUR CORRECTION
REJETÉ
ARCHIVÉ
```

### `VALIDÉ`

Autorise :

```yaml
lifecycle: stable
indexing: active
version: 1.0.0
```

Cette décision est possible uniquement pour `knowledge_status: validated-principle`.

### `VALIDÉ EN QUARANTAINE`

Autorise une documentation stable, mais non opérationnelle.

Exemples :

```yaml
lifecycle: stable
knowledge_status: hypothesis-to-test
indexing: quarantine
```

ou :

```yaml
lifecycle: stable
knowledge_status: experimental-strategy
indexing: quarantine
```

### `RETOUR CORRECTION`

La fiche repasse à `correction`.

### `REJETÉ`

La fiche est réécrite ou déplacée dans `_archive/`.

## Porte unique de validation finale

Avant toute activation, l’orchestrateur vérifie :

- [ ] frontmatter conforme au modèle canonique ;
- [ ] identifiant unique ;
- [ ] nom de fichier conforme ;
- [ ] sujet principal unique ;
- [ ] sections autonomes ;
- [ ] résumé conforme ;
- [ ] tags normalisés ;
- [ ] liens relatifs valides ;
- [ ] formules recalculées ;
- [ ] exemples reproductibles ;
- [ ] faits, hypothèses et stratégies séparés ;
- [ ] sources présentes dans le registre ;
- [ ] sources soutenant réellement les affirmations ;
- [ ] fraîcheur compatible avec l’usage ;
- [ ] droits d’accès respectés ;
- [ ] aucun secret ou contenu interdit ;
- [ ] doublons traités ;
- [ ] contradictions résolues ou compatibles avec le statut ;
- [ ] audit collègue terminé ;
- [ ] réaudit orchestrateur terminé ;
- [ ] corrections appliquées ;
- [ ] journal d’apprentissage présent ;
- [ ] aucun blocage ouvert ;
- [ ] `lifecycle: stable` ;
- [ ] `indexing` compatible avec `knowledge_status`.

Un seul échec empêche `indexing: active`.

## Matrice d’activation

| `knowledge_status` | `lifecycle` final possible | `indexing` |
|---|---|---|
| `validated-principle` | `stable` | `active` ou `quarantine` |
| `hypothesis-to-test` | `stable` | `quarantine` |
| `experimental-strategy` | `stable` | `quarantine` |
| `obsolete-information` | `deprecated` ou `archived` | `excluded` |
| `commercial-excluded` | `archived` | `excluded` |

## Versionnement

Utiliser le versionnement sémantique :

```text
0.x.0 = brouillon
1.0.0 = première version stable
1.0.x = correction mineure
1.x.0 = ajout important compatible
2.0.0 = changement méthodologique ou structurel
```

Une version stable ne doit pas être écrasée sans historique.

## Réouverture d’une fiche stable

Une fiche stable repasse en correction lorsqu’un changement affecte :

- une formule ;
- une règle de marché ;
- une source déterminante ;
- une API ;
- un outil ;
- une décision ;
- un garde-fou ;
- une contradiction ;
- une donnée de référence.

Mettre immédiatement :

```yaml
lifecycle: correction
indexing: quarantine
```

jusqu’à la nouvelle validation.

## Journalisation

Le journal opérationnel conserve :

- date ;
- fiche ;
- action ;
- rôle ;
- version précédente ;
- version suivante ;
- décision ;
- justification.

Emplacement :

```text
_meta/journal-operations.md
```

## Règle finale

Aucune fiche n’entre dans le RAG actif par défaut.

L’activation est une décision explicite de l’orchestrateur après réussite complète de la porte finale.
