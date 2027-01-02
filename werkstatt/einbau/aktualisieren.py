"""Bringt neue Bilder und Angaben in eine index.html, in der die Weltgrafik schon steckt.
python3 aktualisieren.py index.html BILDERORDNER ANGABENORDNER ZIELORDNER
BILDERORDNER und ANGABENORDNER sind die beiden Ordner, die malen/spielpaket.py gefuellt hat. Im ZIELORDNER liegen danach index.html und welt/<neue Nummer>/.
Die neue Nummer verhindert, dass Browser alte und neue Bilder mischen. Den alten Ordner welt/<alte Nummer> kann man danach loeschen."""
import json,os,re,shutil,sys
Q,BI,AN,Z=sys.argv[1:5]; s=open(Q,encoding='utf-8',newline='').read()
def pruef(rows):
    h=2166136261
    for r in rows:
        for c in r: h=((h^ord(c))*16777619)&0xffffffff
    return h
def liste(i): a=s.index('rows:[',i)+6; return re.findall(r"'([^']*)'",s[a:s.index(']',a)])
def viele(kopf,n=8):
    i=s.index(kopf); L=[]
    for _ in range(n): i=s.index('{rows:[',i)+1; L.append(liste(i))
    return L
# die Karten, wie sie jetzt im Spiel stehen
KARTE={'lichthausen':liste(s.index('const PROLOGUE_TOWN={')),'proroute':liste(s.index('const PROLOGUE_ROUTE={'))}
for kopf,art in (('const MAPS=[','route'),('const CITY_DEFS=[','stadt'),('const ARENA_DEFS=[','halle')):
    for a,r in enumerate(viele(kopf)): KARTE[f'{art}{a}']=[z[:10]+{1:'NN',16:'SS'}[y]+z[12:] if art=='route' and y in(1,16) else z.replace('H','.') if art=='route' else z for y,z in enumerate(r)]
for e,r in enumerate(viele('const LIGA_ETAGEN=[',4)): KARTE[f'halle7_{e+1}']=r            # die Saele ueber dem Tanzsaal
def ganz(q): return {k:ganz(v) for k,v in q.items()} if isinstance(q,dict) else [ganz(v) for v in q] if isinstance(q,list) else int(q) if isinstance(q,float) and q==int(q) else q   # 44.0 als 44 spart einige Kilobyte
seite=s.index('const SIDE_AREAS={'); W=ganz(json.load(open(f'{AN}/welt.json',encoding='utf-8'))); K=json.load(open(f'{AN}/karten.json',encoding='utf-8')); falsch=[]
for id,o in W['orte'].items():
    if id not in KARTE: m=re.search(r'\n  '+id+r':\{',s[seite:]); assert m,id+' gibt es im Spiel nicht'; KARTE[id]=liste(seite+m.start())
    if KARTE[id]!=K[id]: falsch.append(id)
    o['k']=pruef(K[id])                                              # das Bild gilt fuer die Karte, fuer die es gezeichnet wurde
KA=sorted(f[6:-4] for f in os.listdir(BI) if f.startswith('kampf_') and not f.endswith('_2.png'))
def eins(muster,neu):
    global s
    assert len(re.findall(muster,s))==1,muster; s=re.sub(muster,lambda m: neu,s)
alt=int(re.search(r"const WELT_ORDNER='welt/(\d+)/'",s).group(1)); eins(r"const WELT_ORDNER='welt/\d+/'",f"const WELT_ORDNER='welt/{alt+1}/'")
eins(r'(?m)^const WELT=\{.*\};$','const WELT='+json.dumps(W,ensure_ascii=False,separators=(',',':'))+';'); eins(r'(?m)^const WELT_KAMPF=\[.*\];$','const WELT_KAMPF='+json.dumps(KA)+';')
os.makedirs(f'{Z}/welt',exist_ok=True); shutil.rmtree(f'{Z}/welt/{alt+1}',ignore_errors=True); shutil.copytree(BI,f'{Z}/welt/{alt+1}'); open(f'{Z}/index.html','w',encoding='utf-8',newline='').write(s)
print('welt/%d -> welt/%d,'%(alt,alt+1),len(W['orte']),'Orte,',len(KA),'Kampfhintergruende.','Karte und Bild passen ueberall zusammen.' if not falsch else 'ACHTUNG, Karte im Spiel weicht vom Bild ab (dort erscheinen die alten Kacheln): '+', '.join(falsch))
