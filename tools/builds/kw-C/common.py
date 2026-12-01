def E(p, s, q):
    return {"paper": p, "slug": s, "q": q}


def ML(line, mark, why, p=None, s=None, q=None):
    return {"line": line, "mark": mark, "why": why, "evidence": E(p, s, q) if p else None}


def P(statement, kind):
    return {"statement": statement, "kind": kind}


def L(text, mark, why):
    return {"text": text, "mark": mark, "why": why}


def RC(q, a):
    return {"question": q, "answer": a}
