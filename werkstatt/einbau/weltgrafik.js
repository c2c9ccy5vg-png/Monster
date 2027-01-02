// ============================ WELTGRAFIK ============================
// Jeder Ort besteht aus fertigen Bildern: einem Boden und einem Blatt mit allem, was darauf steht.
// WELT_ORDNER verweist auf die Bilder. Die Angaben dazu stehen in WELT.
// Fehlt ein Bild oder wurde die Karte seitdem geändert, zeichnet drawWorldKacheln den Ort wie früher.
// Die Karte und das zugehörige Bild gemeinsam aktualisieren. Siehe werkstatt/LIESMICH.md.
const WELT_ORDNER='welt/3/';
const WELT=/*WELT*/{};
// Kammern und Schilder verwenden dieselben Zeichen. Fertige Pixelbilder werden
// wiederverwendet, nur die Wellen und die Hinweise wechseln während des Laufs.
const RAD_FARBEN=[
 ['682837','cb4756','ff827f'],['894729','e49c2b','ffd568'],['225746','3e9665','88d882'],
 ['5a2b56','b44b98','ed96d7'],['474353','c6c3bf','fff6e3'],['2d3363','485eb4','8eafff']
];
const RAD_ZEICHEN=[
 '....###..../....#.#..../....###..../.....#...../..#######../.....#...../.....#...../##...#...##/###..#..###/.#########./....###....',
 '.....#...../....###..../....###..../###########/.#########./..#######../..#######../..###.###../.###...###./.##.....##.',
 '.........../...####..../..######..#/########.##/##.########/###########/.#######.##/..#####...#/.....##....',
 '....###..../..##.#.##../.#.#.#.#.#./#..#.#.#..#/#.#..#..#.#/#.#..#..#.#/.#.#.#.#.#./..##.#.##../...#####.../..#######..',
 '.....#...../....###..../...#####.../..##...##../..##...##../..##...##../.##.....##./###########/.........../....###....',
 '....####.../..####...../.####....../.###......./###......../###......../.###......./.####.....# /..########./....#####..'
].map(z=>z.split('/'));
const hallenSprites=new Map();
function zeichneKlein(key,w,h,maler){
  if(!hallenSprites.has(key)){
    const c=document.createElement('canvas');c.width=w;c.height=h;
    const g=c.getContext('2d');g.imageSmoothingEnabled=false;
    const b=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,y,w,h);};
    const kreis=(x,y,r,f)=>{
      for(let j=-r;j<=r;j++){
        const d=Math.round(Math.sqrt(r*r-j*j));b(x-d,y+j,2*d+1,1,f);
      }
    };
    const schild=(i,x,y,f)=>{
      RAD_ZEICHEN[i].forEach((z,r)=>{for(let a=0;a<z.length;a++)if(z[a]==='#')b(x-5+a,y+r-5,1,1,f);});
    };
    maler(b,kreis,schild);
    hallenSprites.set(key,c);
  }
  return hallenSprites.get(key);
}
function radBild(i,grau,aktiv){
  return zeichneKlein('rad'+i+grau+aktiv,36,49,(b,o,s)=>{
    const kontur='#392334',gold=grau?'#958c95':'#da9541',licht=grau?'#d5d4ce':'#ffdf85';
    const [schatten,ton,hell]=RAD_FARBEN[i].map(c=>'#'+c);
    const f=grau?'#777282':ton;
    b(6,45,24,3,'#49302a66');b(11,30,14,16,kontur);b(13,30,10,14,gold);b(14,32,2,10,licht);
    b(7,42,22,5,kontur);b(8,43,20,2,gold);b(9,43,16,1,licht);
    for(const [x,y] of [[-11,0],[-8,-8],[0,-11],[8,-8],[11,0],[8,8],[0,11],[-8,8]]){
      b(16+x,28+y,5,5,kontur);b(17+x,29+y,3,3,gold);b(17+x,29+y,2,1,licht);
    }
    for(const [r,c] of [[10,kontur],[9,gold],[8,licht],[7,schatten],[6,'#383342']])o(18,30,r,c);
    for(let n=-7;n<=7;n++){
      b(18+n,30,1,2,gold);b(18,30+n,2,1,gold);
      if(Math.abs(n)<6)for(const d of [-1,1])b(18+n,30+d*n,2,1,gold);
    }
    o(18,30,5,kontur);o(18,30,4,f);o(17,29,2,grau?licht:hell);
    b(16,14,5,8,kontur);b(17,14,3,7,gold);
    b(8,0,21,19,kontur);b(9,1,19,17,aktiv?'#fffbd1':licht);b(10,2,17,15,schatten);
    b(11,3,15,13,f);b(11,3,15,1,grau?gold:hell);
    s(i,18,10,grau?'#cbc6cb':i===4?'#494259':'#fffad8');
  });
}
function kammerBild(n,nass,phase,an){
  return zeichneKlein('k'+n+nass+phase+an,44,44,(b,o,s)=>{
    const dunkel='#392739',klein=n===5,zeichen=RAEDER.map((r,i)=>r.a===n||r.b===n?i:-1).filter(i=>i>=0);
    for(const [j,c] of [[0,dunkel],[1,an?'#fff7b5':'#bd8547'],[2,an?'#ffe177':'#6a4635'],[3,nass?'#135170':'#b99561'],[5,nass?'#176580':'#e5c282']])b(j,j,44-j*2,44-j*2,c);
    for(let i=0;i<14;i++){
      const x=4+(i*19+phase*3)%29,y=4+(i*7)%34;
      b(x,y,4+i%4,1,nass?'#2489a3':'#f1db9f');
      if(nass)b(4+(i*13+phase*4)%30,5+i%3,6,1,i%3?'#98eff7':'#4bc5dd');
    }
    for(const x of [1,40])for(const y of [1,40]){
      b(x,y,3,3,dunkel);b(x,y,2,2,an?'#ffffff':'#fff2bd');
    }
    zeichen.forEach((i,j)=>{
      const x=klein?12+20*j:22,r=klein?9:13,[d,f,l]=RAD_FARBEN[i].map(c=>'#'+c);
      if(nass){
        for(const [h,c] of [[r+1,dunkel],[r,'#e1f3eb'],[r-2,d],[r-3,f]])o(x,22,h,c);
        for(let a=-2;a<=2;a++)for(const u of [-1,1])for(const v of [-1,1])b(x+u*Math.round(.7*r)+a-1,22+v*Math.round(.7*r)-a*u*v-1,3,3,l);
      }else{
        const h=klein?8:10;
        b(x-h,22-h,2*h+1,2*h+1,dunkel);
        b(x-h+1,23-h,2*h-1,2*h-1,l);b(x-h+2,24-h,2*h-3,2*h-3,f);
      }
      s(i,x,22,i===4?'#393044':'#fff7d7');
    });
    if(an)for(const k of [3,36])for(const l of [3,36])b(k,l,5,5,'#fff8b6');
  });
}
function kammerAusserhalb(n,kamera){
  if(!kamera)return true;
  const [x,y]=KAMMERN[n],[cx,cy,w]=kamera;
  return x*TILE<cx||y*TILE<cy||(x+2)*TILE>cx+w||(y+2)*TILE>cy+w;
}
function randSchild(i,x,y,voll){
  const g=wctx,m=WELT_N/2,dx=x-m,dy=y-m,t=(m-19)/Math.max(Math.abs(dx),Math.abs(dy));
  const u=Math.round(m+t*dx),v=Math.round(m+t*dy);
  const c=zeichneKlein('rand'+i+voll,25,25,(b,o,s)=>{
    const f='#'+RAD_FARBEN[i][1];
    if(voll){o(12,12,12,'#272033');o(12,12,11,'#e5f9ea');o(12,12,9,'#28577a');o(12,12,8,f);}
    else{b(2,2,21,21,'#2b2236');b(3,3,19,19,'#fff1c8');b(5,5,15,15,f);}
    s(i,12,12,i===4?'#3a3544':'#fffdea');
  });
  g.drawImage(c,u-12,v-12);
  const sx=Math.abs(dx)>Math.abs(dy)?Math.sign(dx):0,sy=sx?0:Math.sign(dy);
  for(let j=0;j<5;j++)for(let a=-j;a<=j;a++){
    g.fillStyle=j===4||Math.abs(a)===j?'#33283c':'#fff391';
    g.fillRect(u+(16-j)*sx+a*sy,v+(16-j)*sy+a*sx,2,2);
  }
}
function wasserMalen(p,cx,cy,zeit,schau){
  const g=wctx,m=p?.voll||0,i=m?radDavor():-1;
  const r=RAEDER[i],offen=r&&radOffen(m,r);
  const nachher=p&&p.rad===i&&wfx.t-p.gewechselt<1.6;
  for(let n=1;n<KAMMERN.length;n++){
    const [a,b]=KAMMERN[n],x=a*TILE-cx,y=b*TILE-cy;
    const beleuchtet=r&&(r.a===n||r.b===n),voll=kammerVoll(m,n);
    const an=beleuchtet&&(offen||nachher);
    g.drawImage(kammerBild(n,voll,voll?Math.floor(zeit*3)%4:0,!!an),x,y);
    if(an){
      g.strokeStyle=Math.floor(zeit*4)%2?'#fffacb':'#ffca50';g.lineWidth=2;g.strokeRect(x-1,y-1,46,46);
    }
  }
  if(!r)return;
  if(offen){
    const quelle=kammerVoll(m,r.a)!==nachher?r.a:r.b,ziel=quelle===r.a?r.b:r.a;
    const [x,y]=KAMMERN[quelle],[a,b]=KAMMERN[ziel];
    for(let j=0;j<3;j++){
      const t=(zeit*.64+j*.12)%1;
      const u=Math.round((x+1+(a-x)*t)*TILE)-cx,v=Math.round((y+1+(b-y)*t)*TILE)-cy;
      g.fillStyle='#15394b';g.fillRect(u-3,v-2,7,6);g.fillRect(u-1,v-5,3,4);
      g.fillStyle='#44dcf9';g.fillRect(u-2,v-1,5,4);g.fillRect(u-1,v-3,3,3);
      g.fillStyle='#fcfffb';g.fillRect(u-1,v-1,2,2);
    }
  }
}
function randHinweise(p,cx,cy){
  if(!p||!p.voll)return;
  const i=radDavor(),r=RAEDER[i],m=p.voll;
  if(!r)return;
  for(const n of [r.a,r.b]){
    const [x,y]=KAMMERN[n];
    if(kammerAusserhalb(n,[cx,cy,WELT_N]))randSchild(i,(x+1)*TILE-cx,(y+1)*TILE-cy,kammerVoll(m,n));
  }
}
function deckRaeder(p,M){
  const m=p?.voll||0;
  RAEDER.forEach((r,i)=>M.push([(r.y+1)*TILE-.25,radBild(i,!radOffen(m,r),i===radDavor()),r.x*TILE-7,r.y*TILE-(r.y===1?22:25)]));
}
// Je ein Licht vor und hinter dem Glas. Zu Sil und Ora fliegen sie spiegelgleich an,
// dann durch die Fenster ihrer Seite. Zwei weitere zeigen die Abzweige zu Gral. Kein kompletter Lösungsweg.
function lichtweg(ziel,versatz,...ecken){
  const felder=[ecken[0]];
  for(let i=1;i<ecken.length;i++){
    const [x,y]=ecken[i-1],[u,v]=ecken[i];
    const dx=Math.sign(u-x),dy=Math.sign(v-y);
    for(let k=1;k<=Math.abs(u-x)+Math.abs(v-y);k++)felder.push([x+k*dx,y+k*dy]);
  }
  const fenster=[];
  felder.forEach(([x,y],i)=>{
    if(SPIEGELPFADE.some(([u,v])=>x===u&&y===v))fenster.push(i);
  });
  return {ziel,versatz,felder,fenster};
}
const LICHTWEGE=[
  lichtweg(2,.4,[9,13],[7,13],[7,10],[4,10],[4,9],[1,9],[1,11]),
  lichtweg(2,.4,[9,3],[7,3],[7,6],[4,6],[4,7],[3,7],[3,5]),
  lichtweg(3,2.6,[12,9],[14,9],[14,10],[19,10],[19,14],[18,14]),
  lichtweg(3,2.6,[12,7],[14,7],[14,6],[19,6],[19,4],[17,4],[17,3]),
  lichtweg(4,1.25,[1,11],[2,11],[2,12],[1,12],[1,14],[4,14]),
  lichtweg(4,3.55,[5,6],[6,6],[6,5],[7,5],[7,3],[6,3],[6,2])
];

// Nur das Glas austauschen. Der Rahmen bleibt Teil der Hallengrafik.
function nebelglas(oben){
  return zeichneKlein('Nebelglas'+oben,22,22,b=>{
    b(4,5,14,11,oben?'#579eaf':'#538da0');
    b(4,5,14,4,oben?'#7fc5c3':'#73b5b6');
    for(let j=0;j<11;j++){
      if(j<4||j>6)b(14-j,5+j,3,1,'#c1f3ea');
      if(j>2)b(19-j,5+j,1,1,'#a4e4e1');
    }
    // Der Lichtreflex reißt in der Mitte ab und bildet einen kleinen Stern.
    b(8,10,5,1,'#bbffd9');b(10,7,1,7,'#bbffd9');
    b(9,9,3,3,'#e1ffdc');b(10,10,1,1,'#fffff3');
    b(14,7,1,1,'#f2ffdf');b(6,12,1,1,'#efffec');
    b(9,17,3,1,'#b4ffdb');
  });
}

function lichtflug(cx,cy,t){
  const g=wctx,ziel=hallenZiel()?.order;
  const licht=zeichneKlein('Irrlicht',30,30,(b,o)=>{
    for(const [r,f] of [[14,'#dcff9e14'],[11,'#ccff9f20'],[8,'#ceff842b'],[6,'#ccff9d5a'],[4,'#bdff83a0'],[2,'#f0ffb3']])o(15,15,r,f);
    b(14,13,3,4,'#fffed0');b(15,12,1,2,'#ffffe8');b(10,9,1,2,'#ddffae');
  });
  function spur(felder,s,n,hell){
    // Auch der Schweif folgt dem Weg um die Ecken.
    for(let j=4;j>=0;j--){
      const d=s-j*.24;
      if(d<0)continue;
      const i=Math.floor(d),f=d-i,[x,y]=felder[i],[u,v]=felder[i+1];
      const a=Math.round((x+.5+(u-x)*f)*TILE+Math.sin(d*1.9+n)*1.5)-cx;
      const b=Math.round((y+.5+(v-y)*f)*TILE+Math.cos(d*2.7+n)*2)-cy;
      g.globalAlpha=hell*(1-j*.17);
      if(!j)g.drawImage(licht,a-15,b-15);
      else{g.fillStyle='#e2ffad';const k=j<=2?2:1;g.fillRect(a,b,k,k);}
    }
  }
  g.save();
  for(const {ziel:n,versatz,felder,fenster} of LICHTWEGE){
    const staerke=ziel===n ? 1 : (ziel>=2&&ziel<=4 ? .42 : .8);
    if(weltRuhig.matches){
      // Bei reduzierter Bewegung steht die Spur quer durch jede durchlässige Scheibe.
      for(const i of fenster)spur(felder,i+.4,n,staerke*.8);
      continue;
    }
    // Das Licht erlischt am Ende und erscheint wieder am Anfang des Wegs.
    const s=((t+versatz)%6.6)*2.35,ende=felder.length-1;
    if(s<ende)spur(felder,s,n,staerke*Math.min(1,s*1.4,(ende-s)*1.4));
  }
  g.restore();
}
function irrlichter(p,cx,cy,t){
  const g=wctx;
  if(arenaGateOpen||!p){
    const u=220-cx,v=176-cy;
    g.fillStyle='#59437c';g.fillRect(u,v,44,22);
    for(let i=0;i<5;i++){
      g.fillStyle='#a8d7e7';g.fillRect(u,v+i*5,44,1);
      g.fillStyle='#8c82b6';g.fillRect(u,v+i*5+1,44,2);
    }
  }
  for(const [x,y] of SPIEGELPFADE){
    const a=x*TILE-cx,b=y*TILE-cy;
    if(y<8&&!spiegelSichtbar())continue;
    if(!p||p.revealed.has(x+','+y)){
      const portal=zeichneKlein('Portal'+(y<8),22,24,(block,o)=>{
        block(0,0,22,24,y<8?'#6194b7':'#6d5f94');
        for(const k of [1,18]){
          block(k,0,3,24,'#36516b');block(k+1,0,1,24,'#b2ffdd');
          for(const j of [1,18])block(k-1,j,5,4,'#adc6ce');
        }
        for(const j of [3,20])block(6,j,10,1,'#bed1d7');
      });
      g.drawImage(portal,a,b-2);
      continue;
    }
    g.drawImage(nebelglas(y<8),a,b);
  }
  if(spiegelSichtbar())lichtflug(cx,cy,t);
  if(spiegelSichtbar()&&(p.bild[0]!==state.px||p.bild[1]!==16-state.py)){
    const a=state.px*TILE-cx,b=(16-state.py)*TILE-cy;
    for(const i of [0,1])for(const j of [0,1]){
      g.fillStyle='#ffe183';g.fillRect(a+i*16,b+j*20,6,2);g.fillRect(a+i*20,b+j*16,2,6);
    }
  }
}

const spiegelBilder=new Map();
function spiegelFigur(p,M,r,anim,k){
  const v=anim?.spiegelVon||p.bild;
  const x=Math.round((v[0]+(p.bild[0]-v[0])*k)*TILE),y=Math.round((v[1]+(p.bild[1]-v[1])*k)*TILE);
  const richtung=r==='v'?'r':r==='r'?'v':r;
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
  // in der Liga trägt jeder schon eine Krone, der Pfeil schwebt darüber
  const hoch=inLeague()?(WELT.leute?.[7]?.[tr.name]?.h||30)-1+(tr.thron?BUEHNE_HOCH:0):12;
  const x=tr.pos[0]*TILE+(tr.thron?22:11)-cx,y=tr.pos[1]*TILE-hoch-cy+Math.round(1.5*Math.sin(t*3));
  wctx.fillStyle='#492d40';
  for(let j=0;j<6;j++)wctx.fillRect(x-6+j,y+j,13-j*2,4);
  for(let j=0;j<6;j++){
    wctx.fillStyle=j<2?'#fff5ad':'#ffbf43';wctx.fillRect(x-5+j,y+j+1,11-j*2,1);
  }
}

// ---- Liga-Turm: was sich in den fünf Sälen bewegt ----
// o.saal trägt die Einzelbilder des Saals. Platten, Eis und Siegel liegen am Boden, alles andere steht und verdeckt.
const LIGA_MITTE=11*TILE,LIGAFARBE=['#ff9cc8','#ffb04a','#7fe0ff','#c79bff','#ffd35a'],LIGADUNKEL=[.22,.13,.28,.34,0];
const ligaJubelt=()=>inLeague()&&welt.jubel!==undefined&&wfx.t>=welt.jubel&&wfx.t<welt.jubel+3.4;
const sanft=k=>k<=0?0:k>=1?1:k*k*(3-2*k);
// Bretter, die gerade stehen. Nach der Lösung bersten die übrigen von der Figur aus wie eine Welle.
function ligaBretter(){
  const p=state.arenaPuzzle,L=[];
  if(state.etage!==1||p?.kind==='saal'&&!(saalOffen()<1))return L;
  const q=p.alt||p,von=p.von;
  LIGA_KARTEN[1].forEach((r,y)=>[...r].forEach((c,x)=>{
    if(c!=='b'||q.kaputt?.includes(x+','+y))return;
    const ab=von?p.seit+.05*(Math.abs(x-von[0])+Math.abs(y-von[1])):Infinity;
    if(wfx.t<ab)L.push([x,y]);
  }));
  return L;
}
// Kommt zu den festen Dingen des Saals: Gäste, Bretter und Splitter. Wird nur neu zusammengesetzt, wenn sich davon etwas ändert.
function ligaFest(o){
  const S=[],G=o.gaeste||[],q=o.saal;
  if(!ligaJubelt())for(let i=0;i<G.length;i+=4)S.push([G[i],G[i+1],G[i+2],G[i+3],(i/4*3)%4,0]);
  if(q.brett){
    const da=new Set(ligaBretter().map(f=>f.join()));
    LIGA_KARTEN[1].forEach((r,y)=>[...r].forEach((c,x)=>{
      if(c!=='b')return;
      const steht=da.has(x+','+y),b=steht?q.brett[(x+y)%2]:q.rest[(x*3+y)%4];
      S.push([b[0],x*TILE+b[1],y*TILE+b[2]-(steht?10:0),steht?(y+1)*TILE-.6:y*TILE-8,-1,0]);
    }));
  }
  return S;
}
function ligaMerkmal(){return ligaJubelt()+(state.etage===1?ligaBretter().join(';'):'');}
// Das Eis schmilzt von den beiden Siegeln aus. Die Kante ist zackig statt weich.
function ligaSchmelze(q,k){
  let c=welt.eis;
  if(!c||k<welt.eisK){
    c=welt.eis=document.createElement('canvas');c.width=12*TILE;c.height=8*TILE;
    weltStempel(c.getContext('2d'),q.eis[0],q.eis[1],q.eis[2]);
  }
  welt.eisK=k;
  const g=c.getContext('2d'),r=k*190,mx=6*TILE,my=(SCHALEN[0].siegel[1]-6)*TILE+11;
  for(let y=-Math.round(r);y<=r;y+=2){
    const w=Math.round(Math.sqrt(r*r-y*y)*1.1+(h2(my+y,3)-.5)*14);
    if(w>0)g.clearRect(mx-w,Math.round(my+y),2*w,2);
  }
  return c;
}
// Liegt etwas lose am Boden? Dann kommen die festen Dinge danach noch einmal darüber.
function ligaBoden(q,cx,cy){
  if(!q.eis)return false;
  const k=saalOffen();
  if(k<=0)weltStempel(wctx,q.eis[0],5*TILE+q.eis[1]-cx,6*TILE+q.eis[2]-cy);
  else if(k<1)wctx.drawImage(ligaSchmelze(q,k),5*TILE-cx,6*TILE-cy);
  return k<1;
}
// halbe Breite des Scheinwerfers in einer Zeile der Karte, außen und innen
function ligaKegel(y){
  if(y<TILE||y>=98)return [0,0];
  const a=Math.round(y>82?50*Math.sqrt(1-((y-82)/17)**2):Math.min(50,13+(y-TILE)*.47));
  return [a,Math.max(0,a-7)];
}
// Der Saal liegt im Halbdunkel, nur die Bühne steht im Licht. Ist das Rätsel gelöst, wird es heller.
function ligaLicht(q,cx,cy,t){
  const g=wctx,i=state.etage||0,z=weltRuhig.matches?0:t,auf=saalOffen(),ziel=LIGADUNKEL[i]*(1-.55*auf),an=i>3?0:i===3?sanft((auf-.62)/.3):1;
  welt.kuehl=welt.kuehl===undefined||weltRuhig.matches?ziel:welt.kuehl+(ziel-welt.kuehl)*.05;
  const d=welt.kuehl,ton=a=>'rgba(26,26,74,'+a.toFixed(3)+')',mx=LIGA_MITTE-cx;
  welt.ton=d>.01?ton(d):'';
  if(welt.ton){
    g.fillStyle=ton(d*(1-an));if(an<1)g.fillRect(0,0,WELT_N,WELT_N);
    if(an>0){
      const oben=Math.max(0,TILE-cy),unten=98-cy;
      g.fillStyle=ton(d*an);if(oben)g.fillRect(0,0,WELT_N,oben);g.fillRect(0,unten,WELT_N,WELT_N-unten);
      for(let y=oben;y<unten;y+=2){const [a]=ligaKegel(y+cy);g.fillRect(0,y,mx-a,2);g.fillRect(mx+a,y,WELT_N-mx-a,2);}
      g.fillStyle=ton(d*an*.45);
      for(let y=oben;y<unten;y+=2){const [a,b]=ligaKegel(y+cy);g.fillRect(mx-a,y,a-b,2);g.fillRect(mx+b,y,a-b,2);}
    }
  }
  if(an>0){g.fillStyle=LIGAFARBE[i];g.globalAlpha=.13*an;for(let y=Math.max(0,TILE-cy);y<98-cy;y+=2){const b=ligaKegel(y+cy)[1];g.fillRect(mx-b,y,2*b,2);}g.globalAlpha=1;}
  // ---- was selbst leuchtet, bleibt hell
  const p=state.arenaPuzzle,alt=p?.alt||p;
  if(q.platte){
    const w=p?.kind==='saal'?alt.pfad||TANZPLATTEN:p?.pfad||[];
    w.forEach((f,n)=>{
      const [x,y]=f.split(',').map(Number),s=p.kind==='saal'?(p.seit===undefined?1:t-p.seit-n*.022):n===w.length-1?t-p.an:1;
      weltStempel(g,q.platte[0],x*TILE+q.platte[1]-cx,y*TILE+q.platte[2]-cy);
      if(s>=0&&s<.3){g.fillStyle='rgba(255,255,255,'+(.85*(1-s/.3)).toFixed(2)+')';g.fillRect(x*TILE-cx,y*TILE-cy,TILE,TILE);}
    });
    // Ein Goldfaden von Stern zu Stern zeigt den eigenen Weg, auf dem man zurückgehen kann.
    if(p?.kind==='tanz')for(let n=1;n<w.length;n++){
      const [a,b]=w[n-1].split(',').map(Number),[x,y]=w[n].split(',').map(Number),u=Math.min(a,x)*TILE+11-cx,v=Math.min(b,y)*TILE+11-cy;
      for(const [f,r] of [['#d85a92',3],['#ffc947',2],['#fff3b0',1]]){g.fillStyle=f;if(a!==x)g.fillRect(u+6,v-r,TILE-12,2*r-1);else g.fillRect(u-r,v+6,2*r-1,TILE-12);}
    }
  }
  if(q.faust)for(let n=0;n<(p?.kind==='bretter'?p.schlaege:0);n++)weltStempel(g,q.faust[0],(5+n)*TILE+1+q.faust[1]-cx,15*TILE+1+q.faust[2]-cy);
  if(q.schein)SCHALEN.forEach((f,n)=>{
    const [x,y]=schalenBild(n,t),[b,dx,dy]=q.schein[n];
    g.globalAlpha=.62+.18*Math.sin(z*2.3+n*1.7);weltStempel(g,b,Math.round(x*TILE)+11-34+dx-cx,Math.round(y*TILE)+13-34+dy-cy);g.globalAlpha=1;
    if(p?.kind!=='schalen'||schalenOrt(n).join()===f.siegel.join())return;       // gesuchtes Siegel
    const u=f.siegel[0]*TILE-cx,v=f.siegel[1]*TILE-cy,a=Math.round(1+1.5*Math.sin(z*4+n*3));g.fillStyle=LIGAFARBE[n];
    for(const [r,s] of [[0,0],[1,0],[0,1],[1,1]]){const ex=r?u+TILE+a-2:u-a,ey=s?v+TILE+a-2:v-a;g.fillRect(r?ex-5:ex,ey,7,2);g.fillRect(ex,s?ey-5:ey,2,7);}
  });
}
// Wo eine Schale gerade zu sehen ist: gleitend, nach einem vergeblichen Stoß ruckend oder ruhig
function schalenBild(i,t){
  const [x,y]=schalenOrt(i),p=state.arenaPuzzle,q=(p?.alt||p)?.gleitet;
  if(q?.i!==i||t>=q.seit+q.dauer)return [x,y];
  const s=Math.max(0,(t-q.seit)/q.dauer),[a,b]=q.ruck||[0,0],r=.13*Math.sin(s*Math.PI);
  return [q.von[0]+(x-q.von[0])*s+a*r,q.von[1]+(y-q.von[1])*s+b*r];
}
// Eigene kleine Leinwand je Vorhang, neu bemalt nur, wenn er sich bewegt
function ligaTafel(name,w,h,stand,malen){
  const L=welt.tafeln=welt.tafeln||{};let c=L[name];
  if(!c){c=L[name]=document.createElement('canvas');c.width=w;c.height=h;c.stand=null;}
  if(c.stand!==stand){c.stand=stand;const g=c.getContext('2d');g.clearRect(0,0,w,h);g.imageSmoothingEnabled=false;malen(g);}
  return c;
}
function ligaVorhaenge(q,M,t){
  const p=state.arenaPuzzle,alt=p?.alt||p,auf=saalOffen(),B=14*TILE,stueck=(g,[i,dx,dy],sx,w,x,y=0)=>{
    const D=WELT.bilder,n=i*5;if(w>0)g.drawImage(weltBild[WELT.blaetter[D[n+4]]],D[n]+sx-dx,D[n+1],w,D[n+3],x,y+dy,w,D[n+3]);
  };
  // die sechs Vorhänge im Saal
  const zug=alt?.zug,s=zug?sanft((t-zug.seit)/ZUGZEIT):1,weit=Math.round(sanft(auf/.5)*5*TILE);
  for(let v=0;v<6;v++){
    const y=11-v,steht=alt?.stand?alt.stand[v]:2,ort=zug&&s<1?zug.alt[v]+(steht-zug.alt[v])*s:steht,lampe=ort===2&&auf<.15;
    const c=ligaTafel('bahn'+v,B,36,[ort.toFixed(2),weit,lampe].join(),g=>{
      if(weit){                                                    // nach der Lösung gleiten beide Hälften an den Rand
        const w=6*TILE-weit;
        stueck(g,q.bahn[v%2],10*TILE-w,w,0,2);stueck(g,q.bahn[v%2],12*TILE,w,8*TILE+weit,2);
        if(w>TILE){stueck(g,q.stange,0,w,0);stueck(g,q.stange,B-w,w,B-w);}
        return;
      }
      stueck(g,q.bahn[v%2],Math.round(4*TILE+(2-ort)*2*TILE),B,0,2);stueck(g,q.stange,0,B,0);
      if(lampe)weltStempel(g,q.lampe[0],B/2-7+q.lampe[1],q.lampe[2]-1);
    });
    M.push([(y+1)*TILE-.2,c,4*TILE,(y+1)*TILE-34]);
  }
  // Seile: das gezogene senkt sich kurz, am Ende verschwinden alle nach oben
  const hoch=Math.round(sanft(auf/.35)*110);
  if(hoch<110)SEILE.forEach((q2,k)=>{const b=q.seil[k<3?0:1],tief=zug?.k===k&&t<zug.seit+.24?6:0;M.push([14*TILE-1,b[0],q2.x*TILE+1+b[1],14*TILE-79+b[2]+tief-hoch]);});
  // der große Vorhang vor Oberons Bühne
  const offen=Math.round(sanft((auf-.34)/.5)*(7*TILE-20)),w=7*TILE-offen;
  M.push([5*TILE-8,ligaTafel('tuch',B,92,''+offen,g=>{stueck(g,q.tuch[0],offen,w,0);stueck(g,q.tuch[1],0,w,7*TILE+offen);}),4*TILE,10]);
}
function ligaDinge(o,M,cx,cy,t){
  const q=o.saal,auf=saalOffen(),G=o.gaeste||[];
  if(ligaJubelt())for(let i=0;i<G.length;i+=4)M.push([G[i+3],G[i],G[i+1],G[i+2]-Math.round(4*Math.abs(Math.sin(wfx.t*8+i*.7)))]);
  if(q.band&&auf<.5){const b=q.band[weltRuhig.matches?0:Math.floor(t*6)%3];M.push([8*TILE-1,b[0],LIGA_MITTE-20+b[1],8*TILE-26+b[2]-Math.round(auf*14),0,1-auf*2]);}
  if(q.schale){
    SCHALEN.forEach((_,i)=>{
      const [x,y]=schalenBild(i,t),px=Math.round(x*TILE),u=Math.round((y+1)*TILE),b=q.schale[i],l=q.flamme[i][weltRuhig.matches?0:Math.floor(t*7+i*1.3)%3];
      weltStempel(wctx,WELT.schatten,px+3-cx,u-6-cy);
      M.push([u-1,b[0],px-3+b[1],u-24+b[2]],[u-.9,l[0],px+3+l[1],u-33+l[2]]);
    });
    if(auf<1){const weg=Math.round(auf*36);M.push([5*TILE-1,q.wand[0],LIGA_MITTE-27+q.wand[1],5*TILE-35+q.wand[2]+weg,weg]);}
  }
  if(q.bahn)ligaVorhaenge(q,M,t);
}
function ligaPfeil(x,y,d,hell){          // kleiner Pfeil nach links (-1) oder rechts (1)
  const g=wctx;
  for(const [r,f] of [[1,'#2a1733'],[0,hell?'#fff5ad':'#8f8299']]){g.fillStyle=f;for(let j=0;j<6;j++)g.fillRect(x+d*(j-3)-r,y-5+j-r,1+2*r,11-2*j+2*r);}
}
// Beim Schlag wackelt das Bild einen Augenblick
function ligaRuck(){
  const p=state.arenaPuzzle,s=wfx.t-((p?.alt||p)?.bruch?.seit??-9);
  return s<.16&&!weltRuhig.matches?[2,-2,1,-1][Math.floor(s/.04)]:0;
}
// Liegt über allem: Hinweise, Splitter und Konfetti
function ligaVorn(q,cx,cy,t){
  const g=wctx,p=state.arenaPuzzle,[dx,dy]=state.facing||[0,0],fx=state.px+dx,fy=state.py+dy,ruhig=!wfx.anim&&!dialogAktiv,z=weltRuhig.matches?0:t,wipp=Math.round(1.5*Math.sin(z*5));
  // Wer vor einem Seil steht, sieht, welche zwei Vorhänge es bewegt. Grau: Der Vorhang hängt schon am Anschlag.
  const k=p?.kind==='vorhang'&&ruhig&&!moveLock&&tileAt(fx,fy)==='z'?SEILE.findIndex(s=>s.x===fx):-1;
  if(k>=0)for(const [v,d] of SEILE[k].zug){
    const geht=p.stand[v]+d>=0&&p.stand[v]+d<=4;
    ligaPfeil((7+2*p.stand[v])*TILE-cx+d*(6+(geht?wipp:0)),(11-v)*TILE+4-cy,d,geht);
  }
  // Wer vor einem Brett steht, sieht, was ein Schlag zerbricht.
  if(p?.kind==='bretter'&&ruhig&&p.schlaege){
    g.globalAlpha=.30+.18*Math.sin(z*6);g.fillStyle='#ffffff';
    for(const f of brettReihe(fx,fy,dx,dy)){const [x,y]=f.split(',').map(Number);g.fillRect(x*TILE+1-cx,y*TILE-9-cy,TILE-2,12);}
    g.globalAlpha=1;
  }
  // Splitter fliegen auseinander
  const wurf=(x,y,s,rx,ry)=>{
    if(s<0||s>.55)return;
    if(s<.09){g.fillStyle='#fffbe8';g.fillRect(x*TILE+1-cx,y*TILE-8-cy,TILE-2,TILE+6);}
    for(let i=0;i<13;i++){
      const w=h2(x*9+i,y)*6.28,v=22+h2(y*7+i,x)*52,px=Math.round(x*TILE+11+(Math.cos(w)*v+rx*46)*s)-cx,py=Math.round(y*TILE+4+(Math.sin(w)*v*.7+ry*34)*s-60*s+190*s*s)-cy,l=3+i%4*2;
      g.fillStyle='#5a3420';g.fillRect(px-1,py-1,l+2,5);g.fillStyle=['#ffe8b4','#efc684','#c9924f'][i%3];g.fillRect(px,py,l,3);
    }
  };
  if(q.brett){
    const b=(p?.alt||p)?.bruch;
    if(b)b.felder.forEach((f,i)=>{const [x,y]=f.split(',').map(Number);wurf(x,y,t-b.seit-i*.04,b.dx,b.dy);});
    if(p?.kind==='saal'&&p.seit!==undefined&&t<p.seit+2)LIGA_KARTEN[1].forEach((r,y)=>[...r].forEach((c,x)=>{
      if(c==='b'&&!p.alt.kaputt?.includes(x+','+y))wurf(x,y,t-p.seit-.05*(Math.abs(x-p.von[0])+Math.abs(y-p.von[1])),0,0);
    }));
  }
  if(welt.gong!==undefined&&t-welt.gong<1.1&&(state.etage===1||state.etage===2)){   // der Gong klingt in Ringen aus
    const s=t-welt.gong;g.strokeStyle='rgba(255,224,130,'+(1-s/1.1).toFixed(2)+')';g.lineWidth=2;
    for(const r of [0,.28]){const q3=(s-r)*46;if(q3>0){g.beginPath();g.ellipse(14*TILE+11-cx,15*TILE+2-cy,8+q3,(8+q3)*.7,0,0,6.3);g.stroke();}}
  }
  if(ligaJubelt()&&!weltRuhig.matches){
    const s=wfx.t-welt.jubel,F=[LIGAFARBE[state.etage||0],'#ffffff','#ffd35a',LIGAFARBE[((state.etage||0)+2)%5]];g.globalAlpha=Math.min(1,(3.4-s)*1.6);
    for(let i=0;i<120;i++){
      const y=-20-h2(i,5)*210+s*(80+h2(i,9)*80);
      if(y<0||y>WELT_N)continue;
      g.fillStyle=F[i%4];g.fillRect(Math.round(h2(i,7)*WELT_N+Math.sin(s*3+i)*9),Math.round(y),Math.sin(s*9+i)>0?5:2,i%3?4:3);
    }
    g.globalAlpha=1;
  }
  // Wohin als Nächstes: zum Meister oder die Treppe hinauf
  if(saalOffen()<1||dialogAktiv)return;
  const hin=hallenZiel();
  if(hin)zielMarke(cx,cy,z);
  else if((state.etage||0)<4&&state.py>2){
    const x=LIGA_MITTE-cx,y=2*TILE+6-cy+wipp;g.fillStyle='#492d40';
    for(let j=0;j<6;j++)g.fillRect(x-1-j,y+j,2+2*j,4);
    for(let j=0;j<6;j++){g.fillStyle=j<3?'#fff5ad':'#ffbf43';g.fillRect(x-j,y+j+1,Math.max(1,2*j),1);}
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
  return ({stadt:'stadt',route:'route',arena:'halle'})[state.loc]+state.area+(inLeague()&&state.etage?'_'+state.etage:'');
}
// Prüfsumme der Karte. Nur wenn sie noch dieselbe ist wie beim Zeichnen, stimmen Bild und Wände überein.
function weltPruef(rows){
  let h=2166136261;
  for(const r of rows)for(let i=0;i<r.length;i++)h=Math.imul(h^r.charCodeAt(i),16777619);
  return h>>>0;
}
// Der Ringweg teilt die Vegetation mit der jeweiligen Route. Der Boden entsteht über die gesamte Karte.
// Das Ergebnis wird nur beim ersten Aufruf eines Orts erstellt, wie ein geladenes Bodenbild.
for(const [id,d] of Object.entries(RING)){
  const rows=SIDE_AREAS[id].rows;
  WELT.orte[id]={h:rows.length,k:weltPruef(rows),dinge:[],luft:WELT.orte['route'+d.landschaft]?.luft};
}
function ringGrund(z,a,rows){
 const [schatten,mittel,hell,licht,dunkel]=[
  null,['#497953','#5e9365','#6a9f6c','#81b075','#345f48'],
  ['#73ab90','#8dc5a5','#9ed2b0','#b3ddb8','#588772'],
  ['#be9f5d','#dfc77b','#e9d389','#f6e8ac','#a27e44'],
  ['#705e69','#8b7a7e','#9c8b8c','#b3a19b','#544553']
 ][a];
 const w=z.canvas.width,h=z.canvas.height;
 const r=(farbe,x,y,b=1,t=1)=>{z.fillStyle=farbe;z.fillRect(x,y,b,t)};
 const zufall=(i,j)=>h2(i+103*a,j+83);
 r(mittel,0,0,w,h);
 // Unregelmäßige, überlappende Lichtflecken. Alle Koordinaten beziehen sich auf die ganze Karte.
 for(let i=0;i<145;i++){
   const x=Math.floor(zufall(i,1)*w),y=Math.floor(zufall(i,2)*h);
   const rx=9+Math.floor(zufall(i,3)*28),ry=5+Math.floor(zufall(i,4)*14);
   const c=i%6?hell:mittel;
   for(let dy=-ry;dy<=ry;dy+=2){
     const halb=Math.floor(rx*Math.sqrt(1-(dy/ry)**2));
     const l=Math.floor(4*zufall(i,dy+24)),b=Math.floor(4*zufall(i,dy+62));
     r(c,x-halb-l,y+dy,halb*2+l+b+1,2);
   }
 }
 // Wildgras erhält einen leicht ausgefransten, durchgehenden Untergrund.
 rows.forEach((row,j)=>[...row].forEach((t,i)=>{
   if(t!==',')return;
   const x=i*TILE,y=j*TILE;
   r(schatten,x,y,TILE,TILE);
   for(let k=0;k<TILE;k+=2){
     const d=1+Math.floor(zufall(x+k,y)*3);
     r(schatten,x+k,y-d,2,TILE+2*d);r(schatten,x-d,y+k,TILE+2*d,2);
   }
 }));
 // Gemeinsame Körnung ohne Wiederholung an der Feldgrenze.
 for(let i=0;i<Math.floor(w*h/48);i++){
   const x=Math.floor(zufall(i,90)*w),y=Math.floor(zufall(i,91)*h);
   const gras=rows[Math.floor(y/TILE)]?.[Math.floor(x/TILE)]===',';
   const c=gras?(i%3?dunkel:mittel):(i%5===0?licht:i%3===0?mittel:hell);
   r(c,x,y,1+i%4,i%4===0?2:1);
   if(i%11===0){
     if(a===4){r(schatten,x,y,4,2);r(hell,x,y-1,3);r(licht,x+1,y-1)}
     else{r(schatten,x,y,3);r(schatten,x-1,y-1,1,1);r(mittel,x+1,y-1);r(licht,x+2,y-2,1,2)}
   }
 }
}
function ringSpuren(g,id){
  g.imageSmoothingEnabled=false;
  const px=(c,x,y,w=1,h=1)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)};
  const zufall=(x,y)=>(Math.imul(Math.imul(x+279,7369)^Math.imul(y+85,719),11230039)>>>0)/4294967296;
  if(id==='quellhain'||id==='windbruch')for(const [art,x,y,n] of RINGTIERE[id]){
    g.fillStyle='#1928324a';g.beginPath();g.ellipse(x,y-2,n*.42,art==='hecke'?5:4,0,0,Math.PI*2);g.fill();
  }
  if(id==='muschelgrund'){
    const x=229,y=194;
    for(const dy of [0,4]){px('#87e6d6',x-24+dy,y+dy,41,1);px('#daf6de',x-16,y+dy+1,15)}
    for(let i=0;i<9;i++){
      const w=19-Math.floor(Math.abs(4-i)*1.6);
      px(i<4?'#634024':'#4b3027',x-w,y-9+i,w*2,1);
      for(let j=0;j<4;j++)px((i+j)%3?'#b7833b':'#f8da85',x-w+2+Math.floor(zufall(i,j)*18),y-9+i,5,1);
    }
  }
  if(id==='glutgrat'){
    // Zusammenhängende Lavabucht, auf dem Originalplan neun L-Felder.
    const wasser=(x,y)=>(x>=308&&x<352&&y>=132&&y<220)||(x>=352&&x<374&&y>=132&&y<154);
    for(let y=132;y<220;y++)for(let x=308;x<374;x++){
      if(!wasser(x,y))continue;
      let d=1;
      while(d<12&&wasser(x-d,y)&&wasser(x+d,y)&&wasser(x,y-d)&&wasser(x,y+d))d++;
      const h=zufall(x>>2,y>>2),n=zufall(x>>2,y);
      const farbe=d<2?'#492f3c':d<(4+h*2)?(h>.4?'#866052':'#634348'):
       d<7+h*2?(n>.3?'#efc581':'#ffedb9'):d<10+h*2?'#9aeac7':
       n<.11?'#8ce3c6':y<176?'#25959b':'#2b8a9b';
      px(farbe,x,y);
    }
    for(const [x,y] of [[325,153],[337,163],[330,195],[319,180],[340,206]]){
      px('#bbf3d9',x-4,y,8);px('#e3f7de',x+4,y-2,4);
    }
    for(const [x,y] of [[321,155],[340,161],[335,200]]){
      for(let i=0;i<17;i++)px(i<10?'#ffffefd2':'#fffcf599',x+Math.sin(i*.48)*2,y-i,2,1);
    }
  }
}
// Dornhecke im Windbruch: runde Blattballen mit dunkler Kontur, Licht von links oben, Ranken mit Dornen, Disteln
function ringHecke(){
  if(weltKlein.hecke)return weltKlein.hecke;
  const n=62,c=document.createElement('canvas');c.width=c.height=n;
  const g=c.getContext('2d'),px=(f,x,y,w=1,h=1)=>{g.fillStyle=f;g.fillRect(x,y,w,h);};
  const ballen=[[31,52,28,9],[11,46,10,12],[51,46,10,12],[21,35,13,13],[41,34,13,14],[31,44,13,11]],grün=['#39452b','#50632f','#6f8438','#98a94b'];
  // Der Rand ist ausgefranst wie Laub
  const wo=(x,y)=>{let t=-1;ballen.forEach(([a,b,r,s],i)=>{if(((x-a)/r)**2+((y-b)/s)**2<=.94+h2((x>>1)+i*9,(y>>1)+5)*.2)t=i;});return y>60?-1:t;};
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    const i=wo(x,y);
    if(i<0){if([[1,0],[-1,0],[0,1],[0,-1]].some(([u,v])=>wo(x+u,y+v)>=0))px('#2b2433',x,y);continue;}
    const [a,b,r,s]=ballen[i],licht=(a-x)/r*.4+(b-y)/s*.8+(h2((x>>1)+7*i,(y>>1)+31)-.5)*.5;
    px(grün[licht>.66?3:licht>.2?2:licht>-.36?1:0],x,y);
  }
  // Einzelne Blätter: helle Spitze, dunkler Ansatz
  for(let k=0;k<95;k++){
    const x=3+Math.floor(h2(k,71)*55),y=20+Math.floor(h2(k,97)*38),i=wo(x,y);if(i<0||wo(x+2,y+1)<0||wo(x-1,y)<0)continue;
    const hell=(ballen[i][1]-y)/ballen[i][3]>-.1;px(grün[hell?3:2],x,y,2,1);px(grün[hell?2:1],x-1,y+1,2,1);px(grün[0],x+1,y+1,2,1);
  }
  // Ranken laufen im Bogen über die Ballen, alle sieben Schritte sitzt ein Dorn
  for(const [x0,y0,x1,y1,hoch] of [[4,54,33,33,17],[58,54,31,27,13],[13,59,50,52,13]])for(let t=0;t<=44;t++){
    const q=t/44,x=Math.round(x0+(x1-x0)*q),y=Math.round(y0+(y1-y0)*q-Math.sin(q*Math.PI)*hoch);
    if(wo(x,y+2)<0)continue;
    px('#4a2f28',x,y,2,2);px('#a8774a',x,y);
    if(t%7===3){px('#4a2f28',x-1,y-1,3,1);px('#e8c98d',x,y-2);px('#fff3cf',x,y-3);}
  }
  for(const [x,y] of [[10,37],[23,23],[46,21],[55,41],[31,37]]){
    px('#2b2433',x-3,y-2,7,3);px('#2b2433',x-2,y-3,5,6);px('#8a3a78',x-2,y-1,5,2);px('#8a3a78',x-1,y+1,3,1);px('#c566b2',x-2,y-2,5,1);px('#c566b2',x-1,y-1,1,1);px('#f0b3e2',x-1,y-3);px('#f0b3e2',x+1,y-3);px('#f0b3e2',x-2,y-2);px('#f0b3e2',x,y-2);px('#6f8438',x,y+2,1,1);
  }
  return weltKlein.hecke=c;
}
// Tiere am Ringweg: Bild, Fußpunkt und Größe. Sie stehen fest wie Leute, man läuft um sie herum.
// Die Hecke endet links vom Wegfeld 11,14. Wanderdorn hält sie vom Pfad fern.
const RINGTIERE={
  quellhain:[['hainochse',266,206,40],['mooskalb',242,212,26],['hainochse',144,482,40],['mooskalb',166,484,26]],
  windbruch:[['hecke',211,330,62],['wanderdorn',220,330,38]],
  muschelgrund:[['teichkantor',233,186,34],['schilfschnabel',201,202,18]],
  glutgrat:[['quellmolch',332,189,33],['brandmolch',321,212,18]]
};
function ringTierAuf(x,y){
  return state.loc==='side'&&!!RINGTIERE[state.sideId]?.some(([,a,b])=>Math.floor(a/TILE)===x&&Math.floor((b-1)/TILE)===y);
}
function ringTiere(id,M,hx,hy){
  for(const [art,x,y,n] of RINGTIERE[id]){
    const bild=art==='hecke'?ringHecke():weltKryptid(art,n);
    if(!bild)continue;
    // Nur wer dahinter steht, scheint durch. Von vorn und von der Seite bleibt das Tier deckend.
    const quer=Math.abs(x-hx-TILE/2),tief=y-hy-TILE;
    const frei=tief<1?1:Math.max((quer-n*.35)/10,(tief-n*.62)/8);
    M.push([y-(art==='hecke'?.8:.6),bild,x-Math.floor(n/2),y-n,0,Math.min(1,Math.max(.45,frei))]);
  }
}
function ringBoden(id,o){
  const a=RING[id].landschaft,quelle='route'+a;
  const D=WELT.orte[quelle].dinge,B=WELT.bilder,baum=[],gras=[];
  for(let i=0;i<D.length;i+=4){
    const b=D[i],w=B[b*5+2],h=B[b*5+3],x=Math.floor((D[i+1]+w/2)/TILE),y=Math.round(D[i+3]/TILE)-1;
    const t=ROUTES[a].rows[y]?.[x];
    if(t==='T'&&h>=27&&w>=24&&!baum.includes(b))baum.push(b);
    if(t===','&&h>=10&&h<=15&&w>=18&&!gras.includes(b))gras.push(b);
  }
  const boden=document.createElement('canvas'),rows=SIDE_AREAS[id].rows;
  boden.width=WELT_B;boden.height=rows.length*TILE;
  const z=boden.getContext('2d');z.imageSmoothingEnabled=false;
  const wasser=a===4?['#512d43','#aa4534','#ff8636','#ffd54d','#f55321']:['#736b66','#e5c785','#fff4bd','#5ecdbb','#227ba3'];
  const weg=[null,['#785740','#a97d50','#c59b6a'],['#be9964','#e6c594','#ffebbd'],['#ae754f','#d69257','#ecc483'],['#825548','#b68060','#d7ae88']][a];
  const farbe=(c,x,y,w=1,h=1)=>{z.fillStyle=c;z.fillRect(x,y,w,h);};
  const feld=(x,y)=>rows[y]?.[x];
  const stempel=(pool,x,y,r,tief)=>{
    const b=pool[Math.floor(r*pool.length)];
    if(b==null)return;
    const mitte=x+Math.round((TILE-B[b*5+2])/2),ende=y+TILE;
    o.dinge.push(b,mitte,ende-B[b*5+3]+tief,ende);
  };
  ringGrund(z,a,rows);
  rows.forEach((row,j)=>[...row].forEach((t,i)=>{
    const x=i*TILE,y=j*TILE,r=h2(i+41*a,j+83),r2=h2(i+89,j+a*53);
    if(t==='T'){
      if(id==='windbruch'&&j===14&&(i===9||i===10))return;
      z.fillStyle='#1928324a';z.beginPath();z.ellipse(x+11,y+17,12,5,0,0,Math.PI*2);z.fill();
      stempel(baum,x,y,r,Math.floor(r2*4)-2);
    }else if(t===','){
      stempel(gras,x,y-9,r2,0);stempel(gras,x,y,r,0);
    }else if(t==='M'||(t==='.'&&r<.12)){
      for(let n=0;n<10;n++){
        const xx=x+2+Math.floor(h2(i*31+n,j)*16),yy=y+5+Math.floor(h2(j*17+n,i)*16);
        farbe('#33324170',xx,yy,3,2);
        farbe(a===4?'#f68e48':a===2?'#ff8c74':a===1?'#ffe475':'#fffbdd',xx,yy-1,2,2);
        farbe('#fff6b8',xx+1,yy-1);
      }
    }else if(t==='W'||t==='L'||t==='P'){
      const nass=t!=='P',reihe=nass?wasser:weg;
      const verbunden=(u,v)=>[t,'K'].includes(feld(u,v));
      const rand=[!verbunden(i-1,j),!verbunden(i+1,j),!verbunden(i,j-1),!verbunden(i,j+1)];
      farbe(reihe[reihe.length-1],x,y,22,22);
      for(let k=0;k<24;k++){
        const sx=Math.floor(h2(k+91+i,j)*18),sy=Math.floor(h2(k+j,i+8)*21);
        const c=nass?(a===4?'#ffce5464':'#9de9ed65'):(k%2?'#28141e20':'#fff7c337');
        farbe(c,x+sx,y+sy,1+k%5,1+(nass?0:k%3));
      }
      for(let f=0;f<4;f++)if(rand[f]){
        const breite=nass?4:2;
        for(let l=0;l<22;l++){
          const n=Math.floor(h2(Math.floor(l/3)+x,y+f)*3),d=breite+n;
          for(let k=d;k>=0;k--){
            const c=reihe[Math.max(0,Math.min(breite-1,k-(n>>1)))];
            farbe(c,x+(f<2?(f?21-k:k):l),y+(f<2?l:(f===2?k:21-k)));
          }
        }
      }
    }else if(t==='K'){
      z.save();z.translate(x+11,y+11);
      if(feld(i-1,j)==='K'||feld(i+1,j)==='K'||(feld(i,j-1)!=='K'&&feld(i,j+1)!=='K'&&['P','M'].includes(feld(i-1,j))))z.rotate(Math.PI/2);
      farbe('#452f37',-11,-11,22,22);
      for(let k=-10;k<11;k+=4){farbe('#986344',-9,k,18,3);farbe('#d39e62',-9,k,18);farbe('#734537',-4,k+2,11);}
      for(const q of [-10,8]){farbe('#4d3834',q,-11,2,22);farbe('#c58d53',q,-11,1,22);farbe('#ffdb90',q,0,2,2);}
      z.restore();
    }
  }));
  ringSpuren(z,id);
  weltBild['boden_'+id]=boden;
}
// Goldene Wegzeichen und farbige Schreine sind begehbar, auch im Kachelersatz.
function ringZeichen(id,cx,cy,t){
  const wege=WEGNETZ[id];if(!wege)return;
  const g=wctx;
  for(const q of wege){
    const x=q.x*TILE+11-cx,y=q.y*TILE+11-cy;
    const hier=state.px===q.x&&state.py===q.y;
    const fertig=q.stein&&ringSpur(q.stein);
    const dunkel='#3b2937',gold=fertig?'#abacaf':'#ffc947',hell=fertig?'#f4f4f4':'#fff5b4';
    const farbe=fertig?'#676571':q.stein?(id==='glutgrat'?'#ff6431':id==='quellhain'?'#6bcc6f':'#41d9de'):'#245361';
    const r=(c,u,v,w,h)=>{g.fillStyle=c;g.fillRect(x+u,y+v,w,h);};
    r('#27142766',-10,6,20,4);r(dunkel,-10,-6,20,13);r(dunkel,-7,-9,14,18);
    r(gold,-9,-5,18,11);r(gold,-6,-8,12,16);r(hell,-6,-8,12,2);
    r(dunkel,-7,-4,14,9);r(dunkel,-5,-6,10,13);
    r(farbe,-6,-3,12,7);r(farbe,-4,-5,8,11);
    if(q.stein){
      for(let u=-3;u<=3;u++)r(hell,u,Math.abs(u)-4,1,9-2*Math.abs(u));
      r(farbe,-1,-1,3,4);
      for(const u of [-12,9]){r(dunkel,u,-9,4,16);r(gold,u+1,-8,2,13);r(hell,u,-9,4,2);}
    }else{
      r(gold,-4,-1,8,3);
      for(let k=0;k<5;k++)r(hell,4-k,-k,2,k*2+1);
    }
    const bob=Math.round(Math.sin(t*3+q.x)*1.6);
    if(!fertig){
      r(dunkel,-4,-17+bob,9,3);r(dunkel,-2,-14+bob,5,2);r(hell,-3,-16+bob,7,1);
      r(gold,-2,-15+bob,5,1);r(gold,-1,-14+bob,3,1);
    }
    if(hier)for(const d of [-1,1]){r(dunkel,d*12-1,-3,3,7);r(hell,d*12,-2,1,5);}
  }
}

function weltKarteStimmt(id,o){
  if(weltPasst[id]===undefined){
    const rows=inLeague()?LIGA_KARTEN[state.etage||0]:state.loc==='arena'?ARENA_DEFS[state.area].rows:locRows();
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
  if(RING[id]){
    const a=RING[id].landschaft;
    return ['blatt','blatt_'+a];
  }
  const o=WELT.orte[id];
  return ['blatt','blatt_'+area,'boden_'+id].concat(o.dunkel?['licht_'+id,'licht_held']:[],o.nebel?['nebel_'+id,'nebel']:[]);
}
// Alles aus diesem Gebiet und der Anfang des nächsten, damit beim Betreten nichts mehr lädt
function weltVorladen(area){
  // Beim Betreten eines Saals lädt schon das Bild des nächsten.
  if(area===7&&(inLeague()||istHallenprobe))for(const n of [state.etage||0,(state.etage||0)+1])if(n<5)weltNamen('halle7'+(n?'_'+n:''),7).forEach(weltLade);
  if(istHallenprobe){weltNamen('halle'+area,area).forEach(weltLade);return;}
  const L=[];
  for(const a of [area,area+1]){
    if(a>7)continue;
    if(a===0)L.push(['lichthausen',0],['proroute',0]);
    L.push(['stadt'+a,a],['route'+a,a]);
    if(a!==area)continue;
    L.push(['halle'+a,a]);
    for(const id in SIDE_AREAS)if(SIDE_AREAS[id].parentArea===a&&(!RING[id]||weltOrt()===id))L.push([id,a]);
  }
  for(const [id,a] of L)if(WELT.orte[id])weltNamen(id,a).forEach(weltLade);
  for(const q of ['gebiet'+(ringOrt()?.landschaft||area),kampfOrt()])if(WELT_KAMPF.includes(q)){weltLade('kampf_'+q);weltLade('kampf_'+q+'_2');}
}

// ---- Bedingte Dinge: Schranken, Funde, Spiegel ----
function weltGeloest(){return state.loc==='arena'&&arenaBossDone();}
function weltNordZu(){
  if(state.loc==='protown')return !state.team.length;
  return state.loc==='route'&&!!ringTor(state.area);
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
const BUEHNE_HOCH=6;                     // so viele Punkte weiter hinten steht ein Meister auf seiner Bühne, damit die Figur ihn nicht verdeckt
function weltLeute(){
  const L=[],B=WELT.leute[ringOrt()?.landschaft??state.area]||{},n=state.npcGifts||[];
  const dazu=(name,p,pal,zeichen,weg,vorlage=name)=>{if(p&&!WELT.dinglich.includes(name))L.push({n:name,x:p[0],y:p[1],b:B[vorlage],pal,z:zeichen,weg});};
  const nebel=state.loc==='arena'&&state.arenaPuzzle?.kind==='fog'&&!arenaBossDone();
  hierTrainers().forEach(t=>{
    // Die gerasterte Nebelkante darf weder Köpfe noch Schatten verraten.
    if(nebel&&!state.arenaPuzzle.seen.has(t.pos.join(',')))return;
    if(inLeague()&&!raetselFrei(3)&&t.order===3)return;         // Oberon steht noch hinter dem Vorhang
    const besiegt=isDone(t.key),z=[],weg=besiegt&&!inLeague();   // die Meister sehen sich den Rest an und bleiben in Farbe
    if(!besiegt&&!(inLeague()&&t.order===3&&saalOffen()<.75)){if(t.kind==='rival')z.push('rivale');else if(t.kind!=='normal')z.push('krone');if(t.dbl)z.push('doppel');}
    dazu(t.name,t.thron?[t.pos[0]+.5,t.pos[1]-BUEHNE_HOCH/TILE]:t.pos,t.pal,z,weg);
  });
  const npc=state.loc==='protown'?PROLOGUE_NPCS:state.loc==='stadt'?NPC_DATA[state.area]:state.loc==='side'?SIDE_AREAS[state.sideId].npcs:state.loc==='route'?ROUTE_NPCS[state.area]:null;
  (npc||[]).forEach((np,i)=>{
    if(np.kind==='stone'||np.kind==='shelf'||np.bondStarter&&np.bondStarter===state.starter)return;
    dazu(np.n,state.loc==='stadt'?CITY_DEFS[state.area].npcs[i]:np.pos,NPC_PALS[i%NPC_PALS.length],np.gift&&n.indexOf(state.area+'-'+i)<0?['geschenk']:np.duo?['doppel']:[],false,np.vorlage);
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
  if(RING[id]&&!weltBild['boden_'+id])ringBoden(id,o);
  const S=[],D=o.dinge,h=o.h*TILE;
  for(let i=0;i<D.length;i+=4)S.push([D[i],D[i+1],D[i+2],D[i+3],-1,0]);
  for(const q of o.wenn||[])if(weltWahr(q[0]))S.push([q[1],q[2],q[3],q[4],-1,0]);
  const alt=[];
  welt.leute.forEach((p,i)=>{
    if(!p.b){alt.push(p);return;}
    const b=p.b[p.r]||p.b.v;const fuss=Math.round((p.y+1)*TILE);S.push([b[0],p.x*TILE+b[1],fuss+b[2],fuss-.5,(i*3+p.x)%4,p.weg?1:0]);
  });
  if(o.saal)S.push(...ligaFest(o));
  S.sort((a,b)=>a[3]-b[3]);welt.steht=S;
  for(let f=0;f<4;f++){
    let k=welt.phasen[f];
    if(!k)k=welt.phasen[f]=document.createElement('canvas');
    if(k.width!==WELT_B||k.height!==h){k.width=WELT_B;k.height=h;}
    const z=k.getContext('2d');z.imageSmoothingEnabled=false;z.drawImage(weltBild['boden_'+id],0,0);
    for(const p of welt.leute)if(p.b)weltStempel(z,WELT.schatten,p.x*TILE+3,Math.round((p.y+1)*TILE)-6);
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
  const key=id+'|'+L.map(p=>p.n+p.x+','+p.y+(p.weg?'-':'')+(p.r||'')).join(';')+'|'+(o.wenn||[]).map(q=>weltWahr(q[0])?1:0).join('')+(o.saal?ligaMerkmal():'');
  welt.leute=L;
  if(welt.key!==key){welt.key=key;weltBaue(id,o);}
  const g=wctx,t=wfx.t,phase=weltRuhig.matches?0:Math.floor(t/.85)%4,ganz=welt.phasen[phase],steht=welt.steht;
  const klemm=(v,m)=>Math.max(0,Math.min(m,v)),hx=Math.round(ppx*TILE),hy=Math.round(ppy*TILE);
  const schau=(id==='halle2'||id==='halle5')&&state.arenaPuzzle?.ueberblick>t;
  // Die Säle der Liga messen samt Rängen 16 mal 16 Felder. Auf schmalen iPhones schiebt sich das Bild nur um die fehlenden Punkte.
  const normalX=o.saal?3*TILE+klemm(hx-(WELT_N-TILE)/2-3*TILE,16*TILE-WELT_N):klemm(hx-(WELT_N-TILE)/2,ganz.width-WELT_N);
  const normalY=o.saal?TILE+klemm(hy-(WELT_N-TILE)/2-TILE,16*TILE-WELT_N):id==='halle5'?Math.round((ganz.height-WELT_N)/2):klemm(hy-(WELT_N-TILE)/2,ganz.height-WELT_N);
  const cx=schau?0:normalX+(o.saal?ligaRuck():0),cy=schau?Math.floor((ganz.height-WELT_B)/2):normalY;
  if(id==='halle2'&&state.arenaPuzzle)state.arenaPuzzle.kamera=[normalX,normalY,WELT_N];
  if(schau){
    g.save();g.fillStyle='#24203a';g.fillRect(0,0,WELT_N,WELT_N);
    g.scale(WELT_N/WELT_B,WELT_N/WELT_B);
  }
  const ausschnitt=schau?WELT_B:WELT_N;
  const mal=(i,x,y,weg,tief,blass)=>weltStempel(g,i,x,y,weg,tief,blass),alles=()=>{for(const q of steht)mal(q[0],q[1]-cx,q[2]-cy,0,weltAtmet(q,phase),q[5]);};
  g.imageSmoothingEnabled=false;
  g.drawImage(ganz,-cx,-cy);
  if(o.wellen)weltWellen(o.wellen,cx,cy);
  const geloest=weltGeloest(),raetsel=state.loc==='arena'&&!geloest?state.arenaPuzzle:null,rows=locRows();
  const zeit=weltRuhig.matches?0:t;
  ringZeichen(id,cx,cy,zeit);
  if(id==='halle2')wasserMalen(raetsel,cx,cy,zeit,schau);
  if(id==='halle5')irrlichter(state.arenaPuzzle,cx,cy,zeit);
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
  if(o.saal){if(ligaBoden(o.saal,cx,cy))alles();ligaLicht(o.saal,cx,cy,t);}
  // ---- alles Bewegte: Fußpunkt, Bild oder Fläche, Ort, unten weglassen, Deckkraft
  const M=[],anim=wfx.anim,k=anim?Math.min(1,anim.k):1;
  if(RING[id])ringTiere(id,M,hx,hy);
  if(o.saal)ligaDinge(o,M,cx,cy,t);
  if(anim!==welt.letzteAnim){if(anim)welt.schritt^=1;welt.letzteAnim=anim;}
  if(o.anim)for(const a of o.anim){const q=a.b[Math.floor(t*a.t)%a.b.length];M.push([a.u,q[0],a.x+q[1],a.y+q[2]]);}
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
  const held=WELT.held[state.figur==='maedchen'?'m':'j'][r][anim&&!rutscht&&k<.62?1+welt.schritt:0],fuss=hy+TILE,ein=o.saal&&f[1]?2:0;   // von vorn und hinten ist die Figur zwei Punkte zu weit links gezeichnet
  if(id==='halle2')deckRaeder(raetsel,M);
  if(id==='halle5'&&spiegelSichtbar())spiegelFigur(state.arenaPuzzle,M,r,anim,k);
  if(!hoch)mal(WELT.schatten,hx+3-cx,fuss-6-cy);
  M.push([fuss-(hoch?-3:.4),held[0],hx-3+ein+held[1],fuss-31+held[2],hoch?5:0]);
  if(hoch)WELT.gras[RING[id]?.landschaft||state.area].forEach((b,i)=>M.push([fuss+4+i*.01,b[0],hx+b[1],fuss+b[2]]));
  M.sort((a,b)=>a[0]-b[0]);
  const B=WELT.bilder;
  for(const [u,i,x,y,weg=0,deck=1] of M){                     // Bewegtes zeichnen und darüber noch einmal, was weiter vorn steht
    const eigen=typeof i!=='number',w=eigen?i.width:B[i*5+2],h=eigen?i.height:B[i*5+3]-weg;
    if(x+w<cx||x>cx+ausschnitt||y+h<cy||y>cy+ausschnitt)continue;
    if(deck<1)g.globalAlpha=deck;
    if(eigen)g.drawImage(i,x-cx,y-cy);else mal(i,x-cx,y-cy,weg);
    g.globalAlpha=1;
    if(o.saal&&welt.ton){                                     // im Halbdunkel der Liga bleibt dunkel, was davor steht
      const z=weltHilfe;let da=false;
      for(const q of steht){
        if(q[3]<=u||q[1]>=x+w||q[1]+B[q[0]*5+2]<=x||q[2]>=y+h+1||q[2]+B[q[0]*5+3]<=y)continue;
        if(!da){da=true;z.globalCompositeOperation='source-over';z.clearRect(0,0,w,h);}
        weltStempel(z,q[0],q[1]-x,q[2]-y,0,weltAtmet(q,phase),q[5]);
      }
      if(da){z.globalCompositeOperation='source-atop';z.fillStyle=welt.ton;z.fillRect(0,0,w,h);g.drawImage(z.canvas,0,0,w,h,x-cx,y-cy,w,h);}
      continue;
    }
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
    const h=p.b?p.b.h:26,n=p.z.length,x=p.x*TILE-cx,z=x<0||x>WELT_N-TILE?x+5-(n-1)*7:Math.max(2,Math.min(WELT_N-14*n,x+5-(n-1)*7));   // am Bildrand nicht abschneiden
    p.z.forEach((a,i)=>mal(WELT.zeichen[a],z+i*14,Math.round((p.y+1)*TILE)-h-11-cy+(Math.sin(t*3+p.x)>0?1:0)));
  }
  if(raetsel?.kind==='spiegel'||raetsel?.kind==='schleuse')zielMarke(cx,cy,zeit);
  if(o.saal)ligaVorn(o.saal,cx,cy,t);
  if(schau)g.restore();
  else if(id==='halle2')randHinweise(raetsel,cx,cy);
  if(!schau&&id==='halle5'&&cy+WELT_N<366){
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
const WELT_KAMPF=["gebiet0", "gebiet1", "gebiet2", "gebiet3", "gebiet4", "gebiet5", "gebiet6", "gebiet7", "halle0", "halle1", "halle2", "halle3", "halle4", "halle5", "halle6", "halle7", "meisterstadt_archiv", "mooshain_hoehle", "pfad_der_krone"];
const kampfOrt=()=>inLeague()?'halle7':weltOrt();        // im Liga-Turm haben alle Säle denselben
function kampfBild(doppel){
  const ort=kampfOrt();
  return 'kampf_'+(WELT_KAMPF.includes(ort)?ort:'gebiet'+(ringOrt()?.landschaft||state.area))+(doppel?'_2':'');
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
