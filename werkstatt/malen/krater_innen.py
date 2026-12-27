"""Kraterhalle von innen: das Labor der Kraterhexe, davor das Lavafeld aus 40 Platten. Grundriss aus der Fassung mit 735.048 Bytes"""
from innen import *
from asche import *
from asche_orte import FELSD
from haus import krone,schraeg
from kuestenbau import LI,PAP
KB=C_=f4('#a99cae','#8a7d92','#6f6379','#4c4256')
HEISS={'q':f4('#fff6c0','#ffd35a','#ff9434','#e0502a','#8f2a2a'),'r':f4('#ffe0a0','#ff9a4a','#ee5a2e','#b8302c','#6a1f2c'),'s':f4('#ffc8fa','#e874e0','#b23ec6','#762b9c','#3d1a5e')}
# Ein Zeichen je Takt. Platten mit demselben Zeichen gluehen immer gleichzeitig
ZEICHEN={'q':['.....a.....','....aaa....','....aaa....','...aa.aa...','...aa.aa...','..aa...aa..','..aa.a.aa..','.aa.aaa.aa.','.aa.aaa.aa.','.aaa.a.aaa.','..aaaaaaa..','....aaa....'],
         'r':['...........','.aaa...aaa.','aa.aa.aa.aa','a...aaa...a','...........','.aaa...aaa.','aa.aa.aa.aa','a...aaa...a','...........','.aaa...aaa.','aa.aa.aa.aa','a...aaa...a'],
         's':['.....a.....','....aaa....','...aa.aa...','..aa...aa..','.aa..a..aa.','aa..aaa..aa','.aa..a..aa.','..aa...aa..','...aa.aa...','....aaa....','.....a.....','...........']}
def platte_form(rand=1.5):
    Y,X=np.mgrid[0:44,0:44]; return (np.abs((X-21.5)/(22-rand))**7+np.abs((Y-21.5)/(22-rand))**7)<=1
def glutplatte(z,zustand='kalt',seed=0):
    """Platte aus zwei mal zwei Feldern. kalt: traegt. bald: Risse leuchten, gleich wird sie heiss. heiss, heiss2: gluehend, zwei Bilder"""
    b=np.zeros((44,44,4),np.uint8); b[...,3]=255; b[...,:3]=hx('#2a1a24'); m=platte_form(); H=HEISS[z]; Y,X=np.mgrid[0:44,0:44]; n=rausch(44,44,9,seed+3)*.6+rausch(44,44,4,seed+4)*.4; r=np.random.default_rng((7,33)[seed%2]); P=r.uniform(3,41,(9,2)); d=np.sort(np.stack([np.hypot(X-a,Y-c) for a,c in P]),0); riss=m&(d[1]-d[0]<1.15); e=distance_transform_edt(np.pad(m,1))[1:-1,1:-1]; zz=np.zeros((44,44),bool)
    for y,l in enumerate(ZEICHEN[z]):
        for x,c in enumerate(l):
            if c=='a': zz[10+y*2:12+y*2,11+x*2:13+x*2]=True
    if zustand in('kalt','bald'):
        S=f4('#8d7f8c','#6e6170','#594d5e','#3f3547'); b[m,:3]=S[1]; b[m&(n>.62),:3]=mix(S[1],S[0],.35); b[m&(n<.36),:3]=S[2]; b[m&(e<=2)&(X+Y<44),:3]=S[0]; b[m&(e<=2)&(X+Y>=44),:3]=S[3]; b[m&(e<=1),:3]=S[3]; b[riss&(e>2),:3]=S[3]
        b[zz&m,:3]=mix(H[2],S[2],.42); u=zz&~np.roll(zz,1,0); b[u&m,:3]=mix(H[3],S[3],.45)
        if zustand=='bald': b[riss&(e>1),:3]=H[1]; k=m&(e<=3)&(e>1); b[k,:3]=H[2]; b[m&(e<=1.5),:3]=H[1]; b[zz&m,:3]=H[1]; b[u&m,:3]=H[0]; w=m&~riss&(np.roll(riss,1,0)|np.roll(riss,-1,0)|np.roll(riss,1,1)|np.roll(riss,-1,1))&(e>3); b[w,:3]=H[3]
    else:
        p=.0 if zustand=='heiss' else .28; q=(n+p*.35)%1.0; b[m,:3]=H[3]; b[m&(q>.34),:3]=H[2]; b[m&(q>.52),:3]=H[1]; b[m&(q>.68),:3]=H[0]; b[m&(e<=2),:3]=H[4]; b[m&(e>2)&(e<=3),:3]=H[1]; o=2 if p else 0
        for x,y,rr in ((10+o,12,3.4),(31-o,30,3.8),(13,33-o,2.6),(33,11+o,2.4)): k=np.hypot(X-x,(Y-y)*1.2); b[m&(k<=rr),:3]=mix(H[4],DK,.25); b[m&(k<=rr)&(Y<y-rr*.3),:3]=mix(H[3],DK,.1)
        k=np.hypot(X-22,Y-20+o); b[m&(k<=3.4),:3]=H[1]; b[m&(k<=2.2),:3]=H[0]
    b[~m,:3]=hx('#24161f'); return b
def lavaloch(phase=0,seed=0):
    """fluessige Lava, die nie abkuehlt. Schwarzer, zackiger Rand, damit man sie nie mit einer Platte verwechselt"""
    b=np.zeros((44,44,4),np.uint8); b[...,3]=255; Y,X=np.mgrid[0:44,0:44]; a=np.arctan2(Y-21.5,X-21.5); n=rausch(44,44,10,seed+1)*.6+rausch(44,44,4,seed+2)*.4; q=np.hypot(X-21.5,Y-21.5)/(20.4+1.8*np.sin(a*5+seed)+(n-.5)*4); b[...,:3]=hx('#24161f'); k=q<=1.12; b[k,:3]=hx('#4a3038'); b[(q<=1.02),:3]=GLUT[4]; m=q<=.94; p=(n+phase*.17)%1.0; b[m,:3]=GLUT[3]; b[m&(p>.36),:3]=GLUT[2]; b[m&(p>.54),:3]=GLUT[1]; b[m&(p>.70),:3]=GLUT[0]
    for i,(x,y) in enumerate(((15,16),(28,27),(27,13),(14,30))):
        rr=(1.5,3,4.2)[(i+int(phase*2))%3]; k=np.hypot(X-x,(Y-y)*1.15); b[m&(k<=rr),:3]=GLUT[1]; b[m&(k<=rr)&(k>rr-1.1),:3]=GLUT[3]; b[m&(k<=rr*.4)&(X+Y<x+y+1),:3]=GLUT[0]
    return b
def felsplatte(seed=0):
    """heller, fester Stein. Hier ist man immer sicher"""
    b=np.zeros((44,44,4),np.uint8); b[...,3]=255; b[...,:3]=hx('#24161f'); m=platte_form(.8); S=f4('#f4eadc','#dccfc0','#bdaea6','#8a7b80'); Y,X=np.mgrid[0:44,0:44]; n=rausch(44,44,8,seed+3)*.6+rausch(44,44,4,seed+4)*.4; e=distance_transform_edt(np.pad(m,1))[1:-1,1:-1]; b[m,:3]=S[1]; b[m&(n>.62),:3]=mix(S[1],S[0],.55); b[m&(n<.34),:3]=mix(S[1],S[2],.45); b[m&(e<=3)&(X+Y<44),:3]=S[0]; b[m&(e<=3)&(X+Y>=44),:3]=S[2]; b[m&(Y>=40),:3]=S[3]; b[m&((X==21)|(X==22))&(e>4),:3]=S[2]; b[m&((Y==21)|(Y==22))&(e>4),:3]=S[2]
    for x,y in ((8,8),(35,8),(8,34),(35,34)): b[y-1:y+2,x-1:x+2,:3]=KU[1]; b[y-1,x-1,:3]=KU[0]; b[y+1,x+1,:3]=KU[3]
    return b
def felder():
    """alle 40 Platten: linke obere Ecke in Feldern und Zeichen"""
    R=ORTE['halle4']['rows']; return [(x,y,R[y][x]) for y in range(4,12,2) for x in range(1,21,2)]
def wechsel(x,y):
    """zwei Ausfuehrungen im Schachbrett, damit sich das Muster nicht wiederholt"""
    return ((x-1)//2+(y-4)//2)%2
def kessel():
    """der grosse Tiegel, an dem Glut forscht. Passt ganz zwischen Bildrand und Hexe"""
    W,H=76,48; b=Bild(W,H); g=H-2; Y,X=np.mgrid[0:H,0:W]; E=f4('#8a93a6','#5f687c','#3e4558','#272b3c'); cx=38
    b.raster(22,g-9,['..aa..aba.aba.aa..aba.aba..aa.aba','aba.abaabba.aba.abaabba.abaabbaa.','abbaabbabbbaabbaabbabbbaabbabbba.','abbbabcbbcbbabcbabcbbcbbabcbbcba.','abcbbbccccbbbccbbbccccbbbcccccba.','.abbcccccbbcccccbbcccccbbccccba..','..aabbbbbbbbbbbbbbbbbbbbbbbbaa...'],{'a':GLUT[3],'b':GLUT[2],'c':GLUT[0]})
    q=((X-cx+.5)/27)**2+((Y-21)/17)**2; m=(q<=1)&(Y>=17); b.a[m]=(*E[1],255); l=-(X-cx)/27*.8-(Y-21)/17*.5; b.a[m&(l>.45)]=(*E[0],255); b.a[m&(l<-.20)]=(*E[2],255); b.a[m&(l<-.62)]=(*E[3],255); [b.r(x,g-8,5,8,E[2]) or b.r(x,g-8,2,8,E[1]) for x in (15,56)]
    q=((X-cx+.5)/30)**2+((Y-17)/7)**2; b.a[q<=1]=(*KU[1],255); b.a[(q<=1)&(X<cx-6)]=(*KU[0],255); b.a[(q<=1)&(X>cx+12)]=(*KU[2],255); b.a[(((X-cx+.5)/26)**2+((Y-17)/4.8)**2)<=1]=(*GLUT[3],255); b.a[(((X-cx+.5)/24)**2+((Y-17.5)/3.8)**2)<=1]=(*GLUT[1],255); n=rausch(W,H,5,4); k=(((X-cx+.5)/22)**2+((Y-17.5)/3)**2)<=1; b.a[k&(n>.55)]=(*GLUT[0],255)
    for x,y,rr in ((25,13,4),(44,10,5),(53,15,3),(35,6,3),(29,4,1.5),(48,4,1.5)): q=np.hypot(X-x,Y-y); b.a[q<=rr]=(*GLUT[2],255); b.a[q<=rr-1]=(*GLUT[1],255); b.a[(q<=rr-1)&(X+Y<x+y-1)]=(*GLUT[0],255)
    for x in (9,65): b.r(x,19,3,8,KU[1]); b.r(x-1,25,5,3,KU[2])
    b.kontur(DK); return b.a
FARBEN=[f4('#c8ffd0','#5fd07a','#2f8a4f'),f4('#d8c4ff','#9a6ee0','#5f3f9c'),f4('#ffd0b0','#ff8a4a','#b8482a'),f4('#c4f4ff','#5fc4e4','#2f7fa8'),f4('#ffe9a0','#f0c040','#a87a20'),f4('#ffc4e0','#e86aa8','#983a68')]
def flasche(b,x,y,i,art=0):
    f=FARBEN[i%6]; G_=hx('#e8f4f8'); 
    if art==0: b.r(x+2,y,2,3,G_); b.r(x,y+3,6,6,f[1]); b.r(x,y+3,2,3,f[0]); b.r(x+4,y+5,2,4,f[2]); b.r(x+1,y-1,4,1,hx('#b98a5c'))
    elif art==1: b.r(x+1,y,3,9,f[1]); b.r(x+1,y,1,9,f[0]); b.r(x+1,y,3,3,G_); b.r(x,y-1,5,1,hx('#b98a5c'))
    else: b.r(x+2,y+1,2,3,G_); [b.r(x+2-j//2,y+4+j,2+(j//2)*2,1,f[1] if j<4 else f[2]) for j in range(5)]; b.r(x+1,y,4,1,hx('#b98a5c'))
def alchemieregal(seed=1):
    W,H=66,50; b=Bild(W,H); g=H-2; b.r(2,3,62,g-3,HOLZ[2]); b.r(2,3,62,3,HOLZ[0]); r=np.random.default_rng(seed)
    for k,y in enumerate((8,21,34)):
        b.r(4,y,58,11,hx('#2a1c26')); x=6
        while x<56:
            q=r.random()
            if q<.72: flasche(b,x,y+1,int(r.integers(6)),int(r.integers(3))); x+=8
            else: w=int(r.integers(3,5)); [b.r(x+j*w,y+3,w-1,8,FARBEN[int(r.integers(6))][2]) for j in range(2)]; x+=2*w+2
        b.r(2,y+11,62,2,HOLZ[1]); b.r(2,y+11,62,1,HOLZ[0])
    b.kontur(DK); return b.a
def labortisch():
    """Destille, Buch und Moerser"""
    W,H=66,52; b=Bild(W,H); g=H-2; Y,X=np.mgrid[0:H,0:W]; b.r(3,g-20,60,6,HOLZ[1]); b.r(3,g-20,60,2,HOLZ[0]); [b.r(x,g-14,5,14,HOLZ[1]) or b.r(x,g-14,2,14,HOLZ[0]) for x in (6,55)]; b.r(11,g-12,44,3,HOLZ[2]); f=FARBEN[1]
    q=np.hypot(X-17,Y-(g-29)); b.a[q<=8]=(*hx('#e8f4f8'),255); b.a[(q<=7)&(Y>g-31)]=(*f[1],255); b.a[(q<=7)&(Y>g-31)&(X<14)]=(*f[0],255); b.a[(q<=7)&(X>20)&(Y>g-29)]=(*f[2],255); b.r(15,g-42,4,7,hx('#cfe4ee')); [b.p(19+i,g-42+int(i*.55),hx('#e8f4f8')) or b.p(19+i,g-41+int(i*.55),hx('#9fc4d4')) for i in range(17)]; b.r(34,g-33,7,13,hx('#e8f4f8')); b.r(35,g-27,5,6,FARBEN[0][1]); b.r(35,g-27,2,6,FARBEN[0][0]); b.raster(13,g-22,['.a.a.','ababa'],{'a':GLUT[3],'b':GLUT[1]})
    b.r(45,g-25,8,5,hx('#fff6e0')); b.r(53,g-25,8,5,hx('#e6d6b4')); b.r(52,g-26,1,6,hx('#a8906a')); [b.r(47,y,5,1,hx('#8f4044')) or b.r(54,y,5,1,hx('#8a7a6a')) for y in (g-24,g-22)]; b.kontur(DK); return b.a
HALLE4_SPERR=[[x,1] for x in (2,3,4,9,10,11,16,17,18)]+[[1,12],[20,12],[1,16],[20,16]]
def kraterhalle_innen(hauptfigur=None,leute_an=True,ebenen=False,stand=dict(q='heiss',r='bald',s='kalt')):
    o=ORTE['halle4']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=hallenboden(rows,dict(boden=KB),seed=7); w=np.kron(np.array([[c=='B' for c in q] for q in rows]),np.ones((T,T)))>0
    # Bannkreis aus Kupfer vor dem Tiegel
    q=np.hypot(X-(10*T+11),(Y-(2*T+20))*1.7); [z.__setitem__(((q<=a)&(q>a-d)&(Y>=T)&(Y<4*T-3),slice(0,3)),c) for a,d,c in ((56,2.2,KU[1]),(53.5,1,KU[3]),(44,1.4,KU[2]))]
    z[4*T-4:12*T+4,T:21*T,:3]=hx('#24161f')
    for y,c in ((4*T-4,KU[0]),(4*T-3,KU[1]),(4*T-2,KU[2]),(4*T-1,KU[3]),(12*T,KU[0]),(12*T+1,KU[1]),(12*T+2,KU[2]),(12*T+3,KU[3])): z[y,T:21*T,:3]=c
    for i,(x,y,c) in enumerate(felder()): z[y*T:(y+2)*T,x*T:(x+2)*T]=felsplatte(i) if c=='F' else lavaloch(0,1+wechsel(x,y)) if c=='L' else glutplatte(c,'kalt' if ebenen else stand[c],wechsel(x,y))
    k=rausch(B,H,9,21)*.6+rausch(B,H,4,22)*.4; d=distance_transform_edt(~w); w2=w|((d<np.clip((k-.42)*13,0,4))&((Y<4*T-6)|(Y>12*T+6))); w2[16*T:17*T,9*T+4:13*T-4]=False; w2&=~((Y<T+8)&(Y>=T)&(X>T+3)&(X<21*T-3)); s=(~w2)&(np.roll(w2,4,1)|np.roll(w2,5,0)); z[s,:3]=(z[s,:3]*.74).astype(np.uint8); dk=felsdecke(H,B,FELSD,9,16); z[w2,:3]=dk[w2]; di=distance_transform_edt(np.pad(w2,1,constant_values=True))[1:-1,1:-1]; z[w2&(di<=3.2),:3]=FELSD[0]; z[w2&(di<=1.01),:3]=DK
    adern=w2&(np.abs(rausch(B,H,17,33)-.5)<.022)&(di>4)&(Y>3*T)&(Y<13*T); z[adern,:3]=GLUT[2]; z[np.roll(adern,1,0)&w2&~adern,:3]=GLUT[4]; gl=w2&(di<=5)&(Y>4*T)&(Y<12*T); z[gl,:3]=(z[gl,:3]*.6+np.array(GLUT[3])*.4).astype(np.uint8)
    O=[]; b=Bild(B,HOCHW+4); quader(b,0,10,B,HOCHW-6,3,[mix(c,FELSD[1],.25) for c in BAS]); b.r(0,8,B,3,KU[1]); b.r(0,8,B,1,KU[0]); b.r(0,HOCHW,B,4,FELSD[3]); [ofenfenster(b,x,14,13,12) for x in (128,142+6,B-128-13-20,B-128-13)]
    for x in (100,170,B-171,B-101): b.r(x-1,18,4,9,DK); b.r(x,19,2,7,HOLZ[1]); b.raster(x-3,10,['...a....','..aa.a..','.aabbaa.','.abccba.','.abccba.','..abba..'],{'a':GLUT[3],'b':GLUT[2],'c':GLUT[0]})
    O.append([T-4,b.a,0,T-HOCHW+1,0,0]); z[T-4:T+3,T:21*T,:3]=(z[T-4:T+3,T:21*T,:3]*.72).astype(np.uint8)
    t_=kessel(); O.append([2*T-1,t_,10*T+11-38,2*T-1-t_.shape[0]+2,26,5]); a=alchemieregal(); O.append([2*T+3,a,2*T,2*T+3-a.shape[0]+2,0,0]); l=labortisch(); O.append([2*T+2,l,16*T,2*T+2-l.shape[0]+2,28,4])
    for x,y in ((1,12),(20,12),(1,16),(20,16)): g=glutschale(); O.append([(y+1)*T-3,g,x*T+11-g.shape[1]//2,(y+1)*T-g.shape[0]-1,7,3]); lichtschein_(z,x*T+11,(y+1)*T-4,28)
    z[16*T+1:17*T,10*T+2:12*T-2,:3]=hx('#641f2c'); z[16*T+3:17*T-2,10*T+4:12*T-4,:3]=hx('#a8372a'); pfeil(z,11*T,17*T-7,'s'); z[17*T:,10*T:12*T,:3]=hx('#fff0d0')
    if ebenen: return z,O
    if leute_an:
        for q_ in o['trainer']: b,m=figurbild(q_['name']); x,y=q_['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,36)+1,int(u)-2,rx,ry,.74)
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
if __name__=='__main__':
    z=kraterhalle_innen(hauptfigur=(haupt('m','r',muetze=True),16,8,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
