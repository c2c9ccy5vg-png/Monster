"""Farbrampen aller acht Gebiete aus den Farben im Spiel ableiten"""
import colorsys
from figur import hx,mix
import json,os
HIER=os.path.dirname(os.path.abspath(__file__))
GEB=[(n,d) for n,d in json.load(open(os.path.join(HIER,'farben.json'),encoding='utf-8'))]      # Name und Farben je Gebiet, aus dem Spiel ausgelesen
def hsv(c,s=1.,v=1.,plus=0.):
    r,g,b=[x/255 for x in c]; h,ss,vv=colorsys.rgb_to_hsv(r,g,b); return tuple(int(round(x*255)) for x in colorsys.hsv_to_rgb(h,min(1,ss*s),max(0,min(1,vv*v+plus))))
def rampen(s):
    c={k:hx(v) for k,v in s.items()}; g=c['grass']; p=c['path']; w=c['water']; b=c['tree']
    return dict(gras=[hsv(g,.86,1.05,.04),g,c['grass2'],hsv(c['tall'],.95,1.08),c['tall2']],weg=[hsv(p,.82,1.04,.02),p,hsv(p,1.12,.90),hsv(p,1.2,.77)],
        wasser=[None,hsv(w,.95,1.06),hsv(w,1.05,.95),hsv(w,.62,1.18,.06),hsv(w,.22,1.05,.28)],erde=[hsv(p,1.25,.80),hsv(p,1.4,.63),hsv(p,1.45,.47),hsv(w,1.1,.62)],
        baum=[hsv(b,1.05,.80),hsv(c['tree2'],1.,.98),hsv(c['tree2'],.95,1.28),hsv(c['tree2'],.80,1.62)],stamm=[hsv(hx(s['trunk']),.9,1.4),hx(s['trunk']),hsv(hx(s['trunk']),1.05,.72)],dunkel=hsv(b,1.1,.48))
if __name__=='__main__':
    from welt import *; from haupt import haupt; from figur import held,person
    W=Image.new('RGB',(4*182+10,2*122+8),(233,228,218))
    for i,(n,s) in enumerate(GEB):
        st=rampen(s); rows=['........','........','........','PPPPPPPP','PPPPPPPP','........']; z,_,_=boden(rows,st,seed=i+2)
        for b,x,y,m in ((held('v'),1,2,9),(haupt('j'),3,2,14),(haupt('m'),5,2,14),(haupt('j','r'),1,4,14),(haupt('m','s',1),3,4,14),(haupt('j','e',1),5,4,14),(person('fabian'),6,2,9)):
            schatten(z,x*T+T/2,(y+1)*T-2,7,3,.76); auf(z,b,x*T+11-m,(y+1)*T-b.shape[0]-1)
        im=Image.fromarray(z[...,:3]).crop((0,12,176,130)); W.paste(im,(4+(i%4)*182,4+(i//4)*122))
    W.resize((W.width*2,W.height*2),Image.NEAREST).save('ansicht.png')
