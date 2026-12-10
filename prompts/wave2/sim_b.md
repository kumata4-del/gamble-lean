---
id: sim_b
model: opencode-go/deepseek-v4.1-flash
timeout: 1500
outputs: scripts/sim_strategies.py, data/sim_strategies.json
validate: json
---
# Worker-Sim-B: 必勝法 5戦略＋比例ベット 各100万回対決（ワーカーID: `sim_b`）
最初に `prompts/_common_impl.md` を読み従うこと。

## 作るもの: `scripts/sim_strategies.py` → 実行して `data/sim_strategies.json`
払戻率 r は `data/model_params.json` の `payout_rates` から id=`jra_tansho` の値（0.8）を読み込んで使う（ハードコード禁止）。
- ゲームE（1:1配当）: 総払戻倍率 o=2.0、勝率 p = r/2（=0.4）。勝てば賭け金の2倍が戻る。
- ゲームC（ココモ用）: o=3.0、勝率 p = r/3。
### 共通設定
- プレイヤー 1,000,000 人（戦略ごと）、初期資金 100,000円、基本単位 1,000円、最大 1,000 ラウンド。
- 所持金 < 次の賭け額 のときの扱いは各戦略の定義に従う。所持金 < 1,000円 で破産（終了）。
### 戦略
1. `flat` 定額法: 毎回1,000円をゲームEに。
2. `martingale` マーチンゲール法: ゲームE。負けたら倍、勝ったら1,000円に戻す。次の賭け額が所持金を超えたら（＝倍賭け継続不能）1,000円に戻して続行。
3. `cocomo` ココモ法: ゲームC。初手1,000、2手目1,000、以降負けたら「直前2回の賭け額の和」、勝ったら1,000に戻す。所持金を超えたら1,000に戻す。
4. `parlay` パーレー法: ゲームE。勝ったら次は前回の賭け額×2（払戻全額を次に賭ける）、3連勝したら1,000に戻す。負けたら1,000に戻す。
5. `kelly` ケリー法: f* = max(0, (p·o − 1)/(o − 1))。期待値が負なので f*=0 → 一切賭けない（所持金は100,000円のまま）。計算した f* の値も出力。
6. `proportional5` 比例法（参考）: 毎回所持金の5%（100円未満切り捨て、100円未満になったら終了）をゲームEに。
### 出力 `data/sim_strategies.json`
```json
{"meta": {"players_per_strategy": 1000000, "rounds_max": 1000, "bankroll": 100000, "unit": 1000, "p_even": 0.4, "p_cocomo": ..., "payout_rate": 0.8, "runtime_seconds": ..., "total_trials": ...},
 "strategies": [ {"id": "martingale", "name_ja": "マーチンゲール法", "mean_profit": ..., "median_profit": ..., "std_profit": ..., "p_profit_positive": ...,
   "p_ruin": ..., "quantiles": {"1": .., "5": .., "25": .., "50": .., "75": .., "95": .., "99": ..}, "mean_rounds": ..., "mean_total_wagered": ...,
   "profit_per_wagered": <mean_profit / mean_total_wagered（理論値 -(1-r) に近いはず）>, "kelly_fraction": null,
   "hist_edges": [-100000, -95000, ..., 100000], "hist_counts": [...], "hist_overflow_high": ..} , ... ],
 "martingale_cliff": [ {"k": 1..12, "success_prob_theory": 1-(1-p)^k, "loss_on_fail_yen": (2^k-1)*1000, "ev_theory_yen": 1000*(1-(2*(1-p))^k),
   "success_prob_sim": .., "ev_sim_yen": .., "sessions": 1000000} ],
 "martingale_tradeoff": [ {"p": 0.40 / 0.45 / 0.475 / 0.4865 / 0.5, "k": 1..15, "success_prob": .., "loss_on_fail_units": 2^k-1, "ev_units": 1-(2(1-p))^k} ]}
```
- martingale_cliff の1セッション＝「1,000円から最大k回まで倍賭けし、1回でも勝てば+1,000円で終了、k連敗で -(2^k−1)×1,000円」。各kで100万セッションをシミュレート。
### 検算（必須）
- 全戦略で `profit_per_wagered` が −0.2 ± 0.01 程度（定理: 期待収支 = −控除率×期待総賭け金）。kelly は賭け金0なので profit=0。
- `ev_sim_yen` が `ev_theory_yen` と統計誤差内で一致。k=6 の成功確率が約95.3%。
