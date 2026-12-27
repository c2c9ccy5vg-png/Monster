"""Probe: Kampfhintergrund im Stil der Welt, 332 mal 232 Punkte wie die Kampfleinwand. Standplaetze bei (244,120) und (88,214)"""
from innen import *
import wald
W,H=332,232; BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def stufen(z,m,wert,farben):
    """Farbstufen mit geordnetem Raster statt weicher Verlaeufe"""
    Y,X=np.mgrid[0:H,0:W]; q=np.clip(np.floor(wert+BAY[Y%4,X%4]*.8),0,len(farben)-1).astype(int); F=np.array(farben); z[m,:3]=F[q][m]
def wolke(z,x,y,K,F):
    Y,X=np.mgrid[0:H,0:W]; m=np.zeros((H,W),bool); l=np.full((H,W),9.)
    for a,b,r in K: d=np.hypot(X-x-a,(Y-y-b)*1.15); m|=d<=r; l=np.minimum(l,np.where(d<=r,(Y-(y+b-r))/(2.*r)+((X-x-a)/r)*.18,9))
    m&=Y<=y; z[m,:3]=F[1]; z[m&(l<.34),:3]=F[0]; z[m&(l>.80),:3]=F[2]
def waldkante(z,hoehe,seed,F,r=(5,10),dichte=6):
    """ferne Baumreihe aus runden Kronen, Licht von links oben"""
    Y,X=np.mgrid[0:H,0:W]; g=np.random.default_rng(seed); K=sorted([(x+g.uniform(-2,2),hoehe(x)+g.uniform(-4,4),g.uniform(*r)) for x in range(-8,W+10,dichte)],key=lambda k:k[1])
    for a,b,q in K:
        d=np.hypot(X-a,Y-b); m=(d<=q)|((np.abs(X-a)<=q*.96)&(Y>b)&(Y<b+34)); z[m,:3]=F[1]; l=((X-a)*.6+(Y-b))/q; z[(d<=q)&(l<-.42),:3]=F[0]; z[(d<=q)&(l>.52),:3]=F[2]; z[m&(Y>b+q*.8),:3]=F[2]
def wiese_perspektive(z,y0,F,seed=3):
    """Grasboden, der nach hinten kleinteiliger wird"""
    N=rausch(700,420,26,seed)*.6+rausch(700,420,9,seed+1)*.4; Y,X=np.mgrid[0:H,0:W]; t=np.clip((Y-y0)/(H-y0),0,1); s=.30+1.05*t; u=(350+(X-166)/s*.62).astype(int)%700; v=(np.log1p(t*9)*150).astype(int)%420; n=N[v,u]; m=Y>=y0
    z[m,:3]=F[1]; z[m&(n>.60),:3]=F[0]; z[m&(n<.40),:3]=F[2]; z[m&(Y<y0+3),:3]=F[3]; z[m&(Y>=y0+3)&(Y<y0+7)&((X*7+Y*13)%5<3),:3]=F[3]
KLEIN=['h.h','hbb','.b.']; MITTEL=['..h..h.','h.hb.hb','hbhbbhb','.bbbbb.','..ddd..']; GROSS=['....h....h..','.h..hb...hb.','.hb.hbb.hbb.','.hbbhbb.hbbh','h.hbbbbhbbhb','hbbbbbbhbbbb','.hbbbdbbbbd.','..bbddbbbd..','...ddddddd..']
def gras_(z,x,y,art,F):
    R=(KLEIN,MITTEL,GROSS)[art]; b=Bild(len(R[0]),len(R)); b.raster(0,0,R,dict(zip('hbd',F))); auf(z,b.a,x-len(R[0])//2,y-len(R)+1)
def blume(z,x,y,art,c):
    if art==0: z[y,x,:3]=c; z[y+1,x,:3]=hx('#4d9149')
    else:
        for a,b in ((0,-1),(-1,0),(1,0),(0,1)): z[y+b,x+a,:3]=c
        z[y,x,:3]=hx('#ffe07a'); z[y+2:y+5,x,:3]=hx('#4d9149')
def standplatz(z,cx,cy,rx,ry,F,seed):
    """niedergetretenes, helles Gras mit dunklem Saum und Bueschen am Rand"""
    Y,X=np.mgrid[0:H,0:W]; a=np.arctan2(Y-cy,X-cx); q=np.hypot((X-cx)/rx,(Y-cy)/ry)+.035*np.sin(a*9+seed)+.02*np.sin(a*17+seed*2); n=rausch(W,H,12,seed)*.6+rausch(W,H,4,seed+1)*.4
    z[(q<=1.09)&(Y>cy-ry*.3),:3]=F[4]; z[q<=1.03,:3]=F[3]; z[q<=.97,:3]=F[0]; k=mix(F[0],(255,255,225),.42); z[(q<=.97)&(n>.60),:3]=k; z[(q<=.97)&(n<.36),:3]=F[1]; z[(q<=.97)&(q>.90)&(Y<cy),:3]=k
def mooswiese():
    z=np.zeros((H,W,4),np.uint8); z[...,3]=255; Y,X=np.mgrid[0:H,0:W]; G=MOOS['gras']; al=np.ones((H,W),bool)
    stufen(z,al,np.clip(Y/92.,0,1)*4.6,[hx(c) for c in ('#86c8ee','#a2d8f3','#bfe5f6','#d9f0f4','#eff6df')])
    WO=[hx(c) for c in ('#ffffff','#eef7fb','#c9e2f0')]
    wolke(z,196,40,[(0,-6,9),(14,-11,13),(30,-8,11),(43,-4,7)],WO); wolke(z,300,24,[(0,-3,6),(10,-7,9),(22,-4,7)],WO); wolke(z,30,66,[(0,-3,6),(11,-6,8),(22,-3,6)],WO); wolke(z,168,72,[(0,-2,5),(9,-5,7),(18,-2,5)],WO)
    waldkante(z,lambda x: 76+6*np.sin(x*.021+.6),5,[hx(c) for c in ('#b9dccb','#a3cfc0','#8fc0b4')],(6,11),7)
    waldkante(z,lambda x: 88+4*np.sin(x*.027+2.2),9,[hx(c) for c in ('#8fcb96','#74b887','#5da078')],(5,9),6)
    wiese_perspektive(z,101,G)
    r=np.random.default_rng(4); O=[]
    for i,(x,y) in enumerate(((158,108),(196,106),(322,112),(303,107),(2,116),(23,109),(60,106))): b=baum(MOOS,i); O.append((y,b,x-b.shape[1]//2,y-b.shape[0]+2))
    for i,(x,y) in enumerate(((178,112),(140,109))): b=stele((1,6)[i]); O.append((y,b,x-b.shape[1]//2,y-b.shape[0]+2))
    for i,(x,y) in enumerate(((318,124),(42,116),(122,112))): b=busch(MOOS,i); O.append((y,b,x-b.shape[1]//2,y-b.shape[0]+2))
    for u,b,x,y in sorted(O,key=lambda q:q[0]): schatten(z,x+b.shape[1]//2+2,u-1,b.shape[1]*.42,3); auf(z,b,x,y)
    P=((244,121,68,15),(88,214,82,17))
    for i,p in enumerate(P): standplatz(z,*p,G,i+2)
    frei=lambda x,y,d=1.12: all(np.hypot((x-a)/b2,(y-c)/d2)>d for a,c,b2,d2 in P); L=[]; F=[mix(G[0],(255,255,220),.10),mix(G[3],G[4],.35),mix(G[4],hx('#17352b'),.42)]
    for i in range(560):
        y=int(103+129*r.random()**1.35); x=int(r.integers(-4,W+4)); t=(y-103)/129
        if frei(x,y): L.append((y,x,0 if t<.24 else 1 if t<.62 else 2 if r.random()<.55 else 1))
    keep=[]
    for y,x,a in sorted(L):
        if all(abs(x-q[1])>(4,8,13)[a] or abs(y-q[0])>(3,5,8)[a] for q in keep): keep.append((y,x,a))
    for y,x,a in keep: gras_(z,x,y,a,F)
    for i,(cx,cy,rx,ry) in enumerate(P):                            # Bueschel am vorderen und hinteren Rand der Standplaetze
        for w in np.linspace(.12,2*np.pi-.12,26 if i else 20):
            x,y=int(cx+np.cos(w)*rx*1.02+r.uniform(-2,2)),int(cy+np.sin(w)*ry*1.06+r.uniform(-1,1))
            if 0<y<H: gras_(z,x,y,1 if i else 0 if r.random()<.5 else 1,F)
    for i in range(46):
        y=int(108+116*r.random()); x=int(r.integers(3,W-3)); c=[hx('#ffffff'),hx('#ffd35a'),hx('#f2a0c0'),hx('#b79cf0')][int(r.integers(4))]
        if frei(x,y,1.2) and y<H-6: blume(z,x,y,0 if y<150 else 1,c)
    return z
if __name__=='__main__':
    z=mooswiese(); Image.fromarray(z[...,:3]).save('/tmp/kg.png'); Image.fromarray(z[...,:3]).resize((W*3,H*3),Image.NEAREST).save('/tmp/kg3.png'); print(len(np.unique(z[...,:3].reshape(-1,3),axis=0)),'Farben')
