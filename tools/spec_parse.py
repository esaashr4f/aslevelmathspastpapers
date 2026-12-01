"""NOTE: spec/outcomes.json is now hand-corrected from the rendered PDF pages; this script only writes spec/outcomes.parsed.json for reference.
Parse the H230 spec's detailed content (section 2f) into spec/outcomes.json.
Each outcome: code (1.02d), section (1.02), section title, topic (subject-content column), text, guidance.
Run: python3 -I tools/spec_parse.py"""
import json, os, re, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
txt = subprocess.run(['pdftotext', '-layout', os.path.join(ROOT, 'spec/ocr-h230-specification.pdf'), '-'],
                     capture_output=True, text=True).stdout
start = txt.index('Detailed Content of AS Level Mathematics A', txt.index('Detailed Content of AS Level Mathematics A') + 10)  # skip contents page
lines = txt[start:].splitlines()
SKIP = re.compile(r'Cambridge OCR Level 3|Version \d|OCR Ref\.|^\s*\d+\s*$|Detailed Content|^\s*[123] – ')
sections, outcomes, cur, topic = {}, [], None, ''
for l in lines:
    if re.match(r'\s*3\s+Assessment of', l) or 'Prior knowledge, learning and progression' in l and outcomes:
        break
    if not l.strip() or SKIP.search(l):
        continue
    m = re.match(r'\s+([123]\.\d{2}) ([A-Z][^\t]*?)\s*$', l)
    if m and not re.match(r'\s+[123]\.\d{2}[a-z]', l):
        sections[m.group(1)] = m.group(2).strip(); cur = None; continue
    m = re.match(r'(\s+)([123]\.\d{2}[a-z])(?:\s+(.*))?$', l)
    if m and not (m.group(3) or '').strip():
        # code printed alone on its line: the statement "b) ..." follows on the next line
        cur = {'code': m.group(2), 'section': m.group(2)[:4], 'topic': topic, 'text': '', 'guidance': ''}
        outcomes.append(cur); continue
    if cur is not None and not cur['text'] and re.match(r'\s+[a-z]\)\s', l):
        cur['text'] = re.sub(r'\s{3,}M[A-Z]\d+\s*$', '', re.sub(r'^\s+[a-z]\)\s*', '', l)).strip(); continue
    if m:
        rest = m.group(3)
        mm = re.match(r'(.*?)\s{2,}([a-z]\))\s*(.*)$', rest) or re.match(r'()([a-z]\))\s*(.*)$', rest)
        if mm and mm.group(1).strip():
            topic = mm.group(1).strip()
        body = mm.group(3) if mm else rest
        body = re.sub(r'\s{3,}M[A-Z]\d+\s*$', '', body)
        cur = {'code': m.group(2), 'section': m.group(2)[:4], 'topic': topic, 'text': body.strip(), 'guidance': ''}
        outcomes.append(cur); continue
    if cur is None:
        continue
    ind = len(l) - len(l.lstrip())
    s = re.sub(r'\s{3,}M[A-Z]\d+\s*$', '', l).strip()
    # statement continuation lines sit in the statement column; guidance starts further left
    if ind >= 100 and not cur['guidance']:
        cur['text'] += ' ' + s
    else:
        cur['guidance'] += (' ' if cur['guidance'] else '') + s
for o in outcomes:
    o['section_title'] = sections.get(o['section'], '')
    o['text'] = re.sub(r'\s+', ' ', o['text']); o['guidance'] = re.sub(r'\s+', ' ', o['guidance'])
json.dump({'qualification': 'OCR AS Level Mathematics A (H230)', 'sections': sections, 'outcomes': outcomes},
          open(os.path.join(ROOT, 'spec/outcomes.parsed.json'), 'w'), indent=1, ensure_ascii=False)
print(len(sections), 'sections', len(outcomes), 'outcomes')
for k, v in sections.items(): print(k, v, sum(o['section'] == k for o in outcomes))
