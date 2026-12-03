"""Build data/glossary.json from the g_*.py entry modules.

Run: python3 tools/builds/glossary/build.py
Checks: unique ids, no alias claimed by two entries, every `see` id exists in data/map.json,
every example's Python check passes, no banned words, no sentence over 30 words.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
import g_exam, g_symbols, g_pure, g_stats_mech  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from check_readability import sentences, word_count  # noqa: E402

KINDS = {'word', 'symbol', 'mark-code', 'exam', 'stats', 'mechanics'}
CASE_SENSITIVE = {'symbol', 'mark-code'}
BANNED = re.compile(r"\b(simply|obviously|clearly|trivially|just|i\.e\.|e\.g\.|iff|wlog|imagine)\b|think of it like|it's like|is like a", re.I)

entries = g_exam.ENTRIES + g_symbols.ENTRIES + g_pure.ENTRIES + g_stats_mech.ENTRIES
errors = []
m = json.load(open(os.path.join(ROOT, 'data', 'map.json')))
known = {x['id'] for x in m['nodes']} | {x['id'] for x in m['foundations']}

ids, owner = set(), {}
for e in entries:
    if e['id'] in ids:
        errors.append(f"duplicate id {e['id']}")
    ids.add(e['id'])
    if e['kind'] not in KINDS:
        errors.append(f"{e['id']}: bad kind {e['kind']}")
    if not e['aliases']:
        errors.append(f"{e['id']}: no aliases")
    for a in e['aliases']:
        key = a if e['kind'] in CASE_SENSITIVE else a.lower()
        if key in owner and owner[key] != e['id']:
            errors.append(f"alias {a!r} in both {owner[key]} and {e['id']}")
        owner[key] = e['id']
    for s in e.get('see', []):
        if s not in known:
            errors.append(f"{e['id']}: see id {s} not in data/map.json")
    for f in ('plain', 'example', 'more'):
        t = e.get(f, '')
        if BANNED.search(t):
            errors.append(f"{e['id']}.{f}: banned word {BANNED.search(t).group(0)!r}")
        for sent in sentences(t):
            n = word_count(sent)
            if n > 30:
                errors.append(f"{e['id']}.{f}: sentence of {n} words: {sent[:70]}…")
    if e.get('_chk'):
        try:
            exec(e['_chk'], {})
        except Exception as ex:  # noqa: BLE001
            errors.append(f"{e['id']}: check failed: {ex!r}")

if errors:
    print('\n'.join(errors))
    sys.exit(1)

out = []
for e in entries:
    d = {k: v for k, v in e.items() if k != '_chk'}
    out.append(d)
counts = {}
for e in out:
    counts[e['kind']] = counts.get(e['kind'], 0) + 1
doc = {
    'note': ("Plain-words glossary for the whole app. aliases are the exact strings to underline: case-sensitive for "
             "kind symbol and mark-code, case-insensitive otherwise; match whole tokens and prefer the longest alias. "
             "Entries with auto: false appear on the glossary page but are not auto-underlined (their aliases are "
             "ordinary English words in other senses). see lists Map ids. Built by tools/builds/glossary/build.py; "
             "every example number is checked there."),
    'counts': {'terms': len(out), 'aliases': sum(len(e['aliases']) for e in out), 'by_kind': counts,
               'checked_examples': sum(1 for e in entries if e.get('_chk'))},
    'terms': out,
}
with open(os.path.join(ROOT, 'data', 'glossary.json'), 'w') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
print(f"wrote data/glossary.json: {len(out)} terms, {doc['counts']['aliases']} aliases, {counts}")
