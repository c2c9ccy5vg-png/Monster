"""Kampfhintergruende fuer die acht Hallen, die Hoehle und den Pfad der Krone. Gleiche Masse und Standplaetze wie kampf.py"""
import kampf as KP
from kampf import *
from innen import MOOSHALLE,mauerstein,mosaik,f4,HOEHLE,felsdecke,malerei,kristall as kristall_klein,laterne
import innen1 as I1,krater_innen as KI,moor_innen as MI
K13=['G.....G.....G','GG...GGG...GG','GGG.GGGGG.GGg','GGGGGGGGGGGgg','GGRGGGbGGGRgg','GGGGGGGGGGGgg','.ggggggggggg.']
def krone_(z,x,y,c=('#ffd35a','#c9852f','#d8566a','#7fc4e0')): b=Bild(13,7); b.raster(0,0,K13,dict(zip('GgRb',[hx(q) for q in c]))); auf(z,b.a,x-6,y)
def fliesen(z,y0,F,g=30,v=.34,seed=2,fuge=None,versatz=0,schach=False,ab=None):
    """Plattenboden in der Schraege. F: hell, mittel, dunkel, Fuge. versatz: jede zweite Reihe um eine halbe Platte verschoben"""
    s0,s1=.45,1.35; t=np.clip((Y-y0)/float(H-y0),0,1); s=s0+(s1-s0)*t; u=(X-166)/s; w=(H-y0)/((s1-s0)*v)*np.log(s/s0); r=np.floor(w/g).astype(int); u=u+(r%2)*g/2.*versatz; c=np.floor(u/g).astype(int); fu,fv=(u/g-c)*g*s,(w/g-r)*g*s*v; m=Y>=(y0 if ab is None else ab)
    h=((c*7349+r*9151+seed*131)*2654435761%4294967296)/4294967296.; n=rausch(700,420,15,seed)[(w.astype(int))%420,(u.astype(int))%700]
    q=np.where((c+r)%2==0,h*.5,h*.5+.5) if schach else h; z[m,:3]=F[1]; z[m&(q>(.5 if schach else .72)),:3]=F[0] if not schach else F[2]; z[m&(q<.20)&(not schach),:3]=mix(F[1],F[2],.5); z[m&(n>.70)&(q<=.72),:3]=mix(F[1],F[0],.5) if not schach else F[1]
    k=m&((fu<1)|(fv<1)); z[k,:3]=fuge or F[3]; l=m&~k&((fu<2)|(fv<2)); z[l,:3]=(z[l,:3]*.72+np.array(F[0])*.28).astype(np.uint8); return u,w,m
def dielen(z,y0,F,g=11,seed=3):
    """Schiffsdeck: Planken laufen auf den Fluchtpunkt zu"""
    t=np.clip((Y-y0)/float(H-y0),0,1); s=.42+.96*t; u=(X-166)/s; w=np.log1p(t*6)*260; c=np.floor(u/g).astype(int); fu=(u/g-c)*g*s; L=70+(c*37%40); st=((w+c*53)/L); r=np.floor(st).astype(int); fv=(st-r)*L; h=((c*7349+r*9151+seed)*2654435761%4294967296)/4294967296.; m=Y>=y0
    z[m,:3]=F[1]; z[m&(h>.70),:3]=mix(F[1],F[0],.5); z[m&(h<.28),:3]=mix(F[1],F[2],.35); z[m&(fu<1),:3]=mix(F[2],F[3],.45); z[m&(fv<2.2)&(fu>=1),:3]=mix(F[2],F[3],.3); z[m&(fu>=1)&(fu<2)&(h<=.70)&(fv>=2.2),:3]=mix(F[1],F[0],.35)
def liegend(z,p,b,rand=None,schatten_=True,tief=3):
    """rundes Bild von oben (quadratisch) flach auf den Boden legen: waagrecht genau, senkrecht gemittelt und auf die eigenen Farben gerundet"""
    cx,cy,rx,ry=p; n=b.shape[0]; from scipy.spatial import cKDTree as KD
    f=b[...,:3][b[...,3]>0]; pal=np.array(Image.fromarray(f.reshape(1,-1,3)).quantize(24,dither=0).getpalette()[:72]).reshape(-1,3); T_=KD(pal)
    if schatten_:
        for d in range(tief,0,-1): q=np.hypot((X-cx)/float(rx),(Y-cy-d)/float(ry))<=1.; z[q,:3]=rand[1] if rand else (z[q,:3]*.55).astype(np.uint8)
    q=np.hypot((X-cx)/float(rx),(Y-cy)/float(ry))<=1.; yy,xx=np.nonzero(q); u=np.clip(((xx-cx)/float(rx)*.5+.5)*n,0,n-1).astype(int); S=np.zeros((len(yy),3)); k=5
    for i in range(k): v=np.clip((((yy+(i+.5)/k-.5)-cy)/float(ry)*.5+.5)*n,0,n-1).astype(int); S+=b[v,u,:3]
    z[yy,xx,:3]=pal[T_.query(S/k)[1]]
    if rand: e=np.hypot((X-cx)/float(rx),(Y-cy)/float(ry)); z[(e<=1.)&(e>1-2.2/rx),:3]=rand[0]
def rund(R,fn,grund=None):
    """quadratisches Bild mit Radius R fuer liegend()"""
    z=np.zeros((2*R+4,2*R+4,4),np.uint8); z[...,3]=255; z[...,:3]=grund or 0; fn(z,R+1,R+1); return z
def wand_(z,y0,fn,schatten_=True):
    """Rueckwand von oben bis y0"""
    b=Bild(W,y0); fn(b); z[:y0]=np.where(b.a[...,3:]>0,b.a,z[:y0])
    if schatten_:                                                   # nach oben dunkler, gerastert
        q=np.clip(1-Y/34.,0,1)*.8; k=np.floor(q*3+BAY[Y%4,X%4]*.99)/3.; m=Y<y0; z[m,:3]=(z[m,:3]*(1-.42*k[m][:,None])).astype(np.uint8)
def sockel(z,y0,F,h=5): z[y0-h:y0,:,:3]=F[1]; z[y0-h,:,:3]=F[0]; z[y0-1,:,:3]=F[3]; z[y0:y0+3,:,:3]=(z[y0:y0+3,:,:3]*.68).astype(np.uint8); z[y0+3:y0+5,:,:3]=(z[y0+3:y0+5,:,:3]*.84).astype(np.uint8)
def bogen(z,x,y,w,h,rahmen,glas,sprossen=True,licht=None):
    """grosses Bogenfenster. x Mitte, y Oberkante. rahmen: hell, mittel, dunkel; glas: von oben nach unten"""
    r=w/2.; F=lambda e: ((np.abs(X-x+.5)<=r+e)&(Y>=y+r)&(Y<y+h+e))|(np.hypot(X-x+.5,Y-y-r)<=r+e)&(Y<y+r+1)
    z[F(4),:3]=DK; z[F(3),:3]=rahmen[1]; z[F(3)&(X<x-r+1),:3]=rahmen[0]; z[F(3)&(X>x+r-2),:3]=rahmen[2]; z[F(1),:3]=DK; m=F(0); g=np.clip(((Y-y)/float(h)*len(glas)).astype(int),0,len(glas)-1); z[m,:3]=np.array([hx(c) if isinstance(c,str) else c for c in glas])[g][m]
    if sprossen: z[m&((np.abs(X-x+.5)<1)|((Y-y-int(r))%13==0)),:3]=rahmen[2]
    z[y+h+3:y+h+6,int(x-r-5):int(x+r+5),:3]=rahmen[1]; z[y+h+3,int(x-r-5):int(x+r+5),:3]=rahmen[0]; z[y+h+6,int(x-r-5):int(x+r+5),:3]=DK
def lichtfleck(z,x,y0,breit,c,t=.5,weit=46,neig=.55):
    """schraeges Licht vom Fenster auf dem Boden"""
    m=(Y>=y0+3)&(Y<y0+weit)&(np.abs(X-x-(Y-y0)*neig)<breit*(.5+.5*(Y-y0)/weit)); w=t*(1-(Y-y0)/float(weit)); q=np.floor(w*4+BAY[Y%4,X%4]*.99)/4.; z[m,:3]=(z[m,:3]*(1-q[m][:,None])+np.array(hx(c))*q[m][:,None]).astype(np.uint8)
def banner_(z,x,y,w,h,f,saum,zeichen=None):
    """langes Wandbanner mit Schwalbenschwanz"""
    b=Bild(w+4,h+12); b.r(0,0,w+4,2,saum[1]); b.r(0,0,w+4,1,saum[0])
    for i in range(w): k=h-int(6*(1-abs(i-w/2.+.5)/(w/2.))); b.r(2+i,2,1,k,f[1] if i>w*.22 else f[0]); b.r(2+i,2,1,k,f[2]) if i>w*.80 else None; b.r(2+i,k,1,2,saum[1])
    b.r(4,2,1,h-7,saum[1]); b.r(w-1,2,1,h-7,saum[1])
    b.kontur(DK); auf(z,b.a,x-w//2-2,y)
    if zeichen=='krone': krone_(z,x,y+h//2-7)
    elif zeichen: zeichen(z,x,y+h//2-6)
# ------------------------------------------------------------------ die acht Hallen
def halle0(P,y0):
    z=leer(); th=MOOSHALLE; wand_(z,y0,lambda b: mauerstein(b,0,0,W,y0,th['front'],5,th['moos'])); GR=[hx(c) for c in ('#8fd48a','#4f9a5a','#2f6a45')]; e=y0-101
    for x in (38,122,214,298): bogen(z,x,26+e//2,24,52+e//2,[hx(c) for c in ('#e4e2cf','#b9baa6','#838a78')],('#fff6c4','#f6efb0','#d8ecb0','#b8dca0','#93c98a'))
    for x in (80,168,256): banner_(z,x,16,26,58+e//2,GR,[hx('#ffe08a'),hx('#d99a35')],'krone')
    sockel(z,y0,[mix(c,(255,255,255),.08) for c in th['front']]); r=np.random.default_rng(4)
    for x0 in (2,58,104,146,190,236,276,322):                       # Efeu von der Decke
        x=x0
        for y in range(int(r.integers(14,40))): 
            x+=int(r.integers(-1,2)); w=int(r.integers(2,5)); z[y,max(0,x-w):max(0,x+w),:3]=GR[1 if (x+y)%3 else 0]; z[y+1,max(0,x-w+1):max(0,x+w-1),:3]=GR[2]
    u,w,m=fliesen(z,y0,th['boden'],34,.36,3,versatz=1); n=rausch(W,H,14,8)*.6+rausch(W,H,5,9)*.4; k=m&(n>.72); z[k,:3]=th['moos'][1]; z[k&(n>.78),:3]=th['moos'][0]; z[k&~np.roll(k,-1,0),:3]=th['moos'][2]
    for x in (38,122,214,298): lichtfleck(z,x,y0,13,'#fffbd8',.75)
    import innen; kb=Bild(24,36); innen.kuebel(kb,1,8,22,th,1); kb.kontur(DK); O=[(y0+10,busch(MOOS,1),18,0),(y0+9,busch(MOOS,2),80,0),(y0+9,busch(MOOS,3),168,0),(y0+10,busch(MOOS,0),318,0)]; stelle(z,O,P=P)
    b=rund(42,lambda q,cx,cy: mosaik(q,cx,cy,42,th),hx('#c08a3a'))
    for p in P: liegend(z,p,b,(hx('#d99a35'),th['boden'][3]))
    return z
def halle1(P,y0):
    z=leer(); th=I1.HOLZHALLE; RI=th['front']; z[...,:3]=mix(RI[3],DK,.45); staemme(z,y0,5,[RI[0],RI[1],RI[2]],(12,20),(0,1),schraeg=0); r=np.random.default_rng(3); k=rausch(W,H,3,4); m=(Y<y0)&(k>.80); z[m,:3]=RI[3]; e=y0-101
    # Fugen und Astloecher
    x=-10; g=np.random.default_rng(5)
    for x in range(0,W,1):
        if tuple(z[60,x,:3])==tuple(RI[2]) and x+1<W and tuple(z[60,x+1,:3])==tuple(RI[0]): z[:y0,x,:3]=RI[3]
    for x in (36,104,172,238,304):
        q=np.hypot((X-x)*1.05,(Y-(58+e))*.88); z[q<=11,:3]=DK; z[q<=9.5,:3]=hx('#8a4a2a'); z[q<=7.5,:3]=hx('#ffb03a'); z[q<=5,:3]=hx('#ffe08a'); z[q<=2.4,:3]=(255,255,255); h=np.hypot(X-x,(Y-(58+e))); s=(h<24)&(h>11)&(Y<y0)&((X+Y)%2==0); z[s,:3]=(z[s,:3]*.72+np.array(hx('#ffc060'))*.28).astype(np.uint8)
    for x in (70,138,206,272):                                      # Windspiele
        b=Bild(17,40); b.r(8,0,1,10,RI[3]); b.r(1,10,15,2,wald.WALD['weg'][1]); [b.r(2+i*4,12,1,3,RI[3]) or b.r(1+i*4,15,3,12+(i*5)%8,[hx('#f7f3e2'),hx('#dfe8d0')][i%2]) or b.r(3+i*4,15,1,12+(i*5)%8,hx('#b9b48f')) for i in range(4)]; b.kontur(DK); auf(z,b.a,x-8,12+e//2)
    laubdach(z,lambda x: 13+7*np.abs(np.sin(x*.03+.4)),7,[hx(c) for c in ('#5d9a78','#3f7a60','#1f4a42')]); sockel(z,y0,RI,3)
    BO=th['boden']; dielen(z,y0,BO,17,6); n=rausch(W,H,13,8)*.6+rausch(W,H,4,9)*.4; k=(Y>y0+3)&(n>.74); G=wald.WALD['gras']; z[k,:3]=G[1]; z[k&(n>.79),:3]=G[0]; z[k&~np.roll(k,-1,0),:3]=G[3]
    st=wald.WALD; O=[(y0+9,wald.busch(st,1) if hasattr(wald,'busch') else busch(MOOS,1),14,0),(y0+12,wald.stumpf(st,1),52,0),(y0+11,wald.stumpf(st,3),152,0),(y0+10,busch(MOOS,2),104,0),(y0+12,wald.stumpf(st,2),316,0)]; stelle(z,O,P=P)
    def scheibe(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy)*(1+.02*np.sin(np.arctan2(yy-cy,xx-cx)*7)); q[...,:3]=RI[1]; q[d<=39,:3]=mix(BO[0],(255,240,210),.45); a=(d%6.2)<1.7; q[(d<=39)&a,:3]=mix(BO[1],BO[2],.35); q[d<4,:3]=BO[2]; w=np.arctan2(yy-cy,xx-cx); q[(np.abs(w-.6)<.035)&(d>10)&(d<=39),:3]=BO[3]; q[(np.abs(w+2.1)<.03)&(d>16)&(d<=39),:3]=BO[3]
    b=rund(42,scheibe)
    for p in P: liegend(z,p,b,(RI[2],RI[3]),tief=5)
    f=frei_von(P); 
    for x,y in ((198,152),(24,168),(300,206),(214,210),(140,142)):
        if f(x,y,.08): pilz_(z,x,y)
    return z
def halle2(P,y0):
    z=leer(); BR=KO_.BORD; e=y0-101
    def w(b): m=np.zeros((b.h,b.w),bool); m[:]=True; KO_.planken(b,m,BR,lambda x:0,9,3)
    wand_(z,y0,w); HO=list(KO_.HOLZ)[:3]; HO.append(mix(HO[2],DK,.45))
    for x in range(12,W,62):                                        # Spanten
        z[:y0,x:x+9,:3]=HO[1]; z[:y0,x:x+2,:3]=HO[0]; z[:y0,x+7:x+9,:3]=HO[2]; z[:y0,x-1,:3]=DK; z[:y0,x+9,:3]=DK; [z.__setitem__((slice(y,y+2),slice(x+3,x+5),slice(0,3)),KO_.GOLD[1]) for y in range(10,y0,22)]
    for i,x in enumerate((47,109,171,233,295)):                     # Bullaugen mit Meer
        cy=52+e; q=np.hypot(X-x,Y-cy); z[q<=17,:3]=DK; z[q<=16,:3]=KO_.GOLD[1]; z[(q<=16)&(X+Y<x+cy-6),:3]=KO_.GOLD[0]; z[(q<=16)&(X+Y>x+cy+8),:3]=KO_.GOLD[2]; z[q<=12.5,:3]=DK; m=q<=11.5; z[m,:3]=hx('#a5d3ee'); z[m&(Y<cy-5),:3]=hx('#c6e6f5'); z[m&(Y>=cy+1),:3]=hx('#3f8fc4'); z[m&(Y>=cy+1)&((Y-cy)%4==2)&((X+i*3)%7<4),:3]=hx('#b4e6f6'); z[m&(np.abs((X-x)+(Y-cy)+7)<1.2),:3]=(255,255,255)
    z[:9,:,:3]=HO[1]; z[:2,:,:3]=HO[2]; z[2,:,:3]=HO[0]; z[9,:,:3]=DK
    b=Bild(W,40); KB_.wimpelkette(b,-4,4,86,4,9,0); KB_.wimpelkette(b,86,4,176,4,9,3); KB_.wimpelkette(b,176,4,266,4,9,5); KB_.wimpelkette(b,266,4,352,4,9,1); auf(z,b.a,0,8)
    sockel(z,y0,HO,7); DE=KO_.DECK; dielen(z,y0,DE,11,4)
    # Rinne mit Wasser quer durch das Schiff
    a,c=(y0+36,y0+52) if len(P)<3 else (y0+58,y0+74); V=KU_.KUESTE['wasser']; m=(Y>=a)&(Y<c); z[(Y>=a-3)&(Y<c+3),:3]=HO[1]; z[a-3,:,:3]=HO[0]; z[c+2,:,:3]=HO[3]; z[m,:3]=V[2]; n=rausch(W,H,9,3); z[m&(n>.62),:3]=V[1]; z[a:a+2,:,:3]=mix(V[2],DK,.35); r=np.random.default_rng(5)
    for i in range(46): y=int(r.integers(a+3,c-1)); x=int(r.integers(-3,W-3)); l=int(r.integers(4,9)); z[y,max(0,x):x+l,:3]=V[3] if i%3 else V[4]
    O=[(y0+12,KU_.faesser(1),22,0),(y0+13,KO_.steuerstand(),98,0),(y0+11,KB_.anker(),150,0),(y0+12,KU_.faesser(2),316,0),(y0+10,KU_.netzgestell(),58,0)]; stelle(z,O,P=P)
    def rose(q,cx,cy): q[...,:3]=DE[1]; KO_.windrose(q,cx,cy,40)
    b=rund(42,rose)
    for p in P: liegend(z,p,b,(KO_.GOLD[1],HO[2]))
    return z
def halle3(P,y0):
    z=leer(); WA=SO_.WAND; e=y0-101; wand_(z,y0,lambda b: SB_.lehmwand(b,0,0,W,y0,5,WA)); BU=SO_.BUNT; FI=SO_.FILZ; GD=SO_.GOLD
    for x in range(-10,W+20,83):                                    # Pfeiler
        b=Bild(16,y0); SB_.lehmwand(b,1,0,14,y0,x+30,[mix(c,WA[0],.35) for c in WA]); b.r(0,0,1,y0,DK); b.r(15,0,1,y0,DK); auf(z,b.a,x,0)
    for i,x in enumerate((38,121,204,287)):                         # Webteppiche und Windluken im Wechsel
        if i%2==0:
            f,f2=((BU['rot'],BU['blau']),(BU['blau'],BU['orange']))[i//2]; b=Bild(50,62+e); w,h=46,54+e; b.r(2,2,w,h,f[1]); b.r(2,2,w,2,f[0]); b.r(5,6,w-6,h-9,GD[1]); b.r(6,7,w-8,h-11,f2[1]); 
            for j in range(3): 
                yy=12+j*(h-18)//3; b.raster(14,yy,['.....a.....a.....','....aba...aba....','...ab.ba.ab.ba...','..ab...bab...ba..','...ab.ba.ab.ba...','....aba...aba....','.....a.....a.....'],{'a':FI[0],'b':GD[0]}); b.r(8,yy-3,w-12,1,f[0])
            [b.r(3+k,h+2,1,4,FI[1]) for k in range(0,w-2,3)]; b.r(0,0,50,3,SO_.KUPFER[1]); b.kontur(DK); auf(z,b.a,x-25,17)
        else:
            q=np.hypot(X-x,Y-46-e//2); z[q<=20,:3]=DK; z[q<=19,:3]=SO_.KUPFER[1]; z[(q<=19)&(X+Y<x+40+e//2),:3]=SO_.KUPFER[0]; z[q<=15,:3]=hx('#24404e'); a=np.arctan2(Y-46-e//2,X-x); m=(q<=14)&(q>3)&((np.floor((a+q*.05)/np.pi*4)%2)==0); z[m,:3]=hx('#a5cad4'); z[m&(q>9),:3]=hx('#7fa9b8'); z[q<=3,:3]=SO_.KUPFER[0]
    BL=[hx('#a5cad4'),hx('#f7ffff')]
    b=Bild(W,8); SB_.borte(b,0,W-1,1,BU['blau']); auf(z,b.a,0,8); sockel(z,y0,WA,6); f=[hx(c) for c in ('#f6e2bd','#e6c897','#cfa876','#a37c54')]; fliesen(z,y0,f,24,.36,4,versatz=1)
    for y,x,l in ((y0+34,96,40),(y0+37,118,60),(y0+62,206,56),(y0+58,190,30),(y0+82,232,70),(y0+20,60,34)): z[y,x:x+l,:3]=BL[0]; z[y+1,x+8:x+l+9,:3]=BL[1]; z[y,x+l:x+l+4,:3]=BL[1]       # Wind streicht ueber den Boden
    O=[(y0+13,ST_.ovoo(ST_.STEPPE),20,0),(y0+11,SO_.journaltisch(),150,0),(y0+12,SB_.muehlstein(),80,0),(y0+13,ST_.ovoo(ST_.STEPPE),316,0)]; stelle(z,O,P=P)
    def teppich(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); a=np.arctan2(yy-cy,xx-cx); q[...,:3]=BU['rot'][1]
        for r_,c in ((41,BU['rot'][1]),(38,GD[1]),(36,BU['rot'][1]),(31,FI[0]),(29,BU['blau'][1]),(15,GD[0]),(13.5,BU['blau'][2])): q[d<=r_,:3]=c
        q[(d<=36)&(d>31)&(np.floor(a/np.pi*14)%2==0),:3]=FI[0]; q[(d<=27)&(d>18)&(np.floor(a/np.pi*6+.5)%2==0),:3]=GD[0]; q[(np.abs(xx-cx+(yy-cy)*.4)<2.4)&(d<11),:3]=GD[0]
    b=rund(42,teppich)
    for p in P: liegend(z,p,b,(BU['rot'][0],mix(BU['rot'][2],DK,.3)),tief=2)
    return z
def halle4(P,y0):
    z=leer(); B_=[mix(c,AO_.FELSD[1],.25) for c in AS_.BAS]; e=y0-101; GL=[hx(c) for c in ('#fff0a0','#ff9434','#e0502a','#8f2a2a')]; KU4=AS_.KU; wand_(z,y0,lambda b: AS_.quader(b,0,0,W,y0,4,B_))
    n=rausch(W,H,8,5)
    for x,w in ((24,18),(166,30),(308,18)):                         # Lavafaelle zwischen Kupferrahmen
        z[8:y0,x-w//2-5:x+w//2+5,:3]=DK; z[9:y0,x-w//2-4:x+w//2+4,:3]=KU4[1]; z[9:y0,x-w//2-4:x-w//2-2,:3]=KU4[0]; z[9:y0,x+w//2+2:x+w//2+4,:3]=KU4[2]; z[12:y0,x-w//2-1:x+w//2+1,:3]=DK; m=(Y>=13)&(Y<y0)&(np.abs(X-x+.5)<w/2.); q=np.sin(X*1.3+np.sin(Y*.12+X)*1.2)*.5+.5; z[m,:3]=GL[1]; z[m&(q>.62),:3]=GL[0]; z[m&(q<.25),:3]=GL[2]
    for x in (72,118,214,260):                                      # Ofenloecher
        b=Bild(34,34); Y2,X2=np.mgrid[0:34,0:34]; q=np.hypot(X2-16.5,Y2-16); m=((q<=14)&(Y2<=16))|((np.abs(X2-16.5)<=14)&(Y2>16)&(Y2<30)); b.a[m]=(*KU4[2],255); i=((q<=10.5)&(Y2<=16))|((np.abs(X2-16.5)<=10.5)&(Y2>16)&(Y2<28)); b.a[i]=(*GL[3],255); f=np.clip((Y2-9)/19.,0,1)+rausch(34,34,5,x)*.5; b.a[i&(f>.62)]=(*GL[2],255); b.a[i&(f>.95)]=(*GL[1],255); b.a[i&(f>1.22)]=(*GL[0],255); b.a[i&(X2%6==4)]=(*DK,255); b.kontur(DK); auf(z,b.a,x-17,34+e//2)
    z[:9,:,:3]=KU4[1]; z[2,:,:3]=KU4[0]; z[8,:,:3]=KU4[3]; z[9,:,:3]=DK; [z.__setitem__((slice(4,6),slice(x,x+2),slice(0,3)),KU4[0]) for x in range(6,W,18)]; sockel(z,y0,B_,6)
    F=[KI.KB[0],KI.KB[1],KI.KB[2],KI.KB[3]]; fliesen(z,y0,F,36,.36,5,versatz=0)
    a,c=(y0+36,y0+50) if len(P)<3 else (y0+58,y0+72); m=(Y>=a)&(Y<c); z[(Y>=a-3)&(Y<c+3),:3]=KU4[1]; z[a-3,:,:3]=KU4[0]; z[c+2,:,:3]=KU4[3]; q=rausch(W,H,9,8)*.6+rausch(W,H,4,9)*.4; z[m,:3]=GL[1]; z[m&(q>.58),:3]=GL[0]; z[m&(q<.38),:3]=GL[2]; z[a:a+2,:,:3]=GL[3]
    lp=(np.abs(Y-(a+c)/2.)<(c-a)*1.5)&~((Y>=a-3)&(Y<c+3)); s=lp&((X+Y)%2==0); z[s,:3]=(z[s,:3]*.72+np.array(GL[1])*.28).astype(np.uint8)
    O=[(y0+13,AS_.glutschale(),52,0),(y0+13,KI.kessel(),104,0),(y0+13,AS_.glutschale(),158,0),(y0+12,AS_.glutschale(),318,0),(y0+12,AS_.obsidian(AS_.ASCHE,0),14,0)]; stelle(z,O,P=P)
    def kreis(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); a=np.arctan2(yy-cy,xx-cx); q[...,:3]=B_[2]; nn=rausch(q.shape[1],q.shape[0],7,3); q[nn>.6,:3]=B_[1]; q[(d<=40),:3]=mix(B_[2],DK,.25); q[(d<=40)&(nn>.6),:3]=B_[2]
        for r0,r1,c in ((40,37.5,KU4[1]),(35.5,33.5,GL[1]),(22,20,GL[1])): q[(d<=r0)&(d>r1),:3]=c
        for i in range(3):                                          # Dreieck im Bannkreis
            w0=i*2*np.pi/3-np.pi/2; w1=w0+2*np.pi/3
            for t in np.linspace(0,1,140): x=cx+32*((1-t)*np.cos(w0)+t*np.cos(w1)); y=cy+32*((1-t)*np.sin(w0)+t*np.sin(w1)); q[int(y)-1:int(y)+2,int(x):int(x)+2,:3]=GL[1]
        q[(d<=33)&(d>24)&(np.abs(np.sin(a*4))<.16),:3]=GL[0]; q[d<=6,:3]=GL[1]; q[d<=3.5,:3]=GL[0]
    b=rund(42,kreis)
    for p in P: liegend(z,p,b,(KU4[0],GL[3]))
    return z
def halle5(P,y0):
    z=leer(); S5=MI.STEIN_; e=y0-101; wand_(z,y0,lambda b: AS_.quader(b,0,0,W,y0,7,S5)); G5=MI.GLAS; SI=MO_.SILBER if hasattr(MO_,'SILBER') else MI.SILBER
    for i,x in enumerate((36,100,232,296)):                         # hohe Spiegel
        y=20; w,h=34,62+e; z[y-3:y+h+3,x-w//2-3:x+w//2+3,:3]=DK; z[y-2:y+h+2,x-w//2-2:x+w//2+2,:3]=SI[1]; z[y-2:y+h+2,x-w//2-2:x-w//2,:3]=SI[0]; z[y+h:y+h+2,x-w//2-2:x+w//2+2,:3]=SI[2]; m=(Y>=y)&(Y<y+h)&(X>=x-w//2)&(X<x+w//2); z[m,:3]=G5[2]; z[m&(Y>y+h*.6),:3]=G5[3]; z[m&(Y<y+h*.22),:3]=mix(G5[2],G5[1],.5); d=(X-x)+(Y-y)*.6; z[m&(((d-4)%31)<4),:3]=G5[1]; z[m&(((d-4)%31)<1),:3]=G5[0]
    rs=MI.rundspiegel(26); auf(z,rs,166-rs.shape[1]//2,14+e//3)
    for x in (68,132,200,264): b=MI.spuklampe(); auf(z,b,x-6,30+e//2); h=np.hypot(X-x,Y-41-e//2); s=(h<18)&(h>8)&((X+Y)%2==0)&(Y<y0); z[s,:3]=(z[s,:3]*.70+np.array(MO_.SPUK[1])*.30).astype(np.uint8)
    z[:8,:,:3]=MI.KAPPE[1]; z[0:2,:,:3]=MI.KAPPE[2]; z[7,:,:3]=MI.KAPPE[0]; z[8,:,:3]=DK; sockel(z,y0,S5,6); BO=MI.BODEN_['boden']; fliesen(z,y0,[BO[0],BO[1],mix(BO[1],BO[2],.5),BO[2]],32,.36,6,versatz=1); n=rausch(W,H,13,8)*.6+rausch(W,H,4,9)*.4; m=Y>y0+4; k=m&(n>.76); M=MI.BODEN_['moos']; z[k,:3]=M[1]; z[k&(n>.81),:3]=M[0]; z[k&~np.roll(k,-1,0),:3]=M[2]
    O=[(y0+14,MI.leuchter(),18,0),(y0+13,MI.leuchter(),84,0),(y0+13,MI.leuchter(),150,0),(y0+13,MI.leuchter(),318,0)]; stelle(z,O,P=P)
    VI=[hx(c) for c in ('#9a7ad0','#6a4aa8','#4a2f80')]
    def auge(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); q[...,:3]=VI[1]; q[d<=41,:3]=SI[1]; q[d<=37,:3]=VI[1]; q[(d<=37)&((xx//4+yy//4)%2==0),:3]=mix(VI[1],VI[2],.45); q[(d<=31)&(d>28.5),:3]=SI[1]
        l=np.abs(yy-cy)<14*np.clip(1-((xx-cx)/25.)**2,0,1)**.8; q[l,:3]=hx('#e8f6e0'); q[np.hypot(xx-cx,yy-cy)<11,:3]=MO_.SPUK[1]; q[np.hypot(xx-cx,yy-cy)<6,:3]=hx('#2a2240')
    b=rund(42,auge)
    for p in P: liegend(z,p,b,(SI[0],mix(VI[2],DK,.35)),tief=2)
    return z
def halle6(P,y0):
    z=leer(); G6=GO_.GRA['front']; e=y0-101; EI=GO_.EIS if hasattr(GO_,'EIS') else GE_.EIS
    def w(b): m=np.ones((b.h,b.w),bool); GE_.facetten(b,m,4,G6,26,schnee=0)
    wand_(z,y0,w)
    for x,ww,s in ((40,62,3),(292,66,9)): b=GO_.eisfall(ww,y0-2,s); auf(z,b,x-ww//2,4)
    b=np.zeros((60,60,4),np.uint8)
    for x in (92,140,196,246): bb=Bild(20,40); GO_.fackel_wand(bb,10,12); auf(z,bb.a,x-10,34+e//2); h=np.hypot(X-x,Y-46-e//2); s=(h<22)&(h>8)&((X+Y)%2==0)&(Y<y0); z[s,:3]=(z[s,:3]*.72+np.array(hx('#ffb03a'))*.28).astype(np.uint8)
    BL=GE_.BLAU; berg=lambda q,x,y: auf(q,(lambda t: (t.raster(0,0,['......a......','.....aaa.....','....aa.bb....','...aaa.bbb...','..aa.a.b.bb..','.aa.......bb.','aaaaaaabbbbbb'],{'a':(255,255,255),'b':hx('#c9dcf0')}),t)[1])(Bild(13,7)).a,x-6,y)
    for x in (116,220): banner_(z,x,12,26,52+e//2,[BL[0],BL[1],BL[2]],[(255,255,255),hx('#c9dcf0')],berg)
    r=np.random.default_rng(4); n=rausch(W,2,7,8)[0]
    for x in range(0,W): d=int(3+n[x]*9); z[:d,x,:3]=(255,255,255); z[d:d+2,x,:3]=hx('#c9dcf0')
    for x in range(4,W,9): 
        l=int(r.integers(5,17)); t=int(3+n[x]*9)
        for k in range(l): v=max(0,2-k*3//l); z[t+k,x-v:x+v+1,:3]=EI[1]; z[t+k,x-v,:3]=EI[0]
    sockel(z,y0,G6,5); BO=GO_.GRA['boden']; fliesen(z,y0,BO,34,.36,7,versatz=1)
    k=rausch(W,H*3,46,12)[::3]*.88+rausch(W,H,12,13)*.12; m=(Y>=y0+16)&(k>.57); z[m,:3]=EI[2]; z[m&(k>.63),:3]=EI[1]; z[m&(((X+Y*2)%47)<3)&(k>.60),:3]=(255,255,255); z[m&~np.roll(m,1,0),:3]=EI[3]; z[m&~np.roll(m,-1,0),:3]=(255,255,255)
    O=[(y0+13,GO_.kristallgruppe(0,34,36),20,0),(y0+12,GO_.kristallgruppe(1,30,32),88,0),(y0+12,GO_.steinthron(),150,0),(y0+13,GO_.kristallgruppe(1,34,36),316,0)]; stelle(z,O,P=P)
    def eis(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); a=np.arctan2(yy-cy,xx-cx); q[...,:3]=BO[1]; q[d<=41,:3]=BO[0]; q[(d<=41)&(d>36)&(np.abs(np.sin(a*8))<.10),:3]=BO[3]; q[d<=36,:3]=EI[3]; q[d<=34.5,:3]=EI[2]; s=np.abs(np.sin(a*3)); f=(d<=30)&((s<.13+.0*d)|((np.abs((d%11)-5)<1.6)&(s<.55)&(d>8))); q[f,:3]=(255,255,255); q[d<=4,:3]=(255,255,255)
    b=rund(42,eis)
    for p in P: liegend(z,p,b,(BO[0],BO[3]),tief=4)
    return z
def halle7(P,y0):
    z=leer(); MA,VI,GD=LI_.MA,LI_.VI,LI_.GD; e=y0-101; wand_(z,y0,lambda b: LI_.marmorwand(b,0,0,W,y0,5))
    from karte import ansicht
    # Empore mit den Leuten von unterwegs
    yb=62+e; z[6:yb,:,:3]=mix(VI[3],DK,.35); q=np.floor(np.clip((Y-14)/float(yb-14),0,1)*3+BAY[Y%4,X%4]*.9)/3.; m=(Y>=14)&(Y<yb); z[m,:3]=(z[m,:3]*(1-.30*q[m][:,None])+np.array(VI[2])*.30*q[m][:,None]).astype(np.uint8)
    N=['Dorfältester Ruben','Junge Nele','Förstersfrau Ida','Händler Kurt','Kapitänin Wilma','Alter Seebär','Reiterin Hanne','Bogner Falk','Schmiedin Runa','Aschegräber Tom','Seherin Alma','Grufti Odo','Bergwacht Silke','Alter Wirt','Alte Marta','Kind Pim']
    for reihe,(yy,off,t) in enumerate(((yb-14,11,.42),(yb-1,0,.16))):
        for i in range(16): 
            b,mi=ansicht(N[(i*5+reihe*7)%16],'v'); auf(z,dunst(b,VI[3],t),int(i*22+off-mi),yy-b.shape[0]+9)
    z[yb:yb+13,:,:3]=MA[1]; z[yb:yb+2,:,:3]=GD[1]; z[yb,:,:3]=GD[0]; z[yb+2,:,:3]=GD[3]; z[yb+11:yb+13,:,:3]=GD[2]; z[yb+13,:,:3]=MA[3]
    for x in range(3,W,9): z[yb+4:yb+10,x:x+4,:3]=MA[0]; z[yb+4:yb+10,x+3,:3]=MA[2]; z[yb+4:yb+10,x+4:x+9,:3]=mix(MA[3],VI[3],.35)
    for x in range(30,W,68): banner_(z,x,yb+4,22,24,[VI[0],VI[1],VI[2]],[GD[0],GD[1]],'krone')
    for i,x in enumerate((-2,64,132,200,268,334)):                  # Saeulen in den Farben der Gebiete
        b=Bild(20,y0+2); LI_.saeule(b,10,6,y0-1,LI_.REG[i+(1 if i>2 else 0)],14,True,None); b.kontur(DK); auf(z,b.a,x-10,0)
    for x in range(0,W):                                            # Vorhang
        d=int(9+5*np.abs(np.sin(x*np.pi/68.+1.4))); k=x%8; z[:d,x,:3]=VI[1] if k<4 else VI[2] if k<7 else VI[3]; z[d:d+2,x,:3]=GD[1]
    sockel(z,y0,[GD[0],MA[1],MA[2],GD[2]],5); w=LI_.LIGA['weg']; fliesen(z,y0,[w[0],mix(w[0],w[1],.6),mix(w[1],w[2],.75),mix(w[2],w[3],.3)],30,.36,8,schach=True)
    O=[(y0+13,LO_.feuerschale(4),16,0),(y0+13,LO_.feuerschale(2),98,0),(y0+13,LO_.feuerschale(5),166,0),(y0+13,LO_.feuerschale(0),318,0)]; stelle(z,O,P=P)
    def wappen(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); q[...,:3]=VI[1]
        for r_,c in ((41,GD[1]),(38,VI[1]),(33,GD[1]),(31.5,VI[2])): q[d<=r_,:3]=c
        a=np.arctan2(yy-cy,xx-cx); q[(d<=38)&(d>33)&(np.floor(a/np.pi*12)%2==0),:3]=GD[0]; q[(d<=31.5)&((xx//3+yy//3)%2==0),:3]=mix(VI[1],VI[2],.5)
        for j,l in enumerate(K13):
            for i,c in enumerate(l):
                if c!='.': q[cy-13+j*4:cy-9+j*4,cx-19+i*3:cx-16+i*3,:3]={'G':GD[1],'g':GD[2],'R':hx('#ef6a80'),'b':hx('#9fe0f4')}[c]
    b=rund(42,wappen)
    for p in P: liegend(z,p,b,(GD[0],GD[3]))
    return z
# ------------------------------------------------------------------ Hoehle und Pfad der Krone
def hoehle_(P,y0):
    z=leer(); F=HOEHLE['fels']; e=y0-101; FR=HOEHLE['front']; wand_(z,y0,lambda b: GE_.facetten(b,np.ones((b.h,b.w),bool),6,FR,24,schnee=0)); r=np.random.default_rng(6); OB=HOEHLE['oben']
    # Decke mit Tropfsteinen
    n=rausch(W,2,15,4)[0]; n2=rausch(W,2,5,5)[0]; d=(9+n*20+n2*5).astype(int); m=Y<d[X]; z[m,:3]=OB[2]; z[m&(rausch(W,H,9,6)>.6),:3]=OB[1]; z[(Y>=d[X])&(Y<d[X]+2),:3]=DK
    for x in (22,58,88,140,176,214,262,300):
        l=int(r.integers(16,38)); b=int(r.integers(4,7)); y1=int(d[x])
        for k in range(-3,l): w=max(0,int(round(b*(1-max(0,k)/l)**.8))); z[y1+k,max(0,x-w-1):x+w+2,:3]=DK; z[y1+k,max(0,x-w):x+w+1,:3]=OB[1]; z[y1+k,max(0,x-w):max(0,x-w//3),:3]=OB[0]
    b=Bild(90,26); malerei(b,8,6); a=b.a; q=np.nonzero(a[...,3]); 
    if len(q[0]): a=a[q[0].min():q[0].max()+1,q[1].min():q[1].max()+1]; a=np.kron(a[...,:],np.ones((2,2,1),np.uint8)); auf(z,a,168-a.shape[1]//2,46+e//2)
    KRF=[('#c9f7ff','#6fd0e0','#2f8fb8'),('#f0d8ff','#b98cf0','#7a52b8')]
    for i,x in enumerate((30,120,238,304)):                         # leuchtende Kristalle an der Wand
        c=[hx(q_) for q_ in KRF[i%2]]; y=74+e+(i*7)%12; h=np.hypot(X-x,(Y-y+6)*1.1); s_=(h<30)&((X+Y)%2==0)&(Y<y0); z[s_,:3]=(z[s_,:3]*.66+np.array(c[1])*.34).astype(np.uint8); s_=(h<17)&(Y<y0); z[s_,:3]=(z[s_,:3]*.72+np.array(c[1])*.28).astype(np.uint8)
        bb=Bild(26,26); [[bb.r(12+dx-w//2+int(nei*(ho-j)),24-j,max(1,int(w*min(1,(ho-j)/5.))),1,c[1]) or bb.p(12+dx-w//2+int(nei*(ho-j)),24-j,c[0]) or bb.p(12+dx+w//2-1+int(nei*(ho-j)),24-j,c[2]) for j in range(ho)] for dx,w,ho,nei in ((-6,4,11,-.15),(6,4,13,.15),(0,6,20,0))]; bb.kontur(DK); auf(z,bb.a,x-13,y-20)
    sockel(z,y0,[FR[1],FR[2],FR[3],DK],4); BO=HOEHLE['boden']; n=boden(z,y0,[mix(BO[0],BO[1],.4),BO[1],BO[2],BO[3]],31,saum=False); u,v=schraege(y0); dd=spaltnetz(7,70)[v,u]; k=(Y>y0+6)&(dd<2.4); z[k,:3]=mix(BO[2],BO[3],.7)
    st=dict(MOOS); O=[(y0+11,fels(HOEHLE,2,moos=False),18,0),(y0+13,fels(HOEHLE,5,moos=False),82,0),(y0+10,fels(HOEHLE,7,moos=False),150,0),(y0+12,fels(HOEHLE,3,moos=False),318,0)]; stelle(z,O,P=P); f=frei_von(P)
    for i,p in enumerate(P):
        q=ellipse(*p,i+2,.04); a=rausch(W,H,12,i+4)*.6+rausch(W,H,4,i+5)*.4; z[(q<=1.10)&(Y>p[1]-p[3]*.3),:3]=DK; z[q<=1.03,:3]=BO[3]; z[q<=.97,:3]=BO[0]; z[(q<=.97)&(a>.58),:3]=mix(BO[0],(255,240,220),.35); z[(q<=.97)&(a<.36),:3]=mix(BO[0],BO[1],.6)
    for x,y in ((200,154),(30,170),(306,206),(220,212),(140,144),(120,158)):
        if f(x,y,.08): pilz_(z,x,y)
    for y,x,a in streue(r,60,y0+8,f,(14,22,30)): 
        if x>3 and x<W-6: z[y,x:x+3+a,:3]=BO[3]; z[y-1,x:x+2+a,:3]=BO[0]
    return z
def pfad(P,y0):
    z=leer(); s=LO_.sternenmeer(H,W); z[...,:3]=s[...,:3]; VI=[hx(c) for c in ('#e6d8ff','#b79ce8','#8a6cc8','#5a4298')]; r=np.random.default_rng(8)
    c=(P[0][0]+P[1][0])//2 if len(P)>2 else 166; ST=LI_.MA
    for x,y,g,id in ((60,y0-14,46,'silvarion'),(118,y0-24,40,'voltrex'))+(((252,y0-24,40,'umbrakor'),(308,y0-14,44,'aeternis')) if len(P)<3 else ((322,y0-22,38,'aeternis'),)):     # die vier Abbilder am Himmel
        try: b=LO_.geist(id,g); auf(z,b,x-b.shape[1]//2,y-b.shape[0])
        except Exception as ex: print(id,ex)
    # die Krone aus Licht
    GD=LI_.GD; kx,ky=c+(6 if len(P)<3 else 0),16
    for i in range(16): w=i*np.pi/8; [z.__setitem__((slice(int(ky+10+np.sin(w)*t),int(ky+10+np.sin(w)*t)+1),slice(int(kx+np.cos(w)*t),int(kx+np.cos(w)*t)+1),slice(0,3)),mix(GD[0],VI[1],.35)) for t in range(30,40+(i%2)*8,2) if 0<=ky+10+np.sin(w)*t<H]
    b=Bild(41,25)
    for j,l in enumerate(K13):
        for i,q in enumerate(l):
            if q!='.': b.r(1+i*3,1+j*3,3,3,{'G':GD[1],'g':GD[2],'R':hx('#f7a8c8'),'b':hx('#c8f4ff')}[q]); q=='G' and b.r(1+i*3,1+j*3,3,1,GD[0])
    b.kontur(hx('#6a3f7a')); auf(z,b.a,kx-20,ky)
    # Wolkenmeer am Horizont, davor die Himmelsinsel
    WO=[hx(q) for q in ('#f3e8ff','#cdb8f0','#a088d8')]; wolke(z,-6,y0+3,[(0,-5,10),(18,-9,14),(38,-6,11),(56,-3,8)],WO); wolke(z,86,y0+3,[(0,-3,8),(16,-7,12),(34,-9,13),(52,-4,9)],WO); wolke(z,182,y0+3,[(0,-4,9),(17,-8,13),(36,-6,11),(54,-3,8)],WO); wolke(z,266,y0+3,[(0,-5,10),(18,-9,14),(38,-7,12),(58,-4,9)],WO)
    G=[hx(q) for q in ('#cdf4dc','#9fdcc4','#83c8b4','#5a9f9a')]; k=y0+3+3*np.sin(X*.04)+2*np.sin(X*.11+1); m=Y>=k; q=z.copy(); boden(z,y0,[mix(G[1],G[0],.55),G[1],G[2],G[3]],27,saum=False); z[~m]=q[~m]; z[(Y>=k)&(Y<k+2),:3]=G[0]; z[(Y>=k-2)&(Y<k),:3]=hx('#4a3f86')
    f=frei_von(P); F=[hx('#eafff2'),mix(G[3],G[2],.4),hx('#417f84')]
    # Steinweg zwischen den Plaetzen
    a,b_=np.array(P[-1][:2] if len(P)<3 else (104,212)),np.array(P[0][:2] if len(P)<3 else (226,102))
    for i,t_ in enumerate(np.linspace(.14,.88,9)):
        x=int(a[0]+(b_[0]-a[0])*t_+26*np.sin(t_*np.pi)); y=int(a[1]+(b_[1]-a[1])*t_); g=1.25-.75*t_; e=np.hypot((X-x)/(13*g),(Y-y)/(5.*g)); 
        if f(x,y,.05): z[(np.hypot((X-x)/(13*g),(Y-y-2)/(5.*g))<=1),:3]=ST[3]; z[e<=1,:3]=ST[1]; z[(e<=1)&(X+Y*2<x+y*2),:3]=ST[0]
    for i,p in enumerate(P):
        def auge(q,cx,cy):
            yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); w=np.arctan2(yy-cy,xx-cx); q[...,:3]=ST[1]; q[rausch(q.shape[1],q.shape[0],8,3)>.6,:3]=ST[0]; q[(d<=39)&(d>36),:3]=GD[1]; q[(d<=36)&(np.abs(np.sin(w*4))<.05),:3]=ST[3]; q[(d<=27)&(d>25),:3]=GD[2]; l=np.abs(yy-cy)<12*np.clip(1-((xx-cx)/22.)**2,0,1)**.8; q[l,:3]=hx('#4a3f86'); q[np.hypot(xx-cx,yy-cy)<9,:3]=GD[1]; q[np.hypot(xx-cx,yy-cy)<4,:3]=(255,255,255)
        liegend(z,p,rund(42,auge),(ST[0],ST[3]),tief=4)
    for y,x,a_ in streue(r,220,y0+9,f,(7,12,20)): gras_(z,x,y,a_,F)
    BL=[(255,255,255),GD[1],hx('#d8b8ff'),hx('#a8e8ff')]
    for i in range(46):
        y=int(y0+10+(H-y0-20)*r.random()); x=int(r.integers(3,W-3))
        if f(x,y,.1): blume(z,x,y,0 if y<y0+46 else 1,BL[i%4])
    return z
KP.NAMEN['mooshain_hoehle']='hoehle_'; KP.hoehle_=hoehle_; KP.NAMEN['pfad_der_krone']='pfad'; KP.pfad=pfad
def archiv_(P,y0):
    """Archiv der Ahnen: Buecherwaende bis zur Decke, zwischen ihnen die Nacht"""
    z=leer(); A=LO_.ARC; e=y0-101; wand_(z,y0,lambda b: mauerstein(b,0,0,W,y0,A['front'],9)); GD=LI_.GD; VI=LI_.VI
    for i,x in enumerate((0,62,198,260)):                           # Regale
        b=Bild(62,y0-6); [LO_.buecherwand(b,3,59,yy,yy+30,i*7+yy) for yy in range(6,y0-34,30)]; m=b.a[...,3]==0; b.a[m]=(*hx('#4a3040'),255); b.r(0,0,62,5,hx('#8a5a3c')); b.r(0,0,62,1,hx('#c08a58')); b.r(0,5,62,1,DK); b.r(0,0,3,y0-6,hx('#7a4f38')); b.r(59,0,3,y0-6,hx('#5a3a30')); b.kontur(DK); auf(z,b.a,x+3,4)
    bogen(z,166,14,44,70+e,[hx(c) for c in ('#ffe9a8','#d99a35','#94602a')],('#241c4a','#2d2458','#3a2f6e','#4a3c86','#6a55a6')); r=np.random.default_rng(4)
    for _ in range(26): x,y=int(r.integers(147,185)),int(r.integers(20,82+e)); z[y,x,:3]=(255,255,255) if r.random()<.5 else hx('#ffe9a8')
    sockel(z,y0,[hx('#c08a58'),hx('#8a5a3c'),hx('#5a3a30'),DK],5); PK=LO_.PARK; dielen(z,y0,PK,13,8)
    t_=np.clip((Y-y0)/float(H-y0),0,1); s_=.45+.90*t_; u=np.abs((X-166)/s_); m=(Y>=y0+4)&(u<46); z[m,:3]=VI[1]; z[m&(((X//3)+(Y//2))%2==0),:3]=mix(VI[1],VI[2],.35); z[m&(u>41),:3]=GD[1]; z[m&(u>41)&(u<42.2),:3]=VI[3]; z[m&(u>45),:3]=GD[3]
    for x in (31,93,229,291): lichtfleck(z,x,y0,12,'#ffd890',.4,30,0.)
    O=[(y0+12,LO_.lesepult(),24,0),(y0+13,GE_.steinbild('voltrex',40,schnee=False),62,0),(y0+13,GE_.steinbild('silvarion',40,schnee=False),124,0),(y0+12,LO_.lesepult(True),318,0)]; stelle(z,O,P=P)
    def auge(q,cx,cy):
        yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]]; d=np.hypot(xx-cx,yy-cy); q[...,:3]=GD[1]; q[d<=39,:3]=hx('#1f1a40'); q[(d<=36)&(d>33.5),:3]=GD[1]; l=np.abs(yy-cy)<17*np.clip(1-((xx-cx)/29.)**2,0,1)**.8; q[l,:3]=hx('#fff6dc'); q[np.hypot(xx-cx,yy-cy)<13,:3]=GD[1]; q[np.hypot(xx-cx,yy-cy)<7,:3]=hx('#1f1a40')
    for p in P: liegend(z,p,rund(42,auge),(GD[0],GD[3]),tief=2)
    return z
KP.NAMEN['meisterstadt_archiv']='archiv_'; KP.archiv_=archiv_
for i in range(8): KP.NAMEN[f'halle{i}']=f'halle{i}'; setattr(KP,f'halle{i}',globals()[f'halle{i}'])
if __name__=='__main__':
    import sys; L=[]
    for a in sys.argv[1:]: d=a.endswith('_2'); n=a[:-2] if d else a; L.append(globals()[n](DOPPEL if d else EINZEL,82 if d else 101))
    n=len(L); W_=np.concatenate([np.concatenate([z,np.zeros((H,4,4),np.uint8)],1) for z in L],1); k=3 if n==1 else 2; Image.fromarray(W_[...,:3]).resize((W_.shape[1]*k,H*k),Image.NEAREST).save('ansicht.png'); print([len(np.unique(z[...,:3].reshape(-1,3),axis=0)) for z in L],'Farben')
