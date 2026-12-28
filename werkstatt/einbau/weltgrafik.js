// ============================ WELTGRAFIK ============================
// Jeder Ort besteht aus fertigen Bildern: einem Boden und einem Blatt mit allem, was darauf steht.
// Die Bilder liegen im Ordner welt/1 neben dieser Datei, die Angaben dazu stehen in WELT.
// Fehlt ein Bild oder wurde die Karte seitdem geändert, zeichnet drawWorldKacheln den Ort wie früher.
// Beides baut der Sprite-Chat. Wer eine Karte ändert, sagt ihm Bescheid, dann passt auch das Bild wieder.
const WELT_ORDNER='welt/1/';
const WELT=/*WELT*/{};
// Beide Umbauten verwenden die gezeichneten Böden und den Atlas aus welt/1.
// Auf dem Schiff ersetzen Schleusen die Flut. Im Moor bleiben Giebel und Leuchter,
// die Spiegelblöcke folgen der neuen Karte. Die Prüfsummen gehören zu ARENA_DEFS.
function hallenKulissen(){
  const deck=WELT.orte.halle2,moor=WELT.orte.halle5;
  deck.k=2349897993;delete deck.flut;
  moor.k=3639915785;delete moor.wenn;
  const alt=moor.dinge;
  moor.dinge=[];
  for(let i=0;i<alt.length;i+=4)if(alt[i]<978)moor.dinge.push(...alt.slice(i,i+4));
  for(let y=2;y<=15;y++)for(let x=4;x<=17;x++){
    const t=ARENA_DEFS[5].rows[y][x];
    if(x===4||x===17||t==='O'||t==='E')
      moor.dinge.push(978+(x+y)%4,x*TILE,y*TILE-3,(y+1)*TILE-1);
  }
}
hallenKulissen();

const RAD_ZEICHEN=[
  ['...###...','...#.#...','...###...','....#....','..#####..','....#....','#...#...#','##..#..##','.#######.','...###...'],
  ['....#....','...###...','...###...','#########','.#######.','..#####..','..#####..','.###.###.','.#.....#.'],
  ['.........','..##.....','.####..##','##..####.','.....##..','..##.....','.####..##','##..####.','.....##..'],
  ['...####..','..###....','.###.....','.###.....','.###.....','.####...#','..#######','...#####.','....###..']
];
function wasserMalen(p,offen,px,py,zeit){
  const g=wctx,stand=offen?[2,2,2,2]:p.stand,i=offen?-1:radHier();
  const fuellbar=i>=0&&radOffen(stand,i),signal=fuellbar?'#fff5b0':'#ff9679';
  const balken=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x-px,y-py,w,h);};
  const gold='#ffc863',dunkel='#322639',blau='#153249',licht='#96faff';
  function medaille(n,x,y,an){
    const c=an?signal:gold;
    for(const [w,h,f] of [[9,6,dunkel],[6,9,dunkel],[8,5,c],[5,8,c],[7,4,blau],[4,7,blau]]){
      balken(x-w,y-h,w*2+1,h*2+1,f);
    }
    RAD_ZEICHEN[n].forEach((z,r)=>{for(let a=0;a<z.length;a++)if(z[a]==='#')balken(x+a-4,y+r-4,1,1,an?signal:'#fff8cb');});
  }
  // Mit Messing gefasste Kammern, vier Pegelstufen und eine feste Sollmarke.
  const oben=6*TILE;
  balken(22,oben-2,440,114,dunkel);
  for(const x of [22,396]){
    balken(x,oben+44,66,22,'#744837');
    for(let i=0;i<3;i++){
      balken(x,oben+45+i*7,66,6,'#ab7350');
      balken(x,oben+45+i*7,66,1,'#cf9660');
    }
    for(const a of [x+3,x+59]){
      balken(a,oben+44,4,22,'#483747');
      for(const b of [oben+46,oben+61])balken(a+1,b,2,2,gold);
    }
  }
  for(let a=0;a<2;a++){
    const y=oben+a*66;
    for(const x of [22,396]){
      balken(x,y,66,44,blau);
      for(let j=0;j<7;j++){
        balken(x,y+3+j*6,66,3,'#286687');
        balken(x+((j*17+Math.floor(zeit*7))%48),y+3+j*6,13,1,'#70b3c9');
      }
    }
  }
  for(const [n,x,y,l,r] of [[0,88,oben,3,0],[1,264,oben,0,1],[2,264,oben+66,2,1],[3,88,oben+66,3,2]]){
    const aktiv=i===l||i===r,h=stand[n]*8;
    balken(x,y,132,44,aktiv?signal:'#966045');
    balken(x+2,y+2,128,40,aktiv?'#7b573e':dunkel);
    balken(x+5,y+5,122,34,blau);
    for(let j=0;j<4;j++)balken(x+6,y+6+j*8,120,7,'#23475b');
    if(h){
      const o=y+38-h;
      balken(x+6,o,120,h,'#2177ae');
      for(let j=0;j<stand[n];j++){
        balken(x+6,o+j*8,120,6,'#289bc1');
        for(let a=0;a<3;a++)balken(x+9+(j*13+a*35+Math.floor(zeit*10))%100,o+j*8+3,10,1,'#54c3d6');
      }
      balken(x+6,o,120,2,licht);
    }
    for(const a of [x+2,x+128])for(const b of [y+2,y+40])balken(a,b,2,2,gold);
    for(let j=0;j<5;j++)for(const a of [x+29,x+98])balken(a,y+6+j*8,5,1,'#a8cbd1');
    for(let a=28;a<105;a+=9)balken(x+a,y+21,6,2,gold);
    if(stand[n]===2){
      balken(x+58,y+14,16,16,'#145850');
      for(let a=0;a<4;a++)balken(x+60+a,y+21+a,2,2,'#acffbc');
      for(let a=0;a<7;a++)balken(x+64+a,y+24-a,2,2,'#acffbc');
    }
    medaille(l,x+16,y+22,l===i);medaille(r,x+115,y+22,r===i);
  }
  if(offen){
    for(let j=0;j<11;j++){
      const y=oben+j*10;
      balken(220,y,44,10,'#51313a');balken(221,y,42,9,'#b47648');balken(222,y,40,7,'#d7a56c');
      balken(222,y,40,1,'#ffda92');
      for(const x of [224,258])balken(x,y+3,2,2,dunkel);
    }
    return;
  }
  // Pfeile liegen räumlich zwischen den beiden Kammern desselben Zeichens.
  [[241,154,1,0],[375,187,0,1],[241,220,-1,0],[109,187,0,-1]].forEach(([x,y,dx,dy],n)=>{
    const strich=(u,v,c)=>balken(x+dx*u-dy*v-1,y+dy*u+dx*v-1,3,3,c);
    const f=i===n?signal:'#a57a55';
    for(let j=-8;j<=8;j++)strich(j,0,f);
    for(let j=0;j<6;j++){strich(8-j,j,f);strich(8-j,-j,f);}
    if(i===n&&fuellbar)strich(Math.floor(zeit*17)%16-8,0,'#62f9ff');
  });
  RAEDER.forEach((rad,n)=>{
    const x=rad.x*TILE+11,y=12*TILE+11;
    for(const [dx,dy] of [[-1,0],[1,0],[0,1],[0,-1],[-1,-1],[1,-1],[-1,1],[1,1]]){
      const r=dx*dy?8:11;
      balken(x+dx*r-2,y+dy*r-2,5,5,dunkel);
      balken(x+dx*r-1,y+dy*r-1,3,3,n===i?signal:'#df9852');
    }
    medaille(n,x,y,n===i);
  });
}
function spiegelBoden(g){
  // Fassung des Glases im Boden. Die rechte Seite hat eine kühlere Lichtfarbe.
  g.fillStyle='rgba(16,26,54,.43)';
  g.fillRect(22,30,87,328);g.fillRect(375,30,87,328);
  g.fillStyle='rgba(47,183,211,.19)';g.fillRect(242,44,132,308);
  for(const x of weltGeloest()?[88,373]:[88,241,373]){
    g.fillStyle='#322954';g.fillRect(x-2,42,5,311);
    g.fillStyle='#8cc6df';g.fillRect(x-1,42,3,311);
    g.fillStyle='#cef8f6';g.fillRect(x,42,1,311);
  }
  if(!weltGeloest())for(let y=44;y<352;y+=22){
    g.fillStyle='#534078';g.fillRect(238,y,7,5);
    g.fillStyle='#e3cb96';g.fillRect(240,y+1,3,3);
  }
  for(const x of [110,242]){
    g.fillStyle='#42305e';g.fillRect(x,39,132,5);
    g.fillStyle='#9985bb';g.fillRect(x,40,132,1);
  }
}
function irrlichter(p,cx,cy,t){
  const g=wctx;
  for(const [x,y] of SPIEGELPFADE){
    const a=x*TILE-cx,b=y*TILE-cy;
    if(!p||p.revealed.has(x+','+y)){
      g.fillStyle='#594988';g.fillRect(a,b,22,22);
      g.fillStyle='#8c82bd';g.fillRect(a+2,b,18,22);
      g.fillStyle='#b8f5e1';g.fillRect(a+2,b,1,22);g.fillRect(a+19,b,1,22);
      continue;
    }
    const u=b+5+Math.round(Math.sin(t*3+x)*2);
    for(const [dx,dy,w,h,c] of [[1,-6,20,22,'rgba(90,255,213,.2)'],[5,-2,12,14,'#287882'],[9,-7,4,6,'#56e7ce'],
      [7,-3,6,6,'#64f8db'],[6,1,10,8,'#64f8db'],[8,4,6,5,'#fffada'],[9,1,2,5,'#fffada'],[17,-6,2,2,'#c7ffe6']]){
      g.fillStyle=c;g.fillRect(a+dx,u+dy,w,h);
    }
  }
}
const SPIEGELPFADE=ARENA_DEFS[5].rows.flatMap((reihe,y)=>[...reihe].flatMap((t,x)=>t==='E'?[[x,y]]:[]));
const spiegelBilder=new Map();
function spiegelFigur(p,M,r,anim,k){
  const v=anim?.spiegelVon||p.bild;
  const x=Math.round((v[0]+(p.bild[0]-v[0])*k)*TILE),y=Math.round((v[1]+(p.bild[1]-v[1])*k)*TILE);
  const richtung=r==='e'?'s':r==='s'?'e':r;
  const schritt=anim?.spiegelVon&&k<.62?1+welt.schritt:0;
  const bild=WELT.held[state.figur==='maedchen'?'m':'j'][richtung][schritt];
  if(!spiegelBilder.has(bild)){
    const c=spriteFlaeche(32),g=c.getContext('2d');
    weltStempel(g,bild[0],bild[1],bild[2]);
    g.globalCompositeOperation='source-atop';g.fillStyle='rgba(117,251,255,.55)';g.fillRect(0,0,32,32);
    g.globalCompositeOperation='source-over';g.fillStyle='#acffff';g.fillRect(6,30,16,1);
    spiegelBilder.set(bild,c);
  }
  M.push([y+TILE-.4,spiegelBilder.get(bild),x-3,y+TILE-31,0,.9]);
}
function zielMarke(cx,cy,t){
  const tr=hallenZiel();
  if(!tr||tr.istMeister)return;
  const x=tr.pos[0]*TILE+11-cx,y=tr.pos[1]*TILE-12-cy+Math.round(1.5*Math.sin(t*3));
  wctx.fillStyle='#492d40';
  for(let j=0;j<6;j++)wctx.fillRect(x-6+j,y+j,13-j*2,4);
  for(let j=0;j<6;j++){
    wctx.fillStyle=j<2?'#fff5ad':'#ffbf43';wctx.fillRect(x-5+j,y+j+1,11-j*2,1);
  }
}

const WELT_B=22*TILE;                    // so breit ist jeder Ort
let WELT_N=VW*TILE,weltFein=1;           // sichtbarer Ausschnitt in Spielpixeln und Feinheit der Leinwand, siehe weltGroesse
const weltBild={};                       // Name -> geladenes Bild, null solange es lädt, false wenn es fehlt
const weltSeit={},weltBlasse={},weltKlein={},weltPasst={};
const weltHilfe=spriteFlaeche(VW*TILE).getContext('2d');
const weltRuhig=window.matchMedia?matchMedia('(prefers-reduced-motion:reduce)'):{matches:false};
const WELT_VERSTECK={meisterstadt_archiv:-6,aschekrater_schmiede:3};      // hier steckt der Splitter in Vitrine und Esse, zu sehen ist nur ein Glanz auf dieser Höhe
const welt={id:null,seit:0,key:'',phasen:[],steht:[],leute:[],blick:null,letzteAnim:null,schritt:0,kuebel:null,seen:null,seenZahl:-1,nebel:null,gemeldet:{}};

function weltOrt(){
  if(state.loc==='protown')return 'lichthausen';
  if(state.loc==='proroute')return 'proroute';
  if(state.loc==='side')return state.sideId;
  return ({stadt:'stadt',route:'route',arena:'halle'})[state.loc]+state.area;
}
// Prüfsumme der Karte. Nur wenn sie noch dieselbe ist wie beim Zeichnen, stimmen Bild und Wände überein.
function weltPruef(rows){
  let h=2166136261;
  for(const r of rows)for(let i=0;i<r.length;i++)h=Math.imul(h^r.charCodeAt(i),16777619);
  return h>>>0;
}
function weltKarteStimmt(id,o){
  if(weltPasst[id]===undefined){
    const rows=state.loc==='arena'?ARENA_DEFS[state.area].rows:locRows();
    weltPasst[id]=weltPruef(rows)===o.k;
    if(!weltPasst[id])console.warn('Weltgrafik: Die Karte von '+id+' hat sich geändert, das Bild passt nicht mehr. Der Ort wird aus Kacheln gezeichnet.');
  }
  return weltPasst[id];
}
function weltLade(n){
  if(weltBild[n]!==undefined)return;
  const b=new Image();weltBild[n]=null;weltSeit[n]=performance.now();
  b.onload=()=>{Promise.resolve(b.decode?b.decode():0).catch(()=>{}).then(()=>{weltBild[n]=b;if(n==='blatt')figurZeigen();});};
  b.onerror=()=>{weltBild[n]=false;setTimeout(()=>{delete weltBild[n];},15000);};      // später noch einmal versuchen
  b.src=WELT_ORDNER+n+'.png';
}
function weltNamen(id,area){
  const o=WELT.orte[id];
  return ['blatt','blatt_'+area,'boden_'+id].concat(o.dunkel?['licht_'+id,'licht_held']:[],o.nebel?['nebel_'+id,'nebel']:[]);
}
// Alles aus diesem Gebiet und der Anfang des nächsten, damit beim Betreten nichts mehr lädt
function weltVorladen(area){
  const L=[];
  for(const a of [area,area+1]){
    if(a>7)continue;
    if(a===0)L.push(['lichthausen',0],['proroute',0]);
    L.push(['stadt'+a,a],['route'+a,a]);
    if(a!==area)continue;
    L.push(['halle'+a,a]);
    for(const id in SIDE_AREAS)if(SIDE_AREAS[id].parentArea===a)L.push([id,a]);
  }
  for(const [id,a] of L)if(WELT.orte[id])weltNamen(id,a).forEach(weltLade);
  for(const q of ['gebiet'+area,weltOrt()])if(WELT_KAMPF.includes(q)){weltLade('kampf_'+q);weltLade('kampf_'+q+'_2');}
}

// ---- Bedingte Dinge: Schranken, Funde, Spiegel ----
function weltGeloest(){return state.loc==='arena'&&arenaBossDone();}
function weltNordZu(){
  if(state.loc==='protown')return !state.team.length;
  if(state.loc!=='route')return false;
  const g=LORE_GATES[state.area];
  return !arenaCleared(state.area)||!!(g&&!(state.found||[]).includes(g.foundKey));
}
function weltWahr(b){
  const [art,x,y]=b.split(':'),feld=x+','+y;
  if(art==='n'||art==='N')return weltNordZu()===(art==='n');
  if(art==='f'||art==='g')return (state.found||[]).includes('side:'+state.sideId+':'+x+':'+y)===(art==='g');
  if(art==='h')return !isDone('hera');
  if(art==='k'||art==='K')return SIDE_AREAS.pfad_der_krone.unlockCheck()===(art==='K');
  const p=state.arenaPuzzle,entdeckt=!!(p&&p.revealed&&p.revealed.has(feld));
  if(art==='e'||art==='p')return (entdeckt||weltGeloest())===(art==='p');
  if(art==='j')return entdeckt&&!weltGeloest();
  return true;
}

// ---- Leute am Ort ----
function weltLeute(){
  const L=[],B=WELT.leute[state.area]||{},n=state.npcGifts||[];
  const dazu=(name,p,pal,zeichen,weg)=>{if(p&&!WELT.dinglich.includes(name))L.push({n:name,x:p[0],y:p[1],b:B[name],pal,z:zeichen,weg});};
  const nebel=state.loc==='arena'&&state.arenaPuzzle?.kind==='fog'&&!arenaBossDone();
  hierTrainers().forEach(t=>{
    // Die gerasterte Nebelkante darf weder Köpfe noch Schatten verraten.
    if(nebel&&!state.arenaPuzzle.seen.has(t.pos.join(',')))return;
    const weg=isDone(t.key),z=[];
    if(!weg){if(t.kind==='rival')z.push('rivale');else if(t.kind!=='normal')z.push('krone');if(t.dbl)z.push('doppel');}
    dazu(t.name,t.pos,t.pal,z,weg);
  });
  const npc=state.loc==='protown'?PROLOGUE_NPCS:state.loc==='stadt'?NPC_DATA[state.area]:state.loc==='side'?SIDE_AREAS[state.sideId].npcs:state.loc==='route'?ROUTE_NPCS[state.area]:null;
  (npc||[]).forEach((np,i)=>{
    if(np.kind==='stone'||np.kind==='shelf'||np.bondStarter&&np.bondStarter===state.starter)return;
    dazu(np.n,state.loc==='stadt'?CITY_DEFS[state.area].npcs[i]:np.pos,NPC_PALS[i%NPC_PALS.length],np.gift&&n.indexOf(state.area+'-'+i)<0?['geschenk']:[],false);
  });
  return L;
}
// Wer angesprochen wird, dreht sich zur Hauptfigur um, solange das Gespräch dauert
function weltDreht(x,y){
  const [dx,dy]=state.facing;
  welt.blick={x,y,r:dy<0?'v':dy>0?'r':dx<0?'e':'s',bis:performance.now()+1500};
}

// ---- Bilder setzen ----
function weltStempel(z,i,x,y,weg=0,tief=0,blass=0){
  const B=WELT.bilder,n=i*5,w=B[n+2],h=B[n+3]-weg,o=h-7;
  if(h<=0)return;
  const q=blass?weltBlass(i):weltBild[WELT.blaetter[B[n+4]]],sx=blass?0:B[n],sy=blass?0:B[n+1];
  // tief: ausgeatmet. Kopf und Rumpf sitzen einen Punkt tiefer, die Beine bleiben stehen
  if(tief&&o>0){z.drawImage(q,sx,sy+o,w,7,x,y+o,w,7);z.drawImage(q,sx,sy,w,o,x,y+1,w,o);}
  else z.drawImage(q,sx,sy,w,h,x,y,w,h);
}
function weltBlass(i){                   // Besiegte sind blasser als alle anderen
  if(weltBlasse[i])return weltBlasse[i];
  const B=WELT.bilder,n=i*5,c=document.createElement('canvas');c.width=B[n+2];c.height=B[n+3];
  const x=c.getContext('2d');x.drawImage(weltBild[WELT.blaetter[B[n+4]]],B[n],B[n+1],c.width,c.height,0,0,c.width,c.height);
  x.globalCompositeOperation='source-atop';x.fillStyle='rgba(208,206,222,.56)';x.fillRect(0,0,c.width,c.height);
  return weltBlasse[i]=c;
}
function weltKryptid(id,n){              // Kryptid für die Karte, höchstens n Punkte groß
  if(!spriteImgReady(id))return null;
  return weltKlein[id+n]||(weltKlein[id+n]=spriteMini(bildVon(id),n));
}
// Aus Boden, Schatten, Leuten und Dingen entstehen vier fertige Bilder des Ortes, in denen jeweils andere Leute ausatmen.
// Danach kommt je Bild nur noch das Bewegte dazu.
function weltBaue(id,o){
  const S=[],D=o.dinge,h=o.h*TILE;
  for(let i=0;i<D.length;i+=4)S.push([D[i],D[i+1],D[i+2],D[i+3],-1,0]);
  for(const q of o.wenn||[])if(weltWahr(q[0]))S.push([q[1],q[2],q[3],q[4],-1,0]);
  const alt=[];
  welt.leute.forEach((p,i)=>{
    if(!p.b){alt.push(p);return;}
    const b=p.b[p.r]||p.b.v;S.push([b[0],p.x*TILE+b[1],(p.y+1)*TILE+b[2],(p.y+1)*TILE-.5,(i*3+p.x)%4,p.weg?1:0]);
  });
  S.sort((a,b)=>a[3]-b[3]);welt.steht=S;
  for(let f=0;f<4;f++){
    let k=welt.phasen[f];
    if(!k)k=welt.phasen[f]=document.createElement('canvas');
    if(k.width!==WELT_B||k.height!==h){k.width=WELT_B;k.height=h;}
    const z=k.getContext('2d');z.imageSmoothingEnabled=false;z.drawImage(weltBild['boden_'+id],0,0);
    if(id==='halle5')spiegelBoden(z);
    for(const p of welt.leute)if(p.b)weltStempel(z,WELT.schatten,p.x*TILE+3,(p.y+1)*TILE-6);
    for(const q of S)weltStempel(z,q[0],q[1],q[2],0,weltAtmet(q,f),q[5]);
    for(const p of alt){z.globalAlpha=p.weg?.42:1;paintHuman(z,p.pal,p.x*TILE-1,p.y*TILE-1,2);z.globalAlpha=1;}   // noch ohne Bild
  }
}
const weltAtmet=(q,f)=>q[4]>=0&&(f+q[4])%4<2?1:0;

// ---- Ein Bild der Welt. Gibt false zurück, wenn der Ort aus Kacheln gezeichnet werden soll ----
function weltMalen(ppx,ppy){
  const id=weltOrt(),o=WELT.orte&&WELT.orte[id];
  if(!o||!weltKarteStimmt(id,o))return false;
  const namen=weltNamen(id,state.area),jetzt=performance.now();
  if(welt.id!==id){welt.id=id;welt.seit=jetzt;welt.key='';welt.blick=null;welt.kuebel=null;weltVorladen(state.area);}
  if(namen.some(n=>!weltBild[n])){
    namen.forEach(weltLade);
    if(namen.some(n=>weltBild[n]===false)||jetzt-welt.seit>3000)return false;           // fehlt oder lädt zu lange
    weltBuehne(WELT_N,weltFein);wctx.fillStyle='#1b1830';wctx.fillRect(0,0,WELT_N,WELT_N);welt.offen=false;return true;
  }
  weltBuehne(WELT_N,weltFein);
  if(!welt.offen){welt.offen=true;welt.seit=jetzt;}
  // Nur neu zusammensetzen, wenn sich am Ort etwas geändert hat
  const L=weltLeute(),b=welt.blick;
  if(b){if(dialogAktiv)b.bis=jetzt+250;if(jetzt>b.bis)welt.blick=null;else L.forEach(p=>{if(p.x===b.x&&p.y===b.y)p.r=b.r;});}
  const key=id+'|'+L.map(p=>p.n+p.x+','+p.y+(p.weg?'-':'')+(p.r||'')).join(';')+'|'+(o.wenn||[]).map(q=>weltWahr(q[0])?1:0).join('');
  welt.leute=L;
  if(welt.key!==key){welt.key=key;weltBaue(id,o);}
  const g=wctx,t=wfx.t,phase=weltRuhig.matches?0:Math.floor(t/.85)%4,ganz=welt.phasen[phase],steht=welt.steht;
  const klemm=(v,m)=>Math.max(0,Math.min(m,v)),hx=Math.round(ppx*TILE),hy=Math.round(ppy*TILE);
  // Beide Hälften und alle Pegel gleichzeitig im Blick, auch auf schmalen Geräten.
  const fokus=id==='halle5'?WELT_B/2:id==='halle2'?WELT_B/2+Math.min(0,hx-5*TILE)+Math.max(0,hx-16*TILE):hx+TILE/2;
  const cx=klemm(fokus-WELT_N/2,ganz.width-WELT_N);
  const cy=id==='halle5'?Math.round((ganz.height-WELT_N)/2):klemm(hy-(WELT_N-TILE)/2,ganz.height-WELT_N);
  const mal=(i,x,y,weg,tief,blass)=>weltStempel(g,i,x,y,weg,tief,blass),alles=()=>{for(const q of steht)mal(q[0],q[1]-cx,q[2]-cy,0,weltAtmet(q,phase),q[5]);};
  g.imageSmoothingEnabled=false;
  g.drawImage(ganz,-cx,-cy);
  if(o.wellen)weltWellen(o.wellen,cx,cy);
  const geloest=weltGeloest(),raetsel=state.loc==='arena'&&!geloest?state.arenaPuzzle:null,rows=locRows();
  const zeit=weltRuhig.matches?0:t;
  if(id==='halle2')wasserMalen(raetsel,geloest||arenaGateOpen,cx,cy,zeit);
  if(id==='halle5')irrlichter(raetsel,cx,cy,zeit);
  if(o.wind&&!geloest){                                       // Pfeile im Windkanal laufen
    const f=Math.floor(t*9)%6;
    for(let y=cy/TILE|0;y<=(cy+WELT_N)/TILE&&y<rows.length;y++)for(let x=cx/TILE|0;x<=(cx+WELT_N)/TILE&&x<22;x++){const w=WELT.wind[rows[y][x]];if(w)mal(w[f],x*TILE-cx,y*TILE-cy);}
    alles();
  }
  if(o.glut){                                                 // Lavaplatten: kalt, Risse leuchten kurz vorher, glühend
    const w=o.glut.bild,f=Math.floor(t*1.8)%2;
    // Das Raster bestimmt den Takt für Bild, Anzeige und Begehbarkeit gemeinsam.
    for(const [x,y] of o.glut.felder){
      const c=ARENA_DEFS[4].rows[y][x];
      if(c==='F')continue;
      const v=((x-1)/2+(y-4)/2)%2;
      mal(c==='L'?w.L[geloest?4+v:2*v+f]:w[c][4*v+(tideWet(c,t)?2+f:tideWet(c,t+.8)?1:0)],x*TILE-cx,y*TILE-cy);
    }
    alles();
  }
  // ---- alles Bewegte: Fußpunkt, Bild oder Fläche, Ort, unten weglassen, Deckkraft
  const M=[],anim=wfx.anim,k=anim?Math.min(1,anim.k):1;
  if(anim!==welt.letzteAnim){if(anim)welt.schritt^=1;welt.letzteAnim=anim;}
  if(o.anim)for(const a of o.anim){const q=a.b[Math.floor(t*a.t)%a.b.length];M.push([a.u,q[0],a.x+q[1],a.y+q[2]]);}
  if(o.flut)o.flut.rinnen.forEach((r,i)=>{                    // Rinne voll, oder kurz vorher läuft das erste Wasser ein
    const an=raetsel&&raetsel.kind==='tide',nass=z=>an&&r.nass.includes(Math.floor(z/2)%4),voll=nass(t),bald=!voll&&nass(t+.7);
    if(voll)mal(o.flut.voll[i][Math.floor(t*2.5)%2],TILE-cx,r.y*TILE-cy);else if(bald)mal(o.flut.kommt[i],TILE-cx,r.y*TILE-cy);
    const q=o.flut.signal[voll||bald?1:0];for(const x of [TILE+2,21*TILE-11])M.push([r.y*TILE-1,q[0],x+q[1],r.y*TILE-18+q[2]]);
  });
  if(id==='halle0'){
    if(raetsel&&raetsel.kind==='sokoban'){
      const alt=welt.kuebel;
      raetsel.blocks.forEach((q,i)=>{                         // ein geschobener Kübel gleitet mit der Figur
        let a=alt&&alt[i];
        if(!a||Math.abs(a.x-q[0])+Math.abs(a.y-q[1])>1)a={x:q[0],y:q[1],vx:q[0],vy:q[1]};
        else if(a.x!==q[0]||a.y!==q[1])a={x:q[0],y:q[1],vx:a.x,vy:a.y,anim};
        const s=a.anim&&a.anim===anim?k:1,x=a.vx+(a.x-a.vx)*s,y=a.vy+(a.y-a.vy)*s,z=WELT.kuebel[s>=1&&raetsel.targets.some(m=>m[0]===q[0]&&m[1]===q[1])?1:0];
        (welt.kuebel=welt.kuebel||[])[i]=a;M.push([(y+1)*TILE,z[0],Math.round(x*TILE)+z[1],Math.round((y+1)*TILE)-34+z[2]]);
      });
    }
    const z=WELT.tor[arenaGateOpen||geloest?1:0];M.push([5*TILE,z[0],10*TILE+z[1],5*TILE-30+z[2]]);
  }
  if(state.loc==='side')(SIDE_AREAS[state.sideId].pickups||[]).forEach(p=>{
    if((state.found||[]).includes('side:'+state.sideId+':'+p.pos[0]+':'+p.pos[1])||p.item!=='kronensplitter'||WELT_VERSTECK[id])return;
    M.push([(p.pos[1]+1)*TILE-1,WELT.splitter,p.pos[0]*TILE+4,(p.pos[1]+1)*TILE-23-(Math.sin(t*2.2)>0?1:0)]);
  });
  const LG=activeLegend2();
  if(LG){
    const q=weltKryptid(LG.id,46),x=LG.pos[0]*TILE+11,u=(LG.pos[1]+1)*TILE;
    if(q){const B=WELT.bilder,n=WELT.schatten*5;g.drawImage(weltBild[WELT.blaetter[B[n+4]]],B[n],B[n+1],B[n+2],B[n+3],x-19-cx,u-8-cy,38,11);M.push([u-.6,q,x-23,u-46-(Math.sin(t*1.9)>.2?1:0)]);}
  }
  if(sighting){
    const alter=jetzt-sighting.born;
    if(alter>sighting.life)sighting=null;
    else{const q=weltKryptid(sighting.id,30);if(q)M.push([(sighting.y+1)*TILE-.6,q,sighting.x*TILE-4,(sighting.y+1)*TILE-31+(Math.sin(t*6)>0?1:0),0,alter<300?alter/300:Math.max(0,Math.min(1,(sighting.life-alter)/400))]);}
  }
  // ---- Hauptfigur
  const feld=(x,y)=>(rows[y]||'')[x]||'T',f=state.facing||[0,1],r=f[1]>0?'v':f[1]<0?'r':f[0]<0?'s':'e',rutscht=anim&&anim.von&&'I^v<>'.includes(feld(...anim.von))&&!geloest;
  const zx=anim&&k<.5?anim.von[0]:state.px,zy=anim&&k<.5?anim.von[1]:state.py,hoch=feld(zx,zy)===','&&feld(state.px,state.py)===',';
  const held=WELT.held[state.figur==='maedchen'?'m':'j'][r][anim&&!rutscht&&k<.62?1+welt.schritt:0],fuss=hy+TILE;
  if(raetsel?.kind==='spiegel')spiegelFigur(raetsel,M,r,anim,k);
  if(!hoch)mal(WELT.schatten,hx+3-cx,fuss-6-cy);
  M.push([fuss-(hoch?-3:.4),held[0],hx-3+held[1],fuss-31+held[2],hoch?5:0]);
  if(hoch)WELT.gras[state.area].forEach((b,i)=>M.push([fuss+4+i*.01,b[0],hx+b[1],fuss+b[2]]));
  M.sort((a,b)=>a[0]-b[0]);
  const B=WELT.bilder;
  for(const [u,i,x,y,weg=0,deck=1] of M){                     // Bewegtes zeichnen und darüber noch einmal, was weiter vorn steht
    const eigen=typeof i!=='number',w=eigen?i.width:B[i*5+2],h=eigen?i.height:B[i*5+3]-weg;
    if(x+w<cx||x>cx+WELT_N||y+h<cy||y>cy+WELT_N)continue;
    if(deck<1)g.globalAlpha=deck;
    if(eigen)g.drawImage(i,x-cx,y-cy);else mal(i,x-cx,y-cy,weg);
    g.globalAlpha=1;
    g.save();g.beginPath();g.rect(x-cx,y-cy,w,h);g.clip();
    for(const q of steht){if(q[3]<=u)continue;const n=q[0]*5;if(q[1]<x+w&&q[1]+B[n+2]>x&&q[2]<y+h+1&&q[2]+B[n+3]>y)mal(q[0],q[1]-cx,q[2]-cy,0,weltAtmet(q,phase),q[5]);}
    g.restore();
  }
  // ---- Glanz an Funden und um Legendäre
  if(state.loc==='side')(SIDE_AREAS[state.sideId].pickups||[]).forEach(p=>{
    if(!(state.found||[]).includes('side:'+state.sideId+':'+p.pos[0]+':'+p.pos[1]))weltFunkeln(p.pos[0]*TILE+11-cx,p.pos[1]*TILE+(WELT_VERSTECK[id]||9)-cy,18,14,2);
  });
  if(LG)weltFunkeln(LG.pos[0]*TILE+11-cx,LG.pos[1]*TILE-4-cy,46,40,4);
  // ---- Licht und Luft
  if(raetsel&&raetsel.kind==='fog')weltSuchnebel(raetsel,cx,cy);
  if(o.nebel)weltNebel(id,o,cx,cy);
  if(o.dunkel){                                               // feste Lichter und der Lichtkreis der Hauptfigur
    const z=weltHilfe;z.globalCompositeOperation='copy';z.drawImage(weltBild['licht_'+id],-cx,-cy);z.globalCompositeOperation='lighten';z.drawImage(weltBild.licht_held,hx+11-86-cx,hy+8-86-cy);
    g.globalCompositeOperation='multiply';g.drawImage(z.canvas,0,0);g.globalCompositeOperation='source-over';
  }
  if(o.fliegen)weltGluehwuermchen(o.fliegen,cx,cy);
  if(o.schnee)weltSchnee(o.schnee,cx,cy);
  if(o.luft)for(const a of o.luft)WELT_LUFT[a](cx,cy);
  // ---- Zeichen über dem Kopf, nicht beim Gespräch und nicht im Dunkeln der Waldhalle
  for(const p of L){
    if(!p.z.length||p.r||raetsel&&raetsel.seen&&!raetsel.seen.has(p.x+','+p.y))continue;
    const h=p.b?p.b.h:26,n=p.z.length;
    p.z.forEach((a,i)=>mal(WELT.zeichen[a],p.x*TILE+5+i*14-(n-1)*7-cx,(p.y+1)*TILE-h-11-cy+(Math.sin(t*3+p.x)>0?1:0)));
  }
  if(raetsel?.kind==='spiegel'||raetsel?.kind==='schleuse')zielMarke(cx,cy,zeit);
  if(id==='halle5'&&cy+WELT_N<366){
    // Der Türpfeil im Boden liegt auf kleinen Bildschirmen knapp unter dem Ausschnitt.
    for(let i=0;i<5;i++){
      g.fillStyle='#ffedab';
      for(const d of [-1,1])g.fillRect(241-cx+d*(4-i),WELT_N-7+i,2,2);
    }
  }
  const auf=(jetzt-welt.seit)/260;                            // kurz aufblenden statt hart umschalten
  if(auf<1){g.fillStyle='rgba(27,24,48,'+(1-auf).toFixed(2)+')';g.fillRect(0,0,WELT_N,WELT_N);}
  return true;
}

// ---- Wetter und Kleinigkeiten, alles aus ganzen Pixeln ----
const weltUm=(v,n)=>((v%n)+n)%n|0;
function weltFunkeln(x,y,b,h,n){
  for(let j=0;j<n;j++){
    const z=wfx.t*1.2+j/n,i=Math.floor(z),k=z-i;if(k>.62)continue;
    weltStempel(wctx,WELT.funkeln[k<.14||k>.48?0:k<.26||k>.36?1:2],Math.round(x-4+(h2(i*3+j,x&15)-.5)*b),Math.round(y-4+(h2(i*5+j,y&15)-.5)*h));
  }
}
// Waldhalle: Was noch niemand gesehen hat, bleibt dunkel. Die Kante ist gerastert statt weich
function weltSuchnebel(p,cx,cy){
  if(!welt.pinsel){
    const c=welt.pinsel=spriteFlaeche(36),x=c.getContext('2d'),R=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
    for(let j=0;j<36;j++)for(let i=0;i<36;i++){const d=Math.max(0,Math.abs(i-17.5)-11,Math.abs(j-17.5)-11);if(1-d/7>R[(j%4)*4+i%4]/16)x.fillRect(i,j,1,1);}
  }
  if(welt.seen!==p.seen||welt.seenZahl!==p.seen.size){
    welt.seen=p.seen;welt.seenZahl=p.seen.size;
    const c=welt.nebel=welt.nebel||document.createElement('canvas');c.width=WELT_B;c.height=18*TILE;
    // Kühle Nebelbänke in ruhigen Pixelstufen. Einmal zeichnen, unabhängig von Wegen und Gegnern.
    if(!welt.nebelGrund){
      const grund=welt.nebelGrund=document.createElement('canvas');
      grund.width=c.width;grund.height=c.height;
      const g=grund.getContext('2d'),farben=['#101c20','#142429','#182c30','#1e3537','#254041'];
      for(let j=0;j<c.height;j+=2){
        const welle=Math.sin(j*.071)*1.6;
        for(let i=0;i<c.width;i+=4){
          const hoehe=j*.058+Math.sin(i*.027+welle*.2)*.62+Math.sin(i*.075-j*.024)*.17;
          const dichte=1.6+Math.sin(hoehe)+Math.sin(i*.013+j*.018)+Math.cos(hoehe*.43-i*.01)*.6;
          g.fillStyle=farben[Math.max(0,Math.min(4,Math.floor(dichte+h2(i,j)*.4)))];
          g.fillRect(i,j,4,2);
        }
      }
    }
    const x=c.getContext('2d');x.drawImage(welt.nebelGrund,0,0);x.globalCompositeOperation='destination-out';
    p.seen.forEach(s=>{const [a,b]=s.split(',');x.drawImage(welt.pinsel,a*TILE-7,b*TILE-7);});
  }
  wctx.drawImage(welt.nebel,-cx,-cy);
}
function weltNebel(id,o,cx,cy){
  const g=wctx,t=wfx.t,B=WELT.bilder;
  if(o.schein){g.globalAlpha=.62+.38*Math.sin(t*1.3);for(const q of o.schein)weltStempel(g,q[0],q[1]-(B[q[0]*5+2]>>1)-cx,q[2]-(B[q[0]*5+3]>>1)-cy);g.globalAlpha=1;}
  const z=weltHilfe,d=Math.round(t*5)%WELT_B;
  z.globalCompositeOperation='copy';z.drawImage(weltBild.nebel,d-WELT_B-cx,-cy);z.globalCompositeOperation='source-over';z.drawImage(weltBild.nebel,d-cx,-cy);
  z.globalCompositeOperation='destination-in';z.drawImage(weltBild['nebel_'+id],-cx,-cy,WELT_B,396);g.drawImage(z.canvas,0,0);
}
function weltWellen(w,cx,cy){                                  // kleine Wellen blitzen im offenen Wasser auf
  const g=wctx;
  w.p.forEach(([x,y],i)=>{
    const a=(wfx.t*.42+i*.377)%1;if(a>.55||x<cx-8||x>cx+WELT_N||y<cy-2||y>cy+WELT_N)return;
    const l=a<.12||a>.43?3:5;g.fillStyle=a>.2&&a<.35?w.h:w.f;g.fillRect(x+3-(l>>1)-cx,y-cy,l,1);
    if(l>3){g.fillStyle=w.f;g.fillRect(x-cx,y+1-cy,1,1);g.fillRect(x+6-cx,y+1-cy,1,1);}
  });
}
function weltSchnee(o,cx,cy){                                  // Schnee, aufsteigende Funken oder Goldlaub, bleibt beim Laufen an seinem Ort
  const q=typeof o==='number'?{n:o,f:['#c4d8ee','#ffffff','#ffffff'],v:[17,7],g:1}:o,g=wctx,t=wfx.t;
  for(let i=0;i<q.n;i++){
    const w=q.g+(i%5===0?1:0);g.fillStyle=q.f[i%q.f.length];
    g.fillRect(weltUm(i*97.3+t*(4+i%3*3)+Math.sin(t*.9+i)*6-cx,WELT_N),weltUm(i*61.7+t*(q.v[0]+(i%4)*q.v[1])-cy,WELT_N),w,q.g>1?1+(Math.sin(t*3+i)>0?1:0):w);
  }
}
function weltGluehwuermchen([x0,y0,b,h,n],cx,cy){
  const g=wctx,t=wfx.t;
  for(let i=0;i<n;i++){
    const p=i*1.7,v=.35+(i%5)*.12,a=Math.sin(t*1.6+p);if(a<-.2)continue;
    const x=Math.round(x0+(i*137)%b+Math.sin(t*v+p)*9-cx),y=Math.round(y0+(i*89)%h+Math.cos(t*v*1.3+p)*6-cy);
    g.fillStyle='rgba(246,255,154,.45)';g.fillRect(x-1,y,3,1);g.fillRect(x,y-1,1,3);if(a>.3){g.fillStyle='#fdffd8';g.fillRect(x,y,1,1);}
  }
}
const WELT_LUFT={
  falter(cx,cy){                                               // Schmetterlinge über der Wiese
    const g=wctx,t=wfx.t,F=['#ffe27a','#ff9ac0','#ffffff','#9ad8ff'];
    for(let i=0;i<8;i++){
      const x=Math.round(30+h2(i,61)*424+Math.sin(t*.55+i*2.1)*26+Math.sin(t*1.9+i)*5-cx),y=Math.round(40+h2(i,62)*300+Math.sin(t*.8+i*1.3)*14+Math.cos(t*2.6+i)*3-cy);
      if(x<-4||y<-4||x>WELT_N+4||y>WELT_N+4)continue;
      const auf=Math.sin(t*13+i*4)>0;g.fillStyle=F[i%4];
      if(auf){g.fillRect(x-2,y-1,2,2);g.fillRect(x+1,y-1,2,2);g.fillRect(x-1,y+1,1,1);g.fillRect(x+1,y+1,1,1);}else{g.fillRect(x-1,y-1,1,3);g.fillRect(x+1,y-1,1,3);}
      g.fillStyle='#3a2c40';g.fillRect(x,y-1,1,3);
    }
  },
  laub(cx,cy){                                                 // Blätter, im Wald mehr als auf der Wiese
    const g=wctx,t=wfx.t,wald=state.area===1,F=wald?['#d9b04a','#a8c258','#6fa84e','#e0913f']:['#b9dc6a','#7cc05e','#f2d06a'];
    for(let i=0;i<(wald?17:7);i++){
      const quer=Math.sin(t*2.4+i*1.9)>0;g.fillStyle=F[i%F.length];
      g.fillRect(weltUm(i*83.1+t*5+Math.sin(t*1.1+i*1.4)*13-cx,WELT_N),weltUm(i*57.9+t*(13+i%4*4)-cy,WELT_N),quer?3:2,quer?1:2);
    }
  },
  regen(cx,cy){                                                // Schauer an der Küste, am Boden spritzt es
    const g=wctx,t=wfx.t;
    g.fillStyle='rgba(44,72,116,.10)';g.fillRect(0,0,WELT_N,WELT_N);
    g.fillStyle='rgba(232,244,255,.66)';
    for(let i=0;i<46;i++){const x=weltUm(i*71.7-t*70-cx,WELT_N+8)-4,y=weltUm(i*113.3+t*310-cy,WELT_N+8)-4;g.fillRect(x+1,y,1,3);g.fillRect(x,y+3,1,3);}
    for(let i=0;i<18;i++){
      const z=t*2.2+i*.37,n=Math.floor(z),k=z-n;if(k>.5)continue;
      const x=weltUm(h2(n,i+70)*WELT_B-cx,WELT_B),y=weltUm(h2(i+90,n)*396-cy,396);
      if(k<.17)g.fillRect(x,y,1,1);else if(k<.34)g.fillRect(x-1,y,3,1);else{g.fillRect(x-2,y,1,1);g.fillRect(x+2,y,1,1);g.fillRect(x,y-1,1,1);}
    }
  },
  sand(cx,cy){                                                 // Sandsturm der Steppe
    const g=wctx,t=wfx.t;
    g.fillStyle='rgba(196,150,74,.07)';g.fillRect(0,0,WELT_N,WELT_N);
    for(let i=0;i<42;i++){g.fillStyle=i%3?'#f6e6b4':'#c79f58';g.fillRect(weltUm(i*61.3+t*(58+i%5*22)-cx,WELT_N),weltUm(i*89.7+Math.sin(t*1.7+i)*7-cy,WELT_N),i%4?1:2,1);}
    g.fillStyle='rgba(255,246,214,.42)';
    for(let i=0;i<6;i++){const x=weltUm(i*131+t*(150+i*17)-cx,WELT_N+60)-30,y=weltUm(i*67.7+i*i*9-cy,WELT_N),l=13+i%3*7;g.fillRect(x,y,l,1);g.fillRect(x+l,y-1,5,1);g.fillRect(x-6,y+1,6,1);}
  }
};
document.addEventListener('visibilitychange',()=>{welt.key='';});   // iOS verwirft im Hintergrund manchmal Bildflächen

// ---- Kampfhintergründe: ein Bild je Gegend und Halle, für Doppelkämpfe eins mit vier Standplätzen ----
const WELT_KAMPF=/*KAMPF*/[];
function kampfBild(doppel){
  const ort=weltOrt();
  return 'kampf_'+(WELT_KAMPF.includes(ort)?ort:'gebiet'+state.area)+(doppel?'_2':'');
}
// Gibt false zurück, wenn das Bild fehlt. Dann zeichnet das Spiel den alten Hintergrund
function kampfGrund(doppel){
  const n=kampfBild(doppel);weltLade(n);
  if(!weltBild[n]){
    if(weltBild[n]===false||performance.now()-weltSeit[n]>2000)return false;
    bctx.fillStyle='#2b2740';bctx.fillRect(0,0,BW,BH);return true;                        // lädt noch einen Moment
  }
  bctx.imageSmoothingEnabled=false;bctx.drawImage(weltBild[n],0,0,BW,BH);
  if(!weltRuhig.matches)kampfLuft(n.replace(/^kampf_|_2$/g,''));
  return true;
}
// Wetter und Kleinigkeiten hinter den Kryptiden, wieder aus ganzen Punkten
function kampfLuft(ort){
  const g=bctx,t=fx.t,je=(n,f)=>{for(let i=0;i<n;i++)f(i);},punkt=(c,x,y,w=1,h=1)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};
  const fall=(n,F,vx,vy,w)=>je(n,i=>punkt(F[i%F.length],weltUm(i*83.1+t*vx*(1+i%3*.4)+Math.sin(t*1.1+i*1.4)*9,BW),weltUm(i*57.9+t*(vy+i%4*vy*.25),BH),Math.sin(t*2.4+i*1.9)>0?w:1,w>1&&Math.sin(t*2.4+i*1.9)<=0?w:1));
  const glimmen=(n,F,x0,y0,b,h)=>je(n,i=>{const a=Math.sin(t*1.7+i*1.7);if(a<-.1)return;const x=Math.round(x0+h2(i,31)*b+Math.sin(t*.6+i)*7),y=Math.round(y0+h2(i,32)*h+Math.cos(t*.8+i)*4);if(a>.4){g.globalAlpha=.4;punkt(F[0],x-1,y,3);punkt(F[0],x,y-1,1,3);g.globalAlpha=1;}punkt(F[1],x,y);});
  if(ort==='gebiet0')fall(5,['#b9dc6a','#f2d06a','#ffffff'],7,9,2);
  else if(ort==='gebiet1'||ort==='halle1')fall(ort==='halle1'?5:12,['#d9b04a','#a8c258','#e0913f','#6fa84e'],5,13,3);
  else if(ort==='gebiet2'){g.globalAlpha=.6;je(38,i=>{const x=weltUm(i*71.7-t*70,BW+8)-4,y=weltUm(i*113.3+t*310,BH+8)-4;punkt('#e8f4ff',x+1,y,1,3);punkt('#e8f4ff',x,y+3,1,3);});g.globalAlpha=1;}
  else if(ort==='gebiet3'){
    je(30,i=>punkt(i%3?'#fdf0c4':'#c79f58',weltUm(i*61.3+t*(70+i%5*26),BW),weltUm(i*89.7+Math.sin(t*1.7+i)*7,BH),i%4?1:2));
    const n=Math.floor(t/5.3),k=t/5.3-n;                       // alle paar Sekunden ein Blitz in der Ferne
    if(k<.035||k>.05&&k<.075){let x=[28,168,316][n%3],y=8;for(let i=0;y<82;i++){const l=4+Math.floor(h2(i,n+5)*6);for(let j=0;j<l&&y<82;j++){punkt('#fff2a8',x-1,y,3);punkt('#ffffff',x,y);if(h2(i*9+j,n)<.72)x+=i%2?1:-1;y++;}}}
  }
  else if(ort==='gebiet4'||ort==='halle4')je(18,i=>punkt(['#ffd35a','#ff9434','#e0502a'][i%3],weltUm(i*97.3+Math.sin(t*.9+i)*8,BW),weltUm(i*61.7-t*(16+i%4*8),BH),i%5?1:2,i%5?1:2));
  else if(ort==='gebiet5'){
    glimmen(9,['#c8f58a','#f4ffe0'],10,96,310,110);
    je(3,i=>{g.globalAlpha=.13;const x=weltUm(i*151+t*(5+i*2),BW+220)-220,y=92+i*46;punkt('#e4ddf0',x,y,200,3);punkt('#e4ddf0',x+22,y-3,140,3);punkt('#e4ddf0',x+40,y+3,130,3);g.globalAlpha=1;});
  }
  else if(ort==='gebiet6')fall(46,['#ffffff','#c4d8ee','#ffffff'],6,20,1);
  else if(ort==='gebiet7'||ort==='halle7')fall(ort==='halle7'?16:9,ort==='halle7'?['#ffd35a','#c39cf0','#ffffff','#f2a0c0']:['#ffd35a','#f6cf58','#dca03a'],6,14,2);
  else if(ort==='pfad_der_krone')glimmen(20,['#ffe9a0','#ffffff'],6,40,320,160);
  else if(ort==='halle5'||ort==='mooshain_hoehle')glimmen(7,ort==='halle5'?['#c8f58a','#f4ffe0']:['#8feaf6','#e6fdff'],10,60,310,120);
}

// ---- Größe des Spielbilds: möglichst jedes Pixel gleich breit ----
// Erst wird versucht, die ganzen 16 Felder in ganzen Schritten zu vergrößern. Passt das nicht, darf der Ausschnitt
// bis auf 14,5 Felder schrumpfen. Geht auch das nicht auf, wird feiner gezeichnet und sauber verkleinert.
function weltGroesse(){
  const c=wctx.canvas,s=$('screen-world');
  if(!s.clientHeight)return;
  const d=window.devicePixelRatio||1,hoch=e=>e.getBoundingClientRect().height,luecke=parseFloat(getComputedStyle(s).rowGap)||0;
  const oben=hoch($('worldBar'))+luecke,breit=s.clientWidth,frei=s.clientHeight-oben-luecke-hoch($('worldInfo')),px=Math.floor(Math.min(breit,frei)*d+.01);
  const voll=VW*TILE,n=Math.floor(px/voll),m=n+1,klein=Math.floor(px/m/2)*2;
  let gross=px;
  if(n&&n*voll/px>=.86){WELT_N=voll;weltFein=1;gross=n*voll;}
  else if(klein>=14.5*TILE){WELT_N=klein;weltFein=1;gross=m*klein;}
  else{WELT_N=voll;weltFein=Math.min(3,m);}
  // auf ganze Punkte gelegt, sonst wird eine Reihe doppelt oder gar nicht gezeigt
  const r=s.getBoundingClientRect(),q=Number.isInteger(d)?1:d,mitte=(start,platz)=>Math.round((start+(platz-gross/d)/2)*q)/q-start,css={width:gross/d,height:gross/d,marginLeft:mitte(r.left,breit),marginTop:mitte(r.top+oben,frei)};
  for(const k in css){const v=Math.max(0,css[k])+'px';if(c.style[k]!==v)c.style[k]=v;}
}
// Stellt die Leinwand auf n Spielpixel, je f Punkte fein
function weltBuehne(n,f){
  const c=wctx.canvas;
  if(c.width!==n*f){c.width=c.height=n*f;c.style.imageRendering=f===1?'pixelated':'auto';}
  wctx.setTransform(f,0,0,f,0,0);wctx.imageSmoothingEnabled=false;
}
if(window.ResizeObserver){const b=new ResizeObserver(()=>weltGroesse());b.observe($('screen-world'));b.observe($('worldBar'));b.observe($('worldInfo'));}
window.addEventListener('resize',weltGroesse);

// ---- Wer geht auf die Reise? ----
function figurZeigen(){
  document.querySelectorAll('#figurwahl button').forEach(b=>{
    const wahl=b.dataset.figur,c=b.querySelector('canvas').getContext('2d'),q=WELT.held[wahl==='maedchen'?'m':'j'].v[0];
    b.setAttribute('aria-pressed',wahl===(state.figur||'junge'));
    if(weltBild.blatt){c.clearRect(0,0,28,30);weltStempel(c,q[0],q[1],q[2]);$('figurwahl').classList.remove('hidden');}
  });
}
document.querySelectorAll('#figurwahl button').forEach(b=>b.addEventListener('click',()=>{state.figur=b.dataset.figur;figurZeigen();}));
