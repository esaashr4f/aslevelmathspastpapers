import re,sys,os,html
M={'0028':'(','0029':')','002A':'÷','002B':'+','002D':'−','002E':'.','002F':'×','003E':'[SUN?003E]','003F':'[Math-icon]','003a':'[S]','003b':'[D]','003c':'[R]','003d':'[G]','0041':'[Ans]','0043':'[CATALOG]','0044':'[PAGE▼]','0045':'[EXE]','0046':'[FORMAT]','0047':'[x-root]','0048':'[x^-1]','0049':'[DEL⌫]','004A':'[≈]','004B':"[°'\"]",'004C':'[log_□]','004F':'[OK]','0050':'[◀]','0051':'[▲]','0052':'[▼]','0053':'[SETTINGS]','0054':'[TOOLS]','0055':'[PAGE▲]','0056':'[VARIABLE]','0057':'[▶]','0061':'[AC]','0062':'[BACK]','0063':'[cos]','0064':'[⌄]','0065':'[□/□ frac]','0066':'[f(x)]','0067':'[x^□]','0068':'[HOME]','0069':'[x²]','006A':'[√]','006B':'[×10^x]','006C':'[<]','006F':'[ON]','0072':'[>]','0073':'[SHIFT]','0074':'[tan]','0075':'[^]','0076':'[sin]','0078':'[x]','57374':'(xroot)','57380':'(frac)','57400':'[S⇔D]','57403':'▸','57409':'■','57422':'x^','57457':'$','57460':'·','57462':'ħ'}
for i in range(10): M['003%d'%i]='[%d]'%i
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<div id="conts">(.*?)<div class="btmBox',s,re.S)
    s=m.group(1) if m else s
    s=re.sub(r'<img[^>]*src="[^"]*/key/([0-9A-Za-z_]+)\.png"[^>]*>',lambda m:M.get(m.group(1),'[?'+m.group(1)+']'),s)
    s=re.sub(r'<img[^>]*src="([^"]*)"[^>]*>',lambda m:'{img:'+os.path.basename(m.group(1))+'}',s)
    s=re.sub(r'<(br|p|li|h\d|tr|div)[^>]*>','\n',s)
    s=re.sub(r'<[^>]+>','',s); s=html.unescape(s)
    s=re.sub(r'\n\s*\n+','\n',s)
    out='txt/'+os.path.basename(f).replace('.html','.txt')
    open(out,'w').write(s)
