---
id: lottery
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/lottery.json
validate: json
---
# Worker-Lottery（ワーカーID: `lottery`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと。

## 調査項目（公式: takarakuji-official.jp を最優先。PDFの当せん金・本数表があれば pdfs/ に保存）
1. **宝くじの払戻率（当せん金の割合）と法定上限**: https://www.takarakuji-official.jp/about/proceeds/top.html
   （「当せん金として当せん者に支払われる割合」「当せん金付証票法で50%を超えない」等の記述）
2. **2026年 年末ジャンボ宝くじ**（今年=2026年に発売の回）: 1枚の価格、1ユニットの枚数、発売ユニット数（予定）、
   等級ごとの「当せん金」と「1ユニットあたり本数」（1等・前後賞・組違い賞・2等〜7等等すべて）。
   見つからない場合は「年末ジャンボ」ページの最新回で可（回号と発売年を必ず記録）。
3. **2026年 年末ジャンボミニ**: 同上（価格・ユニット枚数・等級別当せん金と本数）。
4. **ロト7・ロト6・ミニロト**: 1口価格、等級別の当せん確率（または当せん条件と組合せ数）、
   公式が示す「理論上の当せん金（理論値）」や1等最高額・キャリーオーバー時上限。
5. **ナンバーズ3・ナンバーズ4**: 1口価格、申込タイプ別（ストレート／ボックス／セット／ミニ）の当せん確率と理論上の当せん金。

## 出力 `data/lottery.json` の形式
```json
{
  "worker": "lottery",
  "general": {"facts": [ {"key": "payout_share", ...}, {"key": "legal_payout_cap", ...} ]},
  "games": [
    {
      "id": "nenmatsu_jumbo_2026", "name_ja": "年末ジャンボ宝くじ", "edition": "第xxxx回全国自治宝くじ（2026年）",
      "facts": [ {"key": "ticket_price_yen", ...}, {"key": "tickets_per_unit", ...}, {"key": "units", ...} ],
      "prize_table": [
        {"tier": "1等", "prize_yen": 700000000, "count_per_unit": 1, "facts": [ <当せん金と本数の根拠ファクト（key: "prize_yen", "count_per_unit"）> ]},
        ...
      ]
    },
    {"id": "nenmatsu_jumbo_mini_2026", ...},
    {"id": "loto7", "name_ja": "ロト7", "facts": [ {"key": "ticket_price_yen"...}, ... ],
     "prize_table": [ {"tier": "1等", "prob": "1/10295472", "theoretical_prize_yen": ..., "facts": [...]} , ... ]},
    {"id": "loto6", ...}, {"id": "miniloto", ...},
    {"id": "numbers3", "facts": [...], "types": [ {"type": "ストレート", "prob": "1/1000", "theoretical_prize_yen": 90000, "facts": [...]}, ... ]},
    {"id": "numbers4", ...}
  ],
  "excluded": []
}
```
