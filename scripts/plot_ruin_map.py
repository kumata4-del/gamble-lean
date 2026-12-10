#!/usr/bin/env python3
"""Figures 1-2 of the X post (dataviz skill method; replaces the old 3-panel map).

  output/01_ruin_speed_map.png      : speed of ruin x share still in profit (36 games)
  output/02_survival_and_payout.png : share in profit over time (4 series) + payout rate / half-life

Inputs: data/sim_survival.json (bankroll=100000), data/model_params.json.
"""
from __future__ import annotations

import json
import math
from matplotlib.transforms import blended_transform_factory

import numpy as np
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

from plot_common import (BLUE, GREEN, GROUP_COLOR, INK, INK2, MUTED, ORANGE, REF_GRAY, ROOT,
                         fmt_pct, footer, group_of, header, new_fig, save, setup, style)

setup()
SIM = json.loads((ROOT / "data" / "sim_survival.json").read_text(encoding="utf-8"))
PAR = json.loads((ROOT / "data" / "model_params.json").read_text(encoding="utf-8"))
RES = {r["id"]: r for r in SIM["results"] if r["bankroll"] == 100000}
N_PATH = next(iter(RES.values()))["paths"]
RATE = {r["id"]: r for r in PAR["payout_rates"]}

SHORT = {"boatrace": "ボート", "autorace": "オート", "keirin": "競輪"}


def short_name(gid: str) -> str:
    n = RES[gid]["name"] if gid in RES else RATE[gid]["name"]
    for k, v in (("ボートレース", "ボート"), ("オートレース", "オート"), ("ストレート", ""),
                 ("（2025実績）", "")):
        n = n.replace(k, v)
    return n.strip()


def people(frac: float) -> str:
    return f"100万人中{round(frac * N_PATH):,}人" if N_PATH == 1_000_000 else f"{frac:.6f}"


SOURCE = ["出典: JRA・宝くじ公式（当せん金付証票）・SMBC宝くじ・BOAT RACE・KEIRIN.JP・オートレース・スポーツくじ公式（取得 2026-12-10, sources_list.md）",
          "モデル: 公営競技は全組合せから1点を無作為に買う（平均配当で当たる）／JRA人気別は2025年実績（公開統計）／宝くじは公式の当せん金・本数表"]

# =====================================================================  Figure 1
fig = new_fig()
header(fig, "10万円が溶けるスピード × 500回後もプラスで終われる人の割合",
       f"日本の主要ギャンブル・宝くじ {len(RES)}種／10万円スタート・1回3,000円を最大500回（累計150万円）／"
       f"各{N_PATH // 10000:,}万人のモンテカルロ（計{len(RES) * N_PATH // 10000:,}万人）")
ax = fig.add_axes([0.095, 0.19, 0.645, 0.65])
style(ax)
ZERO_Y = 0.00005  # where an exact 0 is drawn (below the 1-person resolution 0.0001%)
MARK = {"JRA": "o", "JRA人気別": "p", "ボート": "s", "競輪": "^", "オート": "D", "宝くじ": "*"}


def kind(gid: str) -> str:
    if gid.startswith("jra_pop"):
        return "JRA人気別"
    if gid.startswith("jra"):
        return "JRA"
    return {"boatrace": "ボート", "keirin": "競輪", "autorace": "オート"}.get(gid.split("_")[0], "宝くじ")


pts = {}
for gid, r in RES.items():
    pts[gid] = [float(r["ruin_round_median"]), max(r["final_plus_frac"] * 100, 0.0)]
# x=33 cluster: spread overlapping marks sideways (true x is 33 for all of them)
cl = sorted([g for g in pts if pts[g][0] == 33], key=lambda g: pts[g][1])
offs = [0.0, -1.7, 1.7, -3.4, 3.4]
prev, k = None, 0
for g in cl:
    y = max(pts[g][1], ZERO_Y)
    k = k + 1 if prev is not None and abs(math.log10(y) - math.log10(prev)) < 0.12 else 0
    pts[g][0] += offs[k % len(offs)]
    prev = y
for gid, (x, y) in pts.items():
    kd = kind(gid)
    ax.plot(x, y if y > 0 else ZERO_Y, MARK[kd], ms=19 if kd == "宝くじ" else 14,
            color=GROUP_COLOR[group_of(gid)], mec="#ffffff", mew=1.6, zorder=3)
ax.axvline(33, color="#c8c8c8", lw=1.2, zorder=1)
ax.set_xlim(0, 150)
ax.set_xticks(range(0, 151, 30))
ax.set_yscale("log")
ax.set_ylim(0.00003, 40)
ax.yaxis.set_major_locator(FixedLocator([ZERO_Y, 1e-4, 1e-3, 1e-2, 0.1, 1, 10]))
ax.yaxis.set_minor_locator(NullLocator())
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "0%" if v == ZERO_Y else f"{v:g}%"))
ax.set_xlabel("10万円が尽きるまでの回数（中央値）", labelpad=10)
ax.set_ylabel("500回後もプラス収支の人の割合（%・対数）", labelpad=12)

# selective direct labels: the extremes and the games the post talks about (all 36 values: data/sim_survival.json)
LAB = [  # id, text-offset (pt), ha
    ("boatrace_sanren_tan", (-30, -6), "right"),
    ("jra_sanrentan", (-30, 0), "right"),
    ("jra_win5", (30, 0), "left"),
    ("jra_tansho", (14, 30), "left"),
    ("jra_fukusho", (-24, -26), "right"),
    ("nenmatsu_jumbo_2026", (30, -4), "left"),
    ("jra_pop1", (-26, 0), "right"),
    ("boatrace_fukusho", (-26, 0), "right"),
]
for gid, off, ha in LAB:
    x, y = pts[gid]
    fr = RES[gid]["final_plus_frac"]
    nm = short_name(gid)
    if gid == "jra_pop1":
        nm = "JRA 1番人気の単勝だけ（2025実績）"
    txt = f"{nm}  {fmt_pct(fr * 100) if fr > 0 else '0%'}"
    if fr * N_PATH < 1000:
        txt += f"\n（{people(fr)}）"
    ax.annotate(txt, (x, y if y > 0 else ZERO_Y), xytext=off, textcoords="offset points",
                ha=ha, va="center", fontsize=18, color=INK, linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1.1, shrinkA=2, shrinkB=9))
ax.text(1.5, 22, "x=33回の縦の列：高配当の15券種。10万円÷3,000円＝33回で、\n"
        "半数以上の人が一度も当たらないまま全滅する",
        ha="left", va="center", fontsize=18, color=INK2, linespacing=1.35)

# right column: legend + how to read
handles = []
for kd, grp, lab in (("JRA", "JRA", "JRA（券種）"), ("JRA人気別", "JRA", "JRA 人気別（2025実績）"),
                     ("ボート", "公営競技", "ボートレース"), ("競輪", "公営競技", "競輪"),
                     ("オート", "公営競技", "オートレース"), ("宝くじ", "宝くじ・くじ", "宝くじ")):
    handles.append(Line2D([], [], marker=MARK[kd], ls="", ms=17 if kd == "宝くじ" else 13,
                          color=GROUP_COLOR[grp], mec="#ffffff", mew=1.2, label=lab))
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.765, 0.84), frameon=False,
           title="色＝グループ／形＝種類", title_fontsize=18, fontsize=18, labelspacing=0.9,
           alignment="left")
fig.text(0.765, 0.43, "読み方", fontsize=21, weight="bold", color=INK, va="top")
fig.text(0.765, 0.385, "右へ行くほど 10万円が長持ち\n上へ行くほど 勝ち残る人が多い\n"
         "左下ほど 早く・確実に負ける\n\n0% ＝ 100万人中0人（最下段）",
         fontsize=18, color=INK2, va="top", linespacing=1.45)
footer(fig, SOURCE + ["全36種の数値: data/sim_survival.json（ラベルは主要な券種のみ）"], y0=0.100)
save(fig, "01_ruin_speed_map.png")

# =====================================================================  Figure 2
fig = new_fig()
header(fig, "どれだけ早く減るか：勝ち残る人の割合の推移と、還元率で決まる“半減スピード”",
       "左：10万円・1回3,000円で賭け続けたときの推移（各100万人）　右：公式の払戻率と“期待値が半分になる回数”（全額賭け直し）")

# ---- B: share still above 100k over rounds (<= 4 series, legend + direct end labels)
axB = fig.add_axes([0.09, 0.21, 0.30, 0.60])
style(axB)
SER = [("jra_tansho", REF_GRAY, "o", "JRA 単勝（平均配当・参考）"),
       ("jra_pop1", BLUE, "p", "JRA 1番人気の単勝だけ（2025実績）"),
       ("boatrace_sanren_tan", ORANGE, "s", "ボート 3連単"),
       ("nenmatsu_jumbo_2026", GREEN, "*", "年末ジャンボ 2026")]
ends = []
for gid, col, mk, lab in SER:
    r = RES[gid]
    xs = np.array(r["checkpoints"], float)
    ys = np.array(r["plus_frac"], float) * 100
    ys[ys <= 0] = np.nan
    axB.plot(xs, ys, color=col, lw=2.6, marker=mk, ms=11 if mk == "*" else 8, mec="#ffffff",
             mew=1.0, label=lab, zorder=3)
    ends.append([gid, xs[-1], ys[-1], lab])
axB.set_xlim(0, 505)
axB.set_xticks(range(0, 501, 100))
axB.set_yscale("log")
axB.set_ylim(0.0001, 80)
axB.yaxis.set_major_locator(FixedLocator([1e-4, 1e-3, 1e-2, 0.1, 1, 10]))
axB.yaxis.set_minor_locator(NullLocator())
axB.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
axB.set_xlabel("賭けた回数", labelpad=8)
axB.set_ylabel("所持金10万円超の人の割合（%・対数）", labelpad=10)
axB.set_title("勝ち残る人の割合の推移", loc="left", pad=14)
axB.legend(loc="lower left", frameon=True, framealpha=1, edgecolor="#dddddd", fontsize=16)
# end labels in the margin right of the axes, nudged apart (min 60 px) with thin connectors
fig.canvas.draw()
tr = axB.transData
pix = [tr.transform((x, y))[1] for _, x, y, _ in ends]
order = np.argsort(pix)
pos = list(np.array(pix)[order])
for i in range(1, len(pos)):
    pos[i] = max(pos[i], pos[i - 1] + 62)
inv = fig.transFigure.inverted()
for j, idx in enumerate(order):
    gid, x, y, _ = ends[idx]
    fr = RES[gid]["final_plus_frac"]
    lbl = {"jra_tansho": "単勝", "jra_pop1": "1番人気", "boatrace_sanren_tan": "ボート3連単",
           "nenmatsu_jumbo_2026": "年末ジャンボ"}[gid] + f" {fmt_pct(fr * 100)}"
    x0, y0 = tr.transform((x, y))
    xl, yl = inv.transform((x0 + 40, pos[j]))
    fig.add_artist(Line2D([inv.transform((x0 + 6, y0))[0], xl - 0.003], [inv.transform((x0, y0))[1], yl],
                          color=MUTED, lw=1.1))
    fig.text(xl, yl, lbl, ha="left", va="center", fontsize=17, color=INK)

# ---- C: payout rate + half-life (bars coloured by group; 3 hues max)
C_ROWS = [("jra_tansho", "JRA 単勝"), ("jra_fukusho", "JRA 複勝"), ("jra_umaren", "JRA 馬連"),
          ("jra_sanrentan", "JRA 3連単"), ("jra_win5", "JRA WIN5"), ("boatrace_tansho", "ボートレース"),
          ("keirin_sanren_tan", "競輪"), ("autorace_tansho", "オートレース"), ("toto_big", "BIG／toto"),
          ("nenmatsu_jumbo_2026", "年末ジャンボ 2026"), ("nenmatsu_jumbo_mini_2026", "年末ジャンボミニ"),
          ("loto7", "ロト7"), ("loto6", "ロト6"), ("numbers3_straight", "ナンバーズ3")]
axC = fig.add_axes([0.645, 0.21, 0.15, 0.60])
style(axC, grid_axis="x")
ys = np.arange(len(C_ROWS))[::-1]
for y, (gid, nm) in zip(ys, C_ROWS):
    rate = RATE[gid]["payout_rate"] * 100
    axC.barh(y, rate, height=0.62, color=GROUP_COLOR[group_of(gid)], zorder=2)
    axC.text(rate + 1.5, y, f"{rate:.1f}%", va="center", ha="left", fontsize=17, color=INK)
    half = math.log(0.5) / math.log(rate / 100)
    # 0.99995 must not print as "1.0" (Lean: jumbo halves in < 1 round)
    htxt = f"{half:.5f} 回" if half < 1 <= round(half, 1) else f"{half:.1f} 回"
    fig.text(0.835, y, htxt, ha="left", va="center",
             fontsize=18, color=INK, transform=blended_transform_factory(fig.transFigure, axC.transData))
axC.set_yticks(ys, [nm for _, nm in C_ROWS], fontsize=17)
axC.set_xlim(0, 100)
axC.set_xticks([0, 50, 100], ["0%", "50%", "100%"])
axC.set_ylim(-0.6, len(C_ROWS) - 0.4)
axC.set_title("還元率（払戻率）", loc="left", pad=14)
fig.text(0.835, 0.825, "半減までの回数", ha="left", va="bottom", fontsize=19,
         weight="bold", color=INK, linespacing=1.2)
axC.legend(handles=[Patch(color=c, label=g) for g, c in GROUP_COLOR.items()], loc="upper center",
           bbox_to_anchor=(0.5, -0.085), ncol=3, frameon=False, fontsize=16, handlelength=1.2,
           columnspacing=1.0)
fig.text(0.035, 0.118, "Lean 4 で証明済み：半減までの回数は 単勝 3〜4回／3連単 2〜3回／WIN5 1〜2回／年末ジャンボ 1回未満、"
         "3連単は単勝の1.40〜1.45倍の速さで減る", ha="left", va="top", fontsize=16, color=INK2)
footer(fig, SOURCE, y0=0.068)
save(fig, "02_survival_and_payout.png")
