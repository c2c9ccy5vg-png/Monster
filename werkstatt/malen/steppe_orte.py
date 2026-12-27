"""Donnersteppe: die Windmuehlenruine auf dem Tafelberg und die Steppenhalle von innen"""
from innen import *
from steppe import *
from steppenbau import *
from scipy.ndimage import gaussian_filter as GF
def fernblick(H,B,F,seed=1,punkte=None):
    """Land tief unten im Dunst. F: vier Toene hell nach dunkel, punkte: Farben kleiner Baeume"""
    z=np.zeros((H,B,4),np.uint8); z[...,3]=255; n=rausch(B,H,38,seed)*.65+rausch(B,H,13,seed+1)*.35; z[...,:3]=F[1]; z[n>.58,:3]=F[0]; z[n<.38,:3]=F[2]; r=np.random.default_rng(seed+2)
    for _ in range(int(B*H/420) if punkte else 0):
        x,y=int(r.integers(2,B-5)),int(r.integers(2,H-4)); 
        if rausch_wert(n,x,y)<.60: z[y,x:x+3,:3]=punkte[0]; z[y+1,x:x+3,:3]=punkte[1]; z[y+2,x+1,:3]=punkte[1]; z[y+2,x+2:x+4,:3]=F[3]
    return z
def mini_stadt(z,x,y):
    """Donnerfeste, winzig in der Ferne"""
    F_=[mix(c,hx('#f3e2bd'),.22) for c in (LEHM[1],LEHM[2],FILZ[0],FILZ[2],BUNT['blau'][1],HOLZ[1])]; z[y+9:y+11,x:x+44,:3]=F_[1]; z[y+8,x:x+44:3,:3]=F_[0]; z[y+9,x:x+44,:3]=F_[0]
    for a in (x,x+20,x+42): z[y+5:y+11,a:a+3,:3]=F_[0]; z[y+5:y+11,a+2,:3]=F_[1]
    for a,e in ((x+6,y+3),(x+13,y+4),(x+27,y+3)): z[e+2:e+5,a:a+7,:3]=F_[2]; z[e+1,a+1:a+6,:3]=F_[2]; z[e,a+2:a+5,:3]=F_[3]; z[e+2:e+5,a+5:a+7,:3]=F_[3]; z[e+3:e+5,a+3,:3]=F_[4]
    a=x+36; z[y-4:y+7,a:a+4,:3]=F_[0]; z[y-4:y+7,a+3,:3]=F_[1]; z[y-6:y-4,a:a+4,:3]=F_[4]
    for i in range(-5,6): z[y-3+i,a+1+i,:3]=F_[5]; z[y-3-i,a+1+i,:3]=F_[5]
def rausch_wert(n,x,y): return n[min(n.shape[0]-1,y),min(n.shape[1]-1,x)]
def plateau(z,M,oben,F,hoehe=40,seed=3,saum=None):
    """Hochflaeche M ueber dem Fernblick: Oberseite wird aus oben uebernommen, darunter faellt eine geschichtete Felswand ab"""
    H,B=M.shape; n=rausch(B,H,6,seed)*.6+rausch(B,H,3,seed+1)*.4; nx=np.repeat(rausch(B,2,19,seed+2)[:1]*.75+rausch(B,2,5,seed+3)[:1]*.25,H,0); lauf=np.full(B,999); d=np.zeros((H,B),int)
    for y in range(H): lauf=np.where(M[y],0,lauf+1); d[y]=lauf
    tief=hoehe*(.80+.42*nx); w=(~M)&(d<=tief)&(d>0); s=(d+(n*5)).astype(int); rippe=rausch(B,2,3,seed+4)[0][None,:]*1.1-.25; l=.62-d/hoehe*.62+(n-.5)*.55+(rippe-.3)*.5
    t=np.where(l>.60,0,np.where(l>.26,1,np.where(l>-.08,2,3))); 
    for i in range(4): z[w&(t==i),:3]=F[i]
    z[w&(s%11==0),:3]=F[3]; z[w&(s%11==1)&(n>.45),:3]=F[0]; u=w&~np.roll(w,-1,0)&~M; z[u,:3]=F[3]; z[w&(d<=2),:3]=F[3]
    sch=(~M)&~w&(d<tief+13)&(d<900); z[sch,:3]=(z[sch,:3]*.84).astype(np.uint8); r=np.random.default_rng(seed+6)
    for y,x in np.argwhere(w&~np.roll(w,-1,0)&~M):               # Schutt am Fuss der Wand
        if r.random()<.30 and y+3<H: k_=int(r.integers(1,4)); z[y+1:y+1+k_,x:x+k_+1,:3]=F[int(r.integers(1,3))]; z[y+k_,x:x+k_+1,:3]=F[3]
    z[M]=oben[M]; k=M&~(np.roll(M,1,1)&np.roll(M,-1,1)&np.roll(M,1,0)); z[k,:3]=F[0]; k=M&~np.roll(M,-1,1); z[k,:3]=F[2]; k=M&~np.roll(M,-1,0); z[k,:3]=F[0]; k2=np.roll(k,-1,0)&M; z[k2,:3]=mix(F[0],F[1],.5)
    if saum is not None: k=M&~GF(M.astype(float),2.2).__gt__(.80); z[k&(n>.48),:3]=saum
    return z
def sternboden(z,x0,y0,x1,y1,seed=4):
    """Mosaik des Nachthimmels, eine Bahn ist rot nachgezogen"""
    Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; cx,cy=(x0+x1)/2,(y0+y1)/2; q=((X-cx)/((x1-x0)/2))**2+((Y-cy)/((y1-y0)/2))**2; N=[hx(c) for c in ('#5f7fc0','#34508f','#25396c','#1a2750')]; n=rausch(z.shape[1],z.shape[0],10,seed)
    z[q<=1.0,:3]=GOLD[1]; z[q<=.93,:3]=GOLD[2]; m=q<=.90; z[m,:3]=N[1]; z[m&(n>.62),:3]=mix(N[1],N[0],.35); z[m&(n<.36),:3]=N[2]; g=m&(((X//11)+(Y//11))%2==0); z[g,:3]=(z[g,:3]*.93).astype(np.uint8); fu=m&((X%11==0)|(Y%11==0)); z[fu,:3]=N[2]
    r=np.random.default_rng(seed)
    for _ in range(46):
        x,y=int(r.integers(x0+4,x1-4)),int(r.integers(y0+3,y1-3))
        if q[y,x]<.84: z[y,x,:3]=hx('#dfe9ff') if r.random()<.6 else hx('#8fb0e8')
    def linie(P,c):
        for (a,b),(e,f) in zip(P,P[1:]):
            k=max(abs(e-a),abs(f-b))
            for i in range(k+1): z[int(round(b+(f-b)*i/k)),int(round(a+(e-a)*i/k)),:3]=c
    B_=[[(.16,.45),(.24,.28),(.33,.42),(.40,.30)],[(.52,.70),(.60,.55),(.70,.66),(.66,.84),(.52,.70)],[(.74,.22),(.82,.38),(.88,.55)]]
    for P in B_: linie([(int(x0+(x1-x0)*a),int(y0+(y1-y0)*b)) for a,b in P],hx('#7f97cf')) 
    for P in B_:
        for a,b in P: x,y=int(x0+(x1-x0)*a),int(y0+(y1-y0)*b); z[y-1:y+2,x,:3]=GOLD[0]; z[y,x-1:x+2,:3]=GOLD[0]
    P=[(int(x0+(x1-x0)*a),int(y0+(y1-y0)*b)) for a,b in ((.08,.60),(.20,.74),(.36,.72),(.47,.55),(.49,.30))]; linie(P,hx('#e0574a')); x,y=P[-1]
    for dx,dy in ((0,-3),(0,-2),(0,2),(0,3),(-3,0),(-2,0),(2,0),(3,0),(-1,-1),(1,1),(-1,1),(1,-1),(0,0),(0,1),(0,-1),(1,0),(-1,0)): z[y+dy,x+dx,:3]=hx('#ffe9a8') if abs(dx)+abs(dy)<2 else hx('#ffb45a')
def linsen():
    """grosse Linsen in Messingringen, fuer etwas gebaut, das nur alle paar Generationen erscheint"""
    W,H=60,52; b=Bild(W,H); g=H-3; Y,X=np.mgrid[0:H,0:W]
    for x,y,rr,b0 in ((23,20,17,30),(47,31,10,12)):
        for s in (-1,0,1): [b.r(int(x+s*(j/(g-y))*8)-1,y+j,3,1,GOLD[2] if s>0 else GOLD[1]) for j in range(rr-2,g-y+1)]
        q=np.hypot(X-x,(Y-y)); b.a[q<=rr]=(*GOLD[1],255); b.a[(q<=rr)&(X+Y<x+y-rr*.5)]=(*GOLD[0],255); b.a[(q<=rr)&(X+Y>x+y+rr*.7)]=(*GOLD[2],255); G=C('#e8fbff','#a9dff0','#6bb0d8','#3f7fb4'); m=q<=rr-3; b.a[q<=rr-2]=(*GOLD[3],255); b.a[m]=(*G[1],255); b.a[m&(X+Y<x+y-rr*.25)]=(*G[0],255); b.a[m&(X+Y>x+y+rr*.45)]=(*G[2],255); b.a[m&(np.abs(X-Y-x+y)<1.2)&(q>3)]=(*G[0],255)
    b.r(4,g,52,3,HOLZ[1]); b.r(4,g,52,1,HOLZ[0]); b.kontur(DK); return b.a
def kartenbrett():
    """Tafel mit Sternkarten"""
    b=Bild(34,38); [b.r(x,20,3,16,HOLZ[1]) or b.r(x,20,1,16,HOLZ[0]) for x in (6,25)]; b.r(2,3,30,22,HOLZ[1]); b.r(2,3,30,2,HOLZ[0]); b.r(4,6,26,17,hx('#e9d8b0')); b.r(4,21,26,2,hx('#c4ab7c')); b.r(18,7,11,14,hx('#34508f')); 
    for x,y in ((7,9),(10,12),(14,10),(12,17),(8,18)): b.r(x-1,y,3,1,hx('#7a5a40')); b.r(x,y-1,1,3,hx('#7a5a40'))
    for i,(x,y) in enumerate(((6,16),(8,15),(9,14),(11,14),(13,13),(15,14),(16,12))): b.p(x,y,hx('#e0574a')); b.p(x+1,y,hx('#e0574a'))
    for x,y in ((20,9),(24,12),(27,9),(21,16),(26,18)): b.p(x,y,GOLD[0]); b.p(x+1,y,GOLD[0])
    b.kontur(DK); return b.a
def journaltisch():
    b=Bild(34,30); b.r(3,13,28,5,HOLZ[1]); b.r(3,13,28,2,HOLZ[0]); [b.r(x,18,4,10,HOLZ[1]) or b.r(x,18,1,10,HOLZ[0]) for x in (5,25)]; b.r(9,18,16,4,HOLZ[2]); b.r(7,9,10,5,hx('#fff6e0')); b.r(17,9,10,5,hx('#e6d6b4')); b.r(16,9,1,5,hx('#a8906a')); [b.r(9,y,6,1,hx('#8a7a6a')) for y in (10,12)]; [b.r(19,y,5 if y==10 else 3,1,hx('#8a7a6a')) for y in (10,12)]; b.r(27,4,2,9,PAP[0]); b.r(4,8,3,5,hx('#3a3650')); b.kontur(DK); return b.a
def ruinenturm(): 
    """Turm der alten Muehle: Haube weg, Mauerkrone zerbroechelt"""
    W,H=78,126; b=Bild(W,H); turm(b,38,H-2,False,7,20,29); r=np.random.default_rng(5); n=rausch(W,2,6,3)[0]
    for x in range(W): b.a[:int(30+n[x]*18),x]=0
    b.r(15,52,46,4,HOLZ[1]); b.r(15,52,20,1,HOLZ[0]); b.a[44:52,30:70]=0; b.a[52:56,44:58]=0
    Y,X=np.mgrid[0:H,0:W]; m=((np.abs(X-37.5)<=9)&(Y>=H-22))|(np.hypot(X-37.5,Y-(H-22))<=9); b.a[m]=(*hx('#2e2228'),255); k=m&~np.roll(m,1,1); b.a[k]=(*LEHM[3],255)
    for _ in range(30):
        x,y=int(r.integers(14,62)),int(r.integers(56,H-6)); 
        if b.a[y,x,3] and not m[y,x]: b.r(x,y,5,3,LEHM[3] if r.random()<.5 else mix(LEHM[2],LEHM[3],.5)); b.r(x,y,5,1,LEHM[1])
    b.kontur(DK); return b.a
def ruinenbrocken(seed=0):
    b=Bild(28,22); r=np.random.default_rng(seed); 
    for x,y,w,h in ((3,9,11,9),(13,6,12,12),(8,13,10,6)): b.r(x,y,w,h,LEHM[1]); b.r(x,y,w,2,LEHM[0]); b.r(x+w-3,y,3,h,LEHM[2]); b.r(x,y+h-2,w,2,LEHM[3]); b.r(x+3,y+4,5,1,LEHM[2])
    b.kontur(DK); return b.a
MUEHLE_SPERR=[[x,2] for x in (6,7)]
def windmuehle(hauptfigur=None,ebenen=False,winkel=12.,leute_an=True):
    o=ORTE['donnersteppe_windmuehle']; rows=o['rows']; H,B=18*T,22*T; g=STEPPE['gras']; p=STEPPE['weg']; F=STEPPE['fels']
    z=fernblick(H,B,[mix(hx(c),hx('#f3e2bd'),.30) for c in ('#e6d79a','#d9c684','#c9b270','#b39a5c')],7,[mix(hx('#8f9a52'),hx('#f3e2bd'),.25),mix(hx('#6f7a42'),hx('#f3e2bd'),.2)])
    mini_stadt(z,58,262)
    begeh=np.kron(np.array([[c!='T' for c in r] for r in rows]).astype(float),np.ones((T,T))); raum_=np.zeros((H,B),bool); raum_[1*T:5*T,3*T+8:13*T+14]=True
    M=GF(begeh,6.5)+(rausch(B,H,17,3)-.5)*.62>.34; M|=begeh>0; M|=raum_; M[1*T:6*T+4,13*T:18*T+2]=True; M=ohne_flecken(M,300)
    R=[''.join('P' if c in 'D' else c if c!='T' else '.' for c in r).replace('O','.') for r in rows]; W=[(11,16),(11,15),(12,15),(12,14),(13,14),(13,13),(14,13),(15,13),(15,12),(16,12),(16,11),(16,10),(16,9),(15,9),(15,8),(14,8),(13,8),(13,7),(12,7),(12,6),(11,6),(11,5),(11,4),(10,4)]
    Rw=[''.join('P' if (x,y) in W else c for x,c in enumerate(r)) for y,r in enumerate(R)]; ob,weg,wa=boden(Rw,STEPPE,seed=12); steppenboden(ob,rows,weg,wa,seed=6); z=plateau(z,M,ob,F,44,5,mix(g[1],F[0],.5))
    # Sternwarte: Lehmwaende, Himmelsmosaik
    y0,y1,x0,x1=2*T,5*T,4*T,13*T; z[y0-6:y1+3,x0-6:x1+3]=hallenboden(['.'*22]*18,dict(boden=C('#ead9bd','#d6c09f','#b99e7e','#8a705a')),seed=3)[y0-6:y1+3,x0-6:x1+3]; sternboden(z,x0+8,y0+4,x1-24,y1-3)
    O=[]; b=Bild(x1-x0+16,34); lehmwand(b,0,6,b.w,28,3); n=rausch(b.w,2,7,8)[0]
    for x in range(b.w): e=int(3+n[x]*9); b.a[:e,x]=0; b.p(x,e,LEHM[0]); b.p(x,e+1,LEHM[0])
    borte(b,0,b.w-1,27,BUNT['blau'],h=5)
    for x in (30,72,150,182): b.r(x-8,13,16,12,HOLZ[2]); b.r(x-7,14,14,10,hx('#e9d8b0') if x!=72 else hx('#34508f')); [b.p(x-5+i*3,16+(i*5)%6,hx('#e0574a') if x==150 else hx('#8a6a4c') if x!=72 else GOLD[0]) for i in range(4)]
    b.r(104,12,16,14,DK); b.r(105,13,14,12,hx('#bfe4f0')); b.r(105,13,14,4,hx('#eefaff')); b.r(111,13,1,12,HOLZ[1]); b.kontur(DK); O.append([y0,b.a,x0-8,y0-34,0,0]); z[y0:y0+5,x0:x1,:3]=(z[y0:y0+5,x0:x1,:3]*.74).astype(np.uint8)
    for x,s in ((x0-9,0),(x1,1)):                                # Seitenwaende, rechts mit Bresche zum Pfad
        h=(y1-y0+14) if s==0 else 26; b=Bild(10,h); lehmwand(b,0,0,10,h,4+s,[mix(c,(255,240,210),.10) for c in LEHM]); b.r(0,0,2,h,LEHM[0]); b.r(8,0,2,h,LEHM[2]); b.kontur(DK); O.append([y0+(h-12) if s else y1+2,b.a,x,y0-10,0,0])
    b=Bild(6*T+8,14); lehmwand(b,0,3,b.w,11,9); n=rausch(b.w,2,6,18)[0]
    for x in range(b.w): e=int(n[x]*7); b.a[:e,x]=0; b.p(x,e,LEHM[0])
    b.kontur(DK); O.append([y1+12,b.a,x0-9,y1-1,0,0])              # niedriger Mauerrest vorn
    t_=ruinenturm(); O.append([6*T-1,t_,14*T-4,6*T-t_.shape[0]+2,0,0]); f=fluegel(winkel,fehlt=(2,)); 
    if not ebenen: O.append([6*T,f,14*T+34-f.shape[1]//2,6*T-t_.shape[0]+2+44-f.shape[0]//2,0,0])
    O.append([3*T-2,linsen(),6*T-3,3*T-51,0,0]); O.append([4*T-2,kartenbrett(),5*T-6,4*T-38,10,3]); O.append([4*T-1.5,journaltisch(),8*T-6,4*T-29,10,3])
    for (x,y),b in {(11,7):ruinenbrocken(1),(15,8):fluegelrest(),(16,13):sandstein(STEPPE,3),(14,14):ovoo(STEPPE,1)}.items(): O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,10,4])
    pfeil(z,11*T+11,17*T-8,'s')
    if leute_an and not ebenen:
        for q in o['trainer']+[n for n in o['npc'] if n.get('kind')!='shelf']: b,m=figurbild(q.get('name') or q.get('n')); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur and not ebenen: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.78)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
# ============================ Steppenhalle ============================
WAND=C('#e79c72','#c4704f','#984d3c','#68332f')
def windfeld(z,x,y,r,phase=0,nur=False):
    """Rost im Boden, durch den der Wind blaest, mit Pfeilen in Schubrichtung"""
    p=np.zeros((T,T,3),np.uint8); p[:]=hx('#7fa9b8'); p[::4]=hx('#5f8a9c'); p[1::4]=hx('#a5cad4'); p[0]=p[-1]=hx('#4a6f82')
    for k in (0,11):
        for i in range(5):
            xx=(3+k+i+phase)%T
            for s in (-1,1):
                for d in (0,1): p[11+s*(5-i)+(0 if s>0 else 0),(xx+d)%T]=hx('#f7ffff')
    q={'>':p,'<':p[:,::-1],'v':p.transpose(1,0,2),'^':p.transpose(1,0,2)[::-1]}[r]; z[y*T:(y+1)*T,x*T:(x+1)*T,:3]=q
def teppich_wand(b,x,y,f,f2,w=26,h=17):
    b.r(x,y,w,h,DK); b.r(x+1,y+1,w-2,h-2,f[1]); b.r(x+1,y+1,w-2,1,f[0]); b.r(x+3,y+3,w-6,h-6,f2[1]); 
    for i in range(3): xx=x+w//2-9+i*8; b.raster(xx,y+5,['..a..','.aba.','ab.ba','.aba.','..a..'],{'a':FILZ[0],'b':GOLD[0]})
    for i in range(x+1,x+w-1,2): b.p(i,y+h,FILZ[1])
def steppenhalle_innen(hauptfigur=None,leute_an=True,ebenen=False):
    o=ORTE['halle3']; rows=o['rows']; H,B=18*T,22*T; f=C('#f3dcb4','#e6c897','#cfa876','#a37c54'); z=np.zeros((H,B,4),np.uint8); z[...,:3]=f[2]; z[...,3]=255; r=np.random.default_rng(4); n=rausch(B,H,24,3)
    for y in range(0,H,11):                                      # Ziegelboden im Fischgraet
        for x in range(-22,B,22):
            for k,(dx,dy,w,h) in enumerate(((0,0,11,5),(0,6,11,5),(11,0,5,11),(17,0,5,11))):
                c=f[1] if r.random()<.6 else mix(f[1],f[0],.5) if r.random()<.5 else mix(f[1],f[2],.35); a=x+dx+((y//11)%2)*11; e=y+dy
                z[e:e+h,max(0,a):max(0,a+w),:3]=c; z[e:e+1,max(0,a):max(0,a+w),:3]=mix(c,f[0],.6); z[e+h-1+(1 if h==5 else 0):e+h+(1 if h==5 else 0),max(0,a):max(0,a+w),:3]=f[2]; z[e:e+h,max(0,a+w-1):max(0,a+w),:3]=f[2]
    d=n>.62; z[d,:3]=(z[d,:3]*.95).astype(np.uint8)
    for y in range(18):
        for x in range(22):
            if rows[y][x] in '<>^v' and not ebenen: windfeld(z,x,y,rows[y][x])
            elif rows[y][x] in '<>^v': windfeld(z,x,y,rows[y][x])
    # Ilkas Platz: runder Teppich mit Blitz
    Y,X=np.mgrid[0:H,0:B]; q=np.hypot((X-10.5*T)/1.9,(Y-2.62*T)); BL,RO=BUNT['blau'],BUNT['rot']
    for r_,c in ((32,RO[1]),(30.4,GOLD[1]),(29,RO[1]),(25,FILZ[0]),(23.6,BL[1]),(13,GOLD[0]),(12,BL[2])): z[(q<=r_)&(Y<4*T-1)&(Y>=T),:3]=c
    a=np.arctan2((Y-2.62*T),(X-10.5*T)/1.9); m=(q<=29)&(q>25)&(np.floor(a/np.pi*22)%2==0)&(Y<4*T-1); z[m,:3]=FILZ[0]; m=(q<=22.4)&(q>14)&(np.floor(a/np.pi*8+.5)%2==0)&(np.abs(q-18)<2.4); z[m,:3]=GOLD[0]
    ww=np.kron(np.array([[c=='B' for c in q_] for q_ in rows]),np.ones((T,T)))>0; s=(~ww)&(np.roll(ww,4,1)|np.roll(ww,5,0)); z[s,:3]=(z[s,:3]*.76).astype(np.uint8); O=[]
    lehmwand_=lambda b,x,y,w,h,sd: lehmwand(b,x,y,w,h,sd,WAND)
    b=Bild(B,H); lehmwand(b,0,0,B,H,9,[mix(c,WAND[0],.25) for c in WAND]); dk=b.a; m=np.zeros_like(ww)
    for y in range(18):
        for x in range(22):
            if rows[y][x]=='B' and not frei(rows,x,y+1): m[y*T:(y+1)*T,x*T:(x+1)*T]=True
    z[m]=dk[m]; di=distance_transform_edt(np.pad(ww,1,constant_values=True))[1:-1,1:-1]; z[m&(di<=3),:3]=WAND[0]; z[m&(di<=1.01),:3]=DK
    for y in range(18):
        x=0
        while x<22:
            if rows[y][x]=='B' and frei(rows,x,y+1):
                e=x
                while x<22 and rows[y][x]=='B' and frei(rows,x,y+1): x+=1
                W=(x-e)*T; HW=HOCHW if y==0 else 24; o_=HW-22; b=Bild(W,HW); lehmwand(b,0,0,W,HW,e+y*3,[mix(c,WAND[0],.25) for c in WAND]); b.r(0,0,W,1,DK); b.r(0,1,W,2,WAND[0]); lehmwand(b,0,o_+3,W,19,e*3+y,WAND); b.r(0,o_+2,W,1,WAND[3]); b.r(0,o_+3,W,2,mix(WAND[3],WAND[2],.4)); borte(b,0,W-1,HW-7,BL if (e+y)%2 else BUNT['gruen'],h=5); b.r(0,HW-2,W,2,mix(WAND[3],(20,14,34),.4))
                if y==0:
                    m_=10*T+11-e*T
                    for k,xx in enumerate((34,96,W-122,W-60)): teppich_wand(b,xx,8,*((RO,BL) if k%3 else (BL,BUNT['orange'])))
                    for xx in (76,140,W-141,W-77): b.r(xx-1,9,4,8,DK); b.r(xx,10,2,6,LI[1]); b.p(xx,11,LI[0])
                    b.r(m_-15,7,30,21,DK); b.r(m_-14,8,28,19,BUNT['orange'][2]); b.r(m_-14,8,28,1,GOLD[0]); b.r(m_-14,26,28,1,GOLD[1]); b.r(m_-14,8,1,19,GOLD[0]); b.r(m_+13,8,1,19,GOLD[1]); b.raster(m_-7,10,['.G.....G.....G','.GG...GGG...GG','.GGG.GGGGG.GGg','.GGGGGGGGGGGgg','.GGRGGGbGGGRgg','.GGGGGGGGGGGgg','.ggggggggggggg'],{'G':GOLD[0],'g':GOLD[1],'R':hx('#e0495f'),'b':hx('#7fc4e0')}); b.raster(m_-3,18,['...GG..','..GG...','.GGGG..','...GG..','..GG...','..G....'],{'G':GOLD[0]})
                elif W>=3*T:
                    for xx in range(24,W-12,47): b.r(xx-1,7,4,8,DK); b.r(xx,8,2,6,LI[1]); b.p(xx,9,LI[0])
                    for xx in range(47,W-20,47): 
                        Y2,X2=np.mgrid[0:HW,0:W]; q2=np.hypot(X2-xx,Y2-11); b.a[q2<=5.4]=(*DK,255); b.a[q2<=4.4]=(*KUPFER[1],255); b.a[q2<=2.8]=(*hx('#24404e'),255)
                O.append([(y+1)*T-6 if y==0 else (y+1)*T-19,b.a,e*T,(y+1)*T-HW,0,0]); continue
            x+=1
    z[16*T+1:17*T,10*T+2:12*T-2,:3]=hx('#8c2f36'); z[16*T+3:17*T-1,10*T+4:12*T-4,:3]=RO[1]; pfeil(z,11*T,17*T-7,'s')
    if ebenen: return z,O
    if leute_an:
        for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,14)+1,int(u)-2,rx,ry,.74)
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
if __name__=='__main__':
    import sys
    z=windmuehle(hauptfigur=(haupt('m','r',muetze=True),12,8,14)) if len(sys.argv)<2 else steppenhalle_innen(hauptfigur=(haupt('m','r',muetze=True),10,14,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
