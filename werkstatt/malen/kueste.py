"""Kristallkueste: Natur und Hafen. Windschiefe Kiefern, Strandhafer, Sanddorn, Felsen mit Meerkristallen, Sandstrand mit Brandung, Stege, Boote, Leuchtturm"""
from dinge import *
import haus
from scipy.ndimage import distance_transform_edt,label
KUESTE=dict(gras=[hx(c) for c in ('#cdeac2','#9ed2b0','#8dc5a5','#62a089','#3f7b6e')],weg=[hx(c) for c in ('#fbf1d2','#efdfb4','#dcc694','#b89d70')],
    wasser=[None]+[hx(c) for c in ('#49a9c4','#3089b3','#8edbd6','#f3fcf4')],erde=[hx(c) for c in ('#cdb283','#a98a60','#84694c','#2c779d')],
    baum=[hx(c) for c in ('#1d4a4c','#2f7068','#4f9c82','#92cba0')],stamm=[hx(c) for c in ('#b8a08a','#8a7363','#5a4940')],dunkel=hx('#153138'),
    fels=[hx(c) for c in ('#a7b8c2','#788a97','#566574','#3b4656')],halm=[hx(c) for c in ('#f3f0ba','#9fb974','#578663')],unterhalm=[hx('#d9c48f'),hx('#b7b27c')])
KR=[hx(c) for c in ('#f0fffb','#a6f3e8','#58cfd6','#2f93b6','#235f86')]; KR2=[hx(c) for c in ('#fff2fb','#f6bfe2','#d98cc9','#a060a8','#6a3f80')]
def kristall(b,x,y,h,w,neig=0.,f=KR):
    """ein Kristall mit Fuss bei (x,y): Prisma mit Spitze, links hell, rechts dunkel"""
    for i in range(h):
        q=i/(h-1); ww=w*(1 if q<.62 else max(.12,1-((q-.62)/.38))); cx=x+neig*i; a,e=int(round(cx-ww/2)),int(round(cx+ww/2))
        for xx in range(a,e+1):
            d=(xx-cx)/max(.6,ww/2); b.p(xx,y-i,f[0] if abs(d+.28)<.22 and q>.12 else f[1] if d<-.05 else f[2] if d<.5 else f[3])
        if q<.15: b.r(a,y-i,e-a+1,1,f[3])
def kristallfels(st,seed=0):
    """dunkler Felsen, aus dem Meerkristalle wachsen"""
    b=Bild(28,32); a=fels(st,seed,moos=False); b.a[9:31,1:27]=a; V=[((9,20,15,4.2,-.16),(15,21,20,5,.05),(21,21,11,3.6,.28)),((8,22,9,3.4,-.3),(13,20,16,4.4,-.06),(19,19,12,4,.18)),((18,21,18,4.6,.10),(11,22,11,3.8,-.20))][seed%3]
    for i,(x,y,h,w,n) in enumerate(V): kristall(b,x,y,h,w,n,KR2 if (seed+i)%4==3 else KR)
    F=st['fels']
    for x,y in ((7,21),(8,22),(12,22),(13,21),(18,22),(19,21),(22,22)): b.p(x,y,F[1]); b.p(x,y+1,F[2])
    b.kontur(DK); return b.a
def strandfels(st,seed=0):
    """Felsen mit Seepocken und Tang"""
    b=Bild(26,22); b.a[:]=fels(st,seed+5,moos=False); m=b.a[...,3]>0; r=np.random.default_rng(seed); T_=[hx('#5f9a78'),hx('#3f7a66')]
    for x in range(26):
        if m[18,x]:
            for y in range(15+int(r.integers(0,3)),20):
                if m[y,x] and tuple(b.a[y,x,:3])!=DK: b.p(x,y,T_[(x+y)%2])
    for x,y in ((8,8),(11,12),(17,7),(19,11),(14,15)): 
        if m[y,x]: b.p(x,y,hx('#f4efe0')); b.p(x+1,y,hx('#cfc8b8')); b.p(x,y+1,hx('#cfc8b8'))
    return b.a
def windkiefer(st,seed=0,flach=False):
    """Windfluechter: der Seewind von rechts hat Stamm und Krone nach links gekaemmt"""
    w,h=40,31 if flach else 35; b=Bild(w,h); r=np.random.default_rng(seed); v=(-.10,.04,.12,-.05,0,.08)[seed%6]; g=[mix(c,(235,255,200),v) if v>0 else mix(c,(16,50,80),-v) for c in st['baum']]; s=st['stamm']; o=h-35+(4 if flach else 0); g0=h-2
    for y in range(12+o,g0+1):                                  # gebogener Stamm
        q=(g0-y)/(g0-12-o); x=24-9*q**1.45; br=2.3-.6*q+(1.4 if y>g0-3 else 0)
        for xx in range(int(round(x-br)),int(round(x+br))+1): b.p(xx,y,s[0] if xx<x-.6 else s[1] if xx<x+1 else s[2])
    for i in range(9): b.p(21+i,18+o-i//2,s[1]); b.p(21+i,19+o-i//2,s[2])
    k=rausch(w,h,3,seed+30)*.6+rausch(w,h,2,seed+31)*.4; Y,X=np.mgrid[0:h,0:w]; ton=np.full((h,w),-1)
    for cx,cy,rx,ry in [(12,12,8.5,4.2),(20,14,10,4.8),(29,16,7.4,4),(10,7.5,7,4),(18,8,9,5),(27,11,7.4,4.6),(15,4.6,6.6,3.2)]:
        cx+=r.uniform(-1,1); cy+=o+r.uniform(-.7,.7); nx,ny=(X-cx)/rx,(Y-cy)/ry; m=nx*nx+ny*ny<=1+(k-.5)*.55; l=-.40*nx-.86*ny+(k-.5)*1.15; t=np.where(l>.62,3,np.where(l>.14,2,np.where(l>-.42,1,0))); ton[m]=t[m]
    for y in range(h):                                          # Nadelbueschel wehen nach links aus
        q=np.nonzero(ton[y]>=0)[0]
        if len(q) and y%3==(seed%3): 
            for j in range(1,int(r.integers(2,5))): 
                if q[0]-j>=0: ton[y,q[0]-j]=1 if j<3 else 2
    for i in range(4): b.a[ton==i]=(*g[i],255)
    b.kontur(st['dunkel']); return b.a
def sanddorn(st,seed=0):
    """silbriger Busch voller oranger Beeren"""
    G=dict(st); G['baum']=[hx(c) for c in ('#35635c','#5b8d7c','#8cb898','#c9dfb4')]; b=Bild(24,20); q=busch(G,seed); b.a[:]=q; r=np.random.default_rng(seed+4); m=q[...,3]>0; rot={hx('#e8667a'),hx('#b23a5c')}
    for y in range(20):
        for x in range(24):
            if tuple(int(v) for v in q[y,x,:3]) in rot: b.p(x,y,G['baum'][2])
    for i in range(13):
        x,y=int(r.integers(4,20)),int(r.integers(4,16))
        if m[y,x] and m[y+1,x+1]: b.p(x,y,hx('#ffc45a')); b.p(x+1,y,hx('#f08a2c')); b.p(x,y+1,hx('#f08a2c')); b.p(x+1,y+1,hx('#b8541f'))
    return b.a
HAFER=[['....a......','...ab...a..','...ab..ab..','..hab..ab.h','..h.b.hb.h.','.hb.bhhb.h.','.hbhbhbbhb.','..bbhbbbhb.','..bbbbbbb..','...bbbbbd..','....dddd...'],
       ['.......a...','..a...ab...','..ab..ab...','..ab.hab.h.','h.hb.h.bh..','.hhbhb.bhb.','.hbbhbhbhb.','..bbbbbbbb.','..bbbbbbd..','...bbbbdd..','....ddd....'],
       ['..a........','.ab....a...','.ab...ab.h.','.h.b..ab.h.','..hbh.hbhb.','h.hbhbhbhb.','.hbbbbbbhb.','.hbbhbbbbd.','..bbbbbbbd.','...bbbbbd..','....dddd...']]
def haferhalme(st,x,y,seed=0):
    """Strandhafer mit hellen Aehren"""
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),HAFER[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2],'a':hx('#e8cf8a')})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
MUSCHEL=(['.ab.','abab','.bb.'],{'a':hx('#ffe9e2'),'b':hx('#e8a99c')}); STERN=(['..o..','.oOo.','ooOoo','.oOo.','.o.o.'],{'o':hx('#f0915a'),'O':hx('#ffc78a')}); SPITZ=(['a..','ab.','bab','.bb'],{'a':hx('#f7f0da'),'b':hx('#c9ab86')})
def strandgut(z,x0,y0,seed):
    """Feld mit Strandnelken, dazwischen Muscheln"""
    r=np.random.default_rng(seed); F=[('#ffd6ea','#f08fc0','#b8588f'),('#fff','#f3d9ec','#c79fbd')]; g=KUESTE['gras']
    for i,(x,y) in enumerate(((4,5),(11,3),(17,8),(7,12),(14,15),(20,16),(2,17))):
        x+=x0+int(r.integers(-1,2)); y+=y0+int(r.integers(-1,2)); a,b,c=[hx(q if len(q)>4 else '#ffffff') for q in F[(i+seed)%2]]
        if i%4==3:
            for yy,l in enumerate(MUSCHEL[0]):
                for xx,k in enumerate(l):
                    if k!='.': z[y+yy,x+xx,:3]=MUSCHEL[1][k]
            continue
        z[y+3:y+5,x+1,:3]=g[4]; z[y+4,x,:3]=g[3]; z[y+4,x+2,:3]=g[3]
        for yy,l in enumerate(('.a.','aab','bbc','.c.')):
            for xx,k in enumerate(l):
                if k!='.': z[y+yy-1,x+xx,:3]={'a':a,'b':b,'c':c}[k]
def sandmaske(weit=30):
    """Strand rund um das Wasser, fuer boden()"""
    def m(rows,weg,wa,seed):
        h,w=wa.shape; n=rausch(w,h,13,seed+50)*.7+rausch(w,h,5,seed+51)*.3; d=distance_transform_edt(~wa); return (~wa)&(d<weit*(.45+n*1.05))
    return m
def meer(z,wa,seed=1,tiefe=34):
    """Wasser von der Brandung bis ins Tiefe, nasser Sand davor"""
    H,B=wa.shape; v=KUESTE['wasser']; p=KUESTE['weg']; d=distance_transform_edt(np.pad(wa,40,mode='edge'))[40:-40,40:-40]; l=distance_transform_edt(~wa); n=rausch(B,H,9,seed+2); n2=rausch(B,H,4,seed+3); Y,X=np.mgrid[0:H,0:B]; di=((X+Y)%2)*1.6; dd=d+(n-.5)*9+di
    z[wa,:3]=mix(v[2],hx('#1f6b9a'),.45); z[wa&(dd<tiefe),:3]=v[2]; z[wa&(dd<tiefe*.55),:3]=v[1]; z[wa&(dd<tiefe*.26),:3]=mix(v[1],v[3],.55); z[wa&(d+(n2-.5)*3<4.2),:3]=v[3]; z[wa&(d+(n2-.5)*2.2<2.1),:3]=v[4]
    s=wa&(np.abs(d+(n-.5)*7-10.5)<.75)&(n2>.42); z[s,:3]=v[4]; s=wa&(np.abs(d+(n-.5)*9-19)<.7)&(n2>.58); z[s,:3]=v[3]
    r=np.random.default_rng(seed+8)
    for y in range(5,H,8):                                      # Wellenstriche im offenen Wasser
        for x in range(0,B,14):
            xx,yy=x+int(r.integers(0,10)),y+int(r.integers(-2,3))
            if 1<yy<H-3 and xx+8<B and (d[yy,xx:xx+8]>17).all() and r.random()<.55:
                z[yy,xx+1:xx+6,:3]=v[1] if d[yy,xx]>tiefe*.6 else v[3]; z[yy+1,xx,:3]=z[yy,xx+2,:3]; z[yy+1,xx+6,:3]=z[yy,xx+2,:3]
                if r.random()<.3: z[yy,xx+2:xx+4,:3]=v[3] if d[yy,xx]>tiefe*.6 else v[4]
    na=(~wa)&(l<5.2+(n2-.5)*3); z[na,:3]=mix(p[2],hx('#8a9a8a'),.18); z[(~wa)&(l<2.1),:3]=mix(p[3],hx('#7a9090'),.25)
    return d,l
def strand(z,rows,weg,wa,seed=1,stadt=False):
    """malt Sand, Brandung und Strandfunde ueber den fertigen Boden"""
    H,B=wa.shape; p=KUESTE['weg']; d,l=meer(z,wa,seed); r=np.random.default_rng(seed+4); n=rausch(B,H,7,seed+5); X=np.arange(B)[None,:]
    s=weg&(l>6)&(l<26)&(np.abs((l+n*5)%6.5-3)<.62)&(rausch(B,H,12,seed+6)>.44); z[s,:3]=p[2]           # Rippeln im Sand
    fest=np.kron(np.array([[c in 'TBWK' for c in q] for q in rows]),np.ones((T,T)))>0; frei=weg&~fest&(l>7)
    F=[MUSCHEL,STERN,SPITZ,None,None,MUSCHEL,None,SPITZ]; da=[]
    for y,x in r.permutation(np.argwhere(frei&(l<44)))[:900]:
        if len(da)>=int(frei.sum()/900) : break
        if x>B-8 or y>H-8 or any((y-a)**2+(x-b)**2<420 for a,b in da) or not weg[y:y+6,x:x+6].all(): continue
        da.append((y,x)); f=F[len(da)%8]
        if f is None: z[y,x:x+2,:3]=KUESTE['fels'][1]; z[y+1,x:x+2,:3]=KUESTE['fels'][2]; z[y,x+3,:3]=KUESTE['fels'][0]; z[y+1,x+3,:3]=p[3]; continue
        for yy,q in enumerate(f[0]):
            for xx,k in enumerate(q):
                if k!='.': z[y+yy,x+xx,:3]=f[1][k]
    for y,x in r.permutation(np.argwhere(weg&(l>5)&(l<8)))[:7]: # Tang am Spuelsaum
        for i in range(int(r.integers(4,9))): 
            yy,xx=y+int(np.sin(i*.9)*1.3),x+i
            if 0<=yy<H-1 and xx<B and weg[yy,xx]: z[yy,xx,:3]=hx('#5f8f6a') if i%3 else hx('#3f6f5a')
def pflaster(z,maske,seed=3,F=('#efe6d2','#e0d5be','#d2c6ae','#b5a78f')):
    """rundes Hafenpflaster aus hellem Stein, ruhig gehalten, damit die Leute davor lesbar bleiben"""
    H,B=maske.shape; r=np.random.default_rng(seed); F=[hx(c) for c in F]; fuge=mix(F[2],F[3],.45); z[maske,:3]=fuge; n=rausch(B,H,26,seed+1)
    for j,y in enumerate(range(0,H,6)):
        x=-int(r.integers(0,9))
        while x<B:
            w=int(r.integers(7,12)); q=n[min(H-1,y+2),min(B-1,max(0,x+w//2))]+r.uniform(-.16,.16); c=mix(F[0],F[1],.5) if q>.66 else F[1] if q>.36 else mix(F[1],F[2],.7)
            for yy in range(y,min(H,y+5)):
                for xx in range(max(0,x),min(B,x+w-1)):
                    if maske[yy,xx] and not((yy in(y,y+4)) and xx in(x,x+w-2)): z[yy,xx,:3]=mix(c,F[0],.55) if yy==y else mix(c,F[2],.55) if yy==y+4 else c
            x+=w
    k=maske&~np.roll(maske,1,0); z[k,:3]=F[3]; z[np.roll(k,1,0)&maske,:3]=fuge
def steg(z,rows,x0,y0,x1,y1,laengs=None,wand=False):
    """Steg ueber die Felder x0..x1, y0..y1 (einschliesslich). Bohlen liegen quer zur langen Seite. wand: Kaimauer statt offener Pfaehle"""
    a,e,o,u=x0*T,(x1+1)*T,y0*T,(y1+1)*T; F=[hx(c) for c in ('#d9b78c','#b98f66','#94694a','#5d4236')]; r=np.random.default_rng(x0+y0*7); hoch=(y1-y0)>=(x1-x0) if laengs is None else laengs
    z[u:u+7,a+2:e+2,:3]=(z[u:u+7,a+2:e+2,:3]*.62).astype(np.uint8)
    for x in range(a+3,e-4,18): z[u:u+6,x:x+4,:3]=F[3]; z[u:u+5,x+1:x+3,:3]=F[2]; z[u+5:u+7,x-1:x+5,:3]=KUESTE['wasser'][4]
    if hoch:
        y=o
        while y<u:
            h=min(5,u-y); c=F[1] if r.random()<.72 else mix(F[1],F[0],.5) if r.random()<.6 else mix(F[1],F[2],.45); z[y:y+h,a:e,:3]=c; z[y,a:e,:3]=mix(c,F[0],.65); z[y+h-1,a:e,:3]=F[3] if h==5 else F[2]
            for x in (a+4,e-5): z[y+2:y+3,x,:3]=F[3]
            q=int(r.integers(8,T-6)); z[y+1:y+h-1,a+q,:3]=mix(c,F[2],.6); y+=5
    else:
        x=a
        while x<e:
            w=min(5,e-x); c=F[1] if r.random()<.72 else mix(F[1],F[0],.5) if r.random()<.6 else mix(F[1],F[2],.45); z[o:u,x:x+w,:3]=c; z[o:u,x,:3]=mix(c,F[0],.65); z[o:u,x+w-1,:3]=F[3]; 
            for y in (o+4,u-5): z[y,x+2,:3]=F[3]
            q=int(r.integers(8,(u-o)-6)); z[o+q,x+1:x+w-1,:3]=mix(c,F[2],.6); x+=5
    z[o:o+1,a:e,:3]=F[0]; z[u-2:u,a:e,:3]=F[2]; z[u-1,a:e,:3]=F[3]; z[o:u,a,:3]=F[2]; z[o:u,e-1,:3]=F[3]
def poller(moewe_=False):
    """Pfahl am Steg mit Tau, manchmal sitzt eine Moewe darauf"""
    b=Bild(14,26); o=9; b.r(4,o+3,6,12,HOLZ[1]); b.r(4,o+3,2,12,HOLZ[0]); b.r(9,o+3,1,12,HOLZ[2]); b.r(3,o+2,8,2,hx('#e8dcc0')); b.r(3,o+7,8,1,hx('#e8d8b0')); b.r(3,o+8,8,1,hx('#b39c6c')); b.r(3,o+9,8,1,hx('#e8d8b0'))
    if moewe_: b.raster(1,0,MOEWE,MF)
    b.kontur(DK); return b.a
MOEWE=['...ww......','..wWkw.....','.oowww.....','...wwww....','...wWgggg..','...wwggggkk','....wwwwk..','.....o.o...','.....o.o...']; MF={'w':hx('#ffffff'),'W':hx('#e3ebf2'),'k':DK,'o':hx('#f0a03c'),'g':hx('#aebccb')}
def moewe(rechts=False): b=Bild(13,11); b.raster(1,1,[l[::-1] for l in MOEWE] if rechts else MOEWE,MF); b.kontur(DK); return b.a
RUMPF={'rot':C('#f08a6a','#cf4f42','#93303a'),'blau':C('#7fb4e0','#3f74b0','#284a7c'),'gelb':C('#ffe28a','#eab04a','#a8702c'),'gruen':C('#8fd0a8','#4a9a78','#2c6655')}
def segelboot(f='rot',seed=0):
    """kleines Fischerboot mit gerefftem Segel, schaut nach links"""
    W,H=54,58; b=Bild(W,H); F=RUMPF[f]; g=H-5
    b.r(26,3,2,g-14,HOLZ[0]); b.r(27,3,1,g-14,HOLZ[2])                               # Mast
    b.r(10,g-20,34,2,HOLZ[1]); b.r(10,g-20,34,1,HOLZ[0]); 
    for x in range(12,43): q=np.sin((x-12)/30*np.pi); t=int(2+q*4); b.r(x,g-20-t,1,t,PAP[0] if (x//4)%2 else PAP[1]); b.p(x,g-21,PAP[2])
    for x in (17,25,33,40): b.r(x,g-26,1,7,hx('#b39c6c'))
    for i in range(9): b.r(28,4+i//2,9-i,1,F[0] if i<4 else F[1]) if i%2==0 else None
    for y in range(12):                                         # Rumpf
        q=y/11; a=int(3+q*q*8); e=int(W-4-q*q*6)
        for x in range(a,e+1):
            up=max(0,int((14-x)*.35)) if x<14 else max(0,int((x-42)*.22))
            c=PAP[0] if y<2 else F[1] if y<9 else F[2]
            if y in(2,): c=F[0]
            if y==8: c=PAP[1]
            b.p(x,g-11+y-(up if y<4 else 0),c)
    for x in (16,24,32,40): b.r(x,g-6,2,2,DK); b.p(x,g-6,GOLD[0])
    b.kontur(DK); v=KUESTE['wasser']
    for i in range(18):                                         # Wanten, duenn und ohne Umriss
        for xx,yy in ((28+i,int(6+i*1.85)),(25-i,int(6+i*1.85))):
            if b.a[yy,xx,3]==0: b.p(xx,yy,hx('#5a4a48'))
    for x in range(4,W-3): 
        if (x*5+seed)%7<5: b.p(x,g+1,v[4])
        if (x*3+seed)%8<4: b.p(x,g+2,v[3])
    return b.a
PAP=C('#fff8e8','#e8dcc4','#bfae92')
def ruderboot(f='blau'):
    """Ruderboot schraeg von oben, Riemen liegen drin"""
    W,H=46,22; b=Bild(W,H); F=RUMPF[f]; Y,X=np.mgrid[0:H,0:W]; q=(np.abs(X-22.5)/21)**2.3+(np.abs(Y-10)/8.4)**2; b.a[q<=1]=(*F[1],255); b.a[(q<=1)&(Y<8)]=(*F[0],255); b.a[(q<=1)&(Y>14)]=(*F[2],255); q2=(np.abs(X-22.5)/18)**2.3+(np.abs(Y-8.6)/5.6)**2; b.a[q2<=1]=(*HOLZ[2],255); b.a[(q2<=1)&(Y>8)]=(*HOLZ[1],255)
    for x in (12,22,32): b.r(x,4,3,10,HOLZ[0]); b.r(x+2,4,1,10,HOLZ[2])
    for i in range(30): b.p(8+i,5+i//6,PAP[1]); b.p(9+i,12-i//7,PAP[1])
    b.kontur(DK); v=KUESTE['wasser']
    for x in range(5,W-4):
        if x%6<4: b.p(x,H-1,v[4])
    return b.a
def boje():
    b=Bild(13,20); 
    for y in range(4,16): br=1.5+(y-4)*.36; b.r(int(6-br),y,int(2*br)+1,1,hx('#e0574a') if (y-4)//4%2==0 else PAP[0]); b.p(int(6+br),y,hx('#93303a'))
    b.r(5,1,3,3,KR[1]); b.p(5,1,KR[0]); b.r(1,16,11,2,HOLZ[1]); b.kontur(DK); v=KUESTE['wasser']; b.r(0,19,12,1,v[4]); return b.a
def leuchtturm():
    """steht auf einem Riff. Oben brennt keine Lampe, sondern ein grosser Meerkristall, darum leuchtet er auch ohne Waerter"""
    W,H=78,142; b=Bild(W,H); cx=38; g=H-4; F=KUESTE['fels']; Y,X=np.mgrid[0:H,0:W]; k=rausch(W,H,5,3)
    for x,y,rx,ry in ((38,g-9,34,11),(17,g-12,14,10),(60,g-11,15,10),(38,g-16,24,11)):
        nx,ny=(X-x)/rx,(Y-y)/ry; m=np.abs(nx)**2.4+np.abs(ny)**2.2<=1; l=-.5*nx-.8*ny+(k-.5)*.8; b.a[m]=(*F[2],255); b.a[m&(l>-.1)]=(*F[1],255); b.a[m&(l>.5)]=(*F[0],255); b.a[m&(l<-.7)]=(*F[3],255)
    for x,y,h,w,n,f in ((9,g-8,14,4,-.2,KR),(66,g-9,16,4.4,.15,KR),(71,g-6,10,3.4,.3,KR2),(17,g-4,9,3.4,-.1,KR2)): kristall(b,x,y,h,w,n,f)
    y0,y1=34,g-17                                               # Turm
    for y in range(y0,y1+1):
        q=(y-y0)/(y1-y0); br=10+5.5*q; rot=int((y-y0)//15)%2==1
        for x in range(int(cx-br),int(cx+br)+1):
            d=(x-cx)/br; c=(C('#f3937a','#d9573f','#b23e38','#7f2c34') if rot else C('#ffffff','#f1ece0','#d3cbbf','#a69e9a')); b.p(x,y,c[0] if d<-.58 else c[1] if d<.22 else c[2] if d<.74 else c[3])
    for y in (52,80): b.r(cx-3,y,6,9,DK); b.r(cx-2,y+1,4,7,LI[1]); b.r(cx-2,y+1,2,3,LI[0])
    b.r(cx-6,y1-13,12,14,DK); b.r(cx-5,y1-12,10,13,hx('#3f6f8f')); b.r(cx-5,y1-12,3,13,hx('#6fa0bc')); b.p(cx+2,y1-6,GOLD[0])
    b.r(cx-14,31,28,4,DK); b.r(cx-13,31,26,2,F[0]); b.r(cx-13,33,26,1,F[2])                                          # Galerie
    for x in range(cx-13,cx+13,4): b.r(x,25,1,6,DK)
    b.r(cx-13,25,26,1,DK)
    b.r(cx-9,13,18,18,DK); b.r(cx-8,14,16,16,hx('#1f4a66')); b.r(cx-8,14,3,16,hx('#7fd0dc')); kristall(b,cx,29,15,7,0,KR); kristall(b,cx-4,29,8,3,-.1,KR); kristall(b,cx+4,29,9,3.4,.1,KR)
    for i in range(10): b.r(cx-11+i,12-i,22-2*i,1,C('#5fa0b0','#33708a','#224c68')[0 if i>6 else 1])
    b.r(cx-1,0,2,4,GOLD[1]); b.kontur(DK); v=KUESTE['wasser']
    for x in range(2,W-2):
        if (x*7)%11<8: b.p(x,H-2+(1 if (x//6)%2 else 0),v[4])
    return b.a
LI=C('#fff6cf','#ffdf8a','#f0ac4a','#b96a2e')
def netzgestell():
    """Holzgestell, an dem Netze trocknen"""
    b=Bild(44,34); 
    for x in (4,37): b.r(x,4,3,28,HOLZ[1]); b.r(x,4,1,28,HOLZ[0])
    b.r(2,5,40,3,HOLZ[0]); b.r(2,7,40,1,HOLZ[2])
    for x in range(7,37):
        t=int(15+6*np.sin((x-7)/30*np.pi)); 
        for y in range(8,8+t):
            if (x+y)%4==0 or (x-y)%4==0: b.p(x,y,hx('#8fa9a0'))
        if x%6==1: b.r(x,8+t-1,3,3,hx('#f08a4a') if x%12==1 else hx('#fff3df'))
    return kont_nur(b,HOLZ)
def kont_nur(b,F):
    """Umriss nur um feste Teile, das Netz bleibt luftig"""
    k=np.zeros(b.a.shape[:2],bool); S={tuple(c) for c in F}
    for y in range(b.h):
        for x in range(b.w):
            if b.a[y,x,3] and tuple(int(v) for v in b.a[y,x,:3]) in S: k[y,x]=True
    n=np.zeros_like(k); n[1:]|=k[:-1]; n[:-1]|=k[1:]; n[:,1:]|=k[:,:-1]; n[:,:-1]|=k[:,1:]; b.a[n&(b.a[...,3]==0)]=(*DK,255); return b.a
def faesser(seed=0):
    b=Bild(24,26)
    for x,y in ((2,3),(12,8)): 
        for j in range(15): br=4.4+1.2*np.sin(j/14*np.pi); b.r(int(x+5-br),y+j,int(2*br)+1,1,HOLZ[1]); b.p(int(x+5-br),y+j,HOLZ[0]); b.p(int(x+6-br),y+j,HOLZ[0]); b.p(int(x+5+br),y+j,HOLZ[2])
        for j in (3,11): b.r(x,y+j,11,1,hx('#7f8a96'))
        b.r(x+2,y-1,7,2,HOLZ[0]); b.r(x+3,y,5,1,hx('#cfe4ee') if seed%2 else HOLZ[2])
    b.kontur(DK); return b.a
def laternenpfahl():
    """Hafenlaterne mit Kristall statt Kerze"""
    b=Bild(15,38); b.r(6,11,3,25,hx('#4a5f74')); b.r(6,11,1,25,hx('#7f97aa')); b.r(4,34,7,3,hx('#4a5f74')); b.r(4,34,7,1,hx('#7f97aa')); b.r(3,3,9,8,hx('#33708a')); b.r(4,4,7,6,hx('#1f4a66')); kristall(b,7,9,7,4,0,KR); b.r(2,2,11,2,hx('#33708a')); b.r(5,0,5,2,hx('#5fa0b0')); b.kontur(DK); return b.a
def stege(z,rows,frei=()):
    """alle zusammenhaengenden K-Felder als Stege malen"""
    lb,n=label(np.array([[c=='K' for c in r] for r in rows]))
    for i in range(1,n+1): y,x=np.nonzero(lb==i); steg(z,rows,x.min(),y.min(),x.max(),y.max())
def art(stadt=False):
    """welche Zeichnung male_ort an der Kristallkueste fuer welches Kartenzeichen nimmt"""
    import kuestenbau
    def grund(z,rows,weg,wa,seed=1):
        strand(z,rows,weg,wa,seed)
        if stadt: pflaster(z,boden.pfad&~wa,seed)
        stege(z,rows)
    return dict(st=KUESTE,baum=lambda st,x,y,rand,davor=False: windkiefer(st,(x*7+y*13)%6,flach=rand or davor),busch=lambda st,x,y: sanddorn(st,x+y),fels=lambda st,x,y: kristallfels(st,x+y*2) if (x*5+y*3)%3 else strandfels(st,x+y),
        halme=haferhalme,blumen=strandgut,grund=grund,sand=sandmaske(26 if stadt else 34),teich=False,bucht=1,flanke=lambda ziel: (lambda i: kuestenbau.steuerrad() if i else kuestenbau.anker()) if 'wrack' in ziel else None,bruecke=lambda *a: None,haus=lambda c: kuestenbau.rasthaus_kueste() if c=='H' else kuestenbau.kuestenhalle())
if __name__=='__main__':
    st=KUESTE; W=np.zeros((330,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[windkiefer(st,i) for i in range(6)]+[windkiefer(st,1,True),sanddorn(st,1),sanddorn(st,2),kristallfels(st,0),kristallfels(st,1),kristallfels(st,2),strandfels(st,1),strandfels(st,2),segelboot('rot'),segelboot('blau',2),ruderboot(),boje(),poller(),poller(True),moewe(),netzgestell(),faesser(),laternenpfahl(),leuchtturm()]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    for i in range(4):
        for u,b,xx,yy,_,_ in haferhalme(st,i+1,9): auf(W,b,xx+290,yy+90)
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
