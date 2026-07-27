---
schema: rag-football-v1
id: 00-priorite-redaction-obligatoire/regles-rag
title: Règles de rédaction et d’indexation RAG
summary: Définit l’atomicité, l’autonomie, la rédaction, les liens, le chunking sémantique et la gestion des doublons applicables aux fiches Markdown.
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
  - markdown
  - chunking
  - indexation
  - redaction
source_refs:
  - DEC-INTERNAL-0001
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
related:
  - 00-priorite-redaction-obligatoire/garde-fous
  - 00-priorite-redaction-obligatoire/controle-des-sources
  - 00-priorite-redaction-obligatoire/cycle-qualite
contradictions: []
---

# Règles de rédaction et d’indexation RAG

## Objectif

Garantir que chaque fiche soit :

- centrée sur une connaissance identifiable ;
- compréhensible isolément ;
- récupérable par section ;
- cohérente avec le reste du corpus ;
- économique en tokens ;
- correctement interconnectée.

Le schéma des fiches est défini dans [Modèle canonique](./01-modele-canonique-md.md).

## Atomicité documentaire

Un fichier traite un seul sujet principal.

Une section traite une idée cohérente liée à ce sujet.

Deux connaissances doivent être séparées lorsqu’elles peuvent être :

- recherchées indépendamment ;
- mises à jour indépendamment ;
- validées avec des sources différentes ;
- utilisées par des étapes différentes du workflow.

La longueur seule ne justifie pas un découpage.

## Autonomie

Une fiche doit rester compréhensible sans conversation externe.

Une section doit rester compréhensible lorsqu’elle est extraite comme chunk avec son contexte hiérarchique.

Éviter :

```text
comme indiqué précédemment
cette règle
ce calcul
la méthode ci-dessus
```

Préférer :

```text
la formule de probabilité implicite
la règle de correction de marge
la méthode Draw No Bet
```

Une référence interne ne remplace pas une définition indispensable.

## Hiérarchie Markdown

Chaque fiche contient :

- un seul titre `#` ;
- des sections `##` ;
- des sous-sections `###` lorsque nécessaire.

Il est interdit :

- de sauter un niveau hiérarchique ;
- d’utiliser des titres vides ;
- d’utiliser des titres génériques comme `Informations`, `Divers` ou `Calcul` ;
- de créer une section sans contenu.

Les titres doivent annoncer précisément le concept traité.

## Style rédactionnel

Appliquer les règles suivantes :

- phrases courtes ;
- une idée principale par paragraphe ;
- verbes explicites ;
- vocabulaire constant ;
- étapes numérotées pour les procédures ;
- listes à puces pour les règles ;
- tableaux uniquement pour une comparaison structurée ;
- blocs de code avec langage explicite lorsque pertinent.

Éviter :

- le remplissage ;
- les répétitions ;
- les slogans ;
- les promesses ;
- les adjectifs non mesurables ;
- les conclusions sans critère observable.

## Vocabulaire normalisé

Utiliser systématiquement les termes canoniques :

```text
probabilité estimée
probabilité implicite
probabilité corrigée de la marge
cote équitable
marge bookmaker
edge
valeur attendue
niveau de confiance
qualité des données
bankroll
mise
unité
```

Un synonyme utile peut apparaître dans `aliases` ou dans la définition initiale. Il ne doit pas remplacer le terme canonique dans les formules et règles de décision.

## Résumé de routage

Le champ `summary` doit :

- contenir 60 mots maximum ;
- être autonome ;
- préciser le sujet ;
- préciser l’utilité ;
- rester fidèle au corps ;
- permettre de décider si le document doit être lu.

Le résumé ne doit pas :

- recopier uniquement le titre ;
- contenir une conclusion absente du corps ;
- présenter une hypothèse comme validée.

## Tags

Les tags doivent être :

- en minuscules ;
- sans accents ;
- sans espaces ;
- stables ;
- utiles à la recherche.

Utiliser le tiret pour les expressions composées.

Exemple :

```yaml
tags:
  - probabilite
  - cote
  - value-betting
```

Éviter les tags génériques :

```text
important
documentation
divers
a-lire
```

La liste autorisée est maintenue dans `_meta/taxonomie-tags.md`.

## Listes, tableaux et blocs de code

Une liste doit rester attachée au paragraphe ou au titre qui l’introduit.

Un tableau doit être précédé d’une phrase expliquant sa fonction.

Un bloc de code doit préciser son langage :

```yaml
indexing: active
```

```python
probability = 1 / odds
```

Pour une formule générique :

```text
edge = probabilite_estimee * cote - 1
```

## Liens internes

Les liens utilisent des chemins relatifs.

Exemple :

```markdown
[Correction de la marge](../04-modelisation/correction-marge.md)
```

Un lien doit pointer vers :

- une fiche existante ;
- ou une fiche prévue dans l’architecture validée.

Un lien non résolu doit être enregistré comme dépendance.

Les liens doivent être vérifiés avant le passage à `stable`.

## Dépendances et relations

Utiliser :

- `dependencies` pour une connaissance nécessaire ;
- `related` pour une relation utile mais non bloquante ;
- `contradictions` pour un conflit documenté.

Une fiche ne doit pas recopier une autre fiche pour éviter d’utiliser un lien.

Un rappel bref est autorisé lorsqu’il est indispensable à l’autonomie du chunk.

## Chunking sémantique

Principe :

```text
un chunk = une section ou sous-section cohérente
```

La cohérence sémantique prévaut sur une taille fixe en tokens.

Un chunk doit inclure ou hériter de :

- l’identifiant du document ;
- le titre du document ;
- le titre de la section ;
- la section parente ;
- la version ;
- le statut de connaissance ;
- le niveau de confiance ;
- les références de sources ;
- les tags utiles.

## Interdictions de découpage

Ne jamais couper :

- une phrase ;
- une liste ;
- un tableau ;
- un bloc de code ;
- une formule et la définition de ses variables ;
- une règle et son exception ;
- une affirmation et sa référence de source ;
- un exemple et son interprétation ;
- un titre et son contenu.

Un chunk sans contexte hiérarchique ne doit pas être indexé.

## Identifiant d’un chunk

Format recommandé :

```text
document-id#ancre-de-section
```

Exemple :

```text
01-fondamentaux/probabilites-et-cotes#probabilite-implicite
```

L’identifiant doit permettre de retrouver la section exacte dans la version correspondante du document.

## Métadonnées héritées par les chunks

Chaque chunk doit recevoir au minimum :

```yaml
document_id:
document_version:
document_title:
chunk_id:
section:
parent_section:
document_type:
knowledge_status:
indexing:
confidence:
priority:
updated:
last_verified:
source_refs:
tags:
```

Les métadonnées complètes des sources restent dans le registre central.

## Doublons de connaissances

Une connaissance principale possède une fiche canonique unique.

Un doublon existe lorsque deux fiches partagent essentiellement :

- la même définition ;
- la même méthode ;
- les mêmes formules ;
- les mêmes règles de décision ;
- le même périmètre.

Lorsqu’un doublon est détecté :

1. choisir la fiche canonique ;
2. fusionner les informations utiles ;
3. conserver les anciens identifiants dans `aliases` ;
4. mettre à jour les liens ;
5. archiver le doublon.

La procédure de décision appartient au cycle qualité.

## Contenus obsolètes

Une fiche obsolète conserve sa valeur historique lorsque nécessaire.

Elle doit être reliée à sa fiche de remplacement.

La combinaison des champs doit respecter le modèle canonique :

```yaml
lifecycle: deprecated
knowledge_status: obsolete-information
indexing: excluded
```

## Index dérivés

Les fichiers suivants peuvent être générés automatiquement :

```text
INDEX.md
OVERVIEW.md
RELATIONS.yaml
```

Ils servent à la navigation et au graphe documentaire.

Ils ne sont pas des sources de vérité.

La source de vérité reste chaque fiche canonique.

Un index dérivé doit être reproductible à partir des frontmatters et liens des fiches validées.

## Contrôle spécialisé RAG

Avant transmission au cycle qualité, vérifier :

- [ ] un seul sujet principal ;
- [ ] sections autonomes ;
- [ ] hiérarchie Markdown correcte ;
- [ ] vocabulaire canonique ;
- [ ] résumé conforme ;
- [ ] tags contrôlés ;
- [ ] liens relatifs valides ou déclarés ;
- [ ] aucune duplication évitable ;
- [ ] chunking possible sans rupture sémantique ;
- [ ] formules, listes, tableaux et exemples indivisibles.

Les conditions générales de rejet sont définies dans [Garde-fous](./03-garde-fous.md).
