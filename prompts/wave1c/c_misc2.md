---
id: c_misc2
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/c_misc2.json
validate: json
---
# 補完調査ワーカー第2弾（ワーカーID: `c_misc2`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `c_misc2`）。
**開始直後に** `data/c_misc2.json` を `{"worker": "c_misc2", "titles": [], "excluded": []}` で作成し、1タイトル終わるごとに上書き保存すること（時間切れ対策）。
出力形式は `prompts/wave1b/fill_hoyo.md` の「出力」節と同じ（titles[].id / facts / model / excluded）。各タイトル最大4分で切り上げる。

## 対象と欠けているキー
- `arknights` アークナイツ: pickup_share（★6が出た時にピックアップ★6である割合）, ★6 確率上昇（ソフト天井）の公式ルール（何回目から何%ずつ上昇するか: key=soft_pity_start, soft_pity_step）, pack_price_yen/pack_currency_amount（純正源石の最高額パック）と純正源石1個=合成玉180個の換算（key=conversion_note として facts に、value=180）。既知: ★6 2%, 99回目で確定, 1回=合成玉600。
- `nikke` 勝利の女神：NIKKE: top_rarity_rate（SSR）, pickup_rate, exchange_pulls（ゴールドマイレージ交換に必要な回数）, currency_per_pull（ジュエル）, pack_price_yen/pack_currency_amount, copies_for_max。

## 探し方のヒント
- 確率は「提供割合」「排出率」「出現率」「確率表記」で公式サイト内検索。ゲーム内Webビュー（公式ドメイン）、公式ヘルプ/FAQ、
  公式ニュースの静的HTML/AMP/JSON版、他言語の公式ページ（日本版と同一仕様と明記されている場合のみ）を試す。
- パック個数・価格: App Store（https://apps.apple.com/jp/app/...）の「App内課金有り」一覧、または公式の価格表/資金決済法表示。
- 「1回あたり消費量」は「10連=○○個」「○○個（ガチャ10回分）」等の公式記述。
- 見つからないキーは excluded に理由を書く。推測・記憶・攻略サイトは不可。
