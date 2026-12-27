// Kampfbilder in allen Gebieten, einzeln und doppelt. ORTE=loc:area[:side],...  ZIEL=datei
const {los,auf}=require('./start.js'),{execSync}=require('child_process');(async()=>{const b=await los(),p=await auf(b);const F=[];
const T=[['flamkor','flatterix'],['blattlon','spuki'],['aquadon','krabbo'],['zapptitan','flatterax'],['flamgeddon','brockulus'],['spuktyrann','giftling'],['frostmonarch','rotfell'],['draconar','faustitan']];
const L=(process.env.ORTE||[0,1,2,3,4,5,6,7].map(a=>'route:'+a).join()).split(',');
for(const [i,o] of L.entries())for(const d of (process.env.NUR?[+process.env.NUR]:[0,1])){const [loc,a,side]=o.split(':');
  await p.evaluate(async([loc,a,side,d,t])=>{const S=G.state;Object.assign(S,{loc,area:a,sideId:side||null,px:10,py:11,arenaPuzzle:null});S.team=[t[0],'aquappi','blattli'].map(id=>G.makeMonster(id,30));const e=[t[1],'brockel'].map(id=>G.makeMonster(id,30));
    S.battle={kind:'trainer',enemyTeam:e,idx:0,over:false,busy:false,enemy(){return this.enemyTeam[this.idx];},double:!!d,eSlots:[0,1],pSlots:[0,1],trainer:{name:'Test'}};G.showScreen('battle');G.fxReset&&G.fxReset();G.kampfGrund(!!d);const t0=performance.now();while(!G.weltBild[G.kampfBild(!!d)]&&performance.now()-t0<4000)await new Promise(r=>setTimeout(r,30));G.fx.t+=.4;G.drawBattle();},[loc,+a,side,d,T[i%8]]);
  await p.waitForTimeout(80);const f=`/tmp/kb${i}_${d}.png`;await p.evaluate(()=>G.drawBattle());await p.locator('#battleCanvas').screenshot({path:f});F.push(f);}
console.log(p.meldungen);await b.close();
execSync(`python3 -c "
from PIL import Image;import sys
A=[Image.open(f).convert('RGB') for f in sys.argv[2:]];w,h=664,int(664*A[0].height/A[0].width);A=[a.resize((w,h),Image.LANCZOS) for a in A];n=4 if len(A)>4 else 2;W=Image.new('RGB',(n*(w+6),((len(A)+n-1)//n)*(h+6)))
for i,a in enumerate(A): W.paste(a,(i%n*(w+6),i//n*(h+6)))
W.save(sys.argv[1])" ${process.env.ZIEL||'/tmp/kampf.png'} ${F.join(' ')}`);})();
