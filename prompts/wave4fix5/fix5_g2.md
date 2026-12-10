---
id: fix5_g2
model: opencode-go/deepseek-v4.1-flash
timeout: 900
outputs: scripts/plot_martingale_gacha.py, output/martingale_and_gacha_trap.png
validate: exists
---
# グラフ2 局所修正（ワーカーID: `fix5_g2`）
`prompts/_common_plot.md` に従う。対象 `scripts/plot_martingale_gacha.py`（書き直し済み・概ね完成）。**画像は開かない**。
司令塔が画像を確認済み。以下の 3 点**だけ**直す。他は変更しない。

1. **L1 の y 目盛ラベルが誤り（最重要・数値の誤表示）**: 現在の表示は 上から「1億, 1千万, 1100万, 110万, 11万, 11千」。
   正しくは 1e8「1億」, 1e7「1千万」, 1e6「100万」, 1e5「10万」, 1e4「1万」, 1e3「1千」。
   フォーマッタを `{1e3:"1千",1e4:"1万",1e5:"10万",1e6:"100万",1e7:"1千万",1e8:"1億"}` の辞書引き（`round(v)` をキー、該当なしは空文字）に置き換え、
   目盛位置を `FixedLocator([1e3,1e4,1e5,1e6,1e7,1e8])`、副目盛ラベルは `NullFormatter()` にする。
   保存前に `[t.get_text() for t in axL1.get_yticklabels()]` を表示し、上記 6 つ以外の文字列が無いことを assert。
2. **L2 の理論式注記が k=10〜12 の棒に重なっている**: 注記を軸内から外し、L2 見出しの直下・軸の上に置く:
   `axL2.set_title("L2 段数別期待値（p=0.40）", loc="left", pad=100)` とし、
   `axL2.text(0.0, 1.03, "理論値 1000×(1−1.2^k) 円\n（Lean 定理 martingaleEV_eq）", transform=axL2.transAxes, ha="left", va="bottom", fontsize=15, color="#333333")`。
   L1 の x 軸ラベルや L3 見出しと重ならないことを自己検査で確認（重なる場合は左ブロック GridSpec の hspace を 0.62→0.75 に）。
3. **L2 の x 目盛が「101112」と密着**: `set_xticks([2,4,6,8,10,12])`（15pt）。x ラベルは現状維持。
   あわせて L3a の戦略名「マーチンゲール」と L2 の k=12 の棒の間に 20px 以上の隙間を確保（不足なら下段 width_ratios の 2 番目 0.52→0.60）。

`python scripts/plot_martingale_gacha.py` が自己検査 OK で 3840×2160 を保存すること。最後に `DONE fix5_g2`。
