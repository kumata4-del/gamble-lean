---
id: sim_a
model: opencode-go/deepseek-v4.1-flash
timeout: 1500
outputs: scripts/sim_survival.py, data/sim_survival.json
validate: json
---
# Worker-Sim-A: 資金10万/100万円サバイバル比較（ワーカーID: `sim_a`）
最初に `prompts/_common_impl.md` を読み従うこと。次に `data/model_params.json` を読んで構造を把握すること。

## 作るもの: `scripts/sim_survival.py` → 実行して `data/sim_survival.json`
### ゲーム（各 1 ラウンド = 3,000円 を投入）
1. `pari_mutuel` の全エントリ: 3,000円を1点に賭け、確率 `hit_prob` で `3000 * gross_odds` 円が戻る（外れは0）。
2. `jra_popularity` の rank 1 と rank 5: 「JRA 単勝1番人気（2025実績）」「JRA 単勝5番人気（2025実績）」。勝率 `win_rate`、戻り `3000 * gross_odds`。id は `jra_pop1`, `jra_pop5`。
3. `lotteries` の全エントリ: 3,000円分のチケット（`3000 // ticket_price_yen` 枚）を独立に購入。各枚は tier ごとに確率
   `prob_num/prob_den` で `prize_yen`、残り確率で 0 円。1ラウンドの払戻＝枚数分の合計。`rng.multinomial(n_tickets, probs, size=n_alive)` を使う。
### 設定
- 初期資金 B0 = 100,000円（パス数 1,000,000、最大 500 ラウンド）と B0 = 1,000,000円（パス数 100,000、最大 1,000 ラウンド）。
- 所持金 < 3,000円 になったら「破産」（以後プレイしない。残額はそのまま保持）。
- チェックポイント（ラウンド数）: [1,5,10,20,33,50,75,100,150,200,300,400,500] と B0=100万では加えて [600,800,1000]。
### 出力 `data/sim_survival.json`
```json
{"meta": {"round_stake_yen": 3000, "total_paths": <全ゲーム×資金の合計パス数>, "total_rounds_simulated": <生存パスについて実際に計算したラウンド数の合計>,
          "runtime_seconds": ..., "seeds": {...}, "model_note": "..."},
 "results": [ {"id": "jra_tansho", "name": "...", "category": "...", "payout_rate": 0.8, "hit_prob": ..., "bankroll": 100000, "paths": 1000000,
   "checkpoints": [...], "alive_frac": [...], "plus_frac": [...], "mean_bankroll": [...], "median_bankroll": [...],
   "ruin_round_median": ..., "ruin_round_mean_censored": ..., "censored_frac": ..., "half_round_median": <所持金が初めて B0/2 以下になったラウンドの中央値（到達しない場合は null 扱いで中央値を計算できなければ null）>,
   "plus_frac_at_33": ..., "plus_frac_at_100": ..., "final_plus_frac": ..., "max_bankroll_p99": ...} ]}
```
- lotteries の `payout_rate` は model_params の値をそのまま入れる。
### 検算（必須）
- ラウンド1の平均払戻 / 3000 が各ゲームの payout_rate と相対誤差 1% 以内（宝くじ・WIN5 など超低確率ゲームは 1 等の寄与が大きいので、1等を除いた理論値との比較でも可）。
- 払戻率が低いゲームほど `ruin_round_median` が概ね短いこと。
- 実行時間の目安: 全体 15 分以内（超える場合はバッチ化・dtype=float32・生存パス圧縮で最適化）。
