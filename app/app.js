// しげっち本番（案4 カード一覧グリッド型）。数字は全部 data.json から。円換算は pts[].yen（ANAのみ1.5）
const I={dash:'<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',harvest:'<path d="M12 21V11M12 11c0-4 3-7 8-7 0 4-3 7-8 7zM12 14c0-3-2.5-5.5-7-5.5 0 3 2.5 5.5 7 5.5z"/>',
apply:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',swap:'<path d="M4 8h14l-4-4M20 16H6l4 4"/>',set:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>'};
const TABS=[['dash','ダッシュボード'],['harvest','収穫'],['apply','申し込み'],['swap','交換'],['set','設定']];
const STEPS=['申込済み','条件達成待ち','付与済み'];
const $=s=>document.querySelector(s),n=v=>v.toLocaleString('ja-JP');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let D,tab;
const yen=p=>Math.round(p.bal*p.yen),P=id=>D.pts.find(p=>p.id===id);
const days=s=>s?Math.round((new Date(s)-new Date(D.today))/864e5):null;
const md=s=>{const[,m,d]=s.split('-');return +m+'/'+ +d};

const V={
dash(){const soon=D.pts.filter(p=>p.exp).sort((a,b)=>days(a.exp)-days(b.exp)),done=D.tasks.filter(t=>t.done).length,on=D.jobs.filter(j=>j.on).length,ng=D.jobs.filter(j=>j.on&&!j.ok).length;
 return `<header class="hd"><img class="logo" src="img/lockup.png" alt="しげっち" width="114" height="34"><div class="tot"><p>合計（円換算）</p><div class="num">¥${n(D.pts.reduce((s,p)=>s+yen(p),0))}</div></div><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></header>
<div class="st2"><a href="#harvest"><p>今日の収穫</p><b>${done}/${D.tasks.length}</b><div class="pg"><i style="width:${done/D.tasks.length*100}%"></i></div></a><a href="#harvest"><p>自動収穫</p><b>${on}本稼働</b><p class="warn">${ng?ng+'本が要確認':'すべて正常'}</p></a></div>
<div class="gh">${D.pts.length}サービス<span>期限が近い順</span></div>
<div class="g">${[...soon,...D.pts.filter(p=>!p.exp)].map(p=>{const d=days(p.exp),hot=d!==null&&d<=30,
  lg=s=>p.logo?`<img class="lg" src="${esc(p.logo)}" alt="" width="${s}" height="${s}" style="width:${s}px;height:${s}px">`:'',
  bal=`<div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div>`,
  nm=esc(p.name).split('／').map(s=>`<span style="display:inline-block;max-width:100%">${s.replace(/^([A-Za-z]+)(?=[^\x00-\x7F])/,'$1</span><span style="display:inline-block;max-width:100%">')}</span>`).join('／'),
  ex=`<div class="ex">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:`<span>${d===null?'期限なし':md(p.exp)+'まで'}</span>`}</div>`;
  return `<button class="c${hot?' hot':d===null?' calm':''}" data-pt="${p.id}" aria-haspopup="dialog">${`<div class="bd">${hot?`<span>あと${d}日</span><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:`<span>${d===null?'期限なし':md(p.exp)+'まで'}</span>`}</div><div class="nm"><p>${nm}</p>${lg(26)}</div><div class="nr">${bal}<span class="yen">≒ ¥${n(yen(p))}</span></div>`}<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>`}).join('')}</div>`},
harvest:()=>`<h2 class="ttl">収穫</h2><p class="lead">自動で回すジョブ ${D.jobs.filter(j=>j.on).length}/${D.jobs.length}本が稼働中</p>
<section class="sec"><h3>自動化ジョブ</h3>${D.jobs.map((j,i)=>`<div class="row job${j.ok?'':' ng'}${j.on?'':' off'}"><div class="m"><b>${esc(j.name)}</b><small>${esc(j.at)}・前回 ${esc(j.last)}・<span class="st">${esc(j.got)}</span></small><small>次回 ${j.on?esc(j.next||'—'):'お休み中'}</small></div><label class="tog"><input type="checkbox" data-job="${i}" ${j.on?'checked':''} aria-label="${esc(j.name)}"><i></i></label></div>`).join('')}</section>
<section class="sec"><h3>実行ログ</h3>${D.log.map(l=>`<div class="row log${l.ok?'':' ng'}"><time>${esc(l.t)}</time><span class="m">${esc(l.w)}</span><b class="st">${esc(l.r)}</b></div>`).join('')}</section>`,
apply:()=>`<h2 class="ttl">申し込み</h2><p class="lead">入会・開設の特典は合計 ${n(D.offers.reduce((s,o)=>s+o.bonus,0))}pt 分</p>
<section class="sec"><h3>おすすめ案件</h3>${D.offers.map((o,i)=>[o,i]).filter(([o])=>o.st==='未申込').map(([o,i])=>`<div class="row offer"><div class="m"><b>${esc(o.name)}</b><small>還元率 ${esc(o.rate)}</small></div><div class="num">+${n(o.bonus)}<small>pt</small></div><button class="btn" data-apply="${i}">申し込む</button></div>`).join('')||'<p class="lead">いまは新しい案件はありません</p>'}</section>
<section class="sec"><h3>申し込み状況</h3>${D.offers.filter(o=>o.st!=='未申込').map(o=>{const k=STEPS.indexOf(o.st);return `<div class="row stp"><div class="m"><b>${esc(o.name)}</b><small>特典 ${n(o.bonus)}pt・還元率 ${esc(o.rate)}</small></div><ol>${STEPS.map((s,j)=>`<li class="${j<k?'on':j===k?'now':''}"${j===k?' aria-current="step"':''}>${s}</li>`).join('')}</ol></div>`}).join('')}</section>`,
swap:()=>`<h2 class="ttl">交換</h2><p class="lead">期限が来る前に使い道を決めておく</p>
<section class="sec"><h3>失効分の充当提案</h3>${D.fill.map(f=>`<div class="row fill"><div class="m"><b>${esc(P(f.p).short)} ${n(f.amt)}${esc(P(f.p).unit)}</b><small>${esc(f.how)}</small></div><span class="chip warn">${esc(f.by)}まで</span></div>`).join('')}</section>
<section class="sec"><h3>交換ルートとレート</h3>${[...D.routes].sort((a,b)=>b.val-a.val).map(r=>`<div class="row route"><div class="m"><b>${esc(r.from)} → ${esc(r.to)}</b><small>${esc(r.rate)}・${esc(r.note)}</small></div><div class="num">${r.val.toFixed(2)}<small>円/pt</small></div></div>`).join('')}</section>`,
set:()=>`<h2 class="ttl">設定</h2>
<section class="sec"><h3>申し込み用プロフィール</h3>${D.profile.map(([k,v])=>`<div class="row kv"><span class="k">${esc(k)}</span><span class="m">${esc(v)}</span></div>`).join('')}</section>
<section class="sec"><h3>アカウント連携メモ</h3>${D.links.map(([a,b,c])=>`<div class="row"><div class="m"><b>${esc(a)}</b><small>${esc(b)}・${esc(c)}</small></div></div>`).join('')}</section>
<section class="sec"><h3>通知</h3>${D.notif.map(([k,on],i)=>`<div class="row"><span class="m">${esc(k)}</span><label class="tog"><input type="checkbox" data-notif="${i}" ${on?'checked':''} aria-label="${esc(k)}"><i></i></label></div>`).join('')}</section>`};

function go(t,keep){tab=t;document.querySelectorAll('#nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.t===t?'page':'false'));
 $('#main').innerHTML=V[t]();if(!keep)scrollTo(0,0);history.replaceState(0,'','#'+t)}
function about(){const d=$('#about');
 d.innerHTML=`<div class="in"><div class="top"><img src="img/icon.png" alt=""><h2 id="ab-h">しげっちについて</h2></div>
<p>ためたポイントを取りこぼさないための管理画面です。</p>
<ul><li>ポイントの残高と有効期限をまとめて見る</li><li>自動収穫（毎日のくじやログイン）の実行状況を見る</li><li>失効が近づいたら知らせる</li><li>新しいポイント案件を、申し込みから付与まで追う</li></ul>
<h3>対象の${D.pts.length}サービス</h3><div class="svc">${D.pts.map(p=>`<span>${esc(p.name)}</span>`).join('')}</div>
<h3>やらないこと</h3><p class="rule">規約で禁止されている自動化はしません。<br>自動で回すのは、各サービスが認めている操作だけです。</p>
<button class="close" data-close>閉じる</button></div>`;
 d.showModal();d.scrollTop=0}

function sheet(id){const p=P(id),d=days(p.exp),hot=d!==null&&d<=30,f=D.fill.find(x=>x.p===id),dl=$('#about');
 dl.innerHTML=`<div class="in pt"><div class="top">${p.logo?`<img src="${esc(p.logo)}" alt="" width="44" height="44">`:''}<h2 id="ab-h">${esc(p.name)}</h2></div>
<div class="bal"><div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div><span>≒ ¥${n(yen(p))}</span></div>
<p class="exl${hot?' hot':''}">${d===null?esc(p.expNote):`${md(p.exp)}まで${hot?`<b>あと${d}日</b>`:''}・${n(p.expAmt)}${esc(p.unit)}失効（${esc(p.expNote)}）`}</p>
${f?`<p class="rule"><b>おすすめ</b>${esc(f.how)}</p>`:''}
<h3>期限内に使う（公式ページ）</h3><div class="use">${(p.use||[]).map(([t,s,u],i)=>`<a href="${esc(u)}" target="_blank" rel="noopener"><span class="m"><b>${esc(t)}${hot&&!i?'<em>すぐ使える</em>':''}</b><small>${esc(s)}</small></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></a>`).join('')}</div>
<button class="close" data-close>閉じる</button></div>`;
 dl.showModal();dl.scrollTop=0}

$('#nav').innerHTML=TABS.map(([k,l])=>`<button data-t="${k}"><svg viewBox="0 0 24 24" aria-hidden="true">${I[k]}</svg><span>${l}</span></button>`).join('');
$('#nav').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.t)};
const reload=()=>{document.body.classList.add('rl');Promise.all(['./','app.js','app.css','pc.js','pc.css','data.json'].map(u=>fetch(u,{cache:'reload'}).catch(()=>0))).finally(()=>location.replace(location.pathname+'?r='+Date.now()+location.hash))}; // キャッシュを取り直してから読み込み直す
document.addEventListener('click',e=>{const g=k=>e.target.closest(`[data-${k}]`);let x;
 if(g('reload'))return reload();
 if(g('about'))return about();
 if(x=g('pt'))return sheet(x.dataset.pt);
 if(g('close')||e.target===$('#about'))return $('#about').close();
 if(x=g('apply')){D.offers[x.dataset.apply].st='申込済み';go('apply',1)}}); // ponytail: 申込状態は画面内だけ。保存先ができたらそこへ書く
document.addEventListener('change',e=>{const x=e.target;
 if(x.dataset.job){D.jobs[x.dataset.job].on=x.checked;go('harvest',1)}
 if(x.dataset.notif)D.notif[x.dataset.notif][1]=x.checked});
addEventListener('hashchange',()=>{const t=location.hash.slice(1);if(t in V&&t!==tab)go(t)});
fetch('data.json',{cache:'no-cache'}).then(r=>r.json()).then(j=>{D=j;go(location.hash.slice(1)in V?location.hash.slice(1):'dash')})
 .catch(()=>{$('#main').innerHTML='<p class="lead" style="padding-top:40px">データを読み込めませんでした。再読み込みしてください。</p>'});
