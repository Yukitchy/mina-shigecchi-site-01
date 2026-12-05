# しげっち サイト
- **本番（案4 カード一覧グリッド型・2026-12-04 決定）**: `app/` → https://yukitchy.github.io/mina-shigecchi-site-01/app/
  - 数字は全部 `app/data.json`（今はサンプル値）。実データに差し替える時はこのファイルだけ直す。円換算は `pts[].yen`（ANAマイルのみ1.5、他は1）
  - ロゴは ~/mina-shigecchi-logo-01/seihon の透過正本（shigecchi-lockup-t.png / shigecchi-icon-t.png）を `app/img/` に複製
  - 実測: `python3 -m http.server 8795` → `node tools/check-app.js`（390/360/1280幅・全タブ・？ポップアップ）。撮影は shots/app/
- 5案ボード（選定用・残置）: index.html と 1〜5/（tools/mk.py で生成、共通 shared/、実測 tools/check.js、ボード tools/board.py）

## サービスロゴ（2026-12-04 追加）
カード右上に正方形30px（374px以下は22px）。画像は `app/img/svc-<id>-20261204.png`（96px）、参照は data.json の `pts[].logo`。
公式サイトの横長ロゴは、カードを大きくせずに置くと読めない大きさになるため、全件を正方形の公式マークにそろえた。

| サービス | 使った素材 | 取得元 |
|---|---|---|
| 楽天ポイント | 公式アプリ「楽天ポイントクラブ」アイコン | App Store id641501350（Rakuten Group） |
| JRE POINT | 公式アプリ「JRE POINT」アイコン | App Store id1081293054（JR東日本） |
| WAON POINT | 公式アプリ「WAONアプリ」アイコン | App Store id1471075782（イオンフィナンシャルサービス） |
| ANAマイレージクラブ | 公式アプリ「ANAマイレージクラブ」アイコン | App Store id1091951820（ANA） |
| ゆうゆうポイント | **専用ロゴなし**。ポイントが入っている「郵便局公式アプリ」のアイコン（〒マーク）で代替 | App Store id6450435935（日本郵便） |
| メルペイ／メルカリポイント | 公式アプリ「メルカリ」アイコン | App Store id667861049（Mercari） |
| リクルートポイント | 公式サイトのポイントマーク（透過）を白タイルに載せた | point.recruit.co.jp/img/icon/r_point_fabicon.ico |
| PayPay銀行 | 公式アプリ「PayPay銀行」アイコン | App Store id935061691（PayPay銀行） |

## カード配置5案（2026-12-05・≒円換算なし・選定待ち）
https://yukitchy.github.io/mina-shigecchi-site-01/cards/ ・ 生成 `python3 tools/cards.py`（各案は app/ を `<base>` で読みカード部分だけ差し替え）・実測撮影 `node tools/cards-check.js`（:8795配信中）→ もう一度 cards.py で高さ表を入れる

## PC表示の配置5案（2026-12-05・選定待ち）
https://yukitchy.github.io/mina-shigecchi-site-01/pc/ ・ 生成 `python3 tools/pc.py`（各案は app/ を `<base>` で読み、`@media (min-width:1024px)` と `matchMedia` のときだけ V.dash・ナビを差し替える。390px幅は本番と画素一致を確認済み）
1=多カラムグリッド / 2=サイドバー＋メイン / 3=失効ヒーロー / 4=表形式 / 5=ウィジェット分割。撮影は `python3 -m http.server 8796` を立てて headless Chrome 1440×900 → pc/shots/N.png（0=現行）、og.jpg は pc/index.html 上部 1200×630
