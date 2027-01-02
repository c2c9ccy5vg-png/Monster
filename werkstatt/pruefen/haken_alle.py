"""Macht in einer Testkopie alle Namen der obersten Ebene ueber window.G erreichbar. haken_alle.py quelle ziel"""
import re,sys
d=open(sys.argv[1],encoding='utf-8').read(); a="if(istHallenprobe){starteHallenprobe();return;}\nshowScreen('intro');\nwindow.__booted=true;"; assert d.count(a)==1   # davor, damit auch ?hallenprobe erreichbar ist
s=d[d.rindex('<script>'):]; namen=[]
for z in s.split('\n'):
    m=re.match(r"(?:async )?function\*? ([A-Za-z_$][\w$]*)\(",z) or re.match(r"(?:const|let|var) ([A-Za-z_$][\w$]*)\s*[=;,]",z)
    if m: namen.append(m.group(1))
    m=re.match(r"(?:let|const) (.*);",z)
    if m and '(' not in m.group(1):
        for t in re.split(r",(?![^\[{]*[\]}])",m.group(1)):
            n=re.match(r"\s*([A-Za-z_$][\w$]*)",t)
            if n: namen.append(n.group(1))
namen=list(dict.fromkeys(namen)); lets={m for z in s.split('\n') if z.startswith('let ') for m in re.findall(r"([A-Za-z_$][\w$]*)\s*(?==|,|;)",z)}
h='window.G={'+','.join(f"get {n}(){{return {n};}}"+(f",set {n}(v){{{n}=v;}}" if n in lets else '') for n in namen)+'};\n'
open(sys.argv[2],'w',encoding='utf-8').write(d.replace(a,h+a)); print(len(namen),'Namen erreichbar')
