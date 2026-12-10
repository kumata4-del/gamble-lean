---
id: qa_g2
model: opencode-go/muse-ember-1.1-free
timeout: 600
outputs: data/qa_g2.json
validate: json
attach: output/martingale_and_gacha_trap.png
---
# 4Kグラフ画像の視覚検品（ワーカーID: `qa_g2`）
添付画像 `output/martingale_and_gacha_trap.png`（3840×2160, 「左: マーチンゲール法（倍賭け）の罠 / 右: 主要ソシャゲ 1体確保の期待課金額 vs 95%爆死ライン」）を **目視で** 厳しく検品する。仕様書は `prompts/wave4gen/g2.md` と `prompts/_common_plot.md`（read ツールで読む）。
コードは書かない・編集しない。結果だけを `data/qa_g2.json` に書く。

## チェック項目（各項目を必ず判定）
1. 文字化け・豆腐（□）・欠けた日本語グリフ
2. 文字同士・文字と点/線/棒の **重なり**（ラベル衝突、凡例が点や線を隠している等）
3. **見切れ**（画像端・パネル端で切れている文字や図形）、パネル同士の重なり
4. 4Kを縮小表示（スマホ幅）しても読める文字サイズか（小さすぎる文字の箇所）
5. 仕様書にある要素（タイトル・各パネル・軸ラベル・凡例・注記・フッター）の欠落
6. 軸目盛・単位の誤り、明らかに不自然な値（負の割合、範囲外など）
7. 色の区別がつかない系列、読みにくい配色

## 出力 `data/qa_g2.json`
```json
{"image": "output/martingale_and_gacha_trap.png", "pass": true/false,
 "issues": [ {"severity": "high|medium|low", "panel": "A/B/C/L1/R1/... または title/footer",
              "problem": "何がどこでどう問題か（具体的に）",
              "fix_instruction": "matplotlib でどう直すか（例: ラベルを右に 40px ずらす, fontsize を 15→18, ylim を 0〜60 に）"} ],
 "summary": "総評1〜2文"}
```
- high/medium が1つでもあれば pass=false。問題が無ければ issues は空配列で pass=true。最後に `DONE qa_g2` と出力。
