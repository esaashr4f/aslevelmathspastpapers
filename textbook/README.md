# Textbook

Put your AS Maths textbook PDF(s) here.

- GitHub refuses any single file over **100 MB**. If the PDF is bigger, split it first,
  for example `qpdf --split-pages=200 book.pdf book-part-%d.pdf`, or split it into two halves with any PDF tool,
  and name the parts so they sort in order (`book-part-1.pdf`, `book-part-2.pdf`).
- Say which book and edition it is (for example in this README), so page references can be checked.
- The repo is private. Textbook text and images are never copied into the app; only page references and derived notes are.

## The book in this folder
*A Level Mathematics for OCR A, Student Book 1 (AS/Year 1)*, Brighter Thinking series (Kadelburg, Woolley, Fannon, Ward), in three parts
(PDF pages 1–417, 418–1022, 1023–1338). It is an e-book export with no printed page numbers, so the tool refers to
**global PDF pages 1–1338** (part 2 page 1 = global page 418, part 3 page 1 = global page 1023).
Layout: chapters 1–22 on pages 12–734, two AS practice papers (746–749), answers (751–900), GCSE "Gateway" revision (901–988),
worked solutions (989–1263), worksheet answers (1264–1310), Large Data Set guide (1311–1335).
The text layer holds the prose but most maths expressions are images, so maths is read from page images when needed.
