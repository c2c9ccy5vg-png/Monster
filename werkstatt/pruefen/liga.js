// Nach LIESMICH.md mit der schnellen Testkopie aus fuzz.py starten.
// Liga-Turm: fünf Säle, vier Rätsel, Treppen. Probiert mit der echten Steuerung, was man in jedem Saal tun kann.
const {los,auf}=require('./start.js');
const assert=require('node:assert/strict');
const URL=process.argv[2]||'http://localhost:8130/schnell.html';

// Läuft im Browser. Stellt Helfer unter window.L bereit.
function helfer(){
  const S=G.state,D={'^':[0,-1],'>':[1,0],'v':[0,1],'<':[-1,0]},ruhe=(ms=0)=>new Promise(r=>setTimeout(r,ms));
  G.saveGame=()=>Promise.resolve(true);
  const L=window.L={D,ruhe,
    // In einen Saal stellen: so viele Meister besiegt, diese Rätsel gelöst
    saal(etage=0,{siege=etage,geloest=siege,px=10,py=15,mehr={}}={}){
      Object.assign(S,{loc:'arena',area:7,etage,sideId:null,battle:null,mode:'world',champion:false,leagueProof:false,money:500,hallenstand:{},pendingEvo:[],
        team:[G.makeMonster('alphagrimm',60),G.makeMonster('aquatlas',60)],leadIdx:0,px,py,facing:[0,-1],
        events:[...Array(geloest).keys()].map(i=>'liga-raetsel-'+i),
        defeated:[0,1,2,3,4,5,6].map(i=>i+'-boss').concat([...Array(siege).keys()].map(i=>'7-'+i))},mehr);
      G.endeBis=0;G.trainerCache=null;G.dialogAktiv=false;G.moveLock=false;G.ruheBis=0;G.revancheSperre='';G.arenaGateOpen=false;S.arenaPuzzle=null;G.initArenaPuzzle(7);G.enterWorld();
    },
    async druecke(folge){for(const z of folge)await G.movePlayer(...D[z]);},
    toast:()=>document.getElementById('worldToast').textContent,
    anzeige:()=>{G.drawWorld();return document.getElementById('worldHint').textContent;},
    ort:()=>[S.loc,S.area,S.etage,S.px,S.py].join(),
    // kürzester Weg der Figur, ohne etwas anzustoßen
    weg(x,y){
      const von=new Map([[S.px+','+S.py,null]]),Q=[[S.px,S.py]];
      for(const [a,b] of Q)for(const [z,[dx,dy]] of Object.entries(D)){
        let u=a+dx,v=b+dy;if(G.isBlocked(u,v)||'DN'.includes(G.tileAt(u,v)))continue;
        while(G.tileAt(u,v)==='I'&&!G.isBlocked(u+dx,v+dy)){u+=dx;v+=dy;}
        const k=u+','+v;if(!von.has(k)){von.set(k,[a+','+b,z]);Q.push([u,v]);}
      }
      if(x===undefined)return von;
      let k=x+','+y,w='';if(!von.has(k))return null;
      while(von.get(k)){w=von.get(k)[1]+w;k=von.get(k)[0];}
      return w;
    },
    async gehe(x,y){const w=L.weg(x,y);if(w===null)throw Error('Kein Weg nach '+x+','+y+' von '+L.ort());await L.druecke(w);},
    // speichern und laden: Ort, Rätsel und Fortschritt müssen gleich bleiben (die Gefährten ergänzt schon das erste Laden um fehlende Angaben)
    laden(){
      const kern=()=>{const {team,...q}=JSON.parse(JSON.stringify(G.snapshot()));return {...q,team:team.map(m=>[m.id,m.level,m.hp])};},v=kern();
      if(!G.fromCode(G.toCode()))throw Error('Stand lässt sich nicht laden');
      const n=kern(),anders=Object.keys({...v,...n}).filter(k=>JSON.stringify(v[k])!==JSON.stringify(n[k])&&!['seen','caught','figur'].includes(k));
      if(anders.length)throw Error('Stand nach dem Laden verändert: '+anders.map(k=>k+' '+JSON.stringify(v[k])+' statt '+JSON.stringify(n[k])).join(' | ').slice(0,500));
      G.enterWorld();
    },
    async besiegen(key){
      if(S.mode!=='battle'||S.battle.trainer.key!==key)throw Error('Kein Kampf gegen '+key+', sondern '+(S.battle?.trainer?.key||S.mode)+' · '+L.toast()+' · '+L.ort());
      const b=S.battle;b.enemyTeam.forEach(m=>m.hp=0);b.over=true;G.trainerWinRewards();const text=document.getElementById('msgBox').textContent;
      S.battle=null;G.enterWorld();return text;
    }
  };
}

// 1. Tanzsaal: Platten leuchten einmal, der Rückweg löscht sie, alle leuchten nur mit einem durchgehenden Weg
async function tanz(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};L.saal(0);
    const P=[];G.locRows().forEach((z,y)=>[...z].forEach((c,x)=>c==='t'&&P.push(x+','+y)));
    const N=new Map(P.map(k=>{const [x,y]=k.split(',').map(Number);return [k,Object.values(L.D).map(([a,b])=>(x+a)+','+(y+b)).filter(k=>P.includes(k))];}));
    // alle Wege ueber alle Platten, unabhaengig vom Spielcode gezaehlt
    const loese=start=>{const auf=[],weg=[start],da=new Set(weg);let n=0;
      (function geh(k){if(weg.length===P.length){if(!n++)auf.push(...weg);return;}
        for(const q of N.get(k)){if(da.has(q))continue;da.add(q);weg.push(q);
          // abgeschnittene Platten frueh erkennen
          const frei=P.filter(u=>!da.has(u));let ok=true;if(frei.length){const g=new Set([...N.get(q)].filter(u=>!da.has(u)).slice(0,1));for(const u of g)for(const v of N.get(u))if(!da.has(v))g.add(v);ok=g.size===frei.length;}
          if(ok)geh(q);weg.pop();da.delete(q);}})(start);
      return [n,auf];};
    const ein=P.filter(k=>{const [x,y]=k.split(',').map(Number);return G.tileAt(x,y+1)==='F';});
    aus.platten=P.length;aus.ein=ein;const erg=ein.map(loese);aus.loesungen=erg.map(e=>e[0]);
    const folge=w=>w.slice(1).map((k,i)=>{const [a,b]=w[i].split(',').map(Number),[c,d]=k.split(',').map(Number);return Object.keys(L.D).find(z=>L.D[z][0]===c-a&&L.D[z][1]===d-b);}).join('');
    // Sperre, Anzeige, Rueckweg
    await L.gehe(10,14);aus.start=L.anzeige();await L.druecke('^');aus.eins=[S.arenaPuzzle.pfad.length,L.anzeige()];
    await L.druecke('>');aus.zwei=S.arenaPuzzle.pfad.slice();await L.druecke('<');aus.zurueck=S.arenaPuzzle.pfad.slice();
    await L.druecke('>^');const vorher=[S.px,S.py,S.arenaPuzzle.pfad.length];await L.druecke('<');await L.druecke('v');aus.sperrt=[vorher,[S.px,S.py,S.arenaPuzzle.pfad.length],L.toast()];
    L.laden();aus.geladen=S.arenaPuzzle.pfad.slice();
    await L.druecke('>v');aus.rueck2=S.arenaPuzzle.pfad.length;
    while(S.arenaPuzzle.pfad.length>1){const [a,b]=S.arenaPuzzle.pfad.at(-2).split(',').map(Number);await G.movePlayer(a-S.px,b-S.py);}
    await L.druecke('v');aus.leer=[S.arenaPuzzle.pfad.length,S.px,S.py];
    // Tor von innen, dann einmal richtig tanzen
    aus.tore=[];
    for(const [i,k] of ein.entries()){
      L.saal(0);const [x]=k.split(',').map(Number);await L.gehe(x,14);await L.druecke('^');
      const f=folge(erg[i][1]);
      for(const [j,z] of [...f].entries()){await L.druecke(z);if(j%7===3)L.laden();if(j<f.length-1&&G.tileAt(S.px,S.py-1)==='Y'){const q=[S.px,S.py];await L.druecke('^');aus.tore.push([S.px===q[0]&&S.py===q[1],L.toast()]);}}
      aus['fertig'+i]=[G.raetselFrei(0),S.events.includes('liga-raetsel-0'),G.locRows().join('').match(/[tY]/)===null,L.toast(),L.weg(10,4)!==null&&L.weg(11,4)!==null,f.length];
    }
    return aus;
  });
  assert.equal(r.platten,30);assert.deepEqual(r.ein,['10,13','11,13']);assert.ok(r.loesungen.every(n=>n>=12),'zu wenige Wege: '+r.loesungen);
  assert.match(r.start,/30/);assert.equal(r.eins[0],1);assert.match(r.eins[1],/29/);
  assert.deepEqual(r.zwei,['10,13','11,13']);assert.deepEqual(r.zurueck,['10,13']);
  assert.deepEqual(r.sperrt[0],[11,12,3]);assert.deepEqual(r.sperrt[1],[10,12,4],'Eine leuchtende Platte lässt sich noch einmal betreten');assert.match(r.sperrt[2],/leuchtet/);
  assert.equal(r.geladen.length,4);assert.equal(r.rueck2,2);assert.deepEqual(r.leer,[0,10,14]);
  assert.ok(r.tore.length&&r.tore.every(([zu,t])=>zu&&/Platten/.test(t)),'Tor: '+JSON.stringify(r.tore));
  for(const i of [0,1]){assert.deepEqual(r['fertig'+i].slice(0,3),[true,true,true]);assert.match(r['fertig'+i][3],/Aria/);assert.ok(r['fertig'+i][4]);assert.equal(r['fertig'+i][5],29);}
  return 'Tanzsaal, 30 Platten, '+r.loesungen.join('+')+' Wege, Rückweg, Sperre und Laden';
}

// 2. Dojo: mit vier Schlägen hindurch, mit dreien nicht, der Gong stellt alles wieder auf
async function bretter(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={fehler:[],je:[]};L.saal(1);aus.start=[S.arenaPuzzle.schlaege,L.anzeige()];
    const stand=(k,n,x,y)=>{S.etage=1;S.events=['liga-raetsel-0'];S.arenaPuzzle={kind:'bretter',kaputt:k?k.split(';'):[],schlaege:n};S.px=x;S.py=y;G.moveLock=false;};
    let schicht=new Map([['',[]]]);aus.loesungen=[];
    for(let n=4;n>0&&!aus.loesungen.length;n--){
      const neu=new Map();
      for(const [k,weg] of schicht){
        stand(k,n,10,15);const von=L.weg();
        if(![...von.keys()].includes('13,15'))aus.fehler.push('Gong nicht erreichbar');
        for(const q of von.keys()){
          const [x,y]=q.split(',').map(Number);
          for(const [z,d] of Object.entries(L.D)){
            stand(k,n,x,y);if(G.tileAt(x+d[0],y+d[1])!=='b'||!G.isBlocked(x+d[0],y+d[1]))continue;
            await G.movePlayer(...d);
            if(S.px!==x||S.py!==y)aus.fehler.push('Figur bewegt sich beim Schlag');
            if(S.arenaPuzzle.schlaege!==n-1)aus.fehler.push('Schlag zählt nicht');
            const k2=S.arenaPuzzle.kaputt.slice().sort().join(';');if(neu.has(k2))continue;
            const w2=[...weg,[x,y,z]];neu.set(k2,w2);
            const ziel=[...L.weg().keys()].find(q=>q.endsWith(',5'));if(ziel)aus.loesungen.push(w2);
          }
        }
      }
      aus.je.push(neu.size);schicht=neu;
    }
    // Loesung mit echten Schritten, samt Laden; gehaltene Taste schlaegt nicht zu
    L.saal(1);let w='';
    for(const [x,y,z] of aus.loesungen[0]){await L.gehe(x,y);await G.movePlayer(...L.D[z],false,true);const vor=S.arenaPuzzle.schlaege;await L.druecke(z);if(vor-S.arenaPuzzle.schlaege!==1)aus.fehler.push('gehaltene Taste schlägt');L.laden();}
    aus.leer=[S.arenaPuzzle.schlaege,L.anzeige()];
    const ziel=[...L.weg().keys()].find(q=>q.endsWith(',5')).split(',').map(Number);await L.gehe(...ziel);
    aus.fertig=[G.raetselFrei(1),S.etage,L.toast(),/b/.test(G.locRows().join('')),L.weg(10,4)!==null];
    // keine Kraft mehr, dann Gong
    L.saal(1);const A=[[6,14,'^'],[7,14,'^'],[9,14,'^'],[10,14,'^'],[11,14,'^']];
    for(const [x,y,z] of A)if(G.tileAt(x,13)==='b'){await L.gehe(x,y);await L.druecke(z);}
    aus.muede=[S.arenaPuzzle.schlaege,L.toast()];await L.gehe(14,14);await L.druecke('v');
    aus.gong=[S.arenaPuzzle.schlaege,S.arenaPuzzle.kaputt.length,L.toast(),S.px,S.py];
    return aus;
  });
  assert.deepEqual([...new Set(r.fehler)],[]);assert.equal(r.start[0],4);assert.match(r.start[1],/4/);
  assert.deepEqual(r.je,[10,64,349,1801]);assert.equal(r.loesungen.length,2);assert.ok(r.loesungen.every(w=>w.length===4));
  assert.equal(r.leer[0],0);assert.deepEqual(r.fertig.slice(0,2),[true,1]);assert.match(r.fertig[2],/Kwon/);assert.deepEqual(r.fertig.slice(3),[false,true]);
  assert.equal(r.muede[0],0);assert.match(r.muede[1],/Gong/);assert.deepEqual(r.gong.slice(0,2),[4,0]);assert.match(r.gong[2],/Anfang/);assert.deepEqual(r.gong.slice(3),[14,14]);
  return 'Dojo, '+r.je.reduce((a,b)=>a+b)+' Stellungen, nur mit vier Schlägen lösbar, Gong immer erreichbar';
}

// 3. Eissaal: jede Stellung aus Figur und beiden Schalen
async function schalen(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={fehler:[]};L.saal(2);const start=[10,15,...S.arenaPuzzle.ort.flat()].join(),E=(x,y)=>x>=5&&x<=16&&y>=6&&y<=13;
    aus.start=S.arenaPuzzle.ort.map(o=>o.join());
    const Z=new Map([[start,{s:0,z:0,von:null,nach:[]}]]),Q=[start],ziele=new Set();
    for(const k of Q){
      const [px,py,ax,ay,bx,by]=k.split(',').map(Number);
      for(const [z,d] of Object.entries(L.D)){
        if('Dg'.includes(G.tileAt(px+d[0],py+d[1])))continue;
        S.px=px;S.py=py;S.etage=2;S.events=['liga-raetsel-0','liga-raetsel-1'];S.arenaPuzzle={kind:'schalen',ort:[[ax,ay],[bx,by]]};G.moveLock=false;
        await G.movePlayer(...d);
        const fertig=G.raetselFrei(2),q=S.arenaPuzzle.alt||S.arenaPuzzle,[a,b]=q.ort;
        if(!E(...a)||!E(...b))aus.fehler.push('Schale verlässt das Eis');
        if([a,b].some(o=>o[0]===S.px&&o[1]===S.py)&&!fertig)aus.fehler.push('Figur steht in einer Schale');
        if(fertig!==(a.join()==='10,12'&&b.join()==='11,12'))aus.fehler.push('Siegel falsch gewertet');
        const neu=[S.px,S.py,...a,...b].join();if(neu===k)continue;
        if(!Z.has(neu)){Z.set(neu,{s:1e9,z:1e9,von:null,nach:[]});if(fertig)ziele.add(neu);else Q.push(neu);}
        Z.get(k).nach.push([neu,z,a[0]!==ax||a[1]!==ay||b[0]!==bx||b[1]!==by]);
      }
    }
    const rang=q=>q.s*1000+q.z;
    for(let runde=0,was=[start];was.length&&runde<600;runde++){const neu=[];for(const k of was){const q=Z.get(k);for(const [n2,z,st] of q.nach){const r=Z.get(n2),v={s:q.s+(st?1:0),z:q.z+1};if(rang(v)<rang(r)){Object.assign(r,v,{von:[k,z]});neu.push(n2);}}}was=neu;}
    const vor=new Map();for(const [k,q] of Z)for(const [n2] of q.nach){if(!vor.has(n2))vor.set(n2,[]);vor.get(n2).push(k);}
    const rueck=M=>{const gut=new Set(M);for(const k of gut)for(const v of vor.get(k)||[])gut.add(v);return Z.size-gut.size;};
    const best=[...ziele].sort((a,b)=>rang(Z.get(a))-rang(Z.get(b)))[0];
    let w='';for(let k=best;k&&Z.get(k).von;k=Z.get(k).von[0])w=Z.get(k).von[1]+w;
    // Der Kniff: Steht die rosa Schale auf ihrem Siegel, kommt die orange allein nirgends ans Ziel.
    const allein=new Set([...Z.keys()].filter(k=>k.endsWith(',10,12,16,13')));aus.rosaFest=allein.size;
    for(const k of allein)for(const [n2] of Z.get(k).nach)if(n2.split(',').slice(2,4).join()==='10,12')allein.add(n2);
    aus.ohneKniff=[...allein].some(k=>ziele.has(k));
    Object.assign(aus,{stellungen:Z.size,stoesse:best?Z.get(best).s:-1,zuege:best?Z.get(best).z:-1,sack:rueck(ziele),hinaus:rueck([...Z.keys()].filter(k=>+k.split(',')[1]>=14||ziele.has(k))),weg:w});
    // einmal am Stueck, mit Laden, dann ohne Schale ueber das geschmolzene Eis
    L.saal(2);await L.gehe(10,5);await L.druecke('^');aus.wand=[S.px,S.py,L.toast()];
    L.saal(2);for(const [i,z] of [...w].entries()){await L.druecke(z);if(i%6===2)L.laden();if(i===w.length-1)aus.taut=G.saalOffen();}
    aus.fertig=[G.raetselFrei(2),L.toast(),G.locRows().join('').includes('I'),L.weg(10,4)!==null];
    // gehaltene Taste stoesst nicht, Gong stellt zurueck
    L.saal(2);S.px=4;S.py=12;await G.movePlayer(1,0,false,true);aus.gehalten=S.arenaPuzzle.ort[0].join();await G.movePlayer(1,0);aus.stoss=[S.arenaPuzzle.ort[0].join(),L.anzeige()];
    await L.gehe(14,14);await L.druecke('v');aus.gong=[S.arenaPuzzle.ort.map(o=>o.join()).join(' '),L.toast()];
    aus.fehler=[...new Set(aus.fehler)];return aus;
  });
  assert.deepEqual(r.fehler,[]);assert.deepEqual(r.start,['5,12','16,13']);assert.equal(r.stoesse,5,'Kürzeste Lösung: '+r.stoesse+' Stöße');assert.ok(r.zuege<=25,'Eingaben: '+r.zuege);assert.ok(r.rosaFest>0&&!r.ohneKniff,'Die orange Schale kommt auch ohne die rosa ans Ziel');assert.deepEqual([r.sack,r.hinaus],[0,0]);assert.ok(r.stellungen>30000,String(r.stellungen));
  assert.deepEqual(r.wand.slice(0,2),[10,5]);assert.match(r.wand[2],/Eis/);assert.equal(r.taut,0,'Das Eis verschwindet, bevor die letzte Schale ankommt');
  assert.equal(r.fertig[0],true);assert.match(r.fertig[1],/Vega/);assert.deepEqual(r.fertig.slice(2),[false,true]);
  assert.equal(r.gehalten,'5,12');assert.equal(r.stoss[0],'10,12');assert.match(r.stoss[1],/1\/2/);assert.equal(r.gong[0],'5,12 16,13');assert.match(r.gong[1],/Anfang/);
  schalen.weg=r.weg;
  return 'Eissaal, '+r.stellungen+' Stellungen ohne Sackgasse, '+r.stoesse+' Stöße und '+r.zuege+' Eingaben';
}

// 4. Theater: jedes Seil bewegt zwei Vorhänge, aus jeder Stellung geht es weiter
async function vorhang(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={fehler:[],min:[]};L.saal(3);const A=S.arenaPuzzle.stand.slice();aus.start=A.join('');aus.seile=G.SEILE.map(s=>s.x);
    const setz=s=>{S.etage=3;S.events=[0,1,2].map(i=>'liga-raetsel-'+i);S.arenaPuzzle={kind:'vorhang',stand:s.slice()};G.moveLock=false;};
    const ziehe=async(s,k)=>{setz(s);S.px=G.SEILE[k].x;S.py=14;await G.movePlayer(0,-1);if(S.px!==G.SEILE[k].x||S.py!==14)aus.fehler.push('Figur läuft durchs Seil');const q=S.arenaPuzzle.alt||S.arenaPuzzle;return q.stand.slice();};
    for(const g of [0,1]){                                         // rote und violette Gruppe haengen nicht zusammen
      const teil=s=>[0,2,4].map(i=>s[i+g]),ganz=t=>{const s=[0,0,0,0,0,0];t.forEach((v,i)=>{s[2*i+g]=v;s[2*i+1-g]=3;});return s;},rueck=new Map(),K=g?[3,4,5]:[0,1,2];
      for(let n=0;n<125;n++){const t=[n%5,Math.floor(n/5)%5,Math.floor(n/25)];for(const k of K){const s=ganz(t),u=await ziehe(s,k);
        if(s.some((v,i)=>i%2!==g&&u[i]!==v))aus.fehler.push('Seil bewegt die falsche Farbe');if(u.some(v=>v<0||v>4))aus.fehler.push('Vorhang verlässt die Stange');
        if(s.filter((v,i)=>u[i]!==v).length>2)aus.fehler.push('Seil bewegt mehr als zwei');
        const z=teil(u).join('');if(!rueck.has(z))rueck.set(z,[]);rueck.get(z).push([t.join(''),k]);}}
      const d=new Map([['222',[0,null]]]);for(const k of d.keys())for(const [v,s] of rueck.get(k)||[])if(!d.has(v))d.set(v,[d.get(k)[0]+1,[s,k]]);
      aus['erreicht'+g]=d.size;const s0=teil(A).join('');aus.min.push(d.get(s0)?.[0]);
      const weg=[];for(let k=s0;k&&d.get(k)?.[1];k=d.get(k)[1][1])weg.push(d.get(k)[1][0]);aus['weg'+g]=weg;
    }
    // Loesung mit echten Schritten; gehaltene Taste zieht nicht; Oberon erscheint erst danach
    L.saal(3);aus.oberon=[G.weltLeute().some(q=>q.n==='Meister Oberon')];await L.gehe(5,14);await G.movePlayer(0,-1,false,true);aus.gehalten=S.arenaPuzzle.stand.join('');
    await L.gehe(10,12);await L.druecke('^');aus.zu=[S.px,S.py,L.toast()];
    const alle=[...aus.weg0,...aus.weg1];
    for(const [i,k] of alle.entries()){await L.gehe(G.SEILE[k].x,14);await L.druecke('^');if(i%4===1&&i<alle.length-1)L.laden();}
    aus.fertig=[G.raetselFrei(3),L.toast(),/[hz]/.test(G.locRows().join('')),L.weg(10,4)!==null];aus.oberon.push(G.weltLeute().some(q=>q.n==='Meister Oberon'));
    aus.fehler=[...new Set(aus.fehler)];return aus;
  });
  assert.deepEqual(r.fehler,[]);assert.equal(r.start,'443114');assert.deepEqual(r.seile,[5,7,9,12,14,16]);assert.deepEqual(r.min,[3,4]);
  assert.deepEqual([r.erreicht0,r.erreicht1],[125,125],'Es gibt Stellungen ohne Ausweg');assert.equal(r.gehalten,'443114');
  assert.deepEqual(r.zu.slice(0,2),[10,12]);assert.match(r.zu[2],/Vorhang|Vorhänge/);assert.equal(r.fertig[0],true);assert.match(r.fertig[1],/Oberon/);assert.deepEqual(r.fertig.slice(2),[false,true]);assert.deepEqual(r.oberon,[false,true]);
  vorhang.wege=[...r.weg0,...r.weg1];
  return 'Theater, 250 Stellungen ohne Sackgasse, '+r.min.join('+')+' Züge';
}

// 5. Der ganze Turm von der Tür bis zum Titel
async function ablauf(p){
  const r=await p.evaluate(async({eis,seile})=>{
    const S=G.state,aus={namen:[],ankunft:[],texte:[],neben:[],hinauf:[],gaeste:[],laden:0};
    Object.assign(S,{loc:'stadt',area:7,etage:undefined,sideId:null,battle:null,mode:'world',champion:false,leagueProof:false,events:[],defeated:[0,1,2,3,4,5,6].map(i=>i+'-boss'),team:[G.makeMonster('alphagrimm',60),G.makeMonster('aquatlas',60)],arenaPuzzle:null,px:16,py:6,facing:[0,-1],hallenstand:{}});
    G.trainerCache=null;G.dialogAktiv=false;G.moveLock=false;G.ruheBis=0;G.enterWorld();
    await L.druecke('^');document.getElementById('npcNext').click();aus.drin=L.ort();
    const laden=()=>{L.laden();aus.laden++;};
    const loese=[
      async()=>{const P=[];G.locRows().forEach((z,y)=>[...z].forEach((c,x)=>c==='t'&&P.push(x+','+y)));
        // Tiefensuche mit der echten Figur waere zu lang: Weg vorher suchen, dann laufen
        const N=k=>{const [x,y]=k.split(',').map(Number);return Object.entries(L.D).map(([z,[a,b]])=>[(x+a)+','+(y+b),z]).filter(q=>P.includes(q[0]));},da=new Set(['10,13']);let w=null;
        (function geh(k,s){if(w)return;if(da.size===P.length){w=s;return;}for(const [q,z] of N(k))if(!da.has(q)){da.add(q);const frei=P.filter(u=>!da.has(u)),g=new Set(N(q).map(u=>u[0]).filter(u=>!da.has(u)).slice(0,1));for(const u of g)for(const [v] of N(u))if(!da.has(v))g.add(v);if(!frei.length||g.size===frei.length)geh(q,s+z);da.delete(q);}})('10,13','');
        await L.gehe(10,14);await L.druecke('^'+w);},
      async()=>{for(const [x,y,z] of [[7,14,'^'],[8,11,'^'],[8,9,'<'],[5,9,'^']]){await L.gehe(x,y);await L.druecke(z);}const z=[...L.weg().keys()].find(q=>q.endsWith(',5')).split(',').map(Number);await L.gehe(...z);},
      async()=>{if(S.px!==10||S.py!==15)await L.gehe(10,15);await L.druecke(eis);},
      async()=>{for(const k of seile){await L.gehe(G.SEILE[k].x,14);await L.druecke('^');}},
      async()=>{}];
    for(let n=0;n<5;n++){
      if(S.etage!==n)throw Error('Falscher Saal '+L.ort());
      aus.namen.push(document.getElementById('worldPlace').textContent);aus.ankunft.push(L.toast());laden();
      aus.gaeste.push(G.ligaGaeste().length);
      await loese[n]();if(n<4&&!G.raetselFrei(n))throw Error('Rätsel '+n+' nicht gelöst');
      laden();const x=n%2?11:10;await L.gehe(x,4);await L.druecke('^');aus.texte.push(await L.besiegen('7-'+n));
      if(n===4)break;
      aus.neben.push([L.toast(),L.anzeige(),G.hierTrainers()[0].pos.join()]);laden();
      await L.druecke('^^');aus.hinauf.push(L.ort());
      if(n===1){await L.druecke('v');aus.runter=L.ort()+' '+S.facing.join();await L.druecke('^');aus.wiederOben=L.ort();}
    }
    aus.champion=[S.champion,S.etage];return aus;
  },{eis:schalen.weg,seile:vorhang.wege});
  assert.equal(r.drin,'arena,7,0,10,15');
  r.namen.forEach((t,i)=>assert.match(t,new RegExp(['Tanzsaal','Dojo','Eissaal','Theater','Thronsaal'][i])));
  r.ankunft.forEach((t,i)=>assert.match(t,new RegExp(['Platte','Schläge','Schale|Flamme','Seil','Vera'][i]),t));
  assert.deepEqual(r.gaeste,[4,8,12,16,20]);
  r.neben.forEach(([t,a,pos],i)=>{assert.match(t,new RegExp(['Aria','Kwon','Vega','Oberon'][i]+'.*Treppe'),t);assert.match(a,/Treppe/);assert.equal(pos,'8,3');});
  assert.deepEqual(r.hinauf,['arena,7,1,10,15','arena,7,2,11,15','arena,7,3,10,15','arena,7,4,11,15']);
  assert.equal(r.runter,'arena,7,1,11,3 0,1');assert.equal(r.wiederOben,'arena,7,2,11,15');assert.deepEqual(r.champion,[true,4]);
  return 'ganzer Turm mit echten Eingaben, '+r.laden+'-mal geladen, Treppen hinauf und hinunter';
}

// Auf den Stufen und auf der Bühne steht die Figur genau in der Mitte, also Auge in Auge mit dem Meister. Gemessen am gezeichneten Bild.
async function mitte(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,c=document.getElementById('worldCanvas'),aus=[];
    // Mitte der Figur in Bildpunkten: Unterschied zum selben Bild ohne sie
    const wo=(x,y,blick=[0,-1])=>{
      const g=c.getContext('2d'),f=c.width/G.WELT_N,zeig=(a,b,d)=>{S.px=a;S.py=b;S.facing=d;G.wfx.anim=null;G.drawWorld();return g.getImageData(0,0,c.width,c.height).data;};
      const A=zeig(x,y,blick),B=zeig(4,15,[0,1]);let l=1e9,r=-1,o=1e9;
      for(let j=0;j<Math.round(108*f);j++)for(let i=Math.round(40*f);i<c.width-40*f;i++){const k=(j*c.width+i)*4;if(Math.abs(A[k]-B[k])+Math.abs(A[k+1]-B[k+1])+Math.abs(A[k+2]-B[k+2])>40){l=Math.min(l,i);r=Math.max(r,i);o=Math.min(o,j);}}
      wo.oben=o/f;
      return +(((l+r+1)/2-c.width/2)/f).toFixed(1);
    };
    const bereit=async()=>{const t0=performance.now();while(performance.now()-t0<6000&&!(G.welt.id===G.weltOrt()&&G.welt.offen))await L.ruhe(20);G.welt.seit=-1e9;G.welt.jubel=undefined;};
    for(let n=0;n<5;n++){
      L.saal(n,{geloest:Math.min(4,n+1)});await bereit();
      const q={saal:n,stufen:[wo(10,4),wo(11,4)],oben:wo.oben,davor:[wo(10,5),wo(11,5)]};
      const m=G.weltLeute().find(l=>/^(Meister|Champion)/.test(l.n));q.fuss=Math.round((m.y+1)*22)-22;   // Füße des Meisters im Bild
      if(n<4){L.saal(n,{siege:n+1,geloest:n+1});await bereit();q.buehne=[wo(10,3),wo(11,3)];q.rand=[wo(9,3),wo(12,3)];}
      // mit echten Schritten hinauf: Der letzte führt schräg in die Mitte, zur Seite dreht man sich dort nur
      L.saal(n,{geloest:Math.min(4,n+1)});S.px=10;S.py=5;G.wfx.anim=null;const hoch=G.movePlayer(0,-1),a=G.wfx.anim;q.schritt=a&&[a.fx,a.fy,a.tx,a.ty];await hoch;
      G.wfx.anim=null;const quer=G.movePlayer(1,0),b=G.wfx.anim;q.quer=[!b||b.fx===b.tx,S.px,S.py];await quer;
      aus.push(q);
    }
    return aus;
  });
  for(const q of r){
    assert.ok(q.stufen.every(v=>Math.abs(v)<=1),'Saal '+q.saal+': Die Figur steht '+q.stufen.join(' und ')+' Punkte neben der Mitte');
    assert.ok(Math.abs(q.davor[0]+11)<=1&&Math.abs(q.davor[1]-11)<=1,'Saal '+q.saal+' vor den Stufen: '+q.davor);
    assert.ok(q.fuss-q.oben<=5,'Saal '+q.saal+': Die Figur verdeckt '+(q.fuss-q.oben)+' Punkte vom Meister');
    if(q.buehne)assert.ok(q.buehne.every(v=>Math.abs(v)<=1)&&Math.abs(q.rand[0]+33)<=1&&Math.abs(q.rand[1]-33)<=1,'Saal '+q.saal+' auf der Bühne: '+q.buehne+' | '+q.rand);
    assert.deepEqual(q.schritt,[10,5,10.5,4]);assert.deepEqual(q.quer,[true,11,4]);
  }
  return 'in allen fünf Sälen steht die Figur genau vor dem Meister und verdeckt ihn nicht';
}

// 6. Nach Niederlage oder Hinausgehen beginnt die Serie neu, gelöste Rätsel bleiben
async function neuerAnlauf(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};L.saal(2);L.laden();
    while(S.etage){await L.gehe(10,15).catch(()=>{});await L.druecke('v');if(!S.etage)break;const w=L.weg(10,15);if(w===null)throw Error('Kein Weg hinunter '+L.ort());}
    aus.unten=L.ort();await L.gehe(10,15);await L.druecke('v');aus.draussen=[S.loc,S.defeated.filter(k=>k.startsWith('7-')).length,[0,1,2].map(G.raetselFrei).join(),S.etage,L.toast()];
    await L.druecke('^');aus.warnung=document.getElementById('npcText').textContent;document.getElementById('npcNext').click();aus.drin=L.ort();
    await L.gehe(10,4);await L.druecke('^');aus.erster=S.battle?.trainer?.key;
    // Niederlage
    S.team.forEach(m=>m.hp=0);S.defeated.push('7-0');await G.loseBattle();aus.verloren=[S.loc,S.etage,document.getElementById('msgBox').textContent,[0,1,2].map(G.raetselFrei).join()];
    return aus;
  });
  assert.equal(r.unten,'arena,7,0,10,3');assert.deepEqual(r.draussen.slice(0,3),['stadt',0,'true,true,false']);assert.ok(!r.draussen[3]);assert.match(r.draussen[4],/Serie.*gelöst/s);
  assert.match(r.warnung,/gelöst/);assert.equal(r.drin,'arena,7,0,10,15');assert.equal(r.erster,'7-0');
  assert.equal(r.verloren[0],'stadt');assert.ok(!r.verloren[1]);assert.match(r.verloren[2],/von vorn.*gelöst/s);assert.equal(r.verloren[3],'true,true,false');
  return 'neuer Anlauf beginnt im Tanzsaal, gelöste Rätsel bleiben';
}

// 7. Zurufe, besiegte Meister, Champion
async function leute(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={rufe:[],stumm:[],meister:[],champ:[]};const gehoert=new Set();
    for(let n=0;n<5;n++){
      L.saal(n,{siege:n,geloest:4});
      for(const g of G.ligaGaeste()){
        const x=g.x===3?4:17,w=L.weg(x,g.y);if(w===null)continue;
        await L.gehe(x,g.y);await G.movePlayer(g.x-x,0);const t=L.toast();
        if(S.px!==x||!t.includes(g.n.split(' ').pop()))aus.stumm.push(n+' '+g.n+' '+t);else{gehoert.add(g.n);aus.rufe.push(n+' '+t);}
      }
    }
    aus.gehoert=gehoert.size;
    for(let n=0;n<4;n++){L.saal(n,{siege:n+1,geloest:n+1});await L.gehe(9,3);await L.druecke('<');aus.meister.push([S.mode,L.toast()]);}
    L.saal(0,{siege:5,geloest:0,mehr:{champion:true}});aus.champFrei=[0,1,2,3].map(G.raetselFrei);
    for(let n=0;n<4;n++){await L.gehe(10,3);await L.druecke('^');aus.champ.push(L.ort());}
    await L.gehe(4,9);await L.druecke('<');aus.jubel=L.toast();
    L.saal(0,{py:14});await Promise.all([G.movePlayer(0,-1),G.movePlayer(0,-1)]);aus.doppelt=S.arenaPuzzle.pfad.join(' ');   // zwei Eingaben im selben Augenblick
    L.saal(1,{siege:5,mehr:{champion:true}});await L.gehe(9,3);await G.movePlayer(-1,0,true);aus.revanche=!!G.rematchOffer;G.closeRematch();
    return aus;
  });
  assert.deepEqual(r.stumm,[]);assert.equal(r.gehoert,20);assert.equal(new Set(r.rufe.map(t=>t.slice(2))).size>=28,true,'zu viele gleiche Zurufe');
  r.meister.forEach(([m,t],i)=>{assert.equal(m,'world');assert.match(t,new RegExp(['Aria','Kwon','Vega','Oberon'][i]));});
  assert.deepEqual(r.champFrei,[true,true,true,true]);assert.deepEqual(r.champ.map(t=>t.split(',')[2]),['1','2','3','4']);assert.match(r.jubel,/jubel/);assert.equal(r.doppelt,'10,13','Zwei Eingaben im selben Augenblick zählen doppelt');assert.equal(r.revanche,true);
  return r.rufe.length+' Zurufe von '+r.gehoert+' Leuten, Meister nach dem Sieg, Champion geht frei hinauf';
}

// 8. Alte und kaputte Spielstände: nie festsitzen, nie etwas verlieren
async function staende(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,fehler=[];let n=0;
    const pruefe=(s,was)=>{n++;
      let ok;try{ok=G.applySave(JSON.parse(JSON.stringify(s)))!==false;}catch(e){fehler.push(was+' wirft '+e.message);return;}
      if(S.loc!=='arena'||S.area!==7)return;
      if(G.isBlocked(S.px,S.py)){fehler.push(was+' steckt fest '+L.ort());return;}
      const W=L.weg(),t=[...W.keys()].map(k=>k.split(',').map(Number));
      const raus=t.some(([x,y])=>G.tileAt(x,y+1)==='D'),hoch=t.some(([x,y])=>G.tileAt(x,y-1)==='N'&&!G.trainerAt(x,y-1));
      if(!raus&&!hoch)fehler.push(was+' ohne Ausgang '+L.ort());
      if(S.etage>[0,1,2,3].filter(i=>G.isDone('7-'+i)).length&&!S.champion)fehler.push(was+' zu weit oben '+L.ort());
      return [S.etage,S.px,S.py];
    };
    L.saal(0);const grund=G.snapshot(),boss=[0,1,2,3,4,5,6].map(i=>i+'-boss'),sieg=k=>boss.concat([...Array(k).keys()].map(i=>'7-'+i));
    // alte Halle: ein Saal, kein Stockwerk im Stand
    const alt=[];
    for(let k=0;k<=5;k++)for(let x=3;x<19;x++)for(let y=2;y<17;y++){const s={...grund,px:x,py:y,defeated:sieg(k),events:[],champion:k>4,puzzle:null};delete s.etage;const q=pruefe(s,'alt '+[k,x,y]);if(x===10&&y===15)alt.push(q?.[0]);}
    // neue Staende: jeder Platz in jedem Saal, mit und ohne Raetsel
    for(let e=0;e<5;e++)for(let x=3;x<19;x++)for(let y=2;y<17;y++)for(const g of [0,1]){const s={...grund,etage:e,px:x,py:y,defeated:sieg(e),events:[...Array(e+g).keys()].map(i=>'liga-raetsel-'+i),puzzle:null};pruefe(s,'neu '+[e,x,y,g]);}
    // kaputte Raetseldaten
    const M=[undefined,null,5,'x',[],{},[1],[[1]],['10,13','10,13'],['10,13','12,13'],['10,13','10,12','10,11'],[[8,8],[8,8]],[[7,11],[3,3]],[[5,6],[16,13]],[9,9,9,9,9,9],[2,2,2,2,2,2],[2,2,2],[0,0,0,0,0,-1],['5,6','5,7']],A=['tanz','bretter','schalen','vorhang','flammen'];
    for(let e=0;e<4;e++)for(const kind of A)for(const m of M)for(const z of [undefined,-1,4,2,99,'x'])for(const [x,y] of [[10,15],[10,13],[10,11],[8,9],[6,8],[10,5]]){
      const s={...grund,etage:e,px:x,py:y,defeated:sieg(e),events:[...Array(e).keys()].map(i=>'liga-raetsel-'+i),puzzle:{kind,pfad:m,kaputt:m,schlaege:z,ort:m,stand:m}};pruefe(s,'kaputt '+[e,kind,JSON.stringify(m),z,x,y]);}
    for(const e of [-1,7,1.5,'2',null,{}]){const s={...grund,etage:e,px:10,py:15,defeated:sieg(2),events:[]};pruefe(s,'Stockwerk '+e);}
    return {n,alt,fehler:[...new Set(fehler)].slice(0,12),zahl:fehler.length};
  });
  assert.deepEqual(r.fehler,[],r.zahl+' Fehler');assert.deepEqual(r.alt,[0,1,2,3,4,0],'Alte Stände landen im falschen Saal');
  return r.n+' alte, neue und kaputte Spielstände, nirgends eingesperrt';
}

// 9. Bilder: jeder Saal hat sein eigenes, und es passt zur Karte
async function bilder(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus=[];
    for(let n=0;n<5;n++)for(const g of [0,1]){
      L.saal(n,{siege:n,geloest:n+g});const id=G.weltOrt(),t0=performance.now();while(performance.now()-t0<6000&&!(G.welt.id===id&&G.welt.offen&&performance.now()-G.welt.seit>300)){G.drawWorld();await L.ruhe(30);}
      G.drawWorld();const c=document.getElementById('worldCanvas'),x=c.getContext('2d').getImageData(0,0,c.width,c.height).data,F=new Set();for(let i=0;i<x.length;i+=52)F.add(x[i]<<16|x[i+1]<<8|x[i+2]);
      const o=G.WELT.orte[id]||{},sitz=[];for(let i=0;i<(o.gaeste||[]).length;i+=4)sitz.push((o.gaeste[i+1]<200?3:18)+','+((o.gaeste[i+3]+1)/22-1));
      aus.push([id,G.weltKarteStimmt(id,o),!!G.weltBild['boden_'+id],F.size>60,G.kampfBild(false),sitz.sort().join(' ')===G.ligaGaeste().map(g=>g.x+','+g.y).sort().join(' ')]);
    }
    return aus;
  });
  const ids=new Set(r.map(q=>q[0]));assert.equal(ids.size,5,[...ids].join());
  for(const q of r)assert.deepEqual(q.slice(1),[true,true,true,'kampf_halle7',true],q[0]);
  return 'fünf Säle mit eigenem Bild, Karte, Bild und Sitzplätze passen zusammen';
}

// 10. Rätselprobe ohne Kämpfe
async function probe(b){
  const p=await auf(b,{w:390,h:664,url:URL+'?hallenprobe',titel:true}),r=await p.evaluate(async()=>{
    const S=G.state,ruhe=ms=>new Promise(r=>setTimeout(r,ms)),aus={};document.getElementById('p7').click();await ruhe(50);
    aus.start=[S.loc,S.area,S.etage,S.px,S.py].join();aus.ansage=document.getElementById('worldToast').textContent;G.drawWorld();aus.zahl=document.getElementById('worldCap').textContent;aus.regel=(()=>{document.getElementById('btnMenu').click();const t=document.getElementById('pRegel').textContent;document.getElementById('pWeiter').click();return t;})();
    S.events.push('liga-raetsel-0');G.initArenaPuzzle(7);S.px=10;S.py=4;await G.movePlayer(0,-1);aus.nachAria=[S.mode,G.isDone('7-0'),document.getElementById('worldToast').textContent];
    await G.movePlayer(0,-1);await G.movePlayer(0,-1);aus.oben=[S.etage,S.px,S.py].join();await G.movePlayer(0,1);aus.unten=[S.etage,S.px,S.py].join();
    return aus;
  });
  assert.equal(r.start,'arena,7,0,10,15');assert.match(r.regel,/Saal|Säle/);assert.match(r.ansage,/Platten/,'In der Probe fehlt die Regel');assert.match(r.zahl,/0\/5/);assert.deepEqual(r.nachAria.slice(0,2),['world',true]);assert.match(r.nachAria[2],/Treppe/);assert.equal(r.oben,'1,10,15');assert.equal(r.unten,'0,10,3');
  await p.context().close();return 'Rätselprobe führt durch alle Säle';
}

(async()=>{
  const b=await los();let gut=0,schlecht=0;
  const T=[tanz,bretter,schalen,vorhang,ablauf,mitte,neuerAnlauf,leute,staende,bilder],nur=process.argv[3]&&process.argv[3].split(',');
  for(const t of T){
    if(nur&&!nur.includes(t.name))continue;
    const p=await auf(b,{url:URL});await p.evaluate(helfer);const t0=Date.now();
    try{const m=await t(p);if(p.meldungen.filter(x=>x.startsWith('Fehler')).length)throw Error(p.meldungen.join('\n'));console.log('ok  '+m+' ('+((Date.now()-t0)/1000).toFixed(0)+' s)');gut++;}
    catch(e){console.log('FEHLER '+t.name+': '+String(e.message||e).slice(0,900));schlecht++;}
    await p.context().close();
  }
  if(!nur||nur.includes('probe'))try{console.log('ok  '+await probe(b));gut++;}catch(e){console.log('FEHLER probe: '+String(e.message||e).slice(0,700));schlecht++;}
  await b.close();console.log(schlecht?schlecht+' von '+(gut+schlecht)+' fehlgeschlagen':'alles in Ordnung');process.exit(schlecht?1:0);
})();
