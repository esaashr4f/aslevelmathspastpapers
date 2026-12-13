"""Download every public OCR A AS Maths (H230) paper, mark scheme, examiners' report
and supporting resource into the repo. Sources: ocr.org.uk and physicsandmathstutor.com.
Run from the repo root:  python3 -I tools/download.py
Writes past-papers/MANIFEST.json (source URL for every file)."""
import json, os, re, subprocess, sys, html, urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OCR = 'https://www.ocr.org.uk/Images/'
PMT_MA = 'https://pmt.physicsandmathstutor.com/download/Maths/A-level/Papers/OCR/AS-Paper-{n}/MA/{s} MA.pdf'

# (slug, {paper: {kind: ocr-file}})  paper 1 = H230/01 Pure & Statistics, paper 2 = H230/02 Pure & Mechanics
S = {
 'jun2018': {1: dict(qp='535662-question-paper-pure-mathematics-and-statistics.pdf', ab='535663-question-paper-pure-mathematics-and-statistics-answer-booklet.pdf', ms='535670-mark-scheme-pure-mathematics-and-statistics.pdf', er='537966-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='535664-question-paper-pure-mathematics-and-mechanics.pdf', ab='535669-question-paper-pure-mathematics-and-mechanics-answer-booklet.pdf', ms='535671-mark-scheme-pure-mathematics-and-mechanics.pdf', er='537967-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'jun2019': {1: dict(qp='620662-question-paper-pure-mathematics-and-statistics.pdf', erratum='620663-question-paper-pure-mathematics-and-statistics-erratum.pdf', ab='620664-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='620770-mark-scheme-pure-mathematics-and-statistics.pdf', er='621628-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='620665-question-paper-pure-mathematics-and-mechanics.pdf', ab='620666-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='620771-mark-scheme-pure-mathematics-and-mechanics.pdf', er='621629-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'nov2020': {1: dict(qp='643815-question-paper-pure-mathematics-and-statistics.pdf', ab='643814-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='643819-mark-scheme-pure-mathematics-and-statistics.pdf', er='650943-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='643817-question-paper-pure-mathematics-and-mechanics.pdf', ab='643816-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='643820-mark-scheme-pure-mathematics-and-mechanics.pdf', er='650944-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'nov2021': {1: dict(qp='667449-question-paper-pure-mathematics-and-statistics.pdf', ab='667448-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='667453-mark-scheme-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='667451-question-paper-pure-mathematics-and-mechanics.pdf', ab='667450-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='667454-mark-scheme-pure-mathematics-and-mechanics.pdf')},
 'jun2022': {1: dict(qp='677307-question-paper-pure-mathematics-and-statistics.pdf', ab='677309-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='677382-mark-scheme-pure-mathematics-and-statistics.pdf', er='688081-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='677310-question-paper-pure-mathematics-and-mechanics.pdf', ab='677311-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='677383-mark-scheme-pure-mathematics-and-mechanics.pdf', er='688080-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'jun2023': {1: dict(qp='704202-question-paper-pure-mathematics-and-statistics.pdf', ab='704203-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='704274-mark-scheme-pure-mathematics-and-statistics.pdf', er='704094-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='704204-question-paper-pure-mathematics-and-mechanics.pdf', ab='704205-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='704275-mark-scheme-pure-mathematics-and-mechanics.pdf', er='704093-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'jun2024': {1: dict(qp='726990-question-paper-pure-mathematics-and-statistics.pdf', ab='726991-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='727060-mark-scheme-pure-mathematics-and-statistics.pdf', er='726888-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='726992-question-paper-pure-mathematics-and-mechanics.pdf', ab='726993-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='727061-mark-scheme-pure-mathematics-and-mechanics.pdf', er='726887-examiners-report-pure-mathematics-and-mechanics.pdf')},
 'jun2025': {1: dict(qp='752677-question-paper-pure-mathematics-and-statistics.pdf', ab='752678-question-paper-pure-mathematics-and-statistics-answer-book.pdf', ms='752747-mark-scheme-pure-mathematics-and-statistics.pdf', er='752568-examiners-report-pure-mathematics-and-statistics.pdf'),
             2: dict(qp='752679-question-paper-pure-mathematics-and-mechanics.pdf', ab='752680-question-paper-pure-mathematics-and-mechanics-answer-book.pdf', ms='752748-mark-scheme-pure-mathematics-and-mechanics.pdf', er='752567-examiners-report-pure-mathematics-and-mechanics.pdf')},
}
SAM = {1: '308732-unit-h230-01-pure-mathematics-and-statistics-sample-assessment-material.pdf',
       2: '308733-unit-h230-02-pure-mathematics-and-mechanics-sample-assessment-material.pdf'}
MA = {'jun2018': 'June 2018', 'jun2019': 'June 2019', 'nov2020': 'Nov 2020', 'specimen': 'Sample'}
PAPERDIR = {1: 'paper-1-pure-statistics', 2: 'paper-2-pure-mechanics'}

RES = {  # resources/
 'formulae-booklet-h230.pdf': 'https://pmt.physicsandmathstutor.com/download/Additional-Assessment-Material/Maths/AS-level/OCR/Component-2/Formulae%20Booklet.pdf',
 'large-data-set-h230-h240.xlsx': OCR + '308727-units-h230-and-h240-large-data-set-lds-sample-assessment-material.xlsx',
 'exploring-our-question-papers.pdf': OCR + '513716-exploring-our-question-papers-as-and-a-level-mathematics-a.pdf',
 'command-words-poster.pdf': OCR + '533968-a-level-maths-command-words-poster.pdf',
 'exam-hints-for-students.pdf': OCR + '596258-exam-hints-for-students.pdf',
 'notes-on-the-large-data-set.docx': OCR + '471937-notes-on-the-large-data-set.docx',
}
SPEC = {'ocr-h230-specification.pdf': OCR + '308720-specification-accredited-as-level-gce-mathematics-a-h230.pdf'}

GB = {  # grade-boundaries/ (whole-qualification documents; H230 rows are extracted later)
 'jun2018': '500690-new-as-level-grade-boundaries-june-2018.pdf', 'jun2019': '552364-reformed-as-level-grade-boundaries-june-2019.pdf',
 'nov2020': '604340-as-a-level-and-core-maths-grade-boundaries-november-2020.pdf', 'nov2021': '643002-as-a-level-and-core-maths-grade-boundaries-november-2021.pdf',
 'jun2022': '658475-as-and-a-level-grade-boundaries-june-2022.pdf', 'jun2023': '690902-as-and-a-level-grade-boundaries-june-2023.pdf',
 'jun2024': '714687-as-and-a-level-grade-boundaries-june-2024.pdf', 'jun2025': '739509-as-and-a-level-grade-boundaries-june-2025.pdf',
 'jun2026': '760861-as-and-a-level-grade-boundaries-june-2026.pdf'}

# Not yet on OCR's public site; mirrored (re-exported via Canva) by exampaperspractice.co.uk.
# Content checked: OCR cover, 'Thursday 14 May 2026', H230/01, 75 marks; 'Friday 22 May 2026', H230/02, 75 marks.
# Both dates match OCR's official June 2026 timetable; Paper 2 answers match a student's Reddit post of 24 May 2026.
EPP = 'https://www.exampaperspractice.co.uk/wp-content/uploads/'
THIRD = {'paper-1-pure-statistics/p1-jun2026-qp.pdf': EPP + 'Question-paper_-June-2026-H230_01.pdf.pdf',
         'paper-1-pure-statistics/p1-jun2026-ms.pdf': EPP + 'Mark-scheme_-June-2026-H230_01.pdf.pdf',
         'paper-1-pure-statistics/p1-jun2026-ab.pdf': EPP + 'Printed-answer-booklet_-June-2026-H230_01.pdf.pdf',
         'paper-2-pure-mechanics/p2-jun2026-qp.pdf': EPP + 'Question-paper_-June-2026-H230_02.pdf.pdf',
         'paper-2-pure-mechanics/p2-jun2026-ms.pdf': EPP + 'Mark-scheme_-June-2026-H230_02.pdf.pdf',
         'paper-2-pure-mechanics/p2-jun2026-ab.pdf': EPP + 'Printed-answer-booklet_-June-2026-H230_02.pdf.pdf'}

OLD = ['c1-ocr', 'c2-ocr', 'm1-ocr', 's1-ocr', 's2-ocr', 'c1-solomon', 'c2-solomon', 'c1-delphis', 'c2-delphis', 'm1-delphis', 's1-delphis']

manifest, failures = [], []

def get(url, dest):
    dest = os.path.join(ROOT, dest)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    rel = os.path.relpath(dest, ROOT)
    if not (os.path.exists(dest) and os.path.getsize(dest) > 1000):
        r = subprocess.run(['curl', '-sSLf', '--retry', '4', '--retry-delay', '2', '-A', 'Mozilla/5.0',
                            '-o', dest, url.replace(' ', '%20')])
        if r.returncode != 0:
            failures.append((rel, url)); print('FAIL', rel, url); return
        with open(dest, 'rb') as f:
            head = f.read(5)
        if dest.endswith('.pdf') and head != b'%PDF-':
            failures.append((rel, url)); os.remove(dest); print('NOT PDF', rel, url); return
    manifest.append({'file': rel, 'url': url, 'bytes': os.path.getsize(dest)})
    print('ok', rel)

def main():
    pp = 'past-papers/ocr-a-h230'
    for slug, papers in S.items():
        for n, kinds in papers.items():
            for kind, f in kinds.items():
                d = 'examiners-reports' if kind == 'er' else PAPERDIR[n]
                get(OCR + f, f'{pp}/{d}/p{n}-{slug}-{kind}.pdf')
    for rel, u in THIRD.items():
        get(u, f'{pp}/{rel}')
    for n, f in SAM.items():
        get(OCR + f, f'{pp}/{PAPERDIR[n]}/p{n}-specimen-qpms.pdf')
    for slug, s in MA.items():
        for n in (1, 2):
            get(PMT_MA.format(n=n, s=s), f'{pp}/model-answers-pmt/p{n}-{slug}-ma.pdf')
    for name, u in RES.items():
        get(u, f'resources/{name}')
    for name, u in SPEC.items():
        get(u, f'spec/{name}')
    for slug, f in GB.items():
        get(OCR + f, f'grade-boundaries/gb-{slug}.pdf')
    # old specification (pre-2017) AS units, listed on PMT's OCR AS page as extra practice
    for page in OLD:
        src = subprocess.run(['curl', '-sSLf', '-A', 'Mozilla/5.0',
                              f'https://www.physicsandmathstutor.com/A-level-maths-papers/{page}/'],
                             capture_output=True, text=True).stdout
        urls = sorted(set(html.unescape(u) for u in re.findall(r'href="([^"]+\.pdf)"', src)))
        for u in urls:
            name = urllib.parse.unquote(u.rsplit('/', 1)[1])
            if name.lower().startswith('combined'):
                continue  # combined compilations duplicate the individual papers
            name = re.sub(r'[^A-Za-z0-9.\-]+', '-', name).strip('-').lower()
            get(u, f'past-papers/old-spec/{page}/{name}')
    json.dump({'files': manifest, 'failures': failures}, open(os.path.join(ROOT, 'past-papers/MANIFEST.json'), 'w'), indent=1)
    print(len(manifest), 'files,', len(failures), 'failures')

main()
