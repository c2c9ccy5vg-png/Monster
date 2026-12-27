"""Die 16 Leute des Felsenpasses"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
NAMEN=[]
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
PELZ=('#ffffff','#e2ddd6','#b3aab0'); PELZB=('#d9b48a','#a87c56','#6f4c38'); STAHL=('#c4ccda','#8a93a6','#545d72'); HOLZF=('#a9764c','#6a4628'); STIEF=('#7a5a4a','#4a342f'); GRAN=('#c6c2d0','#9691a6','#6d6a82'); ORA=('#ffb45a','#ee7f2e','#a84e1f'); EISB=('#7fb0dc','#3f74b4','#2b4f86'); HAND=('#5a5f7a','#3d4160'); GOLD_=('#ffe08a','#d99a35')
pk=dict(Ppq='#4a4f6a',Ff=STIEF,Gg=HAND)
neu('Bergwacht Silke',dict(Hhi=BLOND,Sst=HAUT,Jjk=ORA,Vvx=PELZ,Yy=('#fff6cf','#ffd35a'),Mmn=STAHL,Xx=('#3d4160','#2b2e48'),Bb=('#d6f2ff','#7fc4e8'),Dd=HOLZF,Ww=PELZ[:2],Ll=STAHL[:2],**pk),
 'parka','bob','brille_stirn',v=dict(breite=26,dx=7,vor=[('laterne',0,18)]),s=dict(breite=22,dx=4,vor=[('laterne',0,18)]),r=dict(breite=26,dx=1,vor=[('laterne',19,18)]))
P['Bergwacht Silke']['f'].update(Y=hx('#fff6cf'))
neu('Steinmetz Gorm',dict(Hhi=GRAU,Sst=HAUT2,Mmn=('#8a93a6','#626b82','#434b62'),Uuv=('#aab2c6','#7a8399','#535c74'),Gg=('#b98a5c','#7f5a3e'),Yy=MESSING,Jjk=('#8a93a6','#626b82','#434b62'),Cc=('#fff6e6','#d6c4a8'),Ppq='#4a4456',Ff=STIEF,Dd=HOLZF,Ll=STAHL[:2],Ww=('#dfe6ee','#8a93a6')),
 'lederschuerze','kurz','wollmuetze','rausche',v=dict(breite=26,vor=[('hammer',17,17)]),s=dict(breite=24,dx=5,vor=[('hammer',0,17)]),r=dict(breite=26,dx=8,vor=[('hammer',0,17)]))
neu('Kletterin Mai',dict(Hhi=BRAUN,Sst=HAUT2,Mmn=('#f0a0c0','#d05a86','#8a3558'),Jjk=('#7fe0d0','#36a89c','#1f6e6c'),Cc=('#fff6e6','#d6c4a8'),Yy=('#fff6cf','#ffd35a'),Xx=('#f4d08a','#b98a4a'),Dd=HOLZF,Ww=STAHL[:2],Ppq='#4a4f6a',Ff=STIEF,Gg=HOLZF),
 'riemen','zopf','stirnband',v=dict(breite=27,dx=0,hoch=1,vor=[('seil',3,14),('eispickel',18,12)]),s=dict(breite=26,dx=7,hoch=1,vor=[('eispickel',0,12)]),r=dict(breite=27,dx=8,hoch=1,vor=[('eispickel',0,12),('seil_um',12,15)]))
neu('Alter Wirt',dict(Hhi=WEISSH,Sst=HAUT,Jjk=('#8a6a5a','#5f4640','#3f2e2c'),Aa=('#fff6e6','#dcccb0'),Vvx=('#fff6e6','#e4d6bc','#b5a489'),Kkz=('#8a6a5a','#5f4640','#3f2e2c'),Cc=('#e0b070','#a8743c'),Uu=('#fffbe0','#ffe8a0'),Ppq='#4a3f3a',Gg=MESSING,Ff=STIEF,Yy=MESSING,Dd=HOLZF,Ll=('#8a6a5a','#3f2e2c')),
 'marta','kranz',None,'schnauzer',v=dict(breite=22,dx=4,vor=[('krug',0,20)]),s=dict(breite=22,dx=4,vor=[('krug',0,20)]),r=dict(breite=22,dx=0,vor=[('krug',15,20,1)]))
neu('Kletterer Gus',dict(Hhi=ROTH,Sst=HAUT,Mmn=('#ffe08a','#e0a83c','#96702a'),Uuv=('#fff6cf','#ffd35a','#b98a2a'),Jjk=EISB,Vvx=PELZB,Yy=('#ffe08a','#d99a35'),Xx=('#c98a5a','#8a5a3a'),Ww=STAHL[:2],Zz=('#8fb87a','#5a8a52'),Dd=HOLZF,**pk),
 'parka','kurz','wollmuetze','stoppel',v=dict(breite=27,dx=0,hoch=1,vor=[('eispickel',18,12)]),s=dict(breite=30,dx=7,hoch=1,vor=[('eispickel',0,12),('rucksack_s',18,14)]),r=dict(breite=27,dx=8,hoch=1,vor=[('eispickel',0,12),('rucksack_r',11,14)]))
neu('Steinbeißer Ur',dict(Hhi=SCHW,Sst=HAUT3,Mmn=GRAN,Jjk=PELZB,Cc=HAUT3[:2],Yy=MESSING,Gg=LEDER,Ppq='#5a4a42',Ff=STIEF,Ww=GRAN[:2],x='#6d6a82',Vv=PELZB[:2]),
 'weste','mohawk',None,'rausche',v=dict(breite=26,vor=[('brocken',16,18)]),s=dict(breite=24,dx=5,vor=[('brocken',0,18)]),r=dict(breite=26,dx=7,vor=[('brocken',1,18)]))
neu('Bergwacht Ida',dict(Hhi=SCHW,Sst=HAUT4,Jjk=ORA,Vvx=PELZ,Yy=('#fff6cf','#ffd35a'),Mmn=STAHL,Xx=('#f4d08a','#b98a4a'),Dd=HOLZF,Ww=PELZ[:2],R='#ee7f2e',**pk),
 'parka','dutt',v=dict(breite=30,dx=1,vor=[('flagge',20,12,1)]),s=dict(breite=26,dx=7,vor=[('flagge',0,12)]),r=dict(breite=28,dx=8,vor=[('flagge',0,12)]))
P['Bergwacht Ida']['f'].update(Y=hx('#fff6cf'))
neu('Höhlenfex Bo',dict(Hhi=BRAUN,Sst=HAUT,Mmn=('#ffe08a','#dba43c','#96682a'),Uuv=('#dba43c','#b07d2c','#74501f'),Yy=('#fffbe0','#ffd35a'),Jjk=('#b08a6a','#7f5f4a','#543c32'),Ppq='#6a5148',Gg=MESSING,Ff=STIEF,Dd=HOLZF,Ww=STAHL[:2],Xx=('#d8b680','#a07a4a')),
 'latz','kurz','grubenhelm','stoppel',v=dict(breite=27,vor=[('seil_um',16,17)]),s=dict(breite=25,dx=6,vor=[('seil_um',0,17)]),r=dict(breite=27,dx=9,vor=[('seil_um',1,17)]))
neu('Geologin Mel',dict(Hhi=('#d08a5a','#9a5838','#653624'),Sst=HAUT,Jjk=('#a9b87a','#74864e','#4a5a36'),Cc=('#fff6e6','#d6c4a8'),Gg=GOLD_,Ppq='#6a5a4a',Ff=STIEF,o='#4a3f5a',w='#f2f6fa',Yy=MESSING,Dd=HOLZF,Bb=('#d6f2ff','#8fd0ea'),W='#ffffff',Zz=('#c98a5a','#8a5a3a'),Xx=('#7f9ac0','#55709c')),
 'mantel','dutt',None,None,('brille',),v=dict(breite=26,dx=1,vor=[('lupe',17,16)]),s=dict(breite=30,dx=6,vor=[('lupe',0,16),('rucksack_s',17,14)]),r=dict(breite=26,dx=7,vor=[('lupe',0,16),('rucksack_r',10,14)]))
P['Geologin Mel']['f'].update(d=hx('#4a3f5a'))
neu('Nebelläufer Kaspar',dict(Hhi=WEISSH,Sst=HAUT,Mmn=('#dfe6f0','#b3bfd2','#7f8ca8'),Jjk=('#dfe6f0','#b3bfd2','#7f8ca8'),Gg=('#8f9cba','#5f6c8c'),Ff=('#7f8ca8','#56607f'),Yy=('#f4feff','#bfeaf6'),Dd=('#9a8d86','#665b5c'),Cc=('#dfe6f0','#b3bfd2'),Ppq='#7f8ca8'),
 'robe','kurz','kapuze',v=dict(breite=26,dx=1,vor=[('stab',19,3)]),s=dict(breite=26,dx=7,vor=[('stab',0,3)]),r=dict(breite=26,dx=7,vor=[('stab',0,3)]))
neu('Felswache Urd',dict(Hhi=BLOND,Sst=HAUT,Mmn=GRAN,Uuv=STAHL,Zz=('#7fb0dc','#3f74b4'),Gg=('#9691a6','#6d6a82'),Jjk=EISB,Dd=LEDER,Ll=('#7fb0dc','#2b4f86'),Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Yy=('#ffffff','#dfe6f0'),Ppq='#2b4f86'),
 'lamellen','lang','helmbusch',be='rock',v=dict(breite=32,dx=6,hoch=4,vor=[('speer',24,5),('schild',0,20)]),s=dict(breite=29,dx=8,hoch=4,vor=[('speer',0,5),('schild_s',5,20)]),r=dict(breite=32,dx=8,hoch=4,vor=[('speer',0,5),('schild',20,20,1)]))
P['Felswache Urd']['f'].update(P=hx('#7fb0dc'),p=hx('#3f74b4'),q=hx('#2b4f86'),L=hx('#dfe6f0'),l=hx('#8a93a6'))
neu('Prüfer Stein',dict(Hhi=GRAU,Sst=HAUT2,Mmn=('#9691a6','#6d6a82','#46445a'),Uuv=EISB,Jjk=('#9691a6','#6d6a82','#46445a'),Cc=('#ffffff','#cfd8ea'),Gg=GOLD_,Ppq='#46445a',Ff=STIEF,o='#d99a35',w='#f2f6fa',Yy=('#dfe6ee','#97a3bd'),Dd=HOLZF,W='#fff6e6'),
 'mantel','kurz','fellhut','spitz',v=dict(breite=22,dx=4,vor=[('klemmbrett',0,19)]),s=dict(breite=24,dx=6,vor=[('klemmbrett',2,19)]),r={})
P['Prüfer Stein']['f'].update(d=hx('#6a4628'),V=hx('#8f7a6a'),v=hx('#665448'),x=hx('#443630'))
neu('Wächterin Berg',dict(Hhi=ROTH,Sst=HAUT,Mmn=PELZB,Gg=('#c4ccda','#8a93a6'),Jjk=('#7f5f4a','#5a4238','#3c2c28'),Dd=LEDER,Ll=('#c4ccda','#6d6a82'),Ff=STIEF,Ww=('#dfe6ee','#8a93a6'),Ppq='#5a4238',Yy=GOLD_,Vvx=PELZB,v='#545d72'),
 'lamellen','zoepfe',None,None,be='rock',v=dict(breite=29,dx=1,vor=[('axt',19,10,1)]),s=dict(breite=27,dx=8,vor=[('axt',1,10)]),r=dict(breite=29,dx=9,vor=[('axt',1,10)]))
neu('Kletterin Ea',dict(Hhi=SCHW,Sst=HAUT4,Mmn=('#c9a0f0','#8a5cc4','#5a3888'),Jjk=('#c9a0f0','#8a5cc4','#5a3888'),Vvx=PELZ,Yy=('#fff6cf','#ffd35a'),Xx=('#f4d08a','#b98a4a'),Dd=HOLZF,Ww=STAHL[:2],**pk),
 'parka','kurz','pelzkapuze',v=dict(breite=27,dx=0,hoch=1,vor=[('eispickel',18,12)]),s=dict(breite=26,dx=7,hoch=1,vor=[('eispickel',0,12)]),r=dict(breite=27,dx=8,hoch=1,vor=[('eispickel',0,12),('seil_um',12,15)]))
neu('Veteran Thal',dict(Hhi=WEISSH,Sst=HAUT2,Mmn=GRAN,Uuv=EISB,Gg=GOLD_,Jjk=('#6d6a82','#4d4a60','#343246'),Dd=LEDER,Ppq='#343246',Ll=STAHL[:2],Ff=STIEF,o='#1f1c2a',Ww=('#ffffff','#b9c7d6'),Yy=GOLD_,Zz=('#7fb0dc','#3f74b4'),Q='#2b4f86',Vvx=PELZ),
 'lamellen','kurz','fellhut','rausche',('augenklappe',),be='rock',v=dict(breite=27,dx=4,hoch=3,hin=[('umhang',4,14)],vor=[('stock',21,15)]),s=dict(breite=26,dx=5,hoch=3,vor=[('umhang_s',11,14),('stock',0,15)]),r=dict(breite=27,dx=5,hoch=3,vor=[('umhang_r',6,14),('stock',0,15)],kopf_oben=True))
neu('Felsvogt Granit',dict(Hhi=('#dcd8e4','#a39db4','#6d6a82'),Sst=HAUT2,Mmn=('#d2cedb','#9691a6','#5f5c74'),Jjk=('#4f7fb8','#2f5590','#1f3860'),Yy=GOLD_,Gg=('#8a5f48','#5f3f33'),Ppq='#46445a',Ff=('#8a879e','#55526a'),Dd=HOLZF,Ww=('#e8e5ee','#a9a4b8'),v='#6d6a82',Uuv=('#8a879e','#6d6a82','#46445a')),
 'granit','kranz',None,'voll',v=dict(breite=32,dx=1,hoch=2,vor=[('steinhammer',19,8)]),s=dict(breite=28,dx=9,hoch=2,vor=[('steinhammer',0,8)]),r=dict(breite=32,dx=12,hoch=2,vor=[('steinhammer',0,8)]))
P['Felsvogt Granit']['f'].update(v=hx('#6d6a82'))
if __name__=='__main__':
    import sys
    for n in NAMEN:
        for r in 'vsr':
            try: ansicht(n,r)
            except KeyError as e: print(e)
    tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])],S=5,sp=2,grund=(206,219,234))
