# 5案を書き出す。python3 tools/mk.py
import os
G='#1E7D3E';Y='#FFD02F';O='#F0A31A';INK='#2A1D11'
HEAD='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>しげっち 案{n} {t}</title><link rel="icon" href="../assets/fav32.png"><link rel="apple-touch-icon" href="../assets/fav180.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/base.css"><style>:root{{--g:'''+G+''';--y:'''+Y+''';--o:'''+O+''';--ink:'''+INK+'''}}
{css}</style></head><body><main id="main"></main>
<script src="../shared/data.js"></script><script>
const LOGO='<img class="logo" src="../assets/lockup.png" alt="しげっち">',n=D.n,P=D.P;
const S={{tot:D.total(),soon:D.soon(),done:D.tasks.filter(t=>t.done).length,got:D.tasks.filter(t=>t.done).reduce((s,t)=>s+t.g,0),on:D.jobs.filter(j=>j.on).length,ng:D.jobs.filter(j=>!j.ok)}};
S.in30=S.soon.filter(p=>D.days(p.exp)<=30);S.lose=S.in30.reduce((s,p)=>s+Math.round(p.expAmt*p.yen),0);
function DASH(){{{js}}}
</script><script src="../shared/app.js"></script></body></html>'''
C={}
# 1 家計簿型：合計残高をいちばん大きく、内訳を帳簿の行で
C[1]=('残高ドーンの家計簿型','''
:root{--bg:#FFF8E7}#nav{background:#FFF8E7;border-top:2px solid var(--ink)}#nav [aria-current=page]{color:var(--g);box-shadow:inset 0 -4px 0 var(--y)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 0 0}.hd time{font:600 13px Archivo}
.hero{padding:26px 0 18px;border-bottom:2px solid var(--ink)}.hero p{margin:0;font-size:13px;font-weight:700}
.hero .big{font-size:60px;font-weight:900;line-height:1.05;color:var(--g);letter-spacing:-.02em}.hero .big small{font-size:28px;margin-right:2px}
.hero .sub{font-size:13px;margin-top:4px}
.led .r{display:grid;grid-template-columns:1fr auto;gap:0 10px;padding:10px 0;border-bottom:1px solid #E6DCC4}.led b{font-size:15px}.led .num{font-size:17px;font-weight:800;text-align:right}
.led small{font-size:12px;opacity:.7}.led .bar{grid-column:1/3;height:4px;background:#EFE5CC;margin-top:6px}.led .bar i{display:block;height:100%;background:var(--g)}
.led .r.soon .bar i{background:var(--o)}
.trio{display:grid;grid-template-columns:repeat(3,1fr);border:2px solid var(--ink);margin-top:22px;background:#fff}.trio div{padding:12px 10px;border-left:1px solid var(--ink)}.trio div:first-child{border:0}
.trio p{margin:0;font-size:12px;font-weight:700}.trio .num{font-size:22px;font-weight:900;display:block;margin-top:2px}.trio small{font-size:12px}
.sec .row{border-bottom:1px solid #E6DCC4}.chip{background:var(--y);color:var(--ink)}.chip.warn{background:var(--o);color:#fff}.btn{background:var(--g);color:#fff}
''','''const mx=Math.max(...D.pts.map(D.yenOf));
return `<div class="hd">${LOGO}<time>2026.12.04 木</time></div>
<div class="hero"><p>保有ポイント 円換算の合計</p><div class="big num"><small>¥</small>${n(S.tot)}</div><div class="sub">8サービス・30日以内に <b style="color:var(--o)">¥${n(S.lose)}</b> 分が失効</div></div>
<div class="trio"><div><p>期限30日以内</p><span class="num" style="color:var(--o)">${S.in30.length}<small>件</small></span></div><div><p>今日の収穫</p><span class="num">${S.done}/${D.tasks.length}</span></div><div><p>自動収穫</p><span class="num" style="color:var(--g)">${S.on}<small>本稼働</small></span></div></div>
<section class="sec led"><h3>内訳（残高の多い順）</h3>${[...D.pts].sort((a,b)=>D.yenOf(b)-D.yenOf(a)).map(p=>{const d=D.days(p.exp);return `<div class="r${d!==null&&d<=30?' soon':''}"><div><b>${p.name}</b><br><small>${n(p.bal)}${p.unit}${p.exp?`・${D.md(p.exp)}に${n(p.expAmt)}失効`:'・期限なし'}</small></div><div class="num">¥${n(D.yenOf(p))}</div><div class="bar"><i style="width:${D.yenOf(p)/mx*100}%"></i></div></div>`}).join('')}</section>`''')
# 2 期限アラート主役：いちばん近い失効を画面の主役に
C[2]=('期限アラート主役型','''
:root{--bg:#FFFDF6}#nav{background:var(--ink);color:#BFB4A3}#nav [aria-current=page]{color:var(--y)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 0 4px}.hd span{font-size:12px;font-weight:700}
.top{margin-top:12px;background:var(--y);border:2px solid var(--ink);padding:18px 18px 16px;position:relative}
.top p{margin:0;font-size:13px;font-weight:700}.top .d{display:flex;align-items:baseline;gap:6px;margin:4px 0}.top .d .big{font-size:76px;font-weight:900;line-height:.9}.top .d span{font-size:20px;font-weight:900}
.top h2{font-size:20px;font-weight:900}.top .a{font-size:14px;margin-top:4px}.top .go{display:block;margin-top:14px;background:var(--ink);color:#fff;text-align:center;padding:12px;font-weight:700;text-decoration:none}
.tl{margin-top:22px}.tl .r{display:grid;grid-template-columns:58px 1fr auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #EADFC8}
.tl .dd{font:900 15px Archivo;text-align:center;border:2px solid var(--ink);padding:5px 0}.tl .r.hot .dd{background:var(--o);border-color:var(--o);color:#fff}
.tl b{font-size:15px;display:block}.tl small{font-size:12px;opacity:.7}.tl .num{font-size:17px;font-weight:800}
.sum{margin-top:22px;display:grid;grid-template-columns:1fr 1fr;gap:10px}.sum div{border:2px solid var(--ink);padding:12px}.sum p{margin:0;font-size:12px;font-weight:700}.sum .num{font-size:24px;font-weight:900}
.sum .w{grid-column:1/3;display:flex;justify-content:space-between;align-items:center}
.lose{font-size:14px;margin:10px 0 0;font-weight:700}.lose b{color:#C2410C}
.sec .row{border-bottom:1px solid #EADFC8}.chip{border:2px solid var(--ink)}.chip.warn{background:var(--y)}.btn{background:var(--ink);color:#fff}
''','''const f=S.soon[0],dd=D.days(f.exp),fl=D.fill.find(x=>x.p===f.id);
return `<div class="hd">${LOGO}<span>12/4 7:00 期限チェック済み</span></div>
<div class="top"><p>いちばん近い失効</p><div class="d"><span>あと</span><b class="big num">${dd}</b><span>日</span></div><h2>${f.name} ${n(f.expAmt)}${f.unit}</h2><div class="a">${D.md(f.exp)}に消えます（${f.expNote}）</div>${fl?`<a class="go" href="#swap">使い道：${fl.how} →</a>`:''}</div>
<p class="lose">30日以内に消えるのは合計 <b>¥${n(S.lose)}</b> 分</p>
<section class="tl">${S.soon.slice(1).map(p=>{const d=D.days(p.exp);return `<div class="r${d<=30?' hot':''}"><span class="dd">D-${d}</span><div><b>${p.short} ${n(p.expAmt)}${p.unit}</b><small>${D.md(p.exp)}・${p.expNote}</small></div><span class="num">¥${n(Math.round(p.expAmt*p.yen))}</span></div>`}).join('')}</section>
<div class="sum"><div><p>保有の合計</p><span class="num">¥${n(S.tot)}</span></div><div><p>今日の収穫</p><span class="num">${S.done}/${D.tasks.length}</span></div>
<div class="w"><div><p>自動収穫</p><b>${S.on}本稼働・${S.ng.length}本が要確認</b></div><a href="#harvest" style="color:var(--ink);font-weight:700;font-size:13px">見る →</a></div></div>`''')
# 3 収穫ゲーム型：今日の収穫をクエスト表に、しげっちが担いで運ぶ
C[3]=('収穫ゲーム型','''
:root{--bg:#F4F8EE}#nav{background:#fff;border-top:2px solid var(--ink)}#nav button[aria-current=page]{color:var(--g)}#nav button[aria-current=page] svg{background:var(--y);border-radius:12px;padding:2px;width:40px;box-shadow:0 0 0 2px var(--ink)}
.field{margin:0 -18px;padding:16px 18px 20px;background:var(--g);color:#fff;border-bottom:3px solid var(--ink)}
.field .hd{display:flex;justify-content:space-between;align-items:center}.field .hd .logo{height:30px;background:#fff;border-radius:10px;padding:4px 8px;box-sizing:content-box}
.field .lv{font:800 13px Archivo;background:var(--ink);padding:4px 10px;border-radius:99px}
.q{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;margin-top:16px}.q img{width:96px;filter:drop-shadow(0 3px 0 rgba(0,0,0,.25))}
.q p{margin:0;font-size:13px;font-weight:700}.q .big{font-size:44px;font-weight:900;line-height:1}.q .big small{font-size:18px}
.coins{display:flex;gap:6px;margin-top:8px}.coins i{width:24px;height:24px;border-radius:50%;border:2px solid var(--ink);background:#14582B}.coins i.on{background:var(--y)}
.qs{margin-top:16px;background:#fff;border:2px solid var(--ink);border-radius:14px;overflow:hidden}.qs .r{display:flex;align-items:center;gap:12px;padding:12px 14px;border-top:1px solid #E1E8D6}.qs .r:first-child{border:0}
.qs .ck{width:24px;height:24px;border-radius:50%;border:2px solid var(--ink);flex:none;display:grid;place-items:center;font-size:14px;font-weight:900}.qs .r.done .ck{background:var(--g);color:#fff;border-color:var(--g)}
.qs .r.done .t{opacity:.5;text-decoration:line-through}.qs .t{flex:1;font-size:14px;font-weight:700}.qs .c{font:800 14px Archivo;background:var(--y);border:2px solid var(--ink);border-radius:99px;padding:1px 9px}
.h4{font-size:13px;font-weight:900;margin:22px 0 8px}
.bots{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}.bots div{flex:none;width:132px;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 12px}.bots b{font-size:13px;display:block;line-height:1.35}.bots small{display:block;font-size:12px;opacity:.7}
.bots .ng{background:#FFF1D6}.bots .off{opacity:.55}.bots .s{display:inline-block;font-size:12px;font-weight:700;margin-top:4px}
.warn{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:4px 14px}.warn .r{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px dashed #CBD5BD;font-size:14px}.warn .r:last-child{border:0}.warn .r b{color:#B45309}
.kura{margin-top:14px;display:flex;justify-content:space-between;align-items:center;background:var(--ink);color:#fff;border-radius:14px;padding:14px 16px}.kura p{margin:0;font-size:12px;opacity:.8}.kura .num{font-size:26px;font-weight:900;color:var(--y)}
.sec{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:6px 14px}.sec h3{padding-top:8px}.sec .row{border-top:1px solid #E1E8D6}.chip{background:var(--y);border:2px solid var(--ink);border-radius:99px}.chip.warn{background:#FFE2B8}.btn{background:var(--g);color:#fff;border-radius:99px}
''','''return `<div class="field"><div class="hd">${LOGO}<span class="lv">連続 23日</span></div>
<div class="q"><img src="../assets/icon.png" alt=""><div><p>今日の収穫</p><div class="big num">${S.done}<small>/${D.tasks.length}</small> <small>+${S.got}pt</small></div><div class="coins">${D.tasks.map(t=>`<i class="${t.done?'on':''}"></i>`).join('')}</div></div></div></div>
<div class="qs">${D.tasks.map(t=>`<div class="r${t.done?' done':''}"><span class="ck">${t.done?'✓':''}</span><span class="t">${t.t}</span><span class="c">+${t.g}</span></div>`).join('')}</div>
<div class="h4">はたらき中の自動収穫 ${S.on}本</div><div class="bots">${D.jobs.map(j=>`<div class="${j.on?(j.ok?'':'ng'):'off'}"><b>${j.name}</b><small>${j.at}</small><span class="s">${j.on?(j.ok?'● '+j.got:'▲ '+j.got):'お休み中'}</span></div>`).join('')}</div>
<div class="h4">取り逃し注意（30日以内）</div><div class="warn">${S.in30.map(p=>`<div class="r"><span>${p.short} ${n(p.expAmt)}${p.unit}</span><b>あと${D.days(p.exp)}日</b></div>`).join('')}</div>
<div class="kura"><div><p>蔵にあるポイント（円換算）</p><span class="num">¥${n(S.tot)}</span></div><a href="#swap" style="color:#fff;font-size:13px;font-weight:700">使い道 →</a></div>`''')
# 4 カード一覧グリッド：8サービスを同じ大きさのカードで並べる
C[4]=('カード一覧グリッド型','''
:root{--bg:#F6F3EC}#nav{left:12px;right:12px;bottom:calc(10px + env(safe-area-inset-bottom));padding:4px;background:#fff;border:2px solid var(--ink);border-radius:18px}#nav [aria-current=page]{color:var(--g)}#nav [aria-current=page] span{border-bottom:3px solid var(--y)}
#main{padding-bottom:calc(110px + env(safe-area-inset-bottom))}
.hd{display:flex;justify-content:space-between;align-items:flex-end;padding:16px 0 14px;border-bottom:2px solid var(--ink)}.hd div{text-align:right}.hd p{margin:0;font-size:12px;font-weight:700}.hd .num{font-size:26px;font-weight:900;color:var(--g);line-height:1.1}
.st2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}.st2 a{display:block;background:var(--ink);color:#fff;border-radius:12px;padding:10px 12px;text-decoration:none}.st2 p{margin:0;font-size:12px;opacity:.8}.st2 b{font:800 20px Archivo}
.st2 .pg{height:6px;background:#4A3B2C;border-radius:3px;margin-top:6px}.st2 .pg i{display:block;height:100%;background:var(--y);border-radius:3px}
.gh{display:flex;justify-content:space-between;margin:20px 0 8px;font-size:13px;font-weight:900}.gh span{font-weight:500;font-size:12px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.cd{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:12px;min-height:128px;display:flex;flex-direction:column}
.cd .nm{font-size:13px;font-weight:700;line-height:1.3;min-height:34px}.cd .num{font-size:24px;font-weight:900;line-height:1.1;margin-top:6px}.cd .num small{font-size:12px;margin-left:2px}
.cd .yen{font-size:12px;opacity:.7}.cd .ex{margin-top:auto;padding-top:8px;font-size:12px;font-weight:700}.cd.hot{background:var(--y)}.cd.hot .ex{color:var(--ink)}.cd.hot .ex b{background:var(--ink);color:var(--y);padding:1px 6px;border-radius:4px;margin-right:4px}
.cd.calm .ex{opacity:.6}
.sec .row{background:#fff;border:2px solid var(--ink);border-radius:12px;padding:12px;margin-bottom:8px}.row.log,.row.kv{padding:10px 12px}.chip{background:var(--y);border-radius:6px}.chip.warn{background:var(--ink);color:var(--y)}.btn{background:var(--g);color:#fff;border-radius:8px}
''','''return `<div class="hd">${LOGO}<div><p>合計（円換算）</p><div class="num">¥${n(S.tot)}</div></div></div>
<div class="st2"><a href="#harvest"><p>今日の収穫</p><b>${S.done}/${D.tasks.length}</b><div class="pg"><i style="width:${S.done/D.tasks.length*100}%"></i></div></a><a href="#harvest"><p>自動収穫</p><b>${S.on}本稼働</b><p style="color:var(--y);opacity:1;margin-top:4px">${S.ng.length}本が要確認</p></a></div>
<div class="gh">8サービス<span>期限が近い順</span></div>
<div class="grid">${[...S.soon,...D.pts.filter(p=>!p.exp)].map(p=>{const d=D.days(p.exp),hot=d!==null&&d<=30;return `<div class="cd${hot?' hot':d===null?' calm':''}"><div class="nm">${p.name}</div><div class="num">${n(p.bal)}<small>${p.unit}</small></div><div class="yen">≒ ¥${n(D.yenOf(p))}</div><div class="ex">${hot?`<b>あと${d}日</b>${n(p.expAmt)}失効`:d===null?'期限なし':`${D.md(p.exp)}まで`}</div></div>`}).join('')}</div>`''')
# 5 ミニマル：数字と罫線だけ
C[5]=('ミニマル・数字だけ型','''
:root{--bg:#FFFFFF}#nav{background:rgba(255,255,255,.96);border-top:1px solid #E5E1DA;color:#9A9286}#nav [aria-current=page]{color:var(--ink)}#nav svg{stroke-width:1.5}#nav [aria-current=page] svg{stroke:var(--g);stroke-width:2}
.hd{padding:18px 0 0}.hd .logo{height:26px}
.tot{padding:44px 0 36px}.tot p{margin:0;font-size:12px;color:#8A8276;letter-spacing:.08em}.tot .big{font-size:56px;font-weight:300;letter-spacing:-.03em;line-height:1.1;margin-top:6px}.tot .big small{font-size:24px;color:#8A8276;margin-right:4px}
.three{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ink);border-bottom:1px solid #E5E1DA}.three div{padding:14px 0}.three p{margin:0;font-size:12px;color:#8A8276}.three .num{font-size:24px;font-weight:500}.three .num small{font-size:12px;color:#8A8276;margin-left:2px}
.lb{font-size:12px;color:#8A8276;letter-spacing:.08em;margin:30px 0 4px}
.ls .r{display:flex;justify-content:space-between;align-items:baseline;padding:11px 0;border-bottom:1px solid #EFEBE5;font-size:14px}.ls .num{font-size:16px;font-weight:500}.ls .r small{font-size:12px;color:#8A8276;margin-left:8px}
.ls .r .dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--o);margin-right:8px;vertical-align:1px}
.ttl{font-weight:500}.sec h3{font-weight:500;color:#8A8276;font-size:12px}.sec .row{border-bottom:1px solid #EFEBE5}.chip{color:var(--ink);border:1px solid var(--ink)}.chip.warn{color:#B45309;border-color:#B45309}.btn{background:none;border:1px solid var(--ink)}.row .num{font-weight:500}
''','''return `<div class="hd">${LOGO}</div>
<div class="tot"><p>保有ポイント 円換算</p><div class="big num"><small>¥</small>${n(S.tot)}</div></div>
<div class="three"><div><p>30日以内に失効</p><span class="num">¥${n(S.lose)}</span></div><div><p>今日の収穫</p><span class="num">${S.done}<small>/ ${D.tasks.length}</small></span></div><div><p>自動収穫</p><span class="num">${S.on}<small>/ ${D.jobs.length}</small></span></div></div>
<div class="lb">期限が近い順</div><div class="ls">${S.in30.map(p=>`<div class="r"><span><i class="dot"></i>${p.short}<small>${D.md(p.exp)}</small></span><span class="num">${n(p.expAmt)}<small>${p.unit}</small></span></div>`).join('')}</div>
<div class="lb">残高</div><div class="ls">${[...D.pts].sort((a,b)=>D.yenOf(b)-D.yenOf(a)).map(p=>`<div class="r"><span>${p.short}</span><span class="num">${n(p.bal)}<small>${p.unit}</small></span></div>`).join('')}</div>
<div class="lb">今日</div><div class="ls">${D.tasks.map(t=>`<div class="r" style="${t.done?'color:#B5AEA3':''}"><span>${t.t}</span><span class="num">${t.done?'済':'—'}</span></div>`).join('')}</div>`''')
for k,(t,css,js) in C.items():
    os.makedirs(str(k),exist_ok=True);open(f'{k}/index.html','w').write(HEAD.format(n=k,t=t,css=css,js=js))
print('ok')
