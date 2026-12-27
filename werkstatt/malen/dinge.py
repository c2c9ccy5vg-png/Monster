"""Alles, was in der Landschaft steht: Felsen, Huegel, hohes Gras, Zugaenge, Schranke, Bruecke quer, Reetdachhaus"""
from welt import *
from haus import *
def fels(st,seed=0,moos=True):
    w,h=26,22; b=Bild(w,h); Y,X=np.mgrid[0:h,0:w]; k=rausch(w,h,5,seed+3); ton=np.full((h,w),-1); r=np.random.default_rng(seed)
    F=st.get('fels',STEIN)
    for cx,cy,rx,ry in [(15+r.uniform(-1,1),9,6.5,6.5),(9,12+r.uniform(-1,1),7,7),(16,14,7.5,6)]:
        nx,ny=(X-cx+.5)/rx,(Y-cy)/ry; m=(np.abs(nx)**2.4+np.abs(ny)**2.4)<=1; l=-.55*nx-.80*ny+(k-.5)*.35; t=np.where(l>.52,0,np.where(l>-.05,1,np.where(l>-.62,2,3))); ton[m]=t[m]
    for i in range(4): b.a[ton==i]=(*F[i],255)
    if moos:
        n=rausch(w,h,4,seed+9); g=st['baum']; da=ton>=0; oben=np.where(da.any(0),da.argmax(0),99); tief=Y-oben[None,:]
        m=da&(tief<2.2+n*4.5)&(X>5)&(X<w-6); b.a[m]=(*g[2],255); b.a[m&(tief<1+n*2.4)]=(*g[3],255)
    for x,y,l in [(8,13,3),(17,12,2)]:
        for i in range(l): b.p(x+i,y+i,F[3]) if ton[y+i,x+i]>=0 else None
    b.kontur(DK); return b.a
def huegel(z,x0,y0,n,st,seed=0):
    """sanfte Kuppe ueber n Kacheln, man geht darueber"""
    g=st['gras']; bw,cy=n*T,y0+12; cx=x0+bw/2; Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; k=rausch(z.shape[1],z.shape[0],5,seed+4)
    q=((X-cx+.5)/(bw/2-1.5))**2+((Y-cy)/8.6)**2+(k-.5)*.12; m=q<=1
    l=-.45*(X-cx)/(bw/2)-.9*(Y-cy)/8.6
    z[m&(l>.48),:3]=mix(g[1],g[0],.7); z[m&(l>.80),:3]=mix(g[0],(255,255,235),.20); z[m&(l<-.44),:3]=g[2]; z[m&(l<-.66),:3]=g[3]
    rand=m&~np.roll(m,-1,0)&(Y>cy-2); z[rand,:3]=g[4]
    r=np.random.default_rng(seed+8)
    for i in range(n*3+1):                                       # Grasbueschel am Fuss
        x=int(x0+5+i*(bw-10)/(n*3)+r.integers(-1,2)); u=(x-cx)/(bw/2-1.5); y=int(cy+8.6*np.sqrt(max(0,1-u*u)))
        for dx,dy,c in ((0,0,g[4]),(0,-1,g[4]),(-1,-2,g[4]),(1,-2,g[4]),(-2,-3,g[3]),(2,-3,g[3])):
            if 0<=y+dy<z.shape[0] and 0<=x+dx<z.shape[1]: z[y+dy,x+dx,:3]=c
HALME=[['...h...h...','...hb..hb..','h..hb.hbb.h','hb.hbbhb.hb','.hb.hbbbhb.','.hbbhbbhbb.','..hbbbbhbd.','..bbbbbbbd.','...bbbbbd..','...dbbbd...','....ddd....'],
       ['.....h.....','..h..hb..h.','..hb.hb.hb.','h.hbbhb.hbh','hb.hbhbhb.b','.hbhbbbhbb.','.hbbhbbhbd.','..hbbbbbbd.','..dbbbbbd..','...dbbbd...','....ddd....'],
       ['..h....h...','..hb..hb..h','.h.hb.hb.hb','.hbhbhbbhb.','h.hbhbbhbb.','hbhbbbhbbd.','.hbbhbbbbd.','..bbbbbbd..','..dbbbbbd..','...dbbbd...','....ddd....']]
def hochgras(z,st,felder,seed=1):
    """dunkler Grund mit weichem Rand unter dem hohen Gras"""
    h,w=z.shape[:2]; m=np.zeros((h,w))
    for x,y in felder: m[y*T:(y+1)*T,x*T:(x+1)*T]=1
    q=gaussian_filter(m,2.4)+(rausch(w,h,5,seed+40)-.5)*.35>.5; g=st.get('unterhalm') or st['gras'][3:5]; z[q,:3]=g[0]; n=rausch(w,h,4,seed+41); z[q&(n>.6),:3]=g[1]
def halme(st,x,y,seed=0):
    """zwei versetzte Reihen Bueschel, die vordere verdeckt die Beine"""
    g=st['gras']; t=st.get('halm') or [mix(g[0],(255,255,220),.10),mix(g[3],g[4],.35),mix(g[4],hx('#17352b'),.42)]; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]           # acht Fassungen reichen und halten das Paket klein
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),HALME[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2]})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
# ------------------------------------------------ Zugaenge
def loch(z,x0,y0,st):
    """Erdloch mit Stufen, fuehrt in die Hoehle hinab"""
    e=st['erde']; F=st.get('fels',STEIN); cx,cy=x0+11,y0+12; Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]
    for rx,ry,c in ((12.5,10.5,DK),(11.5,9.6,F[2]),(9.6,7.8,DK),(8.8,7.0,hx('#1a1424'))):
        m=((X-cx+.5)/rx)**2+((Y-cy)/ry)**2<=1; z[m,:3]=c
    m=(((X-cx+.5)/11.5)**2+((Y-cy)/9.6)**2<=1)&(((X-cx+.5)/9.6)**2+((Y-cy)/7.8)**2>1); z[m&(X+Y*1.4<cx+cy*1.4-6),:3]=F[0]; z[m&(np.abs(X+Y*1.4-cx-cy*1.4)<6),:3]=F[1]
    a=np.arctan2(Y-cy,X-cx); 
    for w in np.linspace(-3.1,3.1,11): z[m&(np.abs(a-w)<.06),:3]=F[3]
    for i in range(4): z[cy-5+i*3:cy-3+i*3,cx-5+i:cx+5-i,:3]=mix(F[1],hx('#1a1424'),.18+i*.22); z[cy-5+i*3,cx-5+i:cx+5-i,:3]=mix(F[0],hx('#1a1424'),.10+i*.22)
def pfosten(st=None):
    """Torpfosten mit Blumenkranz"""
    b=Bild(18,30); b.r(6,5,6,24,HOLZ[1]); b.r(6,5,2,24,HOLZ[0]); b.r(10,5,2,24,HOLZ[2]); b.r(5,3,8,3,HOLZ[0]); b.r(5,5,8,1,HOLZ[2])
    Y,X=np.mgrid[0:30,0:18]; q=(X-8.5)**2+(Y-14)**2; m=(q<=6.6**2)&(q>3.2**2); b.a[m]=(*GRUEN[1],255); b.a[m&(X+Y<21)]=(*GRUEN[0],255); b.a[m&(X+Y>26)]=(*GRUEN[2],255)
    for x,y,c in [(4,11,0),(9,8,1),(13,12,2),(12,18,0),(6,18,1)]:
        a=[('#fff6d0','#f5b83d'),('#ffe3ec','#f07f9f'),('#ffffff','#cfd9ea')][c]
        for dx,dy in ((0,-1),(-1,0)): b.p(x+dx,y+dy,hx(a[0]))
        for dx,dy in ((1,0),(0,1)): b.p(x+dx,y+dy,hx(a[1]))
        b.p(x,y,hx('#ffd75e'))
    b.kontur(DK); return b.a
HS=[hx(c) for c in ('#d3dbe6','#a4b0c4','#75819b','#4a5270')]            # kuehler, heller Stein
RU=[hx(c) for c in ('#e6fdff','#8feaf6','#3fb2d4')]                      # Runenlicht
RUNEN=[['..#..','.###.','#.#.#','..#..','..#..'],['#...#','.#.#.','..#..','.#.#.','#...#'],['.###.','#...#','#.#.#','#...#','.###.'],['..#..','.#.#.','#...#','.#.#.','..#..'],['#.#.#','#.#.#','.###.','..#..','..#..'],
       ['.##..','#..#.','...#.','..#..','.####'],['..#..','..##.','..#.#','..##.','..#..'],['#...#','##..#','#.#.#','#..##','#...#'],['.#.#.','#####','.#.#.','#####','.#.#.']]
def steinform(b,m,seed,licht=.0):
    """Maske plastisch schattieren, Licht links oben, mit Rissen"""
    h,w=m.shape; Y,X=np.mgrid[0:h,0:w]; k=rausch(w,h,5,seed+1)*.6+rausch(w,h,3,seed+2)*.4; L=np.zeros((h,w))
    for y in range(h):
        q=np.nonzero(m[y])[0]
        if len(q): a,e=q[0],q[-1]+1; L[y]=-(X[y]-(a+e-1)/2)/max(3,(e-a)/2)
    oben=np.where(m.any(0),m.argmax(0),99); l=L*.62+(k-.5)*.62-(Y/h-.45)*.50+np.where(Y-oben[None,:]<3,.45,0)+licht
    for i,(u,o) in enumerate(((.50,9),(-.06,.50),(-.56,-.06),(-9,-.56))): b.a[m&(l>=u)&(l<o)]=(*HS[i],255)
def bemoost(b,m,seed,unten=6,oben=2.2,st=MOOS):
    h,w=m.shape; Y,X=np.mgrid[0:h,0:w]; n=rausch(w,h,3,seed+5); u=h-1-np.argmax(m[::-1],0); o=np.where(m.any(0),m.argmax(0),99); g=st['baum']
    q=m&((Y>u[None,:]-unten*n*1.25)|((Y-o[None,:]<oben*n*2)&(X>w*.38))); b.a[q]=(*g[2],255); b.a[q&(n>.62)]=(*g[3],255); b.a[q&~np.roll(q,-1,0)&(Y<h*.6)]=(*g[1],255)
def rune(b,x,y,z,hell=True):
    """leuchtendes Zeichen, darunter eine dunkle Kante, damit es eingemeisselt wirkt"""
    for yy,l in enumerate(z):
        for xx,c in enumerate(l):
            if c=='#' and b.a[y+yy+1,x+xx,3]: b.p(x+xx,y+yy+1,HS[3])
    for yy,l in enumerate(z):
        for xx,c in enumerate(l):
            if c=='#': b.p(x+xx,y+yy,(RU[0] if (xx+yy*2)%3==0 else RU[1]) if hell else RU[2])
def stele(i,st=MOOS):
    """neun verschiedene Menhire, i=0..8"""
    F=[(36,17,0),(31,18,.10),(39,16,-.06),(28,19,.0),(35,18,-.12),(33,16,.08),(37,18,.05),(30,18,-.05),(24,19,0)][i]; h,w,n=F; W=w+10; b=Bild(W,h+4); Y,X=np.mgrid[0:h+4,0:W]; r=np.random.default_rng(i+11)
    t=(Y-2)/(h-1); spitz=[.18,.30,.12,.5,.22,.26,.15,.40,.95][i]; br=np.interp(t[:,0],[0,.05,.16,.5,.94,1.0],[spitz*w*.5,w*.30,w*.41,w*.47,w*.50,w*.44] if i<8 else [w*.40,w*.43,w*.45,w*.47,w*.50,w*.44]); mit=W/2-.5+n*(h-Y[:,0])*.9+np.sin(Y[:,0]/6+i)*.7
    schr=(X-mit[:,None])*[.5,-.4,.35,.25,-.45,.4,-.3,.3,.42][i]; m=(np.abs(X-mit[:,None])<br[:,None])&(t>=0)&(t<=1)&(Y-2>=np.clip(schr+2,0,9)*.9)
    steinform(b,m,i*7)
    for _ in range(2):                                          # Risse
        x,y=int(W/2+r.integers(-6,5)),int(h*.30+r.integers(0,int(h*.5)))
        for j in range(int(r.integers(3,6))):
            if m[min(h,y+j),min(W-1,x+j//2)]: b.p(x+j//2,y+j,HS[3])
    bemoost(b,m,i*3+1,st=st); rune(b,int(mit[int(h*.42)])-2,int(h*.36)+(3 if i==8 else 0),RUNEN[i]); b.kontur(DK); return b.a
def menhir(seed=0): return stele({1:4,2:3}.get(seed,seed))      # die beiden Steine am Zugang in Mooshain
def schranke(zu=True):
    """Ausgang nach Norden: zwei Pfosten, geschlossen mit rot-weissem Balken und Schloss"""
    b=Bild(58,34)
    for x in (2,48):
        b.r(x,8,8,25,HOLZ[1]); b.r(x,8,2,25,HOLZ[0]); b.r(x+6,8,2,25,HOLZ[2]); b.r(x-1,6,10,3,HOLZ[0]); b.r(x-1,8,10,1,HOLZ[2]); b.r(x+2,3,4,3,hx('#ffe08a') if not zu else hx('#e0495f')); b.p(x+2,3,hx('#fff6d6'))
    if zu:
        for y0 in (13,22):
            for x in range(9,49):
                f=((x+y0)//6)%2; c=(hx('#ffffff'),hx('#e6e9f2'),hx('#b3bbd0')) if f else (hx('#ff7362'),hx('#dc2f3e'),hx('#951d3c'))
                for j in range(5): b.p(x,y0+j,DK if j in(0,4) else c[j-1])
        b.r(24,15,11,11,DK); b.r(25,16,9,9,GOLD[1]); b.r(25,16,9,2,GOLD[0]); b.r(25,23,9,2,GOLD[2]); b.r(28,19,3,3,DK); b.r(29,21,1,2,DK)
        for x,y in ((26,12),(27,11),(28,11),(29,11),(30,11),(31,11),(32,12),(26,13),(26,14),(32,13),(32,14)): b.p(x,y,STEIN[2]); 
    b.kontur(DK); return b.a
def bruecke_quer(z,x0,y0,bt,h=T):
    H0=[hx(c) for c in ('#c08a58','#9c6a3f','#7a4e30','#4a2f24')]; x1=x0+bt+3; x=x0-3
    z[y0+h-1:y0+h+2,x0+1:x0+bt-1,:3]=(z[y0+h-1:y0+h+2,x0+1:x0+bt-1,:3]*.70).astype(np.uint8)
    while x<x1:
        z[y0+2:y0+h-3,x:x+4,:3]=H0[1]; z[y0+2:y0+h-3,x,:3]=H0[0]; z[y0+2:y0+h-3,x+4:x+5,:3]=H0[3]; s=(x*7)%11+4; z[y0+s,x+1:x+4,:3]=H0[2]; z[y0+4,x+2,:3]=H0[2]; z[y0+h-6,x+2,:3]=H0[2]; x+=5
    for y in (y0-1,y0+h-5):
        z[y:y+4,x0-4:x1+1,:3]=H0[1]; z[y,x0-4:x1+1,:3]=H0[3]; z[y+1,x0-4:x1+1,:3]=H0[0]; z[y+3,x0-4:x1+1,:3]=H0[3]
        for xx in (x0-6,x0+bt//2-3,x1-3):
            z[y-5:y+6,xx:xx+7,:3]=H0[3]; z[y-4:y+5,xx+1:xx+6,:3]=H0[1]; z[y-4:y-2,xx+1:xx+6,:3]=H0[0]; z[y-2:y+5,xx+5,:3]=H0[2]
REET=[hx(c) for c in ('#e8cf94','#cfae6a','#a9854a','#7a5a34')]
def reetdachhaus(schild=True,tuer=('#3f7a72','#2a5750','#58998c'),kamin=86,efeu=0,laternen=True,alter=0,seed=2):
    """Lichthausen: Reetdach, Fachwerk, warmes Licht in den Fenstern. Mit Herzschild ist es das Rasthaus, ohne ein Wohnhaus"""
    W,H=122,100; b=Bild(W,H); g=H-2; cx=61; wy=66; r=np.random.default_rng(seed)
    REET=[mix(c,hx('#6f6a52'),alter) for c in globals()['REET']]
    b.r(kamin,8,12,24,DK); b.r(kamin+1,10,10,22,STEIN[2]); b.r(kamin-1,6,14,4,DK); b.r(kamin,7,12,2,STEIN[0])
    for y in range(11,32,4): b.r(kamin+1,y+2,10,1,STEIN[3]); b.r(kamin+2+((y//4)%2)*4,y,3,2,STEIN[1])
    putz(b,9,wy,104,g-wy,6)
    for x in (9,108): balken(b,x,wy,5,g-wy)
    for x in (41,77): balken(b,x,wy,4,g-wy)
    balken(b,9,wy+4,104,3); balken(b,14,wy+20,27,3); balken(b,81,wy+20,27,3); sockel(b,8,g-6,106,seed=9)
    global GLAS; alt=GLAS[:]; GLAS[:]=[hx(c) for c in ('#fffbe0','#ffe06a','#f5b04a','#c97f34')]
    fenster(b,21,wy+9,12,11,None,True,4); fenster(b,89,wy+9,12,11,None,True,5); GLAS[:]=alt
    # Dach: Reet, unten gerundet und dick
    n=rausch(W,H,3,8+seed-2); mo=rausch(W,H,8,seed+20)
    for y in range(14,wy+6):
        u=(y-14)/(wy+5-14); e=int(round(13*(1-u)**1.25)); ab=max(0,y-(wy+1)); 
        for x in range(e+ab,W-e-ab):
            sw=int(4.0*np.sin((x-cx)/9.5)**2) if False else 0
            faser=((x*5+int(6*np.sin(y*.35+x*.6)))%4==0); q=(y-14)%9; l=n[y,x]
            t=1
            if q in(0,): t=0
            if faser: t=2 if l>.35 else 1
            if q==8: t=2
            if l>.84: t=0
            if x>W-e-13-(1-u)*4: t=min(3,t+1)
            if y>wy+2: t=3 if (x+y)%3 else 2
            c=REET[t]
            if alter and mo[y,x]>.80-.12*(y>44): c=[hx('#a9b86a'),hx('#8aa056'),hx('#6b8446'),hx('#536a3a')][t]
            b.p(x,y,c)
    for x in range(14,W-14):                                     # First mit gekreuzten Hoelzern
        for j,c in enumerate((REET[0],REET[1],REET[2],REET[3])): b.p(x,11+j,c)
        if x%10 in(0,1): b.p(x,12,HOLZ[1]); b.p(x+1,13,HOLZ[1])
        if x%10 in(3,4): b.p(x,13,HOLZ[1]); b.p(x+1,12,HOLZ[1])
    # Augenbrauengaube mit Herzschild, darunter die Tuer
    Y,X=np.mgrid[0:H,0:W]
    for rx,ry,c in ((27,30,REET[3]),(26,29,REET[1]),(22,25,REET[2]),(20.5,23.5,HOLZ[2])):
        m=(((X-cx+.5)/rx)**2+((Y-wy-1)/ry)**2<=1)&(Y<=wy+1); b.a[m]=(*c,255)
    m=(((X-cx+.5)/26)**2+((Y-wy-1)/29)**2<=1)&(((X-cx+.5)/22)**2+((Y-wy-1)/25)**2>1)&(Y<=wy+1); b.a[m&(X+Y<cx+wy-22)]=(*REET[0],255); b.a[m&((X*3+Y)%5==0)]=(*REET[2],255)
    m=(((X-cx+.5)/19)**2+((Y-wy-1)/22)**2<=1)&(Y<=wy+1); b.a[m]=(*PUTZ[1],255); b.a[m&(X+Y<cx+wy-14)]=(*PUTZ[0],255)
    putz(b,cx-16,wy-2,32,g-wy+2-6,11); balken(b,cx-19,wy-2,38,4); balken(b,cx-19,wy+2,4,g-wy-8); balken(b,cx+15,wy+2,4,g-wy-8)
    if schild: b.r(cx-9,wy-18,19,14,DK); b.r(cx-8,wy-17,17,12,HOLZ[0]); b.r(cx-7,wy-16,15,10,PUTZ[0]); herz(b,cx-3,wy-15)
    else:                                                        # rundes Fenster
        q=(X-cx+.5)**2+(Y-wy+11)**2
        for rr,c in ((7.2,DK),(6.3,HOLZ[0]),(4.8,hx('#ffe06a'))): b.a[q<=rr*rr]=(*c,255)
        b.a[(q<=4.8**2)&(X+Y<cx+wy-12)]=(*hx('#fffbe0'),255); b.r(cx-5,wy-11,10,1,HOLZ[1]); b.r(cx-1,wy-16,1,10,HOLZ[1])
    dx,dy,dw,dh=cx-10,g-28,20,28
    b.r(dx-2,dy-1,dw+4,dh+1,DK); b.r(dx-1,dy,dw+2,dh,HOLZ[0]); b.r(dx+1,dy+2,dw-2,dh-2,hx(tuer[0]))
    for x in range(dx+1,dx+dw-1,4): b.r(x,dy+2,1,dh-2,hx(tuer[1])); b.r(x+1,dy+2,1,dh-2,hx(tuer[2]))
    b.r(dx+5,dy+5,10,8,DK); b.r(dx+6,dy+6,8,6,hx('#ffe9a3')); b.r(dx+6,dy+10,8,2,hx('#f2bd5a')); b.r(dx+10,dy+6,1,6,HOLZ[2]); b.r(dx+dw-5,dy+17,2,2,GOLD[0])
    b.r(dx-3,g-1,dw+6,3,DK); b.r(dx-2,g-1,dw+4,2,STEIN[1]); b.r(dx-2,g-1,dw+4,1,STEIN[0])
    for x in (cx-17,cx+12) if laternen else ():                  # grosse Laternen
        b.r(x-1,g-24,7,10,DK); b.r(x,g-23,5,8,GOLD[1]); b.r(x+1,g-22,3,6,hx('#ffe06a')); b.r(x+1,g-21,2,3,hx('#fffbe0')); b.r(x+1,g-26,3,2,DK)
    if efeu:                                                     # Efeu waechst an einer Ecke hoch
        n=rausch(W,H,4,31); xr=X if efeu<0 else W-1-X; m=(b.a[...,3]>0)&(Y>wy-3)&(Y<g-1)&(xr-8<4+(Y-wy)*.13+n*6); b.a[m]=(*GRUEN[1],255); b.a[m&(np.roll(n,1,0)<n-.10)]=(*GRUEN[0],255); b.a[m&(np.roll(n,1,0)>n+.10)]=(*GRUEN[2],255)
    b.kontur(DK); return b.a
def brunnen():
    b=Bild(30,40); g=38; Y,X=np.mgrid[0:40,0:30]
    for x in (6,21): b.r(x,12,3,18,HOLZ[1]); b.r(x,12,1,18,HOLZ[0]); b.r(x+2,12,1,18,HOLZ[2])
    b.r(9,15,12,2,HOLZ[0]); b.r(9,16,12,1,HOLZ[2]); b.r(14,17,1,6,hx('#d8c8ac')); b.r(12,21,6,5,HOLZ[1]); b.r(12,21,6,1,HOLZ[0]); b.r(12,24,6,1,STEIN[3])
    for i in range(13):                                          # Dach
        y=2+i
        for x in range(14-i-1,16+i+1): b.p(x,y,(REET[0] if x<15-i*.2 and (x+y)%3 else REET[1] if x<18 else REET[2]) if i%4!=3 else REET[2])
    b.r(1,14,28,1,REET[3])
    m=((X-14.5)/12.5)**2+((Y-27)/4.6)**2<=1; b.a[m]=(*STEIN[1],255); m2=((X-14.5)/9.8)**2+((Y-27)/3.0)**2<=1; b.a[m2]=(*hx('#1f3a63'),255); b.a[m2&(Y>27)]=(*hx('#4377ba'),255)
    b.r(12,22,6,4,HOLZ[1]); b.r(12,22,6,1,HOLZ[0])
    for y in range(28,g):
        for x in range(2,28):
            if ((x-14.5)/12.5)**2+((min(y,34)-31)/6.5)**2<=1.02 or 30<=y<g-1:
                if ((X[0,x]-14.5)/12.5)**2+((27-27)/4.6)**2<=1 and (y>27+4.4*np.sqrt(max(0,1-((x-14.5)/12.5)**2))): q=(y-28)//4; u=(x+q*3)%7; b.p(x,y,STEIN[3] if u==0 or (y-28)%4==3 else STEIN[0] if (y-28)%4==0 and x<18 else STEIN[1] if x<19 else STEIN[2])
    b.kontur(DK); return b.a
def bindungskreis(z,cx,cy,st,R=37):
    """flacher Steinkreis mit Runen, Blumen und Pilzen. Liegt am Boden, man geht darueber"""
    Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; g=st['gras']; q=np.hypot(X-cx+.5,(Y-cy)*1.18); n=rausch(z.shape[1],z.shape[0],5,77)
    m=np.abs(q-R)<8+(n-.5)*4; z[m,:3]=mix(g[1],st['weg'][1],.45); m=np.abs(q-R)<5.5+(n-.5)*4; z[m,:3]=st['weg'][2]
    m=q<R-12+(n-.5)*5; z[m&(n>.52),:3]=g[0]
    for i in range(12):
        a=i*np.pi/6+.26; x,y=cx+np.cos(a)*R,cy+np.sin(a)*R/1.18; w=((X-x+.5)/6.4)**2+((Y-y)/4.6)**2; f=w+(n-.5)*.35
        z[((X-x+.5)/7.2)**2+((Y-y-1)/5.4)**2+(n-.5)*.3<=1,:3]=STEIN[3]; z[f<=1,:3]=STEIN[1]; z[(f<=1)&((X-x)*.6+(Y-y)<-1.6),:3]=STEIN[0]; z[(f<=1)&((X-x)*.6+(Y-y)>3.2),:3]=STEIN[2]
        RU=[['#..','##.','#.#','#..'],['.#.','###','.#.','.#.'],['#.#','.#.','#.#','...'],['##.','#.#','##.','#..'],['..#','.##','#.#','..#'],['.#.','#.#','.#.','#.#']][i%6]
        for yy,l in enumerate(RU):
            for xx,c in enumerate(l):
                if c=='#': z[int(y)-2+yy,int(x)-1+xx,:3]=hx('#5fd0e6') if (xx+yy)%2 else hx('#a8f0f8')
    r=np.random.default_rng(6)
    for i in range(18):                                          # Pilze und Blumen aussen
        a=i*np.pi/9+r.uniform(-.1,.1); d=R+13+r.uniform(-2,4); x,y=int(cx+np.cos(a)*d),int(cy+np.sin(a)*d/1.18)
        if i%3==0:
            z[y,x:x+2,:3]=hx('#fff6e0'); z[y+1,x:x+2,:3]=hx('#d8c8ac'); z[y-1,x-1:x+3,:3]=hx('#c4574a'); z[y-2,x:x+2,:3]=hx('#dd7a5f'); z[y-1,x,:3]=hx('#fff6e0'); z[y+2,x-1:x+3,:3]=g[3]
        else:
            c=[('#ffe3ec','#f07f9f'),('#ffffff','#cfd9ea'),('#fff0b0','#f5b83d')][i%3]; z[y-1,x,:3]=hx(c[0]); z[y,x-1,:3]=hx(c[0]); z[y,x+1,:3]=hx(c[1]); z[y+1,x,:3]=hx(c[1]); z[y,x,:3]=hx('#ffd75e'); z[y+2,x,:3]=g[4]
BLASE=['..#########..','.#wwwwwwwww#.','#wwwwwwwwwwv#','#wwwwwwwwwwv#','#wwwwwwwwwwv#','#wwwwwwwwwwv#','#wwwwwwwwwwv#','#wwwwwwwwwwv#','.#wwwwwwwvv#.','..####w####..','.....#w#.....','......#......']
ZEI={'rivale':['..RR...','..RR...','..RR...','..RR...','.......','..RR...','..RR...'],'krone':['.......','G..G..G','GG.G.GG','GGGGGGG','GGGGGGg','ggggggg','.......'],
     'doppel':['.......','.B...R.','BBB.RRR','.B...R.','BBB.RRR','BBB.RRR','.......'],'geschenk':['.RR.RR.','..RRR..','LLLRLLL','LLLRLLl','lllRlll','LLLRLLl','LLLRLLl']}
def zeichen(art):
    """Sprechblase ueber dem Kopf: rivale, krone (Hallenmeister), doppel, geschenk"""
    b=Bild(13,12); b.raster(0,0,BLASE,{'#':DK,'w':hx('#ffffff'),'v':hx('#cfd6e4')})
    b.raster(3,1,ZEI[art],{'R':hx('#dc2f3e'),'G':GOLD[1],'g':GOLD[2],'B':hx('#3f74c4'),'L':hx('#6fae6a'),'l':hx('#4a8a56')}); return b.a
def seerosen(z,wa,st,seed=1):
    """Seerosen und Schilf auf groesseren Wasserflaechen"""
    r=np.random.default_rng(seed); h,w=wa.shape; tief=gaussian_filter(wa.astype(float),5); A,Bb,C_=hx('#6fb867'),hx('#4b9455'),hx('#2f6b46'); n=0
    P=[(int(y),int(x)) for y,x in r.permutation(np.argwhere(tief>.86))[:400]]; da=[]
    for y,x in P:
        if n>=max(0,int(wa.sum()/2600)) : break
        if any((y-a)**2+(x-b)**2<260 for a,b in da): continue
        da.append((y,x)); n+=1
        for i,(dx,dy) in enumerate([(-4,-3),(4,1),(-7,3)][:2+n%2]):
            for yy,l in enumerate(['..AAAA..','.AAABBB.','AABB..BB','.BBBB.BC','..CCCC..']):
                for xx,c in enumerate(l):
                    if c!='.' and 0<=y+dy+yy<h and 0<=x+dx+xx<w and wa[y+dy+yy,x+dx+xx]: z[y+dy+yy,x+dx+xx,:3]={'A':A,'B':Bb,'C':C_}[c]
            if i==0:
                for xx,yy,c in ((3,1,'#fff3f6'),(2,1,'#f7b8cc'),(4,1,'#f7b8cc'),(3,0,'#ffffff'),(3,2,'#ffd75e')): z[y+yy,x+xx,:3]=hx(c)
def schilf(st,seed=0):
    b=Bild(16,22); r=np.random.default_rng(seed)
    for i,x in enumerate((3,6,8,11,13)):
        hh=int(r.integers(11,18)); c=[hx('#8fc46a'),hx('#5f9f52'),hx('#3f7a48')][i%3]
        for y in range(hh): b.p(x+(1 if y>hh-4 and i%2 else 0),21-y,c)
        if i%2==0: b.r(x,21-hh-1,2,5,hx('#8a5a34')); b.p(x,21-hh-1,hx('#b07c4c'))
    b.kontur(hx('#23563a')); return b.a
if __name__=='__main__':
    st=MOOS; W=np.zeros((130,300,4),np.uint8); W[:]=(*st['gras'][1],255); huegel(W,150,8,2,st); huegel(W,205,8,1,st); loch(W,240,8,st)
    hochgras(W,st,[(6,2),(7,2),(8,2),(6,3),(7,3),(8,3)]); O=[]
    for x,y in [(6,2),(7,2),(8,2),(6,3),(7,3),(8,3)]: O+=halme(st,x,y)
    from haupt import haupt
    O.append([4*T-1,haupt('j','r',muetze=True),7*T-3,4*T-31,0,0]); O.sort(key=lambda q:q[0])
    for u,b,x,y,_,_ in O: auf(W,b,x,y)
    auf(W,reetdachhaus(),4,12); auf(W,fels(st,1),210,40); auf(W,fels(st,2),240,40); auf(W,pfosten(),210,70); auf(W,menhir(1),232,66); auf(W,menhir(2),252,66); auf(W,schranke(True),134,92); auf(W,schranke(False),200,96)
    bruecke_quer(W,262,100,30); Image.fromarray(W[...,:3]).resize((1500,650),Image.NEAREST).save('ansicht.png')
