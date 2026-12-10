---
id: qa_f4
model: opencode-go/muse-ember-1.1-free
timeout: 600
outputs: data/qa_f4.json
validate: json
attach: output/04_gacha_pity.png
---
# 4Kグラフ画像の視覚検品（ワーカーID: `qa_f4`）
添付画像 `output/04_gacha_pity.png`（3840×2160, 「主要ソシャゲ：1体確保までの課金額と回数（天井あり/なし）」）を **目視で** 厳しく検品する。コードは書かない・編集しない。結果だけを `data/qa_f4.json` に書く。
X Premium の投稿に4枚組で添付する画像の1枚。**表示サイズの想定は横1920px（Xの拡大表示）**。スマホ縮小時の可読性は評価対象外。

## 設計意図（これらは意図どおりなので問題にしない）
棒はタイトル名が軸に書かれているので単色（青）。塗り=天井あり, ハッチ=天井なし, 黒丸=平均, 棒の右端=95%ライン。中央値は描かない設計。モンスト・パズドラは天井の仕様が無いので1行（天井なし※）。右の列は平均と95%ラインの数値。

## チェック項目（各項目を必ず判定）
1. 文字化け・豆腐（□）・欠けた日本語グリフ
2. 文字同士・文字と点/線/棒の **重なり**、凡例が点や線を隠している箇所
3. **見切れ**（画像端・パネル端で切れている文字や図形）、パネル同士の重なり
4. 横1920px表示で読めない小さすぎる文字
5. タイトル・軸ラベル・凡例・注記・フッターの欠落、ラベルと点/線の対応が分からない箇所
6. 軸目盛・単位の誤り、明らかに不自然な値
7. 色の区別がつかない系列

## 出力 `data/qa_f4.json`
```json
{"image": "output/04_gacha_pity.png", "pass": true/false,
 "issues": [ {"severity": "high|medium|low", "panel": "パネル名 または title/footer",
              "problem": "何がどこでどう問題か（具体的に）", "fix_instruction": "matplotlib でどう直すか"} ],
 "summary": "総評1〜2文"}
```
- high/medium が1つでもあれば pass=false。問題が無ければ issues は空配列で pass=true。最後に `DONE qa_f4` と出力。
