# Writing standard for all student-facing content

The student's instruction: **assume the reader knows nothing about AS level maths.** Every lesson, guide, explainer, drill and page follows this.

1. Define every technical word the first time it appears on a page (and link it to the glossary).
2. Explain what a thing *is* and *why it matters* before how to do it.
3. Methods are concrete actions in order ("write the formula you are using, then substitute"), never just principles.
4. Every method has a fully worked example; each written line is labelled with the mark it earns (M1, A1, B1, E1) and why.
5. Short sentences, plain words, one idea per sentence. No unexplained symbols.
6. Say exactly what to write in the exam, and what NOT to write (refused wordings), with the evidence (paper, question).
7. Every number in every example is checked by running Python. Every claim about marking cites a real mark scheme or examiners' report.
8. Paraphrase OCR material; never copy the textbook.

## Learner profile (docs/learner-profile.md) — overrides anything above where they differ
- Concept content: premises first (each labelled definition / convention / established result), then one justified step at a time; derive results rather than state them; show how you'd think of each step.
- Order: a concrete case with real numbers → the mechanism/logic → the general result → "so what do I do with this in the exam".
- No analogies in place of logic. No "just memorise". No "does that make sense?" — end sections with a reasoning problem instead.
- Mark with ⚠ anything that is a simplification or stops being true beyond AS, and separately state what the exam expects.
- Include provenance/history and how mathematicians viewed the idea where it genuinely illuminates it (short, accurate, sourced).
- Exam technique (marks, notation, s.f., show-that) is kept in its own clearly separate sections/pages, after the concept.
- Checks: KEEP the flashcards (data/memorise.json cards stay, as an optional tool), and ADD alongside each card the reason/derivation behind the result plus short reasoning problems.
- The profile ADDS to the content; it never replaces or thins it. Every existing requirement stays in full: complete coverage, exact working mark by mark, every real question, verified numbers, audits. Depth and quality come first.
