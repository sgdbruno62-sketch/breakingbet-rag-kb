#!/usr/bin/env python3
"""Deep audit: section structure + source_refs verification for BreakingBet RAG"""
import os

BASE = '/opt/data/sgd-os/breakingbet/knowledge'

CANONICAL_SECTIONS = [
    'Objectif', 'Définition', 'Périmètre', 'Données nécessaires',
    'Méthode', 'Formules', 'Règles de décision', 'Exemple pédagogique',
    'Limites', 'Erreurs fréquentes', 'Statut des connaissances',
    'Intégration dans le workflow', 'Sources', 'Voir aussi',
    'Historique des versions'
]

files = []
for root, dirs, fnames in os.walk(BASE):
    if '_meta' in root or '_anciens' in root or '_audit' in root:
        continue
    for f in fnames:
        if f.endswith('.md') and f not in ('INDEX.md', 'MISSION.md'):
            rel = os.path.relpath(os.path.join(root, f), BASE)
            files.append(rel)
files.sort()

print("=" * 110)
print("AUDIT QUALITÉ RAG BREAKINGBET — ANALYSE SECTIONS & SOURCES")
print("Date: 2026-07-26 | Fiches: 39")
print("=" * 110)

for rel_path in files:
    full = os.path.join(BASE, rel_path)
    with open(full, 'r') as fh:
        raw = fh.read()
    
    # Parse frontmatter
    lines = raw.split('\n')
    fm_start = None
    fm_end = None
    for i, line in enumerate(lines):
        if line.strip() == '---' and fm_start is None:
            fm_start = i
        elif line.strip() == '---' and fm_start is not None:
            fm_end = i
            break
    
    if fm_start is not None and fm_end is not None:
        fm_text = '\n'.join(lines[fm_start+1:fm_end])
    else:
        fm_text = ''
    
    # Find lifecycle, document_type, source_refs, dependencies, related
    def get_val(field):
        for line in fm_text.split('\n'):
            if line.strip().startswith(f'{field}:'):
                v = line.split(':', 1)[1].strip().strip('"').strip("'")
                return v
        return 'MISSING'
    
    lifecycle = get_val('lifecycle')
    doc_type = get_val('document_type')
    confidence = get_val('confidence')
    
    # Parse source_refs more carefully
    in_source_refs = False
    in_deps = False
    in_related = False
    source_refs = []
    deps = []
    related = []
    
    for line in fm_text.split('\n'):
        s = line.strip()
        if s.startswith('source_refs:'):
            val = s.split(':', 1)[1].strip()
            if val == '[]':
                in_source_refs = False
                source_refs = []
            elif val == '':
                in_source_refs = True
            else:
                # inline list or single value
                if val.startswith('[') and val.endswith(']'):
                    items = [v.strip().strip('"').strip("'").strip() for v in val[1:-1].split(',') if v.strip()]
                    source_refs = items
                else:
                    source_refs = [val.strip().strip('"').strip("'")]
        elif s.startswith('dependencies:'):
            in_source_refs = False
            val = s.split(':', 1)[1].strip()
            if val == '[]':
                deps = []
            elif val == '':
                in_deps = True
            else:
                if val.startswith('[') and val.endswith(']'):
                    items = [v.strip().strip('"').strip("'") for v in val[1:-1].split(',') if v.strip()]
                    deps = items
                else:
                    deps = [val.strip().strip('"').strip("'")]
        elif s.startswith('related:'):
            in_deps = False
            val = s.split(':', 1)[1].strip()
            if val == '[]':
                related = []
            elif val == '':
                in_related = True
            else:
                if val.startswith('[') and val.endswith(']'):
                    items = [v.strip().strip('"').strip("'") for v in val[1:-1].split(',') if v.strip()]
                    related = items
                else:
                    related = [val.strip().strip('"').strip("'")]
        elif in_source_refs and s.startswith('- '):
            source_refs.append(s[2:].strip().strip('"').strip("'"))
        elif in_deps and s.startswith('- '):
            deps.append(s[2:].strip().strip('"').strip("'"))
        elif in_related and s.startswith('- '):
            related.append(s[2:].strip().strip('"').strip("'"))
        elif s.startswith('- ') and not in_source_refs and not in_deps and not in_related:
            pass  # other list items
    
    # Body sections
    body_start = fm_end + 1 if fm_end else 0
    body = lines[body_start:]
    
    h2_sections = []
    for line in body:
        if line.strip().startswith('## '):
            h2_sections.append(line.strip()[3:].strip())
    
    # Count canonical matches
    canonical_found = [s for s in h2_sections if s in CANONICAL_SECTIONS]
    canonical_missing = [s for s in CANONICAL_SECTIONS if s not in h2_sections]
    custom_sections = [s for s in h2_sections if s not in CANONICAL_SECTIONS]
    
    # Classify source quality
    has_urls = any(r.startswith('http') for r in source_refs)
    has_internal = any(not r.startswith('http') for r in source_refs)
    has_refs = len(source_refs) > 0
    
    # Check for empty sections
    empty_sections = []
    for i, line in enumerate(body):
        if line.strip().startswith('## '):
            title = line.strip()[3:].strip()
            # Check content until next ## or end
            section_text = ''
            for j in range(i+1, len(body)):
                if body[j].strip().startswith('## '):
                    break
                section_text += body[j]
            if not section_text.strip():
                empty_sections.append(title)
    
    # Quality score
    if lifecycle == 'draft':
        should_be_stable = (len(canonical_found) >= 12 and has_refs and not empty_sections)
    else:
        should_be_stable = True
    
    # Determine quality tier
    if doc_type in ('policy', 'process') and '00_PRIORITE' in rel_path:
        tier = 'GOUV'
    elif lifecycle == 'stable':
        if len(canonical_found) >= 12 and has_refs:
            tier = '✅ STABLE'
        else:
            tier = '⚠️ STABLE (incomplet)'
    else:
        if len(canonical_found) >= 12 and has_refs and not empty_sections:
            tier = '🔷 PRÊT'
        elif len(canonical_found) >= 8:
            tier = '🔶 EN COURS'
        elif len(canonical_found) >= 4:
            tier = '🟡 PARTIEL'
        elif len(canonical_found) > 0:
            tier = '🟠 STRUCTURE INITIALE'
        else:
            tier = '🔴 STRUCTURE MANQUANTE'
    
    # Issues
    issues = []
    if lifecycle != 'stable' and len(canonical_found) >= 14 and has_refs:
        issues.append('❓ Prêt pour stable?')
    if empty_sections:
        issues.append(f'⚠️ {len(empty_sections)} section(s) vide(s): {", ".join(empty_sections[:3])}')
    
    src_quality = '✅' if has_urls and has_refs else ('🔗' if has_internal and has_refs else ('⬜' if has_refs else '❌'))
    
    print(f"\n  {tier:30s} | {lifecycle:12s} | {src_quality} src={len(source_refs)} | {confidence:8s} | {rel_path}")
    if canonical_missing:
        miss = ', '.join(canonical_missing[:5])
        more = f' +{len(canonical_missing)-5} autres' if len(canonical_missing) > 5 else ''
        print(f"  {'':30s} | {'':12s} | Sections canoniques manquantes: {miss}{more}")
    if custom_sections and lifecycle == 'draft' and '00_PRIORITE' not in rel_path:
        print(f"  {'':30s} | {'':12s} | Sections personnalisées: {', '.join(custom_sections[:4])}")
    if issues:
        print(f"  {'':30s} | {'':12s} | {' | '.join(issues)}")
    if source_refs:
        print(f"  {'':30s} | {'':12s} | Sources: {', '.join(source_refs[:4])}")

print()
print("=" * 110)
print("RÉSUMÉ PAR CATÉGORIE")
print("=" * 110)

# Count by tier
tiers = {}
for rel_path in files:
    full = os.path.join(BASE, rel_path)
    with open(full, 'r') as fh:
        raw = fh.read()
    lines = raw.split('\n')
    fm_start = None
    fm_end = None
    for i, line in enumerate(lines):
        if line.strip() == '---' and fm_start is None:
            fm_start = i
        elif line.strip() == '---' and fm_start is not None:
            fm_end = i
            break
    if fm_start and fm_end:
        fm_text = '\n'.join(lines[fm_start+1:fm_end])
    else:
        fm_text = ''
    
    def get_val(field):
        for line in fm_text.split('\n'):
            if line.strip().startswith(f'{field}:'):
                return line.split(':', 1)[1].strip().strip('"').strip("'")
        return 'MISSING'
    
    lifecycle = get_val('lifecycle')
    doc_type = get_val('document_type')
    
    # Same logic as above
    body_start = (fm_end or 0) + 1
    body = lines[body_start:]
    h2_sections = [l.strip()[3:].strip() for l in body if l.strip().startswith('## ')]
    canonical_found = [s for s in h2_sections if s in CANONICAL_SECTIONS]
    
    # source_refs check
    src_lines = []
    in_src = False
    for line in fm_text.split('\n'):
        s = line.strip()
        if s.startswith('source_refs:'):
            val = s.split(':', 1)[1].strip()
            if val == '[]' or (val == ''):
                pass
            elif val.startswith('['):
                items = [v.strip().strip('"').strip("'") for v in val[1:-1].split(',') if v.strip()]
                src_lines = items
            else:
                src_lines = [val.strip().strip('"').strip("'")]
        elif s.startswith('- ') and any(l.strip().startswith('source_refs:') for l in fm_text.split('\n') if fm_text.split('\n').index(l) < fm_text.split('\n').index(line)):
            # check if in source_refs section
            pass

    has_refs = len(src_lines) > 0
    
    if doc_type in ('policy', 'process') and '00_PRIORITE' in rel_path:
        t = 'GOUV'
    elif lifecycle == 'stable':
        if len(canonical_found) >= 12 and has_refs:
            t = 'STABLE_OK'
        else:
            t = 'STABLE_INCOMPLET'
    else:
        if len(canonical_found) >= 12 and has_refs:
            t = 'PRET'
        elif len(canonical_found) >= 8:
            t = 'EN_COURS'
        elif len(canonical_found) >= 4:
            t = 'PARTIEL'
        elif len(canonical_found) > 0:
            t = 'INITIAL'
        else:
            t = 'MANQUANT'
    tiers[t] = tiers.get(t, 0) + 1

for t in ['GOUV', 'STABLE_OK', 'STABLE_INCOMPLET', 'PRET', 'EN_COURS', 'PARTIEL', 'INITIAL', 'MANQUANT']:
    if t in tiers:
        print(f"  {t:20s}: {tiers[t]}")
