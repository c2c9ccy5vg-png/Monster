"""Donnersteppe: goldenes Gras auf rotem Lehm, Schirmakazien, Sandsteintuerme, Federgras, Steinhaufen mit Wunschtuechern als Wegzeichen"""
from dinge import *
from kueste import steg
from PIL import ImageDraw
STEPPE=dict(gras=[hx(c) for c in ('#f5e9ae','#e2cf82','#d3bd70','#ab914f','#7f683a')],weg=[hx(c) for c in ('#eccaa4','#d5a77c','#bd885f','#935f43')],
    wasser=[None]+[hx(c) for c in ('#5aa0b8','#3f86a4','#9ad0d4','#e8f8f0')],erde=[hx(c) for c in ('#b57a55','#935f43','#6e4636','#3f6f86')],
    baum=[hx(c) for c in ('#4b5327','#717d3a','#9ba44f','#cbc97b')],stamm=[hx(c) for c in ('#c4946e','#94684c','#613f34')],dunkel=hx('#2c261d'),
    fels=[hx(c) for c in ('#efb990','#cf8b66','#a4644b','#70423a')],halm=[hx(c) for c in ('#fff3d4','#d6b26c','#97743f')],unterhalm=[hx('#bd9d55'),hx('#a38546')])
TUCH=[hx(c) for c in ('#4f8fd0','#f7f3e8','#d9534a','#5fae7a','#f0b840')]
def akazie(st,seed=0,flach=False,klein=False):
    """Schirmakazie: flache Krone auf gegabeltem Stamm, darunter bleibt es luftig"""
    w,h=(34,25) if klein else (44,30 if flach else 37); b=Bild(w,h); r=np.random.default_rng(seed); v=(-.08,.05,.12,-.04,0,.08)[seed%6]; g=[mix(c,(255,240,170),v) if v>0 else mix(c,(40,50,40),-v) for c in st['baum']]; s=st['stamm']; cx=w/2; g0=h-2; ky=8 if klein else 9; q=w/44
    def ast(x0,y0,x1,y1,d0,d1):
        n=int(max(abs(x1-x0),abs(y1-y0)))
        for i in range(n+1):
            t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; d=d0+(d1-d0)*t
            for xx in range(int(round(x-d/2)),int(round(x+d/2))+1): b.p(xx,int(round(y)),s[0] if xx<x-d*.15 else s[1] if xx<x+d*.30 else s[2])
    m=g0-(g0-ky)*.42; ast(cx,g0,cx-.5,m,4.4*q,3.4*q); ast(cx-.5,m,cx-10*q,ky+4,2.6*q,1.4); ast(cx+.5,m+1,cx+11*q,ky+4,2.6*q,1.4); ast(cx,m,cx+1,ky+3,2*q,1.2); b.r(int(cx-3*q),g0,int(6*q)+1,1,s[2])
    k=rausch(w,h,3,seed+30)*.6+rausch(w,h,2,seed+31)*.4; Y,X=np.mgrid[0:h,0:w]; ton=np.full((h,w),-1)
    for x,y,rx,ry in [(-12,ky+2,9,3.6),(12,ky+2,9,3.6),(0,ky+2.4,13,3.8),(-7,ky-1.4,10,3.6),(8,ky-1.2,10,3.6),(0,ky-3.6,9.5,3)]:
        x=cx+x*q+r.uniform(-1,1); y+=r.uniform(-.5,.5); nx,ny=(X-x)/(rx*q),(Y-y)/ry; mm=nx*nx+ny*ny<=1+(k-.5)*.5; l=-.30*nx-.90*ny+(k-.5)*1.05; t=np.where(l>.56,3,np.where(l>.05,2,np.where(l>-.48,1,0))); ton[mm]=t[mm]
    for i in range(4): b.a[ton==i]=(*g[i],255)
    b.kontur(st['dunkel']); return b.a
def sandstein(st,seed=0,hoch=False):
    """roter Sandstein in Schichten, vom Wind geschliffen"""
    h=46 if hoch else 30; b=Bild(30,h); r=np.random.default_rng(seed); F=st['fels']; k=rausch(30,h,4,seed+2); n=5 if hoch else 3; y=h-3; w=13.
    for i in range(n):
        d=int(r.integers(6,9)); cx=15+r.uniform(-1.6,1.6); w2=w*(r.uniform(.72,.98) if i else 1)
        for j in range(d):
            br=w2-(.9 if j in(0,d-1) else 0)-max(0,(1 if j==0 else 0))
            for x in range(int(cx-br),int(cx+br)+1):
                q=(x-cx)/max(1,br); l=-.75*q+(.5-j/d)*.55+(k[y-j,min(29,max(0,x))]-.5)*.5; b.p(x,y-j,F[0] if l<-9 or l>.52 else F[1] if l>-.02 else F[2] if l>-.62 else F[3])
        for x in range(int(cx-w2)+1,int(cx+w2)): 
            if (x*5+i*7)%9<7: b.p(x,y-1,F[3] if i else F[2])
            if (x*3+i*5)%8<4 and d>6: b.p(x,y-4,mix(F[1],F[2],.6))
        y-=d-1; w=w2*(.80 if hoch else .84)
    b.kontur(DK); return b.a
def ovoo(st=None,seed=0):
    """Steinhaufen mit Mast und bunten Wunschtuechern, das Wegzeichen der Steppe"""
    b=Bild(34,46); r=np.random.default_rng(seed); F=[hx(c) for c in ('#e4d2bb','#c0a78f','#957c6c','#66534e')]
    b.r(16,3,2,30,HOLZ[1]); b.r(16,3,1,30,HOLZ[0]); b.r(15,2,4,2,GOLD[1])
    for i,(xe,ye) in enumerate(((3,33),(30,33),(8,30),(26,30))):  # Schnuere mit Tuechern
        n=26
        for j in range(n+1):
            t=j/n; x=int(round(17+(xe-17)*t)); y=int(round(6+(ye-6)*t+5*t*(1-t))); b.p(x,y,hx('#8a6a4c'))
            if j%5==3: c=TUCH[(i+j//5)%5]; b.r(x-1,y+1,3,3,c); b.p(x+1,y+3,mix(c,DK,.25)); b.p(x+(1 if xe>17 else -1),y+4,c)
    Y,X=np.mgrid[0:46,0:34]
    for x,y,rx,ry in ((8,40,6,4),(17,41,7,4),(26,40,6,4),(12,35,6,4),(22,35,6,4),(17,31,5.4,3.6)):
        q=((X-x)/rx)**2+((Y-y)/ry)**2; l=-(X-x)/rx*.5-(Y-y)/ry*.8; m=q<=1; b.a[(q<=1.35)&(b.a[...,3]>0)&(Y>27)]=(*F[3],255); b.a[m]=(*F[1],255); b.a[m&(l>.38)]=(*F[0],255); b.a[m&(l<-.42)]=(*F[2],255)
    b.r(12,32,3,4,TUCH[0]); b.p(13,36,TUCH[0]); b.kontur(DK); return b.a
def rollbusch(st,seed=0):
    """vertrockneter Busch, den der Wind vor sich her treibt"""
    b=Bild(26,23); r=np.random.default_rng(seed); Z=[hx(c) for c in ('#e6c07c','#b98a4c','#855c36')]; Y,X=np.mgrid[0:23,0:26]; q=np.hypot((X-12.5)/10.5,(Y-11.5)/9.4); b.a[q<=.90]=(*hx('#6b4a30'),255); b.a[(q<=.90)&(X+Y<21)]=(*hx('#80593a'),255)
    for i in range(46):
        a=r.uniform(0,2*np.pi); rr=r.uniform(.45,1.0); da=r.uniform(.7,1.7)*(1 if i%2 else -1)
        for t in np.linspace(0,1,16):
            w=a+da*t; e=rr*(1-.45*np.sin(t*np.pi)*(i%3)/2); x,y=int(round(12.5+np.cos(w)*10*e)),int(round(11.5+np.sin(w)*9*e)); l=-(x-12.5)/10-(y-11.5)/9; b.p(x,y,Z[0] if l+r.uniform(-.5,.5)>.55 else Z[1] if l>-.55 else Z[2])
    b.kontur(DK); return b.a
FEDER=[['...aa......','..aab..aa..','..ab..aab..','...h..ab.a.','.h.hb.h.ab.','.hb.hbh.b..','..hb.hbhb..','..bhbbhbb..','...bbbbbd..','...dbbbd...','....ddd....'],
       ['......aa...','.aa..aab...','aab..ab....','ab..h.h.aa.','.h..hb.aab.','.hb.hb.ab..','..hbbhbh...','..bhbbhbd..','..dbbbbbd..','...dbbbd...','....ddd....'],
       ['.aa........','aab...aa...','ab...aab...','.h.h.ab....','.hbh..h.aa.','..hbb.hbab.','..bhbbhbb..','.hbhbbhbd..','..bbbbbbd..','...dbbbd...','....ddd....']]
def federhalme(st,x,y,seed=0):
    """Federgras mit silbrigen Wedeln"""
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),FEDER[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2],'a':hx('#fffaf0') if (i+reihe)%2 else hx('#fde6d8')})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def steppenboden(z,rows,weg,wa,seed=1):
    """Lehmrisse, Hufspuren, Halme, Blueten und Windstriche"""
    H,B=weg.shape; r=np.random.default_rng(seed); g=STEPPE['gras']; p=STEPPE['weg']; gr=~weg&~wa; n=rausch(B,H,11,seed+2)*.6+rausch(B,H,4,seed+3)*.4; gross=rausch(B,H,42,seed+4)
    kahl=gr&(n>.60)&(gross>.58); z[kahl,:3]=mix(p[1],g[2],.42); u=kahl&~np.roll(kahl,1,0); z[u,:3]=mix(p[2],g[3],.5)          # kahle Stellen
    P=np.array([(r.uniform(0,B),r.uniform(0,H)) for _ in range(int(B*H/210))]); from scipy.spatial import cKDTree
    Y,X=np.mgrid[0:H,0:B]; d=cKDTree(P).query(np.stack([X.ravel(),Y.ravel()],1),k=2)[0]; ri=((d[:,1]-d[:,0])<1.0).reshape(H,B)
    m=ri&((kahl&~np.roll(kahl,2,0)==False)&kahl|weg&(rausch(B,H,24,seed+6)>.70)); z[m,:3]=mix(p[2],p[3],.45)
    fest=np.kron(np.array([[c in 'TBO' for c in q] for q in rows]),np.ones((T,T)))>0
    for _ in range(int(B*H/900)):                               # kurze Windstriche, alle in eine Richtung
        x,y=int(r.integers(4,B-16)),int(r.integers(4,H-4)); L=int(r.integers(5,12))
        if weg[y,x:x+L].all() or gr[y,x:x+L].all():
            c=mix(p[0],p[1],.45) if weg[y,x] else mix(g[0],g[1],.40)
            for i in range(L): z[y+(1 if i>L*.6 else 0),x+i,:3]=c
    for _ in range(int(B*H/2600)):                              # Hufspuren auf dem Weg
        x,y=int(r.integers(6,B-10)),int(r.integers(6,H-14))
        if weg[y-3:y+12,x-3:x+9].all():
            for i in range(3):
                a,e=x+(i%2)*4,y+i*4
                for dx,dy in ((0,0),(2,0),(0,1),(2,1)): z[e+dy,a+dx,:3]=p[2]
    for _ in range(int(B*H/1500)):                              # kleine Blueten und Steine
        x,y=int(r.integers(4,B-4)),int(r.integers(4,H-4))
        if not gr[y-1:y+2,x-1:x+2].all() or fest[y,x]: continue
        if r.random()<.6: c=[hx('#ffe06a'),hx('#f0803a'),hx('#fff6da')][int(r.integers(3))]; z[y,x,:3]=c; z[y,x+1,:3]=mix(c,g[3],.3); z[y+1,x,:3]=g[4]
        else: z[y,x:x+2,:3]=p[2]; z[y+1,x:x+2,:3]=p[3]
def schaf(seed=0):
    b=Bild(22,17); r=np.random.default_rng(seed); Y,X=np.mgrid[0:17,0:22]; W_=[hx(c) for c in ('#ffffff','#f0eadc','#cfc4b4','#a3968a')]
    for x in (7,10,14,17): b.r(x,11,2,5,hx('#3a2f36'))
    for x,y,rr in ((9,8,4.6),(13,7.4,5),(16.4,8.6,3.9),(12,10,4.6),(7.6,9.6,3.4)):
        q=np.hypot(X-x,(Y-y)*1.08)/rr; l=-(X-x)/rr*.5-(Y-y)/rr*.8; m=q<=1; b.a[m]=(*W_[1],255); b.a[m&(l>.30)]=(*W_[0],255); b.a[m&(l<-.45)]=(*W_[2],255)
    b.r(2,6,5,5,hx('#4a3c44')); b.r(2,6,5,1,hx('#6a5862')); b.r(1,8,2,3,hx('#4a3c44')); b.p(3,8,hx('#fffaf0')); b.r(6,5,2,2,hx('#3a2f36')); b.r(3,4,4,2,W_[1]); b.kontur(DK); return b.a if seed%2==0 else b.a[:,::-1]
def art(stadt=False):
    """welche Zeichnung male_ort in der Donnersteppe fuer welches Kartenzeichen nimmt"""
    import steppenbau
    def baum_(st,x,y,rand,davor=False):
        k=(x*7+y*13)%9
        return akazie(st,k%6,klein=True) if davor else sandstein(st,x+y,hoch=not rand) if k==4 else akazie(st,k%6,flach=rand)
    return dict(st=STEPPE,baum=(lambda *a: None) if stadt else baum_,busch=lambda st,x,y: rollbusch(st,x+y),fels=lambda st,x,y: ovoo(st,x) if (x*3+y)%3==1 else sandstein(st,x+y*2),halme=federhalme,blumen=blumen,grund=steppenboden,teich=False,
        flanke=lambda ziel: (lambda i: steppenbau.muehlstein() if i else steppenbau.fluegelrest()) if 'windmuehle' in ziel else None,bruecke=lambda *a: None,haus=lambda c: steppenbau.rasthaus_jurte() if c=='H' else steppenbau.steppenhalle())
if __name__=='__main__':
    import steppenbau as SB
    st=STEPPE; W=np.zeros((330,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[akazie(st,i) for i in range(4)]+[akazie(st,1,True),akazie(st,2,klein=True),sandstein(st,1),sandstein(st,2),sandstein(st,3,True),ovoo(st),rollbusch(st),schaf(0),schaf(1)]+SB.proben(); x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    for i in range(3):
        for u,b,xx,yy,_,_ in federhalme(st,i+1,9): auf(W,b,xx+320,yy+110)
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
