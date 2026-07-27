---
schema: rag-football-v1
id: 00-priorite-redaction-obligatoire/modele-canonique-md
title: Modèle canonique des fiches Markdown
summary: Définit le nommage, le frontmatter YAML et l’ordre obligatoire des sections de chaque fiche de la base RAG football.
document_type: reference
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
  - markdown
  - schema
  - template
source_refs:
  - DEC-INTERNAL-0001
dependencies: []
related:
  - 00-priorite-redaction-obligatoire/regles-rag
  - 00-priorite-redaction-obligatoire/garde-fous
  - 00-priorite-redaction-obligatoire/controle-des-sources
  - 00-priorite-redaction-obligatoire/cycle-qualite
contradictions: []
---

# Modèle canonique des fiches Markdown

## Objectif

Fournir une structure unique pour toutes les fiches de connaissance.

Ce document définit uniquement :

- le nommage des fichiers ;
- l’identifiant canonique ;
- le frontmatter YAML ;
- les valeurs normalisées ;
- l’ordre des sections du corps ;
- la présentation des formules, exemples et sources.

Les règles de rédaction et de chunking sont définies dans [Règles RAG](./02-regles-rag.md).

Les conditions de blocage sont définies dans [Garde-fous](./03-garde-fous.md).

La provenance est définie dans [Contrôle des sources](./04-controle-des-sources.md).

La validation est définie dans [Cycle qualité](./05-cycle-qualite.md).

## Nommage des fichiers

Le nom d’un fichier doit respecter les règles suivantes :

- lettres minuscules ;
- chiffres autorisés ;
- tirets `-` comme séparateurs ;
- aucun espace ;
- aucun accent ;
- aucun underscore ;
- extension `.md`.

Expression de contrôle :

```text
^[a-z0-9]+(?:-[a-z0-9]+)*\.md$
```

Exemple conforme :

```text
01-fondamentaux/probabilites-et-cotes.md
```

## Identifiant canonique

L’identifiant correspond au chemin relatif depuis la racine RAG, sans l’extension `.md`.

Exemple :

```yaml
id: 01-fondamentaux/probabilites-et-cotes
```

Un identifiant ne doit jamais être réutilisé pour une autre connaissance.

Après un renommage, l’ancien identifiant doit être conservé dans `aliases`.

## Frontmatter obligatoire

Chaque fiche commence exactement par un bloc YAML délimité par `---`.

```yaml
---
schema: rag-football-v1
id: domaine/nom-canonique
title: Titre clair et autonome
summary: Résumé autonome de 60 mots maximum.
document_type: concept
lifecycle: draft
knowledge_status: hypothesis-to-test
indexing: quarantine
confidence: low
priority: p1
version: 0.1.0
language: fr
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: null
aliases: []
tags: []
source_refs: []
dependencies: []
related: []
contradictions: []
---
```

Aucun champ obligatoire ne doit être supprimé.

Une valeur inconnue doit être représentée par `null`, `unknown` ou une liste vide selon le type attendu. Il est interdit d’inventer une valeur pour compléter le schéma.

## Définition des champs

| Champ | Fonction |
|---|---|
| `schema` | Version du schéma documentaire appliqué. |
| `id` | Identifiant canonique unique. |
| `title` | Titre humain clair et autonome. |
| `summary` | Résumé de routage de 60 mots maximum. |
| `document_type` | Nature du document. |
| `lifecycle` | Étape actuelle du cycle qualité. |
| `knowledge_status` | Statut épistémique de la connaissance. |
| `indexing` | Autorisation d’indexation. |
| `confidence` | Fiabilité actuelle de la fiche. |
| `priority` | Priorité de consultation ou de traitement. |
| `version` | Version sémantique du document. |
| `language` | Langue principale. |
| `created` | Date de création. |
| `updated` | Date de dernière modification. |
| `last_verified` | Date de dernière vérification factuelle. |
| `aliases` | Anciens identifiants ou noms reconnus. |
| `tags` | Termes contrôlés utiles à la recherche. |
| `source_refs` | Identifiants du registre central des sources. |
| `dependencies` | Fiches nécessaires à la compréhension ou à l’exécution. |
| `related` | Fiches liées non bloquantes. |
| `contradictions` | Fiches ou conflits documentés non résolus. |

Les identités du rédacteur, de l’auditeur et de l’orchestrateur ne figurent pas dans le frontmatter. Elles sont conservées dans le registre de production.

## Valeurs autorisées

### `document_type`

```text
concept
market
method
formula
process
policy
guide
reference
decision
experimental-strategy
```

### `lifecycle`

```text
draft
peer-review
orchestrator-review
correction
final-review
stable
deprecated
archived
```

### `knowledge_status`

```text
validated-principle
hypothesis-to-test
experimental-strategy
obsolete-information
commercial-excluded
```

### `indexing`

```text
active
quarantine
excluded
```

### `confidence`

```text
high
medium
low
unknown
```

### `priority`

```text
p0
p1
p2
```

## Compatibilité minimale des statuts

| `knowledge_status` | `indexing` maximal autorisé |
|---|---|
| `validated-principle` | `active` après cycle complet |
| `hypothesis-to-test` | `quarantine` |
| `experimental-strategy` | `quarantine` |
| `obsolete-information` | `excluded` |
| `commercial-excluded` | `excluded` |

Les transitions entre statuts sont définies dans [Cycle qualité](./05-cycle-qualite.md).

## Ordre obligatoire du corps

Chaque fiche métier suit l’ordre ci-dessous.

```markdown
# Titre de la connaissance

## Objectif

## Définition

## Périmètre

### Inclus

### Exclu

## Données nécessaires

## Méthode

## Formules

## Règles de décision

### Acceptation

### Rejet

### Mise en attente

## Exemple pédagogique

## Limites

## Erreurs fréquentes

## Statut des connaissances

## Intégration dans le workflow

## Sources

## Voir aussi

## Historique des versions
```

Une section non applicable doit être conservée avec la mention :

```text
Non applicable à cette fiche.
```

Une section ne doit jamais rester vide.

## Présentation des données nécessaires

Utiliser un tableau lorsque plusieurs entrées doivent être comparées.

| Donnée | Définition | Format ou unité | Source attendue | Obligatoire |
|---|---|---|---|---|
| Nom | Description | Format | Type de source | Oui ou non |

## Présentation des formules

Chaque formule doit être isolée.

```text
nom_du_resultat = formule
```

La formule est immédiatement suivie de :

- la définition de chaque variable ;
- son unité ;
- son domaine de validité ;
- les hypothèses ;
- les contrôles d’erreur.

## Présentation des règles de décision

Les décisions sont réparties en trois sous-sections :

- `Acceptation` ;
- `Rejet` ;
- `Mise en attente`.

Chaque règle doit être observable ou calculable.

Les formulations vagues comme « bon match », « cote intéressante » ou « forte confiance » sont interdites sans définition.

## Présentation des exemples

Chaque exemple commence par :

> Exemple pédagogique fictif.

L’exemple doit contenir :

1. les entrées ;
2. le calcul ou le raisonnement ;
3. le résultat ;
4. l’interprétation ;
5. les limites.

Un exemple ne constitue pas une validation empirique.

## Présentation du statut des connaissances

Toute fiche contenant plusieurs affirmations de nature différente utilise ce tableau :

| Affirmation ou méthode | Statut | Niveau de preuve | Usage autorisé |
|---|---|---|---|
| Élément évalué | Statut normalisé | Justification | Usage permis |

## Présentation des sources

La fiche référence les identifiants du registre central.

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-...` | Fonction de la source | Sections | Limite identifiée |

Les métadonnées complètes ne sont pas recopiées dans la fiche.

## Historique des versions

Format :

```markdown
## Historique des versions

### 1.0.0 — YYYY-MM-DD

- Première version stable.
```

Les rapports d’audit détaillés ne sont pas intégrés au document. Ils sont conservés dans `_reports/`.

## Éléments exclus de ce modèle

Ce fichier ne définit pas :

- les règles détaillées de chunking ;
- les critères complets de rejet ;
- le registre des sources ;
- les rôles du cycle qualité ;
- la procédure d’audit ;
- le journal opérationnel.

Ces éléments appartiennent aux documents spécialisés liés dans la section `Objectif`.
