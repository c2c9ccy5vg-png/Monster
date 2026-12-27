"""Mooshain als Stilprobe: dieselbe Karte, dieselben Leute, dieselben Plaetze wie im Spiel"""
from welt import *
from haus import rasthaus,halle
import sys
k=json.load(open('karte.json')); rows=k['rows']
def pfeil(z,x,y,richtung):
    c=hx('#fff6e0'); d=hx('#b0926a')
    for i in range(6):
        for s in (-1,1):
            yy=y+(i if richtung=='n' else -i); xx=x+s*i
            for j in (0,1):
                z[yy+j,xx,:3]=c
            z[yy+2,xx,:3]=d
def stehend(held_bild=None,m0=9):
    r=np.random.default_rng(4); st=[]
    for y,l in enumerate(rows):
        for x,c in enumerate(l):
            if c=='T' and not (x in (10,11) and y in (0,17)):
                b=baum(MOOS,(x*7+y*13)%6); st.append([(y+1)*T,b,x*T+T//2-b.shape[1]//2+int(r.integers(-1,2)),(y+1)*T-b.shape[0]+2+int(r.integers(-2,2)),14,5])
            if c=='U': b=busch(MOOS,x); st.append([(y+1)*T-2,b,x*T-1,(y+1)*T-20,10,4])
    a=rasthaus(); st.append([6*T-1,a,3*T+55-60,6*T-(a.shape[0]-2),0,0])
    a=halle(); st.append([6*T-1,a,16*T+11-46,6*T-(a.shape[0]-2),0,0])
    def mensch(b,x,y,m=9): st.append([(y+1)*T,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
    mensch(held('v') if held_bild is None else held_bild,10,8,m0)
    for n,(x,y),m in zip(('marta','nele','kurt','ove'),k['city']['npcs'],(9,9,11,9)): mensch(person(n),x,y,m)
    return st
def male(held_bild=None,m0=9):
    kk=[list(r) for r in rows]
    for x in (10,11): kk[0][x]='P'; kk[17][x]='P'
    z,weg,wa=boden([''.join(r) for r in kk],MOOS)
    bruecke(z,10*T,12*T,2*T)
    for i,(x,y) in enumerate([(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='M']): blumen(z,x*T,y*T,i)
    pfeil(z,11*T,1*T+8,'n'); pfeil(z,11*T,16*T+14,'s')
    st=sorted(stehend(held_bild,m0),key=lambda t:t[0])
    # Schlagschatten der Haeuser nach rechts unten
    for u,b,x,y,rx,ry in st:
        if rx: schatten(z,x+b.shape[1]/2+(1 if rx>8 else 0),u-(3 if rx>8 else 2),rx,ry,.80 if rx>8 else .76)
        else:
            h=5; z[u:u+h,x+4:x+b.shape[1]-2,:3]=(z[u:u+h,x+4:x+b.shape[1]-2,:3]*.80).astype(np.uint8)
    for u,b,x,y,rx,ry in st: auf(z,b,x,y)
    return z
if __name__=='__main__':
    z=male(); Image.fromarray(z[...,:3]).save('mooshain.png')
    Image.fromarray(z[...,:3]).crop((55,44,55+352,44+352)).resize((1056,1056),Image.NEAREST).save('ansicht.png')
