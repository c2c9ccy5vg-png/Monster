"""Malt einen beliebigen Ort des Spiels aus seinen Kartenzeilen. Aendert nichts an der Karte."""
import json,os
from welt import *
from haus import rasthaus,halle
from dinge import *
from figur import held,person
from haupt import haupt
import leute,seiten,leute1,baukasten,leute2,leute3,leute4,leute5,leute6,leute7
from gebiete import GEB,rampen
import wald,waldbau,kueste,kuestenbau,steppe,steppenbau,asche,moor,gebirge,liga
HIER=os.path.dirname(os.path.abspath(__file__))
ORTE={o['id']:o for o in json.load(open(os.path.join(HIER,'orte.json'),encoding='utf-8'))}
ALT={'Alte Marta':('marta',9),'Junge Nele':('nele',9),'Händler Kurt':('kurt',11),'Wanderer Ove':('ove',9),'Fabian':('fabian',9),'Rivale Kai':('kai',9)}
MITTE={'Dorfältester Ruben':9,'Kräutersammlerin Nora':12,'Wanderin Lea':12}
def ansicht(name,r='v'):
    """Person aus einer Blickrichtung, gleich in welchem Gebiet sie gezeichnet ist"""
    return leute1.ansicht(name,r) if name in leute1.P else baukasten.ansicht(name,r) if name in baukasten.P else seiten.ansicht(name,r)
def figurbild(name):
    if name in leute1.P or name in baukasten.P: return ansicht(name)
    if name in ALT: n,m=ALT[name]; return person(n),m
    if name in leute.L: return leute.L[name](),MITTE.get(name,9)
    return held('v'),9
def pfeil(z,x,y,r):
    c,d=hx('#fff6e0'),hx('#b0926a')
    for i in range(6):
        for s in (-1,1):
            yy=y+(i if r=='n' else -i); xx=x+s*i
            for j in (0,1): z[yy+j,xx,:3]=c
            z[yy+2,xx,:3]=d
# Was in welchem Gebiet wie aussieht. Fehlt ein Eintrag, gilt die Mooswiese
GRUNDART=dict(st=MOOS,baum=lambda st,x,y,rand: baum(st,(x*7+y*13)%6),busch=lambda st,x,y: busch(st,x),fels=lambda st,x,y: fels(st,x*3+y),halme=halme,blumen=blumen,grund=None,flanke=lambda ziel: (lambda i: menhir(i+1)) if 'steinkreis' in ziel else (lambda i: pfosten()),bruecke=None,haus=None)
ARTEN={0:GRUNDART,1:{**GRUNDART,**wald.art(),'bruecke':waldbau.furt,'haus':lambda c: (waldbau.stumpfhaus(schild=True),66) if c=='H' else waldbau.waldhalle()},2:kueste.art(),(2,'stadt'):kueste.art(True),3:steppe.art(),(3,'stadt'):steppe.art(True),4:asche.art(),(4,'stadt'):asche.art(True),5:moor.art(),(5,'stadt'):moor.art(True),6:gebirge.art(),(6,'stadt'):gebirge.art(True),7:liga.art(),(7,'stadt'):liga.art(True)}
def male_ort(id,hauptfigur=None,nord_zu=False,extra=(),st=None,leute_an=True,zusatz=None,karte=None,boden_extra=None,haeuser=(),dinge=(),objekte=(),im_gras=None,pfeile=True,ebenen=False,haus=None,ohne_fels=False):
    """extra: Felder, die als Weg gemalt werden, obwohl sie in der Karte Wiese sind. hauptfigur: (bild,x,y,mitte)"""
    o=ORTE[id]; rows=[list(r) for r in (karte or o['rows'])]; H,B=len(rows),len(rows[0]); art=ARTEN.get((o['area'],o['loc'])) or ARTEN.get(o['area'],GRUNDART); st=st or (art['st'] if o['area'] in ARTEN else rampen(GEB[o['area']][1]))
    R=[r[:] for r in rows]; G=[r[:] for r in rows]; ziel={}
    for l in o['link']:
        x,y=l['pos']
        if y<H and R[y][x]=='C': ziel[(x,y)]=l['ziel']
    def auf_machen(x,y):                                    # Rand hinter einem Ausgang oeffnen
        for dx,dy in ((-1,0),(1,0),(0,-1),(0,1)):
            a,b=x+dx,y+dy
            if (a in(0,B-1) or b in(0,H-1)) and 0<=a<B and 0<=b<H and R[b][a]=='T': G[b][a]='P'; R[b][a]='.'
    flanke={}
    for y in range(H):
        for x in range(B):
            c=R[y][x]
            if c in 'NSD' and o['loc']!='arena':
                G[y][x]='P'; auf_machen(x,y)
                if c=='S' and y==H-3: G[y+1][x]=G[y+2][x]='P'; R[y+2][x]='.'
            if c=='C' and 'hoehle' in ziel.get((x,y),''): pass
            elif c=='C':
                auf_machen(x,y); f=art['flanke'](ziel.get((x,y),'')) or (lambda i: pfosten())
                for a in (0,B-1):
                    if abs(a-x)==1: flanke[(a,y-1)]=(f,0); flanke[(a,y+1)]=(f,1)
    for x,y in extra: G[y][x]='P'
    for y in range(H):                                      # ein Bach fliesst unter den Randbaeumen weiter, statt rund zu enden
        for a,b in ((0,1),(B-1,B-2)):
            if G[y][a]=='T' and G[y][b]=='W': G[y][a]='W'
    for x in range(B):                                      # oben und unten oeffnet sich die Baumreihe fuer ihn
        for a,b in ((0,1),(H-1,H-2)):
            if G[a][x]=='T' and G[b][x] in 'WK': G[a][x]='W'; R[a][x]='.'
    z,weg,wa=boden([''.join(r).translate({80:46,87:46,67:46} if art.get('gerade') else {}) for r in G],st,seed=3+o['area'],sand=art.get('sand'),bucht=art.get('bucht',0))
    if art.get('gerade'): boden.pfad=weg=np.kron(np.array([[c in 'PC' for c in r] for r in G]),np.ones((T,T)))>0      # schnurgerade Wege, Wasser malt der Ort selbst
    gras=[(x,y) for y in range(H) for x in range(B) if rows[y][x]==',']
    if gras: hochgras(z,st,gras)
    if art.get('teich',True) and sum(r.count('W') for r in rows)>=6 and not any('WWWWWWWW' in ''.join(q) for q in rows): seerosen(z,wa,st,seed=o['area']+1)
    if art['grund']: art['grund'](z,rows,weg,wa,seed=o['area']*10+len(id))
    if boden_extra: boden_extra(z,st)
    steht={tuple(q['pos']) for q in o['trainer']+o['npc'] if q.get('pos')}|{(x,y) for x,y in flanke}
    O=[]; OBEN=[]; r=np.random.default_rng(4); n=0; gross=art.get('teich',True) and sum(q.count('W') for q in rows)>=6 and not any('WWWWWWWW' in ''.join(q) for q in rows)
    for y in range(H):
        x=0
        while x<B:
            c=R[y][x]
            if c in 'OUT' and any((x,y)==(a,d) for _,a,d in dinge): x+=1; continue
            if c=='V':
                m=1
                while x+m<B and R[y][x+m]=='V': m+=1
                (art.get('huegel') or huegel)(z,x*T,y*T,m,st,seed=x+y); x+=m; continue
            if c=='M': art['blumen'](z,x*T,y*T,n); n+=1
            if c==',': O+=art['halme'](st,x,y)
            if c=='T' and (x,y) in flanke: f,i=flanke[(x,y)]; b=f(i); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,7,3]); x+=1; continue
            if c=='T': rand=y>0 and (rows[y-1][x] not in 'TB' or (x,y-1) in flanke); b=baum(st,(x*7+y*13)%6,flach=y>0 and rows[y-1][x]=='C') if art is GRUNDART else art['baum'](st,x,y,rand,(x,y-1) in steht)
            if c=='T' and b is not None: O.append([(y+1)*T,b,x*T+T//2-b.shape[1]//2+int(r.integers(-1,2)),(y+1)*T-b.shape[0]+2+int(r.integers(-2,2)),14,5])
            if c=='W' and gross and y+1<H and x+1<B and R[y+1][x] not in 'WK' and (R[y][x-1] not in 'WK' or R[y][x+1] not in 'WK'):
                li=R[y][x-1] not in 'WK'; b=schilf(st,x+y); O.append([(y+1)*T-3,b,x*T+(1 if li else T-17),(y+1)*T-b.shape[0]-1,0,0])
            if c=='U': b=art['busch'](st,x,y); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0],10,4])
            if c=='O' and not ohne_fels: b=art['fels'](st,x,y); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,11,4])
            if c=='K' and (x==0 or R[y][x-1]!='K') :
                m=1
                while x+m<B and R[y][x+m]=='K': m+=1
                quer=(y>0 and R[y-1][x]=='W' and y+1<H and R[y+1][x]=='W') or (y+1<H and R[y+1][x]=='W' and R[y-1][x]!='P')
                (art['bruecke'] or (bruecke_quer if quer else bruecke))(z,x*T,y*T,m*T)
            if c=='C':
                zi=ziel.get((x,y),'')
                if 'hoehle' in zi: loch(z,x*T,y*T,st)
            x+=1
    for y in range(H):                                      # Ausgaenge
        for x in range(B):
            c=rows[y][x]; ende=x>0 and rows[y][x-1]==c
            if c=='N' and ende:
                b=(art.get('schranke') or schranke)(nord_zu); O.append([(y+1)*T-3,b,x*T-b.shape[1]//2,(y+1)*T-b.shape[0]-2,0,0])
                if not nord_zu: pfeil(z,x*T,y*T-4,'n')
            if c in 'SD' and ende and o['loc']!='arena' and pfeile: pfeil(z,x*T,(y+1)*T-8,'s')
    for y in range(H):                                      # Haeuser an ihren Tueren
        for x in range(B):
            c=rows[y][x]
            if c in 'HA':
                b,m=(haus or art['haus'])(c) if haus or art['haus'] else ((reetdachhaus(),61) if id=='lichthausen' else (rasthaus(),60)) if c=='H' else (halle(),46)
                O.append([(y+1)*T-1,b,x*T+11-m,(y+1)*T-(b.shape[0]-2),0,0])
    for q in o['npc']:
        if q.get('n')=='Wegweiser': b=wald.wegweiser(); x,y=q['pos']; O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,7,3])
    O+=[list(q) for q in objekte]
    for b,u,x in haeuser: O.append([u*T-1,b,x,u*T-(b.shape[0]-2),0,0])
    for b,x,y in dinge: O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,11,4])
    if leute_an:
        for q in o['trainer']+o['npc']:
            n=q.get('name') or q.get('n')
            if q.get('kind') in('stone','shelf') or not q.get('pos') or n=='Wegweiser': continue
            if q.get('bond'): b,m=zusatz[q['bond']],13
            else: b,m=figurbild(n)
            x,y=q['pos']; O.append([(y+1)*T-.5,b,x*T+11-m,(y+1)*T-b.shape[0]-1,7,3])
            zn='geschenk' if q.get('gift') else 'krone' if q.get('kind')=='boss' else 'rivale' if q.get('kind')=='rival' else 'doppel' if q.get('dbl') else None
            if zn: OBEN.append((zeichen(zn),x*T+5,(y+1)*T-b.shape[0]-11))
    if hauptfigur:
        b,x,y,m=hauptfigur
        if im_gras: b=b.copy(); b[-6:]=0                          # im hohen Gras fehlen die Beine, die Halme davor schliessen die Luecke
        O.append([(y+1)*T+(3 if im_gras else -.4),b,x*T+11-m,(y+1)*T-b.shape[0]-1,0 if im_gras else 7,3])
    O.sort(key=lambda q:q[0])
    for u,b,x,y,rx,ry in O:
        u=int(u)
        if rx: schatten(z,x+b.shape[1]/2+(1 if rx>8 else 0) if rx>8 else x+min(b.shape[1]/2,14)+1,u-(3 if rx>8 else 2),rx,ry,.80 if rx>8 else .76)
        elif b.shape[1]>100: z[u:u+5,x+4:x+b.shape[1]-2,:3]=(z[u:u+5,x+4:x+b.shape[1]-2,:3]*.80).astype(np.uint8)
    if ebenen: return z,O                                       # Boden und stehende Dinge getrennt, fuer paket.py
    for u,b,x,y,rx,ry in O: auf(z,b,x,y)
    for b,x,y in OBEN: auf(z,b,x,y)
    return z
def mini(id):
    """Mini-Sprite ohne den schwarzen Schatten, den das Spiel darunter malt"""
    a=np.array(Image.open(os.path.join(HIER,f'mini_{id}.png')).convert('RGBA')); u=np.nonzero(a[...,3])[0].max(); d=(a[...,:3].astype(int).sum(2)<100)&(np.mgrid[0:a.shape[0],0:a.shape[1]][0]>u-3); a[d]=0; return a
START={k:mini(k) for k in ('flamko','aquappi','blattli')}
# Trampelpfad auf dem Weg nach Mooshain, nur gemalt. In der Karte bleibt es Wiese
WEG_PRO=[(x,y) for y,(a,b) in {2:(10,11),3:(10,11),4:(9,10),5:(9,10),6:(9,10),7:(9,11),8:(10,12),9:(11,12),10:(11,12),11:(11,12),12:(10,12),13:(10,11),14:(10,11),15:(10,11)}.items() for x in range(a,b+1)]
# Vorschlag fuer den Gameplay-Chat: Lichthausen mit zwei Wohnhaeusern, Brunnen und Teich
LICHT_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T...BBBBB.PP..BBBBB..T','T...BBBBB.PP..BBBBB..T','T...BBHBB.PP..BBBBB..T','T.M..PPPPPPP....P..M.T','T.M..PP...PP....P..M.T','T.........PP....P....T','T.........PPPPPPPPPPCT','T.........PP.........T','T..BBBBB..PP..O......T','T..BBBBB..PP.........T','T..BBBBB..PP....WWW..T','T.M..PPPPPPP..M.WWW..T','T.M.......PP..M.WWW..T','T.........PP.........T','TTTTTTTTTTTTTTTTTTTTTT']
def anfang_vorschlag(h=None,**k):
    a=reetdachhaus(schild=False,tuer=('#a8573f','#7a3a2e','#c97a58'),kamin=24,efeu=-1,alter=.16,seed=5); b=reetdachhaus(schild=False,tuer=('#41639c','#2c4570','#6388c0'),kamin=86,efeu=1,laternen=False,alter=.34,seed=9)
    return male_ort('lichthausen',hauptfigur=(h,11,12,14) if h is not None else None,karte=LICHT_NEU,haeuser=[(a,6,14*T+55-61),(b,14,3*T+55-61)],dinge=[(brunnen(),14,11)],**k)
# Vorschlag fuer den Gameplay-Chat: Fluesterfurt mit Bach und Furt, zwei Wohnhaeusern und dem Fluesterbaum am Platz.
# Der Bach laeuft von Nord nach Sued, damit die Stadt nicht denselben Grundriss hat wie Mooshain. Das Rasthaus liegt am Westufer
FURT_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.......W.NN.........T','T.......WWPP.........T','T.TBBBBB.WPP...BBBBT.T','T.TBBBBB.WPP...BBBBT.T','T..BBHBB.WPP...BABBB.T','T....PP..WPP....PP...T','T...UPP.WWPP....PU...T','T....PP.W.PP.O..PP...T','T....PP.W.PP....PP...T','T.PPPPPPKPPPPPPPPPPPPT','T.PPPPPPKPPPPPPPPPPP.T','T.......W.PP.........T','T.BBBB..W.PPM...BBBB.T','T.BBBB..WWPP....BBBB.T','T.BBBB...WPP....BBBB.T','T..PPPPPPKSSPPPPPPP..T','TTTTTTTTTTTTTTTTTTTTTT']
def furt_vorschlag(h=None,**k):
    a=waldbau.stumpfhaus(88,-8,seed=5,hoehe=88,neig=-6,fenster=((24,28),),tuerfarbe=('#41639c','#2c4570','#6388c0')); b=waldbau.stumpfhaus(88,10,seed=8,hoehe=84,neig=8,fenster=((-24,27),),tuerfarbe=('#a8573f','#7a3a2e','#c97a58')); L=waldbau.laternenpfahl()
    def schein(z,st):
        for x,y,r_ in ((4*T+20,8*T+2,30),(17*T+20,8*T+2,30),(5*T+11,6*T+4,34),(16*T+11,6*T+4,38),(3*T+6,16*T+4,28),(18*T+10,16*T+4,28),(13*T+11,9*T,26)): waldbau.lichtschein(z,x,y,r_)
    return male_ort('stadt1',boden_extra=schein,hauptfigur=(h,10,9,14) if h is not None else None,karte=FURT_NEU,haeuser=[(a,16,2*T-11),(b,16,16*T-11)],dinge=[(waldbau.fluesterbaum(),13,8),(L,4,7),(L,17,7)],**k)
# Vorschlag fuer den Gameplay-Chat: Route 3 mit offenem Meer bis zum Kartenrand (rechts war dahinter noch ein Streifen Land)
ROUTE3_NEU=None
def _r3():
    global ROUTE3_NEU
    ROUTE3_NEU=[r if not 3<=y<=15 else r[:15]+r[15:20].replace('.','W')+'WW' for y,r in enumerate(ORTE['route2']['rows'])]
_r3()
def route3(h=None,**k):
    K=kueste; auf_wasser=lambda b,x,y: [y,b,x,y-b.shape[0],0,0]
    return male_ort('route2',hauptfigur=(h,10,10,14) if h is not None else None,karte=ROUTE3_NEU,objekte=[auf_wasser(kuestenbau.pfahlhuette('rot'),2*T-4,7*T-5),auf_wasser(kuestenbau.pfahlhuette('gelb',4),2*T-4,14*T-5),auf_wasser(K.segelboot('blau',2),17*T+14,11*T),auf_wasser(K.ruderboot('gruen'),15*T+4,7*T-4),auf_wasser(K.boje(),19*T+4,5*T),auf_wasser(K.segelboot('rot',1),19*T-2,15*T+8),[9*T-4,K.poller(True),16*T+8,9*T-28,0,0],[8*T-9,K.poller(),16*T+8,8*T-34,0,0]],**k)
# Vorschlag fuer den Gameplay-Chat: Kristallbucht mit offenem Meer, Kai, Leuchtturm auf dem Riff, einem Wohnhaus und Netzgestell
KRISTALL_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T..BBBBB..PP..BBBBB..T','T..BBBBB..PP..BBBBB..T','T..BBHBB..PP..BABBB..T','T....PP...PP...PP....T','T....PP...PP...PP....T','T....PP.U.PP...PP...WW','T....PP...PP...PP..WWW','T.PPPPPPPPPPPPPPPKKWWW','T.PPPPPPPPPPPPPPKWWWWW','T......BB.PP..B.KWWWWW','T.BBBB....PP....KWWWWW','T.BBBB....PP....KWWWWW','T.BBBB....PP....KWWBBW','T.PPPPPPPPSSPPPPPWWBBW','TTTTTTTTTTTTTTTTTWWWWW']
def kristall_vorschlag(h=None,**k):
    K=kueste; a=kuestenbau.fischerhaus(88,'rot','blau',0,3); s1,s2,r1,bo=K.segelboot('rot'),K.segelboot('blau',2),K.ruderboot('gelb'),K.boje(); L=K.laternenpfahl()
    auf_wasser=lambda b,x,y: [y,b,x,y-b.shape[0],0,0]
    return male_ort('stadt2',hauptfigur=(h,11,9,14) if h is not None else None,karte=KRISTALL_NEU,haeuser=[(a,16,2*T-10)],dinge=[(L,8,8)],
        objekte=[auf_wasser(s1,19*T+3,10*T+9),auf_wasser(r1,17*T+3,15*T-4),auf_wasser(bo,17*T+13,13*T-3),auf_wasser(K.leuchtturm(),19*T-17,17*T),[13*T-2,K.netzgestell(),7*T,13*T-35,0,0],[13*T-3,K.faesser(1),14*T-1,13*T-27,10,4],[12*T+4,K.poller(True),16*T+13,12*T-20,0,0],[16*T-4,K.poller(),16*T+13,16*T-28,0,0],[11*T-4,K.poller(),18*T+9,11*T-27,0,0]],**k)
# Vorschlag fuer den Gameplay-Chat: Donnerfeste mit Festungsmauer statt Waldrand (nur gemalt), rundem Platz mit Blitzmast, einer Wohnjurte und einem Schafgatter
DONNER_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T..BBBBB..PP...BBBBB.T','T..BBBBB..PP...BBBBB.T','T..BBHBB..PP...BABBB.T','T....PP...PP....PP...T','T....PP..PPPP...PP...T','T....PP.PPPPPP..PP...T','T....PPPPPPPPPP.PP...T','T.PPPPPPPPBBPPPPPPPPPT','T.PPPPPPPPPPPPPPPPPP.T','T.BBBB..PPPPPP..BBBB.T','T.BBBB...PPPP...BBBB.T','T.BBBB....PP....BBBB.T','T.........PP.........T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
def donner_vorschlag(h=None,rad=True,**k):
    S=steppenbau; a=S.jurte(88,'orange','gruen',seed=5); ring=S.mauerring(ORTE['stadt3']['rows']); ha,tx=S.steppenhalle(rad=rad); m=S.blitzmast(); g=S.gatter()
    return male_ort('stadt3',hauptfigur=(h,11,12,14) if h is not None else None,karte=DONNER_NEU,haeuser=[(a,15,2*T-6)],objekte=ring+[[11*T-3,m,11*T-26,11*T-m.shape[0]+1,0,0],[15*T-3,g,16*T-2,15*T-g.shape[0]+1,0,0]],**({**k,'haus':lambda c: S.rasthaus_jurte() if c=='H' else (ha,tx)}))
def route4(h=None,**k): return male_ort('route3',hauptfigur=(h,10,10,14) if h is not None else None,**k)
# Vorschlag fuer den Gameplay-Chat: Ascheort mit Lavakanal und Bruecke, zwei Wohnhaeusern, offener Schmiede bei Runa und Foerderwagen bei Tom
ASCHE_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T..BBBBB..PP...BBBBB.T','T..BBBBB..PP...BBBBB.T','T..BBHBB..PP...BABBB.T','T....PP...PP....PP...T','T....PP...PP....PP...T','T....PP.B.PPB...PP...T','TBB..PP...PP....PP.BBT','T.PPPPPPPPPPPPPPPPPPPT','T.PPPPPPPPPPPPPPPPPP.T','TLLLLLLLLLKKLLLLLLLLLT','T..BBBB...PP...BBBB..T','T..BBBB...PP...BBBB..T','T..BBBB...PP...BBBB..T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
def asche_vorschlag(h=None,**k):
    A=asche; a,ta=A.schmiedehaus(88,False,5,0,(-28,28),((.55,26),),100); c,tc=A.schmiedehaus(88,False,8,0,(-28,28),((-.55,30),),100); s,l,g=A.schmiedeplatz(),A.lore(),A.glutschale()
    def schein(z,st):
        for x,y,r_ in ((8*T+11,9*T+2,26),(12*T+11,9*T+2,26),(1*T+4,10*T+2,30),(5*T+11,6*T+6,30),(16*T+11,6*T+8,40),(5*T,16*T+3,26),(17*T,16*T+3,26)): lichtschein_(z,x,y,r_)
    return male_ort('stadt4',boden_extra=schein,hauptfigur=(h,11,11,14) if h is not None else None,karte=ASCHE_NEU,haeuser=[(a,16,3*T+44-ta),(c,16,15*T+44-tc)],objekte=[[10*T-3,s,T-4,10*T-s.shape[0]+1,0,0],[10*T-3,l,19*T-4,10*T-l.shape[0]+1,0,0],[9*T-2,g,8*T+2,9*T-36,7,3],[9*T-2,g,12*T+2,9*T-36,7,3]],**k)
def lichtschein_(z,x,y,r): waldbau.lichtschein(z,x,y,r,'#ff9a4a',.34)
ASCHEHAIN_SPERR=[[1,12],[2,12],[3,12],[1,13],[2,13],[3,13],[3,14]]           # Rastplatz mit Zelt und Feuer, im Spiel sperren
def route5(h=None,**k):
    A=asche; return male_ort('route4',hauptfigur=(h,10,10,14) if h is not None else None,boden_extra=lambda z,st: lichtschein_(z,3*T+11,15*T-2,30),objekte=[[14*T-3,A.rastzelt(),1*T-3,14*T-59,0,0],[15*T-2,A.lagerfeuer(),3*T-3,15*T-25,8,3]],**k)
# Vorschlag fuer den Gameplay-Chat: Nebelhalt mit Wasserarmen zwischen den Bohlenwegen, einem Wohnhaus und dem Friedhof bei Odo
NEBEL_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T..BBBBB..PP...BBBBB.T','T..BBBBB..PP...BBBBB.T','T..BBHBB..PP...BABBB.T','TWW..PP.W.PP.WW.PP...T','TWWW.PO.WWPPWWWOPP..WT','TWWW.PP.WWPPWW..PP.WWT','TWW..PP...PP....PP..WT','T.PPPPPPPOPPOPPPPPPPPT','T.PPPPPPPPPPPPPPPPPP.T','TWWW......PP.........T','TWBBBB....PP...BBBBB.T','TWBBBB....PP...BBBBB.T','TWBBBB....PP...BBBBB.T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
def nebel_vorschlag(h=None,**k):
    M=moor; a,ta=M.moorhaus(88,False,6,0,(-28,28),-9); f=M.friedhof(); kn=M.kahn()
    def schein(z,st):
        for x,y,r_ in ((6*T+14,8*T+2,28),(15*T+14,8*T+2,28),(9*T+14,11*T+2,28),(12*T+14,11*T+2,28),(5*T+11,6*T+4,30),(16*T+11,6*T+4,36),(4*T,16*T+3,26)): waldbau.lichtschein(z,x,y,r_,'#c8f58a',.26)
    return male_ort('stadt5',boden_extra=schein,hauptfigur=(h,11,11,14) if h is not None else None,karte=NEBEL_NEU,haeuser=[(a,16,2*T+44-ta)],objekte=[[16*T-3,f,15*T-2,16*T-f.shape[0]+1,0,0],[8*T-4,kn,12*T+8,8*T-30,0,0]],**k)
def route6(h=None,**k):
    M=moor
    def schein(z,st):
        for x,y in ((18,7),(6,13),(14,14)): waldbau.lichtschein(z,x*T+11,y*T+18,30,'#8fe8e0',.22)
    return male_ort('route5',boden_extra=schein,hauptfigur=(h,10,8,14) if h is not None else None,objekte=[[13*T-4,M.kahn(),15*T+6,13*T-30,0,0]],**k)
# Vorschlag fuer den Gameplay-Chat: Felsenwacht mit warmer Quelle, Wachturm, zwei Haeusern und Gorms Werkstatt. Der See in der Mitte bleibt, wie er ist
FELS_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.......BBPPBB.......T','T..BBBBB..PP...BBBBB.T','T..BBBBB..PP...BBBBB.T','TBBBBHBB..PP...BABBB.T','TBB..PP...PP....PP...T','TBB..PP...PP....PP...T','TBB..PP...PP....PP.BBT','TBB..PP...PP....PP.BBT','T.PPPPPPPPPPPPPPPPPPPT','T.PPPPPPPPPPPPPPPPPP.T','T...BBBBPWWWWPBBBB...T','TBB.BBBBPWWWWPBBBB.BBT','T...BBBBPWWWWPBBBB...T','T...BBBBPPPPPPBBBB...T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
def felsen_vorschlag(h=None,dampf=0,feuer=True,**k):
    """dampf=None und feuer=False lassen die bewegten Teile weg, paket.py setzt sie einzeln ein"""
    G=gebirge; a,ta=G.felshaus(70,False,5,0,(-23,23),104,((-.18,1.,.50,.60),(.26,.68,.36,.62)),G.ROTL,.32); b,tb=G.felshaus(70,False,9,0,(-23,23),104,((.16,1.,.48,.60),(-.28,.70,.36,.62)),G.BLAU,-.30); st=lambda id,h_,x,y,dx=0: [(y+1)*T-3,G.steinbild(id,h_),x*T-G.steinbild(id,h_).shape[1]//2+dx,(y+1)*T-G.steinbild(id,h_).shape[0]-1,0,0]
    def boden_(z,s):
        G.quelle(z,9*T-4,12*T+3,13*T+4,15*T+4)
        for x,y,r_ in ((5*T+11,6*T+4,34),(16*T+11,6*T+4,26),(6*T,16*T+2,24),(16*T,16*T+2,24)): waldbau.lichtschein(z,x,y,r_,'#ffcf7a',.26)
    t_=G.wachturm(feuer); w=G.werkstatt(); s_=G.sockel(); O=[st('voltrex',44,9,2),st('umbrakor',38,13,2),st('silvarion',38,2,13,8),[14*T-3,s_,20*T-s_.shape[1]//2-6,14*T-s_.shape[0]-1,0,0],[10*T-2,t_,2*T-t_.shape[1]//2,10*T-t_.shape[0]+1,0,0],[10*T-3,w,20*T-w.shape[1]//2-5,10*T-w.shape[0]+1,0,0]]
    if dampf is not None: O.append([15*T+2,G.dampf(dampf),9*T-4,12*T-22,0,0])
    return male_ort('stadt6',boden_extra=boden_,hauptfigur=(h,11,11,14) if h is not None else None,karte=FELS_NEU,haeuser=[(a,16,6*T-ta),(b,16,16*T-tb)],objekte=O,**k)
def route7(h=None,**k): return male_ort('route6',hauptfigur=(h,11,8,14) if h is not None else None,**k)
# Vorschlag fuer den Gameplay-Chat: Meisterstadt spiegelgleich, die Halle zwei Felder breiter mit der Tuer in der Mitte, zwei Wasserbecken, zwei Haeuser und Aldos Ehrentafel
LIGA_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PP.........T','T..BBBBB..PP.BBBBBBB.T','T..BBBBB..PP.BBBBBBB.T','T..BBHBB..PP.BBBABBB.T','T....PP...PP...PPP...T','T....PP...PP...PPP...T','T..O.PP...PP...PPPO..T','T....PP..OPPO..PPPBB.T','T.PPPPPPPPPPPPPPPPPP.T','T.PPPPPPPPPPPPPPPPPP.T','TBBBB.WWW.PP.WWW.BBBBT','TBBBB.WWW.PP.WWW.BBBBT','TBBBB.....PP.....BBBBT','T..M.M.M..PP..M.M.M..T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
def liga_vorschlag(h=None,**k):
    L=liga; a,ta=L.marmorhaus(74,False,6,0,(-24,24),100,L.VI,None); c,tc=L.marmorhaus(74,False,9,0,(-24,24),100,L.VI,None); e=L.ehrentafel(); O=[[10*T-3,e,20*T-23-3,10*T-e.shape[0]+1,0,0]]
    def boden_(z,st):
        L.becken(z,O,6*T,12*T+2,9*T,14*T-2,3); L.becken(z,O,13*T,12*T+2,16*T,14*T-2,8)
        for x,y in ((9*T+11,10*T-4),(12*T+11,10*T-4),(3*T+11,9*T-4),(18*T+11,9*T-4)): waldbau.lichtschein(z,x,y,26,'#ffe9a0',.26)
    return male_ort('stadt7',boden_extra=boden_,hauptfigur=(h,11,12,14) if h is not None else None,karte=LIGA_NEU,haeuser=[(a,15,3*T-ta),(c,15,19*T-tc)],objekte=O,**k)
# Vorschlag: Route 8 als gerade Siegesstrasse. Alle gesperrten Felder bleiben, nur der gemalte Weg wird gerade
ROUTE8_NEU=['TTTTTTTTTTTTTTTTTTTTTT','T.........NN.........T','T.........PPPPPPPPPPCT','T..O..,,,.PP......O..T','T....,,,,.PP.........T','T......,,VPPV........T','T.........PP.........T','T.....O...PP...O.....T','T.......M.PP.M..,,,..T','T.......M.PP.M..,,,,.T','T.....O...PP...O.,,,.T','T.........PP.........T','T...,,,..VPPV........T','T...,,,,..PP.........T','T..O.,,,..PP.M....O..T','T.........PP.........T','T.........SS.........T','TTTTTTTTTTTTTTTTTTTTTT']
STATUEN={(6,7):('zapptitan',34),(15,7):('brockoloss',33),(6,10):('aquatlas',38),(15,10):('blattmonarch',38),(3,14):('flamgeddon',40),(18,14):('draconar',42)}      # neben jedem Ausbilder die Endstufe seines Elements
ROUTE8_SPERR=[[9,1],[12,1]]
def route8(h=None,**k):
    L=liga; O=[]
    for (x,y),(n,ho) in STATUEN.items(): b=gebirge.steinbild(n,ho,L.GD,schnee=False,FS=L.MA); O.append([(y+1)*T-2,b,x*T+11-b.shape[1]//2,(y+1)*T-b.shape[0]-1,11,4])
    for x in (3,18): b=L.rosenurne(); O.append([4*T-2,b,x*T+11-b.shape[1]//2,4*T-b.shape[0]-1,9,3])
    s_=L.siegestor(); O.append([2*T-2,s_,11*T-s_.shape[1]//2,2*T-s_.shape[0]+1,0,0])
    def boden_(z,st):                                             # violetter Teppich mit Goldsaum bis durch das Tor
        a,e=10*T+7,12*T-7; z[0:,a:e,:3]=L.VI[1]; Y,X=np.mgrid[0:z.shape[0],a:e]; q=((X-11*T)//3+(Y//6))%2==0; z[:,a:e,:3][q]=mix(L.VI[1],L.VI[2],.22); z[:,a:a+2,:3]=L.GD[1]; z[:,e-2:e,:3]=L.GD[2]; z[:,a+2:a+3,:3]=L.VI[3]; z[:,e-3:e-2,:3]=L.VI[3]
        for y in range(14,z.shape[0]-10,33): z[y:y+7,11*T-4:11*T+4,:3][np.array([[c=='G' for c in l] for l in ('...GG...','G.GGGG.G','GGGGGGGG','GGGGGGGG','.GGGGGG.','...GG...','........')])]=L.GD[1]
    return male_ort('route7',boden_extra=boden_,hauptfigur=(h,11,8,14) if h is not None else None,karte=ROUTE8_NEU,objekte=O,ohne_fels=True,**k)
if __name__=='__main__':
    import sys; h=haupt('m',muetze=True)
    F_=dict(donner=lambda: donner_vorschlag(h),r4=lambda: route4(h,nord_zu=True),asche=lambda: asche_vorschlag(h),r5=lambda: route5(h,nord_zu=True),nebel=lambda: nebel_vorschlag(h),r6=lambda: route6(h,nord_zu=True),fels=lambda: felsen_vorschlag(h),r7=lambda: route7(h,nord_zu=True),liga=lambda: liga_vorschlag(h),r8=lambda: route8(h,nord_zu=True))
    if sys.argv[1] in F_: z=F_[sys.argv[1]](); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png'); sys.exit()
    if sys.argv[1]=='r3': z=route3(h,nord_zu=True); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png'); sys.exit()
    if sys.argv[1]=='kristall': z=kristall_vorschlag(h); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png'); sys.exit()
    if sys.argv[1]=='furt': z=furt_vorschlag(h); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png'); sys.exit()
    if sys.argv[1]=='alle':
        A=[male_ort('lichthausen',hauptfigur=(h,11,11,14)),anfang_vorschlag(h),male_ort('bindungswiese',hauptfigur=(h,10,6,14),zusatz=START,boden_extra=lambda z,st: bindungskreis(z,10*T+11+11,6*T+4,st)),male_ort('proroute',hauptfigur=(h,11,12,14),extra=WEG_PRO)]
        W=Image.new('RGB',(484*2+6,396*2+6),(40,40,40))
        for i,z in enumerate(A): W.paste(Image.fromarray(z[...,:3]),((i%2)*490,(i//2)*402))
        W.resize((W.width*2,W.height*2),Image.NEAREST).save('ansicht.png')
    else: z=male_ort(sys.argv[1],nord_zu=len(sys.argv)>2,hauptfigur=(h,10,12,14)); Image.fromarray(z[...,:3]).resize((z.shape[1]*3,z.shape[0]*3),Image.NEAREST).save('ansicht.png')
