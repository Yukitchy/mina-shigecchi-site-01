// カード配置5案の実測と撮影。python3 -m http.server 8795 で配信中に node tools/cards-check.js
const {chromium,webkit}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const fs=require('fs'),B='http://localhost:8795/';
(async()=>{let bad=0;const ok=(c,m)=>{if(!c){console.log('❌ '+m);bad++}},M={};
for(const [eng,w] of [['chrome',390],['chrome',360]]){
 const b=eng==='webkit'?await webkit.launch():await chromium.launch({channel:'chrome'});
 for(const k of [0,1,2,3,4,5]){const tag=`${eng}${w} 案${k}`,sel=k?'.g .c':'.grid .cd';
  const p=await b.newPage({viewport:{width:w,height:844},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(B+(k?`cards/${k}/`:'app/'));await p.waitForSelector(sel);await p.evaluate(()=>document.fonts.ready);
  const r=await p.evaluate(s=>{const c=[...document.querySelectorAll(s)];
   const cut=c.flatMap(e=>[...e.querySelectorAll('*')].filter(x=>x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).textOverflow!=='ellipsis'||x.getBoundingClientRect().right>e.getBoundingClientRect().right+0.5).map(x=>x.textContent.slice(0,12)));
   const ell=c.flatMap(e=>[...e.querySelectorAll('*')].filter(x=>getComputedStyle(x).textOverflow==='ellipsis'&&x.scrollWidth>x.clientWidth).map(x=>x.textContent));
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).length;
   const g=c[0].parentElement.getBoundingClientRect();
   return {n:c.length,yen:c.some(e=>e.textContent.includes('≒')),card:Math.round(Math.max(...c.map(e=>e.getBoundingClientRect().height))),grid:Math.round(g.height),cut,ell,small,ov:document.documentElement.scrollWidth>innerWidth,
    hot:c.filter(e=>e.classList.contains('hot')).map(e=>e.textContent),url:location.pathname}},sel);
  ok(r.n===8,`${tag} 8件`);if(k){ok(!r.yen,`${tag} ≒が残っている`);ok(r.hot.length===4&&r.hot[0].includes('あと6日')&&r.hot[0].includes('380pt失効'),`${tag} 黄色4件・メルカリ先頭`)}
  ok(!r.cut.length,`${tag} はみ出し ${r.cut}`);ok(!r.ell.length,`${tag} …で切れた ${r.ell}`);ok(!r.small,`${tag} 12px未満 ${r.small}`);ok(!r.ov,`${tag} 横スクロール`);ok(!errs.length,`${tag} JSエラー ${errs}`);
  if(k){await p.click('#nav button[data-t=harvest]');await p.waitForTimeout(100);ok((await p.evaluate(()=>location.pathname)).includes('/cards/'),`${tag} タブでURLが本番へ飛んだ`)}
  if(eng==='chrome'&&w===390){M[k]={card:r.card,grid:r.grid};if(k)await p.click('#nav button[data-t=dash]');await p.waitForTimeout(100);await p.screenshot({path:`shots/cards/${k}.png`})}
  console.log(tag,`card ${r.card}px grid ${r.grid}px`);await p.close()}
 await b.close()}
fs.writeFileSync('shots/cards/m.json',JSON.stringify(M));console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
