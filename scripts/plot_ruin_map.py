# -*- coding: utf-8 -*-
"""グラフ1: 破産速度 × プラス収支生存率マップ（4K, 3840x2160）"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.text import Text
from matplotlib.transforms import Bbox
from matplotlib.gridspec import GridSpecFromSubplotSpec
from PIL import Image

def seg_rect_hit(x0, y0, x1, y1, r):
    """線分 (x0,y0)-(x1,y1) が矩形 r と交差するか（Liang-Barsky）。"""
    dx = x1 - x0
    dy = y1 - y0
    p = [-dx, dx, -dy, dy]
    q = [x0 - r.x0, r.x1 - x0, y0 - r.y0, r.y1 - y0]
    u1, u2 = 0.0, 1.0
    for pi, qi in zip(p, q):
        if pi == 0:
            if qi < 0:
                return False
        else:
            t = qi / pi
            if pi < 0:
                if t > u2:
                    return False
                if t > u1:
                    u1 = t
            else:
                if t < u1:
                    return False
                if t < u2:
                    u2 = t
    return u1 <= u2


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIM_PATH = os.path.join(ROOT, "data", "sim_survival.json")
PARAM_PATH = os.path.join(ROOT, "data", "model_params.json")
OUT_PATH = os.path.join(ROOT, "output", "gamble_ruin_speed_map.png")

BANKROLL = 100000

_available = set(f.name for f in fm.fontManager.ttflist)
for _name in ["Yu Gothic", "BIZ UDPGothic", "Meiryo"]:
    if _name in _available:
        plt.rcParams["font.family"] = _name
        break
plt.rcParams["axes.unicode_minus"] = False

PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac",
           "#008a17", "#6a4ce2", "#ec4647"]
CAT_STYLE = {
    "JRA":               (PALETTE[0], "o"),
    "ボートレース":       (PALETTE[1], "s"),
    "競輪":              (PALETTE[2], "^"),
    "オートレース":       (PALETTE[3], "D"),
    "宝くじ":            (PALETTE[4], "*"),
    "JRA人気別・2025実績": (PALETTE[5], "p"),
    "スポーツくじ":       (PALETTE[6], "o"),
}
CAT_ORDER = ["JRA", "ボートレース", "競輪", "オートレース", "宝くじ",
             "JRA人気別・2025実績"]
TEXT = "#191919"
SUB = "#666666"
FOOT = "#333333"
GRID = "#e6e6e6"

with open(SIM_PATH, encoding="utf-8") as f:
    sim = json.load(f)
with open(PARAM_PATH, encoding="utf-8") as f:
    params = json.load(f)

results = [r for r in sim["results"] if r["bankroll"] == BANKROLL]
if not results:
    raise SystemExit("no bankroll=100000 results")
n_games = len(results)
total_paths = int(sum(r["paths"] for r in results))

payout_by_id = {p["id"]: p for p in params["payout_rates"]}

A_NAME = {
    "jra_wide": "JRA ワイド",
    "keirin_sanren_fuku": "競輪 3連複",
    "boatrace_sanren_tan": "ボート 3連単",
    "jra_umaren": "JRA 馬連",
    "keirin_nisha_tan": "競輪 2車単",
    "jra_umatan": "JRA 馬単",
    "jra_sanrenpuku": "JRA 3連複",
    "keirin_sanren_tan": "競輪 3連単",
    "autorace_sanren_tan": "オート 3連単",
    "autorace_sanren_fuku": "オート 3連複",
    "autorace_niren_tan": "オート 2連単",
    "numbers4_straight": "ナンバーズ4",
    "jra_sanrentan": "JRA 3連単",
    "numbers3_straight": "ナンバーズ3",
    "jra_win5": "JRA WIN5",
    "miniloto": "ミニロト",
    "loto7": "ロト7",
    "loto6": "ロト6",
    "nenmatsu_jumbo_2026": "年末ジャンボ",
    "nenmatsu_jumbo_mini_2026": "年末ジャンボミニ",
    "boatrace_niren_tan": "ボート 2連単",
    "keirin_nisha_fuku": "競輪 2車複",
    "jra_wakuren": "JRA 枠連",
    "autorace_niren_fuku": "オート 2連複",
    "boatrace_sanren_fuku": "ボート 3連複",
    "boatrace_niren_fuku": "ボート 2連複",
    "jra_tansho": "JRA 単勝",
    "autorace_wide": "オート ワイド",
    "autorace_tansho": "オート 単勝",
    "keirin_wide": "競輪 ワイド",
    "jra_pop5": "JRA 単勝5番人気",
    "boatrace_tansho": "ボート 単勝",
    "boatrace_kakuren_fuku": "ボート 拡連複",
    "boatrace_fukusho": "ボート 複勝",
    "jra_fukusho": "JRA 複勝",
    "jra_pop1": "JRA 単勝1番人気",
}


def disp_name(r):
    return A_NAME.get(r["id"], r["name"])


def cat_of(r):
    if r["id"].startswith("jra_pop"):
        return "JRA人気別・2025実績"
    return r["category"]


def payout_of(r):
    if r["id"] in payout_by_id:
        return float(payout_by_id[r["id"]]["payout_rate"]) * 100.0
    return float(r["payout_rate"]) * 100.0


def fmt_pct(v):
    """2 有効数字程度で読みやすい % 表記にする。"""
    if v <= 0.0:
        return "0%"
    exp = math.floor(math.log10(v))
    dec = max(0, 1 - exp)
    s = f"{v:.{dec}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s + "%"


plt.rcParams["font.size"] = 16
fig = plt.figure(figsize=(19.2, 10.8), dpi=200)
fig.patch.set_facecolor("#ffffff")

fig.text(0.5, 0.985,
         "日本の全ギャンブル＆宝くじ：10万円が溶けるスピードと"
         "“プラス収支生存率”完全マップ",
         ha="center", va="top", fontsize=34, fontweight="bold", color=TEXT)
fig.text(0.5, 0.936,
         "10万円スタート・1回3,000円を最大500回（累計150万円）賭けた "
         f"100万人×{n_games}種のモンテカルロ（計{total_paths/1e4:,.0f}万パス）"
         "／公式払戻率・当せん金表に基づく",
         ha="center", va="top", fontsize=19, color="#444444")

gs = fig.add_gridspec(
    2, 2,
    width_ratios=[1.35, 1.0], height_ratios=[0.78, 1.22],
    left=0.085, right=0.965, top=0.862, bottom=0.212,
    wspace=0.30, hspace=0.46,
)
axA = fig.add_subplot(gs[:, 0])
axB = fig.add_subplot(gs[0, 1])
subC = GridSpecFromSubplotSpec(
    1, 2, width_ratios=[0.4, 0.6], wspace=0.02, subplot_spec=gs[1, 1])
axC = fig.add_subplot(subC[0, 0])
axCt = fig.add_subplot(subC[0, 1], sharey=axC)
axCt.set_axis_off()

for ax in (axA, axB, axC):
    ax.set_facecolor("#ffffff")
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color("#999999")
        ax.spines[s].set_linewidth(0.8)


def inv_y(ax, yp):
    return ax.transData.inverted().transform((0.0, yp))[1]


def y_px(ax, x, y):
    return ax.transData.transform((x, y))[1]


# =====================================================================
# パネルA: 散布図マップ
# =====================================================================
ZERO_Y = 0.00005
axA.set_xlim(-20, 150)
axA.set_yscale("log")
axA.set_ylim(0.00003, 30)
axA.set_xticks([0, 30, 60, 90, 120, 150])
axA.set_yticks([0.0001, 0.001, 0.01, 0.1, 1, 10])
axA.set_yticklabels(["0.0001%", "0.001%", "0.01%", "0.1%", "1%", "10%"],
                    fontsize=16)
axA.set_xlabel("10万円が尽きるまでの回数（中央値）", fontsize=17, color=TEXT,
               labelpad=12)
axA.set_ylabel("500回後もプラス収支の人の割合（%）", fontsize=17, color=TEXT,
               labelpad=16)
axA.tick_params(axis="both", labelsize=16, colors="#444444")
axA.grid(True, which="major", color=GRID, linewidth=0.8, zorder=0)
axA.set_axisbelow(True)
axA.set_title("A. 10万円が溶けるスピード × プラス収支生存率マップ",
              fontsize=22, fontweight="bold", color=TEXT, pad=12)

axA.axvline(33, color="#b5b5b5", linestyle=(0, (4, 4)), linewidth=1.2, zorder=1)
v33_text = axA.text(33, 0.975, "33回", transform=axA.get_xaxis_transform(),
                    ha="center", va="center", fontsize=16, color="#555555",
                    zorder=3)
axA.axhline(ZERO_Y, color="#bbbbbb", linestyle=(0, (3, 3)), linewidth=1.2,
            zorder=1)

fig.canvas.draw()

pts = []
for r in results:
    yv = float(r["final_plus_frac"]) * 100.0
    is_zero = (yv <= 0.0)
    pts.append(dict(id=r["id"], name=disp_name(r), cat=cat_of(r),
                    x=float(r["ruin_round_median"]),
                    y=(ZERO_Y if is_zero else yv), yv=yv, zero=is_zero,
                    rate=payout_of(r)))

x33 = [i for i, p in enumerate(pts) if abs(p["x"] - 33.0) < 1e-9]
x33.sort(key=lambda i: -pts[i]["y"])
XOFF = [1.6, 3.4, 5.2, 7.0, 8.8]
prev_px = None
cyc = 0
for i in x33:
    ypx = axA.transData.transform((33.0, pts[i]["y"]))[1]
    if prev_px is not None and abs(prev_px - ypx) <= 18.0:
        cyc = (cyc + 1) % len(XOFF)
    else:
        cyc = 0
    pts[i]["xj"] = 33.0 + XOFF[cyc]
    prev_px = ypx
for p in pts:
    p.setdefault("xj", p["x"])
assert all(p["xj"] >= 33.0 + 1.6 - 1e-9
           for i, p in enumerate(pts) if i in x33)

for cat in CAT_ORDER:
    idx = [i for i, p in enumerate(pts) if p["cat"] == cat]
    if not idx:
        continue
    color, marker = CAT_STYLE[cat]
    for i in idx:
        p = pts[i]
        if p["x"] == 33.0:
            s = 90
        elif p["zero"]:
            s = 240
        elif marker == "*":
            s = 200
        else:
            s = 132
        axA.scatter([p["xj"]], [p["y"]], s=s, marker=marker, c=color,
                    edgecolors="#191919", linewidths=1.0, zorder=13)

fig.canvas.draw()


def point_px(p):
    return axA.transData.transform((p["xj"], p["y"]))


# ---- 注記（33回）右側中段の空き領域 ----
note = axA.text(108.0, 0.004,
                "33回＝10万円÷3,000円。\n"
                "一度も当たらず全滅する人が\n"
                "半数以上の券種がここに並ぶ",
                ha="center", va="center", fontsize=16, color="#191919",
                linespacing=1.30, zorder=10,
                bbox=dict(boxstyle="round,pad=0.32", fc="#ffffff",
                          ec="#cccccc", lw=0.8, alpha=1.0))

zero_note = axA.text(149.0, 0.00008, "0%（100万人中0人）",
                     ha="right", va="bottom", fontsize=16, color="#444444",
                     zorder=10,
                     bbox=dict(boxstyle="round,pad=0.20", fc="#ffffff",
                               ec="#cccccc", lw=0.6, alpha=0.95))

handles = [
    Line2D([], [], marker=CAT_STYLE[c][1], linestyle="None",
           markerfacecolor=CAT_STYLE[c][0], markeredgecolor="#191919",
           markeredgewidth=1.0,
           markersize=13 if CAT_STYLE[c][1] != "*" else 18,
           label=("JRA人気別" if c == "JRA人気別・2025実績" else c))
    for c in CAT_ORDER
]
legA = axA.legend(handles=handles, loc="lower left",
                  bbox_to_anchor=(0.0, 0.02), ncol=2, fontsize=16,
                  frameon=True, framealpha=1.0, edgecolor="#cccccc",
                  handletextpad=0.4, columnspacing=1.0, borderpad=0.5,
                  labelspacing=0.40)
legA.set_zorder(11)

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
fig_w, fig_h = fig.canvas.get_width_height()

# ---- ラベル生成 ----
LBL_GAP33 = 52.0
labels = []

xr33 = 26.0
axb = axA.bbox
top_lim = axb.y1 - 22
bot_lim = axb.y0 + 14
ys33 = [point_px(pts[i])[1] for i in x33]
stack33 = [ys33[0]]
for v in ys33[1:]:
    stack33.append(min(v, stack33[-1] - LBL_GAP33))
if stack33[-1] < bot_lim:
    d = bot_lim - stack33[-1]
    stack33 = [v + d for v in stack33]
if stack33[0] > top_lim:
    stack33[0] = top_lim
    for k in range(1, len(stack33)):
        stack33[k] = min(stack33[k], stack33[k - 1] - LBL_GAP33)

for i, yp in zip(x33, stack33):
    p = pts[i]
    txt = f"{p['name']} {p['rate']:.1f}%"
    t = axA.text(xr33, inv_y(axA, yp), txt, ha="right", va="center",
                 fontsize=17, color=TEXT, zorder=11,
                 bbox=dict(boxstyle="round,pad=0.16", fc="#ffffff",
                           ec="none", alpha=0.90))
    labels.append(dict(t=t, x=xr33, ha="right", ypx=yp, p=p, group33=True))

MANUAL = {
    "jra_wakuren": (44.0, 17.0),
    "jra_tansho": (96.0, 17.0),
    "jra_pop5": (106.0, 9.0),
}
other = [i for i, p in enumerate(pts) if i not in x33]
for i in other:
    p = pts[i]
    if p["id"] in MANUAL:
        continue
    if p["x"] >= 109.0:
        xa, ha = p["x"] - 3.0, "right"
    else:
        xa, ha = p["x"] + 3.0, "left"
    txt = f"{p['name']} {p['rate']:.1f}%"
    pp = point_px(p)
    t = axA.text(xa, inv_y(axA, pp[1]), txt, ha=ha, va="center",
                 fontsize=17, color=TEXT, zorder=11,
                 bbox=dict(boxstyle="round,pad=0.16", fc="#ffffff",
                           ec="none", alpha=0.90))
    labels.append(dict(t=t, x=xa, ha=ha, ypx=pp[1], p=p, group33=False,
                       xa=xa))

for i in other:
    p = pts[i]
    if p["id"] not in MANUAL:
        continue
    xa, yl = MANUAL[p["id"]]
    txt = f"{p['name']} {p['rate']:.1f}%"
    t = axA.text(xa, yl, txt, ha="left", va="center",
                 fontsize=17, color=TEXT, zorder=11,
                 bbox=dict(boxstyle="round,pad=0.16", fc="#ffffff",
                           ec="none", alpha=0.90))
    labels.append(dict(t=t, x=xa, ha="left",
                       ypx=axA.transData.transform((xa, yl))[1], p=p,
                       group33=False, xa=xa, manual=True, yl_data=yl))

fig.canvas.draw()
renderer = fig.canvas.get_renderer()

# 手動ラベルが右端からはみ出す場合は左へ寄せる（x は 150 を超えない）
_axb_now = axA.bbox
_dperpx = (axA.get_xlim()[1] - axA.get_xlim()[0]) / axA.bbox.width
for lab in [L for L in labels if L.get("manual")]:
    bb = lab["t"].get_window_extent(renderer)
    if bb.x1 > _axb_now.x1 - 2:
        over = bb.x1 - (_axb_now.x1 - 2)
        lab["xa"] = lab["xa"] - over * _dperpx
        lab["x"] = lab["xa"]
        lab["t"].set_position((lab["xa"], lab["yl_data"]))
        lab["ypx"] = axA.transData.transform(
            (lab["xa"], lab["yl_data"]))[1]
fig.canvas.draw()
renderer = fig.canvas.get_renderer()


def bb_pad(b, pad):
    return Bbox.from_extents(b.x0 - pad, b.y0 - pad, b.x1 + pad, b.y1 + pad)


def rect_circle_hit(b, cx, cy, r):
    x = min(max(cx, b.x0), b.x1)
    y = min(max(cy, b.y0), b.y1)
    return (x - cx) ** 2 + (y - cy) ** 2 < r * r


obstacles = [
    bb_pad(legA.get_window_extent(renderer), 3),
    bb_pad(note.get_window_extent(renderer), 3),
    bb_pad(zero_note.get_window_extent(renderer), 3),
    bb_pad(v33_text.get_window_extent(renderer), 3),
]
for t in axA.get_xticklabels() + axA.get_yticklabels():
    if t.get_text().strip():
        obstacles.append(bb_pad(t.get_window_extent(renderer), 2))
circles = [point_px(p) for p in pts]

for lab in labels:
    if lab.get("manual"):
        obstacles.append(bb_pad(lab["t"].get_window_extent(renderer), 3))

accepted = []
for lab in labels:
    if lab["group33"]:
        accepted.append(lab["t"].get_window_extent(renderer))
fixed_obs = list(obstacles) + list(accepted)

lo_px = axb.y0 + 6
hi_px = axb.y1 - 6

OFFS = [0.0]
for k in range(1, 21):
    OFFS.append(-4.0 * k)
    OFFS.append(4.0 * k)


def try_place(lab, side, dx_data, max_right=70.0, offs=None):
    t = lab["t"]
    bb0 = t.get_window_extent(renderer)
    h = bb0.height
    p = lab["p"]
    xa = p["x"] + (3.0 if side == "right" else -3.0) + dx_data
    ha = "left" if side == "right" else "right"
    xa_px = axA.transData.transform((xa, 1.0))[0]
    base = lab["ypx"]
    for off in (OFFS if offs is None else offs):
        yp = base + off
        if yp - h / 2 < lo_px or yp + h / 2 > hi_px:
            continue
        if ha == "right":
            bb = Bbox.from_extents(xa_px - bb0.width, yp - h / 2, xa_px,
                                   yp + h / 2)
        else:
            bb = Bbox.from_extents(xa_px, yp - h / 2, xa_px + bb0.width,
                                   yp + h / 2)
        if bb.x0 < axb.x0 + 2 or bb.x1 > axb.x1 + max_right:
            continue
        bad = any(bb.overlaps(ob) for ob in fixed_obs)
        if not bad:
            bad = any(bb.overlaps(bb_pad(ob, 2.0)) for ob in accepted)
        if not bad:
            bad = any(rect_circle_hit(bb, cx, cy, 11.0) for cx, cy in circles)
        if not bad:
            return yp, bb, xa, ha
    return None


for lab in sorted([L for L in labels
                   if not L["group33"] and not L.get("manual")],
                  key=lambda L: L["p"]["x"]):
    p = lab["p"]
    prim = "left" if p["x"] >= 109.0 else "right"
    opp = "right" if prim == "left" else "left"
    seq = [(prim, 0.0), (opp, 0.0), (prim, 6.0), (opp, 6.0),
           (prim, 12.0), (opp, 12.0)]
    res = None
    best_key = None
    for side, dx in seq:
        cand = try_place(lab, side, dx)
        if cand is None:
            continue
        key = (abs(cand[0] - lab["ypx"]), abs(dx))
        if best_key is None or key < best_key:
            best_key = key
            res = cand
    if res is None:
        for mag in (18.0, 24.0, 30.0, 36.0, 42.0, 48.0):
            for side in (prim, opp):
                dx = mag if side == "right" else -mag
                cand = try_place(lab, side, dx, max_right=400.0,
                                 offs=[0.0])
                if cand is not None:
                    res = cand
                    break
            if res is not None:
                break
    if res is None:
        res = (lab["ypx"], lab["t"].get_window_extent(renderer),
               lab["xa"], lab["ha"])
    yp, bb, xa, ha = res
    lab["ypx"] = yp
    lab["xa"] = xa
    lab["ha"] = ha
    lab["t"].set_position((xa, inv_y(axA, yp)))
    lab["t"].set_ha(ha)
    accepted.append(bb)

fig.canvas.draw()
renderer = fig.canvas.get_renderer()


def poly_hits_box(poly, box):
    for k in range(len(poly) - 1):
        if seg_rect_hit(poly[k][0], poly[k][1], poly[k + 1][0],
                        poly[k + 1][1], box):
            return True
    return False


def poly_len(poly):
    return sum(math.hypot(poly[k + 1][0] - poly[k][0],
                          poly[k + 1][1] - poly[k][1])
               for k in range(len(poly) - 1))


def other_boxes(exclude):
    return [bb_pad(L["t"].get_window_extent(renderer), 2.0)
            for L in labels if L is not exclude]


def route_free(poly, boxes):
    return not any(poly_hits_box(poly, ob) for ob in boxes)


DETOUR = [0.0]
for k in range(1, 33):
    DETOUR.append(10.0 * k)
    DETOUR.append(-10.0 * k)


def route_other(lab, boxes):
    bb = lab["t"].get_window_extent(renderer)
    p = lab["p"]
    px, py = point_px(p)
    yl = lab["ypx"]
    ha = lab["ha"]
    startx = bb.x0 if ha == "left" else bb.x1
    sgn = 1.0 if ha == "left" else -1.0
    cands = []
    for delta in (1.7, 4.0, 8.0, 14.0, 22.0, 32.0, 44.0, 60.0,
                  80.0, 110.0):
        exd = p["xj"] + sgn * delta
        ex = axA.transData.transform((exd, 0.0))[0]
        cands.append([(startx, yl), (ex, yl), (ex, py), (px, py)])
    ytop = axb.y1 - 4
    ybot = axb.y0 + 4
    for dy in DETOUR:
        ydet = py + dy
        if ydet < ybot or ydet > ytop:
            continue
        for delta in (1.7, 4.0, 8.0, 14.0, 22.0, 32.0, 44.0, 60.0,
                      80.0, 110.0):
            exd = p["xj"] + sgn * delta
            ex = axA.transData.transform((exd, 0.0))[0]
            cands.append([(startx, yl), (startx, ydet), (ex, ydet),
                          (ex, py), (px, py)])
    best = None
    best_len = None
    for poly in cands:
        if not route_free(poly, boxes):
            continue
        ln = poly_len(poly)
        if best_len is None or ln < best_len:
            best_len = ln
            best = poly
    if best is None:
        best = cands[0]
    return best


CORR_CAND = [30.5, 29.5, 28.5, 27.5, 26.9, 26.6]


def route_g33(lab, boxes):
    bb = lab["t"].get_window_extent(renderer)
    p = lab["p"]
    px, py = point_px(p)
    yl = lab["ypx"]
    first = None
    for corr_d in CORR_CAND:
        corr = axA.transData.transform((corr_d, 0.0))[0]
        if corr <= bb.x1 + 1.0:
            continue
        poly = [(bb.x1, yl), (corr, yl), (corr, py), (px, py)]
        if first is None:
            first = poly
        if not route_free(poly, boxes):
            continue
        pt_ok = True
        for pj in pts:
            if pj is p:
                continue
            cx, cy = point_px(pj)
            if seg_rect_hit(corr, yl, corr, py,
                            Bbox.from_extents(cx - 7, cy - 7,
                                              cx + 7, cy + 7)):
                pt_ok = False
                break
        if pt_ok:
            return poly
    if first is None:
        corr = axA.transData.transform((CORR_CAND[0], 0.0))[0]
        first = [(bb.x1, yl), (corr, yl), (corr, py), (px, py)]
    return first


def route_manual(lab, boxes):
    bb = lab["t"].get_window_extent(renderer)
    p = lab["p"]
    px, py = point_px(p)
    cands = []
    xs = []
    for frac in (0.15, 0.3, 0.5, 0.7, 0.85):
        xs.append(bb.x0 + frac * bb.width)
    xs.append(min(max(px, bb.x0), bb.x1))
    for ex in xs:
        cands.append([(ex, bb.y0 - 2), (ex, py), (px, py)])
    for dy in DETOUR:
        ydet = py + dy
        if ydet < axb.y0 + 4 or ydet > axb.y1 - 4:
            continue
        for ex in xs:
            cands.append([(ex, bb.y0 - 2), (ex, ydet), (px, ydet),
                          (px, py)])
    best = None
    best_len = None
    for poly in cands:
        if not route_free(poly, boxes):
            continue
        ln = poly_len(poly)
        if best_len is None or ln < best_len:
            best_len = ln
            best = poly
    if best is None:
        best = cands[0]
    return best


def a_route(lab):
    boxes = other_boxes(lab)
    if lab["group33"]:
        return route_g33(lab, boxes)
    if lab.get("manual"):
        return route_manual(lab, boxes)
    return route_other(lab, boxes)


for lab in labels:
    inv = axA.transData.inverted()
    poly = a_route(lab)
    dat = [inv.transform(q) for q in poly]
    axA.plot([d[0] for d in dat], [d[1] for d in dat],
             color="#666666", lw=1.2, zorder=12,
             solid_capstyle="round")

if os.environ.get("DBG"):
    for lab in labels:
        bb = lab["t"].get_window_extent(renderer)
        print("LAB", repr(lab["t"].get_text()),
              "bb", tuple(round(v, 1) for v in bb.bounds),
              "ypx", round(lab["ypx"], 1),
              "xa", lab.get("xa"), "ha", lab.get("ha"),
              "route", [(round(x, 1), round(y, 1))
                        for x, y in a_route(lab)])

# =====================================================================
# パネルB: 生存率の推移（対数軸）
# =====================================================================
b_ids = ["jra_tansho", "jra_pop1", "jra_sanrentan", "jra_win5",
         "boatrace_sanren_tan", "nenmatsu_jumbo_2026"]
b_labels = {
    "jra_tansho": "JRA 単勝",
    "jra_pop1": "JRA 単勝1番人気",
    "jra_sanrentan": "JRA 3連単",
    "jra_win5": "JRA WIN5",
    "boatrace_sanren_tan": "ボート 3連単",
    "nenmatsu_jumbo_2026": "年末ジャンボ",
}
b_short = {
    "jra_tansho": "単勝",
    "jra_pop1": "1番人気",
    "jra_sanrentan": "3連単",
    "jra_win5": "WIN5",
    "boatrace_sanren_tan": "ボート3連単",
    "nenmatsu_jumbo_2026": "年末ジャンボ",
}
b_color = {
    "jra_tansho": PALETTE[0],
    "jra_pop1": PALETTE[5],
    "jra_sanrentan": PALETTE[6],
    "jra_win5": PALETTE[7],
    "boatrace_sanren_tan": PALETTE[1],
    "nenmatsu_jumbo_2026": PALETTE[4],
}
res_by_id = {r["id"]: r for r in results}

axB.set_yscale("log")
axB.set_xlim(-10, 720)
axB.set_ylim(0.000005, 60)
axB.set_xticks([0, 100, 200, 300, 400, 500])
axB.set_yticks([0.00001, 0.0001, 0.001, 0.01, 0.1, 1, 10])
axB.set_yticklabels(["0.00001%", "0.0001%", "0.001%", "0.01%",
                     "0.1%", "1%", "10%"], fontsize=16)
axB.set_xlabel("賭けた回数", fontsize=16, color=TEXT, labelpad=14)
axB.set_ylabel("10万円超の人の割合（%・対数軸）", fontsize=16, color=TEXT,
               labelpad=12)
axB.yaxis.set_label_coords(-0.205, 0.43)
axB.tick_params(axis="both", labelsize=16, colors="#444444")
axB.grid(True, which="major", color=GRID, linewidth=0.8, zorder=0)
axB.set_axisbelow(True)
axB.set_title("B. 所持金10万円超の人の割合の推移",
              fontsize=22, fontweight="bold", color=TEXT, pad=14)

b_lines = []
b_handles = []
for gid in b_ids:
    r = res_by_id[gid]
    cps = [0] + list(r["checkpoints"])
    raw = [0.0] + [v * 100.0 for v in r["plus_frac"]]
    pfs = [float("nan") if v <= 0.0 else v for v in raw]
    ln, = axB.plot(cps, pfs, color=b_color[gid], linewidth=2.0, marker="o",
                   markersize=8, markeredgecolor="#ffffff",
                   markeredgewidth=1.0, solid_joinstyle="round", zorder=5)
    b_lines.append((cps, pfs))
    b_handles.append(ln)

legB = axB.legend(b_handles, [b_short[g] for g in b_ids],
                  loc="lower center", bbox_to_anchor=(0.42, 0.01),
                  ncol=3, fontsize=15, framealpha=1.0,
                  edgecolor="#cccccc", handlelength=1.0,
                  handletextpad=0.2, columnspacing=0.3,
                  borderpad=0.0, labelspacing=0.1, borderaxespad=0.0)
legB.set_zorder(11)

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
end_items = []
for gid in b_ids:
    r = res_by_id[gid]
    end_items.append((float(r["final_plus_frac"]) * 100.0, gid))

axb_B = axB.bbox
b_gap = 52.0
items = sorted(end_items, key=lambda z: -z[0])
b_ys = [y_px(axB, 500, items[0][0])]
for v, _ in items[1:]:
    b_ys.append(min(y_px(axB, 500, v), b_ys[-1] - b_gap))
if b_ys[-1] < axb_B.y0 + 26:
    d = (axb_B.y0 + 26) - b_ys[-1]
    b_ys = [v + d for v in b_ys]
if b_ys[0] > axb_B.y1 - 24:
    b_ys[0] = axb_B.y1 - 24
    for k in range(1, len(b_ys)):
        b_ys[k] = min(b_ys[k], b_ys[k - 1] - b_gap)

for (v, gid), yp in zip(items, b_ys):
    yld = inv_y(axB, yp)
    txt = f"{b_short[gid]} {fmt_pct(v)}"
    axB.text(510, yld, txt, ha="left", va="center", fontsize=17,
             color=TEXT, zorder=11, clip_on=False,
             bbox=dict(boxstyle="round,pad=0.16", fc="#ffffff",
                       ec="none", alpha=0.90))
    axB.plot([500, 507], [v, yld],
             color="#666666", lw=1.2, zorder=12, clip_on=False,
             solid_capstyle="round")

# =====================================================================
# パネルC: 還元率と期待値半減回数（棒軸 + 注記軸）
# =====================================================================
c_reps = [
    ("jra_tansho", "JRA 単勝"),
    ("jra_fukusho", "JRA 複勝"),
    ("jra_umaren", "JRA 馬連"),
    ("jra_sanrentan", "JRA 3連単"),
    ("jra_win5", "JRA WIN5"),
    ("boatrace_tansho", "ボートレース"),
    ("keirin_sanren_tan", "競輪"),
    ("autorace_tansho", "オートレース"),
    ("toto_big", "BIG/toto"),
    ("nenmatsu_jumbo_2026", "年末ジャンボ'26"),
    ("nenmatsu_jumbo_mini_2026", "年末ジャンボミニ"),
    ("loto7", "ロト7"),
    ("loto6", "ロト6"),
    ("numbers3_straight", "ナンバーズ3"),
]
c_names, c_vals, c_cols = [], [], []
for gid, lab in c_reps:
    p = payout_by_id[gid]
    c_names.append(lab)
    c_vals.append(float(p["payout_rate"]) * 100.0)
    c_cols.append(CAT_STYLE.get(p["category"], (PALETTE[7], "o"))[0])

yy = list(range(len(c_names)))[::-1]
axC.barh(yy, c_vals, height=0.72, color=c_cols, edgecolor="#ffffff",
         linewidth=0.6, zorder=4)

pct_texts, note_texts, halves = [], [], []
for y0, v in zip(yy, c_vals):
    r = v / 100.0
    half = math.log(1.0 / 2.0) / math.log(r) if 0.0 < r < 1.0 else float("nan")
    halves.append(half)
    pct_texts.append(axC.text(v + 1.0, y0, f"{v:.1f}%", ha="left",
                              va="center", fontsize=16, color=TEXT,
                              fontweight="bold", zorder=5,
                              clip_on=False))
    note_texts.append(axCt.text(
        0.05, y0, f"全額賭け直しで期待値半減まで {half:.1f} 回",
        transform=axCt.get_yaxis_transform(), ha="left", va="center",
        fontsize=16, color=TEXT, zorder=5))

axC.set_yticks(yy)
axC.set_yticklabels(c_names, fontsize=16, color="#333333")
axC.set_xlim(0, 100)
axC.set_ylim(-0.7, len(c_names) - 0.3)
axC.set_xticks([0, 20, 40, 60, 80, 100])
axC.set_xlabel("還元率（払戻率）%", fontsize=16, color=TEXT, labelpad=12)
axC.tick_params(axis="x", labelsize=16, colors="#444444", pad=10)
axC.tick_params(axis="y", length=0, labelsize=16)
axC.grid(True, axis="x", color=GRID, linewidth=0.8, zorder=0)
axC.set_axisbelow(True)
axC.set_title("C. 還元率（払戻率）と期待値半減回数",
              fontsize=22, fontweight="bold", color=TEXT, pad=14)
axCt.set_ylim(axC.get_ylim())

# ---- 図下部: Lean 注記 → フッター ----
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
fig_w, fig_h = fig.canvas.get_width_height()

lean1 = fig.text(0.60, 0.134,
                 "Lean 4 で証明済み: 単勝 3〜4回／3連単 2〜3回／"
                 "WIN5 1〜2回／年末ジャンボ 1回未満",
                 ha="left", va="top", fontsize=17, color="#191919")
lean2 = fig.text(0.60, 0.102,
                 "半減速度は 3連単が単勝の1.40〜1.45倍・"
                 "WIN5が1.59〜1.60倍",
                 ha="left", va="top", fontsize=17, color="#191919")

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for t in (lean1, lean2):
    bb = t.get_window_extent(renderer)
    if bb.x1 > fig_w - 30:
        dx = (bb.x1 - (fig_w - 30)) / fig_w
        x0, y0 = t.get_position()
        t.set_position((x0 - dx, y0))

foot1 = fig.text(0.085, 0.070,
                 "出典: JRA・宝くじ公式（当せん金付証票）・SMBC宝くじ・"
                 "BOAT RACE・KEIRIN.JP・オートレース・スポーツくじ公式"
                 "（取得 2026-12-10, sources_list.md）",
                 ha="left", va="top", fontsize=17, color=FOOT)
foot2 = fig.text(0.085, 0.038,
                 "モデル: パリミュチュエルは全組合せから1点ランダム買い"
                 "（平均配当）, JRA人気別は2025年実績（公開統計）, "
                 "宝くじは理論値・当せん本数表",
                 ha="left", va="top", fontsize=17, color=FOOT)

fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for t in (foot1, foot2):
    bb = t.get_window_extent(renderer)
    if bb.x1 > fig_w - 30:
        dx = (bb.x1 - (fig_w - 30)) / fig_w
        x0, y0 = t.get_position()
        t.set_position((x0 - dx, y0))

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
fig.savefig(OUT_PATH, dpi=200, facecolor="#ffffff")

size = Image.open(OUT_PATH).size
assert size == (3840, 2160), size

# ---- 自己検査: はみ出し0・主要テキスト重なり0・凡例交差0 ----
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
fig_w, fig_h = fig.canvas.get_width_height()

texts = []
for t in fig.findobj(match=Text):
    if not t.get_visible():
        continue
    s = t.get_text()
    if not s or not s.strip():
        continue
    try:
        bb = Text.get_window_extent(t, renderer)
    except Exception:
        continue
    texts.append((s, bb))

problems = []
for s, bb in texts:
    if bb.x0 < -0.5 or bb.y0 < -0.5 or bb.x1 > fig_w + 0.5 or bb.y1 > fig_h + 0.5:
        problems.append(("OUT_OF_FIGURE", s,
                         tuple(round(v, 1) for v in bb.bounds)))

for i in range(len(texts)):
    for j in range(i + 1, len(texts)):
        if texts[i][1].overlaps(texts[j][1]):
            problems.append(("OVERLAP", texts[i][0], texts[j][0]))

# 凡例 bbox・注記 bbox と散布点（半径 8px の円）の交差
fig.canvas.draw()
renderer = fig.canvas.get_renderer()
for label, box in (("LEGEND", legA.get_window_extent(renderer)),
                   ("NOTE33", note.get_window_extent(renderer)),
                   ("ZERO_NOTE", zero_note.get_window_extent(renderer))):
    for p in pts:
        cx, cy = point_px(p)
        if rect_circle_hit(box, cx, cy, 8.0):
            problems.append(("BOX_POINT", label, p["id"]))

# 直接ラベルの bbox と散布点（半径 10px）の交差（見た目の被り防止）
for lab in labels:
    bb = lab["t"].get_window_extent(renderer)
    for p in pts:
        cx, cy = point_px(p)
        if rect_circle_hit(bb, cx, cy, 10.0):
            problems.append(("LABEL_POINT", lab["t"].get_text(), p["id"]))

# リーダ線（表示座標の折れ線）が自分以外のラベル bbox（2px 膨張）を貫通しない
for lab in labels:
    poly = a_route(lab)
    for lab2 in labels:
        if lab2 is lab:
            continue
        bb2 = bb_pad(lab2["t"].get_window_extent(renderer), 2.0)
        if poly_hits_box(poly, bb2):
            problems.append(("LEADER_LABEL", lab["t"].get_text(),
                             lab2["t"].get_text()))

# x==33 クラスタの縦引き出し線が他の点（半径 7px）を横切らない
for lab in labels:
    if not lab["group33"]:
        continue
    poly = a_route(lab)
    for p in pts:
        if p is lab["p"]:
            continue
        cx, cy = point_px(p)
        if seg_rect_hit(poly[1][0], poly[1][1], poly[2][0], poly[2][1],
                        Bbox.from_extents(cx - 7, cy - 7, cx + 7, cy + 7)):
            problems.append(("LEADER_POINT33", lab["t"].get_text(),
                             p["id"]))

# A の凡例・注記は A の axes 内、直接ラベルは右へ最大70pxの張り出しを許容
axab = axA.bbox
for name_, bb in [("LEGEND", legA.get_window_extent(renderer)),
                  ("NOTE33", note.get_window_extent(renderer)),
                  ("ZERO_NOTE", zero_note.get_window_extent(renderer))]:
    if (bb.x0 < axab.x0 - 1 or bb.x1 > axab.x1 + 1 or
            bb.y0 < axab.y0 - 1 or bb.y1 > axab.y1 + 1):
        problems.append(("OUT_OF_AXES", name_,
                         tuple(round(v, 1) for v in bb.bounds)))
for lab in labels:
    bb = lab["t"].get_window_extent(renderer)
    if (bb.x0 < axab.x0 - 1 or bb.x1 > axab.x1 + 410 or
            bb.y0 < axab.y0 - 1 or bb.y1 > axab.y1 + 1):
        problems.append(("OUT_OF_AXES", "LABEL",
                         tuple(round(v, 1) for v in bb.bounds)))

# C の棒外テキストが図内（30px 以上内側）に収まること
for t in pct_texts + note_texts:
    bb = t.get_window_extent(renderer)
    if bb.x0 < 30 or bb.x1 > fig_w - 30:
        problems.append(("OUT_OF_C", t.get_text(), round(bb.x1, 1)))


# B の凡例 bbox と B の全線（表示座標の折れ線）が交差しないこと
legB_bb = legB.get_window_extent(renderer)
for cps, pfs in b_lines:
    pts_disp = axB.transData.transform(
        [(x, y) for x, y in zip(cps, pfs) if not math.isnan(y)])
    for k in range(len(pts_disp) - 1):
        if seg_rect_hit(pts_disp[k][0], pts_disp[k][1],
                        pts_disp[k + 1][0], pts_disp[k + 1][1], legB_bb):
            problems.append(("B_LEG_LINE", round(pts_disp[k][0], 1),
                             round(pts_disp[k][1], 1)))
            break

if problems:
    print("SELF-CHECK problems:", len(problems))
    for p in problems:
        print(" ", p)
    raise AssertionError("text layout self-check failed")

print("saved", OUT_PATH, size)
print("games", n_games, "paths", total_paths)
print("A points", len(pts), "labels", len(labels),
      "x33", len(x33), "C xmax", axC.get_xlim()[1])
print("B legend bbox", tuple(round(v, 1) for v in legB_bb.bounds))
print("self-check OK: no overlap / no overflow / box-point OK / B-legend-line OK")
print("DONE fix4_g1")
