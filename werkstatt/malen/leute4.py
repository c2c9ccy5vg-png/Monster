"""Die 18 Leute des Aschekraters"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
NAMEN=[]
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
STAHL=('#c4ccda','#8a93a6','#545d72'); KUPF=('#f7b07c','#cf7c4c','#955038'); LEDS=('#8a5f48','#5f3f33','#402a26'); HOLZF=('#a9764c','#6a4628'); STIEF=('#6a5a62','#43363f'); FEU=dict(R='#e8602a',r='#ff9434',Yy=('#ffd35a','#ff9434'),W='#fff6c0')
neu('Schmiedin Runa',dict(Hhi=ROTH,Sst=HAUT2,Mmn=('#e8602a','#b8432c','#7a2a2a'),Uuv=KUPF,Gg=LEDS[:2],Yy=MESSING,Jjk=('#f7efdc','#ddceb0','#a8977a'),Cc=('#f7efdc','#d6c4a8'),Ppq='#4a4456',Ff=STIEF,Dd=HOLZF,Ll=('#8a93a6','#545d72'),Ww=('#ffffff','#b9c7d6')),
 'lederschuerze','zopf','bandana',v=dict(breite=26,vor=[('hammer',17,17)]),s=dict(breite=24,dx=5,vor=[('hammer',0,17)]),r=dict(breite=26,dx=8,vor=[('hammer',0,17)]))
neu('Aschegräber Tom',dict(Hhi=GRAU,Sst=HAUT,Mmn=('#ffe08a','#dba43c','#96682a'),Uuv=('#dba43c','#b07d2c','#74501f'),Yy=('#fffbe0','#ffd35a'),Jjk=('#a79aa8','#776b7c','#544a5c'),Ppq='#6a5a4a',Gg=MESSING,Ff=STIEF,Dd=HOLZF,Ww=('#dfe6ee','#9aa6b8')),
 'latz','kurz','grubenhelm','voll',v=dict(breite=28,dx=9,vor=[('spitzhacke',0,14)]),s=dict(breite=27,dx=8,vor=[('spitzhacke',0,14)]),r=dict(breite=28,dx=1,vor=[('spitzhacke',18,14,1)]))
neu('Wirtin Cara',dict(Hhi=SCHW,Sst=HAUT3,Jjk=('#c94b5f','#983548','#662436'),Aa=('#fff6e6','#dcccb0'),Vvx=('#fff6e6','#e4d6bc','#b5a489'),Kkz=('#c94b5f','#983548','#662436'),Cc=('#ffe08a','#d99a35'),Ppq='#983548',Gg=MESSING,Ff=STIEF,Yy=('#ffd35a','#d98a2c'),Dd=HOLZF,Ll=('#c94b5f','#662436')),
 'marta','dutt',v=dict(breite=24,vor=[('tablett',13,18)]),s=dict(breite=25,dx=7,vor=[('tablett',0,18)]),r=dict(breite=24,dx=6,vor=[('tablett',0,18)]))
neu('Bote Nils',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#74b0e0','#3f7fc0','#28528a'),Uuv=('#ffe08a','#d99a35','#94622a'),Jjk=('#74b0e0','#3f7fc0','#28528a'),Cc=('#ffffff','#d5dcea'),Ppq='#44506a',Gg=LEDER,Ff=STIEF,Ww=('#ffffff','#d5dcea'),R='#d9434a'),
 'riemen','kurz','matrose',be='kurz',v=dict(breite=24,hin=[],vor=[('brief',14,18)]),s=dict(breite=22,dx=4,vor=[('brief',0,18)]),r=dict(breite=24,dx=6,vor=[('brief',0,18)]))
neu('Schmied Balu',dict(Hhi=SCHW,Sst=HAUT4,Gg=LEDS[:2],Yy=MESSING,Jjk=('#a8714f','#7f4f3a','#5a3730'),Cc=('#a8714f','#7f4f3a'),Ppq='#4a4456',Ff=STIEF,Dd=HOLZF,Ll=('#8a93a6','#545d72'),Mmn=KUPF),
 'lederschuerze','glatze','stirnband','voll',v=dict(breite=26,vor=[('hammer',17,17)]),s=dict(breite=24,dx=5,vor=[('hammer',0,17)]),r=dict(breite=26,dx=8,vor=[('hammer',0,17)]))
neu('Glühfaust Ren',dict(Hhi=('#ffcf6a','#f0803a','#b8432c'),Sst=HAUT2,Mmn=('#c94b41','#8c2f36','#5a2030'),Jjk=('#5a5266','#3b3446','#28222f'),Cc=('#d98a55','#a35d3c'),Ppq='#3b3446',Gg=('#e8602a','#a8372a'),Ff=STIEF,**FEU),
 'reissjacke','igel','stirnband',v=dict(breite=32,dx=7,hoch=2,vor=[('flamme',1,17),('flamme',24,17)]),s=dict(breite=24,dx=6,hoch=2,vor=[('flamme',1,17)]),r=dict(breite=32,dx=7,hoch=2,vor=[('flamme',1,17),('flamme',24,17)]))
neu('Kohle-Kim',dict(Hhi=SCHW,Sst=HAUT,Mmn=('#8a8198','#5a5268','#3a3446'),Uuv=('#b0a6bc','#776b86','#4e4459'),Jjk=('#e8c070','#b98a40','#7a5a2c'),Ppq='#4a4456',Gg=MESSING,Ff=STIEF,Dd=HOLZF,Ww=('#8a8198','#4a4356')),
 'latz','bob','wollmuetze',v=dict(breite=25,dx=0,vor=[('schaufel',18,13)]),s=dict(breite=24,dx=6,vor=[('schaufel',0,13)]),r=dict(breite=25,dx=7,vor=[('schaufel',0,13)]))
neu('Aschejäger Vito',dict(Hhi=GRAU,Sst=HAUT2,Mmn=('#8f8496','#665b70','#443b4e'),Uuv=('#e8602a','#a8372a','#6a2424'),Jjk=('#776b7c','#544a5c','#372f40'),Cc=('#c9b8a4','#8f7c6c'),Ppq='#4a3f3a',Gg=LEDER,Ff=STIEF,D='#8a93a6',d='#545d72',w='#e6e9f2',Yy=MESSING),
 'mantel','kurz','reiterhut','spitz',v=dict(breite=27,dx=7,hoch=2,vor=[('bogen',0,9,1)]),s=dict(breite=26,dx=7,hoch=2,vor=[('bogen',0,9,1)]),r=dict(breite=27,dx=1,hoch=2,vor=[('bogen',19,9)]))
neu('Funkenfee Zoe',dict(Hhi=('#fff0a0','#f5b83d','#c9742a'),Sst=HAUT,Jjk=('#ffb36a','#ea6a3a','#a83a34'),Gg=MESSING,Ff=('#ffffff','#d6c4a8'),Yy=('#fffbe0','#ffd35a'),Dd=('#c99a62','#8a6340'),W='#fff6c0',Rr=('#ff9434','#e8602a')),
 'robe','zoepfe',v=dict(breite=26,dx=1,vor=[('stern_stab',19,3)]),s=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]),r=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]))
neu('Rastwirt Toma',dict(Hhi=GRAU,Sst=HAUT2,Mmn=('#ffd79a','#d99a55','#96602f'),Yy=MESSING,Jjk=('#9fb87a','#6f8a52','#4a5f3a'),Cc=('#fff6e6','#d6c4a8'),Gg=('#d98a55','#a35d3c'),Ff=STIEF,Aa=('#fff6e6','#d6c4a8'),Vvx=('#fff6e6','#e4d6bc','#b5a489'),Ppq='#5f5040'),
 'robe','kranz','turban','rausche',v=dict(breite=25,vor=[('kanne',15,18)]),s=dict(breite=24,dx=6,vor=[('kanne',0,18,1)]),r=dict(breite=25,dx=7,vor=[('kanne',0,18,1)]))
neu('Karawanenführerin Iyla',dict(Hhi=SCHW,Sst=HAUT3,Mmn=('#f0a04a','#cf7430','#8c4824'),Gg=MESSING,Yy=('#ffe08a','#d99a35'),Jjk=('#7fb8c8','#4a8a9e','#2f5f74'),Cc=('#fff6e6','#d6c4a8'),Ppq='#8a7452',Ff=STIEF,Dd=('#c99a62','#8a6340'),W='#fffbe0'),
 'ove','lang','turban',v=dict(breite=27,dx=1,vor=[('hirtenstab',19,3,1)]),s=dict(breite=26,dx=7,vor=[('hirtenstab',0,3)]),r=dict(breite=27,dx=8,vor=[('hirtenstab',0,3)]))
neu('Glutwache Zed',dict(Hhi=ROTH,Sst=HAUT,Mmn=STAHL,Uuv=KUPF,Zz=('#ff9434','#d9402a'),Gg=('#8a93a6','#545d72'),Jjk=('#5a5266','#3b3446','#28222f'),Dd=LEDER,Ppq='#8c2f36',Ll=('#8a93a6','#545d72'),Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Y='#e8602a'),
 'lamellen','kurz','helmbusch',be='rock',v=dict(breite=32,dx=6,hoch=4,vor=[('speer',24,5),('schild',0,20)]),s=dict(breite=29,dx=8,hoch=4,vor=[('speer',0,5),('schild_s',5,20)]),r=dict(breite=32,dx=8,hoch=4,vor=[('speer',0,5),('schild',20,20,1)]))
P['Glutwache Zed']['f'].update(P=hx('#c94b41'),p=hx('#8c2f36'),q=hx('#5a2030'),L=hx('#ffd35a'),l=hx('#ff9434'))
neu('Prüferin Ash',dict(Hhi=WEISSH,Sst=HAUT4,Jjk=('#8a7f9a','#5f5470','#3e354c'),Cc=('#ff9434','#c9502a'),Gg=('#ff9434','#c9502a'),Ppq='#3e354c',Ff=STIEF,o='#d99a35',w='#f2f6fa',Yy=('#dfe6ee','#97a3bd'),Dd=HOLZF,Ww=('#fff6e6','#d6c4a8')),
 'mantel','bob',None,None,('brille',),v=dict(breite=22,dx=4,vor=[('klemmbrett',0,19)]),s=dict(breite=24,dx=6,vor=[('klemmbrett',2,19)]))
P['Prüferin Ash']['f'].update(d=hx('#6a4628'))
neu('Wächter Korr',dict(Hhi=SCHW,Sst=HAUT2,Mmn=KUPF,Uuv=STAHL,Zz=('#c94b41','#8c2f36'),Gg=KUPF[:2],Jjk=('#6a4a40','#4a3230','#302024'),Dd=LEDER,Ppq='#4a3230',Ll=KUPF[:2],Ff=STIEF,Ww=('#dfe6ee','#8a93a6'),v='#545d72'),
 'lamellen','kurz','helmbusch','voll',be='rock',v=dict(breite=27,dx=1,hoch=4,vor=[('axt',18,10,1)]),s=dict(breite=26,dx=7,hoch=4,vor=[('axt',1,10)]),r=dict(breite=27,dx=8,hoch=4,vor=[('axt',1,10)]))
neu('Schmiedin Fee',dict(Hhi=('#ffb3d0','#e0708f','#9c4464'),Sst=HAUT,Mmn=('#8a93a6','#5f687c','#3e4558'),Xx=('#6a4a40','#4a3230'),Bb=('#fff0b0','#ff9434'),Gg=LEDS[:2],Yy=MESSING,Jjk=('#8fd0c4','#4f9a90','#326660'),Cc=('#fff6e6','#d6c4a8'),Ppq='#4a4456',Ff=STIEF,Dd=HOLZF,Ll=('#8a93a6','#545d72'),Ww=('#dfe6ee','#8a93a6')),
 'lederschuerze','bob','brille_stirn',v=dict(breite=24,vor=[('zange',16,17)]),s=dict(breite=24,dx=5,vor=[('zange',0,17)]),r=dict(breite=24,dx=6,vor=[('zange',0,17)]))
neu('Veteran Drax',dict(Hhi=GRAU,Sst=HAUT2,Mmn=STAHL,Gg=('#8a93a6','#545d72'),Jjk=('#8c2f36','#662436','#431a2a'),Dd=LEDER,Ppq='#3b3446',Ll=('#8a93a6','#545d72'),Ff=STIEF,o='#1f1c2a',Ww=('#ffffff','#b9c7d6'),Yy=MESSING,Zz=('#c94b41','#8c2f36'),Q='#5a2030'),
 'lamellen','kurz',None,'voll',('augenklappe',),be='rock',v=dict(breite=26,dx=4,hin=[('umhang',4,14)],vor=[('saebel',17,18)]),s=dict(breite=26,dx=4,vor=[('umhang_s',10,14),('saebel',12,19)]),r=dict(breite=26,dx=4,vor=[('umhang_r',5,14)],kopf_oben=True))
neu('Kraterhexe Glut',dict(Hhi=('#ffd35a','#ff7a34','#c43a2a'),Sst=HAUT2,Mmn=('#6a4a6a','#45304c','#2b1f33'),Gg=('#ff9434','#d9502a'),Yy=('#fff6c0','#ffd35a'),Jjk=('#6a4a6a','#45304c','#2b1f33'),Ff=STIEF,Ww=('#c4ccda','#8a93a6'),Zz=('#ffd35a','#ff7a34'),Q='#c43a2a',Dd=HOLZF),
 'robe','lang','hexenhut',v=dict(breite=30,dx=5,hoch=9,hin=[('umhang',5,14)],vor=[('kelle',23,10)]),s=dict(breite=28,dx=7,hoch=9,vor=[('kelle',1,10),('umhang_s',13,14)]),r=dict(breite=30,dx=7,hoch=9,vor=[('kelle',0,10),('umhang_r',8,14)],kopf_oben=True))
neu('Wächter Bram',dict(Hhi=SCHW,Sst=HAUT4,Jjk=('#ffffff','#e6e0dc','#b0a29c'),Gg=MESSING,Yy=('#fff6cf','#f0c050'),Ll=('#ff9a5c','#c9502a'),Ff=('#6a5a62','#43363f'),Dd=HOLZF,Ww=('#c4ccda','#8a93a6'),Mmn=('#ff9a5c','#c9502a','#8c2f24')),
 'waechter','glatze','stirnband','voll',v=dict(breite=26,vor=[('hammer',17,17)]),s=dict(breite=24,dx=5,vor=[('hammer',0,17)]),r=dict(breite=26,dx=8,vor=[('hammer',0,17)]))
if __name__=='__main__':
    import sys
    for n in NAMEN:
        for r in 'vsr':
            try: ansicht(n,r)
            except KeyError as e: print(e)
    tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])],S=5,sp=2,grund=(176,160,160))
