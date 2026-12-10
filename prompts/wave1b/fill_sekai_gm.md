---
id: fill_sekai_gm
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/fill_sekai_gm.json
validate: json
---
# 補完調査ワーカー（ワーカーID: `fill_sekai_gm`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `fill_sekai_gm`）。
前回の調査では以下のタイトルで数値が欠けた。**欠けているキーだけ**を公式一次資料から埋めること。

## 対象
- `pjsekai` プロジェクトセカイ（pjsekai.sega.jp のお知らせ、公式ヘルプ）: 欠け = 通常の期間限定ガチャの top_rarity_rate（★4 3%）, pickup_rate（ピックアップ★4 1体の確率）, exchange_pulls（ガチャ300回で交換できる仕組み等の公式記述）, currency_per_pull（クリスタル300個で1回）, pack_currency_amount（10,000円パックのクリスタル数）。
- `gakuen_idolmaster` 学園アイドルマスター（gakumas.idolmaster-official.jp のお知らせ、公式ヘルプ）: 欠け = top_rarity_rate（SSR）, pickup_rate, exchange_pulls（交換pt 200 等の公式記述）, copies_for_max。既知: 1回=250ジュエル, 9800円=12300ジュエル。

## 探し方のヒント（必ず fetch_source.py で保存したテキストに数値が現れること）
- 公式サイトのニュース記事は JS 描画が多い。代替: 同じ記事の静的版（`news.<ドメイン>`、AMP版、`/sp/` 版）、公式ヘルプセンター/FAQ（zendesk 等）、
  公式が配信する JSON/API（ニュース本文を返す公開エンドポイント）、公式 PDF、公式サイトの「ガチャ提供割合」「確率表記」ページ、
  ゲーム内 Web ページ（公式ドメインでホストされた「詳細」「提供割合」ページ）。
- 有償通貨の価格は App Store（https://apps.apple.com/jp/app/...）または Google Play（https://play.google.com/store/apps/details?id=...&hl=ja）
  の公式掲載ページでも可（source_type="store_listing"）。App Store ページの「App内課金有り」一覧に「品名 ¥価格」が並ぶ。
- 1回の消費量（例: 10連=1600個）は公式のガチャ説明・ヘルプ・お知らせ本文に書かれていることが多い。
- 二次情報（攻略wiki・まとめ・個人ブログ）は不可。見つからなければ excluded に理由を書く。

## 出力 `data/fill_sekai_gm.json`
```json
{"worker": "fill_sekai_gm", "titles": [ {"id": "<下記のid>", "title": "...", "banner": "...", "facts": [ ...ファクト... ],
  "model": {"top_rate": .., "pickup_share": .., "pickup_rate": .., "hard_pity": .., "guarantee_after_lost": ..,
            "exchange_pulls": .., "currency_per_pull": .., "pack_price_yen": .., "pack_currency_amount": .., "yen_per_pull": .., "copies_for_max": ..},
  "excluded": [] } ], "excluded": [] }
```
- ファクトの key は: top_rarity_rate, pickup_rate, pickup_share, consolidated_top_rate, hard_pity_pulls, guarantee_after_lost,
  exchange_pulls, currency_per_pull, pack_price_yen, pack_currency_amount, copies_for_max。
- `yen_per_pull` などの計算値はファクトにせず model にだけ書く（計算式を model.note に書く）。
