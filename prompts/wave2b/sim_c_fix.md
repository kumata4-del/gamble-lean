---
id: sim_c_fix
model: opencode-go/deepseek-v4.1-flash
timeout: 1500
outputs: scripts/sim_gacha.py, data/sim_gacha.json
validate: json
---
# Sim-C 改修（ワーカーID: `sim_c_fix`）
最初に `prompts/_common_impl.md` と `prompts/wave2/sim_c.md`（元仕様）を読むこと。既存の `scripts/sim_gacha.py` を改修する。
`data/model_params.json` の gacha エントリに新フィールドが増えた。モデルを次のように一般化すること:

## モデル（優先順位どおりに適用）
1. `target_pity`（数値）: 「対象（ピックアップ）を最後に入手してから `target_pity` 回目で対象が確定」（FGO 330, ブルアカ 200）。
   各コピーの必要回数 = `min(Geom(target_rate), target_pity)`（独立、コピー間で持ち越しなし）。この場合 exchange_pulls は**無視**する（二重計上防止）。
2. `hard_pity`（数値, 最高レアの天井）: 最高レアの出現間隔の分布を **ハザード列から pmf を作って** サンプルする一般実装にする:
   k 回目（最高レア排出後からの通算, 1始まり）のハザード h(k) = top_rate、ただし `soft_pity_start` と `soft_pity_step` が両方数値なら
   k ≥ soft_pity_start で h(k) = min(1, top_rate + soft_pity_step·(k − soft_pity_start + 1))、k = hard_pity で h = 1。
   pmf(k) = h(k)·Π_{j<k}(1 − h(j))、`rng.choice(np.arange(1, hard_pity+1), size=n, p=pmf)` で間隔をサンプル。
   すり抜け（pickup_share）・すり抜け後確定（guarantee_after_lost）は従来どおり。
3. `exchange_pulls` のみ（天井なし）: 従来どおりスパーク（j 回目の自然排出時刻 T_j に対し c 体目 = min_j max(T_j, (c−j)·X)）。
4. どれも無い: 負の二項分布。
- 天井なしシナリオは従来どおり（全天井を無効化して確率 target_rate の独立試行）。
- `analytic_mean_pulls` を追加ケース: target_pity のみ・copies=1 → (1 − (1 − target_rate)^target_pity)/target_rate。
  hard_pity でソフト天井ありの場合は pmf から E = Σ k·pmf(k) を数値計算し、guarantee_after_lost なら (2 − pickup_share)·E。
- 出力各タイトルに `target_pity`, `soft_pity_start`, `soft_pity_step`, `model_type`（"target_pity"/"top_pity"/"exchange"/"none"）を追加。
- 実行して `data/sim_gacha.json` を再生成。現時点で usable なタイトル数は少ないが、後でデータが増えて再実行される前提で汎用に。
- 検算: analytic がある全シナリオで相対誤差 < 1%。meta.check に結果を書く。
