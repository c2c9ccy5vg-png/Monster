// Nach LIESMICH.md mit der Testkopie aus haken_alle.py starten.
// Vom Eingang zu allen Gegnern und von jedem erreichbaren Feld zum Ausgang.
// Eis und Wind rutschen bis zum Ende. Die Moorhalle prüft Paare aus Figur und Bild.
const assert=require('node:assert/strict');

// Auch mit der alten Kachelgrafik wären alle Wege begehbar. Das Bild separat prüfen.
function pruefeHallenbild(){
  const id=G.weltOrt(),ort=G.WELT.orte[id];
  if(!ort||!G.weltKarteStimmt(id,ort))throw Error(id+' passt nicht zur Weltgrafik');
  if(G.welt.id!==id||!G.welt.offen||G.weltNamen(id,G.state.area).some(n=>!G.weltBild[n])||
     !G.weltMalen(G.state.px,G.state.py))throw Error(id+' wird ohne Hallengrafik gezeichnet');
  if(id==='halle4'){
    const rows=G.ARENA_DEFS[4].rows;
    for(const [x,y,takt] of ort.glut.felder){
      for(const dy of [0,1])for(const dx of [0,1]){
        if(rows[y+dy][x+dx]!==takt)throw Error('Falscher Takt an Lavaplatte '+x+','+y);
      }
    }
  }
  return true;
}

function pruefeHalle(){
  const s=G.state,rows=G.locRows(),p=G.aktivesHallenraetsel();
  const feld=(x,y)=>(rows[y]||'')[x]||'T';
  const bild=p?.kind==='spiegel',start=bild?[10,15,11,15]:[10,15];
  const richtungen=[[1,0],[-1,0],[0,1],[0,-1]];
  const zu=(x,y)=>{
    if(feld(x,y)==='Y')return false; // Tor offen, Schleusenmechanik separat geprüft
    if(s.arenaPuzzle?.kind==='sokoban'&&s.arenaPuzzle.blocks.some(q=>q[0]===x&&q[1]===y))return false;
    return G.isBlocked(x,y);
  };
  function zug([x,y,bx,by],[dx,dy]){
    let nx=x+dx,ny=y+dy;
    if(feld(nx,ny)==='D')return 'raus';
    if(zu(nx,ny))return null;
    if(bild)return [nx,ny,...G.bildSchritt(bx,by,dx,dy)];
    for(let i=0;i<40;i++){
      const t=feld(nx,ny);
      if(t!=='I'){
        const v=({'^':[0,-1],v:[0,1],'<':[-1,0],'>':[1,0]})[t];
        if(!v)break;
        [dx,dy]=v;
      }
      if(zu(nx+dx,ny+dy))break;
      nx+=dx;ny+=dy;
    }
    return [nx,ny];
  }
  const schritte=new Map([[start.join(),0]]),liste=[start],vor=new Map(),ausgang=new Set();
  for(let i=0;i<liste.length;i++){
    const ort=liste[i],k=ort.join();
    for(const d of richtungen){
      const neu=zug(ort,d);
      if(neu==='raus'){ausgang.add(k);continue;}
      if(!neu)continue;
      const n=neu.join();
      if(!vor.has(n))vor.set(n,new Set());
      vor.get(n).add(k);
      if(!schritte.has(n)){schritte.set(n,schritte.get(k)+1);liste.push(neu);}
    }
  }
  function unerreichbar(ziele){
    const gut=new Set(ziele);
    for(const k of gut)for(const v of vor.get(k)||[])gut.add(v);
    return liste.length-gut.size;
  }
  const gegner=G.hierTrainers().map(t=>{
    const i=bild&&t.pos[0]>=11?2:0;
    const an=liste.filter(z=>Math.abs(z[i]-t.pos[0])+Math.abs(z[i+1]-t.pos[1])===1).map(z=>z.join());
    return {name:t.name,schritte:an.length?schritte.get(an[0]):-1,fest:bild?unerreichbar(an):0};
  });
  return {felder:liste.length,fest:unerreichbar(ausgang),gegner,bild};
}

function pruefeSchleusen(){
  // Alle möglichen Fehlzüge samt Prüfung, ob der nächste Tipp optimal ist.
  const start=G.SCHLEUSEN_START,alle=[start],bekannt=new Set([start.join()]),vor=new Map();
  for(const a of alle){
    if(a.every(n=>n===2))continue;
    for(let i=0;i<4;i++){
      const b=G.wasserWeiter(a,i);
      if(!b)continue;
      if(!vor.has(b.join()))vor.set(b.join(),[]);
      vor.get(b.join()).push(a.join());
      if(!bekannt.has(b.join())){bekannt.add(b.join());alle.push(b);}
    }
  }
  const rest=new Map([['2,2,2,2',0]]);
  for(const [k,d] of rest)for(const v of vor.get(k)||[])if(!rest.has(v))rest.set(v,d+1);
  let fehler=0;
  for(const a of alle){
    if(!rest.get(a.join()))continue;
    for(let x=1;x<=20;x++){
      const b=G.wasserWeiter(a,G.naechstesRad(a,x));
      if(!b||rest.get(b.join())!==rest.get(a.join())-1)fehler++;
    }
  }
  return {zustaende:alle.length,fest:alle.length-rest.size,drehungen:rest.get(start.join()),fehler};
}

// Spielbewegung und Tipps zusammen testen. Nur die Kampfergebnisse sind simuliert.
async function pruefeTipps(){
  const s=G.state,an=(id)=>document.getElementById(id);
  const anfang=G.hierTrainers().length;
  let drehungen=0,siege=0;
  for(let i=0;i<120&&!G.arenaBossDone();i++){
    const ziel=G.hallenZiel();
    G.drawWorldStatus(G.locRows());
    if(an('hallenTipp').textContent==='Tipp'){
      an('hallenTipp').click();
      if(an('hallenTipp').textContent!=='Schritt')throw Error('Zweite Stufe fehlt');
    }
    an('hallenTipp').click();
    const text=an('worldToast').textContent;
    const schritt=G.HALLEN_WEGE.find(d=>text.startsWith(d[2]));
    if(schritt)await G.movePlayer(schritt[0],schritt[1]);
    else if(text.includes('✓ / Enter')){
      if(s.area===2)drehungen++;
      G.confirmAction();
    }else throw Error('Unklarer Tipp: '+text);
    if(s.mode==='battle'){
      const b=s.battle;
      if(b.rematch||b.trainer.key!==ziel.key)throw Error('Falscher Gegner');
      b.enemyTeam.forEach(m=>m.hp=0);b.over=true;
      G.trainerWinRewards();siege++;
      s.battle=null;G.enterWorld();
    }
    if(i%7===2){
      const vorher=JSON.stringify(G.snapshot());
      if(!G.fromCode(G.toCode())||vorher!==JSON.stringify(G.snapshot()))throw Error('Stand nach Laden verändert');
      G.enterWorld();
    }
  }
  G.drawWorldStatus(G.locRows());
  if(siege!==anfang||!an('hallenTipp').classList.contains('hidden'))throw Error('Hallenabschluss');
  if(s.area===2&&drehungen!==8)throw Error('Umweg bei den Tipps');
  return {drehungen,siege};
}

async function test(){
  const {los,auf,nach}=require('./start.js');
  const b=await los();
  try{
    const p=await auf(b);
    for(let a=0;a<8;a++)for(const fertig of [false,true]){
      const siege=[a+'-boss'].concat(a===7?['7-0','7-1','7-2','7-3','7-4']:[]);
      await nach(p,'arena',a,10,15,null,{defeated:fertig?siege:[],champion:fertig&&a===7,events:[]});
      assert.equal(await p.evaluate(pruefeHallenbild),true);
      const r=await p.evaluate(pruefeHalle);
      console.log('Halle',a+1,fertig?'gelöst':'offen',r.felder,r.gegner.map(t=>t.name+' '+t.schritte));
      assert.equal(r.fest,0);
      for(const t of r.gegner){
        assert.ok(t.schritte>=0,t.name+' unerreichbar');
        assert.equal(t.fest,0,t.name+' nach Umweg nicht mehr erreichbar');
      }
      if(a===5&&!fertig){
        assert.ok(r.bild);
        assert.equal(Math.max(...r.gegner.map(t=>t.schritte)),19);
      }
    }
    assert.deepEqual(await p.evaluate(pruefeSchleusen),{zustaende:85,fest:0,drehungen:8,fehler:0});
    for(const a of [2,5]){
      await nach(p,'arena',a,10,15,null,{defeated:[],events:[],champion:false});
      await p.evaluate(()=>G.repairCatalog());
      console.log('Tippweg',a+1,await p.evaluate(pruefeTipps));
    }
    assert.deepEqual(p.meldungen,[]);
  }finally{await b.close();}
}
if(require.main===module)test().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={pruefeHallenbild,pruefeHalle,pruefeSchleusen,pruefeTipps};
