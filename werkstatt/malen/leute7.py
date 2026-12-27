"""Die 16 Leute der Liga"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
NAMEN=[]
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
GOLDF=('#fff0a8','#ffd35a','#d99a35'); MARM=('#ffffff','#ebe4f0','#b7a9c8'); VIOL=('#c39cf0','#8a5cc8','#553488'); NACHT=('#5f7fc0','#34508f','#1d3060'); STAHL=('#c4ccda','#8a93a6','#545d72'); HOLZF=('#a9764c','#6a4628'); STIEF=('#6a5a72','#43364f'); GH=('#ffe08a','#d99a35')
neu('Torwächterin Vala',dict(Hhi=('#5a4a6a','#3a2c48','#261c32'),Sst=HAUT3,Mmn=GOLDF,Uuv=MARM,Zz=VIOL[:2],Gg=('#ffe08a','#d99a35'),Jjk=VIOL,Dd=('#8a5cc8','#553488'),Ll=GH,Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Yy=('#ffffff','#ffe08a'),Ppq='#553488'),
 'lamellen','lang','helmbusch',be='rock',v=dict(breite=32,dx=6,hoch=4,vor=[('speer',24,5),('schild',0,20)]),s=dict(breite=29,dx=8,hoch=4,vor=[('speer',0,5),('schild_s',5,20)]),r=dict(breite=32,dx=8,hoch=4,vor=[('speer',0,5),('schild',20,20,1)]))
P['Torwächterin Vala']['f'].update(P=hx('#c39cf0'),p=hx('#8a5cc8'),q=hx('#553488'),L=hx('#fff0a8'),l=hx('#d99a35'))
neu('Chronist Aldo',dict(Hhi=WEISSH,Sst=HAUT,Jjk=VIOL,Gg=GH,Ff=STIEF,Yy=GH,Dd=HOLZF,o='#d99a35',w='#f2f6fa',Bb=('#8a5cc8','#553488'),W='#fff6e6',Cc=MARM[:2],Mmn=VIOL,Aa=('#fff6e6','#d6c4a8')),
 'robe','kranz',None,'rausche',('brille',),v=dict(breite=28,vor=[('buch',14,18)]),s=dict(breite=24,dx=6,vor=[('buch_s',1,18)]),r=dict(breite=22,dx=2))
P['Chronist Aldo']['f'].update({c:hx(q) for c,q in dict(B='#d99a35',b='#94602a',w='#e8dcc4',d='#94602a').items()})
neu('Heilerin Sona',dict(Hhi=('#c98a5a','#96603c','#643c28'),Sst=HAUT4,Mmn=MARM,Jjk=MARM,Gg=('#7fd0a0','#3f9a70'),Ff=('#c8b8a8','#8a7a70'),Yy=('#7fd0a0','#3f9a70'),Dd=('#e8d8b8','#b09468'),W='#ffffff',Bb=('#a8f0c0','#4fb880')),
 'robe','lang','kopftuch',v=dict(breite=26,dx=1,vor=[('stern_stab',19,3)]),s=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]),r=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]))
def ausbilder(n,haut,haar,h,farbe,bei,**mehr):
    """alle fuenf tragen denselben Wappenrock, jeder in der Farbe seines Elements"""
    f=dict(Hhi=haar,Sst=haut,Jjk=MARM,Cc=MARM[:2],Gg=GH,Yy=GH,Ppq=farbe[1],Ff=('#ffffff','#c8bdd6'),Mmn=MARM,Ll=farbe[:2],Aa=MARM[:2],Uu=farbe[:2],Vvx=farbe,Ww=('#ffffff','#d5dcea'),Dd=HOLZF,Bb=(farbe[0],farbe[1]),Xx=farbe[1:]); f.update(mehr); d=dict(bei); neu(n,f,d.pop('koerper','wappenrock'),h,d.pop('hut',None),d.pop('bart',None),(),**d); P[n]['f'].update({c:hx(q) for c,q in zip('Ppq',farbe)})
FLA=dict(R='#e8602a',r='#ff9434',Yy=('#ffd35a','#ff9434'),W='#fff6c0')
ausbilder('Feuer-Ausbilderin Rana',HAUT2,('#ffb04a','#ea6a2e','#a83a24'),'zopf',('#ff9a5a','#e05a2e','#96341f'),dict(v=dict(breite=26,vor=[('flamme',17,16)]),s=dict(breite=24,dx=5,vor=[('flamme',0,16)]),r=dict(breite=26,dx=8,vor=[('flamme',1,16)])),**FLA)
ausbilder('Wasser-Ausbilder Fynn',HAUT,BLOND,'scheitel',('#8fd8f4','#3f9cd4','#28649a'),dict(v=dict(breite=26,vor=[('kugel',17,18)]),s=dict(breite=24,dx=6,vor=[('kugel',0,18)]),r=dict(breite=26,dx=8,vor=[('kugel',0,18)])),W='#ffffff',Bb=('#a8e8fa','#4fa8dc'))
ausbilder('Pflanzen-Ausbilderin Mai',HAUT2,BRAUN,'lang',('#a8e08a','#5fae5a','#35783f'),dict(v=dict(breite=26,vor=[('kraeuter',17,18)]),s=dict(breite=24,dx=6,vor=[('kraeuter',0,18)]),r=dict(breite=26,dx=8,vor=[('kraeuter',0,18)])))
ausbilder('Elektro-Ausbilder Dax',HAUT3,('#fff4a0','#f5cf3a','#b98a1f'),'igel',('#ffe86a','#e8b82e','#a87a1a'),dict(v=dict(breite=25,vor=[('blitz',18,17)]),s=dict(breite=23,dx=5,vor=[('blitz',0,17)]),r=dict(breite=25,dx=7,vor=[('blitz',1,17)])),Yy=('#fffbd0','#5fd0f0'))
P['Elektro-Ausbilder Dax']['f'].update(Y=hx('#fff27a'))
ausbilder('Gestein-Ausbilder Bor',HAUT4,SCHW,'glatze',('#d8b48a','#a07a54','#684c36'),dict(koerper='granit',bart='voll',v=dict(breite=28,dx=1,vor=[('brocken',19,18)]),s=dict(breite=26,dx=7,vor=[('brocken',0,18)]),r=dict(breite=28,dx=9,vor=[('brocken',1,18)])),Mmn=('#e0c8a8','#b0906c','#74583f'),x='#74583f',Ww=('#d8ccc0','#a09080'))
neu('Meisterin Aria',dict(Hhi=('#f0a8c8','#cf6f9c','#8f4068'),Sst=HAUT,Jjk=('#ffd0e4','#f08fb8','#b4557f'),Gg=GH,Yy=('#ffffff','#ffe08a'),Ff=('#ffffff','#e0b0c8'),W='#ffffff',X='#f08fb8',Aa=MARM[:2],Cc=MARM[:2],Vvx=MARM,Bb=('#ffd0e4','#f08fb8')),
 'robe','dutt',v=dict(breite=34,dx=8,vor=[('faecher',23,14),('faecher',0,14)]),s=dict(breite=28,dx=8,vor=[('faecher',0,14)]),r=dict(breite=34,dx=8,vor=[('faecher',23,14),('faecher',0,14)]))
neu('Meister Kwon',dict(Hhi=SCHW,Sst=HAUT2,Jjk=('#ffffff','#e6e0ea','#a79cb8'),Cc=('#3a3450','#231f34'),Dd=('#3a3450','#1f1b2e'),Ppq='#cfc6da',Ff=('#e0a070','#b87848'),Mmn=('#5a4a8a','#3f3268','#282044'),Gg=GH,Yy=GH),
 'gi','kurz','stirnband','spitz')
neu('Meisterin Vega',dict(Hhi=('#d8f4ff','#9fcbe8','#5f8ab4'),Sst=HAUT,Jjk=NACHT,Cc=('#dff2ff','#8fc4e8'),Gg=('#8fc4e8','#4f8ac4'),Ppq='#1d3060',Ff=('#4a5f8a','#2b3a60'),o='#5fd0f0',w='#ffffff',Yy=('#dff2ff','#8fc4e8'),Dd=('#4a5f8a','#2b3a60'),W='#dff2ff'),
 'mantel','bob',None,None,('brille',),v=dict(breite=22,dx=4,vor=[('klemmbrett',0,19)]),s=dict(breite=24,dx=6,vor=[('klemmbrett',2,19)]))
P['Meisterin Vega']['f'].update(d=hx('#2f7fb4'))
neu('Meister Oberon',dict(Hhi=('#e0a04a','#a86a28','#6c401c'),Sst=HAUT,Mmn=VIOL,Uuv=GOLDF,Jjk=VIOL,Cc=MARM[:2],Gg=GH,Yy=('#fff0a8','#ffd35a'),Ppq='#3b2263',Ff=('#5a4a6a','#2b2038'),Dd=HOLZF),
 'show','kurz','zylinder','schnauzer',v=dict(breite=30,dx=6,hoch=5,vor=[('arm_aus',3,11),('arm_aus',19,11,1)]),s=dict(breite=20,dx=1,hoch=5),r=dict(breite=22,dx=2,hoch=5))
neu('Champion Vera',dict(Hhi=('#7a5a8a','#4a3460','#2e2042'),Sst=HAUT2,Jjk=('#ffffff','#f0eaf4','#b7a9c8'),Cc=VIOL[:2],Gg=GOLDF[:2],Yy=('#ffffff','#fff0a8'),Ppq='#4a3460',Ff=('#ffe08a','#d99a35'),Zz=('#ffffff','#e6ddee'),Q='#b7a9c8',Mmn=GOLDF,Dd=HOLZF,Ll=GH,Uu=GOLDF[:2],Ww=('#ffffff','#e6ddee')),
 'kapitaen','lang','lorbeer',v=dict(breite=26,dx=4,hin=[('umhang',4,14)]),s=dict(breite=24,dx=1,vor=[('umhang_s',7,14)]),r=dict(breite=26,dx=4,vor=[('umhang_r',5,14)],kopf_oben=True))
neu('Wächter Osk',dict(Hhi=WEISSH,Sst=HAUT4,Jjk=('#ffffff','#ece6f0','#a99cba'),Gg=GH,Yy=('#fff6cf','#f0c050'),Ll=('#c39cf0','#7a4cb8'),Ff=('#6a5a72','#43364f'),Mmn=VIOL),
 'waechter','glatze','stirnband','rausche',v=dict(breite=27,dx=1,vor=[('schluessel',19,4)]),s=dict(breite=26,dx=7,vor=[('schluessel',0,4)]),r=dict(breite=27,dx=8,vor=[('schluessel',0,4)]))
neu('Archivarin Wesa',dict(Hhi=GRAU,Sst=HAUT,Jjk=('#9a7ab8','#6a4c88','#45305c'),Cc=('#fff6e6','#d6c4a8'),Gg=GH,Ppq='#45305c',Ff=STIEF,o='#8a5a2c',w='#f2f6fa',Yy=GH,Bb=('#5f9ac4','#38648a'),Zz=('#c9706a','#8f4044'),W='#fff6e6',Dd=HOLZF),
 'mantel','dutt',None,None,('brille',),v=dict(breite=26,vor=[('buecher',16,17)]),s=dict(breite=25,dx=6,vor=[('buecher',0,17)]),r=dict(breite=26,dx=8,vor=[('buecher',0,17)]))
P['Archivarin Wesa']['f'].update(w=hx('#e0d0b4'))
neu('Hera',dict(Hhi=('#ffffff','#e4ecfa','#a9b8dc'),Sst=HAUT,Jjk=('#6a7fd0','#3c4c98','#252f68'),Yy=('#fff6c0','#ffe08a'),Gg=GH,Ff=('#c8d4f0','#8a9acc'),Zz=('#ffffff','#e4ecfa'),Q='#a9b8dc',Mmn=GOLDF,Dd=('#fff6c0','#ffe08a'),Bb=('#fffbe0','#ffe9a0'),W='#ffffff'),
 'sterne','lang','stirnband',v=dict(breite=28,dx=5,hin=[('umhang',5,15)],vor=[('glas',0,18)]),s=dict(breite=26,dx=5,vor=[('umhang_s',11,15),('glas',1,18)]),r=dict(breite=28,dx=5,vor=[('umhang_r',6,15)],kopf_oben=True))
if __name__=='__main__':
    import sys
    for n in NAMEN:
        for r in 'vsr':
            try: ansicht(n,r)
            except KeyError as e: print(e)
    tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])],S=5,sp=2,grund=(160,200,170))
