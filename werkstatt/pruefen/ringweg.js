// In einer separaten Testkopie mit haken_alle.py aufrufen. Verändert den Testspielstand.
async function pruefeRingweg(){
  const s=G.state,ok=(v,t)=>{if(!v)throw Error(t);};
  const n=G.MOVES,arten={};
  for(const [key,m] of Object.entries(n)){
    ok(typeof m.kontakt==='boolean'&&(!m.power?m.art==='Status':['Physisch','Energie'].includes(m.art)),key);
    arten[m.art]=(arten[m.art]||0)+1;
  }
  ok(G.DEX_ORDER.length===89&&Object.keys(n).length===208,'Katalog');
  for(const id of Object.keys(G.DEX)){
    const m=G.makeMonster(id,60);
    ok(['maxHp','atk','def','ene','res','spd'].every(k=>Number.isFinite(m[k])&&m[k]>0),id);
    ok(m.moves.length&&m.moves.length<=4&&m.moves.some(k=>n[k].power),id+' Auswahl');
  }
  for(const a of G.AREA_DEFS.concat(Object.values(G.RING))){
    ok(!a.gewichte||a.gewichte.length===a.roster.length,'Gewichte '+a.name);
    ok(a.roster.every(k=>G.DEX[k]),'Unbekannte Familie');
  }
  const ursprung=Math.random;
  try{
    Math.random=()=>.5;
    const frisch=()=>G.applySave({v:7,team:[G.makeMonster('flamko',12)],starter:'flamko',
      loc:'route',area:0,px:11,py:14,citiesVisited:[0],defeated:['0-boss'],found:[]});
    frisch();s.mode='world';
    for(const k of ['flamgeddon','aquatlas','blattgigant','spukfuerst']){
      const d=G.DEX[k],m=G.makeMonster(k,41);
      ok(G.speciesForLevel(G.FAMILY_OF[k],60)===k,'Trainer mit freier Entwicklung');
      m.held=d.evoItem;ok(!G.canEvolve(m),'Zu früh '+k);
      m.level=42;m.held=null;ok(!G.canEvolve(m),'Ohne Item '+k);
      m.held=d.evoItem;ok(G.canEvolve(m),'Keine Entwicklung '+k);
      const alt=m.moves.join();G.evolveOnce(m);
      ok(m.id===d.evo&&m.moves.join()===alt,'Entwicklung '+k);
      if(G.DEX[m.id].erbe)ok(G.relearnPool(m).includes(G.DEX[m.id].erbe),'Lehrer '+k);
      s.team.push(m);
    }
    const ids=s.team.map(m=>m.id).join();
    ok(G.fromCode(G.toCode())&&ids===s.team.map(m=>m.id).join(),'Neue Formen laden');
    const a=G.makeMonster('flamgeddon',50),z=G.makeMonster('blattgigant',50);
    G.resetStages(a);G.resetStages(z);
    const schaden=m=>G.calcDamage(a,m,z,true).dmg;
    const nah=n.rempler,fern=n.schockwelle,ph=schaden(nah),en=schaden(fern);
    a.status='brand';ok(schaden(nah)<ph&&schaden(fern)===en,'Brand');a.status=null;
    z.res*=2;ok(schaden(nah)===ph&&schaden(fern)<en,'Resistenz');
    a.ene*=2;ok(schaden(nah)===ph&&schaden(fern)===en,'Energie');
    z.def*=2;ok(schaden(nah)<ph&&schaden(fern)===en,'Verteidigung');
    a.atk*=2;ok(schaden(nah)===ph,'Angriff');
    s.team=[a];s.battle={trainer:{kind:'normal'},double:false,enemyTeam:[z],idx:0,enemy:()=>z};
    const hp=a.hp;
    await G.applyMove(a,z,n.steinwurf,true,null);ok(a.hp===hp,'Distanz löst Dornen aus');
    await G.applyMove(a,z,nah,true,null);ok(a.hp<hp,'Kontakt fehlt');
    a.hp=10;z.hp=1;await G.applyMove(a,z,n.wurzelgericht,true,null);
    ok(a.hp===10,'Heilung durch überschüssigen Schaden');
    frisch();
    let paare=0,felder=0;
    for(const [id,punkte] of Object.entries(G.WEGNETZ)){
      const ring=G.RING[id];
      Object.assign(s,{area:ring?0:+id.slice(5),loc:ring?'side':'route',sideId:ring?id:null});
      const rows=G.locRows(),start=ring?ring.spawn:[10,15];
      ok(rows.every(r=>r.length===22)&&G.weltPruef(rows)===G.WELT.orte[id].k,'Grafik '+id);
      const offen=[start],gesehen=new Set([start.join()]);
      for(const [x,y] of offen)for(const [u,v] of [[x-1,y],[x+1,y],[x,y-1],[x,y+1]]){
        if(!gesehen.has([u,v].join())&&!G.isBlocked(u,v)&&!'NCSADH'.includes(G.tileAt(u,v))){
          gesehen.add([u,v].join());offen.push([u,v]);
        }
      }
      if(ring)felder+=gesehen.size;
      for(const p of punkte){
        ok(gesehen.has([p.x,p.y].join()),'Unerreichbar '+id+' '+p.x+','+p.y);
        if(p.ziel){
          ok(G.WEGNETZ[p.ziel].some(z=>z.ziel===id&&z.x===p.pos[0]&&z.y===p.pos[1]&&z.pos.join()===[p.x,p.y].join()),'Kein Rückweg '+id);
          paare++;
        }
      }
      if(ring){
        for(const np of G.SIDE_AREAS[id].npcs){
          ok(offen.some(([x,y])=>Math.abs(x-np.pos[0])+Math.abs(y-np.pos[1])===1),'Nicht ansprechbar '+np.n);
        }
        ok(ring.pickups.every(p=>gesehen.has(p.pos.join())),'Fund '+id);
        ok(offen.some(([x,y])=>G.tileAt(x,y)===','),'Gras '+id);
      }
    }
    const druck=async()=>G.movePlayer(0,1,true);
    frisch();s.defeated=[];await druck();ok(s.loc==='route','Bruno umgangen');
    s.defeated=['0-boss'];await druck();ok(s.sideId==='quellhain','Abzweig');
    const hin=async ziel=>{
      const q=G.WEGNETZ[G.weltOrt()].find(q=>q.ziel===ziel||q.stein===ziel);
      ok(q,'Zeichen fehlt '+ziel);s.px=q.x;s.py=q.y;await druck();
    };
    await hin('muschelgrund');await hin('muschelgrund');
    ok(!s.bag.tiefenperle,'Perle zu früh');
    await hin('nordklang');
    ok(G.fromCode(G.toCode())&&G.ringSpur('nordklang')&&s.sideId==='muschelgrund','Zwischenstand');
    await hin('ostklang');await hin('muschelgrund');await hin('muschelgrund');
    ok(s.bag.tiefenperle===1,'Perle einmalig');
    await hin('windbruch');await hin('route3');
    ok(s.loc==='side','Abkürzung trotz fehlender Halle');
    s.defeated.push('1-boss','2-boss');await hin('route3');
    ok(s.loc==='side','Wrack übersprungen');
    await hin('glutgrat');await hin('glutgrat');ok(!s.bag.glutkern,'Ofen zu früh');
    G.checkSidePickup(5,22);await hin('glutgrat');await hin('glutgrat');ok(s.bag.glutkern===1,'Glutkern einmalig');
    s.defeated.push('3-boss','4-boss');await hin('windbruch');await hin('route5');
    ok(s.loc==='side','Schmiede übersprungen');
    await hin('windbruch');ok(s.bag.ahnenstein===1,'Vier Orte');
    s.found.push(G.LORE_GATES[2].foundKey,G.LORE_GATES[4].foundKey);
    await hin('route5');ok(s.loc==='stadt'&&s.area===5,'Erster Besuch');
    frisch();await druck();await hin('route0');ok(s.area===0&&s.loc==='route','Rückkehr');
    const familien=await pruefeRingfamilien();
    return {arten,familien,wege:paare/2,erreichbareFelder:felder,katalog:G.DEX_ORDER.length};
  }finally{Math.random=ursprung;}
}

// Zusätzliche Prüfungen für die zwölf Arten, die vier Gespräche und die Vorführungen.
// Mit haken_alle.py in einer separaten Testkopie ausführen. Überschreibt deren Testspielstand.
async function pruefeRingfamilien(){
  const s=G.state,ok=(v,t)=>{if(!v)throw Error(t);};
  const reihen=[
    ['quellhain','mooskalb','farnrind','hainochse',14,30,'robust'],
    ['windbruch','klette','hakenpelz','wanderdorn',14,30,'dornenpanzer'],
    ['muschelgrund','schilfschnabel','halmfloeter','teichkantor',16,30,'regenerator'],
    ['glutgrat','brandmolch','quellmolch','thermolotl',16,32,'felsenfest']
  ];
  const ids=reihen.flatMap(r=>r.slice(1,4)),frisch=ort=>{
    G.applySave({v:7,team:[G.makeMonster('flamko',12)],starter:'flamko',area:0,
      loc:'side',sideId:ort,px:G.RING[ort].spawn[0],py:G.RING[ort].spawn[1],defeated:['0-boss']});
    s.mode='world';
  };
  ok(G.DEX_ORDER.slice(77).join()===ids.join()&&new Set(G.DEX_ORDER).size===89,'Katalogfolge');
  frisch('quellhain');
  for(const [ort,a,b,c,l1,l2,f] of reihen){
    ok(G.RING[ort].roster.includes(a)&&!G.AREA_DEFS.some(g=>g.roster.includes(a)),'Fundgebiet '+a);
    ok(Object.values(G.SIDE_AREAS).filter(g=>g.roster?.includes(a)).length===1,'Doppeltes Vorkommen '+a);
    for(const np of G.SIDE_AREAS[ort].npcs){
      const [px,py]=np.pos;
      G.applySave({v:7,team:[G.makeMonster('flamko',12)],starter:'flamko',area:0,loc:'side',sideId:ort,px,py});
      ok(!G.isBlocked(s.px,s.py)&&Math.abs(s.px-px)+Math.abs(s.py-py)===1,'Alte Position '+np.n);
    }
    const m=G.makeMonster(a,l1-1);
    for(const [level,ziel] of [[l1,b],[l2,c]]){
      m.level=level-1;ok(!G.canEvolve(m),'Zu früh '+ziel);m.level=level;
      ok(G.canEvolve(m),'Entwicklung '+ziel);G.evolveOnce(m);ok(m.id===ziel,'Falsche Entwicklung '+ziel);
    }
    for(const id of [a,b,c]){
      ok(G.LORE[id]&&G.SPRITE_IMG_SRC[id]&&G.FAMILY_OF[id]===a,'Daten '+id);
      ok(G.abilOf({id})===(id==='teichkantor'?'schilfakkord':f),'Fähigkeit '+id);
      for(let lvl=1;lvl<=60;lvl++){
        const moves=G.movesForLevel(id,lvl);
        ok(moves.length<=4&&new Set(moves).size===moves.length&&moves.some(k=>G.MOVES[k].power)&&
          moves.every(k=>G.gelerntBis(id,lvl).includes(k)),'Auswahl '+id+' Lv. '+lvl);
      }
    }
  }
  const w=G.makeMonster('wanderdorn',60);
  ok(w.moves.join()==='rankennetz,dornenspurt,schutzbruch,vorstoss','Automatik Wanderdorn');
  w.moves=['bruchkante','schuttstrom','giftstachel','deckung'];G.restoreAP(w);
  s.team=[w];s.box=ids.map(k=>G.makeMonster(k,40));
  ok(G.fromCode(G.toCode())&&s.box.map(m=>m.id).join()===ids.join()&&
    s.team[0].moves.join()===w.moves.join(),'Neue Arten und eigene Attacken laden');
  const vorher=G.DOPPELTIPP,knopf=id=>document.getElementById(id);
  const links=()=>knopf('npcNext').click(),rechts=()=>knopf('rematchBack').click();
  const text=()=>knopf('npcText').textContent;
  let wahlen=0,duos=0;
  try{
    G.DOPPELTIPP=0;
    for(const [ort] of reihen){
      for(const i of [0,1]){
        frisch(ort);
        const infos=G.RINGSZENEN[ort],personen=infos.personen.map(np=>G.npcAt(...np.pos));
        ok(G.weltLeute().length===2&&G.weltLeute().every(p=>p.b),'Personenbilder '+ort);
        if(ort==='windbruch')ok(!G.isBlocked(11,14),'Hecke blockiert den Weg');
        if(ort==='glutgrat')ok(!G.isBlocked(15,10)&&G.isBlocked(15,9),'Quelle oder Durchgang');
        G.talkTo(personen[0]);links();ok(G.ringWahl,'Auswahl '+ort);
        (i?rechts:links)();wahlen++;
        ok(text()===infos.wahl[i].folge,'Falsche Antwort '+ort);
        links();links();
        ok(!G.dialogAktiv&&G.fromCode(G.toCode())&&G.ringSpur('geschichte:'+ort),'Fortschritt '+ort);
        G.talkTo(personen[0]);ok(text()===infos.echo,'Wiederholung '+ort);
        ok(knopf('npcName').textContent===infos.titel,'Erzählung steht unter dem Namen von '+personen[0].n);links();
        const duo=personen[1].duo;
        G.talkTo(personen[1]);links();
        if(duo){
          ok(G.ringWahl,'Angebot '+ort);
          if(i)rechts();
          else{
            const geld=s.money,team=JSON.stringify(s.team);
            links();ok(text()===duo.text,'Vorführung '+ort);
            if(ort==='muschelgrund')ok(text().includes('Schilfakkord'),'Pelles Erklärung');
            for(const zeile of [...duo.zug,duo.ende]){links();ok(text()===zeile,'Duo '+ort);}
            links();duos++;ok(s.money===geld&&JSON.stringify(s.team)===team,'Ungewollte Belohnung');
          }
        }else for(let j=0;j<4&&G.dialogAktiv;j++)links();
        ok(!G.dialogAktiv&&!G.ringWahl,'Dialog hängt '+ort);
      }
    }
  }finally{G.DOPPELTIPP=vorher;}
  // Tiere auf der Karte: nie durchlaufen, nur durchscheinend, wenn sie die Spielfigur verdecken.
  for(const [ort,tiere] of Object.entries(G.RINGTIERE)){
    frisch(ort);
    for(const [art,x,y,n] of tiere){
      const u=Math.floor(x/22),v=Math.floor((y-1)/22),deckung=(hx,hy)=>{const M=[];G.ringTiere(ort,M,hx,hy);return M.find(m=>m[2]===x-Math.floor(n/2)&&m[3]===y-n)?.[5];};
      ok(G.isBlocked(u,v),art+' in '+ort+' steht auf einem begehbaren Feld');
      for(let i=0;i<50&&deckung(0,0)===undefined;i++)await new Promise(r=>setTimeout(r,40));
      for(const [dx,dy] of [[-1,0],[1,0],[0,1]])ok(deckung((u+dx)*22,(v+dy)*22)===1,art+' in '+ort+' verblasst, obwohl niemand dahinter steht');
      if(v*22-(y-n)>10)ok(deckung(u*22,(v-1)*22)<.7,art+' in '+ort+' verdeckt die Spielfigur');
    }
  }
  const fenna=G.RINGSZENEN.quellhain.personen[0].pos;
  ok(G.RINGTIERE.quellhain.some(([art,x,y])=>art==='hainochse'&&Math.hypot(Math.floor(x/22)-fenna[0],Math.floor((y-1)/22)-fenna[1])<4),'Fenna zeigt auf einen grünen Rücken, den man nicht sieht');
  // Aktive Kämpfer beider Seiten, Reserve, Doppel und Ortswetter.
  const mon=id=>G.makeMonster(id,40),regen=G.WEATHER.regen;
  for(const [ort,spieler,gegner,aktiv] of [
    ['quellhain',['teichkantor'],['flamko'],true],
    ['windbruch',['flamko'],['teichkantor'],true],
    ['glutgrat',['flamko','teichkantor'],['klette','mooskalb'],true],
    ['quellhain',['flamko','klette'],['mooskalb','teichkantor'],true],
    ['quellhain',['flamko','teichkantor'],['klette'],false],
    ['muschelgrund',['teichkantor'],['teichkantor'],false]
  ]){
    frisch(ort);
    const normal=G.curWeather(),d=gegner.length===2,enemyTeam=gegner.map(mon);
    s.team=spieler.map(mon);
    s.battle={double:d,pSlots:[0,1],eSlots:[0,1],enemyTeam,enemy:()=>enemyTeam[0],rounds:0};
    ok(G.ringAuftakt()===aktiv,'Auftakt '+ort);
    if(aktiv){
      ok(G.kampfWetter()===regen&&s.battle.wetter.rest===2,'Zwei Runden');
      G.taktikAbschluss();ok(s.battle.wetter.rest===1,'Eine Runde');G.taktikAbschluss();
    }else if(s.team.length>1)s.leadIdx=1;
    ok(!G.ringAuftakt()&&!s.battle.wetter&&G.kampfWetter()===normal,'Ortswetter oder Wechsel '+ort);
  }
  frisch('quellhain');
  return {arten:ids.length,wahlen,duos};
}

if(typeof module!=='undefined'){
  module.exports={pruefeRingweg,pruefeRingfamilien};
  // node ringweg.js [Adresse]: lädt beide Funktionen in die Testkopie. Bisher lief die Datei in Node ohne jede Prüfung durch.
  if(require.main===module)(async()=>{
    const {los,auf}=require('./start.js'),b=await los();
    try{
      const p=await auf(b,process.argv[2]?{url:process.argv[2]}:{});
      await p.addScriptTag({content:pruefeRingweg+'\n'+pruefeRingfamilien});
      console.log(await p.evaluate(()=>{G.saveGame=()=>Promise.resolve(true);return pruefeRingweg();}),p.meldungen);
      if(p.meldungen.length)process.exitCode=1;
      // „Schilfschnabel“ hat 14 Buchstaben. Im Katalog darf kein Name mitten im Wort umbrechen.
      for(const [w,h] of [[320,568],[375,667],[390,664],[430,932]]){
        const k=await auf(b,{w,h,d:2,...(process.argv[2]?{url:process.argv[2]}:{})});
        const um=await k.evaluate(()=>{
          G.state.seen=G.DEX_ORDER.slice();G.state.caught=G.state.seen.slice();G.showDex();
          const d=[...document.querySelectorAll('#dexGrid .dexcell')].map(c=>c.children[1]),eine=Math.min(...d.map(x=>x.offsetHeight));
          return d.filter(x=>x.offsetHeight>eine*1.5).map(x=>x.textContent);
        });
        if(um.length)throw Error('Katalog bei '+w+' Punkten, umgebrochen: '+um.join(', '));
        await k.context().close();
      }
      console.log('OK · Katalognamen in vier Breiten');
    }finally{await b.close();}
  })().catch(e=>{console.error(e);process.exitCode=1;});
}
