// Zufaelliges Herumlaufen mit Zeichnen nach jedem Schritt, in allen Orten: Ausnahmen, Figur auf gesperrtem Feld, Haenger
const {los,auf}=require('./start.js');(async()=>{const b=await los(),p=await auf(b,{url:'http://localhost:8130/schnell.html'});
const r=await p.evaluate(async()=>{
  const S=G.state,F=[];let n=0,kampf=0,wechsel=0,gespraech=0;const zufall=Math.random;let seed=7;Math.random=()=>{seed=Math.imul(seed^seed>>>15,2246822519)+1|0;return((seed^seed>>>13)>>>0)/4294967296;};
  G.saveGame=()=>{};const DX=[[1,0],[-1,0],[0,1],[0,-1]];
  for(const id of Object.keys(G.WELT.orte))for(let runde=0;runde<3;runde++){
    const m=id.match(/^(stadt|route|halle)(\d)(?:_(\d))?$/),side=G.SIDE_AREAS[id];Object.assign(S,{etage:m?+m[3]||0:0,events:[],loc:id==='lichthausen'?'protown':id==='proroute'?'proroute':m?(m[1]==='halle'?'arena':m[1]):'side',area:m?+m[2]:side?side.parentArea:0,sideId:side?id:null,px:side?side.spawn[0]:10,py:side?side.spawn[1]:15,team:[G.makeMonster('flamgeddon',60)],starter:'flamko',battle:null,found:[],npcGifts:[],
      defeated:runde===1?[0,1,2,3,4,5,6].map(a=>a+'-boss'):[],quests:runde===2?{q1:'guardian',q3:'guardian',q5:'guardian',q7:'guardian'}:{},bag:{bindungsstein:5}});G.arenaGateOpen=false;S.arenaPuzzle=null;G.trainerCache=null;if(S.loc==='arena')G.initArenaPuzzle(S.area);G.enterWorld();
    let d=DX[0];for(let i=0;i<260;i++){if(Math.random()<.3)d=DX[Math.random()*4|0];const o=G.weltOrt();G.wfx.t+=.05;
      try{await G.movePlayer(...d);if(S.mode!=='world'){kampf++;S.battle=null;G.moveLock=false;G.enterWorld();}if(G.dialogAktiv){gespraech++;document.getElementById('npcBox').classList.add('hidden');G.dialogAktiv=false;}G.drawWorld();}catch(e){F.push(id+': '+e.message+' '+String(e.stack).split('\n')[0]);break;}
      n++;if(G.weltOrt()!==o){wechsel++;break;}const t=G.tileAt(S.px,S.py);if('TWBOUJ'.includes(t)||t==='L'&&S.loc!=='arena'||G.inLeague()&&G.isBlocked(S.px,S.py))F.push(id+' steht auf '+t+' '+S.px+','+S.py);if(G.moveLock)F.push(id+' haengt');}
  }return{n,kampf,wechsel,gespraech,F:F.slice(0,12),anzahl:F.length};});
console.log(JSON.stringify(r));console.log(p.meldungen.slice(0,6));await b.close();})();
