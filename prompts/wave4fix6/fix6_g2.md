---
id: fix6_g2
model: opencode-go/deepseek-v4.1-flash
timeout: 900
outputs: scripts/plot_martingale_gacha.py, output/martingale_and_gacha_trap.png
validate: exists
---
# グラフ2 最終微修正（ワーカーID: `fix6_g2`）
`prompts/_common_plot.md` に従う。対象 `scripts/plot_martingale_gacha.py`（完成済み。以下**だけ**変更）。**画像は開かない**。
（中央値マーカー無し・L3 平均収支をテキスト列で示す設計は司令塔の決定なので変更しない。）

1. L1: マーカーが軸端で半分切れないよう `xlim(38.5, 101.5)`。灰色帯ラベルを「勝率95%超ゾーン」に。
2. R1 凡例の「天井あり」スウォッチを灰色ベタから `Patch(facecolor="#191919")`（濃色ベタ＝実色の塗り棒を表す）に変え、ラベルを「塗り＝天井あり」「ハッチ＝天井なし」に。
3. R2 にも R1 と同じ凡例を付ける（R2 見出しと重ならない位置、自己検査で確認）。
4. R2 の原神・NIKKE の表示名を「原神（回数のみ）」「NIKKE（回数のみ）」に（y ラベル列の幅が足りなければ右ブロック left を 0.60→0.62 に、自己検査で区切り線との重なり 0 を確認）。
5. R1/R2 のタイトル並び順をそれぞれ「天井あり平均」の降順に（R1: モンスト, パズドラ, スターレイル, ゼンレス の順になるはず）。色はタイトル固定のまま。
6. 右下注記を 2 行に: 「天井＋すり抜け後確定は常に天井なしの期待回数以下（Lean 定理 pityGuarantee_le_noPity）\n天井なし＝毎回同じ確率の独立試行（ハッチ棒）」。
7. 自己検査 OK で 3840×2160 を保存。最後に `DONE fix6_g2`。
