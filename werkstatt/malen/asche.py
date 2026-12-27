"""Aschekrater: Ascheort als Schmiedestadt am Lavakanal. Basaltsaeulen, Glutahorn, Obsidian, Kupferdaecher mit Schloten, die Kraterhalle im Vulkankegel"""
from dinge import *
from kuestenbau import LI,PAP
from waldbau import lichtschein,rundfenster
from scipy.ndimage import distance_transform_edt,label
from PIL import ImageDraw
ASCHE=dict(gras=[hx(c) for c in ('#c7b6b0','#9c8b8c','#8b7a7e','#675862','#4a3e4b')],weg=[hx(c) for c in ('#ecd2b8','#c9aa8f','#ab8c77','#7a6158')],
    wasser=[None]+[hx(c) for c in ('#ff9a3c','#e8602a','#ffd86a','#fff2b0')],erde=[hx(c) for c in ('#5a4a52','#46394a','#332a3a','#a83a24')],
    baum=[hx(c) for c in ('#4a1f2b','#853030','#c4542f','#f09a45')],stamm=[hx(c) for c in ('#6a5a60','#463a44','#2c242f')],dunkel=hx('#1f1722'),
    fels=[hx(c) for c in ('#a79aa8','#776b7c','#544a5c','#352d3d')],halm=[hx(c) for c in ('#ffcf6a','#c4542f','#5a2a30')],unterhalm=[hx('#5f4f58'),hx('#4a3e4b')])
BAS=[hx(c) for c in ('#a59dad','#7b7285','#5a5265','#3b3446')]; KU=[hx(c) for c in ('#f7b07c','#cf7c4c','#955038','#5f3330')]; PAT=[hx(c) for c in ('#a8dcc4','#69ac98','#437a74')]; GLUT=[hx(c) for c in ('#fff6c0','#ffd35a','#ff9434','#e0502a','#8f2a2a')]
def basalt(st,seed=0,hoch=False):
    """sechseckige Saeulen, die beim Erkalten entstanden sind"""
    W,H=32,48 if hoch else 34; b=Bild(W,H); r=np.random.default_rng(seed); g=H-3; F=st['fels']
    for i,(x,hh) in enumerate(((4,.66),(18,.80),(11,1.),(1,.42),(23,.52),(8,.50),(16,.60),(12,.34))):
        x+=int(r.integers(-1,2)); h=int((g-6)*hh*r.uniform(.88,1.05)); w=8; y=g-h+(i//3)
        b.r(x-1,y-1,w+2,h+2,DK); b.r(x,y,3,h,F[1]); b.r(x+3,y,3,h,F[2]); b.r(x+6,y,2,h,F[3]); b.r(x,y,1,h,F[0]); b.r(x,y,w,3,F[0]); b.r(x+1,y+3,w-2,1,mix(F[0],F[1],.5)); b.r(x+6,y,2,3,F[1])
        for yy in range(y+9,g-2,int(r.integers(9,13))): b.r(x,yy,w,1,F[3])
    b.a[g+1:]=0; b.kontur(DK); return b.a
def glutahorn(st,seed=0,flach=False,klein=False):
    """verkohlter Stamm, das Laub glimmt noch"""
    w,h=(30,27) if klein else (36,31 if flach else 38); b=Bild(w,h); r=np.random.default_rng(seed); s=st['stamm']; g=st['baum']; cx=w/2; g0=h-2; v=(-.10,.06,0,-.05,.10,0)[seed%6]; g=[mix(c,(255,190,90),v) if v>0 else mix(c,(60,16,40),-v) for c in g]
    def ast(x0,y0,x1,y1,d0,d1):
        n=int(max(abs(x1-x0),abs(y1-y0),1))
        for i in range(n+1):
            t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; d=d0+(d1-d0)*t
            for xx in range(int(round(x-d/2)),int(round(x+d/2))+1): b.p(xx,int(round(y)),s[0] if xx<x-d*.2 else s[1] if xx<x+d*.3 else s[2])
    k=h/38; ast(cx,g0,cx,g0-16*k,5,3.4); ast(cx,g0-13*k,cx-9*k,g0-23*k,2.6,1.2); ast(cx,g0-14*k,cx+10*k,g0-22*k,2.6,1.2)
    kk=rausch(w,h,3,seed+3)*.55+rausch(w,h,2,seed+4)*.45; Y,X=np.mgrid[0:h,0:w]; ton=np.full((h,w),-1)
    for x,y,rr in ((-9,14,6.4),(9,13.4,6.4),(0,9,8),(-5,7.6,6),(6,7,6),(0,16,6)):
        x=cx+x*k; y=y*k+(1 if not flach else 0); q=((X-x)/(rr*k*1.12))**2+((Y-y)/(rr*k*.86))**2; m=(q<=1)&(kk>.24); l=-(X-x)/(rr*k)*.45-(Y-y)/(rr*k)*.7+(kk-.5)*1.5; t=np.where(l>.62,3,np.where(l>.10,2,np.where(l>-.45,1,0))); ton[m]=t[m]
    for i in range(4): b.a[ton==i]=(*g[i],255)
    b.kontur(st['dunkel']); return b.a
def obsidian(st,seed=0):
    """schwarzes Vulkanglas mit violetten Kanten"""
    b=Bild(28,28); im=Image.new('RGBA',(28,28)); d=ImageDraw.Draw(im); O_=[hx(c) for c in ('#cfc2f0','#7f6fae','#453a63','#241d38')]; V=[((3,24),(6,11),(10,7),(13,24)),((10,25),(13,4),(18,2),(20,25)),((17,25),(20,12),(25,14),(26,24))]; s=(seed%3)
    for a,e,f,g in (V if s==0 else [tuple((27-x,y) for x,y in P) for P in V] if s==1 else V[1:]+V[:1]):
        d.polygon([a,e,f,g],fill=(*O_[2],255),outline=(*DK,255)); m=((a[0]+g[0])//2,24); d.polygon([a,e,m],fill=(*O_[1],255)); d.line([e,m],fill=(*O_[0],255)); d.line([f,g],fill=(*O_[3],255))
    b.a[:]=np.array(im); F=st['fels']; b.r(3,23,23,3,F[2]); b.r(4,22,20,2,F[1]); b.kontur(DK); return b.a
def schlot(st,seed=0):
    """kleiner Vulkanschlot, aus dem es glimmt und raucht"""
    b=Bild(30,38); F=st['fels']; k=rausch(30,38,3,seed)
    for y in range(17,36):
        br=4+(y-17)*.48
        for x in range(int(14.5-br),int(14.5+br)+1): q=(x-14.5)/br; l=-.8*q+(k[y,x]-.5)*.9; b.p(x,y,F[0] if l>.62 else F[1] if l>.06 else F[2] if l>-.55 else F[3])
    b.r(11,17,8,2,GLUT[2]); b.r(12,17,5,1,GLUT[0]); 
    for i in range(9): x=17+int(np.sin(i*1.1+seed)*2)+i//4; b.p(x if i<6 else x-1,19+i,GLUT[2] if i<6 else GLUT[3])
    b.kontur(DK)
    for x,y,rr in ((14,12,3.4),(17,7,4),(13,3,3)): Y,X=np.mgrid[0:38,0:30]; q=np.hypot(X-x,Y-y); b.a[(q<=rr)&(b.a[...,3]==0)]=(*hx('#cdc3cc'),255); b.a[(q<=rr)&(X+Y>x+y+1)&(Y<16)]=(*hx('#a79ba8'),255)
    return b.a
GLUTGRAS=[['....h......','...hh...h..','h..hb..hh..','hh.bb..hb.h','.hb.bb.b.hh','..b.bb.b.b.','..bdbbdb.b.','...bbbbbbd.','...bbbbbd..','....dbbd...','....ddd....'],['.......h...','..h...hh...','..hh..hb...','h.hb..b..h.','hh.b.bb.hh.','.b.bdb..b..','.bb.bbdbb..','..bbbbbbd..','..dbbbbd...','...dbbd....','....ddd....'],['...h.......','..hh....h..','..hb...hh..','.h.b.h.hb..','.hhb.hhb.h.','..b.bb.b.hh','..bdbbdb.b.','...bbbbbb..','..dbbbbbd..','...dbbbd...','....ddd....']]
def gluthalme(st,x,y,seed=0):
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),GLUTGRAS[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2]})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def lava(z,rows,seed=1,zeichen='L',phase=0):
    """zaehe Lava mit dunklen Schollen, Rand aus erkalteter Kruste. Rueckgabe: Maske"""
    H,B=z.shape[:2]; m=gaussian_filter(np.kron(np.array([[c in zeichen for c in r] for r in rows]).astype(float),np.ones((T,T))),4.,mode='nearest')+(rausch(B,H,8,seed)-.5)*.36>.5
    if not m.any(): return m
    d=distance_transform_edt(np.pad(m,30,mode='edge'))[30:-30,30:-30]; l=distance_transform_edt(~m); F=ASCHE['fels']; n=rausch(B,H,15,seed+1)*.6+rausch(B,H,6,seed+2)*.4; a=rausch(B,H,5,seed+5)
    k=(~m)&(l<=3.2+a*3); z[k,:3]=F[2]; z[k&(a>.6),:3]=F[1]; z[(~m)&(l<=1.4),:3]=F[3]; s=(~m)&(l<=9)&~k&((np.mgrid[0:H,0:B][0]+np.mgrid[0:H,0:B][1])%2==0); z[s,:3]=(z[s,:3]*.72+np.array(GLUT[2])*.28).astype(np.uint8)
    z[m,:3]=GLUT[3]; q=n+phase; z[m&(n>.42),:3]=GLUT[2]; z[m&(n>.58),:3]=GLUT[1]; z[m&(n>.70),:3]=GLUT[0]; z[m&(d<=2),:3]=GLUT[4]; z[m&(d>2)&(d<=3.4),:3]=GLUT[1]
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed+9); P=np.array([(r.uniform(0,B),r.uniform(0,H)) for _ in range(B*H//330)]); Y,X=np.mgrid[0:H,0:B]; w=(a-.5)*5; e,i=cKDTree(P).query(np.stack([(X+w).ravel(),(Y+w).ravel()],1),k=2); e=e.reshape(H,B,2); i=i[:,0].reshape(H,B)
    sch=m&(d>4)&((e[...,1]-e[...,0])>3.4)&(((i*7919)%10)<4); z[sch,:3]=hx('#5a2a30'); z[sch&~np.roll(sch,1,0),:3]=hx('#9a4236'); z[sch&~np.roll(sch,-1,0),:3]=hx('#351c28'); z[sch&(a>.66),:3]=hx('#743230')
    return m
def aschenboden(z,rows,weg,wa,seed=1):
    """Aschewehen, Risse mit Glut, Kohlestuecke, helle Schlacke auf dem Weg"""
    H,B=weg.shape; r=np.random.default_rng(seed); g=ASCHE['gras']; p=ASCHE['weg']; gr=~weg; n=rausch(B,H,20,seed+2)*.6+rausch(B,H,7,seed+3)*.4; Y,X=np.mgrid[0:H,0:B]
    m=gr&(np.abs((Y+n*34)%17-6)<.7)&(n>.52); z[m,:3]=mix(g[0],g[1],.62)
    for _ in range(int(B*H/5200)):                              # Glutrisse
        x,y=int(r.integers(10,B-24)),int(r.integers(10,H-12)); a=r.uniform(-.6,.6); L=int(r.integers(9,20))
        if not gr[max(0,y-8):y+9,x:x+L].all(): continue
        for i in range(L): yy=int(round(y+np.sin(i*.8)*1.6+i*a)); 
        for i in range(L):
            yy=int(round(y+np.sin(i*.8)*1.6+i*a)); 
            if 1<yy<H-2: z[yy-1,x+i,:3]=g[4]; z[yy+1,x+i,:3]=g[4]; z[yy,x+i,:3]=GLUT[2] if i%5 else GLUT[1]
    for _ in range(int(B*H/900)):
        x,y=int(r.integers(3,B-5)),int(r.integers(3,H-4)); 
        if gr[y,x]: z[y,x:x+2,:3]=g[4]; z[y+1,x:x+2,:3]=mix(g[4],DK,.4); z[y-1,x,:3]=g[0]
        elif r.random()<.5: z[y,x:x+2,:3]=p[2]; z[y+1,x:x+2,:3]=p[3]
def basaltpflaster(z,maske,seed=3):
    """sechseckige Saeulenkoepfe als Pflaster"""
    H,B=maske.shape; r=np.random.default_rng(seed); p=ASCHE['weg']; z[maske,:3]=mix(p[2],p[3],.5); w=12; h=10
    for j,y in enumerate(range(-h,H+h,h)):
        for x in range(-w+(j%2)*(w//2),B+w,w):
            t=r.random(); c=p[1] if t<.55 else mix(p[1],p[0],.5) if t<.78 else mix(p[1],p[2],.5)
            for yy in range(h+2):
                e=max(0,3-yy,yy-(h-2)); 
                for xx in range(e,w-1-e):
                    a,b_=y+yy,x+xx
                    if 0<=a<H and 0<=b_<B and maske[a,b_]: z[a,b_,:3]=mix(c,p[0],.6) if yy<=1 else mix(c,p[2],.5) if yy>=h else c
def steinbruecke(z,x0,y0,bt,h=T):
    """Bogenbruecke aus Basalt ueber den Lavakanal"""
    a,e=x0,x0+bt; o,u=y0-5,y0+h+5; r=np.random.default_rng(3); z[u:u+5,a:e,:3]=(z[u:u+5,a:e,:3]*.6).astype(np.uint8); p=ASCHE['weg']
    for y in range(o,u,6): 
        x=a+6-(y//6%2)*4
        while x<e-6: w=int(r.integers(7,11)); c=p[1] if r.random()<.6 else mix(p[1],p[2],.4); z[y:y+5,max(x,a+6):min(x+w-1,e-6),:3]=c; z[y,max(x,a+6):min(x+w-1,e-6),:3]=p[0]; z[y+5,a+6:e-6,:3]=p[3]; z[y:y+6,min(x+w-1,e-6),:3]=p[3]; x+=w
    for x in (a,e-6): 
        z[o-3:u+2,x:x+6,:3]=BAS[1]; z[o-3:u+2,x:x+2,:3]=BAS[0]; z[o-3:u+2,x+5,:3]=BAS[3]; z[o-3:u+2,x-1,:3]=DK; z[o-3:u+2,x+6,:3]=DK
        for y in range(o-3,u+2,8): z[y,x:x+6,:3]=BAS[3]
# ============================ Bauten ============================
def quader(b,x,y,w,h,seed=1,f=BAS):
    r=np.random.default_rng(seed); b.r(x,y,w,h,f[3]); yy=y; k=0
    while yy<y+h:
        hh=min(6,y+h-yy); xx=x-(k%2)*7
        while xx<x+w:
            d=int(r.integers(9,14)); a,e=max(xx,x),min(xx+d-1,x+w); t=r.random(); c=f[1] if t<.55 else mix(f[1],f[2],.55) if t<.88 else mix(f[1],f[0],.4)
            if e>a and hh>1: b.r(a,yy,e-a,hh-1,c); b.r(a,yy,e-a,1,mix(c,f[0],.6)); b.r(e-1,yy,1,hh-1,mix(c,f[3],.4))
            xx+=d
        yy+=6; k+=1
def kupferdach(b,m,y0,seed=1):
    """genietete Kupferplatten, stellenweise gruen angelaufen"""
    n=rausch(b.w,b.h,9,seed)*.65+rausch(b.w,b.h,4,seed+1)*.35; xs=np.nonzero(m.any(0))[0]; mx=(xs.min()+xs.max())/2; hw=max(1,(xs.max()-xs.min())/2)
    for y,x in np.argwhere(m):
        k=(y-y0)//9; v=(k%2)*7; u=(x+v)%14; q=(y-y0)%9; d=(x-mx)/hw; F=PAT if n[y,x]>.66 else KU; t=0 if q==0 or u==1 else 1; c=F[t]
        if q==8 or u==0: c=KU[3]
        elif d>.55: c=mix(F[min(t+1,2)],F[2],.5)
        elif d<-.70 and t: c=mix(F[1],F[0],.4)
        if (u,q) in((3,2),(11,2)): c=KU[3]
        b.p(x,y,c)
def ofenfenster(b,x,y,w=12,h=13):
    b.r(x-1,y-1,w+2,h+2,DK); b.r(x,y,w,h,KU[2]); b.r(x+1,y+1,w-2,h-2,GLUT[2]); b.r(x+1,y+1,w-2,4,GLUT[1]); b.r(x+2,y+1,w-4,2,GLUT[0]); [b.r(x+i,y,1,h,KU[3]) for i in range(3,w-1,4)]; b.r(x,y+h//2,w,1,KU[3])
def esse(b,x,y,h,w=13):
    """Schlot mit Glutrand"""
    quader(b,x,y,w,h,x); b.r(x-2,y-3,w+4,5,DK); b.r(x-1,y-2,w+2,3,KU[1]); b.r(x-1,y-2,w+2,1,KU[0]); b.r(x+2,y-3,w-4,2,GLUT[2]); b.r(x+4,y-3,w-8,1,GLUT[0]); b.r(x+w-3,y+2,3,h-2,BAS[3])
def eisentuer(b,x,g,w=20,h=28,f=None):
    f=f or [hx(c) for c in ('#8a93a6','#5f687c','#3e4558')]; Y,X=np.mgrid[0:b.h,0:b.w]
    def bo(e): return ((np.abs(X-x+.5)<=w/2+e)&(Y>=g-h+w/2)&(Y<=g))|((np.hypot(X-x+.5,Y-(g-h+w/2))<=w/2+e)&(Y<=g))
    b.a[bo(3)]=(*DK,255); b.a[bo(2)]=(*BAS[0],255); m=bo(0); b.a[bo(.8)]=(*DK,255); b.a[m]=(*f[1],255); b.a[m&(X<x-w/4)]=(*f[0],255); b.a[m&(X>x+w/4)]=(*f[2],255); [b.r(int(x-w/2),y,w,2,KU[1]) or b.r(int(x-w/2),y,w,1,KU[0]) for y in (g-h//2-2,g-5)]; b.r(x+w//2-5,g-h//2+4,2,3,GOLD[0]); b.r(x-w//2-4,g,w+8,2,STEIN[2])
def schmiedehaus(breit=88,schild=False,seed=1,tuer_=0,fenster=(-28,28),schlote=((.55,30),),hoehe=100):
    """Basalthaus mit gewoelbtem Kupferdach und Schlot"""
    W=breit+18; b=Bild(W,hoehe); cx=W//2; g=hoehe-2; wy=g-34; h=breit//2
    for q,l in schlote: esse(b,int(cx+q*h)-6,wy-l-26,l+36)
    quader(b,cx-h+3,wy,2*h-6,34,seed); [b.r(x,wy,4,34,BAS[0]) for x in (cx-h+3,)]; b.r(cx+h-7,wy,4,34,BAS[3]); b.r(cx-h+1,g-5,2*h-2,6,BAS[2]); b.r(cx-h+1,g-5,2*h-2,1,BAS[0])
    Y,X=np.mgrid[0:hoehe,0:W]; q=np.clip((Y-(wy-36))/40,0,1); m=(Y>=wy-36)&(Y<=wy+4)&(np.abs(X-cx+.5)<=(h+5)*(.42+.58*np.sin(q*np.pi/2)**.9)); kupferdach(b,m,wy-36,seed+3); b.r(cx-h-4,wy+3,2*h+8,3,KU[1]); b.r(cx-h-4,wy+3,2*h+8,1,KU[0]); b.r(cx-h-4,wy+5,2*h+8,1,KU[3]); b.r(int(cx-(h+5)*.42),wy-38,int((h+5)*.84),3,KU[1]); b.r(int(cx-(h+5)*.42),wy-38,int((h+5)*.84),1,KU[0])
    for dx in fenster: ofenfenster(b,cx+dx-6,g-27)
    eisentuer(b,cx+tuer_,g); 
    if schild: x=cx+tuer_; b.r(x-11,wy-14,22,16,DK); b.r(x-10,wy-13,20,14,KU[1]); b.r(x-9,wy-12,18,12,hx('#fff6e0')); herz(b,x-3,wy-10)
    for x in (cx+tuer_-19,cx+tuer_+16): b.r(x-1,g-25,5,8,DK); b.r(x,g-24,3,6,GLUT[2]); b.r(x,g-24,3,2,GLUT[0])
    b.kontur(DK)
    for q,l in schlote:                                          # Rauch, ohne Umriss
        x,y=int(cx+q*h),wy-l-32
        for dx,dy,rr in ((0,0,4),(4,-6,5),(1,-12,4)): q2=np.hypot(X-x-dx,Y-y-dy); k=(q2<=rr)&(b.a[...,3]==0); b.a[k]=(*hx('#cbbfca'),255); b.a[k&(X+Y>x+y+dx+dy+2)]=(*hx('#a698a6'),255)
    return b.a,cx+tuer_
def kraterhalle():
    """die Halle liegt in einem kleinen Vulkan. Rueckgabe Bild und Tuerspalte"""
    W,H=172,140; b=Bild(W,H); g=H-2; tx=57; cx=84; F=BAS; k=rausch(W,H,9,3)*.55+rausch(W,H,4,4)*.45; ka=rausch(W,2,7,5)[0]
    for y in range(20,g+1):
        q=(y-20)/(g-20); br=20+56*q**1.25+3*np.sin(y*.32)
        for x in range(max(0,int(cx-br)),min(W,int(cx+br)+1)):
            d=(x-cx)/br; l=-.80*d-.10+(k[y,x]-.5)*1.15+.16*np.sin((x+y*.35)*.42); 
            if y<20+ka[x]*9: continue
            b.p(x,y,F[0] if l>.62 else F[1] if l>.04 else F[2] if l>-.52 else F[3])
    Y,X=np.mgrid[0:H,0:W]; q=((X-cx)/17)**2+((Y-27)/6)**2; b.a[(q<=1)]=(*GLUT[2],255); b.a[(q<=.55)]=(*GLUT[0],255); b.a[(q<=1)&(Y<24)]=(*GLUT[4],255)
    for x0,s,l in ((94,1,62),(74,-1,44),(104,1,40)):              # Lavastroeme
        x=x0
        for i in range(l): y=29+i; x=x0+s*(i*.42)+np.sin(i*.35)*2; w=3 if i<l-6 else 2; b.r(int(x),y,w,1,GLUT[1]); b.p(int(x),y,GLUT[0]); b.p(int(x)-1,y,GLUT[3]); b.p(int(x)+w,y,GLUT[3])
    # Portal
    quader(b,tx-26,g-52,52,53,7,[mix(c,DK,.10) for c in BAS]); b.r(tx-28,g-56,56,6,DK); b.r(tx-27,g-55,54,4,KU[1]); b.r(tx-27,g-55,54,1,KU[0]); 
    for x in (tx-26,tx+18): b.r(x,g-50,8,51,BAS[1]); b.r(x,g-50,2,51,BAS[0]); b.r(x+7,g-50,1,51,BAS[3]); b.r(x-1,g-51,10,4,KU[1]); b.r(x-1,g-4,10,5,KU[2])
    def bo(e): return ((np.abs(X-tx+.5)<=14+e)&(Y>=g-24)&(Y<=g))|((np.hypot(X-tx+.5,Y-(g-24))<=14+e)&(Y<=g))
    b.a[bo(3)]=(*DK,255); b.a[bo(2)]=(*KU[1],255); b.a[bo(2)&(X<tx-6)]=(*KU[0],255); b.a[bo(.5)]=(*DK,255); m=bo(-.5); b.a[m]=(*GLUT[4],255); 
    for yy,c in ((0,GLUT[3]),(9,GLUT[2]),(17,GLUT[1])): b.a[m&(Y>g-34+yy+3*np.sin(X*.9+yy))]=(*c,255)
    [b.r(x,g-38,3,38,hx('#3e4558')) or b.r(x,g-38,1,38,hx('#8a93a6')) for x in range(tx-12,tx+12,6)]; b.r(tx-13,g-22,26,3,hx('#5f687c')); b.r(tx-13,g-22,26,1,hx('#8a93a6')); b.a[(Y<g-37)&~bo(3)&(np.abs(X-tx)<=13)&(Y>g-40)]=b.a[(Y<g-37)&~bo(3)&(np.abs(X-tx)<=13)&(Y>g-40)]
    b.r(tx-18,g-1,36,3,STEIN[2]); b.r(tx-18,g-1,36,1,STEIN[1])
    x0=98; b.r(x0-1,g-46,26,2,KU[0]); b.r(x0,g-44,24,28,hx('#8f2f36')); b.r(x0,g-44,3,28,hx('#c94b41')); b.r(x0+21,g-44,3,28,hx('#641f2c'))
    for i in range(12): b.r(x0+i,g-16,1,min(6,i//2+1),hx('#8f2f36')); b.r(x0+23-i,g-16,1,min(6,i//2+1),hx('#641f2c'))
    krone(b,x0+6,g-40); b.raster(x0+7,g-30,['....r.....','...rr.....','...rRr.r..','.r.rRRrr..','.rrRYRRr..','.rRYYYRr..','.rRYWYRr..','..rYWYr...','...rrr....'],{'r':GLUT[2],'R':GLUT[1],'Y':GLUT[0],'W':(255,255,255)}); b.kontur(DK); return b.a,tx
def schmiedeplatz():
    """offene Schmiede: Esse, Amboss und Haengewerkzeug"""
    b=Bild(48,50); quader(b,3,14,22,30,4); b.r(1,10,26,5,DK); b.r(2,11,24,3,KU[1]); b.r(2,11,24,1,KU[0]); b.r(9,2,10,9,BAS[2]); b.r(9,2,3,9,BAS[0]); b.r(7,24,14,12,DK); b.r(8,25,12,10,GLUT[3]); b.r(9,28,10,7,GLUT[2]); b.r(11,30,6,5,GLUT[0]); b.r(3,40,22,5,BAS[2])
    b.raster(28,29,['.aaaaaaaaaaaaaaa','aaAAAAAAAAAAAAbb','.bbAAAAAAAAAbb..','....bAAAAAb.....','.....bAAAb......','.....bAAAb......','....bAAAAAb.....'],{'a':hx('#aab4c6'),'A':hx('#69738a'),'b':hx('#434b60')}); b.r(30,36,13,9,HOLZ[1]); b.r(30,36,13,2,HOLZ[0]); b.r(38,24,2,6,HOLZ[0]); b.r(35,22,8,4,hx('#8a93a6')); b.r(28,28,4,2,GLUT[1]); b.kontur(DK); return b.a
def lore():
    """Foerderwagen mit Erz auf Schienen"""
    b=Bild(46,34); b.r(1,28,44,2,hx('#8a93a6')); [b.r(x,30,4,3,HOLZ[1]) for x in range(3,44,9)]; b.r(6,14,34,12,hx('#69738a')); b.r(6,14,34,2,hx('#aab4c6')); b.r(35,14,5,12,hx('#434b60')); b.r(8,24,30,2,hx('#434b60')); [b.r(x,16,2,2,KU[0]) for x in (9,20,31)]
    for x,y,c in ((9,9,BAS[1]),(16,6,KU[1]),(24,8,BAS[2]),(31,10,KU[2])): b.r(x,y,8,6,c); b.r(x,y,8,2,mix(c,(255,255,255),.3)); b.r(x+6,y,2,6,mix(c,DK,.35))
    for x in (13,33): Y,X=np.mgrid[0:34,0:46]; q=np.hypot(X-x,Y-26); b.a[q<=4]=(*hx('#434b60'),255); b.a[q<=1.4]=(*hx('#aab4c6'),255)
    b.kontur(DK); return b.a
def glutschale():
    """Feuerschale als Strassenlaterne"""
    b=Bild(18,36); b.r(8,15,3,18,hx('#5f687c')); b.r(8,15,1,18,hx('#8a93a6')); b.r(5,32,9,3,hx('#434b60')); b.r(3,11,13,4,KU[1]); b.r(3,11,13,1,KU[0]); b.r(5,15,9,2,KU[2]); b.raster(4,2,['.....a.....','....aa..a..','.a..aba.aa.','.aa.abbaba.','.abaabbbba.','.abbbccbba.','aabbccccbba','abbcccccbba','.abbcccbba.'],{'a':GLUT[3],'b':GLUT[1],'c':GLUT[0]}); b.kontur(DK); return b.a
def rastzelt():
    """Sonnensegel mit Kissen und Tee, der Rastplatz Aschehain"""
    W,H=72,60; b=Bild(W,H); g=H-3; b.r(6,g-7,60,8,hx('#8f3f4a')); b.r(6,g-7,60,1,hx('#c9606a')); [b.r(x,g-6,3,6,GOLD[1]) for x in range(10,64,9)]
    for x,c in ((12,hx('#e0a24a')),(24,hx('#5f97b8')),(50,hx('#e0a24a'))): b.r(x,g-13,10,7,c); b.r(x,g-13,10,2,mix(c,(255,255,255),.35)); b.r(x+8,g-13,2,7,mix(c,DK,.3))
    b.r(36,g-12,12,3,HOLZ[0]); b.r(38,g-9,2,5,HOLZ[2]); b.r(44,g-9,2,5,HOLZ[2]); b.r(39,g-18,6,6,KU[1]); b.r(39,g-18,2,6,KU[0]); b.r(45,g-17,2,2,KU[2]); b.r(41,g-20,2,2,KU[2])
    for x in (5,64): b.r(x,18,3,g-18,HOLZ[1]); b.r(x,18,1,g-18,HOLZ[0])
    for x in range(1,71):
        q=abs(x-35.5)/35; o=int(3+9*q**1.6); u=int(20+3*np.sin(x*.42)); k=(x//7)%2; c=hx('#f4e6cc') if k else hx('#e8803a')
        for y in range(o,u): b.p(x,y,mix(c,(255,255,255),.25) if y<o+2 else mix(c,DK,.18) if y>u-4 or x>54 else c)
    b.kontur(DK); return b.a
def lagerfeuer():
    b=Bild(22,24); b.raster(5,1,['.....a.....','....aa.....','..a.aba.a..','..aabbaaa..','.aabbbbaba.','.abbccbbba.','aabcccccbaa','abbcccccbba','.abbcccbba.'],{'a':GLUT[3],'b':GLUT[1],'c':GLUT[0]}); b.r(3,14,16,3,HOLZ[1]); b.r(5,12,3,7,HOLZ[2]); b.r(14,12,3,7,HOLZ[2]); [b.r(x,18+(i%2),4,3,BAS[1]) or b.r(x,18+(i%2),4,1,BAS[0]) for i,x in enumerate((1,6,11,16))]; b.kontur(DK); return b.a
def kohlehaufen():
    b=Bild(34,24); r=np.random.default_rng(3)
    for _ in range(46): x=int(r.normal(16,6)); y=int(22-abs(r.normal(0,6))*(1-abs(x-16)/17)); c=[hx(q) for q in ('#4a4356','#332d3f','#241f2e')][int(r.integers(3))]; b.r(max(2,min(27,x)),max(4,min(19,y)),4,3,c); b.p(max(2,min(27,x)),max(4,min(19,y)),hx('#8a8198'))
    b.kontur(DK); return b.a
def art(stadt=False):
    """welche Zeichnung male_ort im Aschekrater fuer welches Kartenzeichen nimmt"""
    def baum_(st,x,y,rand,davor=False):
        k=(x*7+y*13)%7; return glutahorn(st,k,klein=True) if davor else basalt(st,x*3+y,hoch=not rand) if k in(1,3,5,6) else glutahorn(st,k,flach=rand)
    def grund(z,rows,weg,wa,seed=1):
        aschenboden(z,rows,weg,wa,seed)
        if stadt: basaltpflaster(z,boden.pfad,seed)
        lava(z,rows,seed,'LK' if stadt else 'L')
    return dict(st=ASCHE,baum=baum_,busch=lambda st,x,y: schlot(st,x),fels=lambda st,x,y: (schlot if (x*5+y*3)%4==0 else obsidian)(st,x+y),halme=gluthalme,blumen=blumen,grund=grund,teich=False,flanke=lambda ziel: (lambda i: amboss_alt() if i else schlot(ASCHE,2)) if 'schmiede' in ziel else None,bruecke=steinbruecke,haus=lambda c: schmiedehaus(108,True,3,0,(-34,34),((-.62,26),(.62,32)),104) if c=='H' else kraterhalle())
def amboss_alt():
    b=Bild(30,28); b.raster(5,5,['.aaaaaaaaaaaaaaa.','aaAAAAAAAAAAAAAbb','.bbAAAAAAAAAAbb..','....bAAAAAAb.....','.....bAAAAb......','.....bAAAAb......','....bAAAAAAb.....'],{'a':hx('#c49a86'),'A':hx('#8a5f52'),'b':hx('#553a3c')}); b.r(8,12,13,11,HOLZ[2]); b.r(8,12,3,11,HOLZ[1]); b.r(4,23,21,2,ASCHE['gras'][3]); b.kontur(DK); return b.a
if __name__=='__main__':
    st=ASCHE; W=np.zeros((330,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[basalt(st,1),basalt(st,2,True),basalt(st,3,True)]+[glutahorn(st,i) for i in range(3)]+[glutahorn(st,1,True),glutahorn(st,2,klein=True),obsidian(st,0),obsidian(st,1),schlot(st),amboss_alt(),glutschale(),kohlehaufen(),lore(),schmiedeplatz(),schmiedehaus()[0],schmiedehaus(108,True,3,0,(-34,34),((-.62,26),(.62,32)),104)[0],kraterhalle()[0]]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
