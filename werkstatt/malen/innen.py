"""Innenraeume: Waende mit Oberseite und Front, Boden, Teppich, Raetselteile. Ein Thema legt Farben und Schmuck fest, das Raster kommt aus der Karte."""
from karte import *
from scipy.ndimage import distance_transform_edt,label,binary_opening
from scipy.spatial import cKDTree
import haus
TW=T; HOCHW=30                                             # Wandhoehe in Punkten
def f4(*a): return [hx(c) for c in a]
MOOSHALLE=dict(front=f4('#cfd0bd','#b3b5a2','#8f9484','#5f685f'),oben=f4('#6f8f6a','#557555','#41604a','#2c4638'),boden=f4('#d9d3bd','#c6bfa6','#afa88f','#8c866f'),moos=f4('#8fce7a','#6db56c','#46915a','#317048'),
    teppich=f4('#7fc87a','#4f9a5a','#3a7a4a','#28583a'),saum=f4('#ffe08a','#d99a35'),holz=haus.HOLZ,glas=f4('#fffbe0','#ffe9a3','#c9e6a0','#8fce7a'))
def frei(rows,x,y): return 0<=y<len(rows) and 0<=x<len(rows[0]) and rows[y][x] not in 'B'
def mauerstein(b,x,y,w,h,f,seed=1,moos=None):
    r=np.random.default_rng(seed); n=rausch(w+20,h+20,5,seed+3); b.r(x,y,w,h,f[3]); yy=y; k=0
    while yy<y+h:
        hh=min(7,y+h-yy); xx=x-(k%2)*6
        while xx<x+w:
            d=int(r.integers(9,15)); a,e=max(xx,x),min(xx+d-1,x+w); t=r.random(); g=f[1] if t<.7 else mix(f[1],f[2],.5)
            if e>a and hh>1: b.r(a,yy,e-a,hh-1,g); b.r(a,yy,e-a,1,f[0]); b.r(e-1,yy,1,hh-1,mix(g,f[2],.6))
            xx+=d
        yy+=7; k+=1
    if moos:
        for j in range(h):
            for i in range(w):
                q=n[j,i]+(.20 if j>h-6 else 0)+(.10 if j<3 else 0)
                if q>.82: b.p(x+i,y+j,moos[1] if (i+j)%3 else moos[0])
                elif q>.76: b.p(x+i,y+j,moos[2])
def wandstueck(th,n,seed=0,schmuck=True,tor=None):
    """n Kacheln breite Wand, 30 hoch: oben die Mauerkrone, darunter die Front"""
    w=n*T; b=Bild(w,HOCHW); mauerstein(b,0,8,w,22,th['front'],seed+5,th.get('moos')); o=th['oben']
    b.r(0,0,w,8,o[1]); b.r(0,0,w,1,o[3]); b.r(0,1,w,1,o[0]); b.r(0,7,w,1,o[3]); b.r(0,8,w,2,mix(th['front'][3],(20,16,40),.35)); q=rausch(w,8,4,seed+9)
    for y in range(2,7):
        for x in range(w):
            if q[y,x]>.66: b.p(x,y,o[0])
            elif q[y,x]<.30: b.p(x,y,o[2])
    b.r(0,28,w,2,mix(th['front'][3],(20,16,40),.45)); return b
def kuebel(b,x,y,w,th,seed=0,kuerbis=False):
    """Pflanzkasten an der Wand, Blumen oder Kuerbisse"""
    r=np.random.default_rng(seed); H=th['holz']; m=th['moos']; b.r(x,y+6,w,8,DK); b.r(x+1,y+7,w-2,6,H[1]); b.r(x+1,y+7,w-2,1,H[0]); b.r(x+1,y+12,w-2,1,H[2])
    for i in range(x+5,x+w-3,6): b.r(i,y+7,1,6,H[2])
    for i in range(x+1,x+w-1):
        hh=int(r.integers(2,5)); 
        for j in range(hh): b.p(i,y+6-j,m[1] if (i+j)%3 else m[2])
    if kuerbis:
        for i in range(x+4,x+w-8,11):
            K=['...g...','.oOoOo.','oOOoOod','oOOoOod','oOooOdd','.ooddd.']; b.raster(i,y+1,K,{'g':hx('#317048'),'O':hx('#ffb14a'),'o':hx('#ea862c'),'d':hx('#b55a22')})
    else:
        F=[('#ffd9e4','#f07f9f'),('#fff0b0','#f5b83d'),('#ffffff','#cfd9ea'),('#ecd9fb','#b088dd')]
        for i in range(x+3,x+w-2,4):
            a,c=[hx(q) for q in F[int(r.integers(4))]]; j=y+int(r.integers(0,4)); b.p(i,j-1,a); b.p(i-1,j,a); b.p(i+1,j,c); b.p(i,j+1,c); b.p(i,j,hx('#ffd75e'))
def fenster_licht(b,x,y,th):
    g=th['glas']; b.r(x,y,12,15,DK); b.r(x+1,y+1,10,13,g[1]); b.r(x+1,y+1,10,5,g[0]); b.r(x+1,y+11,10,3,g[2]); b.r(x+6,y+1,1,13,th['holz'][1]); b.r(x+1,y+7,10,1,th['holz'][1]); b.p(x,y,th['front'][1]); b.p(x+11,y,th['front'][1])
def banner(b,x,y,th,zeichen='krone'):
    t=th['teppich']; s=th['saum']; b.r(x-1,y,12,2,DK); b.r(x-1,y,12,1,s[0]); b.r(x,y+2,10,13,t[1]); b.r(x,y+2,2,13,t[0]); b.r(x+8,y+2,2,13,t[2])
    for i in range(5): b.r(x+i,y+15,1,i//2+1,t[1] if i>1 else t[0]); b.r(x+9-i,y+15,1,i//2+1,t[2])
    b.raster(x+2,y+5,['G.G.G.','GGGGGg','GGgGgg','gggggg'],{'G':s[0],'g':s[1]})
def torflügel(th,offen=False):
    """Tor zwischen den beiden Raeumen, zwei Kacheln breit. Offen, sobald alle Bloecke liegen"""
    w=2*T; b=Bild(w,HOCHW); s=th['saum']; H=th['holz']
    if offen: b.r(0,0,w,8,th['oben'][1]); b.r(0,1,w,1,th['oben'][0]); b.r(0,7,w,1,th['oben'][3])
    if offen:
        for x in (0,w-7): b.r(x,8,7,22,DK); b.r(x+1,9,5,20,H[1]); b.r(x+1,9,1,20,H[0]); b.r(x+1,14,5,2,s[1]); b.r(x+1,23,5,2,s[1])
        return b
    b.r(0,2,w,28,DK); b.r(1,3,w-2,26,H[1])
    for x in range(1,w-1,5): b.r(x,3,1,26,H[2]); b.r(x+1,3,1,26,H[0])
    b.r(w//2-1,3,2,26,DK)
    for y in (8,22): b.r(1,y,w-2,3,s[1]); b.r(1,y,w-2,1,s[0]); b.r(1,y+3,w-2,1,H[2])
    Y,X=np.mgrid[0:HOCHW,0:w]; q=(X-w/2+.5)**2+(Y-16)**2
    for rr,c in ((9.4,DK),(8.4,s[1]),(7.0,th['teppich'][2])): b.a[q<=rr*rr]=(*c,255)
    b.raster(w//2-5,12,['.#...#...#.'.replace('#','G'),'.GG.GG.GG..'[:11],'.GGGGGGGG..'[:11],'.GrGbGrGg..'[:11],'.gggggggg..'[:11]],{'G':s[0],'g':s[1],'r':hx('#e0495f'),'b':hx('#7fc4e0')})
    m=th['moos']
    for x,y in [(2,4),(3,5),(3,7),(4,9),(3,11),(2,13),(w-3,4),(w-4,6),(w-3,8),(w-5,5)]: b.r(x,y,2,2,m[1]); b.p(x,y,m[0]); b.p(x+1,y+1,m[2])
    return b
def platte(z,x0,y0,th,an=False):
    f=th['boden']; s=th['saum']; z[y0+2:y0+20,x0+2:x0+20,:3]=f[3]; z[y0+3:y0+18,x0+3:x0+19,:3]=f[1] if not an else mix(th['teppich'][0],(255,255,220),.3); z[y0+3,x0+3:x0+19,:3]=f[0]; z[y0+18:y0+20,x0+3:x0+19,:3]=f[2]
    for i in range(4,18):
        for a,b in ((i,5),(i,16),(5,i-1),(16,i-1)): 
            if 4<=b<17: z[y0+b,x0+a,:3]=s[1]
    Z=['...G...','..GGG..','.GGGGG.','GGGGGGG','.GGGGG.','..gGg..','...g...']
    for yy,l in enumerate(Z):
        for xx,c in enumerate(l):
            if c!='.': z[y0+7+yy,x0+7+xx,:3]=th['teppich'][1 if c=='G' else 2] if not an else s[0]
def schiebeblock(th,seed=0,an=False):
    """Blumenkuebel zum Schieben, 22 breit. Auf der richtigen Platte blueht er auf"""
    b=Bild(22,34); H_=th['holz']; p=busch(MOOS,seed+3).copy(); rot=(p[...,:3]==np.array(hx('#e8667a'))).all(2)|(p[...,:3]==np.array(hx('#b23a5c'))).all(2); p[rot]=(*MOOS['baum'][2],255); auf(b.a,p[:, 1:23],0,1)
    b.r(1,18,20,15,DK); b.r(2,19,18,13,H_[1]); b.r(2,19,18,2,H_[0]); b.r(2,30,18,2,H_[2])
    for x in (6,11,16): b.r(x,21,1,9,H_[2])
    for y in (22,28): b.r(1,y,20,2,hx('#8d95a8')); b.r(1,y,20,1,hx('#c9d0de')); b.r(18,y,3,2,hx('#5f667c'))
    B_=[(5,6),(11,4),(16,8),(8,11),(14,13),(4,12),(18,13),(11,9)]
    for i,(x,y) in enumerate(B_):
        if an:
            a,c=[('#fff0b0','#f5b83d'),('#ffd9e4','#f07f9f'),('#ffffff','#cfd9ea')][i%3]
            for dx,dy in ((0,-1),(-1,0)): b.p(x+dx,y+dy,hx(a))
            for dx,dy in ((1,0),(0,1)): b.p(x+dx,y+dy,hx(c))
            b.p(x,y,hx('#ffd75e'))
        elif i%2==0: b.p(x,y,hx('#f2b4c4')); b.p(x,y+1,hx('#b8d98a'))
    return b.a
def beet(z,x0,y0,w,h,seed=0):
    """Blumenbeet im Boden, eingefasst mit flachen Steinen"""
    r=np.random.default_rng(seed); z[y0:y0+h,x0:x0+w,:3]=hx('#5f685f'); 
    for x in range(x0,x0+w,7): z[y0,x:min(x+6,x0+w),:3]=hx('#cfd0bd'); z[y0+1,x:min(x+6,x0+w),:3]=hx('#b3b5a2'); z[y0+h-2:y0+h,x:min(x+6,x0+w),:3]=hx('#b3b5a2'); z[y0+h-1,x:min(x+6,x0+w),:3]=hx('#8f9484')
    for y in range(y0,y0+h,6): z[y:y+5,x0:x0+2,:3]=hx('#cfd0bd'); z[y:y+5,x0+w-2:x0+w,:3]=hx('#8f9484')
    z[y0+3:y0+h-3,x0+3:x0+w-3,:3]=hx('#6b4a35'); 
    for _ in range(w*h//14): x,y=int(r.integers(x0+3,x0+w-3)),int(r.integers(y0+3,y0+h-3)); z[y,x,:3]=hx('#543829') if r.random()<.6 else hx('#85604a')
    F=[('#ffd9e4','#f07f9f','#c24f78'),('#fff0b0','#f5b83d','#c98524'),('#ffffff','#dfe9f5','#9fb6d2'),('#ecd9fb','#b088dd','#7f58ac')]
    for j,y in enumerate(range(y0+4,y0+h-6,6)):
        for i,x in enumerate(range(x0+5+(j%2)*3,x0+w-6,6)):
            a,b,c=[hx(q) for q in F[(i//2+j)%4]]; x+=int(r.integers(0,2)); z[y+3:y+6,x+1,:3]=hx('#317048'); z[y+4,x,:3]=hx('#6db56c'); z[y+4,x+2,:3]=hx('#46915a')
            for yy,l in enumerate(['.a.','aYb','bbc','.c.']):
                for xx,ch in enumerate(l):
                    if ch!='.': z[y+yy,x+xx,:3]={'a':a,'b':b,'c':c,'Y':hx('#ffd75e')}[ch]
def mosaik(z,cx,cy,R,th,seed=5):
    """rundes Bodenmosaik mit dem Wappen der Halle: Blaetterkranz, Bluetenblaetter und Krone. Matte, verwitterte Farben, damit es flach am Boden liegt"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; x,y=X-cx+.5,Y-cy+.5; d=np.hypot(x,y); a=np.arctan2(y,x); n=rausch(B,H,5,seed); f=th['boden']; g,gd,gdd=[mix(c,f[1],.30) for c in ('#7fbf74','#4f9a5a','#3a7a4a') for c in (hx(c),)]; au,ad=mix(hx('#f0c860'),f[1],.22),mix(hx('#c08a35'),f[2],.25); hell=mix(f[0],(255,255,245),.35); fu=mix(f[3],hx('#5f685f'),.4)
    def m(q,c): z[q,:3]=c
    def fugen(r0,r1,k,v=0.): return (d>r0)&(d<r1)&(np.abs(((a+v)/(2*np.pi)*k+.5)%1-.5)*2*np.pi*d/k<.55)
    m(d<=R+1,fu); m(d<=R,ad); m((d<=R)&(x+y<-R*.25),au); m(d<=R-2.6,fu)
    ring=(d<=R-3.6)&(d>R-15); m(ring,mix(gdd,f[2],.12)); s=(a/(2*np.pi)*20)%1                          # Blaetterkranz, zwanzig Blaetter hintereinander
    rm=R-9.3; blatt=ring&(np.abs(d-rm)<4.6*np.sin(np.clip(s,0,1)*np.pi)**.75); m(blatt,gd); m(blatt&(d>rm)&(s>.18),g); m(blatt&(np.abs(d-rm)<.55)&(s>.1)&(s<.86),gdd)
    m((d<=R-15)&(d>R-16.2),fu); m((d<=R-16.2)&(d>R-18.6),ad); m((d<=R-16.2)&(d>R-18.6)&(x+y<-R*.2),au); m((d<=R-18.6)&(d>R-19.6),fu)
    r2=R-19.6; m(d<=r2,mix(f[0],f[1],.35)); m((d<=r2)&(n>.60),hell); m(fugen(17,r2,16,.196),mix(f[2],f[3],.35)); m((d<=r2)&(np.abs(d-r2*.66)<.6),mix(f[2],f[3],.30))
    for k,(r0,r1,br,cs) in enumerate(((13,r2-1.5,5.6,(g,gd,gdd)),(13,r2-9.5,4.2,tuple(mix(hx(c),f[1],.25) for c in ('#ffc4d2','#e58aa4','#b85a78'))))):      # acht grosse gruene, dazwischen acht kleine rosa Blaetter
        for i in range(8):
            w=(i+(.5 if k else 0))*np.pi/4; u=x*np.cos(w)+y*np.sin(w); v=-x*np.sin(w)+y*np.cos(w); q=(u-r0)/(r1-r0); br_=br*np.sin(np.clip(q,0,1)**.72*np.pi)
            p=(q>0)&(q<1)&(np.abs(v)<br_+.9); m(p,fu); p=(q>.03)&(q<.96)&(np.abs(v)<br_); m(p,cs[1]); m(p&((v*np.cos(w)+0*u+(-np.sin(w))*v)<-.2),cs[0]); m(p&(np.abs(v)<.55)&(q<.84),cs[2])
    m(d<=14.2,fu); m(d<=13.2,ad); m((d<=13.2)&(x+y<-3),au); m(d<=11.2,fu); m(d<=10.4,mix(hx('#2f6a45'),f[2],.14))
    K=['G.....G.....G','GG...GGG...GG','GGG.GGGGG.GGg','GGGGGGGGGGGgg','GGRGGGbGGGRgg','GGGGGGGGGGGgg','.ggggggggggg.']; fa={'G':au,'g':ad,'R':mix(hx('#d8566a'),f[1],.15),'b':mix(hx('#7fc4e0'),f[1],.15)}
    for j,l in enumerate(K):
        for i,c in enumerate(l):
            if c!='.': z[cy-4+j,cx-7+i,:3]=fa[c]
    r=np.random.default_rng(seed)
    for _ in range(46):                                         # fehlende Steinchen, Moos in den Luecken
        w,q=r.uniform(0,2*np.pi),R*np.sqrt(r.uniform(.05,1)); i,j=int(cx+np.cos(w)*q),int(cy+np.sin(w)*q); c=th['moos'][2] if r.random()<.55 else fu; z[j,i:i+int(r.integers(1,4)),:3]=c
    q=(d<=R)&(n>.86); m(q,th['moos'][1]); m(q&~np.roll(q,-1,0),th['moos'][2])
def fries(z,x0,y0,x1,y1,th):
    """schmales Band rundum im Boden, Rauten auf hellem Grund"""
    f=th['boden']; g=mix(th['teppich'][1],f[1],.38); gd=mix(th['teppich'][2],f[2],.36); h=mix(f[0],f[1],.3); fu=mix(f[2],f[3],.55); H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]
    rd=np.minimum(np.minimum(X-x0,x1-1-X),np.minimum(Y-y0,y1-1-Y)); b=(rd>=0)&(rd<7); z[b,:3]=h; z[b&((rd==0)|(rd==6)),:3]=fu
    lang=np.where((Y-y0<7)|(y1-1-Y<7),X-(x0+x1)//2,Y-(y0+y1)//2); k=np.abs((lang+4)%8-4)+np.abs(rd-3); q=b&(k<=2)&(rd>0)&(rd<6); z[q,:3]=gd; z[q&(k<=1),:3]=g
    for a,c in ((x0,y0),(x1-7,y0),(x0,y1-7),(x1-7,y1-7)): z[c:c+7,a:a+7,:3]=fu; z[c+1:c+6,a+1:a+6,:3]=gd; z[c+2:c+5,a+2:a+5,:3]=g; z[c+3,a+3,:3]=mix(hx('#f0c860'),f[1],.2)
def moosecke(z,x,y,sx,sy,th,seed,r=40):
    """Moos und kleine Blueten wachsen aus den Ecken in den Raum, flach und begehbar"""
    H,B=z.shape[:2]; a,e=(y,min(H,y+r)) if sy>0 else (max(0,y-r),y); l,d=(x,min(B,x+r)) if sx>0 else (max(0,x-r),x); Y,X=np.mgrid[a:e,l:d]; n=rausch(d-l,e-a,7,seed)*.6+rausch(d-l,e-a,3,seed+1)*.4; q=np.hypot(X-x,Y-y)/r; m=n>.18+q*.62; m&=n>.40; o=th['moos']; p=z[a:e,l:d]
    p[m,:3]=o[1]; p[m&(n>.70),:3]=mix(o[0],o[1],.35); p[m&(n<.47),:3]=o[2]; p[m&~np.roll(m,-1,0),:3]=o[2]; g=np.random.default_rng(seed)
    P=np.argwhere(m&(n>.55)); 
    for j,i in P[g.permutation(len(P))[:7]] if len(P) else ():
        c=[('#ffffff','#cfe0ee'),('#ffd9e4','#f07f9f'),('#fff0b0','#f5b83d')][int(g.integers(3))]
        for dx,dy,w in ((0,-1,0),(-1,0,0),(1,0,1),(0,1,1)):
            if 0<=j+dy<e-a and 0<=i+dx<d-l: p[j+dy,i+dx,:3]=hx(c[w])
        p[j,i,:3]=hx('#ffd75e')
def hallenboden(rows,th,seed=2,schach=False):
    """unregelmaessige Steinplatten, Moos in den Fugen"""
    H,B=len(rows)*T,len(rows[0])*T; f=th['boden']; r=np.random.default_rng(seed); z=np.zeros((H,B,4),np.uint8); z[...,3]=255; z[...,:3]=f[2]; y=0; n=rausch(B,H,6,seed+7); g=rausch(B,H,40,seed+8)
    while y<H:
        h=int(r.choice([11,11,22])); x=-int(r.integers(0,9))
        while x<B:
            w=int(r.integers(13,27)); a,e=max(0,x),min(B,x+w-1); t=r.random(); c=f[1] if t<.60 else mix(f[1],f[0],.55) if t<.82 else mix(f[1],f[2],.5)
            if e>a: z[y:min(H,y+h-1),a:e,:3]=c; z[y,a:e,:3]=mix(c,f[0],.6); z[y:min(H,y+h-1),max(a,e-1):e,:3]=mix(c,f[2],.6)
            x+=w
        y+=h
    fuge=(z[...,:3]==np.array(f[2])).all(2); m=th.get('moos')
    if m: z[fuge&(n>.55),:3]=m[2]; z[fuge&(n>.74),:3]=m[1]; q=(n>.82)&(g>.56); z[q,:3]=m[1]; z[q&~np.roll(q,-1,0),:3]=m[2]; z[q&(n>.88),:3]=mix(m[0],m[1],.4)
    return z
def teppich(z,x0,y0,x1,y1,th):
    t=th['teppich']; s=th['saum']; z[y0:y1,x0:x1,:3]=t[1]; z[y0:y1,x0:x0+1,:3]=t[3]; z[y0:y1,x1-1:x1,:3]=t[3]; z[y0:y1,x0+1:x0+3,:3]=s[0]; z[y0:y1,x1-3:x1-1,:3]=s[1]; z[y0:y1,x0+3:x0+4,:3]=t[2]; z[y0:y1,x1-4:x1-3,:3]=t[2]
    for y in range(y0+4,y1-6,14):
        cx=(x0+x1)//2
        for j,l in enumerate(['...a...','..aba..','.ab.ba.','..aba..','...a...']):
            for i,c in enumerate(l):
                if c!='.': z[y+j,cx-3+i,:3]=t[0] if c=='a' else s[1]
def raum(id,th,leute_an=True,hauptfigur=None,offen=False,bloecke=(),schmuck=None,boden_extra=None,licht=(),ebenen=False):
    o=ORTE[id]; rows=o['rows']; H,B=len(rows),len(rows[0]); z=hallenboden(rows,th,seed=2+o['area']); O=[]
    if boden_extra: boden_extra(z,th)
    for a,b_,c,d in licht:                                      # Sonnenflecken unter den Fenstern
        for j in range(d):
            xx=a+j//2; z[b_+j,xx:xx+c,:3]=(z[b_+j,xx:xx+c,:3]*.80+np.array((255,246,200))*.20).astype(np.uint8)
    for y in range(H):
        for x in range(B):
            c=rows[y][x]
            if c=='Z': platte(z,x*T,y*T,th,an=(x,y) in bloecke)
            if c=='B' and not frei(rows,x,y+1):                 # Mauerkrone von oben
                q=th['oben']; n=rausch(T,T,5,x*7+y*31); z[y*T:(y+1)*T,x*T:(x+1)*T,:3]=mix(q[1],q[2],.55); k=z[y*T:(y+1)*T,x*T:(x+1)*T]; k[n>.70,:3]=mix(q[0],q[1],.6); k[n<.26,:3]=q[2]; k[10,:,:3]=mix(q[2],q[3],.6); k[21,:,:3]=mix(q[2],q[3],.6); k[:10,(x*5)%T,:3]=mix(q[2],q[3],.6); k[11:21,(x*5+11)%T,:3]=mix(q[2],q[3],.6)
                for dx,dy,s_ in ((1,0,np.s_[:, -3:]),(-1,0,np.s_[:, :3]),(0,-1,np.s_[:3, :])):
                    if frei(rows,x+dx,y+dy): k[s_+(slice(0,3),)]=q[0]; 
                if frei(rows,x+1,y): k[:,-1,:3]=DK
                if frei(rows,x-1,y): k[:,0,:3]=DK
                if frei(rows,x,y-1): k[0,:,:3]=DK
            if frei(rows,x,y) and not frei(rows,x,y-1): z[y*T:y*T+5,x*T:(x+1)*T,:3]=(z[y*T:y*T+5,x*T:(x+1)*T,:3]*.72).astype(np.uint8)
            if frei(rows,x,y) and x>0 and not frei(rows,x-1,y): z[y*T:(y+1)*T,x*T:x*T+3,:3]=(z[y*T:(y+1)*T,x*T:x*T+3,:3]*.80).astype(np.uint8)
    for y in range(H):
        x=0
        while x<B:
            if rows[y][x]=='B' and frei(rows,x,y+1):
                n=1
                while x+n<B and rows[y][x+n]=='B' and frei(rows,x+n,y+1): n+=1
                b=wandstueck(th,n,seed=x+y*3)
                if schmuck: schmuck(b,x,y,n,th)
                O.append([(y+1)*T,b.a,x*T,(y+1)*T-HOCHW,0,0]); x+=n; continue
            if rows[y][x]=='Y' and rows[y][x-1]!='Y' and not ebenen: O.append([(y+1)*T,torflügel(th,offen).a,x*T,(y+1)*T-HOCHW,0,0])
            x+=1
    for i,(x,y) in enumerate(bloecke): O.append([(y+1)*T,schiebeblock(th,i,rows[y][x]=='Z'),x*T,(y+1)*T-34,0,0])
    OB_=[]
    if leute_an:
        for q in o['trainer']+o['npc']:
            n=q.get('name') or q.get('n')
            if q.get('kind') in('stone','shelf') or not q.get('pos'): continue
            b,m=figurbild(n); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
            if q.get('kind')=='boss': OB_.append((zeichen('krone'),x*T+5,(y+1)*T-b.shape[0]-11))
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,14)+1,int(u)-2,rx,ry,.72)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    for b,x,y in OB_: auf(z,b,x,y)
    return z
MITTE.update({'Wiesenwart Bruno':15})
FENSTER=(71,159,313,401)                                   # linke Kanten, gespiegelt um die Mitte 242
def schmuck_moos(b,x,y,n,th):
    if n<4: return
    ab=x*T
    for f in FENSTER:
        if ab<=f<ab+n*T: fenster_licht(b,f-ab,10,th)
    if y==0:
        for m in (143,187): banner(b,m-5-ab,9,th); banner(b,484-m-5-ab,9,th)
        kuebel(b,118-12-ab,15,24,th,1,True); kuebel(b,366-12-ab,15,24,th,2,True); kuebel(b,212-15-ab,15,30,th,3); kuebel(b,272-15-ab,15,30,th,4); kuebel(b,41-13-ab,15,26,th,6); kuebel(b,443-13-ab,15,26,th,7)
        m=242-12-ab; b.r(m,9,24,20,DK); b.r(m+1,10,22,18,th['teppich'][2]); b.r(m+1,10,22,1,th['saum'][0]); b.r(m+1,27,22,1,th['saum'][1]); b.r(m+1,10,1,18,th['saum'][0]); b.r(m+22,10,1,18,th['saum'][1])
        b.raster(m+5,14,['.G.....G.....G','.GG...GGG...GG','.GGG.GGGGG.GGg','.GGGGGGGGGGGgg','.GGRGGGbGGGRgg','.GGGGGGGGGGGgg','.ggggggggggggg'],{'G':th['saum'][0],'g':th['saum'][1],'R':hx('#e0495f'),'b':hx('#7fc4e0')})
    else:
        for m in (41,121,195) if x<10 else (443,363,289): kuebel(b,m-15-ab,15,30,th,m)
def mooshalle(**k):
    def bo(z,th):
        teppich(z,10*T,1*T,12*T,16*T,th); fries(z,T+9,5*T+9,21*T-9,17*T-8,th); fries(z,T+9,T+9,21*T-9,4*T-13,th)
        teppich(z,10*T,1*T,12*T,16*T,th); mosaik(z,11*T,12*T,62,th)
        for i,(x,y,sx,sy) in enumerate(((T,5*T,1,1),(21*T,5*T,-1,1),(T,17*T,1,-1),(21*T,17*T,-1,-1),(T,4*T-8,1,-1),(21*T,4*T-8,-1,-1))): moosecke(z,x,y,sx,sy,th,31+i,r=46 if i<4 else 30)
        for x in (3,15): beet(z,x*T-2,2*T-4,4*T+4,T+10,seed=x)
        z[16*T:17*T,10*T+2:12*T-2,:3]=hx('#6a4631'); z[16*T+2:17*T-2,10*T+4:12*T-4,:3]=hx('#a87a4c')
        for y in range(16*T+3,17*T-3,3): z[y,10*T+5:12*T-5,:3]=hx('#8f6343')
        pfeil(z,11*T,17*T-6,'s')
        for y in range(17*T-3,18*T):                            # Licht aus der offenen Tuer
            z[y,10*T-(y-16*T)//5:12*T+(y-16*T)//5,:3]=(z[y,10*T-(y-16*T)//5:12*T+(y-16*T)//5,:3]*.55+np.array((255,250,215))*.45).astype(np.uint8)
    z=raum('halle0',MOOSHALLE,boden_extra=bo,schmuck=schmuck_moos,licht=[(f-1,T+2,14,34) for f in FENSTER]+[(f-1,5*T+2,14,42) for f in FENSTER],**k)
    q=z; z=z[0] if k.get('ebenen') else z; z[17*T:18*T,10*T:12*T,:3]=hx('#fff6d6'); z[17*T:18*T,10*T-3:10*T,:3]=MOOSHALLE['holz'][1]; z[17*T:18*T,12*T:12*T+3,:3]=MOOSHALLE['holz'][1]; return q
# ============================ Hoehle ============================
HOEHLE=dict(front=f4('#a9948c','#84716f','#62525a','#40343f'),oben=f4('#6a5860','#51434d','#3d323d','#2a212d'),boden=f4('#97857a','#82716b','#6c5d5b','#524649'),moos=None,teppich=MOOSHALLE['teppich'],saum=MOOSHALLE['saum'],holz=haus.HOLZ,glas=MOOSHALLE['glas'],fels=f4('#b8a69c','#8f7d7a','#6b5b62','#473a46'))
def felsfront(b,w,f,seed):
    """zerkluefteter Fels statt Mauersteinen"""
    n1,n2=rausch(w+4,30,11,seed),rausch(w+4,30,5,seed+1); n=n1*.6+n2*.4
    for y in range(8,28):
        for x in range(w):
            l=(n[y,x+1]-n[y,x])*7+(n[min(29,y+1),x]-n[y,x])*5+.42-(y-8)*.012; b.p(x,y,f[0] if l>.80 else f[1] if l>.40 else f[2] if l>.10 else f[3])
    for i in range(w//17):
        x=int((i+.5)*17+n1[3,min(w,i*17)]*9)%w
        for j in range(5): b.p(min(w-1,x+(j//2)),12+j*2,f[3]); b.p(min(w-1,x+(j//2)),13+j*2,f[3])
def kristall(b,x,y,farbe=0):
    c=[('#e8fbff','#8fe6f2','#3fa8c8','#24698f'),('#f6e6ff','#cf9cf0','#8f5cc0','#573584')][farbe]; b.raster(x,y,['....#....','...#a#...','...#ab#..','.#.#ab#..','#a##abc#.','#ab#abc##','#ab#abc#b','#abcabcbc','.#######.'],{'#':DK,'a':hx(c[0]),'b':hx(c[1]),'c':hx(c[2])})
def malerei(b,x,y):
    """Hoehlenmalerei: Hirsch, Wolf, ein Auge im Kreis und eine Krone"""
    O_,W_=hx('#e0a070'),hx('#f3dcc0'); Z=[(0,['o.o....o.o','.oo.oo.oo.','..oooo....','...oo.....','...oooooo.','...ooooooo','...o.o.o.o','...o.o.o.o']),(15,['o.....o..','oo...oo..','ooooooo..','.oooooooo','..ooooo.o','..o.o.o..','..o.o.o..']),(30,['...wwww...','.ww....ww.','w...ww...w','w..wwww..w','w...ww...w','.ww....ww.','...wwww...']),(45,['w..w..w','ww.w.ww','wwwwwww','wwwwwww'])]
    for dx,r in Z: b.raster(x+dx,y,r,{'o':O_,'w':W_})
def heilkraut():
    b=Bild(16,16); b.raster(1,1,['......hh......','..hh.hbbh.hh..','.hbbhhbbhhbbh.','.hbbbhbbhbbbh.','..hbbbbbbbbh..','.hh.bbddbb.hh.','hbbhhbddbhhbbh','.hbbbbddbbbbh.','..hhbbddbbhh..','......dd......','......dd......','.....dddd.....'],{'h':hx('#d6ffb0'),'b':hx('#7fd86a'),'d':hx('#3f9a56')}); b.kontur(hx('#1f4a3a')); return b.a
def laterne():
    b=Bild(12,15); b.raster(2,1,['..GGg...','.G...g..','.G...g..','GGGGGggg','.#YYYy#.','.#YWWY#.','.#YWWy#.','.#YYyy#.','GGGGGggg','GGGGgggg'],{'#':hx('#8a5a2c'),'G':MOOSHALLE['saum'][0],'g':MOOSHALLE['saum'][1],'Y':hx('#ffe06a'),'W':hx('#fffbe0'),'y':hx('#f5b04a')}); b.kontur(DK); return b.a
def licht(z,quellen,dunkel=.42):
    """Dunkelheit in vier Stufen mit Rasterkante, damit es Pixel Art bleibt"""
    H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; L=np.zeros((H,B)); F=np.zeros((H,B,3))
    for x,y,r,st,c in quellen: q=np.clip(1-np.hypot(X-x,(Y-y)*1.12)/r,0,1)**.75*st; L=np.maximum(L,q); F+=q[...,None]*(np.array(hx(c))/255.-.80)*.55
    di=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[Y%4,X%4]/16.-.5; S=np.clip(np.round((L+di*.16)*4)/4,0,1); k=dunkel+(1.06-dunkel)*S
    z[...,:3]=np.clip(z[...,:3]*k[...,None]*(1+F)+np.array((10,6,22))*(1-S[...,None])*.55,0,255).astype(np.uint8); return z
def felsdecke(H,B,f,seed=4,g=17):
    """Felsbrocken von oben: unregelmaessige Zellen, jede plastisch schattiert"""
    r=np.random.default_rng(seed); P=np.array([((i+.5+(j%2)*.5+r.uniform(-.32,.32))*g,(j+.5+r.uniform(-.32,.32))*g*.8) for j in range(-1,int(H/(g*.8))+2) for i in range(-2,B//g+2)])
    Y,X=np.mgrid[0:H,0:B]; k=rausch(B,H,6,seed+1)*4; q=cKDTree(P).query(np.stack([(X+k).ravel(),(Y+k.T[:H,:B].T if False else Y+k).ravel()],1),k=2); d1,d2=[a.reshape(H,B) for a in q[0].T]; i=q[1][:,0].reshape(H,B)
    l=((P[i,0]-X)*.55+(P[i,1]-Y)*.85)/g*1.3+(rausch(B,H,4,seed+2)-.5)*.7; z=np.zeros((H,B,3),np.uint8); z[:]=f[2]; z[l>.34]=mix(f[1],f[2],.45); z[l>.62]=f[1]; z[l<-.42]=mix(f[2],f[3],.55); z[(d2-d1)<1.7]=f[3]; return z
def hoehle(hauptfigur=None,dunkel=True,ebenen=False):
    o=ORTE['mooshain_hoehle']; rows=o['rows']; th=HOEHLE; f=th['boden']; H,B=18*T,22*T; z=np.zeros((H,B,4),np.uint8); z[...,3]=255; Y,X=np.mgrid[0:H,0:B]
    n=rausch(B,H,18,4)*.6+rausch(B,H,6,5)*.4; z[...,:3]=f[1]; z[n>.60,:3]=mix(f[0],f[1],.45); z[n<.40,:3]=f[2]; r=np.random.default_rng(3)
    for _ in range(460):                                        # Kiesel und Risse im Boden
        x,y=int(r.integers(2,B-5)),int(r.integers(2,H-4)); q=r.random()
        if q<.5: z[y,x:x+2,:3]=f[3]
        elif q<.8: z[y,x:x+3,:3]=f[0]; z[y+1,x:x+3,:3]=f[3]
        else: z[y,x+1:x+3,:3]=th['fels'][0]; z[y+1,x:x+4,:3]=th['fels'][1]; z[y+2,x:x+4,:3]=f[3]
    w=np.zeros((H,B),bool)
    for y in range(18):
        for x in range(22): w[y*T:(y+1)*T,x*T:(x+1)*T]=rows[y][x]=='B'
    k=rausch(B,H,9,21)*.7+rausch(B,H,4,22)*.3; d=distance_transform_edt(~w); w2=w|(d<np.clip((k-.36)*17,0,6.5)); w2[16*T:,10*T-1:11*T+1]=False      # Felsrand ragt unregelmaessig ins Feld
    w2=~binary_opening(~w2,iterations=2,border_value=1); lb,na=label(~w2); gr=np.bincount(lb.ravel()); w2|=(lb>0)&(gr[lb]<600)      # winzige Taschen schliessen
    lb,na=label(w2); echt=np.unique(lb[w]); w2&=np.isin(lb,echt); w2|=w
    schein=(~w2)&(np.roll(w2,3,1)|np.roll(w2,3,0)); z[schein,:3]=(z[schein,:3]*.72).astype(np.uint8)
    dk=felsdecke(H,B,th['oben']); z[w2,:3]=dk[w2]; di=distance_transform_edt(w2); m=w2&(di<=4.5); z[m,:3]=mix(th['oben'][0],th['oben'][1],.5); z[w2&(di<=2.6),:3]=th['oben'][0]; z[w2&(di<=1.01),:3]=DK
    m=np.zeros_like(w); m[16*T:,10*T:11*T]=True; z[m&~w2&(Y<17*T),:3]=mix(f[0],(255,246,210),.35)
    O=[]; Q=[]
    for y in range(18):                                         # Felswaende, die man von vorn sieht
        x=0
        while x<22:
            if rows[y][x]=='B' and frei(rows,x,y+1):
                a=x
                while x<22 and rows[y][x]=='B' and frei(rows,x,y+1): x+=1
                nn=x-a; W=nn*T; b=Bild(W,HOCHW+3); felsfront(b,W,th['front'],a*3+y); u=(rausch(W+2,2,6,a+y)[0]*7).astype(int)
                for i in range(W):                              # Ober- und Unterkante uneben
                    o_=6+int(rausch(W+2,2,5,a*5+y)[1,i]*5)
                    for j in range(o_): b.p(i,j,th['oben'][0] if j>=o_-2 else mix(th['oben'][0],th['oben'][1],.5) if j>=o_-4 else tuple(int(v) for v in dk[(y+1)*T-HOCHW+j,a*T+i]))
                    b.p(i,o_,DK); b.p(i,o_+1,mix(th['front'][3],DK,.4))
                    for j in range(28,29+u[i]//2): b.p(i,j,th['front'][3])
                    b.p(i,29+u[i]//2,DK)
                if (a,y)==(9,3): malerei(b,34,13); kristall(b,8,20,0); kristall(b,W-22,20,1); Q.append((a*T+12,4*T-4,34,.62,'#9fe8ff')); Q.append((x*T-18,4*T-4,34,.62,'#dcb0ff'))
                elif nn>=2: c=(a+y)%2; kx=W//2-4+((a*7)%9)-4; kristall(b,kx,20,c); Q.append((a*T+kx+4,(y+1)*T-4,36,.64,('#9fe8ff','#dcb0ff')[c]))
                for s_ in (0,1):                                # Enden uneben, damit die Wand in den Fels uebergeht
                    if (a==0 if s_==0 else x==22) or frei(rows,a-1 if s_==0 else x,y): continue
                    for j in range(o_+1,29):
                        e=int(rausch(4,HOCHW+2,6,a*11+y+s_)[j,1]*6)
                        for q in range(e): b.a[j,q if s_==0 else W-1-q]=0
                        b.p(e if s_==0 else W-1-e,j,DK)
                O.append([(y+1)*T-8,b.a,a*T,(y+1)*T-HOCHW,0,0]); continue
            x+=1
    for y,r_ in enumerate(rows):
        for x,c in enumerate(r_):
            if c=='O': b=fels({**MOOS,'fels':th['fels']},x+y,moos=False); O.append([(y+1)*T-2,b,x*T-2,(y+1)*T-b.shape[0]-1,11,4])
    O.append([12*T-3,heilkraut(),18*T+3,12*T-19,5,2]); O.append([7*T-1,laterne(),12*T+13,6*T-5,0,0]); O.append([8*T-1,karten_haufen(),13*T+1,7*T-5,0,0])   # beides liegt auf Felsen, dort laeuft niemand
    if not ebenen: b,m=figurbild('Forscher Elias'); O.append([6*T-.5,b,12*T+11-m,6*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    for x,y,s in ((4,8,0),(4,15,1),(16,12,0),(9,5,1),(17,13,1),(11,15,0),(4,12,1),(15,5,0)): O.append([(y+1)*T-5,pilze(s),x*T+(3 if s else 8),(y+1)*T-14,0,0])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,14)+1,int(u)-2,rx,ry,.72)
    z[17*T:18*T,10*T:11*T,:3]=hx('#fff6d6')
    for u,b,x,y,rx,ry in O if not ebenen else (): auf(z,b,x,y)
    Q+=[(12*T+19,6*T+4,122,1,'#ffd98a'),(10*T+11,17*T+10,98,1,'#fff6d6'),(18*T+11,11*T+14,58,.85,'#b8ff9a')]
    if ebenen: return z,O,Q
    if hauptfigur: Q.append((hauptfigur[1]*T+11,hauptfigur[2]*T+8,86,.92,'#fff0d8'))
    return licht(z,Q) if dunkel else z
def pilze(s):
    b=Bild(13,11); Z=['....aab......','...aabbb.....','...abbbbaab..','....www.abbb.','....wv...ww..','....wv...wv..','....wv...wv..'] if s else ['.......aab...','......aabbb..','..aab.abbbb..','..bbb..www...','...w...wv....','...wv..wv....','...wv..wv....']
    b.raster(0,2,Z,{'a':hx('#b8f0ff'),'b':hx('#5fb8d8'),'w':hx('#efe6dc'),'v':hx('#b8a8a4')}); b.kontur(DK); return b.a
def karten_haufen():
    """Kartenblaetter und Buecher des Forschers"""
    b=Bild(19,13); b.r(1,6,12,4,hx('#a8573f')); b.r(1,6,12,1,hx('#c97a58')); b.r(2,9,11,1,hx('#fbf4e2')); b.r(2,3,11,3,hx('#4f7fb8')); b.r(2,3,11,1,hx('#8fb8dc')); b.r(3,5,10,1,hx('#fbf4e2')); b.raster(9,6,['CCCCCCCC.','CdCCdCCc.','CCddCCCc.','CCCCCdCc.','cccccccc.'],{'C':hx('#fbf4e2'),'c':hx('#d8c8ac'),'d':hx('#a9764c')}); b.kontur(DK); return b.a
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['h']: z=hoehle(hauptfigur=(haupt('m','r',muetze=True),9,8,14))
    else: z=mooshalle(hauptfigur=(haupt('m','r',muetze=True),10,12,14),bloecke=[(8,7),(15,12),(4,8)])
    Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
