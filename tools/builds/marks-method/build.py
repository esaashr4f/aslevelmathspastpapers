import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import s01, s2, s34, s5, s6, s7, s8, s9, s10

doc = {
    "title": "The method for winning every mark (OCR AS Mathematics A, H230)",
    "about": "How OCR's examiners award each mark, and exactly what to write to earn it, built from all 531 parts (1,425 marks) of the 19 H230 papers (specimen to June 2026), their mark schemes, and the examiners' reports. This is exam technique, kept separate from the mathematics: learn the concept first, then use this to make every mark you have earned visible to the examiner.",
    "how_to_use": [
        "Read 0 (glossary) and 1 (how marking works) once: they are the premises everything else follows from.",
        "Use 2 (setting out working) and 4 (universal routine) on every question you practise.",
        "Use 5-7 when a part says Show that / Prove / Explain; use 8-9 when reviewing a lost mark; use 10 before leaving every part.",
        "Every example marked 'Original' is invented for this file; its numbers were checked by computation (scratchpad verify.py). Every reference is a real part in analysis/p*.json.",
        "Each section ends with a reasoning problem rather than a recall question.",
    ],
    "sources": [
        "analysis/p1-*.json, analysis/p2-*.json (531 parts: marking points with M/A/B/E codes, guidance, pitfalls, type, command word, DR flag)",
        "analysis/examiners/*.json (14 examiners' reports, structured)",
        "analysis/nearmiss/p1.json, p2.json and data/nearmiss-guide.json (near-miss traps with real references)",
        "data/guide.json, data/statements.json (refused wordings)",
        "text/p{n}-{slug}-ms.txt, text/p{n}-specimen-qpms.txt (mark scheme general instructions)",
        "text/p{n}-{slug}-er.txt (examiners' reports, e.g. text/p1-jun2022-er.txt lines 141-172)",
        "text/spec.txt (H230 specification section 2c calculator notes and 2d command words)",
    ],
    "ref_format": "{paper, slug, q}: paper 1 or 2, session slug (specimen, jun2018 ... jun2026, nov2020, nov2021), part label as in analysis/p*.json. June 2018 parts use the analysis labels (e.g. 7(b) for printed 7(ii)).",
    "glossary": s01.glossary(),
    "how_marking_works": s01.how_marking_works(),
    "setting_out_working": s2.setting_out_working(),
    "mark_types": s34.mark_types(),
    "universal_routine": s34.universal_routine(),
    "show_that": s5.show_that(),
    "explain": s6.explain(),
    "proof": s7.proof(),
    "incomplete": s8.incomplete(),
    "misconceptions": None,
    "end_of_part_check": s10.end_of_part_check(),
}

mis = s9.misconceptions()
doc["misconceptions"] = {
    "scope": "Every misconception named in the examiners' reports (analysis/examiners/*.json: per-part 'misconceptions' and each report's misconceptions box), merged where the same wrong idea recurs. Each entry: the wrong idea, the correct idea, the reasoning from premises (why the correct version is true), a test question with its answer, and the parts where examiners reported it.",
    "count": len(mis),
    "items": mis,
}

doc["beyond_AS_flags"] = [
    "⚠ 'A correct answer implies the method' is a marking convention (instruction c), not a mathematical fact: in mathematics an answer without an argument is never a proof. The exam relaxes this only for Find/Solve/Calculate.",
    "⚠ 3 s.f. is the exam's default accuracy convention (from 2019); in real calculation the right accuracy depends on the precision of the data.",
    "⚠ The standard deviation in H230 uses divisor n (P1 June 2022 8(b): 7.93, not 8.36). In wider statistics the sample standard deviation with divisor n − 1 is usually preferred as an estimate of a population value; the exam expects divisor n unless told otherwise.",
    "⚠ d²y/dx² > 0 ⇒ minimum and < 0 ⇒ maximum; if d²y/dx² = 0 the test gives no information (y = x⁴ has a minimum at 0 with d²y/dx² = 0). AS questions are set so the test works.",
    "⚠ OCR treats 'increasing' as f′(x) > 0 in most schemes; strictly, a function can be increasing where f′(x) = 0 at isolated points (y = x³ at 0).",
    "⚠ AS proof uses deduction, exhaustion and counter-example; proof by contradiction and induction come later. The logical standard does not change.",
    "⚠ Mechanics models (particle, light inextensible string, smooth pulley, g = 9.8 constant) are simplifications chosen for the exam; questions on refining a model ask you to remove one of them.",
]

doc["top_rules"] = [
    "Read the command word first: DR, 'Determine' and 'Show that' switch off 'a correct answer implies the method' (instruction c); 'Find' allows a calculator answer.",
    "Write the rule, then the substituted line, then evaluate: the substituted line is the M mark and survives slips (35% of marks are M; another 35% are A marks that need them).",
    "In a show-that, write the line before the given answer, then the given answer exactly ('as required'): 25 real parts in 10 sessions lost this mark.",
    "A wrong answer with no working scores 0: always leave the method on the page in parts worth more than one mark per answer.",
    "Under DR, solve every equation by a named method (factorise, formula, complete the square, factor theorem, logs) on the page; calculator roots score 0 (P1 June 2022 4(b)).",
    "Find every solution in the interval and reject impossible ones with a reason in words; no extras.",
    "Answer the exact object asked, in the form asked: term vs coefficient, y = ..., both coordinates, + c, exact vs 3 s.f., set notation, units.",
    "End every proof, show-that, comparison and test with a conclusion sentence in the question's words and context.",
    "Explanations: decision first, the specific deciding fact, the context named, one point per mark, nothing extra.",
    "Keep exact or full-precision values until the end, use g = 9.8, and if you redo work cross out the old attempt so the one you want marked is the last.",
]

# ---- validation
found = walk_refs(doc, [])
bad = [x for x in found if key_of(x) not in PART]
assert not BAD_REFS, BAD_REFS
assert not bad, bad[:10]

counts = {
    "glossary_terms": len(doc["glossary"]),
    "how_marking_works_rules": len(doc["how_marking_works"]["general_instructions"]),
    "setting_out_layout_rules": len(doc["setting_out_working"]["layout_rules"]),
    "command_words": len(doc["setting_out_working"]["command_words"]),
    "mark_types": len(doc["mark_types"]),
    "routine_steps": len(doc["universal_routine"]["steps"]),
    "show_that_rules": len(doc["show_that"]["rules"]),
    "show_that_worked_examples": len(doc["show_that"]["worked_examples"]),
    "show_that_real_cases": len(doc["show_that"]["real_cases"]),
    "explain_subtypes": len(doc["explain"]["subtypes"]),
    "explain_parts": sum(s["n_parts"] for s in doc["explain"]["subtypes"]),
    "proof_structures": len(doc["proof"]["structures"]),
    "proof_parts": sum(s["n_parts"] for s in doc["proof"]["structures"]),
    "incomplete_groups": len(doc["incomplete"]["groups"]),
    "incomplete_parts": sum(g["n_parts"] for g in doc["incomplete"]["groups"]),
    "misconceptions": len(mis),
    "end_of_part_general": len(doc["end_of_part_check"]["general"]),
    "end_of_part_per_type_groups": len(doc["end_of_part_check"]["per_type"]),
    "refs_total": len(found),
    "refs_unique": len({key_of(x) for x in found}),
}
doc["counts"] = counts
out = os.path.join(ROOT, "data", "marks-method.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
json.load(open(out))
print(json.dumps(counts, indent=1))
print("bytes", os.path.getsize(out))
