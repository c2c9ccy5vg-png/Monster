// In einer eigenen Testkopie mit haken_alle.py ausführen. Spielstand und Zufall bleiben lokal.
async function pruefeTaktik(){
  const s=G.state,M=G.MOVES;
  const ok=(v,fehler)=>{if(!v)throw Error(fehler);};
  const namen=new Set(),typen={},lernbar=new Set();
  for(const liste of Object.values(G.LEARNSETS))for(const [,id] of liste)lernbar.add(id);
  for(const it of Object.values(G.ITEMS))if(it.kind==='scroll')lernbar.add(it.move);
  for(const [id,m] of Object.entries(M)){
    ok(lernbar.has(id)&&!namen.has(m.name),'Unerreichbar oder doppelt '+id);
    ok(G.moveAP(m)>0&&G.moveAcc(m)>0&&G.moveAcc(m)<=100&&G.moveDesc(m),'Daten '+id);
    namen.add(m.name);typen[m.type]=(typen[m.type]||0)+1;
  }
  ok(namen.size===208&&Object.keys(G.TYPE_COLORS).every(t=>typen[t]===16),'Attacken je Typ');
  const neu=(id,attacken,lvl=30)=>{
    const m=G.makeMonster(id,lvl);
    m.moves=attacken;G.restoreAP(m);G.resetStages(m);
    return m;
  };
  function kampf(a,z,partner,andere){
    const doppelt=!!partner;
    const b={kind:'normal',double:doppelt,over:false,busy:false,idx:0,orders:[],
      trainer:{kind:'normal',smart:true,name:'Test'},enemyTeam:andere?[z,andere]:[z],
      pSlots:doppelt?[0,1]:null,eSlots:doppelt?[0,1]:null,enemy(){return this.enemyTeam[this.idx];}};
    Object.assign(s,{team:partner?[a,partner]:[a],leadIdx:0,partner:partner||null,
      area:0,loc:'arena',battle:b,starter:'flamko',defeated:[]});
    return b;
  }
  const aktion=(a,z,k,slot=null)=>G.applyMove(a,z,M[k],s.team.includes(a),slot);
  const zufall=Math.random,timer=window.setTimeout;
  try{
    // Feste normale Treffer ohne kritische Treffer. Nur die Lesepausen verkürzen.
    Math.random=()=>.5;
    window.setTimeout=(f,ms,...args)=>timer(f,ms>=750?0:ms,...args);
    let a=neu('draklin',['zinnenflug','doppelkick','brandritt','deckung']);
    let z=neu('flamko',['rempler']);
    let b=kampf(a,z);
    const normal=G.curWeather();
    await aktion(a,z,'regenlied');
    ok(G.kampfWetter()===G.WEATHER.regen&&G.curWeather()===normal,'Kampfwetter');
    ok(G.klimaAktiv(M.wolkenblitz)&&G.effektStaerke(M.wolkenblitz)===28,'Wetterbonus');
    for(let i=3;i>0;i--){G.taktikAbschluss();ok(b.wetter.rest===i,'Wetterschritte');}
    G.taktikAbschluss();ok(!b.wetter&&G.kampfWetter()===normal,'Wetterende');
    await aktion(a,z,'sonnenruf');await aktion(z,a,'schneeruf');
    ok(G.klimaAktiv(M.winteratem)&&!G.klimaAktiv(M.mittagsglut),'Wetterwechsel');
    const ap=a.ap[1],vor=z.hp,einzeln=G.calcDamage(a,M.doppelkick,z,true).dmg;
    await aktion(a,z,'doppelkick',1);
    ok(a.ap[1]===ap-1&&vor-z.hp===2*einzeln,'Zwei Treffer, einmal AP');
    const hpVor=z.hp;
    await aktion(a,z,'dreifachschlag');
    ok(hpVor-z.hp===3*G.calcDamage(a,M.dreifachschlag,z,true).dmg&&G.moveAP(M.dreifachschlag)===5,'Dreiwarts Dreifachschlag');
    z.hp=4;
    const kp=a.hp;
    await aktion(a,z,'brandritt',2);
    ok(z.hp===0&&a.hp===kp-1,'Kein Rückstoß auf überschüssigen Schaden');
    z=neu('spuki',['rempler']);b=kampf(a,z);
    const ohne=a.hp;
    await aktion(a,z,'rempler');
    Math.random=()=>.99;await aktion(a,z,'wagnis');Math.random=()=>.5;
    ok(z.hp===z.maxHp&&a.hp===ohne&&G.schwebt(z),'Kein Rückstoß nach Fehlschlag oder Immunität');
    const erster=G.calcDamage(a,M.perlenkette,z,true).dmg;
    await aktion(a,z,'perlenkette');
    ok(!G.schwebt(z)&&z.maxHp-z.hp===erster+G.calcDamage(a,M.perlenkette,z,true).dmg,'Schwebe einmal');
    a=neu('aquatlas',['perlenkette'],50);z=neu('brockel',['steinwurf'],5);kampf(a,z);
    await aktion(a,z,'perlenkette',0);
    ok(z._robust&&z.hp===0,'Robust gilt für den ersten Treffer');
    a=neu('flamko',['deckung','rempler']);z=neu('draklin',['zwillingsbiss']);
    a.spd=1;z.spd=200;b=kampf(a,z);
    await G.doRound({type:'move',idx:0});
    ok(a.hp===a.maxHp&&G.schutzPause(a,M.deckung)&&z.ap[0]===G.moveAP(M.zwillingsbiss)-1,'Deckung vor ganzer Serie');
    G.showMoves();
    ok(document.getElementById('actionSub').children[0].disabled,'Schutzpause angezeigt');
    await G.doRound({type:'move',idx:1});
    ok(a.hp<a.maxHp&&!G.schutzPause(a,M.deckung),'Deckung läuft ab');
    a.hp=a.maxHp;
    await aktion(a,z,'deckung');await aktion(z,a,'giftwolke');
    ok(!a.status,'Schutz vor Status');
    await aktion(z,a,'giftwolke');ok(a.status==='gift','Schutz nur für eine Attacke');
    a.status=null;b=kampf(a,z);
    await aktion(a,z,'deckung');await aktion(z,a,'schutzbruch');
    ok(a.hp<a.maxHp&&a.stDef===-1&&!b.deckung.has(a),'Durchbruch');
    a=neu('flamko',['funkenbiss']);z=neu('flamko',['rempler']);a.spd=1;z.spd=200;
    b=kampf(a,z);z.hp=1;z.level=1;
    // Eine Reserve erlaubt den Test einer abgekürzten Runde ohne Siegdialog.
    b.enemyTeam.push(neu('flamko',['rempler']));b.wetter={id:'regen',rest:2};
    await G.doRound({type:'move',idx:0});
    ok(z.hp===0&&a.hp===a.maxHp&&b.idx===1&&b.wetter.rest===1,'Vorrang und Wetter beim K. o.');
    a=neu('aquappi',['quellsegen','regenlied']);z=neu('erzling',['eisenhagel','stahlfeder']);
    const freund=neu('blattli',['blattwall','taukelch']),zweiter=neu('spuki',['moorlicht']);
    b=kampf(a,z,freund,zweiter);
    freund.hp=10;freund.status='brand';
    G.chooseDoubleMove(0);
    ok(b.orders.length===1&&G.selectorMon()===freund,'Partnerhilfe ohne gegnerische Zielwahl');
    await aktion(a,z,'quellsegen',0);
    ok(freund.hp===10+Math.floor(freund.maxHp*.3)&&z.hp===z.maxHp,'Partnerheilung');
    await aktion(a,z,'taukelch');
    ok(!freund.status,'Partnerstatus');
    await aktion(z,a,'schlachtruf');ok(zweiter.stAtk===2&&!a.stAtk,'Gegnerische Hilfe');
    await aktion(freund,z,'blattwall');
    const block=await aktion(z,a,'eisenhagel',0);
    ok(block.geblockt&&a.hp===a.maxHp,'Partnerschutz');
    a.hp=2;z.spd=1;
    ok(G.aiChooseIdx(z,a)===1,'KI sichert Treffer mit Vorrang');
    b.pSlots[1]=null;freund.hp=0;
    await aktion(a,z,'quellsegen');
    ok(a.hp>2&&!freund.hp,'Allein Selbstheilung');
    a=neu('flamko',['glutregen']);z=neu('erzling',['schildwacht']);
    const r=neu('draklin',['schuppenhut']),q=neu('flamko',['rempler']);
    b=kampf(a,z,r,q);q.hp=Math.floor(q.maxHp*.25);
    a.spd=999;z.spd=1;
    b.orders=[{m:a,move:M.glutregen,slot:0},{m:r,move:M.schuppenhut,slot:0}];
    const hp=q.hp;
    await G.doRoundDouble();
    ok(z.hp<z.maxHp&&q.hp===hp&&a.ap[0]===G.moveAP(M.glutregen)-1,'Schutz gegen einen Flächentreffer im Doppel');
    ok(!b.busy&&!b.over&&b.orders.length===0,'Nächste Runde im Doppel');
    a=neu('flamko',['glutperlen']);z=neu('flamko',['rempler']);kampf(a,z);
    a.ap[0]=0;
    const notschaden=G.calcDamage(a,G.VERZWEIFLER,z,true).dmg;
    await aktion(a,z,'glutperlen',0);
    ok(a.ap[0]===0&&z.maxHp-z.hp===notschaden,'Keine Serie mit leeren AP');
    return {attacken:namen.size,typen:Object.keys(typen).length,einzel:true,doppel:true};
  }finally{Math.random=zufall;window.setTimeout=timer;}
}
async function test(){
  const {los,auf}=require('./start.js');
  const b=await los();
  try{
    const p=await auf(b);
    console.log(await p.evaluate(pruefeTaktik));
    if(p.meldungen.length)throw Error(p.meldungen.join(' / '));
  }finally{await b.close();}
}
if(require.main===module)test().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={pruefeTaktik};
