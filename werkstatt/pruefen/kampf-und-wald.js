// Mit der lokalen Testkopie aus haken_alle.py starten. Jeder Durchgang erhält einen leeren Browserkontext.
const assert=require('node:assert/strict');

function pruefeAnsicht(){
  const s=G.state,el=id=>document.getElementById(id);
  const rect=n=>{
    const {x,y,width,height}=n.getBoundingClientRect();
    return [x,y,width,height].map(v=>Math.round(v*10)/10);
  };
  const gleich=(a,b)=>a.every((v,i)=>Math.abs(v-b[i])<1);
  const ok=(v,m)=>{if(!v)throw Error(innerWidth+' × '+innerHeight+' · '+m);};
  const team=['blattmonarch','aquatlas','flamgeddon','spuktyrann','dreiwart','vielhaupt'].map(id=>G.makeMonster(id,50));
  Object.assign(s,{team,loc:'arena',area:7,leadIdx:0,defeated:[],px:10,py:15,
    bag:{supertrank:8,beleber:2},starter:'blattli',money:3000,partner:team[4]});
  team[0].moves=['todesstroemung','ewigkeitsschlag','neunschweifzorn','infernoklinge'];
  G.restoreAP(team[0]);
  G.startTrainerBattle(G.AREAS[7].trainers[0]);
  G.setMsg('Kurze Nachricht.');
  const bild=rect(el('battleCanvas')),menue=rect(el('actionMain')),text=rect(el('msgBox'));
  const check=(id,knopf=true)=>{
    ok(gleich(bild,rect(el('battleCanvas'))),'Bild verschoben bei '+id);
    const feld=el(id);
    if(!knopf)return;
    ok(gleich(menue,rect(feld))&&gleich(text,rect(el('msgBox'))),'Menü verschoben bei '+id);
    ok(feld.scrollHeight<=feld.clientHeight+1&&feld.scrollWidth<=feld.clientWidth+1,'Scrollen bei '+id);
    for(const b of feld.querySelectorAll('button')){
      if(!b.offsetHeight)continue;
      ok(b.offsetHeight>=44&&b.scrollWidth<=b.clientWidth+1&&b.scrollHeight<=b.clientHeight+1,'Knopf '+b.innerText);
    }
  };
  check('actionMain');
  ok(bild[1]+bild[3]<=text[1]&&bild[3]>=100,'Kampfbild verdeckt');
  for(const n of [4,2,1]){
    team[0].moves.length=n;G.restoreAP(team[0]);
    el('btnFight').click();check('actionSub');
    el('actionSub').lastElementChild.click();check('actionMain');
  }
  el('btnBag').click();check('actionSub',false);
  G.setActions('main');el('btnCatch').click();check('actionSub',false);
  G.setMsg('Lange Nachricht. '.repeat(30));G.lockActions();check('actionContinue',false);
  G.setActions('none');check('actionMain',false);
  const b=s.battle;
  Object.assign(b,{double:true,pSlots:[0,4],eSlots:[0,1],orders:[],busy:false});
  G.promptNext();check('actionMain');el('btnFight').click();check('actionSub');
  return {bild,menue};
}

function pruefeRegeln(){
  const ok=(v,m)=>{if(!v)throw Error(m);};
  const s=G.state,mon=id=>G.makeMonster(id,36);
  const a=mon('flamgeddon'),b=mon('spuktyrann'),c=mon('nattrax'),d=mon('erzkoloss');
  Object.assign(s,{mode:'world',team:[a,b,c,d],loc:'arena',area:1,leadIdx:0,defeated:[],events:[],
    starter:'flamko',px:10,py:15,partner:null,battle:null,bag:{},facing:[0,-1]});
  G.initArenaPuzzle(1);
  const nebel=s.arenaPuzzle.seen;
  ok(nebel.size===5&&!nebel.has('9,14')&&!G.weltLeute().length,'Eintritt Waldhalle');
  G.revealFog(8,14);
  ok(!G.weltLeute().length,'Trainer zu früh sichtbar');
  G.revealFog(7,14);
  ok(G.weltLeute().length===1&&nebel.has('6,14'),'Trainer fehlt am Nachbarfeld');
  s._tab='team';G.showMenu();
  const liste=document.getElementById('menuList');
  liste.children[2].click();
  Array.from(liste.querySelectorAll('button')).find(b=>b.textContent==='Als Doppelpartner').click();
  ok(s.partner===c,'Auswahl im Teammenü');
  const save=G.snapshot();
  G.applySave(JSON.parse(JSON.stringify(save)));
  ok(s.arenaPuzzle.seen.size===nebel.size&&s.partner===s.team[2],'Nebel oder Doppelpartner nach Laden');
  delete save.partnerIdx;
  G.applySave(JSON.parse(JSON.stringify(save)));
  ok(G.doppelPartner()===s.team[1],'Alte automatische Partnerwahl');
  ok(G.typeMult('Feuer','Geist')===2&&G.typeMult('Gift','Kampf')===2,'Typen');
  ok(!G.canStatus(c,'gift')&&!G.canStatus(d,'gift')&&G.canStatus(a,'gift'),'Vergiftung');
  ok(!G.calcDamage(a,G.MOVES.rempler,b).dmg&&!G.calcDamage(c,G.MOVES.toxinflut,d).dmg,'Immunität');
  ok(G.calcDamage(a,G.MOVES.lichtlanze,b).dmg>0&&G.calcDamage(a,G.VERZWEIFLER,b).dmg>0,'Ausnahmen');
  s.area=4;G.initArenaPuzzle(4);s.px=19;s.py=8;
  const phase=t=>{G.wfx.t=t;G.drawWorldStatus(G.locRows());return document.getElementById('worldHint').dataset.window;};
  ok(phase(0)==='go'&&phase(2)==='hold'&&phase(4)==='wait','Kraterhalle');
  s.area=7;G.initArenaPuzzle(7);s.px=10;s.py=15;s.partner=s.team[3];
  G.startTrainerBattle(G.AREAS[7].trainers[2]);
  ok(s.battle.pSlots.join(',')==='0,3','Startduo');
  s.partner.hp=0;
  ok(G.doppelPartner()===s.team[1],'Ersatz für erschöpften Partner');
  return true;
}

async function pruefeSchwebe(){
  const s=G.state,a=G.makeMonster('flamko',6);
  Object.assign(s,{team:[a],starter:'flamko',leadIdx:0,loc:'arena',area:1,defeated:[],partner:null});
  G.startTrainerBattle({name:'Test',intro:'Test',kind:'normal',team:[{id:'spuki',lvl:36}]});
  const ziel=s.battle.enemy();
  const hp=ziel.hp;
  await G.applyMove(a,ziel,G.MOVES.rempler,true,null);
  if(!G.schwebt(ziel)||ziel.hp!==hp)throw Error('Immunität verbraucht Schwebe');
  G.calcDamage(a,G.MOVES.lichtlanze,ziel);
  if(!G.schwebt(ziel))throw Error('Schadensvorschau verbraucht Schwebe');
  await G.applyMove(a,ziel,G.MOVES.lichtlanze,true,null);
  G.resetStages(ziel);
  if(G.schwebt(ziel)||ziel.hp>=hp)throw Error('Schwebe nach einem Treffer und Wechsel');
  a.moves=['rempler'];ziel.moves=['spukschlag'];G.restoreAP(a);G.restoreAP(ziel);
  G.showMoves();
  const erste=document.getElementById('actionSub').children[0];
  if(erste.disabled||!erste.textContent.startsWith('Verzweifler'))throw Error('Notangriff fehlt');
  return true;
}

async function pruefeEingaben(){
  const s=G.state,el=id=>document.getElementById(id);
  const warte=ms=>new Promise(r=>setTimeout(r,ms));
  const ok=(v,m)=>{if(!v)throw Error(m);};
  Object.assign(s,{team:[G.makeMonster('flamko',12)],loc:'arena',area:1,leadIdx:0,
    px:10,py:15,starter:'flamko',defeated:[],events:[],battle:null});
  G.initArenaPuzzle(1);G.enterWorld();
  const links=document.querySelector('.dpad [data-dir="left"]');
  const taste=ev=>links.dispatchEvent(new PointerEvent(ev,{isPrimary:true,button:0,pointerType:'touch'}));
  taste('pointerdown');taste('pointercancel');await warte(390);
  ok(s.px===9,'Abgebrochene Berührung läuft weiter');
  taste('pointerdown');window.dispatchEvent(new Event('blur'));await warte(390);
  ok(s.px===8,'Bei Fokusverlust weitergelaufen');
  const wisch=(name,touches,changedTouches=[])=>{
    const ev=new Event(name);
    Object.assign(ev,{touches,changedTouches});el('worldCanvas').dispatchEvent(ev);
  };
  const a={clientX:10,clientY:100,identifier:1},b={clientX:50,clientY:100,identifier:1};
  wisch('touchstart',[a]);wisch('touchcancel',[]);wisch('touchend',[],[b]);
  wisch('touchstart',[a,b]);wisch('touchend',[],[b]);await warte(150);
  ok(s.px===8,'Mehrfinger-Geste oder Abbruch');
  wisch('touchstart',[a]);wisch('touchend',[],[b]);await warte(160);
  ok(s.px===9,'Einzelnes Wischen');
  return true;
}

async function start(){
  const {los,auf}=require('./start.js');
  const browser=await los();
  try{
    for(const [w,h] of [[320,568],[375,567],[390,664],[390,844],[430,932],[568,320],[667,375],[844,390],[1024,768]]){
      const p=await auf(browser,{w,h,d:2});
      try{
        console.log(w,h,await p.evaluate(pruefeAnsicht));
        assert.deepEqual(p.meldungen,[]);
      }finally{await p.context().close();}
    }
    for(const test of [pruefeRegeln,pruefeSchwebe,pruefeEingaben]){
      const p=await auf(browser);
      try{assert.equal(await p.evaluate(test),true);}
      finally{await p.context().close();}
    }
  }finally{await browser.close();}
}
if(require.main===module)start().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={pruefeAnsicht,pruefeRegeln,pruefeSchwebe,pruefeEingaben};
