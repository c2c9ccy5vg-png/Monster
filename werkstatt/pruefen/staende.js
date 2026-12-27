// Alte Spielstaende: Auf jedem Feld jedes Ortes, auf dem man in der bisherigen Fassung stehen konnte, speichern und in der neuen laden.
const {los,auf}=require('./start.js'),alt=require('./start_alt.js');(async()=>{const b=await los(),pa=await alt.auf(b),pn=await auf(b);
const S0=await pa.evaluate(()=>{
  const S=G.state,o=[];S.mode='x';G.saveGame=()=>{};S.team=[G.makeMonster('flamko',30),G.makeMonster('aquappi',30)];S.starter='flamko';S.bag={bindungsstein:5,trank:2,kronensplitter:4};
  const nimm=(loc,area,side)=>{for(const fertig of [0,1]){Object.assign(S,{loc,area,sideId:side||null,arenaPuzzle:null,defeated:fertig?[0,1,2,3,4,5,6].map(a=>a+'-boss'):[]});G.arenaGateOpen=false;G.trainerCache=null;if(loc==='arena')G.initArenaPuzzle(area);const rows=G.locRows();
    const er=new Set(),Q=[];rows.forEach((z,y)=>[...z].forEach((t,x)=>{if('NSD'.includes(t))Q.push([x,y]);}));   // nur Felder, die man vom Eingang aus erreichen konnte
    while(Q.length){const [x,y]=Q.pop();for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){const nx=x+dx,ny=y+dy,t=(rows[ny]||'')[nx]||'T',k=nx+','+ny;if(er.has(k)||(t!=='Y'&&!(S.arenaPuzzle?.kind==='sokoban'&&S.arenaPuzzle.blocks.some(q=>q[0]===nx&&q[1]===ny))&&G.isBlocked(nx,ny)))continue;er.add(k);Q.push([nx,ny]);}}
    rows.forEach((z,y)=>[...z].forEach((t,x)=>{if('NSHADC'.includes(t)||G.isBlocked(x,y)||!er.has(x+','+y))return;S.px=x;S.py=y;const q=G.snapshot();o.push([side||loc+area,fertig,x,y,JSON.stringify(q)]);}));}};
  nimm('protown',0);nimm('proroute',0);for(let a=0;a<8;a++){nimm('stadt',a);nimm('route',a);nimm('arena',a);}for(const k in G.SIDE_AREAS)nimm('side',G.SIDE_AREAS[k].parentArea,k);return o;});
console.log('Spielstaende aus der bisherigen Fassung:',S0.length);
const r=await pn.evaluate(L=>{
  const S=G.state,F=[],V={};S.mode='x';G.saveGame=()=>{};let versetzt=0;
  for(const [id,fertig,x,y,j] of L){
    let s;try{s=G.decodeSave(j);if(!G.validSave(s)){F.push(id+' '+x+','+y+' ungueltig');continue;}G.applySave(s);}catch(e){F.push(id+' '+x+','+y+' '+e.message);continue;}
    if(S.px!==x||S.py!==y){versetzt++;(V[id]=V[id]||new Set()).add(x+','+y);}
    if(G.isBlocked(S.px,S.py)){F.push(id+' '+x+','+y+' steht fest');continue;}
    // kommt man von dort zu einem Ausgang
    const rows=G.locRows(),feld=(a,c)=>(rows[c]||'')[a]||'T',seen=new Set([S.px+','+S.py]),Q=[[S.px,S.py]];let raus=false;
    while(Q.length&&!raus){const [a,c]=Q.pop();for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){let nx=a+dx,ny=c+dy;if('NSD'.includes(feld(nx,ny))){raus=true;break;}const kiste=S.arenaPuzzle?.kind==='sokoban';if(feld(nx,ny)!=='Y'&&G.isBlocked(nx,ny)&&!(kiste&&S.arenaPuzzle.blocks.some(q=>q[0]===nx&&q[1]===ny)))continue;const k=nx+','+ny;if(!seen.has(k)){seen.add(k);Q.push([nx,ny]);}}}
    if(!raus)F.push(id+' '+x+','+y+' -> '+S.px+','+S.py+' kein Ausgang erreichbar');
    if(S.figur!=='junge')F.push('Figur '+S.figur);
  }
  return{F:F.slice(0,20),n:F.length,versetzt,V:Object.entries(V).map(([k,v])=>k+' '+v.size)};},S0);
console.log('geladen, davon an den Eingang versetzt',r.versetzt,'| Fehler',r.n);r.F.forEach(f=>console.log(' ',f));console.log(r.V.join(', '));console.log(pn.meldungen.slice(0,5));await b.close();})();
