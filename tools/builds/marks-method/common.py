"""Shared loaders and helpers for building data/marks-method.json."""
import json, glob, os, re, collections

ROOT = "/home/user/aslevelmathspastpapers"

PARTS = []
for f in sorted(glob.glob(os.path.join(ROOT, "analysis", "p[12]-*.json"))):
    d = json.load(open(f))
    for p in d["parts"]:
        p = dict(p)
        p["_paper"] = d["paper"]
        p["_slug"] = d["slug"]
        PARTS.append(p)

PART = {(p["_paper"], p["_slug"], p["q"]): p for p in PARTS}

EXAM = {}
for f in glob.glob(os.path.join(ROOT, "analysis", "examiners", "*.json")):
    d = json.load(open(f))
    for q, e in d["parts"].items():
        EXAM[(d["paper"], d["slug"], q)] = e

NMG = json.load(open(os.path.join(ROOT, "data", "nearmiss-guide.json")))
TRAP = {}
for c in NMG["chapters"]:
    for t in c["traps"]:
        TRAP[t["id"]] = t

STATEMENTS = {i["id"]: i for i in json.load(open(os.path.join(ROOT, "data", "statements.json")))["items"]}

BAD_REFS = []


def r(s):
    """'1/jun2022/4(b)' -> {'paper':1,'slug':'jun2022','q':'4(b)'}; records invalid refs."""
    paper, slug, q = s.split("/", 2)
    key = (int(paper), slug, q)
    if key not in PART:
        BAD_REFS.append(s)
    return {"paper": int(paper), "slug": slug, "q": q}


def rs(*items):
    return [r(s) for s in items]


def trap_refs(tid):
    return [{"paper": x["paper"], "slug": x["slug"], "q": x["q"]} for x in TRAP[tid]["refs"]]


def trap_count(tid):
    t = TRAP[tid]
    return {"trap": tid, "parts": len(t["refs"]), "sessions": t["sessions"]}


def key_of(ref):
    return (ref["paper"], ref["slug"], ref["q"])


def label(ref):
    return f"P{ref['paper']} {ref['slug']} {ref['q']}"


def mp_list(p):
    return [{"code": m["code"], "awarded_for": m["point"]} for m in p["marking_points"]]


def exam_note(key):
    e = EXAM.get(key)
    if not e:
        return None
    out = {"performance": e.get("performance"), "summary": e.get("summary")}
    if e.get("what_went_wrong"):
        out["what_went_wrong"] = e["what_went_wrong"]
    if e.get("fix"):
        out["fix"] = e["fix"]
    return out


def walk_refs(obj, found):
    """Collect every dict that looks like a ref, anywhere in obj."""
    if isinstance(obj, dict):
        if set(obj.keys()) >= {"paper", "slug", "q"} and isinstance(obj.get("q"), str):
            found.append(obj)
        for v in obj.values():
            walk_refs(v, found)
    elif isinstance(obj, list):
        for v in obj:
            walk_refs(v, found)
    return found
