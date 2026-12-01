def ev(p,s,q): return {"paper":p,"slug":s,"q":q}
def ml(line,mark,why,p,s,q): return {"line":line,"mark":mark,"why":why,"evidence":ev(p,s,q)}
def wl(text,mark,why): return {"text":text,"mark":mark,"why":why}
def P(statement,kind): return {"statement":statement,"kind":kind}
D="definition"; C="convention"; R="established result"
def rc(q,a): return {"question":q,"answer":a}
