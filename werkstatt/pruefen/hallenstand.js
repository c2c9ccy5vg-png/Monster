// Nach LIESMICH.md mit der schnellen Testkopie aus fuzz.py starten.
// Wer in einer Halle verliert oder hinausgeht, macht dort weiter, wo er war. Läuft jeden Weg mit echten Eingaben
// und verliert jeden ersten Kampf wirklich.
const {los,auf}=require('./start.js');
const assert=require('node:assert/strict');
const URL=process.argv[2]||'http://localhost:8130/schnell.html';

// Läuft im Browser. Stellt Helfer unter window.H bereit.
function helfer(){
  const S=G.state,D=[[0,-1],[0,1],[-1,0],[1,0]],ruhe=(ms=0)=>new Promise(r=>setTimeout(r,ms));
  const rein=()=>G.CITY_DEFS[S.area].doorA;
  const box=()=>document.getElementById('npcBox');
  const H=window.H={ruhe,
    // Stadt vor der Hallentür, Gegner der Halle bis z besiegt
    stadt(a,z,mehr={}){
      const meister=[...Array(a).keys()].map(i=>i+'-boss');
      Object.assign(S,{loc:'arena',area:a,sideId:null,battle:null,champion:false,events:[],defeated:meister,money:1000,
        citiesVisited:[...Array(a+1).keys()],team:[G.makeMonster('blattli',2),G.makeMonster('flatterix',2)],leadIdx:0,pendingEvo:[],hallenstand:{}},mehr);
      G.trainerCache=null;
      S.defeated=meister.concat(G.hierTrainers().slice(0,z).map(t=>t.key));
      G.trainerCache=null;S.arenaPuzzle=null;G.arenaGateOpen=false;G.dialogAktiv=false;G.moveLock=false;
      H.vorTuer();
    },
    vorTuer(){const [x,y]=rein();Object.assign(S,{loc:'stadt',sideId:null,px:x,py:y+1,facing:[0,1]});G.trainerCache=null;G.enterWorld();},
    durchTuer:()=>G.movePlayer(0,-1),
    offen:()=>!box().classList.contains('hidden'),
    frage:()=>H.offen()?{name:document.getElementById('npcName').textContent,text:document.getElementById('npcText').textContent,
      ja:document.getElementById('npcNext').textContent,nein:document.getElementById('rematchBack').textContent}:null,
    ort:()=>({loc:S.loc,area:S.area,px:S.px,py:S.py,blick:S.facing.slice(),puzzle:JSON.stringify(G.puzzleSnapshot())}),
    laden(){const t=JSON.stringify(G.snapshot());G.applySave(JSON.parse(t));G.enterWorld();},
    // kürzeste Eingabefolge bis vor Gegner tr. Die letzte Eingabe läuft in ihn hinein.
    weg(tr){
      const a=S.area,p=S.arenaPuzzle,start=[S.px,S.py,a===2?p.voll:0,...(a===5?p.bild:[0,0])];
      const gut=(x,y)=>!G.isBlocked(x,y)&&G.tileAt(x,y)!=='D';
      const rutsch=(x,y,dx,dy)=>{for(let g=0;g<40;g++){const t=G.tileAt(x,y),v=t==='I'?[dx,dy]:({'^':[0,-1],v:[0,1],'<':[-1,0],'>':[1,0]})[t];
        if(!v||!gut(x+v[0],y+v[1]))break;[dx,dy]=v;x+=dx;y+=dy;}return [x,y];};
      const von=new Map([[start.join(),null]]),Q=[start];let fund=null;
      for(const z of Q){
        if(fund)break;
        const [x,y,v,bx,by]=z;
        if(a===2)p.voll=v;
        if(a===5){S.px=x;S.py=y;p.bild=[bx,by];}
        for(const d of D){
          const u=x+d[0],w=y+d[1];let n=null;
          if(tr.pos[0]===u&&tr.pos[1]===w){fund=[z,d];break;}
          const rad=a===2?G.radBei(u,w):-1;
          if(rad>=0){const nv=G.wasserWeiter(v,G.RAEDER[rad]);if(nv!==v)n=[x,y,nv,bx,by];}
          else if(gut(u,w)){
            let bild=[bx,by];
            if(a===5&&w>=9){const q=G.spiegelSchritt(bx,by,u,w,...d);if(q[2]?.key===tr.key){fund=[z,d];break;}bild=q.slice(0,2);}
            n=[...rutsch(u,w,...d),v,...bild];
          }
          if(n&&!von.has(n.join())){von.set(n.join(),[z,d]);Q.push(n);}
        }
      }
      [S.px,S.py]=start;if(a===2)p.voll=start[2];if(a===5)p.bild=start.slice(3);
      if(!fund)return null;
      const aus=[fund[1]];for(let z=fund[0];von.get(z.join());z=von.get(z.join())[0])aus.unshift(von.get(z.join())[1]);
      return aus;
    },
    // In der Kraterhalle immer dann gehen, wenn das nächste Feld gerade trägt
    async laufe(schritte){for(const d of schritte){
      const feld=G.tileAt(S.px+d[0],S.py+d[1]);
      for(let i=0;i<8&&G.tideWet(feld);i++)G.wfx.t+=1;
      await G.movePlayer(...d);
    }},
    async gehe(x,y){  // freies Gehen ohne Ziehen an Steinen
      const Q=[[S.px,S.py]],von=new Map([[S.px+','+S.py,null]]);
      for(const [u,w] of Q)for(const d of D){const k=(u+d[0])+','+(w+d[1]);if(!von.has(k)&&!G.isBlocked(u+d[0],w+d[1])&&G.tileAt(u+d[0],w+d[1])!=='D'){von.set(k,[[u,w],d]);Q.push([u+d[0],w+d[1]]);}}
      const aus=[];let k=x+','+y;if(!von.has(k))throw Error('Kein Weg nach '+k);
      while(von.get(k)){const [v,d]=von.get(k);aus.unshift(d);k=v.join();}
      await H.laufe(aus);
    },
    async steine(n=3){  // Mooshalle: die ersten n Steine auf ihre Felder schieben
      const plan=[[8,13,[0,-1],5],[15,13,[0,-1],5],[3,8,[1,0],7]];
      for(const [x,y,d,m] of plan.slice(0,n)){await H.gehe(x,y);for(let i=0;i<m;i++)await G.movePlayer(...d);}
    },
    knoepfe:()=>[...document.querySelectorAll('#screen-battle button')].filter(q=>q.getClientRects().length&&!q.disabled),
    async verlieren(){
      let text='';
      for(let i=0;i<3000&&S.mode==='battle';i++){
        text=document.getElementById('msgBox').textContent||text;
        const B=H.knoepfe();if(B.length)B[0].click();if(G.skipFn)G.skipFn();await ruhe();
      }
      return text;
    },
    fertig:()=>S.mode==='world'
  };
}

// Entfernung, ab der das Spiel nachfragt. Darunter beginnt man am Eingang, der Weg ist dann höchstens sechs Felder lang.
const weit=o=>Math.abs(o.px-10)+Math.abs(o.py-15)>6;

// 1. Jeder Hallengegner: hinlaufen, wirklich verlieren, laden, zurückkehren, weiterkämpfen
async function niederlagen(p){
  let gegner=0,gefragt=0;
  for(let a=0;a<7;a++){
    const namen=await p.evaluate(a=>{H.stadt(a,0);G.state.loc='arena';G.trainerCache=null;return G.hierTrainers().map(t=>t.name);},a);
    for(let z=0;z<namen.length;z++){
      const r=await p.evaluate(async([a,z])=>{
        const S=G.state;H.stadt(a,z);await H.durchTuer();
        if(H.offen())throw Error('Frage ohne Stand');
        const start=H.ort(),tr=G.hierTrainers()[z];
        if(a===0&&tr.istMeister)await H.steine();
        const w=H.weg(tr);if(!w)throw Error('Kein Weg zu '+tr.name);
        await H.laufe(w.slice(0,-1));
        const vor=H.ort();vor.blick=w.at(-1);
        if(a===2&&tr.istMeister||a===4)vor.puzzle=null;   // Sören lässt das Wasser ab, am Nordufer erkaltet die Lava
        await H.laufe(w.slice(-1));
        if(S.mode!=='battle'||S.battle.trainer.key!==tr.key)throw Error('Kein Kampf gegen '+tr.name);
        const text=await H.verlieren(),stadt=H.ort();
        H.laden();H.vorTuer();await H.durchTuer();
        return {name:tr.name,start,vor,text,stadt,frage:H.frage(),danach:H.ort(),schritte:w.length,verschoben:a===0&&tr.istMeister};
      },[a,z]);
      gegner++;
      const kurz=r.name.split(' ').pop();
      assert.equal(r.stadt.loc,'stadt',r.name+': nach der Niederlage in die Stadt');
      const wasser=a===2&&r.vor.puzzle!==null&&r.vor.puzzle!==r.start.puzzle;
      if(weit(r.vor)||wasser||r.verschoben){
        gefragt++;
        assert.ok(r.frage,r.name+': Rückkehr wird nicht angeboten, der Weg ist verloren');
        assert.match(r.frage.ja,new RegExp('Weiter bei '+kurz),r.name);
        assert.match(r.frage.nein,/Von vorn/,r.name);
        assert.match(r.text,new RegExp('vor '+kurz+' weiter'),r.name+': Die Niederlage sagt nicht, dass es dort weitergeht');
        assert.equal(r.danach.loc,'stadt');
        const s=await p.evaluate(async()=>{
          await H.ruhe(700);G.confirmAction();await H.ruhe(20);const da=H.ort();
          G.confirmAction();G.confirmAction();await H.ruhe(20);const doppelt=G.state.mode;   // Doppeltipp darf keinen Kampf starten
          await G.movePlayer(...G.state.facing);return {da,doppelt,mode:G.state.mode,gegen:G.state.battle?.trainer?.name};
        });
        assert.deepEqual([s.da.loc,s.da.area,s.da.px,s.da.py,s.da.blick],['arena',a,r.vor.px,r.vor.py,r.vor.blick],r.name+': falscher Platz');
        if(r.vor.puzzle!==null)assert.equal(s.da.puzzle,r.vor.puzzle,r.name+': Rätsel verändert');
        assert.equal(s.doppelt,'world',r.name+': Doppeltipp startet den Kampf');
        assert.deepEqual([s.mode,s.gegen],['battle',r.name],r.name+': nicht vor dem Gegner');
        await p.evaluate(()=>H.verlieren());
      }else{
        assert.equal(r.frage,null,r.name+': Frage unnötig, der Weg hat nur '+r.schritte+' Eingaben');
        assert.deepEqual([r.danach.loc,r.danach.px,r.danach.py],['arena',10,15],r.name);
      }
    }
  }
  return gegner+' Gegner wirklich verloren, '+gefragt+' davon mit Rückkehr bis vor den Gegner';
}

// 2. Alle Stellungen, in denen man in der Küsten- und Moorhalle vor einem Gegner stehen kann
async function alleStellungen(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,D=[[0,-1],[0,1],[-1,0],[1,0]],aus={};
    for(const a of [2,5]){
      const anzahl=a===2?3:5;let n=0;const wasser={};
      for(let z=0;z<anzahl;z++){
        H.stadt(a,z);await H.durchTuer();const p=S.arenaPuzzle,tr=G.hierTrainers()[z],gut=(x,y)=>!G.isBlocked(x,y)&&G.tileAt(x,y)!=='D';
        const start=[S.px,S.py,a===2?p.voll:0,...(a===5?p.bild:[0,0])],da=new Set([start.join()]),Q=[start],treffer=[];
        for(const [x,y,v,bx,by] of Q){
          if(a===2)p.voll=v;
          for(const d of D){const u=x+d[0],w=y+d[1];let n=null;
            if(tr.pos[0]===u&&tr.pos[1]===w){treffer.push([x,y,v,bx,by,d]);continue;}
            const rad=a===2?G.radBei(u,w):-1;
            if(rad>=0){const nv=G.wasserWeiter(v,G.RAEDER[rad]);if(nv!==v)n=[x,y,nv,bx,by];}
            else if(gut(u,w)){let bild=[bx,by];if(a===5&&w>=9){const q=G.spiegelSchritt(bx,by,u,w,...d);if(q[2]?.key===tr.key){treffer.push([x,y,v,bx,by,d]);continue;}bild=q.slice(0,2);}n=[u,w,v,...bild];}
            if(n&&!da.has(n.join())){da.add(n.join());Q.push(n);}
          }
        }
        wasser[tr.name.split(' ').pop()]=new Set(treffer.map(t=>t[2])).size;
        for(const [x,y,v,bx,by,d] of treffer){
          H.stadt(a,z);await H.durchTuer();const q=S.arenaPuzzle;
          S.px=x;S.py=y;if(a===2)q.voll=v;else q.bild=[bx,by];S.facing=d.slice();
          const vor=H.ort();
          await G.movePlayer(...d);if(S.battle?.trainer?.key!==tr.key||S.mode!=='battle')throw Error('Kein Kampf gegen '+tr.name+' von '+[x,y]);
          S.team.forEach(m=>m.hp=0);await G.loseBattle();document.getElementById('btnContinue').click();await H.ruhe(1);
          if(S.loc!=='stadt')throw Error('Nicht in der Stadt: '+S.loc);
          H.vorTuer();await H.durchTuer();const frage=H.offen();if(frage)document.getElementById('npcNext').click();
          const nach=H.ort(),nah=Math.abs(x-10)+Math.abs(y-15)<=6&&(a===5||v===G.SCHLEUSEN_START);
          if(!nah&&JSON.stringify(nach)!==JSON.stringify(vor))throw Error(tr.name+' von '+[x,y,v,bx,by]+': '+JSON.stringify(vor)+' wird '+JSON.stringify(nach));
          await G.movePlayer(...(nah?[0,0]:d));if(!nah&&S.battle?.trainer?.key!==tr.key)throw Error('Nicht mehr vor '+tr.name);
          S.mode='world';S.battle=null;G.moveLock=false;n++;
        }
      }
      aus[G.ARENA_NAMES[a]]=n+' Stellungen'+(a===2?', Wasserverteilungen '+JSON.stringify(wasser):'');
    }
    return aus;
  });
  return 'Jede Stellung vor jedem Gegner bleibt erhalten · '+JSON.stringify(r);
}

// 3. Freiwillig hinausgehen: durch die Tür und mit der Schnellreise
async function hinausgehen(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};
    const reise=()=>G.gotoLoc('stadt',S.area,G.SPAWN_SUED,'Schnellreise');
    const zurueck=async ja=>{H.vorTuer();await H.durchTuer();const f=H.frage();if(f)document.getElementById(ja?'npcNext':'rematchBack').click();await H.ruhe(1);return f;};
    // Küste: Mia besiegt, zum Heilen in die Stadt gereist
    H.stadt(2,1);await H.durchTuer();let w=H.weg(G.hierTrainers()[1]);await H.laufe(w.slice(0,-1));S.defeated.push('arena-2-1');G.trainerCache=null;
    aus.reiseVor=H.ort();reise();aus.reiseFrage=await zurueck(true);aus.reiseNach=H.ort();aus.reiseNach.blick=aus.reiseVor.blick;
    // Mooshalle: Steine gelöst, durch die Tür zum Heilen hinaus. Das Tor muss offen bleiben
    H.stadt(0,1);await H.durchTuer();await H.steine();aus.torVor=G.arenaGateOpen;await H.gehe(10,15);await G.movePlayer(0,1);aus.tuerStadt=S.loc;
    aus.tuerFrage=await zurueck(true);aus.torNach=G.arenaGateOpen;
    // Ein Stein in der Ecke: Von vorn stellt alles zurück
    H.stadt(0,1);await H.durchTuer();await H.steine(1);reise();await zurueck(false);aus.vorn=H.ort();
    // Versehentlich von vorn: gleich wieder hinaus, der alte Stand ist noch da
    reise();aus.nochDa=await zurueck(true);aus.nochDaOrt=JSON.parse(H.ort().puzzle).blocks;
    // Waldhalle: der erkundete Irrgarten bleibt sichtbar, auch ohne Frage am Eingang
    H.stadt(1,2);await H.durchTuer();w=H.weg(G.hierTrainers()[2]);await H.laufe(w.slice(0,-1));aus.felder=S.arenaPuzzle.seen.size;await H.gehe(10,15);await G.movePlayer(0,1);
    aus.waldFrage=await zurueck(true);aus.felderNach=S.arenaPuzzle.seen.size;
    // Nur kurz hineingesehen: keine Frage
    H.stadt(2,1);await H.durchTuer();await G.movePlayer(0,-1);reise();aus.kurzFrage=await zurueck(true);
    return aus;
  });
  assert.ok(r.reiseFrage,'Nach der Schnellreise aus der Halle ist der Weg verloren');
  assert.deepEqual(r.reiseNach,r.reiseVor);
  assert.match(r.reiseFrage.ja,/Weitermachen/);
  assert.equal(r.tuerStadt,'stadt');
  assert.equal(r.torVor,true);assert.ok(r.tuerFrage,'Gelöste Steine sind nach dem Hinausgehen verloren');assert.equal(r.torNach,true,'Das Tor ist wieder zu');
  assert.deepEqual(JSON.parse(r.vorn.puzzle).blocks,[[8,12],[15,12],[4,8]],'Von vorn stellt die Steine nicht zurück');
  assert.ok(r.nochDa);assert.deepEqual(r.nochDaOrt[0],[8,7]);
  assert.ok(r.felderNach>=r.felder,'Erkundete Wege der Waldhalle sind verloren: '+r.felder+' → '+r.felderNach);
  assert.equal(r.waldFrage,null);assert.equal(r.kurzFrage,null);
  return 'Tür und Schnellreise verlieren nichts, Von vorn stellt zurück';
}

// 4. Grenzen: Meister besiegt, Liga, neues Spiel, kaputte und alte Spielstände
async function grenzen(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,aus={};let w;
    H.stadt(2,2);await H.durchTuer();w=H.weg(G.hierTrainers()[2]);await H.laufe(w.slice(0,-1));G.gotoLoc('stadt',2,G.SPAWN_SUED);
    aus.gespeichert=!!G.snapshot().hallenstand?.[2];
    // Spielcode: hinaus und wieder hinein
    const codeVor=JSON.stringify(G.snapshot().hallenstand),code=G.toCode();S.hallenstand={};if(!G.fromCode(code))throw Error('Spielcode abgelehnt');G.enterWorld();
    aus.code=JSON.stringify(G.snapshot().hallenstand)===codeVor;
    S.defeated.push('arena-2-2','2-boss');G.trainerCache=null;H.vorTuer();await H.durchTuer();aus.nachMeister=[H.offen(),S.loc,S.px,S.py];
    G.gotoLoc('stadt',2,G.SPAWN_SUED);aus.aufgeraeumt=!G.snapshot().hallenstand?.[2];
    // Liga: weiter nur Valas Hinweis, danach von vorn
    H.stadt(7,0);await H.durchTuer();aus.liga=H.frage()?.name;document.getElementById('npcNext').click();
    S.events.push('liga-raetsel-0');G.initArenaPuzzle(7);await H.laufe(H.weg(G.hierTrainers()[0]));aus.ligaKampf=S.mode;await H.verlieren();H.vorTuer();await H.durchTuer();aus.ligaDanach=H.frage()?.name;
    document.getElementById('npcNext').click();aus.ligaOrt=[S.loc,S.px,S.py];
    // Kraterhalle: auf der letzten Lavaplatte vor Korr verloren. Die Rückkehr darf nicht in die Glut führen
    H.stadt(4,2);await H.durchTuer();S.px=6;S.py=4;G.wfx.t=Math.ceil(G.wfx.t/8)*8;while(G.tideWet(G.tileAt(6,4)))G.wfx.t+=1;
    await G.movePlayer(0,-1);aus.korr=[S.battle?.trainer?.name,G.tileAt(6,4)];S.team.forEach(m=>m.hp=0);await G.loseBattle();document.getElementById('btnContinue').click();await H.ruhe(1);
    H.laden();H.vorTuer();await H.durchTuer();document.getElementById('npcNext').click();
    for(let i=0;i<9;i++){G.wfx.t+=1;G.checkTideCatch();}aus.lava=[S.loc,S.px,S.py,G.lavaKalt()];
    // Steuerkreuz an der Tür festgehalten und mit dem anderen Daumen bestätigt: kein Kampf
    H.stadt(2,1);await H.durchTuer();w=H.weg(G.hierTrainers()[1]);await H.laufe(w.slice(0,-1));S.facing=[0,-1];G.gotoLoc('stadt',2,G.SPAWN_SUED);H.vorTuer();
    const hoch=document.querySelector('.dpad [data-dir="up"]'),druck=(q,art)=>q.dispatchEvent(new PointerEvent(art,{bubbles:true,cancelable:true,isPrimary:true,button:0,pointerId:1}));
    druck(hoch,'pointerdown');await H.ruhe(700);aus.gehalten=H.offen();druck(document.getElementById('btnConfirm'),'pointerdown');await H.ruhe(900);aus.danach=[S.mode,S.loc,S.px,S.py];druck(hoch,'pointerup');
    // Alter Spielstand ohne das Feld
    H.stadt(2,1);const alt=JSON.parse(JSON.stringify(G.snapshot()));delete alt.hallenstand;G.applySave(alt);G.enterWorld();H.vorTuer();await H.durchTuer();aus.alt=[H.offen(),S.loc];
    // Kaputte Angaben dürfen nie ein gesperrtes Feld oder eine Ausnahme ergeben
    const muell=[null,[],'x',7,{},{2:null},{2:{}},{2:{px:3,py:3}},{2:{px:3,py:3,puzzle:{kind:'schleuse',plan:2,voll:[1,2]}}},{2:{px:0,py:0,puzzle:null}},{2:{px:99,py:-1,puzzle:null}},
      {2:{px:3,py:3,blick:'hoch',bei:'<img src=x>',puzzle:{kind:'spiegel',plan:2,bild:[1,1]}}},{2:{px:1.5,py:3}},{9:{px:3,py:3}},{2:{px:8,py:2,bei:'arena-9-9',puzzle:{kind:'schleuse',plan:2,voll:[3,4,5,7,8,10]}}}];
    let n=0;for(const h of muell){H.stadt(2,1);const s=JSON.parse(JSON.stringify(G.snapshot()));s.hallenstand=h;G.applySave(s);G.enterWorld();H.vorTuer();await H.durchTuer();
      if(H.offen()){if(/[<>]/.test(H.frage().ja+H.frage().text))throw Error('HTML in der Frage');document.getElementById('npcNext').click();}
      if(S.loc!=='arena'||G.isBlocked(S.px,S.py)||!S.arenaPuzzle)throw Error('Kaputter Stand '+JSON.stringify(h)+' führt nach '+JSON.stringify(H.ort()));n++;}
    aus.muell=n;
    return aus;
  });
  assert.equal(r.gespeichert,true,'Der Hallenstand steht nicht im Spielstand');assert.equal(r.code,true,'Der Spielcode verliert den Hallenstand');
  assert.deepEqual(r.nachMeister,[false,'arena',10,15]);assert.equal(r.aufgeraeumt,true);
  assert.match(r.liga,/Vala/);assert.equal(r.ligaKampf,'battle');assert.match(r.ligaDanach,/Vala/);assert.deepEqual(r.ligaOrt,['arena',10,15]);
  assert.deepEqual(r.alt,[false,'arena']);
  assert.deepEqual(r.korr,['Wächter Korr','q']);assert.deepEqual(r.lava,['arena',6,4,true],'Die Rückkehr zu Korr endet in der Lava');
  assert.equal(r.gehalten,true);assert.deepEqual(r.danach.slice(0,2),['world','arena'],'Das gehaltene Steuerkreuz startet nach der Rückkehr den Kampf');assert.notDeepEqual(r.danach.slice(2),[10,15]);
  return 'Meister, Liga, alte und '+r.muell+' kaputte Angaben';
}

// 5. Zufall: irgendwo in der Halle hinaus (Reise, Tür, Niederlage, Neuladen) und wieder hinein. Alles muss gleich bleiben
async function zufall(p){
  const r=await p.evaluate(async()=>{
    const S=G.state,D=[[0,-1],[0,1],[-1,0],[1,0]],aus={};let same=12345;const w=()=>(same=Math.imul(same,48271)>>>0)/4294967296;
    for(let a=0;a<7;a++){
      let n=0,fragen=0,schritte=0;const leute=(H.stadt(a,0),S.loc='arena',G.trainerCache=null,G.hierTrainers().length);
      for(let lauf=0;lauf<24;lauf++){
        H.stadt(a,Math.floor(w()*leute));if(a===4&&lauf%2)S.events.push('lava-kalt');
        if(a===2&&lauf%5===4)S.events.push('kueste-trocken');
        await H.durchTuer();
        for(let runde=0;runde<8;runde++){
          const bis=5+Math.floor(w()*60);let d=D[0];
          for(let i=0;i<bis&&S.loc==='arena'&&S.mode==='world';i++){if(w()<.45)d=D[Math.floor(w()*4)];
            if(G.tileAt(S.px+d[0],S.py+d[1])==='D'&&w()<.8)continue;
            const tr=G.trainerAt(S.px+d[0],S.py+d[1]);if(tr&&!G.isDone(tr.key))continue;
            await H.laufe([d]);schritte++;
            if(S.mode==='battle'){S.team.forEach(m=>m.hp=0);break;}}
          let vor=H.ort(),lava=a===4&&!G.lavaKalt()&&'qrs'.includes(G.tileAt(S.px,S.py));
          if(S.mode==='battle'){if(a===2&&S.battle.trainer.istMeister)vor=null;await G.loseBattle();document.getElementById('btnContinue').click();await H.ruhe(1);}
          else if(S.loc==='arena'){if(w()<.25){H.laden();const q=H.ort();q.blick=vor.blick;if(JSON.stringify(q)!==JSON.stringify(vor))throw Error('Laden '+JSON.stringify(vor)+' → '+JSON.stringify(q));S.facing=vor.blick.slice();}
            G.gotoLoc('stadt',a,G.SPAWN_SUED,'Reise');}
          else vor=null;   // durch die Tür
          if(w()<.3)H.laden();
          H.vorTuer();await H.durchTuer();const f=H.offen();
          if(f){fragen++;document.getElementById('npcNext').click();await H.ruhe(0);}
          if(S.loc!=='arena'||G.isBlocked(S.px,S.py))throw Error('Halle '+(a+1)+': gesperrt bei '+[S.px,S.py]);
          const nach=H.ort();if(a===4)nach.puzzle=vor&&(vor.puzzle=null);
          if(vor&&f&&!lava&&JSON.stringify(nach)!==JSON.stringify(vor))throw Error('Halle '+(a+1)+': '+JSON.stringify(vor)+' wird '+JSON.stringify(nach));
          if(vor&&!f&&!lava&&Math.abs(vor.px-10)+Math.abs(vor.py-15)>6)throw Error('Halle '+(a+1)+': keine Frage für '+JSON.stringify(vor));
          n++;
        }
      }
      aus[G.ARENA_NAMES[a]]=n+'/'+fragen+'/'+schritte;
    }
    return aus;
  });
  return 'Zufällig hinaus und hinein (Besuche/Fragen/Schritte) · '+JSON.stringify(r);
}

async function pruefen(){
  const b=await los();
  try{
    for(const teil of [niederlagen,alleStellungen,hinausgehen,grenzen,zufall]){
      if(process.argv[3]&&process.argv[3]!==teil.name)continue;
      const p=await auf(b,{url:URL});
      await p.evaluate(()=>{G.saveGame=()=>Promise.resolve(true);});
      await p.evaluate(helfer);
      try{
        const text=await teil(p);
        assert.deepEqual(p.meldungen,[]);
        console.log('OK ·',text);
      }catch(e){console.error('FEHLER ·',teil.name,'·',e.message.split('\n').slice(0,6).join(' / ').slice(0,700));process.exitCode=1;}
      await p.close();
    }
  }finally{await b.close();}
}
pruefen();
