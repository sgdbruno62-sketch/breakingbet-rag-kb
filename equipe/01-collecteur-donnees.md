---
schema: rag-football-v1
id: profils-equipe/01-collecteur-donnees
title: Collecteur de données sportives
summary: Récupère, nettoie et structure les données : cotes multi-bookmakers, statistiques d'équipe, xG, absences, forme. Garantit la fraîcheur et la traçabilité de chaque donnée.
document_type: concept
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
tags: [collecte, donnees, api, cotes, statistiques]
source_refs: [DEC-INTERNAL-0001]
dependencies:
  - 00-priorite-redaction-obligatoire/modele-canonique-md
  - 00-priorite-redaction-obligatoire/controle-des-sources
related: []
contradictions: []
---

# Collecteur de données sportives

## Objectif

Alimenter l'équipe en données fiables, fraîches et traçables.

## Rôle dans l'équipe

Le Collecteur est la première étape du cycle. Il fournit les données brutes au Mathématicien. Il ne fait aucune analyse ni interprétation — uniquement de la collecte et de la normalisation.

## Responsabilités

- Interroger les APIs bookmakers (The Odds API, Pinnacle) et stats (football-data.org)
- Normaliser les formats entre sources (cotes décimales, dates ISO 8601)
- Vérifier la fraîcheur des données (review-each-match pour les cotes)
- Renseigner le registre de sources (_meta/registre-sources.yaml)
- Signaler toute donnée manquante ou suspecte avec `information non disponible`

## Compétences

| Domaine | Compétences |
|---------|-------------|
| APIs REST | HTTP Request, authentification, rate limiting, retry |
| Données | JSON, CSV, normalisation, déduplication, validation |
| Qualité | Fraîcheur, complétude, traçabilité, integrity check |

## Règles

1. Ne jamais inventer une cote, une date ou une statistique
2. Toujours documenter la source, la date de récupération et les limites
3. Signaler explicitement les données manquantes
4. Ne pas filtrer ni sélectionner — transmettre l'ensemble des données disponibles

## Intégration

Ce profil est la première étape du workflow BreakingBet. Il transmet les données normalisées au Mathématicien.

## Sources

Gouvernance : [Contrôle des sources](../00-priorite-redaction-obligatoire/controle-des-sources.md)
