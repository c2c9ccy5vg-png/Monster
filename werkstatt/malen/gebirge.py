"""Felsenpass: Schnee, verschneite Tannen, Felsnadeln, Bergsee, in den Fels gebaute Haeuser, Wachturm mit Signalfeuer, Steinbilder der Legenden, die Felsenhalle mit zwei Steinriesen"""
import os
from dinge import *
from kuestenbau import LI,PAP
from asche import quader
from waldbau import lichtschein
from scipy.ndimage import distance_transform_edt,gaussian_filter
PASS=dict(gras=[hx(c) for c in ('#ffffff','#e6eef8','#d3e0f0','#a9bfdc','#7b93ba')],weg=[hx(c) for c in ('#cdc6c8','#b1a8ae','#968c96','#6a6274')],
    wasser=[None]+[hx(c) for c in ('#3b82a6','#2a6790','#8fd0de','#f0fbff')],erde=[hx(c) for c in ('#a29ba8','#7e7789','#575265','#2f4f70')],
    baum=[hx(c) for c in ('#1f3b4a','#2f5c5e','#478277','#83b8a2')],stamm=[hx(c) for c in ('#94705c','#6b4e44','#452f33')],dunkel=hx('#1b2340'),
    fels=[hx(c) for c in ('#c6c2d0','#9691a6','#6d6a82','#46445a')],halm=[hx(c) for c in ('#fffaf0','#d3bd92','#9a8464')],unterhalm=[hx('#c3bcb8'),hx('#aca4a6')])
SN=[hx(c) for c in ('#ffffff','#dfeaf6','#b4c9e4','#8ba6cc')]; FE=PASS['fels']; HZ=[hx(c) for c in ('#a87850','#7c5438','#54372c')]; EIS=[hx(c) for c in ('#f4feff','#bfeaf6','#84c6e4','#4f92c4','#2f679c')]
def schneekappe(a,dick=4,seed=0,steil=7,x0=0,x1=None,bis=None):
    """legt Schnee auf alles, was in jeder Spalte zuoberst liegt. Steile Kanten bleiben frei"""
    H,W=a.shape[:2]; n=rausch(W,2,5,seed)[0]; m=a[...,3]>0; top=np.where(m.any(0),m.argmax(0),H)
    for x in range(max(0,x0),min(W,x1 or W)):
        y=top[x]
        if y>=H or (bis is not None and y>bis): continue
        l,r_=top[max(0,x-2)],top[min(W-1,x+2)]
        if abs(int(l)-int(r_))>steil: continue
        d=int(round(dick*(.55+.9*n[x]))); d=max(1,d)
        for j in range(d+1):
            yy=y+1+j
            if yy<H and m[yy,x]: a[yy,x,:3]=SN[2] if j==d else SN[1] if (j==d-1 and d>2) or r_-l>2 else SN[0]
    return a
def facetten(b,m,seed,F=FE,gross=10,hang=None,schnee=.35):
    """gebrochener Fels: jede Flaeche bekommt einen Ton, links hell, rechts dunkel, auf manchen Kanten liegt Schnee"""
    H,W=m.shape; r=np.random.default_rng(seed); ys,xs=np.nonzero(m); n=max(4,int(m.sum()/(gross*gross*1.15))); i=r.permutation(len(ys))[:n]; px,py=xs[i]+r.random(len(i)),ys[i]+r.random(len(i)); Y,X=np.mgrid[0:H,0:W]
    d=np.stack([np.hypot((X-a)*1.25,(Y-c)*.78+(X-a)*.35) for a,c in zip(px,py)]); o=np.argsort(d,0); i1=o[0]; d1=np.take_along_axis(d,o[:1],0)[0]; d2=np.take_along_axis(d,o[1:2],0)[0]
    top=np.where(m.any(0),m.argmax(0),H).astype(float); s=np.array([top[min(W-1,int(a)+5)]-top[max(0,int(a)-5)] for a in px]) if hang is None else np.array([hang(a,c) for a,c in zip(px,py)])
    l=.52-.42*np.tanh(s/7)+r.uniform(-.34,.34,len(px)); t=np.where(l>.80,0,np.where(l>.42,1,np.where(l>.06,2,3)))
    for k in range(4): b.a[m&(t[i1]==k)]=(*F[k],255)
    e=m&(d2-d1<1.15); T_=np.minimum(3,t[i1]+1)
    for k in range(4): b.a[e&(T_==k)]=(*F[k],255)
    ob=m&(np.roll(i1,1,0)!=i1)&(np.roll(m,1,0)); w=r.random(len(px))<schnee; q=ob&w[i1]; b.a[q]=(*SN[0],255); q2=np.roll(q,1,0)&m&~ob; b.a[q2]=(*SN[2],255)
def tanne(st,seed=0,flach=False,klein=False):
    """Tanne mit Schnee auf jeder Etage"""
    w,h=(26,28) if klein else (34,33 if flach else 45); b=Bild(w,h); r=np.random.default_rng(seed); s=st['stamm']; cx=w/2-.5; g0=h-2; g=st['baum']; k=rausch(w,h,3,seed+9); n=3 if flach or klein else 4
    b.r(int(cx-2),g0-7,3,8,s[1]); b.r(int(cx-2),g0-7,1,8,s[0]); b.r(int(cx+1),g0-7,2,8,s[2]); b.r(int(cx-3),g0,7,1,s[2]); top=1+int(r.integers(0,3)); L=g0-5-top; ht=L/(1+(n-1)*.62)
    for i in reversed(range(n)):
        y0=top+i*ht*.62; hw=(6.2+i*3.3)*(w/34)*(1.12 if flach else 1); v=int(r.integers(0,4))
        for x in range(w):
            d=(x-cx)/hw
            if abs(d)>1.04: continue
            u=y0+ht-1-abs(d)*1.6+(0,1.6,2.4,1)[(x+v)%4]; o=y0+abs(d)**1.12*ht*.92
            for y in range(int(round(o)),int(round(u))+1):
                q=(y-y0)/ht; l=-d*.60+.30-q*.55+(k[y%h,x]-.5)*.9; t=3 if l>.62 else 2 if l>.14 else 1 if l>-.36 else 0; c=g[t]
                sn=o+ht*(.40-.22*d)+(k[min(h-1,int(y0)+3),x]-.5)*7
                if y<sn: c=SN[0] if d<.22 else SN[1]
                elif y<sn+1.2: c=SN[2]
                if y>=u-1: c=g[0]
                b.p(x,y,c)
    b.kontur(st['dunkel']); return b.a
def schneefuss(b,g,seed,hoch=3.5):
    """angewehter Schnee am Fuss, damit nichts wie abgeschnitten steht"""
    n=rausch(b.w,2,6,seed+11)[0]; q=b.a[g,:,3]>0
    for x in np.nonzero(q)[0]:
        d=int(1+n[x]*hoch)
        for j in range(d): b.p(x,g-j,SN[2] if j==0 else SN[0] if j==d-1 else SN[1])
def zacke(st,seed=0,flach=False,klein=False):
    """Felsnadel mit Schnee"""
    W,H=(28,27) if klein else (36,34 if flach else 47); b=Bild(W,H); r=np.random.default_rng(seed+40); g=H-2; X=np.arange(W); hoch=np.zeros(W)
    for px,ph,pw in ((.36+r.uniform(-.06,.06),1.,.40),(.72+r.uniform(-.05,.05),.66,.30),(.12,.45,.24)): hoch=np.maximum(hoch,(g-3)*ph*np.clip(1-np.abs(X/W-px)/pw,0,1)**.72)
    hoch=hoch+(rausch(W,2,4,seed+3)[0]-.5)*4; hoch[(X<2)|(X>W-3)]=0; Y=np.mgrid[0:H,0:W][0]; m=(Y>g-hoch[None,:])&(Y<=g)&(hoch[None,:]>4); facetten(b,m,seed+2,gross=8); schneekappe(b.a,5,seed,steil=11); schneefuss(b,g,seed); b.kontur(st['dunkel']); return b.a
def schneefels(st,seed=0): a=fels(st,seed,moos=False); b=Bild(26,24); b.a[2:24]=a; schneekappe(b.a,5,seed+1,steil=9); b.kontur(DK); return b.a
def latsche(st,seed=0):
    """niedriger Busch unter Schnee, mit roten Beeren"""
    a=busch(st,seed); schneekappe(a,5,seed,steil=9); return a
def steinbild(id,h=44,F=FE,sockel=True,schnee=True,moos=0,seed=1,glatt=1.0,FS=None):
    """Statue eines Kryptids, aus dem fertigen Sprite in vier Steintoene uebersetzt"""
    a=np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vorlagen',id+'.png')).convert('RGBA'))[::2,::2].astype(float); q=np.nonzero(a[...,3]); a=a[q[0].min():q[0].max()+1,q[1].min():q[1].max()+1]; w=max(1,int(a.shape[1]*h/a.shape[0]))
    kl=lambda v: np.array(Image.fromarray(v.astype(np.float32)).resize((w,h),Image.BOX)); d=(a[...,3]>0).astype(float); A=kl(d); L_=(a[...,:3]@[.3,.59,.11])*d; L_=gaussian_filter(L_,glatt)/np.maximum(gaussian_filter(d,glatt),.01)*d; L=kl(L_)/np.maximum(A,.01); m=A>.5; e=np.quantile(L[m],[.22,.5,.8]); Y,X=np.mgrid[0:h,0:w]; L=L-(X/w-.5)*26
    S=9 if sockel else 0; W=max(w+8,30 if sockel else 0); b=Bild(W,h+S+3); x0=(W-w)//2; t=np.where(L>e[2],0,np.where(L>e[1],1,np.where(L>e[0],2,3))); T_=b.a[2:2+h,x0:x0+w]
    for i in range(4): T_[m&(t==i)]=(*F[i],255)
    if schnee: schneekappe(b.a,3,seed,steil=5)
    F=FS or F
    if sockel: sw=min(W-6,max(24,int(w*.8))); xs=(W-sw)//2; b.r(xs,h+1,sw,S,F[1]); b.r(xs,h+1,sw,2,F[0]); b.r(xs+sw-4,h+3,4,S-2,F[2]); b.r(xs-2,h+S-2,sw+4,3,F[1]); b.r(xs-2,h+S-2,sw+4,1,F[0]); b.r(xs-2,h+S,sw+4,1,F[3]); [b.r(xs+5+i*5,h+5,3,1,F[3]) for i in range((sw-10)//5)]
    b.kontur(DK); return b.a
GRASN=[['....h......','...hh...h..','h..hb..hh..','hb.bb..hb.h','.hbbb.bb.hh','..bbb.bb.b.','..bdbbdb.b.','.h.bbbbbbd.','.hbbbbbd...','..bdbbbd...','...ddddd...'],['..h.....h..','..hh...hh..','h..b..hhb..','hh.bb.hb..h','.hb.b.bb.hh','.bbbbbbb.b.','..bdbbdb.b.','..bbbbbbbd.','.hbbbbbd...','..bdbbbd...','...ddddd...'],['.....hh....','.h...hb..h.','.hh.hb..hh.','..b.bb..hb.','h.bb.b.bb..','hhb.bbbbb..','.bbbbdbb.h.','..bdbbbbbd.','.hbbbbbd...','..bdbbbd...','...ddddd...']]
def trockengras(st,x,y,seed=0):
    """hohes Wintergras, trocken und hell, mit Schnee auf den Spitzen"""
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),GRASN[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2]})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def granitpflaster(z,maske,seed=3):
    """freigeschaufelte Granitplatten, in den Fugen liegt Schnee"""
    H,B=maske.shape; r=np.random.default_rng(seed); w=PASS['weg']; z[maske,:3]=w[2]
    for i,y in enumerate(range(0,H,8)):
        x=-int(r.integers(0,12))
        while x<B:
            L=int(r.integers(9,18)); t=r.random(); c=w[1] if t<.6 else mix(w[1],w[0],.5) if t<.82 else mix(w[1],w[2],.5); a,e=max(0,x),min(B,x+L-1)
            if e>a:
                for yy in range(y,min(H,y+7)): k=maske[yy,a:e]; z[yy,a:e,:3][k]=mix(c,w[0],.55) if yy==y else mix(c,w[2],.5) if yy==y+6 else c
                if maske[min(H-1,y+3),min(B-1,a)]: z[y+1:min(H,y+6),e-1,:3]=np.where(maske[y+1:min(H,y+6),e-1,None],mix(c,w[2],.4),z[y+1:min(H,y+6),e-1,:3])
            x+=L
    d=distance_transform_edt(np.pad(maske,1,mode='edge'))[1:-1,1:-1]; n=rausch(B,H,6,seed+4)*.6+rausch(B,H,3,seed+5)*.4; m=maske&(d<2+(n-.30)*11); z[m,:3]=PASS['gras'][2]; m2=maske&(d<1+(n-.36)*9); z[m2,:3]=PASS['gras'][1]; k=m&~np.roll(m,-1,0)&maske; z[k,:3]=PASS['gras'][3]
def bergsee(z,wa,seed=1):
    """dunkles Gletscherwasser mit treibenden Schollen, damit niemand den See fuer begehbares Eis haelt"""
    H,B=wa.shape
    if not wa.any(): return
    v=PASS['wasser']; d=distance_transform_edt(np.pad(wa,20,mode='edge'))[20:-20,20:-20]; n=rausch(B,H,12,seed+2)*.6+rausch(B,H,5,seed+3)*.4; z[wa,:3]=v[2]; z[wa&(d+(n-.5)*8<9),:3]=v[1]; k=wa&(d<=2.4+(n-.5)*4); z[k,:3]=EIS[1]; z[k&(n>.5),:3]=EIS[0]; z[wa&(d>2.4+(n-.5)*4)&(d<=3.6+(n-.5)*4),:3]=EIS[3]
    r=np.random.default_rng(seed); P_=np.argwhere(wa&(d>11)); S=[]
    for y,x in r.permutation(P_)[:300]:
        if len(S)>=max(2,int(wa.sum()/1500)) or any(np.hypot(x-a,(y-c)*1.5)<22 for a,c in S): continue
        S.append((x,y)); R=r.uniform(4.5,7.5); Y,X=np.mgrid[0:H,0:B]; a_=np.arctan2(Y-y,X-x); ec=R*(1+.22*np.sign(np.sin(a_*int(r.integers(3,6))+r.random()*6))); q=np.hypot((X-x)*.72,(Y-y)*1.15); m=wa&(q<=ec*.8); z[np.roll(m,2,0)&wa&~m,:3]=EIS[3]; z[m,:3]=EIS[1]; z[m&(X+Y<x+y),:3]=EIS[0]; z[m&~np.roll(m,-1,0),:3]=EIS[2]
    for y in range(4,H-3,9):
        for x in range(0,B-9,17):
            xx=x+int(r.integers(0,9)); f=z[y,xx:xx+7,:3]
            if (d[y,xx:xx+7]>5).all() and all(tuple(q) in (v[1],v[2]) for q in f) and r.random()<.7: z[y,xx:xx+7,:3]=v[3]; z[y,xx+2:xx+4,:3]=v[4]
def schneeboden(z,rows,weg,wa,seed=1):
    H,B=weg.shape; r=np.random.default_rng(seed); g=PASS['gras']; gr=~weg&~wa; n=rausch(B,H,21,seed+2)*.65+rausch(B,H,7,seed+3)*.35
    z[gr,:3]=g[1]; z[gr&(n>.60),:3]=g[0]; z[gr&(n<.40),:3]=g[2]; e=gr&(n<.40)&~np.roll(n<.40,1,0); z[e,:3]=mix(g[2],g[3],.55)
    f=rausch(B,H,23,seed+7)*.7+rausch(B,H,8,seed+8)*.3; dk=distance_transform_edt(gr); m=ohne_flecken(gr&(f>.735)&(dk>8),110); W=PASS['weg']; k=rausch(B,H,4,seed+9)      # blanker Fels, vom Wind freigeweht
    z[m,:3]=W[1]; z[m&(k>.62),:3]=W[0]; z[m&(k<.30),:3]=W[2]; z[m&~np.roll(m,1,0),:3]=W[3]; z[m&~np.roll(m,1,1),:3]=W[2]; q=~m&np.roll(m,1,0)&gr; z[q,:3]=g[0]
    for _ in range(int(B*H/1250)):
        x,y=int(r.integers(5,B-7)),int(r.integers(5,H-7))
        if not gr[y-3:y+5,x-3:x+6].all() or m[y-2:y+4,x-2:x+5].any(): continue
        k=r.random()
        if k<.40: z[y,x:x+5,:3]=g[0]; z[y+1,x+1:x+7,:3]=g[3]                      # Schneewehe
        elif k<.66: c=PASS['halm']; z[y-2:y+1,x,:3]=c[2]; z[y-3:y,x+2,:3]=c[1]; z[y-1:y+1,x+3,:3]=c[2]; z[y+1,x-1:x+5,:3]=g[3]
        elif k<.84: z[y,x:x+2,:3]=W[2]; z[y+1,x:x+3,:3]=W[3]; z[y-1,x:x+2,:3]=g[0]
        else: z[y,x,:3]=(255,255,255); z[y-1,x,:3]=z[y+1,x,:3]=z[y,x-1,:3]=z[y,x+1,:3]=EIS[1]
    bergsee(z,wa,seed)
def schneehuegel(z,x0,y0,n,st,seed=0):
    """Schneewehe, ueber die man hinweggeht"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; g=PASS['gras']; cx,cy=x0+n*T/2,y0+13
    for k_,(dx,dy,rx,ry) in enumerate(((0,0,n*T/2-1,8),(-n*3.5,-3,n*T*.30,6))):
        e=((X-cx-dx)/rx)**2+((Y-cy-dy)/ry)**2; m=e<=1; z[m,:3]=g[0]; z[m&(Y>cy+dy+ry*.15),:3]=g[1]; z[m&(Y>cy+dy+ry*.52),:3]=g[2]; z[(((X-cx-dx)/(rx+1))**2+((Y-cy-dy-1.6)/(ry+.6))**2<=1)&~m&(Y>cy+dy),:3]=g[3]
def holzsteg(z,x0,y0,bt,h=T):
    """Bohlen mit Schnee am Rand"""
    o,u=y0+1,y0+h-1; z[u:u+4,x0:x0+bt,:3]=(z[u:u+4,x0:x0+bt,:3]*.62).astype(np.uint8); r=np.random.default_rng(x0)
    for x in range(x0,x0+bt,5): c=HZ[0] if r.random()<.6 else mix(HZ[0],HZ[1],.4); z[o:u,x:x+4,:3]=c; z[o:u,x,:3]=mix(c,(255,240,210),.3); z[o:u,x+4:x+5,:3]=HZ[2]; z[u-1:u,x:x+5,:3]=HZ[2]
    n=rausch(bt,2,4,x0)[0]
    for i in range(bt): d=1+int(n[i]*4); z[o:o+d,x0+i,:3]=SN[0]; z[o+d,x0+i,:3]=SN[2]; d=int(n[-1-i]*3); z[u-1-d:u-1,x0+i,:3]=SN[1]
# ============================ Bauten ============================
MAU=[hx(c) for c in ('#dcd6da','#b9b2be','#918a9c','#625c72')]; BLAU=[hx(c) for c in ('#7fb0dc','#3f74b4','#2b4f86','#1d3560')]; ROTL=[hx(c) for c in ('#f08a72','#c94a48','#8f2f3e','#5f2030')]
def zapfen(b,x0,x1,y,seed=1,lang=7):
    """Eiszapfen unter einer Dachkante"""
    r=np.random.default_rng(seed); x=x0+1
    while x<x1-1:
        L=int(r.integers(1,lang+1)); 
        for j in range(L): b.p(x,y+j,EIS[0] if j<L*.5 else EIS[1]); (j<L*.55 and b.p(x+1,y+j,EIS[2]))
        x+=int(r.integers(3,6))
def vordach(b,x0,x1,y,dick=8,seed=1):
    """Vordach aus Balken, darauf eine dicke Lage Schnee, darunter Eiszapfen. y = Unterkante des Holzes"""
    n=rausch(b.w,2,9,seed)[0]; b.r(x0,y-4,x1-x0,4,HZ[1]); b.r(x0,y-4,x1-x0,1,HZ[0]); b.r(x0,y-1,x1-x0,1,HZ[2])
    for x in range(x0-1,x1+1):
        rand=min(x-x0+1,x1-x); d=int(min(dick+n[x]*4,2+rand*1.5)); u=int(y-4+n[-1-x]*2.4)
        for yy in range(y-4-d,u+1): b.p(x,yy,SN[2] if yy>=u else SN[1] if yy>u-3 or x>x1-7 else SN[0])
    zapfen(b,x0+2,x1-2,y,seed+2,6)
def warmfenster(b,x,y,w=13,h=12,laden=BLAU):
    b.r(x-1,y-1,w+2,h+2,DK); b.r(x,y,w,h,HZ[1]); b.r(x+1,y+1,w-2,h-2,LI[1]); b.r(x+1,y+1,w-2,(h-2)//2,LI[0]); b.r(x+1,y+h-3,w-2,2,LI[2]); b.r(x+w//2,y+1,1,h-2,HZ[1]); b.r(x+1,y+h//2,w-2,1,HZ[1])
    if laden:
        for s,xx in ((0,x-6),(1,x+w+1)): b.r(xx-(0),y-1,5,h+2,DK); b.r(xx+(0 if s else 1)-(0),y,4,h,laden[1]); b.r(xx+(0 if s else 1),y,1,h,laden[0]); [b.r(xx+(0 if s else 1),y+j,4,1,laden[2]) for j in range(2,h,3)]
    b.r(x-2,y+h,w+4,2,SN[0]); b.r(x-2,y+h+2,w+4,1,SN[2])
def holztuer(b,tx,g,w=18,h=27,f=None):
    f=f or [hx(c) for c in ('#b98452','#8a5c3a','#5f3d2b')]; Y,X=np.mgrid[0:b.h,0:b.w]; q=w/2
    def bo(e): return (((np.abs(X-tx+.5)<=q+e)&(Y>=g-h+q))|(((X-tx+.5)/(q+e))**2+((Y-(g-h+q))/(q+e))**2<=1))&(Y<=g)
    b.a[bo(4)]=(*DK,255); m=bo(3); b.a[m]=(*MAU[1],255); b.a[m&(X<tx-4)]=(*MAU[0],255); b.a[m&(X>tx+5)]=(*MAU[2],255); a=np.arctan2(Y-(g-h+q),X-tx+.5); b.a[m&(np.abs((a/np.pi*7)%1-.5)>.42)&(Y<g-h+q)]=(*MAU[3],255); b.a[m&(Y>=g-h+q)&(Y%7==0)]=(*MAU[3],255); b.a[bo(1)]=(*DK,255); m=bo(0); b.a[m]=(*f[1],255)
    for i,x in enumerate(range(int(tx-q),int(tx+q),4)): b.a[m&(X==x)]=(*f[2],255); b.a[m&(X==x+1)]=(*f[0],255)
    for y in (g-h+8,g-7): b.a[m&((Y==y)|(Y==y+1))]=(*hx('#4c5266'),255); b.a[m&(Y==y)&(X%5==1)]=(*hx('#aab2c6'),255)
    b.r(int(tx+q)-5,g-h//2,2,3,GOLD[0])
def sturmlaterne(b,x,y): b.r(x-2,y-3,5,1,DK); b.r(x-2,y-2,5,8,DK); b.r(x-1,y-1,3,6,LI[1]); b.r(x,y,1,3,LI[0]); b.r(x-1,y+4,3,1,LI[3]); b.r(x-2,y-4,5,1,SN[0])
def felsprofil(W,g,gipfel,seed,rauh=5):
    """Hoehe des Felsens je Spalte. gipfel: Mitte, Hoehe, halbe Breite, Form"""
    X=np.arange(W); h=np.zeros(W)
    for px,ph,pw,f in gipfel: h=np.maximum(h,ph*np.clip(1-np.abs(X-px)/pw,0,1)**f)
    h=h+(rausch(W,2,6,seed)[0]-.5)*rauh+(rausch(W,2,2,seed+1)[0]-.5)*rauh*.35; e=np.minimum(X,W-1-X); return np.where(e<2,0,np.minimum(h,8+(e-2)*(5+3*rausch(W,2,5,seed+2)[0])))      # zum Bildrand hin abfallen
def rauch(b,x,y):
    """Rauch aus dem Schornstein, ohne Umriss"""
    Y,X=np.mgrid[0:b.h,0:b.w]
    for dx,dy,rr,c in ((1,0,3.2,('#a9b7d0','#8797b6')),(4,-6,4.2,('#b9c6da','#9aabc8')),(8,-13,3.4,('#c9d4e4','#b0bfd6')),(11,-19,2.0,('#dfe7f1','#c8d4e5'))): q=np.hypot(X-x-dx,(Y-y-dy)*1.2); m=(q<=rr); b.a[m]=(*hx(c[1]),255); b.a[m&(X+Y<x+dx+y+dy+1)]=(*hx(c[0]),255)
def felshaus(breit=88,schild=False,seed=1,tuer_=0,fenster=(-30,30),hoehe=110,gipfel=((-.20,1.,.46,.62),(.24,.74,.36,.62)),laden=BLAU,rohr=.30,tuerf=None):
    """Haus, das zur Haelfte im Fels steckt: vorn gemauert, dahinter gewachsener Stein, dicke Schneehaube"""
    W=breit+22; b=Bild(W,hoehe); cx=W//2; g=hoehe-2; h=breit//2; wy=g-34; Y,X=np.mgrid[0:hoehe,0:W]; hh=felsprofil(W,g,[(cx+a*breit,(g-3)*p,w*breit*1.12,f) for a,p,w,f in gipfel]+[(cx-h*.86,g*.46,h*.34,.6),(cx+h*.88,g*.40,h*.30,.6)],seed)
    m=(Y>g-hh[None,:])&(Y<=g)&(hh[None,:]>5); facetten(b,m,seed+4,gross=11,schnee=.30); schneekappe(b.a,8,seed+2,steil=13)
    if rohr is not None: x=int(cx+rohr*breit); y=int(g-hh[x])+6; b.r(x-4,y-17,9,20,DK); quader(b,x-3,y-16,7,18,seed,MAU); b.r(x-5,y-19,11,4,DK); b.r(x-4,y-18,9,2,MAU[0]); b.r(x-4,y-20,9,2,SN[0]); rauch_=(x,y-24)
    quader(b,cx-h+6,wy,2*h-12,35,seed+7,MAU); b.r(cx-h+6,g-3,2*h-12,4,MAU[3]); b.r(cx-h+6,g-3,2*h-12,1,MAU[1])
    for x in (cx-h+4,cx+h-10): b.r(x,wy-2,6,37,HZ[1]); b.r(x,wy-2,2,37,HZ[0]); b.r(x+5,wy-2,1,37,HZ[2])
    tx=cx+tuer_
    for dx in fenster: warmfenster(b,cx+dx-6,wy+11,laden=laden)
    x=int(cx-.16*breit); y=int(wy-24); q=np.hypot(X-x,Y-y); b.a[q<=6.6]=(*DK,255); b.a[q<=5.6]=(*MAU[1],255); b.a[q<=4]=(*LI[1],255); b.a[(q<=4)&(Y<y)]=(*LI[0],255); b.a[(q<=4)&((X==x)|(Y==y))]=(*HZ[1],255); b.r(x-5,y+6,11,2,SN[0])
    vordach(b,cx-h,cx+h,wy+3,8,seed+3); holztuer(b,tx,g,f=tuerf)
    for dx in (-15,15): sturmlaterne(b,tx+dx,g-19)
    b.r(tx-13,g,26,2,MAU[1]); b.r(tx-13,g,26,1,MAU[0]); n=rausch(W,2,6,seed+5)[0]
    for x in range(W):                                           # Schneewehe am Fuss, vor der Tuer geraeumt
        if b.a[g,x,3] and abs(x-tx)>13: d=int(1+n[x]*4); [b.p(x,g-j,SN[2] if j==0 else SN[0] if j==d-1 else SN[1]) for j in range(d)]
    if schild: b.r(tx-11,wy-7,22,16,DK); b.r(tx-10,wy-6,20,14,HZ[0]); b.r(tx-9,wy-5,18,12,hx('#fff6e0')); herz(b,tx-3,wy-3); b.r(tx-11,wy-9,22,2,SN[0])
    b.kontur(DK)
    if rohr is not None: rauch(b,*rauch_)
    return b.a,tx
FLAMME=['.....a.....','....aa..a..','.a..aba.aa.','.aa.abbaba.','.abaabbbba.','.abbbccbba.','aabbccccbba','abbcccccbba','.abbcccbba.']
def wachturm(feuer=True):
    """Wachturm mit Signalfeuer, danach heisst die Stadt"""
    W,H=50,112; b=Bild(W,H); g=H-2; cx=25; Y,X=np.mgrid[0:H,0:W]
    quader(b,cx-15,36,30,g-36,3,MAU); b.r(cx-15,36,4,g-36,MAU[0]); b.r(cx+10,36,5,g-36,MAU[3]); m=(X>cx+2)&(X<cx+10)&(Y>=36)&(Y<g)&((X+Y)%2==0); b.a[m]=(*MAU[2],255)
    b.r(cx-18,g-10,36,11,DK); quader(b,cx-17,g-9,34,10,5,MAU)
    for y in (52,70): b.r(cx-4,y,7,13,DK); b.r(cx-3,y+1,5,11,LI[1]); b.r(cx-3,y+1,5,5,LI[0]); b.r(cx-3,y+10,5,2,LI[2]); b.r(cx-5,y+13,9,2,SN[0])
    b.r(cx-20,30,40,9,DK); b.r(cx-19,31,38,7,HZ[1]); b.r(cx-19,31,38,1,HZ[0]); [b.r(x,32,1,6,HZ[2]) for x in range(cx-17,cx+19,5)]; [b.r(cx-17+i*31,38,3,6-0,HZ[2]) for i in (0,1)]
    for x in range(cx-20,cx+20,10): b.r(x,22,8,9,DK); b.r(x+1,23,6,8,MAU[1]); b.r(x+1,23,1,8,MAU[0]); b.r(x+6,23,1,8,MAU[3]); b.r(x,21,8,3,SN[0]); b.r(x+1,24,6,1,SN[2])
    zapfen(b,cx-18,cx+18,39,4,6)
    b.r(cx-7,17,14,6,DK); b.r(cx-6,18,12,4,hx('#5f687c')); b.r(cx-6,18,12,1,hx('#8a93a6')); b.r(cx-1,22,2,8,hx('#434b60'))
    if feuer: b.raster(cx-6,8,FLAMME,{'a':hx('#e8602c'),'b':hx('#ffb03a'),'c':hx('#fff0a8')})
    b.r(cx-6,88-0,12,1,BLAU[0]); b.r(cx-6,89,12,14,BLAU[1]); b.r(cx+3,89,3,14,BLAU[2]); [b.r(cx-6+i,103,1,min(4,i//2+1),BLAU[1]) or b.r(cx+5-i,103,1,min(4,i//2+1),BLAU[2]) for i in range(6)]; b.raster(cx-4,92,['...a....','..aba...','.abbba..','abb.bba.','bb...bb.'],{'a':SN[0],'b':SN[1]})
    schneefuss(b,g,3); b.kontur(DK); return b.a
def riese(b,x0,y0,spiegel=False):
    """Steinriese, der den Tuersturz traegt. 26 breit, 62 hoch"""
    c=Bild(28,64); F=FE; Y,X=np.mgrid[0:64,0:28]
    def k(cx,cy,rx,ry,e=3): return (np.abs((X-cx)/rx)**e+np.abs((Y-cy)/ry)**e)<=1
    T_=[(k(7,58,5,6),0),(k(20,58,5,6),1),(k(8,48,5.4,8),0),(k(19,48,5.4,8),1),(k(13.5,34,10,11),0),(k(4,20,3.8,12),0),(k(23.5,20,3.8,12),1),(k(13.5,18,6.4,7.4),0)]
    for i,(m,d) in enumerate(T_):
        r_=np.random.default_rng(i); xs,ys=X[m],Y[m]; mx,my=xs.mean(),ys.mean(); l=-(X-mx)/max(1,np.ptp(xs)/2)*.7-(Y-my)/max(1,np.ptp(ys)/2)*.45-d*.25+(rausch(28,64,5,i+3)-.5)*.7
        rand=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1)); c.a[m]=(*F[1],255); c.a[m&(l>.45)]=(*F[0],255); c.a[m&(l<-.30)]=(*F[2],255); c.a[m&(l<-.75)]=(*F[3],255); c.a[rand]=(*F[3],255)
    b_=c.r; b_(9,15,4,2,DK); b_(15,15,4,2,DK); b_(10,16,2,1,EIS[1]); b_(16,16,2,1,EIS[1]); b_(8,13,6,2,F[0]); b_(14,13,6,2,F[1]); b_(12,17,3,4,F[0]); b_(14,17,1,4,F[2]); b_(10,22,8,1,F[3]); [b_(x,23+(x%2),2,5-(abs(x-13)//3),F[0] if x<14 else F[2]) for x in range(9,19,2)]
    b_(6,40,16,3,F[3]); b_(6,40,16,1,F[0]); b_(12,40,4,5,F[0]); b_(1,8,8,3,F[0]); b_(20,8,8,3,F[1]); a=c.a[:,::-1] if spiegel else c.a; auf(b.a,a,x0,y0)
def felsenhalle():
    """die Halle liegt im Berg. Zwei Steinriesen tragen das Tor. Rueckgabe Bild und Tuerspalte"""
    W,H=170,152; b=Bild(W,H); g=H-2; tx=58; Y,X=np.mgrid[0:H,0:W]
    hh=felsprofil(W,g,[(74,g-4,78,.52),(124,g*.76,54,.55),(26,g*.62,34,.55),(158,g*.40,20,.6),(8,g*.30,14,.6)],5,7); m=(Y>g-hh[None,:])&(Y<=g)&(hh[None,:]>5); facetten(b,m,21,gross=14,schnee=.34); schneekappe(b.a,10,4,steil=15)
    b.r(tx-46,g-64,92,65,DK); quader(b,tx-44,g-62,88,63,7,[mix(c,FE[1],.25) for c in MAU]); b.a[(np.abs(X-tx)<43)&(Y>g-62)&(Y<g-50)&(b.a[...,3]>0)]=(*FE[3],255)
    # gefrorener Wasserfall rechts vom Tor
    wl,wr=rausch(H,2,7,61)[0],rausch(H,2,9,62)[0]
    for y in range(g-98,g+1):
        q=(y-g+98)/98; a=int(114+wl[y]*5-q*3); e=int(130-wr[y]*5+q*5)
        for x in range(a,e):
            w=(x*3+int(np.sin(y*.11+x*.7)*1.8)+(y//17)*2)%8; c=EIS[0] if w<2 else EIS[1] if w<4 else EIS[2] if w<7 else EIS[3]; b.p(x,y,EIS[3] if x==a or x==e-1 else c)
        if y<g-94: b.r(a-1,y,e-a+2,1,SN[0])
    for x in range(106,140): d=int(5+4*np.sin((x-106)/34*np.pi)+2*np.sin(x*.8)); [b.p(x,g-k_,SN[2] if k_<2 else EIS[1] if k_<d-2 else SN[0]) for k_ in range(max(1,d))]
    def bo(e): return ((np.abs(X-tx+.5)<=14+e)&(Y>=g-38)&(Y<=g))
    b.a[bo(3)]=(*DK,255); b.a[bo(2)]=(*MAU[1],255); b.a[bo(2)&(X<tx-8)]=(*MAU[0],255); b.a[bo(.8)]=(*DK,255); m=bo(-.5); b.a[m]=(*BLAU[2],255); [b.r(x,g-37,1,38,BLAU[3]) for x in range(tx-9,tx+14,5)]; b.a[m&(X==tx-1)]=(*DK,255); b.a[m&(X<tx-10)]=(*BLAU[1],255)
    for y in (g-31,g-10): b.r(tx-14,y,28,3,hx('#5f687c')); b.r(tx-14,y,28,1,hx('#aab2c6')); [b.p(x,y+1,hx('#dfe6f0')) for x in range(tx-12,tx+13,6)]
    for s in (-1,1): b.r(tx+s*6-3,g-24,5,7,DK); b.r(tx+s*6-2,g-23,3,5,GOLD[1]); b.r(tx+s*6-2,g-23,1,5,GOLD[0])
    for x in (tx-44,tx+16): b.r(x,g-61,28,62,mix(FE[3],DK,.55)); b.r(x,g-61,28,6,DK)
    riese(b,tx-43,g-62); riese(b,tx+16,g-62,True); [b.r(x,g-6,28,6,MAU[2]) or b.r(x,g-6,28,1,MAU[0]) for x in (tx-44,tx+16)]
    b.r(tx-48,g-76,96,16,DK); quader(b,tx-47,g-75,94,14,11,MAU); b.r(tx-47,g-75,94,2,MAU[0]); b.r(tx-47,g-63,94,2,MAU[3]); n=rausch(W,2,8,31)[0]
    for x in range(tx-48,tx+48): rr=min(x-tx+49,tx+48-x); d=int(min(6+n[x]*5,2+rr)); [b.p(x,g-76-j,SN[0] if x<tx+36 else SN[1]) for j in range(d)]; [b.p(x,g-75+j,SN[2] if j==int(n[-1-x]*4) else SN[1]) for j in range(int(n[-1-x]*4)+1)]
    zapfen(b,tx-44,tx+44,g-60,9,6)
    b.r(tx-13,g-78,26,19,DK); b.r(tx-12,g-77,24,17,MAU[1]); b.r(tx-12,g-77,24,1,MAU[0]); b.r(tx-10,g-75,20,13,BLAU[2])
    b.raster(tx-10,g-74,['........ss..........','.......ssss...s.....','......sgsSgs.sss....','.....ggggGGGsgSGs...','....gggggGGGGgGGGG..','...ggggggGGGGGGGGGG.','..gggggggGGGGGGGGGGG','.ggggggggGGGGGGGGGGG','gggggggggGGGGGGGGGGG'],{'s':SN[0],'S':SN[1],'g':GOLD[0],'G':GOLD[1]})
    b.r(tx-20,g-1,40,3,MAU[2]); b.r(tx-20,g-1,40,1,MAU[0])
    x0=140; b.r(x0-1,g-52,20,2,SN[1]); b.r(x0,g-50,18,30,BLAU[1]); b.r(x0,g-50,3,30,BLAU[0]); b.r(x0+15,g-50,3,30,BLAU[2]); [b.r(x0+i,g-20,1,min(5,i//2+1),BLAU[1]) or b.r(x0+17-i,g-20,1,min(5,i//2+1),BLAU[2]) for i in range(9)]; krone(b,x0+3,g-47); b.raster(x0+3,g-36,['.....a......','....aab.....','...aabbb....','..aaabbbb...','.aaa.bb.bb..','aaa...b..bb.'],{'a':SN[0],'b':SN[1]})
    k=rausch(W,2,7,41)[0]
    for x in range(W):
        if b.a[g,x,3] and abs(x-tx)>21: d=int(1+k[x]*5); [b.p(x,g-j,SN[2] if j==0 else SN[0] if j==d-1 else SN[1]) for j in range(d)]
    b.kontur(DK); return b.a,tx
def dampf(phase=0,seed=0):
    """Dampf ueber der warmen Quelle: halb durchsichtige Schwaden, die aufsteigen und sich aufloesen. phase 0..11"""
    b=Bild(96,56); r=np.random.default_rng(seed+2); Y,X=np.mgrid[0:56,0:96]
    for i in range(9):
        x0=10+i*9.6+r.uniform(-3,3); v=r.random(); p=(phase/12+v)%1; y=52-p*40; rr=2+5.2*np.sin(min(1,p*1.25)*np.pi)**.8; x=x0+np.sin(p*6+i*2)*2.6+p*5; st_=.62*np.sin(min(1,p*1.15)*np.pi)
        if st_<.08: continue
        for dx,dy,k in ((0,0,1),(-rr*.9,rr*.25,.62),(rr*.85,rr*.35,.55)): m=np.hypot(X-x-dx,(Y-y-dy)*1.25)<=rr*k; b.a[m,:3]=255; b.a[m,3]=np.maximum(b.a[m,3],int(np.ceil(st_*5)/5*255))
    return b.a
def quelle(z,x0,y0,x1,y1,seed=2):
    """warme Quelle mitten in der Stadt, eingefasst mit runden Steinen"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; cx,cy=(x0+x1)/2-.5,(y0+y1)/2-.5; e=(np.abs((X-cx)/((x1-x0)/2))**3.2+np.abs((Y-cy)/((y1-y0)/2))**3.2); n=rausch(B,H,9,seed)*.6+rausch(B,H,4,seed+1)*.4
    G=[hx(c) for c in ('#eafff6','#a4ece0','#63c8c8','#3fa0ae','#2f7f92')]; m=e<=1; z[(e<=1.16)&~m,:3]=mix(PASS['weg'][2],(60,70,100),.2); z[m,:3]=G[2]; z[m&(e<.66+(n-.5)*.5),:3]=G[3]; z[m&(e<.30+(n-.5)*.4),:3]=G[4]; z[m&(e>.86),:3]=G[1]; z[m&(Y<cy-(y1-y0)*.36),:3]=mix(G[3],DK,.22); r=np.random.default_rng(seed)
    for _ in range(26):
        x,y=int(r.integers(x0+8,x1-12)),int(r.integers(y0+9,y1-6))
        if e[y,x]<.75 and e[y,x+7]<.75: z[y,x:x+5+int(r.integers(0,4)),:3]=G[1]; z[y,x+2:x+4,:3]=G[0]
    N=44; P=[]
    for i in range(N): a=i/N*2*np.pi; c,s_=np.cos(a),np.sin(a); k=(abs(c)**3.2+abs(s_)**3.2)**(-1/3.2); P.append((cx+c*k*(x1-x0)/2,cy+s_*k*(y1-y0)/2))
    for x,y in sorted(P,key=lambda q:q[1]):
        rx,ry=4.6+r.uniform(-.6,.8),3.7+r.uniform(-.4,.5); q=((X-x)/rx)**2+((Y-y)/ry)**2; a=q<=1; z[(((X-x)/(rx+1))**2+((Y-y)/(ry+1))**2<=1),:3]=DK; c=MAU if r.random()<.7 else FE; z[a,:3]=c[1]; z[a&(X+Y*1.4<x+y*1.4-1),:3]=c[0]; z[a&(X+Y>x+y+3),:3]=c[2]; z[a&(Y<y-ry*.30),:3]=SN[0] if r.random()<.75 else c[0]
def schneestange(i=0):
    """hohe Stange, an der man den Weg auch bei Neuschnee findet"""
    b=Bild(14,46); [b.r(6,y,3,6,ROTL[1] if (y//6)%2==0 else hx('#fff6e6')) for y in range(3,43,6)]; [b.r(8,y,1,6,ROTL[2] if (y//6)%2==0 else hx('#d6c9c0')) for y in range(3,43,6)]; b.r(6,1,3,3,SN[0]); b.raster(2,39,['..aa..aa..','.aaaaaaaa.','aaaaaaaabb','bbbbbbbbbb'],{'a':SN[0],'b':SN[2]}); b.kontur(DK); return b.a
def sockel():
    """leerer Sockel: hier soll einmal Gorms Statue stehen"""
    b=Bild(46,20); F=FE; b.r(6,5,34,10,F[1]); b.r(6,5,34,2,F[0]); b.r(35,7,5,8,F[2]); b.r(3,13,40,4,F[1]); b.r(3,13,40,1,F[0]); b.r(3,16,40,1,F[3]); [b.r(12+i*5,9,3,1,F[3]) for i in range(5)]; schneekappe(b.a,3,4,steil=5); b.kontur(DK); return b.a
def werkstatt():
    """Gorms angefangene Statue: Aeternis steckt noch halb im Stein, ringsum Geruest und Werkzeug"""
    W,H=62,66; b=Bild(W,H); g=H-2; a=steinbild('aeternis',46,sockel=False,schnee=False); auf(b.a,a,31-a.shape[1]//2,3); Y,X=np.mgrid[0:H,0:W]; k=rausch(W,H,7,3); m=(Y>g-25-6*np.sin(X*.16)+(k-.5)*10)&(X>9)&(X<53)&(Y<=g); facetten(b,m,8,gross=9,schnee=.1); [b.p(x,y,FE[3]) for x,y in ((20,46),(21,47),(38,50),(39,49),(30,55),(31,56))]
    for x in (5,53): b.r(x,16,4,g-16,HZ[1]); b.r(x,16,1,g-16,HZ[0]); b.r(x+3,16,1,g-16,HZ[2])
    b.r(2,36,58,4,HZ[1]) if False else None; b.r(2,g-14,10,3,HZ[0]); b.r(50,g-14,10,3,HZ[0]); schraeg(b,6,g-2,2,18,2) if False else None
    b.r(2,20,58,3,HZ[0]); b.r(2,22,58,1,HZ[2]); [b.p(int(x),int(y),MAU[0]) or b.p(int(x)+1,int(y),MAU[2]) for x,y in np.random.default_rng(2).uniform((3,g-4),(58,g+1),(26,2))]; b.r(47,12,2,8,HZ[1]); b.r(44,9,8,4,hx('#aab2c6')); b.r(44,11,8,2,hx('#5f687c')); schneefuss(b,g,5,2.5); b.kontur(DK); return b.a
def art(stadt=False):
    def baum_(st,x,y,rand,davor=False):
        k=(x*7+y*13)%9; return tanne(st,k,klein=True) if davor else zacke(st,k,flach=rand) if k in(1,4,7) else tanne(st,k,flach=rand)
    def grund(z,rows,weg,wa,seed=1):
        if stadt: m=boden.pfad|(distance_transform_edt(~wa)<9); schneeboden(z,rows,weg|m,wa&False,seed); granitpflaster(z,m,seed)
        else: schneeboden(z,rows,weg,wa,seed)
    return dict(st=PASS,baum=baum_,busch=lambda st,x,y: latsche(st,x),fels=lambda st,x,y: schneefels(st,x+y),huegel=schneehuegel,halme=trockengras,blumen=blumen,grund=grund,teich=False,flanke=lambda ziel: schneestange,bruecke=holzsteg,haus=lambda c: felshaus(108,True,3,0,(-37,37),118) if c=='H' else felsenhalle())
if __name__=='__main__':
    st=PASS; W=np.zeros((430,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[tanne(st,i) for i in range(4)]+[tanne(st,1,True),tanne(st,2,klein=True)]+[zacke(st,i) for i in range(4)]+[zacke(st,1,True),zacke(st,2,klein=True),schneefels(st,1),schneefels(st,4),latsche(st,1)]+[steinbild(n,34) for n in ('silvarion','aeternis')]+[schneestange(),dampf(2),werkstatt(),wachturm(),felshaus()[0],felshaus(108,True,3,0,(-37,37),118)[0],felsenhalle()[0]]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
