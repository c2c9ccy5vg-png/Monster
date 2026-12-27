// Echte Kaempfe zu Ende spielen: jeder Trainer aller Routen, Hallen und Nebenorte einmal, immer die erste Schaltflaeche. Prueft Ausnahmen, Hintergrund und Rueckkehr zur Karte
const {los,auf}=require('./start.js');(async()=>{const b=await los(),p=await auf(b,{url:'http://localhost:8130/schnell.html'});
const r=await p.evaluate(async()=>{const S=G.state,F=[],bilder=new Set();let n=0,doppel=0,zuege=0;const ruhe=()=>new Promise(r=>setTimeout(r,0));G.saveGame=()=>{};
  const orte=[];for(let a=0;a<8;a++)orte.push(['route',a],['arena',a]);orte.push(['proroute',0]);for(const k in G.SIDE_AREAS)if(G.SIDE_AREAS[k].guardian)orte.push(['side',G.SIDE_AREAS[k].parentArea,k]);
  for(const [loc,a,side] of orte){Object.assign(S,{loc,area:a,sideId:side||null,px:10,py:15,defeated:[],champion:false,starter:'flamko',quests:{},battle:null,arenaPuzzle:null,bag:{bindungsstein:5}});G.trainerCache=null;if(loc==='arena')G.initArenaPuzzle(a);
    const L=G.hierTrainers().slice(0,8);for(const t of L){
      S.team=['flamgeddon','aquatlas','blattmonarch'].filter(id=>G.DEX[id]).map(id=>G.makeMonster(id,90));S.leadIdx=0;S.defeated=[];S.battle=null;S.pendingEvo=[];G.moveLock=false;G.enterWorld();
      try{G.startTrainerBattle(t);}catch(e){F.push(t.name+' '+e.message);continue;}
      n++;if(S.battle&&S.battle.double)doppel++;
      for(let i=0;i<260&&S.mode==='battle';i++){await ruhe();if(i<2){const k=G.kampfBild(!!(S.battle&&S.battle.double));bilder.add(k);}
        const B=[...document.querySelectorAll('#screen-battle button')].filter(q=>q.getClientRects().length&&!q.disabled);if(!B.length)continue;B[0].click();zuege++;G.drawBattle&&S.battle&&G.drawBattle();}
      if(S.mode==='battle')F.push(loc+a+' '+t.name+' haengt');}
  }
  return{n,doppel,zuege,F:F.slice(0,10),anzahl:F.length,bilder:[...bilder].sort(),fehlt:[...bilder].filter(k=>!G.weltBild[k])};});
console.log(JSON.stringify(r));console.log(p.meldungen.slice(0,5));await b.close();})();
