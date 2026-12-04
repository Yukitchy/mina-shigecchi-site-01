# 見比べボード。python3 tools/board.py（先に node tools/check.js で shots/ を撮る）
import html
from PIL import Image
U='https://yukitchy.github.io/mina-shigecchi-site-01/'
T=[('harvest','収穫'),('apply','申し込み'),('swap','交換'),('set','設定')]
for n in range(1,6):
    for t in ['dash']+[k for k,_ in T]:
        im=Image.open(f'shots/{n}-{t}.png').convert('RGB');im.resize((390,844),Image.LANCZOS).save(f'shots/{n}-{t}.jpg',quality=82)
og=Image.new('RGB',(1200,630),'#FFF8E7')
for i in range(5):
    im=Image.open(f'shots/{i+1}-dash.png').convert('RGB').resize((216,467),Image.LANCZOS);og.paste(im,(24+i*234,82))
og.save('shots/og.jpg',quality=85)
A=[
(1,'残高ドーンの家計簿型','いちばん上に円換算の合計を60pxで置く。その下に「期限30日以内／今日の収穫／自動収穫」の3マス、続けて8件を残高の多い順に帳簿の行で並べる。行の下の細い棒が残高の割合で、30日以内に失効する行だけ橙。','合計がいくらあるかを毎朝まず確かめたい人'),
(2,'期限アラート主役型','いちばん近い失効を黄色い札で画面の主役にする。「あと6日」の数字と、その分の使い道へ飛ぶボタンつき。下に残りの期限をD-◯の札で近い順に並べ、合計と収穫の状況は最後に小さく。','取り逃しを0にすることが最優先の人'),
(3,'収穫ゲーム型','緑の畑の帯に、ポイントを担いだしげっちと今日の収穫「4/6」。消化した分だけ金色のコインが埋まる。下は今日のクエスト表、自動収穫は横に流れるカード、期限は「取り逃し注意」、合計は「蔵」として最後に置く。','毎日開く理由がほしい人。続けるほど楽しくなる'),
(4,'カード一覧グリッド型','8サービスを同じ大きさのカードで2列に並べる。並び順は期限が近い順で、30日以内のカードだけ黄色く塗る。合計は右上、今日の収穫と自動収穫は上の黒い2枚。メニューは角丸の浮き帯。','サービスごとの残高を一目で見比べたい人'),
(5,'ミニマル・数字だけ型','白地に罫線と数字だけ。合計は細い書体で大きく、色は合計と現在のタブの緑、期限の橙の点だけに絞る。期限・残高・今日のタスクを同じ形の行で縦に並べる。','飾りを嫌う人。情報は全部あるが静か'),
]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}をスマホで開く →</a>
<div class="subs">{''.join(f'<a href="{n}/#{k}" target="_blank" rel="noopener"><img src="shots/{n}-{k}.jpg" alt="案{n} {l}タブ" loading="lazy"><span>{l}</span></a>' for k,l in T)}</div></div>
<div class="ph"><iframe src="{n}/" title="案{n} ダッシュボード" loading="lazy"></iframe></div></article>''' for n,t,d,u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>しげっち サイトデザイン5案 | 見比べボード</title>
<meta property="og:title" content="しげっち サイトデザイン5案"><meta property="og:description" content="ポイント管理ダッシュボードと5タブの実物モックで、方向性の違う5案を比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/fav32.png">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#2A1D11;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1180px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #2A1D11}}
header>img{{width:150px;display:block}}.tag{{display:inline-block;background:#2A1D11;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
.lg{{height:40px;display:block;margin:12px 0 4px}}h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:6px 0 12px}}
.say{{background:#fff;border:2px solid #2A1D11;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#2A1D11;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #2A1D11}}.brief div{{padding:14px 16px 14px 0;font-size:14px}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
.sw{{display:inline-block;width:12px;height:12px;border:1px solid #2A1D11;vertical-align:-1px;margin-right:4px}}
article{{display:grid;grid-template-columns:1fr 330px;gap:40px;padding:40px 0;border-bottom:1px solid #2A1D11}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;color:#1E7D3E}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
.u{{color:#6E695F;border-top:2px solid #2A1D11;padding-top:12px}}.op{{display:block;text-align:center;background:#2A1D11;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#1E7D3E}}
.subs{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:20px}}.subs a{{color:#2A1D11;text-decoration:none;font-size:13px;font-weight:700;text-align:center}}
.subs img{{width:100%;display:block;border:2px solid #2A1D11;border-radius:12px;margin-bottom:4px}}
.ph{{width:330px;height:676px;border:10px solid #2A1D11;border-radius:44px;overflow:hidden;background:#2A1D11;box-shadow:0 0 0 2px #2A1D11}}
.ph iframe{{width:390px;height:800px;border:0;border-radius:34px;transform:scale(.796);transform-origin:0 0;display:block;background:#fff}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:900px){{article{{grid-template-columns:1fr}}.ph{{margin:0 auto}}header{{display:block}}header>img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><img class="lg" src="assets/lockup.png" alt="しげっち"><h1>サイトデザイン 5案</h1>
<p class="say">承認済みの5タブ構成で、方向性の違う5案を作りました。右のスマホ枠は本物のページなので、下のメニューを押せば5タブとも動きます。色はロゴ「担ぐ」の正本から拾った緑・山吹・焦げ茶の3色だけで、ロゴは正本の外側の白だけを抜いた透過版をそのまま載せています。どの番号で本実装に進むか教えてください。</p></div></header>
<div class="brief"><div><b>対象</b>ポイ活自動化「しげっち」</div><div><b>タブ</b>ダッシュボード／収穫／申し込み／交換／設定（下固定）</div><div><b>色</b><i class="sw" style="background:#1E7D3E"></i>#1E7D3E <i class="sw" style="background:#FFD02F"></i>#FFD02F <i class="sw" style="background:#2A1D11"></i>#2A1D11</div><div><b>本実装</b>番号が決まってから</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>対象は棚卸し済みの8件（楽天・JRE POINT・WAON POINT・ANA・ゆうゆう・メルペイ／メルカリ・リクルート・PayPay銀行）。残高と期限はサンプル値です。</li><li>収穫・申し込み・交換・設定の4タブは中身を揃え、見た目だけ各案の流儀で組んでいます。ダッシュボードは骨格から別物です。</li><li>スイッチやボタンは押せますが保存はしません。円換算はANAマイルだけ1マイル＝1.5円、他は1pt＝1円で計算しています。</li></ul></div>
</div></body></html>''')
print('ok')
