# しげっち サイト
- **本番（案4 カード一覧グリッド型・2026-12-04 決定）**: `app/` → https://yukitchy.github.io/mina-shigecchi-site-01/app/
  - 数字は全部 `app/data.json`（今はサンプル値）。実データに差し替える時はこのファイルだけ直す。円換算は `pts[].yen`（ANAマイルのみ1.5、他は1）
  - ロゴは ~/mina-shigecchi-logo-01/seihon の透過正本（shigecchi-lockup-t.png / shigecchi-icon-t.png）を `app/img/` に複製
  - 実測: `python3 -m http.server 8795` → `node tools/check-app.js`（390/360/1280幅・全タブ・？ポップアップ）。撮影は shots/app/
- 5案ボード（選定用・残置）: index.html と 1〜5/（tools/mk.py で生成、共通 shared/、実測 tools/check.js、ボード tools/board.py）
