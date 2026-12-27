"""Fluesterwald: Natur und Zugaenge. Dunkle Tannen und alte Laubbaeume, Farn statt Gras, Pilze, Laub, Wurzeln und Lichtflecken"""
from dinge import *
import haus
from scipy.ndimage import binary_closing
WALD=dict(gras=[hx(c) for c in ('#93bd7c','#6a9f6c','#5e9365','#457a57','#2e5d49')],weg=[hx(c) for c in ('#b7a07f','#9b8262','#826a50','#5f4a3b')],
    wasser=[None]+[hx(c) for c in ('#3a7f8c','#2f6e7e','#6fb0b4','#cfe9e0')],erde=[hx(c) for c in ('#86684e','#64493a','#48342d','#234751')],
    baum=[hx(c) for c in ('#173b3a','#22554d','#31735e','#569878')],stamm=[hx(c) for c in ('#8c6b58','#664b40','#46322f')],dunkel=hx('#10282c'),
    fels=[hx(c) for c in ('#a9b3b4','#7f8b92','#5b6672','#3e4656')],halm=[hx(c) for c in ('#97c477','#4a8a57','#27574a')])
LAUB=[hx(c) for c in ('#b9803f','#955c36','#cf9f4c','#7b7f3f','#a8693a')]
PILZ={'r':hx('#ff9a86'),'R':hx('#d9503f'),'D':hx('#8f2f38'),'w':hx('#fff6e6'),'s':hx('#efe2cc'),'S':hx('#bfa994'),'c':hx('#c9f7ff'),'C':hx('#6fd0e0'),'K':hx('#2f7f9c'),'g':hx('#ffe6a0'),'G':hx('#e0a24a'),'B':hx('#a0632f')}
def tanne(st,seed=0,hoch=False,klein=False):
    """Tanne aus gezackten Etagen. Am Waldrand niedrig, damit niemand dahinter verschwindet"""
    w=30; h=45 if hoch else 27 if klein else 33; b=Bild(w,h); cx=14.5; r=np.random.default_rng(seed); k=rausch(w,h,3,seed+70); v=(-.10,.02,.10,-.04,0,.06)[seed%6]
    g=[mix(c,(210,255,190),v) if v>0 else mix(c,(16,40,70),-v) for c in st['baum']]; E=[(1,15,6.5),(8,23,9.6),(16,32,12),(25,40,14)] if hoch else [(1,11,7),(6,22,12.2)] if klein else [(1,12,6.6),(7,20,10.2),(14,28,13.8)]
    for x in range(12,18):
        for y in range(h-7,h-1): b.p(x,y,st['stamm'][0 if x<14 else 1 if x<16 else 2])
    b.p(11,h-2,st['stamm'][1]); b.p(18,h-2,st['stamm'][2])
    for i,(a,e,hw) in reversed(list(enumerate(E))):
        z=[0,2,3,1,2]; o=int(r.integers(0,5)); sch=r.uniform(-.8,.8)
        for x in range(w):
            for y in range(a,e+1):
                q=(y-a)/(e-a); br=1.2+(hw-1.2)*q**.82; dx=x-cx-sch*(1-q)
                if abs(dx)>br or y>e-z[(x+o)%5]*(1 if abs(dx)<br-1 else .6): continue
                l=-.72*dx/br+(.42-q)*.75+(k[y,x]-.5)*.95; t=3 if l>.66 else 2 if l>.12 else 1 if l>-.44 else 0
                if y>=e-z[(x+o)%5]-1: t=max(0,t-1)
                b.p(x,y,g[t])
        for x in range(w):                                      # Schatten unter der Etage
            y=e-z[(x+o)%5]+1
            if i<len(E)-1 and abs(x-cx)<hw-2 and y<h and b.a[y,x,3]: b.p(x,y,g[0])
    b.kontur(st['dunkel']); return b.a
def altbaum(st,seed=0,flach=False):
    """Laubbaum mit warmem Oliv dazwischen, damit der Wald nicht einfarbig wird"""
    G=dict(st); G['baum']=[hx(c) for c in (('#2b4632','#456a3b','#6b8f45','#9db65c') if seed%2 else ('#3c4a2c','#66703a','#94934a','#c3b562'))]; return baum(G,seed,flach=flach)
def stumpf(st,seed=0):
    """Baumstumpf mit Jahresringen und Pilzen, erkennbar ein Hindernis"""
    b=Bild(26,22); s=st['stamm']; Y,X=np.mgrid[0:22,0:26]; r=np.random.default_rng(seed)
    for y in range(7,20):
        br=9.5+max(0,y-15)*.7+(1 if y>17 else 0)
        for x in range(26):
            if abs(x-12.5)<br: t=0 if x<8 else 1 if x<17 else 2; b.p(x,y,s[t] if (x*3+y)%7 else s[min(2,t+1)])
    q=((X-12.5)/9.6)**2+((Y-7)/4.6)**2; h=[hx('#e2c092'),hx('#c79c6c'),hx('#9c7350')]; b.a[q<=1]=(*h[0],255); b.a[(q<=1)&(np.sqrt(q)*4.4%1>.62)]=(*h[1],255); b.a[(q<=1)&(q>.80)]=(*h[2],255); b.a[(q<.03)]=(*h[2],255)
    m=st['baum'][3]
    for x,y in ((3,17),(4,18),(5,16),(20,18),(21,17),(6,19),(18,19)): b.p(x,y,m)
    F=('rRD','cCK','gGB')[seed%3]
    for x,y in [((19,11),(3,12)),((2,10),(18,13)),((17,10),(4,14))][seed%3]: b.raster(x,y,['.ab.','abbd','.sS.','.sS.'],{'a':PILZ[F[0]],'b':PILZ[F[1]],'d':PILZ[F[2]],'s':PILZ['s'],'S':PILZ['S']})
    b.kontur(DK); return b.a
def liegestamm(st,seed=0):
    """umgestuerzter hohler Stamm mit Moos und Farn"""
    b=Bild(28,19); s=st['stamm']; g=st['baum']
    for y in range(4,17):
        for x in range(5,27):
            t=0 if y<7 else 1 if y<13 else 2; b.p(x,y,s[t] if (y*5+x//3)%6 else s[min(2,t+1)])
    Y,X=np.mgrid[0:19,0:28]; q=((X-5.5)/4.2)**2+((Y-10)/6.6)**2; b.a[q<=1]=(*hx('#d9b585'),255); b.a[(q<=1)&(q>.72)]=(*s[1],255); b.a[q<.42]=(*hx('#33232a'),255); n=rausch(28,19,3,seed+3); m=(b.a[...,3]>0)&(Y<4+n*7)&(X>9); b.a[m]=(*g[2],255); b.a[m&(n>.55)]=(*g[3],255)
    b.raster(20,1,['.rr.','rwRR','.sS.'],PILZ); b.kontur(DK); return b.a
FARNE=[['.......h.......','...hh..hb..hh..','..h.bh.hb.hb.h.','.h.bbbhhbhbb.h.','h.b..bbhbbb..bh','..bhh.bhbb.hhb.','.h.bbbbhbbbbb.h','h.b.bbbbbbb.b..','....bbbbbbd....','.....dbbbd.....','......ddd......'],
       ['..hh.......hh..','.h.bh..h..hb.h.','h.b.bh.hbhb.b.h','..b..bbhbb..b..','.hhh.bbhbb.hhh.','h.b.bbbhbbbb.b.','..b.bbbbbbb.b.h','h...bbbbbbb....','.h.bbbbbbbbd...','...ddbbbbd.....','......ddd......'],
       ['......h........','.hh...hb...hh..','h.bh.hbb..hb.h.','..bbbhhb.hb.b..','.hb..bbhbbb..h.','h.bhh.bhbb.hhb.','..b.bbbbbbbb..h','.h..bbbbbbb.b..','...bbbbbbbdd...','....ddbbbd.....','......ddd......']]
def farnfest(z):
    """Luecken zwischen den Wedeln dunkel fuellen, damit der Busch dicht wirkt"""
    m=np.array([[c!='.' for c in l] for l in z]); f=binary_closing(np.pad(m,3),iterations=2)[3:-3,3:-3]; f[:3]=False
    return [''.join(c if c!='.' else 'd' if f[j,i] else '.' for i,c in enumerate(l)) for j,l in enumerate(z)]
FARNE=[farnfest(z) for z in FARNE]
def farnhalme(st,x,y,seed=0):
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(2+vs+i*11,1+int(r.integers(0,3)),FARNE[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2]})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def hexenring(z,x0,y0,seed):
    """Pilzkreis mit Glockenblumen, flach und begehbar"""
    r=np.random.default_rng(seed); F=[('r','R','D'),('g','G','B')][seed%2]; Y,X=np.mgrid[0:T,0:T]; q=np.hypot((X-10.5)/9.5,(Y-11.5)/8.2); m=(q<.95); p=z[y0:y0+T,x0:x0+T]; p[m&((X+Y)%2==0),:3]=(p[m&((X+Y)%2==0),:3]*.93+np.array((190,230,150))*.07).astype(np.uint8)
    for i in range(8):
        a=i*np.pi/4+.3; x,y=int(x0+10+np.cos(a)*8.6),int(y0+9+np.sin(a)*7.2); gr=i%3!=1
        for j,l in enumerate(['.ab.','abbd','.sS.'] if gr else ['ab','sS']):
            for k,c in enumerate(l):
                if c!='.': z[y+j,x+k-1,:3]=PILZ[{'a':F[0],'b':F[1],'d':F[2]}.get(c,c)]
        z[y+(3 if gr else 2),x:x+2,:3]=(z[y+(3 if gr else 2),x:x+2,:3]*.75).astype(np.uint8)
    for x,y in ((8,8),(12,11),(9,13)): z[y0+y+2:y0+y+4,x0+x,:3]=hx('#2e5d49'); z[y0+y,x0+x:x0+x+2,:3]=hx('#b9c4ff'); z[y0+y+1,x0+x-1:x0+x+2,:3]=hx('#7f8ae6')
def waldboden(z,rows,weg,wa,seed=1,licht=9):
    """Laub, Wurzeln ueber den Wegen, Moos und Lichtflecken, die durch die Kronen fallen"""
    H,B=z.shape[:2]; r=np.random.default_rng(seed); baum_=np.zeros((H,B)); fest=np.zeros((H,B),bool)
    for y,l in enumerate(rows):
        for x,c in enumerate(l):
            if c=='T': baum_[y*T:(y+1)*T,x*T:(x+1)*T]=1
            if c in 'TBW': fest[y*T:(y+1)*T,x*T:(x+1)*T]=True
    nah=gaussian_filter(baum_,14); n=rausch(B,H,9,seed+3); g=WALD['gras']; gr=~weg&~wa; X,Y=np.meshgrid(np.arange(B),np.arange(H))
    m=gr&(n>.68)&(rausch(B,H,28,seed+4)>.48); z[m,:3]=mix(g[1],g[0],.55); z[m&~np.roll(m,-1,0),:3]=g[2]
    di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.
    for _ in range(licht):                                      # Lichtflecken, mehrere kleine nebeneinander
        for _v in range(40):
            cx,cy=int(r.integers(30,B-30)),int(r.integers(30,H-30))
            if not fest[cy,cx]: break
        for _k in range(int(r.integers(3,6))):
            x,y=cx+r.normal(0,17),cy+r.normal(0,11); a,b=r.uniform(6,15),r.uniform(4,8.5); q=((X-x)/a)**2+((Y-y)/b)**2; f=q+(di-.5)*.55<1; k=np.where(weg,.10,.20)[...,None]; z[f&~wa]=np.concatenate([(z[...,:3]*(1-k)+np.array((250,246,176))*k),z[...,3:]],2)[f&~wa].astype(np.uint8)
    for _ in range(int(B*H/330)):                               # Laub, am dichtesten unter Baeumen
        x,y=int(r.integers(2,B-4)),int(r.integers(2,H-3))
        if wa[y-1:y+2,x-1:x+3].any() or r.random()>.16+nah[y,x]*1.5: continue
        c=LAUB[int(r.integers(5))]; f=int(r.integers(4)); z[y,x,:3]=c
        if f==0: z[y,x+1,:3]=c
        elif f==1: z[y+1,x+1,:3]=mix(c,(40,20,20),.25)
        elif f==2: z[y,x+1,:3]=c; z[y+1,x,:3]=mix(c,(40,20,20),.3); z[y+1,x+1,:3]=mix(c,(40,20,20),.3)
    A=[(y,x) for y,x in r.permutation(np.argwhere(gr&(nah>.22)&(nah<.62)&~fest)) if 8<x<B-8 and 8<y<H-8][:14]
    for i,(y,x) in enumerate(A):                                # kleine Pilze unter den Baeumen
        F=[('r','R','D'),('g','G','B'),('c','C','K'),('r','R','D')][i%4]
        for j,l in enumerate(['.ab.','abbd','.sS.'] if i%3 else ['ab.','sS.']):
            for k_,c in enumerate(l):
                if c!='.': z[y+j,x+k_,:3]=PILZ[{'a':F[0],'b':F[1],'d':F[2]}.get(c,c)]
    s=WALD['stamm']; W_=0; da=[]                                       # Wurzeln wachsen vom Rand in den Weg
    for y,x in r.permutation(np.argwhere(weg&~np.roll(weg,1,1)&(nah>.10)))[:60]:
        if W_>=6: break
        L=int(r.integers(12,24)); v=r.uniform(-.25,.35); P=[]
        if not weg[max(0,y-5):y+6,x:x+9].all(): continue
        for i in range(-5,L): P.append((x+i,int(round(y+i*v+np.sin(i*.45+x)*1.6))))
        if any(not(3<=a<B-3 and 3<=b<H-4) or wa[b,a] for a,b in P): continue
        if any(abs(x-a)+abs(y-b)<70 for a,b in da): continue
        W_+=1; da.append((x,y))
        for i,(a,b) in enumerate(P):
            d=1 if i<L*.6 else 0; z[b+d+1,a,:3]=WALD['weg'][3]; z[b:b+d+1,a,:3]=s[1]; z[b,a,:3]=s[0]
def saeule(i=0):
    """zwei zerbrochene Saeulen vor der Schreiberei, mit Efeu und einem eingemeisselten Buch"""
    F=[hx(c) for c in ('#d9d6c6','#b4b1a4','#878478','#5f5d5c')]; h=40 if i==0 else 27; b=Bild(20,h); o=0 if i==0 else 3
    if i==0: b.r(2,1,16,3,F[0]); b.r(2,3,16,1,F[2]); b.r(3,4,14,3,F[1]); b.r(3,6,14,1,F[3])
    for y in range(7 if i==0 else 1,h-6):
        for x in range(5,15):
            if i and y<1+abs((x*7)%5-2)+(x-5)*.35: continue
            b.p(x,y,F[0] if x<8 else F[1] if x<12 else F[2]); 
            if x in (7,10,13): b.p(x,y,F[2] if x<13 else F[3])
    b.r(3,h-6,14,3,F[1]); b.r(3,h-6,14,1,F[0]); b.r(2,h-3,16,2,F[2]); b.r(2,h-3,16,1,F[1])
    if i==0: b.raster(6,14,['BB.BB.','BwBwB.','BwBwB.','BBBBB.'],{'B':F[3],'w':F[0]})
    g=WALD['baum']; r=np.random.default_rng(i+4)
    for y in range(8 if i==0 else 5,h-3):
        x=int(9+4.5*np.sin(y*.42+i*2)); 
        for dx in range(-1,2):
            if r.random()<.8: b.p(x+dx,y,g[3] if dx<0 else g[2])
    b.kontur(DK); return b.a
def wegweiser():
    """zwei Schilder, eines nach Westen und eines nach Osten"""
    H_=haus.HOLZ; b=Bild(28,31); b.r(12,3,4,27,H_[1]); b.r(12,3,1,27,H_[0]); b.r(15,3,1,27,H_[2]); b.raster(11,0,['.mmMM.','mmMMMM'],{'m':WALD['baum'][3],'M':WALD['baum'][2]})
    for y,s in ((5,-1),(14,1)):
        for i in range(24):
            x=(2+i) if s<0 else (25-i); e=max(0,3-i)
            for j in range(e,8-e): b.p(x,y+j,DK if j in(e,7-e) or i in(0,23) else hx('#c79c6c') if j<3+e*0 and j==e+1 else hx('#a87a4c'))
        for i in (8,10,11,13,15,16,18): b.p((2+i) if s<0 else (25-i),y+3,H_[2]); b.p((2+i) if s<0 else (25-i),y+5,H_[2])
    b.kontur(DK); return b.a
def art():
    """welche Zeichnung male_ort im Fluesterwald fuer welches Kartenzeichen nimmt"""
    def b(st,x,y,rand,davor=False):
        if davor: return tanne(st,(x*7+y*13)%6,klein=True)
        k=(x*7+y*13)%11
        return altbaum(st,k%6,flach=rand) if k in(3,8) else tanne(st,k%6,hoch=not rand)
    return dict(st=WALD,baum=b,busch=lambda st,x,y: stumpf(st,x+y),fels=lambda st,x,y: liegestamm(st,x) if (x*3+y)%4==1 else fels(st,x*3+y),halme=farnhalme,blumen=hexenring,grund=waldboden,flanke=lambda ziel: saeule if 'schreiberei' in ziel else None)
