"""Baut die Weltgrafik in die index.html ein: python3 einbauen.py original.html neu/index.html
Braucht angaben/welt.json und angaben/karten.json (aus spielpaket.py) und weltgrafik.js. Jede Ersetzung muss genau einmal passen, sonst bricht das Skript ab."""
import json,re,sys
Q,Z=sys.argv[1],sys.argv[2]; s=open(Q,encoding='utf-8',newline='').read(); CR='\r\n' in s; assert not CR
def t(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:200]); s=s.replace(a,b)
W=json.load(open('angaben/welt.json',encoding='utf-8')); K=json.load(open('angaben/karten.json',encoding='utf-8'))
# ---------- 1. Karten
SCHLUSS=re.compile(r"\]")
def liste(i):
    """ab Stelle i steht rows:[...]. Gibt Anfang, Ende und die Zeilen zurueck"""
    a=s.index('rows:[',i)+6; e=s.index(']',a); return a,e,re.findall(r"'([^']*)'",s[a:e])
def setze(i,neu,name,egal=()):
    global s
    a,e,alt=liste(i); assert len(alt)==len(neu) and all(len(x)==22 for x in alt+neu),name
    neu=[n if y not in egal else n[:10]+o[10:12]+n[12:] for y,(n,o) in enumerate(zip(neu,alt))]            # die Wegzeilen der Routen setzt das Spiel selbst
    if neu!=alt: GEAENDERT[name]=[(x,y,o[x],n[x]) for y,(o,n) in enumerate(zip(alt,neu)) for x in range(22) if o[x]!=n[x]]
    s=s[:a]+','.join("'%s'"%r for r in neu)+s[e:]
GEAENDERT={}
def eintraege(kopf,n):
    """Stellen der n Eintraege {rows:[ in einer Liste"""
    i=s.index(kopf); L=[]
    for _ in range(n): i=s.index('{rows:[',i)+1; L.append(i)
    return L
for kopf,art in (('const MAPS=[','route'),('const CITY_DEFS=[','stadt'),('const ARENA_DEFS=[','halle')):
    for a in range(8): setze(eintraege(kopf,8)[a],K[f'{art}{a}'],f'{art}{a}',(1,16) if art=='route' else ())
setze(s.index('const PROLOGUE_TOWN={'),K['lichthausen'],'lichthausen'); setze(s.index('const PROLOGUE_ROUTE={'),K['proroute'],'proroute')
seite=s.index('const SIDE_AREAS={')
for id in K:
    if re.match(r'(stadt|route|halle)\d$|lichthausen$|proroute$',id): continue
    m=re.search(r'\n  '+id+r':\{',s[seite:]); assert m,id; setze(seite+m.start(),K[id],id)
json.dump(GEAENDERT,open('angaben/geaendert.json','w'),ensure_ascii=False)
# ---------- 2. Angaben mit Pruefsumme je Karte
def pruef(rows):
    h=2166136261
    for r in rows:
        for c in r: h=((h^ord(c))*16777619)&0xffffffff
    return h
for id,o in W['orte'].items(): o['k']=pruef(K[id])
js=open('weltgrafik.js',encoding='utf-8').read(); assert js.count('/*WELT*/{}')==1; js=js.replace('/*WELT*/{}',json.dumps(W,ensure_ascii=False,separators=(',',':'))); assert js.count('/*KAMPF*/[]')==1
import os; KA=sorted(f[6:-4] for f in os.listdir('neu/welt/1') if f.startswith('kampf_') and not f.endswith('_2.png')); js=js.replace('/*KAMPF*/[]',json.dumps(KA)); assert all(os.path.exists(f'neu/welt/1/kampf_{k}_2.png') for k in KA)
# ---------- 3. Zeichnen
t("""function drawWorld(){
  const rows=locRows();
""",js.rstrip()+"""

function drawWorld(){
  const rows=locRows();
""")
t("""  let camX=ppx-(VW-1)/2,camY=ppy-(VH-1)/2;
  camX=Math.max(0,Math.min(rows[0].length-VW,camX));
""","""  if(!weltMalen(ppx,ppy))drawWorldKacheln(rows,ppx,ppy);
  drawWorldStatus(rows);
}
// Ersatz, falls die Bilder eines Ortes fehlen: die Welt aus einzelnen Kacheln
function drawWorldKacheln(rows,ppx,ppy){
  weltBuehne(VW*TILE,Math.max(2,weltFein));
  let camX=ppx-(VW-1)/2,camY=ppy-(VH-1)/2;
  camX=Math.max(0,Math.min(rows[0].length-VW,camX));
""")
t("""  drawAmbient(camX*TILE,camY*TILE);
  // Der Status bleibt unabhängig von der Größe der Karte lesbar.
""","""  drawAmbient(camX*TILE,camY*TILE);
}
// Der Status bleibt unabhängig von der Größe der Karte lesbar.
function drawWorldStatus(rows){
""")
# ---------- 4. Laufen: Jeder Schritt beginnt dort, wo die Figur gerade zu sehen ist, und dauert so lange wie der Abstand der Schritte
t("  if(wfx.anim){wfx.anim.k+=dt/0.13;if(wfx.anim.k>=1)wfx.anim=null;}\n","  if(wfx.anim){wfx.anim.k+=dt/wfx.anim.dauer;if(wfx.anim.k>=1)wfx.anim=null;}\n")
t("function startWorldLoop(){","""function neuerSchritt(fx,fy,tx,ty){
  const a=wfx.anim,k=a?Math.min(1,a.k):1,jetzt=performance.now(),ab=(jetzt-wfx.step)/1000;
  wfx.step=jetzt;
  return {fx:a?a.fx+(a.tx-a.fx)*k:fx,fy:a?a.fy+(a.ty-a.fy)*k:fy,tx,ty,k:0,von:[fx,fy],dauer:ab<.26?Math.max(.115,Math.min(.18,ab*1.04)):.15};
}
function startWorldLoop(){""")
t("    wfx.anim={fx,fy,tx,ty,k:0};\n","    wfx.anim=neuerSchritt(fx,fy,tx,ty);\n")
t("  showScreen('world');wfx.anim=null;startWorldLoop();drawWorld();\n","  showScreen('world');weltGroesse();wfx.anim=null;startWorldLoop();drawWorld();\n")
# ---------- 5. Regeln, die zu den Bildern passen
t("  if(isBlocked(nx,ny))return;\n  moveLock=true;\n","  if(isBlocked(nx,ny)){checkSidePickup(nx,ny);return;}   // Vitrine und Ladeluke öffnet man von davor\n  moveLock=true;\n")
t("// Waende/Tuer/Eingang bleiben erhalten.\n","// Waende/Tuer/Eingang bleiben erhalten, ebenso die Säulen der Liga (O).\n")
t("r.replace(/[^BDA]/g,'F')","r.replace(/[^BDAO]/g,'F')")
t("""  const np=npcAt(nx,ny);
  if(np){
    try{ talkTo(np); }""","""  const np=npcAt(nx,ny);
  if(np){
    weltDreht(nx,ny);
    try{ talkTo(np); }""")
t("""      if(np)talkTo(np);
      else movePlayer(f[0],f[1]);""","""      if(np){weltDreht(state.px+f[0],state.py+f[1]);talkTo(np);}
      else movePlayer(f[0],f[1]);""")
t("""  if(tr){
    // In der Halle der Reihe nach""","""  if(tr){
    weltDreht(nx,ny);
    // In der Halle der Reihe nach""")
# ---------- Kampfhintergruende
i=s.index('  const S=areaDef().style;\n  // --- Hintergrund mit Ebenen ---\n'); j=s.index("  // --- Sprites mit Wippen, Zittern und Ausfallschritt ---\n",i); alt=s[i:j]; assert alt.count("  const e=b.enemy(),p=fx.evo||lead();\n")==1
alt=alt.replace("  const e=b.enemy(),p=fx.evo||lead();\n",""); s=s[:i]+"  const e=b.enemy(),p=fx.evo||lead();\n  if(!kampfGrund(false)){\n"+alt.rstrip()+"\n  }\n\n"+s[j:]
i=s.index("  const b=state.battle,S=areaDef().style;\n",s.index('function drawDouble(){')); j=s.index("  const es=eActive(), ps=pActive();\n",i); alt=s[i:j]; pl="  DOPPEL.e.concat(DOPPEL.p).forEach(pl=>plat(pl.x,pl.y-5,pl.g*.5));\n"; assert s[j:j+200].count(pl)==1
s=s[:i]+"  const b=state.battle;\n  if(!kampfGrund(true)){\n  const S=areaDef().style;\n"+alt.replace("  const b=state.battle,S=areaDef().style;\n","").rstrip()+"\n"+pl+"  }\n  const es=eActive(), ps=pActive();\n"+s[j:].replace("  const es=eActive(), ps=pActive();\n","",1).replace(pl,"",1)
# Wetterschild im Kampf: Name ausschreiben statt nach zehn Zeichen abschneiden, das Schild waechst mit
t("bctx.fillStyle='rgba(20,14,30,.45)';rr(bctx,wx,55,84,16,7);bctx.fill();","bctx.fillStyle='rgba(20,14,30,.45)';rr(bctx,wx,55,25+WB.name.length*5.5,16,7);bctx.fill();")
t("bctx.fillText(WB.icon+' '+WB.name.slice(0,10),wx+5,59);","bctx.fillText(WB.icon+' '+WB.name,wx+5,59);")
t("bctx.fillStyle='rgba(20,14,30,.45)';rr(bctx,BW-92,BH-22,84,16,7);bctx.fill();","const wb=25+WB.name.length*5.5;bctx.fillStyle='rgba(20,14,30,.45)';rr(bctx,BW-8-wb,BH-22,wb,16,7);bctx.fill();")
t("bctx.fillText(WB.icon+' '+WB.name.slice(0,10),BW-87,BH-18);","bctx.fillText(WB.icon+' '+WB.name,BW-3-wb,BH-18);")
# ---------- 6. Junge oder Maedchen
t("champion:false,championTeam:null,pendingTitle:false,leagueProof:false,mode:'title'","figur:'junge',champion:false,championTeam:null,pendingTitle:false,leagueProof:false,mode:'title'")
t("starter:state.starter,dexRewards:state.dexRewards};","starter:state.starter,figur:state.figur,dexRewards:state.dexRewards};")
t("  restorePuzzle(s.puzzle);\n","  if(s.figur)state.figur=s.figur==='maedchen'?'maedchen':'junge';   // ältere Spielstände haben noch keine, dann gilt die Wahl vom Titelbild\n  restorePuzzle(s.puzzle);\n")
t("""        <div class="starter-row" id="starterRow"></div>
        <button id="btnTitleCode\"""","""        <div id="figurwahl" class="hidden" role="group" aria-label="Wer geht auf die Reise?">
          <button data-figur="junge" aria-pressed="true"><canvas width="28" height="32" aria-hidden="true"></canvas><span>Junge</span></button>
          <button data-figur="maedchen" aria-pressed="false"><canvas width="28" height="32" aria-hidden="true"></canvas><span>Mädchen</span></button>
        </div>
        <div class="starter-row" id="starterRow"></div>
        <button id="btnTitleCode\"""")
t("""async function initTitle(){
  drawTitleArt();
""","""async function initTitle(){
  drawTitleArt();weltLade('blatt');
""")
t("""    const s=await loadGame();
    if(s&&s.team){
      spielstand=true;
""","""    const s=await loadGame();
    if(s?.figur)state.figur=s.figur;
    figurZeigen();weltVorladen(s?.area||0);
    if(s&&s.team){
      spielstand=true;
""")
t("b.onclick=()=>{applySave(s);return resumeGame('Spielstand geladen! 💾');};","b.onclick=()=>{s.figur=state.figur;applySave(s);return resumeGame('Spielstand geladen! 💾');};")
t("  $('screen-title').insertBefore(b,$('starterRow'));" if "  $('screen-title').insertBefore(b,$('starterRow'));" in s else "$('screen-title').insertBefore(b,$('starterRow'));","  $('screen-title').insertBefore(b,$('starterRow'));" if "  $('screen-title').insertBefore(b,$('starterRow'));" in s else "$('screen-title').insertBefore(b,$('starterRow'));")
# ---------- 7. Aussehen
t("  #worldCanvas{height:100%;min-height:0;min-width:0;object-fit:contain;touch-action:none}\n","""  /* Größe und Lage setzt weltGroesse(), damit jedes Pixel gleich breit ist */
  #worldCanvas{height:100%;min-height:0;min-width:0;object-fit:contain;touch-action:none;justify-self:start;align-self:start;background:#1b1830}
""")
t("  #starterRow{display:block}\n","""  #starterRow{display:block}
  #figurwahl{display:grid;grid-template-columns:1fr 1fr;gap:8px}
  #screen-title #figurwahl button{display:flex;align-items:center;justify-content:center;gap:9px;padding:4px 6px;background:#ddd3bf;color:#4a4458;box-shadow:0 3px 0 #b9ad95}
  #screen-title #figurwahl button[aria-pressed="true"]{background:#fff6d8;color:#33304a;box-shadow:0 3px 0 #c98f2c,inset 0 0 0 2px #e8b93c}
  #figurwahl canvas{width:42px;height:48px;image-rendering:pixelated}
  #figurwahl button:not([aria-pressed="true"]) canvas{opacity:.62}
""")
t(":is(#titleArt,#starterRow,#btnTitleCode,#btnResume){display:none}",":is(#titleArt,#figurwahl,#starterRow,#btnTitleCode,#btnResume){display:none}")
# schmalere Raender auf dem Handy, damit das Spielbild auf den ueblichen iPhones genau dreifach vergroessert wird
t("    .console{padding:8px 8px 12px}.screen-frame{padding:6px}.screen{padding:6px}\n    .console-bottom{display:none}.controls{margin-top:10px}\n","    .console{padding:6px 8px 10px}.console-top{margin-bottom:4px}.screen-frame{padding:6px}.screen{padding:6px}\n    .console-bottom{display:none}.controls{margin-top:8px}\n")
t("  @media(max-height:570px){\n    .console-top{display:none}","  @media(max-width:440px){.console{padding-inline:5px}.screen-frame,.screen{padding-inline:4px}#screen-world{gap:5px}}\n  @media(max-height:570px){\n    .console-top{display:none}")
t("function drawEnding(){\n  const c=wctx,","function drawEnding(){\n  weltBuehne(352,3);\n  const c=wctx,")
t("    #screen-title{gap:7px}\n","    #screen-title{gap:7px}#titleArt{width:76%;align-self:center}\n")
t("    #titleArt{max-width:255px;align-self:center}\n","""    #screen-title{display:grid;grid-template-columns:minmax(0,255px) minmax(0,1fr);align-items:center}
    #screen-title>*{grid-column:1/-1}#screen-title>#titleArt{grid-column:1;width:auto}#screen-title>#figurwahl{grid-column:2}
    #screen-title:has(#figurwahl.hidden)>#titleArt{grid-column:1/-1;justify-self:center;width:255px}
""")
# Steuerkreuz: Weiterspielen bleibt der erste Punkt, die Figuren liegen darueber
t("  idx=idx<0?(dir>0?0:items.length-1):","  idx=idx<0?(dir>0?Math.max(0,items.findIndex(b=>!b.dataset.figur)):items.length-1):")
t("  if(items.length)navSetFocus(items[0]);\n","  if(items.length)navSetFocus(items.find(b=>!b.dataset.figur)||items[0]);\n")
open(Z,'w',encoding='utf-8',newline='').write(s)
print('geschrieben:',Z,len(s.encode()),'Bytes. Karten geaendert:',{k:len(v) for k,v in GEAENDERT.items()})
