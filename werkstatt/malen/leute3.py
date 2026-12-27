"""Die 17 Leute der Donnersteppe"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
NAMEN=[]; STIEF=('#a5683f','#6e4029'); FELL=('#ffffff','#ece2d2','#b9a792'); MESS=('#ffe08a','#d99a35')
neu('Reiterin Hanne',dict(Hhi=SCHW,Sst=HAUT2,Mmn=('#ea7a62','#c94b41','#8c2f36'),Vvx=FELL,Gg=('#5f8fd0','#365f9c'),Jjk=('#ea7a62','#c94b41','#8c2f36'),Yy=MESS,Ff=STIEF,Xx=('#ecd29a','#a97f4a')),
 'deel','zoepfe','fellhut',v=dict(breite=24,vor=[('lasso',16,20)]),s=dict(breite=22,dx=4,vor=[('lasso',1,20)]),r=dict(breite=24,dx=6,vor=[('lasso',0,20)]))
neu('Bogner Falk',dict(Hhi=BRAUN,Sst=HAUT2,Mmn=('#f0c060','#cf8f34','#945f24'),Gg=('#e0a24a','#a06a2c'),Jjk=('#93b86a','#64904a','#416238'),Cc=('#f7efdc','#d6c4a8'),Ppq='#8a6a4c',Ff=STIEF,D='#c08a50',d='#7c5033',w='#e6e9f2',R='#d9534a',W='#fff6e6',Yy=MESS),
 'riemen','kurz','stirnband',v=dict(breite=28,dx=5,hoch=2,hin=[('koecher',18,10)],vor=[('bogen',0,9,1)],nach=[('feder_hoch',18,0)]),s=dict(breite=26,dx=6,hoch=2,hin=[('koecher',18,12)],vor=[('bogen',0,9,1)],nach=[('feder_hoch',17,0)]),r=dict(breite=28,dx=3,hoch=2,vor=[('koecher',9,17),('bogen',20,9)],nach=[('feder_hoch',4,0,1)],kopf_oben=True))
neu('Späherin Yun',dict(Hhi=SCHW,Sst=HAUT,Mmn=('#ffb870','#ea8a3a','#aa5a28'),Bb=('#d0fff6','#7fd0dc'),Xx=('#8a6a4c','#5a4234'),Jjk=('#fff0d0','#e0cca0','#a8906a'),Cc=CREME[:2],Ppq='#6a5a50',Ff=STIEF,Gg=('#8a6a4c','#5a4234'),Yy=MESS,Rr=('#ff8a7a','#d1957a')),
 'ove','bob','brille_stirn',v=dict(breite=25,vor=[('fernrohr',13,21)]),s=dict(breite=25,dx=7,vor=[('fernrohr',1,21,1)]))
neu('Hirte Bo',dict(Hhi=GRAU,Sst=HAUT3,Mmn=('#e6cf9a','#bf9c5e','#866838'),Vvx=FELL,Uuv=('#a5683f','#7c4a2e','#523020'),Jjk=('#b06a4a','#844832','#5a2f26'),Cc=('#fff6e6','#d6c4a8'),Ppq='#6a5a4a',Gg=LEDER,Ff=STIEF,Dd=('#c99a62','#8a6340')),
 'weste','kurz','reiterhut','schnauzer',v=dict(breite=26,dx=1,hoch=3,vor=[('hirtenstab',19,3,1)]),s=dict(breite=26,dx=7,hoch=3,vor=[('hirtenstab',0,3)]),r=dict(breite=26,dx=7,hoch=3,vor=[('hirtenstab',0,3)]))
neu('Reiter Jost',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#b98a66','#8d6248','#5e4034'),Uuv=('#6fa0d8','#3f74b0','#284d7e'),Jjk=('#74a9dc','#3f74b0','#284d7e'),Cc=('#fff6e6','#d6c4a8'),Ppq='#c9ad7a',Gg=LEDER,Ff=STIEF,Dd=('#a9764c','#6a4628'),Ww=('#ffffff','#b9c7d6'),Rr=('#5f97d8','#365f9c')),
 'riemen','kurz','reiterhut',v=dict(breite=29,dx=1,hoch=3,vor=[('lanze',18,3)]),s=dict(breite=28,dx=9,hoch=3,vor=[('lanze',0,3)]),r=dict(breite=29,dx=10,hoch=3,vor=[('lanze',0,3)]))
P['Reiter Jost']['f'].update(r=hx('#d98a7a'))
neu('Nomadin Suki',dict(Hhi=SCHW,Sst=HAUT3,Mmn=('#7fd0c4','#3f9a90','#286660'),Gg=('#f0b040','#b87828'),Yy=MESS,Jjk=('#b58ad0','#80579f','#553a70'),Ff=STIEF,Cc=('#e79c72','#b0603f'),Uuv=('#5f97d8','#365f9c','#284d7e')),
 'deel','lang','turban',v=dict(breite=23,vor=[('krug',16,19)]),s=dict(breite=21,dx=3,vor=[('krug',0,19)]),r=dict(breite=23,dx=5,vor=[('krug',0,19)]))
neu('Falkner Ivo',dict(Hhi=ROTH,Sst=HAUT,Mmn=('#93b86a','#5f8a4a','#3d5c36'),Uuv=('#d8b478','#a87c48','#6f5030'),Jjk=('#7f9a5a','#58743f','#3a4f2f'),Cc=('#f7efdc','#c9b48a'),Ppq='#6a5038',Ff=STIEF,Bb=('#b98a5c','#7c5638'),Ww=('#fff6e6','#d6c4a8'),O='#f0b040',o='#2a2036',Gg=LEDER),
 'mantel','kurz','spitzmuetze','spitz',v=dict(breite=28,dx=9,vor=[('falke',0,14)]),s=dict(breite=26,dx=8,vor=[('falke',0,14)]),r=dict(breite=28,dx=1,vor=[('falke',17,14,1)]))
neu('Läuferin Tara',dict(Hhi=ROTH,Sst=HAUT4,Mmn=('#ffe07a','#f0b040','#b87828'),Jjk=('#ffb870','#ea7a3a','#aa4a28'),Cc=('#fff6e6','#d6c4a8'),Ppq='#4f6f9a',Gg=('#ffe07a','#d99a35'),Ff=('#ffffff','#c9b48a')),
 'riemen','zopf','stirnband',be='kurz',s=dict(breite=20),r=dict())
neu('Hirte Wim',dict(Hhi=BRAUN,Sst=HAUT,Mmn=('#c9a06a','#96703f','#654a2c'),Vvx=('#d8c4a4','#a88a66','#735a42'),Gg=('#d9534a','#9c3a36'),Jjk=('#a3a86a','#767c44','#4e5430'),Yy=('#ecd29a','#b08a4c'),Ff=STIEF,Dd=('#c99a62','#8a6340')),
 'deel','kurz','fellhut','stoppel',v=dict(breite=26,dx=8,hoch=3,vor=[('hirtenstab',0,3)]),s=dict(breite=26,dx=7,hoch=3,vor=[('hirtenstab',0,3)]),r=dict(breite=26,dx=1,hoch=3,vor=[('hirtenstab',19,3,1)]))
neu('Muschelsammler Enno',dict(Hhi=GRAU,Sst=HAUT,Mmn=('#ffffff','#e4dccb','#a89c8a'),Uuv=('#6fc0c8','#3f8a9a','#285f70'),o='#7a5a40',w='#fff6e6',Jjk=('#ffd0b8','#e09a80','#a86a58'),Ppq='#5f8a9a',Gg=('#c99a5c','#95683a'),Ff=('#c99a62','#8a6340'),R='#ffb3a8',d='#6a4628'),
 'latz','kurz','strohhut',None,('brille',),v=dict(breite=26,dx=7,vor=[('pilzkorb',0,20)]),s=dict(breite=26,dx=8,vor=[('pilzkorb',0,20)]),r=dict(breite=26,dx=1,vor=[('pilzkorb',16,20,1)]))
neu('Steppenwache Rok',dict(Hhi=BRAUN,Sst=HAUT2,Mmn=('#eef2f8','#aab6c8','#6a7690'),Uuv=('#ffe08a','#d99a35','#94622a'),Gg=('#e79c72','#a85a3f'),Jjk=('#c94b41','#9c3a3a','#6a2a30'),Dd=LEDER,Ppq='#6a5a4a',Ll=('#e79c72','#a85a3f'),Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Rr=('#ffb870','#ea7a3a')),
 'lamellen','kurz','spitzmuetze','voll',be='rock',v=dict(breite=34,dx=7,hoch=5,vor=[('lanze',24,5),('schild',0,20)]),s=dict(breite=29,dx=9,hoch=5,vor=[('lanze',0,5),('schild_s',5,20)]),r=dict(breite=34,dx=9,hoch=5,vor=[('lanze',0,5),('schild',22,20,1)]))
P['Steppenwache Rok']['f'].update(P=hx('#ea8a3a'),p=hx('#c96a2c'),q=hx('#94481f'),L=hx('#ffe08a'),l=hx('#d99a35'))
neu('Prüfer Van',dict(Hhi=GRAU,Sst=HAUT3,Mmn=('#ffffff','#e6e9f2','#aab5ca'),Gg=('#3f74b0','#284d7e'),Yy=MESS,Jjk=('#f3dcb4','#cfa876','#94704a'),Ff=STIEF,Ww=('#fff6e6','#d6c4a8'),Dd=('#a9764c','#6a4628')),
 'robe','kurz','turban','schnauzer',v=dict(breite=22,dx=4,vor=[('klemmbrett',0,19)]),s=dict(breite=24,dx=6,vor=[('klemmbrett',2,19)]))
P['Prüfer Van']['f'].update(d=hx('#6a4628'))
neu('Wächterin Ida',dict(Hhi=BLOND,Sst=HAUT,Mmn=('#74a9dc','#3f74b0','#284d7e'),Gg=('#ffe08a','#c98f34'),Jjk=('#fff6e6','#dccbb0','#a8937a'),Dd=('#c08a50','#7c5033'),Ppq='#3f5f8a',Ll=('#c99a62','#8a6340'),Ff=STIEF,w='#e6e9f2'),
 'lamellen','zoepfe','stirnband',be='rock',v=dict(breite=27,dx=7,vor=[('bogen',0,9,1)]),s=dict(breite=26,dx=7,vor=[('bogen',0,9,1)]),r=dict(breite=27,dx=1,vor=[('bogen',19,9)]))
neu('Reiterin Lo',dict(Hhi=SCHW,Sst=HAUT2,Mmn=('#8fc0e8','#4f8fd0','#325f98'),Vvx=('#ffffff','#e6e9f2','#aab5ca'),Gg=('#ffb870','#d9793a'),Jjk=('#74b0e0','#3f7fc0','#28528a'),Yy=('#ffffff','#c9d6ea'),Ff=STIEF,Ww=('#ffffff','#d5dcea')),
 'deel','lang','fellhut',v=dict(breite=22,vor=[('saebel',14,19)]),s=dict(breite=22,dx=3,vor=[('saebel',12,19)]),r=dict(breite=23,dx=5,vor=[('saebel',1,19,1)]))
P['Reiterin Lo']['f'].update(y=hx('#c9d6ea'))
neu('Steppenreiterin Ilka',dict(Hhi=('#fff6c4','#f5cf5a','#c98a2c'),Sst=HAUT2,Mmn=('#ffb870','#ea7a3a','#aa4a28'),Gg=('#d9534a','#9c3a36'),Jjk=('#fffaf0','#ece0c8','#b9a488'),Yy=('#ffb870','#ea7a3a'),Ff=STIEF,Dd=('#a9764c','#6a4628'),Ww=('#ffffff','#b9c7d6'),Rr=('#ffe07a','#f0b040'),Zz=('#ff9a5c','#d8602f'),Q='#94402a'),
 'deel','zopf','stirnband',v=dict(breite=40,dx=12,hoch=4,hin=[('umhang',12,14),('haar_wind',26,3)],vor=[('lanze',3,2)],nach=[('feder_hoch',24,0),('feder_hoch',21,-1)]),s=dict(breite=38,dx=10,hoch=4,hin=[('haar_wind',24,3)],vor=[('lanze',0,2),('umhang_s',16,14)],nach=[('feder_hoch',21,0)]),r=dict(breite=38,dx=12,hoch=4,hin=[('haar_wind',0,3,1)],vor=[('umhang_r',13,14),('lanze',26,2,1)],nach=[('feder_hoch',13,0,1)],kopf_oben=True))
P['Steppenreiterin Ilka']['f'].update(r=hx('#f0b040'))
neu('Wächter Ilvara',dict(Hhi=('#ffffff','#dfe6f2','#9fb0cc'),Sst=HAUT,Jjk=('#ffffff','#e2e6f0','#a3aec8'),Gg=MESS,Yy=('#fff6cf','#f0c050'),Ll=('#8fd0f0','#4f98c8'),Ff=('#6a6a8a','#44445f'),Dd=('#c9ccd8','#8a93a8'),Mmn=('#8fd0f0','#4f98c8','#2f6a98')),
 'waechter','lang','stirnband',v=dict(breite=27,dx=1,vor=[('stern_stab',20,3)]),s=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]),r=dict(breite=27,dx=8,vor=[('stern_stab',0,3)]))
neu('Sternenwart Elou',dict(Hhi=WEISSH,Sst=HAUT2,Mmn=('#5f7fc0','#34508f','#1f3066'),Uuv=('#ffe08a','#d99a35','#94622a'),Jjk=('#5f7fc0','#34508f','#1f3066'),Gg=MESS,Yy=('#ffe9a8','#d9b050'),Ff=STIEF,o='#c98524',w='#f2f6fa'),
 'sterne','kurz','spitzmuetze','rausche',('brille',),v=dict(breite=25,vor=[('fernrohr',13,20)]),s=dict(breite=25,dx=7,vor=[('fernrohr',1,20,1)]))
if __name__=='__main__':
    import sys; tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])] if len(sys.argv)>2 else NAMEN,S=5,sp=2 if len(sys.argv)>2 else 3,grund=(222,205,140))
