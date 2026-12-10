---
id: fill_uma_gbf
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/fill_uma_gbf.json
validate: json
---
# 補完調査ワーカー（ワーカーID: `fill_uma_gbf`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと（fetch_source.py の --worker は `fill_uma_gbf`）。
前回の調査では以下のタイトルで数値が欠けた。**欠けているキーだけ**を公式一次資料から埋めること。

## 対象
- `umamusume` ウマ娘 プリティーダービー（umamusume.jp のニュース、公式ヘルプ）: 欠け = top_rarity_rate（★3 3%）, pickup_rate（ピックアップ★3 0.75% 等）, currency_per_pull（ジュエル150個で1回）, pack_price_yen/pack_currency_amount（有償ジュエル最高額パック）, copies_for_max（完凸=本体+4）。既知: 200ptで交換（exchange_pulls=200）。
- `granblue` グランブルーファンタジー（granbluefantasy.jp の静的ページ、公式ヘルプ help.granbluefantasy.jp 等）: 欠け = top_rarity_rate（SSR 3%）, pickup_rate, exchange_pulls（300回で交換＝天井）, currency_per_pull（宝晶石300個で1回）, pack_price_yen/pack_currency_amount。

## 探し方のヒント（必ず fetch_source.py で保存したテキストに数値が現れること）
- 公式サイトのニュース記事は JS 描画が多い。代替: 同じ記事の静的版（`news.<ドメイン>`、AMP版、`/sp/` 版）、公式ヘルプセンター/FAQ（zendesk 等）、
  公式が配信する JSON/API（ニュース本文を返す公開エンドポイント）、公式 PDF、公式サイトの「ガチャ提供割合」「確率表記」ページ、
  ゲーム内 Web ページ（公式ドメインでホストされた「詳細」「提供割合」ページ）。
- 有償通貨の価格は App Store（https://apps.apple.com/jp/app/...）または Google Play（https://play.google.com/store/apps/details?id=...&hl=ja）
  の公式掲載ページでも可（source_type="store_listing"）。App Store ページの「App内課金有り」一覧に「品名 ¥価格」が並ぶ。
- 1回の消費量（例: 10連=1600個）は公式のガチャ説明・ヘルプ・お知らせ本文に書かれていることが多い。
- 二次情報（攻略wiki・まとめ・個人ブログ）は不可。見つからなければ excluded に理由を書く。

## 出力 `data/fill_uma_gbf.json`
```json
{"worker": "fill_uma_gbf", "titles": [ {"id": "<下記のid>", "title": "...", "banner": "...", "facts": [ ...ファクト... ],
  "model": {"top_rate": .., "pickup_share": .., "pickup_rate": .., "hard_pity": .., "guarantee_after_lost": ..,
            "exchange_pulls": .., "currency_per_pull": .., "pack_price_yen": .., "pack_currency_amount": .., "yen_per_pull": .., "copies_for_max": ..},
  "excluded": [] } ], "excluded": [] }
```
- ファクトの key は: top_rarity_rate, pickup_rate, pickup_share, consolidated_top_rate, hard_pity_pulls, guarantee_after_lost,
  exchange_pulls, currency_per_pull, pack_price_yen, pack_currency_amount, copies_for_max。
- `yen_per_pull` などの計算値はファクトにせず model にだけ書く（計算式を model.note に書く）。
