"""Baukasten fuer Koepfe und Koerper: Gesicht, Haar, Hut, Bart und Beiwerk je einmal in drei Ansichten (v vorn, s links, r hinten).
Eine Person ist nur noch eine Zusammenstellung samt Farben. '.' laesst durch, '_' loescht."""
import figur as FG,leute1 as L1
from leute1 import OB,BE,GA,OS,BS,GS,OR,BR,GR,KV,KS,KR,W,K as ALTK,fp,HAUT,HAUT2,HAUT3,MESSING,LEDER,STIEFEL,WEISS,CREME,recht
from figur import hx
HAUT4=('#a8714f','#7f4f3a','#5a3730')
GES=(['......######......','....##SSssss##....','...#SSSsssssst#...','..#SSssssssssst#..','..#Ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssseSssSesst#..','..#sssessssesst#..','..#ssrssssssrst#..','...#ssssrrssst#...','....##ssssst##....'],
 ['......######......','....##SSssss##....','...#SSssssssst#...','..#Sssssssssstt#..','..#Sssssssssssst#.','..#sssssssssssst#.','..#sssssssssssst#.','..#sssssssssssst#.','..#sssssssssssst#.','..#ssssssssssst#..','..#sssssssssst#...','..#sessssssstt#...','.#ssesssssstt#....','..#srrsssst##.....','...##sssst#.......'],
 ['......######......','....##SSssss##....','...#SSSsssssst#...','..#SSssssssssst#..','..#Ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#ssssssssssst#..','..#sssssssssstt#..','..#sssssssssstt#..','...#sssssssstt#...','....##ssssst##....'])
_v=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..']; _s=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii#.','..#Hhhhhhhhhhhii#.']
_hr=['..#hhhhhhhhhhii#..']*3+['..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..']
HAAR={
 'glatze':([],[],[]),
 'kranz':(['']*7+['..#hh........ii#..','..#h..........i#..','..#h..........i#..'],['']*7+['..#......hhhhii#..','..#.....hhhhhii#..','..#.....hhhhii#...','..#......hhhi#_...'],['']*6+['..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#.ihhihhiii..#..']),
 'kurz':(_v+['..#hhh.hhh.hhii#..','..#hh...h...hii#..','..#h.........ii#..','..#h..........i#..','..#h..........i#..'],_s+['..#h.hhhhhhhhhii#.','..#....hhhhhhhii#.','..#.....hhhhhhii#.','..#.....hhhhhii#..','..#.....hhhhhi#...','..#.....h.hhi#_...'],_v+_hr+['..#.ihhihhiiii.#..','...#.iihiiiii.#...']),
 'scheitel':(_v[:3]+['..#HHHhhihhhhhi#..','..#HHhhihhhhhii#..','..#Hhhihhhhhhii#..','..#hhi......hhi#..','..#hi........hi#..','..#h..........i#..','..#h..........i#..'],_s+['..#..hhhhhhhhhii#.','..#....hhhhhhhii#.','..#.....hhhhhhii#.','..#.....hhhhhii#..','..#......hhhhi#...','..#......hhhi#_...'],_v+['..#hhhihhhhihii#..','..#hhhihhhhihii#..','..#hhhhihhihhii#..','..#hhhhihhihhii#..','..#hhihhhhhhiii#..','..#hihhihhihiii#..','..#.hihhihhiii.#..','...#.iihiiiii.#...']),
 'locken':(ALTK['Förstersfrau Ida'][0],ALTK['Förstersfrau Ida'][1],ALTK['Förstersfrau Ida'][2]),
 'bob':(_v+['..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','.#hhh........hii#.','.#hh..........ii#.','.#hh..........ii#.','.#hh..........ii#.','.#hhi........iii#.','..##i........i##..'],_s+['..#hhhhhhhhhhhii#.','..#hhhhhhhhhhhii#.','..#....hhhhhhhii#.','..#.....hhhhhhii#.','..#.....hhhhhii#..','..#.....hhhhiii#..','.#......hhhhii#_..','..#......hhii#_...','..........####....'],_v+['..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','.#hhhihhhhihhhii#.','.#hhihhhihhhihii#.','.#hhihhhihhhihii#.','.#hihhihhhihhiii#.','.#hihhihhihhiiii#.','..##ihhiihiii##...'.replace('##...','##..').rjust(18,'.')[:18]]),
 'lang':(_v+['..#hhh.hhh.hhii#..','.#hhh...h...hhii#.','.#hhh........hii#.','.#hh..........ii#.','.#hh..........ii#.','.#hh..........ii#.','.#hhh........hii#.','.#hhh#......#hii#.','.#hhi##....##hii#.','.#hhi#......#hii#.','..#hi#......#hi#..','...##........##...'],_s+['..#h.hhhhhhhhhii#.','..#....hhhhhhhii#.','..#.....hhhhhhii#.','..#.....hhhhhhii#.','..#.....hhhhhhii#.','..#......hhhhhii#.','.#.......hhhhhii#.','..#.......#hhhii#.','...##.....#hhhii#.','..........#hhhii#.','..........#hhhi#..','...........####...'],_v+['..#hhhhhhhhhhii#..','.#hhhihhhhhihhii#.','.#hhhihhhhhihhii#.','.#hhhihhihhhihii#.','.#hhihhhihhhihii#.','.#hhihhhihhhihii#.','.#hhihhhihhhiiii#.','.#hihhihhhihhiii#.','.#hihhihhhihhiii#.','.#hhihhihhihiiii#.','..#hihhihhihiii#..','...##ihihiiii##...']),
 'dutt':(['.......####.......','......#Hhhi#......','......#hhii#......','....###hhi###.....','....#HHHhhhh#.....'.ljust(18,'.')[:18],'...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#Hhhh....hhii#..','..#hh........ii#..','..#h..........i#..','..#h..........i#..'],['..........####....','.........#Hhhi#...','.........#hhii#...','....######hii##...','....#HHHhhhhh##...','...#HHHhhhhhhhh#..','..#HHHhhhhhhhhii#.','..#..hhhhhhhhhii#.','..#....hhhhhhhii#.','..#.....hhhhhii#..','..#.....hhhhhi#...','..#......hhhi#_...'],['.......####.......','......#Hhhi#......','......#hhii#......','....###hhi###.....','....#HHHhhhh#.....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..']+['..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#.ihhihhiiii.#..']),
 'zopf':(_v+['..#hhhh...hhhii#..','..#hhh......hii#..','..#hh.........i#..','..#h..........i#..'],_s[:3]+['..#HHHhhhhhhhhi##.','..#HHhhhhhhhhhi#G#','..#Hhhhhhhhhhii#hi','..#h.hhhhhhhhii#hi','..#....hhhhhhii#hi','..#.....hhhhhii#hi','..#.....hhhhii##hi','..#.....hhhhi##hi#','..#......hhhi#.#i#','................#.'],ALTK['Jägerin Nora'][2]),
 'igel':(['....#..##..#......'.ljust(18,'.')[:18],'..#H##HH##hh##.#..','..#HH#HHhh#hhi#i#.','.##HHHHhhhhhhhhi#.','..#HHHhhhhhhhhii#.','.#HHhhhhhhhhhhii#.','..#hhhhhhhhhhii#..','..#hhh.hh.hhhii#..','..#hh...h...hii#..','..#h..........i#..'],['...#..##..#..#....','..#H##HH##h##i#...','..#HHHHhhhhhhhii#.','..#HHHHhhhhhhhhi##','..#HHhhhhhhhhhhii#','..#Hhhhhhhhhhhii#.','..#hhhhhhhhhhhiii#','..#..h.hhhhhhhii#.','..#.....hhhhhhii##','..#.....hhhhhii#..','..#.....hhhhhi#...','..#.....h.hhi#_...'],['....#..##..#......','..#H##HH##hh##.#..','..#HH#HHhh#hhi#i#.','.##HHHHhhhhhhhhi#.','..#HHHhhhhhhhhii#.','.#HHhhhhhhhhhhii#.','..#hhhhhhhhhhii#..','.#hhihhhhihhhhii#.','..#hihhihhhihii#..','.#hhihhihhihhiii#.','..#hihhihhihiii#..','..#ihhihhihiiii#..','..#.i.hi.ii.ii.#..']),
 'mohawk':(['.......##.........','......#HH##.......','......#HHhh#......','.....#HHhhhi#.....','.....#HHhhhi#.....','.....#Hhhhii#.....','......#hhhi#......','.......#hi#.......'],['......######......','...###HHHhhh##....','..#HHHHhhhhhhh##..','..#HHhhhhhhhhhii#.','...##hhhhhhhhhii##','..#...##hhhhhhiii#','..#......###hhiii#','............#hhii#','.............#hi#.'],['.......##.........','......#HH##.......','......#HHhh#......','.....#HHhhhi#.....','.....#HHhhhi#.....','.....#Hhhhii#.....','.....#hhhhii#.....','.....#hhhhii#.....','.....#hhhhii#.....','......#hhhi#......','......#hhii#......','.......#hi#.......']),
 'zoepfe':(_v[:3]+['..#HHHhhihhhhhi#..','..#HHhhiihhhhii#..','..#Hhhi..ihhhii#..','..#hh......hhii#..','.##h........hi##..'[:18],'#G##..........##g#','#hi#..........#hi#','#hi#..........#hi#','#Hh#..........#Hh#','#hi#..........#hi#','#Hh.#........#.Hh#','#hi##........##hi#','.#i#..........#i#.','..#............#..'],_s[:3]+['..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii#.','..#h.hhhhhhhhhii#.','..#...hhhhhhhhii#.','..#....hhhhhhhii#.','..#.....#GGg#hii#.','..#.....#Hhi#ii#..','..#.....#hhi#i#...','..#.....#Hhi##_...','.#......#hhi#.....','..#.....#Hhi#.....','...##...#hhi#.....','.........#i#......','..........#.......'],_v[:3]+['..#HHHhhiihhhhi#..','..#HHhhhiihhhii#..','..#Hhhhhiihhhii#..','..#hhhhhiihhhii#..','.##hhhhhiihhhii##.','#G##hhhhiihhii##g#','#hi#hhhhiihhii#hi#','#hi#.hhhiihhi.#hi#','#Hh#..........#Hh#','#hi#..........#hi#','#Hh.#........#.Hh#','#hi##........##hi#','.#i#..........#i#.','..#............#..']),
}
HAAR['dutt']=tuple([l.replace('.','_') if i<5+(l.count('#')<3) and i<6 else l for i,l in enumerate(z)] for z in HAAR['dutt'])
HUT={                                                           # Rueckgabe: Zeilen oberhalb des Kopfes, Ansichten
 'kapitaen':(1,(['....##########....','..##MMMMmmmmmn##..','.#MMMmmmmmmmmmnn#.','.#Mmmmmmmmmmmnnn#.','..#UUUuGYYguuvv#..','..#UUuuGYgguuvv#..','..#XXXXXXxxxxxx#..','...############...'],['....##########....','..##MMMMmmmmmn##..','.#MMMmmmmmmmmmnn#.','.#mmmmmmmmmmmnnn#.','..#GUUuuuuuuuvvv#.','..#YUuuuuuuuuvvv#.','###XXXx#uuuuvvvv#.','#XXXxxx##########.','.######...........'],['....##########....','..##MMMMmmmmmn##..','.#MMMmmmmmmmmmnn#.','.#Mmmmmmmmmmmnnn#.','..#UUUuuuuuuuvv#..','..#UUuuuuuuuuvv#..','...############...'])),
 'suedwester':(0,(['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','.##mmmmmmmmmmnn##.','#MMMMmmmmmmmmmnnn#','#mmnnnnnnnnnnnnnn#','.################.'],['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmmnn#.','.##mmmmmmmmmmmnn#.','#MMMMmmmmmmmmmnnn#','#mmnnnnnmmmmmmnnn#','.########mmmmmnnn#','.........#mmmnnnn#','..........##nnn##.'],['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','.##mmmmmmmmmmnn##.','#MMMMmmmmmmmmmnnn#','#mmmmmmmmmmmmnnnn#','.#mmmmmmmmmmmnnn#.','.#mmmmmmmmmmnnnn#.','..##mmmmmmnnnn##..','....##########....'])),
 'matrose':(1,(['.....########.....','...##MMMmmmmn##...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#UUUUUuuuuvvv#..','..#UUUuuuuuuvvv#..'],['.....########.....','...##MMMmmmmn##...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmmnn#.','..#UUUUuuuuuuvvv#.','..#UUuuuuuuuuvvv#.','.............#vv#.','..............#v#.'],['.....########.....','...##MMMmmmmn##...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#UUUUUuuuuvvv#..','..#UUUuuuuuuvvv#..','.....#uu##uv#.....','.....#u#..#v#.....'])),
 'bandana':(0,(['......######......','....##MMMmmm##....','...#MMMWmmmWmn#...','..#MMmmmmWmmmnn#..','..#MWmmWmmmmWnn#..','..#mmmmmmmWmmnnn#.','..#nnnnnnnnnnnn##.'],['......######......','....##MMMmmm##....','...#MMMWmmmWmn#...','..#MMmmmmWmmmnn#..','..#MWmmWmmmmWmnn#.','..#mmmmmmmWmmmnnn#','..#nnnnnnnnnnnnn#n','..............##mn','...............#n#','................#.'],['......######......','....##MMMmmm##....','...#MMMWmmmWmn#...','..#MMmmmmWmmmnn#..','..#MWmmWmmmmWnn#..','..#mmmmmmmWmmnn#..','..#nnnnnnnnnnnn#..','....##mn##mn##....','...#mmn#.#mmn#....','....###...###.....'])),
 'wollmuetze':(0,(['......######......','....##MMMmmm##....','...#MmMmmmnmnn#...','..#MmMmMmmnmnmn#..','..#MmMmMmmnmnmn#..','.#UUuUUuUUuUUuvv#.','.#Uuuuuuuuuuuuvv#.','..##############..'],['......######......','....##MMMmmm##....','...#MmMmmmnmnn#...','..#MmMmMmmnmnmn#..','..#MmMmMmmnmnmnn#.','.#UUuUUuUUuUUuvvv#','.#Uuuuuuuuuuuuvvv#','..##############..'],['......######......','....##MMMmmm##....','...#MmMmmmnmnn#...','..#MmMmMmmnmnmn#..','..#MmMmMmmnmnmn#..','.#UUuUUuUUuUUuvv#.','.#Uuuuuuuuuuuuvv#.','..##############..'])),
 'taucherhelm':(2,(['.......####.......','.....##GGgg##.....','...##GGGGgggy##...','..#GGGGGggggggy#..','..#GGYYYYYYYyyg#..','.#GGY########yyg#.','.#GGY#......#yyg#.','.#GG#........#yg#.','.#YY#........#yy#.','.#GG#........#yg#.','.#GG#........#yg#.','.#Gg#........#yg#.','.#gGY#......#yyy#.','..#gGY######yyy#..','..#ggGYYYYyyyyy#..','...############...'],['.......####.......','.....##GGgg##.....','...##GGGGgggy##...','..#GGGGGggggggy#..','..#YYYYggggggggy#.','.#Y####ygggggggy#.','.#Y#...#yggggggy#.','.##.....#ygYYggy#.','.##.....#yY##Yyy#.','.##.....#yY##Yyy#.','.##.....#ygYYyyy#.','.##.....#yggggyy#.','.#Y#...#ygggyyy#..','..#YY##ygggyyy#...'.ljust(18,'.')[:18],'...#YYYyyyyyyy#...','....###########...'],['.......####.......','.....##GGgg##.....','...##GGGGgggy##...','..#GGGGGggggggy#..','..#GGGGggggggyy#..','.#GGGGggggggggyy#.','.#GGggggggggggyy#.','.#GGggg####gggyy#.','.#GGgg#YYyy#ggyy#.','.#GGgg#Yyyy#ggyy#.','.#Gggg#yyyy#ggyy#.','.#Gggg#yyyy#gyyy#.','.#ggggg####ggyyy#.','..#gggggggggyyy#..','..#gGYYYYyyyyyy#..','...############...'])),
 'brille_stirn':(-4,(['..##XXXXxxxxxx##..','.#XBBBBXxBBBBxxx#.','.#XBbbbXxBbbbxxx#.','..#XXXXx#XXXXxx#..'],['.##XXXXxxxxxxxx#..','#XBBBxxxxxxxxxxx#.','#XBbbxxxxxxxxxxx#.','.#XXXx##########..'],['..#XXXXxxxxxxxx#..','..#XXXxxxxxxxxx#..','..#xxxxxxxxxxxx#..'])),
 'dreispitz':(3,(['.......####.......','.....##MMmm##.....','....#MMMmmmmn#....','##..#MMmmmmnn#..##','#Y##YYmmmmmmYY##Y#','#MYYMMYYYYYYnnYYn#','#MMMMMMMmmmnnnnnn#','.##MMMmmmmmmnnn##.','...############...'],['.......####.......','.....##MMmm##.....','....#MMMmmmmn#....','...#MMMmmmmmnn#.##','.##YYMmmmmmmmY##Y#','#YMMMYYYYmmmYYnYn#','#MMMMMMmmYYYYnnnn#','.##mmmmmmmmnnnn##.','...############...'],['.......####.......','.....##MMmm##.....','....#MMMmmmmn#....','##..#MMmmmmnn#..##','#Y##MMmmmmmmnn##Y#','#MYYYMmmmmmmnYYYn#','#MMMMYYYYYYYYnnnn#','.##MMMmmmmmmnnn##.','...############...'])),
 'kapuze':(0,(['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','.#MMmnnnnnnmmmnn#.','.#Mmn......nmmnn#.','.#Mm........mmnn#.','.#Mm........mmnn#.','.#mm........mmnn#.','.#mm........mmnn#.','.#mm........mnnn#.','.#mmn......nmnnn#.','..#mmn....nmnnn#..','...##mmmmmmnn##...'],['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#mnnmmmmmmmmnn#.','..#...nmmmmmmmnn#.','..#....nmmmmmmnn#.','..#.....mmmmmmnn#.','..#.....mmmmmmnn#.','..#.....mmmmmnnn#.','..#.....mmmmmnnn#.','..#.....mmmmnnn#..','.#......mmmnnn#...','..#....nmmnnn#....'.ljust(18,'.')[:18],'...##mmmnn###.....'],['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','.#MMmmmmmmmmmmnn#.','.#Mmmmmnmmnmmmnn#.','.#Mmmmmnmmnmmmnn#.','.#Mmmmmnmmnmmmnn#.','.#mmmmnmmmmnmmnn#.','.#mmmmnmmmmnmnnn#.','.#mmmmnmmmmnmnnn#.','.#mmmnmmmmmnnnnn#.','..#mmnmmmmnnnnn#..','...##mmmmnnnn##...'])),
 'kopftuch':(0,(['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#mmm.hhhh.mnn#..','..#mn........mn#..','..#mn........mn#..','..#mn........mn#..','..#mn........mn#..','..#mmn......nmn#..','...#mn......mn#...','....#mnnnnnmn#....','.....##mmnn##.....'],['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmmnn#.','..#hmmmmmmmmmmnn#.','..#..hmmmmmmmmnn#.','..#....mmmmmmmnn#.','..#.....mmmmmmnn#.','..#.....mmmmmnn#..','..#.....mmmmnn#_..','..#.....mmmnnn#_..','.#.....mmmmnn#....','..#....mmmnn#.....','...##mmnnn##......'],['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#mmmmmmmmmmnn#..','..#mmmmmmmmmmnn#..','..#mmmnmmmmnmnn#..','..#mmmnmmmmnmnn#..','..#mmnmmmmmmnnn#..','..#mmnmmmmmnnnn#..','...#mmmmmmnnnn#...','....##mmmnnn##....','......#mmn#.......','.......###........'])),
 'strohhut':(1,(['.....########.....','....#MMMmmmmn#....','...#MMMmmmmmnn#...','...#MmMmmmnmnn#...','...#UUUUuuuuvv#...','.##MMUuuuuuuvnn##.','#MMMmmMmmmmmmmnnn#','#mmnmmnmmnmmnmnnn#','.################.'],['.....########.....','....#MMMmmmmn#....','...#MMMmmmmmnn#...','...#MmMmmmnmnn#...','...#UUUUuuuuvv#...','.##MMUuuuuuuvnn##.','#MMMmmMmmmmmmmnnn#','#mmnmmnmmnmmnmnnn#','.################.'],['.....########.....','....#MMMmmmmn#....','...#MMMmmmmmnn#...','...#MmMmmmnmnn#...','...#UUUUuuuuvv#...','.##MMUuuuuuuvnn##.','#MMMmmMmmmmmmmnnn#','#mmnmmnmmnmmnmnnn#','.################.'])),
}
_g=lambda *z: [list(z)]*3                                        # Hut, der von allen Seiten gleich aussieht
HUT['fellhut']=(3,_g('........##........','.......#GG#.......','......##MM##......','.....#MMmmnn#.....','....#MMMmmmnn#....','...#MMMmmmmnnn#...','.##VVvVVvVVvVvx##.','#VvVVvVVvVVvVvvxx#','#vvVvvVvvVvvVvxxx#','.################.'))
HUT['reiterhut']=(2,_g('.....########.....','....#MMMmmmmn#....','....#MMmmmmnn#....','....#MMmmmmnn#....','....#UUUuuuvv#....','##..#UUUuuuvv#..##','#M##MMmmmmmmnn##n#','#MMMMmmmmmmmmnnnn#','.##mmmmmmmmmnnn##.','...############...'))
HUT['spitzmuetze']=(5,_g('.........##.......','........#Mn#......','.......#MMn#......','.......#Mmn#......','......#MMmmn#.....','.....#MMMmmnn#....','....#MMMmmmmnn#...','...#MMMmmmmmmnn#..','..#UUUuUUuUUuvv#..'.replace('uvv#..','uuvv#..')[:18],'..#uuuuuuuuuuvv#..','..##############..'))
HUT['turban']=(1,([ '.....########.....','...##MMMmmMmm##...','..#MMmmMMMmmnMn#..','.#MmmMMmmmMMnnnn#.','.#mMMmmmGGmmMMnn#.','.#MmmmmGYYGmmmMn#.','..#mMMMmGGmMMnn#..','...############...'],['.....########.....','...##MMMmmMmm##...','..#MMmmMMMmmnMn#..','.#MmmMMmmmMMnnnn#.','.#GMmmmMMmmmMMnn#.','.#YmmMMmmmMMmmMn#.','..#MMmmmMMMnnnnn##','...###########nMn#','..............#nn#','...............##.'],['.....########.....','...##MMMmmMmm##...','..#MMmmMMMmmnMn#..','.#MmmMMmmmMMnnnn#.','.#mMMmmmMMmmMMnn#.','.#MmmMMmmmMMmmMn#.','..#mMMMmmmmMMnn#..','...####MMnn####...','......#Mmmn#......','......#mmnn#......','.......####.......']))
HUT['stirnband']=(-4,(['..#MMMMmmmmmnnn#..','..#mmmmmmmmnnnn#..'],['..#MMMMmmmmmnnnn#.','..#mmmmmmmmmnnnn##','...............#mn','................#n'],['..#MMMMmmmmmnnn#..','..#mmmmmmmmnnnn#..','.......#mn#.......','......#mm#nn#.....','.......##.##......']))
HUT['hexenhut']=(9,_g('..........##......','.........#Mn#.....','........#Mmn#.....','.......#MMmn#.....','.......#Mmmnn#....','......#MMmmnn#....','......#Mmmmnn#....','.....#MMmmmmnn#...','.....#GGGYGGgg#...','..###MMMmmmmnnn##.','##MMmmmmmmmmmmnnn#','#Mmmmmmmmmmmmmmnn#','.##nnnnnnnnnnnn##.'))
HUT['grubenhelm']=(1,([ '......######......','....##MMMmmm##....','...#MMM#YY#mnn#...','..#MMMm#YY#mmnn#..','..#MMmmm##mmmnn#..','.#UUUUUUuuuuuvvv#.','.################.'],['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','.##YMMmmmmmmmnn#..','.#YYMmmmmmmmmnnn#.','.##UUUUUuuuuuvvv#.','.################.'],['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','.#UUUUUUuuuuuvvv#.','.################.']))
HUT['helmbusch']=(4,([ '.......####.......','......#ZZzz#......','......#ZZzz#......','.......#Zz#.......','......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#UUUUuUuuuuvv#..','..#MM##MmmM##nn#..','..#Mm#......#nn#..','..#Mm#......#nn#..','..#mm........nn#..','..#mn........nn#..'],['......#######.....','....##ZZZZzzz##...','...#ZZZzzzzzzzz#..','...###Zzzz###zz#..','......######.#z#..','....##MMMmmm###...','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmmnn#.','..#UUUuuUuuuuuvv#.','..##.#mmmmmmmmnn#.','..#...#mmmmmmmnn#.','..#....#mmmmmmnn#.','..#....#mmmmmnn#..','..#....#mmmmnn#...'],['.......####.......','......#ZZzz#......','......#ZZzz#......','......#ZZzz#......','......#ZZzz#......','....##M#Zz#m##....','...#MMM#Zz#mnn#...','..#MMMm#Zz#mmnn#..','..#MMmm#Zz#mmnn#..','..#UUUU#Zz#uuvv#..','..#MMmmm##mmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmnnn#..','..#mmmmmmmmmnnn#..','..#nmmmmmmmnnnn#..']))
BART={
 'voll':(9,(['..#h..........i#..','..#h..........i#..','..#hh........hi#..','..#hhh.hhhh.hhi#..','...#hhhh..hhhi#...','....#hhhhhhii#....','.....##hhii##.....'],['','','..#......hhh.._...','.#.....hhhhi......','..#hhh..hhi##.....','..#hhhhhhii#......','...##hhii##.......'],[])),
 'schnauzer':(12,(['..#...HHHhhh...#..','...#.HH....hh.#...'],['.#..hh......_.....','..#hh.............'],[])),
 'spitz':(12,(['..#....hhhh....#..','...#..h....h..#...','....##.hhhi.##....','.......#hi#.......','........##........'],['.#.hh.............','..#h..............','..#hhh............','...##.............'],[])),
 'rausche':(9,(['..#h..........i#..','..#h..........i#..','..#hh........hi#..','..#hhhHHhhhhhhi#..','..#hhhh....hhhi#..','..#Hhhhhhhhhhii#..','..#hHhhhhhhhiii#..','...#hhHhhhhiii#...','....#hhhhhii#.....'.ljust(18,'.')[:18],'.....##hii##......','.......###........'],['','','..#......hhh.._...','.#..HHhhhhhi......','.#HHh...hhi##.....','.#HhhhhhhhiI#.....'.replace('I','i'),'.#hhhhhhhii#......','.#hhhhhhii#.......','..#hhhhii#........','...#hhi#..........','....###...........'],[])),
 'stoppel':(12,(['..#t..........t#..','...#t.t....t.t#...','....##t.t.t.##....'],['.#..t.t.t.........','..#t...t..........','...##t.t..........'],[])),
}
EXTRA={
 'brille':(10,(['..#.oooo.oooo..#..','..#.oweoooweo..#..','..#.oooo.oooo..#..'],['..#ooo............','..#weoooo.........','.#sooo............'],[])),
 'augenklappe':(7,(['..#oo..........#..','..#..oo........#..','..#....oooooo..#..','..#.......oooo.#..','..#........ooo.#..'],['..#.......ooo..#..','..#....ooo........','..#.ooo...........','..#ooo............','..#ooo............'],['','','..#oo..........#..','..#..oooo......#..','..#......oooo..#..','..#..........oo#..'])),
 'narbe':(9,(['..#........r...#..','..#.........r..#..','..#........r...#..'.replace('r','.'),'..#.........r..#..'],['..#.r.............','..#...............','..#...............','.#...r............'],[])),
}
# ============================ neue Koerper ============================
def streifen(z,je=2):
    """Ringelhemd: jede zweite Zeile der Jacke wird hell"""
    return [''.join({'J':'W','j':'W','k':'w'}.get(c,c) if (y//1)%je==1 else c for c in l) for y,l in enumerate(z)]
OB['streifen'],OS['streifen'],OR['streifen']=streifen(OB['jacke']),streifen(OS['jacke']),streifen(OR['jacke'])
GA['kapitaen']=['....##WWccWW##....'.replace('c','C'),'...#YJJCWWCjjy#...','..#YYJjjWCjjkyy#..','..#Jj#jYjjYj#kk#..','..#Jj#jjjjjk#kk#..','..#Yy#jYjjYk#yy#..','..#Ss#jjjjjk#st#..','...##GGGYYggg##...','...#JJjjjjjjkk#...','...#JjjjPpjjkk#...','....###Pq##pq#....'.replace('###Pq##pq#','#PPp##pqq#'),'....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GS['kapitaen']=['.....##CCcc##.....','....#JCJjjykk#....','....#JYYyjjjkk#...','....#Jj#JJj#kk#...','....#Yj#Jjj#kk#...','....#jj#YYy#kk#...','....#Jj#SSs#kk#...','....#GGGGGgggg#...','....#Jjjjjjjkk#...','....#jjjjjjkkkk#..','.....##PPpq##.....','......#FFff#......','....##FFfff#......','....########......']
GR['kapitaen']=['....##JJJjjk##....','...#YJJjjjjjky#...','..#YYjjjjjjjkyy#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Yy#jjjjjk#yy#..','..#Ss#jjjjjk#st#..','...##GGGGGggg##...','...#JJjjkjjjkk#...','...#Jjjjkjjjkk#...','....#PPp##pqq#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GA['oelzeug']=['....##JJCCjk##....','...#JJJjCcjjkk#...','..#JJjjjCjjjjkk#..','..#Jj#jjCjjj#kk#..','..#Jj#jjYjjk#kk#..','..#Jj#jjCjjk#kk#..','..#Ss#jjYjjk#st#..','...#JJjjCjjjkk#...','...#JjjjYjjjkk#...','..#JJjjjCjjjjkk#..','..#JjkkkCkkkkkk#..','...##FFf##FFf##...','...#FFff##FFff#...','...#####..#####...']
GS['oelzeug']=['.....##CCjk##.....','....#JCjjjjkk#....','....#JCjjjjjkk#...','....#Jj#JJj#kk#...','....#Yj#Jjj#kk#...','....#Cj#Jjj#kk#...','....#Cj#SSs#kk#...','....#Yjjjjjjkk#...','....#Cjjjjjjkkk#..','...#JYjjjjjjkkk#..','...#kkkkkkkkkkk#..','.....##FFff##.....','....#FFfff#.......','....#######.......']
GR['oelzeug']=['....##JJJjjk##....','...#JJJjjjjjkk#...','..#JJjjjjjjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Jj#jjjjjk#kk#..','..#Ss#jjjjjk#st#..','...#JJjjjjjjkk#...','...#Jjjjkjjjkk#...','..#JJjjjkjjjjkk#..','..#Jjkkkkkkkkkk#..','...##FFf##FFf##...','...#FFff##FFff#...','...#####..#####...']
GA['taucher']=['...##GGYYYYgg##...','..#JJ#GYYyyg#kk#..','.#JJjj######jjkk#.','.#Jj#jjjjjjjk#kk#.','.#Jj#jjGYYgjk#kk#.','.#YY#jjGYygjk#yy#.','.#XX#jjjjjjjk#Xx#.','..##DDDGGGddddd##.','...#JJjjjjjjkk#...','...#Jjj#..#jkk#...'.replace('..','jk'),'...#Jjk####jkk#...','...#GGg#..#GGg#...'.replace('#..#','####'),'..#GGgg#..#GGgg#..','..######..######..']
GS['taucher']=['....##GYYyg##.....','...#JJ####jjk#....','...#JJjjjjjjkk#...','...#Jj#JJj#jkk#...','...#Jj#Jjj#jkk#...','...#jj#YYy#jkk#...','...#jj#XXx#jkk#...','...#DDDDDddddd#...','....#JJjjjjkk#....','....#Jjjjjkk#.....','.....#JJjjk#......','.....#GGgg#.......','...##GGggg#.......','...########.......']
GR['taucher']=['...##GGYYYYgg##...','..#JJ######jjkk#..','.#JJjjXXXXXjjjkk#.'.replace('XXXXX','GGGGg'),'.#Jj#jGYYYyg#kkk#.','.#Jj#jGYYyyg#kkk#.','.#YY#jGGGggg#yyy#.','.#XX#jj#DD#k#Xxx#.','..##DDD#DD#ddd##..','...#JJj#DD#jkk#...','...#Jjk####jkk#...','...#Jjk#..#jkk#...'.replace('#..#','####'),'...#GGg####GGg#...','..#GGgg#..#GGgg#..','..######..######..']
import leute as _L,seiten as _S
for k,z in {**_L.BW}.items(): W.setdefault(k,z)
W.update({
 'pfeife':['...#.','...D#','.##D#','#DD#.','#dD#.','.##..'],
 'seil':['.##.........','#XX#........','#XXx#.......','.#XXx#......','..#XXx#.....','...#XXx#....','....#XXx#...','.....#XXx#..','......#XXx#.','.......#Xx#.','........##..'],
 'eimer':['...##...','.##BB#..','#BB#BB#.','########','#LLLLll#','#LLLLll#','.#LLll#.','.#LLll#.','..####..'],
 'dreizack':['.#..#..#.','#W##W##W#','#W##W##W#','#W##W##w#','#WWWWWww#','.###W###.']+['...#D#...']*20+['...#d#...','....#....'],
 'flagge':['.######..','#RRRRY##.','#RRRYY#D#','#RRYYY#D#','#RYYYY#D#','.######D#']+['......#D#']*4+['......#d#','.......#.'],
 'ruder':['..##..','.#DD#.','#DDDd#','#DDDd#','#DDDd#','#DDDd#','#DDDd#','.#Dd#.']+['..#D#.']*17+['..#d#.','...#..'],
 'saebel':['.##.....','#YY#....','#Y#y#...','.##Ww#..','..#WWw#.','...#Ww#.','...#WWw#','....#Ww#','....#Ww#','.....##.'],
 'sanduhr':['.#####.','#YYYyy#','.#Xx#..'.replace('#..','##.')[:7],'.#XX#..','..##...','.#..#..','.#XX#..','#YYYyy#','.#####.'],
 'netz_um':['.##########.','#X.X.X.X.X.#','#.X.X.X.X.X#','.#X.X.X.X.#.','..#X.X.X.X#.','..#O##X.X#..','...#.#O##O#.','......#..#..'],
 'fischkorb':['..##...##.','.#BB#.#BB#','.#BbB#Bb#.','##########','#GGgGGgGg#','#GgGgGgGg#','#gGgGgGgg#','.########.'],
 'harpune':['..#..','.#W#.','#WWw#','#WWw#','.#W#.']+['.#D#.']*20+['.#d#.','..#..'],
 'schnorchel':['##..','#O#.','#O#.','#O#.','#O#.','#O#.','.#O#','..##'],
 'moewe':['...ww....','.OwWw....','...www...','...wxxx..','...wxxx##','....www#.','....O.O..'],
 'beutel':['..##...','.#GG#..','#X.X.X#','#.O.w.#','#X.X.X#','#w.X.O#','.#.X.#.','..###..'],
 'feder_hut':['..##..','.#ww#.','#wwW#.','#wW#..','#ww#..','.#w#..','..#...'],
 'umhang':['..####......####..','.#ZZZz#....#zzQQ#.','#ZZZZz#....#zzzQQ#','#ZZZz#......#zzQQ#','#ZZZz#......#zzQQ#','#ZZz#........#zQQ#','#ZZz#........#zQQ#','#ZZz#........#zQQ#','#ZZz#........#zQQ#','#ZZz#........#zQQ#','.#ZZz#......#zQQ#.','.#ZZZz######zzQQ#.','..##############..'],
 'umhang_s':['......###...','.....#zzQ#..','.....#zzQQ#.','......#zQQ#.','......#zzQQ#','......#zzQQ#','......#zzQQ#','......#zzzQ#','......#zzzQ#','......#zzzQ#','......#zzzQ#','.....#zzzQ#.','.....#####..'],
 'umhang_r':['....########....','..##ZZZzzzQQ##..','.#ZZZzzzzzzQQQ#.','.#ZZzzzzzzzzQQ#.','#ZZZzzzZzzzzQQQ#','#ZZzzzZzzzzQzQQ#','#ZZzzzZzzzzQzQQ#','#ZZzzZzzzzzQzQQ#','#ZZzzZzzzzzzQQQ#','#ZZzzZzzzzzzQQQ#','#GGGGGGGGGgggggg'[:15]+'#','.##############.'],
})
GA['deel']=['....##JJYYkk##....','...#JJJjjYYjkk#...','..#JJjjjjjYYjkk#..','..#Jj#jjjjjY#kk#..','..#Jj#jjjjkY#kk#..','..#YY#jjjjkY#yy#..','..#Ss#GGGggg#st#..','...##GGGGgggg##...','...#JJjjjjYjkk#...','...#JJjjjjYjkk#...','..#JJjjjjjYjjkk#..','..#YYYYYYYyyyyy#..','...###FFffFF###...','.....########.....']
GS['deel']=['.....##JJjk##.....','....#JYjjjjkk#....','....#YJjjjjjkk#...','....#Jj#JJj#kk#...','....#Jj#Jjj#kk#...','....#jj#YYy#kk#...','....#GG#SSs#gg#...','....#GGGGGgggg#...','....#JYjjjjjkk#...','....#JYjjjjjkkk#..','...#JJYjjjjjkkk#..','...#YYYYYYyyyyy#..','....###FFfff###...','......######......']
GR['deel']=['....##JJJjjk##....','...#JJJjjjjjkk#...','..#JJjjjjjjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#YY#jjjjjk#yy#..','..#Ss#GGGggg#st#..','...##GGGGgggg##...','...#JJjjkjjjkk#...','...#JJjjkjjjkk#...','..#JJjjjkjjjjkk#..','..#YYYYYYYyyyyy#..','...###FFffFF###...','.....########.....']
GA['waechter']=['...##GGGGGGgg##...','..#JJGGYYYYggkk#..','.#JJJjGGGGGgjkkk#.','.#JJjj#JJkk#jjkk#.','.#JJj#LLllll#jkk#.','.#JJj#LYYYYl#jkk#.','.#JJj#LYeeYl#jkk#.','.#JJj#LYYYYl#jkk#.','.#JJj#LLllll#jkk#.','.#JJj#GGGggg#jkk#.','.#JJj#LLllll#jkk#.','.#GGg#LLllll#ggg#.','..####FFffFF####..','.....########.....']
GS['waechter']=['....##GGGGgg##....','....#GGYYggjkk#...','...#JJGGGgjjkkk#..','...#JJJjjjjjkkk#..','...#JJjjjjjjjkk#..','...#JJjjjjjjjkk#..','..#SSjjjjjjjjkkk#.','..#stJjjjjjjjkkk#.','...#JJjjjjjjjkkk#.','...#JJjjjjjjjkkk#.','...#JJjjjjjjjkkk#.','...#GGGGGGgggggg#.','....##FFfff#####..','.....#######......']
GR['waechter']=['...##GGGGGGgg##...','..#JJJJjjjjjkkk#..','.#JJJjjjjjjjjkkk#.','.#JJjjjGGGgjjjkk#.','.#JJjjGjjjjgjjkk#.','.#JJjGjYYYyjgjkk#.','.#JJjGjYeeyjgjkk#.','.#JJjGjYYYyjgjkk#.','.#JJjjGjjjjgjjkk#.','.#JJjjjGGGgjjjkk#.','.#JJjjjjjjjjjkkk#.','.#GGGGGGGggggggg#.','..####FFffFF####..','.....########.....']
OB['lamellen']=['....##MMmmnn##....','...#MMGgGgGgnn#...','..#MMmGgGgGgmnn#..','..#Jj#GgGgGg#kk#..','..#Jj#GgGgGg#kk#..','..#Ss#GgGgGg#st#..','...##DDDDdddd##...']; OR['lamellen']=OB['lamellen']
OS['lamellen']=['.....##MMmn##.....','....#MMGgGgnn#....','....#MmGgGgmnn#...','....#Jj#GgG#kk#...','....#Jj#GgG#kk#...','....#jj#SSs#kk#...','.....#DDDddd##....']
GA['geist']=GA['robe'][:10]+['..#Jjjjkjjjjjkk#..','..#JjkjjJjjkjjk#..','...#j##jj##jk#k#..','....#..##..##.#...']; GR['geist']=GR['robe'][:10]+['..#Jjjjkjjjjjkk#..','..#JjkjjJjjkjjk#..','...#j##jj##jk#k#..','....#..##..##.#...']; GS['geist']=GS['robe'][:10]+['...#Jjjjkjjjkkk#..','...#jJjkjjkjjkk#..','....#j#jj#jk#k#...','.....#.##.##.#....']
def besternt(z): return [''.join('Y' if c in 'Jjk' and (x*5+y*7)%13==0 else c for x,c in enumerate(l)) for y,l in enumerate(z)]
GA['sterne'],GS['sterne'],GR['sterne']=besternt(GA['robe']),besternt(GS['robe']),besternt(GR['robe'])
W.update({
 'spitzhacke':['...####....','.##WWWw##..','#WWw##www#.','#w##Dd##w#.','.#.#Dd#.#..','...#Dd#....']+['...#Dd#....']*9+['....##.....'],
 'zange':['.#...#.','#w#.#w#','#Ww#Ww#','.#WWw#.','..#w#..','.#WWw#.','#Ww#Ww#','#W#.#W#','#W#.#W#','.#...#.'],
 'tablett':['..##...##..','.#YY#.#YY#.','.#Yy#.#Yy#.','###########','#DDDDDDddd#','.#########.'],
 'brief':['#########','#wWWWWWw#','#WwWWWwW#','#WWwWwWW#','#WWWRWWW#','#WWWWWWW#','#########'],
 'flamme':['...#...','..#R#..','.##R#..','.#RRR#.','#RrYrR#','#RYYYR#','#RYWYR#','.#rWr#.','..###..'],
 'kanne':['....##....','.##GGgg##.','#GG####gg#','.#GGgggg##','##GGgggg#g','#GGgggggg#','.#Ggggg##.','..#ggg#...','...###....'],
 'kelle':['..##..','.#WW#.','#WZZw#','#WZZw#','.#ww#.']+['..#D#.']*14+['...#..'],
 'schaufel':['.###..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','.#D#..','#WWw#.','#WWw#.','#WWw#.','.#w#..','..#...'],
 'kugel':['..####..','.#BBBb#.','#BWBbbb#','#BBbbYb#','#Bbbybb#','.#bbbb#.','.######.','#GGGGgg#','########'],
 'glas':['.####.','.#DD#.','#BYYB#','#YWWY#','#YWWY#','#BYYB#','.####.'],
 'spiegel':['..####..','.#GGGg#.','#GWWBBg#','#GWBBbg#','#GBBbbg#','#GBbbWg#','.#GGgg#.','..#Dd#..','..#Dd#..','..#Dd#..','...##...'],
 'lanze':['...#......','..#W#.....','..#W#.....','.#WWw#....','..#W#.....','..#D####..','..#DRRRR#.','..#DRRr##.','..#DRRRR#.','..#D####..']+['..#D#.....']*18+['...#......'],
 'hirtenstab':['..###..','.#DDd#.','#Dd#Dd#','#d#.#D#','.#..#D#']+['....#D#']*20+['....#d#','.....#.'],
 'falke':['...###.....','..#BBb#....','.O#oBb#....','..#BBBb##..','..#WBBBbb#.','..#wWBBBbb#','...#WwBBbb#','....#wBBb#.','....#O#Ob#.','.......#b#.','........#..'],
 'lasso':['..####..','.#XXXx#.','#Xx##Xx#','#X#..#x#','#X#..#x#','#Xx##Xx#','.#Xxxx#.','..####..'],
 'stern_stab':['...#...','..#Y#..','##YYY##','#YYYYY#','.#YYY#.','.#Y#Y#.','..#D#..']+['..#D#..']*18+['..#d#..','...#...'],
 'feder_hoch':['.##..','#RW#.','#RW#.','#RWw#','.#Ww#','.#Ww#','..#w#','..#D#'],
 'krug':['.####..','#CCcc#.','.#Cc##.','#CCcc##','#CUUcc#','#CCccc#','.#ccc#.','..###..'],
 'haar_wind':['..####........','.#HHhh##......','#HHhhhhh###...','#HhhhhhhhhH##.','#hhhhihhhhhhh#','#hhhiihhhiih#.','#hhhhh##hhhh#.','#hhiih#.##hhi#','#hhhhh#...###.','.#hiih#.......','.#hhhhi#......','..##hhi#......','....###.......'],
})
# ---------- Felsenpass: Winterparka, Steinpanzer, Pelzkapuze, Kletterzeug
GA['parka']=['...##VVvvvvxx##...','..#JVVVvvvvvxkk#..','..#JJjVVvvxjjkk#..','..#Jj#jjYYjj#kk#..','..#Jj#jjjkjj#kk#..','..#Vv#jjYYjj#vx#..','..#Gg#jjjkjk#gg#..','...##jjjYYjjk##...','...#JJjjjkjjkk#...','..#VVVvvvvvvvxx#..','..#Vvvvvvvvvvvx#..','...##PPp##pqq##...','...#FFff##FFff#...','...#####..#####...']
GS['parka']=['....##VVvvxx##....','...#VVVvvvvxkk#...','...#JVvvvjjjkk#...','...#Jj#JJj#jkk#...','...#YY#Jjj#jkk#...','...#Jj#VVv#jkk#...','...#YY#GGg#jkk#...','...#Jjjjjjjjkk#...','...#YYjjjjjkkk#...','..#VVvvvvvvvxx#...','..#Vvvvvvvvvvx#...','....##PPpq##......','....#FFfff#.......','....#######.......']
GR['parka']=['...##VVvvvvxx##...','..#JVVVvvvvvxkk#..','..#JJjjjjjjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Vv#jjjjjk#vx#..','..#Gg#jjjjjk#gg#..','...##jjjkjjjk##...','...#JJjjkjjjkk#...','..#VVVvvvvvvvxx#..','..#Vvvvvvvvvvvx#..','...##PPp##pqq##...','...#FFff##FFff#...','...#####..#####...']
GA['granit']=['..##MMMm##nnnn##..','.#MMMmm#YY#mmnnn#.','.#MMmmn#YY#mmnnn#.','.#mmnn#JJjk#nnnn#.','..####JJjjkk####..','..#Ss#JJjjkk#st#..','..#SS#GGYYgg#st#..','...##GGGYYggg##...','...#JJjj##jjkk#...','...#JJjk##jjkk#...','...#PPpp##ppqq#...','...#FFff##FFff#...','..#FFFff##FFfff#..','..######..######..']
GS['granit']=['....##MMmmn##.....','...#MMMmmmnnn#....','...#MMmmmmnnn#....','...#mmmmnnnnn#....','....#Ss####kk#....','....#Ss#JJjkk#....','....#SSsGGggg#....','....#GYYGgggg#....','....#JJjjjkkk#....','....#JJjjjkkk#....','.....#PPppqq#.....','.....#FFfff#......','....#FFFfff#......','....########......']
GR['granit']=['..##MMMm##nnnn##..','.#MMMmm####mmnnn#.','.#MMmmn#jk#mmnnn#.','.#mmnn#JJjk#nnnn#.','..####JJjjkk####..','..#Ss#JJjjkk#st#..','..#SS#GGGggg#st#..','...##GGGGgggg##...','...#JJjj##jjkk#...','...#JJjk##jjkk#...','...#PPpp##ppqq#...','...#FFff##FFff#...','..#FFFff##FFfff#..','..######..######..']
HUT['pelzkapuze']=(0,(['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MVVVVvvvvvxn#..','.#MVVvvvvvvvvvxn#.','.#MVv......vvxnn#.']+['.#MV........vxnn#.']*5+['.#MVv......vvxnn#.','..#MVv....vvxnn#..','...##VVvvvvxx##...'],
 ['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#VVmmmmmmmmnn#..','..#VVvmmmmmmmmnn#.','..#...VvmmmmmmnnX.'.replace('X','#'),'..#....Vvmmmmmnn#.']+['..#.....Vvmmmmnn#.']*3+['..#.....Vvmmmnnn#.','..#.....Vvmmnnn#..','.#......VvmmnnX...'.replace('X','#'),'..#....vvmnnnn#...'.replace('nnnn#...','nnn#....'),'...##vvmnn###.....'],HUT['kapuze'][1][2]))
EXTRA['schneebrille']=(9,(['..#XXXXXXxxxxxx#..','..#XBWBBbXBWBbx#..','..#XBBBbbXBBbbx#..','..#XXXXXXxxxxxx#..'],['..#XXXXxxxxxxxxx#.','..#BWBXxxxxxxxxx#.','.#XBBbX...........','..#XXXX...........'],['','..#XXXXxxxxxxxx#..','..#Xxxxxxxxxxxx#..']))
W.update({
 'rucksack_r':['..########..','.#XXXXXXxx#.','.#XWWXXWWx#.','..########..','.#ZZZZZZzz#.','#ZZZzzzzzzz#','#ZZz####zzz#','#ZZz#YY#zzz#','#ZZz####zzz#','#ZZzzzzzzzz#','.#Zzzzzzzz#.','..########..'],
 'rucksack_s':['.######.','#XXXxxx#','#WXXWxx#','.######.','#ZZzzz#.','#ZZzzzz#','#Zz##zz#','#Zz#Y#z#','#Zz##zz#','#Zzzzzz#','#Zzzzz#.','.#####..'],
 'eispickel':['..#####..','.#WWWw##.','#W##D#ww#','.#.#D##..']+['...#D#...']*9+['...#w#...','....#....'],
 'lupe':['..####..','.#GBBg#.','#GBWBBg#','#GBBBbg#','#GBBbbg#','.#Gbbg#.','..####..','...#D#..','...#D#..','....#...'],
 'brocken':['..####..','.#WW##..','#WWwx#..','#WwwX#..'.replace('X','x'),'#wwwxx#.','#wxxxxx#','.######.'],
 'fackel':['...#...','..#R#..','.##R#..','#RRYRR#','#RYWYR#','.#YWY#.','.#####.','..#G#..']+['..#D#..']*9+['...#...'],
 'steinhammer':['.########.','#WWWYwwww#','#WwwYwwvv#','#WwwYwwvv#','#WwwYwwvv#','#wwwYwvvv#','.########.']+['...#Dd#...']*15+['...####...'],
 'seil_um':['..#####...','.#XXxXX#..','#XX###XX#.','#Xx#.#XX#.','#XX#.#xX#.','#xX###XX#.','.#XXxXX#..','..#####...'],
})
# ---------- Liga: Kampfanzug mit verschraenkten Armen, Frack mit ausgebreiteten Armen, Zylinder, Lorbeerkranz
OB['gi']=['....##JJCCkk##....','...#JJjCssCjkk#...','..#JJjjjCCjjjkk#..','..#JJSSJJjjssjk#..','..#JjJJJjjjjjjk#..','...#jjjjjjjjkk#...','...##DDDDDddd##...']
OS['gi']=['.....##JJjk##.....','....#JCJjjjkk#....','....#JJCjjjkk#....','....#SSJJjjkk#....','....#ssJjjjkk#....','....#jjjjjjkk#....','.....#DDDddd#.....']; OR['gi']=OR['jacke'][:6]+['...##DDDDDddd##...']
GA['show']=['....##CCCccc##....','....#YJJCCjjY#....','....#JJJCcjjk#....','....#JJGYYGjk#....','....#JJJCcjjk#....','....#JJJCcjjk#....','....#GGGYYggg#....','....#JJPPpqjk#....','...#JJJPPpqjkk#...','...#JJjPPpqjkk#...','...#JJ#PPpq#kk#...','....##PP##pq##....','...#FFff##FFff#...','...#####..#####...']; GS['show']=GS['mantel']; GR['show']=GR['mantel']
HUT['zylinder']=(5,_g('.....########.....','....#MMMmmmmn#....','....#MMmmmmnn#....','....#MMmmmmnn#....','....#MMmmmmnn#....','....#MMmmmmnn#....','....#UUUuuuvv#....','....#UUUuuuvv#....','..###MMmmmmnn###..','.#MMMmmmmmmnnnnn#.','..##############..'))
HUT['lorbeer']=(-3,(['..#GgGGgGGgGGgg#..','..#gYgg.gg.ggYg#..'],['..#GgGGgGGgGGggg#.','..#gYgg.gg.gggYg#.'],['..#GgGGgGGgGGgg#..','..#ggYggggggYgg#..','.......#Yg#.......','.......#.##.......']))
W.update({
 'arm_aus':['.##.....','#SS#....','#Sss##..','.#CCc##.','..#JJJj#','..#Jjjjj','...#jjjk','....####'],
 'schluessel':['..####..','.#GGGg#.','#GG##Gg#','#G#..#g#','#GG##Gg#','.#GGgg#.']+['..#Gg#..']*13+['..#Gg##.','..#GGGg#','..#Gg##.','..#GGGg#','..#Gg##.','...##...'],
 'faecher':['...#####...','..#XWXWX#..','.#XWXWXWX#.','#XWXWXWXWX#','#WXWXWXWXW#','.##WXXXW##.','...#GGG#...','....#G#....','.....#.....'],
 'blitz':['...###','..#YY#','.#YY#.','#YYY##','#YYYY#','.##YY#','.#YY#.','.#Y#..','.##...'],
 'buecher':['.######.','#BBBbbb#','#WWWWWw#','.######.','#ZZZzzz#','#WWWWWw#','.######.','#GGGggg#','#WWWWWw#','.######.'],
})
def breit(z,n=18):
    for i,s in enumerate(z):
        assert s=='' or len(s)==n,(i,len(s),s)
for D_ in (HAAR,):
    for k,v in D_.items():
        for z in v: breit(z)
for D_ in (HUT,BART,EXTRA):
    for k,(o,v) in D_.items():
        for z in v: 
            try: breit(z)
            except AssertionError as e: raise AssertionError((k,)+e.args[0])
for D_ in (GA,GS,GR,OB,OS,OR):
    for k,z in D_.items():
        try: breit(z)
        except AssertionError as e: raise AssertionError((k,)+e.args[0])
P={}
def pers(n,f,koerper,haar='glatze',hut=None,bart=None,extra=(),be='lang',v=None,s=None,r=None,kopf=None):
    """v/s/r: dict(breite,dx,hoch,vor,hin,nach) mit Beiwerk (Name, Spalte, Zeile[, gespiegelt]). kopf: Name eines alten Kopfes statt Baukasten"""
    P[n]=dict(f=f if callable(getattr(f,'get',None)) and '#' in f else fp(**f),koerper=koerper,haar=haar,hut=hut,bart=bart,extra=extra,be=be,kopf=kopf,v=v or {},s=s or {},r=r or {})
def ansicht(name,r='v'):
    """Bild und Koerpermitte"""
    if r=='e': b,m=ansicht(name,'s'); return b[:,::-1],b.shape[1]-m
    p=P[name]; d=p[r]; i='vsr'.index(r); dx=d.get('dx',0); hut=HUT[p['hut']] if p['hut'] else None; h=max(d.get('hoch',0),hut[0] if hut else 0); o=2+h; Lg=[]; G_,O_,B_,K_=((GA,OB,BE,KV),(GS,OS,BS,KS),(GR,OR,BR,KR))[i]
    st=lambda q:(recht(W[q[0]]) if len(q)>3 and q[3] else W[q[0]],q[2]+h,q[1])
    Lg+=[st(q) for q in d.get('hin',())]; k=p['koerper']; kind=k in K_ and k not in O_ and k not in G_; ko=o
    if kind: kd=K_[k]; ko=o+28-len(kd)-14; Lg.append((kd,o+28-len(kd),dx))
    elif k in G_: Lg.append((G_[k],o+14,dx))
    else: Lg+=[(B_[p['be']],o+21,dx),(O_[k],o+14,dx)]
    kopf=[(ALTK[p['kopf']][i],ko,dx)] if p['kopf'] else [(GES[i],ko,dx)]+([(HAAR[p['haar']][i],ko,dx)] if HAAR[p['haar']][i] else [])
    for D_,n in [(BART,p['bart'])]+[(EXTRA,e) for e in p['extra']]:
        if n: z0,z=D_[n]; kopf.append((z[i],ko+z0,dx))
    if hut: kopf.append((hut[1][i],ko-hut[0],dx))
    vor=[st(q) for q in d.get('vor',())]; Lg+=(vor+kopf if d.get('kopf_oben') else kopf+vor); Lg+=[st(q) for q in d.get('nach',())]
    Lg=[l for l in Lg if l[0]]; fehlt={c for l in Lg for z in l[0] for c in z}-set(p['f'])-set('. _')
    if fehlt: raise KeyError((name,r,sorted(fehlt)))
    return FG.figur(Lg,p['f'],hoehe=30+h,breite=d.get('breite',18)),dx+9
def tafel(namen,datei='ansicht.png',S=6,sp=3,grund=(150,205,170)):
    from PIL import Image,ImageDraw,ImageFont
    ft=ImageFont.truetype('DejaVuSans-Bold.ttf',14); zw=4*30*S//1+20; zh=40*S+14; z=(len(namen)+sp-1)//sp; T_=Image.new('RGB',(sp*zw,z*zh),grund); D=ImageDraw.Draw(T_)
    for i,n in enumerate(namen):
        x0,y0=(i%sp)*zw,(i//sp)*zh; D.text((x0+6,y0+4),n,font=ft,fill=(30,30,30))
        for j,r in enumerate('vsre'): im=FG.gross(ansicht(n,r)[0],S); T_.paste(im,(x0+8+j*30*S+(30*S-im.width)//2,y0+zh-6-im.height),im)
    T_.save(datei); print(T_.size)
if __name__=='__main__':                                        # Mustertafel: alle Haare und Huete
    f=dict(Hhi=('#c98a55','#9a5f36','#6b3f26'),Sst=HAUT,Jjk=('#7fb4e0','#3f74b0','#284a7c'),Cc=CREME[:2],Ppq='#5a6a8a',Ff=STIEFEL,Gg=MESSING,Mmn=('#ffe28a','#eab04a','#a8702c'),Uuv=('#5a7fb0','#3a5a88','#24395c'),Ww=('#ffffff','#d0d8e6'),Xx=('#5a4a52','#3a2f3a'),Yy=('#fff0b0','#c98524'),Bb=('#a6f3e8','#4fb0c6'),Dd=('#a9764c','#6a4628'),O='#8a93a0',o='#3a2f3a')
    N=[]
    for h in HAAR: pers('Haar '+h,dict(f),'streifen',h); N.append('Haar '+h)
    for h in HUT: pers('Hut '+h,dict(f),{'kapitaen':'kapitaen','suedwester':'oelzeug','taucherhelm':'taucher'}.get(h,'jacke'),'kurz' if h not in('taucherhelm','kapuze','kopftuch') else 'glatze',h); N.append('Hut '+h)
    for h in BART: pers('Bart '+h,dict(f),'jacke','kurz',None,h); N.append('Bart '+h)
    for h in EXTRA: pers('Extra '+h,dict(f),'jacke','kurz',None,None,(h,)); N.append('Extra '+h)
    tafel(N,S=3,sp=4)
