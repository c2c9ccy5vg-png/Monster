// Bildschirmfoto gegen das Spielraster: Anteil der Pixelbloecke, die einfarbig sind (1 = jedes Spielpixel gleich gross)
const {los,auf,nach}=require('./start.js'),{execSync}=require('child_process');(async()=>{const b=await los();
for(const [n,w,h,d] of [['13mini',375,629,3],['14',390,664,3],['15Pro',393,659,3],['16Pro',402,681,3],['ProMax',430,739,3],['XR',414,719,2],['SE',375,553,2],['quer',750,342,3]]){
  const p=await auf(b,{w,h,d});await nach(p,'stadt',0,10,11);
  const q=await p.evaluate(()=>{G.state.mode='halt';const r=G.wctx.canvas.getBoundingClientRect(),d=devicePixelRatio;return[Math.round(r.left*d),Math.round(r.top*d),Math.round(r.width*d),G.WELT_N,G.weltFein];});await p.waitForTimeout(200);await p.screenshot({path:`/tmp/r_${n}.png`});
  console.log(n.padEnd(7),'Feld',(q[3]/22).toFixed(1),'Feinheit',q[4],'Vergroesserung',(q[2]/q[3]).toFixed(2),execSync(`python3 -c "
from PIL import Image;import numpy as np
a=np.array(Image.open('/tmp/r_${n}.png').convert('RGB')).astype(int);x,y,g,N=${q[0]},${q[1]},${q[2]},${q[3]};s=g//N
if g%N: print('kein ganzes Raster');raise SystemExit
b=a[y:y+g,x:x+g].reshape(N,s,N,s,3);e=(b.max((1,3))-b.min((1,3))).max(-1)<6;print('einfarbige Bloecke %.4f'%e[6:-6,6:-6].mean())"`).toString().trim());await p.close();}
await b.close();})();
