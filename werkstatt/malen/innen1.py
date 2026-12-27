"""Fluesterwald von innen: die Waldhalle im hohlen Riesenbaum und die Verlassene Schreiberei"""
from innen import *
from waldbau import *
from karte import FURT_NEU,furt_vorschlag
HOLZHALLE=dict(oben=f4('#5d9a78','#3f7a60','#2a5a4a','#1a3c36'),boden=f4('#dcb78c','#c89e74','#ab825e','#855f48'),front=RINDE)
def jahresringe(H,B,cx,cy,f,seed=3):
    """Boden als Schnitt durch einen Riesenstamm. Die Ringe laufen auf (cx,cy) zu"""
    Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,46,seed)*1.0+rausch(B,H,17,seed+1)*.35; d=np.hypot(X-cx,(Y-cy)*1.06)+n*15; z=np.zeros((H,B,3),np.uint8); g=rausch(B,H,30,seed+2); z[:]=f[1]; z[g>.62]=mix(f[0],f[1],.45); z[g<.34]=mix(f[1],f[2],.45)
    r=np.random.default_rng(seed); e=0; R=[]
    while e<720: e+=r.uniform(6.5,12.5); R.append(e)
    k=np.searchsorted(R,d); dd=np.array([0]+R+[9999])[k+1-0]-d; t=np.array([r.integers(0,3) for _ in range(len(R)+2)])[k]; z[(dd<1.05)]=f[2]; z[(dd<1.05)&(t==0)]=mix(f[2],f[3],.55); z[(dd>=1.05)&(dd<2.0)]=np.where((g[(dd>=1.05)&(dd<2.0)]>.5)[:,None],np.array(f[0]),np.array(mix(f[0],f[1],.5)))
    kern=d<104+rausch(B,H,9,seed+7)*10; z[kern]=(z[kern]*np.array((.93,.84,.76))).astype(np.uint8)   # dunkles Kernholz um die Mitte
    for q_ in range(22):                                        # Trockenrisse strahlen nach aussen
        a=r.uniform(0,2*np.pi) if q_>8 else q_*.70+.25; s=r.uniform(60,330) if q_>8 else 17; L=r.uniform(20,56) if q_>8 else r.uniform(34,74)
        for i in np.arange(0,L,.7):
            x,y=cx+np.cos(a)*(s+i)+np.sin(i*.35)*1.2,cy+np.sin(a)*(s+i); 
            if 0<=int(y)<H-1 and 0<=int(x)<B-1: z[int(y),int(x)]=f[3]; z[int(y)+1,int(x)]=mix(f[0],f[1],.4) if i>3 else f[3]
    return z
LAUBBALLEN=[['..aaa...','.aabbb..','aabbbbb.','abbbbbcd','.bbbbccd','..bcccd.','...ddd..'],['..aab..','.abbbb.','abbbbbc','abbbccd','.bcccd.','..ddd..'],['.aabb..','abbbbb.','abbbbcd','.bbcccd','..cddd.']]
def laubdecke(H,B,f,seed=4,**_):
    """dichtes Blaetterdach von oben: viele kleine Ballen, jeder von links oben beleuchtet"""
    r=np.random.default_rng(seed); z=np.zeros((H,B,3),np.uint8); z[:]=f[3]; n=rausch(B+16,H+16,22,seed+1); F=[f,[mix(f[0],f[1],.6),mix(f[1],f[2],.45),mix(f[2],f[3],.35),f[3]],[f[1],f[2],mix(f[2],f[3],.6),f[3]]]
    P=[(y+int(r.integers(-1,2)),x+int(r.integers(-1,2))) for j,y in enumerate(range(-6,H+4,4)) for x in range(-6-(j%2)*3,B+4,6)]
    for y,x in sorted(P):
        q=n[min(H+15,max(0,y+6)),min(B+15,max(0,x+6))]+r.uniform(-.13,.13); c=F[0 if q>.60 else 1 if q>.38 else 2]
        for j,l in enumerate(LAUBBALLEN[int(r.integers(3))]):
            for i,k in enumerate(l):
                if k!='.' and 0<=y+j<H and 0<=x+i<B: z[y+j,x+i]=c['abcd'.index(k)]
    return z
def palisade(b,W,th,seed,kr=None):
    """Wand aus zusammengewachsenen Staemmen, oben Laub"""
    r=np.random.default_rng(seed); f=th['front']; x=0; k=rausch(W+2,34,3,seed)
    while x<W:
        w=int(r.integers(6,11)); 
        for i in range(w):
            if x+i>=W: break
            q=i/(w-1); t=0 if q<.20 else 1 if q<.62 else 2 if q<.88 else 3
            for y in range(6,29): b.p(x+i,y,f[min(3,t+(1 if k[y,x+i]>.74 else 0))])
        if r.random()<.35 and w>7:
            y=int(r.integers(13,21)); b.r(x+2,y,4,3,f[3]); b.r(x+3,y,2,1,f[2])
        x+=w
    b.r(0,27,W,2,mix(f[3],(20,16,40),.45))
    g=th['oben']; n=rausch(W+2,2,4,seed+5)[0]; n2=rausch(W+2,14,3,seed+6)
    for i in range(W):                                          # Laub haengt ueber die Kante
        e=int(6+n[i]*8)
        for y in range(e): b.p(i,y,tuple(int(v) for v in kr[y,i]) if kr is not None and y<e-3 else g[0] if n2[y,i]>.52 and y<e-1 else g[1] if n2[y,i]>.30 and y<e-1 else g[2])
        b.p(i,e,g[3]); 
        if n[i]>.80: b.p(i,e+1,g[2]); b.p(i,e+2,g[3])
def astlampe(b,x,y):
    """Astloch, in dem eine Kerze brennt"""
    Y,X=np.mgrid[0:b.h,0:b.w]; q=np.hypot((X-x)*1.05,(Y-y)*.88); b.a[q<=5.4]=(*DK,255); b.a[q<=4.3]=(*LICHT[2],255); b.a[q<=3.1]=(*LICHT[1],255); b.r(x-1,y,2,4,LICHT[0])
def gewachsen(rows,th,zg,rand=5.,seed=21,ausgang=None,fronten=None,decke=12):
    """Raum mit gewachsenen statt gemauerten Waenden. zg: fertiger Boden. Rueckgabe Boden und Wandstuecke"""
    H,B=zg.shape[:2]; z=np.zeros((H,B,4),np.uint8); z[...,:3]=zg; z[...,3]=255; w=np.kron(np.array([[c=='B' for c in r] for r in rows]),np.ones((T,T)))>0; k=rausch(B,H,8,seed)*.6+rausch(B,H,4,seed+1)*.4; d=distance_transform_edt(~w); w2=w|(d<np.clip((k-.34)*rand*2.6,0,rand))
    if ausgang: a,e,c,f_=ausgang; w2[a:e,c:f_]=False
    w2=~binary_opening(~w2,iterations=1,border_value=1); lb,_=label(w2); w2=np.isin(lb,np.unique(lb[w]))&w2; w2|=w
    s=(~w2)&(np.roll(w2,4,1)|np.roll(w2,4,0)|np.roll(w2,2,0)); z[s,:3]=(z[s,:3]*.74).astype(np.uint8); o=th['oben']; dk=laubdecke(H,B,o,seed+2); z[w2,:3]=dk[w2]; di=distance_transform_edt(w2); n=rausch(B,H,3,seed+9); m=w2&(di<=3.4)&(n>.35); z[m,:3]=o[1]; z[w2&(di<=2.2)&(n>.30),:3]=o[0]; z[w2&(di<=1.01),:3]=DK; O=[]
    for y in range(len(rows)):
        x=0
        while x<len(rows[0]):
            if rows[y][x]=='B' and frei(rows,x,y+1):
                a=x
                while x<len(rows[0]) and rows[y][x]=='B' and frei(rows,x,y+1): x+=1
                b=Bild((x-a)*T,HOCHW); palisade(b,b.w,th,a*7+y*3,np.pad(dk,((HOCHW,0),(0,0),(0,0)),mode='edge')[(y+1)*T:(y+1)*T+HOCHW,a*T:x*T]); 
                if fronten: fronten(b,a,y,x-a)
                O.append([(y+1)*T-6,b.a,a*T,(y+1)*T-HOCHW,0,0]); continue
            x+=1
    return z,O
def waldhalle_innen(hauptfigur=None,leute_an=True,ebenen=False):
    o=ORTE['halle1']; rows=o['rows']; th=HOLZHALLE; H,B=18*T,22*T; zg=jahresringe(H,B,10*T+14,2*T+14,th['boden']); r=np.random.default_rng(5); moos=[hx(c) for c in ('#8fbf72','#5f9a5f','#3f7550')]
    n=rausch(B,H,7,61); wand=np.kron(np.array([[c=='B' for c in q] for q in rows]),np.ones((T,T))); nah=gaussian_filter(wand,7); m=(n>.93-nah*.42); zg[m]=moos[1]; zg[m&(n>.82)]=moos[0]; zg[m&~np.roll(m,-1,0)]=moos[2]
    for _ in range(330):                                        # Laub sammelt sich an den Waenden
        x,y=int(r.integers(23,B-25)),int(r.integers(23,H-24))
        if r.random()>.10+nah[y,x]*1.5: continue
        c=LAUB[int(r.integers(5))]; zg[y,x:x+2]=c; zg[y+1,x+1]=mix(c,(40,20,20),.35)
    def fronten(b,x,y,k):
        W_=b.w
        if y==10:                                               # Stirnwand der Vorhalle, spiegelbildlich um die Mitte zwischen den Tuerfeldern
            m=11*T-x*T; b.r(m-14,8,28,20,DK); b.r(m-13,9,26,18,hx('#1f5a48')); b.r(m-13,9,26,1,GOLD[0]); b.r(m-13,26,26,1,GOLD[1]); b.r(m-13,9,1,18,GOLD[0]); b.r(m+12,9,1,18,GOLD[1]); b.raster(m-8,12,['.G.....G.....G.','.GG...GGG...GG.','.GGG.GGGGG.GGg.','.GGGGGGGGGGGgg.','.GGRGGGbGGGRgg.','.GGGGGGGGGGGgg.','.ggggggggggggg.'],{'G':GOLD[0],'g':GOLD[1],'R':hx('#e0495f'),'b':hx('#7fc4e0')}); b.raster(m-3,21,['..G...','.GgG..','GGgGG.','.GgG..'],{'G':hx('#a8d86a'),'g':hx('#5f9a4a')})
            for q in (38,88,138): astlampe(b,m-q,17); astlampe(b,m+q-1,17)
            for q in (62,113): 
                for s in (-1,1): leuchtpilz(b,m+s*q-3,20,0 if q==62 else 1); windspiel(b,m+s*(q+13)-4,9,3,q)
        elif y==0:
            for q in range(20,W_-10,46): astlampe(b,q,17); leuchtpilz(b,q+20,20,q//46)
        elif k>=3: astlampe(b,W_//2,17); leuchtpilz(b,8,20,x+y); 
        elif k==2: leuchtpilz(b,W_//2-3,20,x+y)
    LA=[]; echt=globals()['astlampe']
    def astlampe(b,x,y): LA.append((ab[0]*T+x,(ab[1]+1)*T+3)); echt(b,x,y)
    ab=[0,0]
    def fr(b,x,y,k): ab[:]=[x,y]; fronten(b,x,y,k)
    z,O=gewachsen(rows,th,zg,ausgang=(16*T,H,10*T-3,12*T+3),fronten=fr)
    for x,y in LA: lichtschein(z,x,y,21,s=.24)
    z[16*T+1:17*T,10*T+2:12*T-2,:3]=hx('#4a5a3a'); z[16*T+3:17*T-1,10*T+4:12*T-4,:3]=hx('#6f8a4a')
    for y in range(16*T+4,17*T-2,3): z[y,10*T+5:12*T-5,:3]=hx('#5a7340')
    pfeil(z,11*T,17*T-7,'s'); z[17*T:18*T,10*T:12*T,:3]=hx('#fff6d6'); 
    for a,e in ((10*T-4,10*T),(12*T,12*T+4)): z[17*T:18*T,a:e,:3]=RINDE[1]; z[17*T:18*T,a,:3]=DK; z[17*T:18*T,e-1,:3]=DK
    for y in range(17*T,17*T): pass
    if ebenen: return z,O
    if leute_an:
        for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,14)+1,int(u)-2,rx,ry,.72)
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
# ============================ Verlassene Schreiberei ============================
MAUER=C('#c9c6b4','#a5a294','#7d7b74','#565458'); DIELE=C('#a08a72','#86715c','#6a584a','#483a36'); RUSS=C('#5a5260','#3f3946','#2b2733','#1d1a24')
BUECHER=[C(a,b) for a,b in (('#9a5a52','#6e3c3c'),('#5f7f8a','#40596a'),('#8a8a52','#62633a'),('#7a6290','#54446a'),('#a8895a','#7a6040'),('#5f8a6a','#42644e'))]
def buchreihe(b,x,y,w,seed,luecke=.30,russ=False):
    """eine Regalreihe, manche Buecher fehlen, manche lehnen schief"""
    r=np.random.default_rng(seed); i=x
    while i<x+w-1:
        d=int(r.integers(2,4)); h=int(r.integers(5,8))
        if r.random()>luecke:
            c=RUSS[1:3] if russ else BUECHER[int(r.integers(6))]; b.r(i,y+8-h,min(d,x+w-i),h,c[0]); b.r(i+d-1 if i+d-1<x+w else x+w-1,y+8-h,1,h,c[1])
            if h>5 and not russ: b.r(i,y+8-h+2,min(d-1,x+w-i),1,hx('#d9c48a'))
        i+=d
def regal(w=30,h=34,seed=1,art='moder'):
    """hohes Regal. moder: Pilze und Moos, brand: verkohlt mit Glut"""
    b=Bild(w,h); F=RUSS if art=='brand' else HOLZ+[HOLZ[2]]; b.r(1,1,w-2,h-2,F[2]); b.r(2,2,w-4,h-4,mix(F[2],(20,16,30),.45))
    for i,y in enumerate(range(3,h-9,10)): buchreihe(b,3,y,w-6,seed+i,.34 if art=='moder' else .55,art=='brand'); b.r(2,y+8,w-4,2,F[0] if art!='brand' else F[0]); b.r(2,y+9,w-4,1,F[1])
    b.r(1,1,2,h-2,F[0]); b.r(w-3,1,2,h-2,F[1]); b.r(1,1,w-2,2,F[0]); r=np.random.default_rng(seed+9)
    if art=='moder':
        n=rausch(w,h,4,seed+4); g=WALD['baum']; m=(b.a[...,3]>0)&(n>.70); b.a[m]=(*g[2],255); b.a[m&(n>.80)]=(*g[3],255)
        for x,y,s in ((3,h-9,0),(w-10,h-8,1),(w//2-2,-1,0)): leuchtpilz(b,x,max(0,y),s)
    else:
        for i in range(5): b.a[:int(r.integers(2,9)),int(i*w/5):int((i+1)*w/5)]=0 if i%2 else b.a[:int(r.integers(2,9)),int(i*w/5):int((i+1)*w/5)].max()*0
        for _ in range(9): x,y=int(r.integers(3,w-3)),int(r.integers(h//2,h-3)); b.p(x,y,hx('#ff9a3c')); b.p(x+1,y,hx('#d8502a'))
    b.kontur(DK); return b.a
def truemmerregal():
    """eingestuerztes Regal, obenauf die Karte mit den markierten Orten"""
    b=Bild(44,30)
    for i in range(34): 
        y=22-int(i*.34); b.r(4+i,y-7,1,8,HOLZ[1] if i%9 else HOLZ[2]); b.p(4+i,y-7,HOLZ[0]); b.p(4+i,y,HOLZ[2])
    for i in range(5): c=BUECHER[i]; b.r(6+i*7,21+(i%2),6,3,c[0]); b.r(6+i*7,23+(i%2),6,1,c[1])
    for i in range(24): b.r(16+i,24-int(i*.12),1,3,HOLZ[0] if i%7 else HOLZ[2])
    b.r(12,5,20,13,DK); b.r(13,6,18,11,C('#ecdcb4')[0]); b.r(13,15,18,2,C('#c9b286')[0]); b.r(27,6,4,3,C('#c9b286')[0])
    for x,y in ((15,8),(17,9),(19,8),(20,10),(22,11),(24,10),(25,13),(17,13),(15,12)): b.p(x,y,hx('#8a9a6a'))
    for x,y in ((16,10),(23,8),(20,14),(28,12)):                # Auge im Kreis
        for dx,dy in ((-1,0),(1,0),(0,-1),(0,1)): b.p(x+dx,y+dy,hx('#b8443f'))
        b.p(x,y,hx('#3a2030'))
    b.kontur(DK); return b.a
def pult():
    b=Bild(24,28); b.r(9,12,5,13,HOLZ[1]); b.r(9,12,2,13,HOLZ[0]); b.r(5,24,14,3,HOLZ[2]); 
    for i in range(18): y=11-int(i*.28); b.r(3+i,y,1,4,HOLZ[0] if i<6 else HOLZ[1])
    b.r(5,5,7,5,PAPIER[0]); b.r(12,3,7,5,PAPIER[1]); b.r(6,7,5,1,PAPIER[2]); b.r(13,5,5,1,PAPIER[2]); b.r(20,0,2,5,PAPIER[0]); b.p(20,5,PAPIER[2]); b.kontur(DK); return b.a
def schreibtisch():
    b=Bild(30,24); b.r(2,9,26,4,HOLZ[0]); b.r(2,12,26,2,HOLZ[2]); b.r(3,14,4,8,HOLZ[1]); b.r(23,14,4,8,HOLZ[2]); b.r(7,14,16,4,HOLZ[2]); b.r(5,6,9,4,PAPIER[0]); b.r(6,7,6,1,PAPIER[2]); b.r(11,8,2,1,PAPIER[2]); b.r(17,5,5,5,hx('#3a3650')); b.r(18,4,3,1,hx('#5a5472')); b.r(20,0,2,5,PAPIER[0]); b.r(24,4,3,6,PAPIER[1]); b.r(24,3,1,1,DK); b.r(24,9,4,1,GOLD[1]); b.kontur(DK); return b.a
def buecherberg(seed=0,russ=False):
    b=Bild(26,20); r=np.random.default_rng(seed); 
    for i,(x,y,w) in enumerate(((3,15,11),(13,15,11),(2,11,10),(12,11,12),(6,7,12),(9,3,9))): c=RUSS[0:2] if russ else BUECHER[(i+seed)%6]; b.r(x,y,w,4,c[0]); b.r(x,y+3,w,1,c[1]); b.r(x+w-3 if i%2 else x,y+1,3,2,PAPIER[1] if not russ else RUSS[2])
    b.kontur(DK); return b.a
def balkenrest(seed=0):
    """umgestuerzter Balken mit Bruchstuecken"""
    b=Bild(28,18); 
    for i in range(24): y=11-int(i*.25); b.r(2+i,y-3,1,6,RUSS[1] if i<9 else HOLZ[1]); b.p(2+i,y-3,RUSS[0] if i<9 else HOLZ[0]); b.p(2+i,y+2,RUSS[2] if i<9 else HOLZ[2])
    b.r(3,12,7,4,MAUER[1]); b.r(3,12,7,1,MAUER[0]); b.r(13,13,9,3,MAUER[2]); b.r(13,13,9,1,MAUER[1]); b.kontur(DK); return b.a
def rolle():
    b=Bild(14,12); b.r(2,4,10,5,PAPIER[0]); b.r(2,8,10,1,PAPIER[2]); b.r(1,3,2,7,PAPIER[1]); b.r(11,3,2,7,PAPIER[1]); b.r(6,3,2,7,hx('#5f9a4a')); b.p(6,3,hx('#a8d86a')); b.kontur(DK); return b.a
def blattchen(z,x,y,art):
    """einzelne Seite am Boden, auf manchen steht immer dasselbe Auge"""
    P_=[['.wwww.','wwwwwv','wddwwv','wwwwwv','.vvvv.'],['wwwww.','wwddwv','wdeedv','wwddwv','.vvvv.'],['..www.','.wwwwv','wwddwv','wwwwv.','.vvv..']][art]
    for j,l in enumerate(P_):
        for i,c in enumerate(l):
            if c!='.': z[y+j,x+i,:3]={'w':PAPIER[0],'v':PAPIER[2],'d':hx('#8a7f8f'),'e':hx('#a83a44')}[c]
def ruinenwand(b,W,seed,brand=(),fenster=()):
    """Mauer mit Putzresten, ausgebrochener Oberkante, leeren Regalnischen und Efeu"""
    r=np.random.default_rng(seed); mauerstein(b,0,6,W,22,MAUER,seed); n=rausch(W+2,30,9,seed+1); ob=(rausch(W+2,2,9,seed+2)[0]*11).astype(int)
    for i in range(W):
        for j in range(8,28):
            if n[j,i]>.66: b.p(i,j,hx('#d9d0b8') if n[j,i]>.72 else hx('#bfb49a'))
        b.a[:max(0,ob[i]-1),i]=0; k=max(0,ob[i]-1); b.p(i,k,MAUER[0]); b.p(i,k+1,MAUER[0]); b.p(i,k+2,MAUER[2])
    x=8+int(r.integers(0,8))
    while x+22<W:
        a=int(r.integers(0,10))
        if any(abs(x+10-f)<20 for f in fenster): x+=12; continue
        if a<7: b.r(x,10,20,17,DK); b.r(x+1,11,18,15,mix(HOLZ[2],(20,16,30),.35)); buchreihe(b,x+2,10,16,seed+x,.42,x in brand); b.r(x+1,18,18,1,HOLZ[0]); buchreihe(b,x+2,18,16,seed+x+1,.55,x in brand)
        x+=int(r.integers(24,40))
    for f in fenster:
        b.r(f-7,8,15,16,DK); b.r(f-6,9,13,14,hx('#cfe8d8')); b.r(f-6,9,13,5,hx('#f2fae0')); b.r(f,9,1,14,MAUER[3]); b.r(f-6,15,13,1,MAUER[3])
        for dx,dy in ((-6,9),(-5,9),(-6,10),(5,20),(6,19),(6,20),(4,21),(5,21),(6,21)): b.p(f+dx,dy,DK)
    b.r(0,27,W,2,mix(MAUER[3],(20,16,40),.5)); g=WALD['baum']; e=rausch(W+2,2,6,seed+6)[1]
    for i in range(W):                                          # Efeu
        if e[i]>.58:
            for j in range(max(0,ob[i]-1),int(ob[i]+(e[i]-.5)*46)):
                if j<28 and r.random()<.86: b.p(i,j,g[3] if (i+j)%5==0 else g[2] if (i*3+j)%4 else g[1])
def schreiberei(hauptfigur=None,ebenen=False,dunkel=True):
    o=ORTE['fluesterwald_schreiberei']; rows=o['rows']; H,B=18*T,22*T; innen=lambda x,y: 0<=y<18 and 0<=x<22 and rows[y][x] in '.OD'
    R=[''.join('.' if innen(x,y) else 'B' if any(innen(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1)) else 'T' for x in range(22)) for y in range(18)]
    z,_,_=boden(['.'*22]*18,WALD,seed=5); waldboden(z,R,np.zeros((H,B),bool),np.zeros((H,B),bool),seed=8,licht=0); r=np.random.default_rng(12); Y,X=np.mgrid[0:H,0:B]
    fl=np.kron(np.array([[c!='T' for c in q] for q in R]),np.ones((T,T)))>0; n=rausch(B,H,13,31)*.7+rausch(B,H,4,32)*.3; loch_=n>.70; D=np.zeros((H,B,3),np.uint8)
    for k,y in enumerate(range(0,H,7)):                         # Dielenboden
        x=-int(r.integers(0,30))
        while x<B:
            L=int(r.integers(26,58)); a,e=max(0,x),min(B,x+L-1); t_=r.random(); c=DIELE[1] if t_<.55 else mix(DIELE[1],DIELE[0],.6) if t_<.8 else DIELE[2]
            if e>a: D[y:y+7,a:e]=c; D[y,a:e]=mix(c,DIELE[0],.55); D[min(H-1,y+6),a:e]=DIELE[3]; D[y:y+7,max(a,e-1)]=DIELE[3]; 
            for i in (a+3,e-4):
                if a<i<e and y+3<H: D[y+3,i]=DIELE[3]
            x+=L
    m=fl&~loch_; z[m,:3]=D[m]; rand=fl&loch_&np.roll(m,1,0); z[rand,:3]=DIELE[3]; q=fl&loch_&(n>.70)&(n<.735); z[q,:3]=mix(WALD['weg'][3],(30,20,30),.25)
    ru=np.hypot((X-8.0*T)/4.2,(Y-5.2*T)/2.6)/T+(n-.5)*.9; k=fl&(ru<1); z[k,:3]=(z[k,:3]*.52+np.array(RUSS[1])*.30).astype(np.uint8); k=fl&(ru<.62)&(rausch(B,H,3,44)>.55); z[k,:3]=RUSS[2]
    moos_=[hx(c) for c in ('#8fbf72','#6aa463','#47805a','#2f5f4c')]; q=rausch(B,H,8,51); mo=fl&(q+gaussian_filter((~fl).astype(float),9)*.55>.80)&~loch_&(ru>1.05); k=rausch(B,H,2,52)
    z[mo,:3]=moos_[1]; z[mo&(k>.60),:3]=moos_[0]; z[mo&(k<.34),:3]=moos_[2]; u=mo&~np.roll(mo,-1,0); z[u,:3]=moos_[3]; u=mo&~np.roll(mo,1,0); z[u,:3]=moos_[0]
    frei_=[(x,y) for y in range(18) for x in range(22) if rows[y][x]=='.']; sperr={(9,12),(14,8),(7,5),(15,9)}
    for i in range(34):
        x,y=frei_[int(r.integers(len(frei_)))]; 
        if (x,y) in sperr or (x<10 and y<7): continue
        blattchen(z,x*T+int(r.integers(1,15)),y*T+int(r.integers(1,16)),i%3)
    lt=np.kron(np.array([[c=='B' for c in q] for q in R]),np.ones((T,T)))>0; s=(~lt)&fl&(np.roll(lt,4,1)|np.roll(lt,5,0)); z[s,:3]=(z[s,:3]*.70).astype(np.uint8); O=[]
    for y in range(18):                                         # Mauerkronen und Mauern
        x=0
        while x<22:
            if R[y][x]=='B' and not(y+1<18 and R[y+1][x]=='.'):
                p=z[y*T:(y+1)*T,x*T:(x+1)*T]; b=Bild(T,T); mauerstein(b,0,0,T,T,[mix(c,DK,.10) for c in MAUER],x*7+y); p[:,:,:3]=b.a[...,:3]; nn=n[y*T:(y+1)*T,x*T:(x+1)*T]; p[nn>.56,:3]=WALD['baum'][2]; p[nn>.64,:3]=WALD['baum'][3]
                for dx,dy,sl in ((1,0,np.s_[:,-1]),(-1,0,np.s_[:,0]),(0,-1,np.s_[0,:]),(0,1,np.s_[-1,:])):
                    if y+dy<18 and 0<=x+dx<22 and R[y+dy][x+dx]!='B': p[sl+(slice(0,3),)]=DK
                x+=1; continue
            if R[y][x]=='B':
                a=x
                while x<22 and R[y][x]=='B' and y+1<18 and R[y+1][x]=='.': x+=1
                W_=(x-a)*T; b=Bild(W_,HOCHW); ruinenwand(b,W_,a*5+y*3,fenster={(5,2):(76,),(12,4):(33,99),(14,4):(33,)}.get((a,y),(W_-26,) if W_>60 and y>6 else ())); O.append([(y+1)*T-4,b.a,a*T,(y+1)*T-HOCHW,0,0]); continue
            x+=1
    G={(6,4):balkenrest(1),(9,4):buecherberg(2,True),(8,6):balkenrest(2),(10,6):buecherberg(1),(15,7):buecherberg(3),(16,7):balkenrest(3),(12,9):schreibtisch(),(16,9):saeule(1),(9,10):pult(),(12,10):buecherberg(4),(7,11):regal(24,32,5),(13,13):buecherberg(5)}
    for (x,y),b in G.items(): O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,10,4])
    for (x,y),b in {(9,12):regal(30,36,2),(14,8):truemmerregal(),(7,5):regal(30,36,3,'brand')}.items(): O.append([(y+1)*T-1.5,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,12,4])
    O.append([10*T-3,rolle(),15*T+4,10*T-14,5,2]); st=WALD
    for y in range(18):                                         # der Wald ringsum
        for x in range(22):
            if R[y][x]=='T': k=(x*7+y*13)%11; rand_=y>0 and R[y-1][x]!='T'; b=altbaum(st,k%6,flach=rand_) if k in(3,8) else tanne(st,k%6,hoch=not rand_); O.append([(y+1)*T,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]+2,13,5])
    z[16*T:17*T,11*T+1:12*T-1,:3]=hx('#5a4a40'); z[16*T+2:17*T-2,11*T+3:12*T-3,:3]=hx('#8a7a5a'); pfeil(z,11*T+11,17*T-8,'s')
    z[17*T:18*T,11*T-2:12*T+2,:3]=WALD['weg'][1]
    Q=[(11*T+11,16*T,104,1,'#fff6d6'),(8*T+18,3*T+10,84,.95,'#e8ffd8'),(14*T+6,5*T+14,80,.90,'#e8ffd8'),(15*T+11,9*T+12,54,.95,'#d8ff9a'),(9*T+11,12*T+10,46,.80,'#9fe8ff'),(7*T+6,5*T+14,40,.72,'#ffb06a'),(17*T,5*T+10,54,.8,'#e8ffd8'),(12*T+20,9*T+8,44,.75,'#ffd98a')]
    if not ebenen and hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.74)
    if ebenen: return z,O,Q
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    if hauptfigur: Q.append((hauptfigur[1]*T+11,hauptfigur[2]*T+8,92,.92,'#fff0d8'))
    return licht(z,Q,dunkel=.52) if dunkel else z
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['s']: z=schreiberei(hauptfigur=(haupt('m','r',muetze=True),11,13,14))
    elif sys.argv[1:]==['sh']: z=schreiberei(hauptfigur=(haupt('m','r',muetze=True),11,13,14),dunkel=False)
    else: z=waldhalle_innen(hauptfigur=(haupt('m','r',muetze=True),10,13,14))
    Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
