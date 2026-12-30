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
  // Begehbarkeit nach Freigabe. Die dynamischen Zustände folgen separat.
  const spiegel=s.area===5,start=spiegel?[10,15,10,1]:[10,15];
  const richtungen=[[1,0],[-1,0],[0,1],[0,-1]];
  const zu=(x,y)=>{
    if(feld(x,y)==='Y'||(p?.kind==='schleuse'&&feld(x,y)==='Q'))return false;
    if(s.arenaPuzzle?.kind==='sokoban'&&s.arenaPuzzle.blocks.some(q=>q[0]===x&&q[1]===y))return false;
    return G.isBlocked(x,y);
  };
  function zug([x,y,bx,by],[dx,dy]){
    let nx=x+dx,ny=y+dy;
    if(feld(nx,ny)==='D')return 'raus';
    if(zu(nx,ny))return null;
    if(spiegel){
      if(ny<9)return [nx,ny,10,1];
      const [u,v]=G.spiegelSchritt(bx,by,nx,ny,dx,dy);
      return [nx,ny,u,v];
    }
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
    const an=liste.filter(([x,y,bx,by])=>{
      if(Math.abs(x-t.pos[0])+Math.abs(y-t.pos[1])===1)return true;
      if(!spiegel||y<9)return false;
      return richtungen.some(([dx,dy])=>y+dy>=9&&!zu(x+dx,y+dy)&&feld(x+dx,y+dy)!=='D'&&
        G.spiegelSchritt(bx,by,x+dx,y+dy,dx,dy)[2]===t);
    }).map(z=>z.join());
    return {name:t.name,schritte:an.length?schritte.get(an[0]):-1,fest:unerreichbar(an)};
  });
  return {felder:liste.length,fest:unerreichbar(ausgang),gegner};
}

// Eine Stellung ist die Wasserverteilung zusammen mit dem frei begehbaren Teil des Decks.
// Alle Felder dieses Teils führen ohne weitere Drehung zu denselben Rädern und Personen.
function pruefeSchleusen(){
  const p=G.state.arenaPuzzle,start=p.voll,leute=G.hierTrainers();
  if(G.RAEDER.length!==6||G.KAMMERN.length!==12)throw Error('Grundriss Küstenhalle');
  const richtungen=[[1,0],[-1,0],[0,1],[0,-1]];
  function deck(anfang,voll){
    p.voll=voll;
    const felder=[anfang],besucht=new Set([anfang.join()]),raeder=new Map(),ziele=new Set();
    let ausgang=false;
    for(const [x,y] of felder)for(const [dx,dy] of richtungen){
      const u=x+dx,v=y+dy,id=u+','+v,i=G.radBei(u,v);
      if(i>=0){raeder.set(i,[x,y]);continue;}
      if(G.tileAt(u,v)==='D'){ausgang=true;continue;}
      const tr=G.trainerAt(u,v);
      if(tr){ziele.add(leute.indexOf(tr));continue;}
      if(!besucht.has(id)&&!G.isBlocked(u,v)){besucht.add(id);felder.push([u,v]);}
    }
    const key=voll+':'+[...besucht].sort()[0];
    return {key,raeder,ziele,voll,ausgang,nach:[],vor:[]};
  }
  try{
    const anfang=deck([10,15],start),alle=new Map([[anfang.key,anfang]]),raus=new Set();
    for(const a of alle.values()){
      if(a.ausgang)raus.add(a);
      for(const [i,position] of a.raeder){
        const neu=G.wasserWeiter(a.voll,G.RAEDER[i]);
        if(neu===a.voll)continue;
        if(!G.wasserGueltig(G.KAMMERN.map((_,n)=>n).filter(n=>G.kammerVoll(neu,n))))
          throw Error('Wasserverteilung verletzt');
        const b=deck(position,neu);
        if(!alle.has(b.key))alle.set(b.key,b);
        const ziel=alle.get(b.key);
        a.nach.push(ziel);ziel.vor.push(a);
      }
    }
    for(const a of raus)for(const b of a.vor)raus.add(b);
    const q=[[anfang,0,0]],besucht=new Set();
    for(const [ort,n,drehungen] of q){
      let z=n;
      while(ort.ziele.has(z))z++;
      if(z===leute.length)return {zustaende:alle.size,fest:alle.size-raus.size,drehungen};
      const id=ort.key+'/'+z;
      if(besucht.has(id))continue;
      besucht.add(id);
      for(const b of ort.nach)q.push([b,z,drehungen+1]);
    }
    throw Error('Kein Weg zum Kapitän');
  }finally{p.voll=start;}
}

// Jede Leuchtspur muss auf ihrer Seite lückenlos begehbar sein.
// Die falschen Fenster müssen mitten auf dem Weg liegen, damit das Licht hindurchfliegt.
function pruefeLichtwege(){
  const offen=new Set(G.SPIEGELPFADE.map(p=>p.join()));
  for(const {felder,fenster} of G.LICHTWEGE){
    const oben=felder[0][1]<8;
    const durch=[];
    for(const [i,[x,y]] of felder.entries()){
      if(oben!==(y<8)||G.trainerAt(x,y)||(oben?!G.bildFrei(x,y):G.isBlocked(x,y)))
        throw Error('Licht an einem Hindernis '+x+','+y);
      if(i>0&&Math.abs(x-felder[i-1][0])+Math.abs(y-felder[i-1][1])!==1)
        throw Error('Lücke in der Lichtspur');
      if(G.SPIEGELPFADE.some(([u,v])=>u===x&&v===y)){
        if(i===0||i===felder.length-1)throw Error('Licht endet im Fenster');
        offen.delete(x+','+y);durch.push(i);
      }
    }
    if(!durch.length||durch.join()!==fenster.join())throw Error('Abweichende Lichtspur bei reduzierter Bewegung');
  }
  if(offen.size)throw Error('Fenster ohne Irrlicht '+[...offen].join(' / '));
  return true;
}

function pruefeSpiegel(){
  const trainer=G.hierTrainers();
  for(const [x,y] of G.TRUGBILD_OBEN){
    if(!G.isBlocked(x,y)||!G.bildFrei(x,y))throw Error('Falsche Wand hinter dem Glas '+x+','+y);
  }
  return trainer.slice(2,5).map((ziel,i)=>{
    const rechts=i===1,x=rechts?13:8,y=rechts?9:13,start=[x,y,x,16-y];
    const q=[start],abstand=new Map([[start.join(),0]]),vor=new Map(),gut=new Set();
    let kuerzeste=null;
    for(const ort of q){
      const [x,y,bx,by]=ort,id=ort.join(),d=abstand.get(id)+1;
      for(const [dx,dy] of G.HALLEN_WEGE){
        const u=x+dx,v=y+dy;
        if(G.moorRaum(u,v)!==(rechts?2:1)||G.isBlocked(u,v))continue;
        const [a,b,tr]=G.spiegelSchritt(bx,by,u,v,dx,dy);
        if(tr===ziel){gut.add(id);if(kuerzeste===null)kuerzeste=d;continue;}
        const neu=[u,v,a,b],k=neu.join();
        if(!vor.has(k))vor.set(k,[]);
        vor.get(k).push(id);
        if(!abstand.has(k)){abstand.set(k,d);q.push(neu);}
      }
    }
    for(const k of gut)for(const v of vor.get(k)||[])gut.add(v);
    return [q.length,q.length-gut.size,kuerzeste];
  });
}

// Feste Eingabefolgen vom Eingang, je ein Abschnitt pro Gegner.
// Nur die Kampfergebnisse sind simuliert. Zwischendurch Codes speichern und laden.
async function pruefeWege(){
  const s=G.state,anfang=G.hierTrainers().length;
  const d={'<':[-1,0],'>':[1,0],'^':[0,-1],'v':[0,1]};
  const folge=s.area===2?[
    '^^>>>>>>^>^^^^^>>><<vvvvv<v<<<<<<<<<<<<<v', // Hafenwache Sten
    '>>>>>>>>>>>>>^>>>><<<v<<<^<<<<<<<<^<^^^^^^^^^^<', // Prüferin Mia
    '^<<<>>vvvvvvvvvvv>v>>>^>>^^^^^><<<<<<^^^^^^<<<vv>vvvv<<>>vvvvv>v>>>>>>>>^>>>^>^^^^^^^^^^>', // Wächter Jorn
    'vvvvvvvvvv<v<<<^<<<<<<<<^<^^^^^^^^^^^<<<vv>vvvv<<>>>>>>>>v>vvvv>v>^>>>^>>>><<<v<<<<^<^^^^>^>>>>>>>><<<<<<<v<vvvv>><^^^^<^<<<<<<^^^^^>>>>>>', // Küstenkapitän Sören
  ]:[
    '^^^>', // Nebelwache Wyn
    '^', // Prüfer Mor
    'v<<<^^^<<<^<<<vvv', // Wächterin Sil
    '^^>>>v>>>vvv>>>^^^^>>>>v>>>>>vvvv<>^^^^^<v<v<<vv', // Seherin Ora
    '^^<^<<<<vvvv<<<^^^<<<^<<<vv>v^>v>v>^<<^v<^>v>>vv<^v<', // Veteran Gral
    '^^<^<<^^>>>v>>>vvv>>>^^^^^^^>^^^^<', // Moorgeist Nebula
  ];
  if(document.querySelectorAll('#hallenTipp').length)throw Error('Rätselhilfe noch eingeblendet');
  let drehungen=0,siege=0,i=0;
  for(const [abschnitt,weg] of folge.entries()){
    const ziel=G.hallenZiel();
    for(const [j,z] of [...weg].entries()){
      G.drawWorldStatus(G.locRows());
      const vorherVoll=s.arenaPuzzle.voll;
      await G.movePlayer(...d[z]);
      if(s.area===2&&s.arenaPuzzle.voll&&s.arenaPuzzle.voll!==vorherVoll)drehungen++;
      if(s.mode==='battle'){
        const b=s.battle;
        if(j!==weg.length-1||b.rematch||b.trainer.key!==ziel.key)throw Error('Falscher Gegner');
        b.enemyTeam.forEach(m=>m.hp=0);b.over=true;
        G.trainerWinRewards();siege++;
        s.battle=null;G.enterWorld();
      }
      if(i++%7===2){
        const vorher=JSON.stringify(G.snapshot());
        if(!G.fromCode(G.toCode())||vorher!==JSON.stringify(G.snapshot()))throw Error('Stand nach Laden verändert');
        G.enterWorld();
      }
    }
    if(siege!==abschnitt+1)throw Error(ziel.name+' verfehlt');
  }
  G.drawWorldStatus(G.locRows());
  if(siege!==anfang||!G.arenaBossDone())throw Error('Hallenabschluss');
  if(s.area===2&&drehungen!==15)throw Error('Andere Zahl von Drehungen');
  return {drehungen,siege};
}

// Die Seitenräume sind auch nach Nebula nur mit dem Spiegelbild erreichbar.
// Am letzten Schritt den Code neu laden und tatsächlich die Revanche bestätigen.
async function pruefeRevanchen(){
  const s=G.state,wege=['<^^^<<<^<<<vvv','>v>>>>>vvvv<>^^^^^<v<v<<vv','<^^^<<<^<<<vv>v^>v>v>^<<^v<^>v>>vv<^v<'];
  const d={'<':[-1,0],'>':[1,0],'^':[0,-1],'v':[0,1]};
  for(const [i,weg] of wege.entries()){
    const x=i===1?13:8,y=i===1?9:13;
    s.px=x;s.py=y;s.arenaPuzzle.bild=[x,16-y];
    for(const z of weg.slice(0,-1))await G.movePlayer(...d[z]);
    if(!G.fromCode(G.toCode()))throw Error('Stand vor der Revanche');
    G.enterWorld();
    s.facing=d[weg.slice(-1)];
    const key='arena-5-'+(i+2);
    if(G.rematchAhead()?.key!==key)throw Error('Kein Spiegelkontakt mit '+key);
    G.confirmAction();
    if(G.rematchOffer?.key!==key)throw Error('Kein Angebot von '+key);
    document.getElementById('npcNext').click();
    if(!s.battle?.rematch||s.battle.trainer.key!==key)throw Error('Kein Rückkampf mit '+key);
    s.battle=null;G.enterWorld();
  }
  return true;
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
      if(a===5&&!fertig)assert.equal(await p.evaluate(pruefeLichtwege),true);
      if(a===5&&!fertig)assert.deepEqual(await p.evaluate(pruefeSpiegel),[[861,0,14],[927,0,26],[771,0,38]]);
      if(a===2&&!fertig)assert.deepEqual(await p.evaluate(pruefeSchleusen),{zustaende:71,fest:0,drehungen:13});
    }
    for(const a of [2,5]){
      await nach(p,'arena',a,10,15,null,{defeated:[],events:[],champion:false});
      await p.evaluate(()=>G.repairCatalog());
      console.log('Spielweg',a+1,await p.evaluate(pruefeWege));
      if(a===5)assert.equal(await p.evaluate(pruefeRevanchen),true);
    }
    assert.deepEqual(p.meldungen,[]);
  }finally{await b.close();}
}
if(require.main===module)test().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={pruefeHallenbild,pruefeHalle,pruefeSchleusen,pruefeSpiegel,pruefeLichtwege,pruefeWege,pruefeRevanchen};
