# Mission BreakingBet — Remplissage du RAG

## Objectif

Les 5 profils BreakingBet (Collecteur, Mathématicien, Analyste, Gestionnaire, Orchestrateur) doivent remplir l'intégralité de la base de connaissances (10 dossiers) en suivant le cycle qualité strict.

## Principe

Chaque fiche suit le modèle canonique RAG football déjà défini :

```
Rédacteur → Auditeur → Orchestrateur → Correction → Validation
```

Sauf que maintenant, l'équipe BreakingBet est autonome :
- **Rédacteur** = le profil concerné (Collecteur rédige les fiches données, Mathématicien rédige les fiches modélisation, etc.)
- **Auditeur** = un autre profil (review croisée)
- **Orchestrateur** = Orchestrateur (chef des pronostics) — il décide
- **Correction** = le rédacteur initial après feedback
- **Validation** = Orchestrateur (approbation finale)

## Règles absolues

1. **NE RIEN INVENTER.** Aucun chiffre, formule, date ou lien sans source vérifiée sur pariezmieux.com.
2. **Source unique : pariezmieux.com** — extraire, synthétiser, ne pas déformer.
3. **Frontmatter complet** — title, date, tags, urls (2+ sources). Sans ça, rejet immédiat.
4. **Double source** — chaque affirmation soutenue par au moins 2 sources vérifiables.
5. **Formules vérifiées** — tout calcul mathématique doit être recalculé et documenté.
6. **Autonomie** — aucun profil ne valide son propre travail.
7. **Traçabilité** — chaque décision documentée avec sa raison.

## 10 dossiers à remplir

| Dossier | Contenu | Priorité |
|---------|---------|:--------:|
| 00_PRIORITE_REDACTION_OBLIGATOIRE | Cadre, modèle canonique, règles, garde-fous, sources, cycle qualité | P0 |
| 01_Fondamentaux | Probabilités, cotes, value betting, overround | P0 |
| 02_Donnees_football | xG, statistiques, forme, absences | P0 |
| 03_Marches | 1N2, BTTS, Over/Under, handicap asiatique | P1 |
| 04_Modelisation | Poisson, Elo, régression | P0 |
| 05_Construction_paris | Combinés, systèmes, Kelly | P1 |
| 06_Risque | Bankroll, stop-loss, money management | P1 |
| 07_Live | Paris en direct, stratégies live | P2 |
| 08_Suivi | ROI, yield, tracking, journal | P2 |
| 09_Gouvernance | Règles avancées, audits, conflits | P1 |

## Rythme

- Chaque dossier rempli par le profil compétent
- 1 fiche par session (2h)
- Validation par Orchestrateur avant passage au dossier suivant
