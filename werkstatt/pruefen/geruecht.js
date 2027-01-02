// Gerüchte über legendäre Kryptiden dürfen nicht am Würfelglück hängen, und Gegenstände reden nicht wie Leute.
// Wie in LIESMICH.md mit der Testkopie aus haken_alle.py starten.
const {los,auf,nach}=require('./start.js');
const assert=require('node:assert/strict');

// Gespräche laufen durch das echte talkTo und werden mit „Weiter“ bis zum Ende gelesen.
function helfer(){
  const S=G.state,$=id=>document.getElementById(id);
  G.saveGame=()=>Promise.resolve(true);
  window.H={
    frisch(a,mehr={}){Object.assign(S,{loc:'stadt',area:a,sideId:null,champion:false,quests:{},npcSeen:[],npcGifts:[],legendClues:[],legendCluePity:{}},mehr);G.trainerCache=null;G.dialogAktiv=false;},
    sprich(np){
      G.talkTo(np);const seiten=[];
      while(!$('npcBox').classList.contains('hidden')){seiten.push($('npcText').innerHTML);$('npcNext').click();if(seiten.length>20)throw Error(np.n+' hört nicht auf zu reden');}
      return seiten;
    },
    // Wer eine offene Aufgabe hat, redet nur davon. Alle anderen plaudern.
    plauderer:a=>G.NPC_DATA[a].map((n,i)=>({...n,idx:i})).filter(n=>!n.quest),
    html(t){const e=document.createElement('div');e.innerHTML=t;return e.innerHTML;},
    hat:a=>S.legendClues.includes(a+':geruecht')
  };
}

// Schlimmster Fall, zweitschlimmster Fall und echter Zufall, mit wechselnden Leuten und mit immer derselben Person
async function spaetestensBeimDritten(p){
  const L=await p.evaluate(()=>{
    const echt=Math.random,aus=[];
    try{
      for(const a of [1,3,5,7])for(const [fall,wuerfel,laeufe] of [['alle erzählen nur von sich',()=>0,1],['alle reden nur über das Dorf',()=>.66,1],['echter Zufall',echt,300]])
        for(const wer of ['reihum','eine Person']){
          Math.random=wuerfel;let max=0,zuFrueh=0,schritte=true,mehrfach=0,nochmal=0;
          for(let i=0;i<laeufe;i++){
            H.frisch(a,{legendCluePity:{[a]:7}});const leute=wer==='reihum'?H.plauderer(a):H.plauderer(a).slice(0,1);
            leute.forEach(n=>H.sprich(n));if(H.hat(a))zuFrueh++;
            let n=0;while(!H.hat(a)&&n<80)H.sprich(leute[n++%leute.length]);
            max=Math.max(max,H.hat(a)?n:Infinity);
            if(G.state.legendCluePity[a]!==7)schritte=false;
            for(let k=0;k<12;k++)if(H.sprich(leute[k%leute.length]).some(t=>t===H.html(G.LEGEND_RUMORS[a])))nochmal++;
            if(G.state.legendClues.length!==1)mehrfach++;
          }
          aus.push({ort:G.CITY_NAMES[a],fall,wer,max:max===Infinity?'nie':max,zuFrueh,schritte,mehrfach,nochmal});
        }
    }finally{Math.random=echt;}
    return aus;
  });
  for(const r of L){
    const wo=r.ort+', '+r.fall+', '+r.wer;
    assert.ok(r.max<=3,wo+': Das Gerücht kommt '+(r.max==='nie'?'in 80 erneuten Gesprächen nie':'erst beim '+r.max+'. erneuten Gespräch'));
    assert.equal(r.zuFrueh,0,wo+': Schon die Begrüßung verrät das Gerücht');
    assert.equal(r.schritte,true,wo+': Gespräche verstellen den Schrittzähler für Spur und Licht');
    assert.equal(r.mehrfach,0,wo+': Der Hinweis wird nicht genau einmal eingetragen');
    assert.equal(r.nochmal,0,wo+': Das bekannte Gerücht kommt noch einmal');
  }
  console.log('OK · Gerücht spätestens beim dritten erneuten Gespräch: vier Gebiete, '+L.length+' Fälle');
}

// Altar, Regale und Wegweiser zeigen bei jedem Lesen dasselbe und verraten kein Dorfgerücht
async function gegenstaende(p){
  const L=await p.evaluate(()=>{
    const S=G.state,aus=[];
    const lies=(a,loc,side,pos)=>{
      H.frisch(a,{loc,sideId:side});const np=G.npcAt(...pos),soll=np.t.map(H.html),anders=[];
      for(let i=1;i<=8;i++){const ist=H.sprich(np);if(JSON.stringify(ist)!==JSON.stringify(soll))anders.push(i+'. Lesen: '+ist[0].slice(0,60));}
      aus.push({n:np.n,anders,hinweise:S.legendClues.length});
    };
    for(const [id,d] of Object.entries(G.SIDE_AREAS))for(const n of d.npcs||[])if(n.kind)lies(d.parentArea,'side',id,n.pos);
    for(const [a,l] of Object.entries(G.ROUTE_NPCS))for(const n of l)if(G.WELT.dinglich.includes(n.n))lies(+a,'route',null,n.pos);
    return aus;
  });
  assert.ok(L.length>=12,'Nur '+L.length+' Gegenstände gefunden');
  for(const r of L){assert.deepEqual(r.anders,[],r.n+' verliert seine Inschrift');assert.equal(r.hinweise,0,r.n+' verrät ein Gerücht');}
  console.log('OK · '+L.length+' Gegenstände zeigen beim achten Lesen noch ihren eigenen Text');
}

// Odo und die Aufgabenliste nennen zu jedem fehlenden Zeichen den Ort, und nur zu den fehlenden
async function odosHinweis(p){
  const L=await p.evaluate(()=>{
    const S=G.state,aus=[],odo={...G.NPC_DATA[5][3],idx:3},arten=['geruecht','spuren','licht'];
    for(let m=0;m<8;m++){
      const da=arten.filter((_,i)=>m>>i&1);
      H.frisch(5,{quests:{q5:'active'},npcSeen:['5-3'],npcGifts:['5-3'],legendClues:da.map(k=>'5:'+k)});
      S._tab='quests';G.showMenu();const zeile=[...document.querySelectorAll('#menuList .row')].find(r=>r.textContent.includes('Das Echo im Nebel')).textContent.replace(/\s+/g,' ');G.showScreen('world');S.mode='world';
      aus.push({da,sagt:H.sprich(odo).join(' | '),zeile,stand:S.quests.q5});
    }
    return {aus,leute:G.NPC_DATA[5].filter(n=>!n.quest).map(n=>n.n)};
  });
  for(const r of L.aus){
    const was=r.da.join('+')||'nichts gefunden',fehlt=k=>!r.da.includes(k);
    if(r.da.length===3){assert.equal(r.stand,'guardian',was);assert.doesNotMatch(r.sagt+r.zeile,/Alma|Route 6/,was);continue;}
    assert.equal(r.stand,'active',was);
    for(const [wo,text] of [['Odo',r.sagt],['Aufgabenliste',r.zeile]]){
      assert.equal(/Alma/.test(text)&&/Veit/.test(text)&&/\bRu\b/.test(text),fehlt('geruecht'),wo+', '+was+': Wer das Gerücht kennt, '+(fehlt('geruecht')?'fehlt':'steht noch da')+' in „'+text+'“');
      assert.equal(/Route 6/.test(text),fehlt('spuren')||fehlt('licht'),wo+', '+was+': Der Ort für Spur und Licht stimmt nicht in „'+text+'“');
    }
  }
  for(const n of ['Alma','Veit','Ru'])assert.ok(L.leute.some(x=>x.endsWith(' '+n)),n+' wohnt nicht in Nebelhalt oder hat selbst eine Aufgabe');
  console.log('OK · Odo und die Aufgabenliste nennen zu jedem fehlenden Zeichen den Ort');
}

// Der angefangene Zähler überlebt Speichern und Spielcode. Ältere und beschädigte Stände laden.
async function spielstand(p){
  const L=await p.evaluate(async()=>{
    const S=G.state,echt=Math.random,aus={};S.team=[G.makeMonster('flamkor',40)];S.starter='flamko';
    const zweimal=()=>{H.frisch(5,{px:10,py:12,npcSeen:['5-0','5-1','5-2']});const l=H.plauderer(5);H.sprich(l[0]);H.sprich(l[1]);return l;};
    const noch=()=>{let n=0;while(!H.hat(5)&&n<20){H.sprich(H.plauderer(5)[n%3]);n++;}return H.hat(5)?n:'nie';};
    try{
      Math.random=()=>0;
      zweimal();const s=JSON.stringify(G.snapshot());H.frisch(0);G.applySave(JSON.parse(s));aus.gespeichert=noch();
      zweimal();const code=await G.toCode();H.frisch(0);if(!await G.fromCode(code))throw Error('Spielcode abgelehnt');aus.code=noch();
      for(const [name,pity] of [['ohne Feld',undefined],['leer',{}],['nur Schritte',{5:11}],['beschädigt',{'5:geruecht':'kaputt'}]]){
        const alt=JSON.parse(s);if(pity===undefined)delete alt.legendCluePity;else alt.legendCluePity=pity;
        H.frisch(0);G.applySave(alt);aus[name]=noch();
      }
    }finally{Math.random=echt;}
    return aus;
  });
  assert.deepEqual(L,{gespeichert:1,code:1,'ohne Feld':3,leer:3,'nur Schritte':3,'beschädigt':3});
  console.log('OK · Zähler in Spielstand und Spielcode, ältere Stände brauchen höchstens drei Gespräche');
}

// So spielt man es: Alma, Veit und Ru nur mit ✓ ansprechen, dann zu Odo. Alle vier hat man schon einmal getroffen.
async function mitTippen(p){
  const kasten=p.locator('#npcBox'),haken=p.locator('#btnConfirm'),gesagt=[];
  const sprich=async(x,y,facing)=>{
    await nach(p,'stadt',5,x,y,null,{facing});await haken.tap();assert.ok(await kasten.isVisible(),'Niemand steht vor '+[x,y]);
    const name=await p.locator('#npcName').innerText(),texte=[];
    while(await kasten.isVisible()){texte.push(await p.locator('#npcText').innerText());await p.waitForTimeout(60);await haken.tap();}
    gesagt.push(name+': '+texte.join(' | '));return name;
  };
  await p.evaluate(()=>{H.frisch(5,{quests:{q5:'active'},npcSeen:['5-0','5-1','5-2','5-3'],npcGifts:['5-0','5-3'],legendClues:['5:spuren','5:licht'],defeated:[0,1,2,3,4].map(a=>a+'-boss'),citiesVisited:[0,1,2,3,4,5]});document.getElementById('worldToast').textContent='';window.__zufall=Math.random;Math.random=()=>0;});
  try{
    assert.match(await sprich(4,10,[0,-1]),/Alma/);assert.match(await sprich(17,10,[0,-1]),/Veit/);assert.match(await sprich(7,13,[0,1]),/Ru/);
    assert.match(await p.locator('#worldToast').innerText(),/Gerücht macht die Runde/,'Nach Alma, Veit und Ru fehlt das Gerücht: '+gesagt.join(' / '));
    assert.match(gesagt[2],/UMBRAKOR/);
    assert.match(await sprich(14,13,[0,1]),/Odo/);assert.match(gesagt[3],/Alle drei Zeichen gefunden/);
  }finally{await p.evaluate(()=>{Math.random=window.__zufall;});}
  await nach(p,'route',5,10,14);
  assert.equal(await p.evaluate(()=>G.activeGuardian()?.name),'Nebelweberin Yssa');
  console.log('OK · Alma, Veit, Ru und Odo nur mit ✓ angesprochen, danach wartet die Wächterin auf Route 6');
}

async function pruefen(){
  const b=await los();let fehler=0;
  try{
    const p=await auf(b,process.argv[2]?{url:process.argv[2]}:{});await p.evaluate('('+helfer+')()');
    for(const t of [spaetestensBeimDritten,gegenstaende,odosHinweis,spielstand,mitTippen])
      try{await t(p);}catch(e){fehler++;console.log('FEHLER · '+t.name+' · '+(e.code==='ERR_ASSERTION'?e.message.slice(0,600):e.stack));await p.evaluate(()=>{document.getElementById('npcBox').classList.add('hidden');G.dialogAktiv=false;});}
    assert.deepEqual(p.meldungen,[]);
  }finally{await b.close();}
  if(fehler)process.exitCode=1;
}
pruefen().catch(e=>{console.error(e);process.exitCode=1;});
