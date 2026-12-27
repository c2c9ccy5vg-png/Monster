"""Gebaeude fuer Mooshain: Rasthaus als Fachwerkhaus, Mooshalle als Steinhalle mit Moosdach. Ein Punkt = ein Kartenpunkt."""
import numpy as np
from PIL import Image
from welt import Bild,hx,mix,auf,rausch
def C(*a): return [hx(c) for c in a]
HOLZ=C('#8f6343','#6a4631','#4a2f26'); PUTZ=C('#fbf3e0','#efe2c8','#d8c6a8','#b9a488'); STEIN=C('#d6d2c2','#b9b5a5','#96928a','#6f6c70')
ROT=C('#dd7a5f','#c4574a','#9c3f43','#6f2b38'); MOOSD=C('#8fb877','#6a9a62','#4c7a55','#345646'); GOLD=C('#ffe08a','#e3ae48','#b47a32','#7a4e2a')
GLAS=C('#e6f6fb','#9fd0e6','#6aa5c9','#3f6f9c'); DK=hx('#2a2036'); GRUEN=C('#6fae6a','#4a8a56','#336545')
def ziegel(b,m,x0,y0,y1,f,seed=1,hoehe=6,breite=7,moos=None,licht=None):
    """Dachziegel in der Maske m(y,x) von y0 bis y1"""
    h,w=m.shape; r=np.random.default_rng(seed); n=rausch(w,h,9,seed)
    for y in range(y0,y1):
        k=(y-y0)//hoehe; q=(y-y0)%hoehe; vs=(k%2)*(breite//2)
        for x in range(w):
            if not m[y,x]: continue
            i=(x-x0+vs)//breite; u=(x-x0+vs)%breite; rr=((i*7919+k*104729+seed*31)%97)/97
            t=1
            if q==0: t=0
            if q==hoehe-1: t=3 if u in(0,1,breite-1) or True else 2
            if q==hoehe-2 and u in(0,breite-1): t=3
            if u==0 and 0<q<hoehe-1: t=2
            if t==1 and rr>.80: t=2
            if t==1 and rr<.14: t=0
            if licht is not None and licht(x,y) and t<3: t=min(3,t+1)
            c=f[t]
            if moos and n[y,x]>moos(x,y): c=MOOSD[min(3,t+ (0 if t else 0))]
            b.p(x,y,c)
def fenster(b,x,y,w=13,h=12,laden=None,kasten=True,seed=0,bogen=False):
    if laden:
        for xx in (x-4,x+w+1):
            b.r(xx-1,y,5,h,DK); b.r(xx,y+1,3,h-2,laden[1]); b.r(xx,y+1,1,h-2,laden[0])
            for yy in range(y+2,y+h-1,2): b.r(xx,yy,3,1,laden[2])
    b.r(x-1,y-1,w+2,h+2,DK); b.r(x,y,w,h,PUTZ[0]); b.r(x+1,y+1,w-2,h-2,GLAS[2])
    b.r(x+1,y+1,w-2,3,GLAS[1]);
    for i in range(3): b.p(x+3+i,y+4-i,GLAS[0]); b.p(x+4+i,y+4-i,GLAS[0])
    b.r(x+w//2,y,1,h,PUTZ[1]); b.r(x,y+h//2,w,1,PUTZ[1]); b.r(x+1,y+h-2,w-2,1,GLAS[3])
    if bogen:
        for xx in (x-1,x+w): b.a[y-1,xx]=0; b.a[y,xx if xx<x else xx]=(*DK,255)
    if kasten:
        r=np.random.default_rng(seed); b.r(x-2,y+h,w+4,5,DK); b.r(x-1,y+h+1,w+2,3,HOLZ[0]); b.r(x-1,y+h+3,w+2,1,HOLZ[1])
        for i in range(w+2):
            b.p(x-1+i,y+h,GRUEN[1] if i%3 else GRUEN[2])
            if i%3==1: c=[C('#ff9db0','#dd4f6e'),C('#fff3f6','#f2b4c4'),C('#ffd75e','#e39a35')][r.integers(3)]; b.p(x-1+i,y+h-1,c[0]); b.p(x+i,y+h-1,c[1]); b.p(x-1+i,y+h,c[1])
def balken(b,x,y,w,h):
    b.r(x,y,w,h,HOLZ[1])
    if w>=h: b.r(x,y,w,1,HOLZ[0]); b.r(x,y+h-1,w,1,HOLZ[2])
    else: b.r(x,y,1,h,HOLZ[0]); b.r(x+w-1,y,1,h,HOLZ[2])
def schraeg(b,x0,y0,x1,y1,d=3):
    n=max(abs(x1-x0),abs(y1-y0))
    for i in range(n+1):
        x=round(x0+(x1-x0)*i/n); y=round(y0+(y1-y0)*i/n)
        for j in range(d): b.p(x+j,y,HOLZ[0] if j==0 else HOLZ[2] if j==d-1 else HOLZ[1])
def putz(b,x,y,w,h,seed=2):
    n=rausch(w,h,6,seed)
    for j in range(h):
        for i in range(w): b.p(x+i,y+j,PUTZ[0] if n[j,i]>.72 else PUTZ[2] if n[j,i]<.18 else PUTZ[1])
def sockel(b,x,y,w,h=6,seed=4):
    r=np.random.default_rng(seed); b.r(x,y,w,h,STEIN[3]); xx=x
    while xx<x+w:
        d=min(int(r.integers(6,11)),x+w-xx); b.r(xx,y+1,d-1,h-2,STEIN[1]); b.r(xx,y+1,d-1,1,STEIN[0]); b.r(xx,y+h-2,d-1,1,STEIN[2]); xx+=d
def herz(b,x,y):
    z=['.##.##.','#rR#rr#','#Rrrrr#','#rrrrd#','.#rrd#.','..#d#..','...#...']; b.raster(x,y,z,{'#':DK,'R':hx('#ffb3b8'),'r':hx('#e0495f'),'d':hx('#a82f4c')})
def rasthaus():
    W,H=120,98; b=Bild(W,H); cx=60; g=H-2                     # g = Bodenlinie
    # Schornstein
    b.r(89,6,12,24,DK); b.r(90,8,10,22,ROT[2]); b.r(88,4,14,4,DK); b.r(89,5,12,2,STEIN[1])
    for y in range(9,30,4): b.r(90,y+2,10,1,ROT[3]); b.r(91+((y//4)%2)*4,y,3,2,ROT[1])
    # Wand
    wy=62; putz(b,7,wy,106,g-wy); 
    for x in (7,108): balken(b,x,wy,5,g-wy)
    for x in (39,77): balken(b,x,wy,4,g-wy)
    balken(b,7,wy+3,106,4); sockel(b,6,g-6,108)
    schraeg(b,12,g-8,18,wy+8); schraeg(b,105,g-8,99,wy+8)
    b.r(7,wy,106,3,PUTZ[3])
    fenster(b,20,wy+9,13,11,GRUEN,True,1); fenster(b,87,wy+9,13,11,GRUEN,True,2)
    # Dach: Walm, vorn heruntergezogen
    m=np.zeros((H,W),bool)
    for y in range(16,wy+3):
        e=int(round((wy+3-y)*.24)); m[y,e:W-e]=True
    ziegel(b,m,0,16,wy+3,ROT,3,moos=lambda x,y:.90-.17*(y>50)-.11*(x<36)-.05*(y<24),licht=lambda x,y:x>W-16-(wy-y)*.24)
    for x in range(11,W-11): b.p(x,14,ROT[0] if x%6 else ROT[2]); b.p(x,15,ROT[1] if x%6 else ROT[3]); b.p(x,16,ROT[3])
    b.r(0,wy+2,W,1,ROT[3]); b.r(1,wy+3,W-2,2,HOLZ[2])
    # Zwerchgiebel mit Eingang
    gx0,gx1=40,80; sp=24
    for y in range(sp,wy+4):
        br=int((y-sp)*.62)+1; br=min(br,20)
        for x in range(cx-br,cx+br): b.p(x,y,PUTZ[1] if (x*3+y*5)%11 else PUTZ[0])
    putz(b,cx-18,wy-4,36,g-wy+4-6,9)
    balken(b,cx-19,wy-6,38,4); balken(b,cx-19,wy-2,4,g-wy-4); balken(b,cx+15,wy-2,4,g-wy-4); balken(b,cx-1,sp+9,3,wy-sp-15)
    schraeg(b,cx-13,wy-7,cx-3,wy-22,3); schraeg(b,cx+11,wy-7,cx+1,wy-22,3)
    for i in range(27):                                          # Giebelbretter mit Ziegelrand
        y=sp-4+int(i*1.5); xl,xr=cx-1-i,cx+i
        for j in range(6):
            c=[ROT[0],ROT[1],ROT[1],ROT[2],HOLZ[1],HOLZ[2]][j]; c2=[ROT[1],ROT[1],ROT[2],ROT[3],HOLZ[1],HOLZ[2]][j]
            for q in (0,1): b.p(xl,y+j+q,c); b.p(xr,y+j+q,c2)
    b.r(cx-9,42,19,13,DK); b.r(cx-8,43,17,11,HOLZ[0]); b.r(cx-7,44,15,9,PUTZ[0]); herz(b,cx-3,45)
    # Tuer
    dx,dy,dw,dh=cx-10,g-30,20,30
    b.r(dx-2,dy-1,dw+4,dh+1,DK); b.r(dx-1,dy,dw+2,dh,HOLZ[0]); b.r(dx+1,dy+2,dw-2,dh-2,hx('#7e4a2f'))
    for x in range(dx+1,dx+dw-1,4): b.r(x,dy+2,1,dh-2,HOLZ[2]); b.r(x+1,dy+2,1,dh-2,hx('#96603c'))
    b.r(dx+5,dy+6,10,8,DK); b.r(dx+6,dy+7,8,6,hx('#ffe9a3')); b.r(dx+6,dy+11,8,2,hx('#f2bd5a')); b.r(dx+10,dy+7,1,6,HOLZ[2]); b.r(dx+6,dy+9,8,1,HOLZ[2])
    b.r(dx+dw-5,dy+18,2,2,GOLD[0]); b.p(dx+dw-4,dy+19,GOLD[2]); b.r(dx+2,dy+3,dw-4,1,HOLZ[2])
    b.r(dx-3,g-1,dw+6,3,DK); b.r(dx-2,g-1,dw+4,2,STEIN[1]); b.r(dx-2,g-1,dw+4,1,STEIN[0])
    for x in (cx-17,cx+13):                                       # Laternen
        b.r(x,g-24,4,7,DK); b.r(x+1,g-23,2,5,hx('#ffe08a')); b.p(x+1,g-22,hx('#fff6d6'))
    b.kontur(DK); return b.a
def mauer(b,x,y,w,h,seed=5,f=STEIN):
    r=np.random.default_rng(seed); b.r(x,y,w,h,f[2]); yy=y; k=0
    while yy<y+h:
        hh=min(6,y+h-yy); xx=x-(k%2)*5
        while xx<x+w:
            d=int(r.integers(8,13)); a,e=max(xx,x),min(xx+d-1,x+w); t=r.random()
            if e>a: b.r(a,yy,e-a,hh-1,f[1] if t<.75 else mix(f[1],f[2],.45)); b.r(a,yy,e-a,1,f[0])
            xx+=d
        yy+=6; k+=1
def krone(b,x,y):
    b.raster(x,y,['.#...#...#.','#G#.#G#.#G#','#GG#GGG#Gg#','#GGGGGGGgg#','#GgRgbgRgd#','#ggggggggd#','.#########.'],{'#':DK,'G':GOLD[0],'g':GOLD[1],'d':GOLD[2],'R':hx('#e0495f'),'b':hx('#7fc4e0')})
def halle():
    W,H=128,112; b=Bild(W,H); g=H-2; cx=46
    # Seitenfluegel
    wy=78; mauer(b,76,wy,46,g-wy,7); b.r(76,wy,46,3,STEIN[3])
    for x in (88,107):
        b.r(x-1,wy+7,11,17,DK); b.r(x,wy+8,9,15,GLAS[2]); b.r(x,wy+8,9,4,GLAS[1]); b.r(x+4,wy+8,1,15,GOLD[2]); b.r(x,wy+15,9,1,GOLD[2])
        for i in range(3): b.p(x+1+i,wy+13-i,GLAS[0])
        for xx in (x-1,x+9): b.p(xx,wy+7,STEIN[1])
    m=np.zeros((H,W),bool)
    for y in range(42,wy+3): e=int(round((wy+3-y)*.22)); m[y,68:W-e]=True
    ziegel(b,m,0,42,wy+3,MOOSD,5,licht=lambda x,y:x>W-13-(wy-y)*.22); b.r(68,41,W-76,1,MOOSD[0]); b.r(68,40,W-76,1,MOOSD[1]); b.r(68,wy+2,W-69,1,MOOSD[3]); b.r(68,wy+3,W-70,2,HOLZ[2])
    # Giebelfront
    sp,tr=10,48
    for y in range(sp,tr+2):
        br=int((y-sp)*.86)+1
        for x in range(cx-br,cx+br): b.p(x,y,STEIN[1])
    mt=Bild(W,H); mauer(mt,cx-33,sp,66,g-sp,3); ma=np.zeros((H,W),bool)
    for y in range(sp,g): br=min(33,int((y-sp)*.86)+1); ma[y,cx-br:cx+br]=True
    b.a[ma]=mt.a[ma]
    b.r(cx-33,tr+8,66,3,STEIN[0]); b.r(cx-33,tr+11,66,1,STEIN[3])
    for x in (cx-33,cx+28):                                     # Eckpfeiler
        b.r(x,tr+10,5,g-tr-10,STEIN[1]); b.r(x,tr+10,1,g-tr-10,STEIN[0]); b.r(x+4,tr+10,1,g-tr-10,STEIN[3]); b.r(x-1,tr+9,7,3,STEIN[0]); b.r(x-1,tr+12,7,1,STEIN[3]); b.r(x-1,g-5,7,5,STEIN[1]); b.r(x-1,g-5,7,1,STEIN[0])
    for i in range(43):                                          # Dachkante
        y=sp-6+int(i*1.16); xl,xr=cx-1-i,cx+i
        for j in range(8):
            c=[MOOSD[0],MOOSD[1],MOOSD[1],MOOSD[2],MOOSD[3],HOLZ[1],HOLZ[1],HOLZ[2]][j]; c2=[MOOSD[1],MOOSD[1],MOOSD[2],MOOSD[2],MOOSD[3],HOLZ[1],HOLZ[2],HOLZ[2]][j]
            for q in (0,1): b.p(xl,y+j+q,c); b.p(xr,y+j+q,c2)
    # rundes Feld mit Krone
    Y,X=np.mgrid[0:H,0:W]; q=(X-cx+.5)**2+(Y-41)**2
    for rr,c in ((13.2,DK),(12.2,GOLD[1]),(10.6,GOLD[3]),(9.8,GRUEN[2])): b.a[q<=rr*rr]=(*c,255)
    b.a[(q<=12.2**2)&(q>10.6**2)&(X+Y<cx+41-4)]=(*GOLD[0],255); krone(b,cx-6,38)
    # Tor
    dw,dh=24,33; dx,dy=cx-12,g-dh
    def bogen(x0,y0,w,h,c,rd=8):
        for y in range(y0,y0+h):
            for x in range(x0,x0+w):
                u=max(x0+rd-x-1,x-(x0+w-rd),0); v=max(y0+rd-y-1,0)
                if u*u+v*v<=rd*rd: b.p(x,y,c)
    bogen(dx-4,dy-4,dw+8,dh+4,DK,11); bogen(dx-3,dy-3,dw+6,dh+3,STEIN[0],10); bogen(dx-1,dy-1,dw+2,dh+1,DK,9); bogen(dx,dy,dw,dh,GOLD[1],8)
    for x in range(dx,dx+dw):
        for y in range(dy,g):
            if tuple(b.a[y,x,:3])==GOLD[1]:
                if x in(dx+11,dx+12): b.p(x,y,GOLD[3])
                elif (x-dx)%4==0: b.p(x,y,GOLD[2])
                elif (x-dx)%4==1: b.p(x,y,GOLD[0])
    for y in (dy+9,dy+20): b.r(dx+1,y,10,2,HOLZ[2]); b.r(dx+13,y,10,2,HOLZ[2]); b.r(dx+1,y,10,1,HOLZ[1]); b.r(dx+13,y,10,1,HOLZ[1])
    b.r(dx+8,dy+14,2,3,PUTZ[0]); b.r(dx+14,dy+14,2,3,PUTZ[0])
    b.r(dx-5,g-1,dw+10,3,DK); b.r(dx-4,g-1,dw+8,2,STEIN[1]); b.r(dx-4,g-1,dw+8,1,STEIN[0])
    for x in (cx-27,cx+19):                                      # Banner
        b.r(x-1,tr+13,10,2,DK); b.r(x-1,tr+13,10,1,GOLD[1]); b.r(x,tr+15,8,20,GRUEN[1]); b.r(x,tr+15,2,20,GRUEN[0]); b.r(x+6,tr+15,2,20,GRUEN[2])
        for i in range(4): b.r(x+i,tr+35,1,i+1,GRUEN[1] if i else GRUEN[0]); b.r(x+7-i,tr+35,1,i+1,GRUEN[2])
        b.raster(x+1,tr+20,['..gg..','.gggg.','gGgGgg','.gGgg.','..Gg..','..g...'],{'g':GOLD[0],'G':GOLD[2]})
    b.kontur(DK); return b.a
if __name__=='__main__':
    a,c=rasthaus(),halle(); W=Image.new('RGB',(262,116),hx('#8fce7a'))
    for i,q in enumerate((a,c)): im=Image.fromarray(q); W.paste(im,(6+i*128,112-im.height),im)
    W.resize((262*6,116*6),Image.NEAREST).save('ansicht.png')
