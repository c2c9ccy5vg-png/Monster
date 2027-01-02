// Mit der Testkopie aus haken_alle.py ausführen. Die Prüfung verändert nur den Teststand.
function pruefeTrainerteams(){
  const s=G.state,alle=new Set(),rueck=new Set(),liga=new Set();
  const ok=(v,warum)=>{if(!v)throw Error(warum);};
  function valid(team,key){
    const familien=new Set();
    ok(team.length>0&&team.length<=6,key+' Größe');
    for(const t of team){
      const f=G.FAMILY_OF[t.id],pool=G.gelerntBis(t.id,t.lvl);
      ok(f&&!familien.has(f),key+' doppelt '+f);
      familien.add(f);
      const moves=t.moves||G.movesForLevel(t.id,t.lvl);
      ok(moves.length<=4&&new Set(moves).size===moves.length&&moves.some(k=>G.MOVES[k].power),key+' Attacken '+f);
      for(const k of moves)ok(pool.includes(k)&&G.moveAP(G.MOVES[k])>0,key+' '+f+' Lv.'+t.lvl+' '+k);
    }
    return familien;
  }
  for(const [f,liste] of Object.entries(G.LEARNSETS)){
    let l=0;
    for(const [lvl,k] of liste){
      ok(lvl>=l&&G.MOVES[k]&&G.moveDesc(G.MOVES[k]),f+' Lernliste '+k);
      l=lvl;
    }
    for(let i=1;i<=62;i++)valid([{id:G.speciesForLevel(f,i),lvl:i}],f);
  }
  const meister=G.AREAS.slice(0,7).map((_,a)=>a+'-boss').concat(G.AREAS[7].trainers.map(t=>t.key));
  for(const starter of ['blattli','aquappi','flamko'])for(let area=0;area<=7;area++){
    for(const loc of (area?['route','arena']:['proroute','route','arena'])){
      Object.assign(s,{starter,loc,area,sideId:null,quests:{},champion:false,defeated:[]});
      // in der Liga wartet in jedem der fünf Säle einer
      const alleHier=()=>loc==='arena'&&area===7?[0,1,2,3,4].flatMap(e=>{s.etage=e;return G.buildTrainers();}):G.buildTrainers();
      const liste=alleHier(),beimStart=JSON.stringify(liste);
      ok(beimStart===JSON.stringify(alleHier()),loc+' wechselt beim Betreten');
      for(const t of liste){
        const familien=valid(t.team,t.key);alle.add(t.key);
        if(loc==='arena'&&area===7)for(const f of familien)liga.add(f);
        if(t.dbl)ok(t.team.length>=2,t.key+' Doppel');
        if(t.kind==='boss')ok(!G.canRematch(t),t.key+' zu frühe Revanche');
        s.defeated=[t.key];
        for(const champion of [false,true]){
          s.champion=champion;if(champion)s.defeated=meister.concat(t.key);
          if(!G.canRematch(t))continue;
          rueck.add(t.key);
          const z=G.revancheTeam(t),neu=valid(z,t.key+' Revanche');
          ok(neu.has(G.FAMILY_OF[t.team[0].id])&&[...neu].some(f=>!familien.has(f)),t.key+' Partner');
          ok(JSON.stringify(z)===JSON.stringify(G.revancheTeam(t)),t.key+' wechselt');
        }
        s.champion=false;s.defeated=[];
      }
      ok(beimStart===JSON.stringify(liste),loc+' Original verändert');
    }
  }
  ok(liga.size===22,'Doppelte Familie in der Liga');
  for(const k of Object.keys(G.TRAINERPLAENE))ok(alle.has(k),k+' fehlt im Spiel');
  return {trainer:alle.size,revanchen:rueck.size,liga:liga.size};
}
async function pruefeKombis(){
  const s=G.state,ok=(v,m)=>{if(!v)throw Error(m);};
  const a=G.makeMonster('aquatlas',42),z=G.makeMonster('faustitan',42);
  Object.assign(s,{team:[a],loc:'arena',area:2,leadIdx:0,battle:{enemyTeam:[z],idx:0,enemy:()=>z}});
  G.resetStages(a);G.resetStages(z);
  const m=G.MOVES.sogbrecher,vor=G.calcDamage(a,m,z,true).dmg;
  ok(!G.kombiAktiv(m,z),'Bonus vor Vorbereitung');
  await G.applyMove(a,z,G.MOVES.gezeitenzug,true,null);
  ok(z.stSpd===-1&&G.kombiAktiv(m,z)&&G.calcDamage(a,m,z,true).dmg>vor,'Gezeitenzug');
  ok(G.wirkungHinweis(m,z).includes('+10'),'Anzeige');
  G.resetStages(z);
  ok(!G.kombiAktiv(m,z),'Bonus nach Wechsel');
  z.status='gift';
  ok(G.kombiAktiv(G.MOVES.nachhall,z)&&!G.kombiAktiv(m,z),'Status');
  z.stAtk=-1;z.stDef=-1;
  ok(G.kombiAktiv(G.MOVES.moosgriff,z)&&G.kombiAktiv(G.MOVES.nietenhieb,z),'Wertsenkung');
  ok(!G.kombiAktiv(G.MOVES.fieberstich,{...G.makeMonster('erzkoloss',40),status:'brand'}),'Immunität');
  return true;
}
async function test(){
  const {los,auf}=require('./start.js');
  const b=await los();
  try{
    const p=await auf(b);
    console.log(await p.evaluate(pruefeTrainerteams));
    console.log('Kombis',await p.evaluate(pruefeKombis));
    if(p.meldungen.length)throw Error(p.meldungen.join(' / '));
  }finally{await b.close();}
}
if(require.main===module)test().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={pruefeTrainerteams,pruefeKombis};
