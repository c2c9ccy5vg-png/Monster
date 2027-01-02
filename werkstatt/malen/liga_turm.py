"""Liga-Turm: fuenf Saele uebereinander. Jeder Meister steht allein auf seiner Buehne, hinter ihm fuehrt die Treppe weiter nach oben.
Tanzsaal (Aria), Dojo (Kwon), Eissaal (Vega), Theater (Oberon), Thronsaal (Vera). Was sich im Spiel bewegt oder aendert, entsteht hier als
Einzelbild: Platten, Bretter, Eis, Schalen, Flammen, Vorhaenge. Vorschau: python3 liga_turm.py bild.png <saal 0-4> [geloest]"""
from liga_orte import *
from gebirge_orte import kristallgruppe
# Alle Saele passen mit x=3 bis 18 und y=1 bis 16 ohne Scrollen auf den Bildschirm.
# F Boden, N Treppe hinauf, D Treppe hinunter oder Ausgang, Y Sperre, O fest, t Tanzplatte, b Brett, I Eis, h Vorhang, z Zugseil, g Gong
OBEN=['B'*22,'B'*22,'BBBBBBBBBBNNBBBBBBBBBB','BBBBBBBFFFFFFFFBBBBBBB']; UNTEN=['BBBBFFFFFFFFFFFFFFBBBB']*2+['BBBBBBBBBBDDBBBBBBBBBB','B'*22]; GONG=UNTEN[:1]+['BBBBFFFFFFFFFFgFFFBBBB']+UNTEN[2:]
SAAL=[
 OBEN+['BBBBBBBBBBFFBBBBBBBBBB']*2+['BBBBF'+r+'FBBBB' for r in ('BBBBBFFBBBBB','BBBBBYYBBBBB','BBBBttttBBBB','BBttttttttBB','BBtttBBtttBB','BBtttBBtttBB','BBBBttttBBBB','BBBBBttBBBBB')]+UNTEN,
 OBEN+['BBBBBBBBBBFFBBBBBBBBBB','BBBBBFFFFFFFFFFFFBBBBB']+['BBBBB'+r+'BBBBB' for r in ('bFFFFFFFFFFb','bOOFFOOFFOOb','bFbOObbOObFb','FFbbOFFObbFF','FOObbFFbbOOF','OFbFFbbFFbFO','OFbOOFFOObFO','FbbObbbbObbF')]+GONG,
 OBEN+['BBBBBBBBBBYYBBBBBBBBBB','BBBBFFFFFFFFFFFFFFBBBB']+['BBBBF'+r+'FBBBB' for r in ('IIIOIIIIOIII','IIIIIIIIIIII','IIIIIIIIIIII','IIIIIIIIIIII','IIIIIIIIIIII','IIOIIIIIIOII','IIIIIFFIIIII','IIIIIIIIIIII')]+GONG,
 OBEN+['BBBBBBBBBBFFBBBBBBBBBB']*2+['BBBBhhhhhhhhhhhhhhBBBB']*6+['BBBBFFFFFFFFFFFFFFBBBB','BBBBFzFzFzFFzFzFzFBBBB']+UNTEN,
 ['B'*22]*3+['BBBBBBBBBBFFBBBBBBBBBB']*2+['BBBBFFFFFFFFFFFFFFBBBB']+['BBBBF'+r+'FBBBB' for r in ('FFFFOFFOFFFF','FOFFFFFFFFOF','FFFOFFFFOFFF','FFFFFOOFFFFF','OFFFFFFFFFFO','FFFOFFFFOFFF','F'*12,'F'*12)]+UNTEN]
assert all(len(s)==18 and all(len(r)==22 for r in s) for s in SAAL)
PLATTEN=[(x,y) for y,r in enumerate(SAAL[0]) for x,c in enumerate(r) if c=='t']
# ---------- Farben
MEISTER=dict(Aria=C('#ffe6f0','#f79ac0','#d85a92','#8f2f62'),Kwon=C('#ffe7b0','#f8a83e','#dc6a22','#8a3416'),Vega=C('#e2fcff','#74d6f4','#3098d0','#1d4f86'),Oberon=C('#f2e2ff','#bd8ff2','#8450c8','#4a2a82'))
NAMEN=list(MEISTER); ROSE=C('#fff6f8','#f8dfe8','#dcb2c8','#a3728f'); HZ_=C('#d9a066','#a86a3e','#74442c','#432720'); EISW=C('#f6fdff','#d5ecf8','#a3c9e4','#5f8fbc'); SAMT=C('#e0506a','#a82a48','#741a38','#420f26'); NACHT=C('#4a3c72','#33285a','#221a42','#140f2a'); PAPIER=C('#fff6dc','#f0e0b8','#cdb284','#8a6a48'); MATTE=C('#e0dca4','#c6c286','#a8a66c','#5f6a48')
ZEICHEN=dict(
 Aria=['.......aa','.....aaab','...aaabb.','..aabbab.','.aababb..','.abbbb...','.aabb....','aa.......','a........'],
 Kwon=['..a.a.a..','.ababab..','abababaa.','aaaaaaaba','abbbbaaba','aaaaaaaba','.aaaaaaa.','..aaaaa..','..bbbbb..'],
 Vega=['a...a...a','.a..a..a.','..a.a.a..','...aba...','aaab.baaa','...aba...','..a.a.a..','.a..a..a.','a...a...a'],
 Oberon=['a.......a','aa.aaa.aa','aaaaaaaaa','abbaaabba','aabaaabaa','aaaaaaaaa','.abaaaba.','..abbba..','...aaa...'],
 Krone=['a...a...a','aa.aaa.aa','aaaaaaaaa','aabaaabaa','aaaaaaaaa','abbbbbbba','aaaaaaaaa'])
ST=dict(a=(255,255,255))
MX=11*T
# Auf den Raengen (Spalten 3 und 18, Zeilen 6 bis 15): mit jedem Stockwerk kommen vier Leute dazu, oben sitzen alle 16.
# Auf der letzten Etage sitzen vorn auch die vier besiegten Meister.
RANG=[dict(l={8:'Dorfältester Ruben',11:'Alte Marta'},r={8:'Junge Nele',11:'Förstersfrau Ida'}),
 dict(l={7:'Alte Marta',9:'Dorfältester Ruben',12:'Kapitänin Wilma',14:'Kind Pim'},r={7:'Förstersfrau Ida',9:'Junge Nele',12:'Reiterin Hanne',14:'Taucher Ben'}),
 dict(l={6:'Kapitänin Wilma',7:'Dorfältester Ruben',9:'Kind Pim',10:'Alte Marta',12:'Bogner Falk',14:'Schmiedin Runa'},r={6:'Reiterin Hanne',7:'Junge Nele',9:'Taucher Ben',10:'Förstersfrau Ida',12:'Wirtin Cara',14:'Seherin Alma'}),
 dict(l={6:'Bogner Falk',7:'Alte Marta',8:'Dorfältester Ruben',9:'Kapitänin Wilma',11:'Schmiedin Runa',12:'Kind Pim',13:'Grufti Odo',14:'Bergwacht Silke'},r={6:'Wirtin Cara',7:'Förstersfrau Ida',8:'Junge Nele',9:'Reiterin Hanne',11:'Seherin Alma',12:'Taucher Ben',13:'Kletterin Mai',14:'Steinmetz Gorm'}),
 dict(l={6:'Dorfältester Ruben',7:'Alte Marta',8:'Kind Pim',9:'Kapitänin Wilma',10:'Bogner Falk',11:'Schmiedin Runa',12:'Grufti Odo',13:'Bergwacht Silke',14:'Meisterin Aria',15:'Meister Kwon'},r={6:'Junge Nele',7:'Förstersfrau Ida',8:'Taucher Ben',9:'Reiterin Hanne',10:'Wirtin Cara',11:'Seherin Alma',12:'Kletterin Mai',13:'Steinmetz Gorm',14:'Meisterin Vega',15:'Meister Oberon'})]
# ---------- Bausteine fuer alle Saele
def treppenbogen(f,innen,zeichen=None):
    """Bogen in der Rueckwand, dahinter steigen helle Stufen an. Zwei Felder breit begehbar"""
    W,H=68,56; b=Bild(W,H); g=H-2; Y,X=np.mgrid[0:H,0:W]; cx=34; bo=lambda e: ((np.abs(X-cx+.5)<=20+e)&(Y>=24)&(Y<=g))|((np.hypot(X-cx+.5,(Y-24)*1.05)<=20+e)&(Y<=24))
    b.a[bo(8)]=(*f[2],255); b.a[bo(8)&(X<cx-8)]=(*f[1],255); b.a[bo(7)&(X<cx-22)]=(*f[0],255); b.a[bo(3)]=(*GD[2],255); b.a[bo(3)&(X<cx)]=(*GD[1],255); b.a[bo(2)&(X<cx-16)]=(*GD[0],255); m=bo(0); b.a[m]=(*innen[3],255)
    for j in range(7):                                               # Stufen, oben heller und schmaler
        y=g-6*j-5; w=20-j*1.5; q=m&(np.abs(X-cx+.5)<=w)&(Y>=y)&(Y<y+6); c=mix(innen[2],innen[0],j/7.5); b.a[q]=(*c,255); b.a[q&(Y<y+2)]=(*mix(c,(255,255,255),.42),255); b.a[q&(Y==y+5)]=(*mix(c,DK,.35),255)
    b.a[m&(Y<12)]=(*innen[0],255); b.a[m&(Y<9)]=(*mix(innen[0],(255,255,255),.6),255)
    for s in (-1,1): x=cx+s*25-4; b.r(x,26,8,g-26,f[1] if s<0 else f[2]); b.r(x,26,2,g-26,f[0]); b.r(x-1,23,10,4,GD[1]); b.r(x-1,23,10,1,GD[0]); b.r(x-1,g-4,10,4,f[0]); b.r(x-1,g-1,10,1,f[3])
    if zeichen: b.r(cx-8,0,16,13,GD[3]); b.r(cx-7,0,14,12,GD[1]); b.r(cx-7,0,14,1,GD[0]); b.raster(cx-5,2,ZEICHEN[zeichen],dict(a=DK,b=GD[3]))
    b.kontur(DK); return b.a
def gelaender(n,f=MA):
    """Bruestung, n Punkte breit"""
    b=Bild(n,19); b.r(0,1,n,4,GD[1]); b.r(0,1,n,1,GD[0]); b.r(0,4,n,1,GD[3]); b.r(0,14,n,4,f[1]); b.r(0,14,n,1,f[0]); b.r(0,17,n,1,f[3])
    for x in range(3,n-4,9): b.r(x,5,4,9,f[1]); b.r(x,5,1,9,f[0]); b.r(x+3,5,1,9,f[2]); b.r(x-1,8,6,3,f[0]); b.r(x+3,8,2,3,f[2])
    b.kontur(DK); return b.a
# Das Podest hebt sich von der Kleidung des Meisters ab: hell unter Aria und Vega, dunkel unter Oberon
PODEST=dict(Aria=C('#fffafc','#fdeaf1','#f3cbdb','#bd86a2'),Kwon=None,Vega=C('#ffffff','#e6f6fd','#bcdcf0','#739fc6'),Oberon=C('#7a4cc0','#50308c','#382064','#1e1040'))
def podest(z,f,zeichen):
    """rundes Podest in der Mitte der Buehne, darauf steht der Meister allein"""
    f=PODEST[zeichen] or f
    Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; q=np.hypot((X-MX+.5)/40.,(Y-82.5)/15.); u=np.hypot((X-MX+.5)/40.,(Y-86.5)/15.)
    z[(u<=1)&(Y>82),:3]=GD[3]; z[q<=1,:3]=GD[1]; z[(q<=1)&(X+Y*2<MX+150),:3]=GD[0]; z[q<=.90,:3]=f[3]; z[q<=.86,:3]=f[2]; z[(q<=.86)&(((X//3)+(Y//2))%2==0),:3]=mix(f[2],f[1],.35); z[(q<=.60)&(q>.54),:3]=GD[1]
def saum(z,y0,y1,x0,x1,f,rand=True):
    """Teppich mit Goldrand"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; z[y0:y1,x0:x1,:3]=f[1]; q=np.zeros((H,B),bool); q[y0:y1,x0:x1]=True; z[q&((((X-MX)//3)+(Y//6))%2==0),:3]=mix(f[1],f[2],.24); z[y0:y1,x0:x0+3,:3]=GD[1]; z[y0:y1,x1-3:x1,:3]=GD[2]; z[y0:y1,x0+3:x0+4,:3]=f[3]; z[y0:y1,x1-4:x1-3,:3]=f[3]
    if rand: z[y0:y0+2,x0:x1,:3]=GD[1]; z[y1-2:y1,x0:x1,:3]=GD[2]
def marmorboden(z,w,gold=True):
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,15,3)*.55+rausch(B,H,5,4)*.45; k=((X//T)+(Y//T))%2==0; z[...,:3]=w[1]; z[k,:3]=mix(w[2],w[1],.25); a=(np.abs(n-.5)<.012)&~k; z[a,:3]=mix(w[2],w[1],.42); z[(n>.70)&~k,:3]=w[0]; z[(X%T==0)|(Y%T==0),:3]=mix(w[2],w[3],.35)
    if gold:
        for y in range(T,H,T):
            for x in range(T,B,T): z[y-1:y+2,x,:3]=GD[1]; z[y,x-1:x+2,:3]=GD[1]
def dielen(z,f,hoch=11,seed=3,maske=None):
    """Holzdielen, quer verlegt"""
    H,B=z.shape[:2]; r=np.random.default_rng(seed); m=np.ones((H,B),bool) if maske is None else maske
    for j,y in enumerate(range(0,H,hoch)):
        x=-int(r.integers(0,60))
        while x<B:
            w=int(r.integers(48,96)); t=r.random(); c=mix(f[1],f[0],.10+t*.16) if t<.5 else mix(f[1],f[2],(t-.5)*.5); q=np.zeros((H,B),bool); q[y:y+hoch,max(0,x):max(0,x+w)]=True; q&=m; z[q,:3]=c; l=q.copy(); l[y+1:]=False; z[l,:3]=mix(c,f[0],.5); l=q.copy(); l[:y+hoch-1]=False; z[l,:3]=mix(c,f[3],.5)
            if 0<=x<B: e=np.zeros((H,B),bool); e[y:y+hoch,x:x+1]=True; z[e&m,:3]=mix(c,f[3],.6)
            for _ in range(3): a,b=int(r.integers(x+4,x+w-10)),int(r.integers(y+2,y+hoch-2)); (0<=a<B-9 and b<H and m[b,a]) and z[b,a:a+int(r.integers(4,9)),:3].__setitem__(slice(None),mix(c,f[2],.35))
            x+=w
def raender(z,O,f,n,innen=VI,tep=None):
    """Waende aussen, Raenge links und rechts, unten die Treppe hinunter oder der Ausgang. Rueckgabe: die Leute auf den Raengen"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; G=[]; oben,unten=6*T,16*T
    for x0,x1 in ((0,3*T),(19*T,B)): z[:,x0:x1,:3]=innen[2]; z[:,x0:x1,:3][(Y[:,x0:x1]//12)%2==0]=mix(innen[2],innen[3],.35)
    z[:2*T+8,:,:3]=f[3]; z[unten:,:,:3]=f[2]; z[unten:unten+2,:,:3]=DK; z[unten+2:unten+5,:,:3]=GD[1]; z[unten+2,:,:3]=GD[0]; z[unten+5:,:,:3]=mix(f[2],f[3],.35)
    for x in range(0,B,T): z[unten+5:,x:x+1,:3]=f[3]
    a,e=10*T,12*T
    if n==0:                                                         # ins Freie: helle Schwelle mit Teppich
        z[unten:,a:e,:3]=hx('#fff6e0'); saum(z,unten,17*T-3,a+2,e-2,tep or VI,False)
    else:                                                            # Stufen hinunter in den Saal darunter
        for j in range(4): y=unten+j*6; c=mix(f[1],hx('#140f22'),.12+j*.26); z[y:min(H,y+6),a:e,:3]=c; z[y:y+2,a:e,:3]=mix(c,(255,255,255),.30-j*.05); z[y+5:y+6,a:e,:3]=mix(c,DK,.5)
        z[unten+24:,a:e,:3]=hx('#140f22')
    for x in (a-5,e): z[unten:,x:x+5,:3]=GD[1]; z[unten:,x:x+1,:3]=GD[0]; z[unten:,x+4:x+5,:3]=GD[3]
    for s in (0,1):
        x0=3*T if s==0 else 18*T; z[oben:unten,x0:x0+T,:3]=innen[2]; z[oben:unten,x0:x0+T,:3][((Y[oben:unten,x0:x0+T]-oben)//11)%2==0]=mix(innen[2],innen[1],.45); z[oben-12:oben,x0:x0+T,:3]=mix(innen[3],DK,.3); z[oben-14:oben-12,x0:x0+T,:3]=GD[2]
        for y,name in RANG[n]['lr'[s]].items(): b,m=karte_ansicht(name,'e' if s==0 else 's'); b=b[:,max(0,m-9):m+9]; u=(y+1)*T-1; G.append([u,b,x0+(0 if s==0 else 4),u-b.shape[0]])
        b=Bild(6,unten-oben-2); b.r(0,0,6,b.h,f[1]); b.r(0 if s else 4,0,2,b.h,f[2] if s==0 else f[0]); b.r(2,0,2,b.h,GD[1]); [b.r(0,y,6,4,GD[2]) or b.r(0,y,6,1,GD[0]) for y in range(0,b.h,22)]; b.kontur(DK); O.append([unten-3,b.a,x0+T-5 if s==0 else x0-1,oben,0,0])
    return G
def rueckwand(z,O,male,hoch=HOCHW):
    b=Bild(z.shape[1],hoch); male(b); b.r(0,hoch-3,b.w,3,MA[3]); O.append([2*T+1,b.a,0,2*T+8-hoch,0,0]); z[2*T+6:2*T+12,4*T+2:18*T-2,:3]=(z[2*T+6:2*T+12,4*T+2:18*T-2,:3]*.72).astype(np.uint8)
def buehne(z,O,f,tep,bruest=MA,tief=True):
    """Empore ueber die ganze Breite, in der Mitte drei Stufen hinauf, vorn die Bruestung"""
    saum(z,2*T+6,5*T-8,4*T+2,18*T-2,tep)
    for j in range(3): y=4*T+j*7; z[y:y+7,10*T-2:12*T+2,:3]=f[1]; z[y:y+2,10*T-2:12*T+2,:3]=f[0]; z[y+5:y+7,10*T-2:12*T+2,:3]=f[3]; z[y+2:y+5,10*T+6:12*T-6,:3]=tep[1]
    if tief:
        for x0,x1 in ((4*T+1,10*T-4),(12*T+4,18*T-1)): b=gelaender(x1-x0,bruest); O.append([5*T-2,b,x0,5*T-18,0,0])
def fahnen(b,f,zeichen,XS,y=10):
    for x in XS: b.r(x-1,y-2,18,2,GD[2]); b.r(x,y,16,15,f[2]); b.r(x,y,3,15,f[1]); b.r(x+13,y,3,15,f[3]); [b.p(x+j,y+15,f[2]) or b.p(x+15-j,y+15,f[3]) for j in range(6)]; b.raster(x+4,y+3,ZEICHEN[zeichen],dict(a=(255,255,255),b=mix(f[1],(255,255,255),.3)))
def kegel(f,w0=22,w1=92,h=72):
    """Scheinwerfer: heller Kegel auf den Meister, halb durchsichtig"""
    b=np.zeros((h,w1+4,4),np.uint8); Y,X=np.mgrid[0:h,0:w1+4]; cx=(w1+4)/2; hw=(w0+(w1-w0)*(Y/(h-14.))**1.1)/2; d=np.abs(X-cx+.5)/hw; m=(d<=1)&(Y<h-14); u=np.hypot((X-cx+.5)/(w1/2),(Y-(h-15))/14.)<=1; c=mix(hx(f),(255,255,255),.55); b[m|u,:3]=c; R=RASTER_(h,w1+4); k=np.clip((1-d)*2.2,0,1)*.34*(.35+.65*Y/h)+R*.10; b[m,3]=(np.clip(np.round(k[m]*8)/8,0,1)*255).astype(np.uint8); b[u&(Y>=h-16),3]=96; return b
RASTER_=lambda H,B: np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[np.mgrid[0:H,0:B][0]%4,np.mgrid[0:H,0:B][1]%4]/16.-.5
def leer(): H,B=18*T,22*T; z=np.zeros((H,B,4),np.uint8); z[...,3]=255; return z,[]
def gong():
    """Gong neben der Treppe: stellt das Raetsel neu auf"""
    b=Bild(34,38); g=36; f=HZ_; [b.r(x,6,4,g-6,f[1]) or b.r(x,6,1,g-6,f[0]) or b.r(x+3,6,1,g-6,f[2]) or b.r(x-2,g-3,8,3,f[2]) or b.r(x-2,g-3,8,1,f[1]) for x in (4,26)]; b.r(1,4,32,4,f[1]); b.r(1,4,32,1,f[0]); b.r(1,7,32,1,f[3]); b.r(2,2,4,3,GD[1]); b.r(28,2,4,3,GD[1])
    Y,X=np.mgrid[0:38,0:34]; d=np.hypot(X-16.5,Y-20.5); b.a[d<=10.4]=(*GD[3],255); b.a[d<=9.5]=(*GD[1],255); b.a[(d<=9.5)&(X+Y<33)]=(*GD[0],255); b.a[(d<=9.5)&(X+Y>43)]=(*GD[2],255); b.a[(d<=6.3)&(d>5.2)]=(*GD[2],255); b.a[d<=3.2]=(*GD[2],255); b.a[(d<=3.2)&(X+Y<37)]=(*GD[1],255); [b.p(x,y,f[3]) for x,y in ((11,9),(12,10),(22,9),(21,10))]; b.kontur(DK); return b.a
# ---------- Erdgeschoss: Arias Tanzsaal
def tanzplatte(art='aus'):
    """Platte des Tanzbodens. an: leuchtet, zuletzt: hier steht man gerade"""
    b=Bild(T,T); f=MEISTER['Aria']; a,i,r_=(mix(ROSE[2],f[3],.30),mix(ROSE[2],f[2],.18),mix(ROSE[3],f[3],.45)) if art=='aus' else (hx('#ffd9ea'),hx('#fff4fa'),hx('#ff86bd'))
    b.r(0,0,T,T,r_); b.r(1,1,T-2,T-2,a); b.r(1,1,T-2,1,mix(a,(255,255,255),.55)); b.r(1,1,1,T-2,mix(a,(255,255,255),.4)); b.r(1,T-2,T-2,1,mix(a,r_,.6)); Y,X=np.mgrid[0:T,0:T]; d=np.abs(X-10.5)+np.abs(Y-10.5); b.a[(d<=7.6)]=(*mix(a,r_,.45 if art=='aus' else .55),255); b.a[d<=6.4]=(*i,255)
    s=['....a....','....a....','...aba...','..abbba..','aabbcbbaa','..abbba..','...aba...','....a....','....a....'] if art!='aus' else ['....a....','.........','....b....','...bab...','a.baaab.a','...bab...','....b....','.........','....a....']
    b.raster(6,6,s,dict(a=GD[1] if art!='aus' else mix(a,ROSE[0],.35),b=GD[0] if art!='aus' else mix(a,ROSE[0],.18),c=(255,255,255))); return b.a
def rosenhecke(z,maske,seed=5):
    """niedrige Rosenbuesche, dicht an dicht. Nach unten sieht man die Vorderseite"""
    H,B=maske.shape; G_=C('#74c088','#46976c','#2c6c52','#173f38'); r=np.random.default_rng(seed); YY,XX=np.mgrid[-7:8,-8:9]; z[maske,:3]=G_[2]; k=rausch(B,H,3,seed)
    def setz(x,y,q,c):
        yy,xx=np.nonzero(q); yy=yy+y-7; xx=xx+x-8; ok=(yy>=0)&(yy<H)&(xx>=0)&(xx<B); yy,xx=yy[ok],xx[ok]; ok=maske[yy,xx]; z[yy[ok],xx[ok],:3]=c
    R_=[MEISTER['Aria'],C('#ffffff','#ffe6f0','#f2b4cf','#b86a92'),C('#ff9ab0','#e8506e','#b02c50','#701a38')]; P=[(x+int(r.integers(-1,2)),y+int(r.integers(-1,2)),i) for j,y in enumerate(range(2,H,8)) for i,x in enumerate(range(3+(j%2)*6,B,12))]
    for x,y,i in P:
        if not (0<=x<B and 0<=y<H and maske[y,x]): continue
        d=np.hypot(XX/7.4,YY/6.2); setz(x,y,d<=1,G_[3]); setz(x,y,np.hypot(XX/6.6,(YY+.7)/5.4)<=1,G_[1]); setz(x,y,(np.hypot(XX/6.6,(YY+.7)/5.4)<=1)&(XX+YY*1.5>3.5),G_[2]); setz(x,y,np.hypot((XX+2)/3.6,(YY+2.6)/2.2)<=1,G_[0])
        for _ in range(3): a,b=int(r.integers(-5,5)),int(r.integers(-4,4)); q=np.zeros_like(d,bool); q[7+b,8+a:10+a]=True; setz(x,y,q,G_[0] if b<0 else G_[1])
    for x,y,i in P:
        if r.random()>.56: continue
        x+=int(r.integers(-3,3)); y+=int(r.integers(-3,2))
        if x<3 or x>B-5 or y<3 or y>H-5 or not maske[y-3:y+4,x-3:x+4].all(): continue
        f=R_[int(r.choice([0,0,0,1,1,2]))]; z[y-1:y+3,x-2:x+3,:3]=G_[3]; z[y-2:y+2,x-1:x+2,:3]=f[1]; z[y-1:y+1,x-2:x+3,:3]=f[1]; z[y-2,x-1:x+1,:3]=f[0]; z[y-1,x-2,:3]=f[0]; z[y+1,x-1:x+2,:3]=f[2]; z[y,x+2,:3]=f[2]; z[y-1,x,:3]=f[3]; z[y,x-1:x+1,:3]=f[2]
def pfosten():
    """zwei Marmorpfosten vor Arias Buehne, dazwischen haengen im Spiel die Baender"""
    b=Bild(52,30); g=28
    for x in (2,44): b.r(x,4,6,g-4,ROSE[1]); b.r(x,4,2,g-4,ROSE[0]); b.r(x+4,4,2,g-4,ROSE[2]); b.r(x-1,g-3,8,3,GD[1]); b.r(x-1,g-3,8,1,GD[0]); b.r(x-1,2,8,3,GD[1]); b.r(x-1,2,8,1,GD[0]); b.r(x+1,0,4,2,MEISTER['Aria'][1])
    b.kontur(DK); return b.a
def band(k=0):
    """drei Baender aus Licht, sie wehen in drei Bildern"""
    f=MEISTER['Aria']; b=Bild(40,24)
    for j,y in enumerate((4,10,16)):
        for x in range(40): yy=y+int(round(2.2*np.sin(x/39*np.pi)+.9*np.sin(x*.5+j*2+k*2.1))); b.r(x,yy,1,4,f[2]); b.r(x,yy,1,3,f[1]); b.p(x,yy,(255,255,255)); ((x+j*5+k*3)%9==0) and b.r(x,yy-1,1,1,GD[0])
    b.kontur(mix(f[3],DK,.4)); return b.a
def rosenmedaillon(z,cx,cy):
    """grosse Rose in der Mitte der Tanzrosette, von oben gesehen"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; dx,dy=X-cx+.5,Y-cy+.5; r=np.hypot(dx,dy); w=np.arctan2(dy,dx); f=MEISTER['Aria']; m=(np.abs(dx)<22)&(np.abs(dy)<22); z[m,:3]=mix(ROSE[2],f[3],.55)
    for a,c in ((21.3,GD[3]),(20.4,GD[1]),(18.2,GD[3]),(17.4,f[3])): z[m&(r<=a),:3]=c
    z[m&(r<=20.4)&(r>18.2)&(dx+dy<0),:3]=GD[0]
    for k in range(5): q=np.abs(((w-k*2*np.pi/5+np.pi)%(2*np.pi))-np.pi); b=(r<=17.2)&(r>11)&(q<.34*(1-(r-11)/8)); z[b,:3]=hx('#3f8a62'); z[b&(q<.07),:3]=hx('#7cc48e')        # Blaetter
    for a,n,d,c0,c1,c2 in ((13.6,5,.3,f[2],f[1],f[3]),(10.2,5,.95,f[1],f[0],f[2]),(6.8,4,.2,f[2],f[1],f[3]),(3.9,3,.8,f[1],f[0],f[2])):    # Blaetterkranz fuer Blaetterkranz, zur Mitte kleiner
        u=a*(.86+.14*np.abs(np.cos((w-d)*n/2))); q=r<=u; z[q,:3]=c2; q=r<=u-1.1; z[q,:3]=c0; z[q&(r>u-3.0)&(dx+dy<u*.5),:3]=c1
        for k in range(n): v=np.abs(((w-d-(2*k+1)*np.pi/n+np.pi)%(2*np.pi))-np.pi); z[q&(v*r<.8)&(r>u*.45),:3]=c2
    z[r<=1.6,:3]=GD[0]
def fluegelschmuck(s):
    """grosser Faecher aus Federn neben dem Bogen"""
    b=Bild(44,44); f=MEISTER['Aria']; Y,X=np.mgrid[0:44,0:44]
    for i in range(6):
        w=np.pi*(.53+i*.082); L=38-i*2.2;
        for t in np.linspace(.12,1,60): cx,cy=42+np.cos(w)*L*t,42-np.sin(w)*L*t; br=1.2+4.2*np.sin(np.pi*min(1,t*.92))**.8; m=np.hypot(X-cx,Y-cy)<=br; c=f[1] if i%2 else f[0]; b.a[m]=(*mix(c,f[2],max(0,t-.7)*1.6),255)
        for t in np.linspace(.15,.95,46): cx,cy=int(42+np.cos(w)*L*t),int(42-np.sin(w)*L*t); b.p(cx,cy,f[2] if i%2 else f[1])
    b.r(38,38,6,6,GD[1]); b.r(38,38,6,1,GD[0]); b.kontur(f[3]); return b.a[:,::-1].copy() if s>0 else b.a
def tanzsaal():
    z,O=leer(); H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; f=MEISTER['Aria']; p=parkett(H,B,5).astype(float); z[...,:3]=np.clip(p[...,:3]*np.array((1.02,.90,.95))+np.array((14,6,14)),0,255).astype(np.uint8)
    buehne(z,O,ROSE,f,ROSE); podest(z,f,'Aria')
    m=np.zeros((18,22),bool); m[5:14,4:18]=True; m[5,4]=m[5,17]=True
    for y,r in enumerate(SAAL[0]):
        for x,c in enumerate(r):
            if 5<=y<14 and c in 'tFY': m[y,x]=False
    rosenhecke(z,np.kron(m,np.ones((T,T))).astype(bool))
    a=tanzplatte('aus')
    for x,y in PLATTEN: auf(z,a,x*T,y*T)
    e=np.kron(np.array([[c=='t' for c in r] for r in SAAL[0]]),np.ones((T,T))).astype(bool); d=distance_transform_edt(~e); q=(d>0)&(d<=3.2)&~((Y>=14*T)&(X>=10*T)&(X<12*T))&~((Y<8*T)&(X>=10*T)&(X<12*T)); z[q,:3]=GD[1]; z[q&(d>2.1),:3]=GD[3]; z[q&(d<=1.1),:3]=GD[0]
    saum(z,5*T-1,8*T-1,10*T+2,12*T-2,f); saum(z,14*T+2,17*T,10*T+2,12*T-2,f)
    for x in (4,17): saum(z,6*T+1,14*T+2,x*T+2,(x+1)*T-2,f)            # Gang an den Raengen entlang
    rosenmedaillon(z,MX,11*T)
    def wand(b):
        marmorwand(b,0,6,B,24,5); q=b.a[...,3]>0; b.a[q,:3]=np.clip(b.a[q,:3].astype(float)*np.array((1.,.90,.94))+np.array((4,0,2)),0,255).astype(np.uint8); b.r(0,4,B,3,GD[1]); b.r(0,4,B,1,GD[0]); b.r(0,7,B,1,GD[3])
        for x in (101,153,331,383): bogenfenster(b,x,9,15,17,[hx('#ffe9c8'),hx('#ffc2d2'),hx('#d98ac0')])
        fahnen(b,f,'Aria',(119,171,297,349))
    b=pfosten(); O.append([8*T-2,b,MX-26,8*T-30,0,0]); schatten(z,10*T+2,8*T-2,5,2,.75); schatten(z,12*T,8*T-2,5,2,.75)
    rueckwand(z,O,wand); b=treppenbogen(ROSE,[hx('#fff6e0'),hx('#ffd9c8'),hx('#d890a8'),hx('#7a3a5e')],'Aria'); O.append([3*T-6,b,MX-34,3*T-3-b.shape[0],0,0])
    for s in (-1,1): b=fluegelschmuck(s); O.append([3*T-7,b,MX-74 if s<0 else MX+30,3*T+1-b.shape[0],0,0])
    for x in (6,15): b=rosenurne(); O.append([4*T-4,b,x*T+11-13,4*T-4-b.shape[0],0,0]); schatten(z,x*T+13,4*T-6,11,3,.76)
    G=raender(z,O,ROSE,0,[f[1],f[2],f[3],hx('#5c1e42')],f); pfeil(z,MX,16*T+7,'s'); O.sort(key=lambda q:q[0]); return z,O,G
# ---------- 1. Stock: Kwons Dojo
def brett(v=0):
    """Stapel aus hellen Brettern, ein Feld gross. Rote Schnuere halten ihn, ein Riss zeigt, dass man ihn zerschlagen kann"""
    b=Bild(T,T+10); f=C('#ffe8b4','#efc684','#c9924f','#7c4f2c'); r=MEISTER['Kwon']; K=hx('#4a2818'); b.r(0,0,T,T+10,K); b.r(1,1,T-2,13,f[1]); b.r(1,1,T-2,1,f[0]); [b.r(1,y,T-2,1,f[2]) for y in (5,9,13)]; [b.r(3+(i*7+v*5)%12,2+i*4,5,1,mix(f[1],f[2],.45)) for i in range(3)]
    b.r(1,14,T-2,1,K); [b.r(1,15+i*4,T-2,3,mix(f[1],f[2],.42+.12*((i+v)%2))) or b.r(1,15+i*4,T-2,1,mix(f[1],f[0],.35)) for i in range(4)]; [b.r(1,18+i*4,T-2,1,f[3]) for i in range(4)]
    for x in (3,T-5): b.r(x,1,2,13,r[1]); b.r(x,1,2,1,r[0]); b.r(x,15,2,15,r[2])
    for i,y in ((0,15),(1,16),(1,17),(2,18),(3,19),(2,20),(3,21),(4,22),(5,23),(4,24),(5,25),(6,26)): b.p(8+(i if v==0 else 5-i),y,K)
    return b.a
def splitter(v=0):
    """Reste auf der Matte, man laeuft darueber"""
    b=Bild(T,T); f=C('#f8dca4','#e6ba78','#c08c4e','#7c5230'); r=np.random.default_rng(v+3)
    for _ in range(7): x,y,w=int(r.integers(2,14)),int(r.integers(4,18)),int(r.integers(3,8)); s=int(r.integers(0,3))-1; [b.p(x+i,y+(i*s)//2,f[1] if i%3 else f[0]) or b.p(x+i,y+1+(i*s)//2,f[2]) for i in range(w)]
    return b.a
def faust(an):
    """runde Platte im Boden des Dojos. Leuchtet, solange der Schlag noch uebrig ist"""
    b=Bild(20,20); Y,X=np.mgrid[0:20,0:20]; d=np.hypot(X-9.5,Y-9.5); f=MEISTER['Kwon']; b.a[d<=9.6]=(*(GD[3] if an else HZ_[3]),255); b.a[d<=8.8]=(*(GD[1] if an else HZ_[2]),255); b.a[(d<=8.8)&(X+Y<17)]=(*(GD[0] if an else HZ_[1]),255); b.a[d<=7.2]=(*(f[2] if an else HZ_[3]),255); b.a[(d<=7.2)&(Y<9)]=(*(f[1] if an else mix(HZ_[3],HZ_[2],.3)),255)
    b.raster(6,6,ZEICHEN['Kwon'],dict(a=(255,255,255) if an else HZ_[2],b=f[3] if an else HZ_[3])); return b.a
FAUST=[(5,15),(6,15),(7,15),(8,15)]
def papierwand(n,links,rechts,unten):
    """n Felder niedrige Wand: oben Holz, vorn Papier in einem Holzgitter"""
    W=n*T; b=Bild(W,T+12); f=HZ_; b.r(0,0,W,T,f[1]); b.r(0,0,W,1,f[0]); b.r(0,2,W,1,mix(f[1],f[0],.5)); [b.r((i*13+5)%max(1,W-8),5+(i*5)%(T-8),8,1,mix(f[1],f[2],.5)) for i in range(n*4)]
    if links: b.r(0,0,2,T,f[0])
    if rechts: b.r(W-2,0,2,T,f[2])
    if unten:
        b.r(0,T,W,12,f[3]); b.r(0,T,W,2,f[2])
        for x in range(1,W-1,7): w=min(6,W-1-x); b.r(x,T+2,w,8,PAPIER[1]); b.r(x,T+2,w,1,PAPIER[2]); b.r(x,T+6,w,1,PAPIER[2]); b.p(x+1,T+3,PAPIER[0])
        b.r(0,T+10,W,2,f[2])
    b.r(0,0,1,b.h if unten else T,f[3]); b.r(W-1,0,1,b.h if unten else T,f[3]); return b.a
def trommel():
    """grosse Trommel auf einem Gestell"""
    b=Bild(38,42); g=40; f=HZ_; R_=C('#f2675a','#c83a3a','#8f2430','#561424'); Y,X=np.mgrid[0:42,0:38]; [b.r(x,g-14,4,14,f[1]) or b.r(x,g-14,1,14,f[0]) for x in (6,28)]; b.r(4,g-4,30,4,f[1]); b.r(4,g-4,30,1,f[0]); d=np.hypot(X-18.5,Y-17.5); b.a[d<=16.5]=(*R_[2],255); b.a[(d<=16.5)&(X+Y<34)]=(*R_[1],255); b.a[d<=13.4]=(*GD[2],255); b.a[d<=12.6]=(*PAPIER[1],255); b.a[(d<=12.6)&(X+Y<30)]=(*PAPIER[0],255); b.a[(d<=12.6)&(X+Y>46)]=(*PAPIER[2],255)
    b.raster(14,13,ZEICHEN['Kwon'],dict(a=R_[1],b=R_[2])); [b.p(int(18.5+15*np.cos(a)),int(17.5+15*np.sin(a)),GD[0]) for a in np.linspace(0,6.28,15)]; b.kontur(DK); return b.a
def dojo():
    z,O=leer(); H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; f=MEISTER['Kwon']; dielen(z,C('#b98252','#94603a','#6c4229','#40251a'),11,4)
    buehne(z,O,HZ_,C('#f2b46a','#c8682e','#94441f','#5c2614'),HZ_)
    q=np.hypot((X-MX+.5)/96.,(Y-74.)/36.)                             # aufgehende Sonne hinter dem Podest
    a=np.arctan2(Y-90.,X-MX+.5); s=(np.floor(a/np.pi*20)%2==0)&(Y>=2*T+8)&(Y<5*T-10)&(X>4*T+8)&(X<18*T-8); z[s,:3]=mix(C('#c8682e')[0],f[1],.30); podest(z,f,'Kwon')
    # Matten: immer zwei Felder lang, abwechselnd quer und laengs
    for y in range(6,14):
        for x in range(5,17): z[y*T:(y+1)*T,x*T:(x+1)*T,:3]=MATTE[1] if ((x-5)//2+(y-6)//2)%2==0 else mix(MATTE[1],MATTE[0],.45)
    M=np.zeros((H,B),bool); M[6*T:14*T,5*T:17*T]=True; qu=(((X-5*T)//(2*T)+(Y-6*T)//(2*T))%2==0); z[M&qu&(Y%3==0),:3]=mix(MATTE[1],MATTE[2],.35); z[M&~qu&(X%3==0),:3]=mix(MATTE[1],MATTE[2],.22)
    for y in range(6,14,2):
        for x in range(5,17,2): x0,y0=x*T,y*T; z[y0:y0+2,x0:x0+2*T,:3]=MATTE[3]; z[y0:y0+2*T,x0:x0+2,:3]=MATTE[3]; (z[y0+T-1:y0+T+1,x0:x0+2*T,:3].__setitem__(slice(None),MATTE[3]) if ((x-5)//2+(y-6)//2)%2==0 else z[y0:y0+2*T,x0+T-1:x0+T+1,:3].__setitem__(slice(None),MATTE[3]))
    for k,(a_,c) in enumerate(((1,HZ_[3]),(2,HZ_[1]),(3,HZ_[0]))): z[6*T-a_,5*T-a_:17*T+a_,:3]=c; z[14*T-1+a_,5*T-a_:17*T+a_,:3]=c; z[6*T-a_:14*T+a_,5*T-a_,:3]=c; z[6*T-a_:14*T+a_,17*T-1+a_,:3]=c
    for s in (4,17): z[5*T+4:14*T,s*T+(0 if s==4 else 4):s*T+T-(4 if s==4 else 0),:3]=HZ_[2]; z[5*T+4:14*T,s*T+(0 if s==4 else 4):s*T+T-(4 if s==4 else 0),:3][((Y[5*T+4:14*T,:18]//5)%3==0)]=HZ_[1]
    saum(z,5*T-1,6*T-4,10*T+2,12*T-2,C('#f2b46a','#c8682e','#94441f','#5c2614')); saum(z,14*T+4,17*T,10*T+2,12*T-2,C('#f2b46a','#c8682e','#94441f','#5c2614'))
    for x,y in FAUST: auf(z,faust(False),x*T+1,y*T+1)
    R_=SAAL[1]
    for y in range(6,14):                                             # feste Waende, Laeufe am Stueck
        x=5
        while x<17:
            if R_[y][x]!='O': x+=1; continue
            e=x
            while e<17 and R_[y][e]=='O': e+=1
            i=x
            while i<e:                                                # wo darunter Wand weitergeht, keine Vorderseite
                u=R_[y+1][i]!='O'; j=i
                while j<e and (R_[y+1][j]!='O')==u: j+=1
                b=papierwand(j-i,i==x,j==e,u); O.append([(y+1)*T-.3,b,i*T,y*T-12,0,0]); i=j
            schatten_rechteck(z,x*T,(y+1)*T,(e-x)*T,4); x=e
    def wand(b):
        b.r(0,4,B,26,PAPIER[1]); b.r(0,4,B,3,HZ_[1]); b.r(0,4,B,1,HZ_[0]); b.r(0,26,B,2,HZ_[2])
        for x in range(0,B,11): b.r(x,7,1,19,HZ_[1])
        for y in (13,19): b.r(0,y,B,1,HZ_[1])
        for x in range(66,B-60,44): b.r(x,2,6,28,HZ_[1]); b.r(x,2,2,28,HZ_[0]); b.r(x+5,2,1,28,HZ_[3])
        fahnen(b,f,'Kwon',(96,140,184,284,328,372),9)
    rueckwand(z,O,wand); b=treppenbogen(HZ_,[hx('#fff0c0'),hx('#ffcf80'),hx('#d08a4a'),hx('#5c301e')],'Kwon'); O.append([3*T-6,b,MX-34,3*T-3-b.shape[0],0,0])
    for x in (6,15): b=trommel(); O.append([4*T-4,b,x*T+11-19,4*T-3-b.shape[0],0,0]); schatten(z,x*T+13,4*T-5,16,4,.76)
    G=raender(z,O,HZ_,1,[hx('#c8682e'),hx('#94441f'),hx('#6c3018'),hx('#40190e')]); b=gong(); O.append([16*T-2,b,14*T+11-17,16*T-1-b.shape[0],0,0]); schatten(z,14*T+13,16*T-3,15,4,.76); O.sort(key=lambda q:q[0]); return z,O,G
def schatten_rechteck(z,x,y,w,h): z[y:y+h,x+2:x+w,:3]=(z[y:y+h,x+2:x+w,:3]*.72).astype(np.uint8)
# ---------- 2. Stock: Vegas Eissaal
SIEGEL2=dict(Aria=(10,12),Kwon=(11,12)); SCHALE2=dict(Aria=(8,8),Kwon=(13,8)); EX,EY,EB,EH=5*T,6*T,12*T,8*T
def feuerbecken(n,frost=False):
    """Schale des Meisters n auf einem Marmorfuss"""
    b=Bild(28,24); f=MEISTER[n]; g=22; b.r(8,g-3,12,3,MA[1]); b.r(8,g-3,12,1,MA[0]); b.r(16,g-3,4,3,MA[2]); b.r(11,g-6,6,3,GD[2]); b.r(11,g-6,3,3,GD[1])
    for j in range(8): w=22-max(0,j-1)*2; x=14-w//2; b.r(x,g-14+j,w,1,f[1] if j<5 else f[2]); b.r(x,g-14+j,4,1,f[0]); b.r(x+w-5,g-14+j,5,1,f[2] if j<5 else f[3])
    b.r(2,g-17,24,4,GD[1]); b.r(2,g-17,24,1,GD[0]); b.r(19,g-16,7,3,GD[2]); b.r(5,g-17,18,2,mix(f[3],DK,.35)); b.kontur(DK); return b.a
FLAMMENFORM=[['......a.......','.....aa.......','..a..aab......','..aa.abba..a..','.aba.abbaa.aa.','.abaabbbba.ba.','.abbabbcbbaba.','aabbbbccbbbba.','abbbbcccbbbbaa','abbbccccccbbba','abbbccddccbbba','.abbccddccbba.','..abbccccbba..','...aabbbbaa...'],
 ['.......a......','......aa......','......aba..a..','.a...abba.aa..','.aa.aabbaaba..','.abaabbbbaba..','.abbabcbbbba..','aabbbbccbbbaa.','abbbbcccbbbba.','abbbccccccbba.','abbbccddccbbba','.abbccddccbbba','..abbccccbbba.','...aabbbbaaa..'],
 ['.....a........','.....aa...a...','.a...aba..aa..','.aa.aabba.aba.','.abaabbbaabba.','aabbabbbbabba.','abbbbbcbbbbba.','abbbbcccbbbbaa','abbbccccbbbbba','abbcccccccbbba','.abbccddccbbba','.abbccddccbba.','..abbccccbba..','...aabbbbaa...']]
def flamme(n,k): b=Bild(16,16); f=MEISTER[n]; b.raster(1,1,FLAMMENFORM[k],{'a':f[2],'b':f[1],'c':f[0],'d':(255,255,255)}); return b.a
def siegelplatte(z,n,x,y):
    """Steinplatte im Eis mit dem Zeichen des Meisters"""
    f=MEISTER[n]; x0,y0=x*T,y*T; z[y0:y0+T,x0:x0+T,:3]=MA[1]; z[y0:y0+1,x0:x0+T,:3]=MA[0]; z[y0:y0+T,x0:x0+1,:3]=MA[0]; z[y0+T-1:y0+T,x0:x0+T,:3]=MA[3]; z[y0:y0+T,x0+T-1:x0+T,:3]=MA[2]
    Y,X=np.mgrid[0:T,0:T]; d=np.hypot(X-10.5,Y-10.5); q=z[y0:y0+T,x0:x0+T]; q[d<=9.6,:3]=GD[3]; q[d<=9.0,:3]=GD[1]; q[(d<=9.0)&(X+Y<18),:3]=GD[0]; q[d<=7.6,:3]=f[3]; q[d<=6.9,:3]=f[2]; b=Bild(9,9); b.raster(0,0,ZEICHEN[n],{'a':f[0],'b':f[3]}); auf(z,b.a,x0+6,y0+6)
def startplatz(z,n,x,y):
    """Blume im Boden, hier stand die Schale zu Beginn"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; q=np.hypot(X-(x*T+10.5),Y-(y*T+10.5)); f=MEISTER[n]; z[q<=9.4,:3]=GD[3]; z[q<=8.6,:3]=GD[1]; z[(q<=8.6)&(X+Y<(x+y)*T+18),:3]=GD[0]; z[q<=6.8,:3]=MA[1]; bl=np.abs(np.cos(2*np.arctan2(Y-(y*T+10.5),X-(x*T+10.5)))); z[q<=2.2+4.2*bl,:3]=f[2]; z[q<=1.4+2.6*bl,:3]=f[1]; z[q<=1.6,:3]=GD[0]
def eissaeule(s=0):
    """Saeulenstumpf aus klarem Eis, sperrt ein Feld"""
    b=Bild(26,33); f=EISW; b.r(3,26,20,5,MA[1]); b.r(3,26,20,1,MA[0]); b.r(17,26,6,5,MA[2])
    for j in range(16): c=f[0] if j<3 else mix(f[1],hx('#9fdcf4'),.5) if j<9 else f[2] if j<14 else f[3]; b.r(5+j,9,1,17,c)
    for k in range(3): [b.p(7+k*4+j,12+k*3+j*2,(255,255,255)) for j in range(4)]
    b.r(3,5,20,5,GD[1]); b.r(3,5,20,1,GD[0]); b.r(17,6,6,4,GD[2]); b.r(3,9,20,1,GD[3]); b.r(5,2,16,4,f[1]); b.r(5,2,16,1,(255,255,255)); b.r(15,3,6,3,f[2])
    for x,h in ((4,5),(8,8),(12,4),(16,7),(20,5)): b.r(x,10,2,h,(255,255,255)); b.p(x,10+h,EISF[2])
    b.kontur(DK); return b.a
def eisdecke(seed=7):
    """das Eis als eigenes Bild, halb durchsichtig, mit Loechern fuer die Siegel"""
    H,B=18*T,22*T; z=np.zeros((H,B,4),np.uint8); m=np.zeros((18,22),bool); m[6:14,5:17]=True
    for x,y in SIEGEL2.values(): m[y,x]=False
    m=np.kron(m,np.ones((T,T))).astype(bool); eisfeld(z,m,seed); n=rausch(B,H,26,seed+9)*.6+rausch(B,H,9,seed+3)*.4; d=distance_transform_edt(m); a=np.where(m,214,0); a[m&(n>.62)]=196; a[m&(d<=3)]=236; a[m&(d<=1)]=255; z[m&(d<=1),:3]=EISF[0]; q=m&(d>1)&(d<=2.3); z[q,:3]=mix(EISF[1],EISF[2],.3); z[...,3]=a; return z[EY:EY+EH,EX:EX+EB].copy()
def eiswand():
    """Eis auf den Stufen zur Buehne, zwei Felder breit. Das Gesicht des Meisters bleibt darueber zu sehen"""
    W,H=54,36; b=Bild(W,H); g=H-3; r=np.random.default_rng(4); Y,X=np.mgrid[0:H,0:W]
    for x,w,h in ((5,10,17),(49,10,16),(13,12,24),(41,12,25),(21,11,21),(34,11,22),(27,12,18)):
        y0=g-h; m=(X>=x-w//2+1)&(X<x+w//2)&(Y<=g)&(Y>=y0+np.abs(X-x)*1.1); b.a[m]=(*EISF[1],255); b.a[m&(X<x-w*.18)]=(*EISF[0],255); b.a[m&(X>x+w*.16)]=(*EISF[2],255); b.a[m&(X==x-w//2+1)]=(255,255,255,255); b.a[m&(X==x+w//2-1)]=(*EISF[3],255); b.a[m&(Y-y0<5)&(X<x)]=(255,255,255,255)
    for _ in range(9): x,y=int(r.integers(6,W-8)),int(r.integers(12,g-3)); [b.p(x+j,y-j,(255,255,255)) for j in range(3) if b.a[min(H-1,max(0,y-j)),min(W-1,x+j),3]]
    b.r(1,g-3,W-2,4,EISF[1]); b.r(1,g-3,W-2,1,(255,255,255)); b.r(3,g,W-6,2,EISF[3]); b.kontur(hx('#3f6ea6')); a=b.a; a[(a[...,3]>0)&(Y<g-5),3]=226; return a
def schneestern(z):
    """Mosaik unter dem Eis: ein grosser Schneestern in Blau, Weiss und Gold"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; cy=10*T; m=(X>=EX)&(X<EX+EB)&(Y>=EY)&(Y<EY+EH); dx,dy=X-MX+.5,(Y-cy+.5)*1.32; r=np.hypot(dx,dy); f=MEISTER['Vega']; z[m,:3]=mix(MA[1],f[0],.35); z[m&((((X//11)+(Y//11))%2)==0),:3]=mix(MA[1],f[0],.6); z[m&((X%11==0)|(Y%11==0)),:3]=mix(MA[2],f[0],.35)
    e=m&(r<=112); z[e,:3]=f[2]; z[e&((((X//4)+(Y//4))%2)==0),:3]=mix(f[2],f[3],.25); z[m&(np.abs(r-112)<3.4),:3]=GD[3]; z[m&(np.abs(r-112)<2.4),:3]=GD[1]; z[m&(np.abs(r-112)<2.4)&(dy<0),:3]=GD[0]
    for k in range(6):
        w=np.pi/6+k*np.pi/3; a=dx*np.cos(w)+dy*np.sin(w); q=-dx*np.sin(w)+dy*np.cos(w); s=e&(a>0)&(a<104)&(np.abs(q)<3.6); z[s,:3]=(255,255,255); z[s&(np.abs(q)<1.3),:3]=f[1]
        for p,l in ((38,24),(64,28),(86,14)):
            for v in (-1,1): u=a-p; t=q*v; s=e&(t>0)&(t<l)&(np.abs(u-t*.62)<3.0); z[s,:3]=(255,255,255); z[s&(np.abs(u-t*.62)<1.1),:3]=f[1]
    z[m&(r<=17),:3]=GD[3]; z[m&(r<=15.5),:3]=GD[1]; z[m&(r<=15.5)&(dx+dy<0),:3]=GD[0]; z[m&(r<=11),:3]=f[0]; z[m&(r<=6),:3]=f[2]
def eissaal():
    z,O=leer(); H,B=z.shape[:2]; f=MEISTER['Vega']; marmorboden(z,[hx('#f4fbff'),hx('#dcebf6'),hx('#b2cbe2'),hx('#6f93ba')]); buehne(z,O,EISW,[f[1],hx('#3f8fc8'),hx('#2a6aa0'),hx('#173f6c')],EISW); podest(z,f,'Vega'); saum(z,5*T-1,6*T-4,10*T+2,12*T-2,[f[1],hx('#3f8fc8'),hx('#2a6aa0'),hx('#173f6c')]); saum(z,14*T+4,17*T,10*T+2,12*T-2,[f[1],hx('#3f8fc8'),hx('#2a6aa0'),hx('#173f6c')]); schneestern(z)
    for d,c in ((1,GD[3]),(2,GD[1]),(3,GD[0]),(4,MA[0]),(5,EISW[2])):
        for y in (EY-d,EY+EH-1+d): z[y,EX-d:EX+EB+d,:3]=c
        for x in (EX-d,EX+EB-1+d): z[EY-d:EY+EH+d,x,:3]=c
    for n,(x,y) in SCHALE2.items(): startplatz(z,n,x,y)
    for n,(x,y) in SIEGEL2.items(): siegelplatte(z,n,x,y)
    for y,r in enumerate(SAAL[2]):
        for x,c in enumerate(r):
            if c=='O': b=eissaeule(); O.append([(y+1)*T-2,b,x*T+11-13,(y+1)*T-b.shape[0]+1,0,0]); schatten(z,x*T+13,(y+1)*T-3,12,4,.76)
    def wand(b):
        marmorwand(b,0,6,B,24,5); q=b.a[...,3]>0; b.a[q,:3]=np.clip(b.a[q,:3].astype(float)*np.array((.84,.95,1.03)),0,255).astype(np.uint8); b.r(0,4,B,3,GD[1]); b.r(0,4,B,1,GD[0]); b.r(0,7,B,1,GD[3]); r=np.random.default_rng(8)
        fahnen(b,f,'Vega',(96,140,184,284,328,372)); x=0
        while x<B: w=int(r.integers(3,7)); h=int(r.integers(4,13)); [b.r(x+j//2,7+j,max(1,w-j*w//max(1,h)),1,(255,255,255) if j<2 else EISF[1] if j<h*.6 else EISF[2]) for j in range(h)]; x+=w+int(r.integers(1,6))
    rueckwand(z,O,wand); b=treppenbogen(EISW,[hx('#ffffff'),hx('#cfeefc'),hx('#7fb8e0'),hx('#27527e')],'Vega'); O.append([3*T-6,b,MX-34,3*T-3-b.shape[0],0,0])
    for x,s,w,h in ((5.6,0,34,44),(7.1,2,26,32),(13.9,2,26,32),(15.4,0,34,44)): b=kristallgruppe(s,w,h); O.append([4*T-6+h*.02,b,int(x*T+11-w/2),4*T-4-h,0,0]); schatten(z,int(x*T)+13,4*T-6,w//2-2,3,.76)
    G=raender(z,O,EISW,2,[f[1],hx('#3f8fc8'),hx('#2a6aa0'),hx('#173f6c')]); b=gong(); O.append([16*T-2,b,14*T+11-17,16*T-1-b.shape[0],0,0]); schatten(z,14*T+13,16*T-3,15,4,.76); O.sort(key=lambda q:q[0]); return z,O,G
# ---------- 3. Stock: Oberons Theater
VORHANG=[SAMT,C('#c08cf0','#7a46b8','#522c86','#2e1650')]; VX0,VX1=4*T,18*T
def vorhangbahn(k,hoch=32):
    """Stoffbahn mit einer Luecke von zwei Feldern in der Mitte. Das Spiel verschiebt sie und schneidet die Raender ab"""
    W=(14+8)*T; b=Bild(W,hoch); f=VORHANG[k]; mi=W//2
    for x in range(W):
        if mi-T<=x<mi+T: continue
        d=min(abs(x-(mi-T)),abs(x-(mi+T-1))); q=x%11; c=f[0] if q<2 else f[1] if q<6 else f[2] if q<9 else f[3]; u=hoch-3-(1 if q in(4,5,6) else 0); b.r(x,3,1,u-3,c); b.p(x,3,mix(c,DK,.3)); b.r(x,u-3,1,3,GD[1] if q<7 else GD[2]); b.p(x,u-3,GD[0]); b.p(x,u,DK)
        if d<4: b.r(x,3,1,u-3,GD[0] if d==0 else GD[1] if d==1 else GD[3] if d==2 else f[2]); b.p(x,u,DK)
    return b.a
def schiene():
    """Stange, an der ein Vorhang laeuft, mit einer Fassung fuer die Lampe in der Mitte"""
    W=14*T; b=Bild(W,7); b.r(0,1,W,4,GD[2]); b.r(0,1,W,1,GD[0]); b.r(0,2,W,1,GD[1]); b.r(0,5,W,1,DK); [b.r(x,1,2,4,GD[3]) for x in range(11,W,T)]; b.r(W//2-7,0,14,7,DK); b.r(W//2-6,1,12,5,GD[3]); return b.a
def lampe():
    """leuchtet, sobald die Luecke in der Mitte steht"""
    b=Bild(14,9); b.r(1,2,12,5,hx('#ffb52e')); b.r(2,1,10,7,hx('#ffe07a')); b.r(3,2,8,5,(255,255,255)); return b.a
def seil(k,gezogen=False):
    """Zugseil mit Quaste. Seine Farbe sagt, welche Vorhaenge daran haengen"""
    L=57; b=Bild(20,L+18); f=VORHANG[k]; g=L+(6 if gezogen else 0)
    for y in range(3,g-10): c=GD[0] if (y//3)%2 else GD[2]; b.r(8+(1 if (y//3)%2 else 0),y,3,1,c)
    b.r(4,0,12,5,GD[3]); b.r(5,0,10,4,GD[1]); b.r(5,0,10,1,GD[0]); b.r(8,2,4,3,DK)
    b.r(4,g-11,12,5,GD[1]); b.r(4,g-11,12,1,GD[0]); b.r(13,g-10,3,4,GD[2]); [b.r(4+i*2,g-6,2,11+(i%2),f[0] if i<2 else f[1] if i<4 else f[2]) for i in range(6)]; b.r(4,g-6,12,1,GD[3]); b.kontur(DK); return b.a
SVY0,SVH=10,92
def saalvorhang(s):
    """eine Haelfte des grossen Vorhangs vor Oberons Buehne, mit Goldborte und Stern"""
    W=7*T; b=Bild(W,SVH); f=C('#c48cf4','#8450c8','#5a3094','#351a62'); Y,X=np.mgrid[0:SVH,0:W]
    for x in range(W):
        e=x if s else W-1-x                                          # Abstand von der Mitte des Saals
        q=(x+(0 if s else 3))%14; c=f[0] if q<2 else f[1] if q<7 else f[2] if q<11 else f[3]; u=SVH-4-int(2*np.sin(q/14*np.pi)); b.r(x,0,1,u,c); b.r(x,u-7,1,7,GD[1] if q<9 else GD[2]); b.p(x,u-7,GD[0]); b.p(x,u-4,GD[3]); b.r(x,u,1,2,GD[2] if x%3 else GD[0]); b.p(x,u+2,DK)
        if e<4: b.r(x,0,1,u,GD[0] if e==0 else GD[1] if e<3 else GD[3])
    M=ZEICHEN['Oberon']; x0=W//2-13+(4 if s else -4)
    for j,l in enumerate(M):
        for i,c in enumerate(l):
            if c!='.': b.r(x0+i*3,30+j*3,3,3,GD[1] if c=='a' else GD[3]); c=='a' and j<5 and b.r(x0+i*3,30+j*3,3,1,GD[0])
    return b.a
def saalblende():
    """goldene Blende, hinter der die beiden Haelften haengen"""
    W=14*T+8; b=Bild(W,17); b.r(0,0,W,12,GD[2]); b.r(0,0,W,2,GD[0]); b.r(0,2,W,5,GD[1]); b.r(0,7,W,1,GD[3]); b.r(0,11,W,1,DK)
    for x in range(0,W,T): b.r(x+6,8,10,3,GD[1]); b.r(x+7,11,8,3,GD[2]); b.r(x+9,14,4,2,GD[3]); b.p(x+9,9,(255,255,255))
    b.kontur(DK); return b.a
def rahmenpfeiler(s):
    """goldener Pfeiler am Rand der Buehne, oben eine Maske"""
    b=Bild(26,9*T); f=C('#8a4a6a','#5f2c4e','#3f1b38','#260f24'); b.r(4,16,18,b.h-18,f[1]); b.r(4,16,4,b.h-18,f[0]); b.r(18,16,4,b.h-18,f[2]); [b.r(10+i*4,20,1,b.h-26,f[2]) for i in (0,1)]; b.r(2,12,22,5,GD[1]); b.r(2,12,22,1,GD[0]); b.r(2,16,22,1,GD[3]); b.r(2,b.h-6,22,6,GD[1]); b.r(2,b.h-6,22,1,GD[0]); b.r(2,b.h-2,22,1,GD[3])
    for y in range(40,b.h-20,44): b.r(8,y,10,8,GD[2]); b.r(9,y+1,8,6,GD[1]); b.p(10,y+2,GD[0])
    b.kontur(DK); return b.a
def maske(froh):
    """goldene Theatermaske, lachend oder weinend"""
    b=Bild(24,24); Y,X=np.mgrid[0:24,0:24]; q=np.hypot((X-11.5)/9.5,(Y-9.5)/(9. if 0 else 10.5)); m=(q<=1)&(Y>2); b.a[m]=(*GD[1],255); b.a[m&(X<8)]=(*GD[0],255); b.a[m&(X>16)]=(*GD[2],255); b.r(2,2,20,3,GD[1]); b.r(2,2,20,1,GD[0])
    b.raster(5,7,['.###...###.','#...#.#...#','...........'] if froh else ['#...#.#...#','.###...###.','...........'],{'#':DK}); b.raster(6,13,['#.......#','##.....##','.#######.','..#####..'] if froh else ['..#####..','.#######.','##.....##','#.......#'],{'#':DK}); b.kontur(DK); return b.a
def theater():
    z,O=leer(); H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; f=MEISTER['Oberon']; roter=C('#d85a72','#a02c48','#6c1c36','#3c0f22'); dielen(z,C('#7c5a62','#5a3e4a','#3f2a38','#241722'),11,9)
    # Sternenhimmel als Kulisse hinter dem Meister
    st=(Y>=2*T+6)&(Y<5*T-8)&(X>=4*T+2)&(X<18*T-2); z[st,:3]=NACHT[2]; n=rausch(B,H,22,6); z[st&(n>.5),:3]=NACHT[1]; z[st&(n>.66),:3]=mix(NACHT[1],NACHT[0],.5); r=np.random.default_rng(5)
    for _ in range(70): x,y=int(r.integers(4*T+5,18*T-5)),int(r.integers(2*T+12,5*T-12)); c=[(255,255,255),GD[0],f[0]][int(r.integers(3))]; z[y,x,:3]=c; (r.random()<.22) and (z[y-1:y+2,x,:3].__setitem__(slice(None),c) or z[y,x-1:x+2,:3].__setitem__(slice(None),c))
    for y0,y1 in ((2*T+6,2*T+9),(5*T-11,5*T-8)): z[y0:y1,4*T+2:18*T-2,:3]=GD[2]; z[y0,4*T+2:18*T-2,:3]=GD[1]
    for j in range(3): y=4*T+j*7; z[y:y+7,10*T-2:12*T+2,:3]=mix(f[2],DK,.2); z[y:y+2,10*T-2:12*T+2,:3]=f[1]; z[y+5:y+7,10*T-2:12*T+2,:3]=f[3]; z[y+2:y+5,10*T+6:12*T-6,:3]=roter[1]
    for x0,x1 in ((4*T+1,10*T-4),(12*T+4,18*T-1)): b=gelaender(x1-x0,C('#b08a9a','#7f5a70','#573a50','#33202f')); O.append([5*T-2,b,x0,5*T-18,0,0])
    podest(z,f,'Oberon'); z[5*T:6*T,4*T:10*T,:3]=NACHT[3]; z[5*T:6*T,12*T:18*T,:3]=NACHT[3]
    m=np.zeros((H,B),bool); m[6*T:12*T,VX0:VX1]=True; dielen(z,C('#96665a','#74483f','#54312d','#301a1a'),22,12,m)
    saum(z,5*T-1,13*T+10,10*T+2,12*T-2,roter); saum(z,14*T+4,17*T,10*T+2,12*T-2,roter)
    for x in range(4*T+11,18*T,T):                                    # Rampenlichter vor der Buehne
        if not 9*T<x<13*T-4: z[12*T+2:12*T+8,x-4:x+4,:3]=GD[3]; z[12*T+2:12*T+5,x-3:x+3,:3]=GD[0]; z[12*T+3,x-2:x+2,:3]=(255,255,255)
    z[12*T-1:12*T+2,4*T:10*T,:3]=GD[2]; z[12*T-1,4*T:10*T,:3]=GD[0]; z[12*T-1:12*T+2,12*T:18*T,:3]=GD[2]; z[12*T-1,12*T:18*T,:3]=GD[0]
    def wand(b):
        b.r(0,4,B,26,NACHT[2]); b.r(0,4,B,3,GD[1]); b.r(0,4,B,1,GD[0]); b.r(0,7,B,1,GD[3])
        for x in range(0,B): d=int(9+5*abs(np.sin(x*np.pi/44.))); k=x%8; b.r(x,8,1,d,SAMT[0] if k<1 else SAMT[1] if k<4 else SAMT[2] if k<7 else SAMT[3]); b.r(x,8+d,1,2,GD[1])
        for x in (116,156,328,368): auf(b.a,maske(x in(116,328)),x-12,6)
    rueckwand(z,O,wand); b=treppenbogen(C('#b08a9a','#7f5a70','#573a50','#33202f'),[hx('#fff0c8'),hx('#e0b8f0'),hx('#8a5ab8'),hx('#2a1846')],'Oberon'); O.append([3*T-6,b,MX-34,3*T-3-b.shape[0],0,0])
    b=saalblende(); O.append([5*T-7.5,b,4*T-4,SVY0-4,0,0]); G=raender(z,O,C('#b08a9a','#7f5a70','#573a50','#33202f'),3,[roter[1],roter[2],roter[3],hx('#240814')]); O.sort(key=lambda q:q[0]); return z,O,G
# ---------- Oben: Veras Thronsaal
SIEGEL4=dict(Aria=(13,11),Kwon=(8,8),Vega=(13,8),Oberon=(8,11)); SOCKEL=[(5,10),(16,10),(6,7),(15,7),(9,6),(12,6)]
def sockel(i):
    """niedriger Saeulenstumpf aus dem Stein der Region i. Er sperrt ein Feld, verdeckt aber niemanden dahinter"""
    b=Bild(26,31); f=REG[i]; b.r(3,24,20,5,MA[1]); b.r(3,24,20,1,MA[0]); b.r(17,24,6,5,MA[2])
    for j in range(16):
        c=f[0] if j<3 else f[1] if j<9 else f[2] if j<14 else f[3]; c=mix(c,f[2],.4) if j in(4,8) else c; b.r(5+j,9,1,15,c)
    s=SCHMUCK[i]
    if s=='moos': [b.r(5+(k*5)%14,20-(k*3)%9,2,2,hx('#5f9a4a')) for k in range(6)]; [b.p(6+(k*7)%14,12+(k*4)%10,hx('#fff6e0')) for k in range(3)]
    if s=='holz': [b.r(6+(k*4)%13,11+(k*5)%8,1,5,f[3]) for k in range(6)]; [b.r(5+(k*6)%14,21-(k%2)*2,2,2,hx('#6fa85a')) for k in range(4)]
    if s=='kristall': [b.p(6+(k*4+j)%14,11+k*4+j,(255,255,255)) for k in range(3) for j in range(3)]
    if s=='sand': [b.r(5,y,16,1,mix(f[2],f[1],.35)) for y in (13,17,21)]
    if s=='glut': [b.p(9+int(2.2*np.sin(y*.9)),y,hx('#ff9434')) or b.p(15+int(1.8*np.sin(y*.8+2)),y,hx('#e8502a')) for y in range(11,23)]
    if s=='moor': [b.p(6+(k*5)%14,11+(k*3)%12,hx('#9ae07a')) for k in range(9)]
    b.r(3,5,20,5,GD[1]); b.r(3,5,20,1,GD[0]); b.r(17,6,6,4,GD[2]); b.r(3,9,20,1,GD[3]); b.r(5,2,16,4,f[1]); b.r(5,2,16,1,f[0]); b.r(15,3,6,3,f[2]); b.r(9,3,8,2,mix(f[0],(255,255,255),.45)); b.kontur(DK); return b.a
def kronenstein():
    """zwei Felder breiter Sockel mit der Krone der Liga, die Mitte des Mosaiks"""
    W=50; b=Bild(W,46); g=44; b.r(2,g-6,46,6,MA[2]); b.r(2,g-6,46,1,MA[0]); b.r(4,g-11,42,5,MA[1]); b.r(4,g-11,42,1,MA[0]); b.r(36,g-10,10,4,MA[2])
    b.r(7,g-22,36,11,VI[1]); b.r(7,g-22,8,11,VI[0]); b.r(33,g-22,10,11,VI[2]); b.r(7,g-12,36,1,VI[3]); b.r(6,g-25,38,4,GD[1]); b.r(6,g-25,38,1,GD[0]); b.r(34,g-24,10,3,GD[2])
    for k,x in enumerate((12,20,28,36)): b.r(x,g-19,4,4,[MEISTER[n][1] for n in NAMEN][k]); b.p(x,g-19,(255,255,255))
    b.r(15,g-27,20,3,VI[0]); b.r(15,g-25,20,1,VI[1]); b.raster(14,3,['..#.......##.......#..','.#G#.....#GG#.....#G#.','.#G#.....#Gg#.....#g#.','.#GG#...#GGgg#...#gg#.','.#GGG#.#GGGggg#.#ggg#.','.#GGGG#GGGGgggg#gggg#.','.#GGGGGGGGGggggggggg#.','.#GGRGGGbbGggvvgggRg#.','.#GRRRGGbbbgvvvggRRR#.','.#GGRGGGbbGggvvgggRg#.','.#GGGGGGGGGggggggggd#.','.#dddddddddddddddddd#.','..##################..'],{'#':DK,'G':GD[0],'g':GD[1],'d':GD[2],'R':hx('#e0495f'),'b':hx('#7fc4e0'),'v':hx('#8fce7a')}); b.kontur(DK); return b.a
def mosaik(z):
    """Strahlen in den Farben der acht Gebiete, zwei Goldringe. Der innere laeuft durch die vier Siegel, der aeussere durch die sechs Sockel"""
    H,B=z.shape[:2]; MY=10*T; Y,X=np.mgrid[0:H,0:B]; m=(X>=EX)&(X<EX+EB)&(Y>=EY)&(Y<EY+EH); dx,dy=X-MX+.5,Y-MY+.5; w=np.arctan2(dy/33.,dx/55.); ra=np.hypot(dx/125.,dy/82.); ri=np.hypot(dx/77.8,dy/46.7); n=rausch(B,H,11,5)
    fuge=(X%11==0)|(Y%11==0); z[m,:3]=mix(MA[1],VI[0],.18); z[m&(((X//11)+(Y//11))%2==0),:3]=mix(MA[1],VI[0],.28); z[m&fuge,:3]=mix(MA[2],VI[0],.30)
    s=((w+np.pi)/(2*np.pi)*8-.5)%8; k=s.astype(int); rand=np.abs(s-np.round(s))                       # acht Felder zwischen den Ringen
    band=m&(ra<=1)&(ri>1); farbe=[mix(REG[i][1],MA[1],.34) for i in range(8)]; tief=[mix(REG[i][2],MA[1],.25) for i in range(8)]; ordn=[2,4,5,3,1,7,6,0]
    for q in range(8):
        i=ordn[q]; g=band&(k==q); z[g,:3]=farbe[i]; z[g&((((X//5)+(Y//5))%2)==0),:3]=mix(farbe[i],tief[i],.30); z[g&(n>.72),:3]=mix(farbe[i],(255,255,255),.25)
    z[band&(rand*np.hypot(dx,dy*1.6)<2.3),:3]=GD[1]
    innen=m&(ri<=1); z[innen,:3]=VI[1]; z[innen&((((X//4)+(Y//4))%2)==0),:3]=mix(VI[1],VI[2],.35); st=np.abs(((w+np.pi)/(2*np.pi)*16)%2-1); z[innen&(ri<.30+.62*st**1.6),:3]=GD[1]; z[innen&(ri<.26+.52*st**1.6),:3]=GD[0]; z[innen&(ri<.20+.38*st**1.6),:3]=MA[0]
    for r_,a in ((ra,125.),(ri,77.8)): q=m&(np.abs(r_-1)*a*.72<3.2); z[q,:3]=GD[3]; q=m&(np.abs(r_-1)*a*.72<2.3); z[q,:3]=GD[1]; z[q&(r_<1)&(dy<0),:3]=GD[0]; z[q&(r_>1)&(dy>0),:3]=GD[2]
def thronsaal():
    z,O=leer(); H,B=z.shape[:2]; marmorboden(z,LIGA['weg']); buehne(z,O,MA,VI,MA); saum(z,5*T-1,6*T-4,10*T+2,12*T-2,VI); saum(z,14*T+4,17*T,10*T+2,12*T-2,VI); mosaik(z)
    for d,c in ((1,GD[3]),(2,GD[1]),(3,GD[0]),(4,MA[0]),(5,MA[2])):
        for y in (EY-d,EY+EH-1+d): z[y,EX-d:EX+EB+d,:3]=c
        for x in (EX-d,EX+EB-1+d): z[EY-d:EY+EH+d,x,:3]=c
    for n,(x,y) in zip(NAMEN,((5,13),(16,13),(5,6),(16,6))): startplatz(z,n,x,y)
    for s in SIEGEL4: siegelplatte(z,s,*SIEGEL4[s])
    for i,(x,y) in enumerate(SOCKEL): b=sockel(i); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]+1,0,0]); schatten(z,x*T+13,(y+1)*T-3,12,4,.76)
    b=kronenstein(); O.append([10*T-2,b,MX-b.shape[1]//2,10*T-b.shape[0]+1,0,0]); schatten(z,MX+2,10*T-3,26,5,.76)
    for s in SIEGEL4: x,y=SIEGEL4[s]; b=feuerbecken(s); schatten(z,x*T+12,(y+1)*T-3,11,4,.78); waldlicht(z,x*T+11,y*T+12,30,MEISTER[s][1]); O.append([(y+1)*T-1,b,x*T+11-14,(y+1)*T-b.shape[0],0,0])
    t_=championthron(); O.append([4*T-9,t_,MX-30,4*T-7-t_.shape[0],0,0])
    for x,i in ((8,6),(13,7)): b=feuersaeule(i,36); O.append([4*T-6,b,x*T+11-b.shape[1]//2,4*T-5-b.shape[0],0,0]); waldlicht(z,x*T+11,4*T-8,26,FLAMMEN[i][1])
    def wand(b):
        marmorwand(b,0,6,B,24,5); b.r(0,4,B,3,GD[1]); b.r(0,4,B,1,GD[0]); b.r(0,7,B,1,GD[3])
        for i,x in enumerate((92,116,140,164,306,330,354,378)): b.r(x-1,8,16,2,GD[2]); b.r(x,10,14,14,FAHNE[i]); b.r(x,10,3,14,mix(FAHNE[i],(255,255,255),.35)); b.r(x+11,10,3,14,mix(FAHNE[i],DK,.28)); [b.p(x+j,24,FAHNE[i]) or b.p(x+13-j,24,FAHNE[i]) for j in range(5)]; b.raster(x+4,14,['w..w.w','wwwwww','wwwwww'],{'w':(255,255,255)})
    rueckwand(z,O,wand); G=raender(z,O,MA,4,VI); O.sort(key=lambda q:q[0]); return z,O,G
SAELE=[tanzsaal,dojo,eissaal,theater,thronsaal]
# ---------- Einzelbilder fuer das Spiel
def saal_bilder(i,bild,schein,farben):
    if i==0: return dict(platte=bild(tanzplatte('an')),band=[bild(band(k)) for k in range(3)])
    if i==1: return dict(brett=[bild(brett(v)) for v in (0,1)],rest=[bild(splitter(v)) for v in range(4)],faust=bild(faust(True)))
    if i==2: return dict(eis=bild(eisdecke()),wand=bild(eiswand()),schale=[bild(feuerbecken(n)) for n in SIEGEL2],flamme=[[bild(flamme(n,k)) for k in range(3)] for n in SIEGEL2],schein=[bild(schein(34,.5,farben[n])) for n in SIEGEL2])
    if i==3: return dict(bahn=[bild(vorhangbahn(k)) for k in (0,1)],stange=bild(schiene()),lampe=bild(lampe()),seil=[bild(seil(k)) for k in (0,1)],tuch=[bild(saalvorhang(k)) for k in (0,1)])
    return dict(oben=1)
# ---------- Vorschau, wie das Spiel sie zusammensetzt
def kegelbreite(y):
    """halbe Breite des Lichtkegels in der Zeile y der Karte: aussen und innen"""
    if y>=T and y<98: a=13+(y-T)*.47; e=50*np.sqrt(max(0,1-((y-82)/17.)**2)) if y>82 else 0; a=min(a,50) if y<=82 else e; return a,max(0,a-7)
    return 0,0
def beleuchten(z,dunkel,farbe,an=True):
    H,B=z.shape[:2]; N=np.array((26,26,74)); k=np.full((H,B),dunkel)
    if an:
        for y in range(0,H):
            a,i=kegelbreite(y//2*2); k[y,int(MX-a):int(MX+a)]=dunkel*.45; k[y,int(MX-i):int(MX+i)]=0
    z[...,:3]=(z[...,:3]*(1-k[...,None])+N*k[...,None]).astype(np.uint8)
    if an:
        for y in range(0,H): a,i=kegelbreite(y//2*2); q=z[y,int(MX-i):int(MX+i),:3]; q[:]=(q*.90+np.array(hx(farbe))*.10).astype(np.uint8)
DUNKEL=[.24,.20,.30,.34,0]
def probe(datei,n=0,frei=False,ganz=False):
    z,O,G=SAELE[n](); M=[]; da=n!=3 or frei
    if n==2 and not frei: auf(z,eisdecke(),EX,EY)
    for u,b,x,y,*_ in sorted(O+G,key=lambda q:q[0]): auf(z,b,int(x),int(y))
    if n<4: beleuchten(z,DUNKEL[n]*(.45 if frei else 1),'#%02x%02x%02x'%tuple(MEISTER[NAMEN[n]][0]),da)
    if n==0:
        P=PLATTEN if frei else PLATTEN[18:]; a=tanzplatte('an'); [auf(z,a,x*T,y*T) for x,y in P]
        if not frei: M.append([8*T-1,band(),MX-20,8*T-26])
    if n==1:
        for x,y in FAUST[:3]: auf(z,faust(True),x*T+1,y*T+1)
        for y,r in enumerate(SAAL[1]):
            for x,c in enumerate(r):
                if c=='b': M.append([(y+1)*T-.5,brett((x+y)%2),x*T,y*T-10]) if not frei else auf(z,splitter((x*3+y)%4),x*T,y*T)
    if n==2:
        for i,s in enumerate(SIEGEL2): x,y=(SIEGEL2 if frei else SCHALE2)[s]; b=feuerbecken(s); schatten(z,x*T+12,(y+1)*T-3,11,4,.78); M+=[[(y+1)*T-1,b,x*T+11-14,(y+1)*T-b.shape[0]],[(y+1)*T-.9,flamme(s,0),x*T+3,(y+1)*T-b.shape[0]-9]]
        if not frei: b=eiswand(); M.append([5*T-1,b,MX-27,5*T-b.shape[0]+1])
    if n==3:
        W=(14+8)*T
        for i,(y,p) in enumerate(zip((11,10,9,8,7,6),(4,2,1,2,4,2))):
            b=vorhangbahn(i%2); mi=W//2
            if frei: M+=[[(y+1)*T-.2,b[:,mi-2*T:mi-T],4*T,(y+1)*T-32],[(y+1)*T-.2,b[:,mi+T:mi+2*T],17*T,(y+1)*T-32]]; continue
            v=(2-p)*2*T+(W-14*T)//2; M.append([(y+1)*T-.2,b[:,v:v+14*T],VX0,(y+1)*T-32]); M.append([(y+1)*T-.1,schiene(),VX0,(y+1)*T-34]); p==2 and M.append([(y+1)*T-.05,lampe(),MX-7,(y+1)*T-35])
        for j,x in enumerate((5,7,9,12,14,16)): b=seil(0 if j<3 else 1); M.append([14*T-1,b,x*T+1,14*T-b.shape[0]-4])
        k=7*T if not frei else 20; a,e=saalvorhang(0),saalvorhang(1); M+=[[5*T-8,a[:,a.shape[1]-k:],4*T,SVY0],[5*T-8,e[:,:k],18*T-k,SVY0]]
    if n==4:
        for i,s in enumerate(SIEGEL4): x,y=SIEGEL4[s]; M.append([(y+1)*T-.9,flamme(s,0),x*T+3,(y+1)*T-33])
    if da: b,m=karte_ansicht(['Meisterin Aria','Meister Kwon','Meisterin Vega','Meister Oberon','Champion Vera'][n],'v'); schatten(z,MX+1,4*T-3,9,3,.7); M.append([4*T-.5,b,MX-m,4*T-b.shape[0]-1])
    rm=haupt('m','r',muetze=True); M.append([16*T-.4,rm,10*T+11-14,16*T-rm.shape[0]-1])
    for u,b,x,y in M:
        auf(z,b,int(x),int(y)) if 0 else None
    for u,b,x,y in sorted(M,key=lambda q:q[0]):                      # Bewegtes und darueber noch einmal, was weiter vorn steht
        auf(z,b,int(x),int(y))
        for q in O:
            if q[0]>u and q[2]<x+b.shape[1] and q[2]+q[1].shape[1]>x and q[3]<y+b.shape[0] and q[3]+q[1].shape[0]>y and q[0]-u<40: auf(z,q[1],int(q[2]),int(q[3]))
    a=Image.fromarray(z[...,:3]); a=a if ganz else a.crop((66,22,418,374)); a.resize((a.width*3,a.height*3),0).save(datei)
if __name__=='__main__': probe(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 0,len(sys.argv)>3)
