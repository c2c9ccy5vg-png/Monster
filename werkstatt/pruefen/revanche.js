// Wie in LIESMICH.md mit der Testkopie aus haken_alle.py starten.
const {los,auf,nach}=require('./start.js');
const assert=require('node:assert/strict');

// Nach einem Sieg steht man direkt vor dem Besiegten. Wer die Texte mit ✓ wegdrückt, darf nie in der Revanche landen.
async function nachDemSieg(p){
  const faelle={
    'Milo auf der ersten Route':{loc:'proroute',area:0,px:13,py:10,facing:[0,-1],gegner:'pro-0',defeated:[]},
    'Sil hinter dem Spiegel':{loc:'arena',area:5,px:4,py:12,facing:[-1,0],bild:[4,4],gegner:'arena-5-2',defeated:['arena-5-0','arena-5-1']},
    'Bruno nach dem Titel':{loc:'arena',area:0,px:10,py:3,facing:[0,-1],gegner:'0-boss',defeated:['arena-0-0','0-boss','1-boss','2-boss','3-boss','4-boss','5-boss','6-boss','7-0','7-1','7-2','7-3','7-4'],champion:true}
  };
  for(const [name,f] of Object.entries(faelle))for(const pause of [120,300,500,900]){
    const r=await p.evaluate(async([f,pause])=>{
      const S=G.state,ruhe=ms=>new Promise(r=>setTimeout(r,ms));
      G.saveGame=()=>Promise.resolve(true);
      Object.assign(S,{sideId:null,battle:null,champion:false,events:[],quests:{},pendingEvo:[],team:[G.makeMonster('flamgeddon',90),G.makeMonster('aquatlas',90)],leadIdx:0,...JSON.parse(JSON.stringify(f))});
      G.trainerCache=null;G.dialogAktiv=false;G.moveLock=false;G.arenaGateOpen=false;S.arenaPuzzle=null;
      if(f.loc==='arena'){G.initArenaPuzzle(f.area);if(f.bild)S.arenaPuzzle.bild=f.bild.slice();}
      G.enterWorld();
      await G.movePlayer(...f.facing);   // der erste Kampf
      if(S.mode!=='battle'){const g=G.hierTrainers().find(t=>t.key===f.gegner);G.startTrainerBattle(g,!!f.champion);}
      const erster=S.battle;if(erster.trainer.key!==f.gegner)throw Error('Falscher Gegner '+erster.trainer.key);
      for(let i=0;i<1500&&S.mode==='battle';i++){
        const B=[...document.querySelectorAll('#screen-battle button')].filter(q=>q.getClientRects().length&&!q.disabled);
        if(B.length)B[0].click();if(G.skipFn)G.skipFn();await ruhe(4);
      }
      if(S.mode!=='world'||!G.isDone(f.gegner))throw Error('Nicht gewonnen: '+S.mode);
      const hinweis=document.getElementById('worldHint').textContent;
      let fragen=0;
      for(let i=0;i<8;i++){document.getElementById('btnConfirm').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,isPrimary:true}));await ruhe(pause);
        if(G.dialogAktiv)fragen++;if(S.battle!==erster)return {hinweis,fragen,kampf:i+1};}
      const toast=document.getElementById('worldToast').textContent;
      // bewusst: einmal umdrehen, wieder hinschauen, fragen, in Ruhe bestätigen
      const [dx,dy]=f.facing;S.facing=[dx,dy];const quer=dx?[0,1]:[1,0];
      const weg=[S.px,S.py];await G.movePlayer(...quer);if(S.px!==weg[0]||S.py!==weg[1])await G.movePlayer(-quer[0],-quer[1]);
      await G.movePlayer(dx,dy);G.drawWorld();const wieder=document.getElementById('worldHint').textContent;
      G.confirmAction();const gefragt=!!G.rematchOffer;await ruhe(120);G.confirmAction();const zuFrueh=S.mode;
      await ruhe(600);G.confirmAction();const kampf=[S.mode,S.battle?.rematch,S.battle?.trainer?.key];
      S.mode='world';S.battle=null;G.dialogAktiv=false;G.enterWorld();
      return {hinweis,fragen,kampf:0,toast,wieder,gefragt,zuFrueh,nochmal:kampf};
    },[f,pause]);
    assert.equal(r.kampf,0,name+', ✓ alle '+pause+' ms: nach '+r.kampf+' weiteren Drücken beginnt die Revanche');
    assert.equal(r.fragen,0,name+', ✓ alle '+pause+' ms: Die Frage nach der Revanche geht auf');
    assert.doesNotMatch(r.hinweis,/Revanche/,name+': Der Hinweis lädt direkt nach dem Kampf zum Drücken ein');
    assert.match(r.toast,/Schritt/,name+': Das Häkchen bleibt ohne Erklärung stumm');
    assert.match(r.wieder,/Revanche/,name+': Nach dem Umdrehen fehlt das Angebot');
    assert.equal(r.gefragt,true,name);
    assert.equal(r.zuFrueh,'world',name+': Ein Doppeltipp bestätigt die Revanche');
    assert.deepEqual(r.nochmal,['battle',true,f.gegner],name);
  }
  assert.deepEqual(p.meldungen,[]);
  console.log('OK · Nach dem Sieg weitergedrückt: drei Gegner, vier Geschwindigkeiten, keine ungewollte Revanche');
}
async function pruefen(){
  const b=await los();
  try{
    const p=await auf(b,process.argv[2]?{url:process.argv[2]}:{});
    const vorMilo=defeated=>nach(p,'proroute',0,13,10,null,{defeated,facing:[0,-1]});
    const dialog=p.locator('#npcBox');
    const bestaetigen=p.locator('#btnConfirm');
    const oben=p.locator('.dpad [data-dir="up"]');
    const status=()=>p.evaluate(()=>[G.state.mode,G.state.battle?.rematch??null,G.dialogAktiv]);

    await vorMilo(['pro-0']);
    const vorher=await p.evaluate(()=>G.snapshot());
    await oben.dispatchEvent('pointerdown',{isPrimary:true,button:0,pointerId:1});
    await p.waitForTimeout(540);  // mehrere Wiederholungen des Steuerkreuzes
    await oben.dispatchEvent('pointerup',{isPrimary:true,button:0,pointerId:1});
    await p.keyboard.press('ArrowUp');
    assert.deepEqual(await status(),['world',null,false]);
    assert.match(await p.locator('#worldHint').innerText(),/Revanche/);
    await bestaetigen.tap();
    assert.match(await dialog.innerText(),/Wanderer Milo/);
    await p.locator('#rematchBack').tap();
    assert.deepEqual(await p.evaluate(()=>G.snapshot()),vorher);
    await p.keyboard.down('Enter');
    await p.keyboard.down('Enter');  // Tastenwiederholung darf keinen Kampf starten
    await p.keyboard.up('Enter');
    assert.deepEqual(await status(),['world',null,true]);
    await p.keyboard.press('Escape');
    assert.equal(await dialog.isVisible(),false);
    await bestaetigen.tap();
    await p.keyboard.press('ArrowLeft');
    assert.deepEqual(await status(),['world',null,false]);
    assert.equal(await p.evaluate(()=>G.state.px),12);

    await vorMilo(['pro-0']);
    await p.keyboard.press('Enter');
    await p.locator('#npcNext').tap();
    assert.deepEqual(await status(),['battle',true,false]);
    assert.equal(await p.evaluate(()=>G.state.battle.trainer.key),'pro-0');
    await vorMilo([]);
    await oben.tap();
    assert.deepEqual(await status(),['battle',false,false]);
    assert.deepEqual(p.meldungen,[]);
    console.log('OK · Erstkampf, Zusammenstoß, Abbruch, Weitergehen und Revanche');
    await nachDemSieg(p);
  }finally{await b.close();}
}
pruefen().catch(e=>{console.error(e);process.exitCode=1;});
