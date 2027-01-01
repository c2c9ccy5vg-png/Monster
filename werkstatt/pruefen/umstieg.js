// Umstieg mit den echten Dateien: in der vorigen Fassung speichern, dann die neue unter demselben Ursprung oeffnen und weiterspielen
// Vorher einen Ordner mit alt/index.html (vorige Fassung) und Monster/ (Repository) auf Anschluss 8140 bereitstellen: python3 -m http.server 8140
const M=require('playwright');(async()=>{const b=await M.webkit.launch(),c=await b.newContext({viewport:{width:390,height:664},deviceScaleFactor:3,isMobile:true,hasTouch:true}),p=await c.newPage();
const ok=(n,x,z)=>console.log(x?'ok    ':'FEHLER',n,z===undefined?'':JSON.stringify(z)),M2=[],R=[];
p.on('console',m=>{if(['error','warning'].includes(m.type()))M2.push(m.text().slice(0,300));});p.on('pageerror',e=>M2.push('Fehler: '+(e.stack||e).slice(0,400)));
p.on('response',r=>R.push([r.status(),r.url()]));p.on('requestfailed',r=>R.push(['weg',r.url()]));
const B=process.env.BASIS||'http://127.0.0.1:8140',NEU=process.env.NEU||B+'/Monster/';
await p.goto(B+'/alt/index.html');await p.waitForTimeout(600);await p.locator('#btnIntroSkip').tap();await p.waitForTimeout(400);
await p.locator('#starterRow button').first().tap();await p.waitForTimeout(900);
const halt=async(r,ms)=>{const k=p.locator('.dpad [data-dir="'+r+'"]');await k.dispatchEvent('pointerdown',{isPrimary:true,button:0,pointerId:1});await p.waitForTimeout(ms);await k.dispatchEvent('pointerup',{isPrimary:true,button:0,pointerId:1});await p.waitForTimeout(260);};
await halt('up',900);
const vorher=await p.evaluate(()=>Object.fromEntries(Object.entries(localStorage)));ok('alte Fassung hat gespeichert',Object.keys(vorher).length>0,Object.entries(vorher).map(([k,v])=>[k,v.length]));
await p.screenshot({path:'/tmp/u1.png'});
R.length=0;await p.goto(NEU);await p.waitForTimeout(900);await p.screenshot({path:'/tmp/u2.png'});
ok('Titelbild da',await p.locator('#figurwahl, #btnIntroSkip').count()>0);
if(await p.locator('#btnIntroSkip').isVisible())await p.locator('#btnIntroSkip').tap();await p.waitForTimeout(500);
await p.screenshot({path:'/tmp/u3.png'});console.log('   Knoepfe:',await p.locator('#starterRow button').allInnerTexts());
await p.locator('#btnResume').tap();await p.waitForTimeout(1600);await p.screenshot({path:'/tmp/u4.png'});
await halt('left',500);await halt('down',500);await p.waitForTimeout(400);await p.screenshot({path:'/tmp/u5.png'});
const nachher=await p.evaluate(()=>Object.fromEntries(Object.entries(localStorage)));ok('Spielstand liegt noch da',Object.keys(vorher).every(k=>nachher[k]));
const S=k=>{try{return JSON.parse(k);}catch{return null;}};for(const k of Object.keys(vorher)){const a=S(vorher[k]),n=S(nachher[k]);if(a&&n&&typeof a==='object')console.log('   ',k,'alt',[a.loc,a.px,a.py],'neu',[n.loc,n.px,n.py,n.figur]);}
const eigene=R.filter(r=>String(r[1]).startsWith(NEU.replace(/index\.html$/,'')));ok('alle eigenen Dateien geladen',eigene.length>5&&eigene.every(r=>r[0]===200||r[0]===304),[eigene.length,eigene.filter(r=>r[0]!==200)]);
console.log('   andere Adressen:',R.filter(r=>!eigene.includes(r)));ok('keine Meldungen',!M2.length,M2);await b.close();})();
