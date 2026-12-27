"""Liga der Meister: Goldbaeume und Zypressen, weisser Marmor, violette Daecher, Wasserbecken, die Liga-Halle mit einer Saeule aus jeder Region, Tor der Champions, Statuen der Endstufen"""
from dinge import *
from gebirge import steinbild,facetten
from kuestenbau import LI,PAP
from waldbau import lichtschein
from scipy.ndimage import distance_transform_edt,gaussian_filter
C=lambda *a: [hx(c) for c in a]
LIGA=dict(gras=C('#a4d6a8','#79b98c','#6cad82','#4f8f6e','#356d58'),weg=C('#ffffff','#ece6f0','#cdc3d9','#9488aa'),wasser=[None]+C('#5fb4dc','#3f8fc4','#b4e6f6','#ffffff'),erde=C('#e6dfec','#bdb2ca','#8579a0','#2f6b9a'),
    baum=C('#a5682a','#dca03a','#f6cf58','#fff4ae'),stamm=C('#d9ccc6','#a69593','#6e5f66'),dunkel=hx('#3b2338'),fels=C('#ffffff','#e0d8e8','#b3a7c2','#7a6e94'),halm=C('#c39cf0','#4f9a70','#2f6650'),unterhalm=C('#4d9070','#418062'))
MA=C('#ffffff','#ebe4f0','#c8bdd6','#9184a8'); VI=C('#c39cf0','#8a5cc8','#5f3a94','#3b2263'); GD=C('#fff0a8','#ffd35a','#d99a35','#94602a'); ZY=C('#1d4640','#2c6654','#46896a','#7dbb8c')
# Stein aus jeder Region: Mooswiese, Fluesterwald, Kristallkueste, Donnersteppe, Aschekrater, Nebelmoor, Felsenpass, Liga
REG=[C('#d5e8ae','#a3c980','#73995a','#476a3e'),C('#b98f66','#876446','#5f4634','#3b2c29'),C('#d2faf6','#86dde0','#48acbc','#2b718a'),C('#f6cf9f','#dd9c6a','#b46e49','#7c4635'),C('#8f8499','#5d5468','#3d3549','#2a2331'),C('#cbbfe6','#a092ca','#70629d','#48406d'),C('#f0f9ff','#c2dbee','#8fb0d0','#5d80a8'),C('#ffffff','#f6ecd2','#e6c674','#b48e3c')]
FAHNE=C('#8fce7a','#3f8a5a','#4fb8c4','#ecd070','#ee7f2e','#8f7cc8','#dff2ff','#ffd35a')
def goldbaum(st,seed=0,flach=False): return baum(st,seed%6,flach=flach)
def zypresse(st,seed=0,flach=False,klein=False):
    """schlanke Zypresse"""
    w,h=(16,28) if klein else (18,33 if flach else 48); b=Bild(w,h); g0=h-2; cx=w/2-.5; k=rausch(w,h,3,seed+3); r=np.random.default_rng(seed); b.r(int(cx)-1,g0-5,3,6,st['stamm'][1]); b.r(int(cx)-1,g0-5,1,6,st['stamm'][0]); b.r(int(cx)+1,g0-5,1,6,st['stamm'][2]); H_=g0-4
    for y in range(1,H_):
        q=(y-1)/(H_-1); hw=(w/2-1.6)*min(1,(q*1.9)**.75)*(1-max(0,q-.80)*1.5)
        for x in range(w):
            d=(x-cx)/max(hw,.5)
            if abs(d)>1+(k[y,x]-.5)*.25: continue
            l=-d*.70+.12-(q-.5)*.35+(k[y,x]-.5)*1.1+.18*np.sin(y*.9+x*.8); b.p(x,y,ZY[3] if l>.72 else ZY[2] if l>.20 else ZY[1] if l>-.40 else ZY[0])
    b.kontur(hx('#14302e')); return b.a
LAVENDEL=[['..a...a....','..a.a.a..a.','.aa.a.aa.a.','.aa.aa.a.aa','.a..aa.b.a.','.b.bb.b.bb.','..bb.bb.b..','.b.bbbb.b..','..bbbbbbb..','...dbbbd...','...ddddd...'],['....a....a.','.a..a..a.a.','.a.aa.aa.aa','aa.a..a..a.','a..a.ba.bb.','bb.b.b.bb..','.b.bbb.b...','..bbbb.bb..','.bbbbbbb...','...dbbbd...','...ddddd...'],['.a....a..a.','.a.a..a.aa.','aa.aa.a.a..','a..a.aa.a..','b.ab..a.b..','.bb.b.bb.b.','..bbbb.bb..','.b.bbbbb...','..bbbbbbb..','...dbbbd...','...ddddd...']]
def lavendel(st,x,y,seed=0):
    """hohes Gras der Liga: Lavendel"""
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),LAVENDEL[r.integers(3)],{'a':VI[0] if (i+reihe)%2 else VI[1],'b':t[1],'d':t[2]})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def hecke(n=1,hoch=18,seed=1,bluete=True):
    """geschnittene Hecke, n Felder breit"""
    W=n*T; b=Bild(W+2,hoch+4); k=rausch(W+2,hoch+4,3,seed); r=np.random.default_rng(seed); b.r(1,1,W,hoch,ZY[1]); Y,X=np.mgrid[0:hoch+4,0:W+2]; m=(X>=1)&(X<=W)&(Y>=1)&(Y<=hoch); o=m&(Y<hoch*.52)
    b.a[o]=(*ZY[2],255); b.a[o&(k>.52)]=(*ZY[3],255); b.a[m&~o&(k>.62)]=(*ZY[2],255); b.a[m&~o&(k<.35)]=(*ZY[0],255); b.r(1,hoch,W,1,ZY[0])
    for i in range(n*4 if bluete else 0): x,y=int(r.integers(3,W-2)),int(r.integers(2,int(hoch*.5))); c=[VI[0],GD[1],(255,255,255)][int(r.integers(3))]; b.r(x,y,2,2,c); b.p(x+1,y+1,mix(c,DK,.25))
    b.kontur(hx('#14302e')); return b.a
def rosenbeet(z,x0,y0,seed=0):
    """niedriges Beet, man kann hindurchgehen"""
    H,B=z.shape[:2]; r=np.random.default_rng(seed*7+3); k=rausch(B,H,4,seed+5); Y,X=np.mgrid[0:H,0:B]; e=(np.abs((X-x0-10.5)/11.5)**4+np.abs((Y-y0-10.5)/9.5)**4); m=e<=1+(k-.5)*.3; z[m,:3]=LIGA['gras'][3]; z[m&(k>.55),:3]=ZY[2]; z[m&~np.roll(m,-1,0),:3]=LIGA['gras'][4]
    for j in range(3):
        for i in range(4): x,y=int(x0+2+i*5+(j%2)*2+r.integers(0,2)),int(y0+3+j*6+r.integers(0,2)); c=[VI,GD,MA,VI][(i+j+seed)%4]; z[y,x+1,:3]=c[0]; z[y+1,x:x+3,:3]=c[1]; z[y+2,x+1,:3]=c[2]; z[y+1,x+1,:3]=GD[0] if c is not GD else GD[2]
def bluetenkissen(z,x0,y0,n,st,seed=0):
    """flache Kuppe voller Bluetenblaetter"""
    huegel(z,x0,y0,n,st,seed); r=np.random.default_rng(seed)
    for _ in range(n*16):
        a,q=r.uniform(0,6.28),r.random()**.6; x,y=int(x0+n*T/2+np.cos(a)*q*(n*T/2-4)),int(y0+12+np.sin(a)*q*6); c=[VI[0],GD[0],(255,255,255),VI[1]][int(r.integers(4))]; z[y,x:x+2,:3]=c; z[y+1,x,:3]=mix(c,DK,.2)
def marmorpflaster(z,maske,seed=3,gold=True):
    """grosse Marmorplatten mit feiner Aderung, am Rand ein Goldband"""
    H,B=maske.shape; r=np.random.default_rng(seed); w=LIGA['weg']; n=rausch(B,H,15,seed)*.55+rausch(B,H,5,seed+1)*.45; Y,X=np.mgrid[0:H,0:B]; z[maske,:3]=w[1]; pl=((X//11)+(Y//11))%2==0; z[maske&pl,:3]=mix(w[1],w[2],.34); ad=np.abs(n-.5)<.018; z[maske&ad,:3]=mix(w[2],w[1],.35); z[maske&(n>.70),:3]=w[0]
    f=maske&((X%11==0)|(Y%11==0)); z[f,:3]=mix(w[2],w[3],.18); d=distance_transform_edt(np.pad(maske,1,mode='edge'))[1:-1,1:-1]; z[maske&(d<=1.01),:3]=w[3]; z[maske&(d>1.01)&(d<=3.1),:3]=w[0]
    if gold: z[maske&(d>3.1)&(d<=4.3),:3]=GD[2]; z[maske&(d>4.3)&(d<=5.2),:3]=GD[1]
def rasen(z,rows,weg,wa,seed=1):
    """kurzer Rasen mit Maehstreifen und Goldlaub"""
    H,B=weg.shape; r=np.random.default_rng(seed); g=LIGA['gras']; gr=~weg&~wa; X=np.mgrid[0:H,0:B][1]; s=gr&((X//22)%2==0); z[s,:3]=np.clip(z[s,:3].astype(int)+np.array((7,6,3)),0,255).astype(np.uint8)
    for _ in range(int(B*H/1100)):
        x,y=int(r.integers(4,B-6)),int(r.integers(4,H-5))
        if not gr[y-2:y+4,x-2:x+5].all(): continue
        k=r.random()
        if k<.46: c=LIGA['baum'][2 if r.random()<.6 else 1]; z[y,x:x+2,:3]=c; z[y+1,x+1:x+3,:3]=mix(c,LIGA['baum'][0],.4)                  # Goldlaub
        elif k<.66: c=(255,255,255) if r.random()<.5 else VI[0]; z[y,x,:3]=c; z[y,x+2,:3]=c; z[y-1,x+1,:3]=c; z[y+1,x+1,:3]=c; z[y,x+1,:3]=GD[1]
        else: z[y,x,:3]=g[4]; z[y+1,x:x+2,:3]=g[3]
# ============================ Bauten ============================
def ziegel(b,m,y0,f=VI,seed=1,ab=None):
    """runde Dachziegel in Reihen"""
    H,W=m.shape; r=np.random.default_rng(seed); t=r.random((H//6+3,W//5+3))
    for y,x in np.argwhere(m):
        i=(y-y0)//6; q=(y-y0)%6; u=(x+(i%2)*2)%5; v=t[i,(x+(i%2)*2)//5]; c=f[1] if v<.62 else mix(f[1],f[0],.4) if v<.84 else mix(f[1],f[2],.5); c=mix(c,f[0],.65) if u==1 and q<4 else mix(c,f[2],.6) if u==4 else c; c=f[2] if q==5 or (q==4 and u in(0,4)) else c; c=mix(c,f[3],.42) if ab is not None and x>ab(y) else c; b.p(x,y,c)
def saeule(b,x,y0,y1,f=MA,w=10,gold=True,schmuck=None):
    """Saeule mit Kannelur, goldenes Kapitell. x = Mitte"""
    a=x-w//2; b.r(a-1,y0,w+2,y1-y0,DK); 
    for i in range(w): c=f[0] if i<2 else f[1] if i<w*.55 else f[2] if i<w-1 else f[3]; c=mix(c,f[2],.45) if i in(3,6) else c; b.r(a+i,y0,1,y1-y0,c)
    if schmuck=='moos': [b.r(a+(k_*3)%w,y1-4-k_*5,2,3,hx('#5f9a4a')) for k_ in range(6)]; [b.p(a+(k_*5)%w,y0+6+k_*6,hx('#fff6e0')) for k_ in range(4)]
    if schmuck=='holz': [b.r(a+1+(k_*4)%(w-3),y0+5+k_*7,1,5,f[3]) for k_ in range(6)]; [b.p(a+(k_*3)%w,y0+3+k_*2,hx('#7fbf6a')) for k_ in range(18)]
    if schmuck=='kristall': [b.p(a+(k_*3+j)%w,y0+4+k_*6+j,(255,255,255)) for k_ in range(7) for j in range(3)]
    if schmuck=='sand': [b.r(a,y0+5+k_*6,w,1,mix(f[2],f[1],.4)) for k_ in range(8) if y0+5+k_*6<y1]
    if schmuck=='glut': [b.p(a+4+int(2.4*np.sin(j*.5)),y0+j,hx('#ff9434')) or b.p(a+5+int(2.4*np.sin(j*.5)),y0+j,hx('#e8502a')) for j in range(3,y1-y0-2)]
    if schmuck=='moor': [b.p(a+(k_*3)%w,y0+3+k_*3,hx('#7fd06a')) for k_ in range(14) if y0+3+k_*3<y1]
    if schmuck=='eis': [b.r(a+(k_*4)%w,y0+4+k_*7,1,4,(255,255,255)) for k_ in range(6)]; [b.p(a+j,y0+(1 if j%3 else 2),(255,255,255)) for j in range(w)]
    if schmuck=='gold': [b.r(a+i,y0,1,y1-y0,GD[1]) for i in (3,6)]
    K_=GD if gold else MA; b.r(a-2,y0-3,w+4,4,DK); b.r(a-1,y0-2,w+2,3,K_[1]); b.r(a-1,y0-2,w+2,1,K_[0]); b.r(a+w-2,y0-2,3,3,K_[2]); b.r(a-2,y1-4,w+4,5,DK); b.r(a-1,y1-3,w+2,3,MA[1]); b.r(a-1,y1-3,w+2,1,MA[0]); b.r(a+w-2,y1-3,3,3,MA[2])
SCHMUCK=['moos','holz','kristall','sand','glut','moor','eis','gold']
def bogenfenster(b,x,y,w=11,h=17,f=None):
    """hohes Rundbogenfenster, x = Mitte"""
    Y,X=np.mgrid[0:b.h,0:b.w]; q=w/2; bo=lambda e: ((np.abs(X-x+.5)<=q+e)&(Y>=y+q)&(Y<y+h+e))|(np.hypot(X-x+.5,Y-(y+q))<=q+e); b.a[bo(2.4)]=(*DK,255); b.a[bo(1.5)]=(*GD[2],255); b.a[bo(1.5)&(X<x-1)]=(*GD[1],255); m=bo(0); f=f or [LI[0],LI[1],LI[2]]; b.a[m]=(*f[1],255); b.a[m&(Y<y+h*.45)]=(*f[0],255); b.a[m&(Y>y+h*.78)]=(*f[2],255); b.a[m&(X==x-1)]=(*GD[3],255); b.a[m&((Y-y)%6==5)]=(*GD[3],255); b.r(int(x-q-3),y+h+1,w+6,3,MA[0]); b.r(int(x-q-3),y+h+3,w+6,1,MA[2])
def marmorwand(b,x,y,w,h,seed=1):
    r=np.random.default_rng(seed); b.r(x,y,w,h,MA[2]); yy=y; k=0
    while yy<y+h:
        hh=min(8,y+h-yy); xx=x-(k%2)*9
        while xx<x+w:
            d=18; a,e=max(xx,x),min(xx+d-1,x+w); t=r.random(); c=MA[1] if t<.7 else mix(MA[1],MA[0],.6) if t<.88 else mix(MA[1],MA[2],.4)
            if e>a and hh>1: b.r(a,yy,e-a,hh-1,c); b.r(a,yy,e-a,1,MA[0])
            xx+=d
        yy+=8; k+=1
def goldtuer(b,tx,g,w=20,h=30,f=VI):
    Y,X=np.mgrid[0:b.h,0:b.w]; q=w/2; bo=lambda e: (((np.abs(X-tx+.5)<=q+e)&(Y>=g-h+q))|(np.hypot(X-tx+.5,Y-(g-h+q))<=q+e))&(Y<=g)
    b.a[bo(4)]=(*DK,255); b.a[bo(3)]=(*GD[1],255); b.a[bo(3)&(X<tx-4)]=(*GD[0],255); b.a[bo(3)&(X>tx+q-1)]=(*GD[2],255); b.a[bo(1)]=(*DK,255); m=bo(0); b.a[m]=(*f[1],255); b.a[m&(X<tx-q*.55)]=(*mix(f[1],f[0],.5),255); b.a[m&(X>tx+q*.55)]=(*f[2],255); b.a[m&((X==tx-1)|(X==tx))]=(*DK,255); [b.a.__setitem__(m&(Y==y)&(np.abs(X-tx+.5)<q-1),(*f[2],255)) for y in (g-6,g-15,g-24)]; b.r(tx-4,g-h//2+1,2,3,GD[0]); b.r(tx+2,g-h//2+1,2,3,GD[1])
def marmorhaus(breit=88,schild=False,seed=1,tuer_=0,fenster=(-30,30),hoehe=104,dach=VI,turm=None):
    """weisses Haus mit violettem Ziegeldach, zwei Saeulen am Eingang"""
    W=breit+20; b=Bild(W,hoehe); cx=W//2; g=hoehe-2; h=breit//2; wy=g-40; Y,X=np.mgrid[0:hoehe,0:W]
    if turm is not None: tx_=cx+turm; b.r(tx_-9,14,18,50,DK); marmorwand(b,tx_-8,15,16,50,seed+3); b.r(tx_+4,15,4,50,MA[2]); bogenfenster(b,tx_,24,6,11); m=(np.abs(X-tx_+.5)<=(Y-0)*.78+1)&(Y>=1)&(Y<15); ziegel(b,m,1,dach,seed+5,lambda y: tx_+3); b.r(tx_-1,0,2,3,GD[0])
    m=np.zeros((hoehe,W),bool); o=wy-36
    for y in range(o,wy+4): q=(y-o)/(wy+3-o); hw=h-20+24*q**.85; m[y,int(cx-hw):int(cx+hw)]=True
    ziegel(b,m,o,dach,seed,lambda y: cx+h*.46+(y-o)*.35); b.r(cx-h+19,o-3,breit-38,4,GD[1]); b.r(cx-h+19,o-3,breit-38,1,GD[0]); b.r(cx-h+19,o,breit-38,1,GD[3]); [b.r(x-1,o-7,3,5,GD[1]) or b.p(x,o-8,GD[0]) for x in (cx-h+20,cx+h-21)]
    b.r(cx-h+5,wy+4,breit-10,g-wy-3,DK); marmorwand(b,cx-h+6,wy+5,breit-12,g-wy-5,seed+7); b.r(cx+h-16,wy+5,10,g-wy-5,mix(MA[2],MA[1],.35)); b.r(cx-h-2,wy+2,breit+4,5,DK); b.r(cx-h-1,wy+3,breit+2,3,MA[0]); b.r(cx-h-1,wy+5,breit+2,1,GD[2]); b.r(cx-h+3,g-5,breit-6,6,MA[2]); b.r(cx-h+3,g-5,breit-6,1,MA[0])
    for dx in fenster: bogenfenster(b,cx+dx,wy+11,11,17); b.r(cx+dx-8,wy+31,16,4,ZY[1]); [b.r(cx+dx-7+i*4,wy+30,2,2,(VI[0],GD[1],MA[0],VI[1])[i]) for i in range(4)]
    tx=cx+tuer_; goldtuer(b,tx,g,18,29); [saeule(b,tx+s*16,wy+10,g,MA,7) for s in (-1,1)]; b.r(tx-22,wy+5,44,3,DK); b.r(tx-21,wy+5,42,2,MA[0])
    b.r(tx-14,g-1,28,3,MA[2]); b.r(tx-14,g-1,28,1,MA[0])
    if schild: b.r(tx-11,wy-10,22,16,DK); b.r(tx-10,wy-9,20,14,GD[1]); b.r(tx-9,wy-8,18,12,hx('#fff6e0')); herz(b,tx-3,wy-6)
    b.kontur(DK); return b.a,tx
def lorbeer(b,cx,cy,r_=11,f=GD):
    """Lorbeerkranz aus Gold"""
    for s in (-1,1):
        for i in range(7): a=np.pi/2+s*(.35+i*.36); x,y=cx+np.cos(a)*r_,cy+np.sin(a)*r_; b.r(int(round(x))-1,int(round(y))-1,3,2,f[1]); b.p(int(round(x))-1,int(round(y))-1,f[0]); b.p(int(round(x+np.cos(a)*2)),int(round(y+np.sin(a)*2)),f[2])
def ligahalle():
    """Tempel der Liga. Acht Saeulen, jede aus dem Stein einer Region. Rueckgabe Bild und Tuerspalte (Mitte)"""
    W,H=178,146; b=Bild(W,H); g=H-2; cx=W//2; Y,X=np.mgrid[0:H,0:W]
    q=np.hypot(X-cx+.5,(Y-(g-94))*1.02); m=(q<=34)&(Y<=g-94); b.a[m]=(*GD[1],255); l=-(X-cx)/34*.8-(Y-(g-112))/34*.6; b.a[m&(l>.42)]=(*GD[0],255); b.a[m&(l<-.12)]=(*GD[2],255); b.a[m&(l<-.52)]=(*GD[3],255)
    for i in range(-3,4): xs=cx+34*np.sin(i*.42)*np.sqrt(np.clip(1-((Y-(g-94))/34.)**2,0,1)); b.a[m&(np.abs(X-xs)<.7)]=(*mix(GD[2],GD[3],.5),255)
    b.r(cx-37,g-95,74,12,DK); b.r(cx-36,g-94,72,10,MA[1]); b.r(cx-36,g-94,72,2,MA[0]); b.r(cx+20,g-94,16,10,MA[2]); [b.r(x,g-91,4,6,LI[1]) or b.r(x,g-91,4,2,LI[0]) for x in range(cx-32,cx+30,9)]
    b.r(cx-2,g-138,5,10,DK); b.r(cx-1,g-137,3,10,GD[1]); b.r(cx-1,g-137,1,10,GD[0]); b.r(cx-4,g-129,9,3,GD[2])
    b.r(cx-74,g-62,148,56,DK); marmorwand(b,cx-73,g-61,146,55,5); b.a[(np.abs(X-cx)<74)&(Y>g-61)&(Y<g-54)&(b.a[...,3]>0)]=(*MA[3],255); m=(np.abs(X-cx)<74)&(Y>=g-54)&(Y<g-46)&((X+Y)%2==0); b.a[m]=(*MA[3],255)      # Schatten unter dem Gebaelk
    for i,(w_,y) in enumerate(((160,g-8),(168,g-5),(176,g-2))): b.r(cx-w_//2,y,w_,4,MA[2]); b.r(cx-w_//2,y,w_,2,MA[0]); b.r(cx-w_//2,y+3,w_,1,MA[3])
    goldtuer(b,cx,g-8,28,42); krone(b,cx-5,g-46)
    for i,dx in enumerate((-68,-54,-40,-26,26,40,54,68)): saeule(b,cx+dx,g-58,g-7,REG[i],10,True,SCHMUCK[i])
    b.r(cx-79,g-72,158,12,DK); b.r(cx-78,g-71,156,10,MA[1]); b.r(cx-78,g-71,156,2,MA[0]); b.r(cx-78,g-63,156,2,GD[2]); b.r(cx-78,g-63,156,1,GD[1]); b.r(cx+44,g-69,34,6,mix(MA[1],MA[2],.5))
    for i,dx in enumerate((-68,-54,-40,-26,26,40,54,68)): x=cx+dx; b.r(x-3,g-69,6,5,DK); b.r(x-2,g-68,4,3,FAHNE[i]); b.p(x-2,g-68,(255,255,255))
    lorbeer_=[(cx-14,'E'),(cx-7,'I')]; m=(Y>=g-104)&(Y<g-72)&(np.abs(X-cx+.5)<=(Y-(g-104))*2.55+2); r1=m&(np.abs(X-cx+.5)>(Y-(g-104))*2.55-8); m2=m&~r1&(Y<g-76); b.a[m]=(*MA[1],255); b.a[r1&(X<cx)]=(*MA[0],255); b.a[r1&(X>=cx)]=(*MA[2],255); b.a[m2]=(*VI[2],255); b.a[m2&(Y<g-88)]=(*VI[3],255); b.a[m&(Y>=g-76)]=(*MA[0],255); b.a[m&(Y==g-74)]=(*GD[2],255)
    e=m&(np.abs(np.abs(X-cx+.5)-(Y-(g-104))*2.55-1)<1.3); b.a[e]=(*GD[1],255); lorbeer(b,cx,g-84,9); krone(b,cx-5,g-89); [b.r(cx+s*30-1,g-83,3,3,GD[1]) or b.r(cx+s*42-1,g-80,3,2,GD[2]) for s in (-1,1)]
    for s in (-1,1):                                              # Fahnen auf den Ecken
        x=cx+s*74; b.r(x-1,g-104,2,34,DK); b.r(x-1,g-103,1,32,GD[1]); b.r(x-2,g-106,4,3,GD[0]); [b.r(x+1+i,g-101+int(1.5*np.sin(i*.6)),1,12-abs(i-6)//3-(i>9)*3,VI[1] if i%5<3 else VI[0]) for i in range(13)] if s<0 else [b.r(x-14+i,g-101+int(1.5*np.sin(i*.6)),1,12-(i<3)*3,VI[1] if i%5<3 else VI[2]) for i in range(13)]
    b.kontur(DK); return b.a,cx
def siegestor():
    """Tor der Champions, dahinter endet die Reise. Der Weg fuehrt hindurch"""
    W,H=108,47; b=Bild(W,H); g=H-2; cx=54
    for s in (-1,1): x=cx+s*36; b.r(x-13,14,26,g-13,DK); marmorwand(b,x-12,15,24,g-14,3+s); b.r(x+6,15,6,g-14,MA[2]); b.r(x-6,22,12,g-28,DK); b.r(x-5,23,10,g-30,VI[1]); b.r(x-5,23,2,g-30,VI[0]); b.r(x+3,23,2,g-30,VI[2]); b.raster(x-4,28,['..G..G..','G.GGGG.G','GGGGGGGG','GGGGGGgg'],{'G':GD[0],'g':GD[1]}); b.r(x-14,g-3,28,4,MA[1]); b.r(x-14,g-3,28,1,MA[0])
    b.r(cx-52,3,104,13,DK); b.r(cx-51,4,102,11,MA[1]); b.r(cx-51,4,102,2,MA[0]); b.r(cx-51,13,102,2,GD[2]); b.r(cx-51,13,102,1,GD[1]); [b.r(cx-46+i*13,7,5,4,DK) or b.r(cx-45+i*13,8,3,2,c) for i,c in enumerate(FAHNE)]; lorbeer(b,cx,9,8); krone(b,cx-5,5); b.kontur(DK); return b.a
def goldgitter(zu=True):
    """Ausgang im Norden: zwei Marmorpfosten, geschlossen mit goldenem Gitter"""
    b=Bild(56,30); g=28
    if zu:
        for x in range(8,49,5): b.r(x,6 if (x//5)%2 else 4,2,g-5,GD[1]); b.r(x+1,6 if (x//5)%2 else 4,1,g-5,GD[2]); b.p(x,3 if (x//5)%2==0 else 5,GD[0])
        for y in (9,20): b.r(6,y,44,3,GD[1]); b.r(6,y,44,1,GD[0]); b.r(6,y+2,44,1,GD[3])
        b.r(23,11,10,10,DK); b.r(24,12,8,8,VI[1]); b.r(24,12,8,1,VI[0]); b.r(27,14,2,4,GD[0])
    for x in (0,48): b.r(x,6,8,g-6,MA[1]); b.r(x,6,2,g-6,MA[0]); b.r(x+6,6,2,g-6,MA[2]); b.r(x-0,3,8,3,GD[1]); b.r(x,3,8,1,GD[0]); b.r(x+3,0,2,3,GD[1])
    b.kontur(DK); return b.a
def flammenpokal():
    """goldene Schale mit weisser Flamme"""
    b=Bild(24,40); g=38; b.r(5,g-5,14,5,MA[1]); b.r(5,g-5,14,1,MA[0]); b.r(9,g-15,6,10,MA[1]); b.r(9,g-15,2,10,MA[0]); b.r(13,g-15,2,10,MA[2]); b.r(3,g-21,18,4,GD[1]); b.r(3,g-21,18,1,GD[0]); b.r(5,g-17,14,2,GD[2]); b.raster(6,g-34,['.....a......','....aa..a...','.a..aba.aa..','.aa.abbaba..','.abaabbbba..','.abbbccbba..','aabbccccbba.','abbcccccbba.','abbcccccbba.','.abbcccbba..','..abbbbba...','...aaaa.....','....aa......'],{'a':hx('#ffb84a'),'b':hx('#ffe89a'),'c':(255,255,255)}); b.kontur(DK); return b.a
def rosenurne():
    """Marmorschale mit Rosen"""
    b=Bild(26,26); g=24; b.r(8,g-3,10,3,MA[1]); b.r(8,g-3,10,1,MA[0]); b.r(11,g-6,4,3,MA[2]); [b.r(5+i,g-13+i,16-2*i,1,MA[1]) or b.r(5+i,g-13+i,3,1,MA[0]) or b.r(18-i,g-13+i,3,1,MA[2]) for i in range(7)]; b.r(4,g-15,18,3,GD[1]); b.r(4,g-15,18,1,GD[0]); r=np.random.default_rng(4); Y,X=np.mgrid[0:26,0:26]; q=((X-12.5)/9.4)**2+((Y-7.5)/5)**2; b.a[(q<=1)&(Y<g-14)]=(*ZY[2],255); b.a[(q<=1)&(X+Y<17)&(Y<g-14)]=(*ZY[3],255)
    for x,y in ((6,6),(11,3),(16,5),(9,7),(14,8),(19,7),(12,6)): c=[VI,GD,MA][int(r.integers(3))]; b.r(x-1,y-1,3,3,c[1]); b.p(x-1,y-1,c[0]); b.p(x+1,y+1,c[2])
    b.kontur(DK); return b.a
def ehrentafel():
    """Aldos Tafel mit den Namen der Champions. Viel Platz ist noch frei"""
    b=Bild(46,58); g=56; b.r(4,g-6,38,6,MA[1]); b.r(4,g-6,38,1,MA[0]); b.r(7,12,32,g-17,DK); b.r(8,13,30,g-19,MA[1]); b.r(8,13,2,g-19,MA[0]); b.r(35,13,3,g-19,MA[2]); b.r(5,8,36,5,GD[1]); b.r(5,8,36,1,GD[0]); b.r(5,12,36,1,GD[3]); krone(b,18,1); [b.r(13,18+i*5,w,2,GD[2]) for i,w in enumerate((20,16,18))]; [b.r(13,33+i*5,20,1,mix(MA[2],MA[1],.4)) for i in range(3)]; b.kontur(DK); return b.a
def buchsaeule(i=0):
    """Wegweiser zum Archiv: aufgeschlagenes Buch aus Stein"""
    b=Bild(24,38); g=36; saeule(b,12,16,g,MA,9); b.r(2,8,20,7,DK); b.r(3,9,9,5,MA[0]); b.r(12,9,9,5,MA[1]); b.r(11,8,2,6,GD[2]); [b.r(5,y,5,1,MA[3]) or b.r(14,y,5,1,MA[3]) for y in (10,12)]; b.r(3,14,18,1,GD[1]); b.kontur(DK); return b.a
def becken(z,O,x0,y0,x1,y1,seed=1):
    """rechteckiges Wasserbecken mit Seerosen, in der Mitte steigt eine kleine Fontaene"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; k=rausch(B,H,9,seed); r=np.random.default_rng(seed); v=LIGA['wasser']; m=lambda e: (X>=x0+e)&(X<x1-e)&(Y>=y0+e)&(Y<y1-e); z[(X>=x0+2)&(X<x1+3)&(Y>=y0+2)&(Y<y1+4),:3]=(z[(X>=x0+2)&(X<x1+3)&(Y>=y0+2)&(Y<y1+4),:3]*.80).astype(np.uint8); z[m(0),:3]=DK; z[m(1),:3]=MA[1]; z[m(1)&(Y<y0+3),:3]=MA[0]; z[m(1)&(X<x0+3),:3]=MA[0]; z[m(1)&(Y>y1-5),:3]=MA[2]; z[m(4),:3]=GD[2]; z[m(5),:3]=v[2]; w=m(5); z[w&(k>.52),:3]=v[1]; z[w&(Y<y0+9),:3]=mix(v[2],DK,.28)
    for _ in range(int((x1-x0)*(y1-y0)/150)): x,y=int(r.integers(x0+7,x1-12)),int(r.integers(y0+11,y1-8)); z[y,x:x+5,:3]=v[3]; z[y,x+1:x+3,:3]=v[4]
    for x,y in ((x0+11,y1-13),(x1-14,y0+15)): z[y:y+4,x-4:x+4,:3]=ZY[2]; z[y,x-3:x+3,:3]=ZY[3]; z[y+4,x-3:x+3,:3]=ZY[0]; z[y+1:y+3,x-1:x+1,:3]=(255,255,255); z[y,x,:3]=VI[0]
    b=Bild(20,26); [b.r(9+int(np.sin(j*.9)),4+j,2,1,v[4] if j<9 else v[3]) for j in range(18)]; [b.p(10+int(s*q*7),int(4+q*q*16),v[4] if q<.5 else v[3]) for s in (-1,1) for q in np.linspace(.1,1,18)]; [b.r(5+i*3,21+(i%2),2,1,v[4]) for i in range(4)]; O.append([y1-8,b.a,(x0+x1)//2-10,(y0+y1)//2-20,0,0])
def art(stadt=False):
    def baum_(st,x,y,rand,davor=False): return zypresse(st,x+y,klein=True) if davor else zypresse(st,x+y*3,flach=rand) if (x+y)%2 else goldbaum(st,x*7+y*13,flach=rand)
    def grund(z,rows,weg,wa,seed=1): rasen(z,rows,weg,wa,seed); marmorpflaster(z,boden.pfad,seed)
    return dict(st=LIGA,baum=baum_,busch=lambda st,x,y: hecke(1,16,x+y),fels=lambda st,x,y: flammenpokal(),halme=lavendel,blumen=lambda z,x,y,n: rosenbeet(z,x,y,n),grund=grund,teich=False,gerade=True,huegel=bluetenkissen,flanke=lambda ziel: buchsaeule if 'archiv' in ziel else None,bruecke=None,schranke=goldgitter,haus=lambda c: marmorhaus(108,True,3,0,(-38,38),108) if c=='H' else ligahalle())
if __name__=='__main__':
    st=LIGA; W=np.zeros((400,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[goldbaum(st,i) for i in range(2)]+[goldbaum(st,1,True),zypresse(st,0),zypresse(st,1),zypresse(st,1,True),zypresse(st,1,klein=True),hecke(2),flammenpokal(),buchsaeule(),ehrentafel(),goldgitter(),siegestor()]+[steinbild(n,40,MA,schnee=False) for n in ('blattmonarch','aquatlas','zapptitan','flamgeddon','spuktyrann','brockoloss')]+[marmorhaus()[0],marmorhaus(108,True,3,0,(-38,38),108)[0],ligahalle()[0]]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
