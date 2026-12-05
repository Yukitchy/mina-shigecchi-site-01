# カード配置5案（≒円換算なし・シュッと版）。python3 tools/cards.py → cards/1〜5/ と cards/index.html
# 各案は本番 app/ の app.css・app.js・data.json をそのまま読み、ダッシュボードのカード部分だけ差し替える（本番は触らない）
# 実測と撮影: python3 -m http.server 8795 → node tools/cards-check.js → もう一度 python3 tools/cards.py（高さ表と OGP が入る）
import html, json, os
E = html.escape
U = 'https://yukitchy.github.io/mina-shigecchi-site-01/cards/'
os.makedirs('cards', exist_ok=True)

# 各案: (番号, 名前, 説明, CSS, カード1枚のJS)。JSの中で使えるもの: p=サービス, d=残り日数(nullは期限なし), hot=30日以内, nm=名前, lg=ロゴimg, bal=残高HTML, x=期限HTML
A = [
(1, '2列のまま詰める', '今の2列と黄色塗りはそのまま。名前とロゴを1行にまとめ、残高の下に「あと◯日」と失効量を1行で並べる。名前は短い表記。',
'''.g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}
.c{background:#fff;border:2px solid var(--ink);border-radius:12px;padding:8px 10px 9px}
.c .t{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:700;line-height:1.2}.c .t span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.c .num{font-size:22px;font-weight:900;line-height:1.1;margin-top:5px}.c .x{font-size:12px;font-weight:700;line-height:1.4;margin-top:3px}.c .x span{white-space:nowrap}
.c.hot .x b{background:var(--ink);color:var(--y);padding:1px 5px;border-radius:4px;margin-right:4px}.c.calm .x{opacity:.6}''',
'`<div class="t">${lg(22)}<span>${esc(p.short)}</span></div>${bal}<div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:x}</div>`'),

(2, '1行リスト', '8件を1枚の白い台に罫線で並べる。左にロゴ、真ん中に名前と期限、右端に残高。30日以内の行だけ黄色。1件ぶんの高さがいちばん低い。',
'''.g{background:#fff;border:2px solid var(--ink);border-radius:14px;overflow:hidden}
.c{display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:0 10px;align-items:center;padding:7px 12px;border-top:1px solid #E3DCCD}.c:first-child{border-top:0}
.c.hot+.c.hot{border-top-color:#E0B21E}.c .m{min-width:0}.c .m p{margin:0;font-size:13px;font-weight:700;line-height:1.35;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.c .x{font-size:12px;font-weight:700;line-height:1.4}.c .x span{white-space:nowrap}.c.hot .x b{background:var(--ink);color:var(--y);padding:0 5px;border-radius:4px;margin-right:4px}.c:not(.hot) .x{opacity:.6}
.c .num{font-size:19px;font-weight:900;text-align:right}''',
'`${lg(28)}<div class="m"><p>${nm}</p><div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:x}</div></div>${bal}`'),

(3, '残高と期限を横並び', '1件1枚の横長カード。左にロゴと名前の下の大きな残高、右端に「あと◯日」の札とその下に失効量。残高と期限が同じ目線に並ぶ。',
'''.g{display:grid;gap:8px}
.c{display:flex;align-items:center;gap:10px;background:#fff;border:2px solid var(--ink);border-radius:12px;padding:7px 12px}
.c .m{flex:1;min-width:0}.c .m p{margin:0;font-size:12px;font-weight:700;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.c .num{font-size:22px;font-weight:900;line-height:1.15}.c .x{flex:none;text-align:right;font-size:12px;font-weight:700;line-height:1.3}
.c .x b{display:inline-block;background:var(--ink);color:var(--y);padding:2px 7px;border-radius:5px;margin-bottom:3px;font-size:13px}.c .x span{display:block}.c:not(.hot) .x{opacity:.6}''',
'`${lg(32)}<div class="m"><p>${nm}</p>${bal}</div><div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:x}</div>`'),

(4, '失効を札にまとめる', '2列。カードは全部白にして、色は上の札だけ。30日以内は黒地に黄の札「あと◯日で◯pt失効」、それ以外は細字で期限日。札を読めば失効が分かる。',
'''.g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px}
.c{background:#fff;border:2px solid var(--ink);border-radius:12px;padding:8px 10px 9px}
.c .bd{display:block;font-size:12px;font-weight:700;line-height:1.45;padding:2px 6px;border-radius:5px}.c .bd span{white-space:nowrap}
.c.hot{background:#fff}.c.hot .bd{background:var(--ink);color:var(--y)}.c:not(.hot) .bd{padding-left:0;opacity:.6}
.c .t{display:flex;align-items:center;gap:6px;margin-top:6px;font-size:13px;font-weight:700;line-height:1.2}
.c .num{font-size:21px;font-weight:900;line-height:1.15;margin-top:3px;white-space:nowrap}''',
'`<span class="bd">${hot?`あと${d}日で<span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:x}</span><div class="t">${lg(22)}<span>${esc(p.short)}</span></div>${bal}`'),

(5, '3列コンパクト', '3列にして8件を3段に収める。ロゴと短い名前、残高、期限の札を縦に積む。並べたときの全体の高さがいちばん低い。',
'''.g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.c{background:#fff;border:2px solid var(--ink);border-radius:10px;padding:7px 7px 8px}
.c .t{display:flex;align-items:center;gap:4px;font-size:12px;font-weight:700;line-height:1.2}.c .t span{min-width:0}
.c .num{font-size:17px;font-weight:900;line-height:1.15;margin-top:5px}.c .num small{display:inline-block;font-size:12px;margin-left:1px}
.c .x{font-size:12px;font-weight:700;line-height:1.35;margin-top:3px}.c.hot .x b{display:inline-block;background:var(--ink);color:var(--y);padding:0 5px;border-radius:4px}.c .x span{display:block}.c:not(.hot) .x{opacity:.6}''',
'`<div class="t">${lg(20)}<span>${esc(p.short)}</span></div>${bal}<div class="x">${hot?`<b>あと${d}日</b><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:x}</div>`'),
]

# ダッシュボードの上半分は本番 app.js と同じ（≒行だけ無い）。<base> で app/ を読むので、URL書き換えとリンクは手元に留める
TPL = r'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<base href="../../app/"><title>案{n} {t} | しげっち カード配置</title><meta name="theme-color" content="#F6F3EC"><link rel="icon" href="img/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css"><style>
.lg{{flex:none;border-radius:7px;box-shadow:0 0 0 1px rgba(42,29,17,.14);background:#fff}}.c.hot{{background:var(--y)}}
{css}</style></head><body>
<main id="main"></main><nav id="nav" aria-label="メニュー"></nav><dialog id="about" aria-labelledby="ab-h"></dialog>
<script src="app.js"></script><script>
V.dash=()=>{{const soon=D.pts.filter(p=>p.exp).sort((a,b)=>days(a.exp)-days(b.exp)),done=D.tasks.filter(t=>t.done).length,on=D.jobs.filter(j=>j.on).length,ng=D.jobs.filter(j=>j.on&&!j.ok).length;
 return `<header class="hd"><img class="logo" src="img/lockup.png" alt="しげっち" width="114" height="34"><div class="tot"><p>合計（円換算）</p><div class="num">¥${{n(D.pts.reduce((s,p)=>s+yen(p),0))}}</div></div><button class="help" data-about aria-label="このサービスについて">?</button></header>
<div class="st2"><a href="#harvest" data-go="harvest"><p>今日の収穫</p><b>${{done}}/${{D.tasks.length}}</b><div class="pg"><i style="width:${{done/D.tasks.length*100}}%"></i></div></a><a href="#harvest" data-go="harvest"><p>自動収穫</p><b>${{on}}本稼働</b><p class="warn">${{ng?ng+'本が要確認':'すべて正常'}}</p></a></div>
<div class="gh">${{D.pts.length}}サービス<span>期限が近い順</span></div>
<div class="g">${{[...soon,...D.pts.filter(p=>!p.exp)].map(p=>{{const d=days(p.exp),hot=d!==null&&d<=30,nm=esc(p.name),
  lg=s=>p.logo?`<img class="lg" src="${{esc(p.logo)}}" alt="" width="${{s}}" height="${{s}}" style="width:${{s}}px;height:${{s}}px">`:'',
  bal=`<div class="num">${{n(p.bal)}}<small>${{esc(p.unit)}}</small></div>`,
  x=hot?`<b>あと${{d}}日</b>${{n(p.expAmt)}}${{esc(p.unit)}}失効`:d===null?'期限なし':`${{md(p.exp)}}まで`;
  return `<div class="c${{hot?' hot':d===null?' calm':''}}">${{{card}}}</div>`}}).join('')}}</div>`}};
history.replaceState=((r)=>(a,b,u)=>r(a,b,location.pathname+u))(history.replaceState.bind(history));
document.addEventListener('click',e=>{{const a=e.target.closest('[data-go]');if(a){{e.preventDefault();e.stopPropagation();go(a.dataset.go)}}}},true);
</script></body></html>'''
for n, t, d, css, card in A:
    os.makedirs(f'cards/{n}', exist_ok=True)
    open(f'cards/{n}/index.html', 'w').write(TPL.format(n=n, t=E(t), css=css, card=card))

# ボード。高さは cards-check.js の実測（shots/cards/m.json）があれば載せる
M = json.load(open('shots/cards/m.json')) if os.path.exists('shots/cards/m.json') else {}
def h(k):
    m = M.get(str(k)); return f'<p class="ms">カード1枚 <b>{m["card"]}px</b>・8件ぶん <b>{m["grid"]}px</b></p>' if m else ''
cols = [(0, '現行（本番）', '比較用。≒円換算の行があり、カードは高さ128px固定。', '../app/')] + [(n, t, d, f'{n}/') for n, t, d, _, _ in A]
B = ''.join(f'''<section{' class="now"' if k == 0 else ''}><div class="cap"><div class="h"><b>{k if k else '今'}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>{h(k)}</div>
<iframe src="{src}" title="{E(t)}" loading="lazy"></iframe><a class="op" href="{src}" target="_blank" rel="noopener">{'現行を開く' if k == 0 else f'案{k}を単独で開く'} →</a></section>''' for k, t, d, src in cols)
open('cards/index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>しげっち カード配置5案 | 見比べボード</title>
<meta property="og:title" content="しげっち カード配置5案"><meta property="og:description" content="≒円換算の行を外し、縦を詰めたサービスカードの配置5案。スマホ実寸で比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#2A1D11;font:15px/1.7 "Noto Sans JP",sans-serif}}
header{{max-width:1180px;margin:0 auto;padding:28px 20px 20px;display:grid;grid-template-columns:110px 1fr;gap:22px;align-items:end;border-bottom:4px solid #2A1D11}}
header>img{{width:110px;display:block}}.tag{{display:inline-block;background:#2A1D11;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(24px,4vw,36px)/1.25 "Noto Sans JP";margin:8px 0 10px}}.say{{background:#fff;border:2px solid #2A1D11;padding:12px 16px;margin:0;max-width:820px;font-size:14px}}
.row{{display:flex;gap:28px;overflow-x:auto;padding:28px 20px 40px;scroll-snap-type:x mandatory}}
section{{flex:none;width:390px;scroll-snap-align:start}}.cap{{min-height:168px}}
.h{{display:flex;gap:12px;align-items:flex-end;margin-bottom:6px}}.h b{{font:900 56px/.8 Archivo;color:#1E7D3E}}.now .h b{{font:900 30px/1 "Noto Sans JP";color:#8A8070}}
h2{{font:900 19px/1.3 "Noto Sans JP";margin:0}}.cap p{{margin:0 0 6px;font-size:13px}}.ms{{color:#1E7D3E;font-weight:700}}.ms b{{font-family:Archivo}}
iframe{{display:block;width:390px;height:844px;border:2px solid #2A1D11;border-radius:28px;background:#F6F3EC}}.now iframe{{opacity:.85}}
.op{{display:block;text-align:center;margin-top:10px;background:#2A1D11;color:#fff;text-decoration:none;font-weight:700;padding:12px;border-radius:10px}}.op:hover{{background:#1E7D3E}}
.notes{{max-width:1180px;margin:0 auto;padding:0 20px 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 6px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:600px){{header{{display:block}}header>img{{width:64px;float:left;margin:0 12px 4px 0}}.say{{clear:both;margin-top:12px}}
.row{{display:block;padding:20px 0}}section{{width:auto;margin-bottom:40px}}.cap{{min-height:0;padding:0 16px 10px}}iframe{{width:100%;border-left:0;border-right:0;border-radius:0}}.op{{margin:10px 16px 0}}}}
</style></head><body>
<header><img src="../mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>サービスカードの配置 5案</h1>
<p class="say">カードから「≒ ¥2,305」の行を外して、縦を詰めました。上の合計（円換算）はそのままです。どの枠もスマホ幅390pxの実寸で、本番と同じデータを読んでいます。左端は比べるための現行です。番号で選んでください。</p></div></header>
<div class="row">{B}</div>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>残す情報は現行と同じです（名前・ロゴ・残高・あと◯日・失効量）。色と書体も現行のままです。</li><li>列が狭い案（1・4・5）は名前を短い表記（メルカリ・楽天・ANA など）にしています。正式名はロゴと「？」の説明に残ります。</li><li>本番にはまだ入れていません。番号が決まってから app/ に反映します。</li></ul></div>
</body></html>''')
print('ok')
