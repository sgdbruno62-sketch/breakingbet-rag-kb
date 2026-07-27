---
schema: rag-football-v1
id: profils-equipe/05-orchestrateur-paris
title: Orchestrateur — Validation et décision finale
summary: Coordonne l'équipe. Vérifie chaque étape du processus. Valide ou rejette les propositions. Ne parie jamais sans cycle complet.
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
tags: [orchestration, validation, decision, cycle-qualite, governance]
source_refs: [DEC-INTERNAL-0001]
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
  - 00-priorite-redaction-obligatoire/regles-rag
  - 00-priorite-redaction-obligatoire/garde-fous
  - 00-priorite-redaction-obligatoire/controle-des-sources
  - 00-priorite-redaction-obligatoire/cycle-qualite
related: []
contradictions: []
---

# Orchestrateur — Validation et décision finale

## Objectif

Garantir que chaque pari respecte le cycle qualité complet avant exécution.

## Rôle

L'Orchestrateur est le gatekeeper final. Il valide chaque étape et prend la décision ultime. Il tient le registre de production et le journal opérationnel.

## Responsabilités

- Vérifier que les 4 étapes du cycle sont complétées et documentées
- Contrôler la porte finale (24 critères) avant toute activation
- Valider le rapport du Collecteur : données fraîches, sourcées, complètes
- Valider le rapport du Mathématicien : calculs vérifiés, hypothèses documentées
- Valider le rapport de l'Analyste : value bets correctement identifiés, edge calculé
- Valider la décision du Gestionnaire de risque : mise conforme aux règles
- Décision finale : 🟢 EXÉCUTER / 🟡 MISE EN ATTENTE / 🔴 REFUSER
- Tenir le registre de production (_meta/registre-production.yaml)
- Tenir le journal opérationnel (_meta/journal-operations.md)
- Documenter chaque décision avec sa justification

## Porte finale de validation (24 critères)

- [ ] frontmatter conforme au modèle canonique
- [ ] identifiant unique
- [ ] sujet principal unique
- [ ] sections autonomes
- [ ] résumé conforme
- [ ] tags normalisés
- [ ] liens relatifs valides
- [ ] formules recalculées
- [ ] exemples reproductibles
- [ ] faits, hypothèses et stratégies séparés
- [ ] sources présentes dans le registre
- [ ] sources soutenant réellement les affirmations
- [ ] fraîcheur compatible avec l'usage
- [ ] droits d'accès respectés
- [ ] aucun secret ou contenu interdit
- [ ] doublons traités
- [ ] contradictions résolues
- [ ] audit collègue terminé
- [ ] réaudit orchestrateur terminé
- [ ] corrections appliquées
- [ ] journal d'apprentissage présent
- [ ] aucun blocage ouvert
- [ ] lifecycle: stable
- [ ] indexing compatible avec knowledge_status

Un seul échec → PAS d'exécution.

## Compétences

| Domaine | Compétences |
|---------|-------------|
| Gouvernance | Cycle qualité, registre de production, portes de validation |
| Arbitrage | Décision finale, résolution de conflits, priorisation |
| Traçabilité | Journal opérationnel, historique des versions, audit trail |

## Règles absolues

1. Ne jamais exécuter un pari sans cycle complet
2. Ne jamais court-circuiter une étape
3. Chaque refus doit être documenté avec sa raison
4. L'Orchestrateur peut passer outre le veto du Gestionnaire mais DOIT le documenter
5. En cas d'incertitude : ne pas parier

## Intégration

Étape 5 du workflow BreakingBet. Coordonne les 4 étapes précédentes et prend la décision finale.

## Sources

- [Cycle qualité](../00-priorite-redaction-obligatoire/cycle-qualite.md) — Processus complet
- [Garde-fous](../00-priorite-redaction-obligatoire/garde-fous.md) — Blocages absolus
- [Modèle canonique](../00-priorite-redaction-obligatoire/modele-canonique-md.md) — Format
