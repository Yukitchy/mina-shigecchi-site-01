// 本番 app/ を実ブラウザで確かめて撮る。node tools/check-app.js（:8795で配信中に。U=公開URLも可）
const {chromium,webkit}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8795/app/',T=['dash','harvest','apply','swap','set'];
(async()=>{let bad=0;const ok=(c,m)=>{if(!c){console.log('❌ '+m);bad++}};
for(const [eng,w,h] of [['chrome',390,844],['chrome',360,740],['chrome',1280,800]]){
 const b=eng==='webkit'?await webkit.launch():await chromium.launch({channel:'chrome'});const tag=`${eng}${w}`;
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U);await p.waitForSelector('.grid .cd');
 ok(await p.$$eval('.cd',e=>e.length)===8,`${tag} カード8枚`);
 ok(JSON.stringify(await p.$$eval('.cd.hot .nm',e=>e.map(x=>x.textContent)))===JSON.stringify(['メルペイ／メルカリポイント','楽天ポイント','ANAマイレージクラブ','WAON POINT']),`${tag} 黄色=30日以内4件が期限順`);
 ok((await p.textContent('.hd .tot .num'))==='¥53,397',`${tag} 合計 ${await p.textContent('.hd .tot .num')}`);
 await p.click('.help');await p.waitForTimeout(150);ok(await p.$eval('#about',d=>d.open),`${tag} ？でポップアップが開く`);
 const ab=await p.textContent('#about');ok(['残高','有効期限','自動収穫','失効','申し込み','規約で禁止'].every(k=>ab.includes(k))&&(await p.$$eval('#about .svc span',e=>e.length))===8,`${tag} ポップアップの中身`);
 if(w===390)await p.screenshot({path:`shots/app/${tag}-about.png`});
 await p.click('#about [data-close]');await p.waitForTimeout(100);ok(!(await p.$eval('#about',d=>d.open)),`${tag} 閉じるで閉じる`);
 await p.click('.help');await p.keyboard.press('Escape');await p.waitForTimeout(100);ok(!(await p.$eval('#about',d=>d.open)),`${tag} Escで閉じる`);
 for(const t of T){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(150);
  ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page'&&(await p.$eval('#main',m=>m.children.length))>0,`${tag} ${t} タブ切り替え`);
  const g=await p.evaluate(()=>{scrollTo(0,1e6);const nv=document.querySelector('#nav').getBoundingClientRect();
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10));
   const last=[...document.querySelectorAll('#main *')].reduce((m,e)=>Math.max(m,e.getBoundingClientRect().bottom),0);
   return {fix:innerHeight-nv.bottom<=24&&nv.bottom<=innerHeight,cut:[...document.querySelectorAll('#nav span')].some(s=>s.scrollWidth>s.parentElement.clientWidth),ov:document.documentElement.scrollWidth>innerWidth,small,hid:last>nv.top+1}});
  ok(g.fix,`${tag} ${t} メニュー下固定`);ok(!g.cut,`${tag} ${t} タブ名欠け`);ok(!g.ov,`${tag} ${t} 横はみ出し`);ok(!g.small.length,`${tag} ${t} 12px未満 ${g.small}`);ok(!g.hid,`${tag} ${t} 最後の行が隠れる`);
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(80);if(w!==360)await p.screenshot({path:`shots/app/${tag}-${t}.png`,fullPage:t!=='dash'||w===1280})}
 ok(!errs.length,`${tag} JSエラー ${errs}`);await b.close()}
console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
