# Writing an A level topic page

One page per topic in `spec/topics-h240.json`. Someone who has only read this page, and the pages it `needs`, must be able to answer every past-paper part on the topic **and** sensible variations never asked before. The student teaches themself, is weak at algebra, and wants full marks.

Read first: `docs/learner-profile.md`, `docs/plain-writing.md`. Then run `python3 -I tools/al/brief.py <id>`: it writes a folder with the spec points, every past-paper part using them (with solution and examiners' comments), and the matching AS material, which you should reuse where it is good. Check anything you reuse; do not assume it is right.

## Rules
- Premises first. Say whether each fact is a definition, a law, a convention or a result. Derive results; never say "just memorise". One justified step per line. Concrete case, then why, then general, then use.
- Plain, short, warm sentences. No padding, no analogies standing in for logic, no labels in capitals, no "A · B" strings.
- Keep it calm: say each thing once, in the place it is needed. A section teaches one idea. Prefer a worked example to a paragraph. Do not write a section only to pad out a spec code.
- Every example and drill is original. Never copy or lightly edit an exam question, mark scheme or report. Mention papers only through `refs`.
- June 2026 papers are being saved as an unseen mock. Use them in `covers` only. Never quote, hint at or `ref` them elsewhere.
- Mark what the formulae booklet gives (`spec/given-h240.json`) and what must be known.
- Flag with a `beyond` block anything that stops being true outside the course, or that the exam simplifies.
- Verify every number, example and drill in Python or node. Inline maths sits between $ signs; `w` with kind `math` and `tex` fields are bare LaTeX that KaTeX can render. Escape backslashes properly.

## `content/al/topics/<id>.json`
```
{ "id", "title", "intro": "one or two sentences: what this is and why it matters",
  "before": [{"topic": id, "what": "the exact thing you need from it"}],
  "sections": [{"id": "short-slug", "title": "plain title", "codes": [spec codes], "blocks": [...]}],
  "exam": { "patterns": [{"name", "asked": "how questions put it", "do": ["step", ...], "refs": ["p1-jun2019 4(b)", ...]}],
            "wording": [{"for": "what you are asked to say", "write": "a sentence that earns the mark", "why"}],
            "mistakes": [{"slip", "fix", "refs"}] },
  "first": [{"q": "LaTeX or $ text", "options": [4 strings], "right": index, "why", "wrong": {"index": "why tempting but not best"}}],   (6 to 12)
  "recall": [{"front", "back", "status": "given" | "learn" | "derive"}],
  "covers": {"p1-jun2018 3(i)": ["section-id", ...]} }
```
`covers` lists **every** part the brief lists, with the section or sections here that teach what the part needs from this topic. If one is not fully taught, teach it; never tick it off. `patterns` together should account for how all of them are asked.

Block kinds: `{"k":"text","t"}`, `{"k":"def","term","t"}`, `{"k":"result","name","tex","t","status"}`, `{"k":"derive","title","lines":[line]}`, `{"k":"example","title","q","start":"how you know what to do first","lines":[line],"answer","check"}`, `{"k":"trap","wrong","right","why"}`, `{"k":"beyond","t"}`, `{"k":"steps","title","items"}`, `{"k":"table","head","rows"}`, and `graph`.
A line is `{"w","kind":"math"|"text","why","mark"?}`. `why` is there for every line.

Graphs: `{"k":"graph","title","t":"what to drag and what to notice","x":[min,max],"y":[min,max],"params":[{"name","label","min","max","step","value"}],"curves":[{"y":"expr in x"} or {"px":"expr in t","py":"expr in t","t":[a,b]}, optional "label","dash","fill":[from,to]],"points":[{"x":"expr","y":"expr","label"}],"read":[{"label","value":"expr"}],"arrows":[{"x","y","dx","dy","label"}]}`. Expressions use + - * / ^ ( ), the param names, x, t, pi, e, and sin cos tan asin acos atan sec cosec cot sqrt abs exp ln normpdf(x,m,s) normcdf(x,m,s) binom(n,p,r). Use a graph only where moving something shows the idea. Every one must still make sense with the starting values.

## `content/al/drills/<id>.js`
Fresh-number practice, plain JavaScript, no imports:
```
module.exports = [{ id, section, name: "Find dy/dx for ...", level: 1|2|3,
  make(r) { /* r.int(a,b) inclusive, r.nz(a,b) non-zero, r.pick([...]) */
    return { q: "text with $maths$", a: "answer text with $maths$", steps: [{w, kind, why}] } } }]
```
8 to 20 drills covering every section with something to calculate, easy to exam-hard. Numbers must always come out sensible: no zero denominators, no 1x, no + −3. Compute the answer, never hard-code it, and add `test(q)` style assertions inside `make` with `if (!ok) throw`.

Finish with `python3 -I tools/al/checktopic.py <id>`, which must print OK.

## Lessons from the trial pages
`hyp`, `parametric` and `slopes` are finished examples: open `content/al/topics/hyp.json` and `parametric.json` to see the level and length to aim for.
- Sections are shown one at a time on their own screen, in order, and examples open a line at a time. Six to thirteen sections is normal; a small topic needs fewer.
- Only rely on topics that come earlier in `spec/topics-h240.json`. If a past question also needs a later topic, teach this page's share of it and say so in `before` or the text.
- `check.py`-style tools cannot tell whether `right` points at the best first move. Read each one again and make sure exactly one option is best, and that no wrong option is a sound method.
- Graphs cannot draw implicit curves; use a parametric form. The first param can be dragged on the graph itself. When arrows are used, axes are hidden and scales are equal. Keep every label inside the frame.
- Use curly quotes in prose.
- 8 to 20 drills.
