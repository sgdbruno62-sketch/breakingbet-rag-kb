# Base de connaissances — BreakingBet

## Structure

```
00_PRIORITE_REDACTION_OBLIGATOIRE/     ← Cadre de gouvernance (DÉJÀ REMPLI)
01_Fondamentaux/                        ← Probabilités, cotes, value betting
02_Donnees_football/                    ← Statistiques, xG, forme, absences
03_Marches/                             ← 1N2, BTTS, Over/Under, handicaps
04_Modelisation/                        ← Poisson, Elo, calibration, edge
05_Construction_paris/                  ← Combinés, Kelly, systèmes
06_Risque/                              ← Bankroll, stop-loss, unites
07_Live/                                ← Paris en direct (à créer)
08_Suivi/                               ← ROI, tracking (à créer)
09_Gouvernance/                         ← Règles avancées (à créer)
```

## Attribution des dossiers

| Dossier | Rempli par | Priorité |
|---------|-----------|:--------:|
| 01_Fondamentaux | Analyste | P0 |
| 02_Donnees_football | Collecteur | P0 |
| 03_Marches | Analyste | P1 |
| 04_Modelisation | Mathématicien | P0 |
| 05_Construction_paris | Gestionnaire | P1 |
| 06_Risque | Gestionnaire | P1 |
| 07_Live | Analyste | P2 |
| 08_Suivi | Gestionnaire | P2 |
| 09_Gouvernance | Orchestrateur | P1 |

## Règles de remplissage

1. **Source unique : pariezmieux.com** — tous les contenus viennent de ce site. Les bots doivent naviguer sur le site pour trouver les informations correspondant à chaque fiche.
2. Chaque fichier .md doit avoir un **frontmatter YAML complet** (title, date, tags, urls x2 pointant vers pariezmieux.com)
3. **NE RIEN INVENTER.** Aucun chiffre, aucune formule, aucune date, aucun lien. Si l'info n'est pas sur le site : écrire `information non disponible`
4. **Extraction fidèle** — synthétiser sans déformer le sens original
5. **Formules mathématiques recalculées** et documentées étape par étape
6. **Pas d'auto-validation** — chaque fiche passe par un auditeur différent
7. Cycle qualité : Rédacteur → Auditeur → Orchestrateur → Correction → Validation

## Déjà rempli

Les 5 documents de gouvernance dans `00_PRIORITE_REDACTION_OBLIGATOIRE/` sont complets :
- 01-modele-canonique-md.md
- 02-regles-rag.md
- 03-garde-fous.md
- 04-controle-des-sources.md
- 05-cycle-qualite.md

→ **Lisez-les AVANT de commencer à remplir vos dossiers.**

## Mapping articles pariezmieux.com ↔ fiches RAG

### 01_Fondamentaux (Analyste)
| Fiche | Source pariezmieux.com |
|-------|----------------------|
| probabilites_et_cotes | /methode_statistique.html |
| marge_bookmaker | /methode_statistique.html (tableau proba↔cote) |
| value_betting | /rendement_dun_pari.html |
| types_de_paris | /les_differents_types_de_paris.html |

### 02_Donnees_football (Collecteur)
| Fiche | Source |
|-------|--------|
| xg_xga_xpts | /methode_statistique.html (analyse statistique) |
| resultats_forme | /methode_statistique.html (6 derniers matchs) |
| domicile_exterieur | /methode_statistique.html (avantage terrain) |
| compositions_absences | /methode_statistique.html (joueurs absents) |
| contexte_motivation | /methode_statistique.html (contexte, fatigue) |
| meteo_terrain | /methode_statistique.html |

### 03_Marches (Analyste)
| Fiche | Source |
|-------|--------|
| marche_1n2 | /methode_statistique.html |
| over_under | /overunder_et_chance_double.html |
| btts | /methode_statistique.html |
| handicaps_asiatiques | /paris_a_handicap.html |
| handicaps_europeens | /paris_a_handicap.html |
| marche_dnb | /methode_statistique.html |
| match_nul | /match-nul-en-live.html |
| score_exact | /methode_statistique.html |

### 04_Modelisation (Mathématicien)
| Fiche | Source |
|-------|--------|
| estimation_probabilites | /methode_statistique.html |
| calcul_edge_ev | /rendement_dun_pari.html |
| correction_marge | /methode_statistique.html |
| niveau_confiance | /fiabilite-pronostics-bien-levaluer.html |
| calibration | /fiabilite-pronostics-bien-levaluer.html |

### 05_Construction_paris (Gestionnaire)
| Fiche | Source |
|-------|--------|
| paris_simples | /methode_statistique.html |
| paris_combines | /methode_statistique.html |
| paris_equivalents | /paris_a_handicap.html |
| couverture_et_cashout | /methode_statistique.html |

### 06_Risque (Gestionnaire)
| Fiche | Source |
|-------|--------|
| bankroll | /gestion-des-mises-les-principaux-systemes-utilises.html |
| flat_betting | /gestion-des-mises-les-principaux-systemes-utilises.html |
| pourcentage_bankroll | /gestion-des-mises-les-principaux-systemes-utilises.html |
| unites | /gestion-des-mises-les-principaux-systemes-utilises.html |

### 07_Live (Analyste)
| Fiche | Source |
|-------|--------|
| (à créer) | /match-nul-en-live.html |

### 08_Suivi (Gestionnaire)
| Fiche | Source |
|-------|--------|
| (à créer) | /gestion-des-mises-les-principaux-systemes-utilises.html |

### 09_Gouvernance (Orchestrateur)
| Fiche | Source |
|-------|--------|
| (à créer) | /parier-sur-betfair.html + /comparatif-des-sites-de-paris-sportifs.html |
