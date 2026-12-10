---
id: d_ba
model: opencode-go/muse-ember-1.1-free
timeout: 600
outputs: data/d_ba.json
validate: json
---
# 最終補完（ワーカーID: `d_ba`、制限10分）
最初に `prompts/_common_research.md` を読み従うこと（--worker は `d_ba`）。開始直後に `data/d_ba.json` を
`{"worker": "d_ba", "titles": [], "excluded": []}` で作成し、見つかり次第上書き保存。出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ。
**日本版の公式一次資料のみ**（韓国版・グローバル版・ファンサイト・攻略サイトは不可）。見つからなければ excluded に理由を書いて終了。

## 対象
`bluearchive` ブルーアーカイブ（日本版・Yostar）: **ピックアップ★3生徒1人の排出率**と、¥10,000 等の最高額パックの青輝石個数。bluearchive.jp / api-web.bluearchive.jp（前回 news/detail?id=628 は取得成功）のニュースAPIや公式ヘルプを探す。グローバル版（Nexon）は不可。
ファクトの key: top_rarity_rate, pickup_rate, pack_price_yen, pack_currency_amount。
