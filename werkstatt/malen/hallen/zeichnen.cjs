// Optionales Neuzeichnen der zwei PNG-Vorlagen. Aus dem Ordner hallen starten.
// Benötigt @napi-rs/canvas und die ursprünglichen Planken und Texturen aus welt/1.
// Alternativ den Ordner der ursprünglichen Böden als Argument übergeben.
const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('node:fs');
const {halle5:rows,falschBild}=require('./karten.json'),m={rows,falschBild};
const root=(process.argv[2]||__dirname+'/../../../welt/1')+'/';
let seed=1512;
const zufall=n=>((seed=Math.imul(seed,1664525)+1013904223>>>0)>>>8)%n;
const farben=[['622838','c94954','ff9984'],['8b5731','e9a43c','ffdf84'],['275b46','4fa767','9ded85'],['672b5b','c85cae','fe9fcf'],['4c475d','ddd7ca','fffcec'],['303667','526cc2','a8d7ff']];
function pinsel(C){
 const g=C.getContext('2d');g.imageSmoothingEnabled=false;
 const b=(x,y,w,h,c)=>{g.fillStyle='#'+c;g.fillRect(x,y,w,h)};
 const o=(x,y,r,c)=>{
   for(let j=-r;j<=r;j++){const h=Math.round(Math.sqrt(r*r-j*j));b(x-h,y+j,2*h+1,1,c)}
 };
 function muster(x,y,rows,c,n=1){
  rows.split('/').forEach((z,r)=>[...z].forEach((v,a)=>{if(v!=='.')b(x+n*a,y+n*r,n,n,c)}));
 }
 function rahmen(x,y,w,h,...cols){
  for(const [i,c] of cols.entries()){b(x+i,y+i,w-2*i,h-2*i,c)}
 }
 return {g,b,o,muster,rahmen};
}
async function deck(){
 const C=createCanvas(484,396),{g,b,o,muster,rahmen}=pinsel(C),boden=await loadImage(root+'boden_halle2.png');
 const blatt=await loadImage(root+'blatt_2.png');
 g.drawImage(boden,0,0);
 // Verlängerte Planken anstelle der beiden früheren Gezeitenrinnen
 for(let x=22;x<462;x+=55){
   for(let j=0;j<3;j++)g.drawImage(boden,77,39,55,64,x,85+64*j,55,64);
 }
 for(let x=0;x<484;x+=462)g.drawImage(boden,x,220,22,128,x,122,22,128);
 g.drawImage(boden,186,246,112,107,186,256,112,107);
 g.drawImage(boden,192,365,100,31,192,365,100,31);
 // Schatten, Messingkante und das Podest des Kapitäns
 g.drawImage(boden,77,46,24,83,159,23,24,83);g.drawImage(boden,77,46,25,83,302,23,25,83);
 rahmen(181,27,122,79,'5a3b32','e7bb72','f0ca7a','284965','6491b8','386ca2');
 for(const x of [201,271])muster(x,62,'#..#..#/#.###.#/#######/.#####./......./.#####.', 'ebcb6c',2);
 // Zwischenwände der Decks
 function wand(x,y,w,h,sockel=false){
   b(x-2,y+2,w+4,h+1,'59372aaa');
   b(x,y,w,h,'34212b');b(x+1,y+1,w-2,h-2,'452b2a');b(x+2,y+2,w-4,h-4,'603c2c');
   for(let i=2;i<w-3;i+=14){
     b(x+i,y+2,1,h-4,'43292a');b(x+i+1,y+2,1,h-5,'744b36');
     b(x+i+4,y+2,3,h-4,'67402e');b(x+i+2,y+3,1,1,'966048');
   }
   b(x+1,y+1,w-2,1,'996745');
   if(sockel){
     b(x+1,y+21,w-2,h-23,'143644');
     for(let q=0;q<3;q++){
       b(x+1,y+22+q*7,w-2,6,'285366');b(x+1,y+22+q*7,w-2,1,'497484');
     }
     for(let i=3;i<w-3;i+=44){b(x+i,y+21,3,21,'152a37');b(x+i,y+21,1,21,'826049');}
   }
 }
 for(const x of [132,308])for(let y of [0,88,198,264,330])wand(x,y,44,y?22:44);
 for(const y of [110,220])wand(22,y,440,44,true);
 for(const x of [0,462])for(let y=95;y<343;y+=22)g.drawImage(boden,x,254,22,22,x,y,22,22);
 // Die Wand am Bug. Steuerstand und kleine Bullaugen.
 g.drawImage(blatt,0,640,440,30,22,-8,440,30);
 for(const x of [132,308])wand(x,0,44,44);
 for(const x of [90,395]){
  o(x,9,9,'301f2a');o(x,9,8,'d58a45');o(x,9,7,'fae099');o(x,9,6,'165771');o(x,8,5,'83c2d5');b(x-3,5,4,2,'dbfaef');
 }
 for(const x of [194,262]){
   rahmen(x,0,29,20,'362633','efc16b','214d73');
   muster(x+8,4,'#..#..#/#.###.#/#######/.#####./......./.#####.', 'ebcb6c',2);
 }
 // Brandzeichen in den Dielen
 let brand='73472979';
 for(const [x,y,pat] of [
  [27,68,'#.#......#.#/#.#......#.#/.##..#..###./..########../.##########./##.######.##/...######.../.##......##./#..#....#..#'],
  [60,173,'.....##...../..#..##..#../...######.../.##########./#.########.#/..########../..########../.#.######.#./..#..##..#../.....##.....'],
  [359,69,'......#....../......##...../.......#..#../..#####..###./.############/#######.###../.########..../..######...../....##.......'],
  [393,170,'.....#....../....##....../...###.#..../..####.##.../.#####.###../######.####./............/.##########./..########..'],
  [27,280,'..#...#...#./.#.#.#.#.#.#/#...#...#.../............/..#...#...#./.#.#.#.#.#.#/#...#...#.../............/..#...#...#./.#.#.#.#.#.#/#...#...#...'],
  [390,295,'.....##....../....####...../...######..../....#..#...../....####...../....####...../...##..##..../..########.../..##....##.../.##########../.####..####..'],
  [225,189,'....####..../...######.../...######.../....####..../...######.../..#.####.#../.#.#.##.#.#./#.#.#..#.#.#']])muster(x,y,pat,brand,3);
 function rohr(x1,y1,x2,y2,f){
   for(const [j,col] of [[-3,'392534'],[-2,f[0]],[-1,f[1]],[0,f[1]],[1,f[2]],[2,f[0]],[3,'372433']]){
    if(x1===x2)b(x1+j,Math.min(y1,y2),1,Math.abs(y1-y2)+1,col);
    else b(Math.min(x1,x2),y1+j,Math.abs(x1-x2)+1,1,col);
   }
 }
 function ecke(x,y,f){
   rahmen(x-5,y-3,11,6,'292236',f[0],f[1]);b(x-3,y-2,7,1,f[2]);
 }
 for(const [i,x,y,v,h] of [[1,154,44,9,0],[2,330,44,9,0],[0,66,133,117,-11],[3,418,133,117,-13],[2,142,154,125,0],[3,166,154,125,0],[5,330,154,121,0],[5,66,242,224,-11],[4,220,242,225,-9],[4,395,242,225,-9],[1,154,286,258,0],[0,330,286,253,0]]){
   let f=farben[i];rohr(x,y,x+h,y,f);rohr(x+h,y,x+h,v,f);ecke(x+h,v,f);
 }
 // Kleine Messingbeschläge, ein Tau, eine Laterne und eine Luke
 for(const x of [91,223,445])for(const y of [134,244]){
   if(x===223||x===445&&y===244)continue;
   rahmen(x-6,y-2,8,12,'2c3344','815837','e0b158','93602f');b(x-3,y,2,6,'fff391');
 }
 rahmen(311,203,22,14,'382531','be8a55','643e36','78523d');
 for(let y=206;y<=215;y+=4)b(313,y,18,1,'3e2e33');
 g.drawImage(blatt,322,730,24,23,136,201,24,23);
 return C;
}
async function spiegel(){
 const C=createCanvas(484,374),{g,b,o,muster,rahmen}=pinsel(C),boden=await loadImage(root+'boden_halle5.png');
 const dunkel='262338',frost='c6e7fb';
 function glas(x,y,bruch){
   const u=x*22,v=y*22;
   rahmen(u,v-2,22,24,'1e1e33','333755',bruch?'4c485d':'334464');
   b(u+1,v-1,20,1,'cdd8f1');b(u+2,v+1,18,1,'65738a');
   rahmen(u+2,v+3,18,15,'25293c',bruch?'9c98b6':'b9defa','6eabc4');
   for(let j=0;j<11;j++){
     b(u+4,v+5+j,14,1,j<4?'8ebfd3':'75a7c7');
     b(u+14-j,v+5+j,3,1,'c4ecf8');
     if(j>2)b(u+19-j,v+5+j,1,1,'c4ecf8');
   }
   if(bruch)muster(u+5,v+3,'.......#..#./......#..#../......#.#.../......##..../.#....#...../..####.#..../.....#..#.../....#....###/...##......./..#..#....../.#...#....../#...#......./....#......./.....#......','443750');
   b(u+1,v+19,20,1,'797fa1');
 }
 function rand(x,y,w,h){
  b(x,y,w,h,'25233d');b(x+1,y+1,w-2,h-2,'b1bedf');b(x+3,y+3,w-6,h-6,'484c69');
 }
 b(0,0,484,374,'3b315a');
 for(let y=0;y<374;y+=22)for(let x=0;x<484;x+=22){
   muster(x+7,y+6,'....#..../...#.#.../..#...#../.#.....#./#.......#/..#...#../...#.#.../....#....','4d3e6e');
 }
 rand(0,0,484,194);b(5,6,474,182,'293c65');
 for(let y=0;y<17;y++)for(let x=0;x<22;x++){
   const u=x*22,v=y*22,t=m.rows[y][x],glanz=y<8,raum=(x>=1&&x<=8||x>=13&&x<=20)&&y>=2&&y<=14;
   if(y===8||y===0||x===0||x===21)continue;
   if(y===1&&(m.rows[2][x]==='F')&&x!==10&&x!==11){glas(x,y,false);continue;}
   if(x===10||x===11){
    g.drawImage(boden,x*22,232+22*(y%4),22,22,u,v,22,22);
    b(u,v,22,22,glanz?'4993c757':'9354c638');
    const links=x===10,xx=links?u:u+19;
    b(xx,v,3,22,'514d73');b(xx+1,v,1,22,glanz?'a7d2ef':'a389bd');
    if(y===15)muster(u+(links?14:0),v+12,links?'##....../.##...../..##..../...##.../....##../.....##./......##':'......##/.....##./....##../...##.../..##..../.##...../##......','ffe4a8');
    continue;
   }
   if(t==='B'||t==='E'){
    if(!raum)continue;
    const rollen=[[0,1],[0,-1],[-1,0],[1,0]].map(([dx,dy])=>m.rows[y+dy]?.[x+dx]);
    if(rollen.every(v=>v==='B'||v==='Y'))continue;
    if(rollen[0]==='B'&&t!=='E'&&!m.falschBild.some(([a,c])=>a===x&&c===y))continue;
    glas(x,y,!glanz&&(x+y)%3!==1);
   }else if(t==='F'){
    b(u,v,22,22,glanz?'516c92':'4f486d');
    b(u+1,v+1,21,21,glanz?['7ca7cd','8bb2d3','81a9cc'][zufall(3)]:['7e7c9f','726e93','8883a3'][zufall(3)]);
    b(u+1,v+1,21,1,glanz?'accbe6':'a198b7');
    b(u+1,v+1,1,21,glanz?'94b8da':'8581a4');
    if(glanz){
      if(zufall(3)===0)for(let j=0;j<10;j++)b(u+11+j,v+20-j,10-j,1,'c1deed55');
      if(zufall(4)===1)muster(u+6,v+7,'....#..../...###.../..#####../.#######./..#####../...###.../....#....','dffaff33');
    }else{
      if(zufall(4)===0)muster(u+6,v+6,'....#.../...#..../...#..../..#...../...##.../.....#../.....#../....#.../....#.../...#....',dunkel+'66');
      for(let j=0;j<zufall(4);j++){
        let dx=u+1+zufall(17),dy=v+2+zufall(15);
        b(dx,dy+2,4,2,'4d5772');b(dx,dy,3,3,'448273');b(dx,dy,2,1,'77ba95');
      }
    }
   }
  }
 for(let y=0;y<8;y++)for(let x=1;x<21;x++){
  if(y===0||x===10||x===11)continue;
  const u=x*22,v=y*22;
  if((x+y)%9<=1)for(let j=0;j<22;j++){
   const dx=(y+x)%9===0?0:22-j;
   b(u+dx,v+j,dx?22-dx:22-j,1,'c2edff12');
  }
 }
 // Fase der Spiegelwand und Einfassung mit Facettenschliff
 function leiste(y){
  for(let [j,col] of ['252638','d5e0f6','939ec1','cddbf1','858ba9','6c799d','525e82','333556','272343'].entries()){
    const s=[1,1,1,1,3,4,5,3,3][j];
    const h=[0,1,2,3,4,7,11,16,19][j];b(0,y+h,484,s,col)
  }
  for(let i=41;i<476;i+=22)muster(i,y+7,'...#.../..#.#../.#...#./#..#..#/.#...#./..#.#../...#...','bfcce5');
  for(const x of [11,473]){
    for(const [r,c] of [[9,dunkel],[8,'9aa2c1'],[7,'eff5ff'],[6,'302d53'],[5,'5d488d'],[4,'9265cf']])o(x,y+10,r,c);
    b(x-3,y+7,4,2,'ebdafe');b(x-3,y+9,2,2,'c69fef');
  }
 }
 leiste(0);leiste(176);
 for(const x of [213,264])rahmen(x,175,7,24,'201d34','d1d6e5','717089');
 b(220,176,44,22,'77accd');
 for(let i=0;i<22;i++)for(let u=0;u<44;u++)if((i+u)%23<7)b(220+u,176+i,1,1,'b6e4f5');
 for(const y of [177,195])b(220,y,44,1,'ebffff');
 b(220,352,44,22,'edffde');
 for(const [x,y] of [[9,13],[12,9],[9,3],[12,7]]){
   b(x*22,y*22,22,22,y<8?'52678b':'766393');
   for(let j=1;j<22;j+=5)b(x*22,y*22+j,22,1,y<8?'748fba':'937eac');
 }
 for(const x of [66,374]){
   b(x,24,22,15,'344a72');
   for(const a of [1,9,17])b(x+a,26,3,10,'bbddef');b(x+1,36,19,2,'e6f4ff');
 }

 // Die obere und untere Kante der zwei Flügel.
 for(const x of [21,285])for(const y of [23,332]){
  b(x,y,178,1,y<100?'d9f3ff':'483754');
 }
 return C;
}
async function schreiben(){
  for(const [id,bild] of [['halle2',deck],['halle5',spiegel]]){
    const c=await bild();
    fs.writeFileSync(__dirname+'/boden_'+id+'.png',c.toBuffer('image/png'));
  }
}
schreiben().catch(e=>{console.error(e);process.exitCode=1;});
