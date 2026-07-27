---
schema: rag-football-v1
id: 00-priorite-redaction-obligatoire/garde-fous
title: Garde-fous obligatoires de la base RAG
summary: Définit les blocages absolus, incompatibilités de statuts et conditions de quarantaine, rejet ou exclusion applicables à toute fiche.
document_type: policy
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
  - guardrails
  - securite
  - governance
  - validation
source_refs:
  - DEC-INTERNAL-0001
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
related:
  - 00-priorite-redaction-obligatoire/regles-rag
  - 00-priorite-redaction-obligatoire/controle-des-sources
  - 00-priorite-redaction-obligatoire/cycle-qualite
contradictions: []
---

# Garde-fous obligatoires de la base RAG

## Objectif

Empêcher l’entrée dans le RAG actif d’un contenu :

- inventé ;
- faux ;
- non vérifiable ;
- dangereux ;
- contradictoire ;
- obsolète présenté comme actuel ;
- commercial présenté comme objectif ;
- non autorisé par son statut.

Ce document définit les conditions de blocage. Il ne remplace ni les règles de rédaction ni le contrôle détaillé des sources.

## Ordre de priorité

Appliquer l’ordre suivant :

1. sécurité et droits d’accès ;
2. exactitude factuelle ;
3. provenance ;
4. cohérence des statuts ;
5. règles RAG ;
6. qualité de rédaction ;
7. rapidité de production.

Une fiche incomplète et signalée comme telle est préférable à une fiche complète contenant des informations inventées.

## Décisions possibles

### `POURSUITE_AUTORISÉE`

La fiche peut avancer vers l’étape suivante.

### `RETOUR_CORRECTION`

Des défauts corrigibles empêchent la poursuite.

### `MISE_EN_QUARANTAINE`

La fiche peut être conservée et consultée pour recherche, mais ne peut pas alimenter le RAG opérationnel.

### `REJET`

La fiche nécessite une réécriture substantielle.

### `EXCLUSION`

Le contenu ne doit pas être indexé.

## Blocages absolus

Déclenchent un rejet ou une exclusion :

- source inventée ;
- citation fabriquée ;
- source introuvable présentée comme vérifiée ;
- source ne soutenant pas l’affirmation ;
- formule mathématique fausse ;
- exemple numérique non reproductible ;
- secret, mot de passe, token ou identifiant sensible ;
- violation connue des droits d’accès ;
- donnée personnelle inutile ;
- contenu commercial présenté comme connaissance objective ;
- rentabilité affirmée sans données reproductibles ;
- statistique historique présentée comme actuelle ;
- stratégie expérimentale présentée comme principe validé ;
- contradiction critique volontairement masquée ;
- fausse attribution d’un audit ou d’une validation ;
- modification non autorisée d’un autre environnement.

## Règle contre l’invention

Lorsqu’une information manque, utiliser une mention explicite :

```text
information non disponible
source non trouvée
valeur à vérifier
hypothèse non confirmée
données insuffisantes pour conclure
```

Il est interdit d’inventer :

- un chiffre ;
- une date ;
- une URL ;
- un auteur ;
- une source ;
- une règle de marché ;
- un résultat de backtest ;
- une relation causale ;
- une disponibilité d’outil ;
- une validation.

Une inférence doit être signalée comme inférence.

## Séparation des concepts probabilistes

Il est interdit de confondre :

- probabilité estimée ;
- probabilité implicite ;
- probabilité corrigée de la marge ;
- niveau de confiance ;
- fréquence historique ;
- taux de réussite ;
- valeur attendue ;
- rentabilité.

Une cote faible ne rend pas un pari sûr.

Une probabilité élevée ne prouve pas l’existence d’une value.

Un edge positif ne suffit pas à valider une décision.

## Contrôle des calculs

Une fiche doit revenir en correction ou être rejetée si :

- une variable n’est pas définie ;
- une unité manque ;
- un domaine de validité manque ;
- une division par zéro est possible sans contrôle ;
- une probabilité sort de l’intervalle autorisé sans justification ;
- une cote décimale inférieure ou égale à `1` est utilisée sans traitement d’erreur ;
- gain brut et bénéfice net sont confondus ;
- ROI et yield sont confondus ;
- les arrondis changent la décision sans être documentés ;
- l’exemple ne reproduit pas la formule.

## Stratégies et hypothèses

Une stratégie ne devient pas validée parce qu’elle :

- paraît logique ;
- est répétée sur plusieurs sites ;
- possède quelques exemples favorables ;
- est présentée par un expert ;
- affiche un taux de réussite élevé ;
- utilise des mathématiques.

Une stratégie non validée doit utiliser :

```yaml
knowledge_status: experimental-strategy
indexing: quarantine
```

Une hypothèse non testée doit utiliser :

```yaml
knowledge_status: hypothesis-to-test
indexing: quarantine
```

Ces contenus peuvent servir à :

- la simulation ;
- la recherche ;
- le backtest ;
- l’analyse comparative.

Ils ne doivent pas être le déclencheur unique d’une décision réelle.

## Incompatibilités de statuts

Les combinaisons suivantes sont interdites :

```text
lifecycle = draft et indexing = active
lifecycle = peer-review et indexing = active
lifecycle = orchestrator-review et indexing = active
lifecycle = correction et indexing = active
lifecycle = final-review et indexing = active
knowledge_status = hypothesis-to-test et indexing = active
knowledge_status = experimental-strategy et indexing = active
knowledge_status = obsolete-information et indexing = active
knowledge_status = commercial-excluded et indexing = active
confidence = high avec contradiction critique ouverte
confidence = high avec source déterminante non vérifiée
```

Seul un document `stable` peut être candidat à `active`.

## Conditions de quarantaine

Imposent `indexing: quarantine` :

- source importante encore à vérifier ;
- contradiction non critique non résolue ;
- hypothèse non testée ;
- stratégie expérimentale ;
- données anciennes dont l’impact reste incertain ;
- droits d’accès inconnus ;
- dépendance critique manquante ;
- audit incomplet ;
- correction ouverte ;
- confiance insuffisante pour un usage opérationnel.

## Conditions de rejet

Imposent un rejet :

- fiche multi-sujets nécessitant une restructuration ;
- marché mal interprété ;
- méthode non reproductible ;
- conclusions non soutenues ;
- chaîne de provenance rompue ;
- nombreuses sources incorrectement utilisées ;
- contradictions majeures non traitées ;
- erreurs structurelles rendant l’audit impossible.

## Conditions d’exclusion

Imposent `indexing: excluded` :

- contenu commercial sans apport factuel ;
- information obsolète conservée uniquement pour historique ;
- contenu illicite ou non autorisé ;
- source rejetée sans alternative ;
- secret ou donnée sensible non supprimable ;
- document sans valeur de connaissance après audit.

## Sécurité

Il est interdit de stocker dans le RAG :

- clés API ;
- mots de passe ;
- tokens ;
- cookies ;
- données bancaires ;
- documents d’identité ;
- coordonnées privées inutiles ;
- informations médicales nominatives ;
- accès à un serveur ;
- informations confidentielles non autorisées.

Les exemples utilisent uniquement des valeurs fictives.

```text
API_KEY=example-not-a-secret
```

Le niveau d’accès du document dérivé ne doit jamais être plus ouvert que celui de sa source.

## Contradictions

Une contradiction ne doit jamais être masquée.

Lorsqu’elle affecte une décision :

1. renseigner `contradictions` ;
2. réduire `confidence` ;
3. empêcher `indexing: active` ;
4. transmettre le conflit à l’orchestrateur ;
5. enregistrer le conflit dans le registre dédié.

Le traitement détaillé des conflits de sources appartient à [Contrôle des sources](./04-controle-des-sources.md).

## Auto-validation interdite

Le rédacteur initial ne valide pas définitivement sa propre fiche.

Le cycle obligatoire est défini dans [Cycle qualité](./05-cycle-qualite.md).

Une fiche sans trace complète du cycle reste en quarantaine.

## Contrôle bloquant avant audit

Avant transmission à l’auditeur, vérifier :

- [ ] aucune source inventée ;
- [ ] aucune formule connue comme fausse ;
- [ ] aucun secret ;
- [ ] aucune promesse de rentabilité non démontrée ;
- [ ] aucun contenu historique présenté comme actuel ;
- [ ] aucune stratégie expérimentale présentée comme validée ;
- [ ] aucun conflit critique masqué ;
- [ ] statuts YAML compatibles ;
- [ ] aucun sujet indépendant mélangé ;
- [ ] aucune fausse validation.

Un échec impose une correction avant audit.

## Règle finale

En cas d’incertitude :

```text
ne pas inventer
ne pas valider
ne pas activer
mettre en quarantaine
documenter le blocage
demander une vérification
```
