// Einmal durch die ganze Welt, nur mit movePlayer: alle Wege, Staedte, Hallentueren, Nebenorte, Funde und wieder zurueck
const {los,auf}=require('./start.js');(async()=>{const b=await los(),p=await auf(b,{url:'http://localhost:8130/schnell.html'});
const r=await p.evaluate(async()=>{
  const S=G.state,F=[],log=[];let schritte=0,orte=new Set(),funde=0,ohneBild=0;Math.random=()=>.99;
  S.team=[G.makeMonster('flamgeddon',60),G.makeMonster('aquatlas',60)];S.starter='flamko';S.bag={bindungsstein:5};
  S.defeated=[].concat(...[0,1,2,3,4,5,6].map(a=>[a+'-boss']),G.AREAS[7].trainers.map(t=>t.key),['kronenwaechter-windmuehle','kronenwaechter-schmiede','kronenwaechter-ruinen','kronenwaechter-archiv','hera','arena-4-2']);S.champion=true;S.events=['lava-kalt'];
  const da=async()=>{orte.add(G.weltOrt());const o=G.WELT.orte[G.weltOrt()];if(!o||!G.weltKarteStimmt(G.weltOrt(),o)){F.push('kein passendes Bild '+G.weltOrt());ohneBild++;}G.drawWorld();};
  const geh=async(zx,zy,gleich)=>{const ort=G.weltOrt();for(let n=0;n<120;n++){if(G.weltOrt()!==ort){await da();return true;}if(gleich&&S.px===zx&&S.py===zy)return true;
    const V=new Map([[S.px+','+S.py,null]]),Q=[[S.px,S.py]];let z=null;while(Q.length&&!z){const [x,y]=Q.shift();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const k=(x+a)+','+(y+c);if(V.has(k))continue;if(x+a===zx&&y+c===zy){V.set(k,[x,y]);z=[x+a,y+c];break;}if(G.isBlocked(x+a,y+c)||'NSHADC'.includes(G.tileAt(x+a,y+c)))continue;V.set(k,[x,y]);Q.push([x+a,y+c]);}}
    if(!z){F.push('kein Weg in '+ort+' von '+S.px+','+S.py+' nach '+zx+','+zy);return false;}let w=z;while(true){const v=V.get(w.join());if(v[0]===S.px&&v[1]===S.py)break;w=v;}const letzte=w[0]===zx&&w[1]===zy;G.dialogAktiv=false;await G.movePlayer(w[0]-S.px,w[1]-S.py);schritte++;if(S.mode!=='world'){log.push(ort+' '+zx+','+zy+' oeffnet '+S.mode);S.battle=null;G.enterWorld();return true;}if(letzte){if(G.weltOrt()!==ort)await da();return true;}}F.push('zu lang '+ort);return false;};
  const suche=t=>{const rows=G.locRows();for(let y=0;y<rows.length;y++){const x=rows[y].indexOf(t);if(x>=0)return[x,y];}return null;};
  const neben=async()=>{ // alle Zugaenge dieses Ortes besuchen
    const rows=G.locRows(),L=[];rows.forEach((z,y)=>[...z].forEach((t,x)=>{if(t==='C')L.push([x,y]);}));const ort=G.weltOrt();
    for(const [x,y] of L){if(ort==='meisterstadt_archiv'&&false)continue;await geh(x,y);if(G.weltOrt()===ort){F.push('Zugang ohne Wirkung '+ort+' '+x+','+y);continue;}
      const sa=G.SIDE_AREAS[S.sideId];for(const q of sa.pickups||[]){const vor=(S.found||[]).length;await geh(q.pos[0],q.pos[1],true);if((S.found||[]).length===vor)F.push('Fund nicht genommen '+S.sideId);else funde++;}
      await neben();await geh(...suche('D'));if(G.weltOrt()!==ort)F.push('Rueckweg fuehrt nach '+G.weltOrt()+' statt '+ort);}
  };
  Object.assign(S,{loc:'protown',area:0,px:10,py:15,sideId:null});G.enterWorld();await da();await neben();await geh(...suche('N'));await geh(...suche('N'));
  for(let a=0;a<8;a++){
    if(G.weltOrt()!=='stadt'+a){F.push('erwartet stadt'+a+', bin in '+G.weltOrt());break;}
    await geh(...suche('H'));await geh(...G.CITY_DEFS[a].doorA);if(S.loc!=='arena')F.push('Halle '+a+' geht nicht auf');else{const t=G.ARENA_DEFS[a];await geh(...suche('D'));}
    if(G.weltOrt()!=='stadt'+a)F.push('aus der Halle nach '+G.weltOrt());
    await geh(...suche('N'));await neben();if(a<7)await geh(...suche('N'));
  }
  // und den ganzen Weg zurueck
  for(let n=0;n<17;n++){const v=G.weltOrt();if(v==='lichthausen')break;await geh(...suche('S'));if(G.weltOrt()===v){F.push('Suedausgang '+v);break;}}
  return{F,log:log.slice(0,12),schritte,orte:orte.size,fehlen:Object.keys(G.WELT.orte).filter(o=>!orte.has(o)),funde,ende:G.weltOrt()};});
console.log(JSON.stringify(r,null,1));console.log(p.meldungen.slice(0,5));await b.close();})();
