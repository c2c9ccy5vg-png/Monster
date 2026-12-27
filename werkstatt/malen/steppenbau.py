"""Bauten von Donnerfeste: Jurten, die Steppenhalle als Windturm in einer Lehmburg, Blitzmast, Gatter und Festungsmauer"""
from steppe import *
from waldbau import lichtschein
from kuestenbau import LI,PAP
LEHM=C('#f6d9ad','#e0b37f','#c08c5e','#8f6144'); FILZ=C('#fffaf0','#f0e6d2','#d6c6aa','#a8957d'); KUPFER=C('#ffc692','#d98a55','#a35d3c','#6e3d30')
BUNT={'rot':C('#ea7a62','#c94b41','#8c2f36'),'blau':C('#74a9dc','#3f74b0','#284d7e'),'orange':C('#ffc07a','#e88a3c','#aa5a28'),'gruen':C('#93c98a','#559a63','#356a4a')}
MUSTER=['a..a..a.','.aa.aaa.','a..a..a.']                     # Hornmuster der Filzbahnen
def borte(b,x0,x1,y,f,kr=lambda x:0,h=5):
    """gewebtes Band mit wiederkehrendem Muster"""
    for x in range(x0,x1+1):
        o=y+int(round(kr(x))); b.r(x,o,1,h,f[1]); b.p(x,o,f[0]); b.p(x,o+h-1,f[2]); k=(x-x0)%8
        for j,z in enumerate(('.a...a..','a.a.a.a.','...a...a')): 
            if z[k]=='a': b.p(x,o+1+j,FILZ[0])
def jurte(breit=88,farbe='rot',zweit='blau',schild=False,seed=1,rauch=True):
    """rundes Filzzelt. breit: Grundflaeche in Punkten"""
    W=breit+14; H=int(58+breit*.30); b=Bild(W,H); cx=W/2-.5; g=H-2; wy=g-34; f,f2=BUNT[farbe],BUNT[zweit]; hw=breit/2-1; k=rausch(W,H,7,seed); top=8
    if rauch: b.r(int(cx)+7,1,5,top+8,hx('#5a5f70')); b.r(int(cx)+7,1,2,top+8,hx('#8a90a2')); b.r(int(cx)+5,0,9,3,hx('#5a5f70'))
    bogen=lambda x: 4.5*np.sqrt(max(0,1-((x-cx)/hw)**2))-4.5                       # Rundung der Wand
    for x in range(int(cx-hw),int(cx+hw)+2):
        q=(x-cx)/hw; e=int(round(bogen(x)))
        for y in range(wy,g+1+e):
            l=-.85*q+(k[y,min(W-1,x)]-.5)*.22; b.p(x,y,FILZ[0] if l>.62 else FILZ[1] if l>-.12 else FILZ[2] if l>-.68 else FILZ[3])
    for x in range(int(cx-hw)+3,int(cx+hw)-1,11): 
        for y in range(wy+8,g-6): b.p(x,y,FILZ[2] if (x-cx)<hw*.5 else FILZ[3])
    borte(b,int(cx-hw),int(cx+hw)+1,g-7,f2,bogen); borte(b,int(cx-hw),int(cx+hw)+1,wy+7,f,lambda x:bogen(x)*.7)
    for y in range(top,wy+9):                                    # Dach
        q=(y-top)/(wy+6-top); br=5+(hw+5-5)*np.sin(min(1,q)*np.pi/2)**1.15
        for x in range(int(cx-br),int(cx+br)+1):
            d=(x-cx)/br; rand=wy+5+int(round(bogen(cx+(x-cx)*hw/(hw+5))*.8))+3
            if y>rand: continue
            naht=abs((d*5.5+.5)%1-.5)<.055*(1.6-q); l=-.62*d-.55*(q-.45)+(k[y,min(W-1,max(0,x))]-.5)*.20; c=FILZ[0] if l>.34 else FILZ[1] if l>-.16 else FILZ[2] if l>-.62 else FILZ[3]
            if naht: c=mix(c,FILZ[3],.45)
            if y>rand-4: c=f[0] if y==rand-3 else f[1] if y<rand else f[2]
            b.p(x,y,c)
    borte(b,int(cx-hw*.60),int(cx+hw*.60)+1,top+int((wy-top)*.36),f2,lambda x:-3.4*np.sqrt(max(0,1-((x-cx)/(hw*.62))**2))+3.4,4)
    b.r(int(cx)-6,top-3,13,4,HOLZ[1]); b.r(int(cx)-6,top-3,13,1,HOLZ[0]); b.r(int(cx)-3,top-2,7,2,hx('#3a2a26'))
    t=int(cx)+1; b.r(t-13,g-31,26,33,DK); b.r(t-12,g-30,24,31,f[1]); b.r(t-12,g-30,24,2,f[0]); b.r(t-10,g-27,20,28,f2[1]); b.r(t-1,g-27,2,28,DK)     # Tuer, bemalt
    for s in (-9,2): 
        b.r(t+s,g-25,7,11,f2[2]); b.r(t+s,g-12,7,10,f2[2]); b.r(t+s+2,g-22,3,5,GOLD[0]); b.p(t+s+3,g-23,GOLD[1]); b.r(t+s+1,g-20,5,1,GOLD[1]); b.r(t+s+3,g-9,1,4,GOLD[1]); b.r(t+s+1,g-8,5,1,GOLD[1])
    b.p(t-3,g-14,GOLD[0]); b.p(t+2,g-14,GOLD[0]); b.r(t-15,g,30,2,STEIN[1]); b.r(t-15,g,30,1,STEIN[0])
    if schild: b.r(t-10,g-44,21,14,DK); b.r(t-9,g-43,19,12,HOLZ[0]); b.r(t-8,g-42,17,10,C('#fff6e0')[0]); herz(b,t-3,g-41)
    b.kontur(DK); return b.a
def bandmast(b,x,y0,g,seed=0):
    """Mast mit flatternden Tuechern"""
    b.r(x,y0,2,g-y0,HOLZ[1]); b.r(x,y0,1,g-y0,HOLZ[0]); b.r(x-1,y0-2,4,3,GOLD[1])
    for i in range(3):
        c=TUCH[(i*2+seed)%5]
        for j in range(12): yy=y0+3+i*6+int(round(np.sin(j*.7+i)*1.2)); b.r(x+2+j,yy,1,4 if j<9 else 3,c if j%5<3 else mix(c,DK,.18))
def rasthaus_jurte():
    """grosse Jurte mit dem Herz aller Rasthaeuser. Rueckgabe Bild und Tuerspalte"""
    j=jurte(108,'rot','blau',True,3); W,H=j.shape[1]+22,j.shape[0]+14; b=Bild(W,H); bandmast(b,4,6,H-2,0); bandmast(b,W-16,10,H-2,1); b.kontur(DK); auf(b.a,j,11,14); return b.a,11+int(j.shape[1]/2-.5)+1
def fluegel(winkel=0.,R=42,fehlt=()):
    """Windrad mit vier Tuchfluegeln, Drehung in Grad. fehlt: abgebrochene Fluegel"""
    im=Image.new('RGBA',(2*R+6,2*R+6)); d=ImageDraw.Draw(im); c=R+3
    for k in range(4):
        kurz=k in fehlt; a=np.radians(winkel+90*k); u=np.array([np.sin(a),-np.cos(a)]); v=np.array([np.cos(a),np.sin(a)]); pt=lambda s,q: tuple((np.array([c,c])+u*s+v*q).round().astype(int)); f=TUCH[1] if k%2==0 else hx('#f3d9b0')
        hell=mix(f,(255,255,255),.3) if u[0]*-.5+u[1]*-.8>0 else mix(f,(120,80,60),.22)
        if kurz: d.line([pt(0,0),pt(R*.42,0)],fill=(*DK,255),width=5); d.line([pt(0,0),pt(R*.40,0)],fill=(*HOLZ[1],255),width=3); continue
        d.polygon([pt(11,2),pt(R-1,2),pt(R-1,12),pt(11,12)],fill=(*hell,255),outline=(*DK,255)); 
        for s in range(18,R-2,7): d.line([pt(s,2),pt(s,12)],fill=(*HOLZ[1],255))
        d.line([pt(12,7),pt(R-2,7)],fill=(*mix(hell,HOLZ[1],.5),255)); s0=pt(R-9,3); d.polygon([pt(R-8,3),pt(R-2,3),pt(R-2,11),pt(R-8,11)],fill=(*(TUCH[0] if k%2==0 else TUCH[2]),255))
        d.line([pt(0,0),pt(R,0)],fill=(*DK,255),width=5); d.line([pt(0,0),pt(R-1,0)],fill=(*HOLZ[1],255),width=3); d.line([pt(2,-.6),pt(R-2,-.6)],fill=(*HOLZ[0],255),width=1)
    d.ellipse((c-6,c-6,c+6,c+6),fill=(*DK,255)); d.ellipse((c-5,c-5,c+5,c+5),fill=(*KUPFER[1],255)); d.ellipse((c-4,c-4,c+1,c+1),fill=(*KUPFER[0],255)); b=np.array(im); b[b[...,3]<128]=0; b[b[...,3]>0,3]=255; return b
def lehmwand(b,x,y,w,h,seed=1,f=LEHM):
    n=rausch(w+2,h+2,8,seed)*.6+rausch(w+2,h+2,3,seed+1)*.4
    for j in range(h):
        for i in range(w): t=n[j,i]-.0035*(i-w/2); b.p(x+i,y+j,f[0] if t>.70 else f[1] if t>.34 else mix(f[1],f[2],.55))
    r=np.random.default_rng(seed+5)
    for _ in range(int(w*h/210)):                               # freigelegte Ziegel
        a,e=x+int(r.integers(2,max(3,w-9))),y+int(r.integers(3,max(4,h-6))); b.r(a,e,6,3,f[2]); b.r(a,e,6,1,mix(f[1],f[2],.4)); b.r(a+7,e,3,3,f[2])
def zinnen(b,x,y,w,f=LEHM,br=7,l=5,h=6):
    for i in range(0,w-br+2,br+l): b.r(x+i,y-h,br,h,f[1]); b.r(x+i,y-h,br,1,f[0]); b.r(x+i,y-h,2,h,f[0]); b.r(x+i+br-1,y-h,1,h,f[2])
def turm(b,tc,unten,kappe=True,seed=4,br0=19,br1=28):
    """runder Lehmturm mit Galerie und blauer Haube, die Nabe des Windrads sitzt bei y=44"""
    r=np.random.default_rng(seed)
    for y in range(26,unten):
        q=(y-26)/(unten-26); br=br0+(br1-br0)*q
        for x in range(int(tc-br),int(tc+br)+1):
            d=(x-tc)/br; b.p(x,y,LEHM[0] if d<-.55 else LEHM[1] if d<.18 else LEHM[2] if d<.72 else LEHM[3])
    for _ in range(int((unten-26)/2.4)): x,y=tc+int(r.integers(-br0,br0-2)),int(r.integers(32,max(33,unten-8))); b.r(x,y,6,3,mix(LEHM[2],LEHM[1],.25) if x<tc+4 else LEHM[3]); b.r(x,y,6,1,LEHM[1])
    b.r(tc-5,62,10,14,DK); b.r(tc-4,63,8,12,LI[1]); b.r(tc-4,63,8,4,LI[0]); b.r(tc,63,1,12,HOLZ[2]); b.r(tc-6,76,12,2,LEHM[0])
    b.r(tc-23,52,46,4,HOLZ[1]); b.r(tc-23,52,46,1,HOLZ[0]); [b.r(x,45,2,7,HOLZ[1]) for x in range(tc-22,tc+22,6)]; b.r(tc-23,44,46,2,HOLZ[0])
    if kappe:
        B_=BUNT['blau']
        for y in range(10,30): q=(y-10)/20; br=int(3+20*np.sin(q*np.pi/2)); b.r(tc-br,y,2*br+1,1,B_[0] if q<.25 else B_[1]); b.r(tc-br,y,max(1,br//3),1,B_[0]); b.r(tc+br-br//2,y,br//2+1,1,B_[2])
        for y in range(14,30,5): q=(y-10)/20; br=int(3+20*np.sin(q*np.pi/2)); b.r(tc-br,y,2*br+1,1,B_[2])
        b.r(tc-1,2,2,9,KUPFER[1]); b.r(tc-2,4,4,3,GOLD[0]); b.r(tc-2,8,4,1,KUPFER[0])
def steppenhalle(winkel=22.,rad=True):
    """Lehmburg mit Windturm. Rueckgabe Bild und Tuerspalte. rad=False laesst das Windrad weg, damit es sich im Spiel drehen kann"""
    W,H=138,128; b=Bild(W,H); g=H-2; tx=45; tc=88
    turm(b,tc,g-30)
    # Burgmauer davor
    lehmwand(b,8,g-46,122,46,7); b.r(8,g-46,122,2,LEHM[0]); zinnen(b,9,g-46,121); b.r(8,g-43,122,1,LEHM[2]); b.r(8,g-3,122,4,LEHM[3])
    for x in (6,120):                                            # Ecktuerme
        lehmwand(b,x,g-56,14,56,x); b.r(x,g-56,3,56,LEHM[0]); b.r(x+11,g-56,3,56,LEHM[2]); b.r(x-1,g-58,16,4,LEHM[1]); b.r(x-1,g-58,16,1,LEHM[0]); zinnen(b,x-1,g-58,16,br=4,l=2,h=5); b.r(x+5,g-44,4,8,DK); b.r(x+6,g-43,2,6,LI[1])
    borte(b,20,119,g-40,BUNT['blau'])
    Y,X=np.mgrid[0:H,0:W]; m=((np.abs(X-tx+.5)<=15)&(Y>=g-24))|(np.hypot(X-tx+.5,Y-(g-24))<=15); b.a[m&(Y<g+1)]=(*DK,255); m2=((np.abs(X-tx+.5)<=13)&(Y>=g-24))|(np.hypot(X-tx+.5,Y-(g-24))<=13); b.a[m2&(Y<g+1)]=(*BUNT['rot'][1],255)
    for x in range(tx-13,tx+13,5): b.a[m2&(X==x)&(Y<g+1)]=(*BUNT['rot'][2],255)
    b.a[m2&(X==tx-1)&(Y<g+1)]=(*DK,255); b.r(tx-13,g-20,26,2,GOLD[1]); b.r(tx-13,g-7,26,2,GOLD[1]); b.raster(tx-5,g-18,['.....GG..','....GG...','...GGG...','..GGGGGG.','....GGG..','...GG....','..GG.....','..G......'],{'G':GOLD[0]})
    b.r(tx-19,g-1,38,3,STEIN[1]); b.r(tx-19,g-1,38,1,STEIN[0])
    x0=73; b.r(x0-1,g-34,26,2,GOLD[1]); b.r(x0,g-32,24,24,BUNT['orange'][1]); b.r(x0,g-32,3,24,BUNT['orange'][0]); b.r(x0+21,g-32,3,24,BUNT['orange'][2])
    for i in range(12): b.r(x0+i,g-8,1,min(5,i//2+1),BUNT['orange'][1]); b.r(x0+23-i,g-8,1,min(5,i//2+1),BUNT['orange'][2])
    krone(b,x0+6,g-29); b.raster(x0+8,g-19,['....GG.','...GG..','..GGG..','.GGGGG.','...GG..','..GG...','..G....'],{'G':GOLD[0]}); b.kontur(DK)
    if rad: f=fluegel(winkel); c=np.zeros((H,W+6,4),np.uint8); c[:,:W]=b.a; auf(c,f,tc-f.shape[1]//2,44-f.shape[0]//2); return c,tx
    return b.a,tx
HALLE_NABE=(88,44)                                              # Mitte des Windrads im Bild der Halle
def blitzmast():
    """Kupfermast auf dem Platz, der Blitze faengt. Daher der Name der Stadt"""
    W,H=52,112; b=Bild(W,H); cx=25; g=H-2; F=C('#efe0cc','#cdb8a2','#a08a7a','#6e5a56')
    for i,(w,h) in enumerate(((48,8),(38,8),(28,9))): y=g-8*(i+1)-(1 if i==2 else 0); b.r(cx-w//2,y,w,h,F[1]); b.r(cx-w//2,y,w,2,F[0]); b.r(cx+w//2-5,y,5,h,F[2]); b.r(cx-w//2,y+h-1,w,1,F[3]); [b.r(x,y+2,1,h-3,F[2]) for x in range(cx-w//2+7+i*3,cx+w//2-4,10)]
    b.raster(cx-4,g-23,['....GG..','...GG...','..GGG...','.GGGGG..','...GG...','..GG....'],{'G':GOLD[0]})
    for y in range(14,g-25): br=2 if y<44 else 3; b.r(cx-br,y,2*br+1,1,KUPFER[1]); b.p(cx-br,y,KUPFER[0]); b.r(cx+br-1,y,2,1,KUPFER[2]); 
    for y,w in ((22,9),(34,12),(48,15)):                         # Glasteller
        b.r(cx-w,y,2*w+1,3,hx('#3f8fb0')); b.r(cx-w,y,2*w+1,1,hx('#a6e6f0')); b.r(cx+w//2,y+1,w//2+1,2,hx('#2a6a8c')); b.r(cx-w+2,y+3,2*w-3,1,hx('#23546e')); [b.r(x,y-3,2,3,KUPFER[1]) or b.p(x,y-3,KUPFER[0]) for x in (cx-w+1,cx+w-2)]
    b.r(cx-3,8,7,7,GOLD[1]); b.r(cx-2,7,5,9,GOLD[1]); b.r(cx-2,9,2,3,GOLD[0]); b.r(cx,0,1,8,KUPFER[0]); b.kontur(DK); return b.a
def gatter():
    """Pferch mit drei Schafen"""
    W,H=92,66; b=Bild(W,H); g=H-3; p=STEPPE['weg']; b.r(5,16,W-10,g-16,p[1]); n=rausch(W,H,6,3); b.a[(b.a[...,3]>0)&(n>.62)]=(*p[0],255); b.a[(b.a[...,3]>0)&(n<.30)]=(*p[2],255); r=np.random.default_rng(2)
    for _ in range(16): x,y=int(r.integers(9,W-12)),int(r.integers(20,g-6)); b.r(x,y,4,1,hx('#f0cf7a')); b.p(x+4,y+1,hx('#c79a4a'))
    zaun=lambda y,x0,x1: ([b.r(x0,y+k,x1-x0,2,HOLZ[1]) or b.r(x0,y+k,x1-x0,1,HOLZ[0]) for k in (0,6)],[b.r(x,y-4,4,15,HOLZ[1]) or b.r(x,y-4,1,15,HOLZ[0]) or b.r(x+3,y-4,1,15,HOLZ[2]) or b.r(x,y-5,4,1,mix(HOLZ[0],(255,255,255),.2)) for x in range(x0,x1-2,14)])
    zaun(9,3,W-3); k=Bild(W,H); [auf(b.a,schaf(s),x,y) for x,y,s in ((14,17,0),(50,20,1),(33,31,0))]
    for x in (3,W-7): b.r(x,8,4,g-8,HOLZ[1]); b.r(x,8,1,g-8,HOLZ[0]); b.r(x+3,8,1,g-8,HOLZ[2])
    zaun(g-12,3,W-3); b.kontur(DK); return b.a
def muehlstein():
    b=Bild(28,28); Y,X=np.mgrid[0:28,0:28]; F=C('#e6dccb','#bfb2a0','#928577','#665b55'); q=np.hypot(X-13.5,(Y-14)*1.02); b.a[np.hypot(X-16,(Y-15)*1.02)<=11.5]=(*F[3],255); m=q<=11.5; b.a[m]=(*F[1],255); b.a[m&(X+Y<22)]=(*F[0],255); b.a[m&(X+Y>35)]=(*F[2],255); a=np.arctan2(Y-14,X-13.5); b.a[m&(q>4)&(np.abs(((a/np.pi*4+.12)%1)-.5)<.09)]=(*F[3],255); b.a[q<=3.4]=(*DK,255); b.r(4,24,20,2,STEPPE['weg'][2]); b.kontur(DK); return b.a
def fluegelrest():
    """abgebrochener Muehlenfluegel, steckt im Boden"""
    b=Bild(26,44)
    for i in range(38): x=8+int(i*.16); y=41-i; b.r(x,y,3,1,HOLZ[1]); b.p(x,y,HOLZ[0]); b.p(x+2,y,HOLZ[2])
    for y in range(6,28,6): x=8+int((41-y)*.16); b.r(x+3,y,9 if y%12 else 6,2,HOLZ[1]); b.r(x+3,y,9 if y%12 else 6,1,HOLZ[0])
    for y in range(7,22): x=8+int((41-y)*.16)+3; b.r(x,y,max(0,8-(y*5)%7),1,PAP[1] if (y//3)%2 else PAP[0])
    b.r(21,5,2,20,HOLZ[1]); b.r(4,39,14,3,STEPPE['weg'][2]); b.kontur(DK); return b.a
# ---------- Festungsmauer rings um die Stadt
def mauerring(rows):
    """gibt die Mauer als stehende Dinge zurueck. Tore dort, wo der Weg den Rand kreuzt"""
    O=[]; H,B=len(rows),len(rows[0])
    def lauf(w,h,seed,quer=True):                                # Mauerkrone von oben
        b=Bild(w,h); lehmwand(b,0,0,w,h,seed,[mix(c,(255,240,210),.12) for c in LEHM]); 
        if quer: b.r(0,0,w,1,LEHM[0]); zinnen(b,1,7,w,h=6); b.r(0,7,w,1,LEHM[2]); b.r(0,h-6,w,1,LEHM[2])
        else:
            b.r(0,0,w,h,mix(LEHM[1],LEHM[0],.35)); n=rausch(w,h,9,seed); b.a[n>.66]=(*LEHM[0],255); b.a[n<.28]=(*mix(LEHM[1],LEHM[2],.4),255)
            for x in (0,w-7):
                b.r(x,0,7,h,LEHM[2])
                for y in range(2,h,13): b.r(x,y,7,8,LEHM[1]); b.r(x,y,7,3,LEHM[0]); b.r(x+6,y,1,8,LEHM[2])
            b.r(7,0,1,h,LEHM[3]); b.r(w-8,0,1,h,LEHM[3])
        return b
    for a,e in ((1,10),(12,21)):
        w=(e-a)*T; b=Bild(w,T+4); lehmwand(b,0,9,w,T-5,a); b.r(0,8,w,2,LEHM[0]); zinnen(b,1,9,w,h=8); b.r(0,T+2,w,2,LEHM[3]); [b.r(x,13,3,7,DK) or b.r(x+1,14,1,5,hx('#5a3a30')) for x in range(18,w-8,40)]; b.kontur(DK); O.append([T+3,b.a,a*T,0,0,0])
        b=lauf(w,T,a+5); b.r(0,0,w,1,DK); O.append([18*T,b.a,a*T,17*T,0,0])
    for x in (0,21): b=lauf(T,16*T,x+3,False); b.r(0 if x else T-1,0,1,16*T,DK); O.append([17*T-1,b.a,x*T,T,0,0])
    def turm(spitz=False):
        b=Bild(34,50); g=48; lehmwand(b,3,16,28,g-16,3); b.r(3,16,5,g-16,LEHM[0]); b.r(25,16,6,g-16,LEHM[2]); b.r(1,12,32,6,LEHM[1]); b.r(1,12,32,1,LEHM[0]); b.r(1,17,32,1,LEHM[3]); zinnen(b,1,12,32,br=6,l=3,h=6); b.r(14,24,6,11,DK); b.r(15,25,4,9,LI[1]); b.r(15,25,4,3,LI[0])
        if spitz: b.r(16,0,2,8,HOLZ[1]); [b.r(18,1+i,9-abs(i-2)*2,1,TUCH[2] if i<3 else BUNT['rot'][2]) for i in range(5)]
        b.kontur(DK); return b.a
    for x,y in ((0,0),(20,0),(0,16),(20,16)): O.append([(y+2)*T-2 if y else 2*T-6,turm(),x*T+(-4 if x==0 else 14),(y+2)*T-(52 if y else 56),0,0])
    for x in (9,12): O.append([2*T-8,turm(True),x*T-6,2*T-58,0,0]); 
    return O
def proben(): return [jurte(),jurte(88,'orange','gruen',seed=5),rasthaus_jurte()[0],steppenhalle()[0],blitzmast(),gatter(),muehlstein(),fluegelrest()]
