"""Spielwelt als Pixel Art, 22 Punkte je Kachel. Malt eine ganze Karte aus den vorhandenen Kartenzeilen:
erst der Boden mit unregelmaessigen Raendern, dann alles Stehende von hinten nach vorn."""
import json,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,label
from figur import hx,mix,rampe,held,person,UMRISS
T=22
def rausch(w,h,g,seed):
    """weiches Zufallsfeld 0..1, g = Koernung in Punkten"""
    r=np.random.default_rng(seed); n=r.random((h//g+3,w//g+3)); y,x=np.mgrid[0:h,0:w]; fx,fy=x/g,y/g; ix,iy=fx.astype(int),fy.astype(int)
    u,v=fx-ix,fy-iy; u=u*u*(3-2*u); v=v*v*(3-2*v)
    return (n[iy,ix]*(1-u)+n[iy,ix+1]*u)*(1-v)+(n[iy+1,ix]*(1-u)+n[iy+1,ix+1]*u)*v
class Bild:
    def __init__(s,w,h): s.a=np.zeros((h,w,4),np.uint8); s.w,s.h=w,h
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.a[y,x]=(*c,255)
    def r(s,x,y,w,h,c): s.a[max(0,y):max(0,y+h),max(0,x):max(0,x+w)]=(*c,255)
    def raster(s,x0,y0,z,f):
        for y,l in enumerate(z):
            for x,ch in enumerate(l):
                if ch not in '. ': s.p(x0+x,y0+y,f[ch])
    def kontur(s,c):
        m=s.a[...,3]>0; n=np.zeros_like(m); n[1:]|=m[:-1]; n[:-1]|=m[1:]; n[:,1:]|=m[:,:-1]; n[:,:-1]|=m[:,1:]
        s.a[n&~m]=(*c,255)
def auf(z,b,x,y):
    """b mit Transparenz auf z legen"""
    h,w=b.shape[:2]; y0,x0=max(0,-y),max(0,-x); y1,x1=min(h,z.shape[0]-y),min(w,z.shape[1]-x)
    if y1<=y0 or x1<=x0: return
    t=b[y0:y1,x0:x1]; zz=z[y+y0:y+y1,x+x0:x+x1]; m=t[...,3]==255; zz[m]=t[m]; m=(t[...,3]>0)&~m
    if m.any(): a=t[m][:,3:]/255.; f=zz[m][:,3:]>0; zz[m]=np.where(f,np.concatenate([zz[m][:,:3]*(1-a)+t[m][:,:3]*a,zz[m][:,3:]],1),t[m]).round().astype(np.uint8)      # halb durchsichtige Punkte (Dampf) mischen
def schatten(z,cx,cy,rx,ry,k=.80):
    y,x=np.mgrid[0:z.shape[0],0:z.shape[1]]; m=((x-cx)/rx)**2+((y-cy)/ry)**2<=1
    z[m,:3]=(z[m,:3]*np.array([k*.96,k,k*1.02])).clip(0,255).astype(np.uint8)

# ------------------------------------------------ Baum
def baum(st,seed=0,w=32,h=33,flach=False):
    """ein Laubbaum. Ragt nur acht Punkte in das Feld darueber, damit niemand dahinter verschwindet. flach: niedrige Fassung vor Zugaengen"""
    r=np.random.default_rng(seed); g=st['baum']; b=Bild(w,h); cx=w//2; v=(-.10,0,.0,.12,0,-.05)[seed%6]
    g=[mix(c,(255,255,190),v) if v>0 else mix(c,(20,50,60),-v) for c in g]
    ton=np.full((h,w),-1); Y,X=np.mgrid[0:h,0:w]
    bl=[(0,7,6.4),(-6,9.5,6),(6,9.5,6),(-8.6,15,5.4),(8.6,15,5.4),(0,13.5,7.2),(-5,19,5.6),(5,19,5.6),(0,20.5,5.2)]
    if flach: bl=[(dx,12+(y-7)*.62,rr*.86) for dx,y,rr in bl]
    kern=rausch(w,h,3,seed+50)
    for i,(dx,cy,rr) in enumerate(bl):
        dx+=r.uniform(-.8,.8); cy+=r.uniform(-.7,.7); nx,ny=(X-cx-dx+.5)/rr,(Y-cy)/rr; m=nx*nx+ny*ny<=1
        l=-.62*nx-.74*ny+(kern-.5)*.75-.022*dx-.024*(cy-14)
        t=np.where(l>.62,3,np.where(l>.18,2,np.where(l>-.42,1,0))); ton[m]=t[m]
    for i in range(4): b.a[ton==i]=(*g[i],255)
    s=Bild(w,h); tr=st['stamm']
    for y in range(20,h-3):
        br=3 if y<h-5 else 4
        for x in range(cx-br,cx+br): s.p(x,y,tr[0] if x<cx-br+2 else tr[1] if x<cx+br-2 else tr[2])
    s.p(cx-5,h-4,tr[1]); s.p(cx+4,h-4,tr[2]); s.kontur(st['dunkel'])
    b.kontur(st['dunkel']); auf(s.a,b.a,0,0)
    return s.a
def busch(st,seed=0):
    n=Bild(24,20); r=np.random.default_rng(seed); g=st['baum']; Y,X=np.mgrid[0:20,0:24]; ton=np.full((20,24),-1); k=rausch(24,20,3,seed)
    for dx,cy,rr in [(-5,9,5.5),(5,9,5.5),(0,7,6),(-3,13,5),(4,13,5)]:
        nx,ny=(X-12-dx+.5)/rr,(Y-cy)/rr; m=nx*nx+ny*ny<=1; l=-.62*nx-.74*ny+(k-.5)*.75; t=np.where(l>.6,3,np.where(l>.15,2,np.where(l>-.4,1,0))); ton[m]=t[m]
    for i in range(4): n.a[ton==i]=(*g[i],255)
    for x,y in [(8,8),(14,6),(16,12),(10,13)]: n.p(x,y,hx('#e8667a')); n.p(x+1,y,hx('#b23a5c'))
    n.kontur(st['dunkel']); return n.a

# ------------------------------------------------ Boden
def ohne_flecken(m,kl):
    """kleine Inseln in der Maske loeschen und kleine Loecher fuellen"""
    for w in (True,False):
        lb,n=label(m==w); g=np.bincount(lb.ravel()); weg=np.isin(lb,np.nonzero(g<kl)[0])&(lb>0); m=np.where(weg,not w,m)
    return m
def boden(rows,st,seed=3,sand=None,bucht=0):
    """sand(rows,weg,wa,seed): zusaetzliche Flaeche, die wie Weg gemalt wird (Strand). boden.pfad merkt sich den Weg ohne sie. bucht: wie stark die Uferlinie in Buchten zurueckweicht"""
    h,w=len(rows)*T,len(rows[0])*T; k=np.array([list(r) for r in rows]); r=np.random.default_rng(seed)
    gross=lambda zs: np.kron(np.isin(k,list(zs)).astype(float),np.ones((T,T)))
    def flaeche(zs,s,amp,sd): return gaussian_filter(gross(zs),s,mode='nearest')+(rausch(w,h,7,sd)-.5)*amp
    f=np.zeros((h,w,4),np.uint8); f[...,3]=255; g=st['gras']; Y,X=np.mgrid[0:h,0:w]
    n=rausch(w,h,30,seed)*.7+rausch(w,h,11,seed+1)*.3; di=((X+Y)%2)*.03
    f[...,:3]=g[1]; f[n+di>.56,:3]=g[2]; f[n+di<.36,:3]=mix(g[1],g[0],.45)
    # Grasbueschel
    BU=[['..d..','d.d.d','.ddd.'],['.d...','.d.d.','..d..'],['d..d','.dd.'],['..h..','.hd.d','..dd.'],['h...','hd.d','.dd.']]
    fa={'d':g[3],'h':g[0]}
    for y in range(4,h,13):
        for x in range(3,w,15):
            if r.random()<.62:
                z=BU[r.integers(len(BU))]; xx,yy=x+r.integers(-5,6),y+r.integers(-4,5)
                for j,l in enumerate(z):
                    for i,c in enumerate(l):
                        if c!='.' and 0<=yy+j<h and 0<=xx+i<w: f[yy+j,xx+i,:3]=fa[c]
    weg=flaeche('PNSHAC',4.2,.30,seed+7)>.5; wa=flaeche('WK',4.6+bucht*5,.30,seed+9)>.5+bucht*.44*np.clip(rausch(w,h,34,seed+10)*1.5-.35,0,1); weg&=~wa; boden.pfad=weg.copy()
    if bucht: wa=ohne_flecken(wa,500); weg&=~wa
    if sand: weg=ohne_flecken(weg|sand(rows,weg,wa,seed)|wa,160)&~wa
    # Weg
    p=st['weg']; m=rausch(w,h,16,seed+20); f[weg,:3]=p[1]; f[weg&(m>.64),:3]=mix(p[1],p[2],.28); f[weg&(m<.27),:3]=mix(p[1],p[0],.55)
    for _ in range(w*h//520):
        x,y=r.integers(2,w-5),r.integers(2,h-4)
        if weg[y-1:y+3,x-1:x+5].all():
            q=r.integers(4)
            if q<2: f[y,x:x+2,:3]=p[2]
            elif q==2: f[y,x:x+3,:3]=p[0]; f[y+1,x:x+3,:3]=p[2]
            else: f[y,x+1:x+3,:3]=p[3]; f[y+1,x:x+4,:3]=p[2]; f[y,x,:3]=p[0]
    def sch(a,dy,dx): return np.roll(np.roll(a,dy,0),dx,1)
    gr=~weg&~wa
    oben=weg&sch(gr,1,0); f[oben,:3]=p[3]; f[weg&sch(oben,1,0),:3]=p[2]          # Schatten der Graskante
    f[weg&sch(gr,0,1)&~oben,:3]=p[2]; f[weg&sch(gr,0,-1)&~oben,:3]=p[0]
    kante=gr&(sch(weg,-1,0)); f[kante,:3]=g[4]; f[gr&sch(kante,-1,0),:3]=g[3]     # Gras ueber dem Weg
    f[gr&(sch(weg,0,1)|sch(weg,0,-1))&~kante,:3]=g[3]
    unten=gr&sch(weg,1,0); f[unten,:3]=g[0]
    for y,x in zip(*np.nonzero(unten)):
        if r.random()<.30:
            for j in range(1,1+r.integers(1,4)):
                if y-j>=0: f[y-j,x,:3]=g[2] if j>1 else g[1]
    # Wasser
    v=st['wasser']; tief=gaussian_filter(wa.astype(float),3.2); f[wa,:3]=v[1]; f[wa&(tief>.86),:3]=v[2]
    ufer=wa.copy(); d=np.zeros((h,w),int); lauf=np.where(wa[0],99,0)   # am oberen Kartenrand fliesst es von draussen herein, dort ist kein Ufer
    for y in range(h): lauf=np.where(wa[y],lauf+1,0); d[y]=lauf                    # Abstand zur oberen Uferkante
    e=st['erde']
    for i,c in {1:e[0],2:e[1],3:e[1],4:e[2],5:e[3]}.items(): f[d==i,:3]=c
    z=rausch(w,h,5,seed+30); f[(d==3)&(z>.6),:3]=e[2]; f[(d==2)&(z<.35),:3]=e[0]
    f[(d==6)&(z>.28),:3]=v[4]; f[(d==7)&(z>.62),:3]=v[3]
    land=~wa                                                                      # linkes und rechtes Ufer
    li=wa&sch(land,0,1)&(d>5); re=wa&sch(land,0,-1)&(d>5); f[li,:3]=e[2]; f[re,:3]=e[1]
    li2=wa&sch(li,0,1); re2=wa&sch(re,0,-1); f[li2&(z>.35),:3]=v[4]; f[re2&(z<.7),:3]=v[4]; f[sch(li2,0,1)&wa&(z>.7),:3]=v[3]; f[sch(re2,0,-1)&wa&(z<.3),:3]=v[3]
    f[gr&sch(wa,0,-1),:3]=g[3]; f[gr&sch(wa,0,1),:3]=g[3]
    un=wa&~sch(wa,-1,0); f[un,:3]=v[4]; f[wa&sch(un,-1,0)&(z>.5),:3]=v[3]
    f[gr&sch(wa,1,0),:3]=g[4]; f[gr&sch(sch(wa,1,0),1,0)&~sch(wa,1,0),:3]=g[3]
    for y in range(6,h,6):
        for x in range(0,w,11):
            xx,yy=x+r.integers(0,8),y+r.integers(-2,3)
            if 0<yy<h-2 and xx+7<w and (d[yy,xx:xx+7]>8).all() and wa[min(h-1,yy+3),xx:xx+7].all() and r.random()<.5:
                f[yy,xx+1:xx+5,:3]=v[3]; f[yy+1,xx,:3]=v[3]; f[yy+1,xx+5,:3]=v[3]
                if r.random()<.35: f[yy,xx+2:xx+4,:3]=v[4]
    return f,weg,wa
def bruecke(z,x0,y0,bt,h=T):
    H0=[hx(c) for c in ('#c08a58','#9c6a3f','#7a4e30','#4a2f24')]; y1=y0+h+3; y=y0-3
    z[y1:y1+3,x0+1:x0+bt+1,:3]=(z[y1:y1+3,x0+1:x0+bt+1,:3]*.72).astype(np.uint8)
    while y<y1:
        z[y:y+4,x0+3:x0+bt-3,:3]=H0[1]; z[y,x0+3:x0+bt-3,:3]=H0[0]; z[y+4:y+5,x0+3:x0+bt-3,:3]=H0[3]
        s=(y*7)%17+6; z[y+1:y+4,x0+s,:3]=H0[2]; z[y+2,x0+bt-8,:3]=H0[2]; z[y+2,x0+7,:3]=H0[2]; y+=5
    for x in (x0,x0+bt-4):
        z[y0-6:y1+2,x:x+4,:3]=H0[2]; z[y0-6:y1+2,x+1,:3]=H0[1]; z[y0-6:y1+2,x,:3]=H0[3]; z[y0-6:y1+2,x+3,:3]=H0[3]
        for yy in (y0-8,y0+h//2-3,y1-4):
            z[yy:yy+8,x-1:x+5,:3]=H0[3]; z[yy+1:yy+7,x:x+4,:3]=H0[1]; z[yy+1:yy+3,x:x+3,:3]=H0[0]; z[yy+4:yy+7,x+3,:3]=H0[2]
def blumen(z,x0,y0,seed):
    """kleine Wiese: Blueten mit vier oder fuenf Blaettern, Stiel und Blatt"""
    r=np.random.default_rng(seed); FB=[('#ffd9e4','#f07f9f','#c24f78'),('#fff0b0','#f5b83d','#c98524'),('#ecd9fb','#b088dd','#7f58ac'),('#ffffff','#dfe9f5','#9fb6d2')]
    A=['.a.','abc','.c.']; G=['.ab.','aYYb','bYYc','.bc.']
    P=[(4,4,1),(12,2,0),(18,5,1),(8,9,0),(15,11,1),(3,13,0),(19,15,0),(10,16,1)]
    for i,(x,y,gr) in sorted(enumerate(P),key=lambda q:q[1][1]):
        x+=x0+int(r.integers(-1,2))-1; y+=y0+int(r.integers(-1,2))-1; a,b,c=[hx(q) for q in FB[(i*3+seed)%4]]; m=G if gr else A; h=len(m)
        for j in range(3): z[min(z.shape[0]-1,y+h+j),x+1,:3]=hx('#4d9149')
        z[y+h+1,x+2,:3]=hx('#66ad58'); z[y+h,x,:3]=hx('#66ad58')
        for yy,l in enumerate(m):
            for xx,ch in enumerate(l):
                if ch!='.': z[y+yy,x+xx,:3]={'a':a,'b':b,'c':c,'Y':hx('#ffd75e')}[ch]
        if not gr: z[y+1,x+1,:3]=hx('#ffd75e')
MOOS=dict(gras=[hx(c) for c in ('#abe08f','#8fce7a','#83c46e','#66ad58','#4d9149')],weg=[hx(c) for c in ('#eedcb8','#e2cda6','#cdb286','#b0926a')],
    wasser=[None]+[hx(c) for c in ('#4f86c9','#4377ba','#86b8e6','#d3ebf8')],erde=[hx(c) for c in ('#b58a5c','#8f673f','#6c4a30','#33507e')],
    baum=[hx(c) for c in ('#23563a','#317048','#46915a','#6db56c')],stamm=[hx(c) for c in ('#8a6440','#6b4a32','#4a3226')],dunkel=hx('#17352b'))
