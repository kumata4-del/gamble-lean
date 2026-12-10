---
id: sim_b_fix
model: opencode-go/deepseek-v4.1-flash
timeout: 1500
outputs: scripts/sim_strategies.py, data/sim_strategies.json
validate: json
---
# Sim-B 改修（ワーカーID: `sim_b_fix`）
最初に `prompts/_common_impl.md` と `prompts/wave2/sim_b.md`（元仕様）を読むこと。既存の `scripts/sim_strategies.py` を改修する。

## 追加要件
1,000ラウンド後はほぼ全員破産して戦略差が見えないため、**途中時点のスナップショット**を各戦略に追加する:
- `checkpoints`: [10, 25, 50, 100, 200, 300, 500, 1000]（ラウンド数。破産済みのプレイヤーは破産時点の所持金で固定して集計）
- 各チェックポイントでの `cp_mean_profit`, `cp_median_profit`, `cp_p_profit_positive`, `cp_p_ruin`, `cp_q05_profit`, `cp_q95_profit`, `cp_mean_total_wagered`（全て配列、checkpoints と同じ長さ）
- 既存の出力キーはすべて維持すること（hist_* は 1000 ラウンド時点のまま）。加えて 100 ラウンド時点の利益ヒストグラム `hist100_edges`（-100000〜+100000、5000刻み）, `hist100_counts`, `hist100_overflow_high` も出力。
- 検算: 各チェックポイントで `cp_mean_profit / cp_mean_total_wagered` が −0.2 ± 0.01 に入ること（kelly 除く）。結果を meta.check に書く。
- 実行して `data/sim_strategies.json` を再生成すること。
