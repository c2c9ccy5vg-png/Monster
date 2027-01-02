// Nach LIESMICH.md mit dem lokalen Testserver starten.
// Wer einen Ort betritt und die Taste weiter hält, darf nicht sofort in einen Kampf laufen.
const {los,auf}=require('./start.js');
const URL=process.argv[2]||'http://localhost:8130/index.html',FREI=2;   // so viele freie Schritte sind mindestens nötig

// Geht im Browser von jedem Ankunftsfeld geradeaus, bis jemand oder etwas im Weg steht.
function ankuenfte(){
  const S=G.state,aus=new Map(),U=[0,-1],D=[0,1],ALLE=[U,D,[-1,0],[1,0]];let zahl=0;
  G.saveGame=()=>Promise.resolve(true);
  const lauf=(was,loc,area,side,pos,dir,mehr={})=>{
    Object.assign(S,{loc,area,sideId:side||null,px:pos[0],py:pos[1],team:[G.makeMonster('flamko',20)],defeated:[],events:[],legends:[],legendClues:[],quests:{},rivals:[],champion:false,battle:null},mehr);
    G.trainerCache=null;S.arenaPuzzle=null;if(loc==='arena')G.initArenaPuzzle(area);
    zahl++;
    for(let [x,y]=pos,n=0;n<20;n++){
      x+=dir[0];y+=dir[1];
      const t=G.trainerAt(x,y),L=G.activeLegend2();
      if(t||L&&L.pos[0]===x&&L.pos[1]===y){
        const k=was+' · '+G.weltOrt()+' '+pos+' · '+(t?t.name:'Legende');
        if(!aus.has(k)||aus.get(k)>n)aus.set(k,n);
        return;
      }
      if(G.isBlocked(x,y)||G.npcAt(x,y)||'NSDHAC'.includes(G.tileAt(x,y)))return;
    }
  };
  // frisch, mit offener Wächteraufgabe samt Spuren, Wächter besiegt, Champion
  const staende=a=>[{},{quests:{q1:'guardian',q3:'guardian',q5:'guardian',q7:'guardian'},legendClues:[a+':geruecht',a+':spur',a+':licht']},{defeated:['guardian-'+a]},
    {champion:true,defeated:[0,1,2,3,4,5,6].map(i=>i+'-boss').concat([0,1,2,3,4].map(i=>'7-'+i))}];
  lauf('vom Weg','protown',0,null,[10,2],D);lauf('aus Lichthausen','proroute',0,null,[10,15],U);lauf('aus Mooshain','proroute',0,null,[10,2],D);
  for(let a=0;a<8;a++)for(const s of staende(a)){
    const d=G.CITY_DEFS[a].doorA;
    lauf('von Süden','stadt',a,null,[10,15],U,s);lauf('von Norden','stadt',a,null,[10,2],D,s);lauf('aus der Halle','stadt',a,null,[d[0],d[1]+1],D,s);
    lauf('aus der Stadt','route',a,null,[10,15],U,s);lauf('aus dem Norden','route',a,null,[10,2],D,s);lauf('in die Halle','arena',a,null,G.SPAWN_SUED,U,s);
  }
  // Liga-Turm: jede Treppe hinauf und hinunter, vor und nach dem Rätsel, vor und nach dem Kampf
  for(let e=0;e<5;e++)for(const x of [10,11])for(const frei of [0,1])for(const sieg of [0,1]){
    const s={etage:e,events:[...Array(e+(frei|sieg)).keys()].map(i=>'liga-raetsel-'+i),defeated:[...Array(e+sieg).keys()].map(i=>'7-'+i)};
    lauf('Treppe hinauf','arena',7,null,[x,15],U,s);if(sieg&&e<4)lauf('Treppe hinunter','arena',7,null,[x,3],D,s);
  }
  for(const [id,o] of Object.entries(G.SIDE_AREAS))for(const s of staende(o.parentArea)){
    lauf('hinein','side',o.parentArea,id,o.spawn,U,s);
    const loc=o.parentLoc||'route';
    if(o.returnPos)for(const r of ALLE)lauf('heraus',loc,o.parentArea,loc==='side'?o.parentSideId:null,o.returnPos,r,s);
  }
  for(const [id,wege] of Object.entries(G.WEGNETZ))for(const w of wege)if(w.ziel&&w.pos)for(const r of ALLE){
    const st=w.ziel.match(/^route(\d)$/);
    lauf('vom Ringweg '+id,st?'route':'side',st?+st[1]:G.SIDE_AREAS[w.ziel]?.parentArea??0,st?null:w.ziel,w.pos,r,{defeated:['0-boss']});
  }
  return {zahl,gegner:[...aus].sort((a,b)=>a[1]-b[1])};
}

(async()=>{
  const b=await los();
  try{
    const p=await auf(b,{url:URL}),r=await p.evaluate(ankuenfte),nah=r.gegner.filter(g=>g[1]<FREI);
    if(r.zahl<300)throw Error('Nur '+r.zahl+' Ankünfte geprüft');
    for(const [k,n] of nah)console.log('FEHLER ·',k,'steht '+(n?'nur '+n+' Schritt entfernt':'direkt davor'));
    if(nah.length||p.meldungen.length){if(p.meldungen.length)console.log('FEHLER · Meldungen',p.meldungen.slice(0,3));process.exitCode=1;}
    else console.log('OK ·',r.zahl,'Ankünfte, nächster Gegner geradeaus:',r.gegner[0][0],'nach',r.gegner[0][1],'freien Schritten');
  }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
