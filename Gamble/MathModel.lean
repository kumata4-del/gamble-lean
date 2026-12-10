import Mathlib

/-!
# Gamble.MathModel — ギャンブル・宝くじ・ガチャの数学モデル

本ファイルの全定理は `sorry` なしで証明されている。

1. **必勝法不可能性定理**（§1）: 控除率 `h > 0` のゲームでは、履歴に依存して賭け金を変える
   任意の戦略（任意停止・有限資金・倍賭け・ココモ・パーレー等すべてを含む）について
   `期待収支 = -h × 期待総賭け金` が成り立ち、期待収支は必ず負（賭けた限り）。
2. **マーチンゲール法の崖**（§2）: 成功確率 `1-(1-p)^k`、失敗時損失 `2^k-1`、期待収支 `1-(2(1-p))^k`。
   失敗確率を `ε` まで下げると失敗時損失は `1/ε - 1` 以上に膨張する。
3. **破産確率（Gambler's Ruin）と資産の幾何減衰**（§3）。
4. **ケリー基準**（§4）: 期待値が負なら `f* = 0` が唯一の最適解、正なら `f* = (po-1)/(o-1)` が唯一の最適解。
5. **ガチャ天井の期待値**（§5）: 期待回数 `(1-(1-p)^N)/p`、天井なしとの差 `(1-p)^N/p`。
-/

noncomputable section

open Finset Filter Topology

namespace Gamble

/-! ## §1 必勝法不可能性定理 -/

/-- 1回の賭けのモデル。結果空間 `Ω`（有限）上の確率 `w` と、
1 単位賭けたときに戻ってくる総額（払戻倍率）`g`。 -/
structure Game (Ω : Type*) [Fintype Ω] where
  w : Ω → ℝ
  g : Ω → ℝ
  w_nonneg : ∀ ω, 0 ≤ w ω
  w_sum : ∑ ω, w ω = 1
  g_nonneg : ∀ ω, 0 ≤ g ω

namespace Game

variable {Ω : Type*} [Fintype Ω] (G : Game Ω)

/-- 払戻率（還元率）`r = E[g]`。 -/
def returnRate : ℝ := ∑ ω, G.w ω * G.g ω

/-- 控除率（ハウスエッジ）`h = 1 - r`。 -/
def edge : ℝ := 1 - G.returnRate

/-- 戦略: これまでの結果の履歴（新しい順のリスト）から次の賭け金を決める関数。
賭け金 0 は「見送り／やめる」を表すので、任意停止・資金制約・倍賭けなどはすべてこの形で表せる。 -/
abbrev Strategy (Ω : Type*) := List Ω → ℝ

/-- 履歴 `hist` から残り `n` 回プレイしたときの期待収支。 -/
def expProfit (σ : Strategy Ω) : ℕ → List Ω → ℝ
  | 0, _ => 0
  | n + 1, hist => ∑ ω, G.w ω * (σ hist * (G.g ω - 1) + expProfit σ n (ω :: hist))

/-- 履歴 `hist` から残り `n` 回プレイしたときの期待総賭け金。 -/
def expStake (σ : Strategy Ω) : ℕ → List Ω → ℝ
  | 0, _ => 0
  | n + 1, hist => σ hist + ∑ ω, G.w ω * expStake σ n (ω :: hist)

/-- **基本恒等式**: どんな戦略でも `期待収支 = -控除率 × 期待総賭け金`。 -/
theorem expProfit_eq (σ : Strategy Ω) (n : ℕ) (hist : List Ω) :
    G.expProfit σ n hist = -G.edge * G.expStake σ n hist := by
  induction n generalizing hist with
  | zero => simp [expProfit, expStake]
  | succ n ih =>
    simp only [expProfit, expStake, ih]
    have key : ∀ ω, G.w ω * (σ hist * (G.g ω - 1) + -G.edge * G.expStake σ n (ω :: hist))
        = σ hist * (G.w ω * G.g ω) - σ hist * G.w ω
          + -G.edge * (G.w ω * G.expStake σ n (ω :: hist)) := fun ω => by ring
    simp only [key, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, G.w_sum]
    unfold edge returnRate
    ring

/-- 賭け金が常に非負なら期待総賭け金も非負。 -/
theorem expStake_nonneg (σ : Strategy Ω) (hσ : ∀ h, 0 ≤ σ h) (n : ℕ) (hist : List Ω) :
    0 ≤ G.expStake σ n hist := by
  induction n generalizing hist with
  | zero => simp [expStake]
  | succ n ih =>
    simp only [expStake]
    exact add_nonneg (hσ hist) (Finset.sum_nonneg fun ω _ => mul_nonneg (G.w_nonneg ω) (ih _))

/-- 最初に正の額を賭けるなら期待総賭け金は正。 -/
theorem expStake_pos (σ : Strategy Ω) (hσ : ∀ h, 0 ≤ σ h) (n : ℕ) (hist : List Ω)
    (hfirst : 0 < σ hist) : 0 < G.expStake σ (n + 1) hist := by
  simp only [expStake]
  exact add_pos_of_pos_of_nonneg hfirst
    (Finset.sum_nonneg fun ω _ => mul_nonneg (G.w_nonneg ω) (G.expStake_nonneg σ hσ n _))

/-- **必勝法不可能性定理（弱形）**: 控除率が正（`h > 0`）なら、どんな戦略でも期待収支は 0 以下。 -/
theorem no_winning_strategy (hedge : 0 < G.edge) (σ : Strategy Ω) (hσ : ∀ h, 0 ≤ σ h)
    (n : ℕ) (hist : List Ω) : G.expProfit σ n hist ≤ 0 := by
  rw [expProfit_eq]
  have := G.expStake_nonneg σ hσ n hist
  nlinarith

/-- **必勝法不可能性定理（強形）**: 控除率が正で、実際に賭けるなら期待収支は **真に負**。 -/
theorem expProfit_neg (hedge : 0 < G.edge) (σ : Strategy Ω) (hσ : ∀ h, 0 ≤ σ h)
    (n : ℕ) (hist : List Ω) (hfirst : 0 < σ hist) : G.expProfit σ (n + 1) hist < 0 := by
  rw [expProfit_eq]
  have := G.expStake_pos σ hσ n hist hfirst
  nlinarith

/-- 期待収支が正になる戦略（必勝法）は存在しない。 -/
theorem not_exists_winning_strategy (hedge : 0 < G.edge) :
    ¬ ∃ (σ : Strategy Ω) (n : ℕ), (∀ h, 0 ≤ σ h) ∧ 0 < G.expProfit σ n [] := by
  rintro ⟨σ, n, hσ, hpos⟩
  exact absurd (G.no_winning_strategy hedge σ hσ n []) (not_le.mpr hpos)

/-- 期待損失は「控除率 × 期待総賭け金」に等しい：賭け方を工夫しても、回せば回すほど損失が比例して増える。 -/
theorem expected_loss_eq (σ : Strategy Ω) (n : ℕ) :
    -G.expProfit σ n [] = G.edge * G.expStake σ n [] := by
  rw [expProfit_eq]; ring

end Game

/-! ## §2 マーチンゲール法（倍賭け法）の崖

勝率 `p` の 1:1 配当（勝てば賭け金と同額の利益）のゲームで、基本単位 1 から負けるたびに倍賭けし、
最大 `k` 回（資金 `2^k - 1` 単位）まで続ける。1 回でも勝てば +1 単位、`k` 連敗で `-(2^k - 1)` 単位。 -/

/-- マーチンゲール 1 セッションの成功確率。 -/
def martingaleSuccess (p : ℝ) (k : ℕ) : ℝ := 1 - (1 - p) ^ k

/-- `k` 連敗したときの損失（単位数）。 -/
def martingaleLoss (k : ℕ) : ℝ := 2 ^ k - 1

/-- マーチンゲール 1 セッションの期待収支。 -/
def martingaleEV (p : ℝ) (k : ℕ) : ℝ :=
  martingaleSuccess p k * 1 - (1 - p) ^ k * martingaleLoss k

/-- 期待収支の閉形式 `1 - (2(1-p))^k`。 -/
theorem martingaleEV_eq (p : ℝ) (k : ℕ) : martingaleEV p k = 1 - (2 * (1 - p)) ^ k := by
  unfold martingaleEV martingaleSuccess martingaleLoss
  rw [mul_pow]; ring

/-- 勝率が 1/2 未満（控除あり）なら、倍賭けの期待収支は必ず負。 -/
theorem martingaleEV_neg {p : ℝ} (hp : p < 1 / 2) {k : ℕ} (hk : 0 < k) : martingaleEV p k < 0 := by
  rw [martingaleEV_eq]
  have h1 : 1 < 2 * (1 - p) := by linarith
  have : 1 < (2 * (1 - p)) ^ k := one_lt_pow₀ h1 (Nat.pos_iff_ne_zero.mp hk)
  linarith

/-- 倍賭けの段数を増やすと成功確率は 100% に近づく… -/
theorem martingaleSuccess_tendsto_one {p : ℝ} (hp0 : 0 < p) (hp1 : p ≤ 1) :
    Tendsto (martingaleSuccess p) atTop (𝓝 1) := by
  have h : Tendsto (fun k : ℕ => (1 - p) ^ k) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  unfold martingaleSuccess
  simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub h

/-- …が、失敗時の損失は指数的に膨張し… -/
theorem martingaleLoss_tendsto : Tendsto martingaleLoss atTop atTop := by
  unfold martingaleLoss
  exact tendsto_atTop_add_const_right _ (-1)
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 2))

/-- …期待収支は `-∞` に発散する（勝率 < 1/2 のとき）。 -/
theorem martingaleEV_tendsto_atBot {p : ℝ} (hp : p < 1 / 2) :
    Tendsto (martingaleEV p) atTop atBot := by
  have h1 : 1 < 2 * (1 - p) := by linarith
  have h := tendsto_pow_atTop_atTop_of_one_lt h1
  have : martingaleEV p = fun k => 1 - (2 * (1 - p)) ^ k := funext (martingaleEV_eq p)
  rw [this]
  exact tendsto_atBot_add_const_left _ 1 (tendsto_neg_atTop_atBot.comp h) |>.congr
    (fun k => by simp [sub_eq_add_neg])

/-- **成功率と崖のトレードオフ**: 勝率 `p ≤ 1/2` なら、失敗確率 `ε = (1-p)^k` に対して
失敗時損失は `1/ε - 1` 以上。成功率 99% を狙えば損失は 99 単位以上、99.9% なら 999 単位以上。 -/
theorem martingaleLoss_ge {p : ℝ} (hp : p ≤ 1 / 2) (k : ℕ) :
    1 / (1 - p) ^ k - 1 ≤ martingaleLoss k := by
  unfold martingaleLoss
  have hq : 0 < 1 - p := by linarith
  have hqk : 0 < (1 - p) ^ k := pow_pos hq k
  have h2 : 1 ≤ (2 * (1 - p)) ^ k := one_le_pow₀ (by linarith)
  rw [mul_pow] at h2
  have : 1 / (1 - p) ^ k ≤ 2 ^ k := by
    rw [div_le_iff₀ hqk]; linarith
  linarith

/-- 成功確率 `S` で表したトレードオフ: 失敗時損失 ≥ `S / (1 - S)`（`S → 1` で発散）。 -/
theorem martingaleLoss_ge_success {p : ℝ} (hp : p ≤ 1 / 2) (k : ℕ) :
    martingaleSuccess p k / (1 - martingaleSuccess p k) ≤ martingaleLoss k := by
  have hq : 0 < 1 - p := by linarith
  have hqk : 0 < (1 - p) ^ k := pow_pos hq k
  have e : martingaleSuccess p k / (1 - martingaleSuccess p k) = 1 / (1 - p) ^ k - 1 := by
    unfold martingaleSuccess
    rw [show 1 - (1 - (1 - p) ^ k) = (1 - p) ^ k by ring]
    field_simp
  rw [e]; exact martingaleLoss_ge hp k

/-! ## §3 破産確率（Gambler's Ruin）と資産の幾何減衰

1 回ごとに確率 `p` で +1、確率 `q = 1 - p` で -1 する所持金のランダムウォーク。所持金 0 で破産、
目標 `N` で勝ち逃げ。所持金 `i` から目標に到達する確率 `P i` は一段階解析より
`P 0 = 0, P N = 1, P i = p P(i+1) + q P(i-1)` を満たす。この方程式の解は一意で、
`ρ = q/p ≠ 1` のとき `P i = (ρ^i - 1)/(ρ^N - 1)` である。 -/

/-- 一段階方程式（first-step equations）。 -/
def IsRuinSolution (p : ℝ) (N : ℕ) (P : ℕ → ℝ) : Prop :=
  P 0 = 0 ∧ P N = 1 ∧ ∀ i, 0 < i → i < N → P i = p * P (i + 1) + (1 - p) * P (i - 1)

/-- 目標到達確率の閉形式（`ρ = q/p`）。 -/
def ruinWinProb (ρ : ℝ) (N i : ℕ) : ℝ := (ρ ^ i - 1) / (ρ ^ N - 1)

/-- 閉形式は一段階方程式を満たす。 -/
theorem ruinWinProb_isSolution {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (hne : p ≠ 1 / 2)
    {N : ℕ} (hN : 0 < N) : IsRuinSolution p N (ruinWinProb ((1 - p) / p) N) := by
  set ρ := (1 - p) / p with hρ
  have hρpos : 0 < ρ := div_pos (by linarith) hp0
  have hρ1 : ρ ≠ 1 := by
    intro h; rw [hρ, div_eq_one_iff_eq hp0.ne'] at h; apply hne; linarith
  have hρN : ρ ^ N - 1 ≠ 0 := by
    intro h
    have : ρ ^ N = 1 := by linarith
    exact hρ1 ((pow_eq_one_iff_of_nonneg hρpos.le hN.ne').mp this)
  refine ⟨by simp [ruinWinProb], by simp [ruinWinProb, div_self hρN], ?_⟩
  intro i hi _
  obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
  simp only [ruinWinProb, Nat.add_sub_cancel]
  have hpρ : p * ρ = 1 - p := by rw [hρ]; field_simp
  clear_value ρ
  rw [mul_div_assoc', mul_div_assoc', ← add_div]
  congr 1
  rw [pow_succ, pow_succ]
  linear_combination (-(ρ ^ j * (ρ - 1))) * hpρ

/-- 補助: 一段階方程式の差 `d` は `d i = d 1 * (1 + ρ + … + ρ^(i-1))` の形に決まる。 -/
private lemma ruin_diff_form {p : ℝ} (hp0 : 0 < p) {N : ℕ} (d : ℕ → ℝ) (hd0 : d 0 = 0)
    (hrec : ∀ i, 0 < i → i < N → d i = p * d (i + 1) + (1 - p) * d (i - 1)) :
    ∀ i, i ≤ N → d i = d 1 * ∑ j ∈ range i, ((1 - p) / p) ^ j := by
  set ρ := (1 - p) / p with hρ
  have hpρ : p * ρ = 1 - p := by rw [hρ]; field_simp
  clear_value ρ
  have step : ∀ i, i + 1 ≤ N →
      d i = d 1 * ∑ j ∈ range i, ρ ^ j ∧ d (i + 1) = d 1 * ∑ j ∈ range (i + 1), ρ ^ j := by
    intro i
    induction i with
    | zero => intro _; simp [hd0]
    | succ i ih =>
      intro hi
      obtain ⟨h1, h2⟩ := ih (by omega)
      refine ⟨h2, ?_⟩
      have hr := hrec (i + 1) (by omega) (by omega)
      simp only [Nat.add_sub_cancel] at hr
      -- d(i+2) = (d(i+1) - (1-p) d i) / p
      have e : p * d (i + 1 + 1) = d (i + 1) - (1 - p) * d i := by linarith
      have hρi : p * ρ ^ (i + 1) = (1 - p) * ρ ^ i := by
        rw [pow_succ]; linear_combination ρ ^ i * hpρ
      apply mul_left_cancel₀ hp0.ne'
      rw [e, h2, h1]
      simp only [Finset.sum_range_succ]
      linear_combination (-(d 1)) * hρi
  intro i hi
  rcases Nat.eq_zero_or_pos i with rfl | hpos
  · simp [hd0]
  · obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
    exact (step j hi).2

/-- **一意性**: 一段階方程式の解は（`0 ≤ i ≤ N` の範囲で）ただ一つ。 -/
theorem ruin_solution_unique {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) {N : ℕ} (hN : 0 < N)
    {P Q : ℕ → ℝ} (hP : IsRuinSolution p N P) (hQ : IsRuinSolution p N Q) :
    ∀ i, i ≤ N → P i = Q i := by
  set d : ℕ → ℝ := fun i => P i - Q i
  have hd0 : d 0 = 0 := by simp [d, hP.1, hQ.1]
  have hrec : ∀ i, 0 < i → i < N → d i = p * d (i + 1) + (1 - p) * d (i - 1) := by
    intro i h1 h2; simp only [d, hP.2.2 i h1 h2, hQ.2.2 i h1 h2]; ring
  have form := ruin_diff_form hp0 d hd0 hrec
  have hS : 0 < ∑ j ∈ range N, ((1 - p) / p) ^ j := by
    apply Finset.sum_pos (fun j _ => pow_pos (div_pos (by linarith) hp0) j)
    exact ⟨0, Finset.mem_range.mpr hN⟩
  have hdN : d N = 0 := by simp [d, hP.2.1, hQ.2.1]
  have hd1 : d 1 = 0 := by
    have := form N le_rfl
    rw [hdN] at this
    rcases mul_eq_zero.mp this.symm with h | h
    · exact h
    · exact absurd h hS.ne'
  intro i hi
  have := form i hi
  rw [hd1, zero_mul] at this
  simp only [d] at this; linarith

/-- **破産確率の閉形式**: 一段階方程式を満たす任意の `P` は閉形式に一致する。 -/
theorem ruin_prob_formula {p : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (hne : p ≠ 1 / 2) {N : ℕ}
    (hN : 0 < N) {P : ℕ → ℝ} (hP : IsRuinSolution p N P) (i : ℕ) (hi : i ≤ N) :
    P i = ruinWinProb ((1 - p) / p) N i :=
  ruin_solution_unique hp0 hp1 hN hP (ruinWinProb_isSolution hp0 hp1 hne hN) i hi

/-- **目標到達確率の幾何的上界**: 不利なゲーム（`p < 1/2`, `ρ = q/p > 1`）では、
目標まであと `N - i` 単位勝つ確率は `(p/q)^(N-i)` 以下 — 目標を遠くするほど指数的に到達不能になる。 -/
theorem ruinWinProb_le_geometric {p : ℝ} (hp0 : 0 < p) (hp : p < 1 / 2) {N i : ℕ} (hi : i ≤ N) :
    ruinWinProb ((1 - p) / p) N i ≤ (p / (1 - p)) ^ (N - i) := by
  set ρ := (1 - p) / p with hρ
  have hρ1 : 1 < ρ := by rw [hρ, lt_div_iff₀ hp0]; linarith
  have hρpos : 0 < ρ := by linarith
  have hiN : ρ ^ i ≤ ρ ^ N := pow_le_pow_right₀ hρ1.le hi
  have hNpos : 0 < ρ ^ N - 1 ∨ N = 0 := by
    rcases Nat.eq_zero_or_pos N with h | h
    · exact Or.inr h
    · exact Or.inl (by linarith [one_lt_pow₀ hρ1 h.ne'])
  have hinv : p / (1 - p) = ρ⁻¹ := by rw [hρ, inv_div]
  rw [hinv, inv_pow]
  rcases hNpos with hpos | rfl
  · unfold ruinWinProb
    rw [div_le_iff₀ hpos]
    have hsplit : ρ ^ N = ρ ^ i * ρ ^ (N - i) := by rw [← pow_add, Nat.add_sub_cancel' hi]
    have hk : 0 < ρ ^ (N - i) := pow_pos hρpos _
    have hk1 : 1 ≤ ρ ^ (N - i) := one_le_pow₀ hρ1.le
    rw [hsplit]
    field_simp
    nlinarith [pow_pos hρpos i]
  · simp at hi; subst hi; simp [ruinWinProb]

/-- **資産の幾何減衰**: 毎回所持金の割合 `f` を賭ける（払戻率 `r = 1 - h`）とき、`n` 回後の期待資産。 -/
def expWealth {Ω : Type*} [Fintype Ω] (G : Game Ω) (f : ℝ) : ℕ → ℝ → ℝ
  | 0, W => W
  | n + 1, W => ∑ ω, G.w ω * expWealth G f n (W * (1 - f + f * G.g ω))

/-- 期待資産は `W₀ (1 - f h)^n` で幾何級数的に減る。 -/
theorem expWealth_eq {Ω : Type*} [Fintype Ω] (G : Game Ω) (f : ℝ) (n : ℕ) (W : ℝ) :
    expWealth G f n W = W * (1 - f * G.edge) ^ n := by
  induction n generalizing W with
  | zero => simp [expWealth]
  | succ n ih =>
    simp only [expWealth, ih]
    have key : ∀ ω, G.w ω * (W * (1 - f + f * G.g ω) * (1 - f * G.edge) ^ n)
        = (W * (1 - f * G.edge) ^ n) * ((1 - f) * G.w ω + f * (G.w ω * G.g ω)) := fun ω => by ring
    simp only [key, ← Finset.mul_sum, Finset.sum_add_distrib, G.w_sum]
    unfold Game.edge Game.returnRate
    ring

/-- 控除率 `h > 0` で賭け続ける（`0 < f`, `f h < 1`）と期待資産は 0 に収束する。 -/
theorem expWealth_tendsto_zero {Ω : Type*} [Fintype Ω] (G : Game Ω) {f : ℝ} (W : ℝ)
    (hf : 0 < f) (he : 0 < G.edge) (hfe : f * G.edge ≤ 1) :
    Tendsto (fun n => expWealth G f n W) atTop (𝓝 0) := by
  simp only [expWealth_eq]
  have h0 : 0 ≤ 1 - f * G.edge := by linarith
  have h1 : 1 - f * G.edge < 1 := by nlinarith
  simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one h0 h1).const_mul W

/-- 期待資産の半減期 `t½ = log 2 / log (1/r)`（`r` = 1 回あたりの期待資産倍率）。 -/
def halfLife (r : ℝ) : ℝ := Real.log 2 / Real.log (1 / r)

/-- 半減期の性質: `r^{t½} = 1/2`。 -/
theorem rpow_halfLife {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) : r ^ halfLife r = 1 / 2 := by
  unfold halfLife
  have hl : Real.log (1 / r) ≠ 0 := by
    rw [one_div, Real.log_inv]; exact neg_ne_zero.mpr (Real.log_neg hr0 hr1).ne
  rw [Real.rpow_def_of_pos hr0, one_div, Real.log_inv]
  have hlr : Real.log r ≠ 0 := (Real.log_neg hr0 hr1).ne
  rw [show Real.log r * (Real.log 2 / -Real.log r) = -Real.log 2 by field_simp]
  rw [Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  norm_num

/-- 半減期の比 = 対数控除の比。払戻率 `r₁ > r₂` なら `r₂` のゲームは `log r₂ / log r₁` 倍速く資産が半減する。 -/
theorem halfLife_ratio {r₁ r₂ : ℝ} (h1 : 0 < r₁) (h1' : r₁ < 1) (h2 : 0 < r₂) (h2' : r₂ < 1) :
    halfLife r₁ / halfLife r₂ = Real.log r₂ / Real.log r₁ := by
  unfold halfLife
  have a := (Real.log_neg h1 h1').ne
  have b := (Real.log_neg h2 h2').ne
  have l2 : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num : (1 : ℝ) < 2)).ne'
  simp only [one_div, Real.log_inv]
  field_simp

/-! ## §4 ケリー基準

勝率 `p`、総払戻倍率 `o > 1`（勝てば賭け金の `o` 倍が戻る）、資産の割合 `f ∈ [0,1)` を賭けるときの
期待対数成長率 `g(f) = p log(1 + f(o-1)) + (1-p) log(1-f)`。 -/

/-- 期待対数成長率。 -/
def kellyGrowth (p o f : ℝ) : ℝ := p * Real.log (1 + f * (o - 1)) + (1 - p) * Real.log (1 - f)

/-- ケリー比率 `f* = (po - 1)/(o - 1)`。 -/
def kellyFraction (p o : ℝ) : ℝ := (p * o - 1) / (o - 1)

theorem kellyGrowth_zero (p o : ℝ) : kellyGrowth p o 0 = 0 := by simp [kellyGrowth]

/-- 補助: `log` の狭義凹性（重み `a, 1-a` の Jensen 不等式）。 -/
private lemma log_jensen_strict {a x y : ℝ} (ha0 : 0 < a) (ha1 : a < 1) (hx : 0 < x) (hy : 0 < y)
    (hxy : x ≠ y) : a * Real.log x + (1 - a) * Real.log y < Real.log (a * x + (1 - a) * y) := by
  have := strictConcaveOn_log_Ioi.2 (Set.mem_Ioi.mpr hx) (Set.mem_Ioi.mpr hy) hxy ha0
    (by linarith : (0 : ℝ) < 1 - a) (by ring)
  simpa [smul_eq_mul] using this

/-- **ケリー基準（期待値 ≤ 0）**: `po ≤ 1` なら、`f > 0` のどの賭け方も `f = 0`（賭けない）より
期待対数成長率が真に小さい。すなわち `f* = 0` が唯一の最適解。 -/
theorem kelly_nonpos_edge_unique {p o f : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (ho : 1 < o)
    (hev : p * o ≤ 1) (hf0 : 0 < f) (hf1 : f < 1) : kellyGrowth p o f < kellyGrowth p o 0 := by
  rw [kellyGrowth_zero]
  have hx : 0 < 1 + f * (o - 1) := by nlinarith
  have hy : 0 < 1 - f := by linarith
  have hxy : 1 + f * (o - 1) ≠ 1 - f := by intro h; nlinarith
  have hj := log_jensen_strict hp0 hp1 hx hy hxy
  have harg : p * (1 + f * (o - 1)) + (1 - p) * (1 - f) = 1 + f * (p * o - 1) := by ring
  rw [harg] at hj
  have hle : Real.log (1 + f * (p * o - 1)) ≤ 0 :=
    Real.log_nonpos (by nlinarith) (by nlinarith)
  unfold kellyGrowth; linarith

/-- 期待値が負なら、`f ∈ [0,1)` の範囲で `f = 0` が最大値を与える。 -/
theorem kelly_nonpos_edge_max {p o f : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (ho : 1 < o)
    (hev : p * o ≤ 1) (hf0 : 0 ≤ f) (hf1 : f < 1) : kellyGrowth p o f ≤ kellyGrowth p o 0 := by
  rcases hf0.eq_or_lt with rfl | hf0
  · exact le_rfl
  · exact (kelly_nonpos_edge_unique hp0 hp1 ho hev hf0 hf1).le

theorem kellyFraction_pos {p o : ℝ} (ho : 1 < o) (hev : 1 < p * o) : 0 < kellyFraction p o :=
  div_pos (by linarith) (by linarith)

theorem kellyFraction_lt_one {p o : ℝ} (hp1 : p < 1) (ho : 1 < o) : kellyFraction p o < 1 := by
  unfold kellyFraction; rw [div_lt_one (by linarith)]; nlinarith

/-- **ケリー基準（期待値 > 0）**: `po > 1` なら `f* = (po-1)/(o-1)` が `[0,1)` 上の唯一の最大点。 -/
theorem kelly_optimal_unique {p o f : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (ho : 1 < o)
    (hf0 : 0 ≤ f) (hf1 : f < 1) (hne : f ≠ kellyFraction p o) :
    kellyGrowth p o f < kellyGrowth p o (kellyFraction p o) := by
  set fs := kellyFraction p o with hfs
  have ho1 : 0 < o - 1 := by linarith
  have hA : 1 + fs * (o - 1) = p * o := by rw [hfs, kellyFraction]; field_simp; ring
  have hB : 1 - fs = (1 - p) * o / (o - 1) := by rw [hfs, kellyFraction]; field_simp; ring
  have hApos : 0 < p * o := by positivity
  have hBpos : 0 < (1 - p) * o / (o - 1) := div_pos (by nlinarith) ho1
  set x := (1 + f * (o - 1)) / (p * o)
  set y := (1 - f) / ((1 - p) * o / (o - 1))
  have hx : 0 < x := div_pos (by nlinarith) hApos
  have hy : 0 < y := div_pos (by linarith) hBpos
  have hsum : p * x + (1 - p) * y = 1 := by
    simp only [x, y]; field_simp; ring
  have hxy : x ≠ y := by
    intro h
    have hx1 : x = 1 := by rw [← h] at hsum; linarith
    apply hne
    have : 1 + f * (o - 1) = p * o := by
      simp only [x] at hx1; rwa [div_eq_one_iff_eq hApos.ne'] at hx1
    rw [← hA] at this
    have := mul_right_cancel₀ ho1.ne' (by linarith : f * (o - 1) = fs * (o - 1))
    exact this
  have hj := log_jensen_strict hp0 hp1 hx hy hxy
  rw [hsum, Real.log_one] at hj
  have ex : Real.log x = Real.log (1 + f * (o - 1)) - Real.log (p * o) :=
    Real.log_div (by nlinarith) hApos.ne'
  have ey : Real.log y = Real.log (1 - f) - Real.log ((1 - p) * o / (o - 1)) :=
    Real.log_div (by linarith) hBpos.ne'
  unfold kellyGrowth
  rw [hA, hB]
  rw [ex, ey] at hj
  linarith

/-- **ケリー基準（まとめ）**: 期待値が正（`po > 1`）なら `f* = (po-1)/(o-1)` は `(0,1)` に入り、
`[0,1)` 上で期待対数成長率を最大化する唯一の点である。 -/
theorem kelly_criterion {p o : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (ho : 1 < o) (hev : 1 < p * o) :
    kellyFraction p o ∈ Set.Ioo 0 1 ∧
      ∀ f, 0 ≤ f → f < 1 → f ≠ kellyFraction p o →
        kellyGrowth p o f < kellyGrowth p o (kellyFraction p o) :=
  ⟨⟨kellyFraction_pos ho hev, kellyFraction_lt_one hp1 ho⟩,
    fun _ hf0 hf1 hne => kelly_optimal_unique hp0 hp1 ho hf0 hf1 hne⟩

/-- 期待対数成長率の導関数（Mathlib の微分）。 -/
theorem kellyGrowth_hasDerivAt {p o f : ℝ} (hx : 0 < 1 + f * (o - 1)) (hy : 0 < 1 - f) :
    HasDerivAt (kellyGrowth p o)
      (p * ((o - 1) / (1 + f * (o - 1))) + (1 - p) * (-1 / (1 - f))) f := by
  have h1 : HasDerivAt (fun f => 1 + f * (o - 1)) (o - 1) f := by
    simpa using ((hasDerivAt_id f).mul_const (o - 1)).const_add 1
  have h2 : HasDerivAt (fun f : ℝ => 1 - f) (-1) f := by
    simpa using (hasDerivAt_id f).const_sub 1
  have := ((h1.log hx.ne').const_mul p).add ((h2.log hy.ne').const_mul (1 - p))
  convert this using 1
  funext y; simp only [kellyGrowth, Pi.add_apply]

/-- **一階条件**: ケリー比率で導関数は 0。 -/
theorem kellyGrowth_deriv_zero {p o : ℝ} (hp0 : 0 < p) (hp1 : p < 1) (ho : 1 < o) :
    HasDerivAt (kellyGrowth p o) 0 (kellyFraction p o) := by
  have ho1 : 0 < o - 1 := by linarith
  have hA : 1 + kellyFraction p o * (o - 1) = p * o := by
    unfold kellyFraction; field_simp; ring
  have hB : 1 - kellyFraction p o = (1 - p) * o / (o - 1) := by
    unfold kellyFraction; field_simp; ring
  have hx : 0 < 1 + kellyFraction p o * (o - 1) := by rw [hA]; positivity
  have hy : 0 < 1 - kellyFraction p o := by
    rw [hB]; exact div_pos (by nlinarith) ho1
  convert kellyGrowth_hasDerivAt (p := p) hx hy using 1
  rw [hA, hB]
  have : (1 - p) ≠ 0 := by linarith
  field_simp
  ring

/-- `f = 0` における導関数は `po - 1`（期待値が負なら賭け始めた瞬間から成長率は下がる）。 -/
theorem kellyGrowth_deriv_at_zero (p o : ℝ) :
    HasDerivAt (kellyGrowth p o) (p * o - 1) 0 := by
  have := kellyGrowth_hasDerivAt (p := p) (o := o) (f := 0) (by simp) (by simp)
  convert this using 1; ring

/-! ## §5 ガチャ天井の期待値

1 回ごとの当選確率（ハザード）`h k`（`k` 回目まで外れた後の次の 1 回の当選確率）とし、
`N` 回引いても当たらなければ天井（交換・確定）で入手できるとする。 -/

/-- `k` 回連続で外れる確率（生存確率）。 -/
def survival (h : ℕ → ℝ) (k : ℕ) : ℝ := ∏ j ∈ range k, (1 - h j)

/-- 天井 `N` 付きの期待回数（分布の定義どおり：`k+1` 回目で当たる確率 × 回数 + 天井到達確率 × `N`）。 -/
def pityExpectedPulls (h : ℕ → ℝ) (N : ℕ) : ℝ :=
  ∑ k ∈ range N, (k + 1 : ℝ) * (survival h k * h k) + N * survival h N

/-- 天井 `N` 付きで「`k+1` 回目に当たる確率」の総和と天井到達確率の和は 1（分布として整合）。 -/
theorem pity_prob_sum (h : ℕ → ℝ) (N : ℕ) :
    ∑ k ∈ range N, survival h k * h k + survival h N = 1 := by
  induction N with
  | zero => simp [survival]
  | succ N ih =>
    rw [Finset.sum_range_succ]
    have : survival h (N + 1) = survival h N * (1 - h N) := by
      simp [survival, Finset.prod_range_succ]
    rw [this]; linarith [ih]

/-- **一般天井定理**（ソフト天井込み）: 期待回数 = 生存確率の和 `∑_{k<N} S_k`。 -/
theorem pityExpectedPulls_eq_sum_survival (h : ℕ → ℝ) (N : ℕ) :
    pityExpectedPulls h N = ∑ k ∈ range N, survival h k := by
  induction N with
  | zero => simp [pityExpectedPulls]
  | succ N ih =>
    unfold pityExpectedPulls at *
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ← ih]
    have : survival h (N + 1) = survival h N * (1 - h N) := by
      simp [survival, Finset.prod_range_succ]
    rw [this]; push_cast; ring

/-- 定数確率 `p` のハザード。 -/
def constHazard (p : ℝ) : ℕ → ℝ := fun _ => p

theorem survival_const (p : ℝ) (k : ℕ) : survival (constHazard p) k = (1 - p) ^ k := by
  simp [survival, constHazard]

/-- 天井 `N`・排出率 `p` の期待回数。 -/
def gachaExpected (p : ℝ) (N : ℕ) : ℝ := pityExpectedPulls (constHazard p) N

/-- **ガチャ天井期待値定理**: 期待回数 = `(1 - (1-p)^N) / p`。 -/
theorem gachaExpected_eq {p : ℝ} (hp : 0 < p) (N : ℕ) :
    gachaExpected p N = (1 - (1 - p) ^ N) / p := by
  unfold gachaExpected
  rw [pityExpectedPulls_eq_sum_survival]
  simp only [survival_const]
  have hq : (1 - p) ≠ 1 := by linarith
  rw [geom_sum_eq hq]
  field_simp
  ring

/-- 天井到達率（`N` 回連続で外れる確率）は `(1-p)^N`。 -/
theorem pity_reach_prob (p : ℝ) (N : ℕ) : survival (constHazard p) N = (1 - p) ^ N :=
  survival_const p N

/-- **天井なしとの差**: `1/p - E_N = (1-p)^N / p`。 -/
theorem gacha_noPity_minus_pity {p : ℝ} (hp : 0 < p) (N : ℕ) :
    1 / p - gachaExpected p N = (1 - p) ^ N / p := by
  rw [gachaExpected_eq hp]; field_simp; ring

/-- 天井は期待回数を必ず減らす（`0 < p < 1`）。 -/
theorem gacha_pity_lt_noPity {p : ℝ} (hp : 0 < p) (hp1 : p < 1) (N : ℕ) :
    gachaExpected p N < 1 / p := by
  have := gacha_noPity_minus_pity hp N
  have : 0 < (1 - p) ^ N / p := div_pos (pow_pos (by linarith) N) hp
  linarith

/-- 天井を無限に遠くすると、天井なしの期待回数 `1/p`（幾何分布の平均）に収束する。 -/
theorem gachaExpected_tendsto_noPity {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) :
    Tendsto (gachaExpected p) atTop (𝓝 (1 / p)) := by
  have hq : Tendsto (fun N : ℕ => (1 - p) ^ N) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith) (by linarith)
  have : gachaExpected p = fun N => (1 - (1 - p) ^ N) / p := funext (gachaExpected_eq hp)
  rw [this]
  simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub hq).div_const p

/-- 天井なし（幾何分布）の期待回数は `1/p`: `∑_{k≥0} (k+1) (1-p)^k p = 1/p`。 -/
theorem geometric_mean_pulls {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) :
    HasSum (fun k : ℕ => ((k : ℝ) + 1) * ((1 - p) ^ k * p)) (1 / p) := by
  have hq0 : 0 ≤ 1 - p := by linarith
  have hq1 : 1 - p < 1 := by linarith
  have hn : ‖(1 - p : ℝ)‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hq0]; exact hq1
  have h1 := hasSum_coe_mul_geometric_of_norm_lt_one hn
  have h2 := hasSum_geometric_of_lt_one hq0 hq1
  have := (h1.add h2).mul_right p
  convert this using 1
  · funext k; ring
  · have : (1 : ℝ) - (1 - p) = p := by ring
    rw [this]; field_simp; ring

/-- すり抜け（確率 `1 - s` で対象外）＋次回確定がある場合の対象 1 体の期待回数は `(2 - s) E`。 -/
theorem pickup_with_guarantee (s E : ℝ) : s * E + (1 - s) * (2 * E) = (2 - s) * E := by ring

/-! ## §6 数値評価用の補助定理（実在ゲームへの適用で使う） -/

/-- `r^n < 1/2` なら半減期は `n` 回未満。 -/
theorem halfLife_lt_of_pow_lt {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) {n : ℕ} (h : r ^ n < 1 / 2) :
    halfLife r < n := by
  unfold halfLife
  have hL : 0 < Real.log (1 / r) := Real.log_pos (by rw [one_div]; exact (one_lt_inv₀ hr0).mpr hr1)
  rw [div_lt_iff₀ hL, ← Real.log_pow]
  apply Real.log_lt_log (by norm_num)
  rw [one_div_pow, lt_one_div (by norm_num) (pow_pos hr0 n)]
  exact h

/-- `1/2 < r^n` なら半減期は `n` 回より長い。 -/
theorem lt_halfLife_of_lt_pow {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) {n : ℕ} (h : 1 / 2 < r ^ n) :
    (n : ℝ) < halfLife r := by
  unfold halfLife
  have hL : 0 < Real.log (1 / r) := Real.log_pos (by rw [one_div]; exact (one_lt_inv₀ hr0).mpr hr1)
  rw [lt_div_iff₀ hL, ← Real.log_pow]
  apply Real.log_lt_log (pow_pos (by positivity) n)
  rw [one_div_pow, one_div_lt (pow_pos hr0 n) (by norm_num)]
  exact h

/-- 対数比の下界: `b^n < a^m`（`0 < a < 1`）なら `m/n < log b / log a`。 -/
theorem log_ratio_gt {a b : ℝ} (ha : 0 < a) (ha1 : a < 1) (hb : 0 < b) {m n : ℕ} (hn : 0 < n)
    (h : b ^ n < a ^ m) : (m : ℝ) / n < Real.log b / Real.log a := by
  have hla : Real.log a < 0 := Real.log_neg ha ha1
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [lt_div_iff_of_neg hla, div_mul_eq_mul_div, lt_div_iff₀ hn']
  have := Real.log_lt_log (pow_pos hb n) h
  rw [Real.log_pow, Real.log_pow] at this
  linarith [mul_comm (Real.log b) (n : ℝ)]

/-- 対数比の上界: `a^m < b^n`（`0 < a < 1`）なら `log b / log a < m/n`。 -/
theorem log_ratio_lt {a b : ℝ} (ha : 0 < a) (ha1 : a < 1) {m n : ℕ} (hn : 0 < n)
    (h : a ^ m < b ^ n) : Real.log b / Real.log a < (m : ℝ) / n := by
  have hla : Real.log a < 0 := Real.log_neg ha ha1
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [div_lt_iff_of_neg hla, div_mul_eq_mul_div, div_lt_iff₀ hn']
  have := Real.log_lt_log (pow_pos ha m) h
  rw [Real.log_pow, Real.log_pow] at this
  linarith [mul_comm (Real.log b) (n : ℝ)]

/-- 天井 `N` 回の期待回数は天井なし `1/p` 以下（`0 < p ≤ 1`）。 -/
theorem gachaExpected_le {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (N : ℕ) : gachaExpected p N ≤ 1 / p := by
  rw [gachaExpected_eq hp]
  apply div_le_div_of_nonneg_right _ hp.le
  linarith [pow_nonneg (by linarith : (0 : ℝ) ≤ 1 - p) N]

theorem gachaExpected_nonneg {p : ℝ} (hp : 0 < p) (hp1 : p ≤ 1) (N : ℕ) : 0 ≤ gachaExpected p N := by
  rw [gachaExpected_eq hp]
  apply div_nonneg _ hp.le
  linarith [pow_le_one₀ (by linarith : (0 : ℝ) ≤ 1 - p) (by linarith : 1 - p ≤ 1) (n := N)]

/-- 「最高レア天井 `N`」＋「すり抜け率 `1-s`」＋「すり抜け後は次回確定」での対象 1 体の期待回数。 -/
def pityGuaranteeExpected (top s : ℝ) (N : ℕ) : ℝ := (2 - s) * gachaExpected top N

/-- **天井＋確定枠は必ず得**: 天井なし（毎回確率 `s·top` の独立試行）の期待回数 `1/(s·top)` 以下。 -/
theorem pityGuarantee_le_noPity {top s : ℝ} (ht : 0 < top) (ht1 : top ≤ 1) (hs0 : 0 < s) (hs1 : s ≤ 1)
    (N : ℕ) : pityGuaranteeExpected top s N ≤ 1 / (s * top) := by
  unfold pityGuaranteeExpected
  have hE := gachaExpected_le ht ht1 N
  calc (2 - s) * gachaExpected top N ≤ (2 - s) * (1 / top) :=
        mul_le_mul_of_nonneg_left hE (by linarith)
    _ ≤ 1 / (s * top) := by
        have : 1 / (s * top) - (2 - s) * (1 / top) = (1 - s) ^ 2 / (s * top) := by
          field_simp; ring
        have : 0 ≤ (1 - s) ^ 2 / (s * top) := by positivity
        linarith

end Gamble
