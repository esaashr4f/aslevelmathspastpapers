#!/usr/bin/env python3
"""Build app/data/*.json for the AS Maths (H230) revision app from the source data.

Run from the repo root:  python3 tools/merge.py
Re-running picks up any data file that has appeared since (knowledge-working-*.json,
marks-method.json, extra-lessons.json, techniques.json, practice.json, oldspec-s2.json,
map.json, skills.json, question-walkthroughs.json, glossary.json,
start-here.json) with no code change. Missing files
are reported in core.json `sources` and the app shows a "being built" state for them.

Old-spec rule (docs/old-spec-rule.md): only data/oldspec-*.json parts with on_spec = true
are copied, into app/data/oldspec.json, and nothing else reads them.
"""
import datetime
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from common import resolve_unit  # noqa: E402

OUT = os.path.join(ROOT, 'app', 'data')
P = lambda *a: os.path.join(ROOT, *a)  # noqa: E731

SESSION_ORDER = ['specimen', 'jun2018', 'jun2019', 'nov2020', 'nov2021', 'jun2022',
                 'jun2023', 'jun2024', 'jun2025', 'jun2026']
MONTHS = {'jun': 'June', 'nov': 'November'}


def session_label(slug):
    if slug == 'specimen':
        return 'Specimen'
    return f"{MONTHS.get(slug[:3], slug[:3])} {slug[3:]}"


def load(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def write(name, obj, records_key=None):
    """Write JSON; when records_key names a list, put one record per line."""
    path = os.path.join(OUT, name)
    if records_key and isinstance(obj.get(records_key), list):
        head = {k: v for k, v in obj.items() if k != records_key}
        lines = [json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in obj[records_key]]
        txt = json.dumps(head, ensure_ascii=False, separators=(',', ':'))[:-1]
        txt += (',' if head else '') + json.dumps(records_key) + ':[\n' + ',\n'.join(lines) + '\n]}\n'
    else:
        txt = json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '\n'
    with open(path, 'w', encoding='utf-8') as f:
        f.write(txt)
    return len(txt.encode('utf-8'))


def mark_value(code):
    m = re.search(r'[MABE](\d)', code or '')
    return int(m.group(1)) if m else 1


def qnum(q):
    m = re.match(r'\d+', q)
    return m.group(0) if m else q


def hash_slug(q):
    """'9(a)(ii)' -> '9-a-ii' (ASCII, hash safe)."""
    return re.sub(r'[()]+', '-', q).strip('-').replace('--', '-')


# ---------------------------------------------------------------- parts
def build_parts():
    regions = load(P('analysis', 'regions.json'), {})
    tassign = load(P('analysis', 'templates-assign.json'), {})
    parts, papers = [], []
    unresolved_regions = []
    for f in sorted(glob.glob(P('analysis', 'p[12]-*.json'))):
        base = os.path.basename(f)[:-5]
        m = re.fullmatch(r'p([12])-(\w+)', base)
        if not m:
            continue
        a = load(f)
        paper, slug = int(m.group(1)), m.group(2)
        pid0 = f'p{paper}-{slug}'
        reg = regions.get(pid0, {})
        units = {k: {u['label']: u for u in reg.get(k, {}).get('units', [])} for k in ('qp', 'ms')}
        files = {k: os.path.basename(reg[k]['file']) if k in reg else None for k in ('qp', 'ms')}
        if not files['qp']:
            files['qp'] = f'{pid0}-qp.pdf'
        if not files['ms']:
            files['ms'] = f'{pid0}-ms.pdf'
        sizes = {k: reg.get(k, {}).get('pageSize', {}) for k in ('qp', 'ms')}
        ex = load(P('analysis', 'examiners', f'{pid0}.json'))
        km = load(P('analysis', 'knowmap', f'{pid0}.json'), {}).get('parts', {})
        ta = tassign.get(pid0, {})
        er_file = f'{pid0}-er.pdf' if os.path.exists(P('past-papers', 'ocr-a-h230', 'examiners-reports', f'{pid0}-er.pdf')) else None

        def region(kind, label, pages):
            u, exact = resolve_unit(label, units[kind]) if units[kind] else (None, False)
            if u:
                return {'segs': u['segs'], 'exact': exact}
            segs = []
            for pg in pages or []:
                sz = sizes[kind].get(str(pg))
                segs.append([pg, 0, sz[1] if sz else 842])
            unresolved_regions.append(f'{pid0} {kind} {label}')
            return {'segs': segs, 'exact': False, 'fallback': True}

        qlist = []
        for p in a['parts']:
            q = p['q']
            pid = f'{pid0}-{q}'
            ex_part = None
            if ex:
                ex_part = ex.get('parts', {}).get(q)
                if ex_part is None:
                    for k2, v2 in ex.get('parts', {}).items():
                        if hash_slug(k2) == hash_slug(q):
                            ex_part = v2
                rec_ex = ex_part
            else:
                rec_ex = None
            t = ta.get(q, {}) or {}
            mps = p.get('marking_points', [])
            rec = {
                'id': pid, 'h': f'{pid0}-{hash_slug(q)}', 'paper': paper, 'slug': slug, 'q': q, 'qn': qnum(q),
                'section': p.get('section'), 'marks': p.get('marks', 0),
                'spec': p.get('spec', []), 'topic': p.get('topic', ''), 'type': p.get('type', ''),
                'type2': p.get('type2', []), 'cmd': p.get('command_word', ''), 'dr': p.get('dr', False),
                'context': p.get('context', ''), 'answer': p.get('answer', ''),
                'mp': [{'c': x.get('code', ''), 'ao': x.get('ao', ''), 'p': x.get('point', ''), 'v': mark_value(x.get('code'))} for x in mps],
                'guidance': p.get('guidance', {}), 'pitfalls': p.get('pitfalls', []),
                'results': p.get('results_used', []), 'booklet': p.get('in_booklet', []),
                'diff': p.get('difficulty', 2), 'moves': p.get('moves', []), 'scaff': p.get('scaffolded', False),
                'steps': p.get('steps'), 'hence': p.get('hence', False), 'exact': p.get('exact', False),
                'lds': p.get('lds', False), 'why': p.get('why', ''),
                'tpl': t.get('template'), 'tpl2': t.get('secondary'),
                'qp': region('qp', q, p.get('qp_pages')), 'ms': region('ms', q, p.get('ms_pages')),
            }
            if p.get('withdrawn'):
                rec['withdrawn'] = True
            if q in km:
                k = km[q]
                rec['know'] = {'needs': k.get('needs', []), 'given': k.get('given', []), 'new': k.get('new', []),
                               'assumed': k.get('assumed', ''), 'detail': k.get('detail', '')}
            if rec_ex:
                rec['er'] = {kk: rec_ex.get(kk) for kk in ('performance', 'summary', 'common_errors', 'misconceptions',
                                                          'good_practice', 'causes', 'what_went_wrong', 'fix') if rec_ex.get(kk)}
            parts.append(rec)
            qlist.append(q)
        # question-level cut-outs
        qregions = {}
        for qn in dict.fromkeys(qnum(q) for q in qlist):
            first = next(p for p in a['parts'] if qnum(p['q']) == qn)
            allpages = sorted({pg for p in a['parts'] if qnum(p['q']) == qn for pg in p.get('qp_pages', [])})
            u, _ = resolve_unit(qn, units['qp']) if units['qp'] else (None, False)
            if u:
                qregions[qn] = {'segs': u['segs']}
            else:
                # join the part cut-outs of this question
                segs = []
                for p in parts:
                    if p['id'].startswith(pid0 + '-') and p['qn'] == qn:
                        for s in p['qp']['segs']:
                            if s not in segs:
                                segs.append(s)
                qregions[qn] = {'segs': segs or [[pg, 0, 842] for pg in allpages], 'fallback': True}
            del first
        papers.append({
            'id': pid0, 'paper': paper, 'slug': slug, 'label': f'Paper {paper}, {session_label(slug)}',
            'session': session_label(slug), 'total': a.get('total_marks', 75),
            'qp': files['qp'], 'ms': files['ms'], 'er': er_file, 'combined': files['qp'] == files['ms'],
            'questions': list(qregions.keys()), 'qregions': qregions,
            'sizes': {k: {pg: [round(v[0], 1), round(v[1], 1)] for pg, v in sizes[k].items()} for k in ('qp', 'ms')},
            'overview': (ex or {}).get('overview', []), 'afl': (ex or {}).get('assessment_for_learning', []),
            'mbox': (ex or {}).get('misconceptions_box', []),
        })
    papers.sort(key=lambda x: (x['paper'], SESSION_ORDER.index(x['slug']) if x['slug'] in SESSION_ORDER else 99))
    for pp in papers:
        ps = [p for p in parts if p['id'].startswith(pp['id'] + '-')]
        tot = sum(p['marks'] for p in ps) or 1
        pp['avg_diff'] = round(sum(p['diff'] * p['marks'] for p in ps) / tot, 2)
        pp['hard'] = sum(p['marks'] for p in ps if p['diff'] == 3)
        pp['n_parts'] = len(ps)
    return parts, papers, unresolved_regions


# ---------------------------------------------------------------- refs
class RefIndex:
    def __init__(self, parts):
        self.by = {}
        for p in parts:
            self.by[p['id']] = p
            self.by.setdefault(f"p{p['paper']}-{p['slug']}-{hash_slug(p['q'])}", p)
        self.unresolved = []

    def find(self, paper, slug, q, printed=None):
        for lab in [q, printed]:
            if not lab:
                continue
            for key in (f'p{paper}-{slug}-{lab}', f'p{paper}-{slug}-{hash_slug(lab)}'):
                if key in self.by:
                    return self.by[key]['id']
        # 2018 printed order 4(i)(a) <-> 4(a)(i)
        m = re.fullmatch(r'(\d+)\(([ivx]+)\)\(([a-h])\)', q or '')
        if m:
            alt = f'{m.group(1)}({m.group(3)})({m.group(2)})'
            if f'p{paper}-{slug}-{alt}' in self.by:
                return f'p{paper}-{slug}-{alt}'
        return None

    def annotate(self, obj, where=''):
        """Add 'pid' to every {paper, slug, q} dict found anywhere in obj."""
        if isinstance(obj, dict):
            if 'slug' in obj and 'q' in obj and 'paper' in obj and isinstance(obj.get('q'), str):
                try:
                    paper = int(str(obj['paper']).lstrip('pP'))
                except ValueError:
                    paper = obj['paper']
                pid = self.find(paper, obj['slug'], obj['q'], obj.get('printed') or obj.get('q_printed'))
                if pid:
                    obj['pid'] = pid
                else:
                    self.unresolved.append(f"{where}: p{obj['paper']} {obj['slug']} {obj['q']}")
            for v in obj.values():
                self.annotate(v, where)
        elif isinstance(obj, list):
            for v in obj:
                self.annotate(v, where)
        return obj


# ---------------------------------------------------------------- old spec
def build_oldspec():
    manifest = load(P('past-papers', 'MANIFEST.json'), {}).get('files', [])
    url = {m['file']: m.get('url') for m in manifest}
    items, units, files_seen = [], Counter(), []
    for name in ('oldspec-pure', 'oldspec-applied', 'oldspec-s2'):
        d = load(P('data', f'{name}.json'))
        if d is None:
            continue
        files_seen.append(name)
        qs = d['questions'] if isinstance(d, dict) else d
        for q in qs:
            if q.get('on_spec') is not True:  # off-spec parts are dropped entirely
                continue
            units[q.get('unit')] += 1
            it = {k: q.get(k) for k in ('unit', 'session', 'q', 'marks', 'template', 'difficulty', 'summary', 'page')}
            if q.get('note'):
                it['note'] = q['note']
            it['qp_url'] = url.get(q.get('file'))
            it['ms_url'] = url.get(q.get('ms_file'))
            items.append(it)
    return {'files': files_seen, 'units': dict(units), 'items': items} if files_seen else None


# ---------------------------------------------------------------- plan
LAYERS = [
    ('gcse', 'GCSE foundations', 'The GCSE algebra, number and geometry every AS question assumes.', []),
    ('algebra', 'Algebra engine', 'Indices, surds, quadratics, inequalities, polynomials, graphs and proof: used inside almost every other topic.', ['1.02', '1.01', '1.04']),
    ('coord', 'Coordinate geometry', 'Straight lines and circles, built on the algebra engine.', ['1.03']),
    ('trig', 'Trigonometry', 'Exact values, graphs, identities, equations and triangle rules.', ['1.05']),
    ('explog', 'Exponentials and logarithms', 'Log laws, exponential equations and models.', ['1.06']),
    ('calculus', 'Calculus', 'Differentiation, then integration: the largest pure block.', ['1.07', '1.08']),
    ('vectors', 'Vectors', 'Vector arithmetic and geometry in two dimensions.', ['1.10']),
    ('stats', 'Statistics', 'Sampling, data, probability, the binomial distribution, hypothesis tests and the Large Data Set (Paper 1).', ['2.01', '2.02', '2.03', '2.04', '2.05']),
    ('mech', 'Mechanics', 'Units, kinematics, forces and Newton\'s laws (Paper 2).', ['3.01', '3.02', '3.03']),
]


def build_plan(parts, knowledge, templates, gaps, map_rank=None):
    """map_rank: knowledge id -> position in the Map's topological order (when data/map.json has nodes and an order)."""
    map_rank = map_rank or {}
    sec_layer = {s: L[0] for L in LAYERS for s in L[3]}
    part_by = {p['id']: p for p in parts}
    stages = []
    k_stage = {}
    for it in knowledge:
        c = Counter()
        for r in it.get('parts', []):
            p = part_by.get(r.get('pid'))
            if p:
                for s in p['spec'][:1]:
                    c[sec_layer.get(s[:4], 'algebra')] += p['marks']
        k_stage[it['id']] = c.most_common(1)[0][0] if c else 'algebra'
        if it.get('kind') in ('V', 'C'):  # exam conventions and calculator skills belong with exam technique
            k_stage[it['id']] = 'technique'
    t_stage = {}
    for t in templates:
        c = Counter(sec_layer.get(s[:4], 'algebra') for s in t.get('spec', []))
        t_stage[t['id']] = c.most_common(1)[0][0] if c else 'algebra'
    for lid, title, blurb, secs in LAYERS:
        tasks = []
        if lid == 'gcse':
            g = [x for x in gaps if x.get('source') == 'gcse']
            g.sort(key=lambda x: ({'high': 0, 'medium': 1, 'low': 2}.get(x.get('priority'), 3), -x.get('seen', 0)))
            tasks.append({'id': 'gcse-check', 't': f'Check the {len(g)} GCSE foundations in the gap check', 'go': 'learn-gaps-gcse', 'kind': 'gap'})
            tasks.append({'id': 'gcse-diag', 't': 'Take the 40-minute diagnostic test (it reorders this plan)', 'go': 'prac-diag', 'kind': 'test'})
        else:
            ks = [it for it in knowledge if k_stage[it['id']] == lid]
            ks.sort(key=lambda x: (map_rank.get(x['id'], 1e9), -x.get('marks', 0)))
            for it in ks:
                tasks.append({'id': 'k-' + it['id'], 't': it['name'], 'go': 'learn-map-' + it['id'], 'kind': 'learn', 'marks': it.get('marks', 0)})
            ts = [t for t in templates if t_stage[t['id']] == lid]
            ts.sort(key=lambda x: -x.get('stats', {}).get('marks', 0))
            for t in ts:
                tasks.append({'id': 't-' + t['id'], 't': t['name'], 'go': 'exam-templates-' + t['id'], 'kind': 'template', 'marks': t.get('stats', {}).get('marks', 0)})
        marks = sum(p['marks'] for p in parts if sec_layer.get(p['spec'][0][:4] if p['spec'] else '', '') == lid)
        stages.append({'id': lid, 'title': title, 'blurb': blurb, 'sections': secs, 'marks': marks, 'tasks': tasks})
    stages.append({'id': 'technique', 'title': 'Exam technique', 'blurb': 'How marks are awarded, near misses and the written forms the mark schemes require.', 'sections': [], 'marks': 0, 'tasks': [
        {'id': 'x-marks', 't': 'How marks work and setting out working', 'go': 'exam-marks', 'kind': 'read'},
        {'id': 'x-nearmiss', 't': 'Near misses: the checklist', 'go': 'exam-nearmiss', 'kind': 'read'},
        {'id': 'x-wording', 't': 'Wording drill: hypotheses, conclusions, model criticisms', 'go': 'learn-wording', 'kind': 'drill'},
        {'id': 'x-guide', 't': 'Question guide by type', 'go': 'exam-guide', 'kind': 'read'},
        {'id': 'x-calc', 't': 'Calculator: set up and the binomial functions', 'go': 'learn-calc', 'kind': 'read'},
    ] + [{'id': 'k-' + it['id'], 't': it['name'], 'go': 'learn-map-' + it['id'], 'kind': 'learn', 'marks': it.get('marks', 0)}
         for it in sorted(knowledge, key=lambda x: -x.get('marks', 0)) if k_stage[it['id']] == 'technique']})
    stages.append({'id': 'mocks', 'title': 'Timed mocks', 'blurb': 'Full papers in 90 minutes, self-marked against the real mark scheme.', 'sections': [], 'marks': 0, 'tasks': [
        {'id': 'm-1', 't': 'Mock: Paper 1, June 2024', 'go': 'prac-mock-p1-jun2024', 'kind': 'mock'},
        {'id': 'm-2', 't': 'Mock: Paper 2, June 2024', 'go': 'prac-mock-p2-jun2024', 'kind': 'mock'},
        {'id': 'm-3', 't': 'Mock: Paper 1, June 2025', 'go': 'prac-mock-p1-jun2025', 'kind': 'mock'},
        {'id': 'm-4', 't': 'Mock: Paper 2, June 2025', 'go': 'prac-mock-p2-jun2025', 'kind': 'mock'},
        {'id': 'm-5', 't': 'Review My progress and redo the weakest templates', 'go': 'prac-progress', 'kind': 'read'},
    ]})
    stages.append({'id': 'last', 'title': 'Learn last: final gap check', 'blurb': 'Spec items that are rarely or never examined, and gaps no list covered.', 'sections': [], 'marks': 0, 'tasks': [
        {'id': 'l-gaps', 't': 'Work through the final gap check', 'go': 'learn-gaps', 'kind': 'gap'},
        {'id': 'l-bounds', 't': 'Read what is outside the spec and what to learn last', 'go': 'learn-gaps-bounds', 'kind': 'read'},
    ]})
    return stages


# ---------------------------------------------------------------- main
OPTIONAL = [  # (key, source glob/file, app file, label)
    ('working', 'data/knowledge-working-*.json', None, 'Exam working per knowledge item'),
    ('marks', 'data/marks-method.json', 'marks-method.json', 'How marks work and setting out working'),
    ('extra', 'data/extra-lessons.json', 'extra-lessons.json', 'Topics missing from most resources'),
    ('techniques', 'data/techniques.json', 'techniques.json', 'Techniques (16 combinations)'),
    ('practice', 'data/practice.json', 'practice.json', 'Practice set'),
    ('map', 'data/map.json', 'map.json', 'The Map'),
    ('skills', 'data/skills.json', 'skills.json', 'Skills list'),
    ('walk', 'data/question-walkthroughs.json', 'walkthroughs.json', 'Question walkthroughs'),
    ('glossary', 'data/glossary.json', 'glossary.json', 'Glossary'),
    ('start', 'data/start-here.json', 'start-here.json', 'Start here'),
    ('route', 'data/grade-route.json', 'grade-route.json', 'The B-then-A route'),
    ('mguide', 'data/marks-guide.json', 'marks-guide.json', 'How marks work (guide)'),
    ('wguide', 'data/writing-guide.json', 'writing-guide.json', 'Show that, proofs, explanations (guide)'),
    ('base', 'data/base.json', 'base.json', 'The base'),
]
PASS = [  # always-present sources passed through with refs annotated
    ('guide', 'data/guide.json', 'guide.json'),
    ('statements', 'data/statements.json', 'statements.json'),
    ('memorise', 'data/memorise.json', 'memorise.json'),
    ('calculator', 'data/calculator.json', 'calculator.json'),
    ('gaps', 'data/gaps.json', 'gaps.json'),
    ('lds', 'data/lds-guide.json', 'lds.json'),
    ('nearmiss', 'data/nearmiss-guide.json', 'nearmiss.json'),
    ('diagnostic', 'data/diagnostic.json', 'diagnostic.json'),
    ('templates', 'data/templates.json', 'templates.json'),
]


def md_section(path, heading):
    try:
        txt = open(path, encoding='utf-8').read()
    except FileNotFoundError:
        return ''
    m = re.search(r'^## ' + re.escape(heading) + r'.*?$(.*?)(?=^## |\Z)', txt, re.M | re.S)
    return m.group(1).strip() if m else ''


def coverage_for_app(cov):
    """data/coverage.json (tools/claude-paper/build.py) -> app/data/coverage.json, or None when empty.
    PDF paths become bare file names under app/pdf; papers without parts or regions are dropped."""
    if not isinstance(cov, dict) or not cov.get('papers'):
        return None
    base = lambda f: os.path.basename(f) if isinstance(f, str) and f else None  # noqa: E731
    regions = {}
    for pid, r in (cov.get('regions') or {}).items():
        if isinstance(r, dict) and r.get('qp') and r.get('ms'):
            regions[pid] = {k: dict(r[k], file=base(r[k].get('file'))) for k in ('qp', 'ms')}
    papers = []
    for p in cov['papers']:
        pid = p.get('id') or f"p{p.get('paper')}-{p.get('slug')}"
        if pid not in regions or not any(x.get('id') == pid for x in cov.get('parts') or []):
            print(f'coverage: {pid} has no regions or parts; left out')
            continue
        papers.append({**p, 'id': pid, 'qp': base(p.get('qp')) or regions[pid]['qp']['file'],
                       'ms': base(p.get('ms')) or regions[pid]['ms']['file'], 'pab': base(p.get('pab'))})
    keep = {p['id'] for p in papers}
    if not keep:
        return None
    return {'papers': papers, 'regions': {k: v for k, v in regions.items() if k in keep},
            'parts': [x for x in cov.get('parts') or [] if x.get('id') in keep]}


def main():
    os.makedirs(OUT, exist_ok=True)
    parts, papers, unresolved_regions = build_parts()
    refs = RefIndex(parts)
    sizes = {}
    sources = {}

    # pass-through files
    loaded = {}
    for key, src, dst in PASS:
        d = load(P(src))
        sources[key] = {'present': d is not None, 'file': src}
        if d is None:
            continue
        refs.annotate(d, src)
        loaded[key] = d
        sizes[dst] = write(dst, d, 'items' if isinstance(d, dict) and isinstance(d.get('items'), list) and key != 'templates' else None)

    # optional (being written by other agents)
    for key, src, dst, label in OPTIONAL:
        if key == 'working':
            fs = sorted(glob.glob(P(src)))
            sources[key] = {'present': bool(fs), 'file': src, 'label': label, 'files': [os.path.relpath(f, ROOT) for f in fs]}
            continue
        d = load(P(src))
        sources[key] = {'present': d is not None, 'file': src, 'label': label}
        path = os.path.join(OUT, dst)
        if d is None:
            if os.path.exists(path):
                os.remove(path)
            continue
        refs.annotate(d, src)
        loaded[key] = d
        if isinstance(d, dict) and d.get('partial'):
            sources[key]['partial'] = True
        if key == 'glossary':
            sources[key]['count'] = len(d.get('terms', []) if isinstance(d, dict) else d)
        sizes[dst] = write(dst, d, 'terms' if key == 'glossary' and isinstance(d, dict) else None)

    # original practice papers (Claude Papers, Combination Papers): copied as they are, kept apart.
    # The app reads them only in Past questions, Full papers, Mock exam and search, never into the
    # real-question data, statistics, counts or progress by topic.
    cov = coverage_for_app(load(P('data', 'coverage.json')))
    cov_path = os.path.join(OUT, 'coverage.json')
    sources['coverage'] = {'present': bool(cov), 'file': 'data/coverage.json', 'label': 'Original practice papers',
                           'count': len(cov['papers']) if cov else 0}
    if cov:
        sizes['coverage.json'] = write('coverage.json', cov, 'parts')
    elif os.path.exists(cov_path):
        os.remove(cov_path)

    # template instances -> part ids, part -> template annotation is from templates-assign
    tpls = loaded.get('templates', {}).get('templates', [])
    tpl_names = {t['id']: t['name'] for t in tpls}

    # knowledge
    kn = load(P('data', 'knowledge.json'), {'kinds': {}, 'items': []})
    kidx = {it['id']: it for it in load(P('data', 'knowledge-index.json'), {'items': []})['items']}
    working = {}
    for f in sorted(glob.glob(P('data', 'knowledge-working-*.json'))):
        w = load(f, {})
        for it in (w.get('items', []) if isinstance(w, dict) else w):
            if isinstance(it, dict) and it.get('id'):
                working[it['id']] = it
    part_by = {p['id']: p for p in parts}
    kitems = []
    for it in kn['items']:
        ix = kidx.get(it['id'], {})
        prs = refs.annotate([dict(r) for r in ix.get('parts', [])], 'knowledge-index')
        spec = Counter()
        for r in prs:
            p = part_by.get(r.get('pid'))
            if p:
                for s in p['spec']:
                    spec[s] += p['marks']
        rec = dict(it)
        rec.update({'n_parts': ix.get('n_parts', len(prs)), 'marks': ix.get('marks', 0), 'sessions': ix.get('sessions', []),
                    'parts': [{'pid': r.get('pid'), 'role': r.get('role'), 'detail': r.get('detail')} for r in prs if r.get('pid')],
                    'spec': [s for s, _ in spec.most_common(4)]})
        if it['id'] in working:
            w = dict(working[it['id']])
            refs.annotate(w, 'knowledge-working')
            rec['w'] = w
        kitems.append(rec)
    sizes['knowledge.json'] = write('knowledge.json', {'kinds': kn.get('kinds', {}), 'items': kitems}, 'items')
    sources['working']['count'] = len(working)

    # parts: near-miss traps that cite each part
    nm_by_part = defaultdict(list)
    for ch in loaded.get('nearmiss', {}).get('chapters', []):
        for tr in ch.get('traps', []):
            for r in tr.get('refs', []):
                if r.get('pid'):
                    nm_by_part[r['pid']].append([ch['id'], tr['id'], tr.get('title', '')])
    walk_by_part = {}
    if 'walk' in loaded:
        w = loaded['walk']
        lst = w if isinstance(w, list) else next((w[k] for k in ('walkthroughs', 'items', 'parts') if isinstance(w.get(k), list)), None) or next((v for v in w.values() if isinstance(v, list)), [])
        for i, rec in enumerate(lst):
            if not isinstance(rec, dict):
                continue
            pid = None
            part = rec.get('part')
            if isinstance(rec.get('pid'), str):
                pid = rec['pid']
            elif isinstance(part, dict) and isinstance(part.get('pid'), str):
                pid = part['pid']
            elif isinstance(part, str) and part in part_by:
                pid = part
            elif isinstance(rec.get('part_id'), str):
                pid = rec['part_id']
            elif isinstance(rec.get('id'), str) and rec['id'] in part_by:
                pid = rec['id']
            elif rec.get('paper') and (rec.get('slug') or rec.get('session')) and rec.get('q'):
                pid = 'p%s-%s-%s' % (re.sub(r'\D', '', str(rec['paper'])), rec.get('slug') or rec.get('session'), rec['q'])
            if pid in part_by:
                walk_by_part[pid] = str(rec['id']) if rec.get('id') is not None else str(i)
        sources['walk']['linked'] = len(walk_by_part)
    for p in parts:
        if p['id'] in nm_by_part:
            p['nm'] = nm_by_part[p['id']]
        if p['id'] in walk_by_part:
            p['walk'] = walk_by_part[p['id']]
        if p['tpl']:
            p['tplName'] = tpl_names.get(p['tpl'], p['tpl'])
    sizes['parts.json'] = write('parts.json', {'parts': parts}, 'parts')

    # spec
    outcomes = load(P('spec', 'outcomes.json'), {})
    stats = load(P('analysis', 'stats.json'), {})
    cov = stats.get('spec_coverage', {})
    by_code = defaultdict(list)
    for p in parts:
        for i, s in enumerate(p['spec']):
            by_code[s].append([p['id'], 1 if i == 0 else 0])
    outs = []
    for o in outcomes.get('outcomes', []):
        c = cov.get(o['code'], {})
        outs.append({**o, 'cls': c.get('class', 'never'), 'n_sessions': c.get('n_sessions', 0), 'cov_marks': c.get('marks', 0),
                     'primary_marks': c.get('primary_marks', 0), 'parts': by_code.get(o['code'], [])})
    sizes['spec.json'] = write('spec.json', {'qualification': outcomes.get('qualification'), 'sections': outcomes.get('sections', {}),
                                             'uncoded': outcomes.get('uncoded', []), 'outcomes': outs}, 'outcomes')

    # old spec (separate, on-spec only)
    old = build_oldspec()
    sources['oldspec'] = {'present': old is not None, 'file': 'data/oldspec-*.json', 'files': old['files'] if old else []}
    if old:
        sizes['oldspec.json'] = write('oldspec.json', old, 'items')
    sources['oldspec_s2'] = {'present': os.path.exists(P('data', 'oldspec-s2.json')), 'file': 'data/oldspec-s2.json'}

    # plan
    gaps = loaded.get('gaps', [])
    map_rank = {}
    mp = loaded.get('map') if isinstance(loaded.get('map'), dict) else {}
    if mp.get('nodes') and mp.get('order'):
        pos = {str(nid.get('id') if isinstance(nid, dict) else nid): i for i, nid in enumerate(mp['order'])}
        for n in mp['nodes']:
            for k in (n.get('k') or n.get('knowledge') or []):
                r = pos.get(str(n.get('id')))
                if r is not None and r < map_rank.get(k, 1e9):
                    map_rank[k] = r
    plan = build_plan(parts, kitems, tpls, gaps if isinstance(gaps, list) else gaps.get('items', []), map_rank)
    if map_rank:
        sources['map']['plan_order'] = True

    gb = load(P('grade-boundaries', 'h230.json'), {})
    patterns = load(P('analysis', 'patterns.json'), {})
    core = {
        'built': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
        'sources': sources,
        'counts': {'parts': len(parts), 'marks': sum(p['marks'] for p in parts if not p.get('withdrawn')), 'papers': len(papers),
                   'knowledge': len(kitems), 'working': len(working), 'templates': len(tpls),
                   'cards': sum(len(x['cards']) for x in loaded.get('memorise', {}).get('sections', [])),
                   'statements': len(loaded.get('statements', {}).get('items', [])),
                   'gaps': len(gaps if isinstance(gaps, list) else gaps.get('items', [])),
                   'traps': sum(len(c['traps']) for c in loaded.get('nearmiss', {}).get('chapters', [])),
                   'practice': len((loaded.get('practice') or {}).get('questions', [])) if isinstance(loaded.get('practice'), dict) else 0,
                   'extra': len((loaded.get('extra') or {}).get('lessons', [])) if isinstance(loaded.get('extra'), dict) else 0,
                   'oldspec': len(old['items']) if old else 0,
                   'map_nodes': len(mp.get('nodes') or []),
                   'glossary': sources['glossary'].get('count', 0)},
        'papers': papers,
        'sessions': [s for s in SESSION_ORDER if any(pp['slug'] == s for pp in papers)],
        'session_labels': {s: session_label(s) for s in SESSION_ORDER},
        'spec_sections': outcomes.get('sections', {}),
        'kinds': kn.get('kinds', {}),
        'stats': {k: stats.get(k) for k in ('parts', 'marks', 'papers', 'types', 'difficulty', 'difficulty_all', 'moves', 'sections',
                                            'mark_codes', 'ao', 'flag_dr', 'flag_hence', 'flag_exact', 'flag_scaffolded', 'flag_lds',
                                            'coverage_classes', 'sessions_counted', 'new_outcomes_by_session', 'hard_marks', 'boundary_A_range')},
        'patterns': {k: patterns.get(k) for k in ('timing', 'trends', 'weight_vs_spec', 'outlook', 'outlook_note', 'links_within_part')},
        'boundaries': gb,
        'plan': plan,
        'index': {'templates': [[t['id'], t['name'], t.get('section', '')] for t in tpls],
                  'knowledge': [[k['id'], k['name'], k['kind']] for k in kitems],
                  'working': sorted(working)},
        'docs': {
            'findings': open(P('docs', 'findings.md'), encoding='utf-8').read() if os.path.exists(P('docs', 'findings.md')) else '',
            'combinations': open(P('docs', 'combinations.md'), encoding='utf-8').read() if os.path.exists(P('docs', 'combinations.md')) else '',
            'bounds': md_section(P('docs', 'learning-list-plan.md'), 'Boundaries'),
        },
    }
    sizes['core.json'] = write('core.json', core)

    # report
    with open(os.path.join(OUT, '_report.json'), 'w', encoding='utf-8') as f:
        json.dump({'unresolved_refs': refs.unresolved, 'region_fallbacks': unresolved_regions}, f, ensure_ascii=False, indent=1)
    print(f'parts {len(parts)}  papers {len(papers)}  knowledge {len(kitems)} (working {len(working)})')
    for k, v in sources.items():
        print(f"  {'live   ' if v['present'] else 'WAITING'} {k:12s} {v['file']}")
    print(f'unresolved refs: {len(refs.unresolved)}   region fallbacks: {len(unresolved_regions)}')
    tot = 0
    for k, v in sorted(sizes.items()):
        tot += v
        print(f'  {k:22s} {v/1024:8.1f} KB')
    print(f'  total {tot/1024/1024:.2f} MB')


if __name__ == '__main__':
    main()
