"""Shared helper for the glossary builder."""


def E(id, term, kind, aliases, plain, example='', more='', see=(), auto=True, chk=''):
    d = {'id': id, 'term': term, 'kind': kind, 'aliases': list(aliases), 'plain': plain}
    if example:
        d['example'] = example
    if more:
        d['more'] = more
    if see:
        d['see'] = list(see)
    if not auto:
        d['auto'] = False
    if chk:
        d['_chk'] = chk  # Python checks; stripped from the output
    return d
