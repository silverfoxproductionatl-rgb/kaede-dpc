# 新宿かえで歯科・形成外科 リニューアル提案サイト

kaede-dpc.com のリニューアル提案用プレビューです（制作：Silver Fox Production ATL, Inc.）。

- 公開URL: https://silverfoxproductionatl-rgb.github.io/kaede-dpc/
- 構成: 静的サイト（HTML / CSS / JavaScript、ビルド不要で動作）
- 提案用のため `noindex` と `robots.txt` で検索エンジンの登録を止めています。

## ファイル構成
- `index.html` … `tools/build.py` が生成するトップページ
- `assets/style.css` … デザイン
- `assets/app.js` … 共通カードコンポーネント（拡大表示、左右スワイプ／マウスドラッグ、矢印・←→キー、下スワイプ・外側クリック・Escで閉じる、スクロール位置の復帰）
- `img/` … 既存サイトから取得した写真・ロゴ（WebPに軽量化）

## 更新方法
1. `tools/build.py` の文章・料金・ドクター情報などを編集
2. `python3 tools/build.py` を実行して `index.html` を再生成
3. コミットして `main` に push → GitHub Pages に自動反映
   （CSS/JSは `?v=日時` 付きで読み込むため、更新時に古いキャッシュが残りにくい構成です）

カードを追加する場合は `card()` 関数を使うと、すべての操作性が自動で適用されます。

## 正式公開時に必要な作業
- `noindex` と `robots.txt` の解除、canonical / OGP / sitemap を正式ドメインに変更
- 各治療の詳細ページ（現在は既存サイトへリンク）を新デザインで移植
