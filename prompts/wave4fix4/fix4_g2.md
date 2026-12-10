---
id: fix4_g2
model: opencode-go/deepseek-v4.1-flash
timeout: 1800
outputs: scripts/plot_martingale_gacha.py, output/martingale_and_gacha_trap.png
validate: exists
---
# グラフ2 クリーン書き直し（ワーカーID: `fix4_g2`）
`prompts/_common_impl.md` と `prompts/_common_plot.md` に従う。**画像は開かない**。
司令塔が画像を確認した結果、現スクリプト（`logs/plot_martingale_gacha.r4.py` に退避済み）は継ぎ足し修正で破綻している
（白いマスク矩形・半透明 bbox がタイトル・ラベル・L3 の棒を覆い、R1 は棒が xlim で切れている）。
**`scripts/plot_martingale_gacha.py` をゼロから書き直す**（データ読み込み部分は旧ファイルを参考にしてよい）。目標 350 行以内。

## 絶対禁止（今回の破綻原因）
- `Rectangle`/`add_patch` によるマスク、ラベル用の白 bbox（L1 注記ボックスと凡例枠だけは可）、alpha<1 のテキスト・棒、zorder 操作によるテキストの隠蔽。
- テキスト色は #191919 / #333333 / #666666 のみ。棒は alpha=1。

## 入力
- `data/sim_strategies.json`: `martingale_tradeoff`（p, k, success_prob, loss_on_fail_units）, `martingale_cliff`（k, success_prob_theory, loss_on_fail_yen, ev_theory_yen, ev_sim_yen）, `strategies`（id, name_ja, checkpoints, cp_p_profit_positive, cp_mean_profit）, `meta.unit`。
- `data/sim_gacha.json`: `titles[]`（id, title, yen_per_pull, scenarios[] の copies==1 の pity="with"/"without" で mean_pulls, p95_pulls, mean_yen, p95_yen）。

## レイアウト（figsize 19.2×10.8, dpi 200）
- 中央の縦区切り線: x=0.525（fig 座標, y 0.08〜0.95, #dddddd）。
- 左見出し: `fig.text(0.03, 0.975, "マーチンゲール法（倍賭け）の罠：\n勝率95%の裏に潜む“一撃破産の崖”と戦略別期待値", 25pt 太字, va="top")`
- 右見出し: `fig.text(0.545, 0.975, "主要ソシャゲ：期待課金額 vs 95%爆死ライン\n1体確保まで・天井あり／なし比較", 25pt 太字, va="top")`
- 左ブロック: `GridSpec(2, 1, left=0.06, right=0.495, top=0.80, bottom=0.17, hspace=0.62)`。
  下段を `GridSpecFromSubplotSpec(1, 4, width_ratios=[0.95, 0.52, 0.80, 0.72], wspace=0)` で [L2, 余白(戦略名用), L3a, L3テキスト列]。
- 右ブロック: `GridSpec(2, 1, left=0.60, right=0.975, top=0.80, bottom=0.17, height_ratios=[8, 12], hspace=0.42)`。
  R1, R2 それぞれ `GridSpecFromSubplotSpec(1, 2, width_ratios=[0.58, 0.42], wspace=0.03)` で [棒軸, テキスト列軸(axis off, ylim 共有)]。

## L1「成功率 vs 失敗時の損失」（上段）
- p ∈ {0.40, 0.45, 0.4865, 0.5} ごとに x=success_prob*100, y=loss_on_fail_units*unit（円, 対数）。色は固定パレット slot1〜4、線種 実線/破線/一点鎖線/点線、マーカー o/s/^/D（size 7）、lw 2。
- `xlim(40, 100.8)`, `ylim(500, 1e8)`。y 目盛フォーマッタ: 1e3「1千」1e4「1万」1e5「10万」1e6「100万」1e7「1千万」1e8「1億」。
- x 95〜100 を `axvspan(color="#efefef", zorder=0)`、その上端内側に「勝率95%超」(15pt, #666666)。
- 凡例は1つだけ: `loc="upper left", title="勝率 p", fontsize=15, framealpha=1`。直接ラベルは付けない。
- 強調点: p=0.4, k=6（martingale_cliff k=6 の success_prob_theory, loss_on_fail_yen）に黒丸リング。注記ボックス（白, edgecolor #cccccc）を axes 座標 (0.33, 0.96) va top に置き、矢印で強調点へ:
  「6段（資金6.3万円）で勝率95.3%\n→ 外れると −63,000円／1セッション\n期待値 −1,986円」（数値は JSON から整形）。
- 軸ラベル: x「1セッションの成功確率（%）」, y「失敗時の損失（円）」。パネル見出し「L1 成功率 vs 失敗時の損失」22pt。

## L2「段数別期待値（p=0.40）」
- martingale_cliff の k=1..12: 棒 = ev_sim_yen（slot1, width 0.7）、黒点 = ev_theory_yen。xticks 1..12 全部（15pt）。y フォーマッタ「−2,000」等。
- 注記（axes 座標 (0.03, 0.04), va bottom, 15pt #333333）: 「理論式 1000×(1−1.2^k) 円\n（Lean 定理 martingaleEV_eq）」。左下は棒が短く空いている。
- x ラベル「倍賭けの段数 k（棒＝シミュ, ●＝理論値）」。

## L3「100回後にプラスの人の割合と平均収支」
- `i = checkpoints.index(100)`; 戦略順: flat, martingale, cocomo, parlay, kelly, proportional5。表示名: 定額, マーチンゲール, ココモ, パーレー, ケリー, 比例5%（16pt, 右揃え, L3a の y 目盛ラベルとして）。
- L3a: 横棒 = cp_p_profit_positive[i]*100（色は固定パレット順 slot1..6）。`xlim(0, 25)`, 目盛「0%」「10%」「20%」。値ラベルは棒の右端+0.6 に「17.5%」(15pt)。ケリーは「0%（賭けない）」。
- L3 テキスト列（axis off, ylim 共有）: 列見出し「平均収支」(16pt 太字) と各行の値 cp_mean_profit[i] を「−62,332円」（ケリー「0円」）で右揃え 16pt。
- L3 の見出し「L3 100回後にプラスの人の割合と平均収支」22pt を L3a〜テキスト列の上に `fig.text`（L3a の左端に揃える）。
- 期待値（検算）: 定額 1.67%/−19,979円, マーチンゲール 17.48%/−62,332円, ココモ 19.93%/−54,797円, パーレー 3.69%/−31,163円, ケリー 0/0, 比例5% 1.01%/−62,774円。

## R1「1体確保の期待課金額（円）」/ R2「1体確保の回数」
- 表示名（短縮）: monster_strike→モンスト, puzzle_and_dragons→パズドラ, genshin→原神, starrail→スターレイル, zenless→ゼンレス, nikke→NIKKE。
  R1 は mean_yen が非 null のタイトルのみ（4本）、R2 は全6タイトル。色はタイトル→固定パレット slot（titles の出現順）で R1/R2 共通。
- 各タイトル 2 行: 上=天井あり（塗り）, 下=天井なし（facecolor="white", edgecolor=タイトル色, hatch="///", lw 1.4）。棒は 0〜p95、平均を黒丸（s=45, 白縁）で棒上に。中央値は描かない。
  行の高さ 0.36、タイトル間に 0.35 の間隔。y 目盛ラベル = タイトル名をペア中央に 1 回だけ（16pt）。
- xlim: R1 = (0, max(p95_yen)×1.06), 目盛 0, 10万, 20万, 30万（「10万円」形式）。R2 = (0, max(p95_pulls)×1.06), 目盛 0, 200, …, 1000。棒が xlim で切れないことを assert。
- テキスト列: 列見出し「平均 ｜ 95%ライン」(15pt 太字)、各行「あり 3.1万円 ｜ 5.4万円」「なし 9.9万円 ｜ 29.6万円」（R2 は「あり 101回 ｜ 180回」）を 15pt #191919 左揃え。
- 凡例（R1 の上部右、`fig.legend` ではなく R1 軸の `legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=3, framealpha=1, fontsize=14)`）:
  Patch(facecolor="#bbbbbb")「天井あり」, Patch(facecolor="white", edgecolor="#191919", hatch="///")「天井なし」, Line2D 黒丸「平均（棒の右端＝95%ライン）」。凡例がパネル見出しと重なるなら見出しを凡例の上に。
- パネル見出し: 「R1 1体確保までの課金額（円）」「R2 1体確保までの回数」22pt（`ax.set_title(loc="left", pad=…)`）。

## 下部
- 左注記 `fig.text(0.06, 0.085, ...)` 16pt #333333: 「どの戦略も 平均収支 ÷ 総賭け額 ≒ −20%（Lean 定理 expProfit_eq）／ケリー基準は f*=0（賭けない）」
- 右注記 `fig.text(0.545, 0.085, ...)` 16pt #333333: 「天井＋すり抜け後確定は常に天井なしの期待回数以下（Lean 定理 pityGuarantee_le_noPity）」
- フッター 2 行 `fig.text(0.03, 0.035 / 0.012, ...)` 15pt #333333: 「試行: 戦略 各100万人×最大1,000回・ガチャ 各シナリオ100万回／出典: 各ゲーム公式のガチャ提供割合・天井仕様・価格（取得 2026-12-10, sources_list.md）」「公式資料で確認できない項目は推測せず除外」

## 自己検査（必須・失敗時は修正して再実行）
- 保存サイズ (3840, 2160)。全 Text（目盛含む・空文字除く）の window extent が図内で、図端から 20px 以上内側。
- 異なる Text 同士の bbox 交差 0（同一軸の目盛ラベル同士は除外）。
- figure 内に `Rectangle` パッチが axes 背景・棒・凡例・注記ボックス以外に存在しない。全 Text の alpha が None または 1。
- 結果を `self-check ok: N texts` と出力。最後に `DONE fix4_g2`。
