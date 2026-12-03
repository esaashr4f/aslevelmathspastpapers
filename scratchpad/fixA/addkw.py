import re,glob,sys
KW = {
 'N-NUM-zero-product': r"factoris|\)\s*=\s*0|each factor",
 'N-PROOF-connectives': r"⇒|⇔|⇐|implies|if and only if|converse|≡|identically",
 'N-PROOF-integer-forms': r"n \+ 1|n \+ 2|2k|3k|\bodd\b|\beven\b|consecutive|general (?:case|expressions)|same letter",
 'N-PROOF-deduction': r"E1|conclu|reason|since|so never|structure|general argument|Numerical examples|same letter",
 'N-IND-multiply': r"\bind(?:ex|ices)\b|power|[a-z0-9)][²³⁴⁵⁶⁷⁸⁹]",
 'N-IND-power-of-power': r"\bind(?:ex|ices)\b|power|[a-z0-9)][²³⁴⁵⁶⁷⁸⁹]",
 'N-IND-divide': r"\bind(?:ex|ices)\b|power|[a-z0-9)][²³⁴⁵⁶⁷⁸⁹]",
 'N-QUAD-solve-factorise': r"factoris|⇒ [a-z] = −?\d+(?:/\d+)?,? (?:or )?−?\d|\broots?\b",
 'N-TRIG-right-triangle': r"\b(?:sin|cos|tan)\b|SOH|opposite|adjacent|hypotenuse",
 'N-PROB-independence': r"independ|\)²",
 'N-EXAM-command-words': r"\bdetermine\b|\bstate\b|\bshow\b|\bfind\b|\bcalculate\b|command word|answer only|answers only|without working|bare answer|working (?:is )?required",
}
for f in glob.glob('tools/builds/map/c[0-9][0-9]_*.py'):
    s=open(f).read(); ch=False
    for nid,kw in KW.items():
        m=re.search(r'N\("'+re.escape(nid)+r'",',s)
        if not m: continue
        if re.search(r'exam_kw=', s[m.start():s.find('\nN(', m.end()) if s.find('\nN(', m.end())>0 else len(s)]):
            continue
        j=s.index('chk=', m.end())
        s=s[:j]+'exam_kw=r"'+kw+'", '+s[j:]; ch=True
        print('added',nid,f)
    if ch: open(f,'w').write(s)
