"""Alle Leute von der Seite (Blick nach links) und von hinten. Rollen und Farben wie in leute.py und figur.py, rechts ist die gespiegelte Seite."""
import leute
from leute import *
import figur as FG
from figur import S_BEIN,V_BEIN,K_KAI,STAB,RUCK,person
# ============================ Koepfe von der Seite, Auge in Zeile 11 und 12 (wie vorn), Nase in Zeile 12 ============================
KS={}
KS['Rivale Kai']=['....##..##..#.....','...#HH##HH##h#....','..#HHhHHhhhhhi##..','..#HHhhhhhhhhhii#.','.#HHhhhhhhhhhhhii#','..#Hhhhhhhhhhhii#.','.#Hhhhhhhhhihhhii#','..#hhshhhhhihhii#.','..#hsshshhhihhhii#','..#siisshhhihhii#.','..#sesssshhihii#..','..#sessssthhiii#..','.#sssssssthhii#...','..#ssssssst#i#....','...##ssssst##.....']
KS['Fabian']=['......#####.......','....##HHHhh##.....','...#HHhhhhhhh#....','..#HHhhhHhhhhi#...','..#HhhhHhhhhhii#..','.#HhhhHhhhhhhhii#.','.#HhhHhhhihhhhii#.','.#HhhHhhihhhhhii#.','.#hhHhhhihhhhhii#.','..#hHhsshhhhhiii#.','..#hhssssshhhhii#.','..#hsesssshhihii#.','.#sssesssthhiiii#.','..#sssssstthiii#..','...##sssst##iii#..']
KS['Alte Marta']=['..........####....','.........#Hhhi#...','....######hhhi#...','...#HHHhhh##ii#...','..#HHhhhhhhh##....','..#Hhhhhhhhhhi#...','..#hhsshhhhhhii#..','..#hssssshhhhii#..','..#ssssssshhhii#..','..#seesssshhhi#...','.#sssssssthhii#...','..#srrssssthi#....','..#ssssssst##.....','...##sssst#.......']
KS['Junge Nele']=['.....######.......','...##HHHhhh##.....','..#HHHhhhhhhh#....','.#HHhhhhhhhhhi#...','.#Hhhhhhhhhhhii#..','.#hhhhhhhhhhhii#..','.#hhshhhhhhhhii#..','.#hssshhhhhhhi##..','.#sssssshhhhi#Qq#.','.#sesssssthhi#qQ#.','#ssesssssthh#Hhhi#','.#srrssssthi#Hhhi#','.#sssssssti##Hhhi#','..##sssst##.#hhi#.','....####....#hii#.','.............##...']
KS['Händler Kurt']=['..................','......######......','.....#MMmmmn#.....','....#MMmmmmnn#....','....#Mmmmmmnn#....','.####GGGGGgggg###.','#MMmmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.','..#sssshhhhhhii#..','..#sssssshhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#hhhhsssti#.....','...#hhhsst##......']
KS['Wanderer Ove']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmmnn#.','..#mnnmmmmmmmmnn#.','..#nhhhnmmmmmmnn#.','..#hsssinmmmmmnn#.','..#sssssinmmmmnn#.','..#sssssstnmmmnn#.','..#sesssstnmmnnn#.','.#ssesssstnmmnn#..','..#HHhhssinmmnn#..','..#HHhhhhinnnn#...','..#Hhhhhhi####....','...#Hhhhi#........','....#hhi#.........']
KS['Dorfältester Ruben']=['......######......','....##SSSsss##....','...#SSSsssssst#...','..#SSSssssssstt#..','..#SSsssssssstt#..','..#SssssssssHhii#.','..#sssssssssHhhi#.','..#ssssssssHhhhi#.','..#HHsssssHhhhii#.','..#ssssssshhhhii#.','..#sesssssthhhi#..','.#ssesssssthhii#..','..#HHhhsshhhhi#...','.#HHhhhhhhhhii#...','.#Hhhhhhhhhii#....','.#Hhhhhhhhii#.....','..#hhhhhhii#......','..#hhhhhi##.......','...#hhii#.........','....#hi#..........','.....##...........']
KS['Wanderer Milo']=['......######......','....##MMMmmm##....','...#MMMmwmmmmn#...','..#MMwmmmmmmwnn#..','..#Mmmmmwmmmmnn##.','..#mmmmmmmmwmnn#m#','..#nnnnnnnnnnnn#nm','..#hhhHhhhhhhii##n','..#hhshhhhhhhii#.#','..#hssshshhhhii#..','..#sssssshhhhii#..','..#sesssssthhii#..','.#ssesssssthhi#...','..#sssssssth##....','...##ssssst#......']
KS['Kräutersammlerin Nora']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmmnn#.','..#mhhhmmmmmmmnn#.','..#hhshhmmmmmmnn#.','..#hssshhmmmmmnn#.','..#sssssshmmmmnn#.','..#ssssssshmmmnn#.','..#sssssssnmmmnn#.','..#sesssssnmmnnn#.','.#ssessrssnmmnn#..','..#ssssssnnmnn#...','...##sssst#####...']
KS['Angler Theo']=['..................','......######......','.....#MMmmnn#.....','....#MMmmmmnn#....','....#GGGGGggg#....','.################.','#MMMmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.','..#sssshhhhhhii#..','..#sssssshhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#hhhhsssti#.....','...#hhhsst##......']
KS['Geschwisterkind Piet']=['.......##.#.......','.....##HH#h##.....','...##HHHhhhhh##...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii#.','.#HHhhhhhhhhhhii#.','..#Hhhhhhhhihhhii#','..#hhhshhhhihhii#.','..#hshsshhhihhhi#.','..#sssssshhihii#..','..#sssssshhhii#...','..#sesssssthhi#...','.#ssesssssthi#....','..#srrsssstt#.....','...##sssst##......']
KS['Schüler Tim']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhhii#.','..#Hhhhhhhhhhhii#.','..#hhhhhhhhhhhii#.','..#hhshhhhhhhhii#.','..#hssshhhhhhhii#.','..#sssssshhhhii#..','..#ooossssshhi#...','..#weooooosthi#...','.#sweosssstthi#...','..#sssssssti#.....','...##sssst##......']
KS['Wanderin Lea']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHhhhhhhhhhi#..','..#MMMMmmmmmnnn#..','..#HHhhhhhhhhhii#.','..#Hhhhhhhhhhhii#.','..#hhhhhhhhhhhii#.','..#hhshhhhhihhii#.','..#hssshhhhihhii#.','..#ssssshhhihhii#.','..#sesssshhihhii#.','.#ssessrsthhhiii#.','..#ssssssthhhii#..','...##sssst#iii#...']
KS['Angler Udo']=['..................','.....########.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#MMmmmmmmmmnn#..','.#MMmmmmmmmmmmnn#.','.##nnnnnnnnnnnn##.','..#sssssshhhhi#...','..#sssssshhhhi#...','..#ssssssshhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#hHhhhhhhi#.....','...##hhhhi##......']
KS['Sammlerin Fee']=['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#GGGGGGGggggg#..','#MMMmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.','..#sssshhhhhhi#...','..#sssssshhhhii#..','..#sssssshhhhii#..','..#ooosssshhhii#..','..#weoooosthhii#..','.#sweosssstthhi#..','..#ooossssthhii#..','...##sssst##Hhi#..','............#hii#.','............#Hhi#.','............#hii#.','.............#i#..','..............#...']
KS['Azubi Nils']=['..................','......#######.....','....##MMMmmmm##...','..##MMMmmmmmmmn#..','.#MMMmmmmmmmmmnn#.','#MMmmmmmmmmmmmnn#.','#mmmmmmnnnnnnnnn#.','.######hhhhhhii#..','..#hhhhhhhhhhii#..','..#hhshhhhhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#sssssssti#.....','...##sssst##......']
KS['Wiesenwart Bruno']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#AAVBBVCCVAAVv#.','.#VaaVbbVccVaaVvv#','..#hhhhhhhhhhhii#.','..#hhshhhhhhhhii#.','..#hssshhhhhhhii#.','..#sssssshhhhhii#.','..#HHssssthhhhi#..','..#sesssssthhhi#..','.#ssesssssthhii#..','..#HHhhssshhhi#...','.#HHhhhhhhhhii#...','.#Hhhhhhhhhii#....','..#hhhhhhhii#.....','...#hhhhii##......','....##hh##........']
KS['Hallenwache Ben']=['.........##.......','........#RR#......','......##RRr##.....','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnnn#.','..#GGGGGGGGggggg#.','..#sssssmmmmmmnn#.','..#ssssssmmmmmnn#.','..#sesssstmmmmnn#.','.#ssesssstmmmnnn#.','..#sssssstmmmnn#..','..#ssssssttmmn#...','...##sssst####....']
KS['Forscher Elias']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','.##yMmmmmmmmmnn#..','#WYymmmmmmmmmnn#..','.##MMMmmmmmmmnnnn#','..#nnnnnnnnnnnnn#.','..#hhhhhhhhhhii#..','..#hhshhhhhhhii#..','..#hssshshhhhii#..','..#sssssshhhhi#...','..#sesssssthhi#...','.#ssesssssthi#....','..#hhhssssti#.....','...##hhsst##......']
# ============================ Koepfe von hinten ============================
KR={}
KR['Rivale Kai']=['....#..##...#.....','...#H##HH#.#h#....','..#HHhHHhh#hhi#...','..#HHhhhhhhhhii#..','.#HHhhhhhhhhhhii#.','.#Hhhhhhhhhhhhii#.','..#hhhhhhhhhhii#..','.#hhhhhhhhhhhhii#.','.#hhhihhhhhihhii#.','..#hhihhhhhihii#..','..#hhhhhihhhiii#..','..#hihhhihhiiii#..','..#hihhhihhiiii#..','...#i#hiii#ii#....','....##ssssst##....']
KR['Fabian']=['.......#####......','.....##HHHhh##....','....#HHhhhhhhh#...','...#HHhhhHhhhhi#..','..#HHhhhHhhhhhii#.','.#HHhhhHhhhhhhhii#','.#HhhhHhhhhhihhii#','.#HhhhHhhhhhihhii#','.#HhhhhhhihhhhhiI#'.replace('I','i'),'.#hhhihhhihhhhiii#','.#hhhihhhihhihii#.','.#hihhhhihhhihii#.','..#ihhihihhiiii#..','..#ihhihhhiiii#...','...#i##ihi#ii#....']
KR['Alte Marta']=['.......####.......','......#Hhhi#......','.....#Hhihhi#.....','....##hhhhii##....','...#HH######hi#...','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhihhhhihii#..','..#hhhihhhhihii#..','..#hhhhihhihhii#..','..#hihhihhihiii#..','...#hihhiihiii#...','...#s##iiii##t#...','....##ssssst##....']
KR['Junge Nele']=['......######......','....##HHHhhh##....','...#HHHhhihhhi#...','..#HHhhhhihhhii#..','..#Hhhhhhihhhii#..','..#hhhhhhihhhii#..','..#hhhhhhihhhii#..','.##hhhhhhihhhi##..','#QQ#hhhhhihhi#Qq#.','#Hh#ihhhhihhi#hi#.','#Hh#hihhhihii#hi#.','#hh#shiihiiss#ii#.','.#h##ssssssst#i#..','.#h#.#######.#i#..','.#i#.........#i#..','..#...........#...']
KR['Händler Kurt']=['..................','......######......','.....#MMmmmn#.....','....#MMmmmmnn#....','....#Mmmmmmnn#....','.###GGGGGGgggg###.','.#MMmmmmmmmmmmnn#.','..#nnnnnnnnnnnn#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Wanderer Ove']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmmmmmnmmnn#..','..#Mmmmmmmnmmnn#..','..#mmmmmmmnmmnn#..','..#mmmmmmmnmmnn#..','..#mmmmmmnmmmnn#..','..#mmmmmmnmmnnn#..','..#nmmmmmnmmnnn#..','...#nmmmnmmnnn#...','....##nnnnnn##....']
KR['Dorfältester Ruben']=['......######......','....##SSSsss##....','...#SSSsssssst#...','..#SSSssssssstt#..','..#SSsssssssstt#..','.#HHssssssssstii#.','.#Hhhsssssssthii#.','.#Hhhhssssthhhii#.','.#hhhhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhihhhhhhihhii#.','.#hhihhhihhihiii#.','..#hhihhihhhiii#..','..#ihhhhihiiiii#..','...##iihiiii##....']
KR['Wanderer Milo']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMwmmmmwmmnn#..','..#Mmmmmmmmmmnn#..','..#mmmwmmmmwmnn#..','..#nnnn#mm#nnnn#..','..#hHh#mnnm#hii#..','..#hh#mn##nm#ii#..','..#hh#n#hh#n#ii#..','..#hhh#hhhh#hii#..','..#hhihhhhihiii#..','..#hhihhihhiiii#..','...#s##ihii##t#...','....##ssssst##....']
KR['Kräutersammlerin Nora']=['......######......','....##MMMmmm##....','...#MMMmmmmmmn#...','..#MMmmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#mmmmmmmmmmnn#..','..#mmmnmmmmnmnn#..','..#mmmmnmmnmmnn#..','..#mmmmnnnnmnnn#..','..#nmmm#nn#mnnn#..','...#nm#Mmmn#nn#...','....#n#mnnn#n#....','.....##mnnn##.....']
KR['Angler Theo']=['..................','.....########.....','....#MMMmmmmn#....','....#MMmmmmnn#....','....#GGGGGggg#....','.################.','#MMMmmmmmmmmmmnnn#','.##nnnnnnnnnnnn##.','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Geschwisterkind Piet']=['.......##.#.......','.....##HH#h##.....','...##HHHhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','.#HHhhhhhhhhhhii#.','..#hhhhhhhhhhii#..','.#hhhhhhhhhhhhii#.','..#hhhhihhhhhii#..','.#hhhhhihhhihhii#.','..#hhihhhhhihii#..','..#hhihhihhiiii#..','..#sihhhihiiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Schüler Tim']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#HHhhhhhhhhii#..','..#Hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhhii#..','..#hhihhhhihhii#..','.o#hhihhhhihiii#o.','..#hihhihhihiii#..','..#shhiihhiiist#..','...#siiihiiist#...','....##ssssst##....']
KR['Wanderin Lea']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#HHHhhhhhhhhi#..','..#MMMMmmmmmnnn#..','.#HHhhhhhhhhhhii#.','.#Hhhhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhhhhhhhhhhhii#.','.#hhhihhhhhhhhii#.','.#hhhihhhhihhhii#.','.#hhhihhhhihhiii#.','.#hihhhihhihhiii#.','.#hihhhihhhiiiii#.','..##iihhiiiii##...']
KR['Angler Udo']=['..................','.....########.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#MMmmmmmmmmnn#..','.#MMmmmmmmmmmmnn#.','.##nnnnnnnnnnnn##.','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Sammlerin Fee']=['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','...#MMmmmmmmnn#...','..#GGGGGGGggggg#..','.#MMMmmmmmmmnnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Azubi Nils']=['..................','.....########.....','...##MMMmmmmn##...','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmnnn#..','..#MMmmmmmmmnnn#..','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
KR['Wiesenwart Bruno']=['......######......','....##HHHhhh##....','...#HHHhhhhhhh#...','..#AAVBBVCCVAAV#..','.#VaaVbbVccVaaVv#.','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhihhii#..','..#hhihhhhihhii#..','..#hhihhihhihii#..','..#hihhhihhiiii#..','..#hihhhihhiiii#..','...#ihhiihiii#....','....##iiiiii##....']
KR['Hallenwache Ben']=['........##........','.......#RR#.......','.....###Rr###.....','....#MMMmmmnn#....','...#MMMmmmmmnn#...','..#MMMmmmmmmnnn#..','..#MMmmmmmmmnnn#..','..#GGGGGGGggggg#..','..#MMmmmmmmmnnn#..','..#Mmmmmmmmmnnn#..','..#Mmmmmmmmmnnn#..','..#mmmmmmmmmnnn#..','..#nmmmmmmmnnnn#..','...#nnmmmmnnnn#...','....##nnnnnn##....']
KR['Forscher Elias']=['......######......','....##MMMmmm##....','...#MMMmmmmmnn#...','..#MMmmmmmmmnnn#..','..#Mmmmmmmmmmnn#..','.#MMMmmmmmmmmnnn#.','..##nnnnnnnnnn##..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhhhhhhhhhii#..','..#hhihhhhhhiii#..','..#hhihhihhhiii#..','..#shihhihhiist#..','...#siihiiiist#...','....##ssssst##....']
# ============================ Koerper von der Seite: Oberteil 7 Zeilen, ganze Koerper 14 ============================
OS={}
OS['jacke']=['.....##JCCk##.....','....#JJjCjjkk#....','....#JJjjjjjkk#...','....#jj#JJj#kk#...','....#jj#Jjj#kk#...','.....#j#SSs#kk#...','.....#GGGggg##....']
OS['weste']=['.....##CCcc##.....','.....#VCcvvv#.....','....#VVvvvvxx#....','....#VV#JJj#xx#...','....#Vv#Jjj#xx#...','.....#v#SSs#xx#...','.....#GGGggg##....']
OS['riemen']=['.....##CCcc##.....','....#JJjCjgkk#....','....#JJjjgjjkk#...','....#jg#JJj#kk#...','....#gj#Jjj#kk#...','.....#j#SSs#kk#...','.....#GGGggg##....']
OS['latz']=['.....##JJjk##.....','....#JJPjjqkk#....','....#JPPjjjqkk#...','....#PP#JJj#qk#...','....#PP#Jjj#qq#...','.....#P#SSs#qq#...','.....#PPppqq##....']
OS['schuluniform']=['.....##CCcc##.....','....#JJCjjGkk#....','....#JJjjGjjkk#...','....#jj#JJj#kk#...','....#jj#Jjj#kk#...','.....#j#SSs#kk#...','.....#Jjjjkk##....']
OS['reissjacke']=['.....##CCcc##.....','....#JCJjjjkk#....','....#CJjjjjjkk#...','....#Cj#JJj#kk#...','....#Cj#Jjj#kk#...','.....#j#SSs#kk#...','.....#Jjjjkk##....']
OS['lederschuerze']=['.....##CCcc##.....','....#GJJjjjkk#....','....#GGgjjjjkk#...','....#GG#JJj#kk#...','....#GG#Jjj#kk#...','....#Gg#SSs#kk#...','....#DDDddddd#....']
OS['wappenrock']=['.....##MMmn##.....','....#PMMmmnnq#....','....#PMMmmnnqq#...','....#PP#JJk#qq#...','....#PP#Jjk#qq#...','....#Pp#SSs#qq#...','....#DDDddddd#....']
BS={}
BS['lang']=S_BEIN
BS['kurz']=['.....#PPpppqq#....','.....#Pppppqq#....','......#Ssst#......','......#CCcc#......','.....#FFfff#......','....#FFffff#......','....########......']
BS['schuerze']=['....#GGggPpqq#....','....#GGggPpqq#....','.....#gggPpq#.....','......#Pppqq#.....','.....#FFfff#......','....#FFffff#......','....########......']
BS['rock']=['....#PPppppqq#....','....#PPpppqqq#....','.....##Llll##.....','......#Llll#......','.....#FFfff#......','....#FFffff#......','....########......']
GS={}
GS['mantel']=['.....##CCcc##.....','....#JCJjjjkk#....','....#JJjjjjjkk#...','....#Jj#JJj#kk#...','....#Jj#Jjj#kk#...','....#jj#SSs#kk#...','....#JJjjjjkkk#...','....#JJjjjjjkk#...','....#Jjjjjjjkkk#..','....#jjjjjjkkkk#..','.....##PPpq####...','......#FFff#......','....##FFfff#......','....########......']
GS['marta']=['.....##VVvv##.....','....#VVVvvvxx#....','...#VVvvvvvvxx#...','...#AA#VVvv#xx#...','...#AA#JJj#kkz#...','...#AAa#SSs#kz#...','...#AAAaKkkkkz#...','...#AAAaKkkkkz#...','..#AAAAaKkkkkzz#..','..#AAAAaKkkkkzz#..','..#AAAAaKkkkkzz#..','..#aaaazzzzzzzz#..','...###FFfff####...','.....#######......']
GS['ove']=['....##MMmmnn##....','...#MMmmmmmmnn#...','..#MMmmmmmmmnnn#..','..#MMmmmmmmmnnn#..','.#SSs#mmmmmmmnn#..','.#Sst#mmmmmmnnnn#.','..##MMmmmmmmnnnn#.','...#MMmmmmmmnnnn#.','...#Mmmmmmmmnnnn#.','...#mmmmmmmnnnnn#.','....##PPpq#####...','.....#FFff#.......','....#FFfff#.......','....#######.......']
GS['robe']=['.....##JJjk##.....','....#JJjjjjkk#....','....#JJjjjjjkk#...','....#Jj#JJj#kk#...','....#Jj#Jjj#kk#...','....#jj#SSs#kk#...','....#GGGGGgggg#...','....#Jjjjjjjkk#...','....#Jjjjjjjkkk#..','...#JJjjjjjjkkk#..','...#Jjjjkjjjkkk#..','...#GGGGGGGgggg#..','....###FFfff###...','......######......']
GS['dirndl']=['.....##CCcc##.....','....#CCcJjjcc#....','....#CcjJjjjcc#...','....#Jj#CCc#kk#...','....#Jj#Ccc#kk#...','....#AA#SSs#kq#...','...#AAAaPpppqq#...','...#AAAaPppppqq#..','..#AAAAaPppppqq#..','..#AAAAaPpppppqq#.','..#AAAaqqqqqqqqq#.','...####sst#####...','.....#FFfff#......','.....#######......']
GS['wathose']=['.....##JJjk##.....','....#JJjjjjkk#....','....#JJjjjjjkk#...','....#PP#JJj#qk#...','....#PP#Jjj#qq#...','....#Pp#SSs#qq#...','....#PPppppqqq#...','....#PPppppqqq#...','....#Ppppppqqq#...','.....#Ppppqqq#....','.....#Ppppqqq#....','.....#Ppppqq#.....','....#PPppppqq#....','....##########....']
GS['gaertner']=['.....##JJjk##.....','....#JJjjjjkk#....','...#PJJjjjjjkk#...','...#PP#JJjj#kkk#..','...#PP#SSs#jkkk#..','...#PPp#st#jjkk#..','...#PPPpqGGGggk#..','...#PPPpppqqqq#...','...#PPPpppqqqq#...','...#PPppppqqqq#...','....###LLlll#.....','......#FFff#......','....##FFfff#......','....########......']
KIS={}
KIS['ringel']=['......#JJjk#......','.....#CCCccc#.....','.....#J#SSk##.....','.....#C#sst#c#....','.....#PPppqq#.....','.....#Ppppqq#.....','......#sst#.......','.....#FFff#.......','.....######.......']
KIS['kleid']=['......#CCc#.......','.....#JJjjk#......','....#JJ#Ssk#......','....#Jj#sstk#.....','...#JjjjJjjkkk#...','..#JjjjJjjjkkkk#..','..##############..','......#sst#.......','.....#FFff#.......','.....######.......']
# ============================ Koerper von hinten ============================
OR={}
OR['jacke']=['....##JJjjkk##....','...#JJjjjjjkkk#...','..#JJjjjjjjjkkk#..','..#Jj#jjjjjk#kk#..','..#Jj#jjjjkk#kk#..','..#Ss#jjjjkk#st#..','...##GGGGGggg##...']
OR['weste']=['....##VVvvxx##....','...#JJVVvvvxkk#...','..#JJVVvvvvxxkk#..','..#Jj#VvvvvX#kk#..'.replace('X','x'),'..#Jj#Vvvvxx#kk#..','..#Ss#Vvvvxx#st#..','...##GGGGGggg##...']
OR['riemen']=['....##JJjjkk##....','...#JGjjjjjkkk#...','..#JJjGjjjjjkkk#..','..#Jj#jGjjjk#kk#..','..#Jj#jjGjkk#kk#..','..#Ss#jjjGkk#st#..','...##GGGGGggg##...']
OR['latz']=['....##JJjjkk##....','...#JJPjjjjqkk#...','..#JJjjPjjqjjkk#..','..#Jj#jjPqjk#kk#..','..#Jj#jjPqkk#kk#..','..#Ss#PPppqq#st#..','...##PPppppqq##...']
OR['schuluniform']=['....##CCccjk##....','...#JJjjjjjGkk#...','..#JJjjjjjGjkkk#..','..#Jj#jjjGjk#kk#..','..#Jj#jjGjkk#kk#..','..#Ss#jGjjkk#st#..','...##Jjjjjkkk##...']
OR['reissjacke']=['....##JJjjkk##....','...#JJCCCccckk#...','..#JJjjjjjjjkkk#..','..#Jj#jjjjjk#kk#..','..#Jj#jjjjkk#kk#..','..#Ss#jjjjkk#st#..','...##Jjjjjkkk##...']
OR['lederschuerze']=['....##JGjjgk##....','...#JJjGjjgjkk#...','..#JJjjjGgjjjkk#..','..#Jj#jjGgjk#kk#..','..#Jj#jGjjgk#kk#..','..#Ss#GjjjkG#st#..'.replace('kG','kg'),'...##DDDDdddd##...']
OR['wappenrock']=['....##MMmmnn##....','...#MMPPPpqqnn#...','..#MMmPPppqqmnn#..','..#Jj#PPppqq#kk#..','..#Jj#Pppppq#kk#..','..#Ss#Pppppq#st#..','...##DDDDdddd##...']
BR={}
BR['lang']=V_BEIN; BR['kurz']=BE['kurz']; BR['rock']=BE['rock']
BR['schuerze']=['....#PPppppqq#....','....#PPppppqq#....','....#Ppp##pqq#....','....#Ppq##ppq#....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GR={}
GR['mantel']=['....##JJjjkk##....','...#JJjjjjjkkk#...','..#JJjjjjjjjkkk#..','..#Jj#jjjjjk#kk#..','..#Jj#jjkjjk#kk#..','..#Ss#jjkjjk#st#..','...##Jjjkjjkk##...','...#JJjjkjjkkk#...','...#JjjjkjjkkK#...'.replace('K','k'),'...#Jjjj##jkkk#...','....##Pq##pq##....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GR['marta']=['....##VVVVvv##....','...#VVVVvvvvvx#...','..#VVVvvvvvvvxx#..','..#VvvVvvvvxvxx#..','..#Jj#vvVvxx#kk#..','..#Ss#AAvvaa#st#..','...###AaAaaa###...','...#KkkAAaakkz#...','...#KkkAkkakkz#...','..#KKkkAkkakkzz#..','..#KkkkkkkkkkZz#..'.replace('Z','z'),'..#zzzzzzzzzzzz#..','...###FFffFF###...','.....########.....']
GR['ove']=['...##MMmmmmnn##...','..#MMMmmmmmmnnn#..','..#MMmmmmmmmmnn#..','..#MmmmmmnmmmnN#..'.replace('N','n'),'..#MmmmmmnmmmnN#..'.replace('N','n'),'..#Mmmmmnmmmmnn#..','..#Mmmnmnmmnmnn#..','..#Mmmnmmmmnmnn#..','..#mmmnmmmmnnnn#..','..#mmmnmmmnnnnn#..','....##PPp#qq##....','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
GR['robe']=['....##JJJjjk##....','...#JJJjjjjjkk#...','..#JJjjjjjjjjkk#..','..#Jj#jjjjjj#kk#..','..#Jj#jjjjjk#kk#..','..#Ss#jjjjjk#st#..','..##jGGGGGGggk##..','...#Jjjjjjjjkk#...','...#Jjjjkjjjkk#...','..#JJjjjkjjjjkk#..','..#Jjjjjkjjjjkk#..','..#GGGGGGGggggg#..','...###FFffFF###...','.....########.....']
GR['dirndl']=['....##CCCCcc##....','..#CCcCJJjCkCcc#..','..#CccJJjjkkCcc#..','..#Cc#JJjjkk#cc#..','..#Ss#JJjjkk#st#..','...##AAAAaaaa##...','...#PPAaPpAaqq#...','..#PPpAapppAaqq#..','..#PppAppppaPqq#..'.replace('aPq','apq'),'.#PPppppppppppqq#.','.#qqqqqqqqqqqqqq#.','..####ss##st####..','....#FFf##FFf#....','....####..####....']
GR['wathose']=['....##JJJjkk##....','..##JPJjjjqkkk##..','.#JJjjPjjqjjjkkk#.','.#JJ#jjPqjkk#kk#..'.replace('#kk#..','#kkk#.')[:18],'.#Jj#PPppppqq#kk#.','.#Ss#Pppppqqq#st#.','..##PPppppqqqq##..','...#PPpppppqqq#...','...#PPpp##ppqq#...','...#Pppp##ppqq#...','...#Pppq##pppq#...','...#Pppq##pppq#...','..#PPppq##Pppqq#..','..######..######..']
GR['gaertner']=['....##JJJjkk##....','..##JPJjjjjqkk##..','.#JJJjPjjjqjjkkk#.','.#JJ#jjPjqjkk#kk#.','.#Ss#PPPPqqqq#st#.','.#Ss#jjPqqjkk#st#.','..##LLPlqLlll##...','...#LLPllqLlll#...','...#LLllllLlll#...','...#LLllllLlll#...','...##LLl##Lll##...','....#FFf##FFf#....','...#FFff##FFff#...','...#####..#####...']
KIR={}
KIR['ringel']=KIND['ringel']
KIR['kleid']=['......#CCCc#......','....##JJjjjk##....','...#Ss#Jjjk#st#...','...#JJjjjjjkkk#...','..#JJCCCCCcccKk#..'.replace('K','k'),'..#JjjjJjjjjkkk#..','..##############..','.....#ss##st#.....','.....#FF##Ff#.....','.....########.....']
# ============================ Beiwerk aus anderer Richtung ============================
BW['ruck_s']=['.########.','#QQQQQQqq#','#QqQqqqQq#','.########.','.#GGGGgg#.','.#GgGGgg#.','.#GgGGgg#.','.#GggGgg#.','.#GgggGg#.','.#ggggdd#.','..######..']
BW['feder_s']=['.....ww','....wwC','...wwC.','..wwC..','..CC...']
BW['stab']=STAB
BW['hellebarde_s']=BW['hellebarde']
def recht(z): return [s[::-1] for s in z]
def zutaten(name):
    """Farben und Bausteine der Vorderansicht, ohne sie doppelt zu notieren"""
    m={}; alt=leute.bau; leute.bau=lambda kopf,koerper,f,**k: m.update(kopf=kopf,koerper=koerper,f=f,**k); leute.L[name](); leute.bau=alt; return m
F6={'Rivale Kai':FG.KAI,'Fabian':FG.FABIAN,'Alte Marta':FG.MARTA,'Junge Nele':FG.NELE,'Händler Kurt':FG.KURT,'Wanderer Ove':FG.OVE}
# je Person: Koerper, Beine, Beiwerk davor und dahinter als (Name, Spalte, Zeile[, gespiegelt])
SEITE={
 'Rivale Kai':dict(ob='jacke',be='lang'),'Fabian':dict(ga='mantel'),'Alte Marta':dict(ga='marta',kopf=1),'Junge Nele':dict(ki='kleid'),
 'Händler Kurt':dict(ob='weste',be='lang',breite=24,dx=1,vor_koerper=[('ruck_s',13,15)],davor=[('feder_s',12,1)]),
 'Wanderer Ove':dict(ga='ove',breite=23,dx=5,davor=[('stab',1,7)]),
 'Dorfältester Ruben':dict(ga='robe',breite=22,dx=4,davor=[('laterne',1,18)]),
 'Wanderer Milo':dict(ob='riemen',be='lang',breite=22,dx=4,davor=[('stock',1,14)]),
 'Kräutersammlerin Nora':dict(ga='dirndl',breite=22,dx=4,davor=[('korb',0,20)]),
 'Angler Theo':dict(ob='latz',be='lang',breite=28,dx=0,hinten=[('rute',13,5)]),
 'Geschwisterkind Piet':dict(ki='ringel',breite=22,dx=4,davor=[('schwert',1,17)]),
 'Schüler Tim':dict(ob='schuluniform',be='lang'),
 'Wanderin Lea':dict(ob='reissjacke',be='lang',breite=22,dx=3,davor=[('stange',1,15)],hinten=[('stange',16,15)]),
 'Angler Udo':dict(ga='wathose',breite=24,hinten=[('rute_steil',14,7)]),
 'Sammlerin Fee':dict(ob='riemen',be='kurz',breite=26,hinten=[('netz',14,2)]),
 'Azubi Nils':dict(ob='lederschuerze',be='schuerze',breite=22,dx=4,davor=[('hammer',2,19)]),
 'Wiesenwart Bruno':dict(ga='gaertner',breite=25,dx=7,davor=[('giesskanne',0,19)]),
 'Hallenwache Ben':dict(ob='wappenrock',be='rock',breite=23,dx=5,davor=[('hellebarde',0,4)]),
 'Forscher Elias':dict(ga='mantel',breite=22,dx=4,davor=[('kartenrolle',1,20)])}
RUECKEN={
 'Rivale Kai':dict(ob='jacke',be='lang'),'Fabian':dict(ga='mantel'),'Alte Marta':dict(ga='marta',kopf=1),'Junge Nele':dict(ki='kleid'),
 'Händler Kurt':dict(ob='weste',be='lang',breite=22,dx=2,davor=[('ruck',0,14)],feder=[('feder_s',1,1,1)],kopf_oben=True),
 'Wanderer Ove':dict(ga='ove',breite=21,dx=3,davor=[('stab',0,7)]),
 'Dorfältester Ruben':dict(ga='robe',breite=23,dx=5,davor=[('laterne',1,16)]),
 'Wanderer Milo':dict(ob='riemen',be='lang',breite=22,dx=4,davor=[('stock',1,14)]),
 'Kräutersammlerin Nora':dict(ga='dirndl',breite=22,dx=1,davor=[('korb',13,20,1)]),
 'Angler Theo':dict(ob='latz',be='lang',breite=28,dx=10,davor=[('rute',2,5,1)]),
 'Geschwisterkind Piet':dict(ki='ringel',breite=20,dx=2,davor=[('schwert',1,17)]),
 'Schüler Tim':dict(ob='schuluniform',be='lang'),
 'Wanderin Lea':dict(ob='reissjacke',be='lang',breite=24,dx=3,davor=[('stange',1,15),('stange',20,15)]),
 'Angler Udo':dict(ga='wathose',breite=24,dx=6,davor=[('rute_steil',0,7,1)]),
 'Sammlerin Fee':dict(ob='riemen',be='kurz',breite=26,dx=8,davor=[('netz',1,2,1)]),
 'Azubi Nils':dict(ob='lederschuerze',be='schuerze',breite=22,dx=4,davor=[('hammer',2,19,1)]),
 'Wiesenwart Bruno':dict(ga='gaertner',breite=25,dx=1,davor=[('giesskanne',15,19,1)]),
 'Hallenwache Ben':dict(ob='wappenrock',be='rock',breite=23,dx=5,davor=[('hellebarde',0,4)]),
 'Forscher Elias':dict(ga='mantel',breite=22,dx=4,davor=[('kartenrolle',0,20)])}
BW['ruck']=RUCK
ZOPF_FEE=['.##.','#Hh#','#hi#','#Hh#','#hi#','#RR#','#hi#','.##.']
def ansicht(name,r='v'):
    """r: v vorn, s links, e rechts, r hinten. Rueckgabe Bild und Koerpermitte (Spalte)"""
    if r=='v':
        if name in F6:
            n,m={'Rivale Kai':('kai',9),'Fabian':('fabian',9),'Alte Marta':('marta',9),'Junge Nele':('nele',9),'Händler Kurt':('kurt',11),'Wanderer Ove':('ove',9)}[name]; return person(n),m
        z=zutaten(name); return leute.L[name](),z.get('dx',0)+9
    if r=='e': b,m=ansicht(name,'s'); return b[:,::-1],b.shape[1]-m
    d=(SEITE if r=='s' else RUECKEN)[name]; f=F6[name] if name in F6 else zutaten(name)['f']; dx=d.get('dx',0); o=2; Lg=[]
    KO_,G_,O_,B_,K_=(KS,GS,OS,BS,KIS) if r=='s' else (KR,GR,OR,BR,KIR); kopf=KO_[name]
    st=lambda q: (recht(BW[q[0]]) if len(q)>3 and q[3] else BW[q[0]],q[2],q[1])
    Lg+=[st(q) for q in d.get('hinten',())]
    if 'ki' in d: kd=K_[d['ki']]; y=o+28-len(kd); Lg+=[(kd,y,dx),(kopf,y-13 if name=='Junge Nele' else y-14,dx)]
    else:
        if 'ga' in d: Lg.append((G_[d['ga']],o+14,dx))
        else: Lg+=[(B_[d['be']],o+21,dx),(O_[d['ob']],o+14,dx)]
        Lg+=[st(q) for q in d.get('vor_koerper',())]
        if d.get('kopf_oben'): Lg+=[st(q) for q in d['davor']]; d={**d,'davor':()}
        Lg.append((kopf,o+d.get('kopf',0),dx))
    Lg+=[st(q) for q in d.get('davor',())]+[st(q) for q in d.get('feder',())]
    return FG.figur(Lg,f,breite=d.get('breite',18)),dx+9
def pruefe():
    n=0
    for D in (KS,KR,OS,BS,GS,KIS,OR,BR,GR,KIR):
        for k,z in D.items():
            for i,s in enumerate(z):
                if len(s)!=18: print(k,i,len(s),s); n+=1
    for D,h in ((OS,7),(BS,7),(GS,14),(OR,7),(BR,7),(GR,14)):
        for k,z in D.items():
            if len(z)!=h: print('Zeilen',k,len(z)); n+=1
    return n
NAMEN=list(SEITE)
def tafel_alle(namen,s=6,sp=3,datei='ansicht.png'):
    from PIL import Image
    W=[]; 
    for n in namen: W.append([ansicht(n,r)[0] for r in 'vsre'])
    bw=max(b.shape[1] for z in W for b in z)*s+4; bh=30*s+6; I=Image.new('RGB',(bw*4*sp,bh*((len(W)+sp-1)//sp)),(143,206,122))
    for i,z in enumerate(W):
        for j,b in enumerate(z): g=FG.gross(b,s); I.paste(g,((i%sp)*4*bw+j*bw+(bw-g.width)//2,(i//sp)*bh+bh-g.height-2),g)
    I.save(datei); print(I.size)
if __name__=='__main__':
    import sys
    if pruefe()==0:
        a=int(sys.argv[1]) if len(sys.argv)>1 else 0; b=int(sys.argv[2]) if len(sys.argv)>2 else 99; tafel_alle(NAMEN[a:b],s=9,sp=2)
