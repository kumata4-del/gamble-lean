---
id: jra
model: opencode-go/muse-ember-1.1-free
timeout: 900
outputs: data/jra.json
validate: json
---
# Worker-JRA（ワーカーID: `jra`）

最初に `prompts/_common_research.md` を read ツールで読み、そのルールに完全に従うこと。

## 調査項目
1. **JRA 全9券種の公式払戻率**（単勝・複勝・枠連・馬連・ワイド・馬単・3連複・3連単・WIN5）
   - 起点: https://www.jra.go.jp/kouza/baken/index.html （券種ごとの払戻率表がこのページ、または同サイト内のリンク先にある。
     WIN5 は https://www.jra.go.jp/kouza/baken/win5.html などを探す）
2. **フルゲート（1レース最大出走頭数 18頭）** と **WIN5 の対象レース数（5レース）** の公式記述（あれば）。
3. **人気別成績（公開統計）**: 直近の1年間（2025年 または 2024年）の JRA 全レースについて、1番人気〜18番人気（最低でも1〜10番人気）の
   「勝率」と「単勝回収率」（できれば複勝率・複勝回収率も）。JRA-VAN、netkeiba、競馬ラボ、うまなり等の公開統計ページを
   websearch で探し、表が抽出テキストに含まれるページを fetch_source.py で保存する。
   集計期間と対象（JRA全場・全レース等）も記録する。

## 出力 `data/jra.json` の形式
```json
{
  "worker": "jra",
  "bet_types": [
    {"id": "tansho", "name_ja": "単勝", "facts": [ <payout_rate ファクト> ]},
    {"id": "fukusho", "name_ja": "複勝", "facts": [...]},
    {"id": "wakuren", "name_ja": "枠連", "facts": [...]},
    {"id": "umaren", "name_ja": "馬連", "facts": [...]},
    {"id": "wide", "name_ja": "ワイド", "facts": [...]},
    {"id": "umatan", "name_ja": "馬単", "facts": [...]},
    {"id": "sanrenpuku", "name_ja": "3連複", "facts": [...]},
    {"id": "sanrentan", "name_ja": "3連単", "facts": [...]},
    {"id": "win5", "name_ja": "WIN5", "facts": [...]}
  ],
  "rules": [ <ファクト: key = "max_runners" / "win5_races" など> ],
  "popularity_stats": {
    "period": "2025年1月〜12月", "scope": "JRA全レース", "source_url": "...", "source_type": "public_statistics",
    "rows": [
      {"rank": 1, "facts": [ {"key": "win_rate", ...}, {"key": "tansho_return_rate", ...},
                             {"key": "place_rate", ...}, {"key": "fukusho_return_rate", ...} ]},
      ...
    ]
  },
  "excluded": []
}
```
ファクトの `key` は券種では `payout_rate`。人気別では `win_rate`, `tansho_return_rate`, `place_rate`, `fukusho_return_rate`。
