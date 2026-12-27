"""Dinge, die sich im Spiel aendern: Funde, geoeffnete Luke, leere Vitrine, erkaltete Lava"""
from innen import *
from asche import *
from krater_innen import *
import liga_orte as LO
from kueste_orte import luke
def splitter():
    """ein Kronensplitter, warm und golden. Schwebt eine Handbreit ueber dem Boden"""
    b=Bild(15,19); b.raster(2,1,['....a......','...aab.....','...aabb....','..aaabb..a.','..aaabbbab.','.aaaabbbab.','.aaabbbcabb','aaaabbbcabb','aaabbbbcbbc','.aabbbccbbc','.aabbbccbc.','..abbccc.c.','..abbccc...','...bccc....','...bcc.....','....c......'],{'a':hx('#fffbe0'),'b':hx('#ffd35a'),'c':hx('#d9862a')}); b.kontur(DK); return b.a
def funkeln(i):
    """Glanzstern in drei Groessen"""
    b=np.zeros((9,9,4),np.uint8); w,g=(255,255,255),hx('#ffe9a0')
    def p(x,y,c): b[y,x]=(*c,255)
    p(4,4,w)
    if i>0: [p(4+a,4+c,g if i==1 else w) for a,c in ((1,0),(-1,0),(0,1),(0,-1))]
    if i>1: [p(4+a,4+c,g) for a,c in ((2,0),(-2,0),(0,2),(0,-2),(3,0),(-3,0),(0,3),(0,-3))]
    return b
def luke_offen():
    """die Ladeluke steht offen: dunkler Schacht, der Deckel lehnt daneben"""
    a=np.zeros((40,40,4),np.uint8); luke(a,0,0); a=a[:20,:22].copy(); q=np.nonzero(a[...,3]); y0,y1,x0,x1=q[0].min(),q[0].max(),q[1].min(),q[1].max(); b=Bild(22,20); b.r(x0,y0,x1-x0+1,y1-y0+1,DK); b.r(x0+1,y0+1,x1-x0-1,y1-y0-1,hx('#1c1420')); b.r(x0+1,y0+1,x1-x0-1,2,hx('#5a3f2e')); b.r(x0+1,y0+1,x1-x0-1,1,hx('#8a6444'))
    for i,y in enumerate(range(y0+5,y1-1,3)): b.r(x0+6,y,x1-x0-11,1,mix(hx('#8a6444'),hx('#1c1420'),.25+i*.2))          # Leiter nach unten
    return b.a
def vitrine_leer():
    a=LO.vitrine().copy(); G=(hx('#c4e4f0'),hx('#eefaff')); H_,W_=a.shape[:2]; voll=LO.vitrine()
    for y in range(14,30):
        for x in range(10,24):                                       # Splitter samt Umriss weg, Kissen und Glas bleiben
            c=tuple(int(v) for v in voll[y,x,:3])
            if c in(tuple(G[0]),tuple(G[1]),(255,255,255)): continue
            if y<44-17: a[y,x,:3]=G[0]
    return a
def lava_kalt(seed=1):
    """erkaltete Lavastelle nach dem Sieg ueber die Hexe: schwarze Kruste mit Schollen, begehbar"""
    b=lavaloch(0,seed).copy(); Y,X=np.mgrid[0:44,0:44]; h=np.array(b[...,:3]).astype(int); glut=(h[...,0]>120)&(h[...,0]>h[...,2]+40); r=np.random.default_rng(seed+4); P=r.uniform(4,40,(8,2)); d=np.sort(np.stack([np.hypot(X-a,Y-c) for a,c in P]),0); K=f4('#7a6a74','#5c4d59','#453845','#2c222e'); b[glut,:3]=K[1]; n=rausch(44,44,7,seed+2); b[glut&(n>.6),:3]=mix(K[0],K[1],.4); b[glut&(n<.4),:3]=K[2]; s=glut&(d[1]-d[0]<1.3); b[s,:3]=K[3]; b[np.roll(s,1,0)&glut&~s,:3]=K[0]; return b
if __name__=='__main__':
    L=[splitter(),funkeln(0),funkeln(1),funkeln(2),luke_offen(),LO.vitrine(),vitrine_leer(),lavaloch(0,1),lava_kalt(1),lava_kalt(2),LO.tuersiegel(),LO.tuersiegel(True)]; W=np.zeros((56,sum(b.shape[1]+6 for b in L)+6,4),np.uint8); W[:]=(120,110,130,255); x=6
    for b in L: auf(W,b,x,54-b.shape[0]); x+=b.shape[1]+6
    Image.fromarray(W[...,:3]).resize((W.shape[1]*4,W.shape[0]*4),Image.NEAREST).save('ansicht.png')
