// Was passiert, wenn Bilder fehlen, langsam kommen oder die Karte geaendert wurde
const {los,auf,nach,bild}=require('./start.js');(async()=>{const b=await los();const ok=(n,x,z)=>console.log(x?'ok    ':'FEHLER',n,z||'');
const farben=p=>p.evaluate(()=>{const d=G.wctx.getImageData(0,0,G.wctx.canvas.width,G.wctx.canvas.height).data,s=new Set();for(let i=0;i<d.length;i+=1604)s.add(d[i]<<16|d[i+1]<<8|d[i+2]);return s.size;});
{ // 1. ein Bodenbild fehlt ganz
  const p=await auf(b,{titel:true});await p.route('**/boden_stadt1.png',r=>r.abort());await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>{G.finishIntro();G.state.team=[G.makeMonster('flamko',12)];});
  await p.evaluate(()=>{Object.assign(G.state,{loc:'stadt',area:1,px:10,py:11});G.enterWorld();});await p.waitForTimeout(900);
  ok('Boden fehlt: alte Kacheln statt schwarzem Bild',await p.evaluate(()=>!G.weltMalen(10,11))&&await farben(p)>12);await bild(p,'/tmp/n1.png');
  await p.evaluate(async()=>{await G.movePlayer(1,0);});ok('Laufen geht trotzdem',await p.evaluate(()=>G.state.px===11));
  await p.unroute('**/boden_stadt1.png');await p.waitForTimeout(16500);
  ok('nach 15 s zweiter Versuch, dann neue Grafik',await p.evaluate(()=>G.weltMalen(11,11)));ok('keine Ausnahme',!p.meldungen.some(m=>/Fehler/.test(m)),p.meldungen.length+' Meldungen der Seite');await p.close();}
{ // 2. langsames Netz: 5 s je Bild
  const p=await auf(b,{titel:true});await p.route('**/welt/*/*stadt3.png',async r=>{await new Promise(f=>setTimeout(f,5000));r.continue().catch(()=>{});});await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>{G.finishIntro();G.state.team=[G.makeMonster('flamko',12)];});
  await p.evaluate(()=>{Object.assign(G.state,{loc:'stadt',area:3,px:10,py:11});G.enterWorld();});
  await p.waitForTimeout(700);const f1=await farben(p);await p.waitForTimeout(2900);const f2=await farben(p);await p.waitForTimeout(2600);const n=await p.evaluate(()=>G.weltMalen(10,11)&&G.welt.offen);
  ok('langsames Netz: erst dunkel, nach 3 s Kacheln, dann neue Grafik',f1===1&&f2>12&&n,[f1,f2,n].join());await p.close();}
{ // 3. Karte geaendert
  const p=await auf(b);await p.evaluate(()=>{const r=G.CITY_DEFS[0].rows;r[13]=r[13].slice(0,3)+'O'+r[13].slice(4);});await p.evaluate(()=>{Object.assign(G.state,{loc:'stadt',area:0,px:10,py:11});G.enterWorld();});await p.waitForTimeout(800);
  ok('geaenderte Karte: Kacheln statt falschem Bild',await p.evaluate(()=>G.weltMalen(10,11)===false)&&await farben(p)>12,p.meldungen.join(' ').slice(0,140));await p.close();}
{ // 4. gar kein Ordner welt
  const p=await auf(b);await p.route('**/welt/**',r=>r.fulfill({status:404,body:''}));await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>G.finishIntro());await p.waitForTimeout(500);
  ok('ohne Bilder: Figurenwahl bleibt verborgen, Spiel startet',await p.evaluate(()=>document.getElementById('figurwahl').classList.contains('hidden')&&!!document.querySelector('#starterRow button')));
  await p.evaluate(()=>{const S=G.state;S.team=[G.makeMonster('flamko',12)];Object.assign(S,{loc:'route',area:2,px:10,py:11});G.enterWorld();});await p.waitForTimeout(700);ok('ohne Bilder: Welt aus Kacheln',await farben(p)>12);await bild(p,'/tmp/n4.png');await p.close();}
await b.close();})();
