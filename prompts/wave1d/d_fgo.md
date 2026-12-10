---
id: d_fgo
model: opencode-go/muse-ember-1.1-free
timeout: 600
outputs: data/d_fgo.json
validate: json
---
# 最終補完（ワーカーID: `d_fgo`、制限10分）
最初に `prompts/_common_research.md` を読み従うこと（--worker は `d_fgo`）。開始直後に `data/d_fgo.json` を
`{"worker": "d_fgo", "titles": [], "excluded": []}` で作成し、見つかり次第上書き保存。出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ。
**日本版の公式一次資料のみ**（韓国版・グローバル版・ファンサイト・攻略サイトは不可）。見つからなければ excluded に理由を書いて終了。

## 対象
`fategrandorder` Fate/Grand Order（日本版・DELiGHTWORKS/ラセングル）: 現在または直近の期間限定ピックアップ召喚の **ピックアップ★5サーヴァント1騎の提供割合**（例: 0.8%）。前回 https://webview.fate-go.jp/webview/summon/gacha-description_1after_story.html から ★5 1.0% は取得済み。同じ webview.fate-go.jp/webview/summon/ 配下や news.fate-go.jp の召喚告知から、ピックアップ個別の提供割合が載った日本語ページを探す。
ファクトの key: top_rarity_rate, pickup_rate, pack_price_yen, pack_currency_amount。
