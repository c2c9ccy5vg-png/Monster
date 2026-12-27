"""Aschekrater: die Verlassene Schmiede in einer Lavahoehle"""
from innen import *
from asche import *
FELSD=f4('#6d6073','#54495c','#3f3648','#2a2333')
def steingesicht():
    """gekroentes Gesicht, in die Felswand gehauen. Aus dem Maul stuerzt die Lava in den See"""
    W,H=156,98; F=[hx(c) for c in ('#a497a8','#7c7082','#5b5064','#3c3345')]; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); p=lambda c,*P: d.polygon([tuple(q) for q in P],fill=(*c,255)); cx=78; sp=lambda P: [(2*cx-x,y) for x,y in P]
    p(F[2],(30,16),(126,16),(130,44),(122,78),(34,78),(26,44))
    for i,x in enumerate((30,52,74,96,118)):                     # Krone, zwei Zacken sind abgebrochen
        h=(0,8,0,2,9)[i]; p(F[1],(x-1,18),(x+1,h),(x+5,h),(x+9,18)); p(F[0],(x-1,18),(x+1,h),(x+3,h),(x+3,18))
    p(F[1],(26,15),(130,15),(130,24),(26,24)); d.line([(26,15),(130,15)],fill=(*F[0],255)); d.line([(26,24),(130,24)],fill=(*F[3],255)); 
    for x in range(34,126,18): d.ellipse((x,17,x+4,21),fill=(*GLUT[3],255)); d.point((x+1,18),fill=(*GLUT[0],255))
    p(F[1],(32,25),(124,25),(118,33),(38,33)); L=[(28,28),(72,40),(72,47),(30,38)]; p(F[3],*[(x,y+4) for x,y in L]); p(F[0],*L); p(F[3],*[(x,y+4) for x,y in sp(L)]); p(F[1],*sp(L))
    for P in ([(38,42),(66,49),(63,54),(42,50)],): 
        for Q in (P,sp(P)): p(DK,*[(x,y+1) for x,y in Q]); p(GLUT[2],*Q); d.line([Q[0],Q[1]],fill=(*GLUT[0],255))
    p(F[0],(72,40),(78,40),(78,64),(64,64)); p(F[2],(78,40),(84,40),(92,64),(78,64)); d.line([(64,64),(92,64)],fill=(*F[3],255)); p(F[1],(28,46),(40,54),(48,66),(44,80),(34,80),(26,56)); p(F[3],*sp([(28,46),(40,54),(48,66),(44,80),(34,80),(26,56)]))
    p(DK,(46,68),(110,68),(114,84),(42,84)); p(GLUT[4],(50,71),(106,71),(108,82),(48,82))
    for x in range(48,106,10): p(F[0],(x,67),(x+8,67),(x+6,75),(x+2,75))
    b=Bild(W,H); b.a[:]=np.array(im); b.a[b.a[...,3]<128]=0; Y,X=np.mgrid[0:H,0:W]; k=rausch(W,H,4,3); m=b.a[...,3]>0; stein=m&(np.abs(b.a[...,0].astype(int)-b.a[...,2].astype(int))<26); b.a[stein&(k>.72),:3]=(b.a[stein&(k>.72),:3]*1.10).clip(0,255).astype(np.uint8); b.a[stein&(k<.26),:3]=(b.a[stein&(k<.26),:3]*.84).astype(np.uint8)
    for x,y,s,l in ((36,30,1,12),(116,34,-1,15),(52,58,-1,9),(100,62,1,8)): [b.p(x+s*i,y+i+(i//4),F[3]) for i in range(l)]
    for x in range(cx-24,cx+25):                                 # Lavafall
        q=abs(x-cx)/24; f=np.sin(x*.9)*.5+np.sin(x*2.3)*.5; c=GLUT[0] if f>.45 and q<.7 else GLUT[1] if f>-.1 and q<.85 else GLUT[2] if q<.95 else GLUT[3]
        for y in range(76,H): b.p(x,y,c if (y+int(f*9))%13>1 else mix(c,GLUT[3],.4))
    return b.a
def kettensaeule(seed=0,kaputt=False):
    b=Bild(24,50); o=16 if kaputt else 4; quader(b,6,o,12,42-o,seed); b.r(6,o,2,42-o,BAS[0]); b.r(16,o,2,42-o,BAS[3]); b.r(3,41,18,6,BAS[1]); b.r(3,41,18,2,BAS[0]); b.r(3,46,18,1,BAS[3])
    if not kaputt: b.r(3,2,18,5,BAS[1]); b.r(3,2,18,2,BAS[0]); [b.r(9+(i%2),9+i*4,4,3,hx('#8a93a6')) for i in range(7)]
    else: b.a[16:22,6:11]=0; b.a[16:19,11:18]=0
    b.r(5,24,14,3,KU[1]); b.r(5,24,14,1,KU[0]); b.kontur(DK); return b.a
def werkbank():
    b=Bild(38,34); b.r(3,14,32,5,HOLZ[1]); b.r(3,14,32,2,HOLZ[0]); [b.r(x,19,5,13,HOLZ[1]) or b.r(x,19,1,13,HOLZ[0]) for x in (5,28)]; b.r(10,20,18,3,HOLZ[2]); b.r(8,8,14,8,hx('#e9d8b0')); 
    for x,y in ((11,10),(16,10),(11,13),(16,13)): b.r(x,y,3,2,hx('#5f8ab0')); b.p(x,y,hx('#a8d0ea'))
    b.r(25,7,3,8,HOLZ[0]); b.r(23,4,8,4,hx('#8a93a6')); b.r(23,4,8,1,hx('#c4ccda')); b.r(4,9,2,6,hx('#8a93a6')); b.kontur(DK); return b.a
def brieftisch():
    b=Bild(30,30); b.r(3,13,24,5,HOLZ[2]); b.r(3,13,24,2,HOLZ[1]); [b.r(x,18,4,10,HOLZ[2]) for x in (5,21)]; b.r(8,9,12,6,hx('#d9c49a')); [b.r(9,y,8,1,hx('#8a7256')) for y in (10,12)]; b.r(16,9,4,6,hx('#3a2a30')); b.r(14,11,3,4,hx('#6a4a3c')); b.p(17,8,GLUT[2]); b.p(15,10,GLUT[2]); b.r(22,6,3,8,PAP[0]); b.r(22,4,2,3,GLUT[1]); b.kontur(DK); return b.a
def schmiede(hauptfigur=None,ebenen=False,leute_an=True,dunkel=True):
    o=ORTE['aschekrater_schmiede']; rows=o['rows']; H,B=18*T,22*T; g=ASCHE['weg']; r=np.random.default_rng(4); Y,X=np.mgrid[0:H,0:B]
    z=hallenboden(rows,dict(boden=[mix(c,BAS[1],.42) for c in g]),seed=6); lava(z,rows,5)
    # Einlegearbeit: das Auge im Kreis, darum vier Splitter, die ineinandergreifen
    cx,cy=11*T+11,9*T+30; q=np.hypot(X-cx,(Y-cy)*1.18); a=np.arctan2((Y-cy)*1.18,X-cx)
    for r_,d,c in ((56,2.4,KU[1]),(53,1.2,KU[3]),(38,1.6,KU[2])): m=(q<=r_)&(q>r_-d); z[m,:3]=c
    for i in range(4): da=(a-i*np.pi/2-np.pi/4+np.pi)%(2*np.pi)-np.pi; m=(q>39)&(q<51)&(np.abs(da+ (q-45)*.03)<.44); z[m,:3]=hx('#5f7f9a'); z[m&(q<42),:3]=hx('#9fc4d8'); z[m&(q>49),:3]=hx('#3a5268')
    m=(((X-cx)/20)**2+((Y-cy-14)/9)**2); 
    F_=lambda c,seed: felsdecke(H,B,FELSD,seed); dk=felsdecke(H,B,FELSD,7,15); w=np.kron(np.array([[c=='T' for c in q_] for q_ in rows]),np.ones((T,T)))>0; k=rausch(B,H,8,21)*.6+rausch(B,H,4,22)*.4; d=distance_transform_edt(~w); w2=w|(d<np.clip((k-.36)*12,0,4.5)); w2[15*T:17*T,9*T+2:14*T-2]=False; w2[16*T:,11*T:12*T]=False; w2|=w&~((Y>=16*T)&(X>=11*T)&(X<12*T)); s=(~w2)&(np.roll(w2,4,1)|np.roll(w2,5,0)); z[s,:3]=(z[s,:3]*.72).astype(np.uint8)
    z[w2,:3]=dk[w2]; di=distance_transform_edt(w2); z[w2&(di<=3),:3]=FELSD[0]; z[w2&(di<=1.01),:3]=DK
    heiss=gaussian_filter(np.kron(np.array([[c=='L' for c in q_] for q_ in rows]).astype(float),np.ones((T,T))),9); m=w2&(di<=6)&(heiss>.10); z[m,:3]=(z[m,:3]*.55+np.array(GLUT[2])*.45).astype(np.uint8); m=w2&(di<=2)&(heiss>.10); z[m,:3]=GLUT[1]
    O=[]
    for y in range(17):
        x=0
        while x<22:
            if rows[y][x]=='T' and rows[y+1][x]!='T':
                e=x
                while x<22 and rows[y][x]=='T' and rows[y+1][x]!='T': x+=1
                b=Bild((x-e)*T,HOCHW); felsfront(b,b.w,FELSD,e*7+y); glut=sum(rows[y+1][e:x].count(c) for c in 'L')>0
                if glut: b.a[-7:][b.a[-7:,:,3]>0]=(*mix(FELSD[1],GLUT[2],.55),255); b.a[-2:][b.a[-2:,:,3]>0]=(*GLUT[1],255)
                O.append([(y+1)*T-4,b.a,e*T,(y+1)*T-HOCHW,0,0]); continue
            x+=1
    sg=steingesicht(); O.append([3*T-2,sg,9*T-78,4*T+14-sg.shape[0],0,0])
    for (x,y),b in {(9,8):kettensaeule(1),(13,8):kettensaeule(2),(9,11):kettensaeule(3,True),(13,11):kettensaeule(4),(7,9):werkbank(),(14,9):brieftisch()}.items(): O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,10,4])
    h=Bild(40,30); q2=((np.mgrid[0:30,0:40][1]-19.5)/18)**2+((np.mgrid[0:30,0:40][0]-15)/12)**2; h.a[q2<=1]=(*BAS[1],255); h.a[(q2<=1)&(np.mgrid[0:30,0:40][0]<10)]=(*BAS[0],255); h.a[q2<=.66]=(*DK,255); h.a[q2<=.58]=(*hx('#3a2a34'),255); n=rausch(40,30,3,5); h.a[(q2<=.5)&(n>.66)]=(*GLUT[3],255); h.a[(q2<=.4)&(n>.80)]=(*GLUT[1],255); h.kontur(DK); auf(z,h.a,11*T+11-20,9*T-2)
    pfeil(z,11*T+11,17*T-8,'s'); z[17*T:18*T,11*T:12*T,:3]=hx('#fff0d0')
    Q=[(3*T,4*T+10,120,1,'#ffb060'),(9*T,4*T+10,130,1,'#ffb060'),(15*T,4*T+10,120,1,'#ffb060'),(2*T+10,12*T,110,1,'#ffb060'),(19*T,12*T,110,1,'#ffb060'),(11*T+11,16*T+8,70,.95,'#fff0d8'),(11*T+11,10*T,60,.62,'#ffc890')]
    if not ebenen:
        if leute_an:
            for q_ in o['trainer']: b,m=figurbild(q_['name']); x,y=q_['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
        if hauptfigur: b,x,y,m=hauptfigur; O.append([(y+1)*T-.4,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    O.sort(key=lambda q_:q_[0])
    for u,b,x,y,rx,ry in O:
        if rx: schatten(z,x+b.shape[1]/2+1,int(u)-2,rx,ry,.74)
    if ebenen: return z,O,Q
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    if hauptfigur: Q.append((hauptfigur[1]*T+11,hauptfigur[2]*T+8,92,.92,'#fff0d8'))
    return licht(z,Q,dunkel=.50) if dunkel else z
if __name__=='__main__':
    z=schmiede(hauptfigur=(haupt('m','r',muetze=True),11,13,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
