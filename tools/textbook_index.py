"""Index every textbook page (global PDF page 1..1338 across the three parts) -> analysis/textbook/pages.json
Fields: page, part, part_page, chapter, section, kind, features{...}, words.  Run: python3 -I tools/textbook_index.py"""
import json, os, re, subprocess, glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
files = sorted(glob.glob(os.path.join(ROOT, 'textbook', '*Part*.pdf')), key=lambda f: int(re.search(r'Part (\d)', f).group(1)))
pages = []
for pi, f in enumerate(files, 1):
    txt = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout.split('\f')[:-1]
    for j, t in enumerate(txt, 1): pages.append((pi, j, t))
CHAPTERS = {1: 'Proof and mathematical communication', 2: 'Indices and surds', 3: 'Quadratic functions', 4: 'Polynomials',
            5: 'Using graphs', 6: 'Coordinate geometry', 7: 'Logarithms', 8: 'Exponential models', 9: 'Binomial expansion',
            10: 'Trigonometric functions and equations', 11: 'Triangle geometry', 12: 'Vectors', 13: 'Differentiation',
            14: 'Applications of differentiation', 15: 'Integration', 16: 'Working with data', 17: 'Probability',
            18: 'Statistical hypothesis testing', 19: 'Introduction to kinematics', 20: 'Motion with constant acceleration',
            21: 'Force and motion', 22: 'Objects in contact'}
FEAT = {'worked_example': r'WORKED EXAMPLE', 'exercise': r'^\s*EXERCISE\s+\d+[A-Z]', 'key_point': r'Key point',
        'common_error': r'Common error', 'tip': r'^\s*Tip\b', 'work_it_out': r'WORK IT OUT', 'proof_box': r'^\s*PROOF\b',
        'did_you_know': r'Did you know', 'focus_on': r'Focus on', 'rewind': r'Rewind', 'fast_forward': r'Fast forward',
        'lds': r'large data set|Large data set', 'gateway': r'Gateway to A Level', 'a_level_only': r'A Level only|for A Level students only'}
def heads(g):
    return [l.strip() for l in pages[g - 1][2].splitlines() if l.strip()][:4]


def find(pat, start=1, end=None):
    for g in range(start, (end or len(pages)) + 1):
        if any(re.match(pat, h, re.I) for h in heads(g)): return g
    return None


# back matter, in book order
B = {}
B['practice1'] = find(r'AS PRACTICE PAPER 1', 700)
B['practice2'] = find(r'AS PRACTICE PAPER 2', 700)
B['formulae'] = find(r'FORMULAE$', 700)
B['answers'] = find(r'Answers$', 700)
B['gateway'] = find(r'Gateway to A Level', B['answers'])
B['worked'] = find(r'Worked solutions', B['gateway'])
B['sheets'] = find(r'Worksheet answers', B['worked'])
B['lds'] = find(r'Working with the large data set', B['sheets'])
B['ack'] = find(r'Acknowledgements', B['lds'])
end_body = B['practice1']
# chapter starts: "In this chapter you will learn" pages, matched to chapter titles
# each chapter opens with "In this chapter you will learn" (sometimes on two consecutive pages): take them in order
cand = [g for g in range(9, end_body) if 'In this chapter you will learn' in pages[g - 1][2]]
cand = [g for i, g in enumerate(cand) if i == 0 or g - cand[i - 1] > 1]
assert len(cand) == len(CHAPTERS), cand
starts = {c: g for c, g in zip(sorted(CHAPTERS), cand)}
starts = dict(sorted(starts.items()))
out, chap, sec, zone = [], None, None, 'front'
for g, (part, pp, t) in enumerate(pages, 1):
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    h = ' '.join(lines[:2]).upper()
    if g < end_body:
        for c, sp in starts.items():
            if g == sp: chap, sec, zone = c, None, 'chapter'
        if g < min(starts.values()): zone = 'front'
        elif h.startswith('FOCUS ON'): zone, sec = 'focus-on', lines[0][:60]
        elif h.startswith('CROSS-TOPIC REVIEW'): zone, sec = 'review', lines[0][:60]
        for l in lines:
            m = re.match(r'^Section (\d+): (.+)$', l)
            if m and zone == 'chapter': sec = f'{m.group(1)}: {m.group(2)}'
    else:
        zone = ('practice-paper' if g < B['formulae'] else 'formulae' if g < B['answers'] else 'answers' if g < B['gateway']
                else 'gateway' if g < B['worked'] else 'worked-solutions' if g < B['sheets'] else 'sheet-answers' if g < B['lds']
                else 'lds-guide' if g < B['ack'] else 'back')
        chap = None
        sec = 'AS practice paper 1' if zone == 'practice-paper' and g < B['practice2'] else 'AS practice paper 2' if zone == 'practice-paper' else zone
    feats = {k: len(re.findall(v, t, re.M | re.I)) for k, v in FEAT.items()}
    if zone == 'chapter':
        kind = 'exercise' if feats.get('exercise') or (re.search(r'^\s*\d+\s+(a|i)\b', t, re.M) and not feats.get('worked_example')) else 'content'
        if re.search(r'Mixed practice|Checklist of learning', t): kind = 'mixed-practice'
    else:
        kind = zone
    out.append({'page': g, 'part': part, 'part_page': pp, 'zone': zone, 'chapter': chap if zone in ('chapter', 'focus-on', 'review') else None,
                'chapter_title': CHAPTERS.get(chap) if zone == 'chapter' else None, 'section': sec, 'kind': kind,
                'features': {k: v for k, v in feats.items() if v}, 'words': len(t.split())})
print('boundaries', B); print('chapter starts', starts)
os.makedirs(os.path.join(ROOT, 'analysis/textbook'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'analysis/textbook/pages.json'), 'w'), indent=None, separators=(',', ':'), ensure_ascii=False)
import collections as C
print(len(out), C.Counter(p['zone'] for p in out))
rng = {}
for p in out:
    if p['zone'] == 'chapter': rng.setdefault(p['chapter'], []).append(p['page'])
for c, v in sorted(rng.items()): print(c, CHAPTERS[c], min(v), max(v), len(v))
