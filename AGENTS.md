# AGENTS.md — BreakingBet (Paris Sportifs)

Espace dédié. Totalement séparé du projet professionnel SGD OS.

## 👤 Autorité

- **Bruno (Wanakï)** — décideur final
- **Rhinaël** — orchestrateur (validation)

## 🤖 Équipe BreakingBet

| Profil | Rôle | Modèle |
|--------|------|--------|
| `pronostiqueurs` | Équipe complète | OpenRouter gratuit |

L'équipe BreakingBet travaille uniquement dans `/opt/data/sgd-os/breakingbet/`.

## 🗂️ Structure

```
breakingbet/
├── knowledge/     → KB pronostics (articles, méthodes, formules)
├── workflows/     → Templates n8n BreakingBet
├── analyses/      → Analyses quotidiennes
└── equipe/        → Profils, SOULs, config
```

## 📋 Règles

- 🇫🇷 Français uniquement
- 🔒 Pas de secret en dur
- ❌ Pas d'invention — `information non disponible`
- ✅ Sources vérifiées et traçables
- 🔗 Double source minimum
- 🤫 Rien de tout ça ne doit être mélangé avec SGD OS

## 🎯 Cycle

Collecte → Maths → Analyse → Risque → Validation
