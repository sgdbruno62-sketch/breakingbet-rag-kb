#!/usr/bin/env python3
"""Fix placeholder summaries in RAG fiches."""
import os, re, sys

base = "/opt/data/sgd-os/breakingbet/knowledge"

fixes = {
    "01_Fondamentaux/probabilites_et_cotes.md": "Relation fondamentale entre cote et probabilité, tableau de conversion proba-cote, méthode statistique.",
    "01_Fondamentaux/marge_bookmaker.md": "Principe de l overround, calcul de la marge bookmaker, correction des probabilités implicites.",
    "01_Fondamentaux/value_betting.md": "Calcul du rendement R=C-1, espérance EV=PxC-1, condition de value bet et cote-seuil.",
    "01_Fondamentaux/types_de_paris.md": "Inventaire des 15 principaux types de paris sportifs avec règles et adéquation risque/rendement.",
    "02_Donnees_football/xg_xga_xpts.md": "Définition et interprétation des métriques xG, xGA et xPTS pour l analyse des performances.",
    "02_Donnees_football/resultats_forme.md": "Analyse des 6 derniers résultats pour évaluer la forme d une équipe, pondération 50%.",
    "02_Donnees_football/domicile_exterieur.md": "Impact du lieu de jeu sur les performances, analyse terrain neutre et huis clos.",
    "02_Donnees_football/compositions_absences.md": "Analyse des compositions et absences : poste, statut, matchs joués, rotations.",
    "02_Donnees_football/contexte_motivation.md": "Facteurs contextuels : enjeu, historique, récupération, accumulation de matchs.",
    "02_Donnees_football/meteo_terrain.md": "Influence des conditions météo et du type de terrain sur les performances sportives.",
}

ok = 0
for path, summary in fixes.items():
    fp = os.path.join(base, path)
    if not os.path.exists(fp):
        print(f"  PAS TROUVÉ {path}")
        continue
    with open(fp) as f:
        content = f.read()
    
    old = "summary: Synthèse des concepts clés."
    if old in content:
        content = content.replace(old, f"summary: {summary}")
        with open(fp, "w") as f:
            f.write(content)
        print(f"  ✅ {path}")
        ok += 1
    else:
        print(f"  ⚠️  Déjà corrigé ou différent: {path}")

print(f"\n{ok} fiches corrigées")
