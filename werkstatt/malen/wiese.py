"""Bindungswiese: zugewuchert, mit Lichtung um den Steinkreis. Vom Kreis fuehren drei Wildspuren zu den drei Startern (Fassung 2, vom Nutzer gewaehlt)"""
from karte import *
from wildnis import *
X0,Y0,BW_,HW=T+2,T+6,20*T-4,10*T-4; CX,CY=10*T+22,6*T+8; ohne=[r.replace(',','.') for r in ORTE['bindungswiese']['rows']]
START_ORT={'feuer':(4,2),'wasser':(10,2),'pflanze':(16,2)}
def kurve(a,b,c,n=60):
    t=np.linspace(0,1,n)[:,None]; a,b,c=map(np.array,(a,b,c)); return (1-t)**2*a+2*t*(1-t)*b+t*t*c
SPUR=[kurve((CX-30,CY-24),(CX-62,CY-60),(4*T+22,3*T-1)),kurve((CX-6,CY-36),(CX-18,CY-50),(10*T+11,3*T-3)),kurve((CX+30,CY-24),(CX+62,CY-60),(16*T,3*T-1))]
def pfad_mitte(y): return CX+5*np.sin((y-CY)/17.)
def abstand(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); d=np.full(np.broadcast(x,y).shape,1e9)
    for s in SPUR:
        for px,py in s: d=np.minimum(d,np.hypot(x-px,(y-py)*1.25))
    return d
def frei2(x,y):
    """1 in der Lichtung und auf dem Pfad, weicher Rand, auf den Wildspuren niedriges Gras"""
    k=np.hypot(x-CX+.5,(y-CY)*1.18); a=np.clip((55-k)/7,0,1); d=np.abs(x-pfad_mitte(y)); p=np.where(np.asarray(y)>CY+30,np.clip((14-d)/5,0,1),0); s=np.clip((9-abstand(x,y))/4,0,1); return np.maximum(np.maximum(a,p),s)
def nester(x,y):
    """dort, wo ein Starter steht, wachsen keine hohen Halme, davor nur niedrige"""
    s=0
    for a,b in START_ORT.values():
        d=np.abs(x-(a*T+11)); u=(b+1)*T; s=np.maximum(s,np.where((d<9)&(y>u-9)&(y<=u-2),1,np.where((d<13)&(y>u-9)&(y<u+9),.5,0)))
    return s
def fuss_halme():
    """ein paar kurze Halme vor den Fuessen der Starter, damit sie im Gras stehen und nicht darauf"""
    k=toene(MOOS)[0]; o=[]; Z=['..h...h.','h.hb.hb.','hbhbhbbh','.bbdbdb.']
    for i,(a,b) in enumerate(START_ORT.values()):
        for j,dx in enumerate((-11,-3,5)):
            m=Bild(8,4); m.raster(0,0,Z if (i+j)%2 else [q[::-1] for q in Z],{'h':k[0],'b':k[1],'d':k[2]}); u=(b+1)*T+(j%2); o.append([u,m.a,a*T+11+dx,u-8+(j%2),0,0])
    return o
def halm_reihe():
    """drei Bueschel dicht vor der Figur"""
    k=toene(MOOS)[0]; o=[]
    for i in range(3): b=Bild(17,20); b.raster(3,9-(i%2),HALME[i],{'h':k[0],'b':k[1],'d':k[2]}); o.append((0,b.a))
    return o
def wiese(art,hf=None,ort=(10,7,14),**k_):
    fr=(lambda x,y: np.maximum(frei2(x,y),nester(x,y))) if art==2 else nester
    def bo(z,st):
        Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; n=rausch(z.shape[1],z.shape[0],5,91)
        if art==2:
            m=(np.abs(X-pfad_mitte(Y))<9+(n-.5)*6)&(Y>CY+36)&(Y<11*T); z[m,:3]=mix(st['gras'][1],st['weg'][1],.55); z[m&(n>.55),:3]=st['weg'][2]
        grund(z,st,X0,Y0,BW_,HW,frei2 if art==2 else None)
        if art==2:
            s=abstand(X,Y); m=s<4.6+(n-.5)*5; z[m,:3]=mix(st['gras'][1],st['weg'][1],.42); z[m&(n>.52),:3]=mix(st['gras'][2],st['weg'][2],.5); bindungskreis(z,CX,CY,st)
    return male_ort('bindungswiese',hauptfigur=(hf,*ort) if hf is not None else None,zusatz=START,karte=ohne,boden_extra=bo,objekte=wildwuchs(MOOS,X0,Y0+8,BW_,HW-4,fr)+fuss_halme()+([[(ort[1]+1)*T+4,q[1],ort[0]*T+11-17+i*9-1,(ort[1]+1)*T-16,0,0] for i,q in enumerate(halm_reihe())] if art==1 and hf is not None else []),im_gras=(art==1 or None),pfeile=k_.pop('pfeile',art==2),**k_)
if __name__=='__main__':
    z=wiese(2,haupt('m','r',muetze=True)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
