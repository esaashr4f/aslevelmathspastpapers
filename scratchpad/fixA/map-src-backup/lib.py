"""Authoring helpers for data/map.json. Content files call F(), N(), W(), I()."""
FOUNDATIONS, NODES, WHY, IDEAS = [], [], [], []


def F(id, statement, kind, why, beyond=None, consequences_note=None):
    FOUNDATIONS.append(dict(id=id, statement=statement, kind=kind,
                            why_this_is_a_starting_point=why, beyond_as=beyond))


def N(id, title, area, k, spec, statement, tf, der, beyond=(), notes="",
      tpl=None, kw=None, hist=None, ib=False, what=(), extra_deps=(), chk=None, exam_kw=None):
    """tf = (prompt, h1, h2, h3, answer); der = [(step, because_id), ...]
    tpl: restrict evidence to these templates; kw: regex on context+detail.
    hist: string, or 'K' to copy the primary knowledge item's history.
    ib: also include the primary knowledge item's beyond_as list.
    tpl=[] means: no past-paper evidence of its own (used inside other nodes).
    chk: Python source (sympy available as sp) whose asserts verify every number.
    exam_kw: optional regex; exam-layer lines (mark lines, expectations, alternatives, refused, DR) are kept
    only when their text matches it, so a node shows only marking about its own rule."""
    NODES.append(dict(id=id, title=title, area=area, k=list(k), spec=list(spec),
                      statement=statement, tf=tf, der=der, beyond=list(beyond),
                      notes=notes, tpl=tpl, kw=kw, hist=hist, ib=ib,
                      what=list(what), extra_deps=list(extra_deps), chk=chk,
                      exam_kw=exam_kw))


def W(id, question, steps, deps, chk=None):
    """steps = [(text, because_id)]; chk = optional Python asserts for any numbers."""
    WHY.append(dict(id=id, question=question, answer_steps=list(steps), depends_on=list(deps), chk=chk))


def I(id, area, title, statement, consequences):
    IDEAS.append(dict(id=id, area=area, title=title, statement=statement,
                      consequences=list(consequences)))
