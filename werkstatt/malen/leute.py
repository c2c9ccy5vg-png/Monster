"""Alle Leute der Spielwelt nach Namen. Koepfe, Koerper und Beiwerk sind Bausteine, jede Person ist eine eigene Mischung."""
from figur import *
from figur import _f
HAUT3=('#cf9468','#ad6d45','#824d33')
# ============================ Koepfe von vorn (15 Zeilen, Augen in Zeile 11 und 12) ============================
G2=['..#hsseSssSesti#..','..#hssessssesti#..','...#ssssssssst#...','....##ssssst##....']     # Gesicht unten
KO={}
KO['glatze_bart']=['......######......','....##SSSsss##....','...#SSSsssssst#...','..#SSSssssssstt#..','..#SSsssssssstt#..','.#Hhsssssssssthi#.','.#Hhsssssssssthi#.','.#Hhsssssssssthi#.','.#HhsHHssssHHthi#.','.#hhsssssssssthi#.','.#hisseSssSesthi#.','.#hissessssesthi#.','..#hHssssssssHi#..','..#hHHhhhhhhHHi#..','..#hHhhhrrhhhhi#..','..#hHHhhhhhhhhi#..','...#hHHhhhhhhi#...','...#hHhhhhhhii#...','....#hHhhhhii#....','.....#hHhhii#.....','......#hhii#......','.......####.......']
KO['tuch']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMwmmmmwmmnn#..','..#MmmmmmmmmmnN#..'.replace('N','n'),'..#mmmwmmmmwmnn#..','..#nnnnnnnnnnnn#..','..#hHhhhhhhhhii#..','..#hhshhsshhsii#..','..#hhshssshssii#..','..#hsssssssssti#..']+G2
KO['kopftuch']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MmmmmmmmmmnN#..'.replace('N','n'),'..#Mmhhhhhhhhmn#..','..#mhhhhshhhhhn#..','..#mhhsssshhhin#..','..#mhsssssssshn#..','..#nhsssssssstn#..','..#nsssssssssTn#..'.replace('T','t'),'..#nsseSssSestn#..','..#nssessssestn#..','...#rssssssrst#...','....##ssssst##....']
KO['strohhut']=['..................','.....########.....','....#MMMmmmmn#....','....#MMmmmmnn#....','....#GGGGGggg#....','.################.','#MMMmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.','..#hhsssssssshi#..','..#hsssssssssti#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','...#hhhrrrhhhi#...','....##hhhhhi##....']
KO['strubbel']=['.......##.#.......','.....##HH#h##.....','...##HHHhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhshhhhhii#..','..#hhshhhshhsii#..','..#hsshsssshsti#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','...#rtsssssrtt#...','....##srrsst##....']
KO['scheitel_brille']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHHhhhhhhhi#..','..#HHHhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhshhhhhhhii#..','..#hsssshhhhhii#..','..#hssssssshhsi#..','..#hsooossoooti#..','..#hsweoowewsti#..','..#hsweoowewsti#..','...#ssssssssst#...','....##ssssst##....']
KO['bob_band']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#MMMMmmmmmnnn#..','.#HHhhhhhhhhhhii#.','.#Hhhhhhhhhhhhii#.','.#hhhhhhhshhhhii#.','.#hhhhhhsssshhii#.','.#hhhhsssssshhii#.','.#hhhssssssssthi#.','.#hhsseSssSesthi#.','.#hhssessssesthi#.','.#hi#rssssssr#ii#.','..#i##ssssst##i#..']
KO['eimerhut']=['..................','.....########.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#MMmmmmmmmmnn#..','.#MMmmmmmmmmmmnn#.','.##nnnnnnnnnnnn##.','..#hhsssssssshi#..','..#hsssssssssti#..','..#hsssssssssti#..','..#ssseSssSestt#..','..#sssessssestt#..','...#hHhhhhhhhi#...','....##hssshi##....']
KO['tropenhelm']=['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#GGGGGGGggggg#..','.#MMMmmmmmmmmnnn#.','..##nnnnnnnnnn##..','.#hhhhsssssshhhi#.','.#Hhhsssssssshhi#.','.#Hhsssssssssthi#.','.#hhsooossooothi#.','.#hioweoowewothi#.'.replace('oweoowewo','owewoowewo')[:18],'.#hioweoowewothi#.'.replace('oweoowewo','owewoowewo')[:18],'..#h#oosrrsoo#i#..','...#.######..#....'[:18]]
KO['tropenhelm'][14]='....##ssssst##....'
KO['schieber']=['..................','.....########.....','...##MMMmmmmn##...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmnnn#..','.#MMmmmmmmmmmnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhshhsshhsii#..','..#hsssssssssti#..']+G2
KO['kranz_bart']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#AAVBBVCCVAAV#..','.#VaaVbbVccVaaVv#.','..#hhhhhhhhhhii#..','..#hhshhshhshii#..','..#hhsshsshssii#..','..#hsssssssssti#..','..#hsHHssssHHti#..','..#hsseSssSesti#..','..#hssessssesti#..','..#hHssssrssHhi#..','..#hHHhhhhhhHhi#..','..#hHhhhrrhhhhi#..','...#hHhhhhhhhi#...','....#hHhhhhhi#....','.....##hhhi##.....']
KO['helm']=['........##........','.......#RR#.......','.....###Rr###.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','..#MMMmmmmmmnnn#..','..#MMmmmmmmmnnn#..','..#GGGGGGGggggg#..','..#Mmssssssstmn#..','..#Mmssssssstmn#..','..#MmseSssSesmn#..','..#Mmsessssesmn#..','..#nmssssssstmn#..','...#nssssssstn#...','....##ssssst##....']
KO['grubenhelm']=['......######......','....##MMYYmm##....','...#MMmYWYYmnn#...','..#MMmmmyymmmnn#..','..#Mmmmmmmmmmnn#..','.#MMMmmmmmmmmnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhshhsshhsii#..','..#hsssssssssti#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','...#ssshhhssst#...','....##shhhst##....']
# ============================ Koerper von vorn, Oberteil 7 Zeilen, ganze Koerper 14 ============================
OB={}
OB['jacke']=V_OBEN; OB['weste']=O_KURT
OB['riemen']=['....##cCCCCc##....','...#JJjcCCcgkk#...','..#JJjjjjjgjjkk#..','..#Jj#jjjgjj#kk#..','..#Jj#jjgjjk#kk#..','..#Ss#jgjjkk#st#..','...##GGGGGggg##...']
OB['latz']=['....##JJjjkk##....','...#JJPjjjjqkk#...','..#JJjPjjjjqjkk#..','..#Jj#PPppqq#kk#..','..#Jj#PpGGpq#kk#..','..#Ss#Pppppq#st#..','...##PPppppqq##...']
OB['schuluniform']=['....##CCYYcc##....','...#JGCCYYccgk#...','..#JJGjCYyjjgkk#..','..#Jj#GjYyjg#kk#..','..#Jj#jjjjjk#kk#..','..#Ss#jjjjkk#st#..','...##Jjjjjjkk##...']
OB['reissjacke']=['....##CCCccc##....','...#JJjCCcjjkk#...','..#JJjjjCjjjjkk#..','..#Jj#jjCjjj#kk#..','..#Jj#jjCjjk#kk#..','..#Ss#jjCjkk#st#..','...##Jjjjjjkk##...']
OB['lederschuerze']=['....##jGCCgk##....','...#JJGjCcjgkk#...','..#JJjGGGGggjkk#..','..#Jj#GGGGgg#kk#..','..#Jj#GGGGgg#kk#..','..#Ss#GGGggg#st#..','...##DDDDdddd##...']
OB['wappenrock']=['....##MMmmnn##....','...#MMPPPpqqnn#...','..#MMmPPppqqmnn#..','..#Jj#PGgGpq#kk#..','..#Jj#PGGGpq#kk#..','..#Ss#PPppqq#st#..','...##DDDDdddd##...']
BE={}
BE['rock']=['....#PPppppqq#....','....#PPppppqq#....','....#LLl##Lll#....','....#LLl##Lll#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
BE['lang']=V_BEIN
BE['kurz']=['....#PPppppqq#....','....#Ppp##pqq#....','....#sss##sst#....','....#CCc##CCc#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
BE['schuerze']=['....#GGGGGggg#....','....#GGGGGggg#....','....#Pgg##ggq#....','....#Ppq##ppq#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GA={}
GA['robe']=['....##JJJjjk##....','...#JJJjjjjjkk#...','..#JJjjjjjjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Ss#jjjjjk#st#..','..##jGGGGGGggk##..','...#Jjjjjjjjkk#...','...#Jjjjjjjjkk#...','..#JJjjjjjjjjkk#..','..#Jjjjkjjjjjkk#..','..#GGGGGGGggggg#..','...###FFffFF###...','.....########.....']
GA['dirndl']=['....##CCCCcc##....','..#CCcJJCCjkCcc#..','..#CccJJJjjkCcc#..','..#Cc#JJjjkk#cc#..','..#Ss#JJjjkk#st#..','...##PAAAAaaq##...','...#PPAAAAaaqq#...','..#PPpAAAAaapqq#..','..#PppAAAAaappq#..','.#PPpppAAaapppqq#.','.#qqqqqqqqqqqqqq#.','..####ss##st####..','....#FFf##FFf#....','....####..####....']
GA['wathose']=['....##JJJjkk##....','..##JJJjjjjkkk##..','.#JJJjjjjjjjjkkk#.','.#JJ#PPppppqq#kk#.','.#Jj#Ppppppqq#kk#.','.#Ss#Ppppppqq#st#.','..##PPpppppqqq##..','...#PPpppppqqq#...','...#PPpp##ppqq#...','...#Pppp##ppqq#...','...#Pppq##pppq#...','...#Pppq##pppq#...','..#PPppq##Pppqq#..','..######..######..']
GA['gaertner']=['....##JJJjkk##....','..##JJJjjjjkkk##..','.#JJJPjjjjjjqkkk#.','.#JJ#PPppppqq#kk#.','.#Ss#PpGGGppq#st#.','.#Ss#Pppppppq#st#.','..##PPpppppqqq##..','...#PPpppppqqq#...','...#PPpppppqqq#...','...#PPpppppqqq#...','...##LLl##Lll##...','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GA['mantel']=G_FABIAN
KIND={}
KIND['ringel']=['.....##JJjk##.....','....#CCCCcccc#....','...#Ss#Jjjk#st#...','.....#CCCccc#.....','.....#PPppqq#.....','.....#Pp##pq#.....','.....#ss##st#.....','....#FFf##FFf#....','....####..####....']
# ============================ Beiwerk ============================
BW={}
BW['laterne']=['..##..','.#DD#.','.#..#.','.####.','#GGgg#','#YWYy#','#WWYy#','#YWYy#','#yYYy#','#GGgg#','.####.']
BW['korb']=['..#LlL#..','.#LlLlL#.','#lLlLlLl#','#GGGGGgg#','#GgGgGgg#','#gGgGgGd#','.#gggggd#','..######.']
BW['rute']=['...........##','..........#D#','.........#D#.','........#D#..','.......#D#w..','......#D#..w.','.....#D#...w.','....#D#....w.','...#D#.....w.','..#D#......w.','.#D#......RR.','#D#.......ww.','##...........']
BW['rute_steil']=['......#.','.....#D#','.....#Dw','....#D#w','....#D#w','...#D#.w','...#D#.w','..#D#..w','..#D#..w','.#D#...w','.#D#...w','.#D#..RR','#Dd#..ww','#dd#....','.##.....']
BW['schwert']=['..#..','.#D#.','.#D#.','.#D#.','.#D#.','.#D#.','#####','#ddd#','.#d#.','..#..']
BW['stock']=['.#.']+['#D#']*4+['#d#']*9+['#d#','.#.']
BW['stange']=['.#.','.D.','.D.','.D.']+['.d.']*10+['.#.']
BW['netz']=['...####...','..#wwvw#..','.#wvwwvw#.','.#vwwvww#.','.#wwvwwv#.','..#vwwv#..','..#Dddd#..','...####...','...#D#....','..#D#.....','..#D#.....','.#D#......','.#D#......','#D#.......','#d#.......','.#........']
BW['hammer']=['.#####.','#GGGgg#','#Ggggg#','.##D##.','..#D#..','..#D#..','..#D#..','..#d#..','...#...']
BW['zopf_schulter']=['.##.','#Hh#','#hi#','#Hh#','#hi#','#RR#','#hi#','.##.']
BW['stift']=['YY.','.yY']
BW['giesskanne']=['#....####.','#w#.#...#.','.#m##MMm#.','w.#mmMmmn#','.w.#MMmmn#','w..#Mmmnn#','...######.']
BW['hellebarde']=['...#...','..#M#..','..#M#..','.#MMm#.','#MMmm#.','#Mmmm##','.#mmmn#','..#Dm#.']+['..#D#..']*8+['..#d#..']*9+['...#...']
BW['kartenrolle']=['.######.','#XXXXXx#','#xXdXdX#','#XXXXXx#','.######.']
F_=dict(e='#2b2338')
def fp(**k):
    z={x:k.pop(x) for x in list(k) if len(x)==1}; f=_f(**k)
    for x,c in z.items(): f[x]=hx(c)
    return f
MESSING=('#ffdf82','#d99a35'); LEDER=('#b07c4c','#7c5033'); STIEFEL=('#8a6a4c','#5e4634'); WEISS=('#ffffff','#e6e9f2','#b3bbd0'); CREME=('#f7efdc','#ddd0b8','#b5a489')
def bau(kopf,koerper,f,beiwerk=(),hinten=(),beine='lang',breite=18,dx=0,kind=False,ruck=False):
    """setzt eine Person zusammen. beiwerk/hinten: (name, spalte, zeile)"""
    o=2; L=[(BW[n],y,x) for n,x,y in hinten]
    if ruck: L.append((RUCK,o+12,dx-2))
    if kind:
        kd=KIND[koerper]; L+=[(kd,o+28-len(kd),dx),(KO[kopf],o+28-len(kd)-14,dx)]
    elif koerper in GA: L+=[(GA[koerper],o+14,dx),(KO[kopf],o,dx)]
    else: L+=[(BE[beine],o+21,dx),(OB[koerper],o+14,dx),(KO[kopf],o,dx)]
    L+=[(BW[n],y,x) for n,x,y in beiwerk]
    return figur(L,f,breite=breite)
L={}
L['Dorfältester Ruben']=lambda: bau('glatze_bart','robe',fp(Hhi=('#ffffff','#dcdce6','#a9a7bd'),Sst=HAUT2,Jjk='#9a5f3c',Gg=MESSING,Ff=STIEFEL,Yy=('#ffe06a','#f0a03c'),W='#fffbe0',D='#a9764c'),beiwerk=[('laterne',16,16)],breite=23)
L['Wanderer Milo']=lambda: bau('tuch','riemen',fp(Mmn='#41639c',Hhi=('#c69a5c','#97693a','#6c4728'),Sst=HAUT,Jjk='#7d9660',Cc=CREME[:2],Gg=LEDER,Ppq='#7a6a56',Ff=STIEFEL,Dd=LEDER),beiwerk=[('stock',18,14)],breite=22)
L['Kräutersammlerin Nora']=lambda: bau('kopftuch','dirndl',fp(Mmn='#5d9a55',Hhi=('#a9764c','#7c5033','#553322'),Sst=HAUT,Jjk='#4d7a4a',Cc=('#ffffff','#d9dbe6'),Ppq='#7d5a86',Aa=CREME[:2],Ff=STIEFEL,Gg=('#c99a5c','#95683a'),d='#6a4628',Ll=('#8fd06a','#4f9a48')),beiwerk=[('korb',0,20)],breite=22,dx=3)
L['Angler Theo']=lambda: bau('strohhut','latz',fp(Mmn=('#f6de94','#e3bf62','#b58b3c'),Gg=('#d8606a','#a03a4e'),Hhi=('#f1eef0','#cfc9d2','#9d95a8'),Sst=HAUT2,Jjk=WEISS,Ppq='#4d78a8',Ff=STIEFEL,D='#a9764c',R='#e0495f'),hinten=[('rute',14,5)],breite=28,dx=0)
L['Geschwisterkind Piet']=lambda: bau('strubbel','ringel',fp(Hhi=('#f5a45c','#d9742f','#a34c22'),Sst=HAUT,Jjk=WEISS,Cc=('#4f8fd0','#356aa8'),Ppq='#8a6a4a',Ff=('#7a5a48','#54392e'),D='#d8b07a',d='#8a5c3a'),beiwerk=[('schwert',14,17)],breite=20,kind=True)
L['Schüler Tim']=lambda: bau('scheitel_brille','schuluniform',fp(Hhi=('#5f5a72','#3a3650','#262338'),Sst=HAUT,Jjk='#3f5a8a',Cc=('#ffffff','#d5d9e6'),Yy=('#ffd75e','#d99a35'),Gg=LEDER,Ppq='#7c8094',Ff=('#5a4a52','#3a2f3a'),o='#3d3f5c',w='#eef4fb'))
L['Wanderin Lea']=lambda: bau('bob_band','reissjacke',fp(Mmn=('#ffffff','#e6e9f2','#b3bbd0'),Hhi=('#7a5a4c','#54382f','#38241f'),Sst=HAUT3,Jjk='#2f9a9a',Cc=('#ffd75e','#e0a63c'),Ppq='#6a5f78',Ff=STIEFEL,Gg=('#d8785a','#a84f3c'),d='#9aa2b8',D='#d6dbe8'),beiwerk=[('stange',1,15),('stange',20,15)],breite=24,dx=3,ruck=False)
L['Angler Udo']=lambda: bau('eimerhut','wathose',fp(Mmn='#8a8f5a',Hhi=('#a9764c','#7c5033','#553322'),Sst=HAUT,Jjk='#d8a83c',Ppq='#5f7a52',D='#8a5c3a',d='#5e3a28',R='#e0495f'),hinten=[('rute_steil',16,7)],breite=24)
L['Sammlerin Fee']=lambda: bau('tropenhelm','riemen',fp(Mmn=('#f3e6c4','#d9c79c','#a8936a'),Gg=('#a9764c','#75492f'),Hhi=('#f0855f','#c4552f','#8e3722'),Sst=HAUT,Jjk=('#e8d8ac','#c9b683','#98855a'),Cc=('#ffffff','#d5d9e6'),Ppq='#8a7a52',Ff=STIEFEL,o='#6a3f7a',D='#a9764c',d='#75492f',v='#b9c7d6',w='#f2f6fa'),beine='kurz',hinten=[('netz',15,2)],breite=26)
L['Azubi Nils']=lambda: bau('schieber','lederschuerze',fp(Mmn='#6f7488',Hhi=('#e8c07a','#c79648','#94682f'),Sst=HAUT,Jjk=('#e9eef5','#c3cddd','#8f9bb5'),Cc=('#ffffff','#d5d9e6'),Gg=('#a06a44','#6f452c'),Dd=('#5a4038','#3c2a28'),Ppq='#4f5f80',Ff=STIEFEL,Yy=('#ffd75e','#d99a35')),beiwerk=[('hammer',13,19)],beine='schuerze',breite=22)
BLATT=dict(V='#5fae5a',v='#3a7a44',A='#ffffff',a='#cfd9ea',B='#ffb3c6',b='#e0708f',C='#ffe27a',c='#e0a63c')
L['Wiesenwart Bruno']=lambda: bau('kranz_bart','gaertner',{**fp(Hhi=('#e08a4c','#b85f2c','#83401f'),Sst=HAUT,Jjk=('#fbf4e2','#e4d8bf','#b9a88c'),Ppq='#4f8f4a',Gg=MESSING,Ll=('#8a6a4c','#6a4c34'),Ff=STIEFEL,Mmn=('#cfd8e6','#9aa8c0','#65728f'),w='#9fd0ee'),**{k:hx(v) for k,v in BLATT.items()}},beiwerk=[('giesskanne',0,19)],breite=25,dx=6)
L['Hallenwache Ben']=lambda: bau('helm','wappenrock',fp(Mmn=('#e6ebf4','#aab6cc','#6c7894'),Rr=('#6fc27a','#3f8a52'),Gg=MESSING,Sst=HAUT2,Jjk=('#8f9ab4','#66718e','#434c68'),Ppq='#4a9156',Dd=LEDER,Ll=('#6a7088','#4a4f66'),Ff=STIEFEL),beiwerk=[('hellebarde',16,4)],beine='rock',breite=23)
L['Forscher Elias']=lambda: bau('grubenhelm','mantel',fp(Mmn=('#f0c86a','#cf9a3e','#96682a'),Yy=('#fff3b0','#ffd75e'),W='#ffffff',Hhi=('#8a6a58','#5f4336','#3f2b26'),Sst=HAUT,Jjk=('#d9c8a4','#b8a27a','#867250'),Cc=('#8fb8dc','#5f8ab8'),Ppq='#5a5468',Ff=STIEFEL,Xx=CREME[:2],d='#a9764c'),beiwerk=[('kartenrolle',14,20)],breite=22)
if __name__=='__main__':
    b=[f() for f in list(L.values())[-3:]]; tafel(b,14,sp=5,abst=4).save('ansicht.png')
