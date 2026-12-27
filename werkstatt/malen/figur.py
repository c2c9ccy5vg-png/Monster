"""Figurenbaukasten: Menschen fuer die Spielwelt, 18x28 Punkte, Blick nach vorn, hinten und zur Seite, je drei Laufbilder.
Buchstaben sind Rollen, die Farben kommen aus Rampen (Licht, Grund, Schatten)."""
import numpy as np
from PIL import Image
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def mix(a,b,t): return tuple(int(round(x+(y-x)*t)) for x,y in zip(a,b))
import colorsys
def rampe(c,hell=.20,dunkel=.24):
    """drei Toene: Licht heller und etwas waermer, Schatten dunkler, satter und kuehler"""
    r,g,b=hx(c) if isinstance(c,str) else c
    h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
    def dreh(h,ziel,t):
        d=((ziel-h+.5)%1)-.5; return (h+d*t)%1
    def f(h,s,v): return tuple(int(round(x*255)) for x in colorsys.hsv_to_rgb(h,max(0,min(1,s)),max(0,min(1,v))))
    return f(dreh(h,.13,.05),s*.84,v+(1-v)*hell+.06),(r,g,b),f(dreh(h,.70,.06),min(1,s*1.04+.03),v*(1-dunkel))
UMRISS=hx('#2a2036')

def farben(**r):
    """rollen: drei Buchstaben -> Farbe"""
    f={'#':UMRISS,'e':hx('#2b2338'),'w':hx('#fffaf0')}
    for k,c in r.items():
        if isinstance(c,(tuple,list)) and isinstance(c[0],str): t=[hx(x) for x in c]
        else: t=rampe(c)
        for b,x in zip(k,t): f[b]=x
    return f
def pr(z,b=18):
    for i,s in enumerate(z): assert len(s)==b,(i,len(s),s)
    return z
def sp(z): return [s[::-1] for s in z]          # spiegeln

# ============ Koerper von vorn ============
V_OBEN=pr(['....##cCCCCc##....','...#JJjcCCcjjk#...','..#JJjjjccjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Ss#jjjjkk#st#..','...##GGGGGggg##...'])
V_ARMA=pr(['....##cCCCCc##....','...#JJjcCCcjjk#...','..#JJjjjccjjjkk#..','..#Jj#jjjjjj#kk#..','..#Ss#jjjjjk#kk#..','...##jjjjjkk#st#..','....#GGGGGggg##...'])
V_BEIN=pr(['....#PPppppqq#....','....#Ppp##pqq#....','....#Ppq##ppq#....','....#Ppq##ppq#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...'])
V_SCHRITT=pr(['....#PPppppqq#....','....#Ppp##pqq#....','....#Ppq##ppq#....','....#Ppq##FFf#....','....#FFf##FFf#....','...#FFff#.####....','...#####..........'])
# ============ von hinten ============
R_OBEN=pr(['....##cCCCCc##....','...#JJjjjjjjkk#...','..#JjGGGGGGggkk#..','..#Jj#GGGGgg#kk#..','..#Jj#GdddGg#kk#..','..#Ss#GGGggg#st#..','...##jgggggjk##...'])
R_ARMA=pr(['....##cCCCCc##....','...#JJjjjjjjkk#...','..#JjGGGGGGggkk#..','..#Jj#GGGGgg#kk#..','..#Ss#GdddGg#kk#..','...##jGGGggg#st#..','....#jgggggjk##...'])
# ============ von der Seite, Blick nach links ============
S_OBEN=pr(['.....##CCcc##.....','.....#jCcjjkGg#...','....#Jjjjjjk#Gg#..','....#jj#JJj#kGg#..','....#jj#Jjj#kGg#..','.....#j#SSs#kgg#..','.....#GGGgggg##...'])
S_ARMV=pr(['.....##CCcc##.....','.....#jCcjjkGg#...','....#Jjjjjjk#Gg#..','...#JJj#jjjjkGg#..','..#SJj#jjjjjkGg#..','...###jjjjjjkgg#..','.....#GGGgggg##...'])
S_ARMH=pr(['.....##CCcc##.....','.....#jCcjjkGg#...','....#JjjjJjk#Gg#..','....#jjjj#JJkGg#..','....#jjjjj#Jj#g#..','.....#jjjjj#SS#...','.....#GGGgggg#....'])
S_BEIN=pr(['.....#PPpppqq#....','.....#Pppppqq#....','......#Pppqq#.....','......#Pppqq#.....','.....#FFfff#......','....#FFffff#......','....########......'])
S_SCHR1=pr(['.....#PPpppqq#....','....#PPppppqqq#...','...#PPpp##pqqq#...','..#PPpp#..#qqqf#..','..#FFff#...#qff#..','..#FFf#.....#ff#..','...###.......##...'])
S_SCHR2=pr(['.....#PPpppqq#....','.....#Pppppqq#....','.....#qPpppqq#....','.....#fqPppq#.....','....##ff#Pp##.....','......#FFff#......','......######......'])

# ============ Koepfe ============
MUETZE=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#mmmmmmmmmnnn#..','.#UUuUUuUUuUUuuu#.','.#uuuuuuuuuuuuvv#.']
K_HELD_V=pr(MUETZE+['..#hHhhhhhhhhii#..','..#hhshhsshhsii#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','...#ssssssssst#...','....##ssssst##....'])
K_HELD_R=pr(MUETZE+['..#hHhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhHhhhhhhhii#..','..#hhhhhhhhhiii#..','..#hhhhhhhhhiii#..','...#hihhihhiii#...','....##s##sss##....'])
K_HELD_S=pr(MUETZE+['..#hhhHhhhhhhii#..','..#shhhshhhhhii#..','..#sssssshhhhii#..','..#sesssssthhii#..','.#ssesssssthhii#..','..#sssssssthhi#...','...##ssssst###....'])

def figur(lagen,f,hoehe=30,breite=18):
    """lagen: Liste (raster, zeile[, spalte]) von hinten nach vorn"""
    b=np.zeros((hoehe,breite,4),np.uint8)
    for l in lagen:
        z,y0=l[0],l[1]; x0=l[2] if len(l)>2 else 0
        for y,s in enumerate(z):
            for x,ch in enumerate(s):
                if ch in '. ' or not(0<=y+y0<hoehe and 0<=x+x0<breite): continue
                if ch=='_': b[y+y0,x+x0]=0; continue
                b[y+y0,x+x0]=(*f[ch],255)
    return b
HELD=farben(Mmn='#3f73b8',Uuv=('#f7efdc','#ded0b4','#b39c86'),Hhi='#6b4530',Sst=('#fbdcb8','#f0c39c','#d1957a'),
            Jjk='#c94f6d',Cc=('#f7efdc','#d8c8ac'),Ppq='#3c4f6e',Ff=('#a8714a','#6f4632'),Gg=('#a9764c','#75492f'),d='#e8c25c')
TAUSCH=str.maketrans('MnHiJkPqSt','nMiHkJqPtS')
def held(r='v',schritt=0):
    if r=='e':            # nach rechts: gespiegelt, aber das Licht bleibt links oben
        kehr=lambda z: [x[::-1].translate(TAUSCH) for x in z]
        bein,ob=[(S_BEIN,S_OBEN),(S_SCHR1,S_ARMV),(S_SCHR2,S_ARMH)][schritt]
        return figur([(kehr(bein),23),(kehr(ob),16),(kehr(K_HELD_S),2)],HELD)
    return _held(r,schritt)
def _held(r='v',schritt=0):
    """r: v vorn, r hinten, s links · schritt 0 steht, 1 und 2 laufen"""
    o=2; bob=1 if schritt else 0
    if r in 'vr':
        kopf=K_HELD_V if r=='v' else K_HELD_R; ob=(V_OBEN,V_ARMA) if r=='v' else (R_OBEN,R_ARMA)
        if schritt==0: return figur([(V_BEIN,o+21),(ob[0],o+14),(kopf,o)],HELD)
        bein=V_SCHRITT if schritt==1 else sp(V_SCHRITT)
        arm=ob[1]
        b=figur([(V_SCHRITT,o+21),(arm,o+14),(kopf,o-0)],HELD)
        if schritt==2:       # nur Koerper spiegeln, das Licht bleibt links oben
            b=figur([(tausche(V_SCHRITT),o+21),(tausche(arm),o+14),(kopf,o)],HELD)
        return b
    if schritt==0: return figur([(S_BEIN,o+21),(S_OBEN,o+14),(K_HELD_S,o)],HELD)
    return figur([(S_SCHR1 if schritt==1 else S_SCHR2,o+21),(S_ARMV if schritt==1 else S_ARMH,o+14),(K_HELD_S,o)],HELD)
SPIEGEL=str.maketrans('JkKzPqSt','kJzKqPtS')
def tausche(z): return [s[::-1].translate(SPIEGEL) for s in z]
def gross(b,s): return Image.fromarray(b).resize((b.shape[1]*s,b.shape[0]*s),Image.NEAREST)
def tafel(bilder,s=10,grund=(143,206,122),sp=8,abst=6):
    h=max(b.shape[0] for b in bilder)*s; w=max(b.shape[1] for b in bilder)*s; n=len(bilder)
    W=Image.new('RGB',(min(n,sp)*(w+abst)+abst,((n+sp-1)//sp)*(h+abst)+abst),grund)
    for i,b in enumerate(bilder):
        g=gross(b,s); W.paste(g,(abst+(i%sp)*(w+abst),abst+(i//sp)*(h+abst)+h-g.height),g)
    return W

# ============ weitere Figuren (Vorderansicht) ============
K_KAI=pr(['....#..##...#.....','...#H##HH#.#h#....','..#HHhHHhh#hhi#...','..#HHhhhhhhhhii#..','.#HHhhhhhhhhhhii#.','.#Hhhhhhhhhhhhii#.','..#hhhhhhhhhhii#..','.#hhhshhhshhhsii#.','.#hhsshhsshhssii#.','..#hsiissssiiti#..','..#hsseSssSesti#..','..#hssessssesti#..','..#isssssssssti#..','...#ssssssssst#...','....##ssssst##....'])
O_KAI=pr(['...#JJ#CCCc#kk#...','...#JJj#Cc#jkk#...','..#JJjjjccjjjkk#..','..#Jj#jjccjj#kk#..','..#Jj#jjccjk#kk#..','..#Ss#jjccjk#st#..','...##GGGGGggg##...'])
K_FABIAN=pr(['......#####.......','....##HHHhh##.....','...#HHhhhhihh#....','..#HHhhHhhhihi#...','..#HHhhHhhhhiii#..','.#HHhhHhhhihhhii#.','.#HhhHhhhihhhhii#.','.#HhHhhhihhshhii#.','.#HhHhhihhssshii#.','.#hhhhihhsssstii#.','.#hihihhssSesthi#.','.#hihihssssesthi#.','..#ihisssssssti#..','..#ihsssssssst#...','...#i#ssssst##....'])
G_FABIAN=pr(['....##CCCCcc##....','...#JJjCCcjjkk#...','..#JJjjjccjjjkk#..','..#Jj#jjccjj#kk#..','..#Jj#jjccjk#kk#..','..#Ss#jjccjk#st#..','...##Jjjccjkk##...','...#JJjjPPjkkk#...','...#JjjjPpjjkk#...','...#Jjj#Pp#jkk#...','....##Pq##pq##....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...'])
K_MARTA=pr(['.......####.......','......#Hhhi#......','....###hhhi###....','...#HHHhhhhhhi#...','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhsssssshhi#..','..#hhssssssssii#..','..#hsssssssssti#..','..#hsseesseesti#..','..#hsssssssssti#..','...#srrssssrrt#...','...#ssssrrssst#...','....##ssssst##....'])
G_MARTA=pr(['....##VVVVvv##....','...#VVVVvvvvvx#...','..#VVVvvvvvvvxx#..','..#VvvvvAAvvvxx#..','..#Jj#vAAAAx#kk#..','..#Ss#AAAAaa#st#..','...###AAAAaa###...','...#KkAAAAaakz#...','...#KkAAAAaakz#...','..#KKkAAAAaakzz#..','..#KkkkAAaakkzz#..','..#zzzzzzzzzzzz#..','...###FFffFF###...','.....########.....'])
K_NELE=pr(['......######......','....##HHHhhh##....','...#HHHhhhhhhi#...','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhhhshhhhii#..','..#hhhhssshhhhi#..','.##hhssssssshhi##.','#QQ#hssssssssi#Qq#','#Hh#sseSssSess#hi#','#Hh#ssessssest#hi#','#hh#srrssssrrt#ii#','.#h##ssssssst##i#.','.#h#.######.##ii#.'[:18],'.#i#..........#i#.','..#............#..'])
G_KIND=pr(['......#CCCc#......','....##JJCcjk##....','...#Ss#jjjk#st#...','...#JJjjjjjkkk#...','..#JJjjjJjjjkkk#..','..#JjjjJjjjjkkk#..','..##############..','.....#ss##st#.....','.....#FF##Ff#.....','.....########.....'])
K_KURT=pr(['..................','......######......','.....#MMmmmn#.....','....#MMmmmmnn#....','....#Mmmmmmnn#....','.###GGGGGGgggg###.'[:18],'.#MMmmmmmmmmmmnn#.','..#nnnnnnnnnnnn#..','..#hhsssssssshi#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#sssessssestt#..','...#sHhhhhhhit#...','...#ssshhhhsst#...','....##ssssst##....'])
FEDER=pr(['..............ww..','.............wwC..','.............wC...','............wC....','............C.....'])
O_KURT=pr(['....##cCCCCc##....','...#JJVVCCvvkk#...','..#JJVVVCCvvvkk#..','..#Jj#VVCcvv#kk#..','..#Jj#VVCcvx#kk#..','..#Ss#VvCcvx#st#..','...##GGGGGggg##...'])
RUCK=['.####################.','#QQQQQQQQQQQQQQQQQQqq#','#QqqQqqqqqqqqqqqqqQqq#','.####################.','..#GGGGGGGGGGGGGGGg#..','..#GGGGGGGGGGGGGGgg#..','..#GGgGGGGGGGGGGgGg#..','..#GGgGGGGGGGGGGgGg#..','..#GgggGGGGGGGGgggg#..','..#GgggGGGGGGGGgggg#..','..#ggggggggggggggdd#..','...################...']
K_OVE=pr(['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmnnnnnnmnn#..','..#mmnhhhhhhnnn#..','..#mnhssssssinn#..','..#mnsssssssstn#..','..#mnseSssSestn#..','..#mnsessssestn#..','..#mnHHhhhhhiin#..','..#mnHhhhhhhhin#..','...#nHhhhhhhin#...','....##Hhhhhi##....','......##hi##......'])
G_OVE=pr(['...##MMmmmmnn##...','..#MMMmmmmmmnnn#..','..#MMmmmmmmmmnn#..','..#Mmmmm##mmmnn#..','..#Mmmmm#J#mmnn#..','..#Mmmm#Jjk#mnn#..','..#Mmmm#Jjk#mnn#..','..#Mmmm#Jjk#mnn#..','..#mmmm#PPq#nnn#..','..#mmmn#Ppq#nnn#..','....##PPp#qq##....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...'])
STAB=['.###.','#DDd#','#d#D#','.#.D#','..#D#']+['..#D#']*17+['..###']
HAUT=('#fbdcb8','#f0c39c','#d1957a'); HAUT2=('#efc49a','#dea678','#b97f5c'); WANGE='#eda389'
def _f(**k):
    f=farben(**k); f['r']=hx(WANGE); return f
KAI=_f(Hhi=('#ea7a6a','#c8484f','#8b2c49'),Sst=HAUT,Jjk='#40577d',Cc=('#f4ecda','#cfc3ae'),Ppq='#3a3350',Ff=('#6a6276','#443c54'),Gg=('#d8b04a','#a37a34'),d='#e8c25c')
FABIAN=_f(Hhi=('#5fa27e','#3c7a5e','#25513f'),Sst=HAUT2,Jjk='#6f83a4',Cc=('#4c8b69','#2f6449'),Ppq='#3a4438',Ff=('#8a6a4c','#5e4634'),Gg=('#a9764c','#75492f'),d='#e8c25c')
MARTA=_f(Hhi=('#f1eef0','#cfc9d2','#9d95a8'),Sst=HAUT,Vvx='#a86a8a',Jjk='#7fa8d0',Aa=('#f7efdc','#d8c8ac'),Kkz='#5b6d8c',Ff=('#7a5a48','#54392e'))
NELE=_f(Hhi=('#fbd878','#e5ab3e','#b3762c'),Sst=HAUT,Jjk='#4f9a8a',Cc=('#f7efdc','#d8c8ac'),Qq=('#ffb0a0','#d8705f'),Ff=('#8a5a3c','#5e3a28'))
KURT=_f(Mmn='#4f9468',Hhi=('#a9764c','#7c5033','#553322'),Sst=HAUT,Jjk=('#f4ecda','#ded2bb','#b7a78f'),Vvx='#e3b63c',Cc=('#fffaf0','#d8ccb4'),Gg=('#c08a58','#94643c'),Ppq='#4a5a66',Ff=('#7a5a48','#54392e'),Qq=('#8fb4cf','#5f88ab'),d='#5e3a28')
OVE=_f(Mmn='#8a6ab0',Hhi=('#f1eef0','#cfc9d2','#9d95a8'),Sst=HAUT2,Jjk=('#f4ecda','#ded2bb','#b7a78f'),Ppq='#574b68',Ff=('#8a6a4c','#5e4634'),Dd=('#b07c4c','#7c5033'))
def person(n):
    o=2
    if n=='kai': return figur([(V_BEIN,o+21),(O_KAI,o+14),(K_KAI,o)],KAI)
    if n=='fabian': return figur([(G_FABIAN,o+14),(K_FABIAN,o)],FABIAN)
    if n=='marta': return figur([(G_MARTA,o+14),(K_MARTA,o+1)],MARTA)
    if n=='nele': return figur([(G_KIND,o+18),(K_NELE,o+5)],NELE)
    if n=='kurt': return figur([(RUCK,o+12,0),(V_BEIN,o+21,2),(O_KURT,o+14,2),(K_KURT,o,2),(FEDER,o,2)],KURT,breite=22)
    if n=='ove': return figur([(G_OVE,o+14),(K_OVE,o),(STAB,o+5,16)],OVE,breite=21)
if __name__=='__main__':
    b=[held('v'),held('v',1),held('v',2),held('r'),held('r',1),held('s'),held('s',1),held('s',2)]+[person(n) for n in ('kai','fabian','marta','nele','kurt','ove')]
    tafel(b,10,sp=8).save('ansicht.png')
