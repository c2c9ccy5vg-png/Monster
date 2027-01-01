// Neues Spiel wie ein Mensch: Maedchen waehlen, nach Norden, mit Fabian reden, zur Wiese, Partner waehlen, speichern, neu laden, weiterspielen
const {los,auf}=require('./start.js');(async()=>{const b=await los(),p=await auf(b,{titel:true});const ok=(n,x,z)=>console.log(x?'ok    ':'FEHLER',n,z===undefined?'':JSON.stringify(z));
await p.evaluate(()=>{localStorage.clear();});await p.reload();await p.waitForFunction(()=>window.G);await p.waitForTimeout(300);
await p.locator('#btnIntroSkip').tap();await p.waitForFunction(()=>!document.getElementById('figurwahl').classList.contains('hidden'));
await p.locator('#figurwahl [data-figur="maedchen"]').tap();ok('Maedchen gewaehlt',await p.evaluate(()=>G.state.figur==='maedchen'&&document.querySelector('[data-figur="maedchen"]').getAttribute('aria-pressed')==='true'));
await p.locator('#spielerName').fill(' Zoë ');
await p.screenshot({path:'/tmp/a1.png'});await p.locator('#starterRow button').tap();await p.waitForTimeout(700);
ok('Name beim Start',await p.evaluate(()=>G.state.spielerName==='Zoë'));
ok('Spiel beginnt in Lichthausen',await p.evaluate(()=>G.state.loc==='protown'&&G.welt.offen));await p.screenshot({path:'/tmp/a2.png'});
const halt=async(r,ms)=>{const k=p.locator('.dpad [data-dir="'+r+'"]');await k.dispatchEvent('pointerdown',{isPrimary:true,button:0,pointerId:1});await p.waitForTimeout(ms);await k.dispatchEvent('pointerup',{isPrimary:true,button:0,pointerId:1});await p.waitForTimeout(260);};
await halt('up',1320);const s1=await p.evaluate(()=>[G.state.px,G.state.py]);while(await p.evaluate(()=>G.state.py>7)){await halt('up',40);}
await halt('left',30);await p.waitForTimeout(250);ok('Fabian spricht und schaut her',await p.evaluate(()=>!document.getElementById('npcBox').classList.contains('hidden')&&G.welt.blick&&G.welt.blick.r==='e'),await p.evaluate(()=>document.getElementById('npcName').textContent));
await p.screenshot({path:'/tmp/a3.png'});for(let i=0;i<9&&await p.evaluate(()=>!document.getElementById('npcBox').classList.contains('hidden'));i++){await p.locator('#npcNext').tap();await p.waitForTimeout(120);}
await p.waitForTimeout(700);console.log('   danach',await p.evaluate(()=>[G.weltOrt(),G.state.px,G.state.py]));
// zur Wiese: Weg suchen und laufen
const geh=(zx,zy)=>p.evaluate(async([zx,zy])=>{const S=G.state,ort=G.weltOrt();for(let n=0;n<80;n++){if(G.weltOrt()!==ort)return G.weltOrt();const V=new Map([[S.px+','+S.py,null]]),Q=[[S.px,S.py]];let z=null;while(Q.length&&!z){const [x,y]=Q.shift();for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const k=(x+a)+','+(y+c);if(V.has(k))continue;if(x+a===zx&&y+c===zy){V.set(k,[x,y]);z=[x+a,y+c];break;}if(G.isBlocked(x+a,y+c)||'NSHADC'.includes(G.tileAt(x+a,y+c)))continue;V.set(k,[x,y]);Q.push([x+a,y+c]);}}if(!z)return 'kein Weg';let w=z;while(true){const v=V.get(w.join());if(v[0]===S.px&&v[1]===S.py)break;w=v;}await G.movePlayer(w[0]-S.px,w[1]-S.py);if(w[0]===zx&&w[1]===zy)return 'da';}return 'zu lang';},[zx,zy]);
if(await p.evaluate(()=>G.state.loc==='protown'))console.log('   Wiese',await geh(20,9));await p.waitForTimeout(900);
ok('auf der Bindungswiese',await p.evaluate(()=>G.state.sideId==='bindungswiese'));
await p.screenshot({path:'/tmp/a4.png'});
await geh(16,2);await p.waitForTimeout(300);await p.screenshot({path:'/tmp/a5.png'});
for(let i=0;i<12&&await p.evaluate(()=>!G.state.team.length);i++){await p.locator('#npcNext').tap();await p.waitForTimeout(250);}
await p.waitForTimeout(1200);ok('Blattli gewaehlt',await p.evaluate(()=>G.state.starter),await p.evaluate(()=>[G.state.starter,G.weltOrt(),G.state.mode]));await p.screenshot({path:'/tmp/a6.png'});
await p.evaluate(()=>G.saveGame(true));await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>G.finishIntro());await p.waitForSelector('#btnResume');await p.waitForFunction(()=>!document.getElementById('figurwahl').classList.contains('hidden'));
ok('Name nach Neuladen',await p.locator('#spielerName').inputValue()==='Zoë');
ok('nach dem Neuladen ist das Maedchen vorgewaehlt',await p.evaluate(()=>document.querySelector('[data-figur="maedchen"]').getAttribute('aria-pressed')==='true'));
await p.locator('#btnResume').tap();await p.waitForTimeout(500);ok('Weiterspielen als Maedchen',await p.evaluate(()=>G.state.figur==='maedchen'&&G.state.mode==='world'));
await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>G.finishIntro());await p.waitForSelector('#btnResume');await p.waitForFunction(()=>!document.getElementById('figurwahl').classList.contains('hidden'));
await p.locator('#spielerName').fill('Léo');
await p.locator('#figurwahl [data-figur="junge"]').tap();await p.locator('#btnResume').tap();await p.waitForTimeout(400);ok('auf dem Titelbild umentschieden: Junge',await p.evaluate(()=>G.state.figur==='junge'&&JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>localStorage.getItem(k).includes('"team"')))).figur==='junge'));
ok('Umbenennen und Code',await p.evaluate(()=>{
  const code=G.toCode(),s=G.snapshot();
  if(s.spielerName!=='Léo')return false;
  delete s.spielerName;
  G.applySave(s);
  return G.state.spielerName===''&&G.fromCode(code)&&G.state.spielerName==='Léo';
}));
console.log(p.meldungen);await b.close();})();
