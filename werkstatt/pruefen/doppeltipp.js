// Nach LIESMICH.md mit der Testkopie aus haken_alle.py starten.
// Ein Doppeltipp darf nichts bestätigen, was man noch nicht gelesen hat. In Ruhe bestätigt geht alles wie gewohnt.
const {los,auf}=require('./start.js');
const assert=require('node:assert/strict');
const URL=process.argv[2]||'http://localhost:8130/index.html';

const tippZweimal=async(p,ort,pause)=>{   // zwei Tipps auf dieselbe Stelle, egal was dort inzwischen steht
  await p.touchscreen.tap(...ort);await p.waitForTimeout(pause);await p.touchscreen.tap(...ort);await p.waitForTimeout(60);
};
const mitte=async(p,q)=>{const k=await q.boundingBox();return [k.x+k.width/2,k.y+k.height/2];};

async function neuesSpiel(b){
  const p=await auf(b,{url:URL,titel:true});
  await p.evaluate(()=>{G.finishIntro();const S=G.state;S.team=[G.makeMonster('flamkor',23)];S.starter='flamko';Object.assign(S,{loc:'stadt',area:1,px:10,py:12,money:4321,citiesVisited:[0,1]});return G.saveGame(true);});
  await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>G.finishIntro());
  const neu=p.getByRole('button',{name:/Neues Spiel beginnen/});
  await neu.waitFor();await p.waitForFunction(()=>document.getElementById('btnResume'));
  const geld=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('tm5-save')).money);
  assert.equal(await geld(),4321);
  const ort=await mitte(p,neu);
  await tippZweimal(p,ort,150);
  assert.equal(await geld(),4321,'Ein Doppeltipp auf „Neues Spiel“ überschreibt den Spielstand');
  assert.equal(await p.evaluate(()=>G.state.mode),'title');
  await p.waitForTimeout(900);await p.touchscreen.tap(...await mitte(p,p.getByRole('button',{name:/Wirklich neu/})));await p.waitForTimeout(100);
  assert.deepEqual([await geld(),await p.evaluate(()=>G.state.loc)],[0,'protown'],'In Ruhe bestätigt beginnt kein neues Spiel');
  assert.deepEqual(p.meldungen,[]);await p.close();
}

async function attackeErsetzen(b){
  const p=await auf(b,{url:URL});
  const vorher=await p.evaluate(async()=>{
    const S=G.state,m=G.makeMonster('flamkor',30);G.saveGame=()=>Promise.resolve(true);S.team=[m];S.leadIdx=0;
    Object.assign(S,{loc:'route',area:0,px:10,py:12,sideId:null});G.trainerCache=null;G.enterWorld();
    G.startTrainerBattle(G.hierTrainers()[0]);await new Promise(r=>setTimeout(r,300));
    const neu=Object.keys(G.MOVES).find(k=>!m.moves.includes(k));window.__tausch=undefined;
    G.askReplace(m,neu).then(x=>{window.__tausch=x;});return m.moves.slice();
  });
  const erste=p.locator('#actionSub button').first(),ort=await mitte(p,erste);
  await tippZweimal(p,ort,150);
  assert.deepEqual(await p.evaluate(()=>G.state.team[0].moves),vorher,'Ein Doppeltipp ersetzt die erste Attacke ohne Rückfrage');
  await p.waitForTimeout(700);await p.getByRole('button',{name:/Ja, tauschen/}).tap();await p.waitForTimeout(60);
  assert.notDeepEqual(await p.evaluate(()=>G.state.team[0].moves),vorher,'In Ruhe bestätigt wird nicht getauscht');
  assert.deepEqual(p.meldungen,[]);await p.close();
}

async function ligaTuer(b){
  const p=await auf(b,{url:URL});
  await p.evaluate(()=>{
    const S=G.state,[x,y]=G.CITY_DEFS[7].doorA;G.saveGame=()=>Promise.resolve(true);S.team=[G.makeMonster('flamgeddon',60)];
    Object.assign(S,{loc:'stadt',area:7,sideId:null,px:x,py:y+1,facing:[0,-1],defeated:[0,1,2,3,4,5,6].map(i=>i+'-boss'),citiesVisited:[7]});G.trainerCache=null;G.enterWorld();
  });
  const ok=p.locator('#btnConfirm');
  await ok.tap();await p.waitForTimeout(120);await ok.tap();await p.waitForTimeout(80);
  assert.deepEqual(await p.evaluate(()=>[G.state.loc,G.dialogAktiv]),['stadt',true],'Ein Doppeltipp überspringt Valas Warnung vor der Liga');
  await p.waitForTimeout(600);await ok.tap();await p.waitForTimeout(80);
  assert.equal(await p.evaluate(()=>G.state.loc),'arena');
  assert.deepEqual(p.meldungen,[]);await p.close();
}

(async()=>{
  const b=await los();
  try{
    for(const teil of [neuesSpiel,attackeErsetzen,ligaTuer])
      try{await teil(b);console.log('OK ·',teil.name);}
      catch(e){console.error('FEHLER ·',teil.name,'·',e.message.split('\n')[0]);process.exitCode=1;}
  }finally{await b.close();}
})();
