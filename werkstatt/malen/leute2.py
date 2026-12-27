"""Die 15 Leute der Kristallkueste"""
from baukasten import *
import baukasten as BK
BLOND=('#f6dc98','#dcae58','#a87c38'); ROTH=('#e0855a','#b3563a','#7a3329'); SCHW=('#5a5468','#36324a','#232032'); WEISSH=('#ffffff','#dde2ec','#a5aec2'); GRAU=('#dfe0e8','#aeb2c2','#7a7f94'); BRAUN=('#a9764c','#7c5033','#553322')
SCHUH=('#6a5a62','#43363f'); GUMMI=('#e0b04a','#a87428')
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
NAMEN=[]
neu('Kapitänin Wilma',dict(Hhi=ROTH,Sst=HAUT,Mmn=('#ffffff','#e4e9f2','#aab5ca'),Uuv=('#4a6aa0','#2f4a7a','#1e3052'),Gg=MESSING,Yy=('#ffe08a','#d99a35'),Xx=('#3a3650','#262338'),Jjk=('#4a6aa0','#2f4a7a','#1e3052'),Cc=('#ffffff','#d5dcea'),Ww=('#ffffff','#d5dcea'),Ppq='#e6e9f2',Ff=SCHUH),
 'kapitaen','bob','kapitaen',v=dict(breite=25,vor=[('fernrohr',13,20)]),s=dict(breite=25,dx=7,vor=[('fernrohr',1,20,1)]))
neu('Taucher Ben',dict(Hhi=BRAUN,Sst=HAUT2,Gg=('#e09a62','#a8623c'),Yy=('#ffd79a','#c98a4a'),Jjk=('#e6d3a8','#c2a878','#8f7850'),Dd=('#8a6a4c','#5a4234'),Xx=('#7f8a96','#4f5966'),O='#e8a99c',w='#ffffff',Ff=SCHUH,Ppq='#8f7850'),
 'taucher','glatze','taucherhelm',v=dict(breite=25,vor=[('beutel',17,20)]),s=dict(breite=22,dx=4,vor=[('beutel',2,20)]),r=dict(breite=25,dx=6,vor=[('beutel',0,20)]))
neu('Netzflickerin Ru',dict(Hhi=GRAU,Sst=HAUT,Mmn=('#c4b8f0','#8f7fd0','#5f5298'),Vvx=('#b8d6e0','#84afc2','#557f96'),Aa=('#fff6e6','#dcccb0'),Jjk=('#8fa3c0','#647a9c','#435272'),Kkz=('#6a7fa8','#4a5c84','#32405f'),Gg=MESSING,Ff=STIEFEL,X='#d9c79a',O='#f0924a'),
 'marta','kurz','kopftuch',v=dict(vor=[('netz_um',3,19)]),s=dict(breite=22,dx=4,vor=[('netz_um',0,19)]))
neu('Alter Seebär',dict(Hhi=WEISSH,Sst=HAUT2,Mmn=('#ffe68a','#f0b93c','#b47a26'),Jjk=('#ffe68a','#f0b93c','#b47a26'),Cc=('#fff6cf','#d9a035'),Yy=('#8a6a3a','#5f4626'),Ff=('#4a5a6a','#2f3a48'),D='#8a5a3c',d='#5a3826',w='#ffffff',W='#dfe6ee',x='#aebccb',O='#f0a03c',Ppq='#5a6a8a'),
 'oelzeug','kurz','suedwester','rausche',v=dict(breite=23,dx=1,hin=[('moewe',14,9)],vor=[('pfeife',4,14)]),s=dict(breite=20,dx=2,vor=[('pfeife',0,14)]),r=dict(breite=23,dx=4,hin=[('moewe',0,9)]))
neu('Matrose Finn',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#ffffff','#e4e9f2','#aab5ca'),Uuv=('#5a8fd0','#3667a8','#24477a'),Jjk=('#5a8fd0','#3667a8','#24477a'),W='#ffffff',w='#cdd8ea',Cc=('#5a8fd0','#24477a'),Ppq='#eef1f6',Gg=('#5a8fd0','#24477a'),Ff=SCHUH,Xx=('#f0dcae','#b99a62')),
 'streifen','kurz','matrose',v=dict(vor=[('seil',3,15)]),r=dict(vor=[('seil',3,15,1)]))
neu('Taucherin Ada',dict(Hhi=('#4f8a94','#2c5f6c','#1c404c'),Sst=HAUT3,Bb=('#d0fff6','#7fd8d8'),Xx=('#f08a4a','#b8562c'),Gg=('#f08a4a','#b8562c'),Jjk=('#5ac0b8','#2f8f92','#1f6169'),Cc=('#f08a4a','#b8562c'),Ppq='#2f8f92',Ff=('#f0b04a','#b87a2c'),Ww=('#ffffff','#b9c7d6'),D='#c9ccd8',d='#8a93a8',O='#f0b04a'),
 'reissjacke','zopf','brille_stirn',be='kurz',v=dict(breite=25,dx=0,vor=[('harpune',18,5)],nach=[('schnorchel',14,5)]),s=dict(breite=25,dx=6,vor=[('harpune',1,5)]),r=dict(breite=25,dx=6,vor=[('harpune',1,5)]))
neu('Fischerin Ilse',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#ffedb0','#e6c26a','#ad8640'),Uuv=('#f08a9a','#cf5a70','#94394f'),Jjk=('#ffb3b8','#e37a88','#a84c60'),Ppq='#6f8a5a',Ff=('#6f8a5a','#465c3c'),Gg=MESSING,Bb=('#b8d6ea','#6f9fc4'),Ll=('#c3ccd8','#8792a4'),D='#a9764c',d='#7c5033',w='#e6e9f2',O='#e0574a',R='#e0574a'),
 'wathose','zoepfe','strohhut',v=dict(breite=29,dx=3,hoch=4,vor=[('rute_steil',21,3),('eimer',0,20)]),s=dict(breite=27,dx=8,hoch=4,vor=[('rute_steil',0,3,1),('eimer',18,20)]),r=dict(breite=29,dx=8,hoch=4,vor=[('rute_steil',0,3,1),('eimer',21,20,1)]))
neu('Seebär Rolf',dict(Hhi=('#c98a5a','#94593a','#643626'),Sst=HAUT2,Mmn=('#f0786a','#cf4a48','#8f2f3c'),W='#ffffff',w='#d5dcea',Jjk=('#5a5470','#3a3650','#262338'),Cc=('#d1957a','#a8714f'),Gg=('#8a5a3c','#5a3826'),Ppq='#7a6248',Ff=STIEFEL,o='#1f1c2a',Yy=MESSING),
 'streifen','kurz','bandana','voll',('augenklappe',),v=dict(breite=22,vor=[('saebel',12,19)]),s=dict(breite=22,dx=3,vor=[('saebel',12,19)]),r=dict(breite=23,dx=5,vor=[('saebel',2,19,1)]))
neu('Lotsin Maja',dict(Hhi=SCHW,Sst=HAUT4,Mmn=('#ffb46a','#f0813a','#b8541f'),Uuv=('#ffd0a0','#f0a05a','#b86a2c'),Jjk=('#6a90b8','#44688f','#2e4866'),Cc=('#ffffff','#d5dcea'),Ppq='#44506a',Gg=MESSING,Ff=SCHUH,R='#e0574a',Yy=('#ffe07a','#d9a035'),Dd=('#a9764c','#6a4628'),V='#ffb46a',x='#f0813a'),
 'weste','kurz','wollmuetze',v=dict(breite=34,dx=8,vor=[('flagge',1,12),('flagge',24,12,1)]),s=dict(breite=26,dx=7,vor=[('flagge',0,12)]),r=dict(breite=34,dx=8,vor=[('flagge',1,12),('flagge',24,12,1)]))
neu('Fischerin Tamsin',dict(Hhi=BRAUN,Sst=HAUT2,Mmn=('#8fb4d0','#5f86a8','#3f5d7c'),Jjk=('#fff6e6','#e4d6bc','#b5a489'),Cc=('#e07a8a','#a84c60'),Aa=('#fff6e6','#d6c4a8'),Vvx=('#5f9a8a','#3f7568','#2a5048'),Kkz=('#5f9a8a','#3f7568','#2a5048'),Ppq='#3f7568',Ff=GUMMI,Gg=('#c99a5c','#95683a'),Ll=('#5f9a8a','#3f7568'),Bb=('#c4dcec','#7fa6c4')),
 'dirndl','kurz','kopftuch',v=dict(breite=26,dx=8,vor=[('fischkorb',0,20)]),s=dict(breite=24,dx=6,vor=[('fischkorb',0,20)]),r=dict(breite=26,dx=0,vor=[('fischkorb',16,20,1)]))
neu('Netzflicker Bode',dict(Hhi=ROTH,Sst=HAUT,Mmn=('#8fc08a','#5a9464','#3a6648'),Uuv=('#c4e0b0','#8fb88a','#5a8464'),Jjk=('#f7efdc','#ddceb0','#a8977a'),Ppq='#4f6f9a',Gg=MESSING,Ff=STIEFEL,X='#e4ddc4',O='#e0574a'),
 'latz','kurz','wollmuetze','schnauzer',v=dict(breite=23,dx=1,vor=[('netz_um',10,19)]),s=dict(breite=22,dx=2,vor=[('netz_um',9,19)]),r=dict(breite=23,dx=4,vor=[('netz_um',1,19,1)]))
neu('Hafenwache Sten',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#4f94a0','#2f6b7c','#1c4656'),Yy=MESSING,Jjk=('#8f9bb0','#667288','#454e62'),Gg=('#8edbd6','#49a9c4'),Ppq='#2f6b7c',Dd=LEDER,Ll=('#dff6f6','#7fd0dc'),Ff=STIEFEL,Ww=('#ffffff','#b9c7d6')),
 'wappenrock','kurz','dreispitz',be='rock',v=dict(breite=32,dx=6,hoch=3,vor=[('dreizack',23,4),('schild',0,20)]),s=dict(breite=29,dx=8,hoch=3,vor=[('dreizack',0,4),('schild_s',5,20)]),r=dict(breite=32,dx=8,hoch=3,vor=[('dreizack',0,4),('schild',20,20,1)]))
neu('Prüferin Mia',dict(Hhi=SCHW,Sst=HAUT,o='#c98524',w='#f2f6fa',Jjk=('#ffffff','#e4e9f2','#aab5ca'),Yy=MESSING,Ww=('#4a6aa0','#2f4a7a'),Cc=('#4a6aa0','#2f4a7a'),Gg=('#4a6aa0','#2f4a7a'),Ppq='#2f4a7a',Ff=SCHUH,Xx=('#fff0c8','#e8c48a')),
 'kapitaen','dutt',None,None,('brille',),v=dict(breite=22,dx=3,vor=[('sanduhr',0,19)]),s=dict(breite=22,dx=4,vor=[('sanduhr',2,19)]))
neu('Wächter Jorn',dict(Hhi=GRAU,Sst=HAUT2,Mmn=('#5f7f9a','#3f5a75','#29405a'),Jjk=('#5f7f9a','#3f5a75','#29405a'),Cc=('#9fb8cc','#6a8aa4'),Yy=('#fff0b0','#f0b04a'),Ff=('#4a4452','#2f2b38'),Dd=('#c99a62','#8a6340'),Gg=MESSING,W='#ffffff',Ppq='#3f5a75'),
 'oelzeug','glatze','kapuze','spitz',v=dict(breite=30,dx=6,vor=[('ruder',23,3),('laterne',0,18)]),s=dict(breite=28,dx=8,vor=[('ruder',0,3),('laterne',5,18)]),r=dict(breite=30,dx=6,vor=[('ruder',1,3),('laterne',23,18)]))
neu('Küstenkapitän Sören',dict(Hhi=('#f4fbff','#c4d8e6','#8aa3ba'),Sst=HAUT2,Mmn=('#3f6fa8','#26487a','#182f54'),Yy=MESSING,Jjk=('#3f6fa8','#26487a','#182f54'),Cc=('#ffffff','#d5dcea'),Ww=('#ffffff','#d5dcea'),Gg=('#d9573f','#a83a35'),Ppq='#e6e0d0',Ff=('#5a4a52','#3a2f3a'),Zz=('#5fb8b4','#37888c'),Q='#226068',B='#a6f3e8',b='#4fb0c6',D='#a9764c',d='#6a4628'),
 'kapitaen','lang','dreispitz','rausche',v=dict(breite=28,dx=5,hoch=3,hin=[('umhang',5,14)],vor=[('saebel',18,18)],nach=[('feder_hut',16,0)]),s=dict(breite=26,dx=4,hoch=3,vor=[('umhang_s',10,14)],nach=[('feder_hut',16,0)]),r=dict(breite=26,dx=4,hoch=3,vor=[('umhang_r',5,14)],nach=[('feder_hut',4,0,1)],kopf_oben=True))
if __name__=='__main__':
    import sys; tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])] if len(sys.argv)>2 else NAMEN,S=5,sp=2 if len(sys.argv)>2 else 3)
