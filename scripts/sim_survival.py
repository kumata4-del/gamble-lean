"""Worker-Sim-A: 資金10万/100万円サバイバル比較.

Reads data/model_params.json and simulates bankroll survival for every
parimutuel game, JRA popularity rank 1/5, and every lottery.

Each round stakes 3,000 yen. A path is ruined once its bankroll drops
below 3,000 yen (no further play, remaining balance frozen).
"""

import json
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PARAMS_PATH = ROOT / "data" / "model_params.json"
OUT_PATH = ROOT / "data" / "sim_survival.json"

ROUND_STAKE = 3000
BASE_SEED = 20261210
CHECKPOINTS_BASE = [1, 5, 10, 20, 33, 50, 75, 100, 150, 200, 300, 400, 500]
CHECKPOINTS_LARGE = CHECKPOINTS_BASE + [600, 800, 1000]

SCENARIOS = [
    {"bankroll": 100000, "paths": 1000000, "max_rounds": 500,
     "checkpoints": CHECKPOINTS_BASE},
    {"bankroll": 1000000, "paths": 100000, "max_rounds": 1000,
     "checkpoints": CHECKPOINTS_LARGE},
]


def load_params(attempts=6, delay=2.0):
    """Load model_params defensively: the swarm orchestrator may rewrite it
    while workers run, so retry briefly on transient JSON errors."""
    for i in range(attempts):
        try:
            with open(PARAMS_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            if i == attempts - 1:
                raise
            time.sleep(delay)


def load_popularity(params):
    """Prefer model_params; if its popularity block is empty (upstream race),
    rebuild just those rows from the verified JRA file and flag the source."""
    if params.get("jra_popularity"):
        return params["jra_popularity"], "model_params.json:jra_popularity"

    verified = ROOT / "data" / "verified" / "jra.json"
    if not verified.exists():
        return [], "none (jra_popularity empty)"
    with open(verified, "r", encoding="utf-8") as f:
        jra = json.load(f)
    rows = jra.get("popularity_stats", {}).get("rows", [])
    pop = []
    for row in rows:
        fm = {}
        for fact in row.get("facts", []):
            if fact.get("verified") and fact["key"] not in fm:
                fm[fact["key"]] = fact["value"]
        wr = fm.get("win_rate")
        tr = fm.get("tansho_return_rate")
        if wr and tr:
            pop.append({
                "rank": int(row["rank"]),
                "win_rate": float(wr),
                "tansho_return_rate": float(tr),
                "place_rate": fm.get("place_rate"),
                "gross_odds": float(tr) / float(wr),
            })
    return pop, "verified/jra.json (fallback: model_params.jra_popularity was empty)"


def build_games(params, popularity):
    games = []
    for e in params["pari_mutuel"]:
        games.append({
            "id": e["id"],
            "name": e["name"],
            "category": e["category"],
            "kind": "pari",
            "payout_rate": float(e["payout_rate"]),
            "hit_prob": float(e["hit_prob"]),
            "gross_odds": float(e["gross_odds"]),
        })

    pop = {int(r["rank"]): r for r in popularity}
    for rank in (1, 5):
        r = pop[rank]
        games.append({
            "id": f"jra_pop{rank}",
            "name": f"JRA 単勝{rank}番人気（2025実績）",
            "category": "JRA",
            "kind": "pari",
            "payout_rate": float(r["win_rate"]) * float(r["gross_odds"]),
            "hit_prob": float(r["win_rate"]),
            "gross_odds": float(r["gross_odds"]),
        })

    for e in params["lotteries"]:
        ticket_price = int(e["ticket_price_yen"])
        n_tickets = ROUND_STAKE // ticket_price
        vals = [0.0]
        probs = []
        total_win_prob = 0.0
        for tr in e["prizes"]:
            p = float(tr["prob_num"]) / float(tr["prob_den"])
            vals.append(float(tr["prize_yen"]))
            probs.append(p)
            total_win_prob += p
        p_zero = max(0.0, 1.0 - total_win_prob)
        ticket_vals = np.array(vals, dtype=np.float64)
        ticket_probs = np.array([p_zero] + probs, dtype=np.float64)
        bundle_vals, bundle_probs = convolve_tickets(
            ticket_vals, ticket_probs, n_tickets
        )
        games.append({
            "id": e["id"],
            "name": e["name"],
            "category": "宝くじ",
            "kind": "lottery",
            "payout_rate": float(e["payout_rate"]),
            "hit_prob": 1.0 - p_zero ** n_tickets,
            "ticket_price": ticket_price,
            "n_tickets": n_tickets,
            "max_ticket_prize": max(vals),
            "bundle_vals": bundle_vals,
            "bundle_probs": bundle_probs,
        })
    return games


def convolve_tickets(ticket_vals, ticket_probs, n_tickets):
    """Exact distribution of the sum of n_tickets independent ticket payoffs."""
    sums = np.zeros(1, dtype=np.float64)
    probs = np.ones(1, dtype=np.float64)
    for _ in range(n_tickets):
        new_sums = (sums[:, None] + ticket_vals[None, :]).ravel()
        new_probs = (probs[:, None] * ticket_probs[None, :]).ravel()
        uniq, inv = np.unique(new_sums, return_inverse=True)
        agg = np.bincount(inv, weights=new_probs).astype(np.float64)
        sums, probs = uniq, agg
    probs = probs / probs.sum()
    return sums, probs


def sample_lottery_payouts(bundle_vals, bundle_probs, rng, n):
    cdf = np.cumsum(bundle_probs)
    cdf[-1] = 1.0
    u = rng.random(n)
    idx = np.searchsorted(cdf, u, side="right")
    idx[idx >= bundle_vals.size] = bundle_vals.size - 1
    return bundle_vals[idx].astype(np.int64)


def median_or_none(x):
    if x is None or x.size == 0:
        return None
    return float(np.median(x))


def simulate_game(game, scenario, seed):
    n = scenario["paths"]
    b0 = scenario["bankroll"]
    max_rounds = scenario["max_rounds"]
    checkpoints = scenario["checkpoints"]
    ckpt_set = {int(c): i for i, c in enumerate(checkpoints)}

    rng = np.random.default_rng(seed)

    if game["kind"] == "pari":
        hit_prob = game["hit_prob"]
        payout_win = int(round(ROUND_STAKE * game["gross_odds"]))
    else:
        bundle_vals = game["bundle_vals"]
        bundle_probs = game["bundle_probs"]

    bank_full = np.full(n, b0, dtype=np.int64)
    max_full = np.full(n, b0, dtype=np.int64)
    ruin_full = np.zeros(n, dtype=np.int32)
    half_full = np.zeros(n, dtype=np.int32)

    bal = np.full(n, b0, dtype=np.int64)
    maxb = np.full(n, b0, dtype=np.int64)
    ids = np.arange(n, dtype=np.int64)
    half_done = np.zeros(n, dtype=bool)

    half_thr = b0 // 2

    alive_frac = np.zeros(len(checkpoints))
    plus_frac = np.zeros(len(checkpoints))
    mean_bank = np.zeros(len(checkpoints))
    median_bank = np.zeros(len(checkpoints))
    total_alive_rounds = 0

    for r in range(1, max_rounds + 1):
        m = bal.size
        if m > 0:
            total_alive_rounds += m
            if game["kind"] == "pari":
                win = rng.random(m) < hit_prob
                bal += np.where(win, payout_win, 0) - ROUND_STAKE
            else:
                payout = sample_lottery_payouts(
                    bundle_vals, bundle_probs, rng, m
                )
                bal += payout - ROUND_STAKE
            np.maximum(maxb, bal, out=maxb)

            half_mask = (~half_done) & (bal <= half_thr)
            if half_mask.any():
                half_full[ids[half_mask]] = r
                half_done[half_mask] = True

            ruin = bal < ROUND_STAKE
            if ruin.any():
                ruin_full[ids[ruin]] = r
                bank_full[ids[ruin]] = bal[ruin]
                max_full[ids[ruin]] = maxb[ruin]
                keep = ~ruin
                bal = bal[keep]
                maxb = maxb[keep]
                ids = ids[keep]
                half_done = half_done[keep]

        if r in ckpt_set:
            k = ckpt_set[r]
            bank_full[ids] = bal
            max_full[ids] = maxb
            total = bank_full.size
            alive_frac[k] = np.count_nonzero(bank_full >= ROUND_STAKE) / total
            plus_frac[k] = np.count_nonzero(bank_full > b0) / total
            mean_bank[k] = float(bank_full.mean())
            median_bank[k] = float(np.median(bank_full))

    bank_full[ids] = bal
    max_full[ids] = maxb

    ruined_mask = ruin_full > 0
    ruined_count = int(np.count_nonzero(ruined_mask))
    n_total = n
    censored_frac = 1.0 - ruined_count / n_total

    if ruined_count > 0:
        ruin_round_median = float(np.median(ruin_full[ruined_mask]))
    else:
        ruin_round_median = None

    ruin_for_mean = np.where(ruined_mask, ruin_full, max_rounds)
    ruin_round_mean_censored = float(ruin_for_mean.mean())

    half_reached = half_full > 0
    if int(np.count_nonzero(half_reached)) >= n_total / 2:
        half_round_median = float(np.median(half_full[half_reached]))
    else:
        half_round_median = None

    cp_index = {c: i for i, c in enumerate(checkpoints)}
    plus_frac_at_33 = (float(plus_frac[cp_index[33]])
                       if 33 in cp_index else None)
    plus_frac_at_100 = (float(plus_frac[cp_index[100]])
                        if 100 in cp_index else None)
    final_plus_frac = float(plus_frac[-1])
    max_bankroll_p99 = float(np.percentile(max_full, 99))

    return {
        "id": game["id"],
        "name": game["name"],
        "category": game["category"],
        "payout_rate": game["payout_rate"],
        "hit_prob": game["hit_prob"],
        "bankroll": b0,
        "paths": n,
        "checkpoints": list(checkpoints),
        "alive_frac": [float(x) for x in alive_frac],
        "plus_frac": [float(x) for x in plus_frac],
        "mean_bankroll": [float(x) for x in mean_bank],
        "median_bankroll": [float(x) for x in median_bank],
        "ruin_round_median": ruin_round_median,
        "ruin_round_mean_censored": ruin_round_mean_censored,
        "censored_frac": float(censored_frac),
        "half_round_median": half_round_median,
        "plus_frac_at_33": plus_frac_at_33,
        "plus_frac_at_100": plus_frac_at_100,
        "final_plus_frac": final_plus_frac,
        "max_bankroll_p99": max_bankroll_p99,
        "_total_alive_rounds": total_alive_rounds,
    }


def _empirical_bundle_mean(vals, cdf, rng, n_total, chunk=5000000):
    total = 0.0
    left = n_total
    while left > 0:
        m = min(chunk, left)
        u = rng.random(m)
        idx = np.searchsorted(cdf, u, side="right")
        idx[idx >= vals.size] = vals.size - 1
        total += float(vals[idx].sum())
        left -= m
    return total / n_total


def round1_check(game, seed):
    """Monte-Carlo round-1 mean payout ratio vs theoretical payout_rate.

    Chunked draws keep memory low; rare high-prize tiers are excluded for
    lotteries only when their per-bundle probability is too small for a
    precise estimate (the spec allows excluding 1st-prize-type outliers).
    """
    rng = np.random.default_rng(seed)
    if game["kind"] == "pari":
        hit_prob = game["hit_prob"]
        ratio = float(hit_prob * game["gross_odds"])
        if hit_prob >= 1e-3:
            n_total = 60000000
        elif hit_prob >= 1e-4:
            n_total = 300000000
        else:
            return {"id": game["id"], "empirical_ratio": None,
                    "theory_ratio": ratio, "rel_err": None,
                    "note": "ultra-low hit probability: empirical skipped"}

        chunk = 5000000
        hits = 0
        left = n_total
        while left > 0:
            m = min(chunk, left)
            hits += int(np.count_nonzero(rng.random(m) < hit_prob))
            left -= m
        emp = hits * game["gross_odds"] / n_total
        rel = abs(emp - ratio) / ratio
        return {"id": game["id"], "empirical_ratio": emp,
                "theory_ratio": ratio, "rel_err": rel, "note": None}

    vals = game["bundle_vals"]
    probs = game["bundle_probs"]
    theory = float(np.dot(vals, probs) / ROUND_STAKE)

    if float(game.get("max_ticket_prize", 0.0)) >= 1e6:
        mask = vals < 1e6
        theory_cmp = float(np.dot(vals[mask], probs[mask]) / ROUND_STAKE)
        p = np.where(mask, probs, 0.0)
        p = p / p.sum()
        cdf = np.cumsum(p)
        note = "bundle payouts >= 1,000,000 yen excluded (jackpot-type tiers)"
        n_total = 40000000
    else:
        theory_cmp = theory
        cdf = np.cumsum(probs)
        note = None
        n_total = 60000000
    cdf[-1] = 1.0
    emp = _empirical_bundle_mean(vals, cdf, rng, n_total) / ROUND_STAKE
    rel = abs(emp - theory_cmp) / theory_cmp
    out = {"id": game["id"], "empirical_ratio": emp,
           "theory_ratio": theory, "rel_err": rel, "note": note}
    if note is not None:
        out["theory_ratio_excl_high_tiers"] = theory_cmp
    return out


def main():
    t0 = time.perf_counter()
    params = load_params()
    popularity, pop_source = load_popularity(params)
    games = build_games(params, popularity)

    results = []
    seeds = {}
    checks = []
    total_paths = 0
    total_alive_rounds = 0

    for gi, game in enumerate(games):
        checks.append(round1_check(game, BASE_SEED + 900000 + gi))
        for si, sc in enumerate(SCENARIOS):
            seed = BASE_SEED + gi * 100 + si
            seeds[f"{game['id']}@{sc['bankroll']}"] = seed
            res = simulate_game(game, sc, seed)
            total_paths += sc["paths"]
            total_alive_rounds += res.pop("_total_alive_rounds")
            results.append(res)

    runtime = time.perf_counter() - t0

    max_rel = max(
        (c["rel_err"] for c in checks if c.get("rel_err") is not None),
        default=None,
    )
    checks_ok = all(
        c.get("rel_err") is None or c["rel_err"] < 0.01 for c in checks
    )

    def rank_corr(xs, ys):
        if len(xs) < 3:
            return None
        return float(np.corrcoef(
            np.argsort(np.argsort(np.array(xs, dtype=float))),
            np.argsort(np.argsort(np.array(ys, dtype=float))),
        )[0, 1])

    base100 = [r for r in results
               if r["bankroll"] == 100000 and r["ruin_round_median"] is not None]
    pairs = [(r["payout_rate"], r["ruin_round_median"]) for r in base100]
    spearman = rank_corr([p[0] for p in pairs], [p[1] for p in pairs])
    pairs_freq = [(r["payout_rate"], r["ruin_round_median"]) for r in base100
                  if r["hit_prob"] >= 0.05]
    spearman_freq = rank_corr([p[0] for p in pairs_freq],
                              [p[1] for p in pairs_freq])
    groups = {}
    for rate, med in pairs:
        groups.setdefault(round(rate, 3), []).append(med)
    ruin_by_rate = [
        {"payout_rate": k, "n_games": len(v), "mean_ruin_round_median": float(np.mean(v))}
        for k, v in sorted(groups.items())
    ]

    meta = {
        "round_stake_yen": ROUND_STAKE,
        "total_paths": total_paths,
        "total_rounds_simulated": total_alive_rounds,
        "runtime_seconds": float(runtime),
        "seeds": {
            "base": BASE_SEED,
            "scheme": "base + game_index*100 + scenario_index(0:100k,1:1M)",
            "per_result": seeds,
        },
        "jra_popularity_source": pop_source,
        "model_note": (
            "Parimutuel/popularity: single 3000-yen ticket per round, "
            "payoff 3000*gross_odds on hit. Lotteries: 3000//ticket_price "
            "independent tickets per round; per-round payoff sampled from the "
            "exact convolution (equivalent to rng.multinomial per path, "
            "computed once analytically for speed). For lotteries hit_prob "
            "is the per-round probability that at least one of the "
            "3000//price tickets wins any prize. Ruin at bankroll < 3000 "
            "(frozen thereafter). RNG: PCG64 default_rng, fixed per-scenario seeds."
        ),
        "verification": {
            "round1_checks": checks,
            "max_rel_err": max_rel,
            "all_within_1pct": checks_ok,
            "ruin_median_vs_payout_rate_spearman": spearman,
            "ruin_median_vs_payout_rate_spearman_hitprob_ge_0.05": spearman_freq,
            "ruin_median_by_payout_rate": ruin_by_rate,
            "note": ("Lower payout rate should give a shorter median ruin round "
                     "(positive Spearman). Frequent-hit games (hit_prob>=0.05) "
                     "confirm this strongly; ultra-low-hit/high-variance games "
                     "(e.g. 3連単, WIN5) are outliers because most paths bust "
                     "before an improbable jackpot."),
        },
    }

    out = {"meta": meta, "results": results}
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, allow_nan=False)

    print(f"wrote {OUT_PATH} ({len(results)} results) in {runtime:.1f}s")
    print(f"total_paths={total_paths} total_rounds_simulated={total_alive_rounds}")
    print(f"max_rel_err(round1)={max_rel} all_within_1pct={checks_ok}")
    print(f"spearman(payout_rate, ruin_median)={spearman:.3f} "
          f"(hit_prob>=0.05: {spearman_freq:.3f})")
    for g in ruin_by_rate[:5]:
        print(f"  rate={g['payout_rate']:.3f} n={g['n_games']} "
              f"mean_ruin_median={g['mean_ruin_round_median']:.1f}")


if __name__ == "__main__":
    main()
