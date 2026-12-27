"""Felsenpass: die Felsenhalle von innen (Eisraetsel) und der Aussichtspunkt mit Blick zurueck auf die ganze Reise"""
from innen import *
from gebirge import *
from scipy.ndimage import gaussian_filter as GF
GRA=dict(oben=[hx(c) for c in ('#a8a4ba','#7f7b94','#5f5b75','#3d3a50')],front=[hx(c) for c in ('#c2bed0','#928ea6','#69657f','#42405a')],boden=[hx(c) for c in ('#d3cfda','#b7b2c1','#9a95a8','#736e84')])
EISF=[hx(c) for c in ('#f2fdff','#cdeef9','#a6dcf0','#7cc0e2','#5598cc')]
def eisfeld(z,m,seed=1,unter=None,raster=True):
    """spiegelglattes Eis. unter: Maske eines Schattens, der tief im Eis liegt. Schwache Felder helfen beim Abzaehlen"""
    H,B=m.shape; Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,34,seed)*.6+rausch(B,H,12,seed+1)*.4; k=rausch(B,H,8,seed+2); d=distance_transform_edt(m); r=np.random.default_rng(seed)
    z[m,:3]=EISF[2]; z[m&(n>.60),:3]=EISF[1]; z[m&(n<.40),:3]=mix(EISF[2],EISF[3],.55)
    if unter is not None:
        for w,c in ((1,mix(EISF[3],EISF[4],.55)),(2,mix(EISF[4],hx('#2f5f9e'),.45)),(3,mix(EISF[2],EISF[1],.4))): u=(unter==w)&m; z[u,:3]=c; z[u&(n>.66),:3]=mix(c,EISF[2],.22)
    if raster: q=m&(((X//T)+(Y//T))%2==0); z[q,:3]=np.clip(z[q,:3].astype(float)*1.0+np.array((7,5,3)),0,255).astype(np.uint8); q=m&((X%T==0)|(Y%T==0)); z[q,:3]=(z[q,:3]*.965).astype(np.uint8)
    b=(X+Y*1.0+k*14)%121; g=m&(b<5)&(rausch(B,H,26,seed+4)>.46); z[g,:3]=EISF[0]; g=m&(b>8)&(b<10)&(rausch(B,H,26,seed+4)>.46); z[g,:3]=EISF[0]
    P=np.argwhere(m&(d>9))
    for _ in range(max(2,int(m.sum()/5200))):                    # Risse
        y,x=P[r.integers(len(P))]; w=r.uniform(0,6.28)
        for ast in range(3):
            a,yy,xx=w+(ast-1)*r.uniform(.7,1.2),float(y),float(x)
            for i in range(int(r.integers(9,26))):
                a+=r.uniform(-.35,.35); xx+=np.cos(a); yy+=np.sin(a)*.8; i_,j_=int(yy),int(xx)
                if not (0<=i_<H-1 and 0<=j_<B) or not m[i_,j_]: break
                z[i_,j_,:3]=EISF[0]
                if m[i_+1,j_]: z[i_+1,j_,:3]=EISF[4]
    for _ in range(int(m.sum()/900)): y,x=P[r.integers(len(P))]; z[y,x,:3]=EISF[0]; z[min(H-1,y+1),x,:3]=EISF[4]      # Blasen
    z[m&(d<=3+(k-.5)*4),:3]=EISF[0]; z[m&(d>3+(k-.5)*4)&(d<=4+(k-.5)*4),:3]=EISF[3]
def trittstein():
    """trockene Steinplatte im Eis, hier haelt man an"""
    b=Bild(24,24); Y,X=np.mgrid[0:24,0:24]; q=(np.abs((X-11.5)/10.6)**3.2+np.abs((Y-10.5)/9.2)**3.2); q2=(np.abs((X-11.5)/10.6)**3.2+np.abs((Y-13)/9.4)**3.2); f=GRA['boden']; k=rausch(24,24,4,5)
    b.a[q2<=1]=(*f[3],255); m=q<=1; b.a[m]=(*f[1],255); b.a[m&(k>.6)]=(*mix(f[1],f[0],.5),255); b.a[m&(k<.32)]=(*mix(f[1],f[2],.5),255); b.a[m&(q>.72)&(X+Y<21)]=(*f[0],255); b.a[m&(q>.74)&(X+Y>24)]=(*f[2],255)
    for x,y in ((6,8),(7,9),(8,9),(9,10),(15,13),(16,12),(17,12)): b.p(x,y,f[2])
    n=rausch(24,2,4,9)[0]; [b.p(x,y,SN[0] if y<yo+1 else SN[1]) for x in range(3,21) for yo in [int(np.nonzero(m[:,x])[0].min())] for y in range(yo,yo+1+int(n[x]*2.6))]; b.kontur(hx('#3f5f8a')); return b.a
def eisfall(w=46,h=46,seed=3):
    """gefrorener Wasserfall an der Hallenwand"""
    b=Bild(w,h); r=np.random.default_rng(seed); l,q_=rausch(h,2,6,seed)[0],rausch(h,2,7,seed+1)[0]
    for y in range(h-5):
        a=int(4+l[y]*5-y/h*3); e=int(w-4-q_[y]*5+y/h*3)
        for x in range(max(0,a),min(w,e)): v=(x*3+int(np.sin(y*.16+x*.7)*1.8)+(y//13)*2)%9; b.p(x,y,EIS[3] if x in(a,e-1) else EIS[0] if v<2 else EIS[1] if v<5 else EIS[2] if v<8 else EIS[3])
    for x in range(w): d=int(4+4*np.sin(x/w*np.pi)+2*np.sin(x*.9)); [b.p(x,h-2-j,EIS[2] if j<2 else EIS[1] if j<d-2 else SN[0]) for j in range(max(1,d))]
    b.kontur(DK); return b.a
def steinthron():
    W,H=44,52; b=Bild(W,H); g=H-2; F=GRA['front']; m=np.zeros((H,W),bool); Y,X=np.mgrid[0:H,0:W]
    for cx,ho,br in ((9,40,6),(16,47,6),(23,50,6),(30,45,6),(36,36,6)): m|=(np.abs(X-cx)<=br*(1-np.clip((g-ho+8-Y)/8,0,1)*.8))&(Y>=g-ho)&(Y<=g)
    facetten(b,m,5,F,8,schnee=.1); quader(b,8,g-17,29,18,4,[mix(c,F[0],.25) for c in F]); b.r(7,g-19,31,4,F[0]); b.r(7,g-16,31,1,F[3]); [b.r(x,g-25,6,25,F[1]) or b.r(x,g-25,2,25,F[0]) or b.r(x-1,g-27,8,3,F[0]) for x in (3,35)]; krone(b,17,12); b.kontur(DK); return b.a
def kristallgruppe(seed=0,w=30,h=36):
    """Bergkristalle, hellblau und violett"""
    b=Bild(w,h); r=np.random.default_rng(seed); g=h-3; FA=(EIS,[hx(c) for c in ('#fbf0ff','#dcbcf6','#a981dc','#7452ac','#50387e')])[seed%2]; Y,X=np.mgrid[0:h,0:w]
    for i,(cx,ho,br,nei) in enumerate(((w*.28,h*.55,4,-.18),(w*.74,h*.62,4,.16),(w*.5,h*.86,5,0),(w*.16,h*.30,3,-.3),(w*.88,h*.34,3,.3))):
        for y in range(int(g-ho),g+1):
            q=(y-(g-ho)); hw=min(br,q*.75+.4); c=cx+(g-y)*nei
            for x in range(int(round(c-hw))-1,int(round(c+hw))+2):
                d=x-c
                if abs(d)>hw+1: continue
                b.p(x,y,DK if abs(d)>hw else FA[0] if d<-hw*.35 else FA[1] if d<hw*.2 else FA[2] if d<hw*.7 else FA[3])
    b.kontur(DK); return b.a
def fackel_wand(b,x,y): b.r(x-1,y+6,4,8,DK); b.r(x,y+7,2,6,HZ[1]); b.raster(x-3,y-3,['...a....','..aa.a..','.aabbaa.','.abccba.','.abccba.','..abba..','..####..'],{'a':hx('#e8602c'),'b':hx('#ffb03a'),'c':hx('#fff0a8'),'#':hx('#5f687c')})
HALLE6_SPERR=[[x,1] for x in (1,2,5,6,10,15,16,19,20)]
def felsenhalle_innen(hauptfigur=None,leute_an=True,ebenen=False):
    o=ORTE['halle6']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=hallenboden(rows,GRA,seed=8); w=np.kron(np.array([[c=='B' for c in q] for q in rows]),np.ones((T,T)))>0
    eis=np.zeros((H,B),bool); eis[3*T:14*T,T:21*T]=True; k=rausch(B,H,11,31); eis&=(Y>3*T-1+(k-.5)*0)&(Y<14*T)
    a=np.array(Image.open(os.path.join(HIER,'vorlagen','draconar.png')).convert('RGBA')); q=np.nonzero(a[...,3]); a=a[q[0].min():q[0].max()+1,q[1].min():q[1].max()+1].astype(int); L_=a[...,:3]@np.array([3,6,1])/10; F_=np.where(a[...,3]==0,0,np.where((a[...,0]>170)&(a[...,2]<110)&(np.mgrid[0:a.shape[0],0:a.shape[1]][0]<a.shape[0]*.4),3,np.where(L_<44,2,1)))
    F_=F_[:int(a.shape[0]*.96)]; u=np.zeros((H,B),int); x0,y0=11*T-F_.shape[1]//2,14*T-6-F_.shape[0]; ya=max(0,3*T+4-y0); u[y0+ya:y0+F_.shape[0],x0:x0+F_.shape[1]]=F_[ya:]
    eisfeld(z,eis,5,u); z[3*T-2:3*T,T:21*T,:3]=GRA['boden'][3]; z[14*T:14*T+2,T:21*T,:3]=GRA['boden'][3]
    # Fels ringsum, von oben gesehen
    k=rausch(B,H,9,21)*.6+rausch(B,H,4,22)*.4; d=distance_transform_edt(~w); w2=w|(d<np.clip((k-.42)*13,0,4)); w2[16*T:17*T,9*T+4:12*T-4]=False; w2&=~((Y<T+8)&(Y>=T)&(X>T+3)&(X<21*T-3)); s=(~w2)&(np.roll(w2,4,1)|np.roll(w2,5,0)); z[s,:3]=(z[s,:3]*.76).astype(np.uint8); dk=felsdecke(H,B,GRA['oben'],9,16); z[w2,:3]=dk[w2]; di=distance_transform_edt(np.pad(w2,1,constant_values=True))[1:-1,1:-1]; z[w2&(di<=3.2),:3]=GRA['oben'][0]; z[w2&(di<=1.01),:3]=DK
    O=[]; b=Bild(B,HOCHW+4); felsfront(b,B,GRA['front'],6); b.a[:9]=0; b.a[9,:]=(*DK,255); b.a[-6:]=0; b.a[-7,:]=(*DK,255); b.a[-9:-7,:,:3]=GRA['front'][3]; [fackel_wand(b,x,13) for x in (92,172,290,390)]; [banner_fels(b,x,10) for x in (188,260)]; O.append([T-4,b.a,0,T-HOCHW+3,0,0]); z[T-4:T+3,T:21*T,:3]=(z[T-4:T+3,T:21*T,:3]*.72).astype(np.uint8)
    th=steinthron(); O.append([2*T-3,th,10*T+11-22,2*T-th.shape[0]+2,18,4])
    for x,s_ in ((6*T,3),(16*T,9)): e=eisfall(44,46,s_); O.append([2*T-3,e,x-22,2*T-e.shape[0]+2,0,0])
    for x,s_ in ((2*T,0),(20*T,1)): e=kristallgruppe(s_,40,40); O.append([2*T-3,e,x-20,2*T-e.shape[0]+2,14,4])
    for x,y,s_ in ((0,5,1),(0,9,2),(0,13,3),(21,4,2),(21,8,1),(21,12,4)): e=kristallgruppe(s_,24,27); O.append([(y+1)*T-3,e,x*T+11-12,(y+1)*T-e.shape[0],0,0])
    for y in range(3,14):
        for x in range(1,21):
            if rows[y][x]=='F': b=trittstein(); auf(z,b,x*T-1,y*T-1)
    z[16*T+1:17*T,10*T+2:12*T-2,:3]=BLAU[2]; z[16*T+3:17*T-2,10*T+4:12*T-4,:3]=BLAU[1]; pfeil(z,11*T,17*T-7,'s')
    if ebenen: return z,O
    if leute_an:
        for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,22)+1,int(u)-2,rx,ry,.78)
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
def banner_fels(b,x,y):
    b.r(x-1,y,16,1,SN[1]); b.r(x,y+1,14,15,BLAU[1]); b.r(x,y+1,2,15,BLAU[0]); b.r(x+12,y+1,2,15,BLAU[2]); b.raster(x+2,y+4,['....a....','...aab...','..aaabb..','.aa.b.bb.','aa.....bb'],{'a':SN[0],'b':SN[1]}); [b.p(x+i,y+16,BLAU[1]) for i in (0,1,2,5,6,7,8,11,12,13)]
# ============================ Aussichtspunkt ============================
def dunst(c,t): return mix(c,hx('#dcecf8'),t)
def kleinstadt(z,x,y,art):
    """winzige Orte in der Ferne"""
    b=Bild(64,44); C_=lambda *a: [hx(c) for c in a]
    if art=='meister':
        W_,G_,V_=[dunst(c,.34) for c in C_('#ffffff','#e2dcec','#b9aed0')],[dunst(c,.18) for c in C_('#ffe08a','#d99a35')],dunst(hx('#7a5cb0'),.30)
        for a,h,w in ((8,16,5),(17,24,6),(28,34,8),(41,26,6),(51,17,5)): b.r(a,42-h,w,h,W_[1]); b.r(a,42-h,2,h,W_[0]); b.r(a+w-1,42-h,1,h,W_[2]); [b.r(a+i,42-h-1-min(i,w-1-i)*2-1,1,min(i,w-1-i)*2+2,V_ if a!=28 else G_[0]) for i in range(w)]; b.p(a+w//2,42-h-w-1,G_[0]); [b.p(a+w//2,42-h+4+j*6,G_[1]) for j in range(h//8)]
        b.r(4,36,56,7,W_[1]); b.r(4,36,56,1,W_[0]); [b.r(a,34,2,2,W_[0]) for a in range(5,59,4)]
    elif art=='wacht':
        F_=[dunst(c,.12) for c in FE]
        for a,h,w in ((6,15,14),(22,19,17),(42,13,13)):
            for i in range(w): t_=int(h*(1-abs(i-w/2)/(w/2))**.7); b.r(a+i,40-t_,1,t_,F_[0] if i<w*.45 else F_[2]); b.r(a+i,40-t_,1,min(t_,3),SN[0])
            b.r(a+w//2-3,36,2,2,LI[1]); b.r(a+w//2+2,36,2,2,LI[1])
        b.r(57,22,5,18,F_[1]); b.r(57,22,1,18,F_[0]); b.r(56,20,7,3,F_[2]); b.r(58,16,3,4,hx('#ffb03a')); b.p(59,15,hx('#ffe08a')); b.r(28,41,12,2,dunst(hx('#4fb4bc'),.1))
    elif art=='vulkan':
        F_=[dunst(c,.22) for c in C_('#8a7f94','#665c74','#4a4258')]
        for yy in range(24):
            w=int(5+yy*.95); b.r(24-w,18+yy,w*2,1,F_[1]); b.r(24-w,18+yy,int(w*.7),1,F_[0]); b.r(24+int(w*.3),18+yy,int(w*.7),1,F_[2])
        b.r(20,18,8,2,hx('#ffb03a')); b.r(21,17,6,1,hx('#e8602c')); [b.p(23+(j//3)%3,20+j,hx('#e8703a')) for j in range(15)]; [b.r(24+dx,17-dy,w,3,dunst(hx('#a8a0b4'),t)) for dx,dy,w,t in ((-2,5,6,.2),(1,9,8,.35),(6,13,8,.5),(12,16,6,.65))]
    elif art=='muehle':
        b.r(20,20,7,14,dunst(hx('#c4704f'),.25)); b.r(20,20,2,14,dunst(hx('#e79c72'),.25)); [b.p(23+i,20+i,dunst(hx('#6a4a38'),.2)) or b.p(23+i,20-i,dunst(hx('#6a4a38'),.2)) for i in range(-8,9)]; [b.r(a,31,6,4,dunst(hx('#f4e6cc'),.2)) or b.r(a+1,29,4,2,dunst(hx('#4a7fb4'),.25)) for a in (6,34)]
    elif art=='leuchtturm':
        b.r(30,14,4,16,dunst(hx('#ffffff'),.1)); [b.r(30,y_,4,3,dunst(hx('#d0504a'),.25)) for y_ in (17,23)]; b.r(29,11,6,3,hx('#ffe08a')); b.r(30,9,4,2,dunst(hx('#8a3a3a'),.2)); b.r(26,30,12,3,dunst(hx('#c9b48a'),.3))
        for a in (8,46): b.r(a,31,7,2,dunst(hx('#7a5a40'),.3)); [b.r(a+3,31-j,max(1,4-j//2),1,dunst(hx('#ffffff'),.1)) for j in range(1,8)]
    elif art=='moor':
        for a,h in ((12,15),(30,19),(44,13)): b.r(a,36-h//2,8,h//2,dunst(hx('#cfc4d8'),.2)); [b.r(a-2+i//2+int((h-i)*.16),36-h//2-i,max(1,12-i),1,dunst(hx('#6a529c'),.2)) for i in range(0,h-4)]; b.r(a+3,36-h//4-2,2,3,hx('#c8f58a'))
        [b.p(x_,y_,hx('#d8ff9a')) for x_,y_ in ((6,30),(24,34),(40,40),(55,32),(58,38))]
    elif art=='dorf':
        for a in (10,24,38): b.r(a,30,7,5,dunst(hx('#f4e6c8'),.4)); [b.r(a-1+i,29-i,9-2*i,1,dunst(hx('#c9a45a'),.4)) for i in range(4)]
        b.r(48,24,1,10,dunst(hx('#8a6a4a'),.4)); b.r(45,20,7,6,dunst(hx('#5fa84a'),.4))
    auf(z,b.a,x,y)
def wolke(z,cx,cy,w,seed,hell=0.):
    """flache Wolke aus Kreisen, unten blaeulich"""
    r=np.random.default_rng(seed); H,B=z.shape[:2]; Y,X=np.mgrid[0:H,0:B]; m=np.zeros((H,B),bool); s=np.zeros((H,B),bool)
    for i in range(int(w/7)+2): x=cx-w/2+w*(i+.5)/(int(w/7)+2)+r.uniform(-2,2); rr=(w*.13+3)*np.sin((i+.7)/(int(w/7)+2.4)*np.pi)**.6*r.uniform(.8,1.2)+1.5; y=cy-rr*.35; q=np.hypot(X-x,(Y-y)*1.35); m|=(q<=rr)&(Y<=cy+3); s|=(np.hypot(X-x+1.8,(Y-y+2.6)*1.35)<=rr-.4)&(Y<=cy-1)
    z[m,:3]=mix(hx('#cfdff2'),(255,255,255),hell); z[m&s,:3]=(255,255,255); z[m&~np.roll(m,-1,0),:3]=mix(hx('#a9c0de'),(255,255,255),hell)
def panorama(H,B,seed=3):
    """Blick vom Gipfel: rechts liegt die ganze bisherige Reise, links Felsenwacht und dahinter die Tuerme der Meisterstadt"""
    z=np.zeros((H,B,4),np.uint8); z[...,3]=255; Y,X=np.mgrid[0:H,0:B]; n=rausch(B,H,30,seed)*.6+rausch(B,H,10,seed+1)*.4; k=rausch(B,H,7,seed+2); C_=lambda *a: [hx(c) for c in a]
    for y0,c in ((0,'#a9cdf0'),(10,'#bddaf4'),(20,'#d3e7f8')): z[y0:,:,:3]=hx(c)
    R=[(34,('#b8e09a','#9fd08a','#86ba78'),.46),(74,('#7fb48a','#5f9a78','#487f68'),.36),(112,('#8fd4e0','#5fb4cc','#4798b8'),.28),(170,('#ecdc9a','#dcc67c','#c2a862'),.24),(228,('#b5a4a4','#97868a','#776870'),.18),(296,('#a9adcf','#8a8fb8','#6f74a0'),.12)]
    L=[(34,('#dfeaf6','#c6d8ec','#a9c0de'),.40),(120,('#eef5fc','#d6e4f3','#b4c9e4'),.22),(250,('#eaf2fb','#cfdff0','#a3bbd8'),.10)]
    for seite,Q in ((X>=B//2,R),(X<B//2,L)):
        for y0,f,t in Q:
            f=[dunst(hx(c),t) for c in f]; m=seite&(Y>=y0+(n-.5)*34*(y0>40)+(k-.5)*6*(y0>40)); z[m,:3]=f[1]; z[m&(k>.60),:3]=f[0]; z[m&(k<.36),:3]=f[2]
    for x,h,w in ((20,16,30),(58,22,34),(110,14,30),(150,10,26),(330,9,40),(400,13,46),(462,10,36)):      # Gipfel am Horizont
        for i in range(-w//2,w//2): t_=int(h*(1-abs(i)/(w/2))**.8+rausch(B,2,5,9)[0][min(B-1,x+w//2+i)]*3); a=max(0,min(B-1,x+i)); z[36-t_:36,a,:3]=dunst(FE[1] if i<0 else FE[2],.62); z[36-t_:36-t_+min(3,t_),a,:3]=(250,252,255)
    r=np.random.default_rng(seed+5)
    for _ in range(520):                                         # winzige Baeume je Landschaft
        x,y=int(r.integers(2,B-4)),int(r.integers(40,H-4)); li=x<B//2; t=.45-y/H*.4
        if li: c=None if 60<y<128 else [dunst(hx(q),t) for q in ('#3f6f6c','#28505a')]
        else: c=[dunst(hx(q),t) for q in ('#4f8a58','#35694a')] if 40<y<108 else None if y<172 else [dunst(hx(q),t) for q in ('#a89a4a','#86783a')] if y<222 else [dunst(hx(q),t) for q in ('#8a4a34','#5f3330')] if y<288 else [dunst(hx(q),t) for q in ('#4f6a94','#3a4a78')]
        if c is None or (120<y<172 and not li): continue
        z[y,x+1,:3]=c[0]; z[y+1,x:x+3,:3]=c[0]; z[y+2,x:x+3,:3]=c[1]; li and z[y,x+1,:3].__setitem__(slice(None),(250,252,255))
    kleinstadt(z,36,50,'meister'); kleinstadt(z,40,164,'wacht'); kleinstadt(z,400,34,'dorf'); kleinstadt(z,404,112,'leuchtturm'); kleinstadt(z,398,176,'muehle'); kleinstadt(z,404,232,'vulkan'); kleinstadt(z,402,322,'moor')
    for x,y,w,s,h in ((70,96,96,1,.35),(20,112,60,2,.25),(128,118,70,3,.2),(150,250,80,4,0),(30,268,64,5,0),(92,330,110,6,0),(20,386,90,7,0),(170,392,100,8,0),(360,76,60,9,.4),(330,152,66,10,.25),(470,166,50,11,.2),(352,226,70,12,.1),(334,304,90,13,0),(462,300,56,14,0),(352,386,120,15,0),(470,392,60,16,0)): wolke(z,x,y,w,s,h)
    return z
AUSSICHT_SPERR=[[9,2],[10,2],[13,2],[13,3]]
def aussicht(hauptfigur=None,ebenen=False,leute_an=True):
    o=ORTE['felsenpass_aussicht']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=panorama(H,B); pf=np.kron(np.array([[c!='T' for c in q] for q in rows]),np.ones((T,T)))>0; frei_=np.kron(np.array([[c in '.D' for c in q] for q in rows]),np.ones((T,T)))>0
    kern=frei_&(distance_transform_edt(frei_)>5); frei_=((GF(frei_.astype(float),4)+(rausch(B,H,6,41)-.5)*.22)>.47)&(np.roll(np.roll(frei_,3,1)|np.roll(frei_,-3,1)|frei_,0,0)|np.roll(frei_,3,0)|np.roll(frei_,-3,0)); frei_|=kern; frei_[16*T:]=pf[16*T:]
    # Berg: waechst nach unten in die Breite
    n1,n2=(rausch(2,H,13,5)[:,0]-.5)*18+(rausch(2,H,4,6)[:,0]-.5)*7,(rausch(2,H,12,7)[:,0]-.5)*18+(rausch(2,H,4,8)[:,0]-.5)*7; berg=np.zeros((H,B),bool); l,r_=9*T+0.,14*T+0.
    for y in range(2*T-7,H):
        q=np.nonzero(pf[y])[0]
        if len(q): l,r_=min(l,q.min()-10),max(r_,q.max()+12) 
        t=(y-2*T)/(H-2*T); l-=.10+.34*t; r_+=.06+.30*t; berg[y,int(l+n1[y]*min(1,t*3)):int(r_+n2[y]*min(1,t*3))]=True
    berg|=pf; berg[2*T-9:2*T,9*T-3:14*T+3]=True; sch=(~berg)&(np.roll(np.roll(berg,9,0),7,1)); sch[:2*T+9]=False; z[sch,:3]=(z[sch,:3]*.86).astype(np.uint8)
    b=Bild(B,H); m=berg&~frei_; mitte=(Y*0+1)*11.4*T; facetten(b,m,17,gross=13,schnee=.42,hang=lambda a,c: (a-11.2*T)/9)
    z[m,:3]=b.a[m][:,:3]
    # Kanten: Schnee auf jeder Stufe, Schatten am Fuss jeder Wand
    unter=np.full((H,B),99); lauf=np.full(B,99)
    for y in range(H): lauf=np.where(frei_[y],0,np.minimum(99,lauf+1)); unter[y]=lauf              # Abstand zur Stufe darueber
    ueber=np.full((H,B),99); lauf=np.full(B,99)
    for y in reversed(range(H)): lauf=np.where(frei_[y],0,np.minimum(99,lauf+1)); ueber[y]=lauf      # Abstand zur Stufe darunter
    k=rausch(B,H,5,9); z[m&(ueber<=3),:3]=FE[3]; z[m&(ueber>3)&(ueber<=6)&(k>.45),:3]=FE[3]; z[m&(unter<=2+k*4),:3]=SN[0]; z[m&(unter>2+k*4)&(unter<=3+k*4),:3]=SN[2]; z[m&(unter>3+k*4)&(unter<=5+k*4),:3]=FE[3]
    rand=berg&~(np.roll(berg,1,0)&np.roll(berg,-1,0)&np.roll(berg,1,1)&np.roll(berg,-1,1)); rand[-1]=False; ob=berg&~np.roll(berg,1,0); z[rand&~frei_,:3]=DK; do=distance_transform_edt(berg); s=m&(do<=1.5+k*5)&(do>1.01)&((X<l+90)|(Y<3*T))&(unter>8); z[s,:3]=SN[0]
    # Pfad: festgetretener Schnee, in der Mitte schaut der Fels durch
    df=distance_transform_edt(frei_); n=rausch(B,H,9,11)*.6+rausch(B,H,4,12)*.4; g=PASS['gras']; w=PASS['weg']; z[frei_,:3]=g[1]; z[frei_&(n>.60),:3]=g[0]; z[frei_&(df>4+(n-.5)*9),:3]=w[1]; z[frei_&(df>6+(n-.5)*9),:3]=mix(w[1],w[0],.35); z[frei_&(df<=1.2),:3]=g[2]; z[frei_&~np.roll(frei_,1,1),:3]=g[3]; z[frei_&~np.roll(frei_,1,0),:3]=g[3]
    # Windrose im Boden des Gipfels, eine Spitze je Himmelsrichtung
    cx,cy=11*T+11,3*T+11; q=np.hypot(X-cx,(Y-cy)*1.15); a=np.arctan2((Y-cy)*1.15,X-cx); fl=frei_&(Y<5*T)
    z[fl&(q<=20),:3]=w[1]; z[fl&(q<=20)&(q>18.4),:3]=w[3]; z[fl&(q<=18.4)&(q>17),:3]=w[0]
    for i in (1,3,5,7,0,2,4,6):
        w_=i*np.pi/4; la=(X-cx)*np.cos(w_)+(Y-cy)*1.15*np.sin(w_); qu=-(X-cx)*np.sin(w_)+(Y-cy)*1.15*np.cos(w_); L_,b_=(17,4.2) if i%2==0 else (12,3.2); mm=fl&(la>=0)&(np.abs(qu)<=b_*(1-la/L_)*np.minimum(1,.35+la/5)); z[mm,:3]=(GOLD[1] if i%2==0 else BLAU[2]); z[mm&(qu<0),:3]=(GOLD[0] if i%2==0 else BLAU[1])
    z[fl&(q<=2.2),:3]=SN[0]; O=[]
    for y in range(18):
        for x in range(22):
            if rows[y][x]=='O': b=schneefels(PASS,x+y); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,10,4])
    b=Bild(46,26); [b.r(x,15,4,9,HZ[1]) or b.r(x,15,1,9,HZ[0]) for x in (6,36)]; b.r(3,12,40,5,HZ[1]); b.r(3,12,40,1,HZ[0]); b.r(3,4,40,5,HZ[1]); b.r(3,4,40,1,HZ[0]); [b.r(x,3,3,11,HZ[2]) for x in (8,35)]; schneekappe(b.a,3,3,steil=5); b.kontur(DK); O.append([3*T-3,b.a,10*T-23,3*T-27,0,0])      # Bank
    b=Bild(26,36); [schraeg(b,12,18,x,33,2) for x in (5,19)]; b.r(12,17,2,16,HZ[1]); M=[hx(c) for c in ('#ffe9a8','#e0ae4a','#9a6f2c')]; [b.r(3+i,15-i//3,1,6,M[0] if i<3 else M[1]) or b.p(3+i,15-i//3,M[0]) or b.p(3+i,20-i//3,M[2]) for i in range(18)]; b.r(1,14,3,8,M[2]); b.r(20,8,4,8,M[2]); b.r(20,8,4,1,M[0]); b.kontur(DK); O.append([4*T-3,b.a,13*T-3,4*T-37,8,3])      # Fernrohr nach Westen
    b=Bild(B,60); FW=[hx(c) for c in ('#8fce7a','#3f8a5a','#4fb8c4','#ecd070','#ee7f2e','#8f7cc8','#dff2ff','#ffd35a')]; x0,x1=9*T+1,14*T-4
    for x in (x0,x1): b.r(x,17,3,37,HZ[1]); b.r(x,17,1,37,HZ[0]); b.r(x-1,15,5,3,GOLD[1]); b.r(x-1,15,5,1,GOLD[0])
    for i in range(x0+3,x1): q_=(i-x0-3)/(x1-x0-3); b.p(i,int(19+7*4*q_*(1-q_)),hx('#6a5a62'))
    for j,c in enumerate(FW): x=int(x0+8+j*(x1-x0-16)/8+2); q_=(x-x0-3)/(x1-x0-3); y=int(20+7*4*q_*(1-q_)); [b.r(x+i,y,1,max(1,8-abs(i-3)*2),c if i<4 else mix(c,DK,.2)) for i in range(7)]
    c=b.a[...,3]>0; b.kontur(DK); O.append([2*T+3,b.a,0,2*T+3-56,0,0])          # acht Wimpel, einer je Gebiet
    pfeil(z,11*T+11,17*T-8,'s'); z[17*T:18*T,11*T:12*T,:3]=PASS['weg'][1]
    if hauptfigur and not ebenen: b,x,y,m_=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m_,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.80)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
if __name__=='__main__':
    import sys
    z=felsenhalle_innen(hauptfigur=(haupt('m','r',muetze=True),10,14,14)) if len(sys.argv)<2 else aussicht(hauptfigur=(haupt('m','s',muetze=True),11,4,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
