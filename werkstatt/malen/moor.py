"""Nebelmoor: Trauerweiden und tote Baeume, Bohlenwege, Leuchtpilze, Wollgras, krumme Haeuser auf Pfaehlen, Friedhof, die Moorhalle mit dem grossen Spiegel"""
from dinge import *
from asche import quader,PAT
from kuestenbau import LI,PAP
from waldbau import blattschindeln,rundfenster,lichtschein,leuchtpilz
from scipy.ndimage import distance_transform_edt
MOOR=dict(gras=[hx(c) for c in ('#b9c0dc','#8f94bb','#8186ae','#5f638f','#454873')],weg=[hx(c) for c in ('#c9bcc6','#a093a6','#85788d','#5f5369')],
    wasser=[None]+[hx(c) for c in ('#3f7488','#2f5a75','#74b0b4','#cfeee2')],erde=[hx(c) for c in ('#6a5c74','#524660','#3a3149','#284a62')],
    baum=[hx(c) for c in ('#28305a','#42517f','#6680a4','#a3c0cc')],stamm=[hx(c) for c in ('#9a8da2','#6c6079','#463c54')],dunkel=hx('#1c1a34'),
    fels=[hx(c) for c in ('#b4b3c8','#85849f','#5f5e78','#403f56')],halm=[hx(c) for c in ('#c4d8d4','#6d8ea0','#465f80')],unterhalm=[hx('#5a6590'),hx('#48527c')])
DACH=[hx(c) for c in ('#b09ae0','#7f69b4','#5a4789','#3a2c5e')]; HAUS=[hx(c) for c in ('#e6dfe8','#c6bccb','#a094a9','#74687f')]; SPUK=[hx(c) for c in ('#f4ffe0','#c8f58a','#7fd06a','#3f8a5a')]; BOHLE=[hx(c) for c in ('#c4b4bc','#9a8996','#7a6a7a','#4c4052')]; SILBER=[hx(c) for c in ('#ffffff','#cfd8ea','#8f9cba','#56607f')]
def trauerweide(st,seed=0,flach=False,klein=False):
    """haengende Zweige bis fast zum Boden"""
    w,h=(30,27) if klein else (42,32 if flach else 42); b=Bild(w,h); r=np.random.default_rng(seed); s=st['stamm']; v=(-.08,.06,.12,-.04,0,.09)[seed%6]; g=[mix(c,(210,240,235),v) if v>0 else mix(c,(30,20,70),-v) for c in st['baum']]; cx=w/2; g0=h-2; k=w/42
    for y in range(int(h*.45),g0+1): br=(2.6+(1.6 if y>g0-3 else 0))*k; x=cx+np.sin(y*.14+seed)*1.6; [b.p(xx,y,s[0] if xx<x-.8 else s[1] if xx<x+1 else s[2]) for xx in range(int(x-br),int(x+br)+1)]
    kk=rausch(w,h,3,seed+5); Y,X=np.mgrid[0:h,0:w]; ton=np.full((h,w),-1); R=17.5*k; top=2; cy=top+10*k
    q=((X-cx)/R)**2+((Y-cy)/(9.5*k))**2; l=-(X-cx)/R*.5-(Y-cy)/(9.5*k)*.7+(kk-.5)*1.2; t=np.where(l>.62,3,np.where(l>.08,2,np.where(l>-.5,1,0))); m=q<=1+(kk-.5)*.3; ton[m]=t[m]
    for i in range(int(17*k)):                                   # Straehnen
        x=cx+(i-(int(17*k)-1)/2)*2.1; q=abs(x-cx)/R; L=(h*.50)*(1-.30*(1-q))*r.uniform(.72,1.05); y0=cy+3*k-4*k*q; f=1 if i%3==0 else 2 if i%3==1 else 0; 
        if abs(x-cx)<4*k and not klein: L*=.45
        for j in range(int(L)):
            xx=int(round(x+np.sin(j*.22+i)*1.1+(x-cx)/R*j*.10)); yy=int(y0+j)
            if 0<=xx<w and yy<g0: ton[yy,xx]=min(3,f+(1 if j<4 or kk[yy,xx]>.72 else 0)); 
            if 0<=xx+1<w and yy<g0-2: ton[yy,xx+1]=max(0,f-1)
    for i in range(4): b.a[ton==i]=(*g[i],255)
    b.kontur(st['dunkel']); return b.a
def totbaum(st,seed=0,flach=False,klein=False):
    """kahler, krummer Baum mit Moosbaerten und einem Leuchtpilz"""
    w,h=(28,26) if klein else (38,31 if flach else 40); b=Bild(w,h); r=np.random.default_rng(seed); s=st['stamm']; g0=h-2; k=h/40; cx=w/2; sp=1 if seed%2 else -1
    def ast(x0,y0,x1,y1,d0,d1,bg=0):
        n=int(max(abs(x1-x0),abs(y1-y0),1))
        for i in range(n+1):
            t=i/n; x=x0+(x1-x0)*t+np.sin(t*np.pi)*bg; y=y0+(y1-y0)*t; d=d0+(d1-d0)*t
            for xx in range(int(round(x-d/2)),int(round(x+d/2))+1): b.p(xx,int(round(y)),s[0] if xx<x-d*.18 else s[1] if xx<x+d*.3 else s[2])
    ast(cx,g0,cx+3*sp*k,g0-19*k,6*k,4*k,2*sp); ast(cx+3*sp*k,g0-18*k,cx-9*sp*k,g0-33*k,3.4*k,1.2,-3*sp); ast(cx+2*sp*k,g0-16*k,cx+13*sp*k,g0-29*k,3*k,1.2,2*sp); ast(cx-3*sp*k,g0-26*k,cx-14*sp*k,g0-26*k,2,1); ast(cx+8*sp*k,g0-23*k,cx+16*sp*k,g0-20*k,2,1); ast(cx-2*sp*k,g0-25*k,cx+3*sp*k,g0-36*k,2,1); b.r(int(cx-5*k),g0,int(10*k),1,s[2])
    for x,y,L in ((-12,-25,7),(-7,-31,8),(12,-27,7),(6,-20,5),(15,-20,6)): 
        xx,yy=int(cx+x*sp*k),int(g0+y*k)
        for j in range(int(L*k)): b.p(xx+(j%3==1),yy+j,st['baum'][2] if j%2 else st['baum'][3])
    if not klein: leuchtpilz(b,int(cx-6),g0-7,0)
    b.kontur(st['dunkel']); return b.a
def grabstein(seed=0):
    b=Bild(24,28); F=MOOR['fels']; k=rausch(24,28,4,seed); s=seed%3; Y,X=np.mgrid[0:28,0:24]
    if s==0: m=((np.abs(X-11.5)<=7)&(Y>=11)&(Y<=24))|((np.hypot(X-11.5,Y-11)<=7)&(Y<=11))
    elif s==1: m=((np.abs(X-11.5)<=2.5)&(Y>=2)&(Y<=24))|((np.abs(X-11.5)<=7.5)&(Y>=8)&(Y<=12))
    else: m=(np.abs(X-11.5-(24-Y)*.18)<=6.5)&(Y>=6+(X>12)*2)&(Y<=24)
    l=-(X-11.5)/8*.7-(Y-13)/14*.5+(k-.5)*.8; b.a[m]=(*F[1],255); b.a[m&(l>.45)]=(*F[0],255); b.a[m&(l<-.35)]=(*F[2],255)
    if s==0: [b.r(7,y,9,1,F[3]) for y in (12,15,18)]; b.r(10,7,3,3,F[3])
    if s==2: [b.r(8,y,7,1,F[3]) for y in (13,16)]
    b.r(2,24,20,2,MOOR['gras'][3]); [b.p(x,23,MOOR['gras'][1]) for x in range(3,21,3)]; b.a[m&(Y>20)&(k>.5)]=(*PAT[1],255); b.kontur(DK); return b.a
def moosfels(st,seed=0):
    b=Bild(26,24); a=fels(st,seed,moos=False); b.a[2:24]=a; m=b.a[...,3]>0; n=rausch(26,24,4,seed+3); o=m&(n>.52)&(np.mgrid[0:24,0:26][0]<14); b.a[o]=(*PAT[2],255); b.a[o&(n>.68)]=(*PAT[1],255); leuchtpilz(b,15 if seed%2 else 4,15,seed); b.kontur(DK); return b.a
def pilzgruppe(seed=0):
    """grosse Leuchtpilze, sie sind im Nebel die Wegweiser"""
    b=Bild(28,28); T_=[hx('#efe6ee'),hx('#bfb2c6')]
    for x,y,rr,h in (((8,13,7,11),(19,9,8,16),(14,19,5,7)) if seed%2==0 else ((19,14,7,10),(9,9,8,16),(20,21,4,5))):
        b.r(x-1,y,3,h,T_[0]); b.r(x+1,y,1,h,T_[1]); C_=[hx(c) for c in (('#e8fff8','#8fe8e0','#4fb0c4','#2f6f94') if (x+seed)%2 else ('#f8e8ff','#c9a0f0','#8f6cc8','#5a3f94'))]
        for j in range(int(rr*.95)):
            br=rr*np.sqrt(max(0,1-((rr*.95-1-j)/(rr*.95))**2)); b.r(int(x-br),y-int(rr*.95)+j+1,int(2*br)+1,1,C_[1] if j>1 else C_[0]); b.r(int(x+br*.45),y-int(rr*.95)+j+1,max(1,int(br*.55)),1,C_[2])
        b.r(int(x-rr)+1,y+1,int(2*rr)-1,1,C_[3]); [b.r(x+dx,y+dy,2,2,C_[0]) for dx,dy in ((-4,-2),(1,-4),(3,-1)) if abs(dx)<rr-2]
    b.r(3,25,22,2,MOOR['gras'][3]); b.kontur(DK); return b.a
WOLL=[['...aa......','..aaaa..a..','..haah.aaa.','.h.hh..aah.','.hb.b.h.h..','..b.bhb.b.h','..bbbbbbbh.','.hbbbbbbb..','..dbbbbbd..','...dbbbd...','....ddd....'],['.......aa..','.aa...aaaa.','aaaa..haah.','haah.h.hh..','.hb..hb.b..','.bb.hb.bb..','..bbbbbbb.h','.hbbbbbbbh.','..dbbbbbd..','...dbbbd...','....ddd....'],['....aa.....','...aaaa....','.a.haah.aa.','aaa.hb.aaah','haa.b..hah.','.hb.bb.hb..','..bbbbbbb..','.hbbbbbbbh.','..dbbbbbd..','...dbbbd...','....ddd....']]
def wollgras(st,x,y,seed=0):
    t=st['halm']; r=np.random.default_rng((x*37+y*101+seed)%8); O=[]
    for reihe,vs in ((0,1),(1,-4)):
        b=Bild(28,14)
        for i in (0,1): b.raster(4+vs+i*11,1+int(r.integers(0,3)),WOLL[r.integers(3)],{'h':t[0],'b':t[1],'d':t[2],'a':hx('#ffffff') if (i+reihe)%2 else hx('#e6ecf6')})
        u=y*T+11+reihe*11; O.append([u,b.a,x*T-3,u-14,0,0])
    return O
def bohlenweg(z,maske,seed=3):
    """Wege aus alten Bohlen, quer verlegt, darunter Morast"""
    H,B=maske.shape; r=np.random.default_rng(seed); z[maske,:3]=BOHLE[3]; n=rausch(B,H,30,seed+1)
    for y in range(0,H,6):
        x=-int(r.integers(0,20))
        while x<B:
            L=int(r.integers(20,40)); t=r.random(); c=BOHLE[1] if t<.6 else mix(BOHLE[1],BOHLE[0],.5) if t<.8 else mix(BOHLE[1],BOHLE[2],.6); a,e=max(0,x),min(B,x+L-1); o=int(r.integers(0,2))
            if e>a:
                for yy in range(y+(o if o and r.random()<.3 else 0),min(H,y+5)): k=maske[yy,a:e]; z[yy,a:e,:3][k]=mix(c,BOHLE[0],.6) if yy==y else mix(c,BOHLE[2],.6) if yy==y+4 else c
                for xx in (a+2,e-3):
                    if 0<=xx<B and y+2<H and maske[y+2,xx]: z[y+2,xx,:3]=BOHLE[3]
            x+=L
    m=maske&(n>.72)&(rausch(B,H,4,seed+2)>.52); z[m,:3]=(z[m,:3]*.55+np.array(PAT[1])*.45).astype(np.uint8); k=maske&~np.roll(maske,1,0); z[k,:3]=BOHLE[3]
def moorwasser(z,wa,seed=1):
    """stilles dunkles Wasser mit Wasserlinsen und Lichtreflexen"""
    H,B=wa.shape
    if not wa.any(): return
    v=MOOR['wasser']; d=distance_transform_edt(np.pad(wa,20,mode='edge'))[20:-20,20:-20]; n=rausch(B,H,12,seed+2)*.6+rausch(B,H,5,seed+3)*.4; l=distance_transform_edt(~wa); z[wa,:3]=v[2]; z[wa&(d+(n-.5)*8<8),:3]=v[1]; z[wa&(d<2),:3]=mix(v[3],v[1],.35); q=wa&(n>.60)&(d>3); z[q,:3]=PAT[2]; z[q&(n>.67),:3]=mix(PAT[2],PAT[1],.6); z[q&(rausch(B,H,2,seed+5)>.80),:3]=PAT[0]
    z[(~wa)&(l<2),:3]=MOOR['erde'][1]; r=np.random.default_rng(seed)
    for y in range(4,H-3,9):
        for x in range(0,B-9,17):
            xx=x+int(r.integers(0,9))
            if (d[y,xx:xx+8]>5).all() and not q[y,xx:xx+8].any() and r.random()<.6: z[y,xx:xx+7,:3]=v[3]; z[y,xx+2:xx+4,:3]=v[4]
def moorboden(z,rows,weg,wa,seed=1):
    H,B=weg.shape; r=np.random.default_rng(seed); g=MOOR['gras']; gr=~weg&~wa; n=rausch(B,H,13,seed+2)*.6+rausch(B,H,5,seed+3)*.4
    m=gr&(n>.62); z[m,:3]=mix(g[1],PAT[1],.40); z[m&(n>.70),:3]=mix(g[0],PAT[1],.45); z[m&~np.roll(m,-1,0),:3]=g[3]
    for _ in range(int(B*H/1500)):
        x,y=int(r.integers(4,B-6)),int(r.integers(4,H-6))
        if not gr[y-2:y+4,x-2:x+5].all(): continue
        k=r.random()
        if k<.4: c=(hx('#8fe8e0'),hx('#4fb0c4')) if r.random()<.5 else (hx('#d9b8f8'),hx('#8f6cc8')); z[y,x:x+3,:3]=c[0]; z[y+1,x:x+3,:3]=c[1]; z[y+2,x+1,:3]=hx('#efe6ee')
        elif k<.7: z[y,x:x+2,:3]=g[4]; z[y+1,x:x+3,:3]=g[4]
        else: z[y,x,:3]=hx('#e6ecf6'); z[y,x+1,:3]=g[0]
    moorwasser(z,wa,seed)
# ============================ Bauten ============================
def spuklicht(b,x,y): b.r(x-2,y-3,6,1,DK); b.r(x-2,y-2,6,9,DK); b.r(x-1,y-1,4,7,SPUK[1]); b.r(x,y,2,4,SPUK[0]); b.r(x-1,y+4,4,2,SPUK[2])
def laternenpfahl():
    """Laterne mit gruenem Licht, haengt an einem krummen Ast"""
    b=Bild(24,40); s=[hx(c) for c in ('#9a8da2','#6c6079','#463c54')]
    for y in range(8,38): x=8+int(round(np.sin(y*.16)*1.4)); b.r(x,y,3,1,s[1]); b.p(x,y,s[0]); b.p(x+2,y,s[2])
    for i in range(10): b.r(9+i,8-int(np.sin(i/9*np.pi)*4),2,2,s[1]); b.p(9+i,8-int(np.sin(i/9*np.pi)*4),s[0])
    b.r(18,9,1,3,DK); spuklicht(b,17,14); b.r(4,37,11,2,MOOR['gras'][3]); b.kontur(DK); return b.a
def spitzdach(b,cx,y0,y1,br,neig,seed,f=DACH):
    """hohes, geschwungenes Dach mit umgebogener Spitze"""
    m=np.zeros((b.h,b.w),bool)
    for y in range(y0,y1+1):
        q=(y-y0)/(y1-y0); hw=1.6+(br-1.6)*(.32*q+.68*q**2.1); c=cx+neig*((1-q)**2.6)*1.6-neig*.35*np.sin(q*np.pi)
        m[y,max(0,int(round(c-hw))):int(round(c+hw))+1]=True
    blattschindeln(b,m,y0,y1,f,seed,hoehe=5,breite=8,dunkel_ab=lambda y: cx+br*.16+(y-y0)*.18); u=m&~np.roll(m,-1,0); b.a[u]=(*f[3],255); return m
def moorhaus(breit=88,schild=False,seed=1,tuer_=0,fenster=(-28,28),neig=9,hoehe=112,tuerf=('#8a7ab0','#5f5088','#3f345f')):
    """krummes Haus auf Pfaehlen, Licht gelbgruen"""
    W=breit+20; b=Bild(W,hoehe); cx=W//2; g=hoehe-2; wy=g-40; h=breit//2; p=HAUS; H_=[hx(c) for c in ('#8a7888','#5f5064','#3f3448')]
    for x in range(cx-h+4,cx+h-4,14): b.r(x,g-8,5,8,H_[1]); b.r(x,g-8,2,8,H_[0])
    b.r(cx-h+1,g-10,2*h-2,4,H_[0]); b.r(cx-h+1,g-7,2*h-2,1,H_[2])
    n=rausch(W,hoehe,7,seed); b.r(cx-h+4,wy,2*h-8,31,p[1]); mk=(np.mgrid[0:hoehe,0:W][0]>=wy)&(np.mgrid[0:hoehe,0:W][0]<g-9)&(np.abs(np.mgrid[0:hoehe,0:W][1]-cx+.5)<h-4); b.a[mk&(n>.62)]=(*p[0],255); b.a[mk&(n<.34)]=(*p[2],255); b.a[mk&(np.mgrid[0:hoehe,0:W][1]>cx+h*.55)]=(*p[2],255)
    for x in (cx-h+3,cx-h//2-2,cx+h//2-2,cx+h-8): b.r(x,wy,5,31,H_[1]); b.r(x,wy,2,31,H_[0]); b.r(x+4,wy,1,31,H_[2])
    b.r(cx-h+3,wy+13,2*h-6,3,H_[1]); b.r(cx-h+3,wy+13,2*h-6,1,H_[0])
    x=cx+int(h*.5); b.r(x-5,wy-40,11,36,DK); quader(b,x-4,wy-39,9,36,seed,[mix(c,(150,130,200),.25) for c in STEIN]); b.r(x-7,wy-42,15,4,DK); b.r(x-6,wy-41,13,2,STEIN[1])
    spitzdach(b,cx,2,wy+4,h+7,neig,seed+4)
    Y,X=np.mgrid[0:hoehe,0:W]
    def rund(x,y,rr): q=np.hypot(X-x,Y-y); b.a[q<=rr+1.6]=(*DK,255); b.a[q<=rr+.6]=(*H_[0],255); b.a[q<=rr-1]=(*SPUK[1],255); b.a[(q<=rr-1)&(X+Y<x+y-2)]=(*SPUK[0],255); b.a[(q<=rr-1)&(Y>y+rr*.35)]=(*SPUK[2],255); b.a[(q<=rr-1)&((X==x)|(Y==y))]=(*H_[1],255)
    for dx in fenster: rund(cx+dx,wy+13,7)
    rund(cx-int(h*.18),wy-22,6); tx=cx+tuer_; f=[hx(c) for c in tuerf]
    def bo(e): return (((np.abs(X-tx+.5)<=9+e)&(Y>=g-29))|((np.abs(X-tx+.5)/ (9+e))**2+((Y-(g-29))/(9+e))**2<=1))&(Y<g-9)
    b.a[bo(3)]=(*DK,255); b.a[bo(2)]=(*H_[0],255); m=bo(0); b.a[m]=(*f[1],255); b.a[m&(X<tx-4)]=(*f[0],255); b.a[m&(X>tx+4)]=(*f[2],255); [b.r(tx-9,y,18,1,f[2]) for y in (g-29,g-19)]; b.r(tx+4,g-23,2,2,GOLD[0])
    for i in range(3): b.r(tx-11+i,g-9+i*3,22-2*i,3,H_[0]); b.r(tx-11+i,g-7+i*3,22-2*i,1,H_[2])
    spuklicht(b,tx-18,g-29); spuklicht(b,tx+16,g-29)
    if schild: b.r(tx-11,wy-9,22,16,DK); b.r(tx-10,wy-8,20,14,H_[0]); b.r(tx-9,wy-7,18,12,hx('#fff6e0')); herz(b,tx-3,wy-5)
    b.kontur(DK); return b.a,tx
def moorhalle():
    """altes Herrenhaus, in dessen Turm ein blinder Spiegel haengt. Rueckgabe Bild und Tuerspalte"""
    W,H=158,150; b=Bild(W,H); g=H-2; tx=50; S_=[hx(c) for c in ('#a79fc0','#7b7299','#584f74','#3a3252')]; Y,X=np.mgrid[0:H,0:W]
    quader(b,14,g-58,128,58,5,S_); b.r(12,g-6,132,7,S_[2]); b.r(12,g-6,132,2,S_[0])
    for x in (14,66,92,136): b.r(x,g-58,6,52,S_[1]); b.r(x,g-58,2,52,S_[0]); b.r(x+5,g-58,1,52,S_[3])
    quader(b,56,g-106,46,60,9,S_); b.r(56,g-106,4,60,S_[0]); b.r(97,g-106,5,60,S_[3])
    spitzdach(b,79,4,g-102,31,0,3); spitzdach(b,28,g-104,g-54,24,-8,5); spitzdach(b,128,g-104,g-54,24,8,6)
    q=np.hypot(X-79,Y-(g-78)); b.a[q<=20]=(*DK,255); b.a[q<=19]=(*SILBER[2],255); b.a[(q<=19)&(X+Y<79+g-78-6)]=(*SILBER[1],255); b.a[(q<=19)&(np.floor(np.arctan2(Y-(g-78),X-79)/np.pi*8)%2==0)&(q>16.6)]=(*SILBER[0],255); b.a[q<=15.4]=(*DK,255); m=q<=14.4; k=rausch(W,H,8,4)*.6+rausch(W,H,3,5)*.4; b.a[m]=(*hx('#5f78a8'),255); b.a[m&(k>.52)]=(*hx('#8fb0d0'),255); b.a[m&(k>.64)]=(*hx('#d6ecf4'),255); b.a[m&(k<.34)]=(*hx('#3f4f80'),255); b.a[m&(np.abs(X-Y-(79-g+78)+3)<1.5)]=(255,255,255,255)
    for x,y in ((118,g-34),(118,g-18)): b.r(x-6,y-9,13,16,DK); b.r(x-5,y-8,11,14,SPUK[2]); b.r(x-5,y-8,11,9,SPUK[1]); b.r(x-4,y-8,6,4,SPUK[0]); b.r(x,y-8,1,14,S_[3]); b.r(x-5,y-1,11,1,S_[3])
    def bo(e): return ((np.abs(X-tx+.5)<=13+e)&(Y>=g-24)|(((X-tx+.5)/(13+e))**2+((Y-(g-24))/(17+e))**2<=1))&(Y<=g)
    b.a[bo(3)]=(*DK,255); b.a[bo(2)]=(*SILBER[2],255); b.a[bo(2)&(X<tx-5)]=(*SILBER[1],255); m=bo(0); b.a[bo(.7)]=(*DK,255); b.a[m]=(*hx('#5a4789'),255); [b.r(x,g-24,1,24,hx('#3a2c5e')) for x in range(tx-9,tx+13,5)]; b.a[m&(X==tx-1)]=(*DK,255)
    for s in (-1,1): e=np.hypot(X-(tx-.5+s*6.5),Y-(g-20)); b.a[m&(e<=4.6)]=(*SILBER[1],255); b.a[m&(e<=3)]=(*hx('#8fb0d0'),255); b.a[m&(e<=1.4)]=(255,255,255,255)
    b.r(tx-18,g-1,36,3,STEIN[2]); b.r(tx-18,g-1,36,1,STEIN[1]); x0=72; b.r(x0-1,g-50,18,2,SILBER[1]); b.r(x0,g-48,16,30,hx('#5a4789')); b.r(x0,g-48,3,30,hx('#7f69b4')); b.r(x0+13,g-48,3,30,hx('#3a2c5e')); [b.r(x0+i,g-18,1,min(5,i//2+1),hx('#5a4789')) or b.r(x0+15-i,g-18,1,min(5,i//2+1),hx('#3a2c5e')) for i in range(8)]; krone(b,x0+2,g-45); b.raster(x0+3,g-34,['....a.....','...aa.....','..aAAa.a..','.aAAAAaa..','.aAeAeAa..','.aAAAAAa..','..aAAAAa..','...aAa.aa.'],{'a':SPUK[1],'A':SPUK[0],'e':DK}); b.kontur(DK); return b.a,tx
def friedhof():
    """kleiner Friedhof mit Eisenzaun, Odos liebster Ort"""
    W,H=114,74; b=Bild(W,H); g=H-3; Y,X=np.mgrid[0:H,0:W]; b.r(4,14,W-8,g-14,MOOR['gras'][2]); n=rausch(W,H,6,3); m=b.a[...,3]>0; b.a[m&(n>.6)]=(*MOOR['gras'][1],255); b.a[m&(n<.34)]=(*MOOR['gras'][3],255); E=[hx(c) for c in ('#8f9cba','#56607f','#363d58')]
    def zaun(y): [b.r(x,y,2,14,E[1]) or b.p(x,y-1,E[0]) or b.p(x+1,y-1,E[0]) or b.p(x,y-2,E[0]) for x in range(6,W-7,7)]; b.r(4,y+3,W-8,2,E[1]); b.r(4,y+3,W-8,1,E[0]); b.r(4,y+10,W-8,2,E[1])
    zaun(5)
    for (x,y),s in zip(((14,12),(44,10),(76,13),(28,32),(62,33)),(0,1,2,2,0)): auf(b.a,grabstein(s),x,y)
    b.raster(92,38,['..RR..','.RrrR.','..RR..','..g...','.gg...','..g...'],{'R':hx('#e8a0c0'),'r':hx('#fff0c0'),'g':PAT[2]})
    for x in (2,W-7): b.r(x,4,5,g-4,[hx(c) for c in ('#85849f',)][0]); b.r(x,4,2,g-4,MOOR['fels'][0]); b.r(x-1,2,7,3,MOOR['fels'][1])
    zaun(g-14); b.kontur(DK); auf(b.a,rabe(),46,2); return b.a
def rabe(rechts=False):
    R_=['...kk.....','.oekkk....','..kkkk....','...kKkk...','...kkKKkk.','....kkkkkk','.....o.o..']; b=Bild(12,9); b.raster(1,1,[l[::-1] for l in R_] if rechts else R_,{'k':hx('#3a3650'),'K':hx('#5f5a80'),'o':hx('#d9a35a'),'e':hx('#fffaf0')}); b.kontur(DK); return b.a
def kahn():
    """flacher Moorkahn mit Laterne"""
    b=Bild(50,28); F=[hx(c) for c in ('#9a8996','#6c5c6c','#463a4a')]
    for y in range(9): q=y/8; a,e=int(2+q*q*7),int(47-q*q*7); up=lambda x: int(((x-24.5)/24)**4*6); [b.p(x,15+y-up(x),F[0] if y<2 else F[1] if y<6 else F[2]) for x in range(a,e+1)]
    b.r(38,2,1,12,F[1]); spuklicht(b,37,6); b.kontur(DK); v=MOOR['wasser']; [b.p(x,25,v[4] if x%5<2 else v[3]) for x in range(6,44) if x%7<5]; return b.a
def art(stadt=False):
    def baum_(st,x,y,rand,davor=False):
        k=(x*7+y*13)%9; return totbaum(st,k,klein=True) if davor else totbaum(st,k,flach=rand) if k in(2,5,7) else trauerweide(st,k%6,flach=rand)
    def grund(z,rows,weg,wa,seed=1):
        moorboden(z,rows,weg,wa,seed)
        if stadt: bohlenweg(z,boden.pfad,seed)
    return dict(st=MOOR,baum=baum_,busch=lambda st,x,y: pilzgruppe(x+y),fels=(lambda st,x,y: laternenpfahl()) if stadt else (lambda st,x,y: grabstein(x) if (x+y*2)%5==1 else moosfels(st,x+y)),halme=wollgras,blumen=blumen,grund=grund,teich=False,flanke=lambda ziel: (lambda i: ruinensaeule(i)) if 'ruinen' in ziel else None,bruecke=bohlensteg,haus=lambda c: moorhaus(108,True,3,0,(-36,36),9,122) if c=='H' else moorhalle())
def ruinensaeule(i=0,h=46):
    """Saeule mit Efeu und dem Auge im Kreis"""
    b=Bild(24,h); F=MOOR['fels']; o=4 if i else 14; b.r(6,o,12,h-6-o,F[1]); b.r(6,o,3,h-6-o,F[0]); b.r(15,o,3,h-6-o,F[2]); [b.r(x,o,1,h-6-o,F[2]) for x in (10,13)]; b.r(3,h-7,18,5,F[1]); b.r(3,h-7,18,1,F[0]); b.r(3,h-3,18,1,F[3]); r=np.random.default_rng(i+3)
    if i: b.r(3,o-1,18,5,F[1]); b.r(3,o-1,18,1,F[0]); Y,X=np.mgrid[0:h,0:24]; q=np.hypot(X-11.5,Y-22); b.a[q<=5.4]=(*F[3],255); b.a[q<=4.4]=(*F[1],255); b.a[((X-11.5)/3.6)**2+((Y-22)/2)**2<=1]=(*SPUK[1],255); b.a[q<=1]=(*DK,255)
    else: b.a[:o+3,6:11]=0; b.a[:o+1,11:18]=0
    for _ in range(46): x,y=int(r.integers(4,20)),int(r.integers(o,h-3)); (b.a[y,x,3] and b.p(x,y,PAT[int(r.integers(1,3))]))
    b.kontur(DK); return b.a
def bohlensteg(z,x0,y0,bt,h=T):
    o,u=y0+1,y0+h-1; z[u:u+5,x0:x0+bt,:3]=(z[u:u+5,x0:x0+bt,:3]*.62).astype(np.uint8); r=np.random.default_rng(x0)
    for x in range(x0,x0+bt,5): c=BOHLE[1] if r.random()<.6 else mix(BOHLE[1],BOHLE[0],.5); z[o:u,x:x+4,:3]=c; z[o:u,x,:3]=BOHLE[0]; z[o:u,x+4:x+5,:3]=BOHLE[3]; z[o:o+1,x:x+4,:3]=BOHLE[0]; z[u-1:u,x:x+5,:3]=BOHLE[3]
if __name__=='__main__':
    st=MOOR; W=np.zeros((330,430,4),np.uint8); W[:]=(*st['gras'][1],255); L=[trauerweide(st,i) for i in range(3)]+[trauerweide(st,1,True),totbaum(st,0),totbaum(st,1),totbaum(st,2,True),grabstein(0),grabstein(1),grabstein(2),moosfels(st,1),pilzgruppe(0),pilzgruppe(1),laternenpfahl(),ruinensaeule(0),ruinensaeule(1),kahn(),rabe(),friedhof(),moorhaus()[0],moorhaus(108,True,3,0,(-36,36),9,122)[0],moorhalle()[0]]; x=y=6; h=0
    for b in L:
        if x+b.shape[1]>424: x=6; y+=h+6; h=0
        auf(W,b,x,y); x+=b.shape[1]+6; h=max(h,b.shape[0])
    Image.fromarray(W[...,:3]).resize((W.shape[1]*3,W.shape[0]*3),Image.NEAREST).save('ansicht.png')
