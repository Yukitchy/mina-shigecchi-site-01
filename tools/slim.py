# カード縦幅節約5案（情報は全部残す・2列のまま）。python3 tools/slim.py → slim/1〜5/ と slim/index.html
# 各案は本番 app/ の app.css・app.js・data.json をそのまま読み、ダッシュボードのカード部分だけ差し替える（本番は触らない）
# 実測と撮影: python3 -m http.server 8795 → node tools/slim-check.js → もう一度 python3 tools/slim.py（高さ表と OGP が入る）
import html, json, os
E = html.escape
U = 'https://yukitchy.github.io/mina-shigecchi-site-01/slim/'
os.makedirs('slim', exist_ok=True)

# 各案: (番号, 名前, 説明, CSS, カード1枚のJS)。JSの中で使えるもの: p=サービス, d=残り日数(nullは期限なし), hot=30日以内, nm=名前, lg=ロゴimg, bal=残高HTML, x=期限HTML
A = [
(1, '期限を1行に', '名前・残高・円換算は今のまま。「あと◯日」と「◯pt失効」を1行に並べ、＞もその行の右端へ。カードの最低の高さも外す。',
'''.c .nm{font-size:13px;font-weight:700;line-height:1.3;display:flex;gap:6px;align-items:flex-start;justify-content:space-between}.c .nm p{margin:0;min-width:0}
.c .num{font-size:24px;font-weight:900;line-height:1.1;margin-top:5px}.c .num small{font-size:12px;margin-left:2px}.c .yen{font-size:12px;opacity:.7;line-height:1.4}''',
'`<div class="nm"><p>${nm}</p>${lg(30)}</div>${bal}<div class="yen">≒ ¥${n(yen(p))}</div>${ex}`'),

(2, '円を残高の横に', '「≒ ¥2,305」を大きな残高のすぐ右に小さく添えて1行減らす。期限は1行。入りきらない桁のときだけ円が下に回る。',
'''.c .nm{font-size:13px;font-weight:700;line-height:1.3;display:flex;gap:6px;align-items:flex-start;justify-content:space-between}.c .nm p{margin:0;min-width:0}
.c .nr{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:6px;margin-top:5px}.c .num{font-size:22px;font-weight:900;line-height:1.15}.c .num small{font-size:12px;margin-left:2px}.c .yen{font-size:12px;opacity:.7;white-space:nowrap}''',
'`<div class="nm"><p>${nm}</p>${lg(30)}</div><div class="nr">${bal}<span class="yen">≒ ¥${n(yen(p))}</span></div>${ex}`'),

(3, 'ロゴを名前の頭に', 'ロゴを名前の左に小さく置き、名前は12pxに。残高の横に円、期限は1行。上下の余白も2pxずつ詰めた、いちばん低い縦積み。',
'''.c{padding:9px 10px 10px}.c .nm{display:flex;gap:6px;align-items:flex-start;font-size:12px;font-weight:700;line-height:1.3}.c .nm p{margin:0;min-width:0}.c .nm .lg{margin-top:-1px}
.c .nr{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:6px;margin-top:4px}.c .num{font-size:22px;font-weight:900;line-height:1.15}.c .num small{font-size:12px;margin-left:2px}.c .yen{font-size:12px;opacity:.7;white-space:nowrap}
.c .ex{padding-top:4px}''',
'`<div class="nm">${lg(20)}<p>${nm}</p></div><div class="nr">${bal}<span class="yen">≒ ¥${n(yen(p))}</span></div>${ex}`'),

(4, '期限を上の帯に', '期限をカードの上端の帯にする。30日以内は黒地に黄の「あと6日・380pt失効」。その下に名前とロゴ、残高の横に円。下の行が無くなる。',
'''.c{padding:0 10px 10px;overflow:hidden}.c .bd{display:flex;flex-wrap:wrap;column-gap:6px;margin:0 -10px 7px;padding:4px 10px;font-size:12px;font-weight:700;line-height:1.4;border-bottom:2px solid var(--ink)}
.c.hot .bd{background:var(--ink);color:var(--y)}.c:not(.hot) .bd{color:#8A8070}.c .bd span{white-space:nowrap}
.c .nm{font-size:13px;font-weight:700;line-height:1.3;display:flex;gap:6px;align-items:flex-start;justify-content:space-between}.c .nm p{margin:0;min-width:0}
.c .nr{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:6px;margin-top:4px}.c .num{font-size:22px;font-weight:900;line-height:1.15}.c .num small{font-size:12px;margin-left:2px}.c .yen{font-size:12px;opacity:.7;white-space:nowrap;padding-right:16px}
.c .go{bottom:12px}''',
'`<div class="bd">${hot?`<span>あと${d}日</span><span>${n(p.expAmt)}${esc(p.unit)}失効</span>`:`<span>${d===null?\'期限なし\':md(p.exp)+\'まで\'}</span>`}</div><div class="nm"><p>${nm}</p>${lg(26)}</div><div class="nr">${bal}<span class="yen">≒ ¥${n(yen(p))}</span></div>`'),

(5, '残高を1行目に', '大きな残高とロゴを1行目に並べ、名前はその下に小さく。円換算は名前の行の後ろ、期限は1行。数字から目に入る。',
'''.c .top{display:flex;align-items:center;justify-content:space-between;gap:6px}.c .num{font-size:22px;font-weight:900;line-height:1.15;white-space:nowrap}.c .num small{font-size:12px;margin-left:2px}
.c .nm{margin:3px 0 0;font-size:12px;font-weight:700;line-height:1.35}.c .yen{font-weight:400;opacity:.7;white-space:nowrap}
@media(max-width:374px){.c .num{font-size:18px}.c .top{gap:4px}}''',
'`<div class="top">${bal}${lg(24)}</div><p class="nm">${nm} <span class="yen">≒ ¥${n(yen(p))}</span></p>${ex}`'),
]
# ダッシュボードの上半分は本番 app.js と同じ。カードは button[data-pt] なので押すと本番の使い道シートが開く。<base> で app/ を読むので、URL書き換えとリンクは手元に留める
TPL = r'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<base href="../../app/"><title>案{n} {t} | しげっち カード縦幅</title><meta name="theme-color" content="#F6F3EC"><link rel="icon" href="img/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css"><style>
.g{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}}
.c{{position:relative;display:flex;flex-direction:column;width:100%;text-align:left;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 10px 11px;-webkit-tap-highlight-color:transparent}}.c:active{{transform:translateY(1px)}}
.lg{{flex:none;border-radius:7px;box-shadow:0 0 0 1px rgba(42,29,17,.14);background:#fff}}.c.hot{{background:var(--y)}}
.c .ex{{margin-top:auto;padding-top:6px;padding-right:13px;display:flex;flex-wrap:wrap;align-items:center;gap:2px 4px;letter-spacing:-.01em;font-size:12px;font-weight:700;line-height:1.4}}.c .ex span{{white-space:nowrap}}
.c.hot .ex b{{background:var(--ink);color:var(--y);padding:1px 4px;border-radius:4px}}.c.calm .ex{{opacity:.6}}
.c .go{{position:absolute;right:6px;bottom:13px;width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;opacity:.45}}
{css}</style></head><body>
<main id="main"></main><nav id="nav" aria-label="メニュー"></nav><dialog id="about" aria-labelledby="ab-h"></dialog>
<script src="app.js"></script><script>
V.dash=()=>{{const soon=D.pts.filter(p=>p.exp).sort((a,b)=>days(a.exp)-days(b.exp)),done=D.tasks.filter(t=>t.done).length,on=D.jobs.filter(j=>j.on).length,ng=D.jobs.filter(j=>j.on&&!j.ok).length;
 return `<header class="hd"><img class="logo" src="img/lockup.png" alt="しげっち" width="114" height="34"><div class="tot"><p>合計（円換算）</p><div class="num">¥${{n(D.pts.reduce((s,p)=>s+yen(p),0))}}</div></div><button class="help reload" data-reload aria-label="最新に更新"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M18.5 3.5v4h-4"/></svg></button><button class="help" data-about aria-label="このサービスについて">?</button></header>
<div class="st2"><a href="#harvest" data-go="harvest"><p>今日の収穫</p><b>${{done}}/${{D.tasks.length}}</b><div class="pg"><i style="width:${{done/D.tasks.length*100}}%"></i></div></a><a href="#harvest" data-go="harvest"><p>自動収穫</p><b>${{on}}本稼働</b><p class="warn">${{ng?ng+'本が要確認':'すべて正常'}}</p></a></div>
<div class="gh">${{D.pts.length}}サービス<span>期限が近い順</span></div>
<div class="g">${{[...soon,...D.pts.filter(p=>!p.exp)].map(p=>{{const d=days(p.exp),hot=d!==null&&d<=30,
  lg=s=>p.logo?`<img class="lg" src="${{esc(p.logo)}}" alt="" width="${{s}}" height="${{s}}" style="width:${{s}}px;height:${{s}}px">`:'',
  bal=`<div class="num">${{n(p.bal)}}<small>${{esc(p.unit)}}</small></div>`,
  nm=esc(p.name).split('／').map(s=>`<span style="display:inline-block;max-width:100%">${{s.replace(/^([A-Za-z]+)(?=[^\x00-\x7F])/,'$1</span><span style="display:inline-block;max-width:100%">')}}</span>`).join('／'),
  ex=`<div class="ex">${{hot?`<b>あと${{d}}日</b><span>${{n(p.expAmt)}}${{esc(p.unit)}}失効</span>`:`<span>${{d===null?'期限なし':md(p.exp)+'まで'}}</span>`}}</div>`;
  return `<button class="c${{hot?' hot':d===null?' calm':''}}" data-pt="${{p.id}}" aria-haspopup="dialog">${{{card}}}<svg class="go" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>`}}).join('')}}</div>`}};
history.replaceState=((r)=>(a,b,u)=>r(a,b,location.pathname+u))(history.replaceState.bind(history));
document.addEventListener('click',e=>{{const a=e.target.closest('[data-go]');if(a){{e.preventDefault();e.stopPropagation();go(a.dataset.go)}}}},true);
</script></body></html>'''
for n, t, d, css, card in A:
    os.makedirs(f'slim/{n}', exist_ok=True)
    open(f'slim/{n}/index.html', 'w').write(TPL.format(n=n, t=E(t), css=css, card=card))

# ボード。高さは slim-check.js の実測（shots/slim/m.json）があれば載せる
M = json.load(open('shots/slim/m.json')) if os.path.exists('shots/slim/m.json') else {}
def h(k):
    m, z = M.get(str(k)), M.get('0')
    if not m: return ''
    if k == 0: return f'<p class="ms"><b class="pc">100%</b><span>基準：8件ぶん {m["grid"]}px</span></p>'
    return f'<p class="ms"><b class="pc">現行比 {round(m["grid"]/z["grid"]*100)}%</b><span>8件ぶん {m["grid"]}px／現行 {z["grid"]}px</span></p>'
cols = [(0, '現行（本番）', '比較用。今の本番そのまま。', '../app/')] + [(n, t, d, f'{n}/') for n, t, d, _, _ in A]
B = ''.join(f'''<section{' class="now"' if k == 0 else ''}><div class="cap"><div class="h"><b>{k if k else '今'}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>{h(k)}</div>
<iframe src="{src}" title="{E(t)}" loading="lazy"></iframe><a class="op" href="{src}" target="_blank" rel="noopener">{'現行を開く' if k == 0 else f'案{k}を単独で開く'} →</a></section>''' for k, t, d, src in cols)
open('slim/index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>しげっち カード縦幅5案 | 見比べボード</title>
<meta property="og:title" content="しげっち カード縦幅5案"><meta property="og:description" content="情報は全部残したまま、2列のサービスカードの縦幅を詰める5案。スマホ実寸で比べる。">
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
h2{{font:900 19px/1.3 "Noto Sans JP";margin:0}}.cap p{{margin:0 0 6px;font-size:13px}}.ms{{color:#1E7D3E;font-weight:700}}.ms b{{font-family:Archivo}}.ms .pc{{display:block;font-size:24px;line-height:1.2}}.ms span{{font-size:12px}}
iframe{{display:block;width:390px;height:844px;border:2px solid #2A1D11;border-radius:28px;background:#F6F3EC}}.now iframe{{opacity:.85}}
.op{{display:block;text-align:center;margin-top:10px;background:#2A1D11;color:#fff;text-decoration:none;font-weight:700;padding:12px;border-radius:10px}}.op:hover{{background:#1E7D3E}}
.notes{{max-width:1180px;margin:0 auto;padding:0 20px 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 6px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:600px){{header{{display:block}}header>img{{width:64px;float:left;margin:0 12px 4px 0}}.say{{clear:both;margin-top:12px}}
.row{{display:block;padding:20px 0}}section{{width:auto;margin-bottom:40px}}.cap{{min-height:0;padding:0 16px 10px}}iframe{{width:100%;border-left:0;border-right:0;border-radius:0}}.op{{margin:10px 16px 0}}}}
</style></head><body>
<header><img src="../mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>サービスカードの縦幅 5案</h1>
<p class="say">名前・ロゴ・残高・円換算・あと◯日・失効量・＞は全部残して、2列のまま縦だけ詰めました。各案の見出しの下に、現行のカードと比べた高さを％で出しています。どの枠もスマホ幅390pxの実寸で、本番と同じデータを読んでいます。カードを押すと本番と同じ使い道シートが開きます。左端は比べるための現行です。番号で選んでください。</p></div></header>
<div class="row">{B}</div>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>情報は現行と同じ7つです（名前・ロゴ・残高・≒円換算・あと◯日・失効量・＞）。名前は正式名のまま、省略や「…」切りもしていません。</li><li>色・書体・黄色の塗り（30日以内）・2列は現行のままです。</li><li>高さの％は、本番と同じデータ8件を390px幅で並べたときのカード一覧全体の高さを、現行と比べた実測値です。</li><li>本番にはまだ入れていません。番号が決まってから app/ に反映します。</li></ul></div>
</body></html>''')
print('ok')
