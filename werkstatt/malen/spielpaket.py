"""Packt die Weltgrafik fuer das Spiel: Bilder nach ZIELORDNER (im Spiel welt/1), Angaben dazu als welt.json, die neuen Karten als karten.json.
Beides baut einbauen.py in die index.html ein. Aufruf: python3 spielpaket.py ZIELORDNER ANGABENORDNER

Dinge, die sich im Spiel aendern, stehen je Ort unter wenn als [Bedingung, Bild, x, y, Fusspunkt]. Bedingungen:
  n / N      Schranke nach Norden zu / offen          f:x:y / g:x:y   Fund liegt noch da / ist mitgenommen
  e:x:y / p:x:y  Spiegel unberuehrt / Trugbild entdeckt   j:x:y   unsichtbare Wand entdeckt
  k / K      Tuer zum Pfad der Krone zu / offen       h   Hera noch nicht besiegt"""
import sys,os,json,re,hashlib,karte,leute8,kleinteile as KT,liga_orte as LO,wald,kueste,steppe,steppenbau as SB,asche,moor,gebirge,liga
from scipy.ndimage import binary_erosion
from innen import *
from steinkreis import *
from wiese import wiese
from innen1 import waldhalle_innen,schreiberei,rolle
from kueste_orte import wrack,kuestenhalle_innen,rinnenbild,signal,WRACK_SPERR
from steppe_orte import windmuehle,steppenhalle_innen,windfeld,MUEHLE_SPERR
from asche_orte import schmiede
from krater_innen import kraterhalle_innen,glutplatte,lavaloch,felder,HALLE4_SPERR
from moor_orte import ruinen,RUINEN_SPERR
from moor_innen import moorhalle_innen,portal,scheibe,MOORHALLE_LEUCHTER
from gebirge_orte import felsenhalle_innen,aussicht,HALLE6_SPERR,AUSSICHT_SPERR
from liga_orte import archiv,pfad_der_krone,ARCHIV_SPERR,PFAD_SPERR
from liga_turm import SAELE,SAAL,SIEGEL4,saal_bilder,flamme as meisterflamme
Z=sys.argv[1]; AN=sys.argv[2]; os.makedirs(Z,exist_ok=True); os.makedirs(AN,exist_ok=True)
for f in os.listdir(Z):
    if f.endswith('.png'): os.remove(f'{Z}/{f}')
BL=[]; NR={}; BLATT=['blatt']; AKT=0                              # Bilder, schon gepackte, Namen der Blaetter, aktuelles Blatt
def bild(b):
    """gleiche Bilder je Blatt nur einmal, leere Raender ab. Rueckgabe: Nummer, Versatz"""
    q=np.nonzero(b[...,3]); y0,y1,x0,x1=q[0].min(),q[0].max()+1,q[1].min(),q[1].max()+1; c=b[y0:y1,x0:x1].copy(); c[c[...,3]==0]=0; k=(AKT,hashlib.md5(c.tobytes()+str(c.shape).encode()).hexdigest())
    if k not in NR: NR[k]=len(BL); BL.append((AKT,c))
    return NR[k],int(x0),int(y0)
schluessel=lambda b: hashlib.md5(b.tobytes()+str(b.shape).encode()).hexdigest()
def tuer_offen():
    """alle vier Splitter sitzen, hinter der Tuer beginnt der Sternenhimmel"""
    b=LO.tuersiegel().copy()
    for x,y in ((11,14),(11,42),(7,20),(16,36)): b[y-1:y+2,x-1:x+2,:3]=hx('#ffd35a'); b[y-1,x-1,:3]=hx('#fffbe0'); b[y+1,x+1,:3]=hx('#d9862a')
    m=(b[...,:3]==np.array(hx('#1f1a40'))).all(2); Y,X=np.mgrid[0:b.shape[0],0:b.shape[1]]; b[m,:3]=hx('#4a3892'); b[m&(Y>30),:3]=hx('#6a4ca8'); b[m&(Y>42),:3]=hx('#9068bc'); b[m&((X*7+Y*5)%17==0),:3]=(255,255,255); return b
# Welches Bild steht in der Zeichnung, und was tritt im Spiel wann an seine Stelle
WECHSEL={schluessel(a):L for a,L in (
 (schranke(False),[('N',schranke(False)),('n',schranke(True))]),(schranke(True),[('N',schranke(False)),('n',schranke(True))]),
 (liga.goldgitter(False),[('N',liga.goldgitter(False)),('n',liga.goldgitter(True))]),(liga.goldgitter(True),[('N',liga.goldgitter(False)),('n',liga.goldgitter(True))]),
 (heilkraut(),[('f:18:11',heilkraut())]),(rolle(),[('f:15:9',rolle())]),
 (LO.vitrine(),[('f:11:5',LO.vitrine()),('g:11:5',KT.vitrine_leer())]),(LO.tuersiegel(),[('k',LO.tuersiegel()),('K',tuer_offen())]),(LO.valenor_klein(42),[('h',LO.valenor_klein(42))]))}
def dinge_liste(O):
    """stehende Dinge und die, die an eine Bedingung geknuepft sind. Ersatzbilder stehen auf demselben Fusspunkt, waagrecht mittig"""
    L=[]; W=[]
    for q in sorted(O,key=lambda q:q[0]):
        u,b,x,y=q[:4]; art=q[6] if len(q)>6 else None; V=[(art,b)] if art else WECHSEL.get(schluessel(b))
        if not V: i,dx,dy=bild(b); L.append([i,int(x)+dx,int(y)+dy,round(float(u),1)]); continue
        for w,c in V: i,dx,dy=bild(c); W.append([w,i,int(x)+(b.shape[1]-c.shape[1])//2+dx,int(y)+b.shape[0]-c.shape[0]+dy,round(float(u),1)])
    return L,W
def boden_png(z,name):
    im=Image.fromarray(z[...,:3]); n=len(np.unique(z[...,:3].reshape(-1,3),axis=0)); p=im.quantize(min(n,256),dither=0); assert n>256 or (np.array(p.convert('RGB'))==z[...,:3]).all(),name; p.save(f'{Z}/{name}.png',optimize=True); return os.path.getsize(f'{Z}/{name}.png')
DINGLICH={'Wegweiser'}                                                # steht schon als Ding auf der Karte
def person(n,bond=None):
    """vier Blickrichtungen: v vorn, s links, e rechts, r hinten, dazu die Hoehe. Die Starter gibt es nur von vorn"""
    g=len(D['gebiete'])-1; L=D['leute'].setdefault(g,{})
    if n in L: return
    A={}
    for r in 'v' if bond else 'vser':
        b,m=(START[bond],13) if bond else karte.ansicht(n,r); i,dx,dy=bild(b); A[r]=[i,11-m+dx,dy-b.shape[0]-1]
        if r=='v': A['h']=b.shape[0]
    L[n]=A
def leute(id):
    for q in ORTE[id]['trainer']+ORTE[id]['npc']:
        n=q.get('name') or q.get('n')
        if q.get('pos') and q.get('kind') not in('stone','shelf') and n not in DINGLICH: person(n,q.get('bond'))
def anhang(z,O,rows):
    """Karten mit weniger als 16 Zeilen fuellen den Bildschirm nicht: Wald darunter setzen"""
    ORTE['_']=dict(id='_',area=0,loc='side',trainer=[],npc=[],link=[],rows=rows); z2,O2=male_ort('_',ebenen=True,leute_an=False); h=z.shape[0]; return np.concatenate([z,z2],0),O+[[q[0]+h,q[1],q[2],q[3]+h,*q[4:]] for q in O2]
# ---------- Lichtkarten und Nebel
RASTER=lambda H,B: np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[np.mgrid[0:H,0:B][0]%4,np.mgrid[0:H,0:B][1]%4]/16.-.5
def lichtkarte(H,B,Q,dunkel=.42,grund=True):
    """feste Lichter als Karte zum Multiplizieren"""
    Y,X=np.mgrid[0:H,0:B]; L=np.zeros((H,B)); F=np.zeros((H,B,3))
    for x,y,r,st,c in Q: q=np.clip(1-np.hypot(X-x,(Y-y)*1.12)/r,0,1)**.75*st; L=np.maximum(L,q); F+=q[...,None]*(np.array(hx(c))/255.-.80)*.55
    S=np.clip(np.round((L+RASTER(H,B)*.16)*4)/4,0,1); F=np.round(F*24)/24; k=dunkel+(1.06-dunkel)*S; a=np.clip(k[...,None]*(1+F)*255,0,255).astype(np.uint8)
    if not grund: a[S==0]=0
    return a
def dunkelheit(id,Q,dunkel=.42): Image.fromarray(lichtkarte(396,484,Q,dunkel)).quantize(64,dither=0).save(f'{Z}/licht_{id}.png',optimize=True); return 1
def endlos(h,w,g,seed): n=gaussian_filter(np.random.default_rng(seed).random((h,w)),(g*.55,g),mode='wrap'); return (n-n.min())/(n.max()-n.min())
def nebelmaske(id,zeichen='T',weit=20,ab=.12,st=1.5,rows=None):
    """wo der Nebel liegt: dicht ueber den genannten Feldern, nach innen lichter"""
    m=np.kron(np.array([[c in zeichen for c in r] for r in (rows or ORTE[id]['rows'])]).astype(float),np.ones((T,T))); s=np.clip((gaussian_filter(m,weit)-ab)*st,0,1); M=np.zeros((99,121,4),np.uint8); M[...,3]=(s[2::4,2::4]*255).astype(np.uint8); Image.fromarray(M).save(f'{Z}/nebel_{id}.png',optimize=True); return 1
def schein(r,s,c='#9feaff'):
    b=np.zeros((2*r,2*r,4),np.uint8); Y,X=np.mgrid[0:2*r,0:2*r]; k=np.clip(np.round((np.clip(1-np.hypot(X-r,(Y-r)*1.2)/r,0,1)+RASTER(2*r,2*r)*.22)*3)/3,0,1)*s; b[...,:3]=hx(c); b[...,3]=(k*255).astype(np.uint8); return b
def wellen(z,O,st,zahl=70,seed=1):
    """Stellen im offenen Wasser, an denen im Spiel kleine Wellen aufblitzen duerfen: nie auf Booten, Stegen oder Ufern"""
    c=z.copy()
    for u,b,x,y,*_ in sorted(O,key=lambda q:q[0]): auf(c,b,int(x),int(y))
    v=st['wasser']; F=[v[1],v[2],v[3],mix(v[2],hx('#1f6b9a'),.45)]; m=np.zeros(c.shape[:2],bool)
    for f in F: m|=(np.abs(c[...,:3].astype(int)-np.array(f)).sum(2)<=3)
    m=binary_erosion(m,np.ones((7,15))); r=np.random.default_rng(seed); L=[]
    for y,x in r.permutation(np.argwhere(m))[:4000]:
        if len(L)>=zahl: break
        if all(abs(x-a)>13 or abs(y-e)>7 for a,e in L): L.append((int(x)-3,int(y)))
    return dict(p=L,f='#%02x%02x%02x'%tuple(v[3]),h='#%02x%02x%02x'%tuple(v[4]))
def dreh(bilder,x,y,u,takt):
    """bewegtes Ding: Bilder in Reihenfolge mit Versatz, Ort der linken oberen Ecke, Fusspunkt, Bilder je Sekunde"""
    return dict(b=[bild(b) for b in bilder],x=int(x),y=int(y),u=u,t=takt)
P=lambda ziel,x,y,r,*f: {f'{a},{b}':[ziel,x if x is not None else a,y,r] for a,b in f}
nord,sued=((10,1),(11,1)),((10,16),(11,16))
D=dict(gebiete=[],orte={},held={},zeichen={},gras={},leute={}); KARTEN={}; summe=0
def ort(id,start,tore,z,O,wasser=None,**mehr):
    """nimmt einen Ort auf. mehr: sperr, dunkel, nebel, schein, fliegen, rows, luft und was sich bewegt"""
    global summe
    if wasser: mehr['wellen']=wellen(z,O,wasser)
    rows=mehr.pop('rows',ORTE[id]['rows']); sp=mehr.pop('sperr',[]); mehr.pop('zu',0); mehr.pop('halle',0); zusatz=mehr.pop('zusatz',[]); g=boden_png(z,'boden_'+id); summe+=g; L,W=dinge_liste(O)
    for w,b,x,y,u in zusatz: i,dx,dy=bild(b); W.append([w,i,x+dx,y+dy,u])
    K=[list(r) for r in rows[:len(ORTE[id]['rows'])]]; halle=ORTE[id]['loc']=='arena'
    for x,y in sp: K[y][x]='B' if halle else 'O'                  # was fest aussieht, sperrt auch
    KARTEN[id]=[''.join(r) for r in K]; o=D['orte'][id]=dict(h=z.shape[0]//T,dinge=[c for q in L for c in q],**mehr)
    if W: o['wenn']=W
    leute(id); print('%-26s Boden %5.1f KB, %4d Dinge, %d bedingt'%(id,g/1024,len(L),len(W)))
def gebiet(name,buschel):
    """neues Blatt. buschel: drei kleine Bilder, die der Figur im hohen Gras vor den Beinen stehen, gespeichert als Bild, Versatz zur Figur"""
    global AKT
    BLATT.append(f'blatt_{len(D["gebiete"])}'); AKT=len(BLATT)-1; D['gebiete'].append(name); D['gras'][len(D['gebiete'])-1]=[[i,dx+11-buschel[0].shape[1]//2+(j-1)*(9 if buschel[0].shape[1]<13 else 8),dy-8-j%2] for j,(i,dx,dy) in enumerate(map(bild,buschel))]
def vor_den_beinen(R,t):
    L=[]
    for z in R[:3]: b=Bild(len(z[0]),len(z)); b.raster(0,0,z,dict(zip('hbd',t))); L.append(b.a)
    return L
k=dict(ebenen=True,leute_an=False)
# ---------- gemeinsames Blatt
for w in 'jm': D['held'][w]={r:[bild(haupt(w,r,s,muetze=True)) for s in (0,1,2)] for r in 'vrse'}
for a in ZEI: D['zeichen'][a]=bild(zeichen(a))[0]
S=np.zeros((9,17,4),np.uint8); Y,X=np.mgrid[0:9,0:17]; S[((X-8)/7.6)**2+((Y-4)/3.6)**2<=1]=(12,16,32,72); D['schatten']=bild(S)[0]
D['splitter']=bild(KT.splitter())[0]; D['funkeln']=[bild(KT.funkeln(i))[0] for i in range(3)]
a=lichtkarte(172,172,[(86,86,86,.92,'#fff0d8')],grund=False); Image.fromarray(a).quantize(32,dither=0).save(f'{Z}/licht_held.png',optimize=True)
n=endlos(396,484,17,5)*.7+endlos(396,484,7,6)*.3; k_=np.clip(np.round((np.clip((n-.44)*3.4,0,1)+RASTER(396,484)*.2)*4)/4,0,1)*.46; N=np.zeros((396,484,4),np.uint8); N[...,:3]=hx('#dcebf2'); N[...,3]=(k_*255).astype(np.uint8); N[N[...,3]==0]=0
Image.fromarray(N).quantize(8,method=Image.Quantize.FASTOCTREE,dither=0).save(f'{Z}/nebel.png',optimize=True)
WIESE=['falter','laub']
# ---------- Mooswiese
g=MOOS['gras']; gebiet('Mooswiese',vor_den_beinen(HALME,[mix(g[0],(255,255,220),.10),mix(g[3],g[4],.35),mix(g[4],hx('#17352b'),.42)]))
D['kuebel']=[bild(schiebeblock(MOOSHALLE,0,a)) for a in (False,True)]; D['tor']=[bild(torflügel(MOOSHALLE,a).a) for a in (False,True)]
ort('lichthausen',[11,12,'v'],{**P('proroute',None,14,'r',*nord),**P('bindungswiese',10,9,'r',(20,9))},*anfang_vorschlag(**k),rows=LICHT_NEU,wasser=MOOS,luft=WIESE)
z,O=wiese(2,**{**k,'pfeile':False}); z,O=anhang(z,O,['TTTTTTTTTTPPTTTTTTTTTT']*4); karte.pfeil(z,11*T,12*T-8,'s')     # Der Weg fuehrt im Bild weiter nach Sueden, also liegt der Ausgang eine Zeile tiefer
WIESE_NEU=ORTE['bindungswiese']['rows'][:]; WIESE_NEU[10]='T.........PP.........T'; WIESE_NEU[11]='TTTTTTTTTTDDTTTTTTTTTT'; ort('bindungswiese',[10,9,'r'],None,z,O,rows=WIESE_NEU,luft=WIESE)
ort('proroute',[10,14,'r'],{**P('stadt0',None,15,'r',*nord),**P('lichthausen',None,2,'v',*sued)},*male_ort('proroute',extra=WEG_PRO,**k),luft=WIESE)
ort('stadt0',[10,14,'r'],{**P('route0',None,15,'r',*nord),**P('proroute',None,2,'v',*sued),**P('halle0',10,15,'r',(16,5))},*male_ort('stadt0',**k),wasser=MOOS,luft=WIESE)
ort('route0',[10,15,'r'],{**P('stadt1',None,15,'r',*nord),**P('stadt0',None,2,'v',*sued),**P('mooshain_steinkreis',11,15,'r',(1,6)),**P('mooshain_hoehle',10,15,'r',(5,12))},*male_ort('route0',**k),luft=WIESE)
ort('mooshain_steinkreis',[11,15,'r'],P('route0',2,6,'e',(11,16)),*steinkreis(**k),sperr=[[10,9],[12,9]],nebel=nebelmaske('mooshain_steinkreis'),schein=[[bild(schein(17,.24))[0],x*T+11,(y+1)*T-22] for x,y in STEINE]+[[bild(schein(40,.26))[0],11*T+11,10*T-34]],fliegen=[88,70,308,280,26])   # die Seiten des Uralten Steins im Spiel sperren
z,O,Q=hoehle(ebenen=True); ort('mooshain_hoehle',[10,15,'r'],P('route0',5,11,'r',(10,16)),z,O,dunkel=dunkelheit('mooshain_hoehle',Q))
ort('halle0',[10,15,'r'],P('stadt0',16,6,'v',*sued),*mooshalle(**k),sperr=[[x,2] for x in (3,4,5,6,15,16,17,18)])          # Brunos Beete: in der Karte heute begehbar, im Spiel sperren
# ---------- Flüsterwald
gebiet('Flüsterwald',vor_den_beinen(wald.FARNE,wald.WALD['halm']))
ort('stadt1',[10,14,'r'],{**P('route1',None,15,'r',*nord),**P('route0',None,2,'v',*sued),**P('halle1',10,15,'r',(16,5))},*furt_vorschlag(**k),rows=FURT_NEU,wasser=wald.WALD,luft=['laub'])
ort('route1',[10,15,'r'],{**P('stadt2',None,15,'r',*nord),**P('stadt1',None,2,'v',*sued),**P('fluesterwald_schreiberei',11,15,'r',(1,9))},*male_ort('route1',**k),luft=['laub'])
ort('halle1',[10,15,'r'],P('stadt1',16,6,'v',*sued),*waldhalle_innen(**k))
z,O,Q=schreiberei(ebenen=True); ort('fluesterwald_schreiberei',[11,15,'r'],P('route1',2,9,'e',(11,16)),z,O,dunkel=dunkelheit('fluesterwald_schreiberei',Q,.52),nebel=nebelmaske('fluesterwald_schreiberei',weit=16,ab=.22,st=1.2),fliegen=[110,60,290,290,22])
person('Hüterin Sylva')
# ---------- Kristallküste
gebiet('Kristallküste',vor_den_beinen([[''.join('h' if c=='a' else c for c in l) for l in z] for z in kueste.HAFER],kueste.KUESTE['halm']))
ort('stadt2',[10,14,'r'],{**P('route2',None,15,'r',*nord),**P('route1',None,2,'v',*sued),**P('halle2',10,15,'r',(15,5))},*kristall_vorschlag(**k),rows=KRISTALL_NEU,wasser=kueste.KUESTE,luft=['regen'])
ort('route2',[10,15,'r'],{**P('stadt3',None,15,'r',*nord),**P('stadt2',None,2,'v',*sued),**P('kristallkueste_wrack',10,15,'r',(1,15))},*route3(**k),rows=ROUTE3_NEU,wasser=kueste.KUESTE,luft=['regen'])
FLUT=dict(rinnen=[dict(y=6,nass=[0,1]),dict(y=9,nass=[1,2])],kommt=[bild(rinnenbild(20+i,'kommt'))[0] for i in (0,1)],voll=[[bild(rinnenbild(20+i,a))[0] for a in ('voll','voll2')] for i in (0,1)],signal=[bild(signal(a)) for a in (False,True)])
ort('halle2',[10,15,'r'],P('stadt2',15,6,'v',*sued),*kuestenhalle_innen(**k),sperr=[[x,1] for x in (1,2,10,11,19,20)],flut=FLUT)      # Steuerstand, Faesser und Seekiste: in der Karte heute begehbar, im Spiel sperren
ort('kristallkueste_wrack',[10,15,'r'],P('route2',2,15,'e',(10,16)),*wrack(ebenen=True),sperr=WRACK_SPERR+[[10,10]],wasser=kueste.KUESTE,luft=['regen'],zusatz=[('g:10:10',KT.luke_offen(),10*T-1,10*T+1,10*T+4.1)])
# ---------- Donnersteppe
gebiet('Donnersteppe',vor_den_beinen([[''.join('h' if c=='a' else c for c in l) for l in z] for z in steppe.FEDER],steppe.STEPPE['halm']))
D['wind']={}
for r in '<>^v':
    L=[]
    for f in range(0,11,2): z=np.zeros((T,T,4),np.uint8); z[...,3]=255; windfeld(z,0,0,r,f if r in '>v' else f); L.append(bild(z)[0])
    D['wind'][r]=L
hb,tx=SB.steppenhalle(rad=False); f0=SB.fluegel(0).shape[0]//2
ort('stadt3',[10,14,'r'],{**P('route3',None,15,'r',*nord),**P('route2',None,2,'v',*sued),**P('halle3',10,15,'r',(16,5))},*donner_vorschlag(rad=False,**k),rows=DONNER_NEU,sperr=[[9,1],[12,1]],anim=[dreh([SB.fluegel(w) for w in range(0,180,15)],16*T+11-tx+SB.HALLE_NABE[0]-f0,6*T-(hb.shape[0]-2)+SB.HALLE_NABE[1]-f0,6*T,5)],luft=['sand'])
ort('route3',[10,14,'r'],{**P('stadt4',None,15,'r',*nord),**P('stadt3',None,2,'v',*sued),**P('donnersteppe_windmuehle',11,15,'r',(20,15))},*route4(**k),luft=['sand'])
ort('halle3',[10,15,'r'],P('stadt3',16,6,'v',*sued),*steppenhalle_innen(**k),wind=1)
ort('donnersteppe_windmuehle',[11,15,'r'],P('route3',19,15,'s',(11,16)),*windmuehle(ebenen=True),sperr=MUEHLE_SPERR+[[4,2],[5,2],[4,3],[4,4],[5,4]],anim=[dreh([SB.fluegel(w,fehlt=(2,)) for w in range(0,360,20)],14*T+34-f0,6*T-126+2+44-f0,6*T,2.5)],luft=['sand'])
person('Sturmwächter Kael')
# ---------- Aschekrater
gebiet('Aschekrater',vor_den_beinen(asche.GLUTGRAS,asche.ASCHE['halm']))
FUNKEN=dict(n=18,f=['#ffd35a','#ff9434','#e0502a'],v=[-22,-9],g=1)       # Funken steigen auf
ort('stadt4',[10,15,'r'],{**P('route4',None,15,'r',*nord),**P('route3',None,2,'v',*sued),**P('halle4',10,15,'r',(16,5))},*asche_vorschlag(**k),rows=ASCHE_NEU,schnee=FUNKEN)
ort('route4',[10,15,'r'],{**P('stadt5',None,15,'r',*nord),**P('stadt4',None,2,'v',*sued),**P('aschekrater_schmiede',11,15,'r',(1,2))},*route5(**k),sperr=karte.ASCHEHAIN_SPERR,schnee=FUNKEN)
ort('halle4',[10,15,'r'],P('stadt4',16,6,'v',*sued),*kraterhalle_innen(**k),sperr=HALLE4_SPERR,glut=dict(felder=felder(),bild={**{z:[bild(glutplatte(z,a,v))[0] for v in (0,1) for a in ('kalt','bald','heiss','heiss2')] for z in 'qrs'},'L':[bild(lavaloch(p,1+v))[0] for v in (0,1) for p in (0,.5)]+[bild(KT.lava_kalt(1+v))[0] for v in (0,1)]}))
z,O,Q=schmiede(ebenen=True); ort('aschekrater_schmiede',[11,15,'r'],P('route4',2,2,'e',(11,16)),z,O,dunkel=dunkelheit('aschekrater_schmiede',Q,.50),sperr=[[11,9]])      # die Esse brennt, man oeffnet sie von davor
# ---------- Nebelmoor
gebiet('Nebelmoor',vor_den_beinen([[''.join('h' if c=='a' else c for c in l) for l in z] for z in moor.WOLL],[hx('#ffffff'),*moor.MOOR['halm'][1:]]))
ort('stadt5',[10,14,'r'],{**P('route5',None,15,'r',*nord),**P('route4',None,2,'v',*sued)},*nebel_vorschlag(**k),rows=NEBEL_NEU,wasser=moor.MOOR,nebel=nebelmaske('stadt5','TW',22,.20,1.0,NEBEL_NEU),halle='Die Moorhalle fehlt noch. Sie wartet auf den Umbau zum Spiegelkabinett.')
z,O=moorhalle_innen(**k); ort('halle5',None,None,z,O,sperr=[list(p) for p in MOORHALLE_LEUCHTER],zusatz=[(f'p:{x}:{y}',portal(),x*T,y*T-3,y*T-2) for x,y in ((6,3),(15,6),(10,9))]+[(f'j:{x}:{y}',scheibe(),x*T,y*T-5,(y+1)*T-1) for y,r in enumerate(ORTE['halle5']['rows']) for x,c in enumerate(r) if c=='J'])
ort('route5',[10,15,'r'],{**P('stadt6',None,15,'r',*nord),**P('stadt5',None,2,'v',*sued),**P('nebelmoor_ruinen',11,15,'r',(1,9))},*route6(**k),wasser=moor.MOOR,nebel=nebelmaske('route5','TW',22,.20,1.0),fliegen=[60,60,340,260,14])
ort('nebelmoor_ruinen',[11,15,'r'],P('route5',2,9,'e',(11,16)),*ruinen(ebenen=True),sperr=RUINEN_SPERR,nebel=nebelmaske('nebelmoor_ruinen','T',26,.10,1.3),fliegen=[60,50,360,290,24])
person('Nebelweberin Yssa')
# ---------- Felsenpass
gebiet('Felsenpass',vor_den_beinen(gebirge.GRASN,gebirge.PASS['halm']))
ort('stadt6',[10,15,'r'],{**P('route6',None,15,'r',*nord),**P('route5',None,2,'v',*sued),**P('halle6',10,15,'r',(16,5))},*felsen_vorschlag(dampf=None,**k),rows=FELS_NEU,schnee=70,anim=[dreh([gebirge.dampf(i) for i in range(12)],9*T-4,12*T-22,15*T+2,4)])
ort('route6',[10,15,'r'],{**P('stadt7',None,15,'r',*nord),**P('stadt6',None,2,'v',*sued),**P('felsenpass_aussicht',11,15,'r',(20,13))},*route7(**k),wasser=gebirge.PASS,schnee=90)
ort('halle6',[10,15,'r'],P('stadt6',16,6,'v',*sued),*felsenhalle_innen(**k),sperr=HALLE6_SPERR)
0 and ORTE['felsenpass_aussicht']['npc'].append(dict(n='Aussicht',pos=[11,3],kind='shelf',t=['Von hier oben überblickst du das ganze Tal. Im Westen liegt Felsenwacht, dahinter erahnst du sogar die Türme der Meisterstadt. Für einen Moment bleibst du einfach stehen.']))      # im Spiel ein Fund, hier zum Anlaufen
ort('felsenpass_aussicht',[11,15,'r'],P('route6',19,13,'s',(11,16)),*aussicht(ebenen=True),sperr=AUSSICHT_SPERR,schnee=45)
# ---------- Liga der Meister
MEISTER_LICHT=dict(Aria='#ff9cc8',Kwon='#ffb04a',Vega='#7fe0ff',Oberon='#c79bff')
gebiet('Liga der Meister',vor_den_beinen([[''.join('h' if c=='a' else c for c in l) for l in z] for z in liga.LAVENDEL],liga.LIGA['halm']))
LAUB=dict(n=16,f=['#ffd35a','#f6cf58','#dca03a'],v=[9,14],g=2)
ort('stadt7',[10,15,'r'],{**P('route7',None,15,'r',*nord),**P('route6',None,2,'v',*sued),**P('halle7',10,15,'r',(16,5))},*liga_vorschlag(**k),rows=LIGA_NEU,wasser=liga.LIGA,schnee=LAUB)
ort('route7',[10,15,'r'],{**P('stadt7',None,2,'v',*sued),**P('meisterstadt_archiv',11,15,'r',(20,2))},*route8(**k),rows=ROUTE8_NEU,sperr=ROUTE8_SPERR,schnee=LAUB,zu='Das Tor der Champions. Im Spiel öffnet es sich nach dem Sieg über Champion Vera.')
# Der Liga-Turm: fuenf Saele mit je einem Bild. Was sich darin bewegt, kommt einzeln dazu, das Spiel setzt es selbst.
# gaeste: die Leute auf den Raengen, sie atmen und springen beim Jubel auf.
for i_,male in enumerate(SAELE):
    id_='halle7'+('_%d'%i_ if i_ else ''); z,O,G=male()
    if i_: ORTE[id_]=dict(ORTE['halle7'],id=id_,trainer=[],npc=[])
    gaeste=[c for u,b,x,y in sorted(G,key=lambda q:q[0]) for n_,dx,dy in [bild(b)] for c in (n_,int(x)+dx,int(y)+dy,u)]
    mehr=dict(anim=[dreh([meisterflamme(s_,k_) for k_ in range(3)],x*T+3,(y+1)*T-33,(y+1)*T-.9,7) for s_,(x,y) in SIEGEL4.items()]) if i_==4 else {}
    ort(id_,[10,15,'r'],P('stadt7',16,6,'v',*sued) if not i_ else {},z,O,rows=SAAL[i_],saal=saal_bilder(i_,bild,schein,MEISTER_LICHT),gaeste=gaeste,**mehr)
z,O,Q=archiv(ebenen=True); ort('meisterstadt_archiv',[11,15,'r'],{**P('route7',19,2,'s',(11,16)),**P('pfad_der_krone',11,15,'r',(6,9))},z,O,dunkel=dunkelheit('meisterstadt_archiv',Q,.58),sperr=ARCHIV_SPERR+[[11,5]])
ort('pfad_der_krone',[11,15,'r'],P('meisterstadt_archiv',7,9,'e',(11,16)),*pfad_der_krone(ebenen=True),sperr=PFAD_SPERR,fliegen=[110,60,260,300,30])
person('Wächter der Krone')
# ---------- Bilderblaetter
W=512; pos=[None]*len(BL)
for n_,name in enumerate(BLATT):
    x=y=h=0
    for i in sorted((i for i,(q,_) in enumerate(BL) if q==n_),key=lambda i:-BL[i][1].shape[0]):
        b=BL[i][1]
        if x+b.shape[1]+1>W: x=0; y+=h+1; h=0
        pos[i]=(x,y); x+=b.shape[1]+1; h=max(h,b.shape[0])
    A=np.zeros((y+h,W,4),np.uint8)
    for (q,b),p in zip(BL,pos):
        if q==n_: A[p[1]:p[1]+b.shape[0],p[0]:p[0]+b.shape[1]]=b
    Image.fromarray(A).save(f'{Z}/{name}.png',optimize=True)
D['dinglich']=sorted(DINGLICH); D['blaetter']=BLATT; D['bilder']=[c for (q,b),(x,y) in zip(BL,pos) for c in (x,y,b.shape[1],b.shape[0],q)]; del D['gebiete']
# Die Originale liefern weiterhin die Motive des Atlas. Für die neuen Räume
# gelten die festen Pixelvorlagen und ihre eigenen, unabhängig geprüften Karten.
def schwere_hallen():
    import shutil
    from pathlib import Path
    basis = Path(__file__).resolve().parent / 'hallen'
    karten = json.loads((basis / 'karten.json').read_text(encoding='utf-8'))
    motive = D['orte']['halle2']['dinge'][::4]
    # Wand, Steuerstand, Fässer, Truhe. Den beim Packen ermittelten Index nutzen.
    if len(motive) != 4 or [D['bilder'][5*i+2:5*i+4] for i in motive[1:]] != [[42,46],[24,23],[30,22]]:
        raise ValueError('Steuerstand, Fässer oder Truhe im Küstenatlas prüfen')
    _, rad, fass, truhe = motive
    for name in ('halle2', 'halle5'):
        rows = karten[name]
        quelle = basis / ('boden_' + name + '.png')
        with Image.open(quelle) as vorlage:
            if vorlage.size != (22*T, len(rows)*T) or not all(len(row)==22 for row in rows):
                raise ValueError('Karte und Bildgröße prüfen: ' + name)
        shutil.copyfile(quelle, Path(Z) / quelle.name)
        KARTEN[name] = rows
        D['orte'][name] = dict(h=len(rows), dinge=[])
    D['orte']['halle2']['dinge'] = [rad,221,-2,42, truhe,425,20,43, fass,32,331,351, fass,428,331,351]

schwere_hallen()
json.dump(D,open(f'{AN}/welt.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); json.dump(KARTEN,open(f'{AN}/karten.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
import kampf,kampf_innen; kampf.alle(Z)
G={f:os.path.getsize(f'{Z}/{f}') for f in sorted(os.listdir(Z)) if f.endswith('.png')}; print(len(D['orte']),'Orte,',len(BL),'Bilder,',sum(len(l) for l in D['leute'].values()),'Leute mit Bild'); print('Bilder',sum(G.values())//1024,'KB in',len(G),'Dateien, davon Boden',summe//1024,'KB, Angaben',os.path.getsize(f'{AN}/welt.json')//1024,'KB')
