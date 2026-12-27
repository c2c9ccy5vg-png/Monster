"""Die 15 Leute des Nebelmoors"""
from baukasten import *
from leute2 import BLOND,ROTH,SCHW,WEISSH,GRAU,BRAUN,SCHUH
NAMEN=[]
def neu(*a,**k): pers(*a,**k); NAMEN.append(a[0])
STIEF=('#7a6a7a','#4c4052'); LILA=('#b09ae0','#7f69b4','#5a4789'); NACHT=('#6a6a9a','#474770','#30304f'); MOOSG=('#8fc4a4','#5a9478','#3c6858'); SILB=('#cfd8ea','#8f9cba'); BLASS=('#f4e6e4','#dcc4c8','#b0949f'); SPK=dict(Yy=('#c8f58a','#7fd06a')); HOLZM=('#9a8996','#5f5064')
neu('Seherin Alma',dict(Hhi=WEISSH,Sst=HAUT2,Mmn=LILA,Gg=('#ffe08a','#d99a35'),Yy=('#ffe08a','#d99a35'),Jjk=('#8f7cc8','#65529a','#453670'),Ff=STIEF,Bb=('#d8ccff','#8f7fe0'),W='#ffffff'),
 'robe','lang','turban',v=dict(breite=25,vor=[('kugel',16,18)]),s=dict(breite=23,dx=5,vor=[('kugel',0,18)]),r=dict(breite=25,dx=7,vor=[('kugel',0,18)]))
neu('Moorkundiger Veit',dict(Hhi=BRAUN,Sst=HAUT,Mmn=('#8f9a6a','#626c46','#424a32'),Uuv=('#c8b48a','#94805a','#62543c'),Jjk=('#7f9a8a','#566f64','#3a4c48'),Cc=('#d8e0d0','#93a090'),Ppq='#5a5060',Gg=LEDER,Ff=('#5f7a5a','#3f543e'),Dd=HOLZM),
 'oelzeug','kurz','reiterhut','voll',v=dict(breite=26,dx=1,hoch=2,vor=[('hirtenstab',18,2,1)]),s=dict(breite=26,dx=7,hoch=2,vor=[('hirtenstab',0,2)]),r=dict(breite=26,dx=7,hoch=2,vor=[('hirtenstab',0,2)]))
P['Moorkundiger Veit']['f'].update(Y=hx('#c8b48a'))
neu('Irrlicht-Jäger Ru',dict(Hhi=SCHW,Sst=HAUT3,Mmn=('#5f7a9a','#435a78','#2d3e58'),Xx=HOLZM,Bb=('#e8ffd0','#a8e07a'),Jjk=('#5f7a9a','#435a78','#2d3e58'),Cc=('#c8f58a','#7fd06a'),Ppq='#3f4866',Gg=LEDER,Ff=STIEF,W='#ffffff',Dd=HOLZM,w='#cfe4d8',v='#8fb8ac',Yy=('#c8f58a','#7fd06a')),
 'riemen','igel','brille_stirn',v=dict(breite=30,dx=6,hoch=2,vor=[('netz',20,8),('glas',0,20)]),s=dict(breite=28,dx=7,hoch=2,vor=[('netz',0,8)]),r=dict(breite=30,dx=8,hoch=2,vor=[('netz',0,8)]))
neu('Grufti Odo',dict(Hhi=('#5a5468','#2f2b40','#1f1c2c'),Sst=BLASS,Mmn=('#5a5468','#36324a','#232032'),Uuv=LILA,Jjk=('#5a5468','#36324a','#232032'),Cc=('#cfc4e0','#8f7cb8'),Ppq='#2b2840',Ff=('#4a4458','#2a2638'),Dd=HOLZM,Ww=SILB,Gg=SILB),
 'mantel','lang',None,None,(),v=dict(breite=25,dx=0,vor=[('schaufel',18,13)]),s=dict(breite=24,dx=6,vor=[('schaufel',0,13)]),r=dict(breite=25,dx=7,vor=[('schaufel',0,13)]))
neu('Mystiker Ash',dict(Hhi=WEISSH,Sst=HAUT4,Mmn=('#7ab0b8','#4a8090','#2f5668'),Yy=('#c8f58a','#7fd06a'),Jjk=('#7ab0b8','#4a8090','#2f5668'),Gg=SILB,Ff=STIEF,Dd=HOLZM,W='#ffffff'),
 'sterne','kurz','kapuze','spitz',v=dict(breite=26,dx=1,vor=[('stern_stab',19,3)]),s=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]),r=dict(breite=26,dx=7,vor=[('stern_stab',0,3)]))
neu('Seherin Runa',dict(Hhi=('#e0a0d0','#a85f9c','#6f3a6c'),Sst=HAUT,Mmn=('#f0d08a','#c99a4a','#8c6430'),Jjk=('#d88ab8','#9c5488','#683560'),Yy=('#ffe08a','#d99a35'),Gg=('#ffe08a','#d99a35'),Ff=STIEF,Xx=('#fff6e6','#d6c4a8'),d='#7f69b4'),
 'deel','lang','stirnband',v=dict(breite=22,vor=[('kartenrolle',13,20)]),s=dict(breite=22,dx=4,vor=[('kartenrolle',0,20)]),r=dict(breite=22,dx=4,vor=[('kartenrolle',0,20)]))
neu('Irrlicht Pim',dict(Hhi=('#f4ffe0','#b8ec8a','#6fb86a'),Sst=('#f0ffe8','#cfeed0','#96c4a4'),Jjk=('#b8f0c0','#7fd09a','#4a9478'),Gg=('#f4ffe0','#c8f58a'),Ff=('#7fd09a','#4a9478'),Yy=('#f4ffe0','#c8f58a'),Bb=('#e8ffd0','#a8e07a'),W='#ffffff',Dd=HOLZM,Cc=('#f4ffe0','#7fd09a'),Ppq='#4a9478',Xx=('#f4ffe0','#7fd09a')),
 'geist','igel',v=dict(breite=26,dx=4,hoch=2,vor=[('glas',0,17),('glas',20,17)]),s=dict(breite=22,dx=4,hoch=2,vor=[('glas',1,17)]),r=dict(breite=26,dx=4,hoch=2,vor=[('glas',0,17),('glas',20,17)]))
neu('Nebelnixe Wen',dict(Hhi=('#8fe8e0','#4fb0c4','#2f7494'),Sst=('#e0f4f0','#b4d8dc','#7fa8b8'),Mmn=('#ffe0f0','#e8a0c8','#a8648f'),Jjk=('#7fd0d8','#4a94b0','#2f6484'),Yy=('#cfeee2','#7fd0d8'),Gg=('#ffe0f0','#e8a0c8'),Ff=('#4a94b0','#2f6484')),
 'geist','lang','stirnband')
neu('Nebelwache Wyn',dict(Hhi=GRAU,Sst=HAUT,Mmn=NACHT,Gg=SILB,Jjk=NACHT,Dd=HOLZM,Ppq='#474770',Ll=SILB,Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Yy=('#f4ffe0','#c8f58a')),
 'lamellen','glatze','kapuze',be='rock',v=dict(breite=32,dx=7,vor=[('speer',25,1),('laterne',0,18)]),s=dict(breite=28,dx=8,vor=[('speer',0,1),('laterne',5,18)]),r=dict(breite=32,dx=8,vor=[('speer',0,1),('laterne',24,18)]))
neu('Prüfer Mor',dict(Hhi=SCHW,Sst=BLASS,Mmn=('#5a5468','#36324a','#232032'),Uuv=LILA,Jjk=('#7f69b4','#4e3d78','#33264f'),Cc=('#ffffff','#cfc4e0'),Ppq='#2b2840',Ff=('#4a4458','#2a2638'),Gg=('#ffe08a','#d99a35'),Yy=('#dfe6ee','#97a3bd'),Dd=HOLZM,W='#fff6e6',o='#d99a35',w='#f2f6fa'),
 'mantel','kurz','reiterhut','schnauzer',v=dict(breite=22,dx=4,hoch=2,vor=[('klemmbrett',0,19)]),s=dict(breite=24,dx=6,hoch=2,vor=[('klemmbrett',2,19)]),r=dict(hoch=2))
P['Prüfer Mor']['f'].update(d=hx('#6a4628'))
neu('Wächterin Sil',dict(Hhi=('#ffffff','#dfe6f4','#9fb0cc'),Sst=HAUT2,Mmn=SILB+('#56607f',),Gg=SILB,Bb=('#d6ecf4','#8fb0d0'),W='#ffffff',Jjk=('#8f9cba','#56607f','#363d58'),Dd=('#cfd8ea','#8f9cba'),Ppq='#56607f',Ll=SILB,Ff=STIEF),
 'lamellen','zopf','stirnband',be='rock',v=dict(breite=25,vor=[('spiegel',16,16)]),s=dict(breite=23,dx=5,vor=[('spiegel',0,16)]),r=dict(breite=25,dx=7,vor=[('spiegel',0,16)]))
neu('Seherin Ora',dict(Hhi=SCHW,Sst=HAUT3,Mmn=('#8fc4a4','#5a9478','#3c6858'),Jjk=('#8fc4a4','#5a9478','#3c6858'),Gg=('#ffe08a','#d99a35'),Yy=('#ffe08a','#d99a35'),Ff=STIEF,Bb=('#e8ffd0','#a8e07a'),W='#ffffff'),
 'robe','lang','kopftuch',v=dict(breite=25,vor=[('kugel',16,18)]),s=dict(breite=23,dx=5,vor=[('kugel',0,18)]),r=dict(breite=25,dx=7,vor=[('kugel',0,18)]))
neu('Veteran Gral',dict(Hhi=WEISSH,Sst=HAUT2,Mmn=('#8f9cba','#56607f','#363d58'),Uuv=SILB+('#56607f',),Zz=('#b09ae0','#7f69b4'),Q='#5a4789',Gg=SILB,Jjk=('#56607f','#3a4060','#262b44'),Dd=HOLZM,Ppq='#3a4060',Ll=SILB,Ff=STIEF,Ww=('#ffffff','#b9c7d6'),Yy=('#c8f58a','#7fd06a')),
 'lamellen','kurz','helmbusch','rausche',be='rock',v=dict(breite=26,dx=4,hoch=4,hin=[('umhang',4,14)],vor=[('saebel',17,18)]),s=dict(breite=26,dx=4,hoch=4,vor=[('umhang_s',10,14),('saebel',12,19)]),r=dict(breite=26,dx=4,hoch=4,vor=[('umhang_r',5,14)],kopf_oben=True))
neu('Moorgeist Nebula',dict(Hhi=('#ffffff','#d6ecf4','#8fb0d0'),Sst=('#f0f4ff','#c4d0ec','#8f9cc8'),Mmn=('#c8f58a','#7fd06a','#3f8a5a'),Jjk=('#c9b8f4','#8f7fd0','#5a4a94'),Gg=('#f4ffe0','#c8f58a'),Yy=('#f4ffe0','#c8f58a'),Ff=('#8f7fd0','#5a4a94'),Zz=('#8f7fd0','#5f4fa0'),Q='#3f3270',Bb=('#e8ffd0','#a8e07a'),W='#ffffff',Dd=HOLZM),
 'geist','lang','stirnband',v=dict(breite=40,dx=11,hin=[('umhang',11,14),('haar_wind',25,2),('haar_wind',1,2,1)],vor=[('glas',8,19),('glas',26,19)]),s=dict(breite=32,dx=5,hin=[('haar_wind',19,2)],vor=[('umhang_s',11,14),('glas',1,18)]),r=dict(breite=40,dx=11,hin=[('haar_wind',25,2),('haar_wind',1,2,1)],vor=[('umhang_r',12,14)],kopf_oben=True))
P['Moorgeist Nebula']['f'].update(e=hx('#3f8a5a'))
neu('Wächter Sylre',dict(Hhi=('#8fe8e0','#4fb0c4','#2f7494'),Sst=HAUT2,Jjk=('#ffffff','#dfe4f0','#9fa8c8'),Gg=('#ffe08a','#d99a35'),Yy=('#fff6cf','#f0c050'),Ll=('#7fd0d8','#3f8aa4'),Ff=('#6a6a8a','#44445f'),Mmn=('#7fd0d8','#3f8aa4','#2a6078'),Ww=('#ffffff','#b9c7d6'),Dd=SILB),
 'waechter','lang','stirnband',v=dict(breite=28,dx=1,vor=[('dreizack',19,2)]),s=dict(breite=27,dx=7,vor=[('dreizack',0,2)]),r=dict(breite=28,dx=8,vor=[('dreizack',0,2)]))
if __name__=='__main__':
    import sys
    for n in NAMEN:
        for r in 'vsr':
            try: ansicht(n,r)
            except KeyError as e: print(e)
    tafel(NAMEN[int(sys.argv[1]):int(sys.argv[2])],S=5,sp=2,grund=(150,152,188))
