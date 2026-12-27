"""Die vier Hueter der Legendaeren. Sie erscheinen erst, wenn die Suche nach dem Legendaeren weit genug ist"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
NAMEN=[]
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
GH=('#ffe08a','#d99a35'); GOLDF=('#fff0a8','#ffd35a','#d99a35')
W.update({
 # goldene Hoerner wie bei Silvarion
 'hoerner':['.##..................##.','#Gg#................#Gg#','#Gg#................#Gg#','#GGg#..............#GGg#','.#GGg##..........##GGg#.','..#GGGg#........#GGGg#..','...##GGg#......#GGg##...','.....####......####.....'],
 'hoerner_s':['.##......','#Gg#.....','#Gg#.....','#GGg#....','.#GGg##..','..#GGGg#.','...#GGg#.','....####.'],
 # Spindel mit Nebelfaden
 'spindel':['...##...','..#BB#..','.#BWBb#.','.#BBbb#.','..#bb#..','...##...','...DD#..','..#LLl#.','.#LLLll#','.#LlLlL#','.#LLLll#','..#LLl#.','...DD#..','...#D#..','....#...'],
 # Rabenfedern als Kragen
 'federkragen':['.#XX#XX#XX#xx#xx#.','#XXxXXxXXxxxxxxxx#','#Xx#Xx#Xxx#xx#xx##','.#..#..#..#..#..#.'],
 'federkragen_s':['.#XX#XX#xx#xx#..','#XXxXXxxxxxxxx#.','#Xx#Xx#xx#xx#x#.','.#..#..#..#..#..'],
})
# geschlossener Helm mit Krone: niemand sieht das Gesicht
HUT['kronenhelm']=(3,([
 '....#...##...#....','...#G#.#GG#.#g#...','...#GG#GGgg#gg#...','...#GGGYYYYggg#...','..#MMMMmmmmmmnn#..','..#MMMmmGgmmmnn#..','..#MMmmmGgmmmnn#..','..#MmmmmGgmmmnn#..','..#M####Gg####n#..','..#M#YY#Gg#YY#n#..','..#M####Gg####n#..','..#MmmmmGgmmmnn#..','..#MmXmmGgmmXnn#..','..#MmmXmGgmXmnn#..','..#mmmmmGgmmnnn#..','...#mmmmGgmmnn#...','....##mmGgnn##....','......######......'],
 ['....#...##...#....','...#G#.#GG#.#g#...','...#GG#GGgg#gg#...','...#GYYGGggggg#...','..#MMMMmmmmmmmnn#.','..#MMMmmmmmmmmnn#.','.#GMmmmmmmmmmmnn#.','.#GMmmmmmmmmmmnn#.','.######mmmmmmmnn#.','.#YYY##mmmmmmmnn#.','.######mmmmmmmnn#.','.#GMmmmmmmmmmnnn#.','.#GMXmXmmmmmmnn#..','.#GMmXmXmmmmmnn#..','..#mmmmmmmmmnnn#..','..#mmmmmmmmnnn#...','...##mmmmnnn##....','.....#######......'],
 ['....#...##...#....','...#G#.#GG#.#g#...','...#GG#GGgg#gg#...','...#GGGGGggggg#...','..#MMMMmmmmmmnn#..','..#MMMmmmmmmmnn#..','..#MMmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#Mmmmmmmmmmnn#..','..#mmmmmmmmmmnn#..','..#mmmmmmmmmmnn#..','..#mmmmmmmmmnnn#..','..#mmmmmmmmmnnn#..','...#mmmmmmmnnn#...','....##mmmmnn##....','......######......']))
neu('Hüterin Sylva',dict(Hhi=('#a9865a','#6f5236','#452f22'),Sst=HAUT3,Jjk=('#a8cf6a','#6a9c46','#3f6a35'),Cc=('#e8dcb0','#b0a070'),Gg=GH,Yy=('#fff0a8','#f0c050'),Ff=('#7a5a40','#523a2c'),Ll=('#c8e88a','#7fb850'),Dd=('#a9764c','#6a4628'),Zz=('#7fa04e','#54743a'),Q='#3a5230',Mmn=('#c8e88a','#7fb850','#4a7a3a'),Tt=('#c98a55','#8a5a36'),Aa=GH,Bb=('#d8ffa8','#8fd05a'),W='#ffffff',Uuv=('#c98a55','#8a5a36','#5c3a26'),Ppq='#5a4a34'),
 'blatt','lang',None,v=dict(breite=30,dx=6,hoch=5,hin=[('umhang',6,14),('hoerner',3,0)],vor=[('aststab',22,8)]),s=dict(breite=28,dx=6,hoch=5,hin=[('hoerner_s',4,-1)],vor=[('umhang_s',11,14),('aststab',0,8)]),r=dict(breite=30,dx=6,hoch=5,hin=[('hoerner',3,0)],vor=[('umhang_r',7,14),('aststab',0,8,1)],kopf_oben=True))
neu('Sturmwächter Kael',dict(Hhi=('#ffffff','#e8ecf4','#aab4cc'),Sst=HAUT2,Mmn=('#ffe86a','#e8b82e','#a87a1a'),Uuv=('#7f8cab','#55617f','#363f58'),Jjk=('#7f8cab','#55617f','#363f58'),Gg=GH,Yy=('#fff27a','#ffd35a'),Ff=('#5a5468','#3a3548'),Ll=('#fff27a','#e8b82e'),Ww=('#ffffff','#b9c7d6'),Dd=('#8a6a4a','#5a4230'),Zz=('#6a7490','#454e68'),Q='#2c3348',Cc=('#d8dcea','#9aa4be'),Ppq='#3a4258'),
 'lamellen','igel','stirnband',be='rock',v=dict(breite=32,dx=7,hoch=3,hin=[('umhang',7,14)],vor=[('blitz',24,16)]),s=dict(breite=26,dx=6,hoch=3,vor=[('umhang_s',11,14),('blitz',0,16)]),r=dict(breite=32,dx=8,hoch=3,vor=[('umhang_r',9,14),('blitz',0,16)],kopf_oben=True))
P['Sturmwächter Kael']['f'].update(Y=hx('#fff27a'))
neu('Nebelweberin Yssa',dict(Hhi=('#efe6ff','#c4b4e4','#8a78b4'),Sst=('#f6e4ea','#d8b8c8','#a888a4'),Mmn=('#6a5a96','#43376a','#2a2148'),Jjk=('#6a5a96','#43376a','#2a2148'),Gg=('#a8ffc8','#4fc884'),Yy=('#d8ffe4','#7ff0a8'),Xx=('#3c3354','#211a34'),Ff=('#4a4068','#2a2340'),Bb=('#d8ffe4','#7ff0a8'),W='#ffffff',Dd=('#8a7ab0','#54467c'),Ll=('#efe6ff','#b4a4dc'),Cc=('#8a7ab0','#54467c'),Zz=('#54467c','#332a54'),Q='#1c1630'),
 'robe','glatze','kapuze',v=dict(breite=30,dx=5,vor=[('federkragen',5,14),('spindel',22,15)]),s=dict(breite=26,dx=7,vor=[('federkragen_s',8,14),('spindel',0,15)]),r=dict(breite=30,dx=7,vor=[('federkragen',7,14),('spindel',0,15)],kopf_oben=True))
P['Nebelweberin Yssa']['f'].update(e=hx('#3f9a6a'))
neu('Wächter der Krone',dict(Hhi=WEISSH,Sst=HAUT,Mmn=('#ffffff','#dfe4f2','#98a4c4'),Uuv=('#ffffff','#dfe4f2','#98a4c4'),Jjk=('#ffffff','#dfe4f2','#98a4c4'),Gg=GH,Yy=('#fff6c0','#ffd35a'),Xx=('#54607f','#3a4460'),Ff=('#98a4c4','#5f6a8a'),Ll=GH,Ww=('#ffffff','#b9c7d6'),Dd=('#7a86a8','#4a5474'),Zz=('#4a5a94','#2c3868'),Q='#1c2448',Ppq='#5f6a8a',Cc=GH),
 'lamellen','glatze','kronenhelm',be='rock',v=dict(breite=34,dx=8,hoch=5,hin=[('umhang',8,14)],vor=[('hellebarde',25,3),('schild',0,20)]),s=dict(breite=29,dx=8,hoch=5,vor=[('umhang_s',13,14),('hellebarde_s',0,3),('schild_s',5,20)]),r=dict(breite=34,dx=8,hoch=5,vor=[('umhang_r',9,14),('hellebarde',0,3,1),('schild',23,20,1)],kopf_oben=True))
P['Wächter der Krone']['f'].update(P=hx('#6a7fd0'),p=hx('#3c4c98'),q=hx('#252f68'),e=hx('#ffd35a'))
if __name__=='__main__':
    import sys
    for n in NAMEN:
        for r in 'vsr':
            try: ansicht(n,r)
            except KeyError as e: print(e)
    tafel(NAMEN,S=5,sp=1,grund=(160,200,170))
