#!/usr/bin/env python3
"""Figures 3-4 of the X post (dataviz skill method; replaces the old 2-half figure).

  output/03_martingale_trap.png : martingale cliff (L1), EV by depth (L2), strategies after 100 rounds (L3)
  output/04_gacha_pity.png      : cost / pulls to get one featured unit, with vs without pity

Colour: L1 win probability p is an ordered magnitude -> single-hue blue sequential ramp + marker
shapes + legend (end labels would collide where the lines converge at 100%).  Bars whose
categories are named on the axis are one colour; pity vs no pity is fill vs hatch texture.
Inputs: data/sim_strategies.json, data/sim_gacha.json.
"""
from __future__ import annotations

import json

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter, NullLocator
from matplotlib.transforms import blended_transform_factory

from plot_common import (BLUE, INK, INK2, MUTED, ROOT, SEQ_BLUE, footer, header, new_fig, save,
                         setup, style)

setup()
ST = json.loads((ROOT / "data" / "sim_strategies.json").read_text(encoding="utf-8"))
GA = json.loads((ROOT / "data" / "sim_gacha.json").read_text(encoding="utf-8"))
UNIT = ST["meta"]["unit"]


def yen(v: float) -> str:
    return f"{'−' if v < 0 else ''}{abs(v):,.0f}円"


def man(v: float) -> str:
    return f"{v / 1e4:.1f}万円"


# =====================================================================  Figure 3
fig = new_fig()
header(fig, "マーチンゲール法（倍賭け）の罠：勝率95%の裏に潜む“一撃破産の崖”",
       "「負けたら倍賭け、勝ったら最初に戻す」を勝率40%・配当2倍（JRA単勝の払戻率80%相当）で検証／各100万人・最大1,000回")

# ---- L1: success probability vs loss on failure (log)
ax1 = fig.add_axes([0.075, 0.235, 0.43, 0.565])
style(ax1)
ax1.axvspan(95, 101.5, color="#f2f2f2", zorder=0)
ax1.text(98.2, 6e7, "勝率95%超", ha="center", va="center", fontsize=17, color=MUTED)
ps = sorted({round(r["p"], 4) for r in ST["martingale_tradeoff"]})
for p, col, mk, ls in zip(ps, SEQ_BLUE, ["o", "s", "^", "D"], ["-", "--", "-.", ":"]):
    rows = sorted([r for r in ST["martingale_tradeoff"] if round(r["p"], 4) == p], key=lambda r: r["k"])
    xs = [r["success_prob"] * 100 for r in rows]
    ys = [r["loss_on_fail_units"] * UNIT for r in rows]
    ax1.plot(xs, ys, color=col, lw=2.6, ls=ls, marker=mk, ms=8, mec="#ffffff", mew=1.0, zorder=3,
             label=f"p = {p:g}" + ("（JRA単勝相当）" if abs(p - 0.4) < 1e-9 else ""))
c6 = next(c for c in ST["martingale_cliff"] if c["k"] == 6)
ax1.plot(c6["success_prob_theory"] * 100, c6["loss_on_fail_yen"], "o", ms=22, mfc="none", mec=INK, mew=2.2, zorder=4)
ax1.annotate(f"6段まで倍賭け（資金{c6['loss_on_fail_yen'] / 1e4:.1f}万円）\n"
             f"勝率 {c6['success_prob_theory'] * 100:.1f}% → 外れると {yen(-c6['loss_on_fail_yen'])}\n"
             f"1セッションの期待値 {yen(c6['ev_theory_yen'])}",
             (c6["success_prob_theory"] * 100, c6["loss_on_fail_yen"]), xytext=(0.03, 0.95),
             textcoords="axes fraction", ha="left", va="top", fontsize=18, color=INK, linespacing=1.4,
             bbox=dict(boxstyle="round,pad=0.5", fc="#ffffff", ec="#cccccc"),
             arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.4, shrinkB=14))
ax1.set_xlim(38.5, 101.5)
ax1.set_yscale("log")
ax1.set_ylim(80, 2e8)
LBL = {1e2: "100", 1e3: "1千", 1e4: "1万", 1e5: "10万", 1e6: "100万", 1e7: "1千万", 1e8: "1億"}
ax1.yaxis.set_major_locator(FixedLocator(list(LBL)))
ax1.yaxis.set_minor_locator(NullLocator())
ax1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: LBL.get(round(v), "")))
ax1.set_xlabel("1セッションの成功確率（%）", labelpad=8)
ax1.set_ylabel("失敗したときの損失（円・対数）", labelpad=10)
ax1.set_title("成功率を上げるほど、失敗時の損失が爆発する", loc="left", pad=14)
ax1.legend(title="1回の勝率 p", loc="lower right", ncol=2, frameon=True, framealpha=1, edgecolor="#dddddd",
           fontsize=16, title_fontsize=16)

# ---- L2: EV per session by depth k
ax2 = fig.add_axes([0.60, 0.60, 0.37, 0.20])
style(ax2, grid_axis="y")
cl = sorted(ST["martingale_cliff"], key=lambda c: c["k"])
ks = [c["k"] for c in cl]
ax2.bar(ks, [c["ev_sim_yen"] for c in cl], width=0.66, color=BLUE, zorder=2, label="シミュレーション（各100万回）")
ax2.plot(ks, [c["ev_theory_yen"] for c in cl], "o", ms=7, color=INK, zorder=3, label="理論値 1000×(1−1.2^k) 円")
ax2.axhline(0, color="#9e9e9e", lw=1)
ax2.set_xticks(range(2, 13, 2))
ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: yen(v) if v else "0"))
ax2.set_xlabel("倍賭けの段数 k", labelpad=6)
ax2.set_title("段数を増やすほど期待値は悪化（1セッション）", loc="left", pad=14)
ax2.legend(loc="lower left", frameon=True, framealpha=1, facecolor="#ffffff", edgecolor="none", fontsize=16)

# ---- L3: strategies after 100 rounds (bars = share in profit, text columns = mean / ruin)
ax3 = fig.add_axes([0.67, 0.235, 0.13, 0.215])
style(ax3, grid_axis=None)  # value labels sit where gridlines would cross them
ORDER = ["flat", "martingale", "cocomo", "parlay", "kelly", "proportional5"]
NAME = {"flat": "定額", "martingale": "マーチンゲール", "cocomo": "ココモ", "parlay": "パーレー",
        "kelly": "ケリー", "proportional5": "比例5%"}
S = {s["id"]: s for s in ST["strategies"]}
yy = np.arange(len(ORDER))[::-1]
bt = blended_transform_factory(fig.transFigure, ax3.transData)
for y, sid in zip(yy, ORDER):
    s = S[sid]
    i = s["checkpoints"].index(100)
    plus = s["cp_p_profit_positive"][i] * 100
    ax3.barh(y, plus, height=0.62, color=BLUE, zorder=2)
    ax3.text(plus + 0.6, y, f"{plus:.1f}%" if sid != "kelly" else "0%（賭けない）", va="center",
             fontsize=16, color=INK)
    mean = s["cp_mean_profit"][i]
    ruin = s.get("cp_p_ruin", [0] * len(s["checkpoints"]))[i] * 100
    fig.text(0.885, y, yen(mean) if sid != "kelly" else "0円", ha="right", va="center", fontsize=16,
             color=INK, transform=bt)
    fig.text(0.965, y, f"{ruin:.1f}%", ha="right", va="center", fontsize=16, color=INK, transform=bt)
ax3.set_yticks(yy, [NAME[s] for s in ORDER], fontsize=16)
ax3.set_ylim(-0.6, len(ORDER) - 0.4)
ax3.set_xlim(0, 28)
ax3.set_xticks([0, 10, 20], ["0%", "10%", "20%"])
ax3.set_title("100回後の戦略別成績", loc="left", pad=40)
fig.text(0.67, 0.462, "プラスの人の割合", ha="left", va="bottom", fontsize=16, weight="bold", color=INK)
fig.text(0.885, 0.462, "平均収支", ha="right", va="bottom", fontsize=16, weight="bold", color=INK)
fig.text(0.965, 0.462, "破産率", ha="right", va="bottom", fontsize=16, weight="bold", color=INK)
fig.text(0.035, 0.150, "Lean 4 で証明済み：どんな賭け方でも 期待収支 ＝ −控除率 × 期待賭け金（expProfit_eq）、"
         "\n倍賭けの期待値 ＝ 1−(2(1−p))^k 単位（martingaleEV_eq）、期待値マイナスならケリー基準の最適賭け金は0",
         ha="left", va="top", fontsize=16, color=INK2, linespacing=1.5)
footer(fig, ["試行: 戦略 各100万人×最大1,000回（10万円スタート・1単位1,000円）、倍賭けの段数別 各100万セッション",
             "どの戦略も 平均収支 ÷ 総賭け額 ≒ −20%（シミュレーション値 −19.99%〜−20.04%）／ケリーは賭けないので0"], y0=0.068)
save(fig, "03_martingale_trap.png")

# =====================================================================  Figure 4
fig = new_fig()
header(fig, "主要ソシャゲ：お目当て1体を確保するまでの課金額と“95%ライン”",
       "公式の提供割合・天井・価格だけを使い、各タイトル100万回シミュレーション。棒の右端＝95%の人がここまでに確保できるライン")
SHORT = {"monster_strike": "モンスト", "puzzle_and_dragons": "パズドラ", "genshin": "原神", "starrail": "スターレイル",
         "zenless": "ゼンレス", "nikke": "NIKKE"}


def scen(t, pity):
    return next(s for s in t["scenarios"] if s["copies"] == 1 and s["pity"] == pity)


def has_pity(t) -> bool:
    return any(t.get(k) for k in ("hard_pity", "exchange_pulls", "target_pity"))


def panel(rect, key, fmt, ticks, tick_fmt, title, xlabel, titles):
    ax = fig.add_axes(rect)
    style(ax, grid_axis="x")
    rows = []  # (y, title, pity, scenario)
    y = 0.0
    for t in titles:
        kinds = ["with", "without"] if has_pity(t) else ["without"]
        for kd in kinds:
            rows.append((y, t, kd, scen(t, kd)))
            y -= 0.62
        y -= 0.55
    tr = blended_transform_factory(fig.transFigure, ax.transData)
    xt = rect[0] + rect[2] + 0.012
    for yv, t, kd, s in rows:
        hatch = kd == "without"
        ax.barh(yv, s[f"p95_{key}"], height=0.5, color="#ffffff" if hatch else BLUE, edgecolor=BLUE,
                hatch="///" if hatch else None, lw=1.4, zorder=2)
        ax.plot(s[f"mean_{key}"], yv, "o", ms=9, color=INK, mec="#ffffff", mew=1.4, zorder=3)
        tag = ("天井なし※" if not has_pity(t) else "天井なし") if hatch else "天井あり"
        fig.text(xt, yv, tag, ha="left", va="center", fontsize=16, color=MUTED, transform=tr)
        fig.text(xt + 0.125, yv, fmt(s[f"mean_{key}"]), ha="right", va="center", fontsize=17, color=INK, transform=tr)
        fig.text(xt + 0.205, yv, fmt(s[f"p95_{key}"]), ha="right", va="center", fontsize=17, color=INK, transform=tr)
    fig.text(xt + 0.125, rect[1] + rect[3] + 0.008, "平均", ha="right", va="bottom", fontsize=16, weight="bold", color=INK)
    fig.text(xt + 0.205, rect[1] + rect[3] + 0.008, "95%ライン", ha="right", va="bottom", fontsize=16, weight="bold", color=INK)
    centers = {}
    for yv, t, _, _ in rows:
        centers.setdefault(t["id"], []).append(yv)
    ax.set_yticks([np.mean(v) for v in centers.values()], [SHORT.get(k, k) for k in centers], fontsize=18)
    ax.set_ylim(min(r[0] for r in rows) - 0.5, 0.5)
    mx = max(r[3][f"p95_{key}"] for r in rows)
    ax.set_xlim(0, mx * 1.05)
    assert all(r[3][f"p95_{key}"] <= mx * 1.05 for r in rows)
    ax.set_xticks(ticks, [tick_fmt(v) for v in ticks])
    ax.set_xlabel(xlabel, labelpad=6)
    ax.set_title(title, loc="left", pad=40)
    return ax


yen_titles = sorted([t for t in GA["titles"] if scen(t, "without").get("mean_yen")],
                    key=lambda t: -scen(t, "with")["mean_yen"])
all_titles = sorted(GA["titles"], key=lambda t: -scen(t, "with")["mean_pulls"])
panel([0.10, 0.25, 0.155, 0.48], "yen", man, [0, 100000, 200000, 300000],
      lambda v: "0" if v == 0 else f"{v / 1e4:.0f}万円", "1体確保までの課金額", "課金額（1回の価格まで公式で確認できた4タイトル）",
      yen_titles)
panel([0.60, 0.25, 0.15, 0.48], "pulls", lambda v: f"{v:,.0f}回", [0, 250, 500, 750, 1000],
      lambda v: f"{v:,.0f}", "1体確保までのガチャ回数", "回数（6タイトル。原神・NIKKEは価格未確認で回数のみ）", all_titles)
fig.legend(handles=[Patch(fc=BLUE, ec=BLUE, label="天井あり（塗り）"),
                    Patch(fc="#ffffff", ec=BLUE, hatch="///", label="天井なし（ハッチ）"),
                    Line2D([], [], marker="o", ls="", ms=9, color=INK, mec="#ffffff", label="平均")],
           loc="upper left", bbox_to_anchor=(0.035, 0.865), ncol=3, frameon=False, fontsize=17,
           handlelength=2.2, columnspacing=1.8)
fig.text(0.035, 0.150, "Lean 4 で証明済み：天井ありの期待回数 (1−(1−p)^N)/p は天井なしの 1/p より常に少ない（gachaExpected_eq）"
         "\n天井＋すり抜け後の確定も、天井なしの期待回数以下（pityGuarantee_le_noPity）", linespacing=1.5,
         ha="left", va="top", fontsize=16, color=INK2)
footer(fig, ["出典: 各ゲーム公式のガチャ提供割合・天井仕様・ストア価格（取得 2026-12-10, sources_list.md）。公式資料で確認できない項目は推測せず除外",
             "モデル: お目当て1体（限定・ピックアップ）を確保するまで。天井なし＝毎回同じ確率の独立試行。※モンスト・パズドラは天井の仕様なし。ソフト天井など非公開の仕組みは含まない"], y0=0.068)
save(fig, "04_gacha_pity.png")
