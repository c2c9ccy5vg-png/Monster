"""Kristallkueste: das Gestrandete Wrack und die Kuestenhalle von innen"""
from innen import *
from kueste import *
from kuestenbau import *
from PIL import ImageDraw
ALT=C('#bda286','#93775f','#694f43','#43332f')
def flaeche(W,H,*P):
    im=Image.new('L',(W,H)); ImageDraw.Draw(im).polygon([tuple(p) for p in P],fill=255); return np.array(im)>0
def planken(b,m,f,ob,h=6,seed=1,luecken=.0):
    """Planken folgen der Linie ob(x). luecken: Anteil fehlender Bretter"""
    r=np.random.default_rng(seed); n=rausch(b.w,b.h,7,seed); fehlt={int(q) for q in r.integers(0,14,int(luecken*14))}
    for y,x in np.argwhere(m):
        q=y-ob(x); k=int(q//h); u=int(q%h); fuge=(k*31+seed*7)%37
        if k in fehlt and (x*3+k*50)%97<38: b.p(x,y,mix(f[3],DK,.55)); continue
        b.p(x,y,f[0] if u==0 else f[3] if u==h-1 else f[2] if (x+fuge)%37==0 else f[1] if n[y,x]<.62 else mix(f[1],f[2],.5))
def heck():
    """hintere Haelfte des Schiffs, an der Bruchstelle offen. Man sieht in den Laderaum"""
    W,H=118,120; b=Bild(W,H); g=H-3; m0=59; T_=C('#6aa39f','#45807f','#2f5c62','#1f4048')
    # Rueckwand und Boden des Laderaums
    b.a[flaeche(W,H,(m0-34,g+1),(m0-40,g-20),(m0-44,g-44),(m0-40,g-66),(m0+40,g-66),(m0+44,g-44),(m0+40,g-20),(m0+34,g+1))]=(*hx('#2a2130'),255)
    for x in range(26,92): 
        for y in range(g-60,g-20): 
            u=(y-(g-60))%7; b.p(x,y,hx('#4a383a') if u==0 else hx('#2c2230') if u==6 else hx('#3a2c34'))
    for x in (33,46,59,72,84): b.r(x,g-62,4,42,ALT[2]); b.r(x,g-62,1,42,ALT[1])
    Y,X=np.mgrid[0:H,0:W]; l=((X-66)/6.5)**2+((Y-(g-45))/5)**2<=1+(rausch(W,H,3,4)-.5)*.9; b.a[l]=(*hx('#9fd6e0'),255); b.a[l&(Y>g-45)]=(*hx('#5fb0c6'),255)                   # Loch, dahinter das Meer
    for y in range(g-20,g+1): 
        k=(y-(g-20))%5; b.r(27,y,64,1,ALT[0] if k==0 else ALT[3] if k==4 else ALT[1])
    for x,k in ((38,0),(52,1),(70,0),(82,1)): [b.r(x,g-20+i*5+1,1,3,ALT[2]) for i in range(4) if (i+k)%2]
    # Rumpfschale links und rechts, an der Bruchkante stehen Planken vor
    r=np.random.default_rng(3)
    for s in (-1,1):
        aus=[(m0+s*30,g+1),(m0+s*46,g+1),(m0+s*55,g-20),(m0+s*57,g-44),(m0+s*53,g-66),(m0+s*36,g-66),(m0+s*40,g-44),(m0+s*36,g-20)]; m=flaeche(W,H,*aus); planken(b,m,ALT if s<0 else [mix(c,DK,.18) for c in ALT],lambda x:g-66,6,5+s)
        inn=flaeche(W,H,(m0+s*30,g+1),(m0+s*36,g+1),(m0+s*42,g-20),(m0+s*46,g-44),(m0+s*42,g-66),(m0+s*36,g-66),(m0+s*40,g-44),(m0+s*36,g-20)); b.a[inn]=(*ALT[2],255); b.a[inn&((Y//3)%2==0)]=(*ALT[3],255)
        tm=m&~inn&(Y>g-34)&(rausch(W,H,8,9)>.36); planken(b,tm,T_,lambda x:g-66,6,7+s)
        for i in range(7): y=g-60+i*8; L=int(r.integers(2,6)); b.r(m0+s*30-(L if s>0 else 0),y,L,4,ALT[1]); b.r(m0+s*30-(L if s>0 else 0),y,L,1,ALT[0])
    # Deck und Heckaufbau
    b.r(2,g-69,W-4,6,DK); b.r(3,g-68,W-6,4,ALT[1]); b.r(3,g-68,W-6,1,ALT[0]); [b.r(x,g-67,1,3,ALT[3]) for x in range(9,W-6,9)]
    m=flaeche(W,H,(14,g-69),(104,g-69),(100,g-101),(18,g-101)); planken(b,m,ALT,lambda x:g-101,6,12,.10); b.r(12,g-104,94,4,GOLD[2]); b.r(12,g-104,94,1,GOLD[1]); b.r(12,g-72,94,2,GOLD[2])
    for i,x in enumerate((28,50,72,92)):
        b.r(x-8,g-95,15,18,DK); b.r(x-7,g-94,13,16,ALT[0]); b.r(x-5,g-92,9,12,hx('#26384a')); 
        if i in(0,2): b.r(x-5,g-92,9,5,hx('#4f7f98')); b.r(x-1,g-92,1,12,ALT[0]); b.r(x-5,g-87,9,1,ALT[0])
        else:
            for dx,dy in ((-5,0),(-4,0),(-5,1),(3,9),(2,10),(3,10),(3,11),(2,11),(1,11)): b.p(x+dx,g-92+dy,hx('#9fc4d4'))
    for x in list(range(12,44,6))+list(range(78,108,6)): b.r(x,g-113,2,9,ALT[1]); b.p(x,g-113,ALT[0])
    b.r(11,g-115,34,2,ALT[0]); b.r(78,g-115,29,2,ALT[0]); b.r(45,g-114,4,2,ALT[1]); b.r(58,g-117,8,16,ALT[1]); b.r(58,g-117,2,16,ALT[0]); b.r(65,g-117,1,16,ALT[3]); [b.p(58+i,g-118-(i*5)%3,ALT[0]) for i in range(8)]
    k=rausch(W,H,5,21); q=(b.a[...,3]>0)&(Y>g-9-k*9)&((X<32)|(X>86)); b.a[q]=(*hx('#4f8a72'),255); b.a[q&(k>.55)]=(*hx('#7fb487'),255)
    for x,y in ((14,g-28),(17,g-24),(12,g-33),(101,g-30),(104,g-25),(98,g-22)): b.p(x,y,PAP[0]); b.p(x+1,y,PAP[2]); b.p(x,y+1,PAP[2])
    b.kontur(DK); auf(b.a,moewe(),83,0); return b.a
def bug():
    """vordere Haelfte, halb versunken, der Bugspriet zeigt aus dem Wasser"""
    W,H=112,92; b=Bild(W,H); g=H-6; T_=C('#6aa39f','#45807f','#2f5c62','#1f4048'); m=flaeche(W,H,(8,g),(20,g-22),(44,g-40),(74,g-58),(84,g-60),(86,g-40),(80,g-16),(72,g)); planken(b,m,ALT,lambda x:g-8-.72*x,7,4,.16); Y,X=np.mgrid[0:H,0:W]; q=m&(Y+.72*X>g+24)&(rausch(W,H,9,5)>.30); planken(b,q,T_,lambda x:g-8-.72*x,7,6)
    for i in range(34): x,y=80+int(i*.85),g-58-int(i*.62); b.r(x,y,2,4,HOLZ[1]); b.p(x,y,HOLZ[0]); b.p(x,y+3,HOLZ[2])
    for i in range(62): x=18+i; y=int(g-22-i*.60)-2; b.r(x,y,1,4,ALT[0] if i%9 else ALT[2])
    for x,h in ((16,24),(25,30),(35,27)): [b.r(x+int((j/h)**2*5),g-4-j,3,1,ALT[1] if j%5 else ALT[2]) for j in range(h)]
    b.kontur(DK); v=KUESTE['wasser']
    for x in range(2,96):
        y=g+int(np.sin(x*.5)*1.2); b.a[y+2:,x]=0
        if (x*7)%10<8: b.p(x,y,v[4]); b.p(x,y+1,v[3])
    auf(b.a,moewe(True),99,g-90); return b.a
def mastrest():
    """umgestuerzter Mast ueber drei Felder, das zerrissene Segel liegt im Sand"""
    W,H=82,40; b=Bild(W,H)
    for x in range(18,68):                                      # Segel vor dem Mast
        t=int(13+3*np.sin(x*.30)+((x*7)%11)*.45); 
        for j in range(t): b.p(x,19+j,PAP[2] if (x//8)%2 and (x%8)==7 else PAP[0] if j<t*.45 else PAP[1])
        b.p(x,19+t,PAP[2])
    for x,y,h in ((30,27,8),(31,25,9),(46,28,7),(47,26,9),(60,29,6)): b.a[y:y+h,x:x+2]=0
    b.r(3,13,74,7,HOLZ[1]); b.r(3,13,74,2,HOLZ[0]); b.r(3,19,74,1,HOLZ[2]); b.r(20,6,44,3,HOLZ[1]); b.r(20,6,44,1,HOLZ[0])
    for x in (12,26,42,58): b.r(x,12,3,9,hx('#7f8a96')); b.r(x,12,1,9,hx('#b4bec8')); 
    for x in range(22,64,7): b.r(x,8,1,5,hx('#d9c79a'))
    b.r(66,8,9,17,HOLZ[2]); b.r(67,9,7,15,HOLZ[1]); [b.r(67,y,7,1,HOLZ[0]) for y in (10,16,22)]; [b.r(77,13+i,1+(i*5)%4,1,HOLZ[0]) for i in range(7)]; b.kontur(DK); return b.a
def treibgut():
    """Kiste und Fass, halb im Sand"""
    b=Bild(28,26); b.r(2,8,15,14,HOLZ[1]); b.r(2,8,15,3,HOLZ[0]); [b.r(2,y,15,1,HOLZ[2]) for y in (12,17)]; b.r(2,8,2,14,HOLZ[0]); b.r(15,8,2,14,HOLZ[2])
    for j in range(13): br=4+1.2*np.sin(j/12*np.pi); b.r(int(21-br),10+j,int(2*br)+1,1,HOLZ[1]); b.p(int(21-br),10+j,HOLZ[0]); b.p(int(21+br),10+j,HOLZ[2])
    for j in (12,20): b.r(17,j,9,1,hx('#7f8a96'))
    kristall(b,8,8,7,3,-.1); b.r(1,21,26,3,KUESTE['weg'][2]); b.r(3,20,22,2,KUESTE['weg'][1]); b.kontur(DK); return b.a
def luke(z,x0,y0):
    """zugerostete Ladeluke im Boden des Laderaums"""
    b=Bild(20,18); b.r(1,2,18,14,ALT[3]); b.r(2,3,16,12,HOLZ[1]); [b.r(x,3,1,12,HOLZ[2]) for x in (6,10,14)]; b.r(2,3,16,1,HOLZ[0]); [b.r(2,y,16,2,hx('#8f6a58')) or b.r(2,y,16,1,hx('#c08a68')) for y in (5,11)]; b.r(8,7,4,4,GOLD[2]); b.p(8,7,GOLD[0]); b.p(9,9,DK); b.kontur(DK); auf(z,b.a,x0+1,y0+2)
def bretterstreu(z,seed=5,frei=lambda x,y:True):
    """angeschwemmte Planken, flach im Sand, man geht darueber"""
    r=np.random.default_rng(seed)
    for x,y,l,k in ((7,13,17,-.25),(13,12,15,.35),(14,14,20,.10),(8,15,13,.45),(12,15,11,-.4),(15,11,14,-.15),(5,12,12,.2),(6,8,15,.3),(14,7,17,-.2),(3,16,14,.1),(17,16,16,-.12)):
        for i in range(l):
            xx,yy=x*T+4+i,int(round(y*T+10+i*k)); z[yy:yy+3,xx,:3]=ALT[1] if i%6 else ALT[2]; z[yy,xx,:3]=ALT[0]; z[yy+3,xx,:3]=KUESTE['weg'][3]
        for i in (2,l-3): z[int(round(y*T+10+i*k))+1,x*T+4+i,:3]=ALT[3]
WRACK_SPERR=[[x,y] for y in (7,8) for x in range(7,13)]+[[6,14]]
def wrack(hauptfigur=None,ebenen=False):
    o=ORTE['kristallkueste_wrack']; rows=o['rows']; H,B=18*T,22*T; R=[r.replace('T','W') if y<16 else r for y,r in enumerate(rows)]; R=[r.replace('O','.') for r in R]; R[16]='W....................W'; R[17]='TTTTTTTTTPPPTTTTTTTTTT'
    z,weg,wa=boden([r.replace('.','P').replace('D','P') for r in R],KUESTE,seed=11,sand=sandmaske(60),bucht=1); strand(z,R,weg,wa,seed=7); bretterstreu(z); O=[]
    for x in range(22):
        if x not in (9,10,11): O.append([18*T,windkiefer(KUESTE,(x*5)%6),x*T-9,18*T-33,14,5])
    h=heck(); O.append([11*T-22,h,8*T-15,11*T-h.shape[0]+1,0,0]); z[11*T-1:11*T+5,8*T-10:12*T+12,:3]=(z[11*T-1:11*T+5,8*T-10:12*T+12,:3]*.80).astype(np.uint8)
    b=bug(); O.append([6*T,b,14*T-4,6*T-b.shape[0]+2,0,0]); O.append([13*T-2,mastrest(),9*T-7,13*T-35,0,0]); z[13*T-1:13*T+5,9*T+8:12*T-4,:3]=(z[13*T-1:13*T+5,9*T+8:12*T-4,:3]*.82).astype(np.uint8)
    O.append([10*T-2,treibgut(),14*T-3,10*T-25,12,4]); O.append([9*T-2,kristallfels(KUESTE,1),12*T+8,9*T-33,11,4]); O.append([5*T,boje(),4*T,5*T-20,0,0]); O.append([15*T,anker(),6*T-2,15*T-36,8,3]); pfeil(z,10*T+11,17*T-8,'s')
    l=np.zeros((40,40,4),np.uint8); luke(l,0,0); O.append([10*T+4,l[:20,:22],10*T-1,10*T+1,0,0])
    if hauptfigur and not ebenen: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.78)
    if ebenen: return z,O
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
# ============================ Kuestenhalle ============================
DECK=C('#dcb98f','#c59b6d','#a67c54','#6b4c3a'); BORD=C('#6fa7ad','#457f8b','#2f6171','#1f4353')
def deckplanken(H,B,f,seed=4,fuge=None):
    """Schiffsdeck: schmale Planken in Laufrichtung, dunkle Teerfugen"""
    z=np.zeros((H,B,4),np.uint8); z[...,3]=255; r=np.random.default_rng(seed); n=rausch(B,H,34,seed+1); fuge=fuge or mix(f[2],f[3],.38)
    for i,x in enumerate(range(0,B,7)):
        y=-int(r.integers(0,60))
        while y<H:
            L=int(r.integers(44,96)); t=r.random(); c=f[1] if t<.58 else mix(f[1],f[0],.40) if t<.80 else mix(f[1],f[2],.28); a,e=max(0,y),min(H,y+L)
            z[a:e,x:x+7,:3]=c; z[a:e,x,:3]=mix(c,f[0],.55); z[a:e,min(B-1,x+6),:3]=fuge; z[max(0,e-1):e,x:x+7,:3]=fuge
            for yy in (y+3,e-5):
                if 0<=yy<H and (i+yy)%2: z[yy,min(B-1,x+3),:3]=fuge
            y+=L
    d=n>.66; z[d,:3]=(z[d,:3]*.955).astype(np.uint8); return z
def windrose(z,cx,cy,R):
    """eingelegte Windrose, die lange Spitze zeigt nach Norden"""
    Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; q=np.hypot(X-cx,(Y-cy)); a=np.arctan2(X-cx,-(Y-cy)); hell,dun,me,bl=hx('#f4e2bd'),hx('#7a4f38'),GOLD,(hx('#4f8fb0'),hx('#2f6a8f'))
    for r_,d,c in ((R,1.6,me[2]),(R-1.6,2.2,me[1]),(R-9,1.4,me[1])): m=(q<=r_)&(q>r_-d); z[m,:3]=c
    m=(q<R-3.8)&(q>R-9); z[m,:3]=dun; m&=(np.floor((a+np.pi)/(np.pi/16))%2==0); z[m,:3]=hell
    m=q<=R-10.4; z[m,:3]=mix(DECK[1],DECK[2],.55)
    for k,(L,w) in enumerate([(R*.60,.30)]*4+[(R*.90,.34)]*4):   # Zacken, je zur Haelfte hell und dunkel
        w0=(k%4)*np.pi/2+(np.pi/4 if k<4 else 0); da=(a-w0+np.pi)%(2*np.pi)-np.pi; u=q*np.cos(da); v=q*np.sin(da); m=(u>0)&(u<L)&(np.abs(v)<=(L-u)*w*(1 if u.max()>0 else 1)*.62)&(np.abs(v)<=u*.9); z[m&(v<0),:3]=(hell if k>=4 else bl[0]); z[m&(v>=0),:3]=(hx('#c94f4a') if k==4 else dun if k>4 else bl[1])
    z[q<=5,:3]=me[1]; z[q<=3,:3]=me[0]
    for i,l in enumerate(['#..#','##.#','####','#.##','#..#']):
        for j,c in enumerate(l):
            if c=='#': z[int(cy-R-8+i),int(cx-2+j),:3]=me[3]
def rinne(b,seed=0,art='trocken'):
    """Gezeitenrinne quer durch das Schiff, 440x44. trocken: nasser Sand mit Muscheln, kommt: erstes Wasser laeuft ein, voll: geflutet"""
    H,W=b.shape[:2]; r=np.random.default_rng(seed); n=rausch(W,H,9,seed+1); n2=rausch(W,H,4,seed+2); Y,X=np.mgrid[0:H,0:W]; p=KUESTE['weg']; v=KUESTE['wasser']; S=C('#d6c094','#c9b286','#bba377','#8a7a60')
    if art!='voll':
        b[...,:3]=S[1]; b[n>.70,:3]=S[0]; b[n<.26,:3]=S[2]; m=np.abs((Y+n*9)%7-3)<.6; b[m&(n2>.42),:3]=S[2]
        for i in range(13):
            x,y=int(r.integers(8,W-12)),int(r.integers(8,H-13)); f=[MUSCHEL,SPITZ,STERN,MUSCHEL][i%4]
            for yy,q in enumerate(f[0]):
                for xx,k in enumerate(q):
                    if k!='.': b[y+yy,x+xx,:3]=f[1][k]
        for i in range(9):
            x,y=int(r.integers(8,W-20)),int(r.integers(9,H-9))
            for j in range(9): b[y+int(np.sin(j*.9)*1.4),x+j,:3]=hx('#5f8f6a') if j%3 else hx('#3f6f5a')
    if art=='kommt': 
        k=(n*.55+n2*.45)>.47; b[k,:3]=v[1]; b[k&(n>.6),:3]=v[3]; e=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1)); b[e,:3]=v[4]
    if art in('voll','voll2'):
        o=4 if art=='voll2' else 0; b[...,:3]=v[2]; m=np.roll(n,o*3,1); b[m>.66,:3]=mix(v[1],v[2],.45); b[m<.22,:3]=mix(v[2],hx('#1f6b9a'),.35)
        for y in range(5,H-4,7):
            x=int(r.integers(0,14))+o*2
            while x<W-9:
                if r.random()<.72: b[y,x+1:x+6,:3]=v[3]; b[y+1,x,:3]=v[3]; b[y+1,x+6,:3]=v[3]; b[y,x+2:x+4,:3]=v[4] if r.random()<.5 else v[3]
                x+=int(r.integers(13,25))
        s=((X+o*3)//3%4<3); b[(Y<2)&s,:3]=v[4]; b[(Y==2)&(n2>.4),:3]=v[3]; b[(Y>=H-2)&s,:3]=v[4]
    b[:3,:,:3]=(b[:3,:,:3]*.62).astype(np.uint8) if art not in('voll','voll2') else (b[:3,:,:3]*.86).astype(np.uint8); b[3:5,:,:3]=(b[3:5,:,:3]*.84).astype(np.uint8); return b
def rinnenbild(seed,art): b=np.zeros((2*T,20*T,4),np.uint8); b[...,3]=255; return rinne(b,seed,art)
def signal(rot):
    """Laterne am Rand der Rinne: gruen heisst trocken, rot heisst Flut"""
    b=Bild(9,16); c=C('#ffb09a','#ef4f4a','#a02a38') if rot else C('#c4ffc4','#3fcf7a','#1f8052'); b.r(1,3,7,9,hx('#33506a')); b.r(2,4,5,7,c[1]); b.r(2,4,2,3,c[0]); b.r(2,10,5,1,c[2]); b.r(1,2,7,1,GOLD[1]); b.r(3,1,3,1,GOLD[1]); b.r(1,12,7,1,GOLD[2]); b.r(3,13,3,2,hx('#33506a')); b.kontur(DK); return b.a
def steuerstand():
    """grosses Steuerrad hinter dem Kapitaen"""
    b=Bild(44,46); b.r(15,26,14,18,HOLZ[1]); b.r(15,26,3,18,HOLZ[0]); b.r(26,26,3,18,HOLZ[2]); b.r(12,41,20,4,HOLZ[0]); b.r(12,44,20,1,HOLZ[2]); b.r(18,33,8,6,DK); b.r(19,34,6,4,hx('#cfe4ee')); b.p(22,35,hx('#c94f4a')); Y,X=np.mgrid[0:46,0:44]; q=np.hypot(X-21.5,Y-20); R=C('#e0b483','#b07d50','#754a34')
    for i in range(8):
        a=i*np.pi/4
        for j in np.arange(2,19,.5): x,y=int(round(21.5+np.cos(a)*j-.5)),int(round(20+np.sin(a)*j-.5)); b.r(x,y,2,2,R[1] if j<15 else R[0])
    m=(q<=14.6)&(q>=10.6); b.a[m]=(*R[1],255); b.a[m&(X+Y<36)]=(*R[0],255); b.a[m&(X+Y>50)]=(*R[2],255); m=np.abs(q-12.6)<.7; b.a[m]=(*GOLD[1],255); b.a[q<=4]=(*GOLD[1],255); b.a[q<=2]=(*GOLD[0],255); b.kontur(DK); return b.a
def bordwand(b,W,seed=1):
    """Innenseite des Rumpfs: Planken, Spanten, Handlauf"""
    m=np.zeros((b.h,b.w),bool); m[7:29]=True; planken(b,m,BORD,lambda x:7,6,seed)
    b.r(0,0,W,7,HOLZ[1]); b.r(0,0,W,1,DK); b.r(0,1,W,2,HOLZ[0]); b.r(0,6,W,1,DK); [b.r(x,2,1,4,HOLZ[2]) for x in range(13,W,31)]
    b.r(0,27,W,3,mix(BORD[3],(16,14,34),.5))
def kuestenhalle_innen(hauptfigur=None,leute_an=True,ebenen=False,flut=('voll','trocken')):
    o=ORTE['halle2']; rows=o['rows']; H,B=18*T,22*T; z=deckplanken(H,B,DECK); r=np.random.default_rng(3); O=[]
    windrose(z,11*T,13*T+13,50)
    teppich(z,7*T+6,1*T+2,15*T-6,4*T+14,dict(teppich=C('#5f97c4','#356a9f','#264f80','#17335a'),saum=C('#ffe08a','#d99a35'))); z[1*T+2:4*T+14,7*T+11:15*T-11,:3]=hx('#356a9f'); z[1*T+7:1*T+8,7*T+11:15*T-11,:3]=hx('#5f97c4'); z[4*T+7:4*T+8,7*T+11:15*T-11,:3]=hx('#5f97c4'); z[1*T+7:4*T+8,7*T+11,:3]=hx('#5f97c4'); z[1*T+7:4*T+8,15*T-12,:3]=hx('#5f97c4'); z[1*T+2:1*T+4,7*T+6:15*T-6,:3]=GOLD[1]; z[4*T+11:4*T+13,7*T+6:15*T-6,:3]=GOLD[1]; z[4*T+13:4*T+14,7*T+6:15*T-6,:3]=hx('#17335a')
    for x in (8*T+2,14*T-14): 
        for j,l in enumerate(['.....G.....','....GgG....','.....G.....','..GGGGGGg..','.....G.....','.....G.....','G....G....g','GG...G...Gg','.GG..G..gg.','..GGGGGgg..','....Ggg....']):
            for i,c in enumerate(l):
                if c!='.': z[2*T+8+j,x+i,:3]=GOLD[0] if c=='G' else GOLD[2]
    for k,(y,art) in enumerate(((6,flut[0]),(9,flut[1]))):       # Gezeitenrinnen mit Messingkanten
        z[y*T:(y+2)*T,T:21*T]=rinnenbild(20+k,art if not ebenen else 'trocken')
        for yy,c in ((y*T-3,HOLZ[2]),(y*T-2,GOLD[1]),(y*T-1,GOLD[2]),((y+2)*T,GOLD[0]),((y+2)*T+1,GOLD[2]),((y+2)*T+2,HOLZ[2])): z[yy,T:21*T,:3]=c
    # Bordwand ringsum von oben: Handlauf, Spanten, draussen das Meer
    v=KUESTE['wasser']
    for x0,s in ((0,1),(21*T,-1)):
        p=z[:,x0:x0+T]; q=p if s>0 else p[:,::-1]; q[:,:6,:3]=v[2]; q[:,5:7,:3]=v[4]; q[:,7:19,:3]=HOLZ[1]; q[:,7,:3]=DK; q[:,8:11,:3]=HOLZ[0]; q[:,18,:3]=HOLZ[2]; q[:,19:22,:3]=BORD[2]; q[:,21,:3]=DK
        for y in range(6,H,T): q[y:y+5,7:22,:3]=HOLZ[2]; q[y+1:y+4,8:21,:3]=HOLZ[1]; q[y+1,8:21,:3]=HOLZ[0]
        for y in range(3,H,19): q[y,1:4,:3]=v[3]
    p=z[17*T:18*T]; p[14:,:,:3]=v[2]; p[14:16,:,:3]=v[4]; p[2:14,:,:3]=HOLZ[1]; p[0:2,:,:3]=BORD[2]; p[0,:,:3]=DK; p[3:5,:,:3]=HOLZ[0]; p[13,:,:3]=DK
    for x in range(8,B,T): p[1:14,x:x+5,:3]=HOLZ[2]; p[2:13,x+1:x+4,:3]=HOLZ[1]
    z[17*T:18*T,10*T-4:12*T+4,:3]=HOLZ[2]; z[17*T:18*T,10*T:12*T,:3]=hx('#fff6d6'); z[16*T+1:17*T,10*T+2:12*T-2,:3]=hx('#2f5f86'); z[16*T+3:17*T-1,10*T+4:12*T-4,:3]=hx('#4f86b0'); pfeil(z,11*T,17*T-7,'s')
    for y,x0,x1 in ((6,0,T),(6,21*T,B),(9,0,T),(9,21*T,B)):      # Schleusen in der Bordwand
        z[y*T:(y+2)*T,x0:x1,:3]=DK; z[y*T+3:(y+2)*T-3,x0:x1,:3]=v[2]; 
        for yy in range(y*T+6,(y+2)*T-4,7): z[yy:yy+2,x0:x1,:3]=hx('#5a6f84')
    z[T:T+6,T:21*T,:3]=(z[T:T+6,T:21*T,:3]*.72).astype(np.uint8); z[T:17*T,T:T+3,:3]=(z[T:17*T,T:T+3,:3]*.80).astype(np.uint8)
    b=Bild(20*T,HOCHW); W=b.w; bordwand(b,W,3); ab=T
    for x in range(20,W-10,44): b.r(x-3,7,6,22,HOLZ[2]); b.r(x-3,7,2,22,HOLZ[0]); b.r(x-1,7,3,22,HOLZ[1])
    for i,x in enumerate((42,86,W-87,W-43)):
        bullauge(b,x,17,7,False); 
        if i%2==0: b.raster(x-3,15,['.oo..o','ooooo.','.oo..o'],{'o':hx('#f0924a')})
        else: b.r(x-1,17,1,5,hx('#3f8a6a')); b.r(x+2,16,1,6,hx('#5fae7f'))
    for x in (64,108,W-109,W-65): b.r(x-4,8,9,2,GOLD[2]); b.r(x-3,10,7,9,hx('#1f4a66')); kristall(b,x,18,8,4,0,KR); b.r(x-4,19,9,1,GOLD[1])
    for m in (152,W-153):
        b.r(m-15,8,30,20,DK); b.r(m-14,9,28,18,hx('#1f4f86')); b.r(m-14,9,28,1,GOLD[0]); b.r(m-14,26,28,1,GOLD[1]); b.r(m-14,9,1,18,GOLD[0]); b.r(m+13,9,1,18,GOLD[1]); b.raster(m-8,11,['.G.....G.....G.','.GG...GGG...GG.','.GGG.GGGGG.GGg.','.GGGGGGGGGGGgg.','.GGRGGGbGGGRgg.','.GGGGGGGGGGGgg.','.ggggggggggggg.'],{'G':GOLD[0],'g':GOLD[1],'R':hx('#e0495f'),'b':hx('#7fc4e0')}); b.raster(m-7,20,['..ww.....ww...','wwWWww.wwWWww.','WW..WWwWW..WWw'],{'w':hx('#dff6f6'),'W':hx('#7fd0dc')})
    m=W//2
    wimpelkette(b,20,8,134,8,4,1); wimpelkette(b,W-135,8,W-21,8,4,3); O.append([T,b.a,T,T-HOCHW,0,0])
    O.append([2*T-2,steuerstand(),10*T,2*T-46,14,4]); O.append([2*T-1,faesser(1),1*T+2,2*T-26,10,4]); O.append([2*T-1,treibgut_innen(),19*T-4,2*T-27,14,4])
    for k,y in enumerate((6,9)):
        for x in (T+2,21*T-11): O.append([y*T-1,signal(flut[k]!='trocken'),x,y*T-18,0,0]) if not ebenen else None
    if ebenen: O=[q for q in O if q]; [schatten(z,x+b.shape[1]/2,int(u)-1,rx,ry,.74) for u,b,x,y,rx,ry in O if rx]; return z,O
    if leute_an:
        for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+min(b.shape[1]/2,b.shape[1]/2)+(1 if rx<9 else 0),int(u)-2,rx,ry,.74)
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    return z
def treibgut_innen():
    """Seekiste mit Karte und Fernrohr"""
    b=Bild(34,28); b.r(3,10,28,15,HOLZ[1]); b.r(3,10,28,4,HOLZ[0]); b.r(3,24,28,1,HOLZ[2]); [b.r(x,10,3,15,GOLD[2]) or b.r(x,10,1,15,GOLD[0]) for x in (6,25)]; b.r(15,15,5,5,GOLD[1]); b.p(17,17,DK); b.r(6,5,13,6,PAPI[0]); b.r(6,10,13,1,PAPI[1]); [b.p(8+i,7+(i*3)%3,hx('#c94f4a')) for i in range(0,9,2)]; b.r(20,6,10,3,GOLD[1]); b.r(20,6,10,1,GOLD[0]); b.r(28,5,3,5,GOLD[2]); b.kontur(DK); return b.a
PAPI=C('#f4e6c4','#cdb489')
if __name__=='__main__':
    import sys
    z=wrack(hauptfigur=(haupt('m','r',muetze=True),9,11,14)) if len(sys.argv)<2 else kuestenhalle_innen(hauptfigur=(haupt('m','r',muetze=True),10,11,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
