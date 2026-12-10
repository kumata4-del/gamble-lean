---
id: c_ba_genshin
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/c_ba_genshin.json
validate: json
---
# 補完調査ワーカー第2弾（ワーカーID: `c_ba_genshin`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `c_ba_genshin`）。
**開始直後に** `data/c_ba_genshin.json` を `{"worker": "c_ba_genshin", "titles": [], "excluded": []}` で作成し、1タイトル終わるごとに上書き保存すること（時間切れ対策）。
出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ（titles[].id / facts / model / excluded）。各タイトル最大4分で切り上げる。

## 対象と欠けているキー
- `bluearchive` ブルーアーカイブ: pack_currency_amount（¥10,000「青輝石Ⅶ」等の最高額パックの青輝石個数）。既知: ★3 3%, ピックアップ 0.7%, 200で交換, 1回=青輝石120。
- `genshin` 原神: currency_per_pull（「祈願1回＝紡がれた運命/紛れた運命1個」かつ「紛れた/紡がれた運命1個＝原石160個」等、**交換レートを明示した**公式記述。「原石1600（祈願10回分）」のような明示も可）。
- `gakuen_idolmaster` 学園アイドルマスター: 通常（期間限定でない・回数制限なし）の最高額ジュエルパックの価格と個数、top_rarity_rate（SSR）, pickup_rate。

## 探し方のヒント
- 確率は「提供割合」「排出率」「出現率」「確率表記」で公式サイト内検索。ゲーム内Webビュー（公式ドメイン）、公式ヘルプ/FAQ、
  公式ニュースの静的HTML/AMP/JSON版、他言語の公式ページ（日本版と同一仕様と明記されている場合のみ）を試す。
- パック個数・価格: App Store（https://apps.apple.com/jp/app/...）の「App内課金有り」一覧、または公式の価格表/資金決済法表示。
- 「1回あたり消費量」は「10連=○○個」「○○個（ガチャ10回分）」等の公式記述。
- 見つからないキーは excluded に理由を書く。推測・記憶・攻略サイトは不可。
