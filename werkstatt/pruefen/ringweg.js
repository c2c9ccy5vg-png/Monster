// In einer separaten Testkopie mit haken_alle.py aufrufen. Verändert den Testspielstand.
async function pruefeRingweg(){
  const s=G.state,ok=(v,t)=>{if(!v)throw Error(t);};
  const n=G.MOVES,arten={};
  for(const [key,m] of Object.entries(n)){
    ok(typeof m.kontakt==='boolean'&&(!m.power?m.art==='Status':['Physisch','Energie'].includes(m.art)),key);
    arten[m.art]=(arten[m.art]||0)+1;
  }
  ok(G.DEX_ORDER.length===77&&Object.keys(n).length===208,'Katalog');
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
    return {arten,wege:paare/2,erreichbareFelder:felder,katalog:G.DEX_ORDER.length};
  }finally{Math.random=ursprung;}
}
if(typeof module!=='undefined')module.exports={pruefeRingweg};
