---
id: d_uma
model: opencode-go/muse-ember-1.1-free
timeout: 600
outputs: data/d_uma.json
validate: json
---
# 最終補完（ワーカーID: `d_uma`、制限10分）
最初に `prompts/_common_research.md` を読み従うこと（--worker は `d_uma`）。開始直後に `data/d_uma.json` を
`{"worker": "d_uma", "titles": [], "excluded": []}` で作成し、見つかり次第上書き保存。出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ。
**日本版の公式一次資料のみ**（韓国版・グローバル版・ファンサイト・攻略サイトは不可）。見つからなければ excluded に理由を書いて終了。

## 対象
`umamusume` ウマ娘 プリティーダービー（日本版・Cygames）: **★3育成ウマ娘の提供割合（3%）とピックアップ★3 1人の提供割合**。umamusume.jp ドメイン（ニュース API・ゲーム内Webビュー・ヘルプ）を探す。韓国版/繁体字版は不可。
ファクトの key: top_rarity_rate, pickup_rate, pack_price_yen, pack_currency_amount。
