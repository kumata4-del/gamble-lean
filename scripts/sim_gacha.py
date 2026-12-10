#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Worker-Sim-C: 主要ソシャゲ ガチャ 100万回シミュレーション.

data/model_params.json の gacha 配列のうち usable == true の全タイトルを対象に,
各タイトルについて copies x pity のシナリオを 1,000,000 試行でモンテカルロし,
data/sim_gacha.json を出力する.

モデルは model_params の新フィールドに合わせて優先順位で適用する:
  1. target_pity       : 各コピー = min(Geom(target_rate), target_pity) (独立, 持ち越しなし)
  2. hard_pity         : 最高レア間隔をハザード列から作った pmf でサンプル (ソフト天井対応)
  3. exchange_pulls    : スパーク (自然排出 + 累計交換)
  4. なし              : 負の二項分布

乱数は np.random.default_rng(seed) (PCG64)。タイトル・シナリオごとに独立シードを固定し再現可能。
"""

import hashlib
import json
import os
import time

import numpy as np

TRIALS = 1_000_000          # シナリオあたり試行回数
BASE_SEED = 20240601        # 再現性のためのベースシード
INPUT_PATH = os.path.join("data", "model_params.json")
OUTPUT_PATH = os.path.join("data", "sim_gacha.json")


# ----------------------------------------------------------------------------
# ユーティリティ
# ----------------------------------------------------------------------------
def _seed_for(title_id: str, scenario_key: str) -> int:
    """タイトルIDとシナリオキーから決定的な 32bit シードを作る."""
    h = hashlib.sha256(f"{title_id}|{scenario_key}".encode("utf-8")).hexdigest()
    return (BASE_SEED + int(h[:8], 16)) % (2**32)


def _finite_or_none(x):
    """NaN/Inf を None に置換."""
    if x is None:
        return None
    xf = float(x)
    if not np.isfinite(xf):
        return None
    return xf


def _effective_target_rate(entry):
    """独立試行(天井なし)に使う1回あたり対象確率を決める."""
    tr = entry.get("target_rate")
    if tr is not None:
        return float(tr)
    top = entry.get("top_rate")
    pickup = entry.get("pickup_share")
    if top is None:
        return None
    if pickup is None:
        return float(top)
    return float(top) * float(pickup)


def _classify_model(entry) -> str:
    """優先順位どおりにモデル種別を決める."""
    if entry.get("target_pity") is not None:
        return "target_pity"
    if entry.get("hard_pity") is not None:
        return "top_pity"
    if entry.get("exchange_pulls") is not None:
        return "exchange"
    return "none"


def _guarantee_active(entry) -> bool:
    """すり抜け後確定が実効的に働くか."""
    if not bool(entry.get("guarantee_after_lost", False)):
        return False
    top = entry.get("top_rate")
    pickup = entry.get("pickup_share")
    return (top is not None) and (pickup is not None) and (float(pickup) < 1.0)


# ----------------------------------------------------------------------------
# 最高レア間隔の pmf (ハザード列から構築, ソフト天井対応)
# ----------------------------------------------------------------------------
def _top_gap_pmf(top_rate, hard_pity, soft_pity_start, soft_pity_step):
    """
    k=1..hard_pity のハザード h(k) から pmf(k) = h(k)*prod_{j<k}(1-h(j)) を作る.

    h(k) = top_rate
    ただし soft_pity_start と soft_pity_step が両方数値なら k>=soft_pity_start で
    h(k) = min(1, top_rate + soft_pity_step*(k - soft_pity_start + 1)),
    さらに k = hard_pity で h = 1.
    """
    K = int(hard_pity)
    k = np.arange(1, K + 1, dtype=np.int64)
    h = np.full(K, float(top_rate), dtype=np.float64)

    if soft_pity_start is not None and soft_pity_step is not None:
        s = int(soft_pity_start)
        step = float(soft_pity_step)
        mask = k >= s
        h[mask] = np.minimum(1.0, top_rate + step * (k[mask] - s + 1).astype(np.float64))

    h[-1] = 1.0  # k = hard_pity で確定

    # pmf(k) = h(k) * prod_{j<k}(1-h(j))
    prefix = np.empty(K, dtype=np.float64)
    prefix[0] = 1.0
    if K > 1:
        prefix[1:] = np.cumprod(1.0 - h[:-1])
    pmf = h * prefix
    total = pmf.sum()
    if total <= 0 or not np.isfinite(total):
        pmf = np.zeros(K, dtype=np.float64)
        pmf[-1] = 1.0
    else:
        pmf = pmf / total
    return k, pmf


# ----------------------------------------------------------------------------
# 天井なし: 負の二項分布で直接サンプル
# ----------------------------------------------------------------------------
def simulate_no_pity(n, copies, target_rate, seed):
    """1回ごと確率 target_rate の独立試行で copies 体確保するまでの試行数."""
    rng = np.random.default_rng(seed)
    failures = rng.negative_binomial(copies, target_rate, size=n)
    return failures.astype(np.int64) + copies


# ----------------------------------------------------------------------------
# target_pity: 各コピー = min(Geom(target_rate), target_pity) (独立)
# ----------------------------------------------------------------------------
def simulate_target_pity(n, copies, target_rate, target_pity, seed):
    """各コピー独立に min(幾何分布, target_pity) を引き, 合計回数を返す."""
    rng = np.random.default_rng(seed)
    T = int(target_pity)
    total = np.zeros(n, dtype=np.int64)
    for _ in range(int(copies)):
        g = rng.geometric(target_rate, size=n).astype(np.int64)
        np.minimum(g, T, out=g)
        total += g
    return total


# ----------------------------------------------------------------------------
# top_pity: 最高レア間隔の pmf でサンプル (ソフト天井対応)
# ----------------------------------------------------------------------------
def simulate_top_pity(n, copies, top_rate, target_rate, pickup_share,
                      hard_pity, soft_pity_start, soft_pity_step,
                      guarantee_after_lost, seed):
    """
    最高レア排出をイベントとして進め, copies 体目の入手時刻を返す.
    hard_pity が無い場合は幾何分布 (打ち切りなし).
    """
    rng = np.random.default_rng(seed)

    if top_rate is not None:
        eff_top = float(top_rate)
        eff_pick = 1.0 if pickup_share is None else float(pickup_share)
    else:
        eff_top = float(target_rate)
        eff_pick = 1.0

    guarantee = bool(guarantee_after_lost) and (eff_pick < 1.0)

    if hard_pity is not None:
        k_arr, pmf = _top_gap_pmf(eff_top, hard_pity,
                                  soft_pity_start, soft_pity_step)
    else:
        k_arr = pmf = None

    cur = np.zeros(n, dtype=np.int64)
    got = np.zeros(n, dtype=np.int32)
    pending = np.zeros(n, dtype=bool)
    result = np.empty(n, dtype=np.int64)

    alive = np.arange(n, dtype=np.int64)
    max_steps = 4_000_000
    steps = 0

    while alive.size > 0:
        steps += 1
        if steps > max_steps:
            raise RuntimeError("simulate_top_pity: exceeded max_steps")

        m = alive.size
        if pmf is not None:
            gap = rng.choice(k_arr, size=m, p=pmf).astype(np.int64)
        else:
            gap = rng.geometric(eff_top, size=m).astype(np.int64)
        cur[alive] += gap

        pend = pending[alive]
        is_target = pend.copy()
        need_rand = ~pend
        if np.any(need_rand):
            rnd = rng.random(m)
            is_target |= need_rand & (rnd < eff_pick)

        pending[alive] = (~is_target) & guarantee
        got[alive] += is_target.astype(np.int32)

        finish = got[alive] >= copies
        if np.any(finish):
            fin_idx = alive[finish]
            result[fin_idx] = cur[fin_idx]
            alive = alive[~finish]

    return result


# ----------------------------------------------------------------------------
# exchange: スパーク (自然排出 + 累計交換)
# ----------------------------------------------------------------------------
def simulate_exchange(n, copies, top_rate, target_rate, pickup_share,
                      guarantee_after_lost, exchange_pulls, seed):
    """
    自然排出をイベントとして進め, 累計交換 (スパーク) も考慮する.
    j 体を自然排出したときの入手時刻 = max(T_j, (copies-j)*X) の min over j.
    """
    X = int(exchange_pulls)
    if top_rate is not None:
        eff_top = float(top_rate)
        eff_pick = 1.0 if pickup_share is None else float(pickup_share)
    elif target_rate is not None:
        eff_top = float(target_rate)
        eff_pick = 1.0
    else:
        # 自然排出率が不明 (交換のみ) -> 全交換
        return np.full(n, int(copies) * X, dtype=np.int64)

    rng = np.random.default_rng(seed)
    guarantee = bool(guarantee_after_lost) and (eff_pick < 1.0)

    cur = np.zeros(n, dtype=np.int64)
    got = np.zeros(n, dtype=np.int32)
    pending = np.zeros(n, dtype=bool)
    result = np.empty(n, dtype=np.int64)

    best = np.full(n, int(copies) * X, dtype=np.int64)  # 全交換 (j=0)
    alive = np.arange(n, dtype=np.int64)
    max_steps = 4_000_000
    steps = 0

    while alive.size > 0:
        steps += 1
        if steps > max_steps:
            raise RuntimeError("simulate_exchange: exceeded max_steps")

        m = alive.size
        gap = rng.geometric(eff_top, size=m).astype(np.int64)
        cur[alive] += gap

        pend = pending[alive]
        is_target = pend.copy()
        need_rand = ~pend
        if np.any(need_rand):
            rnd = rng.random(m)
            is_target |= need_rand & (rnd < eff_pick)

        pending[alive] = (~is_target) & guarantee
        got[alive] += is_target.astype(np.int32)

        jt_mask = is_target
        if np.any(jt_mask):
            idx = alive[jt_mask]
            cand = np.maximum(cur[idx], (copies - got[idx]).astype(np.int64) * X)
            best[idx] = np.minimum(best[idx], cand)

        finish_natural = got[alive] >= copies
        finish_spark = cur[alive] > best[alive]
        finish = finish_natural | finish_spark
        if np.any(finish):
            fin_idx = alive[finish]
            result[fin_idx] = best[fin_idx]
            alive = alive[~finish]

    return result


# ----------------------------------------------------------------------------
# 理論平均 (analytic_mean_pulls)
# ----------------------------------------------------------------------------
def analytic_mean(copies, pity, model_type, top_rate, target_rate, pickup_share,
                  hard_pity, soft_pity_start, soft_pity_step,
                  guarantee_after_lost, exchange_pulls, target_pity):
    eff_target = target_rate
    if eff_target is None and top_rate is not None:
        eff_target = float(top_rate) * (1.0 if pickup_share is None else float(pickup_share))

    if pity == "without":
        if eff_target is None:
            return None
        return copies / float(eff_target)

    # pity == "with"
    if model_type == "none":
        if eff_target is None:
            return None
        return copies / float(eff_target)

    if model_type == "target_pity":
        if target_rate is None or target_pity is None:
            return None
        r = float(target_rate)
        T = int(target_pity)
        E = (1.0 - (1.0 - r) ** T) / r
        return copies * E

    if model_type == "top_pity":
        if copies != 1:
            return None
        eff_top = float(top_rate) if top_rate is not None else (
            None if target_rate is None else float(target_rate))
        if eff_top is None:
            return None
        pick = 1.0 if (top_rate is None or pickup_share is None) else float(pickup_share)
        if hard_pity is not None:
            k, pmf = _top_gap_pmf(eff_top, hard_pity, soft_pity_start, soft_pity_step)
            E = float(np.sum(k * pmf))
        else:
            E = 1.0 / eff_top
        if bool(guarantee_after_lost) and pick < 1.0:
            return (2.0 - pick) * E
        return E

    if model_type == "exchange":
        if copies != 1:
            return None
        X = int(exchange_pulls)
        if eff_target is None or eff_target <= 0.0:
            return float(X)
        r = float(eff_target)
        return (1.0 - (1.0 - r) ** X) / r

    return None


# ----------------------------------------------------------------------------
# 統計
# ----------------------------------------------------------------------------
def _stats(pulls, yen_per_pull):
    p = np.asarray(pulls, dtype=np.int64)
    mean_p = float(np.mean(p))
    med_p = float(np.percentile(p, 50))
    p95_p = float(np.percentile(p, 95))
    p99_p = float(np.percentile(p, 99))
    max_p = int(np.max(p))

    if yen_per_pull is None:
        return {
            "mean_pulls": mean_p, "median_pulls": med_p,
            "p95_pulls": p95_p, "p99_pulls": p99_p, "max_pulls": max_p,
            "mean_yen": None, "median_yen": None,
            "p95_yen": None, "p99_yen": None,
        }
    y = float(yen_per_pull)
    return {
        "mean_pulls": mean_p, "median_pulls": med_p,
        "p95_pulls": p95_p, "p99_pulls": p99_p, "max_pulls": max_p,
        "mean_yen": mean_p * y, "median_yen": med_p * y,
        "p95_yen": p95_p * y, "p99_yen": p99_p * y,
    }


# ----------------------------------------------------------------------------
# メイン
# ----------------------------------------------------------------------------
def main():
    t0 = time.time()

    with open(INPUT_PATH, "r", encoding="utf-8") as f:
        params = json.load(f)

    gacha = [e for e in params.get("gacha", []) if e.get("usable") is True]

    titles_out = []
    total_trials = 0
    checks = []  # dict rows for meta.check

    for entry in gacha:
        title_id = entry["id"]
        title = entry.get("title", title_id)
        top_rate = entry.get("top_rate")
        target_rate = entry.get("target_rate")
        pickup_share = entry.get("pickup_share")
        hard_pity = entry.get("hard_pity")
        target_pity = entry.get("target_pity")
        soft_pity_start = entry.get("soft_pity_start")
        soft_pity_step = entry.get("soft_pity_step")
        guarantee = bool(entry.get("guarantee_after_lost", False))
        exchange_pulls = entry.get("exchange_pulls")
        yen_per_pull = entry.get("yen_per_pull")
        copies_for_max = entry.get("copies_for_max")

        model_type = _classify_model(entry)
        guarantee_active = _guarantee_active(entry)
        degeneration = (model_type == "none") and (not guarantee_active)

        eff_target = _effective_target_rate(entry)

        copies_list = [1]
        if copies_for_max is not None and int(copies_for_max) != 1:
            copies_list.append(int(copies_for_max))

        scenarios_out = []

        for copies in copies_list:
            seed_without = _seed_for(title_id, f"c{copies}_without")
            for pity in ("with", "without"):
                # 天井機構が一切ないタイトルでは with と without は同一分布.
                # 乱数ストリームも共有して完全一致させ, p99 比較のノイズを排除する.
                if pity == "without" or degeneration:
                    seed = seed_without
                else:
                    seed = _seed_for(title_id, f"c{copies}_with")

                if pity == "without" or degeneration:
                    if eff_target is None:
                        raise ValueError(f"{title_id}: effective target_rate missing")
                    pulls = simulate_no_pity(TRIALS, copies, eff_target, seed)
                elif model_type == "target_pity":
                    pulls = simulate_target_pity(
                        TRIALS, copies, eff_target, target_pity, seed)
                elif model_type == "top_pity":
                    pulls = simulate_top_pity(
                        TRIALS, copies,
                        top_rate=top_rate,
                        target_rate=eff_target,
                        pickup_share=pickup_share,
                        hard_pity=hard_pity,
                        soft_pity_start=soft_pity_start,
                        soft_pity_step=soft_pity_step,
                        guarantee_after_lost=guarantee,
                        seed=seed,
                    )
                elif model_type == "exchange":
                    pulls = simulate_exchange(
                        TRIALS, copies,
                        top_rate=top_rate,
                        target_rate=eff_target,
                        pickup_share=pickup_share,
                        guarantee_after_lost=guarantee,
                        exchange_pulls=exchange_pulls,
                        seed=seed,
                    )
                else:  # model_type == "none" but guarantee_active
                    pulls = simulate_top_pity(
                        TRIALS, copies,
                        top_rate=top_rate,
                        target_rate=eff_target,
                        pickup_share=pickup_share,
                        hard_pity=None,
                        soft_pity_start=None,
                        soft_pity_step=None,
                        guarantee_after_lost=guarantee,
                        seed=seed,
                    )

                st = _stats(pulls, yen_per_pull)
                am = analytic_mean(
                    copies, pity, model_type, top_rate, target_rate, pickup_share,
                    hard_pity, soft_pity_start, soft_pity_step,
                    guarantee, exchange_pulls, target_pity,
                )
                total_trials += TRIALS

                if am is not None:
                    rel = abs(st["mean_pulls"] - am) / am
                    checks.append({
                        "title": title_id,
                        "copies": copies,
                        "pity": pity,
                        "analytic_mean_pulls": am,
                        "mean_pulls": st["mean_pulls"],
                        "rel_error": rel,
                    })

                scen = {"copies": copies, "pity": pity}
                scen.update(st)
                scen["analytic_mean_pulls"] = am
                scenarios_out.append(scen)

                print(f"[{title_id}] model={model_type} copies={copies} pity={pity} "
                      f"mean={st['mean_pulls']:.2f} "
                      f"p99={st['p99_pulls']:.0f} "
                      f"analytic={am}")

        # 天井ありの p99 が天井なしの p99 以下か (同一 copies で比較)
        p99_map = {(s["copies"], s["pity"]): s["p99_pulls"] for s in scenarios_out}
        for copies in copies_list:
            if (copies, "with") in p99_map and (copies, "without") in p99_map:
                if p99_map[(copies, "with")] > p99_map[(copies, "without")] + 1e-9:
                    print(f"WARNING: p99(with) > p99(without) for "
                          f"{title_id} copies={copies}")

        titles_out.append({
            "id": title_id,
            "title": title,
            "yen_per_pull": yen_per_pull,
            "target_rate": target_rate,
            "hard_pity": hard_pity,
            "exchange_pulls": exchange_pulls,
            "copies_for_max": copies_for_max,
            "target_pity": target_pity,
            "soft_pity_start": soft_pity_start,
            "soft_pity_step": soft_pity_step,
            "model_type": model_type,
            "scenarios": scenarios_out,
        })

    runtime = time.time() - t0

    # ---- 検算 ----
    max_rel = 0.0
    for row in checks:
        max_rel = max(max_rel, row["rel_error"])
    all_within = all(row["rel_error"] < 0.01 for row in checks) if checks else True

    p99_bad = 0
    for t in titles_out:
        p99_map = {(s["copies"], s["pity"]): s["p99_pulls"] for s in t["scenarios"]}
        for copies in sorted({s["copies"] for s in t["scenarios"]}):
            if (copies, "with") in p99_map and (copies, "without") in p99_map:
                if p99_map[(copies, "with")] > p99_map[(copies, "without")] + 1e-9:
                    p99_bad += 1

    out = {
        "meta": {
            "trials_per_scenario": TRIALS,
            "total_trials": total_trials,
            "runtime_seconds": round(runtime, 3),
            "check": {
                "analytic_scenarios": len(checks),
                "max_rel_error": max_rel,
                "all_within_1pct": bool(all_within),
                "p99_with_le_without_violations": p99_bad,
                "scenarios": [
                    {
                        "title": r["title"],
                        "copies": r["copies"],
                        "pity": r["pity"],
                        "analytic_mean_pulls": round(r["analytic_mean_pulls"], 6),
                        "mean_pulls": round(r["mean_pulls"], 6),
                        "rel_error": r["rel_error"],
                    }
                    for r in checks
                ],
            },
        },
        "titles": titles_out,
    }

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    # ---- 検算サマリ ----
    print("\n=== validation (analytic vs simulated mean_pulls) ===")
    for r in checks:
        flag = "OK" if r["rel_error"] < 0.01 else "NG"
        print(f"{flag} {r['title']:16s} c={r['copies']} {r['pity']:7s} "
              f"analytic={r['analytic_mean_pulls']:.4f} sim={r['mean_pulls']:.4f} "
              f"rel={r['rel_error']*100:.4f}%")
    print(f"\nmax relative error over scenarios with analytic = {max_rel*100:.5f}%")
    print(f"p99(with) <= p99(without) violations: {p99_bad}")

    print(f"\nwrote {OUTPUT_PATH}  total_trials={total_trials}  "
          f"runtime={runtime:.2f}s")
    print(f"DONE sim_c_fix")


if __name__ == "__main__":
    main()
