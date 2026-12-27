"""Moorhalle von innen mit dem heutigen Grundriss: vier Raeume, dazwischen Spiegelwaende. Echte Wand und Trugbild (E) sehen gleich aus.
Uebergangsfassung, bis der Umbau zum Spiegelkabinett feststeht. Wand, Boden und Lampen lassen sich dafuer weiterverwenden"""
from innen import *
from moor import *
from asche import quader
from haus import krone
STEIN_=f4('#9d92bd','#75699a','#544a78','#383056'); KAPPE=f4('#8478ab','#5f5488','#443b69','#2e2749'); GLAS=f4('#dff2f6','#a9cfdf','#7ba6c2','#557a9e')
BODEN_=dict(boden=f4('#8d8bb0','#6d6b94','#53507a','#3c3960'),moos=f4('#7fb0a0','#4f8f86','#35686a'))
def spiegel(x=0,y=0):
    """ein Feld Spiegelwand, 22 breit, ragt drei Punkte in das Feld darueber. Kleine Unterschiede haengen nur vom Ort ab, nie davon, ob die Wand echt ist"""
    b=Bild(22,25); b.r(0,0,22,6,KAPPE[1]); b.r(0,0,22,1,KAPPE[0]); b.r(0,5,22,1,KAPPE[3]); s=(x*5+y*3)%4
    for i in range(3): b.r((s*5+i*9)%20,2+(i+s)%2,3,1,KAPPE[2])
    b.r(0,6,22,17,STEIN_[2]); b.r(0,6,2,17,STEIN_[1]); b.r(20,6,2,17,STEIN_[3]); b.r(2,6,18,16,DK); b.r(3,7,16,14,SILBER[1]); b.r(3,7,16,1,SILBER[0]); b.r(18,7,1,14,SILBER[2]); b.r(3,20,16,1,SILBER[2]); b.r(4,8,14,12,DK)
    b.r(5,9,12,10,GLAS[2]); b.r(5,9,12,3,GLAS[1]); b.r(5,16,12,3,GLAS[3])
    for i in range(10):                                              # Glanz schraeg ueber das Glas
        for w,f in ((0,GLAS[0]),(1,GLAS[0]),(5,GLAS[1])):
            q=14-i+w-3
            if 5<=q<=16: b.p(q,9+i,f)
    if s==1: b.r(4,18,3,2,BODEN_['moos'][1]); b.p(6,17,BODEN_['moos'][0])
    if s==3: b.r(15,18,3,2,BODEN_['moos'][1]); b.p(15,17,BODEN_['moos'][0])
    b.r(0,22,22,3,STEIN_[3]); b.r(0,22,22,1,STEIN_[1]); return b.a
def portal():
    """entdecktes Trugbild: der Rahmen steht noch, das Glas ist nur noch ein Schimmer"""
    b=Bild(22,25); b.r(0,0,22,6,KAPPE[1]); b.r(0,0,22,1,KAPPE[0]); b.r(0,5,22,1,KAPPE[3]); b.r(0,6,2,19,STEIN_[1]); b.r(20,6,2,19,STEIN_[3]); b.r(2,6,2,19,SILBER[1]); b.r(18,6,2,19,SILBER[2]); b.r(2,6,18,1,SILBER[0]); a=b.a; Y,X=np.mgrid[0:25,0:22]; m=(X>=4)&(X<18)&(Y>=7); a[m,:3]=BODEN_['boden'][2]; a[m,3]=255; w=m&((X+Y*2+(np.sin(Y*.9)*2).astype(int))%7<2); a[w,:3]=mix(BODEN_['boden'][2],GLAS[1],.55); w=m&((X*3+Y*5)%23==0); a[w,:3]=GLAS[0]; return a
def scheibe():
    """entdeckte unsichtbare Wand: eine Glasscheibe, an der Nebel haengt"""
    b=np.zeros((26,22,4),np.uint8); Y,X=np.mgrid[0:26,0:22]; m=(X>=2)&(X<20)&(Y>=1)&(Y<25); b[m,:3]=GLAS[1]; b[m,3]=70; r=m&((X==2)|(X==19)|(Y==1)|(Y==24)); b[r,:3]=GLAS[0]; b[r,3]=190; g=m&(((X+Y)%26==12)|((X+Y)%26==13)|((X+Y)%26==17)); b[g,:3]=GLAS[0]; b[g,3]=200; n=rausch(22,26,5,3); q=m&(n>.55)&(Y>14); b[q,3]=140; return b
def rundspiegel(R=19):
    """der blinde Spiegel aus dem Hallenturm, von innen"""
    W=2*R+8; b=Bild(W,W); Y,X=np.mgrid[0:W,0:W]; c=W/2-.5; d=np.hypot(X-c,Y-c); a=np.arctan2(Y-c,X-c); b.a[d<=R+3]=(*DK,255); m=d<=R+2; k=(np.floor((a+np.pi)/(np.pi/8)).astype(int)%2==0); b.a[m]=(*SILBER[1],255); b.a[m&k]=(*SILBER[0],255); b.a[m&(X+Y>2*c+8)]=(*SILBER[2],255); b.a[d<=R-1]=(*DK,255); g=d<=R-2; n=rausch(W,W,9,4)*.6+rausch(W,W,4,5)*.4; b.a[g]=(*GLAS[2],255); b.a[g&(n>.55)]=(*GLAS[1],255); b.a[g&(n<.40)]=(*GLAS[3],255); b.a[g&(np.abs(X-Y-6)<=1)]=(*GLAS[0],255); b.a[g&(np.abs(X-Y+1)<.6)]=(*GLAS[0],255)
    x,y=c-6,c-10
    for dx,dy in ((1,2),(1,1),(-1,2),(2,1),(1,2),(0,2),(2,1),(1,2),(1,1)):          # Sprung im Glas
        for t in range(3): px,py=int(x+dx*t/2),int(y+dy*t/2); b.p(px,py,DK) if np.hypot(px-c,py-c)<R-2 else None
        x+=dx; y+=dy
    return b.a
def spuklampe():
    b=Bild(12,22); b.r(5,0,2,5,DK); b.r(3,4,6,2,SILBER[2]); b.r(2,6,8,10,DK); b.r(3,7,6,8,SPUK[1]); b.r(4,8,4,5,SPUK[0]); b.r(3,13,6,2,SPUK[2]); b.r(3,16,6,2,SILBER[2]); b.r(5,18,2,2,SILBER[1]); return b.a
def leuchter():
    """Standleuchter mit drei gruenen Flammen"""
    b=Bild(26,40); g=38; b.r(12,12,3,g-14,SILBER[1]); b.r(14,12,1,g-14,SILBER[2]); b.r(8,g-3,11,3,SILBER[1]); b.r(8,g-1,11,1,SILBER[2]); b.r(10,g-5,7,2,SILBER[1]); b.r(4,14,19,2,SILBER[1]); b.r(4,15,19,1,SILBER[2])
    for x in (4,13,22): b.r(x-1,9,3,5,hx('#efe6f4')); b.r(x+1,9,1,5,hx('#b9a9c8')); b.raster(x-2,2,['..a..','.aba.','.aba.','abcba','.bcb.','..b..'],{'a':SPUK[2],'b':SPUK[1],'c':SPUK[0]})
    b.kontur(DK); return b.a
def moorhalle_innen(hauptfigur=None,leute_an=True,ebenen=False):
    o=ORTE['halle5']; rows=o['rows']; H,B=18*T,22*T; Y,X=np.mgrid[0:H,0:B]; z=hallenboden(rows,BODEN_,seed=9); n=rausch(B,H,26,31)*.62+rausch(B,H,9,32)*.38
    # Pfuetzen, das Moor steht schon im Haus
    w=np.kron(np.array([[c in 'BE' for c in q] for q in rows]),np.ones((T,T)))>0; frei=~w; frei[10*T:,9*T+8:12*T+14]=False
    for q in o['trainer']: frei[q['pos'][1]*T-8:(q['pos'][1]+1)*T+6,q['pos'][0]*T-8:(q['pos'][0]+1)*T+8]=False
    d=distance_transform_edt(frei); p=n>.725+np.clip((14-d)/14,0,1)*.35; g=p&(n>.76+np.clip((14-d)/14,0,1)*.35); W1,W2=hx('#5f7f9c'),hx('#6f97b0'); z[p,:3]=(z[p,:3]*.42+np.array(W1)*.58).astype(np.uint8); z[g,:3]=(z[g,:3]*.25+np.array(W2)*.75).astype(np.uint8)
    u=p&~np.roll(p,-1,0); z[u,:3]=mix(GLAS[1],W2,.45); z[g&((X+Y*3)%23==0)&((Y//3)%4==0),:3]=GLAS[0]
    # abgetretener Laeufer von der Tuer bis zur ersten Spiegelwand
    t=f4('#8a6fc4','#64499c','#4a3478','#33235a'); z[10*T:17*T,10*T+2:12*T-2,:3]=t[1]; m=(X>=10*T+2)&(X<12*T-2)&(Y>=10*T)&(Y<17*T); z[m&((X+Y)%11==0),:3]=t[0]; z[m&((X-Y)%11==0),:3]=t[2]
    for a,c in ((10*T+2,SILBER[1]),(10*T+3,SILBER[2]),(12*T-4,SILBER[1]),(12*T-3,SILBER[2])): z[10*T:17*T,a,:3]=c
    f=m&(n>.62)&(X>10*T+4)&(X<12*T-5); z[f,:3]=mix(t[2],BODEN_['boden'][1],.5); pfeil(z,11*T,17*T-7,'s'); z[17*T:,10*T:12*T,:3]=hx('#e8ffe0')
    # Aussenwaende von oben
    for y in range(18):
        for x in (0,21):
            if y: z[y*T:(y+1)*T,x*T:(x+1)*T,:3]=KAPPE[2]
    z[17*T:,:10*T,:3]=KAPPE[2]; z[17*T:,12*T:,:3]=KAPPE[2]; r=np.random.default_rng(5); mk=(z[...,:3]==np.array(KAPPE[2])).all(2)
    for _ in range(150):
        x,y=int(r.integers(0,B-8)),int(r.integers(T,H-4)); q=np.zeros((H,B),bool); q[y:y+3,x:x+int(r.integers(5,11))]=True; q&=mk; z[q,:3]=KAPPE[1]; z[q&~np.roll(q,-1,0),:3]=KAPPE[3]
    z[T:17*T,T-2:T,:3]=KAPPE[0]; z[T:17*T,T-1,:3]=DK; z[T:17*T,21*T:21*T+2,:3]=KAPPE[3]; z[T:17*T,21*T,:3]=DK; z[17*T:17*T+2,T:10*T,:3]=KAPPE[0]; z[17*T:17*T+2,12*T:21*T,:3]=KAPPE[0]; z[17*T,T:10*T,:3]=DK; z[17*T,12*T:21*T,:3]=DK
    O=[]; b=Bild(B,HOCHW+4); quader(b,0,8,B,HOCHW-4,5,STEIN_); b.r(0,6,B,3,SILBER[2]); b.r(0,6,B,1,SILBER[0]); b.r(0,HOCHW,B,4,KAPPE[3])
    for x in (62,130,B-62-12,B-130-12): auf(b.a,spuklampe(),x,10)
    for x in (90,B-90-18):
        b.r(x-1,10,20,20,DK); b.r(x,11,18,18,SILBER[1]); b.r(x+17,11,1,18,SILBER[2]); b.r(x+2,13,14,14,GLAS[2]); b.r(x+2,13,14,4,GLAS[1]); b.r(x+2,23,14,4,GLAS[3])
        for i in range(12): b.p(x+13-i,14+i,GLAS[0]) if x+2<=x+13-i<x+16 else None
    O.append([T-4,b.a,0,T-HOCHW+1,0,0]); z[T-4:T+3,T:21*T,:3]=(z[T-4:T+3,T:21*T,:3]*.72).astype(np.uint8)
    s=rundspiegel(); O.append([T+1,s,10*T+11-s.shape[1]//2,0,0,0])
    for y in range(1,17):
        for x in range(1,21):
            if rows[y][x] in 'BE': O.append([(y+1)*T-1,spiegel(x,y),x*T,y*T-3,0,0,f'e:{x}:{y}' if rows[y][x]=='E' else None])
        if 'BB' in rows[y][1:21]: z[(y+1)*T:(y+1)*T+4,T:21*T,:3]=(z[(y+1)*T:(y+1)*T+4,T:21*T,:3]*.72).astype(np.uint8)
    for x,y in MOORHALLE_LEUCHTER: l=leuchter(); O.append([(y+1)*T-3,l,x*T+11-13,(y+1)*T-l.shape[0]-1,8,3])
    if ebenen: return z,O
    if leute_an:
        for q in o['trainer']: b,m=figurbild(q['name']); x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry,*_ in O:
        if rx: schatten(z,x+b.shape[1]//2+1,int(u)-2,rx,ry,.74)
    for u,b,x,y,rx,ry,*_ in O: auf(z,b,x,y)
    return z
MOORHALLE_LEUCHTER=[(1,2),(20,2),(1,16),(20,16)]
if __name__=='__main__':
    z=moorhalle_innen(hauptfigur=(haupt('m','r',muetze=True),16,8,14)); auf(z,portal(),10*T,9*T-3); auf(z,scheibe(),4*T,10*T-5); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
