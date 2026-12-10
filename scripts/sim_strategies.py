"""必勝法 5戦略＋比例ベットの各100万回対決シミュレーション (Worker-Sim-B).

入力: data/model_params.json (jra_tansho の払戻率 r)。
出力: data/sim_strategies.json

ゲーム定義:
  E: 1:1配当, 総払戻倍率 o=2.0, 勝率 p=r/2
  C: 総払戻倍率 o=3.0, 勝率 p=r/3
勝ち: 賭け金の o 倍が戻る (net = (o-1)*bet)。負け: net = -bet。
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
PARAMS_PATH = ROOT / "data" / "model_params.json"
OUT_PATH = ROOT / "data" / "sim_strategies.json"

PLAYERS = 1_000_000
ROUNDS_MAX = 1000
BANKROLL0 = 100_000
UNIT = 1000
CLIFF_SESSIONS = 1_000_000

CHECKPOINTS = [10, 25, 50, 100, 200, 300, 500, 1000]

HIST_EDGES = np.arange(-100_000, 100_001, 5_000, dtype=np.int64)


def load_payout_rate(pid: str = "jra_tansho") -> float:
    with open(PARAMS_PATH, encoding="utf-8") as f:
        d = json.load(f)
    for row in d["payout_rates"]:
        if row["id"] == pid:
            return float(row["payout_rate"])
    raise KeyError(f"payout rate id not found: {pid}")


def simulate(kind: str, p: float, o: float, seed: int):
    """1戦略・100万プレイヤーをベクトル化してシミュレートする。

    各チェックポイント時点の所持金・累計賭け金のスナップショットも返す。
    破産済みプレイヤーは `plays` が False になり以降 delta=0 なので、
    所持金・累計賭け金は破産時点の値で自然に固定される。
    """
    rng = np.random.default_rng(seed)
    n = PLAYERS
    bankroll = np.full(n, BANKROLL0, dtype=np.int64)
    wagered = np.zeros(n, dtype=np.int64)
    rounds = np.zeros(n, dtype=np.int64)
    winmult = int(round(o - 1))
    cpset = set(CHECKPOINTS)
    cp_bankroll: dict[int, np.ndarray] = {}
    cp_wagered: dict[int, np.ndarray] = {}

    if kind == "martingale":
        bet = np.full(n, UNIT, dtype=np.int64)
    elif kind == "cocomo":
        bet = np.full(n, UNIT, dtype=np.int64)
        h1 = np.full(n, -1, dtype=np.int64)
        h2 = np.full(n, -1, dtype=np.int64)
    elif kind == "parlay":
        streak = np.zeros(n, dtype=np.int64)
        bet = np.full(n, UNIT, dtype=np.int64)

    for rd in range(ROUNDS_MAX):
        if kind == "flat":
            plays = bankroll >= UNIT
            cur = np.where(plays, UNIT, 0).astype(np.int64)
        elif kind == "proportional5":
            cur = (bankroll // 20) // 100 * 100
            plays = cur >= 100
            cur = np.where(plays, cur, 0).astype(np.int64)
        elif kind == "martingale":
            bet = np.where((bankroll >= UNIT) & (bet > bankroll), UNIT, bet)
            plays = bankroll >= UNIT
            cur = np.where(plays, bet, 0).astype(np.int64)
        elif kind == "cocomo":
            over = (bankroll >= UNIT) & (bet > bankroll)
            bet = np.where(over, UNIT, bet)
            h1 = np.where(over, -1, h1)
            h2 = np.where(over, -1, h2)
            plays = bankroll >= UNIT
            cur = np.where(plays, bet, 0).astype(np.int64)
        elif kind == "parlay":
            over = bet > bankroll
            streak = np.where(over, 0, streak)
            bet = np.where(over, UNIT, bet)
            plays = bankroll >= UNIT
            cur = np.where(plays, bet, 0).astype(np.int64)
        else:
            raise ValueError(kind)

        if not bool(plays.any()):
            break

        r = rng.random(n)
        win = (r < p) & plays
        lose = plays & ~win

        delta = np.where(win, cur * winmult, np.where(lose, -cur, 0))
        bankroll += delta
        wagered += np.where(plays, cur, 0)
        rounds += plays.astype(np.int64)

        if kind == "martingale":
            bet = np.where(win, UNIT, np.where(lose, bet * 2, bet))
        elif kind == "cocomo":
            nh2 = h1
            nh1 = cur
            nxt = np.where(win, UNIT, np.where(nh2 <= 0, UNIT, nh1 + nh2))
            h2 = np.where(win, -1, nh2)
            h1 = np.where(win, -1, nh1)
            bet = np.where(plays, nxt, bet)
        elif kind == "parlay":
            ns = np.where(win, streak + 1, 0)
            ns = np.where(ns >= 3, 0, ns)
            streak = np.where(plays, ns, streak)
            bet = UNIT * np.power(2, streak).astype(np.int64)

        if (rd + 1) in cpset:
            cp_bankroll[rd + 1] = bankroll.copy()
            cp_wagered[rd + 1] = wagered.copy()

    for c in CHECKPOINTS:
        if c not in cp_bankroll:
            cp_bankroll[c] = bankroll.copy()
            cp_wagered[c] = wagered.copy()

    profit = bankroll - BANKROLL0
    return profit, wagered, rounds, bankroll, cp_bankroll, cp_wagered


def simulate_cliff(k: int, p: float, seed: int):
    """マーチンゲール崖: 1セッション=1000円から最大k回倍賭け。"""
    rng = np.random.default_rng(seed)
    draws = rng.random((CLIFF_SESSIONS, k))
    success = (draws < p).any(axis=1)
    payoff = np.where(success, UNIT, -(2 ** k - 1) * UNIT).astype(np.int64)
    return float(success.mean()), float(payoff.mean())


def checkpoint_stats(cp_bankroll: dict[int, np.ndarray], cp_wagered: dict[int, np.ndarray]):
    """各チェックポイントの集計値を配列で返す（checkpoints と同じ長さ）。"""
    cp_mean_profit = []
    cp_median_profit = []
    cp_p_profit_positive = []
    cp_p_ruin = []
    cp_q05 = []
    cp_q95 = []
    cp_mean_wagered = []
    for c in CHECKPOINTS:
        bk = cp_bankroll[c]
        wg = cp_wagered[c]
        profit = bk - BANKROLL0
        q05, q95 = np.percentile(profit, [5, 95])
        cp_mean_profit.append(float(profit.mean()))
        cp_median_profit.append(float(np.median(profit)))
        cp_p_profit_positive.append(float((profit > 0).mean()))
        cp_p_ruin.append(float((bk < UNIT).mean()))
        cp_q05.append(float(q05))
        cp_q95.append(float(q95))
        cp_mean_wagered.append(float(wg.mean()))
    return {
        "cp_mean_profit": cp_mean_profit,
        "cp_median_profit": cp_median_profit,
        "cp_p_profit_positive": cp_p_profit_positive,
        "cp_p_ruin": cp_p_ruin,
        "cp_q05_profit": cp_q05,
        "cp_q95_profit": cp_q95,
        "cp_mean_total_wagered": cp_mean_wagered,
    }


def to_py(x):
    if x is None:
        return None
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        v = float(x)
        return None if (np.isnan(v) or np.isinf(v)) else v
    if isinstance(x, float):
        return None if (np.isnan(x) or np.isinf(x)) else x
    return x


def main() -> None:
    t0 = time.time()
    r = load_payout_rate("jra_tansho")

    p_even = r / 2.0
    o_even = 2.0
    p_cocomo = r / 3.0
    o_cocomo = 3.0

    specs = [
        ("flat", "定額法", "even"),
        ("martingale", "マーチンゲール法", "even"),
        ("cocomo", "ココモ法", "cocomo"),
        ("parlay", "パーレー法", "even"),
        ("kelly", "ケリー法", "even"),
        ("proportional5", "比例法（参考）", "even"),
    ]

    # kelly: f* = max(0, (p*o-1)/(o-1)) -> 期待値マイナスで 0
    kelly_f = max(0.0, (p_even * o_even - 1.0) / (o_even - 1.0))

    strategies = []
    for i, (sid, name_ja, game) in enumerate(specs):
        if game == "even":
            p, o = p_even, o_even
        else:
            p, o = p_cocomo, o_cocomo

        if sid == "kelly":
            profit = np.zeros(PLAYERS, dtype=np.int64)
            wagered = np.zeros(PLAYERS, dtype=np.int64)
            rounds = np.zeros(PLAYERS, dtype=np.int64)
            bankroll = np.full(PLAYERS, BANKROLL0, dtype=np.int64)
            cp_bankroll = {c: bankroll.copy() for c in CHECKPOINTS}
            cp_wagered = {c: wagered.copy() for c in CHECKPOINTS}
        else:
            profit, wagered, rounds, bankroll, cp_bankroll, cp_wagered = simulate(
                sid, p, o, seed=1000 + i
            )

        mean_profit = float(profit.mean())
        mean_wagered = float(wagered.mean())
        ppw = None
        if mean_wagered > 0:
            ppw = mean_profit / mean_wagered

        q = np.percentile(profit, [1, 5, 25, 50, 75, 95, 99])
        counts, _ = np.histogram(profit, bins=HIST_EDGES)

        cps = checkpoint_stats(cp_bankroll, cp_wagered)

        profit100 = cp_bankroll[100] - BANKROLL0
        counts100, _ = np.histogram(profit100, bins=HIST_EDGES)

        strategies.append(
            {
                "id": sid,
                "name_ja": name_ja,
                "mean_profit": mean_profit,
                "median_profit": float(np.median(profit)),
                "std_profit": float(profit.std()),
                "p_profit_positive": float((profit > 0).mean()),
                "p_ruin": float((bankroll < UNIT).mean()),
                "quantiles": {
                    "1": float(q[0]),
                    "5": float(q[1]),
                    "25": float(q[2]),
                    "50": float(q[3]),
                    "75": float(q[4]),
                    "95": float(q[5]),
                    "99": float(q[6]),
                },
                "mean_rounds": float(rounds.mean()),
                "mean_total_wagered": mean_wagered,
                "profit_per_wagered": ppw,
                "kelly_fraction": (kelly_f if sid == "kelly" else None),
                "checkpoints": list(CHECKPOINTS),
                **cps,
                "hist_edges": [int(e) for e in HIST_EDGES],
                "hist_counts": [int(c) for c in counts],
                "hist_overflow_high": int((profit > HIST_EDGES[-1]).sum()),
                "hist100_edges": [int(e) for e in HIST_EDGES],
                "hist100_counts": [int(c) for c in counts100],
                "hist100_overflow_high": int((profit100 > HIST_EDGES[-1]).sum()),
            }
        )

    # マーチンゲール崖
    cliff = []
    for k in range(1, 13):
        succ_sim, ev_sim = simulate_cliff(k, p_even, seed=5000 + k)
        cliff.append(
            {
                "k": k,
                "success_prob_theory": 1.0 - (1.0 - p_even) ** k,
                "loss_on_fail_yen": (2 ** k - 1) * UNIT,
                "ev_theory_yen": UNIT * (1.0 - (2.0 * (1.0 - p_even)) ** k),
                "success_prob_sim": succ_sim,
                "ev_sim_yen": ev_sim,
                "sessions": CLIFF_SESSIONS,
            }
        )

    # 理論トレードオフ (p × k)
    tradeoff = []
    for pv in [0.40, 0.45, 0.475, 0.4865, 0.50]:
        for k in range(1, 16):
            tradeoff.append(
                {
                    "p": pv,
                    "k": k,
                    "success_prob": 1.0 - (1.0 - pv) ** k,
                    "loss_on_fail_units": 2 ** k - 1,
                    "ev_units": 1.0 - (2.0 * (1.0 - pv)) ** k,
                }
            )

    runtime = time.time() - t0
    total_trials = len(specs) * PLAYERS + 12 * CLIFF_SESSIONS

    # --- チェックポイント検算: cp_mean_profit / cp_mean_total_wagered ≒ -0.2 ---
    ppw_target = -(1.0 - r)
    ppw_tol = 0.01
    check_by_strategy = {}
    all_ok = True
    for s in strategies:
        sid = s["id"]
        if sid == "kelly":
            check_by_strategy[sid] = {
                "skipped": True,
                "reason": "wagered=0 (f*=0)",
                "cp_ppw": [None for _ in CHECKPOINTS],
                "ok": True,
            }
            continue
        cp_ppw = []
        ok = True
        for mp, mw in zip(s["cp_mean_profit"], s["cp_mean_total_wagered"]):
            if mw > 0:
                v = mp / mw
                cp_ppw.append(v)
                if abs(v - ppw_target) > ppw_tol:
                    ok = False
            else:
                cp_ppw.append(None)
        check_by_strategy[sid] = {
            "skipped": False,
            "cp_ppw": cp_ppw,
            "ok": ok,
        }
        all_ok = all_ok and ok

    check = {
        "ppw_target": ppw_target,
        "tolerance": ppw_tol,
        "checkpoints": list(CHECKPOINTS),
        "by_strategy": check_by_strategy,
        "all_ok": all_ok,
    }

    out = {
        "meta": {
            "players_per_strategy": PLAYERS,
            "rounds_max": ROUNDS_MAX,
            "bankroll": BANKROLL0,
            "unit": UNIT,
            "p_even": p_even,
            "p_cocomo": p_cocomo,
            "payout_rate": r,
            "runtime_seconds": round(runtime, 3),
            "total_trials": total_trials,
            "check": check,
        },
        "strategies": strategies,
        "martingale_cliff": cliff,
        "martingale_tradeoff": tradeoff,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    # --- 検算レポート ---
    print(f"payout_rate r = {r}")
    print(f"p_even = {p_even}, p_cocomo = {p_cocomo:.6f}, kelly_f = {kelly_f}")
    print(f"runtime_seconds = {runtime:.1f}")
    for s in strategies:
        ppw = s["profit_per_wagered"]
        print(
            f"{s['id']:<14} mean_profit={s['mean_profit']:.1f} "
            f"p_profit_positive={s['p_profit_positive']:.4f} p_ruin={s['p_ruin']:.4f} "
            f"ppw={ppw if ppw is None else round(ppw, 4)} "
            f"mean_wagered={s['mean_total_wagered']:.1f} mean_rounds={s['mean_rounds']:.1f}"
        )
    for c in cliff:
        print(
            f"cliff k={c['k']:>2} succ_theory={c['success_prob_theory']:.6f} "
            f"succ_sim={c['success_prob_sim']:.6f} "
            f"ev_theory={c['ev_theory_yen']:.2f} ev_sim={c['ev_sim_yen']:.2f}"
        )
    print(f"\ncheckpoint ppw target = {ppw_target:.4f} +/- {ppw_tol}")
    for sid, cv in check_by_strategy.items():
        print(f"{sid:<14} ok={cv['ok']} cp_ppw={[None if v is None else round(v,4) for v in cv['cp_ppw']]}")
    print(f"all_ok = {all_ok}")
    print(f"\nWrote {OUT_PATH}")


if __name__ == "__main__":
    main()
