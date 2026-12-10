---
id: sim_c
model: opencode-go/deepseek-v4.1-flash
timeout: 1500
outputs: scripts/sim_gacha.py, data/sim_gacha.json
validate: json
---
# Worker-Sim-C: 主要ソシャゲ ガチャ 100万回シミュレーション（ワーカーID: `sim_c`）
最初に `prompts/_common_impl.md` を読み従うこと。

## 作るもの: `scripts/sim_gacha.py` → 実行して `data/sim_gacha.json`
`data/model_params.json` の `gacha` 配列のうち `usable == true` の全タイトルを対象にする（データは後で増えるので、
タイトル数に依存しない汎用実装にすること。スクリプトは再実行される）。
### 各タイトルのモデル（フィールドは model_params の gacha エントリ）
- 1回ごとに最高レアが確率 `top_rate`（null の場合は `target_rate` を直接使い、すり抜けなし）で出る。
- 最高レアが出たら、確率 `pickup_share` で対象キャラ（null/1 の場合は常に対象）。`guarantee_after_lost` が true なら、
  前回の最高レアが対象外だった場合は次の最高レアは必ず対象。
- `hard_pity` が数値なら、最高レアが出ないまま `hard_pity` 回目に達するとその回は必ず最高レア（カウンタは最高レア排出でリセット、コピー間で持ち越し）。
- `exchange_pulls` が数値なら、累計 `exchange_pulls` 回引くごとに対象を1体交換で入手できる（スパーク。自然排出してもポイントはリセットしない）。
- 天井なしシナリオ: hard_pity・exchange_pulls・guarantee_after_lost を全て無効にし、1回ごと確率 `target_rate` の独立試行にする（＝負の二項分布、`rng.negative_binomial` で直接サンプル可）。
### シナリオ（各 1,000,000 試行）
- copies ∈ {1（1体確保）, `copies_for_max`（完凸、null のタイトルは省略）} × pity ∈ {"with", "without"}。
### 出力 `data/sim_gacha.json`
```json
{"meta": {"trials_per_scenario": 1000000, "total_trials": .., "runtime_seconds": ..},
 "titles": [ {"id": "genshin", "title": "原神", "yen_per_pull": 296.3 or null, "target_rate": .., "hard_pity": .., "exchange_pulls": .., "copies_for_max": ..,
   "scenarios": [ {"copies": 1, "pity": "with", "mean_pulls": .., "median_pulls": .., "p95_pulls": .., "p99_pulls": .., "max_pulls": ..,
                   "mean_yen": .. or null, "median_yen": .., "p95_yen": .., "p99_yen": ..,
                   "analytic_mean_pulls": <下記の理論値（計算できる場合）、それ以外 null>} , ... ] } ]}
```
- `*_yen` = pulls × yen_per_pull（yen_per_pull が null なら null）。
- `analytic_mean_pulls`: (a) 天井なし: copies / target_rate。(b) 天井あり・exchange なし・copies=1: 最高レア1回の期待回数
  E = (1 − (1 − top_rate)^hard_pity) / top_rate に対し、guarantee_after_lost=true なら (2 − pickup_share)·E、
  pickup_share が null/1 なら E。(c) exchange のみ（hard_pity なし）・copies=1: (1 − (1 − target_rate)^X)/target_rate（X=exchange_pulls）。
### 実装ヒント
- 最高レア間隔は「幾何分布を hard_pity で打ち切り」: `np.minimum(rng.geometric(top_rate, n), hard_pity)` でまとめてサンプル可。
- スパーク付きでは、自然排出の j 回目の時刻 T_j（T_0=0）に対し、c 体目の入手時刻 = min_j max(T_j, (c − j)·X)（j=0..c）。
- 生存（未完了）試行だけを配列に残してループ。
### 検算（必須）
- 全シナリオで `analytic_mean_pulls` と `mean_pulls` の相対誤差 < 1%。天井ありの p99 が天井なしの p99 以下。
