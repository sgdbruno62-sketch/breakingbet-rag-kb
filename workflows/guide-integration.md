# Guide d'intégration — Profils → Workflow n8n BreakingBet

**Version :** 1.0.0  
**Date :** 2026-07-25  
**Projet :** BreakingBet — Automatisation du cycle complet de paris sportifs  
**Cible :** n8n (self-hosted ou cloud)

---

## Sommaire

1. [Mapping Profil → Nœud](#1-mapping-profil--nœud)
2. [Flux de données](#2-flux-de-données)
3. [Variables d'environnement](#3-variables-denvironnement)
4. [Structure du workflow n8n](#4-structure-du-workflow-n8n)
5. [Procédure d'import](#5-procédure-dimport)
6. [Checklist de vérification](#6-checklist-de-vérification)
7. [Annexe : Schémas JSON complets](#7-annexe--schémas-json-complets)

---

## 1. Mapping Profil → Nœud

| Position | Profil | Fichier équipe | Nœud(s) n8n | Type de nœud | Rôle |
|:--------:|--------|---------------|-------------|--------------|------|
| 🔵 1 | **Collecteur de données** | `01-collecteur-donnees.md` | `HTTP Request` (×2) + `Merge` + `Code (Normalisation)` | Déclencheur + Transformation | Récupère les cotes et statistiques, normalise en JSON canonique |
| 🟢 2 | **Expert Mathématicien** | `02-expert-mathematicien.md` | `Code (Calcul)` ou `Webhook → AI Agent` | Calcul / IA | Calcule probabilités via Poisson, Elo, forme pondérée |
| 🟡 3 | **Analyste de Marché** | `03-analyste-marche.md` | `Code (Analyse)` ou `Webhook → AI Agent` | Calcul / IA | Détecte value bets, surebets, calcule l'edge |
| 🟠 4 | **Gestionnaire de Risque** | `04-gestionnaire-risque.md` | `Code (Kelly + Stop-loss)` | Calcul + Condition | Calcule la mise Quarter Kelly, vérifie les limites, veto |
| 🔴 5 | **Orchestrateur** | `05-orchestrateur-paris.md` | `Switch` + `Telegram Send` + `Google Sheets Append` | Routage + Sortie | Valide les 24 critères, décision finale 🟢/🟡/🔴, notification |

### Alternance nœud Code / AI Agent

Le workflow supporte deux modes d'exécution pour les nœuds 2, 3, 4 et 5 :

| Mode | Implémentation | Quand l'utiliser |
|------|---------------|------------------|
| **Code (JavaScript/Python)** | Fonctions déterministes intégrées au workflow | Exécution rapide, pas de coût IA, règles fixes |
| **AI Agent (HTTP Webhook)** | Appel à un agent LLM externe (OpenRouter) | Décisions contextuelles, analyse de texte, adaptation |

> 💡 **Recommandation** : Mode Code pour les nœuds 2 (Maths) et 4 (Risque), mode AI Agent pour les nœuds 3 (Analyse) et 5 (Orchestrateur).

---

## 2. Flux de données

### Vue d'ensemble

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  COLLECTEUR  │────▶│ MATHÉMATICIEN│────▶│   ANALYSTE   │────▶│  GESTIONNAIRE│────▶│ ORCHESTRATEUR│
│   (Fetch)    │     │  (Probabilités)│    │  (Value Bets) │    │  (Kelly/Risque)│   │ (Validation) │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
       │                                                                                  │
       ▼                                                                                  ▼
  APIs externes                                                                     ┌─────────────┐
  (The Odds API,                                                                     │  Sorties    │
   football-data)                                                                    │ Telegram    │
                                                                                     │ Sheets      │
                                                                                     └─────────────┘
```

### 2.1 Nœud 1 : Collecteur → Mathématicien

**Entrée (déclencheur) :** Manuel (`Manual Trigger`) ou `Schedule Trigger` (cron)

**Traitement :**
1. `HTTP Request` → The Odds API : `GET /v4/sports/soccer_ligue1/odds?regions=eu&markets=h2h`
2. `HTTP Request` → football-data.org : `GET /v4/competitions/FL1/matches`
3. `Merge` → Fusionne les deux réponses par `match_id`
4. `Code (Normalisation)` → Produit `donnees_normalisees`

**Sortie vers Mathématicien :** `donnees_normalisees`

```json
{
  "donnees_normalisees": {
    "meta": {
      "date_collecte": "2026-07-25T09:00:00Z",
      "sources": ["the_odds_api", "football_data_org"],
      "nombre_matchs": 10,
      "fraicheur": "ok"
    },
    "matchs": [
      {
        "match_id": "L1_20260725_PSG_OM",
        "date": "2026-07-25T19:00:00Z",
        "competition": "Ligue 1",
        "equipe_domicile": "Paris Saint-Germain",
        "equipe_exterieur": "Olympique de Marseille",
        "cotes": {
          "bookmakers": [
            {
              "nom": "Pinnacle",
              "cote_1": 1.85,
              "cote_N": 3.90,
              "cote_2": 4.20,
              "date_maj": "2026-07-25T08:55:00Z"
            },
            {
              "nom": "Bet365",
              "cote_1": 1.80,
              "cote_N": 4.00,
              "cote_2": 4.50,
              "date_maj": "2026-07-25T08:50:00Z"
            },
            {
              "nom": "Unibet",
              "cote_1": 1.83,
              "cote_N": 3.85,
              "cote_2": 4.30,
              "date_maj": "2026-07-25T08:52:00Z"
            }
          ],
          "meilleure_cote_1": 1.85,
          "meilleure_cote_N": 4.00,
          "meilleure_cote_2": 4.50,
          "nombre_bookmakers": 3
        },
        "statistiques": {
          "xG_domicile": 2.15,
          "xG_exterieur": 1.10,
          "forme_domicile": ["W", "W", "D", "W", "L"],
          "forme_exterieur": ["D", "L", "W", "L", "D"],
          "absences_domicile": ["Joueur X (blessure)"],
          "absences_exterieur": [],
          "confrontations_directes": {
            "5_derniers": {
              "victoires_domicile": 3,
              "nuls": 1,
              "victoires_exterieur": 1
            }
          }
        },
        "informations_non_disponibles": []
      }
    ]
  }
}
```

---

### 2.2 Nœud 2 : Mathématicien → Analyste

**Entrée :** `donnees_normalisees` (du nœud 1)

**Traitement :**
- Poisson : `λ_dom = attaque_dom × défense_ext / moyenne_ligue`
- Elo : `P(A) = 1 / (1 + 10^(-Δ/400))`
- Forme pondérée : 5 derniers matchs, poids [5,4,3,2,1]
- Probabilité indépendante = moyenne pondérée des 3 méthodes
- `edge = proba_estimee × cote_corrigee − 1`

**Sortie vers Analyste :** `probas_estimees`

```json
{
  "probas_estimees": {
    "meta": {
      "date_calcul": "2026-07-25T09:05:00Z",
      "methodes": ["poisson", "elo", "forme_ponderee"],
      "version_modele": "1.0.0"
    },
    "matchs_probabilites": [
      {
        "match_id": "L1_20260725_PSG_OM",
        "methodes": {
          "poisson": {
            "proba_1": 0.52,
            "proba_N": 0.24,
            "proba_2": 0.24,
            "parametres": {
              "lambda_1": 1.85,
              "lambda_2": 0.95
            }
          },
          "elo": {
            "proba_1": 0.58,
            "proba_N": 0.22,
            "proba_2": 0.20,
            "parametres": {
              "elo_domicile": 1820,
              "elo_exterieur": 1740,
              "delta": 80,
              "avantage_domicile": "+100"
            }
          },
          "forme_ponderee": {
            "proba_1": 0.49,
            "proba_N": 0.26,
            "proba_2": 0.25,
            "parametres": {
              "poids": [5, 4, 3, 2, 1],
              "forme_domicile_pct": 0.67,
              "forme_exterieur_pct": 0.33
            }
          }
        },
        "probabilite_independante": {
          "proba_1": 0.53,
          "proba_N": 0.24,
          "proba_2": 0.23,
          "methode": "moyenne_ponderee",
          "poids": {"poisson": 0.40, "elo": 0.35, "forme": 0.25}
        },
        "intervalles_confiance": {
          "proba_1": [0.50, 0.56],
          "proba_N": [0.22, 0.26],
          "proba_2": [0.21, 0.25],
          "niveau_confiance": 0.95
        },
        "hypotheses": {
          "avantage_domicile": "+20%",
          "absence_joueur_cle": "Aucune correction appliquée"
        },
        "edge_brut": {
          "contre_cote_1": 0.08,
          "contre_cote_N": -0.01,
          "contre_cote_2": 0.04
        }
      }
    ]
  }
}
```

---

### 2.3 Nœud 3 : Analyste → Gestionnaire de Risque

**Entrées :**
- `donnees_normalisees` (du nœud 1)
- `probas_estimees` (du nœud 2)

**Traitement :**
- Overround : `Σ(1/cote_i) − 1`
- Correction proportionnelle : `proba_corrigée_i = (1/cote_i) / Σ(1/cote_j)`
- Edge : `edge = proba_estimee × cote − 1`
- Surebet : `Σ(1/cote_max_i) < 1`
- Classement par edge décroissant

**Sortie vers Gestionnaire :** `opportunites_marche`

```json
{
  "opportunites_marche": {
    "meta": {
      "date_analyse": "2026-07-25T09:10:00Z",
      "marches_analyses": 10,
      "marches_exclus": 1,
      "raison_exclusion": "marge > 8%"
    },
    "value_bets": [
      {
        "match_id": "L1_20260725_PSG_OM",
        "selection": "Victoire PSG",
        "bookmaker": "Pinnacle",
        "cote": 1.85,
        "proba_estimee": 0.53,
        "proba_implicite_corrigee": 0.498,
        "edge": 0.061,
        "edge_pct": 6.1,
        "priorite": "moyenne",
        "nombre_bookmakers": 3,
        "overround_marche": 0.052
      },
      {
        "match_id": "L1_20260725_LOSC_REN",
        "selection": "Match Nul",
        "bookmaker": "Unibet",
        "cote": 3.75,
        "proba_estimee": 0.31,
        "proba_implicite_corrigee": 0.245,
        "edge": 0.163,
        "edge_pct": 16.3,
        "priorite": "haute",
        "nombre_bookmakers": 5,
        "overround_marche": 0.048
      }
    ],
    "surebets": [],
    "marches_exclus": [
      {
        "match_id": "L1_20260725_NICE_ASM",
        "raison": "Marge marché 9.2% > seuil 8%",
        "overround": 0.092
      }
    ],
    "resume": {
      "total_value_bets": 2,
      "total_surebets": 0,
      "total_marches_exclus": 1,
      "meilleur_edge_pct": 16.3
    }
  }
}
```

---

### 2.4 Nœud 4 : Gestionnaire de Risque → Orchestrateur

**Entrées :**
- `opportunites_marche` (du nœud 3)
- `bankroll_status` (de l'Orchestrateur, boucle de rétroaction)

**Traitement :**
- Quarter Kelly : `f = (p × c − 1) / (c − 1) × 0.25`
- Vérification limites : max 5% bankroll/pari, max 15% engagé, stop-loss
- Décision GO / NO GO

**Sortie vers Orchestrateur :** `decisions_risque`

```json
{
  "decisions_risque": {
    "meta": {
      "date_decision": "2026-07-25T09:15:00Z",
      "bankroll_avant_session": 1000.00,
      "engagement_actuel": 45.00,
      "engagement_actuel_pct": 4.5,
      "stop_loss_quotidien": "OK",
      "stop_loss_hebdomadaire": "OK",
      "pertes_consecutives": 2
    },
    "paris_evalues": [
      {
        "reference": "PARI-001",
        "match_id": "L1_20260725_LOSC_REN",
        "selection": "Match Nul",
        "bookmaker": "Unibet",
        "cote": 3.75,
        "proba_estimee": 0.31,
        "edge": 0.163,
        "calcul_kelly": {
          "kelly_complet_f": 0.071,
          "quarter_kelly_f": 0.0177,
          "mise_calculee": 17.72,
          "mise_plafonnee": 17.72,
          "mise_pct_bankroll": 1.8
        },
        "verifications": {
          "f_superieur_zero": true,
          "mise_dans_limite_5pct": true,
          "engagement_total_dans_limite_15pct": true,
          "pas_martingale": true,
          "pas_chasse_pertes": true
        },
        "decision": "GO",
        "mise_autorisee": 17.72,
        "commentaire": "Edge fort (16.3%), 5 bookmakers, tous les critères OK"
      },
      {
        "reference": "PARI-002",
        "match_id": "L1_20260725_PSG_OM",
        "selection": "Victoire PSG",
        "cote": 1.85,
        "proba_estimee": 0.53,
        "edge": 0.061,
        "calcul_kelly": {
          "kelly_complet_f": -0.002,
          "quarter_kelly_f": -0.0005,
          "mise_calculee": 0,
          "mise_pct_bankroll": 0
        },
        "verifications": {
          "f_superieur_zero": false,
          "mise_dans_limite_5pct": false,
          "engagement_total_dans_limite_15pct": false,
          "pas_martingale": true,
          "pas_chasse_pertes": true
        },
        "decision": "NO GO",
        "raison_refus": "f ≤ 0 — pas d'edge mathématique suffisant",
        "commentaire": "Edge 6.1% mais f négatif après calcul Kelly complet. Quarter Kelly confirme : pas de mise."
      }
    ],
    "rapport_performance": {
      "roi_session": "+2.3%",
      "profit_session": "+23.00 €",
      "yield": "+4.1%",
      "drawdown_max": "-3.2%",
      "bankroll_apres_session": 1023.00
    }
  }
}
```

---

### 2.5 Nœud 5 : Orchestrateur → Sorties

**Entrées :**
- `donnees_normalisees` (nœud 1)
- `probas_estimees` (nœud 2)
- `opportunites_marche` (nœud 3)
- `decisions_risque` (nœud 4)

**Traitement :**
- Vérification des 24 critères de la porte finale
- Confirmation que les 4 étapes sont documentées
- Décision finale : 🟢 EXÉCUTER / 🟡 MISE EN ATTENTE / 🔴 REFUSER
- Journalisation dans le registre de production

**Sorties n8n :**

```json
{
  "decision_finale": {
    "meta": {
      "date_validation": "2026-07-25T09:20:00Z",
      "orchestrateur": "Rhinaël",
      "cycle_complet": true,
      "criteres_porte_finale": "24/24 OK",
      "registre_production": "_meta/registre-production.yaml"
    },
    "paris_executes": [
      {
        "reference": "PARI-001",
        "match_id": "L1_20260725_LOSC_REN",
        "selection": "Match Nul",
        "bookmaker": "Unibet",
        "mise": 17.72,
        "cote": 3.75,
        "gain_potentiel": 66.45,
        "statut": "EXECUTE",
        "telegram_envoye": true,
        "sheets_enregistre": true
      }
    ],
    "paris_refuses": [
      {
        "reference": "PARI-002",
        "raison": "NO GO — Gestionnaire de risque"
      }
    ]
  }
}
```

---

### 2.6 Nœuds de sortie

| Nœud n8n | Destination | Format | Contenu |
|----------|-------------|--------|---------|
| `Telegram Send` | Chat Telegram configuré | Message formaté | Résumé du pari exécuté (match, cote, mise, gain potentiel) |
| `Google Sheets Append` | Google Sheet de suivi | Ligne ajoutée | Traçabilité complète : référence, match, bookmaker, cote, mise, edge, décision |
| `Webhook Response` | Dashboard (optionnel) | JSON | `decision_finale` complet |

---

## 3. Variables d'environnement

Toutes les variables ci-dessous doivent être configurées dans n8n (`Workflow Settings > Environment Variables`) ou dans le fichier `.env` du serveur n8n.

| Variable | Obligatoire | Description | Où l'obtenir | Nœud concerné |
|----------|:-----------:|-------------|--------------|---------------|
| `ODDS_API_KEY` | ✅ Oui | Clé API The Odds API | [the-odds-api.com](https://the-odds-api.com) → Dashboard | Nœud 1 — `HTTP Request` |
| `FOOTBALL_DATA_KEY` | ✅ Oui | Clé API football-data.org | [football-data.org](https://www.football-data.org) → My Account | Nœud 1 — `HTTP Request` |
| `TELEGRAM_BOT_TOKEN` | ✅ Oui | Token du bot Telegram | [@BotFather](https://t.me/BotFather) → Create Bot | Nœud 5 — `Telegram Send` |
| `TELEGRAM_CHAT_ID` | ✅ Oui | ID du chat/groupe Telegram | [@userinfobot](https://t.me/userinfobot) → /start | Nœud 5 — `Telegram Send` |
| `GOOGLE_SHEETS_SERVICE_ACCOUNT` | ✅ Oui | Compte de service Google (JSON) | Google Cloud Console → IAM → Service Accounts | Nœud 5 — `Google Sheets` |
| `SHEET_ID` | ✅ Oui | ID du Google Sheet | URL du sheet : `docs.google.com/spreadsheets/d/{SHEET_ID}/` | Nœud 5 — `Google Sheets` |
| `OPENROUTER_API_KEY` | ⚠️ Mode IA | Clé API OpenRouter | [openrouter.ai](https://openrouter.ai/keys) | Nœuds 2-5 (mode AI Agent) |
| `BANKROLL_INITIALE` | ✅ Oui | Bankroll de départ (€) | Défini par Bruno (Wanakï) | Nœud 4 — Calcul Kelly |
| `N8N_WEBHOOK_URL` | ⚠️ Dév | URL de base des webhooks n8n | Interface n8n → Settings | Nœuds (tests) |

### Exemple `.env` pour serveur n8n

```bash
# BreakingBet — Variables d'environnement
ODDS_API_KEY=abc123def456...
FOOTBALL_DATA_KEY=789ghi012jkl...
TELEGRAM_BOT_TOKEN=123456:ABC-DEF1234gh...
TELEGRAM_CHAT_ID=-1001234567890
SHEET_ID=1a2b3c4d5e6f7g8h9i0j
GOOGLE_SHEETS_SERVICE_ACCOUNT={"type":"service_account","project_id":"..."}
BANKROLL_INITIALE=1000
OPENROUTER_API_KEY=sk-or-v1-...
```

---

## 4. Structure du workflow n8n

```
[Schedule Trigger / Manual]
            │
            ▼
    ┌──────────────────┐
    │  HTTP Request     │──▶ The Odds API (cotes)
    │  HTTP Request     │──▶ football-data.org (stats)
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Merge            │──▶ Jointure par match_id
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Code Normaliser  │──▶ Collecteur → données_normalisées
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Code Probas      │──▶ Mathématicien → probas_estimees
    │  (Poisson/Elo)    │
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Code Analyse     │──▶ Analyste → opportunites_marche
    │  (Value/Surebet)  │
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Banque Data      │◀── Récupération bankroll
    │  (Variable/SQL)   │
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Code Risque      │──▶ Gestionnaire → decisions_risque
    │  (Kelly/StopLoss) │
    └──────┬───────────┘
           ▼
    ┌──────────────────┐
    │  Switch           │──▶ Routage par décision
    └──┬──────┬──────┬─┘
       │      │      │
     🟢GO   🟡ATT.  🔴NO GO
       │      │      │
       ▼      ▼      ▼
  ┌──────┐ ┌─────┐ ┌──────┐
  │Tele- │ │Alert│ │Log   │
  │gram  │ │MQTT │ │Refus │
  │+Sheet│ │     │ │      │
  └──────┘ └─────┘ └──────┘
       │
       ▼
    ┌──────────────────┐
    │  Code Update      │──▶ Mise à jour bankroll
    │  Bankroll         │
    └──────────────────┘
```

---

## 5. Procédure d'import

### 5.1 Prérequis

- [ ] Serveur n8n installé et accessible (auto-hébergé ou cloud)
- [ ] Droits administrateur sur l'instance n8n
- [ ] Toutes les clés API et tokens obtenus (voir §3)
- [ ] Google Sheet de suivi créé (template fourni)
- [ ] Bot Telegram créé et ajouté au chat cible
- [ ] Fichier JSON du workflow `breakingbet-workflow.json` fourni par l'ingénieur

### 5.2 Étapes d'import

| Étape | Action | Détail |
|:-----:|--------|--------|
| 1 | **Importer le workflow** | `n8n > Import from File` → sélectionner `breakingbet-workflow.json` |
| 2 | **Configurer les credentials** | `n8n > Credentials` → Créer les credentials pour : <br>• **HTTP Request** : Aucun (les clés passent en header) <br>• **Telegram** : `Bot Token` + `Chat ID` <br>• **Google Sheets** : Compte de service OAuth2 |
| 3 | **Définir les variables d'environnement** | `Workflow Settings > Environment` → Saisir les 8 variables du §3. Vérifier `is empty` = false pour les variables obligatoires. |
| 4 | **Tester le nœud 1 (Collecteur)** | Exécuter manuellement le nœud `HTTP Request The Odds API`. Vérifier code 200 et présence de données. Idem pour `HTTP Request football-data`. |
| 5 | **Tester le flux complet (mode simulation)** | Activer le `Manual Trigger` → Exécuter le workflow entier. Vérifier que chaque nœud produit la sortie JSON attendue (cf. §2). |
| 6 | **Valider les sorties** | Après exécution : <br>• Vérifier le message Telegram reçu <br>• Vérifier la nouvelle ligne dans Google Sheets <br>• Vérifier le registre de production |
| 7 | **Configurer le déclencheur cron** | Remplacer le `Manual Trigger` par `Schedule Trigger`. Recommandé : `0 9 * * *` (tous les jours à 9h00 UTC). |
| 8 | **Activer le workflow** | Basculer le toggle `Active` en position ON. |

### 5.3 Configuration des credentials n8n

#### Telegram

```
Credential Type : Telegram API
Name            : BreakingBet Telegram Bot
Access Token    : {{$env.TELEGRAM_BOT_TOKEN}}
```

#### Google Sheets

```
Credential Type : Google Sheets OAuth2 API
Name            : BreakingBet Sheets Service
Service Account : {{$env.GOOGLE_SHEETS_SERVICE_ACCOUNT}}
```

#### HTTP Request (The Odds API)

```
Method  : GET
URL     : https://api.the-odds-api.com/v4/sports/soccer_ligue1/odds
Headers : x-api-key: {{$env.ODDS_API_KEY}}
QS      : regions=eu&markets=h2h&dateFormat=iso
```

#### HTTP Request (football-data.org)

```
Method  : GET
URL     : https://api.football-data.org/v4/competitions/FL1/matches
Headers : X-Auth-Token: {{$env.FOOTBALL_DATA_KEY}}
```

---

## 6. Checklist de vérification

Avant d'activer le workflow en production, cocher les 10 points suivants :

| # | Point de vérification | Critère de succès | Statut |
|:-:|------------------------|-------------------|:------:|
| 1 | **Connectivité APIs** | `HTTP Request` The Odds API retourne 200 et contient ≥ 5 matchs avec cotes | ☐ |
| 2 | **Connectivité APIs (stats)** | `HTTP Request` football-data.org retourne 200 et contient ≥ 5 matchs Ligue 1 | ☐ |
| 3 | **Normalisation OK** | `Code Normaliser` produit un JSON valide avec `meta`, `matchs[]`, `cotes.bookmakers[]` | ☐ |
| 4 | **Calcul probabilités** | `Code Probas` produit `probas_estimees` avec les 3 méthodes (Poisson, Elo, Forme) + intervalles de confiance | ☐ |
| 5 | **Détection value bets** | `Code Analyse` identifie au moins 1 value bet avec `edge > 2%` si le marché le permet, ou signale `marche_exclu` si `overround > 8%` | ☐ |
| 6 | **Calcul Kelly** | `Code Risque` calcule `f > 0` pour au moins un pari et applique `quarter_kelly = f × 0.25` | ☐ |
| 7 | **Stop-loss fonctionnels** | Simuler `bankroll = 89%` → le nœud Risque doit bloquer les nouveaux paris (stop-loss quotidien -10%) | ☐ |
| 8 | **Sortie Telegram** | `Telegram Send` envoie un message contenant : match, bookmaker, cote, mise, gain potentiel | ☐ |
| 9 | **Sortie Google Sheets** | `Google Sheets Append` ajoute une ligne avec : référence, date, match, cote, mise, edge%, décision | ☐ |
| 10 | **Porte finale** | L'Orchestrateur valide les 24 critères et produit `decision_finale` avec `cycle_complet: true` et `statut: EXECUTE` ou `REFUSE` documenté | ☐ |

### Critères supplémentaires (optionnels mais recommandés)

| # | Point | Détail |
|:-:|-------|--------|
| 11 | **Rate limiting** | Vérifier que les appels API respectent les quotas (The Odds : 500/mois gratuit, football-data : 10/min) |
| 12 | **Logs d'erreur** | Configurer un nœud `Error Trigger` → `Telegram` ou email pour être notifié en cas d'échec du workflow |
| 13 | **Backup** | Exporter le workflow configuré (`n8n > Export`) et le sauvegarder dans `/breakingbet/workflows/` |

---

## 7. Annexe : Schémas JSON complets

### 7.1 Structure synthétique du flux

```
Étape 1 (Collecteur)  →  données_normalisees      →  { meta, matchs[] }
Étape 2 (Mathématicien)→  probas_estimees          →  { meta, matchs_probabilites[] }
Étape 3 (Analyste)    →  opportunites_marche       →  { meta, value_bets[], surebets[], marches_exclus[] }
Étape 4 (Gestionnaire) →  decisions_risque          →  { meta, paris_evalues[] }
Étape 5 (Orchestrateur)→  decision_finale           →  { meta, paris_executes[], paris_refuses[] }
```

### 7.2 Code de normalisation (nœud 1 — JavaScript)

```javascript
// Normalisation Collecteur → données_normalisees
const oddsData = $input.all()[0].json;   // The Odds API
const statsData = $input.all()[1].json;  // football-data.org

const matchs = oddsData.map(odd => {
  const stats = statsData.matches.find(m => m.id === odd.id) || {};

  return {
    match_id: odd.id,
    date: odd.commence_time,
    competition: odd.sport_title + " — " + odd.sport_key,
    equipe_domicile: odd.home_team,
    equipe_exterieur: odd.away_team,
    cotes: {
      bookmakers: odd.bookmakers.map(bm => ({
        nom: bm.title,
        cote_1: bm.markets[0]?.outcomes.find(o => o.name === odd.home_team)?.price || null,
        cote_N: bm.markets[0]?.outcomes.find(o => o.name === "Draw")?.price || null,
        cote_2: bm.markets[0]?.outcomes.find(o => o.name === odd.away_team)?.price || null,
        date_maj: bm.last_update
      })).filter(bm => bm.cote_1 && bm.cote_N && bm.cote_2),
      meilleure_cote_1: Math.max(...odd.bookmakers.map(bm => ...)),
      meilleure_cote_N: Math.max(...odd.bookmakers.map(bm => ...)),
      meilleure_cote_2: Math.max(...odd.bookmakers.map(bm => ...)),
      nombre_bookmakers: odd.bookmakers.length
    },
    statistiques: {
      xG_domicile: stats.home_team?.xg || null,
      xG_exterieur: stats.away_team?.xg || null,
      forme_domicile: stats.home_team?.form?.split(',') || [],
      forme_exterieur: stats.away_team?.form?.split(',') || [],
      absences_domicile: [],
      absences_exterieur: [],
      confrontations_directes: {}
    },
    informations_non_disponibles: []
  };
});

return {
  donnees_normalisees: {
    meta: {
      date_collecte: new Date().toISOString(),
      sources: ["the_odds_api", "football_data_org"],
      nombre_matchs: matchs.length,
      fraicheur: "ok"
    },
    matchs: matchs
  }
};
```

### 7.3 Glossaire

| Terme | Définition |
|-------|-----------|
| **Edge** | Rendement espéré d'une sélection : `edge = proba_estimee × cote − 1` |
| **Overround** | Marge implicite du marché : `Σ(1/cote_i) − 1`. Marge naturelle du bookmaker. |
| **Value bet** | Sélection où la probabilité estimée est supérieure à la probabilité implicite corrigée |
| **Surebet** | Opportunité d'arbitrage sans risque : `Σ(1/cote_max_i) < 1` |
| **Quarter Kelly** | Critère de Kelly fractionné à 25% pour déterminer la mise optimale |
| **Porte finale** | Les 24 critères de validation que l'Orchestrateur doit vérifier avant exécution |
| **Bankroll** | Capital total dédié aux paris |
| **Drawdown** | Perte maximale observée depuis le dernier sommet de la bankroll |

---

## Références

- Profils équipe : `/opt/data/sgd-os/breakingbet/equipe/`
- AGENTS.md : `/opt/data/sgd-os/breakingbet/AGENTS.md`
- Workflow JSON : `/opt/data/sgd-os/breakingbet/workflows/breakingbet-workflow.json` (à fournir par l'ingénieur)
- Documentation n8n : [docs.n8n.io](https://docs.n8n.io/)
- The Odds API : [the-odds-api.com](https://the-odds-api.com)
- football-data.org : [football-data.org](https://www.football-data.org)

---

*Document généré le 2026-07-25 — BreakingBet — À valider par Bruno (Wanakï) et Rhinaël (Orchestrateur)*
