---
schema: rag-football-v1
id: 00-priorite-redaction-obligatoire/controle-des-sources
title: Contrôle et traçabilité des sources
summary: Définit le registre central, la chaîne de provenance, l’autorité, la fraîcheur, les droits, l’intégrité et les critères de validation des sources.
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
  - sources
  - provenance
  - audit
  - governance
source_refs:
  - DEC-INTERNAL-0001
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
related:
  - 00-priorite-redaction-obligatoire/regles-rag
  - 00-priorite-redaction-obligatoire/garde-fous
  - 00-priorite-redaction-obligatoire/cycle-qualite
contradictions: []
---

# Contrôle et traçabilité des sources

## Objectif

Garantir que chaque connaissance puisse être reliée à une origine :

- identifiable ;
- vérifiable ;
- correctement interprétée ;
- suffisamment récente ;
- compatible avec les droits d’utilisation ;
- conservée sous une forme auditable.

Ce document est la source de vérité pour la provenance.

## Chaîne de provenance

La base distingue trois objets :

```text
source originale
→ fiche canonique
→ chunk indexé
```

Exemple :

```text
SRC-OFFICIAL-0001
→ 03-marches/handicaps-asiatiques
→ 03-marches/handicaps-asiatiques#ligne-moins-025
```

Chaque chunk doit permettre de remonter jusqu’à la source originale.

## Registre central

Toutes les sources sont décrites dans :

```text
_meta/registre-sources.yaml
```

Les fiches utilisent uniquement leurs identifiants dans `source_refs`.

Une source ne doit pas être redéfinie différemment dans plusieurs fiches.

## Schéma d’une source

```yaml
source_id: SRC-OFFICIAL-0001
source_title: Titre officiel
source_locator: https://example.org/document
source_type: official-documentation
publisher: Organisation
author: unknown
canonicality: canonical
authority_level: high
access_level: public
review_status: verified
published_at: YYYY-MM-DD
retrieved_at: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
freshness_policy: review-annually
source_version: unknown
record_version: 1.0.0
language: fr
license_or_usage: unknown
content_hash: null
derived_from: []
aliases: []
notes: null
```

Une valeur inconnue doit rester explicite. Il est interdit de l’inventer.

## Identifiant de source

Format recommandé :

```text
SRC-TYPE-NNNN
```

Exemples :

```text
SRC-OFFICIAL-0001
SRC-WEB-0002
SRC-DATASET-0003
SRC-INTERNAL-0004
SRC-DERIVED-0005
```

Un identifiant ne doit pas être réutilisé.

## Localisateur

`source_locator` peut contenir :

- une URL ;
- un chemin relatif ;
- un identifiant Google Drive ;
- un identifiant de document ;
- un endpoint d’API ;
- une référence de dataset ;
- le chemin d’une capture brute.

Il remplace l’obligation d’une URL, qui ne convient pas à tous les types de sources.

## Types de sources

Valeurs autorisées :

```text
official-documentation
official-regulation
official-data
primary-research
dataset
api
internal-decision
internal-document
editorial-article
commercial-content
community-content
archived-webpage
derived-document
```

## Canonicalité

Valeurs autorisées :

```text
canonical
primary
secondary
derived
unknown
```

Une source dérivée doit renseigner `derived_from`.

Une source secondaire ne doit pas remplacer silencieusement une source canonique disponible.

## Autorité

Valeurs autorisées :

```text
high
medium
low
unknown
```

L’autorité est évaluée pour l’affirmation précise.

Exemples :

- un opérateur possède une autorité élevée sur ses propres règles ;
- il ne possède pas automatiquement une autorité élevée sur la rentabilité d’une stratégie ;
- un article éditorial peut expliquer une méthode sans la valider.

Le nombre de sites répétant une affirmation ne constitue pas une preuve indépendante.

## Accès

Valeurs autorisées :

```text
public
internal
restricted
confidential
unknown
```

Règle :

```text
source restreinte = contenu dérivé restreint
```

Une source dont l’accès ou les droits sont inconnus reste hors du RAG actif jusqu’à vérification.

## Statut de revue

Valeurs autorisées :

```text
unreviewed
needs-review
verified
partially-verified
rejected
unavailable
```

Une source `rejected` ne doit pas soutenir une fiche `stable`.

Une source `partially-verified` doit préciser les affirmations qu’elle soutient réellement.

## Fraîcheur

La politique dépend du contenu.

### Contenu stable

Exemples :

- formule mathématique ;
- définition statistique.

Valeur possible :

```text
review-annually
```

### Contenu évolutif

Exemples :

- API ;
- outil ;
- règlement ;
- disponibilité d’un service.

Valeur possible :

```text
review-before-use
```

### Données liées à un match

Exemples :

- cote ;
- météo ;
- composition ;
- blessure ;
- classement.

Valeur possible :

```text
review-each-match
```

Valeurs normalisées :

```text
stable
review-annually
review-quarterly
review-before-use
review-each-season
review-each-match
```

Une source ancienne peut rester utile historiquement, mais ne doit pas être présentée comme actuelle.

## Sources sans auteur ou sans date

L’absence d’auteur humain n’impose pas un rejet si :

- l’éditeur est identifiable ;
- le localisateur est stable ;
- le contenu est vérifiable ;
- l’autorité est correctement évaluée.

Une source sans date ne doit pas soutenir seule une information temporelle.

Les valeurs inconnues restent déclarées :

```yaml
author: unknown
published_at: unknown
```

## Sources dérivées

Une source transformée doit conserver sa provenance.

```yaml
source_type: derived-document
canonicality: derived
derived_from:
  - SRC-OFFICIAL-0001
  - SRC-DATASET-0002
```

La transformation doit documenter :

- les filtres ;
- les suppressions ;
- les conversions ;
- les calculs ;
- les arrondis ;
- les hypothèses ajoutées.

## Conservation brute

Lorsque les droits l’autorisent, les captures originales sont conservées dans :

```text
_raw/
  web/
  documents/
  datasets/
  api/
  internal/
```

Les captures sont immuables.

Une nouvelle récupération crée une nouvelle version ou un nouvel enregistrement. Elle n’écrase pas silencieusement l’ancienne.

## Intégrité

`content_hash` peut être utilisé pour détecter :

- une modification ;
- une corruption ;
- un doublon ;
- une différence entre versions.

L’absence d’empreinte n’interdit pas automatiquement l’usage, mais réduit la capacité d’audit.

## Utilisation dans une fiche

Le frontmatter contient :

```yaml
source_refs:
  - SRC-OFFICIAL-0001
  - SRC-EDITORIAL-0004
```

La section `Sources` précise l’usage :

| Référence | Utilisation | Sections concernées | Limite |
|---|---|---|---|
| `SRC-OFFICIAL-0001` | Définition officielle | Définition | Aucune identifiée |
| `SRC-EDITORIAL-0004` | Explication pédagogique | Exemple | Source secondaire |

## Provenance d’un chunk

Chaque chunk doit recevoir :

```yaml
document_id:
document_version:
chunk_id:
section:
parent_section:
source_refs:
last_verified:
knowledge_status:
confidence:
access_level:
```

La provenance doit permettre de retrouver la section et la version exactes.

## Vérification du support factuel

L’auditeur doit confirmer que la source soutient l’affirmation.

Il est interdit de :

- citer une page portant sur un autre sujet ;
- généraliser un exemple ;
- transformer une possibilité en certitude ;
- attribuer une formule absente de la source ;
- utiliser un titre de page comme preuve ;
- utiliser une promotion comme preuve de rentabilité.

Une paraphrase doit respecter le sens de la source.

## Contenus éditoriaux

Un article éditorial peut :

- expliquer un concept ;
- présenter une méthode ;
- révéler une hypothèse ;
- orienter une recherche.

Il ne valide pas seul :

- une causalité ;
- une rentabilité ;
- un seuil permanent ;
- une stratégie opérationnelle ;
- une règle universelle.

## Contenus commerciaux

Une source commerciale peut être utilisée pour :

- ses propres fonctionnalités ;
- ses propres règles ;
- ses propres conditions de règlement.

Elle ne peut pas valider seule :

- sa supériorité ;
- une rentabilité ;
- une stratégie ;
- un classement d’opérateurs.

Son caractère commercial doit être déclaré.

## Jeux de données

Un dataset doit préciser :

- l’origine ;
- la période ;
- la population ;
- le schéma ;
- les unités ;
- les valeurs manquantes ;
- les transformations ;
- la fréquence de mise à jour ;
- la licence.

Une analyse doit permettre de reproduire :

- la sélection ;
- le nettoyage ;
- les filtres ;
- les calculs ;
- les résultats.

Une performance non reproductible reste une hypothèse.

## API et outils

Avant d’utiliser une API ou un outil comme source, vérifier :

- existence actuelle ;
- documentation officielle ;
- limites ;
- coût ;
- disponibilité ;
- conditions d’utilisation ;
- droits d’automatisation ;
- format ;
- date du contrôle.

Une ancienne mention ne prouve pas une disponibilité actuelle.

## Conflits entre sources

Lorsqu’au moins deux sources fiables se contredisent :

1. comparer leurs dates ;
2. comparer leurs périmètres ;
3. comparer leurs niveaux d’autorité ;
4. rechercher une source canonique ;
5. documenter les affirmations incompatibles ;
6. enregistrer le conflit dans `_meta/registre-contradictions.md` ;
7. réduire la confiance ;
8. transmettre la décision à l’orchestrateur.

Le rédacteur ne choisit pas silencieusement la source qui confirme son hypothèse.

## Doublons de sources

Des URL ou fichiers différents peuvent contenir la même source.

Comparer :

- titre ;
- auteur ;
- éditeur ;
- date ;
- contenu ;
- empreinte ;
- source canonique.

Conserver une entrée canonique et ajouter les autres localisations dans `aliases`.

Les copies ne doivent pas être comptées comme des confirmations indépendantes.

## Mise en quarantaine d’une source

Une source reste en quarantaine lorsque :

- son origine est incertaine ;
- sa date est déterminante mais inconnue ;
- ses droits sont inconnus ;
- elle est potentiellement obsolète ;
- elle contredit une source fiable ;
- elle est dérivée sans provenance complète ;
- elle soutient seulement partiellement l’affirmation ;
- son contenu n’a pas encore été comparé à la fiche.

## Rejet d’une source

Rejeter une source lorsqu’elle est :

- inventée ;
- introuvable ;
- falsifiée ;
- sans lien réel avec l’affirmation ;
- obtenue ou utilisée sans droit ;
- exclusivement promotionnelle et sans apport factuel ;
- privée de toute provenance vérifiable ;
- dangereuse et impossible à filtrer.

## Contrôle avant utilisation

- [ ] identifiant unique ;
- [ ] titre identifiable ;
- [ ] localisateur vérifiable ;
- [ ] type renseigné ;
- [ ] éditeur ou provenance identifiable ;
- [ ] autorité évaluée ;
- [ ] accès connu ;
- [ ] droits compatibles ;
- [ ] récupération datée ;
- [ ] fraîcheur compatible ;
- [ ] contenu conforme à l’affirmation ;
- [ ] source canonique recherchée ;
- [ ] doublons contrôlés ;
- [ ] conflits documentés ;
- [ ] statut de revue compatible.

La porte finale d’activation de la fiche appartient à [Cycle qualité](./05-cycle-qualite.md).
