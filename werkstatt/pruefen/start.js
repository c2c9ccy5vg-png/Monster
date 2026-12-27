// gemeinsamer Start: Testfassung in WebKit, iPhone-14-Groesse. await auf(b,{w,h,d}) gibt eine Seite mit laufendem Spiel
const M=require('playwright');
exports.los=async()=>M.webkit.launch();
exports.auf=async(b,{w=390,h=664,d=3,url='http://localhost:8130/index.html',titel=false}={})=>{
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:d,isMobile:true,hasTouch:true}),p=await c.newPage();p.meldungen=[];
  p.on('console',m=>{if(['error','warning'].includes(m.type()))p.meldungen.push(m.type()+': '+m.text().slice(0,300));});p.on('pageerror',e=>p.meldungen.push('Fehler: '+(e.stack||e).slice(0,500)));
  await p.goto(url);await p.waitForFunction(()=>window.G);
  if(!titel)await p.evaluate(()=>{G.finishIntro();const S=G.state;S.team=[G.makeMonster('flamko',12)];S.starter='flamko';});
  return p;
};
// an einen Ort stellen, ohne zu speichern
exports.nach=(p,loc,area,x,y,side,mehr)=>p.evaluate(async([loc,area,x,y,side,mehr])=>{
  const S=G.state;Object.assign(S,{sideId:side||null,loc,area,px:x,py:y,battle:null},mehr||{});G.arenaGateOpen=false;S.arenaPuzzle=null;G.trainerCache=null;G.wfx.anim=null;G.dialogAktiv=false;G.moveLock=false;G.sighting=null;
  if(loc==='arena')G.initArenaPuzzle(area);G.enterWorld();
  const t0=performance.now();while(performance.now()-t0<6000){if(G.welt.id===G.weltOrt()&&G.welt.offen)break;await new Promise(r=>setTimeout(r,30));}
  await new Promise(r=>setTimeout(r,420));return G.weltOrt();
},[loc,area,x,y,side,mehr]);
exports.bild=(p,f)=>p.locator('#worldCanvas').screenshot({path:f});
