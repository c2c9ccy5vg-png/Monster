"""Die 13 Leute des Fluesterwalds aus drei gezeichneten Ansichten (v vorn, s links, r hinten), rechts ist die gespiegelte Seite"""
import figur as FG, leute, seiten as SE
from leute import fp,HAUT,HAUT2,HAUT3,MESSING,LEDER,STIEFEL,WEISS,CREME
from figur import hx
OB,BE,GA=dict(leute.OB),dict(leute.BE),dict(leute.GA); OS,BS,GS=dict(SE.OS),dict(SE.BS),dict(SE.GS); OR,BR,GR=dict(SE.OR),dict(SE.BR),dict(SE.GR)
GA['ove']=FG.G_OVE; GA['marta']=FG.G_MARTA; KV,KS,KR=dict(leute.KIND),dict(SE.KIS),dict(SE.KIR); KV['kleid']=FG.G_KIND
def karo(z):
    """Hemd mit Karomuster"""
    return [''.join({'J':'X','j':'X','k':'z'}[c] if c in 'Jjk' and (x//2+y//2)%2 else c for x,c in enumerate(l)) for y,l in enumerate(z)]
OB['karo'],OS['karo'],OR['karo']=karo(OB['latz']),karo(OS['latz']),karo(OR['latz'])
def tarn(z):
    """einzelne Blaetter auf dem Umhang"""
    return [''.join('L' if c in 'Mm' and (x*7+y*5)%19==0 else 'l' if c in 'mn' and (x*7+y*5)%19==7 else c for x,c in enumerate(l)) for y,l in enumerate(z)]
GA['tarn'],GS['tarn'],GR['tarn']=tarn(GA['ove']),tarn(GS['ove']),tarn(GR['ove'])
GA['blatt']=['....##UUCCvv##....','...#UUUuCCuvvv#...','..#UUUuuJkuuvvv#..','..#UUuu#Jjk#uvv#..','.#UUuU#JJjk#uvvv#.','.#UuuS#GGgg#tuvv#.','.#Uuu##PPpq##uvv#.','.#uUu#PPppqq#uvu#.','.#uuu#Pp##pq#uvv#.','..#uv#Pp##pq#uv#..','..#u##Ll##Ll##v#..','...#.#Ll##Ll#.#...','.....#FF##Ff#.....','.....########.....']
GS['blatt']=['.....##CCuv##.....','....#UUuCuuvv#....','....#UUuuuuuvv#...','...#UUuuuuuuvv#...','...#Ss#Uuuuuvvv#..','...#st#Uuuuuuvv#..','....##UuuUuuuvv#..','.....#UuuuuUuvvv#.','.....#uuUuuuuvvv#.','.....#uPp#uuvuvv#.','.....##Ll##uv#vv#.','......#LLl#.#..##.','.....#FFff#.......','.....######.......']
GR['blatt']=['....##UUuuvv##....','...#UUUuuuuvvv#...','..#UUUuuuuuuvvv#..','..#UUuuuUuuuuvv#..','.#UUuuuuuuUuuvvv#.','.#UuuUuuuuuuuuvv#.','.#UuuuuuUuuuUuvv#.','.#uuUuuuuuuuuvvv#.','.#uuuuuUuuUuuvvv#.','.#uvuuvuuuvuuvvv#.','..#uv#uuv#uuv#v#..','....#.#Ll#Ll#.#...','.....#FF##Ff#.....','.....########.....']
# ============================ Koepfe ============================
K={}
K['Förstersfrau Ida']=(['......######......','....##HhhHhh##....','...#hHihHihHii#...','..#HhhHihHihHii#..','..#hiHhihHhiHii#..','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhssssshhii#..','..#hhsssssssthi#..','..#hsseSssSesti#..','..#hssessssesti#..','..#hsrssssssrti#..','...#ssssrrssst#...','....##ssssst##....'],
 ['......######......','....##HhhHhh##....','...#hHihHihHii#...','..#HhhHihHihHii#..','..#hiHhihHhiHhii#.','..#HHhhhhhhhhhii#.','..#Hhhhhhhhhhhii#.','..#hhhhhhhhhhhii#.','..#hssshhhhhhhii#.','..#sssssshhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#srrsssst##.....','...##sssst#.......'],
 ['......######......','....##HhhHhh##....','...#hHihHihHii#...','..#HhhHihHihHii#..','..#hiHhihHhiHii#..','..#hHhiHhiHhiii#..','..#Hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#sihhihhiiist#..','...#siihiiiist#...','....##ssssst##....'])
K['Kräutersammler Jo']=(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#MMMmmmmmmnnn#..','..#nnnnnnnnnnnn#..','..#hhhshhhshhii#..','..#hhssshssshii#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','..#hhsssssssthi#..','...#hhhhrrhhhi#...','....##hhhhhi##....'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii##','..#MMMmmmmmmnnn#hi','..#nnnnnnnnnnnn#hi','..#hhhshhhhhhii#hi','..#hssssshhhhii#hi','..#sssssshhhhii#i#','..#sssssshhhhi##..','..#sesssssthhi#...','.#ssesssssthi#....','..#hhhhsssti#.....','...##hhhst##......'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#MMMmmmmmmnnn#..','..#nnnn####nnnn#..','..#hhh#HHhh#hii#..','..#hhi#Hhhi#hii#..','..#hhh#Hhhi#hii#..','..#hhh#hhhi#iii#..','..#hih#hhhi#iii#..','..#sih#hhii#ist#..','...#si#hhii#it#...','....###hhii###....','......#hhi#.......','.......###........'])
K['Schreiber Anselm']=(['..................','....##########....','..##MMMMmmmmmn##..','.#MMMMmmmmmmmmnn#.','.#MMmmmmmmmmmnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhhssssssshi#..','..#hsssssssssti#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#issessssesti#..','...#ssssssssst#...','...#shhhsshhht#...','....##shhhst##....'],
 ['..................','...##########.....','.##MMMMmmmmmn##...','#MMMMmmmmmmmmnnn#.','#MMmmmmmmmmmmnnn#.','.##nnnnnnnnnnnn#..','..#hhhhhhhhhhii#..','..#ssshhhhhhhii#..','..#sssssshhhhii#..','..#sssssshhhhi#...','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#hhhssssti#.....','..#hhsssst##......'],
 ['..................','....##########....','..##MMMMmmmmmn##..','.#MMMMmmmmmmmmnn#.','.#MMmmmmmmmmmnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#sihhihhiiist#..','...#siihiiiist#...','....##ssssst##....'])
_E=['........##........','.......#DD#.......','.....###dd###.....','...##MmMmmnmn##...','..#MmMmMmmnmnmn#..','..#mMmMmmnmnmnn#..','.#MmMmMmmmnmnmnn#.','.##nnnnnnnnnnnn##.']
K['Kind Pim']=(_E+['..#hhhhhhhhhhii#..','..#hhshhsshshii#..','..#hsseSssSesti#..','..#hssessssesti#..','..#srrssssssrrt#..','...#ssssrrssst#...','....##ssssst##....'],_E+['..#hhshhhhhhhii#..','..#hsssshhhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#srrsssstt#.....','...##sssst##......'],
 _E+['..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhiiii#..','..#sihhhihiiist#..','...#siihiiiist#...','....##ssssst##....'])
_H=['..................','.....########.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','...#GGGYGGgggg#...','.##MMMMmmmmmnnn##.','#MMmmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.']
K['Förster Ben']=(_H+['..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','..#hhsssssssthi#..','..#hhhhhrrhhhhi#..','...##hhhhhhhi##...'],_H+['..#sssssshhhhi#...','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthhi#...','..#hhhhssshhi#....','...#hhhhhhi##.....'],
 [z.replace('Y','G') for z in _H]+['..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#sihhihhiiist#..','...#siihiiiist#...','....##ssssst##....'])
_R=['...........##.....','..........#Mn#....','.........#Mmn#....','........#MMmn#....','.......#MMmmnn#...','......#MMmmmmn#...','......#Mmmmmnn#...','.....#MMmmmmmnn#..','.....#Mmmmmmmnn#..','.....#GGGGGGggg#..','..###MMMmmmmnnn##.','##MMmmmmmmmmmmnnn#','#Mmmmmmmmmmmmmmnn#','.##nnnnnnnnnnnn##.']
K['Kräuterhexe Roh']=(_R+['.#hhhssssssshhii#.','.#hhssssssssthii#.','.#hhsseSssSesthi#.','.#hhssessssesthi#.','.#hihssssttsthii#.','.#hi##ssttss##hi#.','..#hi##ssst##hi#..'],['...........###....','..........#Mmn#...','.........#Mmn##...']+_R[3:]+['..#ssshhhhhhhii#..','..#sssssshhhhhii#.','..#sssssshhhhhii#.','..#sesssssthhhii#.','##ssesssssthhhii#.','#ssssssssthhhiii#.','.###ssssst#hhhii#.'],
 _R+['.#hhhhhhhhhhhhii#.','.#hhhihhhhihhhii#.','.#hhhihhhhihhhii#.','.#hhihhhihhhihii#.','.#hhihhhihhhihii#.','.#hihhihhhihhiii#.','..#ihhihhihhiii#..'])
K['Späher Kai']=(['......######......','....##MMMmmm##....','...#MMLLmmmLmn#...','..#MMmLlmmmmlnn#..','..#LLmmmmmLLmnn#..','..#lMmmmmmLlmnn#..','..#Mnnnnnnnnmnn#..','..#Mnhhhhhhhnnn#..','..#mnhsssssshnn#..','..#mnssssssstnn#..','..#mnseSssSetnn#..','..#mnsessssetnn#..','..#nVVVVvvvvvxn#..','...#VVVVvvvvxx#...','....##VVvvxx##....'],
 ['......######......','....##MMMmmm##....','...#MMLLmmmLmn#...','..#MMmLlmmmmlnn#..','..#LLmmmmmLLmmnn#.','..#lmmmmmmLlmmnn#.','..#nnnnmmmmmmmnn#.','..#hhhhnmmmmmmnn#.','..#hsssshnmmmmnn#.','..#ssssssnmmmmnn#.','..#sssssstnmmmnn#.','..#sesssstnmmnnn#.','..#sessssnnmmnn#..','..#VVvvvvxnnnn#...','...#VVvvx#####....'],
 ['......######......','....##MMMmmm##....','...#MMLLmmmLmn#...','..#MMmLlmmmmlnn#..','..#LLmmmmmLLmnn#..','..#lmmmmmmLlmnn#..','..#MmmLLmmmmmnn#..','..#MmmlLmmmnmnn#..','..#mmmmmmmmnmnn#..','..#mmnmmLLmnmnn#..','..#mmnmmlLmnmnn#..','..#mmnmmmmnmnnn#..','..#nmmnmmmnmnnn#..','...#nmnmmnmnnn#...','....##nnnnnn##....'])
K['Jägerin Nora']=(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhihhhhhi#..','..#HHhhhihhhhii#..','..#Hhhhhihhhhii#..','..#hhhhsishhhii#..','..#hhhssssshhii#..','..#hhsssssssshi#..','..#hssssssssst##..','..#hsseSssSest#...','..##ssessssest#...','...#srsssssrst#...','...#ssssrrssst#...','....##ssssst##....'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi##.','..#HHhhhhhhhhi#Gg#','..#Hhhhhhhhhhi##hi','..#hhhhhhhhhhii#hi','..#hsshhhhhhhii#hi','..#sssssshhhhii#hi','..#sssssshhhhi#hhi','..#sssssshhhi##hi#','..#sesssssthi#.#i#','.#ssesssssth#..##.','..#srsssst##......','...##sssst#.......'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhh##hhhii#..','..#Hhhh#GG#hhii#..','..#hhh#HHhh#hii#..','..#hhh#Hhhh#hii#..','..#hhh#Hhhi#hii#..','..#hhh#hhhi#hii#..','..#hhi#hhhi#iii#..','..#hih#hhii#iii#..','..#sih#hhii#ist#..','...#si#hhii#it#...','....###hhii###....','......#hhi#.......','.......###........'])
_P=['.....########.....','...##MMMmmmmm##...','..#MMwwmmmmwwmn#..','.#MMMwwmmmmwwmnn#.','.#MMmmmmwwmmmmnn#.','.#Mmmmmmwwmmmnnn#.','.##nnnnnnnnnnnn##.']
K['Pilzsucher Ole']=(_P+['..#hhhhhhhhhhii#..','..#hsssssssssti#..','..#hsssssssssti#..','..#hsseSssSesti#..','..#hssessssesti#..','..#srrssttssrrt#..','..#ssHHHhhhhhst#..','...##HHhsshhh##...'],['.....########.....','...##MMMmmmmm##...','..#MwwmmmmwwmmN#..'.replace('N','n'),'.#MMwwmmmmwwmmnn#.','.#MMmmmwwmmmmmnn#.','.#Mmmmmwwmmmmnnn#.','.##nnnnnnnnnnnn##.','..#sshhhhhhhhii#..','..#sssssshhhhii#..','..#sssssshhhhi#...','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','.#HHHhrrssti#.....','..##hhsssst#......'],
 _P+['..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#sihhihhiiist#..','...#siihiiiist#...','....##ssssst##....'])
K['Bücherwurm Tilda']=(['.......####.......','......#Hhhi#......','...YY.#hhii#......','....YY##hi###.....','....#HYYYYYYr#....','...#HHHhhhhhYrr...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#hhshhsshhhii#..','..#hsssssssssti#..','..#hooossooosti#..','..#oweooooweoti#..','..#oweossoweoti#..','..##ooossooos##...','....##ssssst##....'],
 ['..........####....','.........#Hhhi#...','......YY.#hhii#...','....###YY##ii##...','...#HHHhhYYYhh#...','..#HHHhhhhhhYYi#..','..#HHhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hsshhhhhhhii#..','..#sssssshhhhii#..','..#ooosssshhhi#...','..#weoooosthhi#...','.#sweosssstti#....','..#ooosssst##.....','...##sssst#.......'],
 ['.......####.......','......#Hhhi#......','...YY.#hhii#......','....YY##hi###.....','....#HYYYYYYr#....','...#HHHhhhhhYrr...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#sihhihhiiist#..','...#siihiiiist#...','....##ssssst##....'])
K['Waldwache Tord']=(['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MmmMMmmnnmnn#..','..#MmMmmmmmmnnn#..','..#Mmmmmmmmmmnn#..','..#GGGGGGGggggg#..','..#Mnnnnnnnnnnn#..','..#Mnsssssssnnn#..','..#mnseSssSesnn#..','..#mnsessssesnn#..','..#mnsssssssnnn#..','...#hhhhhhhhhi#...','....##hhhhhi##....'],
 ['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MmmMMmmmmmmnn#.','..#MmMmmmmmnmmnn#.','..#Mmmmmmmmmmmnn#.','..#GGGGGGGGggggg#.','..#nnnnnnmmmmmnn#.','..#ssssssnmmmmnn#.','..#sssssstnmmmnn#.','..#sesssstnmmnnn#.','.#ssesssstnmmnn#..','..#hhhhshhinnn#...','...#hhhhhi####....'],
 ['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MmmmMmmnmmnn#..','..#MmmMmmmmnmnn#..','..#Mmmmmmmmmmnn#..','..#GGGGGGGggggg#..','..#MMmmmmmmmnnn#..','..#Mmmmnmmnmmnn#..','..#Mmmmnmmnmmnn#..','..#mmmmnmmnmnnn#..','..#nmmmmmmmnnnn#..','...#nnmmmmnnnn#...','....##nnnnnn##....'])
K['Prüfer Elm']=(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhihhhhhi#..','..#HHhhihhhhhii#..','..#Hhhihhhhhhii#..','..#hhissssssshi#..','..#hissssssssti#..','..#hsssssssssti#..','..#hsiissGGGsti#..','..#hsseSsGSeGti#..','..#hssessGseGti#..','..#issssssGGGti#..','...#shhhhhhhht#...','....##ssssst##....'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii#.','..#ssHhhhhhhhhii#.','..#ssssHhhhhhhii#.','..#sssssshhhhhii#.','..#sssssshhhhii#..','..#iissssshhhi#...','..#GGGssssthhi#...','..#GeGssssthhi#...','.#sGeGsssstti#....','..#hhhhssst##.....','...##sssst#.......'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#Hhhihhhhihii#..','..#hhhihhhhihii#..','..#hhhihhhhihii#..','..#hhhhihhihhii#..','..#hhhhihhihhii#..','..#hhihhhhhhiii#..','..#hihhihhihiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....'])
K['Waldläuferin Mira']=(['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#LLlllYYlllLL#..','.#HHllhhyyhhllii#.','.#Hhhhshhhshhhii#.','.#hhhsshhhsshhii#.','.#hhhssssssshhii#.','.#hhsssssssssthi#.','.#hhsseSssSesthi#.','.#hhssessssesthi#.','.#hhsssssssssthi#.','.#hhh#ssrrsst#hi#.','.#hhi##ssst###hi#.','.#hhi#......#hii#.','..#hi#......#hi#..','...##........##...'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#lLLlllllLLlL#..','..#YhhllhhhhLlii#.','..#yhhhhhhhhhhii#.','..#hshhhhhhhhhii#.','..#hsssshhhhhhii#.','..#sssssshhhhhii#.','..#sssssshhhhhii#.','..#sesssssthhhii#.','.#ssesssssthhhii#.','..#sssssst#hhhii#.','...##sssst#hhhii#.','..........#hhhii#.','..........#hhhii#.','...........#hhi#..','............##....'],
 ['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#LLlllLLlllLL#..','.#HHhhhhhhhhhhii#.','.#Hhhihhhhhihhii#.','.#hhhihhhhhihhii#.','.#hhhihhihhihhii#.','.#hhihhhihhhihii#.','.#hhihhhihhhihii#.','.#hhihhhihhhiiii#.','.#hihhihhhihhiii#.','.#hihhihhhihhiii#.','.#hhihhihhihhiii#.','.#hhihhihhihiiii#.','..#hihhihhihiii#..','...#ihhihhiiii#...','....##ihhiii##....','......######......'])
# ============================ Beiwerk ============================
W={}
W['holz']=['..############..','.#cDDDDDDDDDdc#.','#c#dddddddddd#c#','#cDDDDDDDDDDDdc#','#c#dddddddddd#c#','.#cDDDDDDDDDdc#.','..############..']
W['holz_s']=['..###...','.#cc###.','.#cd#cc#','.###cd#.'[:8],'#cc###..','#cd#cc#.','.###cd#.','...###..']
W['tasche']=['..###..','.#GGg#.','#GGggg#','#GYYgg#','#Gggg##','#ggggg#','.#####.']
W['kraeuter']=['..#.#..','.#L#L#.','#Ll#Ll#','#lL#lL#','.#LlLl#','#Ll#l#.','.#lLl#.','..#r#..','..#r#..','...#...']
W['krause']=['.##########.','#WWwWWwWWww#','.##########.']; W['krause_s']=['.#######.','#WWwWWww#','.#######.']
W['feder']=['....##','...#W#','..#WW#','..#Ww#','.#WWw#','.#Ww#.','.#w#..','.##...']
W['kiel']=['....##.','...#WW#','..#WWw#','..#WWw#','.#WWw#.','.#WWw#.','.#Ww#..','.#w#...','#w##...','#d#....','.#.....']
W['blatt_papier']=['#######.','#XXXXXx#','#XddddX#','#XXXXXx#','#XddXXX#','#XXXXXx#','#XddddX#','#XXXXXx#','#XdddXX#','#XXXXXx#','#xxxxxx#','.######.']
W['schal']=['.##########.','#QQQQQqqqqq#','#Qqqqqqqqqq#','.######QQ#..','......#Qq#..','......#qq#..','......####..']; W['schal_s']=['.########.','#QQQQqqqq#','#qqqqqqqq#','.######Qq#','......#qq#','......####']; W['schal_r']=['.##########.','#QQQQQqqqqq#','#Qqqqqqqqqq#','.##########.']
W['windrad']=['.##..##..','#RR##WW#.','#KRR#WW#.','.#KR#W##.','.##KYy##.','#BBByVV#.','#BB##VVv#','#B#D.#Vv#','.##D..##.','...D.....','...D.....','...D.....','...d.....']
W['axt']=['.###....','#WWv#...','#Wwv###.','#WwvvDd#','#WwvvDd#','#Wwv#Dd#','.#v##Dd#','..#.#Dd#']+['....#Dd#']*12+['.....##.']
W['hutpilz']=['.##...','#Rw#..','#RRR#.','.#s#b#','.#s#s#']
W['besen']=['...##...','..#Dd#..','..#Dd#..','...#Dd#.','...#Dd#.','...#Dd#.']+['..#Dd#..']*6+['..#dD#..']*4+['.##YY##.','#YyYyYy#','#yYyYyY#','#YyYyYy#','#yYyYyY#','#YyYyYy#','.#y#y#y#','..#.#.#.']
W['fernrohr']=['.########.','#GGYGGYYy#','#ggyggyyy#','.########.']
W['bogen']=['..##....','.#D#....','.#Dd#...','..#Dw#..','...#D#..','...w#D#.','...w.#D#','...w.#D#','...w.#D#','...w.#Gg','...w.#Gg','...w.#D#','...w.#D#','...w.#D#','...w#D#.','...#D#..','..#Dw#..','.#Dd#...','.#D#....','..##....']
W['koecher']=['R#W#R..','RR#WR#.','#R#W#R#','.######','#GGGgg#','#GYYYg#','#GGGgg#','#GGGgg#','#GGGgg#','#GGggg#','.#####.']
W['pelz']=['.##########.','#CCcCCcCCcc#','#CcCCcCCccC#','.#c#cc#c#c#.']; W['pelz_s']=['.########.','#CCcCCccc#','#CcCCccCc#','.#c#cc#c#.']
W['zopf_r']=['.##.','#Gg#','#hi#','#hi#','#hi#','#Hi#','#hi#','.#i#','..#.']
W['pilzkorb']=['...##.##..','..#RR#RR#.','.#RwRRRwR#','.##RR##R##','#GGsGGsGg#','#GgGgGgGg#','#gGgGgGgd#','#GgGgGgGd#','.########.']
W['buch']=['.############.','#AAAAAaAAAAaa#','#AAYYAaAAAAaa#','#AYAAYaAYYAaa#','#AAYYAaAAAAaa#','#AAAAAaAYYAaa#','#AAAAAaAAAAaa#','#aaaaaaaaaaaa#','.############.']; W['buch_s']=['.####..','#AWWW#.','#AaWWW#','#AaWWW#','#AaWWW#','#AaWWW#','#AaWW#.','.####..']
W['ranzen']=['.##########.','#GGGGGGGggg#','#GggggggggG#','#G########g#','#GGGYGGYggg#','#GGGYGGYggg#','#Gggggggggg#','.##########.']; W['ranzen_s']=['.#####.','#GGGgg#','#Ggggg#','#G####.','#GGYgg#','#GGYgg#','#Ggggg#','.#####.']
W['geweih']=['.#A#...#A#....#a#...#a#.','.#AA#..#A#....#a#..#aa#.','..#AA##A#......#a##aa#..','...#AAAA#......#aaaa#...','....#AAA#......#aaa#....','.....#AA#......#aa#.....','......#AA#....#aa#......','.......#A#....#a#.......']; W['geweih_s']=['.#A#..#a#...','.#A#.#a#.#a#','..#A#a##a#..','..#AAa#a#...','...#AAa#....','...#AA#.....','....#A#.....','....#A#.....']
W['schild']=['...#####...','.##GGGgg##.','.#GPPPppg#.','#GPPPLpppg#','#GPPLLlppg#','#GPLLLllpg#','#GPPLLlppg#','#GPPPLpppg#','.#GPPlppg#.','.##Ggggg##.','...#####...']; W['schild_s']=['..###..','.#GGg#.','#GPPpg#','#GPLpg#','#GPLlg#','#GPLlg#','#GPLlg#','#GPLpg#','#GPPpg#','.#Ggg#.','..###..']
W['speer']=['...#...','..#W#..','.#WWw#.','.#WWw#.','#WWWww#','#WWwww#','.#Www#.','..#G#..','..#Y#..']+['..#D#..']*17+['...#...']
W['klemmbrett']=['..####..','.#YYYy#.','#DWWWWd#','#DWddWd#','#DWWWWd#','#DWdWWd#','#DWWWWd#','#DWddWd#','#DWWWWd#','.######.']
W['aststab']=['....##...','.##tTT#..','#LL#TTt#.','#Lll#t#..','.##l#D##.','...#D#LL#','..#Dd#Ll#','..#D##l#.','..#Dd##..','...#D#...','...#Dd#..','...#D#...','..#LD#...','.#Ll#D#..','..##D#...']+['...#D#...']*9+['...#d#...','....#....']
# ============================ Farben und Zusammenbau ============================
L2=('#8fcf7a','#4f9a5c'); H_=lambda *a:a
P={}
def pers(n,f,v,s,r): P[n]=dict(f=fp(**f),v=v,s=s,r=r)
pers('Förstersfrau Ida',dict(Hhi=H_('#c98a55','#9a5f36','#6b3f26'),Sst=HAUT,Vvx=H_('#5f9a72','#41745a','#2a5145'),Aa=CREME[:2],Jjk=H_('#dfe6ee','#b9c5d6','#8895ae'),Kkz=H_('#a8505a','#7f3646','#562536'),Ff=STIEFEL,D='#a9764c',d='#7c5033',c='#e8c795',Gg=MESSING),
 dict(ga='marta',vor=[('holz',1,19)]),dict(ga='marta',breite=22,dx=4,vor=[('holz_s',1,20)]),dict(ga='marta'))
pers('Kräutersammler Jo',dict(Hhi=H_('#f0d088','#d1a552','#9a7336'),Mmn=H_('#7fb86a','#55924f','#386a40'),Sst=HAUT,Jjk=H_('#4fa39a','#357d7a','#255a5e'),Cc=CREME[:2],Gg=LEDER,Ppq='#8a7452',Ff=STIEFEL,Y='#ffdf82',L=L2[0],l=L2[1],r='#d8b07a'),
 dict(ob='riemen',be='lang',breite=22,dx=2,vor=[('tasche',13,20),('kraeuter',0,16)]),dict(ob='riemen',be='lang',breite=23,dx=4,hin=[('tasche',15,20)],vor=[('kraeuter',1,16)]),dict(ob='riemen',be='lang',breite=22,dx=2,vor=[('tasche',2,20,1),('kraeuter',15,16,1)]))
pers('Schreiber Anselm',dict(Mmn=H_('#5a5472','#3a3650','#262338'),Hhi=H_('#4a4458','#2f2b3c','#1f1c2a'),Sst=HAUT,Jjk=H_('#5a78b8','#3f5590','#2b3b68'),Gg=H_('#cfd6e6','#97a3bd'),Ff=STIEFEL,Ww=('#ffffff','#cdd5e4'),Xx=CREME[:2],d='#5a5472'),
 dict(ga='robe',breite=25,dx=4,vor=[('krause',7,16),('blatt_papier',0,18),('kiel',18,13)],nach=[('feder',17,0)]),dict(ga='robe',breite=24,dx=6,vor=[('krause_s',10,16),('blatt_papier',2,18)],nach=[('feder',18,0)]),dict(ga='robe',breite=25,dx=3,vor=[('kiel',0,13,1),('krause',6,16)],nach=[('feder',2,0,1)]))
pers('Kind Pim',dict(Mmn=H_('#b98a52','#8f6538','#654526'),Dd=('#8a6a4c','#5e4634'),Hhi=H_('#a9764c','#7c5033','#553322'),Sst=HAUT,Jjk=H_('#8fb06a','#69894c','#4a6538'),Cc=('#e8c468','#c1953c'),Ppq='#5a5f7a',Ff=STIEFEL,Qq=('#ff9a5c','#d8662f'),Rr=('#ff8a8a','#d8505a'),W='#ffffff',B='#6fb4e8',Vv=('#ffe07a','#e0a63c'),Yy=('#fff6cf','#c98524')),
 dict(ki='ringel',breite=24,dx=2,vor=[('schal',5,21),('windrad',15,16)]),dict(ki='ringel',breite=25,dx=7,vor=[('schal_s',11,21),('windrad',1,16,1)]),dict(ki='ringel',breite=24,dx=4,vor=[('schal_r',7,21),('windrad',0,16,1)]))
P['Kind Pim']['f'].update(K=hx('#c23f4b'),r=hx('#f2a48e'))
pers('Förster Ben',dict(Mmn=H_('#a08058','#775b3d','#523d2b'),Gg=('#4f8a5c','#33614a'),Y='#ffd75e',Hhi=H_('#5f5048','#3f3430','#292222'),Sst=HAUT2,Jjk=H_('#e06a5a','#b8443f','#7f2d35'),X='#5a2f38',z='#402430',Ppq='#5c6b46',Ff=STIEFEL,D='#a9764c',d='#6a4628',Ww=('#ffffff','#c3cddd'),v='#8f9bb5'),
 dict(ob='karo',be='lang',breite=26,dx=1,vor=[('axt',17,10,1)]),dict(ob='karo',be='lang',breite=26,dx=7,vor=[('axt',1,10)]),dict(ob='karo',be='lang',breite=26,dx=7,vor=[('axt',1,10)]))
pers('Kräuterhexe Roh',dict(Mmn=H_('#7a5f8a','#563f68','#39294a'),Gg=('#b8cf5c','#7f9a3c'),Hhi=H_('#c9d6c0','#93a894','#62786c'),Sst=H_('#e6d3a8','#c9ad7f','#98795a'),Jjk=H_('#6a4f62','#4a3648','#322534'),Ff=STIEFEL,D='#a9764c',d='#6a4628',Yy=('#e8c468','#a87a34'),R='#e0584a',w='#fff6e6',b='#6fd0e0'),
 dict(ga='robe',breite=25,hoch=6,vor=[('besen',16,6)],nach=[('hutpilz',1,9)]),dict(ga='robe',breite=25,dx=6,hoch=6,vor=[('besen',0,6,1)],nach=[('hutpilz',7,9)]),dict(ga='robe',breite=25,dx=6,hoch=6,vor=[('besen',0,6,1)]))
P['Kräuterhexe Roh']['f'].update(s=hx('#c9ad7f'))
pers('Späher Kai',dict(Mmn=H_('#7f9270','#5c6f55','#3e4e40'),Ll=('#a8c860','#6f9244'),Hhi=H_('#8a6a4c','#5f4632','#3f2e24'),Sst=HAUT2,Vvx=H_('#c9b48a','#9f8a63','#6f5f46'),Jjk=H_('#8a7452','#6a583e','#4a3d2e'),Ppq='#4f4a42',Ff=STIEFEL,Gg=('#6a4a38','#47322a'),Yy=('#ffdf82','#c98524')),
 dict(ga='tarn',breite=25,vor=[('fernrohr',13,22)]),dict(ga='tarn',breite=25,dx=7,vor=[('fernrohr',1,21,1)]),dict(ga='tarn'))
pers('Jägerin Nora',dict(Hhi=H_('#6a5a7a','#443a56','#2d273c'),Sst=HAUT3,Gg=('#e0a24a','#a06a2c'),Jjk=H_('#b0804f','#865a36','#5c3c28'),Cc=('#fff6e6','#d6c4a8'),Ppq='#4f7a5c',Ll=('#6a5a50','#4a3d3a'),Ff=STIEFEL,D='#c08a50',d='#7c5033',w='#e6e9f2',R='#e0584a',W='#fff6e6',Yy=('#ffd75e','#d99a35')),
 dict(ob='riemen',be='rock',breite=27,dx=6,hin=[('koecher',19,8),('zopf_r',21,6)][:1],vor=[('pelz',9,15),('bogen',0,9,1)]),dict(ob='riemen',be='rock',breite=26,dx=6,hin=[('koecher',18,12)],vor=[('pelz_s',10,15),('bogen',0,9,1)]),dict(ob='riemen',be='rock',breite=26,dx=2,vor=[('pelz',5,15),('koecher',9,17),('bogen',18,9)],kopf_oben=True))
pers('Pilzsucher Ole',dict(Mmn=H_('#f0786a','#cf4a48','#8f2f3c'),w='#fff6e6',Hhi=H_('#e6dcc8','#bfae92','#8c7a66'),Sst=HAUT,Jjk=H_('#f0d8a0','#d1ad66','#9a7a44'),Ppq='#4f7f8a',Gg=('#c99a5c','#95683a'),Ll=('#6a5a70','#4a3d52'),Ff=STIEFEL,R='#e0584a',d='#6a4628'),
 dict(ga='gaertner',breite=26,dx=7,vor=[('pilzkorb',0,20)]),dict(ga='gaertner',breite=26,dx=8,vor=[('pilzkorb',0,20)]),dict(ga='gaertner',breite=26,dx=1,vor=[('pilzkorb',16,20,1)]))
P['Pilzsucher Ole']['f'].update(s=hx('#f0c39c'))
pers('Bücherwurm Tilda',dict(Hhi=H_('#c97a4a','#9c4f33','#6b3226'),Yy=('#ffd75e','#c98524'),r='#3a2f3a',Sst=HAUT,o='#4a3a6a',w='#f2f6fa',Jjk=H_('#e8b84a','#c18f2f','#8c6426'),Cc=('#ffffff','#d5d9e6'),Ppq='#5a4f78',Ll=('#e6e9f2','#b3bbd0'),Ff=STIEFEL,Gg=LEDER,Aa=('#8a5fb0','#5f3f86'),W='#fff6e6',Dd=LEDER),
 dict(ob='reissjacke',be='rock',vor=[('buch',2,17)]),dict(ob='reissjacke',be='rock',breite=24,dx=4,hin=[('ranzen_s',16,17)],vor=[('buch_s',2,18)]),dict(ob='reissjacke',be='rock',vor=[('ranzen',3,17)]))
P['Bücherwurm Tilda']['f'].update(r=hx('#3a2f3a')); P['Bücherwurm Tilda']['mund']=hx('#d98a7a')
pers('Waldwache Tord',dict(Mmn=H_('#b58a5c','#8a6340','#5e4230'),Gg=MESSING,Hhi=H_('#e0a052','#b87432','#83501f'),Sst=HAUT2,Aa=('#f3e6c4','#c9b48a'),Jjk=H_('#8a7a5c','#665842','#463c30'),Ppq='#3f7a5a',Dd=LEDER,Ll=('#c8e08a','#7fae5c'),Ff=STIEFEL,Ww=('#ffffff','#b9c7d6'),Y='#e0584a'),
 dict(ob='wappenrock',be='rock',breite=30,dx=6,hoch=5,hin=[('geweih',3,0)],vor=[('speer',22,9),('schild',0,22)],bein='Q'),dict(ob='wappenrock',be='rock',breite=28,dx=7,hoch=5,hin=[('geweih_s',11,0)],vor=[('speer',0,9),('schild_s',4,22)]),dict(ob='wappenrock',be='rock',breite=30,dx=7,hoch=5,hin=[('geweih',4,0)],vor=[('speer',0,9),('schild',19,22,1)]))
pers('Prüfer Elm',dict(Hhi=H_('#f3f3fa','#c9ccdc','#9094ae'),Gg=('#ffd75e','#c98524'),Sst=HAUT,Jjk=H_('#4f6f62','#35504a','#233736'),Cc=('#ffffff','#cdd5e4'),Ppq='#4a4a5c',Ff=('#5a4a52','#3a2f3a'),Yy=('#dfe6ee','#97a3bd'),Dd=('#a9764c','#6a4628'),W='#fff6e6'),
 dict(ga='mantel',breite=22,dx=4,vor=[('klemmbrett',0,19)]),dict(ga='mantel',breite=24,dx=6,vor=[('klemmbrett',2,19)]),dict(ga='mantel'))
pers('Waldläuferin Mira',dict(Hhi=H_('#f2fff6','#bfe3d0','#7fb3a4'),Ll=('#c8e86a','#6fae4a'),Yy=('#ffe07a','#d99a35'),Sst=HAUT2,Uuv=H_('#4fae7a','#2f7f60','#1c564a'),Cc=('#ffd75e','#c98524'),Jjk=H_('#d8c49a','#ab9468','#77654a'),Gg=LEDER,Ppq='#5a5a48',Ff=STIEFEL,D='#a9764c',d='#6a4628',T='#fffbe0',t='#d1957a'),
 dict(ga='blatt',breite=27,dx=1,vor=[('aststab',18,4)]),dict(ga='blatt',breite=26,dx=7,vor=[('aststab',0,4)]),dict(ga='blatt',breite=27,dx=8,vor=[('aststab',0,4,1)]))
def recht(z): return [s[::-1] for s in z]
def ansicht(name,r='v'):
    """Bild und Koerpermitte"""
    if r=='e': b,m=ansicht(name,'s'); return b[:,::-1],b.shape[1]-m
    p=P[name]; d=p[r]; f=p['f']; i='vsr'.index(r); dx=d.get('dx',0); h=d.get('hoch',0); o=2+h; kopf=K[name][i]; Lg=[]
    st=lambda q:(recht(W[q[0]]) if len(q)>3 and q[3] else W[q[0]],q[2],q[1])
    G_,O_,B_,K_=((GA,OB,BE,KV),(GS,OS,BS,KS),(GR,OR,BR,KR))[i]; Lg+=[st(q) for q in d.get('hin',())]
    if 'ki' in d: kd=K_[d['ki']]; y=o+28-len(kd); Lg+=[(kd,y,dx),(kopf,y-14,dx)]
    else:
        if 'ga' in d: Lg.append((G_[d['ga']],o+14,dx))
        else: Lg+=[(B_[d['be']],o+21,dx),(O_[d['ob']],o+14,dx)]
        if d.get('kopf_oben'): Lg+=[st(q) for q in d['vor']]; Lg.append((kopf,o-h if len(kopf)>18 and h else o,dx))
        else: Lg.append((kopf,o-(len(kopf)-15) if h and len(kopf)>16 else o,dx))
    if not d.get('kopf_oben'): Lg+=[st(q) for q in d.get('vor',())]
    Lg+=[st(q) for q in d.get('nach',())]
    return FG.figur(Lg,f,hoehe=30+h,breite=d.get('breite',18)),dx+9
def pruefe():
    n=0
    for k,vv in K.items():
        for i,z in enumerate(vv):
            for j,s in enumerate(z):
                if len(s)!=18: print(k,'vsr'[i],j,len(s),s); n+=1
    for D in (GA,GS,GR,OB,OS,OR):
        for k,z in D.items():
            for j,s in enumerate(z):
                if len(s)!=18: print(k,j,len(s),s); n+=1
    for k,z in W.items():
        if len({len(s) for s in z})>1: print('Beiwerk',k,[len(s) for s in z]); n+=1
    return n
if __name__=='__main__':
    import sys
    if pruefe()==0:
        N=list(P); a=int(sys.argv[1]) if len(sys.argv)>1 else 0; e=int(sys.argv[2]) if len(sys.argv)>2 else 99
        from PIL import Image
        s=8; Z=[[ansicht(n,r)[0] for r in 'vsre'] for n in N[a:e]]; bw=31*s; sp=2; bh=37*s; I=Image.new('RGB',(bw*4*sp,bh*((len(Z)+1)//2)),(106,159,108))
        for i,z in enumerate(Z):
            for j,b in enumerate(z): g=FG.gross(b,s); I.paste(g,((i%sp)*4*bw+j*bw+(bw-g.width)//2,(i//sp)*bh+bh-g.height-2),g)
        I.save('ansicht.png'); print(I.size)
