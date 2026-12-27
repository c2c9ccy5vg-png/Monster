"""Nebelmoor: die Versunkenen Ruinen, ein Tempelhof, der im Moor steht"""
from innen import *
from moor import *
def altar():
    """verwitterter Altar mit dem Auge im Kreis"""
    W,H=52,50; b=Bild(W,H); g=H-3; F=MOOR['fels']; Y,X=np.mgrid[0:H,0:W]; quader(b,8,20,36,24,3,F); b.r(4,15,44,8,F[1]); b.r(4,15,44,2,F[0]); b.r(4,21,44,2,F[3]); b.r(38,23,6,21,F[2]); b.r(5,g-3,42,5,F[1]); b.r(5,g-3,42,1,F[0]); b.r(5,g+1,42,1,F[3])
    q=np.hypot(X-25.5,Y-32); b.a[q<=8.6]=(*F[3],255); b.a[q<=7.4]=(*F[2],255); b.a[(q<=7.4)&(q>5.9)]=(*SPUK[2],255); e=((X-25.5)/5.2)**2+((Y-32)/2.9)**2; b.a[e<=1]=(*SPUK[1],255); b.a[q<=1.8]=(*DK,255); b.a[(np.abs(X-25)<=.6)&(np.abs(Y-31)<=.6)]=(*SPUK[0],255)
    for x in (10,38): b.r(x,9,4,7,F[1]); b.r(x,9,1,7,F[0]); b.r(x-2,7,8,3,F[1]); b.raster(x-1,0,['..a...','.aa.a.','.aba..','aabba.','abcba.','abcba.','.aba..'],{'a':SPUK[2],'b':SPUK[1],'c':SPUK[0]})
    r=np.random.default_rng(3)
    for _ in range(70): x,y=int(r.integers(5,47)),int(r.integers(15,H-2)); (b.a[y,x,3] and q[y,x]>9 and b.p(x,y,PAT[int(r.integers(1,3))]))
    b.kontur(DK); return b.a
def tempeltor():
    """zerbrochenes Tor im Norden, halb versunken"""
    W,H=128,74; b=Bild(W,H); g=H-2; F=MOOR['fels']; Y,X=np.mgrid[0:H,0:W]
    for x,o in ((8,12),(100,20)): quader(b,x,o,20,g-o,x,F); b.r(x,o,4,g-o,F[0]); b.r(x+15,o,5,g-o,F[2]); b.r(x-3,g-7,26,8,F[1]); b.r(x-3,g-7,26,2,F[0])
    q=np.hypot((X-63.5)/46,(Y-50)/42); m=(q<=1)&(q>=.68)&(Y<44)&~((X>74)&(X<88)&(Y<30)); k=rausch(W,H,5,2); b.a[m]=(*F[1],255); b.a[m&(X+Y<78)]=(*F[0],255); b.a[m&(X>86)]=(*F[2],255); a=np.arctan2(Y-50,X-63.5); b.a[m&(np.abs((a/np.pi*13)%1-.5)>.44)]=(*F[3],255); b.a[m&(k>.68)]=(*PAT[2],255)
    c=np.hypot(X-63.5,Y-14); b.a[c<=9]=(*F[1],255); b.a[c<=8]=(*F[3],255); b.a[c<=6.6]=(*F[1],255); e=((X-63.5)/5)**2+((Y-14)/2.8)**2; b.a[e<=1]=(*SPUK[1],255); b.a[c<=1.7]=(*DK,255)
    for x,y,w in ((78,g-9,14),(40,g-6,12)): b.r(x,y,w,8,F[1]); b.r(x,y,w,2,F[0]); b.r(x+w-3,y,3,8,F[2])
    r=np.random.default_rng(4)
    for i in range(16):                                          # Ranken
        x=int(r.integers(20,108)); y=int(r.integers(10,30)); 
        if not b.a[y,x,3]: continue
        for j in range(int(r.integers(6,18))): b.p(x+(j%4==1),y+j,PAT[1] if j%3 else PAT[0])
    b.kontur(DK); return b.a
RUINEN_SPERR=[[x,y] for x in (8,9,12,13) for y in (1,2)]+[[10,1],[11,1]]
def ruinen(hauptfigur=None,ebenen=False,leute_an=True):
    o=ORTE['nebelmoor_ruinen']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=np.zeros((H,B,4),np.uint8); z[...,3]=255; F=MOOR['fels']; r=np.random.default_rng(5)
    z=hallenboden(rows,dict(boden=[mix(c,(150,170,200),.18) for c in F],moos=PAT+[PAT[2]]),seed=9); cx,cy=11*T+11,9*T; q=np.hypot(X-cx,(Y-cy)*1.12); n=rausch(B,H,26,3)*.6+rausch(B,H,9,4)*.4
    # Kreis um den Altar mit vier leeren Vertiefungen
    for r_,d,c in ((70,2.2,F[0]),(67.8,1.4,F[3]),(48,1.4,F[3])): m=(q<=r_)&(q>r_-d); z[m,:3]=c
    for i in range(4): a=i*np.pi/2+np.pi/4; x,y=cx+np.cos(a)*57,cy+np.sin(a)*57/1.12; e=((X-x)/8)**2+((Y-y)/6)**2; z[e<=1.3,:3]=F[3]; z[e<=1,:3]=hx('#34324a'); z[(e<=1)&(Y>y+2),:3]=hx('#4a4866'); z[(e<=.2),:3]=SPUK[3]
    trocken=(q<82+(n-.5)*26)|((np.abs(X-cx)<25+(n-.5)*26)&(Y>cy))|(n>.70); trocken=ohne_flecken(trocken,260); w=~trocken&(np.kron(np.array([[c!='T' for c in q_] for q_ in rows]),np.ones((T,T)))>0); d=distance_transform_edt(w); v=MOOR['wasser']   # knoecheltiefes Wasser, man geht hindurch
    z[w,:3]=(z[w,:3]*.44+np.array(v[1])*.56).astype(np.uint8); z[w&(d>9),:3]=(z[w&(d>9),:3]*.80+np.array(v[2])*.20).astype(np.uint8); z[w&(d<=1.4),:3]=v[3]; z[w&(d<=1.4)&(rausch(B,H,4,8)>.66),:3]=v[4]
    li=w&(d>5)&(rausch(B,H,8,12)>.70); z[li,:3]=PAT[2]; z[li&(rausch(B,H,3,13)>.55),:3]=PAT[1]
    for y in range(4,H-3,10):
        for x in range(0,B-9,19):
            xx=x+int(r.integers(0,10))
            if w[y,xx:xx+7].all() and (d[y,xx:xx+7]>4).all() and r.random()<.6: z[y,xx:xx+7,:3]=v[3]; z[y,xx+2:xx+4,:3]=v[4]
    O=[]; st=MOOR
    for y in range(18):
        for x in range(22):
            if rows[y][x]!='T' or (y==17 and x==11): continue
            k=(x*7+y*13)%9; rand=y>0 and rows[y-1][x]!='T'; b=totbaum(st,k,flach=rand) if k in(2,5) else trauerweide(st,k%6,flach=rand); O.append([(y+1)*T,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]+2,14,5])
    t_=tempeltor(); O.append([3*T-2,t_,11*T+11-64,3*T-t_.shape[0]+1,0,0]); z[3*T-2:3*T+4,8*T:14*T,:3]=(z[3*T-2:3*T+4,8*T:14*T,:3]*.78).astype(np.uint8)
    a=altar(); O.append([9*T-2,a,11*T+11-26,9*T-a.shape[0]+1,18,4])
    for (x,y),b in {(7,4):ruinensaeule(1),(14,4):ruinensaeule(0),(7,13):ruinensaeule(0),(14,13):ruinensaeule(1),(9,8):ruinensaeule(0,34),(12,8):None}.items():
        if b is not None: O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,10,4])
    b=ruinensaeule(0,34)[:,::-1]; O.append([9*T-2,b,13*T-2,9*T-35,10,4]); O=[q_ for q_ in O]
    z[17*T:18*T,11*T-2:12*T+2,:3]=MOOR['weg'][1]; pfeil(z,11*T+11,17*T-8,'s')
    if not ebenen:
        if leute_an:
            for q_ in o['trainer']: b,m=figurbild(q_['name']); x,y=q_['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
        if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.76)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
if __name__=='__main__':
    z=ruinen(hauptfigur=(haupt('m','r',muetze=True),11,14,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
