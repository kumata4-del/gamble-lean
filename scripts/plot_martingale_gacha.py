# -*- coding: utf-8 -*-
"""Graph 2: martingale trap + social-game gacha cost/rolls, 4K (fix4_g2 clean rewrite)."""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle
from matplotlib.text import Annotation, Text
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter
from matplotlib.transforms import blended_transform_factory
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output", "martingale_and_gacha_trap.png")
with open(os.path.join(DATA, "sim_strategies.json"), encoding="utf-8") as f:
    STRAT = json.load(f)
with open(os.path.join(DATA, "sim_gacha.json"), encoding="utf-8") as f:
    GACHA = json.load(f)

FONT = "DejaVu Sans"
for _n in ["Yu Gothic", "BIZ UDPGothic", "Meiryo"]:
    if any(_f.name == _n for _f in font_manager.fontManager.ttflist):
        FONT = _n
        break
plt.rcParams["font.family"] = FONT
plt.rcParams["axes.unicode_minus"] = False

COL = ["#257de0", "#f47230", "#00b894", "#f2a600",
       "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
TXT, SUB, DIM = "#191919", "#333333", "#666666"
GRID, SPAN = "#e6e6e6", "#efefef"
MINUS = "\u2212"
UNIT = STRAT["meta"].get("unit", 1000)
TITLE_COLOR = {t["title"]: COL[i % len(COL)] for i, t in enumerate(GACHA["titles"])}
SHORT = {"monster_strike": "モンスト", "puzzle_and_dragons": "パズドラ",
         "genshin": "原神", "starrail": "スターレイル",
         "zenless": "ゼンレス", "nikke": "NIKKE"}
PULL_ONLY = {"genshin": "原神（回数のみ）", "nikke": "NIKKE（回数のみ）"}

def style(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#b8b8b8")
        ax.spines[sp].set_linewidth(0.8)
    ax.grid(True, color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(colors=TXT, length=3)

YEN_TICKS = {1e3: "1千", 1e4: "1万", 1e5: "10万",
             1e6: "100万", 1e7: "1千万", 1e8: "1億"}

def yen_tick(v, _p):
    return YEN_TICKS.get(round(v), "")

def comma(v):
    return f"{MINUS}{abs(v):,.0f}" if v < 0 else f"{v:,.0f}"
fig = plt.figure(figsize=(19.2, 10.8), dpi=200)
fig.patch.set_facecolor("#ffffff")
# --- layout
left = fig.add_gridspec(2, 1, left=0.06, right=0.495, top=0.80, bottom=0.17, hspace=1.05)
axL1 = fig.add_subplot(left[0])
low = left[1].subgridspec(1, 4, width_ratios=[0.95, 0.60, 0.80, 0.72], wspace=0)
axL2, axL3a, axL3t = fig.add_subplot(low[0]), fig.add_subplot(low[2]), fig.add_subplot(low[3])
right = fig.add_gridspec(2, 1, left=0.64, right=0.975, top=0.80, bottom=0.17,
                         height_ratios=[8, 12], hspace=0.42)
r1 = right[0].subgridspec(1, 2, width_ratios=[0.58, 0.42], wspace=0.03)
axR1, axR1t = fig.add_subplot(r1[0]), fig.add_subplot(r1[1])
r2 = right[1].subgridspec(1, 2, width_ratios=[0.58, 0.42], wspace=0.03)
axR2, axR2t = fig.add_subplot(r2[0]), fig.add_subplot(r2[1])
for ax in (axL1, axL2, axL3a, axR1, axR2):
    style(ax)
for ax in (axL3t, axR1t, axR2t):
    ax.axis("off")
# --- L1
trade = STRAT["martingale_tradeoff"]
p_order = [0.40, 0.45, 0.4865, 0.50]
p_col = dict(zip(p_order, COL[:4]))
p_ls = dict(zip(p_order, ["-", "--", "-.", (0, (1.6, 1.6))]))
p_mk = dict(zip(p_order, ["o", "s", "^", "D"]))
for p in p_order:
    rows = sorted([r for r in trade if abs(r["p"] - p) < 1e-9], key=lambda r: r["k"])
    axL1.plot([r["success_prob"] * 100.0 for r in rows],
              [r["loss_on_fail_units"] * UNIT for r in rows],
              color=p_col[p], linestyle=p_ls[p], marker=p_mk[p],
              markersize=7, markeredgewidth=0.0, lw=2, zorder=3)
axL1.set_yscale("log")
axL1.set_xlim(38.5, 101.5)
axL1.set_ylim(500, 1e8)
axL1.set_xticks([40, 50, 60, 70, 80, 90, 100])
axL1.yaxis.set_major_locator(FixedLocator([1e3, 1e4, 1e5, 1e6, 1e7, 1e8]))
axL1.yaxis.set_major_formatter(FuncFormatter(yen_tick))
axL1.yaxis.set_minor_formatter(NullFormatter())
axL1.tick_params(labelsize=15)
axL1.set_xlabel("1セッションの成功確率（%）", fontsize=16, color=TXT)
axL1.set_ylabel("失敗時の損失（円）", fontsize=16, color=TXT)
span = axL1.axvspan(95, 100, color=SPAN, zorder=0, lw=0)
axL1.text(100.0, 0.965, "勝率95%超ゾーン", ha="right", va="top", fontsize=15, color=DIM,
          transform=blended_transform_factory(axL1.transData, axL1.transAxes))
leg_l1 = axL1.legend(
    handles=[Line2D([0], [0], color=p_col[p], lw=2, linestyle=p_ls[p],
                    marker=p_mk[p], markersize=7, markeredgewidth=0.0,
                    label=f"p={p:g}") for p in p_order],
    loc="upper left", title="勝率 p", fontsize=15, framealpha=1,
    facecolor="#ffffff", edgecolor="#cccccc")
cliff = {r["k"]: r for r in STRAT["martingale_cliff"]}
c6 = cliff[6]
kx, ky = c6["success_prob_theory"] * 100.0, c6["loss_on_fail_yen"]
axL1.scatter([kx], [ky], s=190, facecolor="none", edgecolor="#111111",
             linewidth=2.0, zorder=6)
note = (f"6段（資金{ky / 1e4:.1f}万円）で勝率{kx:.1f}%\n"
        f"→ 外れると {MINUS}{comma(ky)}円／1セッション\n"
        f"期待値 {comma(c6['ev_theory_yen'])}円")
ann = axL1.annotate(note, xy=(kx, ky), xytext=(0.33, 0.96),
                    textcoords=axL1.transAxes, ha="left", va="top",
                    fontsize=15, color=TXT, linespacing=1.35,
                    arrowprops=dict(arrowstyle="-|>", color=DIM, lw=1.2, shrinkA=8, shrinkB=6),
                    bbox=dict(boxstyle="round,pad=0.35", fc="#ffffff", ec="#cccccc", lw=0.8),
                    zorder=7)
axL1.set_title("L1 成功率 vs 失敗時の損失", loc="left", fontsize=22,
               fontweight="bold", color=TXT, pad=8)
# --- L2
cl = sorted([r for r in STRAT["martingale_cliff"] if r["k"] <= 12], key=lambda r: r["k"])
ks = [r["k"] for r in cl]
axL2.bar(ks, [r["ev_sim_yen"] for r in cl], width=0.7, color=COL[0], alpha=1, zorder=2)
axL2.scatter(ks, [r["ev_theory_yen"] for r in cl], s=30, color=TXT, zorder=4)
axL2.axhline(0, color="#999999", lw=0.9, zorder=1)
axL2.set_xlim(0.35, 12.65)
axL2.set_ylim(-9000, 600)
axL2.set_xticks([2, 4, 6, 8, 10, 12])
axL2.set_yticks([-8000, -6000, -4000, -2000, 0])
axL2.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: comma(v)))
axL2.tick_params(labelsize=15)
axL2.set_xlabel("倍賭けの段数 k（棒＝シミュ, ●＝理論値）", fontsize=16, color=TXT, labelpad=0)
axL2.set_title("L2 段数別期待値（p=0.40）", loc="left", pad=100,
               fontsize=22, fontweight="bold", color=TXT)
axL2.text(0.0, 1.03, "理論値 1000×(1−1.2^k) 円\n（Lean 定理 martingaleEV_eq）",
          transform=axL2.transAxes, ha="left", va="bottom", fontsize=15,
          color="#333333", linespacing=1.3)
# --- L3
order = ["flat", "martingale", "cocomo", "parlay", "kelly", "proportional5"]
names = ["定額", "マーチンゲール", "ココモ", "パーレー", "ケリー", "比例5%"]
strat = {s["id"]: s for s in STRAT["strategies"]}
ypos = list(range(len(order)))[::-1]
rate, mean = [], []
for sid in order:
    s = strat[sid]
    i = s["checkpoints"].index(100)
    rate.append(s["cp_p_profit_positive"][i] * 100.0)
    mean.append(s["cp_mean_profit"][i])
Y0, Y1 = -0.62, 6.5
axL3a.barh(ypos, rate, height=0.55, color=COL[:len(order)], alpha=1, zorder=2)
axL3a.set_yticks(ypos)
axL3a.set_yticklabels(names, fontsize=15)
axL3a.tick_params(axis="y", pad=0)
axL3a.set_xlim(0, 25)
axL3a.set_ylim(Y0, Y1)
axL3a.set_xticks([0, 10, 20])
axL3a.set_xticklabels(["0%", "10%", "20%"], fontsize=15)
for y, v, sid in zip(ypos, rate, order):
    lab = "0%（賭けない）" if sid == "kelly" else f"{v:.1f}%"
    axL3a.text(v + 0.6, y, lab, ha="left", va="center", fontsize=15, color=TXT)
axL3t.set_xlim(0, 1)
axL3t.set_ylim(Y0, Y1)
axL3t.set_xticks([])
axL3t.set_yticks([])
axL3t.text(0.99, 5.95, "平均収支", ha="right", va="center", fontsize=16,
           fontweight="bold", color=TXT)
for y, v in zip(ypos, mean):
    lab = "0円" if abs(v) < 1e-9 else f"{MINUS}{abs(v):,.0f}円"
    axL3t.text(0.99, y, lab, ha="right", va="center", fontsize=16, color=TXT)
l3x = axL3a.get_position().x0
head_y = axL2.get_position().y1 + 0.010
fig.text(l3x, head_y, "L3 100回後にプラスの人の割合と\n平均収支", fontsize=22,
         fontweight="bold", color=TXT, va="bottom", linespacing=1.18)
# --- gacha
def scen(t, pity):
    for s in t["scenarios"]:
        if s["copies"] == 1 and s["pity"] == pity:
            return s
    return None
items = []
for t in GACHA["titles"]:
    sw, sn = scen(t, "with"), scen(t, "without")
    if sw is not None and sn is not None:
        items.append({"t": t, "w": sw, "o": sn})
ROW, SEP = 0.36, 0.55
PAIR = SEP + ROW + 0.35
bars_all = []
bars_all += [p for p in axL2.patches]
bars_all += [p for p in axL3a.patches]
def gacha_panel(ax, axT, data, mode, title, title_pad):
    n = len(data)
    ys = [-i * PAIR for i in range(n)]
    key95 = "p95_yen" if mode == "yen" else "p95_pulls"
    xmax = max(max(d["w"][key95], d["o"][key95]) for d in data) * 1.06
    bottom = -(n - 1) * PAIR - SEP / 2.0 - ROW / 2.0 - 0.15
    ax.set_xlim(0, xmax)
    ax.set_ylim(bottom, 1.10)
    axT.set_xlim(0, 1)
    axT.set_ylim(bottom, 1.10)
    axT.set_yticks([])
    axT.set_xticks([])
    ax.set_yticks(ys)
    labels = [PULL_ONLY.get(d["t"]["id"], SHORT[d["t"]["id"]]) if mode == "pulls"
              else SHORT[d["t"]["id"]] for d in data]
    ax.set_yticklabels(labels, fontsize=16)
    ax.tick_params(axis="y", pad=3)
    for d, y in zip(data, ys):
        c = TITLE_COLOR[d["t"]["title"]]
        for sign, key in ((SEP / 2.0, "w"), (-SEP / 2.0, "o")):
            sc = d[key]
            wv, mv = (sc["p95_yen"], sc["mean_yen"]) if mode == "yen" else \
                     (sc["p95_pulls"], sc["mean_pulls"])
            assert wv <= xmax and mv is not None and mv <= xmax
            if key == "w":
                bb = ax.barh(y + sign, wv, height=ROW, color=c, alpha=1, zorder=2)
            else:
                bb = ax.barh(y + sign, wv, height=ROW, facecolor="white",
                             edgecolor=c, hatch="///", linewidth=1.4, alpha=1, zorder=2)
            bars_all.extend(list(bb))
            ax.scatter([mv], [y + sign], s=45, color=TXT, edgecolor="white",
                       linewidth=0.8, zorder=5)
        if mode == "yen":
            tw = f"あり {d['w']['mean_yen'] / 1e4:.1f}万円 ｜ {d['w']['p95_yen'] / 1e4:.1f}万円"
            to = f"なし {d['o']['mean_yen'] / 1e4:.1f}万円 ｜ {d['o']['p95_yen'] / 1e4:.1f}万円"
        else:
            tw = f"あり {d['w']['mean_pulls']:.0f}回 ｜ {d['w']['p95_pulls']:.0f}回"
            to = f"なし {d['o']['mean_pulls']:.0f}回 ｜ {d['o']['p95_pulls']:.0f}回"
        axT.text(0.02, y + SEP / 2.0, tw, ha="left", va="center", fontsize=15, color=TXT)
        axT.text(0.02, y - SEP / 2.0, to, ha="left", va="center", fontsize=15, color=TXT)
    axT.text(0.02, 0.80, "平均 ｜ 95%ライン", ha="left", va="center",
             fontsize=15, fontweight="bold", color=TXT)
    ax.set_title(title, loc="left", fontsize=22, fontweight="bold", color=TXT, pad=title_pad)
yen_items = sorted([d for d in items if d["w"]["mean_yen"] is not None],
                   key=lambda d: d["w"]["mean_yen"], reverse=True)
pull_items = sorted(items, key=lambda d: d["w"]["mean_pulls"], reverse=True)
gacha_panel(axR1, axR1t, yen_items, "yen", "R1 1体確保までの課金額（円）", 38)
gacha_panel(axR2, axR2t, pull_items, "pulls", "R2 1体確保までの回数", 38)
axR1.set_xticks([0, 1e5, 2e5, 3e5])
axR1.set_xticklabels(["0", "10万円", "20万円", "30万円"], fontsize=15)
axR2.set_xticks([0, 200, 400, 600, 800, 1000])
axR2.tick_params(axis="x", labelsize=15)
LEG_HANDLES = [Patch(facecolor="#191919", label="塗り＝天井あり"),
               Patch(facecolor="white", edgecolor="#191919", hatch="///", label="ハッチ＝天井なし"),
               Line2D([0], [0], marker="o", color="none", markerfacecolor=TXT,
                      markeredgecolor="white", markersize=8,
                      label="平均（棒の右端＝95%ライン）")]
def gacha_legend(ax):
    return ax.legend(
        handles=LEG_HANDLES,
        loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=3, framealpha=1,
        fontsize=14, handlelength=1.0, handletextpad=0.3, columnspacing=0.6,
        borderpad=0.3, borderaxespad=0.3)
leg = gacha_legend(axR1t)
leg_r2 = gacha_legend(axR2t)
# --- titles / divider
fig.text(0.03, 0.975,
         "マーチンゲール法（倍賭け）の罠：\n勝率95%の裏に潜む“一撃破産の崖”と戦略別期待値",
         fontsize=25, fontweight="bold", color=TXT, ha="left", va="top", linespacing=1.18)
fig.text(0.545, 0.975,
         "主要ソシャゲ：期待課金額 vs 95%爆死ライン\n1体確保まで・天井あり／なし比較",
         fontsize=25, fontweight="bold", color=TXT, ha="left", va="top", linespacing=1.18)
fig.add_artist(Line2D([0.525, 0.525], [0.08, 0.95], transform=fig.transFigure,
                      color="#dddddd", lw=1.4, zorder=0))
# --- notes / footer
fig.text(0.06, 0.086, "どの戦略も 平均収支 ÷ 総賭け額 ≒ −20%（Lean 定理 expProfit_eq）",
         fontsize=16, color=SUB, ha="left", va="bottom")
fig.text(0.06, 0.062, "ケリー基準は f*=0（賭けない）",
         fontsize=16, color=SUB, ha="left", va="bottom")
fig.text(0.53, 0.062,
         "天井＋すり抜け後確定は常に天井なしの期待回数以下（Lean 定理 pityGuarantee_le_noPity）\n"
         "天井なし＝毎回同じ確率の独立試行（ハッチ棒）",
         fontsize=15, color=SUB, ha="left", va="bottom", linespacing=1.35)
fig.text(0.03, 0.035,
         "試行: 戦略 各100万人×最大1,000回・ガチャ 各シナリオ100万回／出典: 各ゲーム公式のガチャ提供割合・天井仕様・価格（取得 2026-12-10, sources_list.md）",
         fontsize=15, color=SUB, ha="left", va="bottom")
fig.text(0.03, 0.012, "公式資料で確認できない項目は推測せず除外",
         fontsize=15, color=SUB, ha="left", va="bottom")
# --- text colors (tick labels / legend must match the three allowed tones)
for _ax in (axL1, axL2, axL3a, axR1, axR2):
    for _t in list(_ax.get_xticklabels()) + list(_ax.get_yticklabels()):
        _t.set_color(TXT)
for _lg in (leg_l1, leg, leg_r2):
    for _t in _lg.get_texts():
        _t.set_color(TXT)
    _lg.get_title().set_color(TXT)

# --- self-check
fig.canvas.draw()
R = fig.canvas.get_renderer()
W, H = 3840, 2160
tick_owner = {}
for ax in fig.axes:
    for t in list(ax.get_xticklabels()) + list(ax.get_yticklabels()):
        tick_owner[id(t)] = ax
texts, objs = [], []
for t in fig.findobj(Text):
    if not t.get_visible():
        continue
    s = t.get_text()
    if not s or not s.strip():
        continue
    bb = Text.get_window_extent(t, R) if isinstance(t, Annotation) else t.get_window_extent(R)
    if bb.width > 0 and bb.height > 0:
        texts.append((s, bb, id(t)))
        objs.append(t)
oob = [(s, round(b.x0), round(b.y0), round(b.x1), round(b.y1)) for s, b, _ in texts
       if b.x0 < 20 or b.y0 < 20 or b.x1 > W - 20 or b.y1 > H - 20]
ovl = []
for i in range(len(texts)):
    for j in range(i + 1, len(texts)):
        oi, oj = tick_owner.get(texts[i][2]), tick_owner.get(texts[j][2])
        if oi is not None and oi is oj:
            continue
        a, b = texts[i][1], texts[j][1]
        ix = min(a.x1, b.x1) - max(a.x0, b.x0)
        iy = min(a.y1, b.y1) - max(a.y0, b.y0)
        if ix > 0.5 and iy > 0.5:
            ovl.append((texts[i][0], texts[j][0], round(ix, 1), round(iy, 1)))
allowed = {id(ax.patch) for ax in fig.axes}
allowed.add(id(fig.patch))
allowed |= {id(p) for p in bars_all}
allowed.add(id(span))
for _lg in (leg_l1, leg, leg_r2):
    allowed |= {id(a) for a in _lg.findobj(Rectangle)}
extra = [p for p in fig.findobj(Rectangle) if id(p) not in allowed]
alpha_bad = [t.get_text() for t in objs if t.get_alpha() not in (None, 1)]
colors = sorted({str(t.get_color()) for t in objs})
if oob:
    print("OUT-OF-BOUNDS:", oob)
if ovl:
    print("OVERLAPS:", ovl)
if extra:
    print("EXTRA RECTANGLES:", extra)
if alpha_bad:
    print("ALPHA TEXT:", alpha_bad)
assert not oob, f"{len(oob)} text(s) outside 20px margin"
assert not ovl, f"{len(ovl)} overlapping text pair(s)"
assert not extra, f"{len(extra)} unexpected rectangle(s)"
assert not alpha_bad, f"{len(alpha_bad)} text(s) with alpha<1"
assert set(colors) <= {TXT, SUB, DIM}, f"bad text colors: {colors}"
assert leg.get_window_extent(R).x0 > 0.525 * W, "R1 legend crosses the divider"
div_x = 0.525 * W
assert leg_r2.get_window_extent(R).x0 > div_x, "R2 legend crosses the divider"
for _ax in (axR1, axR2):
    for _t in _ax.get_yticklabels():
        _bb = _t.get_window_extent(R)
        assert _bb.x0 > div_x, f"y label crosses divider: {_t.get_text()} x0={_bb.x0:.1f}"
_r2t = axR2.title.get_window_extent(R)
_r2l = leg_r2.get_window_extent(R)
_ix = min(_r2t.x1, _r2l.x1) - max(_r2t.x0, _r2l.x0)
_iy = min(_r2t.y1, _r2l.y1) - max(_r2t.y0, _r2l.y0)
assert not (_ix > 0.5 and _iy > 0.5), "R2 legend overlaps R2 heading"

ytl = [t.get_text() for t in axL1.get_yticklabels()]
print("L1 y labels:", ytl)
assert set(ytl) == set(YEN_TICKS.values()), f"bad L1 y labels: {ytl}"
r1_labels = [t.get_text() for t in axR1.get_yticklabels()]
r2_labels = [t.get_text() for t in axR2.get_yticklabels()]
assert r1_labels == ["モンスト", "パズドラ", "スターレイル", "ゼンレス"], r1_labels
assert r2_labels == ["モンスト", "スターレイル", "ゼンレス", "原神（回数のみ）",
                     "パズドラ", "NIKKE（回数のみ）"], r2_labels
print("R1 order:", r1_labels)
print("R2 order:", r2_labels)

bar_right = axL2.transData.transform((12.35, 0.0))[0]
l3_name = next(t for t in axL3a.get_yticklabels() if t.get_text() == "マーチンゲール")
gap = l3_name.get_window_extent(R).x0 - bar_right
print("L2/L3 gap:", round(gap, 1), "px")
assert gap >= 20.0, f"L2 k=12 bar / L3 name gap too small: {gap:.1f}px"

print("self-check ok:", len(texts), "texts")

# --- save
os.makedirs(os.path.dirname(OUT), exist_ok=True)
fig.savefig(OUT, dpi=200, facecolor="#ffffff")
plt.close(fig)
sz = Image.open(OUT).size
assert sz == (3840, 2160), f"bad size {sz}"
print("saved", OUT, sz)
print("DONE fix6_g2")
