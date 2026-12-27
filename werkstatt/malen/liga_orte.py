"""Liga: die Liga-Halle mit Zuschauern, das Archiv der Ahnen und der Pfad der Krone"""
from innen import *
from liga import *
from gebirge_orte import eisfeld,EISF
from innen1 import regal
from scipy.ndimage import gaussian_filter as GF
FLAMMEN=[C('#d8ffb0','#7fd05a'),C('#a8f0b0','#3fa06a'),C('#c8fcff','#4fc0d4'),C('#fff4b0','#f0c040'),C('#ffd08a','#f07030'),C('#e0c8ff','#9a78dc'),C('#ffffff','#a8d8f4'),C('#fffbe0','#ffd35a')]
def feuersaeule(i,h=58):
    """freistehende Saeule aus dem Stein der Region i mit Flamme in ihrer Farbe"""
    b=Bild(28,h+14); g=h+12; b.r(4,g-6,20,6,DK); b.r(5,g-5,18,5,MA[1]); b.r(5,g-5,18,1,MA[0]); b.r(18,g-5,5,5,MA[2]); saeule(b,14,26,g-5,REG[i],12,True,SCHMUCK[i]); b.r(5,18,18,6,DK); b.r(6,19,16,4,GD[1]); b.r(6,19,16,1,GD[0]); b.r(16,19,6,4,GD[2]); a,c=FLAMMEN[i]; b.raster(8,5,['.....a......','....aa..a...','.a..aba.aa..','.aa.abbaba..','.abaabbbba..','.abbbccbba..','aabbccccbba.','abbcccccbba.','abbcccccbba.','.abbcccbba..','..abbbbba...','...aaaaa....','...aaaa.....'],{'a':mix(c,DK,.10),'b':c,'c':a}); b.kontur(DK); return b.a
def feuerschale(i):
    """niedrige Schale aus dem Stein der Region i, verdeckt niemanden dahinter"""
    b=Bild(30,30); g=28; f=REG[i]; b.r(9,g-4,12,4,MA[1]); b.r(9,g-4,12,1,MA[0]); [b.r(4+j,g-12+j,22-2*j,1,f[1] if j<4 else f[2]) or b.r(4+j,g-12+j,4,1,f[0]) or b.r(22-j,g-12+j,4,1,f[3]) for j in range(8)]; b.r(3,g-14,24,3,GD[1]); b.r(3,g-14,24,1,GD[0]); b.r(20,g-13,7,2,GD[2]); a,c=FLAMMEN[i]; b.raster(8,1,['.....a......','.a..aa..a...','.aa.aba.aa..','.abaabbaba..','.abbabbbba..','aabbccbbbba.','abbccccbbba.','abbccccccba.','.abccccccb..','.abbccccba..','..abbbbba...'],{'a':mix(c,DK,.10),'b':c,'c':a}); b.kontur(DK); return b.a
def championthron():
    """Thron der Champions: Marmor, violettes Polster, Krone und Lorbeer"""
    W,H=60,62; b=Bild(W,H); g=H-2; Y,X=np.mgrid[0:H,0:W]; cx=30
    m=((np.abs(X-cx+.5)<=16)&(Y>=18))|(np.hypot(X-cx+.5,Y-18)<=16); m&=Y<=g-8; b.a[m]=(*GD[1],255); b.a[m&(X<cx-10)]=(*GD[0],255); b.a[m&(X>cx+9)]=(*GD[2],255); i=((np.abs(X-cx+.5)<=11)&(Y>=19))|(np.hypot(X-cx+.5,Y-19)<=11); i&=Y<=g-10; b.a[i]=(*VI[1],255); b.a[i&(X<cx-6)]=(*VI[0],255); b.a[i&(X>cx+5)]=(*VI[2],255); [b.p(cx-6+(k%3)*6-(k//3)%2*3,24+(k//3)*6,VI[3]) for k in range(9)]
    for s in (-1,1): x=cx+s*17-3; b.r(x,g-24,7,17,MA[1]); b.r(x,g-24,2,17,MA[0]); b.r(x-1,g-27,9,4,GD[1]); b.r(x-1,g-27,9,1,GD[0])
    b.r(cx-13,g-17,26,8,VI[1]); b.r(cx-13,g-17,26,2,VI[0]); b.r(cx-13,g-9,26,3,GD[2]); b.r(2,g-7,56,4,MA[1]); b.r(2,g-7,56,1,MA[0]); b.r(0,g-3,60,4,MA[2]); b.r(0,g-3,60,1,MA[0]); lorbeer(b,cx,14,9); krone(b,cx-5,9); b.kontur(DK); return b.a
def rinne_liga(art='trocken',seed=4):
    """Wasserrinne aus Marmor, 440x44. Trocken sieht man das Mosaik am Grund"""
    W,H=440,44; b=np.zeros((H,W,4),np.uint8); b[...,3]=255; Y,X=np.mgrid[0:H,0:W]; n=rausch(W,H,9,seed); n2=rausch(W,H,4,seed+1); r=np.random.default_rng(seed); v=LIGA['wasser']; M=C('#9fc0e0','#7a9fcc','#5f82b4','#3f5c8c')
    if art!='voll' and art!='voll2':
        k=((X//4)*7+(Y//4)*13)%5; b[...,:3]=M[1]; b[k==0,:3]=mix(M[1],M[0],.5); b[k==3,:3]=mix(M[1],M[2],.5); b[(X%4==3)|(Y%4==3),:3]=M[2]
        for x0 in range(0,W,44):                                 # Wellenband aus Gold und Weiss
            for i in range(44): y=int(21+7*np.sin((i/44)*2*np.pi)); b[y-1:y+2,x0+i,:3]=MA[0]; b[y+2,x0+i,:3]=GD[1]
        q=(n>.76)&(Y>6); b[q,:3]=(b[q,:3]*.90).astype(np.uint8)
    if art=='kommt': k=(n*.55+n2*.45)>.47; b[k,:3]=v[1]; b[k&(n>.6),:3]=v[3]; e=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)); b[e,:3]=v[4]
    if art in('voll','voll2'):
        o=5 if art=='voll2' else 0; b[...,:3]=v[2]; m=np.roll(n,o*2,1); b[m>.60,:3]=v[1]; b[m<.25,:3]=mix(v[2],hx('#1f5f9a'),.4)
        for y in range(5,H-4,7):
            x=int(r.integers(0,14))+o
            while x<W-9:
                if r.random()<.72: b[y,x+1:x+6,:3]=v[3]; b[y+1,x,:3]=v[3]; b[y+1,x+6,:3]=v[3]; b[y,x+2:x+4,:3]=v[4]
                x+=int(r.integers(13,25))
        s=((X+o*3)//3%4<3); b[(Y<2)&s,:3]=v[4]; b[(Y>=H-2)&s,:3]=v[4]
    b[:3,:,:3]=(b[:3,:,:3]*.70).astype(np.uint8); return b
def signal_liga(rot):
    b=Bild(11,18); c=C('#ffb09a','#ef4f4a','#a02a38') if rot else C('#c4ffc4','#3fcf7a','#1f8052'); b.r(2,13,7,4,MA[1]); b.r(2,13,7,1,MA[0]); b.r(3,4,5,8,c[1]); b.r(3,4,2,3,c[0]); b.r(3,11,5,1,c[2]); b.r(2,2,7,2,GD[1]); b.r(2,2,7,1,GD[0]); b.r(4,1,3,1,GD[1]); b.r(2,12,7,1,GD[2]); b.kontur(DK); return b.a
GAESTE=(['Dorfältester Ruben','Alte Marta','Junge Nele','Händler Kurt','Förstersfrau Ida','Kräutersammler Jo','Kind Pim','Schreiber Anselm','Kapitänin Wilma','Taucher Ben','Alter Seebär','Reiterin Hanne','Bogner Falk'],
        ['Hirte Bo','Schmiedin Runa','Aschegräber Tom','Wirtin Cara','Bote Nils','Seherin Alma','Moorkundiger Veit','Grufti Odo','Bergwacht Silke','Steinmetz Gorm','Kletterin Mai','Alter Wirt','Wanderer Ove'])
def tribuene(O):
    """an beiden Seiten sitzen die Leute, denen man auf der Reise begegnet ist"""
    for s,N in enumerate(GAESTE):
        for i,n in enumerate(N):
            b,m=karte_ansicht(n,'e' if s==0 else 's'); b=b[:,max(0,m-9):m+9]; O.append([2*T+22+i*24,b,(1 if s==0 else 21*T+3),2*T+22+i*24-b.shape[0],0,0])
        b=Bild(6,16*T-8); b.r(0,0,6,b.h,MA[1]); b.r(0 if s else 4,0,2,b.h,MA[2] if s==0 else MA[0]); b.r(2,0,2,b.h,GD[1]); [b.r(0,y,6,4,GD[2]) or b.r(0,y,6,1,GD[0]) for y in range(0,b.h,22)]; b.kontur(DK); O.append([17*T+1,b.a,T-5 if s==0 else 21*T-1,T+6,0,0])
from karte import ansicht as karte_ansicht
HALLE7_SPERR=[[x,1] for x in range(8,14)]+[[x,2] for x in range(9,13)]
def ligahalle_innen(hauptfigur=None,leute_an=True,ebenen=False,flut='trocken'):
    o=ORTE['halle7']; rows=o['rows']; H,B=18*T,22*T; z=np.zeros((H,B,4),np.uint8); z[...,3]=255; Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,15,3)*.55+rausch(B,H,5,4)*.45; w=LIGA['weg']; k=((X//T)+(Y//T))%2==0
    z[...,:3]=w[1]; z[k,:3]=mix(w[2],w[1],.25); a=(np.abs(n-.5)<.012)&~k; z[a,:3]=mix(w[2],w[1],.42); z[(n>.70)&~k,:3]=w[0]; f=(X%T==0)|(Y%T==0); z[f,:3]=mix(w[2],w[3],.35)
    for y in range(18):
        for x in range(22): e=(np.abs(X-x*T)+np.abs(Y-y*T))<=2 if False else None
    yy,xx=np.mgrid[T:H:T,T:B:T]; [z.__setitem__((slice(y-1,y+2),x,slice(0,3)),GD[1]) or z.__setitem__((y,slice(x-1,x+2),slice(0,3)),GD[1]) for y,x in zip(yy.ravel(),xx.ravel())]
    def teppich_(y0,y1,x0,x1):
        z[y0:y1,x0:x1,:3]=VI[1]; q=np.zeros((H,B),bool); q[y0:y1,x0:x1]=True; z[q&((((X-11*T)//3)+(Y//6))%2==0),:3]=mix(VI[1],VI[2],.22); z[y0:y1,x0:x0+3,:3]=GD[1]; z[y0:y1,x1-3:x1,:3]=GD[2]; z[y0:y1,x0+3:x0+4,:3]=VI[3]; z[y0:y1,x1-4:x1-3,:3]=VI[3]; z[y0:y0+2,x0:x1,:3]=GD[1]; z[y1-2:y1,x0:x1,:3]=GD[2]
    teppich_(10*T+3,17*T,10*T+2,12*T-2); teppich_(6*T+4,8*T-4,10*T+2,12*T-2); teppich_(1*T+4,4*T-4,4*T+4,18*T-4)
    m=np.zeros((H,B),bool); m[4*T:6*T,T:21*T]=True; eisfeld(z,m,7); 
    for y in (4*T,6*T,8*T,10*T): z[y-3:y-2,T:21*T,:3]=MA[0]; z[y-2:y,T:21*T,:3]=GD[1]; z[y:y+1,T:21*T,:3]=GD[3]; z[y+1:y+2,T:21*T,:3]=MA[0]
    z[8*T:10*T,T:21*T]=rinne_liga(flut if not ebenen else 'trocken'); O=[]
    lichtkreis=[(9,11,0),(12,11,1),(6,7,2),(15,7,3),(6,3,4),(15,3,5)]
    for x,y,i in lichtkreis: waldlicht(z,x*T+11,(y+1)*T-4,30,FLAMMEN[i][1])
    for x,y,i in lichtkreis+[(8,1,6),(13,1,7)]: b=feuerschale(i) if y==3 else feuersaeule(i,38 if y>1 else 34); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]+1,0,0]); schatten(z,x*T+12,(y+1)*T-3,12,4,.76)
    t_=championthron(); O.append([3*T-5,t_,11*T-30,3*T-4-t_.shape[0]+1,0,0])
    # Rueckwand mit den Bannern der acht Gebiete
    b=Bild(B,HOCHW); marmorwand(b,0,6,B,24,5); b.r(0,4,B,3,GD[1]); b.r(0,4,B,1,GD[0]); b.r(0,7,B,1,GD[3]); b.r(0,HOCHW-3,B,3,MA[3])
    for i,x in enumerate((40,76,112,148,B-162,B-126,B-90,B-54)): b.r(x-1,8,16,2,GD[2]); b.r(x,10,14,14,FAHNE[i]); b.r(x,10,3,14,mix(FAHNE[i],(255,255,255),.35)); b.r(x+11,10,3,14,mix(FAHNE[i],DK,.28)); [b.p(x+j,24,FAHNE[i]) or b.p(x+13-j,24,FAHNE[i]) for j in range(5)]; b.raster(x+4,14,['w..w.w','wwwwww','wwwwww'],{'w':(255,255,255)})
    O.append([T,b.a,0,T-HOCHW,0,0]); z[T:T+6,T:21*T,:3]=(z[T:T+6,T:21*T,:3]*.74).astype(np.uint8)
    for x0,x1 in ((0,T),(21*T,B)): z[T:17*T,x0:x1,:3]=VI[2]; z[T:17*T,x0:x1,:3][((Y[T:17*T,x0:x1]//12)%2==0)]=mix(VI[2],VI[3],.35)
    z[17*T:,:,:3]=MA[2]; z[17*T:17*T+2,:,:3]=DK; z[17*T+2:17*T+5,:,:3]=GD[1]; z[17*T+5:,:,:3]=mix(MA[2],MA[3],.35); z[17*T:,10*T:12*T,:3]=hx('#fff6e0'); tribuene(O)
    pfeil(z,11*T,17*T-9,'s')
    if not ebenen:
        for x in (T+2,21*T-13): O.append([8*T-1,signal_liga(flut!='trocken'),x,8*T-19,0,0])
        if leute_an:
            for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
        if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,14)+1,int(u)-2,rx,ry,.78)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
def waldlicht(z,x,y,r,c): lichtschein(z,x,y,r,'#%02x%02x%02x'%tuple(int(v) for v in c),.30)
# ============================ Archiv ============================
ARC=dict(front=C('#efe6d8','#d4c4b4','#a8968e','#6f5f68'),oben=C('#6a5478','#4e3c60','#392b49','#251c33'),boden=C('#c9b49a','#ab927a','#8c745f','#5f4c44')); PARK=C('#c99a68','#a87a4e','#84593a','#573a2c')
def parkett(H,B,seed=3):
    """Fischgraetparkett"""
    z=np.zeros((H,B,4),np.uint8); z[...,3]=255; z[...,:3]=PARK[2]; r=np.random.default_rng(seed)
    for y in range(-24,H+24,6):
        for x in range(-24,B+24,24):
            for s_ in (0,1):
                c=PARK[1] if (t_:=r.random())<.6 else mix(PARK[1],PARK[0],.5) if t_<.85 else mix(PARK[1],PARK[2],.5)
                for i in range(12):
                    xx=x+s_*12+i; yy=y+(i//2 if s_==0 else 6-i//2)
                    if 0<=xx<B:
                        for j in range(5): (0<=yy+j<H) and z[yy+j,xx,:3].__setitem__(slice(None),mix(c,PARK[0],.45) if j==0 else c)
    return z
def buecherwand(b,x0,x1,oben,unten,seed=1):
    """Regalwand, reich gefuellt, mit goldenen Leisten"""
    r=np.random.default_rng(seed); b.r(x0,oben,x1-x0,unten-oben,HOLZ[2]); y=oben+3; FB=[C('#c9706a','#8f4044','#5f2a34'),C('#5f9ac4','#38648a','#24405c'),C('#7fb07a','#4a7a50','#2f5038'),C('#d9b060','#a07a34','#6c5022'),C('#a98ad0','#7050a0','#483070'),C('#f0e6d0','#c8b898','#8f8068')]
    while y+9<=unten:
        b.r(x0+2,y,x1-x0-4,9,mix(HOLZ[2],DK,.5)); x=x0+3
        while x<x1-5:
            if r.random()<.08: x+=int(r.integers(2,5)); continue
            w=int(r.integers(2,5)); h=int(r.integers(6,9)); c=FB[int(r.integers(6))]; b.r(x,y+9-h,w,h,c[1]); b.r(x,y+9-h,1,h,c[0]); (w>2 and b.r(x+w-1,y+9-h,1,h,c[2])); (r.random()<.6 and b.r(x,y+11-h,w,1,GD[1])); x+=w
        b.r(x0,y+9,x1-x0,2,HOLZ[0]); b.r(x0,y+10,x1-x0,1,HOLZ[1]); y+=11
    for x in range(x0,x1+1,44): b.r(min(x,x1-4),oben,4,unten-oben,HOLZ[1]); b.r(min(x,x1-4),oben,1,unten-oben,HOLZ[0])
    b.r(x0,oben,x1-x0,3,GD[1]); b.r(x0,oben,x1-x0,1,GD[0])
def lesetisch(seed=0,globus=False):
    b=Bild(44,40); g=38; b.r(3,g-18,38,6,HOLZ[1]); b.r(3,g-18,38,2,HOLZ[0]); [b.r(x,g-12,4,12,HOLZ[1]) or b.r(x,g-12,1,12,HOLZ[0]) for x in (5,35)]; b.r(9,g-12,26,4,HOLZ[2])
    if globus: Y,X=np.mgrid[0:40,0:44]; q=np.hypot(X-21.5,Y-11); b.r(14,g-20,16,3,GD[2]); b.r(20,g-22,3,3,GD[1]); b.a[q<=10]=(*GD[1],255); b.a[q<=8.6]=(*hx('#5fa4d0'),255); k=rausch(44,40,5,4); b.a[(q<=8.6)&(k>.52)]=(*hx('#7fbf7a'),255); b.a[(q<=8.6)&(X+Y<28)]=(*hx('#bfe4f4'),255); b.a[(q<=8.6)&(X+Y>39)]=(*hx('#34648f'),255)
    else: b.r(8,g-22,12,5,hx('#fff6e0')); b.r(20,g-22,11,5,hx('#e6d6b4')); b.r(19,g-22,1,5,hx('#a8906a')); [b.r(10,y,8,1,hx('#8a7a6a')) or b.r(22,y,7,1,hx('#8a7a6a')) for y in (g-21,g-19)]; b.r(34,g-27,3,9,PAP[0]); b.r(34,g-30,3,3,hx('#ffb03a')); b.p(35,g-31,hx('#fff0a8')); b.r(32,g-19,7,2,GD[1])
    b.kontur(DK); return b.a
def vitrine():
    """Glasvitrine mit dem letzten Kronensplitter"""
    b=Bild(34,46); g=44; b.r(4,g-12,26,12,MA[1]); b.r(4,g-12,26,2,MA[0]); b.r(25,g-10,5,10,MA[2]); b.r(2,g-3,30,3,MA[2]); b.r(2,g-3,30,1,MA[0]); b.r(6,g-36,22,24,GD[1]); b.r(6,g-36,2,24,GD[0]); b.r(26,g-36,2,24,GD[2]); b.r(8,g-34,18,21,hx('#c4e4f0')); b.r(8,g-34,18,5,hx('#eefaff')); [b.p(9+i,g-15-i,(255,255,255)) for i in range(14)]; b.r(11,g-17,12,4,VI[1]); b.r(11,g-17,12,1,VI[0]); b.raster(12,g-30,['....a....','...aab...','...abb...','..aabbc..','..abbbc..','.aabbbcc.','.abbbccc.','..bbccc..','...bcc...'],{'a':(255,255,255),'b':GD[1],'c':GD[2]}); b.r(6,g-39,22,3,GD[1]); b.r(6,g-39,22,1,GD[0]); krone(b,12,g-44); b.kontur(DK); return b.a
def lesepult(rolle=False):
    """Stehpult: links die Protokolle, rechts die lange Namensliste"""
    b=Bild(28,38); g=36; b.r(8,g-4,12,4,HOLZ[1]); b.r(8,g-4,12,1,HOLZ[0]); b.r(12,g-18,4,14,HOLZ[1]); b.r(12,g-18,1,14,HOLZ[0]); b.r(3,g-24,22,7,HOLZ[1]); b.r(3,g-24,22,1,HOLZ[0]); b.r(3,g-18,22,1,GD[1])
    if rolle: b.r(6,g-29,16,9,hx('#fff6e0')); b.r(9,g-20,10,16,hx('#f0e2c4')); b.r(5,g-31,18,3,HOLZ[0]); b.r(4,g-31,2,3,GD[1]); b.r(22,g-31,2,3,GD[1]); [b.r(8+(i%2),y,11-(i%3)*2,1,hx('#8a7a6a')) for i,y in enumerate(range(g-27,g-6,3))]
    else: b.r(4,g-29,10,8,hx('#fff6e0')); b.r(14,g-29,10,8,hx('#e6d6b4')); b.r(13,g-30,1,9,hx('#a8906a')); [b.r(6,y,6,1,hx('#8a7a6a')) or b.r(16,y,6,1,hx('#8a7a6a')) for y in (g-28,g-26,g-24)]; b.r(6,g-23,6,1,hx('#c94f4a')); b.r(6,g-26,6,1,hx('#c94f4a'))
    b.kontur(DK); return b.a
def tuersiegel(offen=False):
    """die reglose Tuer: Auge im Kreis, darum vier leere Fassungen fuer die Splitter. Steht seitlich in der Wand"""
    b=Bild(24,52); g=50; b.r(2,6,20,g-6,DK); b.r(3,7,18,g-7,GD[1]); b.r(3,7,2,g-7,GD[0]); b.r(19,7,2,g-7,GD[2]); b.r(5,9,14,g-9,VI[3]); b.r(5,9,14,g-9,hx('#1f1a40')); Y,X=np.mgrid[0:52,0:24]; q=np.hypot(X-11.5,Y-28); b.a[(q<=6.6)&(q>5.2)]=(*GD[1],255); b.a[((X-11.5)/4.4)**2+((Y-28)/2.5)**2<=1]=(*GD[0],255); b.a[q<=1.4]=(*DK,255)
    for x,y in ((11,14),(11,42),(7,20),(16,36)): b.r(x-2,y-2,5,5,GD[2]); b.r(x-1,y-1,3,3,DK)
    for x,y in ((7,12),(16,16),(8,46),(15,24),(6,33)): b.p(x,y,(255,255,255))
    b.kontur(DK); return b.a
ARCHIV_SPERR=[[5,3],[17,3],[4,3],[18,3],[7,8],[8,8],[14,8],[15,8],[16,8],[7,12],[8,12],[14,12],[15,12]]
def archiv(hauptfigur=None,ebenen=False,leute_an=True,dunkel=True):
    o=ORTE['meisterstadt_archiv']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=parkett(H,B); R=[''.join('B' if c=='T' else c for c in r) for r in rows]; w=np.kron(np.array([[c=='B' for c in q] for q in R]),np.ones((T,T)))>0; k=((X//T)+(Y//T))%2==0; ob=Y<8*T
    m=ob&~w; W_=LIGA['weg']; z[m,:3]=W_[1]; z[m&k,:3]=mix(W_[2],W_[1],.2); z[m&((X%T==0)|(Y%T==0)),:3]=mix(W_[2],W_[3],.35); z[m&((X%T<=1)|(X%T==21))&((Y%T<=1)|(Y%T==21)),:3]=GD[1]      # oben Marmor, unten Parkett
    x0,x1=10*T-4,13*T+4; te=np.zeros((H,B),bool); te[5*T+4:17*T,x0:x1]=True; te&=~w; z[te,:3]=VI[1]; z[te&((((X-11*T)//3)+(Y//6))%2==0),:3]=mix(VI[1],VI[2],.24); z[te&((X<x0+3)),:3]=GD[1]; z[te&(X>=x1-3),:3]=GD[2]; z[te&((X==x0+3)|(X==x1-4)),:3]=VI[3]; z[te&(Y<5*T+7),:3]=GD[1]
    cx,cy=11*T+11,11*T+11; q=np.hypot(X-cx,(Y-cy)*1.12); z[(q<=27)&~w,:3]=GD[1]; z[(q<=25),:3]=VI[3]; z[(q<=23),:3]=GD[2]; z[(q<=21.6),:3]=hx('#2b2454'); e=((X-cx)/17)**2+((Y-cy)/8.5)**2; z[e<=1,:3]=GD[0]; z[e<=.80,:3]=MA[0]; z[(np.hypot(X-cx,(Y-cy)*1.05)<=6),:3]=GD[2]; z[(np.hypot(X-cx,(Y-cy)*1.05)<=3),:3]=DK
    s=(~w)&(np.roll(w,4,1)|np.roll(w,5,0)); z[s,:3]=(z[s,:3]*.72).astype(np.uint8); z[w,:3]=ARC['oben'][2]; k2=((X//11)+(Y//11))%2==0; z[w&k2,:3]=mix(ARC['oben'][2],ARC['oben'][3],.35); di=distance_transform_edt(np.pad(w,1,constant_values=True))[1:-1,1:-1]; z[w&(di<=5),:3]=ARC['oben'][1]; z[w&(di<=3),:3]=ARC['oben'][0]; z[w&(di<=1.01),:3]=DK; O=[]
    for y in range(17):
        x=0
        while x<22:
            if R[y][x]=='B' and R[y+1][x]!='B':
                e=x
                while x<22 and R[y][x]=='B' and R[y+1][x]!='B': x+=1
                n=(x-e)*T; b=Bild(n,HOCHW+10); buecherwand(b,0,n,2,HOCHW+9,e*3+y); b.r(0,HOCHW+8,n,2,DK)
                if y==2:                                         # ueber der Vitrine: Fenster mit dem Kronenlicht
                    m_=11*T+11-e*T; b.r(m_-19,1,38,38,DK); b.r(m_-18,2,36,36,GD[1]); b.r(m_-16,4,32,32,hx('#2b2a68')); b.r(m_-16,20,32,16,hx('#4a3f94')); [b.p(m_-15+(i*13)%30,5+(i*7)%29,(255,255,255)) for i in range(16)]; krone(b,m_-5,12); [b.r(m_-1+dx,22+dy,2,2,GD[0]) for dx,dy in ((-8,0),(7,0),(0,3),(-5,6),(5,6))]; b.r(m_-1,2,2,36,GD[2]); b.r(m_-18,19,36,2,GD[2])
                O.append([(y+1)*T-4,b.a,e*T,(y+1)*T-HOCHW-10,0,0]); continue
            x+=1
    # drei steinerne Waechter der ersten Zeit, der mittlere traegt die Krone
    for (x,y),n in {(11,3):'valenor',(9,4):'silvarion',(13,4):'voltrex'}.items(): b=steinbild(n,40 if x==11 else 34,MA if x==11 else C('#d8d0e0','#aca2ba','#7d728e','#4e4560'),schnee=False,FS=MA); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,11,4])
    for x,r_ in ((6,False),(16,True)): b=lesepult(r_); O.append([5*T-3,b,x*T+11-14,5*T-b.shape[0]-1,8,3])
    v=vitrine(); O.append([6*T-3,v,11*T+11-17,6*T-v.shape[0]+1,12,4])
    for x,y,g in ((8,8,False),(15.5,8,True),(8,12,False),(15,12,False)): b=lesetisch(0,g); O.append([(y+1)*T-3,b,int(x*T)-22+(0 if x!=15.5 else 0),int((y+1)*T)-b.shape[0]+1,16,4])
    for x,y in ((4,3),(18,3)): b=regal_hoch(x); O.append([(y+1)*T-2,b,x*T+(2 if x==4 else -10),(y+1)*T-b.shape[0]+1,0,0])
    b=buecherstapel(); O.append([10*T-3,b,14*T+11-b.shape[1]//2,10*T-b.shape[0]-1,10,4]); d=tuersiegel(); O.append([10*T+6,d,6*T-6,10*T+4-d.shape[0]+2,0,0])
    pfeil(z,11*T+11,17*T-8,'s'); z[17*T:18*T,11*T:12*T,:3]=hx('#fff0d0')
    Q=[(11*T+11,4*T,120,1,'#ffe9b0'),(5*T,5*T,80,.9,'#ffd9a0'),(17*T+11,5*T,80,.9,'#ffd9a0'),(8*T+13,8*T+12,84,.95,'#ffd090'),(8*T+13,12*T+12,84,.95,'#ffd090'),(15*T+13,12*T+12,84,.95,'#ffd090'),(6*T+6,9*T,50,.75,'#d8c0ff'),(15*T+11,8*T+8,64,.8,'#ffe0b0'),(11*T+11,11*T+8,80,.8,'#ffe9c0'),(11*T+11,16*T+8,70,.95,'#fff0d8')]
    if not ebenen:
        if leute_an:
            for q_ in o['trainer']+[n for n in o['npc'] if n.get('kind')!='shelf']: b,m=figurbild(q_.get('name') or q_.get('n')); x,y=q_['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
        if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,22)+1,int(u)-2,rx,ry,.74)
    if ebenen: return z,O,Q
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    if hauptfigur: Q.append((hauptfigur[1]*T+11,hauptfigur[2]*T+8,92,.92,'#fff0d8'))
    return licht(z,Q,dunkel=.58) if dunkel else z
def regal_hoch(seed=1): b=Bild(34,54); buecherwand(b,2,32,4,52,seed); b.kontur(DK); return b.a
def buecherstapel():
    b=Bild(30,28); y=25; r=np.random.default_rng(6)
    for i in range(6): w=int(r.integers(14,21)); x=15-w//2+int(r.integers(-2,3)); c=[C('#c9706a','#8f4044'),C('#5f9ac4','#38648a'),C('#7fb07a','#4a7a50'),C('#a98ad0','#7050a0')][i%4]; b.r(x,y-4,w,4,c[1]); b.r(x,y-4,w,1,c[0]); b.r(x+w-3,y-3,3,2,hx('#fff6e0')); y-=4
    b.kontur(DK); return b.a
# ============================ Pfad der Krone ============================
def geist(id,h,spiegel=False):
    """Abbild einer Legende: nur ein heller, durchscheinender Schatten"""
    a=steinbild(id,h,C('#ffffff','#dfe9ff','#a9bcf0','#7f93dc'),sockel=False,schnee=False); m=(a[...,:3]==np.array(DK)).all(2)&(a[...,3]>0); a[m,:3]=hx('#c4d2ff'); a[...,3]=np.where(a[...,3]>0,np.where(m,190,130),0); n=rausch(a.shape[1],a.shape[0],5,h); y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]; a[(y>a.shape[0]*.72)&(n>.55)]=0; return a[:,::-1] if spiegel else a
def valenor_klein(h=44):
    """Valenor in Farbe, klein genug fuer die Karte. Aus dem freigegebenen Sprite verkleinert"""
    a=np.array(Image.open(os.path.join(HIER,'vorlagen','valenor.png')).convert('RGBA'))[::2,::2]; q=np.nonzero(a[...,3]); a=a[q[0].min():q[0].max()+1,q[1].min():q[1].max()+1]; w=int(a.shape[1]*h/a.shape[0]); A=np.array(Image.fromarray(((a[...,3]>0)*255).astype(np.uint8)).resize((w,h),Image.BOX)); f=np.stack([np.array(Image.fromarray((a[...,i]*(a[...,3]>0)).astype(np.float32)).resize((w,h),Image.BOX)) for i in range(3)],-1)/np.maximum(A[...,None]/255.,.01); im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)).quantize(14,dither=0).convert('RGB'); b=Bild(w+4,h+3); m=A>128; t=b.a[1:1+h,2:2+w]; t[m]=np.concatenate([np.array(im),np.full((h,w,1),255,np.uint8)],-1)[m]; b.kontur(DK); return b.a
def sternenmeer(H,B,seed=4):
    """Nachthimmel ueber den Wolken, unten Wolkenbaenke, in der Mitte das Kronenlicht"""
    z=np.zeros((H,B,4),np.uint8); z[...,3]=255; Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,40,seed)*.6+rausch(B,H,14,seed+1)*.4; F=C('#1a1748','#251f5e','#352a78','#4a3892','#6a4ca8','#9068bc'); d=Y/H*5.2+(n-.5)*1.6; di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.-.5; i=np.clip(np.round(d+di*.35),0,5).astype(int); z[...,:3]=np.array(F,np.uint8)[i]; r=np.random.default_rng(seed)
    for _ in range(330):
        x,y=int(r.integers(2,B-3)),int(r.integers(2,H-3)); c=[(255,255,255),hx('#cfd8ff'),hx('#ffe9b0'),hx('#a9b4f0')][int(r.integers(4))]
        if r.random()>1-y/H*.75: continue
        z[y,x,:3]=c
        if r.random()<.12: z[y-1:y+2,x,:3]=c; z[y,x-1:x+2,:3]=c; z[y,x,:3]=(255,255,255)
    return z
KRONE=[(6*T+8,34),(8*T,16),(9*T+2,36),(10*T+11,8),(12*T-2,36),(13*T,16),(14*T+14,34)]
PFAD_SPERR=[[8,3],[12,3],[13,3]]
def pfad_der_krone(hauptfigur=None,ebenen=False,leute_an=True):
    o=ORTE['pfad_der_krone']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=sternenmeer(H,B); r=np.random.default_rng(8)
    # Krone aus Licht: Sternbild ueber dem Gipfel
    def linie(P,c,d=1):
        for (a,b_),(e,f) in zip(P,P[1:]):
            k=int(max(abs(e-a),abs(f-b_)))
            for i in range(0,k+1): y,x=int(round(b_+(f-b_)*i/k)),int(round(a+(e-a)*i/k)); z[y:y+d,x,:3]=c
    linie(KRONE,hx('#8f86e0')); linie([(KRONE[0][0]+4,40),(KRONE[-1][0]-4,40)],hx('#8f86e0'))
    for x,y in KRONE:
        for q_,c in ((5,hx('#6a5cc0')),(3,hx('#ffe08a')),(1,(255,255,255))): 
            for j in range(-q_,q_+1): z[max(0,y+j),x,:3]=c; z[y,x+j,:3]=c
        z[y-1:y+2,x-1:x+2,:3]=hx('#fff6cf'); z[y,x,:3]=(255,255,255)
    def wolken(P,hell):
        for x,y,w,s in P:
            q=np.random.default_rng(s); m=np.zeros((H,B),bool); l=np.zeros((H,B),bool)
            for i in range(int(w/8)+2): a=x-w/2+w*(i+.5)/(int(w/8)+2)+q.uniform(-2,2); rr=(w*.12+4)*np.sin((i+.7)/(int(w/8)+2.4)*np.pi)**.6*q.uniform(.8,1.2)+2; e=np.hypot(X-a,(Y-y+rr*.3)*1.3); m|=(e<=rr)&(Y<=y+4); l|=(np.hypot(X-a+2,(Y-y+rr*.3+3)*1.3)<=rr-.5)&(Y<=y)
            z[m,:3]=mix(hx('#7f74c4'),hx('#c9c0f4'),hell); z[m&l,:3]=mix(hx('#a99ce4'),(255,255,255),hell); z[m&~np.roll(m,-1,0),:3]=hx('#5a4a9c')
    wolken([(30,150,90,1),(450,120,100,2),(60,250,120,3),(440,240,130,4),(90,330,110,5),(400,330,140,6),(200,380,150,7),(20,390,120,8),(470,390,110,9),(330,300,70,10)],.25)
    # Insel: heller Marmorweg in leuchtender Wiese
    pf=np.kron(np.array([[c!='T' for c in q] for q in rows]).astype(float),np.ones((T,T))); M=(GF(pf,5)+(rausch(B,H,11,5)-.5)*.30)>.40; M|=(pf>0)&(distance_transform_edt(pf)>2); M[16*T:]=pf[16*T:]>0; M=ohne_flecken(M,200)
    g=C('#c4f0dc','#8fd4c4','#6fb8b4','#4a8f9c','#2f6680'); n=rausch(B,H,20,9)*.6+rausch(B,H,7,10)*.4; ob=np.zeros((H,B,3),np.uint8); ob[:]=g[1]; ob[n>.60]=g[0]; ob[n<.38]=g[2]
    W_=[(11,16),(11,15),(11,14),(10,14),(9,14),(8,13),(7,12),(7,11),(8,10),(9,10),(10,10),(12,9),(13,8),(12,7),(11,6),(11,5),(10,5),(10,4),(10,3)]; weg=np.zeros((H,B)); 
    for (a,b_),(e,f) in zip(W_,W_[1:]):
        for i in np.linspace(0,1,24): x,y=(a+(e-a)*i)*T+11,(b_+(f-b_)*i)*T+11; weg[(X-x)**2+((Y-y)*1.15)**2<=100]=1
    weg=(GF(weg,2)+(rausch(B,H,5,14)-.5)*.35)>.5; st_=np.random.default_rng(3); P_=np.array([(x+st_.uniform(-3,3),y+st_.uniform(-3,3)) for y in range(0,H,10) for x in range(0,B,12)]); from_=cKDTree(P_).query(np.stack([X.ravel(),Y.ravel()],1),k=2); d1,d2=[a.reshape(H,B) for a in from_[0].T]; i1=from_[1][:,0].reshape(H,B); t_=st_.random(len(P_)); platte=weg&(d2-d1>1.6)&(t_[i1]<.86); ob[weg&~platte]=g[3]; ob[platte]=MA[1]; ob[platte&(t_[i1]>.55)]=mix(MA[1],MA[2],.4); ob[platte&((X-P_[i1,0])+(Y-P_[i1,1])<-5)]=MA[0]
    h_=30; lauf=np.full(B,999); tief=np.zeros((H,B),int)
    for y in range(H): lauf=np.where(M[y],0,lauf+1); tief[y]=lauf
    nx=np.repeat(rausch(B,2,13,21)[:1]*.7+rausch(B,2,4,22)[:1]*.3,H,0); wand=(~M)&(tief>0)&(tief<=h_*(.35+1.0*nx)); F=C('#cfc4ee','#9a8cd0','#6a5ca8','#443a7c'); k=rausch(B,H,5,23); l=.7-tief/h_+(k-.5)*.8; 
    for i,(a,b_) in enumerate(((.55,9),(.20,.55),(-.12,.20),(-9,-.12))): z[wand&(l>a)&(l<=b_),:3]=F[i]
    z[wand&~np.roll(wand,-1,0)&~M,:3]=F[3]; z[wand&(tief<=2),:3]=F[3]; z[M,:3]=ob[M]; e=M&~np.roll(M,-1,0); z[e,:3]=g[4]; z[np.roll(e,-1,0)&M,:3]=g[3]; e=M&~np.roll(M,1,0); z[e,:3]=(255,255,255)
    frei_=M&~weg&(distance_transform_edt(M)>4)
    for _ in range(420):                                         # weisse und goldene Blueten, die von selbst leuchten
        x,y=int(r.integers(4,B-6)),int(r.integers(4,H-6))
        if not frei_[y-1:y+4,x-1:x+4].all(): continue
        q=r.random()
        if q<.55: c=(255,255,255) if r.random()<.6 else GD[0]; z[y,x+1,:3]=c; z[y+1,x:x+3,:3]=c; z[y+2,x+1,:3]=c; z[y+1,x+1,:3]=GD[1] if c==(255,255,255) else (255,255,255); z[y+3,x+1,:3]=g[4]
        else: z[y:y+3,x,:3]=g[3]; z[y-1:y+2,x+2,:3]=g[0]
    wolken([(60,300,70,32),(380,200,60,33),(120,120,60,34),(330,110,40,35)],.55); O=[]
    for n_,h,x,y,sp in (('silvarion',44,3*T,7*T,False),('voltrex',46,18*T+6,5*T,True),('umbrakor',46,18*T,16*T,False),('aeternis',50,2*T+14,16*T,True)): b=geist(n_,h,sp); O.append([y,b,x-b.shape[1]//2,y-b.shape[0],0,0])
    v=valenor_klein(42); O.append([4*T-3,v,13*T-v.shape[1]//2,4*T-v.shape[0]+1,16,4])
    b=Bild(40,34); Y2,X2=np.mgrid[0:34,0:40]; q=np.hypot(X2-19.5,(Y2-16)*1.7)      # Altar mit dem Auge und vier Fassungen fuer die Splitter
    b.a[(np.hypot(X2-19.5,(Y2-22)*1.7)<=17)|((np.abs(X2-19.5)<=17)&(Y2>=16)&(Y2<=22))]=(*MA[2],255); b.a[((np.hypot(X2-19.5,(Y2-22)*1.7)<=17)|((np.abs(X2-19.5)<=17)&(Y2>=16)&(Y2<=22)))&(X2<12)]=(*MA[1],255); b.a[q<=17]=(*MA[1],255); b.a[(q<=17)&(q>15.4)]=(*MA[0],255); b.a[(q<=12.4)&(q>11.2)]=(*GD[1],255); b.a[((X2-19.5)/5.4)**2+((Y2-16)/2.3)**2<=1]=(*GD[0],255); b.a[np.hypot(X2-19.5,(Y2-16)*1.3)<=1.6]=(*DK,255)
    for x_,y_ in ((19,8),(19,23),(6,16),(32,16)): b.r(x_-1,y_-1,4,3,GD[2]); b.r(x_,y_,2,1,hx('#fff6cf'))
    b.kontur(DK); O.append([4*T-2,b.a,8*T+11-20,4*T-31,14,4])
    for j in range(4): z[17*T+2+j*5:17*T+5+j*5,10*T+8+j*3:13*T-8-j*3,:3]=mix(MA[0],hx('#8f7cd0'),j*.22); z[17*T+5+j*5,10*T+8+j*3:13*T-8-j*3,:3]=GD[2 if j else 1]      # Stufen aus Licht
    pfeil(z,11*T+11,17*T-8,'s')
    if not ebenen:
        if leute_an:
            for q_ in o['npc']: b,m=figurbild(q_['n']); x,y=q_['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
        if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,22)+1,int(u)-2,rx,ry,.78)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
if __name__=='__main__':
    import sys
    a=sys.argv[1] if len(sys.argv)>1 else ''; rm=haupt('m','r',muetze=True); z=archiv(hauptfigur=(rm,11,14,14)) if a=='archiv' else pfad_der_krone(hauptfigur=(rm,10,5,14)) if a=='pfad' else ligahalle_innen(hauptfigur=(rm,11,15,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
