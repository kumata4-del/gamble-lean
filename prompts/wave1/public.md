---
id: public
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/public_gamble.json
validate: json
---
# Worker-Public（ワーカーID: `public`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと。

## 調査項目（各競技の公式サイト／施行者団体を最優先）
1. **ボートレース**（boatrace.jp など）: 舟券の種類（3連単・3連複・2連単・2連複・拡連複・単勝・複勝）と払戻率、1レースの出走艇数（6艇）。
2. **競輪**（keirin.jp / JKA など）: 車券の種類と払戻率（券種別に異なる場合は全て）、1レースの最大出走車数。
   チャリロト等の重勝式があれば払戻率も。
3. **オートレース**（autorace.jp など）: 車券の種類と払戻率、1レースの最大出走車数（8車）。
4. **スポーツくじ toto / BIG**（toto-growing.com / sport.toto 公式, JSC 日本スポーツ振興センター）: 払戻率、1口価格、
   BIG/MEGA BIG/toto(13試合)/mini toto/totoGOAL 等の1等当せん確率・1等最高当せん金（キャリーオーバー時上限含む）。
5. （余力があれば）**地方競馬**（keiba.go.jp）: 券種別払戻率。

## 出力 `data/public_gamble.json` の形式
```json
{
  "worker": "public",
  "games": [
    {"id": "boatrace", "name_ja": "ボートレース",
     "rules": [ {"key": "runners", ...} ],
     "bet_types": [ {"id": "sanrentan", "name_ja": "3連単", "facts": [ {"key": "payout_rate", ...} ]}, ... ]},
    {"id": "keirin", ...}, {"id": "autorace", ...},
    {"id": "toto", "name_ja": "スポーツくじ",
     "products": [ {"id": "big", "name_ja": "BIG", "facts": [ {"key": "ticket_price_yen"...}, {"key": "payout_rate"...},
                    {"key": "first_prize_prob", "value_str": "1/4782969", ...}, {"key": "first_prize_max_yen", ...} ]}, ... ]},
    {"id": "chiho_keiba", ...}
  ],
  "excluded": []
}
```
