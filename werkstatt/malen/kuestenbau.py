"""Bauten von Kristallbucht: Holzhaeuser mit Giebel und Fischschuppendach, die Kuestenhalle als altes Schiff auf der Helling, Pfahlhuetten im Gezeitendorf"""
from kueste import *
from waldbau import blattschindeln,rundfenster,lichtschein
SCHUPPE=C('#8fd3dc','#4f9fb8','#33748f','#22506c'); FARBE={'weiss':C('#fffaf0','#efe7d6','#d4c8b4','#a89c8c'),'rot':C('#d9775c','#b84f42','#8f3638','#64282e'),'gelb':C('#ffe09a','#eebc62','#c98f42','#936230'),'blau':C('#a9d3e6','#74a9c9','#4f7fa4','#365a7c'),'gruen':C('#b4dcb8','#7fb896','#578f78','#396558')}
WIMPEL=[hx(c) for c in ('#e0574a','#ffd75e','#4a8fc4','#fff8e8','#5fb08a')]
def bretter(b,m,f,seed=1,h=4):
    """Stuelpschalung: waagerechte Bretter, oben Licht, unten Schatten"""
    r=np.random.default_rng(seed); n=rausch(b.w,b.h,9,seed); H,W=m.shape
    for y in range(H):
        k=y%h; reihe=y//h; fuge=(reihe*37+seed*11)%29
        for x in range(W):
            if m[y,x]: b.p(x,y,f[0] if k==0 else f[2] if k==h-1 or (x+fuge)%29==0 else f[1] if n[y,x]<.74 else mix(f[1],f[2],.45))
def wimpelkette(b,x0,y0,x1,y1,durch=6,seed=0,nur_ueber=None):
    """Signalflaggen. Jede Familie haengt ihre auf, bis alle vom Meer zurueck sind"""
    n=abs(x1-x0); L=[]
    for i in range(n+1):
        q=i/n; x=int(x0+(x1-x0)*q); y=int(y0+(y1-y0)*q+durch*4*q*(1-q)); b.p(x,y,hx('#5a4a48'))
        if i%7==3: L.append((x,y))
    for j,(x,y) in enumerate(L):
        c=WIMPEL[(j+seed)%5]; b.r(x-2,y+1,5,2,c); b.r(x-1,y+3,3,1,c); b.p(x,y+4,c); b.p(x+2,y+1,mix(c,DK,.3)); b.p(x+1,y+3,mix(c,DK,.3))
def bordlicht(b,x,y,links=True):
    """links rot, rechts gruen, wie an einem Schiff"""
    c=C('#ffb09a','#ef4f4a','#a02a38') if links else C('#c4ffc4','#3fcf7a','#1f8052'); b.r(x-1,y-2,5,1,DK); b.r(x-1,y-1,5,7,DK); b.r(x,y,3,5,c[1]); b.p(x,y,c[0]); b.p(x+1,y,c[0]); b.r(x,y+4,3,1,c[2])
def tuer(b,x,g,f,w=18,h=27):
    b.r(x-w//2-3,g-h-3,w+6,h+3,DK); b.r(x-w//2-2,g-h-2,w+4,h+2,PAP[0]); b.r(x+w//2,g-h-2,2,h+2,PAP[1]); b.r(x-w//2,g-h,w,h,f[1])
    for i in range(0,w,4): b.r(x-w//2+i,g-h,1,h,f[2])
    b.r(x-w//2,g-h,w,1,f[0]); b.r(x-4,g-h+4,8,8,DK); b.r(x-3,g-h+5,6,6,LI[1]); b.r(x-3,g-h+5,3,3,LI[0]); b.r(x+w//2-4,g-h+15,2,2,GOLD[0]); b.r(x-w//2-4,g-1,w+8,3,DK); b.r(x-w//2-3,g-1,w+6,2,STEIN[1]); b.r(x-w//2-3,g-1,w+6,1,STEIN[0])
def bullauge(b,x,y,rr=5,licht=True):
    Y,X=np.mgrid[0:b.h,0:b.w]; q=np.hypot(X-x,Y-y); G=LI if licht else GLAS; b.a[q<=rr+1.6]=(*DK,255); b.a[q<=rr+.6]=(*GOLD[1],255); b.a[(q<=rr+.6)&(X+Y>x+y+2)]=(*GOLD[2],255); b.a[q<=rr-1.2]=(*G[1],255); b.a[(q<=rr-1.2)&(X+Y<x+y-1)]=(*G[0],255); b.a[(q<=rr-1.2)&(Y>y+rr*.3)]=(*G[2],255)
def sprosse(b,x,y,w=14,h=13,laden=None):
    """weisses Sprossenfenster mit warmem Licht"""
    if laden:
        for xx in (x-5,x+w+1): b.r(xx-1,y-1,6,h+2,DK); b.r(xx,y,4,h,laden[1]); b.r(xx,y,1,h,laden[0]); [b.r(xx,yy,4,1,laden[2]) for yy in range(y+2,y+h,3)]
    b.r(x-1,y-1,w+2,h+2,DK); b.r(x,y,w,h,PAP[0]); b.r(x+2,y+2,w-4,h-4,LI[1]); b.r(x+2,y+2,w-4,3,LI[0]); b.r(x+2,y+h-4,w-4,2,LI[2]); b.r(x+w//2-1,y+1,2,h-2,PAP[1]); b.r(x+1,y+h//2-1,w-2,1,PAP[1]); b.r(x-1,y+h,w+2,2,PAP[1])
def giebelmaske(b,cx,oben,unten,halb):
    """Dreieck mit Spitze (cx,oben) bis zur Traufe (unten) mit halber Breite halb"""
    Y,X=np.mgrid[0:b.h,0:b.w]; return (Y>=oben)&(Y<unten)&(np.abs(X-cx)<=(Y-oben)/(unten-oben)*halb)
def ortgang(b,cx,oben,unten,halb,dick=8,f=SCHUPPE,seed=3):
    """Dachkanten eines Giebels: Schuppen aussen, weisses Windbrett innen, gekreuzte Spitzen"""
    m=giebelmaske(b,cx,oben-dick,unten+1,halb+dick*.9)&~giebelmaske(b,cx,oben,unten+1,halb); blattschindeln(b,m,oben-dick,unten,f,seed,hoehe=5,breite=7,dunkel_ab=lambda y:cx+2)
    m=giebelmaske(b,cx,oben-2,unten,halb+1)&~giebelmaske(b,cx,oben+2,unten,halb-2); b.a[m]=(*PAP[0],255); Y,X=np.mgrid[0:b.h,0:b.w]; b.a[m&(X>cx)]=(*PAP[1],255)
    for i in range(7): b.r(cx-5+i,oben-dick-4+i,2,2,PAP[0]); b.r(cx+4-i,oben-dick-4+i,2,2,PAP[1])
def fischerhaus(breit=88,farbe='rot',tuerfarbe='blau',tuer_=0,seed=1,fenster=((-28,18),(28,18)),kamin=1):
    """Holzhaus mit Giebel zur Strasse. breit: Grundflaeche"""
    W=breit+20; H=100; b=Bild(W,H); cx=W//2; g=H-2; wy=g-34; sp=18; f=FARBE[farbe]; h=breit//2
    if kamin: x=cx+int(h*.42)*kamin; b.r(x-5,14,11,26,DK); b.r(x-4,15,9,25,STEIN[1]); b.r(x-4,15,3,25,STEIN[0]); b.r(x+3,15,2,25,STEIN[2]); b.r(x-6,12,13,4,DK); b.r(x-5,13,11,2,STEIN[0])
    m=giebelmaske(b,cx,sp,wy+1,h); m[wy:g-5,cx-h+2:cx+h-1]=True; bretter(b,m,f,seed); 
    for x in (cx-h+2,cx+h-5): b.r(x,wy,4,g-5-wy,PAP[0] if x<cx else PAP[1]); b.r(x+3,wy,1,g-5-wy,PAP[2])
    sockel(b,cx-h+1,g-6,2*h-1,6,seed); b.r(cx-h+6,wy+1,2*h-12,2,mix(f[2],DK,.25))
    ortgang(b,cx,sp,wy+2,h+2,8,seed=seed+2); bullauge(b,cx,sp+20,5)
    for dx,hh in fenster: sprosse(b,cx+dx-7,g-hh-9,14,13,FARBE[tuerfarbe] if breit>80 and abs(dx)>24 else None)
    tuer(b,cx+tuer_,g,FARBE[tuerfarbe]); bordlicht(b,cx+tuer_-17,g-22,True); bordlicht(b,cx+tuer_+14,g-22,False)
    b.kontur(DK); return b.a
def rasthaus_kueste():
    """Rasthaus der Kristallbucht: weiss, breites Schuppendach, Mittelgiebel mit dem Herz aller Rasthaeuser. Rueckgabe Bild und Tuerspalte"""
    W,H=132,106; b=Bild(W,H); cx=66; g=H-2; wy=g-36; f=FARBE['weiss']; m=np.zeros((H,W),bool)
    b.r(98,8,12,22,DK); b.r(99,9,10,21,STEIN[1]); b.r(99,9,3,21,STEIN[0]); b.r(97,6,14,4,DK); b.r(98,7,12,2,STEIN[0])
    for y in range(18,wy+4): q=(y-18)/(wy+4-18); a=int(15-11*q**1.1); m[y,a:W-a]=True
    blattschindeln(b,m,18,wy+3,SCHUPPE,4,hoehe=6,breite=8,dunkel_ab=lambda y:106+(y-18)*.3); b.r(15,17,W-30,2,PAP[0]); b.r(15,19,W-30,1,PAP[2])
    w=np.zeros((H,W),bool); w[wy+3:g-5,8:W-8]=True; bretter(b,w,f,3)
    for x in (8,W-12): b.r(x,wy+3,4,g-8-wy,FARBE['blau'][1]); b.r(x,wy+3,1,g-8-wy,FARBE['blau'][0])
    b.r(8,wy+3,W-16,3,f[3]); sockel(b,7,g-6,W-14,6,5); b.r(4,wy+2,W-8,2,SCHUPPE[3])
    mg=giebelmaske(b,cx,24,wy+6,25); mg[wy+4:wy+9,cx-24:cx+25]=True; bretter(b,mg,f,5); ortgang(b,cx,24,wy+7,27,7,seed=8)
    b.r(cx-11,wy-20,22,17,DK); b.r(cx-10,wy-19,20,15,HOLZ[0]); b.r(cx-9,wy-18,18,13,C('#fff6e0')[0]); herz(b,cx-3,wy-15)
    for dx in (-38,38): sprosse(b,cx+dx-8,g-28,16,15,FARBE['blau'])
    tuer(b,cx,g,FARBE['blau'],20,28); bordlicht(b,cx-19,g-23,True); bordlicht(b,cx+16,g-23,False)
    wimpelkette(b,cx-26,wy+6,9,wy+7,4,1); wimpelkette(b,cx+26,wy+6,W-10,wy+7,4,3)
    b.kontur(DK); m_=moewe(); auf(b.a,m_,34,9); return b.a,cx
def kuestenhalle():
    """altes Schiff, auf eine Helling gezogen. Das Tor ist in den Rumpf geschnitten. Rueckgabe Bild und Tuerspalte"""
    W,H=164,150; b=Bild(W,H); g=H-2; tx=47; R=C('#4f94a0','#2f6b7c','#214c60','#173648'); U=C('#c9604f','#96403f','#6a2c34'); Y,X=np.mgrid[0:H,0:W]
    deck=lambda x: g-54-(max(0,(x-104))/50)**2*20-(max(0,(30-x))/30)**2*5
    # Masten und Wanten zuerst, der Rumpf steht davor
    for x,o in ((86,4),):
        b.r(x-2,o,5,g-50-o,HOLZ[1]); b.r(x-2,o,2,g-50-o,HOLZ[0]); b.r(x+2,o,1,g-50-o,HOLZ[2]); b.r(x-7,o+22,15,3,HOLZ[0]); b.r(x-7,o+15,15,8,HOLZ[2]); b.r(x-6,o+15,13,6,HOLZ[1]); [b.r(xx,o+15,1,7,HOLZ[2]) for xx in range(x-5,x+7,3)]
        b.r(x-30,o+31,61,3,HOLZ[1]); b.r(x-30,o+31,61,1,HOLZ[0])
        for xx in range(x-28,x+29): t=int(3+4*abs(np.sin((xx-x+28)/57*np.pi*3))); b.r(xx,o+34,1,t,PAP[0] if (xx//5)%2 else PAP[1]); b.p(xx,o+34+t,PAP[2])
    b.a[(X>=14)&(X<=60)&(Y>=g-76)&(Y<g-50)]=(*HOLZ[1],255); h=np.zeros((H,W),bool); h[g-74:g-50,15:60]=True; bretter(b,h,C('#c99a6a','#a5754c','#7f5638','#5c3c2c'),4); b.r(11,g-79,53,5,DK); b.r(12,g-78,51,3,R[1]); b.r(12,g-78,51,1,R[0])
    for x in (22,37,52): bullauge(b,x,g-64,5)
    b.r(10,g-88,1,10,HOLZ[2]); 
    # Rumpf
    for x in range(4,W-6):
        o=deck(x); e=g-3-(max(0,(x-112))/46)**2.2*40-(max(0,(16-x))/14)**2*16
        for y in range(int(o),int(e)+1):
            q=(y-o)/(g-3-o); k=int((y-o)%6); c=R[1] if q<.74 else U[1]
            if q<.74: c=R[0] if k==0 else R[2] if k==5 else R[1]
            else: c=U[0] if k==0 else U[2] if k==5 else U[1]
            if x>128: c=mix(c,(20,18,44),min(.34,(x-128)/80))
            if y-o<4: c=GOLD[1] if y-o<1.4 else GOLD[2] if y-o<2.4 else PAP[1]
            if .70<q<.745: c=PAP[0]
            if (x*13+int(y-o)//6*29)%41==0 and k not in(0,): c=mix(c,DK,.35)
            b.p(x,y,c)
    for i in range(26): y=int(deck(W-10))-2-int(i*.34); b.r(W-22+int(i*.8),y,2,3,HOLZ[1]); b.p(W-22+int(i*.8),y,HOLZ[0])      # Bugspriet
    kristall(b,W-12,int(deck(W-10))+13,12,5,.25)
    for x in range(64,W-14,6): y=int(deck(x)); b.r(x,y-7,2,7,HOLZ[1]); b.p(x,y-7,HOLZ[0])                                                                       # Reling
    for x in range(62,W-12): y=int(deck(x)); b.r(x,y-9,1,2,HOLZ[0]); b.p(x,y-7,HOLZ[2])
    # Tor im Rumpf
    b.r(tx-17,g-43,34,43,DK); b.r(tx-16,g-42,32,42,GOLD[2]); b.r(tx-16,g-42,32,1,GOLD[0]); b.r(tx-16,g-42,1,42,GOLD[0]); b.r(tx-14,g-40,28,40,hx('#7a5238')); 
    for i in range(0,28,5): b.r(tx-14+i,g-40,1,40,hx('#553728')); b.r(tx-13+i,g-40,1,40,hx('#96693f'))
    b.r(tx-1,g-40,2,40,DK); [b.r(tx-14,y,28,3,hx('#5a6f84')) or b.r(tx-14,y,28,1,hx('#93aabb')) for y in (g-34,g-10)]
    b.raster(tx-6,g-27,['.....G.....','....GgG....','.....G.....','..GGGGGGg..','.....G.....','.....G.....','G....G....g','GG...G...Gg','.GG..G..gg.','..GGGGGgg..','....Ggg....'],{'G':GOLD[0],'g':GOLD[2]})
    b.r(tx-20,g-2,40,4,DK); b.r(tx-19,g-2,38,3,STEIN[1]); b.r(tx-19,g-2,38,1,STEIN[0]); bordlicht(b,tx-23,g-28,True); bordlicht(b,tx+20,g-28,False)
    # Banner
    x0=78; b.r(x0-1,g-50,26,2,GOLD[1]); b.r(x0,g-48,24,27,hx('#1f4f86')); b.r(x0,g-48,3,27,hx('#3a74b4')); b.r(x0+21,g-48,3,27,hx('#153a66'))
    for i in range(12): b.r(x0+i,g-21,1,min(6,i//2+1),hx('#1f4f86')); b.r(x0+23-i,g-21,1,min(6,i//2+1),hx('#153a66'))
    krone(b,x0+6,g-44); b.raster(x0+5,g-34,['...ww.........','.wwWWw....ww..','wWW..Ww.wwWWw.','.....wwwWW..Ww','..............','..ww.....ww...','wwWWww.wwWWww.','WW..WWwWW..WWw'],{'w':hx('#dff6f6'),'W':hx('#7fd0dc')})
    for x,y in ((114,g-36),(130,g-42)): bullauge(b,x,y,5)
    # Helling: Stapelholz unter dem Kiel
    for x in (74,92,110,126): yy=int(g-3-(max(0,(x-112))/46)**2.2*40); b.r(x,yy,7,g-yy+1,HOLZ[2]); b.r(x+1,yy,4,g-yy,HOLZ[1]); b.r(x-3,g-2,13,3,HOLZ[0]); b.r(x-3,g,13,1,HOLZ[2])
    b.kontur(DK)
    for (xa,ya),(xb,yb) in (((86,5),(14,g-80)),((86,5),(W-22,int(deck(W-22))-10))): wimpelkette(b,xa,ya,xb,yb,3,xa%5)
    b.r(86,0,2,6,HOLZ[0]); [b.r(88,1+i,12-abs(i-3)*2,1,hx('#e0574a') if i<4 else hx('#a83a3f')) for i in range(7)]
    auf(b.a,moewe(True),17,g-89); return b.a,tx
def pfahlhuette(farbe='rot',seed=1):
    """Huette auf Pfaehlen, steht im Gezeitenbecken"""
    W,H=74,88; b=Bild(W,H); cx=37; g=H-3; wy=g-32; f=FARBE[farbe]; v=KUESTE['wasser']
    for x in (10,24,46,60): b.r(x,g-15,5,14,HOLZ[2]); b.r(x,g-15,2,14,HOLZ[1])
    m=giebelmaske(b,cx,16,wy+1,27); m[wy:g-14,cx-25:cx+26]=True; bretter(b,m,f,seed); [b.r(x,wy,3,g-14-wy,PAP[0]) for x in (cx-25,cx+23)]
    ortgang(b,cx,16,wy+2,29,7,seed=seed+4); sprosse(b,cx-19,wy+3,11,11); tuer(b,cx+9,g-14,FARBE['blau' if farbe!='blau' else 'gelb'],13,19); bordlicht(b,cx+19,wy+4,False)
    b.r(4,g-16,W-8,5,DK); b.r(5,g-15,W-10,3,HOLZ[0]); [b.r(x,g-15,1,3,HOLZ[2]) for x in range(9,W-6,6)]; bullauge(b,cx,31,4)
    for i in range(4): b.r(cx+3,g-11+i*3,12,1,HOLZ[0])
    b.kontur(DK)
    for x in range(6,W-6):
        if (x*5+seed)%9<6: b.p(x,g+1,v[4])
        if (x*3+seed)%8<3: b.p(x,g+2,v[3])
    return b.a
def rettungsring():
    """Pfosten mit Ring, steht am Steg"""
    b=Bild(18,32); b.r(8,4,3,26,HOLZ[1]); b.r(8,4,1,26,HOLZ[0]); Y,X=np.mgrid[0:32,0:18]; q=np.hypot(X-9,Y-12); r_=(q<=6.6)&(q>=3); b.a[(q<=7.6)&(q>=2)]=(*DK,255); b.a[r_]=(*PAP[0],255); b.a[r_&((X-9)*(Y-12)>0)]=(*hx('#e0574a'),255); b.r(5,29,9,2,STEIN[2]); b.kontur(DK); return b.a
def anker():
    """grosser verrosteter Anker mit Kette, halb im Sand"""
    b=Bild(26,36); A=C('#b9907a','#8a6250','#5f4038'); K_=C('#a3adb5','#74808b','#4c5662'); Y,X=np.mgrid[0:36,0:26]
    b.r(11,7,4,24,A[1]); b.r(11,7,1,24,A[0]); b.r(14,7,1,24,A[2]); b.r(5,10,16,3,A[1]); b.r(5,10,16,1,A[0]); q=np.hypot(X-12.5,Y-4); b.a[(q<=4.4)&(q>=2)]=(*A[1],255); b.a[(q<=4.4)&(q>=2)&(X+Y<16)]=(*A[0],255)
    q=np.hypot((X-12.5)*.98,(Y-20)); m=(q<=12)&(q>=8.4)&(Y>22); b.a[m]=(*A[1],255); b.a[m&(q>10.8)]=(*A[2],255); b.a[m&(q<9.4)]=(*A[0],255)
    for s_ in (-1,1): b.raster(12-10 if s_<0 else 18,19,['..a..','.aab.','aabbc'] if s_<0 else ['..a..','.abb.','aabbc'],{'a':A[0],'b':A[1],'c':A[2]})
    for i,(x,y) in enumerate(((17,5),(20,7),(22,10),(23,14),(22,18))): b.r(x,y,3,3,K_[1]); b.p(x,y,K_[0]); b.p(x+1,y+1,DK)
    F=KUESTE['weg']; b.r(6,31,14,3,F[2]); b.r(7,30,11,2,F[1]); b.kontur(DK); return b.a
def steuerrad():
    """Steuerrad eines gestrandeten Schiffs, lehnt an einem Pfahl"""
    b=Bild(28,34); b.r(12,12,4,20,HOLZ[1]); b.r(12,12,1,20,HOLZ[0]); b.r(15,12,1,20,HOLZ[2]); Y,X=np.mgrid[0:34,0:28]; q=np.hypot(X-13.5,Y-13.5); R=C('#d3a878','#a8764c','#744a34')
    for i in range(8):
        a=i*np.pi/4+.2
        for j in np.arange(2,12.6,.5): x,y=int(round(13.5+np.cos(a)*j)),int(round(13.5+np.sin(a)*j)); b.r(x,y,2,2,R[1] if j<9 else R[0])
    m=(q<=9.6)&(q>=6.6); b.a[m]=(*R[1],255); b.a[m&(X+Y<24)]=(*R[0],255); b.a[m&(X+Y>32)]=(*R[2],255); b.a[q<=2.6]=(*GOLD[1],255); b.a[q<=1.2]=(*GOLD[0],255)
    F=KUESTE['weg']; b.r(8,30,13,3,F[2]); b.r(9,29,10,2,F[1]); b.kontur(DK); return b.a
if __name__=='__main__':
    W=np.zeros((330,430,4),np.uint8); W[:]=(*KUESTE['gras'][1],255); L=[rasthaus_kueste()[0],kuestenhalle()[0],fischerhaus(),fischerhaus(88,'gelb','gruen',10,5,((-24,18),),-1),fischerhaus(88,'blau','weiss',-10,8,((24,18),),1),pfahlhuette(),pfahlhuette('gelb',4),rettungsring(),steuerrad(),anker()]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
