// 本番 app/ を実ブラウザで確かめて撮る。node tools/check-app.js（:8795で配信中に。U=公開URLも可）
const {chromium,webkit}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8795/app/',T=['dash','harvest','apply','swap','set'];
(async()=>{let bad=0;const ok=(c,m)=>{if(!c){console.log('❌ '+m);bad++}};
for(const [eng,w,h] of [['chrome',390,844],['chrome',360,740]]){
 const b=eng==='webkit'?await webkit.launch():await chromium.launch({channel:'chrome'});const tag=`${eng}${w}`;
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U);await p.waitForSelector('.grid .cd');
 ok(await p.$$eval('.cd',e=>e.length)===8,`${tag} カード8枚`);
 ok(JSON.stringify(await p.$$eval('.cd.hot .nm',e=>e.map(x=>x.textContent)))===JSON.stringify(['メルペイ／メルカリポイント','楽天ポイント','ANAマイレージクラブ','WAON POINT']),`${tag} 黄色=30日以内4件が期限順`);
 ok((await p.textContent('.hd .tot .num'))==='¥53,397',`${tag} 合計 ${await p.textContent('.hd .tot .num')}`);
 await p.click('[data-about]');await p.waitForTimeout(150);ok(await p.$eval('#about',d=>d.open),`${tag} ？でポップアップが開く`);
 const ab=await p.textContent('#about');ok(['残高','有効期限','自動収穫','失効','申し込み','規約で禁止'].every(k=>ab.includes(k))&&(await p.$$eval('#about .svc span',e=>e.length))===8,`${tag} ポップアップの中身`);
 if(w===390)await p.screenshot({path:`shots/app/${tag}-about.png`});
 await p.click('#about [data-close]');await p.waitForTimeout(100);ok(!(await p.$eval('#about',d=>d.open)),`${tag} 閉じるで閉じる`);
 await p.click('[data-about]');await p.keyboard.press('Escape');await p.waitForTimeout(100);ok(!(await p.$eval('#about',d=>d.open)),`${tag} Escで閉じる`);
 // カード→使い道シート→公式リンク（全8枚。期限が近い2件はすぐ使える先頭）
 for(const id of await p.$$eval('.cd',e=>e.map(x=>x.dataset.pt))){await p.click(`.cd[data-pt=${id}]`);await p.waitForTimeout(150);
  const s=await p.evaluate(()=>{const d=document.querySelector('#about');return {open:d.open,h:d.querySelector('h2').textContent,ex:d.querySelector('.exl').textContent,
   a:[...d.querySelectorAll('.use a')].map(a=>[a.href,a.target,a.textContent.trim()]),r:d.querySelector('.use').getBoundingClientRect().right<=innerWidth}});
  ok(s.open&&s.a.length>=2&&s.a.every(([h,t])=>h.startsWith('https://')&&t==='_blank')&&s.r,`${tag} ${id} シートと公式リンク ${s.a.length}本`);
  if(id==='mercari'||id==='rakuten'){ok(s.ex.includes(id==='mercari'?'あと6日':'あと11日')&&s.a[0][2].includes('すぐ使える'),`${tag} ${id} 失効表示とすぐ使える先頭`);
   if(w!==360)await p.screenshot({path:`shots/app/${tag}-sheet-${id}.png`});
   const [np]=await Promise.all([p.context().waitForEvent('page'),p.click('#about .use a >> nth=0')]);await np.waitForURL(/^https/,{timeout:20000}).catch(()=>{});await np.waitForLoadState('domcontentloaded').catch(()=>{});
   ok(np.url().startsWith(s.a[0][0].slice(0,20)),`${tag} ${id} 公式リンクが開く ${np.url()}`);console.log(`  ${tag} ${id} → ${await np.title()}`);await np.close()}
  await p.keyboard.press('Escape');await p.waitForTimeout(100);ok(!(await p.$eval('#about',d=>d.open)),`${tag} ${id} 閉じる`)}
 for(const t of T){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(150);
  ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page'&&(await p.$eval('#main',m=>m.children.length))>0,`${tag} ${t} タブ切り替え`);
  const g=await p.evaluate(()=>{scrollTo(0,1e6);const nv=document.querySelector('#nav').getBoundingClientRect();
   const small=[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10));
   const last=[...document.querySelectorAll('#main *')].reduce((m,e)=>Math.max(m,e.getBoundingClientRect().bottom),0);
   return {fix:innerHeight-nv.bottom<=24&&nv.bottom<=innerHeight,cut:[...document.querySelectorAll('#nav span')].some(s=>s.scrollWidth>s.parentElement.clientWidth),ov:document.documentElement.scrollWidth>innerWidth,small,hid:last>nv.top+1}});
  ok(g.fix,`${tag} ${t} メニュー下固定`);ok(!g.cut,`${tag} ${t} タブ名欠け`);ok(!g.ov,`${tag} ${t} 横はみ出し`);ok(!g.small.length,`${tag} ${t} 12px未満 ${g.small}`);ok(!g.hid,`${tag} ${t} 最後の行が隠れる`);
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(80);if(w!==360)await p.screenshot({path:`shots/app/${tag}-${t}.png`,fullPage:t!=='dash'||w===1280})}
 ok(!errs.length,`${tag} JSエラー ${errs}`);await b.close()}
// PC幅（案5 ウィジェット分割）: 実データ・帯・タブ・シート・はみ出し、最後にスマホ幅へ戻して元に戻るか
for(const [w,h] of [[1440,900],[1280,800]]){const b=await chromium.launch({channel:'chrome'});const tag=`pc${w}`;
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U);await p.waitForSelector('.mg .mc');
 ok((await p.textContent('#bar .tot .num'))==='¥53,397',`${tag} 合計 ${await p.textContent('#bar .tot .num')}`);
 ok(await p.$$eval('.mc',e=>e.length)===8,`${tag} サービス8件`);
 const hot=await p.$$eval('.mc.hot',e=>e.map(x=>x.querySelector('.num').textContent+'|'+x.querySelector('.x').textContent));console.log('  '+tag,hot.join(' / '));
 ok(JSON.stringify(hot)===JSON.stringify(['2,305pt|あと6日380pt失効','12,480pt|あと11日1,850pt失効','18,600マイル|あと27日2,400マイル失効','1,742pt|あと27日1,742pt失効']),`${tag} 黄色4件の数字と期限`);
 ok(await p.$$eval('#bar #nav button',e=>e.length)===5,`${tag} 上の帯にタブ5つ`);
 await p.click('.mc[data-pt=mercari]');await p.waitForTimeout(150);ok(await p.$eval('#about',d=>d.open&&d.textContent.includes('あと6日')),`${tag} メルペイのシート`);await p.keyboard.press('Escape');await p.waitForTimeout(100);
 await p.screenshot({path:`shots/app/${tag}-dash.png`});
 for(const t of T){await p.click(`#nav button[data-t=${t}]`);await p.waitForTimeout(150);
  const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth,small:[...document.querySelectorAll('body *')].filter(e=>e.offsetParent!==null&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim().slice(0,10))}));
  ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page',`${tag} ${t} タブ切り替え`);ok(!g.ov,`${tag} ${t} 横はみ出し`);ok(!g.small.length,`${tag} ${t} 12px未満 ${g.small}`);
  if(w===1440&&t!=='dash')await p.screenshot({path:`shots/app/${tag}-${t}.png`,fullPage:true})}
 for(const [a,t] of [['swap','swap'],['harvest','harvest'],['apply','apply']]){await p.click('#nav button[data-t=dash]');await p.waitForTimeout(100);await p.click(`.wd a[data-go=${a}]`);await p.waitForTimeout(150);ok(await p.getAttribute(`#nav button[data-t=${t}]`,'aria-current')==='page',`${tag} ウィジェットのリンク→${t}`)}
 await p.click('#nav button[data-t=dash]');await p.setViewportSize({width:390,height:844});await p.waitForTimeout(300);
 ok(!(await p.$('#bar'))&&(await p.$$eval('.grid .cd',e=>e.length))===8&&(await p.textContent('.hd .tot .num'))==='¥53,397',`${tag}→390 スマホ表示に戻る`);
 ok(!errs.length,`${tag} JSエラー ${errs}`);await b.close()}
console.log(bad?`❌ ${bad}件`:'✅ 全項目OK');process.exit(bad?1:0)})();
