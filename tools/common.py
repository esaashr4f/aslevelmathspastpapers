"""Shared helpers for the data scripts."""
import re

ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii']


def resolve_unit(label, units):
    """Find the cut-out for a part label. Returns (unit, exact).
    Tries the exact label, then the 2018-style printed order 4(i)(a) -> unit '4(i)',
    then the enclosing part and question. `units` is a dict label -> unit."""
    if label in units:
        return units[label], True
    m = re.fullmatch(r'(\d+)(?:\(([a-h])\))?(?:\(([ivx]+)\))?', label)
    if not m:
        return None, False
    q, part, sub = m.groups()
    for cand in ([f'{q}({sub})'] if part and sub else []) + ([f'{q}({part})'] if part else []) + [q]:
        if cand in units:
            return units[cand], False
    return None, False
