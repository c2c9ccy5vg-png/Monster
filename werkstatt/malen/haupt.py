"""Hauptfigur, Junge und Maedchen: roter Umhang, weisses Hemd, dunkles Haar. Flaeche 26x30, Koerpermitte bei x=12."""
from figur import *
from figur import _f
BR=28
def p20(z): return pr(z,20)
def p22(z): return pr(z,22)
def p24(z): return pr(z,24)
# ================= vorn =================
K_J_V=pr(['.........##.......','....##..#H##......','...#HH##HHhh##....','..#HHHHHhhhhhh#...','.#HHHhhHhhhhhhh##.','.#HHhhHhhhihhhhii#','#HHhhhhhhhihhhhi#.','.#hhhHhhhihhhhhii#','#hhhhhshhhhshhhi#.','.#hhshsshsshsihi#.','.##hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','...#ssssssssst#...','....##ssssst##....'])
K_M_V=pr(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhHhhhhhhi#..','.#HHhhHhhhhhhhii#.','.#HhhHhhhhhhihii#.','.#Hhhhhhhhhhhhii#.','.#hhhhhhshhhhhii#.','.#hhshhsssshhsii#.','.#hhsshsssssssii#.','.#hhssssssssstii#.','.#hisseSssSesthi#.','.#hissessssesthi#.','.#hi#rssssssr#ii#.'[:18],'.#hi.##ssst##.ii#.','.#hi#........#ii#.','..##..........##..'])
UM_H=p20(['....................','....############....','...#XXxxxxxxxxyy#...','..#XXxxxxxxxxxxyy#..','..#XXxxxxxxxxxxyy#..','.#XXxxxxxxxxxxxxyy#.','.#XXyyyyyyyyyyyyyy#.','.#XxyyyyyyyyyyyyYy#.'.replace('Y','y'),'.#GGgggggggggggggg#.','..################..'])
T_V=p20(['......##JCCk##......','....#JJjjCCjjkk#....','...#JJJjjjjjjkkk#...','...#Jj#JJjjjk#kk#...','...#Jj#JJjjkk#kk#...','...#Ss#JJjjkk#st#...','...####DDGGdd####...'])
T_V1=p20(['......##JCCk##......','....#JJjjCCjjkk#....','...#JJJjjjjjjkkk#...','...#Jj#JJjjjk#kk#...','...#Ss#JJjjkk#kk#...','...####JJjjkk#st#...','......#DDGGdd####...'])
UM_V=p20(['.....##XXxxyy##.....','...##XXXxGgxxyy##...','..#XXXXxxZZxxxyyy#..','..#XXXxx#JJ#xxxyy#..','.#XXXxxx#JJ#xxxxyy#.','.#XXxxx#JJjk#xxxyy#.','.#XXxxx#JJjk#xxxyy#.','.#XXxxy#DGGd#yxxyy#.','.#GGGg#PPppqq#gggg#.','..####PPp##pqq####..'])
UM_V1=p20(['.....##XXxxyy##.....','...##XXXxGgxxyy##...','..#XXXXxxZZxxxyyy#..','..#XXXxx#JJ#xxxyy#..','.#XXXxxx#JJ#xxxxyy#.','.#XXxx#JJjjk#xxxyy#.','#XXxxx#JJjjk#xxxyy#.','#XXxxy#DGGdd#yxxyy#.','#GGGg#PPpppqq#ggg#..','.####PPp###pqq###...'])
UM_V2=p20(UM_V1[:5]+['.#XXxxx#JJjjk#xxyy#.','.#XXxxx#JJjjk#xxxyy#','.#XXxxy#DDGGd#yxxyy#','..#GGG#PPppqqq#gggg#','...###PPp###pqq####.'])
B_J=p20(['.....#PPppppqq#.....','.....#Ppp##pqq#.....','.....#Ppq##ppq#.....','.....#FFF##FFf#.....','.....#FFf##FFf#.....','....#FFff##FFff#....','....#####..#####....'])
B_J1=p20(['.....#PPppppqq#.....','.....#Ppp##pqq#.....','.....#Ppq##FFf#.....','.....#FFF##FFf#.....','.....#FFf##FFf#.....','....#FFff#.####.....','....#####...........'])
B_M=p20(['....#PPppppppqq#....','...#PPppppppppqq#...','....##LLl##LLl##....','.....#FFF##FFf#.....','.....#FFf##FFf#.....','....#FFff##FFff#....','....#####..#####....'])
B_M1=p20(['....#PPppppppqq#....','...#PPppppppppqq#...','....##LLl##FFf##....','.....#FFF##FFf#.....','.....#FFf##FFf#.....','....#FFff#.####.....','....#####...........'])
ZOPF_V=pr(['...####...','.##Hhhh##.','#HHhhhhhi#','.#XXXxyy#.','..######..'],10)
# ================= hinten =================
K_J_R=pr(['.......##.........','......##hH#..##...','....##hhHHH##hh#..','...#hhhhhHHHhhhi#.','.##HHhhhhhhhhhhii#','#HHHhhhhhihhhhhii#','.#HHhhhhihhhhhhii#','#HHhhhhhhhhhihhhi#','.#hhhhhhhhhihhhii#','.#hhhihhhhhihhhi#.','..#hhihhhhhhhiii#.','..#hhhhhihhhiiii#.'[:18],'..#ihhihhhihiii#..','...#ihiihhiiii#...','....#i#s##si##....'])
K_M_R=pr(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','.#HHhhhhhhhhhhii#.','.#Hhhhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhHhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhhhhhhhhhhiii#.','.#ihhhhhhhhhhiii#.','..#ihhihhhhiiii#..','...#iiihhiiiii#...','....###iiii###....'])
UM_R=p20(['....##XXXxxxyy##....','..##XXXxxxxxxxyy##..','..#XXxyyyyyyyyxyy#..','..#XXXxyyyyyyxxyy#..','.#XXxxXxxxxxxyxxyy#.','.#XXxxXxxxxxxyxxyy#.','.#XxxxXxxxxxxyxxyy#.','.#XxxXxxxxxxxxyxyy#.','.#GGGGGGGGGGgggggg#.','..################..'])
UM_R1=p20(['....##XXXxxxyy##....','..##XXXxxxxxxxyy##..','..#XXxyyyyyyyyxyy#..','..#XXXxyyyyyyxxyy#..','.#XXxXxxxxxxyxxyy#..','.#XXxXxxxxxxyxxyy#..','#XXxxXxxxxxxyxxyy#..','#XxxXxxxxxxxyxyyy#..','#GGGGGGGGGGggggg#...','.################...'])
UM_R2=p20(['....##XXXxxxyy##....','..##XXXxxxxxxxyy##..','..#XXxyyyyyyyyxyy#..','..#XXXxyyyyyyxxyy#..','..#XXxxXxxxxxyxxyy#.','..#XXxxXxxxxxyxxyy#.','..#XXxxXxxxxxyxxxyy#','..#XxxXxxxxxxyxxxyy#','...#GGGGGGGGGgggggg#','...################.'])
ZOPF_R=pr(['..####..','.#Hhhi#.','#XXxxyy#','#Hhhhii#','#Hhhhii#','#Hhhhii#','#Hhhhii#','#Hhhhii#','#hhhhii#','.#hhhi#.','.#hhhi#.','.#hhii#.','..#hi#..','..#hi#..','...##...'],8)
# ================= Seite, Blick nach links =================
K_J_S=pr(['........##........','...##.##Hh##......','..#HH#HHhhhh##....','..#HHHHHhhhhhh##..','.#HHHhhHhhhhhhhh#.','.#HHhhHhhhhihhhii#','..#hhhhhhhihhhhii#','..#hhhhhhhihhhhi#.','..#hhshhshhhihhii#','..#shssshhhihhii#.','..#sssssshhihiii#.','..#sesssssthhii#..','.#ssesssssthhii#..','..#sssssssthhi#...','...##ssssst###....'])
K_M_S=pr(['......######......','....##HHHhhh##....','...#HHHhhhhhhi#...','..#HHhhHhhhhhii#..','..#HhhHhhhhhhii#..','..#hhhHhhhhihii#..','..#hhhhhhhhihii#..','..#hhhhhhhihhii#..','..#shhshhhihhii#..','..#sshshhhihhii#..','..#esssssshihii#..','..#sesssstthhii#..','.#ssessssthhhii#..','..#ssssssthhhi#...','...##ssssst###....'])
T_S=pr(['.....##JCCk##.....','.....#JjCjjkk#....','....#JJjjjjkk#....','....#jj#JJj#kk#...','....#jj#Jjj#kk#...','.....#j#SSs#kk#...','.....#DDDddd##....'])
T_S1=pr(['.....##JCCk##.....','.....#JjCjjkk#....','....#JJjjjjkk#....','...#JJj#jjjjkk#...','..#SJj#jjjjjkk#...','...###jjjjjkkk#...','.....#DDDddd##....'])
T_S2=pr(['.....##JCCk##.....','.....#JjCjjkk#....','....#JjjjJjkk#....','....#jjjj#JJk#....','....#jjjjj#Jj#....','.....#jjjjj#SS#...','.....#DDDddd##....'])
UM_S=p22(['......##XXxxyy#.......','.....#GXXxxxxyy#......','......#XXxxxxxyy#.....','......###Xxxxxxyy#....','..........#Xxxxxyy#...','..........#Xxxxxyy#...','..........#Xxxxxxyy#..','..........#Xxxxxxyy#..','..........#GGGGgggg#..','...........########...'])
UM_S1=p22(['......##XXxxyy#.......','.....#GXXxxxxyy#......','......#XXxxxxxxyy#....','......###Xxxxxxxxyy#..','.........#XxxxxxxxxyG#','..........#XxxxxxxxyG#','...........#XxxxxxyG#.','............##XxxyG#..','..............#####...'])
UM_S2=p22(['......##XXxxyy#.......','.....#GXXxxxxyy#......','......#XXxxxxxyy#.....','......###Xxxxxxxyy#...','..........#Xxxxxxyy#..','..........#XxxxxxxyG#.','..........#XxxxxxxyG#.','...........#XxxxxyG#..','............#GGGGg#...','.............#####....'])
SB_J=pr(['.....#PPpppqq#....','.....#Pppppqq#....','......#Pppqq#.....','......#FFfff#.....','.....#FFfff#......','....#FFffff#......','....########......'])
SB_J1=pr(['.....#PPpppqq#....','....#PPppppqqq#...','...#PPpp##pqqq#...','..#FFff#..#qqff#..','..#FFff#...#fff#..','..#FFf#.....#ff#..','...###.......##...'])
SB_J2=pr(['.....#PPpppqq#....','.....#Pppppqq#....','.....#qPpppqq#....','.....#ffFFfq#.....','....##ff#Ff##.....','......#FFff#......','......######......'])
SB_M=pr(['.....#PPpppqq#....','....#PPppppqqq#...','.....##LLll###....','......#FFff#......','.....#FFfff#......','....#FFffff#......','....########......'])
SB_M1=pr(['.....#PPpppqq#....','....#PPppppqqq#...','...##LLl##Lll##...','..#FFff#..#ffff#..','..#FFff#...#fff#..','..#FFf#.....#ff#..','...###.......##...'])
SB_M2=pr(['.....#PPpppqq#....','....#PPppppqqq#...','.....##LLll###....','.....#ffFFf#......','....##ff#Ff#......','......#FFff#......','......######......'])
ZOPF_S=pr(['..###.....','.#XXx##...','#XXxhhh#..','.#Hhhhhi#.','..#Hhhhhi#','..#Hhhhhi#','..#Hhhhhi#','..#hhhhhi#','...#hhhhi#','...#hhhii#','...#hhhi#.','....#hii#.','....#ii#..','.....##...'],10)
ZOPF_S1=pr(['..###.....','.#XXx###..','#XXHhhhh#.','.#Hhhhhhi#','..#Hhhhhhi','..#hhhhhhi','...##hhhhi','.....#hhii','......#hi#','.......##.'],10)
ZOPF_S2=pr(['..###.....','.#XXx##...','#XXHhhh#..','.#Hhhhhi#.','..#Hhhhhi#','..#Hhhhhi#','..#hhhhhi#','...#hhhhi#','...#hhhii#','....#hhii#','.....#hi#.','......##..'],10)
BOMMEL=pr(['..##..','.#Uu#.','#UUuv#','#Uuvv#','.#uv#.'],6)
MB_V=pr(MUETZE+['.#hHhhhhhhhhhhii#.','.#hhshhssssshhii#.','.#hhssssssssstii#.','.#hisseSssSesthi#.','.#hissessssesthi#.','.#hi#rssssssr#ii#.','.#hi.##ssst##.ii#.','.#hi#........#ii#.','..##..........##..'])
MB_R=pr(MUETZE+['.#hHhhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhHhhhihhhhhii#.','.#hhhhhhihhhihii#.','.#hhhihhhhhhihii#.','.#hhhihhhhhhhiii#.','.#hihhhhihhihiii#.','.#hihhhhihhihiii#.','..#ihhihhhiiiii#..','...##hihhiii###...'[:18],'.....########.....'])
MB_S=pr(MUETZE+['..#hhhHhhhhhhii#..','..#shhshhhhihii#..','..#sssssshhihii#..','..#sesssstthhiii#.','.#ssessssthhhiii#.','..#ssssssthhhiii#.','...##ssssst#hhii#.','............#hiii#','............#hiii#','.............#ii#.','..............##..'])
MARCHEN=dict(Hhi=('#8e676a','#5a3c44','#3d2832'),Sst=HAUT,Jjk=('#ffffff','#e8ecf4','#aeb8d0'),Cc=('#ffffff','#cfd6e4'),Xxy=('#ff7362','#dc2f3e','#951d3c'),
    Gg=('#ffdf82','#d99a35'),Ppq=('#5d7fb0','#3a578a','#273c66'),Ll=('#5a5474','#3c3752'),Ff=('#b87a4c','#74472f'),Dd=('#a9764c','#75492f'),Z='#8ff2f0',Mmn=('#6fa8e8','#3f74c4','#2a4f93'),Uuv=('#ffffff','#e4e9f3','#b2bbd2'))
F_J=_f(**MARCHEN); F_M=_f(**MARCHEN)
def haupt(wer='j',r='v',schritt=0,f=None,muetze=False):
    """wer: j Junge, m Maedchen · r: v vorn, r hinten, s links, e rechts · schritt 0 steht, 1 und 2 laufen"""
    m=wer=='m'; f=f or (F_M if m else F_J); o=2; y=o+14
    if r=='e':
        b=haupt(wer,'s',schritt,f,muetze)[:,::-1]; return b
    L=[]; mu=muetze; zopf=m and not mu
    if r=='v':
        k=(MB_V if mu else K_M_V) if m else (K_HELD_V if mu else K_J_V); b=(B_M,B_M1) if m else (B_J,B_J1)
        um=(UM_V,UM_V1,UM_V2)[schritt]; bein=b[0] if schritt==0 else b[1] if schritt==1 else tausche2(b[1])

        
        L+=[(bein,y+7,2),(um,y,2)]+[(k,o,3)]+([(ZOPF_V[:4],0,8+(0,-1,1)[schritt])] if zopf else [])
    elif r=='r':
        k=(MB_R if mu else K_M_R) if m else (K_HELD_R if mu else K_J_R); b=(B_M,B_M1) if m else (B_J,B_J1)
        u=(UM_R,UM_R1,UM_R2)[schritt]; bein=b[0] if schritt==0 else b[1] if schritt==1 else tausche2(b[1])
        L+=[(bein,y+7,2),(u,y,2),(k,o,3)]
        if zopf: L.append((ZOPF_R,1,8+(0,-1,1)[schritt]))
    else:
        k=(MB_S if mu else K_M_S) if m else (K_HELD_S if mu else K_J_S); b=((SB_M,SB_M1,SB_M2) if m else (SB_J,SB_J1,SB_J2))[schritt]
        if zopf: L.append(((ZOPF_S,ZOPF_S1,ZOPF_S2)[schritt],o+1,15))
        L+=[(b,y+7,3),((T_S,T_S1,T_S2)[schritt],y,3),((UM_S,UM_S1,UM_S2)[schritt],y,3),(k,o,3)]
    if mu: L.append((BOMMEL,-1,9))
    return figur(L,f,breite=BR)
T2=str.maketrans('PqFfLl','qPfFlL')
def tausche2(z): return [s[::-1].translate(T2) for s in z]
if __name__=='__main__':
    b=[haupt(w,r,muetze=True) for w in 'jm' for r in 'vrse']+[haupt(w,'v',s,muetze=True) for w in 'jm' for s in (1,2)]+[haupt(w,'s',s,muetze=True) for w in 'jm' for s in (1,2)]
    tafel(b,8,sp=8,abst=2).save('ansicht.png')
