---
id: fill_misc
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/fill_misc.json
validate: json
---
# 補完調査ワーカー（ワーカーID: `fill_misc`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `fill_misc`）。
前回の調査では以下のタイトルで数値が欠けた。**欠けているキーだけ**を公式一次資料から埋めること。

## 対象
- `arknights` アークナイツ（arknights.jp のお知らせ）: 欠け = pickup_share（★6排出時のピックアップ割合 50%/70% 等）, pack_price_yen/pack_currency_amount（純正源石の最高額パック）、合成玉600=1回の根拠と純正源石1個=合成玉180個の換算の公式記述, copies_for_max（潜在6=6体）。既知: ★6 2%, 99回で確定。
- `nikke` 勝利の女神：NIKKE（nikke-jp.com のお知らせ、公式 X 以外の公式ページ、App Store）: top_rarity_rate（SSR 4%）, pickup_rate（2%）, exchange_pulls（ゴールドマイレージ200で交換）, currency_per_pull（ジュエル300）, pack_price_yen/pack_currency_amount, copies_for_max。
- `puzzle_and_dragons` パズル＆ドラゴンズ: 代表ガチャの★最高レア/対象の排出率（公式のガチャ確率表記ページ）。既知: 魔法石5個で1回, 5000円=85個。
- `monster_strike` モンスターストライク: 既知 pickup_rate 0.6%, 1回=オーブ5個, 10,000円=180個（App Store/公式）。currency_per_pull=5 の根拠となる公式記述（「オーブ5個で1回」）を探す。

## 探し方のヒント（必ず fetch_source.py で保存したテキストに数値が現れること）
- 公式サイトのニュース記事は JS 描画が多い。代替: 同じ記事の静的版（`news.<ドメイン>`、AMP版、`/sp/` 版）、公式ヘルプセンター/FAQ（zendesk 等）、
  公式が配信する JSON/API（ニュース本文を返す公開エンドポイント）、公式 PDF、公式サイトの「ガチャ提供割合」「確率表記」ページ、
  ゲーム内 Web ページ（公式ドメインでホストされた「詳細」「提供割合」ページ）。
- 有償通貨の価格は App Store（https://apps.apple.com/jp/app/...）または Google Play（https://play.google.com/store/apps/details?id=...&hl=ja）
  の公式掲載ページでも可（source_type="store_listing"）。App Store ページの「App内課金有り」一覧に「品名 ¥価格」が並ぶ。
- 1回の消費量（例: 10連=1600個）は公式のガチャ説明・ヘルプ・お知らせ本文に書かれていることが多い。
- 二次情報（攻略wiki・まとめ・個人ブログ）は不可。見つからなければ excluded に理由を書く。

## 出力 `data/fill_misc.json`
```json
{"worker": "fill_misc", "titles": [ {"id": "<下記のid>", "title": "...", "banner": "...", "facts": [ ...ファクト... ],
  "model": {"top_rate": .., "pickup_share": .., "pickup_rate": .., "hard_pity": .., "guarantee_after_lost": ..,
            "exchange_pulls": .., "currency_per_pull": .., "pack_price_yen": .., "pack_currency_amount": .., "yen_per_pull": .., "copies_for_max": ..},
  "excluded": [] } ], "excluded": [] }
```
- ファクトの key は: top_rarity_rate, pickup_rate, pickup_share, consolidated_top_rate, hard_pity_pulls, guarantee_after_lost,
  exchange_pulls, currency_per_pull, pack_price_yen, pack_currency_amount, copies_for_max。
- `yen_per_pull` などの計算値はファクトにせず model にだけ書く（計算式を model.note に書く）。
