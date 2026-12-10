---
id: gacha_b
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/gacha_b.json
validate: json
---
# Worker-Gacha-B（ワーカーID: `gacha_b`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと。

## 対象タイトル（この順に処理）
プロジェクトセカイ カラフルステージ！ feat. 初音ミク、学園アイドルマスター、パズル＆ドラゴンズ、モンスターストライク、Pokémon Trading Card Game Pocket（ポケポケ）、アークナイツ、勝利の女神：NIKKE、（余力があれば）ドラゴンボールZ ドッカンバトル

## 各タイトルで調べること（運営公式サイト・公式お知らせ・公式ヘルプ/FAQ・公式X告知リンク先・ストア公式掲載が根拠）
「現在の通常の**期間限定ピックアップ（キャラクター）ガチャ**」を代表として1つ選び、以下を記録する。
1. 最高レアリティの排出率（例: ★5 0.6%）、ピックアップ対象1体の排出率（またはピックアップ割合 50% 等）。
2. 天井・救済の仕様: 種類（例: 90回で★5確定＝hard / 200回で交換ポイント＝exchange / なし＝none）、回数、
   すり抜け後の次回確定（確定枠の持ち越し）、天井カウントの引き継ぎ。公式に「最低保証確率込みの総合確率」があれば記録。
3. 1回の消費量（例: 1回=原石160個、10連=1600個）と、有償通貨の購入価格（最も高額な通常パックの価格と個数。
   初回ボーナスは除く）。→ 1回あたり円 = 価格 ÷ 個数 × 1回の消費量。公式ページに価格表が無い場合は
   App Store / Google Play の公式掲載ページでも可（source_type を "store_listing" にする）。
4. 「完凸」に必要な同一キャラの枚数（例: 原神は本体+命ノ星座6 = 7体）。公式ヘルプ等に根拠が無ければ excluded に回す。

## 出力 `data/gacha_b.json` の形式
```json
{
  "worker": "gacha_b",
  "titles": [
    {
      "id": "genshin", "title": "原神", "publisher": "HoYoverse", "banner": "イベント祈願・キャラクター",
      "facts": [
        {"key": "top_rarity_rate", ...}, {"key": "pickup_share", ...} 又は {"key": "pickup_rate", ...},
        {"key": "consolidated_top_rate", ...}, {"key": "hard_pity_pulls", ...}, {"key": "guarantee_after_lost", "value": true, ...},
        {"key": "exchange_pulls", ...}, {"key": "currency_per_pull", ...}, {"key": "pack_price_yen", ...},
        {"key": "pack_currency_amount", ...}, {"key": "copies_for_max", ...}
      ],
      "model": {
        "top_rate": 0.006, "pickup_share": 0.5, "pickup_rate": null, "hard_pity": 90, "guarantee_after_lost": true,
        "exchange_pulls": null, "currency_per_pull": 160, "pack_price_yen": 12000, "pack_currency_amount": 8080,
        "yen_per_pull": 237.6, "copies_for_max": 7
      },
      "excluded": [ {"item": "...", "reason": "..."} ]
    }
  ],
  "excluded": []
}
```
- `model` の各値は必ず同じタイトルの `facts` から導けること（導けない値は null）。上記の数値例は形式の説明用であり、
  実際の値は必ず取得した一次資料から転記すること。
- ピックアップ率が「★5のうち50%」のような割合表記なら `pickup_share`、「0.7%」のような絶対値なら `pickup_rate` を使う。
- 時間が足りない場合は取得できたタイトルだけで良い（取得できなかったタイトルは top-level の excluded に理由付きで記載）。
