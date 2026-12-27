const {los,auf}=require('./start.js');(async()=>{const b=await los();
for(const [n,w,h,d] of [['se',375,553,2],['14',390,664,3],['max',430,739,3],['quer',844,340,3],['pc',1280,800,1]]){
  const p=await auf(b,{w,h,d,titel:true});
  await p.evaluate(()=>{localStorage.clear();const S=G.state;S.team=[G.makeMonster('flamko',12)];S.starter='flamko';S.loc='stadt';S.area=1;S.px=10;S.py=11;return G.saveGame(true);});
  await p.reload();await p.waitForFunction(()=>window.G);await p.evaluate(()=>G.finishIntro());await p.waitForTimeout(900);
  const r=await p.evaluate(()=>{const s=document.getElementById('screen-title'),B=[...s.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent.trim().slice(0,24)+' '+Math.round(b.getBoundingClientRect().height));return{scroll:s.scrollHeight>s.clientHeight+1,hoehe:[s.scrollHeight,s.clientHeight],B};});
  console.log(n,JSON.stringify(r));await p.screenshot({path:`/tmp/t_${n}.png`});await p.close();
}
await b.close();})();
