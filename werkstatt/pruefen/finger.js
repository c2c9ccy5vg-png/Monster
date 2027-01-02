// Liga-Turm am Steuerkreuz mit echten Zeiten: Ein gehaltener Finger läuft nur, und ein Tipp während des Rutschens geht nicht verloren.
// Nach LIESMICH.md mit der Testkopie aus haken_alle.py starten. Misst Zeiten, deshalb nichts anderes nebenher laufen lassen.
const {los,auf}=require('./start.js');
const assert=require('node:assert/strict');
const URL=process.argv[2]||'http://localhost:8130/index.html';
function helfer(){
  const S=G.state,warte=ms=>new Promise(r=>setTimeout(r,ms));
  G.saveGame=()=>Promise.resolve(true);
  const sende=(z,art)=>document.querySelector('.dpad [data-dir="'+z+'"]').dispatchEvent(new PointerEvent(art,{bubbles:true,cancelable:true,isPrimary:true,button:0,pointerId:1}));
  window.F={warte,sende,
    async saal(etage,px,py,mehr={}){
      Object.assign(S,{loc:'arena',area:7,etage,sideId:null,battle:null,mode:'world',champion:false,money:500,hallenstand:{},pendingEvo:[],
        team:[G.makeMonster('alphagrimm',60),G.makeMonster('aquatlas',60)],leadIdx:0,px,py,facing:[0,1],
        events:[...Array(etage).keys()].map(i=>'liga-raetsel-'+i),defeated:[0,1,2,3,4,5,6].map(i=>i+'-boss').concat([...Array(etage).keys()].map(i=>'7-'+i))});
      G.endeBis=0;G.trainerCache=null;G.dialogAktiv=false;G.moveLock=false;G.ruheBis=0;G.revancheSperre='';G.arenaGateOpen=false;S.arenaPuzzle=null;G.initArenaPuzzle(7);
      S.px=px;S.py=py;Object.assign(S.arenaPuzzle,mehr);G.enterWorld();await warte(450);
    },
    async halte(z,ms){sende(z,'pointerdown');await warte(ms);sende(z,'pointerup');await warte(60);},
    async tipp(z,danach=90){sende(z,'pointerdown');await warte(35);sende(z,'pointerup');await warte(Math.max(0,danach-35));},
    async ruhe(){for(let n=0;n<80;n++){await warte(50);if(!G.moveLock){await warte(60);if(!G.moveLock)return;}}},
    ort:()=>S.px+','+S.py
  };
}
// Ein Finger, der liegen bleibt, läuft bis zur Schale, zum Brett oder zum Seil und tut dort nichts.
async function halten(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};
    await F.saal(2,8,14,{ort:[[8,8],[16,13]]});await F.halte('up',1700);aus.eis=[F.ort(),S.arenaPuzzle.ort.join(' ')];
    await F.tipp('up',500);aus.eisTipp=S.arenaPuzzle.ort.join(' ');
    await F.saal(1,7,15);await F.halte('up',1100);aus.brett=[F.ort(),S.arenaPuzzle.schlaege];
    await F.tipp('up',600);aus.brettTipp=S.arenaPuzzle.schlaege;
    await F.saal(3,5,15);const v=S.arenaPuzzle.stand.join('');await F.halte('up',1200);aus.seil=[F.ort(),S.arenaPuzzle.stand.join('')===v];
    await F.tipp('up',500);aus.seilTipp=S.arenaPuzzle.stand.join('')!==v;
    // gerade Strecke: gehalten läuft weiter wie überall
    await F.saal(2,4,14,{ort:[[8,8],[16,13]]});await F.halte('up',1100);aus.lauf=14-S.py;
    return aus;
  });
  assert.deepEqual(r.eis,['8,9','8,8 16,13'],'Gehaltener Finger schiebt die Schale weg');assert.equal(r.eisTipp,'8,7 16,13','Ein Tipp muss schieben');
  assert.deepEqual(r.brett,['7,14',4],'Gehaltener Finger schlägt zu');assert.equal(r.brettTipp,3,'Ein Tipp muss schlagen');
  assert.deepEqual(r.seil,['5,14',true],'Gehaltener Finger zieht am Seil');assert.ok(r.seilTipp,'Ein Tipp muss ziehen');
  assert.ok(r.lauf>=5,'Gehaltener Finger läuft nicht mehr: '+r.lauf);
  return 'gehaltener Finger läuft, schiebt, schlägt und zieht aber nicht';
}
// Wer weitertippt, während die Figur noch rutscht, bekommt genau diesen einen Schritt danach.
async function puffer(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};
    await F.saal(2,8,14,{ort:[[8,8],[16,13]]});await F.tipp('up',220);aus.unterwegs=G.moveLock;await F.tipp('up');await F.ruhe();aus.stoss=[F.ort(),S.arenaPuzzle.ort.join(' ')];
    await F.saal(2,4,9,{ort:[[8,6+1],[16,13]]});await F.tipp('right',300);await F.tipp('left',120);await F.tipp('down');await F.ruhe();aus.letzter=F.ort();
    await F.saal(3,7,14);const v=S.arenaPuzzle.stand.slice();await F.tipp('up',90);await F.tipp('up');await F.ruhe();const k=G.SEILE[1].zug,soll=v.slice();for(let i=0;i<2;i++)for(const [a,d] of k)soll[a]=Math.max(0,Math.min(4,soll[a]+d));aus.zwei=[S.arenaPuzzle.stand.join(''),soll.join('')];
    // Was vor einem Wechsel vorgemerkt ist, gilt danach nicht mehr
    await F.saal(2,8,14,{ort:[[8,8],[16,13]]});F.sende('up','pointerdown');await F.warte(40);F.sende('up','pointerup');await F.warte(120);F.sende('right','pointerdown');F.sende('right','pointerup');await F.saal(1,7,15);await F.warte(400);aus.wechsel=F.ort();
    // außerhalb der Liga bleibt alles, wie es war
    Object.assign(S,{loc:'route',area:3,sideId:null,px:10,py:14});S.arenaPuzzle=null;G.trainerCache=null;G.moveLock=false;Math.random=()=>.99;G.enterWorld();await F.warte(450);
    const y=S.py;F.sende('up','pointerdown');F.sende('up','pointerup');F.sende('up','pointerdown');F.sende('up','pointerup');await F.warte(500);aus.route=y-S.py;
    return aus;
  });
  assert.ok(r.unterwegs,'Die Figur rutscht beim zweiten Tipp nicht mehr, die Prüfung misst nichts');
  assert.deepEqual(r.stoss,['8,9','8,7 16,13'],'Der Tipp während des Rutschens geht verloren');
  assert.equal(r.letzter,'17,10','Es zählt genau der letzte Tipp');assert.equal(r.zwei[0],r.zwei[1],'Zwei schnelle Züge am Seil');
  assert.equal(r.wechsel,'7,15','Ein alter Tipp wirkt im nächsten Saal');assert.equal(r.route,1,'Auf den Routen hat sich etwas geändert');
  return 'ein Tipp während des Rutschens zählt, nur in der Liga und nur einmal';
}
(async()=>{
  const b=await los(),p=await auf(b,{url:URL});await p.evaluate(helfer);let schlecht=0;
  for(const f of [halten,puffer])try{console.log('ok  ',await f(p));}catch(e){schlecht++;console.log('FEHLER',f.name+':',e.message.split('\n').slice(0,14).join(' | '));}
  if(p.meldungen.length){schlecht++;console.log('Meldungen',p.meldungen.slice(0,4));}
  await b.close();process.exit(schlecht?1:0);
})();
