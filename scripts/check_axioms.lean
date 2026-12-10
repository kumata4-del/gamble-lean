import Gamble
/-! `lake env lean scripts/check_axioms.lean` — 主要定理が標準公理（propext, Classical.choice, Quot.sound）
のみに依存し、`sorryAx` を含まないことを確認する。 -/
#print axioms Gamble.Game.expProfit_eq
#print axioms Gamble.Game.not_exists_winning_strategy
#print axioms Gamble.martingaleEV_eq
#print axioms Gamble.martingaleLoss_ge_success
#print axioms Gamble.ruin_prob_formula
#print axioms Gamble.ruinWinProb_le_geometric
#print axioms Gamble.expWealth_eq
#print axioms Gamble.kelly_nonpos_edge_unique
#print axioms Gamble.kelly_criterion
#print axioms Gamble.kellyGrowth_deriv_zero
#print axioms Gamble.gachaExpected_eq
#print axioms Gamble.pityExpectedPulls_eq_sum_survival
#print axioms Gamble.pityGuarantee_le_noPity
#print axioms Gamble.Real.jumbo2026_expectedPrize
#print axioms Gamble.Real.jumbo2026_lossProb
#print axioms Gamble.Real.jumbo2026_no_winning_strategy
#print axioms Gamble.Real.tansho_vs_sanrentan_ratio
#print axioms Gamble.Real.tansho_vs_win5_ratio
#print axioms Gamble.Real.allPayoutRates_no_winning_strategy
