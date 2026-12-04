// 5案共通：下固定メニュー5タブと、ダッシュボード以外4タブの中身（見た目は各案のCSSが決める）
const I={dash:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',harvest:'<path d="M12 21V11M12 11c0-4 3-7 8-7 0 4-3 7-8 7zM12 14c0-3-2.5-5.5-7-5.5 0 3 2.5 5.5 7 5.5z"/>',
apply:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',swap:'<path d="M4 8h14l-4-4M20 16H6l4 4"/>',set:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>'};
const ic=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${I[k]}</svg>`;
const TABS=[['dash','ダッシュボード'],['harvest','収穫'],['apply','申し込み'],['swap','交換'],['set','設定']];

const V={
harvest:()=>`<h2 class="ttl">収穫</h2><p class="lead">自動で回すジョブ ${D.jobs.filter(j=>j.on).length}/${D.jobs.length}本が稼働中</p>
<section class="sec"><h3>自動化ジョブ</h3>${D.jobs.map((j,i)=>`<div class="row job${j.ok?'':' ng'}"><div class="m"><b>${j.name}</b><small>${j.at}・前回 ${j.last}・<span class="st">${j.got}</span></small></div><label class="tog"><input type="checkbox" ${j.on?'checked':''} aria-label="${j.name}"><i></i></label></div>`).join('')}</section>
<section class="sec"><h3>実行ログ</h3>${D.log.map(([t,w,r,ok])=>`<div class="row log${ok?'':' ng'}"><time>${t}</time><span class="m">${w}</span><b class="st">${r}</b></div>`).join('')}</section>`,
apply:()=>`<h2 class="ttl">申し込み</h2><p class="lead">入会・開設の特典は合計 ${n(D.offers.reduce((s,o)=>s+o.bonus,0))}pt 分</p>
<section class="sec"><h3>おすすめ案件</h3>${D.offers.filter(o=>o.st==='未申込').map(o=>`<div class="row offer"><div class="m"><b>${o.name}</b><small>還元率 ${o.rate}</small></div><div class="num">+${n(o.bonus)}<small>pt</small></div><button class="btn">申し込む</button></div>`).join('')}</section>
<section class="sec"><h3>申し込み状況</h3>${D.offers.filter(o=>o.st!=='未申込').map(o=>`<div class="row"><div class="m"><b>${o.name}</b><small>特典 ${n(o.bonus)}pt・還元率 ${o.rate}</small></div><span class="chip">${o.st}</span></div>`).join('')}</section>`,
swap:()=>`<h2 class="ttl">交換</h2><p class="lead">期限が来る前に使い道を決めておく</p>
<section class="sec"><h3>失効分の充当提案</h3>${D.fill.map(f=>`<div class="row fill"><div class="m"><b>${P(f.p).short} ${n(f.amt)}${P(f.p).unit}</b><small>${f.how}</small></div><span class="chip warn">${f.by}まで</span></div>`).join('')}</section>
<section class="sec"><h3>交換ルートとレート</h3>${D.routes.map(r=>`<div class="row route"><div class="m"><b>${r.from} → ${r.to}</b><small>${r.rate}・${r.note}</small></div><div class="num">${r.val.toFixed(2)}<small>円/pt</small></div></div>`).join('')}</section>`,
set:()=>`<h2 class="ttl">設定</h2>
<section class="sec"><h3>申し込み用プロフィール</h3>${D.profile.map(([k,v])=>`<div class="row kv"><span class="k">${k}</span><span class="m">${v}</span></div>`).join('')}</section>
<section class="sec"><h3>アカウント連携メモ</h3>${D.links.map(([a,b,c])=>`<div class="row"><div class="m"><b>${a}</b><small>${b}・${c}</small></div></div>`).join('')}</section>
<section class="sec"><h3>通知</h3>${D.notif.map(([k,on])=>`<div class="row"><span class="m">${k}</span><label class="tog"><input type="checkbox" ${on?'checked':''} aria-label="${k}"><i></i></label></div>`).join('')}</section>`};
function go(t){document.querySelectorAll('#nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.t===t?'page':'false'));
 const m=document.getElementById('main');m.dataset.tab=t;m.innerHTML=t==='dash'?DASH():V[t]();scrollTo(0,0);history.replaceState(0,'','#'+t)}
document.body.insertAdjacentHTML('beforeend',`<nav id="nav">${TABS.map(([k,l])=>`<button data-t="${k}">${ic(k)}<span>${l}</span></button>`).join('')}</nav>`);
document.getElementById('nav').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.t)};
go((location.hash.slice(1)in V)?location.hash.slice(1):'dash');
addEventListener('hashchange',()=>{const t=location.hash.slice(1);if(t==='dash'||t in V)go(t)});
