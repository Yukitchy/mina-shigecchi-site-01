# PC幅レイアウト5案。python3 tools/pc.py → pc/1〜5/index.html と pc/index.html（ボード）
# 各案は本番 app/ の app.css・app.js・data.json を <base> でそのまま読み、1024px以上のときだけ上書きする（本番もスマホ表示も触らない）
# 撮影: python3 -m http.server 8796 → 1440×900 を pc/shots/N.png（0=現行 app/）、og.jpg は pc/index.html の上部 1200×630
import html, os
E = html.escape
U = 'https://yukitchy.github.io/mina-shigecchi-site-01/pc/'
os.makedirs('pc/shots', exist_ok=True)

# 全案共通（1024px以上だけ）: 上の帯 #bar（ロゴ・タブ・合計・更新・？）、他タブは見出し行＋セクションを段組み
COMMON_CSS = '''#bar{display:block;position:sticky;top:0;z-index:9;background:#fff;border-bottom:2px solid var(--ink)}
#bar .bi{display:flex;align-items:center;gap:28px;height:64px;margin:0 auto;padding:0 24px}
#bar #nav{position:static;display:flex;grid-template-columns:none;gap:4px;max-width:none;margin:0;padding:0;border:0;border-radius:0;background:none}
#bar #nav button{flex-direction:row;gap:8px;min-height:40px;padding:0 14px;font-size:14px;letter-spacing:0;border-radius:8px}
#bar #nav svg{width:20px;height:20px}
#bar .tot{margin-left:auto;text-align:right}#bar .tot p{margin:0;font-size:12px;font-weight:700}#bar .tot .num{font-size:22px;font-weight:900;color:var(--g);line-height:1.1}
#bar .acts{display:flex;gap:8px;align-items:center}
#main{max-width:1200px;margin:0 auto;padding:0 24px 56px}
#main:not([data-t=dash]){display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:0 24px;align-content:start}
#main:not([data-t=dash])>.ttl,#main:not([data-t=dash])>.lead{grid-column:1/-1}
.lg{flex:none;border-radius:8px;box-shadow:0 0 0 1px rgba(42,29,17,.14);background:#fff}
.tl{display:block;background:var(--ink);color:#fff;border-radius:12px;padding:14px 16px;text-decoration:none}.tl p{margin:0;font-size:12px;opacity:.8}.tl b{display:block;font:800 24px/1.3 Archivo,sans-serif}
.tl .pg{height:6px;background:#4A3B2C;border-radius:3px;margin-top:6px}.tl .pg i{display:block;height:100%;background:var(--y);border-radius:3px}.tl .warn{color:var(--y);opacity:1}
.pc4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.pc3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.cd{min-height:136px}.pcs .gh{margin-top:0}'''

A = [
(1, '多カラムグリッド',
 '上に横タブの帯を置き、その下に合計・今日の収穫・自動収穫を横3枚、サービスカードを4列で並べる。8件が2段に収まり、スクロールなしで全体を見たい人に向く。',
 '#bar .bi{max-width:1200px}.pcs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}',
 '''const pcDash=()=>{const s=pcSum();return `<div class="pcs"><div class="tl"><p>合計（円換算）</p><b class="num">¥${n(s.total)}</b><p>${D.pts.length}サービス・30日以内に失効 ${s.hot}件</p></div>
<a class="tl" href="#harvest" data-go="harvest"><p>今日の収穫</p><b>${s.done}/${D.tasks.length}</b><div class="pg"><i style="width:${s.done/D.tasks.length*100}%"></i></div></a>
<a class="tl" href="#harvest" data-go="harvest"><p>自動収穫</p><b>${s.on}本稼働</b><p class="warn">${s.ng?s.ng+'本が要確認':'すべて正常'}</p></a></div>
<div class="gh">${D.pts.length}サービス<span>期限が近い順</span></div><div class="pc4">${pcSort().map(pcCard).join('')}</div>`};'''),

(2, 'サイドバー＋メイン',
 '左に幅240pxの縦ナビ（ロゴ・合計・5タブ・更新と？）を固定し、右のメインにカードを3列で並べる。タブを行き来しながら使う人に向き、ナビが常に同じ場所にある。',
 '''#bar{position:fixed;left:0;top:0;bottom:0;width:240px;border-bottom:0;border-right:2px solid var(--ink)}
#bar .bi{flex-direction:column;align-items:stretch;gap:20px;height:100%;max-width:none;padding:24px 20px}
#bar .logo{align-self:flex-start;order:0}#bar .tot{order:1;margin:0;text-align:left;padding:10px 12px;background:var(--bg);border-radius:12px}
#bar #nav{order:2;flex-direction:column}#bar #nav button{justify-content:flex-start;width:100%}
#bar #nav [aria-current=page]{background:var(--y);color:var(--ink)}#bar #nav [aria-current=page] span{box-shadow:none}
#bar .acts{order:3;margin-top:auto}
#main{max-width:1280px;margin:0 0 0 240px;padding:0 32px 56px}
.ttl{padding-top:24px}.pcs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:12px}''',
 '''const pcDash=()=>{const s=pcSum();return `<h2 class="ttl">ダッシュボード</h2><div class="pcs"><a class="tl" href="#harvest" data-go="harvest"><p>今日の収穫</p><b>${s.done}/${D.tasks.length}</b><div class="pg"><i style="width:${s.done/D.tasks.length*100}%"></i></div></a>
<a class="tl" href="#harvest" data-go="harvest"><p>自動収穫</p><b>${s.on}本稼働</b><p class="warn">${s.ng?s.ng+'本が要確認':'すべて正常'}</p></a></div>
<div class="gh">${D.pts.length}サービス<span>期限が近い順</span></div><div class="pc3">${pcSort().map(pcCard).join('')}</div>`};'''),

(3, '失効ヒーロー',
 '30日以内に失効するサービスを上段に大きいカードで並べ、「あと◯日」と失効量をいちばん大きく見せる。それ以外は下段に1行ずつの細いリストにする。まず期限切れを防ぎたい人に向く。',
 '''#bar .bi{max-width:1200px}#bar .tot{display:none}#bar .acts{margin-left:auto}
.strip{display:flex;gap:32px;align-items:baseline;padding:18px 0 14px;font-size:13px;font-weight:700}.strip a{text-decoration:none}.strip b{font:800 18px Archivo,sans-serif;margin-left:6px}.strip .num{color:var(--g)}.strip .w{color:var(--ng)}
.hs{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.hero{display:flex;flex-direction:column;text-align:left;background:var(--y);border:2px solid var(--ink);border-radius:14px;padding:16px 18px 18px;min-height:236px}
.hero .hn{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700}
.hero .dd{display:flex;align-items:baseline;margin-top:14px;line-height:1}.hero .dd small{font-size:18px;font-weight:900}.hero .dd .num{font-size:76px;font-weight:900;margin:0 4px;letter-spacing:-.02em}
.hero .am{margin-top:10px;font-size:16px;font-weight:700}.hero .am b{font-size:30px;font-weight:900;margin-right:3px}
.hero .bl{margin:auto 0 0;padding-top:10px;font-size:12px;font-weight:700}
.ls{background:#fff;border:2px solid var(--ink);border-radius:14px;overflow:hidden}
.ln{display:grid;grid-template-columns:32px minmax(0,1fr) 160px 140px;gap:0 16px;align-items:center;width:100%;border:0;border-top:1px solid #E3DCCD;background:none;text-align:left;padding:10px 18px;font-size:14px;font-weight:700}.ln:first-child{border-top:0}
.ln .num{font-size:18px;font-weight:800;text-align:right}.ln .num small{font-size:12px;margin-left:2px}.ln .x{font-size:13px;opacity:.65;text-align:right}.ln:hover{background:var(--bg)}''',
 '''const pcDash=()=>{const s=pcSum(),L=pcSort().map(pcInfo),H=L.filter(x=>x.hot),R=L.filter(x=>!x.hot);
return `<div class="strip"><span>合計（円換算）<b class="num">¥${n(s.total)}</b></span><a href="#harvest" data-go="harvest">今日の収穫<b>${s.done}/${D.tasks.length}</b></a><a href="#harvest" data-go="harvest">自動収穫<b>${s.on}本稼働</b>${s.ng?`<b class="w">${s.ng}本が要確認</b>`:''}</a></div>
${H.length?`<div class="gh">30日以内に失効<span>${H.length}件・期限が近い順</span></div><div class="hs">${H.map(({p,d})=>`<button class="hero" data-pt="${p.id}" aria-haspopup="dialog"><div class="hn">${pcLg(p,32)}<span>${esc(p.short)}</span></div><div class="dd"><small>あと</small><span class="num">${d}</span><small>日</small></div><div class="am"><b class="num">${n(p.expAmt)}</b>${esc(p.unit)}が失効</div><p class="bl">${md(p.exp)}まで・残高 ${n(p.bal)}${esc(p.unit)}</p></button>`).join('')}</div>`:''}
<div class="gh">それ以外<span>${R.length}件・期限が近い順</span></div><div class="ls">${R.map(({p,d})=>`<button class="ln" data-pt="${p.id}" aria-haspopup="dialog">${pcLg(p,32)}<span>${esc(p.name)}</span><span class="num">${n(p.bal)}<small>${esc(p.unit)}</small></span><span class="x">${d===null?'期限なし':md(p.exp)+'まで'}</span></button>`).join('')}</div>`};'''),

(4, '表形式',
 '8サービスを1枚の表にして、残高・円換算・期限・あと何日・失効量を同じ行で読み比べる。30日以内の行は黄色。数字を上から下へ見比べたい人に向く。',
 '''#bar .bi{max-width:1360px}#bar .tot{display:none}#bar .acts{margin-left:auto}
#main{max-width:1360px}.tw{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:24px;margin-top:24px;align-items:start}
.pn{background:#fff;border:2px solid var(--ink);border-radius:14px;overflow:hidden}
.tb{width:100%;border-collapse:collapse;font-size:14px}.tb th{font-size:12px;font-weight:700;text-align:left;padding:10px 14px;background:var(--bg);border-bottom:2px solid var(--ink);white-space:nowrap}
.tb td{padding:10px 14px;border-top:1px solid #E3DCCD;white-space:nowrap}.tb tbody tr:first-child td{border-top:0}.tb tbody tr{cursor:pointer}
.tb .r{text-align:right}.tb td.r{font-family:Archivo,"Noto Sans JP",sans-serif;font-variant-numeric:tabular-nums;font-weight:800}.tb td.r small{font-size:12px;margin-left:2px;font-family:"Noto Sans JP"}
.tb .lgc{width:48px;padding-right:0}.tb .rb{border:0;background:none;padding:0;font-size:14px;font-weight:700;text-align:left}
.tb tr.hot td{background:var(--y);border-top-color:#E0B21E}.tb tr.hot+tr.hot td{border-top-color:#E0B21E}.tb tr.hot b{background:var(--ink);color:var(--y);padding:1px 7px;border-radius:4px}.tb td.d{font-weight:700}
.tb tr.calm td:not(:first-child){opacity:.7}.tb tr:hover td{background:#EFEADD}.tb tr.hot:hover td{background:#F4C21B}
.sd{display:grid;gap:12px}''',
 '''const pcDash=()=>{const s=pcSum();return `<div class="tw"><div class="pn"><table class="tb"><thead><tr><th></th><th>サービス</th><th class="r">残高</th><th class="r">円換算</th><th>期限</th><th class="r">あと</th><th class="r">失効量</th></tr></thead><tbody>${pcSort().map(p=>{const d=days(p.exp),hot=d!==null&&d<=30;
return `<tr class="${hot?'hot':d===null?'calm':''}" data-pt="${p.id}"><td class="lgc">${pcLg(p,32)}</td><td><button class="rb" data-pt="${p.id}" aria-haspopup="dialog">${esc(p.name)}</button></td><td class="r">${n(p.bal)}<small>${esc(p.unit)}</small></td><td class="r">¥${n(yen(p))}</td><td>${d===null?'なし':md(p.exp)}</td><td class="r">${d===null?'—':hot?`<b>${d}日</b>`:d+'日'}</td><td class="r">${d===null?'—':n(p.expAmt)+'<small>'+esc(p.unit)+'</small>'}</td></tr>`}).join('')}</tbody></table></div>
<aside class="sd"><div class="tl"><p>合計（円換算）</p><b class="num">¥${n(s.total)}</b><p>${D.pts.length}サービス・30日以内に失効 ${s.hot}件</p></div>
<a class="tl" href="#harvest" data-go="harvest"><p>今日の収穫</p><b>${s.done}/${D.tasks.length}</b><div class="pg"><i style="width:${s.done/D.tasks.length*100}%"></i></div></a>
<a class="tl" href="#harvest" data-go="harvest"><p>自動収穫</p><b>${s.on}本稼働</b><p class="warn">${s.ng?s.ng+'本が要確認':'すべて正常'}</p></a></aside></div>`};'''),

(5, 'ウィジェット分割',
 '1画面にサービスカード・自動収穫・申し込み状況・失効分の充当提案を2×2で同時に並べる。タブを移らずに全体を確認したい人に向く。',
 '''#bar .bi{max-width:1360px}#main{max-width:1360px}
.bt{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:16px;margin-top:20px}
.wd{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:14px 16px 8px;min-width:0}
.wd .wh{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:10px;font-size:13px;font-weight:900}.wd .wh span{font-weight:500;font-size:12px}.wd .wh a{color:var(--g);font-weight:700;text-decoration:none}
.mg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;padding-bottom:6px}
.mc{display:block;text-align:left;border:2px solid var(--ink);border-radius:10px;padding:8px 10px 9px;background:#fff;min-width:0}.mc.hot{background:var(--y)}
.mc .t{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:700;line-height:1.2}.mc .t span{min-width:0}
.mc .num{font-size:20px;font-weight:900;line-height:1.15;margin-top:5px;white-space:nowrap}.mc .num small{font-size:12px;margin-left:2px}
.mc .x{font-size:12px;font-weight:700;margin-top:3px;line-height:1.35}.mc .x span{display:block}.mc.hot .x b{background:var(--ink);color:var(--y);padding:0 5px;border-radius:4px}.mc.calm .x{opacity:.6}
.wr{display:flex;align-items:center;gap:12px;padding:8px 0;border-top:1px solid #E3DCCD}.wr:first-of-type{border-top:0}
.wr .m{flex:1;min-width:0}.wr .m b{display:block;font-size:13px;line-height:1.4}.wr .m small{display:block;font-size:12px;opacity:.7;line-height:1.4}.wr .num{font-size:16px;font-weight:800;white-space:nowrap}.wr .num small{font-size:12px;margin-left:2px}
.wr .ng{color:var(--ng);font-weight:700;opacity:1}.wr.off{opacity:.55}''',
 '''const pcDash=()=>{const s=pcSum(),stp=o=>o.st;return `<div class="bt">
<section class="wd"><div class="wh">サービス ${D.pts.length}件<span>期限が近い順</span></div><div class="mg">${pcSort().map(p=>{const d=days(p.exp),hot=d!==null&&d<=30;
return `<button class="mc${hot?' hot':d===null?' calm':''}" data-pt="${p.id}" aria-haspopup="dialog"><div class="t">${pcLg(p,22)}<span>${esc(p.short)}</span></div><div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div><div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:d===null?'期限なし':md(p.exp)+'まで'}</div></button>`}).join('')}</div></section>
<section class="wd"><div class="wh">失効分の充当提案<span><a href="#swap" data-go="swap">交換へ</a></span></div>${D.fill.map(f=>`<div class="wr"><div class="m"><b>${esc(P(f.p).short)} ${n(f.amt)}${esc(P(f.p).unit)}</b><small>${esc(f.how)}</small></div><span class="chip warn">${esc(f.by)}まで</span></div>`).join('')}</section>
<section class="wd"><div class="wh">自動収穫 ${s.on}/${D.jobs.length}本<span>今日の収穫 ${s.done}/${D.tasks.length}・<a href="#harvest" data-go="harvest">収穫へ</a></span></div>${D.jobs.map(j=>`<div class="wr${j.on?'':' off'}"><div class="m"><b>${esc(j.name)}</b><small>${esc(j.at)}・前回 ${esc(j.last)}・<span class="${j.ok?'':'ng'}">${esc(j.got)}</span></small></div>${!j.on?'<span class="chip">お休み</span>':j.ok?'':'<span class="chip warn">要確認</span>'}</div>`).join('')}</section>
<section class="wd"><div class="wh">申し込み状況<span>特典 ${n(D.offers.reduce((a,o)=>a+o.bonus,0))}pt・<a href="#apply" data-go="apply">申し込みへ</a></span></div>${D.offers.map(o=>`<div class="wr"><div class="m"><b>${esc(o.name)}</b><small>還元率 ${esc(o.rate)}</small></div><span class="num">+${n(o.bonus)}<small>pt</small></span><span class="chip${o.st==='未申込'?'':' warn'}">${esc(o.st)}</span></div>`).join('')}</section></div>`};'''),
]

# 全案共通のJS。1024px未満では何もしない（V.dash は本番のまま、#bar は作らない）
COMMON_JS = r'''const mq=matchMedia('(min-width:1024px)');
const pcSort=()=>[...D.pts.filter(p=>p.exp).sort((a,b)=>days(a.exp)-days(b.exp)),...D.pts.filter(p=>!p.exp)];
const pcInfo=p=>{const d=days(p.exp);return{p,d,hot:d!==null&&d<=30}};
const pcLg=(p,s)=>p.logo?`<img class="lg" src="${esc(p.logo)}" alt="" width="${s}" height="${s}" style="width:${s}px;height:${s}px">`:'';
const pcSum=()=>({total:D.pts.reduce((s,p)=>s+yen(p),0),done:D.tasks.filter(t=>t.done).length,on:D.jobs.filter(j=>j.on).length,ng:D.jobs.filter(j=>j.on&&!j.ok).length,hot:D.pts.filter(p=>pcInfo(p).hot).length});
const pcCard=p=>{const{d,hot}=pcInfo(p);return `<button class="cd${hot?' hot':d===null?' calm':''}" data-pt="${p.id}" aria-haspopup="dialog"><div class="nm"><p>${esc(p.name).split('／').map(s=>`<span>${s.replace(/^([A-Za-z]+)(?=[^\x00-\x7F])/,'$1</span><span>')}</span>`).join('／')}</p>${p.logo?`<img src="${esc(p.logo)}" alt="" width="30" height="30">`:''}</div><div class="num">${n(p.bal)}<small>${esc(p.unit)}</small></div><div class="yen">≒ ¥${n(yen(p))}</div><div class="ex">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:d===null?'期限なし':`${md(p.exp)}まで`}<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></div></button>`};
function pcBar(){let b=$('#bar');
 if(!mq.matches){if(b){document.body.insertBefore($('#nav'),$('#about'));b.remove()}return}
 if(!b){b=document.createElement('div');b.id='bar';
  b.innerHTML='<div class="bi"><img class="logo" src="img/lockup.png" alt="しげっち" width="114" height="34"><div class="tot"><p>合計（円換算）</p><div class="num"></div></div><div class="acts"><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></div></div>';
  document.body.prepend(b);$('.bi',b).insertBefore($('#nav'),$('.tot',b))}
 if(D)$('.tot .num',b).textContent='¥'+n(pcSum().total)}
const _d=V.dash;V.dash=()=>mq.matches?pcDash():_d();
const _go=go;go=(t,k)=>{_go(t,k);$('#main').dataset.t=t;pcBar()};
mq.addEventListener('change',()=>{if(D)go(tab,1)});
history.replaceState=((r)=>(a,b,u)=>r(a,b,location.pathname+u))(history.replaceState.bind(history)); // <base>があるので#だけ付ける
document.addEventListener('click',e=>{const a=e.target.closest('[data-go]');if(a){e.preventDefault();e.stopPropagation();go(a.dataset.go)}},true);'''

TPL = r'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<base href="../../app/"><title>案%%N%% %%T%% | しげっち PC表示</title><meta name="theme-color" content="#F6F3EC"><link rel="icon" href="img/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css"><style>@media (min-width:1024px){
%%COMMON%%
%%CSS%%
}</style></head><body>
<main id="main"></main><nav id="nav" aria-label="メニュー"></nav><dialog id="about" aria-labelledby="ab-h"></dialog>
<script src="app.js"></script><script>
%%DASH%%
%%JS%%
</script></body></html>'''
for n, t, d, css, dash in A:
    os.makedirs(f'pc/{n}', exist_ok=True)
    open(f'pc/{n}/index.html', 'w').write(TPL.replace('%%N%%', str(n)).replace('%%T%%', E(t)).replace('%%COMMON%%', COMMON_CSS).replace('%%CSS%%', css).replace('%%DASH%%', dash).replace('%%JS%%', COMMON_JS))

cols = [(0, '現行（本番）', '比較用。今の app/ を1440幅で開いた姿。幅440pxの1列がそのまま中央に残る。', '../app/')] + [(n, t, d, f'{n}/') for n, t, d, _, _ in A]
B = ''.join(f'''<section{' class="now"' if k == 0 else ''}><div class="h"><b>{k if k else '今'}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<a class="shot" href="{src}" target="_blank" rel="noopener"><img src="shots/{k}.png" alt="{E(t)} 1440×900" width="1440" height="900" loading="lazy"></a>
<a class="op" href="{src}" target="_blank" rel="noopener">{'現行を開く' if k == 0 else f'案{k}を単独で開く'} →</a></section>''' for k, t, d, src in cols)
open('pc/index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>しげっち PC表示の配置 5案 | 見比べボード</title>
<meta property="og:title" content="しげっち PC表示の配置 5案"><meta property="og:description" content="スマホ専用だった画面をPCの幅で使うための配置5案。1440×900の実画面で見比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#2A1D11;font:15px/1.7 "Noto Sans JP",sans-serif}}
header{{max-width:1180px;margin:0 auto;padding:28px 20px 20px;display:grid;grid-template-columns:110px 1fr;gap:22px;align-items:end;border-bottom:4px solid #2A1D11}}
header>img{{width:110px;display:block}}.tag{{display:inline-block;background:#2A1D11;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(24px,4vw,36px)/1.25 "Noto Sans JP";margin:8px 0 10px}}.say{{background:#fff;border:2px solid #2A1D11;padding:12px 16px;margin:0;max-width:820px;font-size:14px}}
main{{max-width:1180px;margin:0 auto;padding:28px 20px 60px;display:grid;gap:56px}}
.h{{display:flex;gap:12px;align-items:flex-end;margin-bottom:6px}}.h b{{font:900 56px/.8 Archivo;color:#1E7D3E}}.now .h b{{font:900 30px/1 "Noto Sans JP";color:#8A8070}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}section>p{{margin:0 0 12px;font-size:14px;max-width:820px}}
.shot{{display:block;border:2px solid #2A1D11;background:#F6F3EC}}.shot img{{display:block;width:100%;height:auto}}.now .shot{{opacity:.85}}
.op{{display:inline-block;margin-top:12px;background:#2A1D11;color:#fff;text-decoration:none;font-weight:700;padding:12px 18px;border-radius:10px}}.op:hover{{background:#1E7D3E}}
@media(max-width:600px){{header{{display:block}}header>img{{width:64px;float:left;margin:0 12px 4px 0}}.say{{clear:both;margin-top:12px}}main{{padding:24px 16px 48px;gap:44px}}.op{{display:block;text-align:center}}}}
</style></head><body>
<header><img src="../mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>PC表示の配置 5案</h1>
<p class="say">今の画面はスマホ用の1列です。PCの幅（1440×900）で使うときの配置を5つ作りました。スマホの表示は5案とも今のままで、1024px以上の幅のときだけ切り替わります。画像をクリックすると実際に動く画面が開きます。番号で選んでください。</p></div></header>
<main>{B}</main>
</body></html>''')
print('ok')
