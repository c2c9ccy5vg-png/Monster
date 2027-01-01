// Laufbild messen: Steuerkreuz gedrueckt halten und je Bild die sichtbare Stelle der Figur aufzeichnen. Gleichmaessig heisst: keine Stillstaende, keine Spruenge
const {los,auf,nach}=require('./start.js');(async()=>{const b=await los(),p=await auf(b);
for(const [n,loc,a,x,y,ri,dauer] of [['Weg nach oben','route',3,10,15,'up',2300],['Wiese quer','protown',0,18,10,'left',1100],['Eis','arena',6,4,13,'up',1500]]){
  await nach(p,loc,a,x,y,null,n==='Wiese quer'?{}:{});
  const r=await p.evaluate(async([ri,dauer])=>{
    const S=G.state,D=[],btn=document.querySelector('.dpad [data-dir="'+ri+'"]');Math.random=()=>.99;
    btn.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,isPrimary:true,button:0,pointerId:1}));const t0=performance.now();
    await new Promise(f=>{const l=()=>{const a=G.wfx.anim,k=a?Math.min(1,a.k):1,q=ri==='up'||ri==='down';D.push([performance.now()-t0,a?(q?a.fy+(a.ty-a.fy)*k:a.fx+(a.tx-a.fx)*k):(q?S.py:S.px)]);performance.now()-t0<dauer?requestAnimationFrame(l):f();};requestAnimationFrame(l);});
    btn.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,isPrimary:true,button:0,pointerId:1}));await new Promise(f=>setTimeout(f,400));
    return{D,pos:[S.px,S.py]};},[ri,dauer]);
  const D=r.D,v=[];for(let i=1;i<D.length;i++)v.push(Math.abs(D[i][1]-D[i-1][1])/(D[i][0]-D[i-1][0])*1000);
  const m=v.slice(8,-8).filter((q,i)=>1),still=m.filter(q=>q<.5).length,max=Math.max(...m),sp=Math.max(...D.slice(1).map((d,i)=>Math.abs(d[1]-D[i][1])));
  console.log(n,'Bilder',D.length,'| Felder/s im Mittel',(m.reduce((a,c)=>a+c,0)/m.length).toFixed(2),'| Stillstand in',still,'von',m.length,'Bildern | groesster Sprung',sp.toFixed(2),'Felder | Ziel',r.pos.join());
}
console.log(p.meldungen);await b.close();})();
