def L(text, mark, why):
    return {"text": text, "mark": mark, "why": why}

def W(question, lines, answer):
    return {"question": question, "lines": lines, "answer": answer}

def P(question, marks, answer, solution, level):
    return {"question": question, "marks": marks, "answer": answer, "solution": solution, "level": level}

def T(wrong, right, evidence):
    return {"wrong": wrong, "right": right, "evidence": evidence}

def Q(question, answer):
    return {"question": question, "answer": answer}

def R(paper, slug, q):
    return {"paper": paper, "slug": slug, "q": q}
