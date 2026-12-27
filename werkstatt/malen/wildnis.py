"""Zugewucherte Wiese: hohes Gras in drei Gruentoenen, dazwischen Aehren, Farn, Fingerhut und Wiesenblumen.
Jede Pflanze hat einen Fusspunkt und wird danach einsortiert, vorne stehende verdecken Beine."""
from dinge import *
AEHRE=['....y....','...yyo...','...yoo...','...yyo...','....o...y','....b..yo','.y..b..yo','yyo.b..yo','yoo.b..b.','.yo.b.b..','.b..b.b..','.b..bb...','..b.bb...','..b.b....','...bb....','...bb....','....b....']
FARN=['...h.......h...','..hb..h.h..bh..','.h.bh.b.b.hb.h.','h.hbbhb.bhbbh.h','.hb.bbbhbbb.bh.','h..hbbbbbbbh..h','.hhb.bbdbb.bhh.','.....hbdbh.....','......bdb......','.......d.......']
FINGERHUT=['...p...','..ppP..','..pPP..','..ppPp.','.pPPp..','.ppPpP.','..pPPp.','.pPppP.','.ppPPp.','..bPp..','...b...','..hb.h.','.hhbhh.','.hbbbh.','..bbb..','...b...']
BLUME=['.a.','aYb','.b.','.g.','.g.','.gh','.g.','.g.']
HOCH=[['.....h.....','.h...hb....','.hb..hb..h.','..hb.hbb.hb','h.hb.hbb.hb','hb.hbhbbhb.','hb.hbhbbhb.','.hbhbhbbbb.','.hbbhbbhbbd','..hbbbbhbbd','..hbbbbhbd.','..bbbbbbbd.','...bbbbbd..','...dbbbd...','....ddd....'],
      ['...h....h..','...hb..hb..','.h.hb..hb.h','.hb.hb.hb.h','..hbhbhbbhb','..hbhbhbbhb','h.hbbhbbhb.','hb.hbhbbhb.','.hbhbbbhbbd','.hbbhbbhbd.','..hbbbbbbd.','..bbbbbbd..','...bbbbbd..','...dbbbd...','....ddd....']]
def toene(st):
    g=st['gras']; n=[mix(g[0],g[1],.35),mix(g[3],g[4],.35),mix(g[4],hx('#17352b'),.42)]
    return [n,[mix(n[0],hx('#e6e69a'),.30),mix(n[1],hx('#a9b858'),.26),mix(n[2],hx('#5a7a3a'),.18)],[mix(n[0],hx('#7fcf9a'),.42),mix(n[1],hx('#2f7a5a'),.30),mix(n[2],hx('#123a34'),.28)]]
def wildwuchs(st,x0,y0,b,h,frei=None,seed=3,dichte=1.0,schritt=(11,8)):
    """Pflanzen fuer das Rechteck in Punkten. frei(x,y) -> 0 zugewachsen, 1 frei, dazwischen niedrig"""
    r=np.random.default_rng(seed); K=toene(st); fl=rausch(b+40,h+40,26,seed+1); fe=rausch(b+40,h+40,17,seed+2); O=[]
    BF=[('#fff6d0','#f5b83d','#ffe27a'),('#ffffff','#cfd9ea','#ffd75e'),('#b9d0ff','#6a8fe0','#3f5fae'),('#ffe3ec','#f07f9f','#ffd75e')]
    for j,yy in enumerate(range(0,h+1,schritt[1])):
        for i,xx in enumerate(range(0,b+1,schritt[0])):
            x=x0+xx+(5 if j%2 else 0)+int(r.integers(-1,2)); y=y0+yy+int(r.integers(-1,2)); q=frei(x,y) if frei else 0
            if q>=1 or x<x0 or x>x0+b or y>y0+h or r.random()>dichte: continue
            f=fl[min(h+39,yy),min(b+39,xx)]; k=K[1] if f>.60 else K[2] if f<.36 else K[0]; w=r.random(); e=fe[min(h+39,yy),min(b+39,xx)]; M=Bild(17,20); c={'h':k[0],'b':k[1],'d':k[2]}
            if q>0:                                             # niedergetretener Rand
                if r.random()<.75: z=['.h..h.','hb.hb.','.bdb..']; M.raster(5,16,z,c)
                else: continue
            elif w<.10 and e>.56: M.raster(4,2,AEHRE,{'y':hx('#f2dd8a'),'o':hx('#c9a24a'),'b':mix(k[1],hx('#b9b05a'),.45)})
            elif w<.14 and e<.40: M.raster(1,9,FARN,{'h':mix(k[0],hx('#5fc48a'),.5),'b':mix(k[1],hx('#2a7a56'),.5),'d':k[2]})
            elif w<.19 and e<.30: M.raster(5,3,FINGERHUT,{'p':hx('#e2a8ee'),'P':hx('#a566c8'),**c})
            elif .19<=w<.25:
                a,bb,m=BF[int(r.integers(4))]; M.raster(6,9+int(r.integers(0,3)),BLUME,{'a':hx(a),'b':hx(bb),'Y':hx(m),'g':k[2],'h':k[1]})
            elif .25<=w<.52: M.raster(3,4+int(r.integers(0,2)),HOCH[int(r.integers(2))],c)
            else: M.raster(3,8+int(r.integers(0,2)),HALME[int(r.integers(3))],c)
            O.append([y,M.a,x-8,y-19,0,0])
    return O
def grund(z,st,x0,y0,b,h,frei=None,seed=5):
    """dunkler Boden unter dem hohen Gras, Trampelpfade bleiben hell"""
    Y,X=np.mgrid[0:z.shape[0],0:z.shape[1]]; n=rausch(z.shape[1],z.shape[0],5,seed+40); g=st['gras']; m=(X>=x0-3+n*4)&(X<x0+b+3-n*4)&(Y>=y0-2+n*4)&(Y<y0+h+3-n*4)
    if frei is not None: q=frei(X,Y); m&=q<.75+(n-.5)*.5
    z[m,:3]=g[3]; z[m&(n>.58),:3]=g[4]; z[m&(n<.22),:3]=mix(g[4],hx('#17352b'),.3)
