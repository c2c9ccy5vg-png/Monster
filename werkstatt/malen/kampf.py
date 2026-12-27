"""Kampfhintergruende fuer die acht Gebiete, 332 mal 232 Punkte wie die Kampfleinwand. Zwei Fassungen: einzeln und doppel (vier Standplaetze, Horizont hoeher).
Aufruf: python3 kampf.py gebiet [doppel]  -> ansicht.png"""
import os
from kampfgrund import *
import kueste as KU_,steppe as ST_,asche as AS_,moor as MO_,gebirge as GE_,liga as LI_,kuestenbau as KB_,steppenbau as SB_,waldbau as WB_
import kueste_orte as KO_,steppe_orte as SO_,asche_orte as AO_,moor_orte as MOO_,gebirge_orte as GO_,liga_orte as LO_
EINZEL=((244,121,68,15),(88,214,82,17)); DOPPEL=((172,93,47,11),(280,109,47,11),(54,201,56,12),(154,221,56,12))
Y,X=np.mgrid[0:H,0:W]
def leer(): z=np.zeros((H,W,4),np.uint8); z[...,3]=255; return z
def himmel(z,farben,bis,hell=1.0): stufen(z,np.ones((H,W),bool),np.clip(Y/float(bis),0,1)*(len(farben)-1)*hell+.0,[hx(c) for c in farben])
def dunst(b,c,t):
    """in die Ferne ruecken: Farben zur Luftfarbe hin mischen, durchsichtig bleibt durchsichtig"""
    b=b.copy(); m=b[...,3]>0; b[m,:3]=(b[m,:3]*(1-t)+np.array(hx(c) if isinstance(c,str) else c)*t).astype(np.uint8); return b
def halb(b):
    """auf halbe Groesse, jeweils die dunkelste deckende Farbe eines Viererblocks bleibt nicht uebrig, sondern die zweithellste. So bleiben Umrisse duenn"""
    h,w=b.shape[0]//2*2,b.shape[1]//2*2; q=b[:h,:w].reshape(h//2,2,w//2,2,4).transpose(0,2,1,3,4).reshape(h//2,w//2,4,4); o=np.zeros((h//2,w//2,4),np.uint8); L=q[...,:3].astype(int).sum(-1)*(q[...,3]>0); i=np.argsort(L,-1)[...,2]; a=(q[...,3]>0).sum(-1)>=2; o[...,:]=np.take_along_axis(q,i[...,None,None],2)[:,:,0]; o[~a]=0; return o
def stelle(z,O,luft=None,P=()):
    """Dinge nach Fusspunkt setzen, was auf einem Standplatz stuende, faellt weg. O: (y, Bild, x-Mitte, Dunst)"""
    f=frei_von(P,1.08)
    for y,b,x,t in sorted(O,key=lambda q:q[0]):
        if not all(f(x+k*b.shape[1]*.32,y) for k in (-1,0,1)): continue
        if t: b=dunst(b,luft,t)
        else: schatten(z,x+2,y-1,b.shape[1]*.40,3)
        auf(z,b,x-b.shape[1]//2,y-b.shape[0]+2)
def boden(z,y0,F,seed=3,saum=True,fein=1.,a=.60,b=.40):
    """Boden in der Schraege, nach hinten kleinteiliger. F: hell, mittel, dunkel, Saum"""
    N=rausch(700,420,int(26*fein),seed)*.6+rausch(700,420,int(9*fein),seed+1)*.4; t=np.clip((Y-y0)/float(H-y0),0,1); s=.30+1.05*t; u=(350+(X-166)/s*.62).astype(int)%700; v=(np.log1p(t*9)*150).astype(int)%420; n=N[v,u]; m=Y>=y0
    z[m,:3]=F[1]; z[m&(n>a),:3]=F[0]; z[m&(n<b),:3]=F[2]
    if saum: z[m&(Y<y0+3),:3]=F[3]; z[m&(Y>=y0+3)&(Y<y0+7)&((X*7+Y*13)%5<3),:3]=F[3]
    return n
def ellipse(cx,cy,rx,ry,seed=1,rauh=.035):
    a=np.arctan2(Y-cy,X-cx); return np.hypot((X-cx)/float(rx),(Y-cy)/float(ry))+rauh*np.sin(a*9+seed)+rauh*.6*np.sin(a*17+seed*2)
def frei_von(P,d=1.12): return lambda x,y,k=0: all(np.hypot((x-a)/float(c),(y-b)/float(e))>d+k for a,b,c,e in P)
def streue(r,n,y0,frei,abstand=(4,8,13),ab=2,gross=.55):
    """Stellen fuer kleine Dinge: hinten klein und dicht, vorn gross. Gibt (y,x,Groesse) zurueck"""
    L=[]
    for _ in range(n):
        t=r.random()**1.35; y=int(y0+ab+(H-y0-ab)*t); x=int(r.integers(-4,W+4))
        if frei(x,y): L.append((y,x,0 if t<.24 else 1 if t<.62 else 2 if r.random()<gross else 1))
    K=[]
    for q in sorted(L):
        if all(abs(q[1]-p[1])>abstand[q[2]] or abs(q[0]-p[0])>(3,5,8)[q[2]] for p in K): K.append(q)
    return K
def rand_bueschel(z,P,r,setze,n=(20,26)):
    for i,(cx,cy,rx,ry) in enumerate(P):
        k=n[1] if cy>160 else n[0]
        for w in np.linspace(.12,2*np.pi-.12,k):
            x,y=int(cx+np.cos(w)*rx*1.02+r.uniform(-2,2)),int(cy+np.sin(w)*ry*1.06+r.uniform(-1,1))
            if 0<y<H: setze(x,y,1 if cy>160 else int(r.random()<.5))
def halme_(z,x,y,art,F,R=None): gras_(z,x,y,art,F)
def licht_strahl(z,x0,x1,y1,neig,c,t,maske=None):
    """schraeger Lichtstrahl, nach unten schwaecher, gerastert"""
    m=(X-Y*neig>x0)&(X-Y*neig<x1)&(Y<y1); 
    if maske is not None: m&=maske
    d=np.minimum(X-Y*neig-x0,x1-(X-Y*neig))/(x1-x0)*2; w=t*(1-Y/float(y1))*np.clip(d*2.2,0,1); q=np.floor(w*4+BAY[Y%4,X%4]*.99)/4.; z[m,:3]=(z[m,:3]*(1-q[m][:,None])+np.array(hx(c))*q[m][:,None]).astype(np.uint8)
# ------------------------------------------------------------------ 0 Mooswiese (freigegebene Probe, hier mit beliebigen Standplaetzen)
def mooswiese(P,y0):
    z=leer(); G=MOOS['gras']; d=y0-101; stufen(z,np.ones((H,W),bool),np.clip(Y/(92.+d),0,1)*4.6,[hx(c) for c in ('#86c8ee','#a2d8f3','#bfe5f6','#d9f0f4','#eff6df')]); WO=[hx(c) for c in ('#ffffff','#eef7fb','#c9e2f0')]
    wolke(z,196,40+d//2,[(0,-6,9),(14,-11,13),(30,-8,11),(43,-4,7)],WO); wolke(z,300,24,[(0,-3,6),(10,-7,9),(22,-4,7)],WO); wolke(z,30,66+d,[(0,-3,6),(11,-6,8),(22,-3,6)],WO); wolke(z,168,72+d,[(0,-2,5),(9,-5,7),(18,-2,5)],WO)
    waldkante(z,lambda x: 76+d+6*np.sin(x*.021+.6),5,[hx(c) for c in ('#b9dccb','#a3cfc0','#8fc0b4')],(6,11),7); waldkante(z,lambda x: 88+d+4*np.sin(x*.027+2.2),9,[hx(c) for c in ('#8fcb96','#74b887','#5da078')],(5,9),6)
    wiese_perspektive(z,y0,G); r=np.random.default_rng(4)
    O=[(y+d,baum(MOOS,i),x,0) for i,(x,y) in enumerate(((152,106),(192,105),(322,112),(303,107),(2,116),(23,109),(60,106)))]+[(y+d,stele((1,6)[i]),x,0) for i,(x,y) in enumerate(((169,111),(136,109)))]+[(y+d,busch(MOOS,i),x,0) for i,(x,y) in enumerate(((318,124),(42,116),(122,112)))]
    if len(P)>2: O.append((y0+6,stele(2),228,0))
    stelle(z,O,P=P)
    for i,p in enumerate(P): standplatz(z,*p,G,i+2)
    f=frei_von(P); F=[mix(G[0],(255,255,220),.10),mix(G[3],G[4],.35),mix(G[4],hx('#17352b'),.42)]
    for y,x,a in streue(r,560,y0,f): gras_(z,x,y,a,F)
    rand_bueschel(z,P,r,lambda x,y,a: gras_(z,x,y,a,F))
    for i in range(46):
        y=int(y0+7+(H-y0-15)*r.random()); x=int(r.integers(3,W-3)); c=[hx('#ffffff'),hx('#ffd35a'),hx('#f2a0c0'),hx('#b79cf0')][int(r.integers(4))]
        if f(x,y,.08) and y<H-6: blume(z,x,y,0 if y<y0+49 else 1,c)
    return z
# ------------------------------------------------------------------ 1 Fluesterwald
def staemme(z,y0,seed,F,breit,dichte,oben=0,schraeg=2):
    """Reihe ferner Staemme, F: hell, mittel, dunkel"""
    g=np.random.default_rng(seed); x=-10
    while x<W+10:
        b=g.integers(*breit); k=g.uniform(-schraeg,schraeg)
        for y in range(oben,y0):
            s=int(x+k*(y0-y)/y0*6+1.2*np.sin(y*.05+x)); e=b+(2 if y>y0-5 else 0)+(2 if y>y0-2 else 0); a=s-(e-b)//2
            for i in range(max(0,a),min(W,a+e)): q=(i-a)/float(e); z[y,i,:3]=F[0] if q<.28 else F[1] if q<.68 else F[2]
        x+=b+int(g.integers(*dichte))
def laubdach(z,tief,seed,F):
    """Blaetterdach, das von oben ins Bild haengt"""
    g=np.random.default_rng(seed); K=sorted([(x+g.uniform(-3,3),tief(x)-g.uniform(0,16),g.uniform(7,13)) for x in range(-8,W+10,7) for _ in range(2)],key=lambda k:-k[1])
    for a,b,q in K:
        d=np.hypot(X-a,Y-b); m=(d<=q)|((np.abs(X-a)<=q)&(Y<b)); z[m,:3]=F[1]; l=((X-a)*.5+(Y-b))/q; z[(d<=q)&(l>.45),:3]=F[2]; z[(d<=q)&(l<-.35),:3]=F[0]
def fluesterwald(P,y0):
    z=leer(); G=wald.WALD['gras']; himmel(z,('#4f9a86','#79b99a','#a5d3ab','#cfe8bd','#e4f2c8'),y0*.98)
    staemme(z,y0,3,[hx(c) for c in ('#b2d9b4','#9fcba9','#8cbc9e')],(4,8),(5,16),schraeg=1); staemme(z,y0,8,[hx(c) for c in ('#86b796','#6ea386','#5a8f78')],(6,11),(16,34))
    waldkante(z,lambda x: y0-9+2.5*np.sin(x*.05+1),12,[hx(c) for c in ('#7fb58c','#66a07c','#528a6e')],(4,7),6)
    n=boden(z,y0,[mix(G[1],G[0],.35),G[1],G[2],G[3]],6)
    for a,b,k in ((108,132,.62),(150,166,.5),(196,232,.66),(262,276,.45)): licht_strahl(z,a,b,y0+44,-.42,'#f4ffd0',k)
    laubdach(z,lambda x: 12+10*np.abs(np.sin(x*.017+.9))+(22 if x<60 or x>300 else 0),5,[hx(c) for c in ('#4f8d66','#2f6b52','#1f4f45')])
    r=np.random.default_rng(6); st=wald.WALD; O=[(y0+7,wald.tanne(st,1,hoch=True),14,0),(y0+4,wald.tanne(st,2),42,0),(y0+11,wald.tanne(st,3,hoch=True),322,0),(y0+5,wald.tanne(st,0),300,0),(y0+8,wald.stumpf(st,1),108,0),(y0+13,wald.liegestamm(st,1),70,0),(y0+6,wald.saeule(1),146,0),(y0+3,wald.altbaum(st,2),178,0),(y0+5,wald.altbaum(st,4),232,0)]
    stelle(z,O,P=P)
    f=frei_von(P); LB=wald.LAUB
    for i,p in enumerate(P):
        q=ellipse(*p,i+2); m2=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; cy=p[1]
        z[(q<=1.09)&(Y>cy-p[3]*.3),:3]=G[4]; z[q<=1.03,:3]=G[3]; z[q<=.97,:3]=mix(G[0],hx('#c9e09a'),.35); z[(q<=.97)&(m2>.58),:3]=mix(G[0],hx('#e2f0b0'),.6); z[(q<=.97)&(m2<.38),:3]=mix(G[0],G[1],.55)
    F=[mix(G[0],(255,255,220),.12),mix(G[3],G[4],.35),mix(G[4],hx('#12302a'),.45)]
    for y,x,a in streue(r,460,y0,f): gras_(z,x,y,a,F)
    for i in range(150):                                            # Falllaub, nach vorn groesser
        y=int(y0+4+(H-y0-6)*r.random()); x=int(r.integers(2,W-4)); c=LB[int(r.integers(5))]; z[y,x,:3]=c
        if y>y0+34: z[y,x+1,:3]=c; z[y-1,x+1,:3]=mix(c,(255,240,200),.4)
    rand_bueschel(z,P,r,lambda x,y,a: gras_(z,x,y,a,F))
    for x,y in ((210,150),(16,172),(318,206),(186,184),(140,136),(268,226)): 
        if f(x,y,.05): pilz_(z,x,y)
    return z
def pilz_(z,x,y,f=('#c9f7ff','#6fd0e0','#2f7f9c','#fff6e6','#bfa994')):
    b=Bild(11,10); b.raster(1,1,['..aaaa...','.aabbbb..','abbbbbbc.','bbbccccc.','...de....','...de....','...de....'],dict(zip('abcde',[hx(c) for c in f]))); b.kontur(DK); auf(z,b.a,x-5,y-9)
# ------------------------------------------------------------------ 2 Kristallkueste
def meer_fern(z,y0,y1,F,schaum):
    """See bis zum Horizont: hinten schmale, vorn breite Wellen"""
    m=(Y>=y0)&(Y<y1); t=(Y-y0)/float(y1-y0); stufen(z,m,t*3.2,F); r=np.random.default_rng(3)
    for i in range(230):
        k=r.random()**1.5; y=int(y0+1+k*(y1-y0-2)); l=int(2+k*9+r.integers(3)); x=int(r.integers(-6,W)); z[y,max(0,x):max(0,x+l),:3]=schaum if i%4==0 else mix(F[min(3,int(k*3.2))],(255,255,255),.28)
def huegelkuppe(z,x0,x1,y0,hoch,F,seed):
    """ferne Landzunge mit Felswand"""
    n=rausch(W,H,8,seed); h=hoch*np.clip(np.sin(np.clip((X-x0)/float(x1-x0),0,1)*np.pi),0,1)**.55+(n-.5)*3; m=(X>=x0)&(X<=x1)&(Y>y0-h)&(Y<y0+1); z[m,:3]=F[1]; z[m&(Y<y0-h+3),:3]=F[0]; z[m&(Y>=y0-h+3)&((X*3+Y)%11<3),:3]=F[2]
def moewenflug(z,x,y,c): 
    for dx,dy in ((-3,0),(-2,-1),(-1,-1),(0,0),(1,-1),(2,-1),(3,0)): z[y+dy,x+dx,:3]=c
def kueste(P,y0):
    z=leer(); K=KU_.KUESTE; S=K['weg']; himmel(z,('#6d93b8','#8fb2cc','#b3cddb','#d3e3e4','#eef0e2'),y0*.92)
    WO=[hx(c) for c in ('#f4f8f8','#d3dfe6','#a9bccb')]; WD=[hx(c) for c in ('#c3d0da','#9db0c1','#7f95ab')]
    wolke(z,212,26,[(0,-5,9),(15,-10,13),(33,-8,12),(49,-5,9),(62,-2,6)],WD); wolke(z,118,40,[(0,-4,8),(13,-8,11),(28,-6,9),(40,-2,6)],WO); wolke(z,296,54,[(0,-3,6),(11,-7,10),(24,-5,8),(36,-3,7)],WO); wolke(z,10,70,[(0,-3,6),(11,-6,8),(23,-4,7)],WO); wolke(z,60,16,[(0,-3,7),(13,-6,10),(27,-4,8)],WD)
    ho=y0-19; huegelkuppe(z,-30,74,ho,17,[hx(c) for c in ('#a9cdb8','#8fa9b4','#7a95a5')],2); huegelkuppe(z,268,360,ho,12,[hx(c) for c in ('#b4d2c4','#9ab4bf','#86a1b0')],5)
    lt=dunst(halb(KU_.leuchtturm()),'#c4d8e0',.22); lx=(P[0][0]+P[1][0])//2 if len(P)>2 else 168
    meer_fern(z,ho,y0+30,[hx(c) for c in ('#5f9fc0','#4a90b8','#3a86b0','#46a0bc')],hx('#e8fbff'))
    auf(z,lt,lx-lt.shape[1]//2,ho+9-lt.shape[0])
    for x,y,f,s in ((92,ho+4,'rot',0),(128,ho+3,'gelb',1)): b=halb(KU_.segelboot(f,s)); auf(z,dunst(b,'#a8c8d4',.12),x-b.shape[1]//2,y-b.shape[0]+2)
    # Strand mit nassem Saum und Schaum
    k=y0+7+3*np.sin(X*.035+1)+1.5*np.sin(X*.09); m=Y>=k; n=boden(z,y0+2,[S[0],S[1],mix(S[1],S[2],.55),S[2]],9,saum=False,a=.62,b=.36); w=Y<k; q=leer(); meer_fern(q,ho,y0+30,[hx(c) for c in ('#5f9fc0','#4a90b8','#3a86b0','#46a0bc')],hx('#e8fbff')); z[w&(Y>=y0+2)]=q[w&(Y>=y0+2)]
    z[(Y>=k-5)&(Y<k),:3]=hx('#7fd0d6'); z[(Y>=k-2)&(Y<k),:3]=(255,255,255); z[(Y>=k)&(Y<k+4),:3]=mix(S[2],S[3],.45); z[(Y>=k+4)&(Y<k+6)&((X+Y)%2==0),:3]=mix(S[2],S[3],.45); z[(Y>=k-9)&(Y<k-8)&((X//7)%3>0),:3]=(255,255,255)
    r=np.random.default_rng(8); O=[(y0+19,KU_.kristallfels(K,0),20,0),(y0+13,KU_.strandfels(K,1),50,0),(y0+17,KU_.kristallfels(K,2),150,0),(y0+14,KU_.kristallfels(K,1),318,0),(y0+22,KU_.sanddorn(K,1),112,0)]
    rb=KU_.ruderboot('blau'); O.append((y0+18,rb,84,0)); stelle(z,O,P=P)
    f=frei_von(P)
    for i,p in enumerate(P):                                        # freigewehter Sand mit Muschelrand
        q=ellipse(*p,i+2,.022); a=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; z[(q<=1.09)&(Y>p[1]-p[3]*.3),:3]=S[3]; z[q<=1.03,:3]=S[2]; z[q<=.97,:3]=S[0]; z[(q<=.97)&(a>.60),:3]=hx('#fffbea'); z[(q<=.97)&(a<.36),:3]=S[1]
        for w in np.linspace(.2,2*np.pi+.2,15 if p[1]>160 else 11,endpoint=False):
            x,y=int(p[0]+np.cos(w)*p[2]*1.0),int(p[1]+np.sin(w)*p[3]*1.03); c=[('#ffe9e2','#e8a99c'),('#ffffff','#b9d6de'),('#ffc78a','#f0915a')][int(r.integers(3))]
            if 2<y<H-3 and 2<x<W-4: z[y,x-1:x+2,:3]=hx(c[0]); z[y+1,x-1:x+2,:3]=hx(c[1]); z[y-1,x,:3]=hx(c[0])
    H_=KU_.KUESTE['gras']; F=[hx('#e4efc0'),mix(H_[2],S[2],.35),mix(H_[3],S[3],.3)]
    for y,x,a in streue(r,130,y0+22,f,(9,15,22),gross=.8): gras_(z,x,y,a,F)
    for i in range(70):
        y=int(y0+20+(H-y0-24)*r.random()); x=int(r.integers(4,W-6))
        if f(x,y): z[y,x:x+(3 if y>170 else 2),:3]=mix(S[2],S[3],.35)
    for x,y,a in ((178,166,0),(30,176,1),(300,176,0),(206,212,1),(150,148,0),(314,214,1)):
        if f(x,y,.06):
            b=Bild(9,8); b.raster(1,1,*((KU_.MUSCHEL,KU_.STERN)[a])); b.kontur(DK); auf(z,b.a,x-4,y-6)
    for x,y in ((150,24),(162,31),(96,58)): moewenflug(z,x,y,hx('#5d7288'))
    return z
# ------------------------------------------------------------------ 3 Donnersteppe
def tafelberge(z,y0,L,F,seed=1):
    """Tafelberge mit waagrechten Schichten. L: (links, rechts, Hoehe, Schraege). F: hell, mittel, dunkel, Kante"""
    n=rausch(W,H,7,seed); s=((Y+(n*5).astype(int))//4)%3
    for a,b,h,k in L:
        o=y0-h; t=np.clip((Y-o)/float(h),0,1); l=a+(1-t)*k+(n-.5)*4; r=b-(1-t)*k+(n-.5)*4; m=(Y>=o+((rausch(W,1,9,seed+int(a)%7)[0]*3).astype(int)))&(Y<y0+2)&(X>=l)&(X<=r); q=(X-l)/np.maximum(1,r-l)
        z[m,:3]=F[1]; z[m&(q<.34),:3]=F[0]; z[m&(q>.72),:3]=F[2]; z[m&(s==0)&((X+Y*2)%7<5),:3]=mix(F[1],F[2],.6); z[m&(s==0)&(q<.34)&((X+Y*2)%7<5),:3]=mix(F[0],F[1],.7); z[m&(Y<o+4),:3]=F[3]
def blitz(z,x,y0,y1,seed,c=('#ffffff','#fff2a8')):
    g=np.random.default_rng(seed); y=y0; dx=1
    while y<y1:
        n=int(g.integers(4,9)); dx=-dx if g.random()<.75 else dx
        for _ in range(n):
            if y>=y1 or not 1<x<W-2: return
            z[y,x-1:x+2,:3]=hx(c[1]); z[y,x,:3]=hx(c[0]); x+=dx if g.random()<.75 else 0; y+=1
        if g.random()<.45:                                          # kleiner Ast
            a,b=x,y
            for _ in range(int(g.integers(5,10))):
                if 1<a<W-2 and b<y1: z[b,a,:3]=hx(c[1])
                a-=dx; b+=1
def risse(z,m,seed,c,zelle=17,breit=1.0,flach=2.2):
    """Trockenrisse, in der Schraege gestaucht"""
    g=np.random.default_rng(seed); yy,xx=np.nonzero(m); 
    if not len(yy): return
    A=[(x,y) for x in np.arange(xx.min()-zelle,xx.max()+zelle,zelle) for y in np.arange((yy.min()-zelle)*flach,(yy.max()+zelle)*flach,zelle)]; A=np.array([(x+g.uniform(-.42,.42)*zelle,y+g.uniform(-.42,.42)*zelle) for x,y in A])
    d=np.hypot(xx[:,None]-A[:,0],yy[:,None]*flach-A[:,1]); d.partition(1,1); k=(d[:,1]-d[:,0])<breit; z[yy[k],xx[k],:3]=c
def steppe(P,y0):
    z=leer(); K=ST_.STEPPE; G=K['gras']; E=K['weg']; himmel(z,('#8f7f9c','#c08f8c','#e5ac7c','#f6cf86','#fdeeb8'),y0*.95)
    GW=[hx(c) for c in ('#a08ba4','#77698c','#5c5278')]; HW=[hx(c) for c in ('#e8c0a4','#cf9c92','#ab7f8c')]
    for x,y,F,k in ((300,18,GW,1.25),(236,12,GW,1.1),(180,8,GW,1.0),(120,14,HW,.9),(40,62,HW,.7),(150,52,HW,.75)): wolke(z,x,y,[(-24*k,-3*k,8*k),(-10*k,-8*k,12*k),(7*k,-10*k,14*k),(24*k,-6*k,11*k),(38*k,-2*k,7*k)],F)
    tafelberge(z,y0,[(-14,62,31,9),(196,262,27,8),(286,350,20,7)],[hx(c) for c in ('#eebf92','#d99f80','#b98078','#f6d29c')],2); tafelberge(z,y0,[(70,128,18,6),(150,190,13,5),(252,300,15,5)],[hx(c) for c in ('#e2a676','#c98663','#a56a5c','#f0c288')],5)
    n=boden(z,y0,[mix(G[1],G[0],.6),G[1],G[2],G[3]],11)
    r=np.random.default_rng(3); jt=halb(SB_.jurte()); jt=jt[0] if isinstance(jt,tuple) else jt
    O=[(y0+9,ST_.akazie(K,1),20,0),(y0+6,ST_.akazie(K,2,klein=True),58,0),(y0+13,ST_.sandstein(K,3,True),320,0),(y0+6,ST_.akazie(K,0,klein=True),298,0),(y0+9,ST_.ovoo(K),152,0),(y0+5,jt,102,0),(y0+12,ST_.sandstein(K,1),76,0)]; stelle(z,O,P=P)
    f=frei_von(P); dd=P[0]
    for i,p in enumerate(P):                                        # festgetretene, rissige Erde
        q=ellipse(*p,i+2,.03); a=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; z[(q<=1.09)&(Y>p[1]-p[3]*.3),:3]=mix(G[4],E[3],.4); z[q<=1.03,:3]=E[3]; z[q<=.97,:3]=E[1]; z[(q<=.97)&(a>.56),:3]=E[0]; z[(q<=.97)&(a<.36),:3]=mix(E[1],E[2],.6); risse(z,q<=.93,i+3,E[3],19 if len(P)<3 else 14)
        z[(q<=.97)&(q>.91)&(Y<p[1]),:3]=mix(E[0],(255,244,214),.4)
    F=[mix(G[0],(255,255,235),.3),mix(G[2],G[3],.6),mix(G[3],G[4],.7)]
    for y,x,a in streue(r,540,y0,f): gras_(z,x,y,a,F)
    rand_bueschel(z,P,r,lambda x,y,a: gras_(z,x,y,a,F))
    for x,y,a in ((24,166,1),(222,210,0)):
        if f(x,y,.12): b=ST_.rollbusch(K,a); schatten(z,x+2,y-1,b.shape[1]*.38,2); auf(z,b,x-b.shape[1]//2,y-b.shape[0]+2)
    for i in range(26):                                             # Sand treibt ueber den Boden
        y=int(y0+8+(H-y0-12)*r.random()); x=int(r.integers(0,W-30)); l=int(r.integers(6,8+(y-y0)//6)); z[y,x:x+l,:3]=mix(tuple(int(v) for v in z[y,x,:3]),(255,250,225),.55)
    return z
# ------------------------------------------------------------------ 4 Aschekrater
def vulkan(z,cx,y0,hoch,breit,F,G,seed=2):
    """Vulkan in der Ferne: F Gestein hell/mittel/dunkel, G Glut hell/mittel/dunkel"""
    n=rausch(W,H,9,seed); o=y0-hoch; t=np.clip((Y-o)/float(hoch),0,1); br=11+(breit-11)*t**1.45; d=(X-cx)/br+(n-.5)*.10; m=(np.abs(d)<1)&(Y>=o+(2*np.cos((X-cx)*.45)).astype(int))&(Y<y0+2)
    k=np.floor((d+1)*4+(n-.5)*2.2+Y*.03).astype(int)%2; z[m,:3]=F[1]; z[m&(d<-.30),:3]=F[0]; z[m&(d>.36),:3]=F[2]; z[m&(d<-.30)&(k==0),:3]=mix(F[0],F[1],.5); z[m&(np.abs(d)<=.36)&(k==0),:3]=mix(F[1],F[2],.45)
    for a,b,w in ((-.10,.55,2.2),(.22,.95,1.7),(-.42,.80,1.4)):     # Lavastroeme
        p=cx+a*br+4*np.sin(Y*.16+a*9); q=np.abs(X-p); w2=w*(1+.5*t); u=m&(t<b); z[u&(q<w2+1),:3]=G[2]; z[u&(q<w2),:3]=G[1]; z[u&(q<w2*.45),:3]=G[0]
    r=m&(Y<o+5); z[r,:3]=G[1]; z[r&(Y<o+3),:3]=G[0]
def rauchfahne(z,cx,y1,seed,F):
    g=np.random.default_rng(seed); K=[]
    for i in range(34): t=i/33.; K.append((cx+t*t*92+g.uniform(-6,6)*(.4+t),y1-t*70+g.uniform(-3,3),4+t*15+g.uniform(-1,2)))
    for a,b,q in K[::-1]:
        d=np.hypot(X-a,Y-b); m=d<=q; l=((X-a)*.6-(Y-b))/q; z[m,:3]=F[1]; z[m&(l<-.35),:3]=F[0]; z[m&(l>.55),:3]=F[2]
def schraege(y0):
    """Bodenkoordinaten in der Schraege, wie in boden()"""
    t=np.clip((Y-y0)/float(H-y0),0,1); s=.30+1.05*t; return (350+(X-166)/s*.62).astype(int)%700,(np.log1p(t*9)*150).astype(int)%420
def spaltnetz(seed,zelle):
    """Abstand zur naechsten Spalte auf einer Bodenflaeche von 700 mal 420"""
    from scipy.spatial import cKDTree
    g=np.random.default_rng(seed); A=np.array([(x+g.uniform(-.44,.44)*zelle,y+g.uniform(-.44,.44)*zelle) for x in range(-zelle,700+2*zelle,zelle) for y in range(-zelle,420+2*zelle,zelle)]); yy,xx=np.mgrid[0:420,0:700]; d,_=cKDTree(A).query(np.stack([xx.ravel(),yy.ravel()],1),k=2); return (d[:,1]-d[:,0]).reshape(420,700)
def glutrisse(z,y0,ab,seed,F,dunkel,zelle=64):
    """Risse im Aschenboden. Nur stellenweise glimmt es darin"""
    u,v=schraege(y0); d=spaltnetz(seed,zelle)[v,u]; n=rausch(700,420,64,seed+9)[v,u]; m=Y>=ab; k=m&(d<2.6); g=k&(n>.56); z[k,:3]=dunkel; z[m&(d<4.4)&(n>.56),:3]=mix(F[2],hx('#4a2c38'),.35); z[g,:3]=F[1]; z[g&(n>.68)&(d<1.6),:3]=F[0]
def asche(P,y0):
    z=leer(); K=AS_.ASCHE; G=K['gras']; GL=[hx(c) for c in ('#fff0a0','#ff9434','#c2402a')]; himmel(z,('#3a2440','#5c3049','#8c3f4c','#c2584a','#ea8a4e','#f9bd6c'),y0*.97)
    c=(P[0][0]+P[1][0])//2+4 if len(P)>2 else 170
    rauchfahne(z,c,y0-60 if len(P)<3 else y0-52,4,[hx(q) for q in ('#8d6a78','#6a4a60','#4b3450')])
    waldkante(z,lambda x: y0-16+7*np.sin(x*.045+2)+4*np.sin(x*.11),4,[hx(q) for q in ('#93505a','#7b414f','#653644')],(5,10),8)
    vulkan(z,c,y0,62 if len(P)<3 else 54,74,[hx(q) for q in ('#8f5a68','#6b4256','#4c3046')],GL)
    n=boden(z,y0,[mix(G[1],G[0],.35),G[1],G[2],G[4]],14); glutrisse(z,y0,y0+17,21,GL,mix(G[2],G[3],.75))
    # Lavafluss am Hang
    k=y0+9+2.5*np.sin(X*.05+.5); u=(Y>=k)&(Y<k+7); z[(Y>=k-2)&(Y<k+9),:3]=AS_.BAS[3]; z[u,:3]=GL[1]; a=rausch(W,H,7,8); z[u&(a>.58),:3]=GL[0]; z[u&(a<.36),:3]=GL[2]; z[(Y>=k-3)&(Y<k-2),:3]=AS_.BAS[1]
    r=np.random.default_rng(5); O=[(y0+22,AS_.basalt(K,2,True),18,0),(y0+19,AS_.glutahorn(K,1),48,0),(y0+23,AS_.basalt(K,3),80,0),(y0+21,AS_.obsidian(K,1),108,0),(y0+22,AS_.basalt(K,1,True),322,0),(y0+20,AS_.glutahorn(K,2,klein=True),152,0),(y0+18,AS_.glutahorn(K,0,klein=True),300,0)]; stelle(z,O,P=P)
    f=frei_von(P)
    for i,p in enumerate(P):                                        # erkaltete Lavaplatte, darunter glimmt es noch
        q=ellipse(*p,i+2,.03); a=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; B=AS_.BAS; z[(q<=1.10)&(Y>p[1]-p[3]*.3),:3]=GL[2]; z[q<=1.06,:3]=GL[1]; z[q<=1.02,:3]=B[3]; z[q<=.97,:3]=B[1]; z[(q<=.97)&(a>.57),:3]=mix(B[1],B[0],.55); z[(q<=.97)&(a<.37),:3]=mix(B[1],B[2],.6); risse(z,q<=.94,i+3,B[2],20 if len(P)<3 else 15); z[(q<=.97)&(q>.91)&(Y<p[1]),:3]=B[0]
    F=[hx('#f0a070'),hx('#a8584a'),hx('#5c3440')]; F2=[mix(G[0],(255,255,255),.15),mix(G[2],G[3],.7),G[4]]
    for y,x,a in streue(r,170,y0+22,f,(6,11,18)): gras_(z,x,y,a,F if r.random()<.3 else F2)
    rand_bueschel(z,P,r,lambda x,y,a: gras_(z,x,y,min(a,1),F2),(10,14))
    for i in range(90):                                             # Schlacke
        y=int(y0+16+(H-y0-18)*r.random()); x=int(r.integers(2,W-4))
        if f(x,y): z[y,x:x+2,:3]=AS_.BAS[2]; z[y-1,x,:3]=AS_.BAS[0]
    return z
# ------------------------------------------------------------------ 5 Nebelmoor
def nebelband(z,y,dick,c,t,seed,g=(46,7)):
    """liegender Nebelstreif, gerastert"""
    n=rausch(W+80,H,g[0],seed)[:,:W]*.65+rausch(W,H,g[1]*2,seed+1)*.35; w=np.clip(1-np.abs(Y-y-(n-.5)*dick*1.3)/float(dick),0,1)*(.45+n); q=np.floor(np.clip(w*t,0,1)*4+BAY[Y%4,X%4]*.99)/4.; z[...,:3]=(z[...,:3]*(1-q[...,None])+np.array(hx(c))*q[...,None]).astype(np.uint8)
def tuempel(z,cx,cy,rx,ry,seed,F,ufer):
    """Moorloch in der Schraege. F: dunkel, mittel, hell, Glanz"""
    q=ellipse(cx,cy,rx,ry,seed,.06); n=rausch(W,H,9,seed+3); z[(q<=1.10)&(Y<=cy+ry*.4),:3]=ufer[0]; z[(q<=1.04),:3]=ufer[1]; m=q<=.95; z[m,:3]=F[1]; z[m&(Y<cy-ry*.35),:3]=F[0]; z[m&(n>.62),:3]=F[2]; z[m&((Y*3+X//9*5+seed)%23==0)&(n>.40),:3]=F[3]
def moor(P,y0):
    z=leer(); K=MO_.MOOR; G=K['gras']; himmel(z,('#38325f','#544a82','#77699f','#9d8fb8','#c6bacf'),y0*.96); r=np.random.default_rng(7)
    mx,my=(174,28) if len(P)<3 else (226,24); d=np.hypot(X-mx,Y-my); z[d<=19,:3]=hx('#8d82b0'); q=(d<=24)&(d>19)&((X+Y)%2==0); z[q,:3]=hx('#8d82b0'); z[d<=14,:3]=hx('#f3f0dc'); z[(d<=14)&(np.hypot(X-mx+4,Y-my+3)>13),:3]=hx('#d6cfd2'); 
    for a,b,c in ((-4,-3,3),(4,3,2),(-1,6,2),(6,-5,1)): z[np.hypot(X-mx-a,Y-my-b)<=c,:3]=hx('#d9d3cd')
    for _ in range(38): x,y=int(r.integers(3,W-3)),int(r.integers(2,50)); z[y,x,:3]=hx('#cfc6ea') if d[y,x]>26 else z[y,x,:3]
    waldkante(z,lambda x: y0-15+6*np.sin(x*.035+1.2),7,[hx(c) for c in ('#a99fc0','#9589b0','#8175a0')],(5,9),7); nebelband(z,y0-14,9,'#d3cadd',1.0,3)
    luft='#8f84ac'; O=[]
    for x,b,t in ((34,MO_.totbaum(K,0),.55),(84,MO_.trauerweide(K,1,klein=True),.5),(134,MO_.totbaum(K,2,klein=True),.55),(202,MO_.totbaum(K,1),.55),(252,MO_.trauerweide(K,2,klein=True),.5),(312,MO_.totbaum(K,0),.5)): auf(z,dunst(b,luft,t),x-b.shape[1]//2,y0-b.shape[0]+3)
    nebelband(z,y0-2,8,'#cfc6dc',1.05,9); n=boden(z,y0,[mix(G[1],G[0],.35),G[1],G[2],G[3]],17); nebelband(z,y0+1,5,'#cfc6dc',.8,13)
    WA=[hx(c) for c in ('#2f4a66','#3d6480','#4f8093','#a8d8d0')]; UF=[G[4],mix(G[4],hx('#2a2440'),.5)]; f=frei_von(P)
    for i,(x,y,a,b) in enumerate(((58,y0+38,46,8),(196,y0+62,40,9),(322,y0+44,34,8),(246,y0+104,52,12),(12,y0+76,30,8))):
        if all(np.hypot((x-p[0])/(p[2]+a*.9),(y-p[1])/(p[3]+b*.9))>1 for p in P): tuempel(z,x,y,a,b,i+2,WA,UF)
    O=[(y0+8,MO_.trauerweide(K,0),16,0),(y0+9,MO_.grabstein(0),66,0),(y0+13,MO_.grabstein(2),90,0),(y0+8,MO_.laternenpfahl(),118,0),(y0+13,MO_.pilzgruppe(0),150,0),(y0+9,MO_.totbaum(K,1),318,0),(y0+16,MO_.moosfels(K,1),40,0)]; stelle(z,O,P=P)
    for i,p in enumerate(P):                                        # trockene Moosinsel
        q=ellipse(*p,i+2,.035); a=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; z[(q<=1.12)&(Y>p[1]-p[3]*.3),:3]=UF[1]; z[q<=1.05,:3]=G[4]; M=[hx(c) for c in ('#b9c8b8','#93ab9f','#76908c')]; z[q<=.97,:3]=M[1]; z[(q<=.97)&(a>.57),:3]=M[0]; z[(q<=.97)&(a<.37),:3]=M[2]
    F=[mix(G[0],(255,255,255),.25),mix(G[2],G[3],.7),mix(G[4],hx('#2a2440'),.35)]; WG=[(255,255,255),hx('#dcd6ea')]
    fw=lambda x,y,k=0: f(x,y) and tuple(int(v) for v in z[min(H-1,max(0,y)),min(W-1,max(0,x)),:3]) not in [tuple(c) for c in WA]
    for y,x,a in streue(r,430,y0+3,fw):
        gras_(z,x,y,a,F)
        if a and 1<x<W-3 and r.random()<.42: k=2 if a>1 else 1; z[max(0,y-6-2*k):y-5-k,x:x+k,:3]=WG[0]; z[y-5-k:y-4,x,:3]=WG[1]     # Wollgras
    rand_bueschel(z,P,r,lambda x,y,a: gras_(z,x,y,a,F))
    nebelband(z,y0+30,5,'#d9d2e4',.42,21,(60,9)); nebelband(z,y0+88,6,'#d9d2e4',.36,27,(70,9))
    return z
# ------------------------------------------------------------------ 6 Felsenpass
def bergkette(z,y0,gipfel,F,S,seed=1,schnee=.55,fuss=0):
    """Bergkette mit Graten. gipfel: (x, Hoehe, halbe Breite). F: Fels hell/mittel/dunkel, S: Schnee Licht/Schatten. Licht von links"""
    n=rausch(W,H,11,seed)*.6+rausch(W,H,4,seed+1)*.4; g=np.random.default_rng(seed)
    for cx,h,b in sorted(gipfel,key=lambda q:q[1],reverse=True):
        o=y0-h; t=np.clip((Y-o)/float(h),0,1); grat=cx+7*np.sin(Y*.13+cx)*t+3*np.sin(Y*.31+cx*2)*t; li=cx-b*t*(1+.16*np.sin(Y*.21+cx)); re=cx+b*t*(1+.16*np.sin(Y*.17+cx*3)); m=(Y>=o)&(Y<y0+2+fuss)&(X>=li)&(X<=re); d=np.where(X<grat,(grat-X)/np.maximum(1,grat-li),(X-grat)/np.maximum(1,re-grat))
        hell=X<grat; rippe=((X-grat)*.55+(Y-o)*(1 if True else 0)+(n-.5)*14)%15<5
        z[m&hell,:3]=F[0]; z[m&~hell,:3]=F[2]; z[m&hell&rippe,:3]=F[1]; z[m&~hell&rippe,:3]=mix(F[2],F[1],.45)
        sg=o+h*schnee*(.62+.75*n)+6*np.sin((X-cx)*.42)*(.4+t); sm=m&(Y<sg); z[sm&hell,:3]=S[0]; z[sm&~hell,:3]=S[1]; z[sm&hell&rippe&(d>.35),:3]=mix(S[0],S[1],.5); z[sm&~hell&rippe&(d>.35),:3]=mix(S[1],F[2],.25)
def schneeboden_(z,y0,F,seed):
    """Schneedecke mit Wehen: lange, weiche Kaemme, im Schatten blau"""
    n=boden(z,y0,[F[0],F[1],F[2],F[3]],seed,saum=False,a=.52,b=.33); r=np.random.default_rng(seed)
    for i in range(15):
        k=(i+.5)/15.; y=int(y0+5+(H-y0-8)*k**1.25); x=int(r.integers(-20,W-40)); l=int(26+60*k+r.integers(20)); d=2 if k<.5 else 3
        q=np.abs((X-x-l/2)/(l/2.)); h=y+np.round(3.2*(q**2)*(1+k)).astype(int); m=(q<1); z[m&(Y>=h)&(Y<h+d),:3]=F[3]; z[m&(Y>=h-1)&(Y<h),:3]=F[0]; z[m&(Y>=h+d)&(Y<h+d+2)&((X+Y)%2==0),:3]=F[3]
def pass_(P,y0):
    z=leer(); K=GE_.PASS; G=K['gras']; himmel(z,('#4f8fd0','#74aee2','#9dcaf0','#c6e2f6','#e8f3fb'),y0*.95)
    WO=[hx(c) for c in ('#ffffff','#eaf3fb','#c3d8ec')]; wolke(z,172,24,[(0,-4,8),(13,-8,11),(28,-6,9),(40,-2,6)],WO); wolke(z,304,18,[(0,-3,6),(11,-6,9),(23,-3,7)],WO); wolke(z,14,64,[(0,-3,7),(13,-6,10),(27,-3,7)],WO)
    c=(P[0][0]+P[1][0])//2 if len(P)>2 else 160; e=1. if len(P)<3 else .84
    bergkette(z,y0,[(c-128,int(44*e),62),(c-62,int(52*e),58),(c+70,int(50*e),62),(c+150,int(46*e),56)],[hx(q) for q in ('#a9bfdc','#97b0d2','#86a1c7')],[hx(q) for q in ('#eef5fc','#c4d8ee')],3,.75)
    bergkette(z,y0,[(c,int(76*e),64),(c+108,int(58*e),50),(c-104,int(50*e),48)],[hx(q) for q in ('#9aa0b8','#7f86a4','#666d8e')],[hx(q) for q in ('#ffffff','#b9d0ea')],8,.62)
    waldkante_(z,y0,11,[hx(q) for q in ('#8fb0c4','#6f94ae','#587c9a')])
    schneeboden_(z,y0,[(255,255,255),G[1],G[2],mix(G[3],G[2],.35)],19)
    r=np.random.default_rng(9); O=[(y0+9,GE_.tanne(K,0),16,0),(y0+6,GE_.tanne(K,2,klein=True),46,0),(y0+12,GE_.tanne(K,3),322,0),(y0+6,GE_.tanne(K,1,klein=True),296,0),(y0+13,GE_.schneefels(K,1),76,0),(y0+9,GE_.steinbild('alphagrimm',42),114,0),(y0+11,GE_.schneefels(K,2),154,0),(y0+16,GE_.latsche(K,1),36,0)]; stelle(z,O,P=P)
    f=frei_von(P); E=[hx(q) for q in ('#f4feff','#c9ecfb','#93cfee','#5fa3d3')]
    for i,p in enumerate(P):                                        # blankes Eis, der Schnee ist zur Seite geweht
        q=ellipse(*p,i+2,.03); a=rausch(W,H,14,i+4)*.6+rausch(W,H,5,i+5)*.4; z[(q<=1.12)&(Y>p[1]-p[3]*.2),:3]=G[3]; z[(q<=1.07),:3]=(255,255,255); z[(q<=1.02),:3]=E[3]; z[q<=.97,:3]=E[2]; z[(q<=.97)&(a>.50),:3]=mix(E[1],E[2],.45); z[(q<=.97)&(a>.64),:3]=E[1]; s=(q<=.93)&((X+Y*2+i*13)%41<3)&(a>.38); z[s,:3]=E[0]; risse(z,q<=.95,i+3,mix(E[1],E[0],.6),30 if len(P)<3 else 24,.55)
        z[(q<=1.02)&(q>.95)&(Y>p[1]),:3]=mix(E[3],G[4],.25)
    F=[mix(K['weg'][0],(255,255,255),.2),hx('#a08c78'),hx('#6f6068')]
    for y,x,a in streue(r,64,y0+10,f,(12,22,34)): gras_(z,x,y,min(a,1),F)
    for i in range(80):
        y=int(y0+8+(H-y0-10)*r.random()); x=int(r.integers(2,W-3))
        if f(x,y): z[y,x,:3]=hx('#8fb4dc') if i%3 else (255,255,255)
    for x,y in ((196,170),(306,158),(232,214),(24,176)):
        if f(x,y,.1): b=np.zeros((9,15,4),np.uint8); q=Bild(15,9); q.raster(1,1,['...aaab.....','.aaabbbbc...','aabbbbbbccc.','bbbbccccccc.','.cccccccc...'],{'a':(255,255,255),'b':K['weg'][1],'c':K['weg'][2]}); q.kontur(DK); auf(z,q.a,x-7,y-7)
    return z
def waldkante_(z,y0,seed,F):
    """ferne, verschneite Tannenreihe"""
    g=np.random.default_rng(seed)
    for i in range(74):
        x=int(g.integers(-4,W+4)); h=int(g.integers(7,15)); 
        for k in range(h):
            b=1+(k*5)//h+(k%3==2); yy=y0+2-h+k
            for a in range(-b,b+1):
                if 0<=x+a<W: z[yy,x+a,:3]=F[0] if a<-b*.3 and k%3==0 else F[1] if a<b*.35 else F[2]
        if 0<=x<W: z[y0+2-h:y0+4-h,x,:3]=(255,255,255)
# ------------------------------------------------------------------ 7 Liga der Meister
def arkaden(z,y0,hoch,F,seed=1,breit=26,durch='#f6d79a'):
    """Bogengang in der Ferne: Pfeiler, Rundboegen, Gebaelk. F: hell, mittel, dunkel, Kante"""
    o=y0-hoch; z[o:y0+2,:,:3]=F[1]; z[o:o+2,:,:3]=F[0]; z[o+2:o+3,:,:3]=F[3]; z[o+7:o+8,:,:3]=F[2]
    for x in range(-4,W+breit,breit):
        r_=(breit-8)/2.; cx=x+breit/2.; d=np.hypot(X-cx+.5,(Y-(o+12+r_))); m=((d<=r_)&(Y<=o+12+r_))|((np.abs(X-cx+.5)<=r_)&(Y>o+12+r_)); m&=(Y<y0-1)&(Y>o+9); z[m,:3]=hx(durch); k=m&((np.abs(X-cx+.5)>r_-2)&(X<cx)); z[k,:3]=F[3]; k=m&(d>r_-2)&(Y<=o+12+r_); z[k,:3]=F[3]; e=(d<=r_+2)&(d>r_)&(Y<=o+12+r_); z[e&(Y>o+8),:3]=F[0]
        p=(np.abs(X-x)<=3)&(Y>o+8)&(Y<y0+1); z[p&(X<x),:3]=F[0]; z[p&(X>x+1),:3]=F[2]
def fahnenmast(f,h=52):
    b=Bild(20,h+4); b.r(3,2,2,h,GO[1]); b.r(3,2,1,h,GO[0]); b.r(2,1,4,3,GO[0]); c=hx(f); d=mix(c,hx('#2a2040'),.35); l=mix(c,(255,255,255),.35)
    for i in range(12): v=int(round(1.4*np.sin(i*.6))); k=17-max(0,i-8)*2; b.r(5+i,5+v,1,k,c if i%6<3 else d); b.r(5+i,5+v,1,1,l)
    b.kontur(DK); return b.a
GO=[hx(c) for c in ('#fff0a8','#ffd35a','#d99a35','#94602a')]
def liga_(P,y0):
    z=leer(); K=LI_.LIGA; G=K['gras']; M=K['weg']; himmel(z,('#7b78c8','#a894d6','#d9aed2','#f7cba8','#fde9b4'),y0*.92)
    WO=[hx(c) for c in ('#fff4e0','#f9d6cf','#d6acca')]; wolke(z,176,34,[(0,-4,8),(13,-8,11),(28,-6,9),(40,-2,6)],WO); wolke(z,300,20,[(0,-3,7),(13,-7,10),(27,-3,7)],WO); wolke(z,18,62,[(0,-3,7),(13,-6,10),(27,-3,7)],WO); wolke(z,66,20,[(0,-3,7),(14,-6,10),(29,-4,8)],WO)
    c=(P[0][0]+P[1][0])//2 if len(P)>2 else 160; lh=LI_.ligahalle(); lh=lh[0] if isinstance(lh,tuple) else lh; h2=dunst(halb(lh),'#e8bcc8',.26)
    waldkante(z,lambda x: y0-26+4*np.sin(x*.04+1),6,[hx(q) for q in ('#d9b9a8','#c5a0a6','#ab88a0')],(5,9),7)
    arkaden(z,y0,24,[mix(M[0],hx('#f0cfc8'),.35),mix(M[1],hx('#e0b8c8'),.45),mix(M[2],hx('#c090b8'),.45),mix(M[3],hx('#8a6aa8'),.35)]); auf(z,h2,c-h2.shape[1]//2,y0-h2.shape[0]+3)
    n=boden(z,y0,[mix(G[1],G[0],.4),G[1],G[2],G[3]],23,saum=False)
    u,v=schraege(y0); st=((u//46)%2==0)&(Y>=y0); z[st,:3]=np.clip(z[st,:3].astype(int)+np.array((13,12,6)),0,255).astype(np.uint8)     # gemaehte Bahnen
    z[y0:y0+2,:,:3]=M[3]; z[y0+2:y0+7,:,:3]=M[1]; z[y0+2:y0+3,:,:3]=M[0]; z[y0+7:y0+8,:,:3]=GO[2]; z[y0+8:y0+9,:,:3]=G[3]
    r=np.random.default_rng(11); f=frei_von(P); O=[(y0+15,LI_.goldbaum(K,1),16,0),(y0+12,LI_.zypresse(K,0),40,0),(y0+12,LI_.zypresse(K,1),322,0),(y0+15,LI_.hecke(2),90,0),(y0+13,LI_.flammenpokal(),128,0),(y0+14,LI_.rosenurne(),154,0),(y0+11,fahnenmast('#8a5cc8'),62,0),(y0+11,fahnenmast('#d9534a',46),302,0)]
    if len(P)>2: O.append((y0+10,LI_.flammenpokal(),226,0))
    stelle(z,O,P=P)
    for i,p in enumerate(P):                                        # Marmorscheibe mit Goldrand und Stern
        cx,cy,rx,ry=p; q=ellipse(cx,cy,rx,ry,1,0.); a=rausch(W,H,14,i+4)*.6+rausch(W,H,5,i+5)*.4; z[(np.hypot((X-cx)/float(rx),(Y-cy-3)/float(ry))<=1.03)&(Y>cy),:3]=M[3]; z[q<=1.0,:3]=GO[2]; z[(q<=1.0)&(Y<cy),:3]=GO[1]; z[q<=.955,:3]=M[1]; z[(q<=.955)&(a>.58),:3]=M[0]; z[(q<=.955)&(a<.36),:3]=mix(M[1],M[2],.55)
        z[(q<=.80)&(q>.755),:3]=GO[2]; z[(q<=.80)&(q>.775),:3]=GO[1]; d=np.hypot((X-cx)/float(rx),(Y-cy)/float(ry)); VI=LI_.VI; z[d<.50,:3]=GO[2]; z[(d<.50)&(Y<cy),:3]=GO[1]; z[d<.44,:3]=VI[1]; z[(d<.44)&(a>.56),:3]=mix(VI[1],VI[0],.5); z[(d<.44)&(a<.38),:3]=VI[2]
        for w in np.linspace(0,2*np.pi,12,endpoint=False): gx,gy=int(cx+np.cos(w)*rx*.63),min(H-2,int(cy+np.sin(w)*ry*.63)); z[gy,gx-1:gx+2,:3]=GO[1]; z[gy-1,gx,:3]=GO[0]; z[gy+1,gx,:3]=GO[2]
    F=[mix(G[0],(255,255,230),.25),mix(G[3],G[2],.3),G[4]]
    for y,x,a in streue(r,150,y0+14,f,(9,16,26)): gras_(z,x,y,min(a,1),F)
    BL=[hx('#ffffff'),hx('#ffd35a'),hx('#c39cf0'),hx('#f2a0c0')]
    for i in range(60):
        y=int(y0+14+(H-y0-24)*r.random()); x=int(r.integers(3,W-3))
        if f(x,y,.1): blume(z,x,y,0 if y<y0+48 else 1,BL[int(r.integers(4))])
    for i in range(40):                                             # Goldlaub
        y=int(y0+12+(H-y0-14)*r.random()); x=int(r.integers(2,W-4)); z[y,x:x+2,:3]=GO[1] if i%2 else GO[2]
    return z
# ------------------------------------------------------------------ Aufruf
GEBIETE=['mooswiese','fluesterwald','kueste','steppe','asche','moor','pass_','liga_']
def male(i,doppel=False): return globals()[GEBIETE[i]](DOPPEL if doppel else EINZEL,82 if doppel else 101)
def speichern(z,name,ordner,farben=128):
    b=Image.fromarray(z[...,:3]); q=b.quantize(farben,dither=0,kmeans=3); q.save(f'{ordner}/{name}.png',optimize=True); return os.path.getsize(f'{ordner}/{name}.png')
NAMEN={f'gebiet{i}':g for i,g in enumerate(GEBIETE)}
def alle(ordner):
    n=0
    for name,g in NAMEN.items():
        for d in (0,1): n+=speichern(globals()[g](DOPPEL if d else EINZEL,82 if d else 101),f'kampf_{name}'+('_2' if d else ''),ordner)
    print(len(NAMEN)*2,'Kampfhintergruende',n//1024,'KB')
if __name__=='__main__':
    import sys; L=[male(int(a.rstrip('d')),a.endswith('d')) for a in sys.argv[1:]]; n=len(L); W_=np.concatenate([np.concatenate([z,np.zeros((H,4,4),np.uint8)],1) for z in L],1); k=3 if n==1 else 2; Image.fromarray(W_[...,:3]).resize((W_.shape[1]*k,H*k),Image.NEAREST).save('ansicht.png'); print([len(np.unique(z[...,:3].reshape(-1,3),axis=0)) for z in L],'Farben')
