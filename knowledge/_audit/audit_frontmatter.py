#!/usr/bin/env python3
"""Audit complet des frontmatters et structure des 39 fiches BreakingBet RAG"""
import os, re, json

BASE = '/opt/data/sgd-os/breakingbet/knowledge'
FIELDS_REQUIRED = [
    'schema', 'id', 'title', 'summary', 'document_type',
    'lifecycle', 'knowledge_status', 'indexing', 'confidence',
    'priority', 'version', 'language', 'created', 'updated',
    'last_verified', 'aliases', 'tags', 'source_refs',
    'dependencies', 'related', 'contradictions'
]

SECTIONS_CANONIQUES = [
    'Objectif', 'Définition', 'Périmètre', 'Données nécessaires',
    'Méthode', 'Formules', 'Règles de décision', 'Exemple pédagogique',
    'Limites', 'Erreurs fréquentes', 'Statut des connaissances',
    'Intégration dans le workflow', 'Sources', 'Voir aussi',
    'Historique des versions'
]

def parse_frontmatter(content):
    """Extract frontmatter YAML as dict"""
    lines = content.split('\n')
    fm_start = fm_end = None
    for i, line in enumerate(lines):
        if line.strip() == '---' and fm_start is None:
            fm_start = i
        elif line.strip() == '---' and fm_start is not None:
            fm_end = i
            break
    if fm_start is None or fm_end is None:
        return {}, lines
    
    fm_lines = lines[fm_start+1:fm_end]
    body_lines = lines[fm_end+1:]
    
    # Parse simple YAML (no nested structures)
    fm = {}
    current_key = None
    current_list = []
    in_list = False
    
    for line in fm_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        if ':' in stripped and not stripped.startswith('-'):
            # New key
            if in_list and current_key:
                fm[current_key] = current_list
                current_list = []
                in_list = False
            key, val = stripped.split(':', 1)
            current_key = key.strip()
            val = val.strip()
            if val == '' or val == '[]':
                fm[current_key] = []
                in_list = True
            elif val.startswith('[') and val.endswith(']'):
                # inline list
                items = [v.strip().strip('"').strip("'") for v in val[1:-1].split(',') if v.strip()]
                fm[current_key] = items
            else:
                fm[current_key] = val.strip('"').strip("'")
        elif stripped.startswith('- ') and current_key:
            val = stripped[2:].strip().strip('"').strip("'")
            if current_key not in fm or not isinstance(fm.get(current_key), list):
                fm[current_key] = []
            fm[current_key].append(val)
            in_list = True
    
    if in_list and current_key and current_list:
        fm[current_key] = current_list
    
    return fm, body_lines

def find_sections(body_lines):
    """Find all ## and ### sections in body"""
    sections = []
    for line in body_lines:
        stripped = line.strip()
        if stripped.startswith('## '):
            sections.append(('h2', stripped[3:].strip()))
        elif stripped.startswith('### '):
            sections.append(('h3', stripped[3:].strip()))
    return sections

results = []
files_found = []

for root, dirs, fnames in os.walk(BASE):
    if '_meta' in root or '_anciens' in root:
        continue
    for f in fnames:
        if f.endswith('.md') and f not in ('INDEX.md', 'MISSION.md'):
            rel = os.path.relpath(os.path.join(root, f), BASE)
            files_found.append(rel)

files_found.sort()

for rel_path in files_found:
    full_path = os.path.join(BASE, rel_path)
    with open(full_path, 'r', encoding='utf-8') as fh:
        raw = fh.read()
    
    fm, body_lines = parse_frontmatter(raw)
    sections = find_sections(body_lines)
    
    # Check required fields
    missing_fields = [f for f in FIELDS_REQUIRED if f not in fm]
    
    # Check lifecycle status
    lifecycle = fm.get('lifecycle', 'MISSING')
    ks = fm.get('knowledge_status', 'MISSING')
    indexing = fm.get('indexing', 'MISSING')
    confidence = fm.get('confidence', 'MISSING')
    version = fm.get('version', 'MISSING')
    
    # Check sections
    h2_titles = [s[1] for s in sections if s[0] == 'h2']
    missing_sections = [s for s in SECTIONS_CANONIQUES if s not in h2_titles]
    
    # Source check
    source_refs = fm.get('source_refs', [])
    if isinstance(source_refs, str):
        source_refs = [source_refs]
    
    # Check for empty sections (## with nothing or only whitespace after)
    empty_sections = []
    for i, line in enumerate(body_lines):
        if line.strip().startswith('## '):
            # Look ahead for next title or end
            section_content = []
            for j in range(i+1, len(body_lines)):
                if body_lines[j].strip().startswith('## '):
                    break
                section_content.append(body_lines[j])
            section_text = ''.join(section_content).strip()
            title = line.strip()[3:].strip()
            if not section_text:
                empty_sections.append(title)
    
    errors = []
    warnings = []
    
    if missing_fields:
        errors.append(f"❌ Frontmatter manquant: {', '.join(missing_fields)}")
    if lifecycle == 'MISSING':
        errors.append("❌ lifecycle absent")
    if ks == 'MISSING':
        errors.append("❌ knowledge_status absent")
    if missing_sections:
        warnings.append(f"⚠️ Sections manquantes: {', '.join(missing_sections)}")
    if empty_sections:
        errors.append(f"❌ Sections vides: {', '.join(empty_sections)}")
    if lifecycle not in ('stable', 'draft', 'peer-review', 'orchestrator-review', 'correction', 'final-review', 'deprecated', 'archived'):
        warnings.append(f"⚠️ lifecycle non standard: {lifecycle}")
    if lifecycle == 'draft' and version and not version.startswith('0.'):
        warnings.append(f"⚠️ version={version} mais lifecycle=draft")
    if indexing not in ('active', 'quarantine', 'excluded', 'MISSING'):
        warnings.append(f"⚠️ indexing non standard: {indexing}")
    if not source_refs or (isinstance(source_refs, list) and len(source_refs) == 0):
        warnings.append("⚠️ Pas de source_refs")
    
    results.append({
        'path': rel_path,
        'fm': fm,
        'sections': h2_titles,
        'missing_fields': missing_fields,
        'missing_sections': missing_sections,
        'empty_sections': empty_sections,
        'errors': errors,
        'warnings': warnings,
        'lifecycle': lifecycle,
        'ks': ks,
        'indexing': indexing,
        'confidence': confidence,
        'version': version,
        'source_refs': source_refs,
        'size': len(raw),
    })

# === REPORT ===
print("=" * 100)
print("AUDIT QUALITÉ RAG BREAKINGBET — RAPPORT COMPLET")
print(f"Date: 2026-07-26 | Fiches auditées: {len(results)}")
print("=" * 100)

# Summary stats
total_err = sum(1 for r in results if r['errors'])
total_warn = sum(1 for r in results if r['warnings'])
total_clean = sum(1 for r in results if not r['errors'] and not r['warnings'])
total_stable = sum(1 for r in results if r['lifecycle'] == 'stable')

print(f"\n📊 VUE D'ENSEMBLE")
print(f"  {total_clean}/{len(results)} fiches sans défaut")
print(f"  {total_stable}/{len(results)} fiches en lifecycle=stable")
print(f"  {total_err} fiches avec erreurs")
print(f"  {total_warn} fiches avec avertissements")
print()

# Lifecycle distribution
from collections import Counter
lc = Counter(r['lifecycle'] for r in results)
print(f"📊 Répartition lifecycle:")
for k in sorted(lc.keys()):
    print(f"  {k}: {lc[k]}")
print()

ks_count = Counter(r['ks'] for r in results)
print(f"📊 Répartition knowledge_status:")
for k in sorted(ks_count.keys()):
    print(f"  {k}: {ks_count[k]}")
print()

idx_count = Counter(r['indexing'] for r in results)
print(f"📊 Répartition indexing:")
for k in sorted(idx_count.keys()):
    print(f"  {k}: {idx_count[k]}")
print()

# By dossier
dossier_stats = {}
for r in results:
    d = r['path'].split('/')[0]
    if d not in dossier_stats:
        dossier_stats[d] = {'total': 0, 'stable': 0, 'err': 0, 'warn': 0}
    dossier_stats[d]['total'] += 1
    if r['lifecycle'] == 'stable':
        dossier_stats[d]['stable'] += 1
    if r['errors']:
        dossier_stats[d]['err'] += 1
    if r['warnings']:
        dossier_stats[d]['warn'] += 1

print(f"📊 Par dossier:")
for d in sorted(dossier_stats.keys()):
    s = dossier_stats[d]
    pct = round(s['stable']/s['total']*100)
    err_m = '⚠️' if s['err'] > 0 else '✅'
    warn_m = '⚠️' if s['warn'] > 0 else '✅'
    print(f"  {d}: {s['stable']}/{s['total']} stable ({pct}%) | err={err_m} | warn={warn_m}")
print()

# === DETAILS ===
print("=" * 100)
print("DÉTAIL DES FICHES AVEC PROBLÈMES")
print("=" * 100)

problematic = [r for r in results if r['errors'] or r['warnings']]
for r in problematic:
    print(f"\n{'─' * 80}")
    print(f"📄 {r['path']} | {r['lifecycle']} | v{r['version']}")
    for e in r['errors']:
        print(f"  {e}")
    for w in r['warnings']:
        print(f"  {w}")

# === STATS ===
print(f"\n{'=' * 100}")
print("STATISTIQUES GÉNÉRALES")
print("=" * 100)
sizes = [r['size'] for r in results]
print(f"  Taille totale: {sum(sizes):,} octets ({sum(sizes)/1024:.1f} Ko)")
print(f"  Moyenne: {sum(sizes)/len(sizes):,.0f} octets")
print(f"  Min: {min(sizes):,} | Max: {max(sizes):,}")
print(f"  Médiane: {sorted(sizes)[len(sizes)//2]:,}")

# Sections stats
all_sections = Counter()
for r in results:
    for s in r['sections']:
        all_sections[s] += 1
print(f"\n📊 Top 10 sections les plus fréquentes:")
for s, c in all_sections.most_common(10):
    print(f"  {s}: {c}/{len(results)}")

# Fiches clean
clean = [r for r in results if not r['errors'] and not r['warnings']]
print(f"\n✅ Fiches sans aucun défaut ({len(clean)}):")
for r in clean:
    print(f"  ✅ {r['path']}")

print("\n✅ AUDIT TERMINÉ")
