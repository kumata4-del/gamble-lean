import Gamble.MathModel
import Gamble.RealGamesData

/-!
# Gamble.RealGames — 実在ゲームへの適用（データは `Gamble.RealGamesData`：公式一次資料から自動生成）

* §A 宝くじ（2026年 年末ジャンボ・年末ジャンボミニ・ロト7/6・ミニロト・ナンバーズ）の厳密な期待値と元本割れ確率
* §B 実在ゲームを `Game` として構成し、必勝法不可能性定理（§1）を適用
* §C JRA 単勝(80%)・3連単(72.5%)・WIN5(70%) と年末ジャンボの期待資産半減回数とその比
* §D 実在ソシャゲの天井あり／なし期待回数・期待課金額
-/

noncomputable section

open Gamble Gamble.Data

namespace Gamble.Real

/-! ## §A 宝くじの厳密な期待値 -/

/-- 賞金表 `(賞金円, 確率分子, 確率分母)` から 1 枚あたりの期待賞金（円）。 -/
def expectedPrize (tbl : List (ℕ × ℕ × ℕ)) : ℚ :=
  (tbl.map fun t => (t.1 : ℚ) * t.2.1 / t.2.2).sum

/-- 賞金が `c` 円以上になる確率。 -/
def probPrizeAtLeast (tbl : List (ℕ × ℕ × ℕ)) (c : ℕ) : ℚ :=
  ((tbl.filter fun t => decide (c ≤ t.1)).map fun t => (t.2.1 : ℚ) / t.2.2).sum

/-- 還元率 = 期待賞金 ÷ 価格。 -/
def payoutRate (tbl : List (ℕ × ℕ × ℕ)) (price : ℕ) : ℚ := expectedPrize tbl / price

/-- **年末ジャンボ宝くじ 2026（第1134回, 1枚300円）**: 1 枚あたりの期待賞金はちょうど 149.995 円。 -/
theorem jumbo2026_expectedPrize :
    expectedPrize lot_nenmatsu_jumbo_2026_prizes = 29999 / 200 := by
  norm_num [expectedPrize, lot_nenmatsu_jumbo_2026_prizes]

/-- 還元率は 29999/60000 = 49.998%。 -/
theorem jumbo2026_payoutRate :
    payoutRate lot_nenmatsu_jumbo_2026_prizes lot_nenmatsu_jumbo_2026_price = 29999 / 60000 := by
  rw [payoutRate, jumbo2026_expectedPrize]; norm_num [lot_nenmatsu_jumbo_2026_price]

/-- 1 枚 300 円で買うと、期待値で 150.005 円を失う。 -/
theorem jumbo2026_expectedLoss :
    (lot_nenmatsu_jumbo_2026_price : ℚ) - expectedPrize lot_nenmatsu_jumbo_2026_prizes = 30001 / 200 := by
  rw [jumbo2026_expectedPrize]; norm_num [lot_nenmatsu_jumbo_2026_price]

/-- **元本割れ確率**: 1 枚買って当せん金が 300 円未満（元本割れ）になる確率は 88.698675%。 -/
theorem jumbo2026_lossProb :
    1 - probPrizeAtLeast lot_nenmatsu_jumbo_2026_prizes 300 = 3547947 / 4000000 := by
  norm_num [probPrizeAtLeast, lot_nenmatsu_jumbo_2026_prizes]

/-- 300 円を **超える**（＝実際に得をする）確率はわずか 1.301325%。 -/
theorem jumbo2026_gainProb :
    probPrizeAtLeast lot_nenmatsu_jumbo_2026_prizes 301 = 52053 / 4000000 := by
  norm_num [probPrizeAtLeast, lot_nenmatsu_jumbo_2026_prizes]

/-- 1等（7億円）の当せん確率は 2,000 万分の 1。 -/
theorem jumbo2026_firstPrizeProb :
    probPrizeAtLeast lot_nenmatsu_jumbo_2026_prizes 700000000 = 1 / 20000000 := by
  norm_num [probPrizeAtLeast, lot_nenmatsu_jumbo_2026_prizes]

/-- **年末ジャンボミニ 2026**: 還元率はちょうど 50%（当せん金付証票法の上限「5割」ちょうど）。 -/
theorem jumboMini2026_payoutRate :
    payoutRate lot_nenmatsu_jumbo_mini_2026_prizes lot_nenmatsu_jumbo_mini_2026_price = 1 / 2 := by
  norm_num [payoutRate, expectedPrize, lot_nenmatsu_jumbo_mini_2026_prizes,
    lot_nenmatsu_jumbo_mini_2026_price]

/-- ロト7（理論値）: 還元率は 44.7% 超 45% 未満。 -/
theorem loto7_payoutRate_bounds :
    447 / 1000 < payoutRate lot_loto7_prizes lot_loto7_price ∧
      payoutRate lot_loto7_prizes lot_loto7_price < 9 / 20 := by
  norm_num [payoutRate, expectedPrize, lot_loto7_prizes, lot_loto7_price]

/-- ロト6（理論値）: 還元率は 44.9% 超 45% 未満。 -/
theorem loto6_payoutRate_bounds :
    449 / 1000 < payoutRate lot_loto6_prizes lot_loto6_price ∧
      payoutRate lot_loto6_prizes lot_loto6_price < 9 / 20 := by
  norm_num [payoutRate, expectedPrize, lot_loto6_prizes, lot_loto6_price]

/-- ミニロト（理論値）: 還元率は 44.8% 超 45% 未満。 -/
theorem miniloto_payoutRate_bounds :
    448 / 1000 < payoutRate lot_miniloto_prizes lot_miniloto_price ∧
      payoutRate lot_miniloto_prizes lot_miniloto_price < 9 / 20 := by
  norm_num [payoutRate, expectedPrize, lot_miniloto_prizes, lot_miniloto_price]

/-- ナンバーズ3・4 ストレート（理論値）: 還元率はちょうど 45%。 -/
theorem numbers_straight_payoutRate :
    payoutRate lot_numbers3_straight_prizes lot_numbers3_straight_price = 9 / 20 ∧
      payoutRate lot_numbers4_straight_prizes lot_numbers4_straight_price = 9 / 20 := by
  norm_num [payoutRate, expectedPrize, lot_numbers3_straight_prizes, lot_numbers3_straight_price,
    lot_numbers4_straight_prizes, lot_numbers4_straight_price]

/-- 取得した全宝くじの還元率は 50% 以下（法定上限 5割）で、年末ジャンボミニ以外は 50% 未満。 -/
theorem all_lotteries_le_half :
    payoutRate lot_nenmatsu_jumbo_2026_prizes lot_nenmatsu_jumbo_2026_price < 1 / 2 ∧
    payoutRate lot_nenmatsu_jumbo_mini_2026_prizes lot_nenmatsu_jumbo_mini_2026_price ≤ 1 / 2 ∧
    payoutRate lot_loto7_prizes lot_loto7_price < 1 / 2 ∧
    payoutRate lot_loto6_prizes lot_loto6_price < 1 / 2 ∧
    payoutRate lot_miniloto_prizes lot_miniloto_price < 1 / 2 ∧
    payoutRate lot_numbers3_straight_prizes lot_numbers3_straight_price < 1 / 2 ∧
    payoutRate lot_numbers4_straight_prizes lot_numbers4_straight_price < 1 / 2 := by
  refine ⟨?_, jumboMini2026_payoutRate.le, ?_, ?_, ?_, ?_, ?_⟩
  · rw [jumbo2026_payoutRate]; norm_num
  · linarith [loto7_payoutRate_bounds.2]
  · linarith [loto6_payoutRate_bounds.2]
  · linarith [miniloto_payoutRate_bounds.2]
  · rw [numbers_straight_payoutRate.1]; norm_num
  · rw [numbers_straight_payoutRate.2]; norm_num

/-! ## §B 実在ゲームを `Game` として構成し、必勝法不可能性定理を適用 -/

/-- 当せん確率の合計（実数版）。 -/
def winProbR (tbl : List (ℕ × ℕ × ℕ)) : ℝ := (tbl.map fun t => (t.2.1 : ℝ) / t.2.2).sum

/-- 宝くじ 1 枚（価格 `price`）を `Game` として表す。結果 `none` ＝はずれ、`some i` ＝表の `i` 番目の等級。 -/
def lotteryGame (tbl : List (ℕ × ℕ × ℕ)) (price : ℕ) (hsum : winProbR tbl ≤ 1) :
    Game (Option (Fin tbl.length)) where
  w := fun o => o.elim (1 - winProbR tbl) fun i => (tbl[i.1].2.1 : ℝ) / tbl[i.1].2.2
  g := fun o => o.elim 0 fun i => (tbl[i.1].1 : ℝ) / price
  w_nonneg := by
    intro o; cases o with
    | none => simp only [Option.elim_none]; linarith
    | some i => simp only [Option.elim_some]; positivity
  w_sum := by
    rw [Fintype.sum_option]
    simp only [Option.elim_none, Option.elim_some]
    rw [Fin.sum_univ_fun_getElem tbl (fun t => (t.2.1 : ℝ) / t.2.2)]
    unfold winProbR; ring
  g_nonneg := by
    intro o; cases o with
    | none => simp
    | some i => simp only [Option.elim_some]; positivity

/-- 宝くじゲームの払戻率は「期待賞金 ÷ 価格」。 -/
theorem lotteryGame_returnRate (tbl : List (ℕ × ℕ × ℕ)) (price : ℕ) (hsum : winProbR tbl ≤ 1) :
    (lotteryGame tbl price hsum).returnRate =
      (tbl.map fun t => (t.2.1 : ℝ) / t.2.2 * ((t.1 : ℝ) / price)).sum := by
  unfold Game.returnRate lotteryGame
  rw [Fintype.sum_option]
  simp only [Option.elim_none, Option.elim_some, mul_zero, zero_add]
  exact Fin.sum_univ_fun_getElem tbl (fun t => (t.2.1 : ℝ) / t.2.2 * ((t.1 : ℝ) / price))

theorem jumbo2026_winProb_le_one : winProbR lot_nenmatsu_jumbo_2026_prizes ≤ 1 := by
  norm_num [winProbR, lot_nenmatsu_jumbo_2026_prizes]

/-- 年末ジャンボ 2026 の 1 枚を表す `Game`。 -/
def jumbo2026Game := lotteryGame lot_nenmatsu_jumbo_2026_prizes lot_nenmatsu_jumbo_2026_price
  jumbo2026_winProb_le_one

/-- 年末ジャンボ 2026 の控除率は 30001/60000（≒50.002%）。 -/
theorem jumbo2026Game_edge : jumbo2026Game.edge = 30001 / 60000 := by
  unfold Game.edge jumbo2026Game
  rw [lotteryGame_returnRate]
  norm_num [lot_nenmatsu_jumbo_2026_prizes, lot_nenmatsu_jumbo_2026_price]

/-- **年末ジャンボに必勝法はない**: 枚数・買い方・やめどきを履歴に応じてどう決めても期待収支は負。 -/
theorem jumbo2026_no_winning_strategy (σ : Game.Strategy (Option (Fin lot_nenmatsu_jumbo_2026_prizes.length)))
    (hσ : ∀ h, 0 ≤ σ h) (n : ℕ) (hfirst : 0 < σ []) : jumbo2026Game.expProfit σ (n + 1) [] < 0 :=
  jumbo2026Game.expProfit_neg (by rw [jumbo2026Game_edge]; norm_num) σ hσ n [] hfirst

/-- 年末ジャンボを買い続けた時の期待損失 = 50.002% × 期待購入総額（定理 `expected_loss_eq` の実例）。 -/
theorem jumbo2026_expected_loss_eq (σ : Game.Strategy (Option (Fin lot_nenmatsu_jumbo_2026_prizes.length)))
    (n : ℕ) : -jumbo2026Game.expProfit σ n [] = 30001 / 60000 * jumbo2026Game.expStake σ n [] := by
  rw [Game.expected_loss_eq, jumbo2026Game_edge]

/-- 的中確率 `p`・払戻率 `r` の 1 点買い（パリミュチュエル方式の平均配当モデル）を `Game` として表す。 -/
def binaryGame (p r : ℝ) (hp0 : 0 < p) (hp1 : p ≤ 1) (hr : 0 ≤ r) : Game Bool where
  w := fun b => if b then p else 1 - p
  g := fun b => if b then r / p else 0
  w_nonneg := by intro b; cases b <;> simp <;> linarith
  w_sum := by simp
  g_nonneg := by intro b; cases b <;> simp; positivity

theorem binaryGame_returnRate {p r : ℝ} (hp0 : 0 < p) (hp1 : p ≤ 1) (hr : 0 ≤ r) :
    (binaryGame p r hp0 hp1 hr).returnRate = r := by
  simp [Game.returnRate, binaryGame]; field_simp

theorem binaryGame_edge {p r : ℝ} (hp0 : 0 < p) (hp1 : p ≤ 1) (hr : 0 ≤ r) :
    (binaryGame p r hp0 hp1 hr).edge = 1 - r := by
  rw [Game.edge, binaryGame_returnRate]

/-- 取得した全公営競技・スポーツくじの払戻率（宝くじ以外）は 1 未満。 -/
theorem allPayoutRates_lt_one : ∀ x ∈ allPayoutRates, x.2 < 1 := by
  simp only [allPayoutRates, List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff,
    implies_true, and_true]
  norm_num [rate_jra_tansho, rate_jra_fukusho, rate_jra_wakuren, rate_jra_umaren, rate_jra_wide, rate_jra_umatan, rate_jra_sanrenpuku, rate_jra_sanrentan, rate_jra_win5, rate_boatrace_tansho, rate_boatrace_fukusho, rate_boatrace_niren_tan, rate_boatrace_niren_fuku, rate_boatrace_sanren_tan, rate_boatrace_sanren_fuku, rate_boatrace_kakuren_fuku, rate_keirin_sanren_tan, rate_keirin_sanren_fuku, rate_keirin_nisha_tan, rate_keirin_nisha_fuku, rate_keirin_niwaku_tan, rate_keirin_niwaku_fuku, rate_keirin_wide, rate_keirin_dokanto7, rate_keirin_dokanto4two, rate_autorace_tansho, rate_autorace_fukusho, rate_autorace_niren_tan, rate_autorace_niren_fuku, rate_autorace_sanren_tan, rate_autorace_sanren_fuku, rate_autorace_wide, rate_toto_big, rate_toto_mega_big, rate_toto_100en_big, rate_toto_big1000, rate_toto_mini_big, rate_toto_toto, rate_toto_mini_toto, rate_toto_toto_goal3, rate_toto_toto_goal2]

/-- **公営競技・スポーツくじにも必勝法はない**: 取得した全券種（払戻率 `r < 1`）・任意の的中確率 `p`・
任意の戦略で、実際に賭ける限り期待収支は真に負。 -/
theorem allPayoutRates_no_winning_strategy {x : String × ℚ} (hx : x ∈ allPayoutRates)
    {p : ℝ} (hp0 : 0 < p) (hp1 : p ≤ 1) (hr : 0 ≤ (x.2 : ℝ)) (σ : Game.Strategy Bool)
    (hσ : ∀ h, 0 ≤ σ h) (n : ℕ) (hfirst : 0 < σ []) :
    (binaryGame p x.2 hp0 hp1 hr).expProfit σ (n + 1) [] < 0 := by
  apply Game.expProfit_neg _ _ σ hσ n [] hfirst
  rw [binaryGame_edge]
  have := allPayoutRates_lt_one x hx
  have : ((x.2 : ℚ) : ℝ) < 1 := by exact_mod_cast this
  linarith

/-! ## §C 期待資産の半減回数（全額を賭け直し続けた場合） -/

/-- JRA 単勝（80%）: 期待資産は 3 回超 4 回未満で半減。 -/
theorem tansho_halfLife_bounds :
    (3 : ℝ) < halfLife (rate_jra_tansho : ℝ) ∧ halfLife (rate_jra_tansho : ℝ) < 4 := by
  have e : (rate_jra_tansho : ℝ) = 4 / 5 := by norm_num [rate_jra_tansho]
  rw [e]
  exact ⟨lt_halfLife_of_lt_pow (by norm_num) (by norm_num) (by norm_num),
    halfLife_lt_of_pow_lt (by norm_num) (by norm_num) (by norm_num)⟩

/-- JRA 3連単（72.5%）: 2 回超 3 回未満で半減。 -/
theorem sanrentan_halfLife_bounds :
    (2 : ℝ) < halfLife (rate_jra_sanrentan : ℝ) ∧ halfLife (rate_jra_sanrentan : ℝ) < 3 := by
  have e : (rate_jra_sanrentan : ℝ) = 29 / 40 := by norm_num [rate_jra_sanrentan]
  rw [e]
  exact ⟨lt_halfLife_of_lt_pow (by norm_num) (by norm_num) (by norm_num),
    halfLife_lt_of_pow_lt (by norm_num) (by norm_num) (by norm_num)⟩

/-- JRA WIN5（70%）: 1 回超 2 回未満で半減。 -/
theorem win5_halfLife_bounds :
    (1 : ℝ) < halfLife (rate_jra_win5 : ℝ) ∧ halfLife (rate_jra_win5 : ℝ) < 2 := by
  have e : (rate_jra_win5 : ℝ) = 7 / 10 := by norm_num [rate_jra_win5]
  rw [e]
  exact ⟨lt_halfLife_of_lt_pow (by norm_num) (by norm_num) (by norm_num),
    halfLife_lt_of_pow_lt (by norm_num) (by norm_num) (by norm_num)⟩

/-- 年末ジャンボ（49.998%）: 1 回賭けただけで期待資産は半分未満（半減期 < 1 回）。 -/
theorem jumbo2026_halfLife_lt_one :
    halfLife (payoutRate lot_nenmatsu_jumbo_2026_prizes lot_nenmatsu_jumbo_2026_price : ℝ) < 1 := by
  rw [jumbo2026_payoutRate]
  exact halfLife_lt_of_pow_lt (n := 1) (by norm_num) (by norm_num) (by norm_num)

/-- **単勝 vs 3連単**: 3連単は単勝の 1.40〜1.45 倍の速さで期待資産が半減する
（半減回数の比 = log(0.725)/log(0.8) ∈ (7/5, 29/20)）。 -/
theorem tansho_vs_sanrentan_ratio :
    (7 : ℝ) / 5 < halfLife (rate_jra_tansho : ℝ) / halfLife (rate_jra_sanrentan : ℝ) ∧
      halfLife (rate_jra_tansho : ℝ) / halfLife (rate_jra_sanrentan : ℝ) < 29 / 20 := by
  have e1 : (rate_jra_tansho : ℝ) = 4 / 5 := by norm_num [rate_jra_tansho]
  have e2 : (rate_jra_sanrentan : ℝ) = 29 / 40 := by norm_num [rate_jra_sanrentan]
  rw [e1, e2, halfLife_ratio (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  have h1 := log_ratio_gt (a := 4 / 5) (b := 29 / 40) (m := 7) (n := 5)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h2 := log_ratio_lt (a := 4 / 5) (b := 29 / 40) (m := 29) (n := 20)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  push_cast at h1 h2
  exact ⟨h1, h2⟩

/-- **単勝 vs WIN5**: WIN5 は単勝の 1.59〜1.60 倍の速さで期待資産が半減する
（半減回数の比 = log(0.7)/log(0.8) ∈ (159/100, 8/5)）。 -/
theorem tansho_vs_win5_ratio :
    (159 : ℝ) / 100 < halfLife (rate_jra_tansho : ℝ) / halfLife (rate_jra_win5 : ℝ) ∧
      halfLife (rate_jra_tansho : ℝ) / halfLife (rate_jra_win5 : ℝ) < 8 / 5 := by
  have e1 : (rate_jra_tansho : ℝ) = 4 / 5 := by norm_num [rate_jra_tansho]
  have e2 : (rate_jra_win5 : ℝ) = 7 / 10 := by norm_num [rate_jra_win5]
  rw [e1, e2, halfLife_ratio (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
  have h1 := log_ratio_gt (a := 4 / 5) (b := 7 / 10) (m := 159) (n := 100)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have h2 := log_ratio_lt (a := 4 / 5) (b := 7 / 10) (m := 8) (n := 5)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  push_cast at h1 h2
  exact ⟨h1, h2⟩

/-- 10 万円を JRA 単勝に全額賭け直し続けると、10 回後の期待資産は 10737.41824 円。 -/
theorem tansho_expWealth_10 (p : ℝ) (hp0 : 0 < p) (hp1 : p ≤ 1) :
    expWealth (binaryGame p (rate_jra_tansho : ℝ) hp0 hp1 (by norm_num [rate_jra_tansho])) 1 10 100000
      = 10737.41824 := by
  rw [expWealth_eq, binaryGame_edge]; norm_num [rate_jra_tansho]

/-! ## §D 実在ソシャゲの天井期待値 -/

/-- 原神: 最高レア（★5, 0.6%）の天井 90 回込みの期待回数は 69 回超 70 回未満。 -/
theorem genshin_top_expected_bounds :
    (69 : ℝ) < gachaExpected (gacha_genshin_topRate : ℝ) gacha_genshin_hardPity ∧
      gachaExpected (gacha_genshin_topRate : ℝ) gacha_genshin_hardPity < 70 := by
  have e : (gacha_genshin_topRate : ℝ) = 3 / 500 := by norm_num [gacha_genshin_topRate]
  rw [e, gachaExpected_eq (by norm_num)]
  norm_num [gacha_genshin_hardPity]

/-- 原神: 天井＋すり抜け後確定（ピックアップ 55%）で対象 1 体の期待回数は 100 回超 102 回未満、
天井なし（毎回 0.33%）なら 1/0.0033 ≒ 303 回。 -/
theorem genshin_pickup_expected :
    (100 : ℝ) < pityGuaranteeExpected (gacha_genshin_topRate : ℝ) (gacha_genshin_share : ℝ)
        gacha_genshin_hardPity ∧
      pityGuaranteeExpected (gacha_genshin_topRate : ℝ) (gacha_genshin_share : ℝ)
        gacha_genshin_hardPity < 102 ∧
      1 / (gacha_genshin_targetRate : ℝ) = 10000 / 33 := by
  have e : (gacha_genshin_topRate : ℝ) = 3 / 500 := by norm_num [gacha_genshin_topRate]
  have s : (gacha_genshin_share : ℝ) = 11 / 20 := by norm_num [gacha_genshin_share]
  have t : (gacha_genshin_targetRate : ℝ) = 33 / 10000 := by norm_num [gacha_genshin_targetRate]
  rw [e, s, t, pityGuaranteeExpected, gachaExpected_eq (by norm_num)]
  norm_num [gacha_genshin_hardPity]

/-- **崩壊：スターレイル**（ゼンレスゾーンゼロも同一の確率・天井・価格）: 限定★5 1体の期待課金額は
天井90＋すり抜け後確定で 31,150円超 31,160円未満。天井なし（毎回 0.3%）なら 24136000/243 ≒ 99,325円で、
天井の有無で 3 倍以上の差。 -/
theorem starrail_cost :
    31150 < pityGuaranteeExpected (gacha_starrail_topRate : ℝ) (gacha_starrail_share : ℝ)
        gacha_starrail_hardPity * (gacha_starrail_yenPerPull : ℝ) ∧
      pityGuaranteeExpected (gacha_starrail_topRate : ℝ) (gacha_starrail_share : ℝ)
        gacha_starrail_hardPity * (gacha_starrail_yenPerPull : ℝ) < 31160 ∧
      1 / (gacha_starrail_targetRate : ℝ) * (gacha_starrail_yenPerPull : ℝ) = 24136000 / 243 ∧
      3 * (pityGuaranteeExpected (gacha_starrail_topRate : ℝ) (gacha_starrail_share : ℝ)
        gacha_starrail_hardPity * (gacha_starrail_yenPerPull : ℝ)) <
        1 / (gacha_starrail_targetRate : ℝ) * (gacha_starrail_yenPerPull : ℝ) := by
  have e : (gacha_starrail_topRate : ℝ) = 3 / 500 := by norm_num [gacha_starrail_topRate]
  have s : (gacha_starrail_share : ℝ) = 1 / 2 := by norm_num [gacha_starrail_share]
  have t : (gacha_starrail_targetRate : ℝ) = 3 / 1000 := by norm_num [gacha_starrail_targetRate]
  have y : (gacha_starrail_yenPerPull : ℝ) = 24136 / 81 := by norm_num [gacha_starrail_yenPerPull]
  rw [e, s, t, y, pityGuaranteeExpected, gachaExpected_eq (by norm_num)]
  norm_num [gacha_starrail_hardPity]

/-- ゼンレスゾーンゼロの確率・天井・1回あたり価格はスターレイルと一致（取得データ上）。 -/
theorem zenless_eq_starrail :
    gacha_zenless_topRate = gacha_starrail_topRate ∧ gacha_zenless_share = gacha_starrail_share ∧
      gacha_zenless_hardPity = gacha_starrail_hardPity ∧
      gacha_zenless_yenPerPull = gacha_starrail_yenPerPull := by
  norm_num [gacha_zenless_topRate, gacha_starrail_topRate, gacha_zenless_share, gacha_starrail_share,
    gacha_zenless_hardPity, gacha_starrail_hardPity, gacha_zenless_yenPerPull, gacha_starrail_yenPerPull]

/-- **モンスターストライク**（天井なし, 対象 0.6%）: 1体の期待課金額は 1250000/27 ≒ 46,296円。 -/
theorem monster_strike_cost :
    1 / (gacha_monster_strike_targetRate : ℝ) * (gacha_monster_strike_yenPerPull : ℝ) = 1250000 / 27 := by
  norm_num [gacha_monster_strike_targetRate, gacha_monster_strike_yenPerPull]

/-- **パズル＆ドラゴンズ**（スーパーゴッドフェス, 天井なし, 対象 1.5%）: 1体の期待課金額は 2000000/51 ≒ 39,216円。 -/
theorem pad_cost :
    1 / (gacha_puzzle_and_dragons_targetRate : ℝ) * (gacha_puzzle_and_dragons_yenPerPull : ℝ)
      = 2000000 / 51 := by
  norm_num [gacha_puzzle_and_dragons_targetRate, gacha_puzzle_and_dragons_yenPerPull]

/-- **勝利の女神：NIKKE**（対象 2%, 200回で交換）: 期待回数は 49.1 回超 49.2 回未満で、天井なし 50 回とほぼ同じ。
200 回の交換に到達する確率は 2% 未満 — 排出率が高いと天井はほとんど効かない。 -/
theorem nikke_exchange_barely_matters :
    (491 : ℝ) / 10 < gachaExpected (gacha_nikke_targetRate : ℝ) gacha_nikke_exchangePulls ∧
      gachaExpected (gacha_nikke_targetRate : ℝ) gacha_nikke_exchangePulls < 492 / 10 ∧
      1 / (gacha_nikke_targetRate : ℝ) = 50 ∧
      survival (constHazard (gacha_nikke_targetRate : ℝ)) gacha_nikke_exchangePulls < 1 / 50 := by
  have t : (gacha_nikke_targetRate : ℝ) = 1 / 50 := by norm_num [gacha_nikke_targetRate]
  rw [t, gachaExpected_eq (by norm_num), survival_const]
  norm_num [gacha_nikke_exchangePulls]

end Gamble.Real
