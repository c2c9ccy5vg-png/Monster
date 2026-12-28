// Wie in LIESMICH.md mit der Testkopie aus haken_alle.py starten.
const {los,auf,nach}=require('./start.js');
const assert=require('node:assert/strict');

async function pruefen(){
  const b=await los();
  try{
    const p=await auf(b);
    const vorMilo=defeated=>nach(p,'proroute',0,13,10,null,{defeated,facing:[0,-1]});
    const dialog=p.locator('#npcBox');
    const bestaetigen=p.locator('#btnConfirm');
    const oben=p.locator('.dpad [data-dir="up"]');
    const status=()=>p.evaluate(()=>[G.state.mode,G.state.battle?.rematch??null,G.dialogAktiv]);

    await vorMilo(['pro-0']);
    const vorher=await p.evaluate(()=>G.snapshot());
    await oben.dispatchEvent('pointerdown');
    await p.waitForTimeout(540);  // mehrere Wiederholungen des Steuerkreuzes
    await oben.dispatchEvent('pointerup');
    await p.keyboard.press('ArrowUp');
    assert.deepEqual(await status(),['world',null,false]);
    assert.match(await p.locator('#worldHint').innerText(),/Revanche/);
    await bestaetigen.tap();
    assert.match(await dialog.innerText(),/Wanderer Milo/);
    await p.locator('#rematchBack').tap();
    assert.deepEqual(await p.evaluate(()=>G.snapshot()),vorher);
    await p.keyboard.down('Enter');
    await p.keyboard.down('Enter');  // Tastenwiederholung darf keinen Kampf starten
    await p.keyboard.up('Enter');
    assert.deepEqual(await status(),['world',null,true]);
    await p.keyboard.press('Escape');
    assert.equal(await dialog.isVisible(),false);
    await bestaetigen.tap();
    await p.keyboard.press('ArrowLeft');
    assert.deepEqual(await status(),['world',null,false]);
    assert.equal(await p.evaluate(()=>G.state.px),12);

    await vorMilo(['pro-0']);
    await p.keyboard.press('Enter');
    await p.locator('#npcNext').tap();
    assert.deepEqual(await status(),['battle',true,false]);
    assert.equal(await p.evaluate(()=>G.state.battle.trainer.key),'pro-0');
    await vorMilo([]);
    await oben.tap();
    assert.deepEqual(await status(),['battle',false,false]);
    assert.deepEqual(p.meldungen,[]);
    console.log('OK · Erstkampf, Zusammenstoß, Abbruch, Weitergehen und Revanche');
  }finally{await b.close();}
}
pruefen().catch(e=>{console.error(e);process.exitCode=1;});
