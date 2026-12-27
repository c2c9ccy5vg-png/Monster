"""Bauten von Fluesterfurt: Haeuser in hohlen Baumstuempfen mit Blattschindeln, die Waldhalle als lebender Riesenbaum"""
from wald import *
from haus import C,ziegel,HOLZ,GOLD,STEIN,DK,herz,krone
RINDE=C('#b08b6c','#8a6a53','#664c40','#46332f'); BLATT=C('#e3ad62','#c07f42','#935632','#663828'); LICHT=C('#fff6cf','#ffdf8a','#f0ac4a','#b96a2e'); PAPIER=C('#fffaf0','#e6dcc8','#b9ab95')
def rinde(b,cx,y0,y1,br0,br1,seed=1,wurzel=9,f=RINDE):
    """Stammkoerper mit senkrechten Rippen und auslaufenden Wurzeln, Licht links"""
    r=np.random.default_rng(seed); W=b.w; k=rausch(W,b.h,4,seed)*.5+np.repeat(rausch(W,1,3,seed+1),b.h,0)*.9; wz=rausch(W,2,9,seed+2)[1]
    for y in range(y0,y1+1):
        q=(y-y0)/max(1,y1-y0); u=max(0,(y-(y1-10))/10); hw=br0+(br1-br0)*q+wurzel*u*u
        for x in range(int(cx-hw),int(cx+hw)+1):
            dx=(x-cx)/hw
            if u>.45 and abs(dx)>.80 and wz[min(W-1,max(0,x))]<.42 and y>y1-4: continue
            l=-.80*dx+(k[y,min(W-1,max(0,x))]-.70)*1.25-.12*q; b.p(x,y,f[0] if l>.58 else f[1] if l>.02 else f[2] if l>-.62 else f[3])
    for _ in range(int((y1-y0)*br0/90)):                        # Risse
        x,y=int(cx+r.uniform(-.8,.8)*br0),int(r.integers(y0+3,y1-9))
        for j in range(int(r.integers(3,8))): b.p(x+(j//4),y+j,f[3])
def rundfenster(b,x,y,rr=7,gitter=True):
    """rundes Fenster mit warmem Licht"""
    Y,X=np.mgrid[0:b.h,0:b.w]; q=np.hypot(X-x,Y-y); b.a[q<=rr+1.6]=(*DK,255); b.a[q<=rr+.7]=(*HOLZ[0],255); b.a[(q<=rr+.7)&(X+Y>x+y+3)]=(*HOLZ[1],255); b.a[q<=rr-1]=(*LICHT[1],255); b.a[(q<=rr-1)&(X+Y<x+y-2)]=(*LICHT[0],255); b.a[(q<=rr-1)&(Y>y+rr*.35)]=(*LICHT[2],255)
    if gitter:
        for i in range(-rr+1,rr): 
            if q[y,min(b.w-1,x+i)]<=rr-1: b.p(x+i,y,HOLZ[2])
            if 0<=y+i<b.h and abs(i)<=rr-1: b.p(x,y+i,HOLZ[2])
def baumpilze(b,x,y,s=1,seed=0):
    """Pilze, die wie kleine Regale am Stamm wachsen"""
    for i,(dx,dy,w) in enumerate(((0,0,9),(3*s,5,7),(-1*s,10,6))):
        xx=x+dx-(w//2); F=C('#ffd9a0','#e09a55','#9c5a36') if seed%2==0 else C('#c9f7ff','#6fd0e0','#2f7f9c')
        b.r(xx,y+dy,w,1,F[0]); b.r(xx,y+dy+1,w,1,F[1]); b.r(xx+1,y+dy+2,w-2,1,F[2]); b.p(xx,y+dy+1,F[0])
def windspiel(b,x,y,n=3,seed=0):
    """Klangroehrchen und beschriebene Papierstreifen an Schnueren: das Fluestern der Stadt"""
    r=np.random.default_rng(seed+x)
    for i in range(n):
        xx=x+i*4; L=int(r.integers(3,8)); b.r(xx,y,1,L,hx('#4a3a34'))
        if (i+seed)%2==0: b.r(xx-1,y+L,3,6,PAPIER[0]); b.r(xx+1,y+L,1,6,PAPIER[1]); b.p(xx,y+L+2,PAPIER[2]); b.p(xx,y+L+4,PAPIER[2])
        else: b.r(xx,y+L,2,5,hx('#d9e2ee')); b.r(xx+1,y+L,1,5,hx('#8f9db3'))
def blattschindeln(b,m,y0,y1,f,seed=3,hoehe=6,breite=10,dunkel_ab=None):
    """Reihen spitzer Blaetter, jede Reihe um ein halbes Blatt versetzt, unten liegt vorn"""
    r=np.random.default_rng(seed); W=b.w; T_=[(f[0],f[1],f[2]),(f[1],mix(f[1],f[2],.5),f[2]),(mix(f[0],f[1],.5),f[1],f[2]),(mix(f[1],f[2],.45),f[2],f[3])]
    for k,y in enumerate(range(y0-2,y1+1,hoehe)):
        for i in range(-1,W//breite+2):
            cx=i*breite+(breite/2 if k%2 else 0); t=int(r.choice(4,p=[.24,.34,.24,.18])); v=y+hoehe+4
            for yy in range(y,v+1):
                q=(yy-y)/(v-y); hw=breite/2*(1 if q<.45 else (1-((q-.45)/.55)**1.7))
                for x in range(int(np.ceil(cx-hw)),int(cx+hw)+1):
                    if not(0<=x<W and 0<=yy<b.h and m[yy,x]): continue
                    d=(x-cx)/max(1,hw); rand=yy>=v-1 or (q>.45 and abs(d)>.80); c=f[3] if rand else T_[t][0 if d<-.25 else 1 if d<.5 else 2]
                    if abs(x-cx)<.6 and .15<q<.85 and not rand: c=T_[t][2]
                    if dunkel_ab and x>dunkel_ab(yy): c=mix(c,f[3],.38)
                    b.p(x,yy,c)
def blattdach(b,cx,y0,y1,br,seed=3,neig=6,f=BLATT):
    """geschwungenes Dach aus grossen Blaettern mit krummer Spitze und hochgezogener Traufe"""
    m=np.zeros((b.h,b.w),bool)
    for y in range(y0,y1+1):
        q=(y-y0)/(y1-y0); hw=2.4+(br-2.4)*(.40*q+.60*q**2.7); c=cx+neig*(1-q)**2.2; m[y,max(0,int(c-hw)):int(c+hw)+1]=True
    for x in range(b.w):                                        # Traufe zu den Enden hin leicht anheben
        e=int(max(0,abs(x-cx)-br*.72)*.22); 
        if e: m[y1+1-e:,x]=False
    blattschindeln(b,m,y0,y1,f,seed,dunkel_ab=lambda y:cx+br*(.25+.35*(y-y0)/(y1-y0)))
    n=rausch(b.w,b.h,5,seed+8); g=WALD['baum']; u=m&~np.roll(m,-1,0)
    for y,x in np.argwhere(m&(n>.79)): b.p(x,y,g[2] if n[y,x]<.86 else g[3])
    for y,x in np.argwhere(u): b.p(x,y,f[3])
def rundtuer(b,x,g,w=20,h=29,f=('#8a5a3c','#6a4230','#a87552')):
    """Tuer mit rundem Bogen, x Mitte, g Boden"""
    Y,X=np.mgrid[0:b.h,0:b.w]; R=w/2
    def bogen(e): return ((np.abs(X-x+.5)<=R+e)&(Y>=g-h+R)&(Y<g))|(np.hypot(X-x+.5,Y-(g-h+R))<=R+e)
    m3,m2,m1=bogen(3),bogen(2),bogen(0); m3&=Y<g; b.a[m3]=(*DK,255); b.a[m2&(Y<g)]=(*HOLZ[0],255); b.a[m2&(Y<g)&(X>x)]=(*HOLZ[1],255); a,d,l=[hx(q) for q in f]; b.a[m1&(Y<g)]=(*a,255)
    for i in range(int(x-R),int(x+R)+1,4): 
        for y in range(b.h):
            if m1[y,i] and y<g: b.p(i,y,d); 
            if i+1<b.w and m1[y,i+1] and y<g: b.p(i+1,y,l)
    b.r(x+w//2-6,g-h//2+1,2,2,GOLD[0]); b.p(x+w//2-5,g-h//2+2,GOLD[2])
    b.r(x-w//2-4,g-1,w+8,3,DK); b.r(x-w//2-3,g-1,w+6,2,STEIN[1]); b.r(x-w//2-3,g-1,w+6,1,STEIN[0])
def laterne(b,x,y): b.r(x-1,y-2,4,1,DK); b.r(x-1,y-1,4,8,DK); b.r(x,y,2,6,LICHT[1]); b.r(x,y+1,1,3,LICHT[0]); b.r(x,y+5,2,1,LICHT[2])
def stumpfhaus(breit=110,tuer=0,schild=False,seed=1,hoehe=98,tuerfarbe=('#8a5a3c','#6a4230','#a87552'),neig=7,fenster=((-32,30),(32,30)),pilz=1,schnur=None):
    """Haus in einem hohlen Stumpf. breit: Grundflaeche in Punkten, tuer: Versatz der Tuer aus der Mitte, fenster: (Versatz, Hoehe ueber Boden)"""
    W=breit+22; H=hoehe; b=Bild(W,H); cx=W//2; g=H-2; dy=H-54
    b.r(cx+int(breit*.20),6,9,dy-14,DK); b.r(cx+int(breit*.20)+1,7,7,dy-16,STEIN[2]); b.r(cx+int(breit*.20)+1,7,2,dy-16,STEIN[1]); b.r(cx+int(breit*.20)-1,4,11,4,DK); b.r(cx+int(breit*.20),5,9,2,STEIN[1])
    rinde(b,cx,dy-6,g,breit/2-9,breit/2-7,seed,wurzel=9)
    b.r(cx-breit//2+8,dy+2,breit-16,3,RINDE[3])
    for i,(dx,hh) in enumerate(fenster): rundfenster(b,cx+dx,g-hh,7)
    if pilz: baumpilze(b,cx-breit//2+16,g-17,1,seed); baumpilze(b,cx+breit//2-17,g-15,-1,seed+1)
    rundtuer(b,cx+tuer,g,f=tuerfarbe)
    laterne(b,cx+tuer-19,g-24); laterne(b,cx+tuer+17,g-24)
    blattdach(b,cx,2,dy+1,breit/2+8,seed+2,neig)
    rundfenster(b,cx-int(breit*.16),dy-14,5,False)
    windspiel(b,cx-breit//2-3,dy+3,3,seed); windspiel(b,cx+breit//2-7,dy+3,3,seed+1)
    if schild:                                                   # gleiches Herz wie an jedem Rasthaus
        x=cx+tuer; b.r(x-10,dy-7,21,15,DK); b.r(x-9,dy-6,19,13,HOLZ[0]); b.r(x-8,dy-5,17,11,C('#fff6e0')[0]); herz(b,x-3,dy-4)
    b.kontur(DK); return b.a
def laubkrone(b,bl,g,seed=0,dunkel=None):
    """grosse Baumkrone aus vielen Ballen, vorne unten zuletzt"""
    Y,X=np.mgrid[0:b.h,0:b.w]; k=rausch(b.w,b.h,4,seed)*.6+rausch(b.w,b.h,2,seed+1)*.4; kr=rausch(b.w,b.h,3,seed+2); t_=np.full((b.h,b.w),-1); cy0=np.mean([q[1] for q in bl])
    for x,y,rr in bl:
        nx,ny=(X-x)/rr,(Y-y)/(rr*.88); m=nx*nx+ny*ny<=1+(kr-.5)*.42; l=-.60*nx-.72*ny+(k-.5)*1.05-.006*(x-b.w/2)-.010*(y-cy0); t=np.where(l>.66,3,np.where(l>.16,2,np.where(l>-.42,1,0))); t_[m]=t[m]
    for i in range(4): b.a[t_==i]=(*g[i],255)
    return t_>=0
def waldhalle():
    """Riesenbaum mit Tor. Rueckgabe Bild und Spalte der Tuermitte"""
    W,H=150,140; b=Bild(W,H); g=H-2; cx=73; tx=51; G=[hx(c) for c in ('#1b4438','#2a6350','#418467','#6fae7c')]
    rinde(b,cx,52,g,46,47,7,wurzel=11); 
    # Astloch-Fenster und Balkon rechts
    rundfenster(b,100,g-60,6); rundfenster(b,38,g-54,5,False)
    b.r(82,g-46,36,2,HOLZ[0]); b.r(82,g-44,36,3,HOLZ[1]); b.r(82,g-41,36,1,DK)
    for x in range(83,118,6): b.r(x,g-54,2,8,HOLZ[1]); b.p(x,g-54,HOLZ[0])
    b.r(82,g-55,36,2,HOLZ[0]); b.r(82,g-53,36,1,HOLZ[2])
    # Banner mit Hallenkrone
    b.r(82,g-37,24,2,DK); b.r(83,g-35,22,24,hx('#1f5a48')); b.r(83,g-35,3,24,hx('#2f7a60')); b.r(102,g-35,3,24,hx('#143f36'))
    for i in range(11): b.r(83+i,g-11,1,min(6,i//2+1),hx('#1f5a48')); b.r(104-i,g-11,1,min(6,i//2+1),hx('#143f36'))
    krone(b,88,g-31); b.raster(90,g-21,['...G...','..GgG..','.GGgGG.','GGGgGGG','.GGgGG.','...g...'],{'G':GOLD[0],'g':GOLD[1]})
    # Tor
    Y,X=np.mgrid[0:H,0:W]; rundtuer(b,tx,g,28,40,('#2c6a55','#1c463c','#418a6d')); b.r(tx-1,g-39,2,38,DK)
    for y in (g-28,g-12): b.r(tx-13,y,26,2,GOLD[1]); b.r(tx-13,y,26,1,GOLD[0])
    b.raster(tx-7,g-24,['..G....G..','.GgG..GgG.','GGgG..GgGG','.GgG..GgG.','..g....g..'],{'G':GOLD[0],'g':GOLD[1]}); b.r(tx-3,g-18,1,4,GOLD[0]); b.r(tx+2,g-18,1,4,GOLD[0])
    b.r(tx-19,g-2,38,4,DK); b.r(tx-18,g-2,36,3,STEIN[1]); b.r(tx-18,g-2,36,1,STEIN[0])
    laterne(b,tx-22,g-30); laterne(b,tx+20,g-30); baumpilze(b,30,g-22,1,1); baumpilze(b,113,g-22,-1,0)
    # Krone
    bl=[(73,16,17),(44,20,17),(103,21,17),(24,33,16),(124,34,16),(14,46,12),(136,47,12),(58,33,19),(90,34,19),(36,46,15),(112,47,15),(73,47,17),(24,57,10),(126,58,10),(54,57,11),(94,58,11)]
    laubkrone(b,bl,G,4)
    for x,y,n in ((20,64,3),(60,66,2),(84,67,2),(120,66,3)): windspiel(b,x,y,n,x)
    for x,y in ((38,64),(104,66),(74,63)): b.r(x,y-2,1,5,hx('#4a3a34')); laterne(b,x-1,y+4)
    b.kontur(DK); return b.a,tx
def leuchtpilz(b,x,y,s=0):
    F=('cCK','gGB')[s%2]; b.raster(x,y,['..aa...','.abbd..','abbbbd.','..sS.ad','..sS.sS','..sS.sS'],{'a':PILZ[F[0]],'b':PILZ[F[1]],'d':PILZ[F[2]],'s':PILZ['s'],'S':PILZ['S']})
def fluesterbaum():
    """alter Baum am Platz, an dem die Leute aufgeschriebene Wuensche festbinden"""
    W,H=60,68; b=Bild(W,H); G=[hx(c) for c in ('#4a4a2a','#7c7836','#ada046','#dcc766')]; rinde(b,30,34,H-2,6,7,3,wurzel=7)
    laubkrone(b,[(30,12,11),(18,18,11),(42,19,11),(10,28,8),(50,29,8),(24,29,11),(37,30,11),(30,36,8)],G,9); r=np.random.default_rng(3)
    for i,(x,y) in enumerate(((9,34),(14,37),(20,39),(25,42),(36,42),(41,39),(46,38),(51,35),(30,44))):
        L=int(r.integers(2,6)); b.r(x,y,1,L,hx('#4a3a34')); b.r(x-1,y+L,3,6,PAPIER[0]); b.r(x+1,y+L,1,6,PAPIER[1]); b.p(x,y+L+2,PAPIER[2]); b.p(x,y+L+4,PAPIER[2])
    b.r(24,44,13,2,hx('#c94f6d')); b.r(24,45,13,1,hx('#8f2f4b')); b.kontur(DK); return b.a
def laternenpfahl():
    b=Bild(16,36); b.r(6,8,3,27,HOLZ[1]); b.r(6,8,1,27,HOLZ[0]); b.r(8,8,1,27,HOLZ[2]); b.r(6,6,8,2,HOLZ[1]); b.r(6,6,8,1,HOLZ[0]); b.r(12,8,1,2,DK); b.r(10,10,5,2,GOLD[1]); b.r(10,12,5,6,LICHT[1]); b.r(11,13,2,3,LICHT[0]); b.r(10,17,5,1,LICHT[2]); b.r(10,18,5,2,GOLD[2]); b.r(4,33,7,2,STEIN[2]); b.kontur(DK); return b.a
def furt(z,x0,y0,bt,h=T):
    """Trittsteine im Bach, daher der Name der Stadt"""
    F=WALD['fels']; w=WALD['wasser']; r=np.random.default_rng(x0*3+y0); P=[]
    for j,yy in enumerate((3,14)):
        n=max(2,round((bt+6)/13)); 
        for i in range(n): P.append((x0-3+(i+.5+(.18 if j else -.18))*(bt+6)/n+r.uniform(-1,1),y0+yy+r.uniform(-1,1)+(i%2)*2,6.2+r.uniform(-.5,.8),4.3+r.uniform(-.4,.4)))
    for i,(x,y,a,e) in enumerate(P):
        Y,X=np.mgrid[max(0,int(y-e-3)):int(y+e+4),max(0,int(x-a-3)):int(x+a+4)]; p=z[Y[0,0]:Y[-1,0]+1,X[0,0]:X[0,-1]+1]
        p[((X-x)/(a+1.6))**2+((Y-y-1.2)/(e+1.4))**2<=1,:3]=w[4]; p[((X-x)/(a+.8))**2+((Y-y-1.4)/(e+.6))**2<=1,:3]=hx('#234751'); q=((X-x)/a)**2+((Y-y)/e)**2; l=(X-x)*.5+(Y-y); p[q<=1,:3]=F[1]; p[(q<=1)&(l<-e*.4),:3]=F[0]; p[(q<=1)&(l>e*.75),:3]=F[2]
        if i%3==1: p[(q<=.5)&(X<x),:3]=WALD['baum'][3]
def lichtschein(z,x,y,r,c='#ffcf73',s=.30):
    """warmes Licht am Boden, in drei Stufen gerastert"""
    H,B=z.shape[:2]; a,e,l,d=max(0,y-r),min(H,y+r),max(0,x-r),min(B,x+r); Y,X=np.mgrid[a:e,l:d]; di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.-.5
    k=np.clip(np.round((np.clip(1-np.hypot(X-x,(Y-y)*1.45)/r,0,1)+di*.22)*3)/3,0,1)[...,None]*s; z[a:e,l:d,:3]=(z[a:e,l:d,:3]*(1-k)+np.array(hx(c))*k).astype(np.uint8)
if __name__=='__main__':
    A=[stumpfhaus(schild=True),waldhalle()[0],stumpfhaus(88,-8,seed=5,hoehe=88,neig=-6,fenster=((24,28),),tuerfarbe=('#41639c','#2c4570','#6388c0')),stumpfhaus(88,10,seed=8,hoehe=84,neig=8,fenster=((-24,27),),tuerfarbe=('#a8573f','#7a3a2e','#c97a58')),fluesterbaum(),laternenpfahl(),wegweiser()]
    W=sum(a.shape[1]+8 for a in A); Z=np.zeros((150,W,4),np.uint8); Z[...,:3]=WALD['gras'][1]; Z[...,3]=255; x=4
    for a in A: auf(Z,a,x,146-a.shape[0]); x+=a.shape[1]+8
    Image.fromarray(Z[...,:3]).resize((W*3,450),Image.NEAREST).save('ansicht.png'); print(W)
