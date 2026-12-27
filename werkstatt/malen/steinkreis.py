"""Alter Steinkreis: neun Menhire um den Uralten Stein, stiller Waldboden, Mondblumen, Nebel am Waldrand"""
from karte import *
def abtoenen(st,c,k):
    """ganze Palette in Richtung einer Farbe ziehen"""
    return {a:([None if q is None else mix(q,hx(c),k) for q in b] if isinstance(b,list) else mix(b,hx(c),k)) for a,b in st.items()}
HAIN=abtoenen(MOOS,'#2f5a78',.26)
# Umrisse auf dem grossen Stein: oben die drei Starter, unter der Linie zwei Waechter (Umbrakor, Aeternis), die der Spieler noch nicht kennt
UM=json.load(open(os.path.join(HIER,'umrisse.json'),encoding='utf-8'))      # o Rand, x vertiefte Flaeche, e Auge oder Mund
def ritzung(b,x,y,name,hell=True):
    for j,z in enumerate(UM[name]):
        for i,c in enumerate(z):
            if c=='.' or not b.a[y+j,x+i,3]: continue
            b.p(x+i,y+j,mix(HS[2],HS[3],.70 if hell else .45) if c=='x' else RU[0] if c=='e' and hell else RU[1] if c=='e' or (hell and i+j>9) else RU[0] if hell else RU[2])
def uralter_stein():
    W,H=58,84; b=Bild(W,H); Y,X=np.mgrid[0:H,0:W]; t=(Y-2)/(H-5); br=np.interp(t[:,0],[0,.03,.10,.24,.55,.93,1.0],[2,9,14.5,19.4,22.2,23.4,21.6]); mit=W/2-.5+np.sin(Y[:,0]/13+.6)*.9
    m=(np.abs(X-mit[:,None])<br[:,None])&(t>=0)&(t<=1)&(Y-2>=np.clip((X-27)*.36,0,9)); steinform(b,m,5)
    for P in ([(41,13),(40,15),(40,17),(39,19),(40,21)],[(8,44),(9,46),(9,48),(8,50)],[(46,62),(45,64),(45,66),(44,68)]):
        for (x0,y0),(x1,y1) in zip(P,P[1:]): b.p(x0,y0,HS[3]); b.p(x0,y0+1,HS[3]); b.p(x0+1,y0+1,HS[0])
    ritzung(b,20,9,'blattli'); ritzung(b,11,25,'flamko'); ritzung(b,30,25,'aquappi')
    b.r(11,43,35,1,HS[3]); b.r(11,44,35,1,HS[0])
    ritzung(b,9,47,'umbrakor',False); ritzung(b,30,47,'aeternis',False)
    for i in range(6): rune(b,13+i*6,67,[RUNEN[(i*4+j)%9][k][1:4] for j,k in ((0,0),(1,1),(2,2),(3,4))],False)
    bemoost(b,m,4,unten=11,oben=1.7,st=HAIN); b.kontur(DK); return b.a
def mondblume(z,x0,y0,seed,st):
    r=np.random.default_rng(seed); g=st['gras']
    for i in range(6):
        x,y=x0+3+int(r.integers(0,16)),y0+4+int(r.integers(0,14)); z[y+1:y+4,x,:3]=g[4]; z[y+2,x-1,:3]=g[3]
        for dx,dy,c in ((0,-1,'#ffffff'),(-1,0,'#e2f6ff'),(1,0,'#9fd4ee'),(0,1,'#7fb4dc'),(0,0,'#fff3a8')): z[y+dy,x+dx,:3]=hx(c)
CX,CY=11*T+6,9*T+14; STEINE=[(8,5),(12,5),(15,6),(16,9),(15,12),(12,13),(8,13),(6,10),(6,8)]
def boden_kreis(z,st):
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; g=st['gras']; n=rausch(B,H,6,51); q=np.hypot((X-CX)/1.12,(Y-CY)*1.06); r=np.random.default_rng(8)
    R=94; m=np.abs(q-R)<10+(n-.5)*8; z[m,:3]=np.where((n[m]>.5)[:,None],np.array(mix(g[1],st['weg'][1],.34)),np.array(mix(g[2],st['weg'][1],.30))); m=np.abs(q-R)<4.5+(n-.5)*7; z[m,:3]=mix(st['weg'][2],g[3],.25)
    m=q<50+(n-.5)*8; z[m&(n>.58),:3]=g[0]
    m=(np.abs(X-11.5*T)<7+(n-.5)*7)&(Y>CY+R/1.06-4)&(Y<15*T+6); z[m,:3]=mix(st['weg'][2],g[3],.25)
    m=(np.abs(X-11.5*T)<13)&(Y>14.4*T)&(Y<16*T)&((z[...,:3]==np.array(st['weg'][1])).all(2)|(z[...,:3]==np.array(st['weg'][0])).all(2)|(z[...,:3]==np.array(st['weg'][2])).all(2)); f=(Y-14.7*T)/(1.3*T); z[m&(n>f+.05),:3]=mix(st['weg'][2],g[3],.12); z[m&(n>f+.28),:3]=mix(st['weg'][2],g[3],.25)
    def platte_(x,y,rx,ry,s):
        a=max(0,int(y-ry-3)); e=int(y+ry+4); c=max(0,int(x-rx-3)); d=int(x+rx+4); YY,XX=np.mgrid[a:e,c:d]; k=n[a:e,c:d]; f=((XX-x)/rx)**2+((YY-y)/ry)**2+(k-.5)*.5; p=z[a:e,c:d]
        p[((XX-x)/(rx+.6))**2+((YY-y-.8)/(ry+.5))**2+(k-.5)*.5<=1,:3]=mix(g[4],HS[3],.25); p[f<=1,:3]=mix(HS[1],g[2],.30); l=(XX-x)*.5+(YY-y); p[(f<=1)&(l<-ry*.45),:3]=mix(HS[0],g[1],.36); p[(f<=1)&(l>ry*.8),:3]=mix(HS[2],g[3],.35); p[(f<=1)&(k>.66),:3]=g[2]
        if s: p[(f<=.8)&(np.abs(XX-x)<.6)&(np.abs(YY-y)<2.6),:3]=RU[2]
    for i in range(14): a=i*2*np.pi/14+.2; platte_(CX+np.cos(a)*42,CY+np.sin(a)*36,6.6,4.6,i%2)
    for x,y in STEINE:                                          # Trittsteine vom Kreis zu jedem Menhir
        ux,uy=x*T+11-CX,(y+1)*T-4-CY; d=np.hypot(ux,uy)
        for k in np.arange(58,d-13,13): platte_(CX+ux*k/d+r.uniform(-1,1),CY+uy*k/d+r.uniform(-1,1),3.6,2.6,0)
    for i,(x,y) in enumerate([(9,8),(13,8),(8,10),(14,10),(10,11),(12,11)]): mondblume(z,x*T+(-5 if x<11 else 5),y*T+(-4 if y<9 else 5),i,st)
    for i in range(3): platte_(11.5*T+(3 if i%2 else -3),13.9*T+i*11,5,3.4,0)
def leuchten(z,x,y,r,c,s=.34):
    """gestufter Lichtschein mit Rasterkante"""
    H,B=z.shape[:2]; a,e,l,d=max(0,y-r),min(H,y+r),max(0,x-r),min(B,x+r); Y,X=np.mgrid[a:e,l:d]; di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.-.5; k=np.clip(np.round((np.clip(1-np.hypot(X-x,(Y-y)*1.2)/r,0,1)+di*.22)*3)/3,0,1)[...,None]*s
    z[a:e,l:d,:3]=(z[a:e,l:d,:3]*(1-k)+np.array(hx(c))*k).astype(np.uint8)
def nebel(z,rows,seed=1):
    """heller Dunst am Waldrand, in drei Stufen gerastert"""
    H,B=z.shape[:2]; m=np.zeros((H,B)); 
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c=='T': m[y*T:(y+1)*T,x*T:(x+1)*T]=1
    Y,X=np.mgrid[0:H,0:B]; s=gaussian_filter(m,20); n=rausch(B,H,34,seed)*.7+rausch(B,H,14,seed+1)*.3; di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.-.5
    k=np.clip(np.round((np.clip((s-.18)*1.5,0,1)*np.clip((n-.40)*3.6,0,1)+di*.18)*4)/4,0,1)[...,None]*.42; z[...,:3]=(z[...,:3]*(1-k)+np.array(hx('#dcebf2'))*k).astype(np.uint8); return z
def gluehwuermchen(z,seed=3,n=26):
    H,B=z.shape[:2]; r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=int(r.integers(4*T,18*T)),int(r.integers(3*T,16*T))
        for dx,dy,k in ((-1,0,.5),(1,0,.5),(0,-1,.5),(0,1,.5)): z[y+dy,x+dx,:3]=mix(tuple(int(q) for q in z[y+dy,x+dx,:3]),hx('#f6ff9a'),k)
        z[y,x,:3]=hx('#fdffd8')
def steinkreis(hf=None,ort=(11,13,14),stimmung=True,**k):
    rows=[r.replace('M','.') for r in ORTE['mooshain_steinkreis']['rows']]
    D=[(stele(i,HAIN),x,y) for i,(x,y) in enumerate(STEINE)]; u=uralter_stein()
    z=male_ort('mooshain_steinkreis',hauptfigur=(hf,*ort) if hf is not None else None,st=HAIN,karte=rows,extra=[(11,15)],boden_extra=boden_kreis,dinge=D+[(u,11,9)],**k)
    if k.get('ebenen'): return z
    if stimmung:
        nebel(z,rows)
        for i,(x,y) in enumerate(STEINE): leuchten(z,x*T+11,(y+1)*T-22,17,'#9feaff',.24)
        leuchten(z,11*T+11,10*T-42,46,'#9feaff',.22); gluehwuermchen(z)
    return z
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['steine']:
        A=[stele(i,HAIN) for i in range(9)]+[uralter_stein()]; w=sum(a.shape[1]+3 for a in A); Z=np.zeros((68,w,4),np.uint8); Z[...,:3]=HAIN['gras'][1]; Z[...,3]=255; x=1
        for a in A: auf(Z,a,x,66-a.shape[0]); x+=a.shape[1]+3
        Image.fromarray(Z[...,:3]).resize((w*5,68*5),Image.NEAREST).save('ansicht.png')
    else: z=steinkreis(haupt('m','r',muetze=True)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
