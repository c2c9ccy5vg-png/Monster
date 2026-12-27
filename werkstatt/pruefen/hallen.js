// Hallen mit den Rutschregeln des Spiels: Sind alle Gegner vom Eingang aus ansprechbar, und kommt man von ueberall wieder hinaus? Vor und nach dem Sieg
const {los,auf,nach}=require('./start.js');(async()=>{const b=await los(),p=await auf(b);let schlecht=0;
for(let a=0;a<8;a++)for(const fertig of [0,1]){
  await nach(p,'arena',a,10,15,null,{defeated:fertig?[a+'-boss'].concat(a===7?['7-0','7-1','7-2','7-3','7-4']:[]):[],champion:!!fertig&&a===7});
  const r=await p.evaluate(()=>{
    const S=G.state,rows=G.locRows(),feld=(x,y)=>(rows[y]||'')[x]||'T',zu=(x,y)=>feld(x,y)==='Y'?false:S.arenaPuzzle?.kind==='sokoban'&&S.arenaPuzzle.blocks.some(q=>q[0]===x&&q[1]===y)?false:G.isBlocked(x,y);
    // ein Zug wie in movePlayer: gibt Endfeld, 'raus' oder null
    const zug=(x,y,dx,dy)=>{let nx=x+dx,ny=y+dy;if(feld(nx,ny)==='D')return'raus';if(zu(nx,ny))return null;for(let g=0;g<40;g++){const t=feld(nx,ny);let ax=0,ay=0;if(t==='I'){ax=dx;ay=dy;}else if(t==='^')ay=-1;else if(t==='v')ay=1;else if(t==='<')ax=-1;else if(t==='>')ax=1;else break;if(zu(nx+ax,ny+ay))break;nx+=ax;ny+=ay;dx=ax;dy=ay;}return[nx,ny];};
    const R=[[1,0],[-1,0],[0,1],[0,-1]],K=new Map([['10,15',0]]),Q=[[10,15]],vor=new Map(),raus=new Set();
    while(Q.length){const [x,y]=Q.shift(),k=x+','+y;for(const [dx,dy] of R){const z=zug(x,y,dx,dy);if(z==='raus'){raus.add(k);continue;}if(!z)continue;const q=z.join();if(!vor.has(q))vor.set(q,new Set());vor.get(q).add(k);if(!K.has(q)){K.set(q,K.get(k)+1);Q.push(z);}}}
    // Rueckweg: von welchen Feldern erreicht man den Ausgang
    const gut=new Set(raus),W=[...raus];while(W.length){const k=W.pop();for(const v of vor.get(k)||[])if(!gut.has(v)){gut.add(v);W.push(v);}}
    const fest=[...K.keys()].filter(k=>!gut.has(k));
    const L=G.hierTrainers().map(t=>{let d=1e9;for(const [dx,dy] of R){const k=(t.pos[0]+dx)+','+(t.pos[1]+dy);if(K.has(k))d=Math.min(d,K.get(k));}return[t.name,d];});
    return{felder:K.size,fest,L};});
  const offen=r.L.filter(l=>l[1]>1e8);schlecht+=offen.length+r.fest.length;
  console.log('Halle',a+1,fertig?'geloest  ':'ungeloest','Standfelder',String(r.felder).padStart(3),'| Zuege bis',r.L.map(l=>l[0].split(' ').pop()+' '+l[1]).join(', '),offen.length?'| UNERREICHBAR '+offen:'',r.fest.length?'| FESTGEFAHREN '+r.fest:'');
}
console.log(schlecht?'FEHLER '+schlecht:'alles erreichbar, kein Festsitzen',p.meldungen);await b.close();})();
