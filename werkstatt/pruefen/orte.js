// Alle Orte in allen Zustaenden: passt die Karte zum Bild, hat jede Person ein Bild, ist alles erreichbar, wie lange dauert ein Bild
const {los,auf,nach,bild}=require('./start.js'),fs=require('fs');(async()=>{const b=await los(),p=await auf(b);let zahl=0,fehl=[];
const orte=await p.evaluate(()=>Object.keys(G.WELT.orte));
const ORT=id=>{let m;if(id==='lichthausen')return['protown',0];if(id==='proroute')return['proroute',0];if(m=id.match(/^(stadt|route|halle)(\d)(?:_(\d))?$/))return[m[1]==='halle'?'arena':m[1],+m[2],undefined,+m[3]||0];return['side',null,id];};
fs.mkdirSync('/tmp/orte',{recursive:true});
const zeiten=[];
for(const id of orte){
  let [loc,area,side,etage]=ORT(id);if(side)area=await p.evaluate(s=>G.SIDE_AREAS[s].parentArea,side);
  for(const lauf of [0,1,2,3]){
    const mehr=await p.evaluate(([lauf,area])=>{
      const S=G.state;S.starter=['flamko','aquappi','blattli','flamko'][lauf];S.defeated=[];S.found=[];S.legends=[];S.quests={};S.champion=false;S.rivals=[];S.npcGifts=[];S.bag={bindungsstein:5};S.events=[];
      if(lauf===1){S.quests={q1:'guardian',q3:'guardian',q5:'guardian',q7:'guardian'};}
      if(lauf===2){S.quests={q1:'guardian',q3:'guardian',q5:'guardian',q7:'guardian'};S.defeated=['guardian-1','guardian-3','guardian-5','guardian-7'].concat([0,1,2,3,4,5,6].map(a=>a+'-boss'));S.bag.kronensplitter=4;}
      if(lauf===3){S.champion=true;S.defeated=[].concat(...[0,1,2,3,4,5,6].map(a=>[a+'-boss']),G.AREAS[7].trainers.map(t=>t.key),['hera']);}
      return {};
    },[lauf,area]);
    const st=side?await p.evaluate(s=>G.SIDE_AREAS[s].spawn,side):[10,15];
    await nach(p,loc,area,st[0],st[1],side,{etage:etage||0});
    const r=await p.evaluate(async()=>{
      const S=G.state,o=G.WELT.orte[G.weltOrt()],rows=G.locRows(),A=[];
      if(!G.weltKarteStimmt(G.weltOrt(),o))A.push('Karte passt nicht zum Bild');
      if(!G.welt.offen)A.push('wurde nicht mit der neuen Grafik gezeichnet');
      const ohne=G.weltLeute().filter(q=>!q.b).map(q=>q.n);if(ohne.length)A.push('ohne Bild: '+ohne.join(', '));
      // Erreichbarkeit mit den Regeln des Spiels, Raetselfelder gelten als frei
      const start=[S.px,S.py],seen=new Set([start.join()]),Q=[start],neben=new Set(),halle=S.loc==='arena';
      const frei=(x,y)=>{const t=(rows[y]||'')[x]||'T';if(halle&&t==='Y'||S.area===7&&halle&&'tbhz'.includes(t))return true;if(halle&&'^v<>'.includes(t))return true;const bl=halle&&S.arenaPuzzle?.kind==='sokoban'&&S.arenaPuzzle.blocks.some(q=>q[0]===x&&q[1]===y);return bl||!G.isBlocked(x,y);};
      while(Q.length){const [x,y]=Q.shift();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const n=[x+a,y+c],k=n.join();neben.add(k);if(seen.has(k)||!frei(...n))continue;const t=(rows[n[1]]||'')[n[0]];if('NSHADC'.includes(t))continue;seen.add(k);Q.push(n);}}
      const muss=[];G.hierTrainers().forEach(t=>t.pos&&muss.push([t.name,t.pos]));
      const npc=S.loc==='protown'?G.PROLOGUE_NPCS:S.loc==='stadt'?(G.NPC_DATA[S.area]||[]).map((n,i)=>({n:n.n,pos:G.CITY_DEFS[S.area].npcs[i]})):S.loc==='side'?G.SIDE_AREAS[S.sideId].npcs||[]:S.loc==='route'?G.ROUTE_NPCS[S.area]||[]:[];
      npc.forEach(n=>n.pos&&!(n.bondStarter&&n.bondStarter===S.starter)&&muss.push([n.n,n.pos]));
      if(S.loc==='side')(G.SIDE_AREAS[S.sideId].pickups||[]).forEach(q=>muss.push(['Fund',q.pos]));
      const L=S.loc==='route'?G.legendFor(S.area):null;if(L)muss.push(['Legende '+L.id,L.pos]);
      rows.forEach((z,y)=>[...z].forEach((t,x)=>{if('NSHADC'.includes(t)&&!(t==='N'&&G.inLeague()&&!G.isDone('7-'+S.etage)))muss.push(['Übergang '+t,[x,y]]);}));
      muss.forEach(([n,q])=>{if(!neben.has(q.join())&&!seen.has(q.join()))A.push('nicht erreichbar: '+n+' '+q);});
      // Bildzeit
      let s=0;for(let i=0;i<30;i++){G.wfx.t+=.05;const t0=performance.now();G.drawWorld();s+=performance.now()-t0;}
      return{A,muss:muss.length,zeit:s/30,felder:seen.size};
    });
    zahl+=r.muss+3;if(r.A.length)fehl.push(id+' Lauf '+lauf+': '+r.A.join(' | '));if(!lauf)zeiten.push([id,r.zeit]);
    if(lauf<1||lauf===2)await bild(p,`/tmp/orte/${id}_${lauf}.png`);
  }
}
console.log(zahl,'Punkte geprueft,',fehl.length,'Meldungen');fehl.forEach(f=>console.log(' ',f));
zeiten.sort((a,c)=>c[1]-a[1]);console.log('laengste Bildzeiten ms',zeiten.slice(0,6).map(z=>z[0]+' '+z[1].toFixed(2)).join(', '),'| kuerzeste',zeiten.at(-1)[1].toFixed(2));
console.log('Meldungen der Seite',p.meldungen.length,p.meldungen.slice(0,8));await b.close();})();
