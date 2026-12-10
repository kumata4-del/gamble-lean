#!/usr/bin/env python3
"""Shared style + checks for the 4 X-post figures (dataviz skill method).

Colour rules (validated with dataviz validate_palette.js, --pairs all):
  * at most 3 categorical hues coexist in one panel: GROUP = JRA / 公営競技 / 宝くじ・くじ
    {#257de0, #f47230, #00b894} -> all-pairs PASS (worst CVD dE 12.6, normal dE 23.0).
    (the full 6-slot palette FAILS all-pairs: #008a17/#f47230 protan dE 3.6, #f2a600/#f47230 normal dE 12.4)
  * the type inside a group is carried by marker shape (secondary encoding)
  * ordered magnitude (win probability p) uses the single-hue blue sequential ramp
  * text always wears text inks, never the series colour
"""
from __future__ import annotations

import itertools
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"

INK = "#191919"      # primary text
INK2 = "#333333"     # notes / footer
MUTED = "#666666"    # secondary text
GRID = "#e6e6e6"
AXIS = "#bdbdbd"
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
GROUP_COLOR = {"JRA": BLUE, "公営競技": ORANGE, "宝くじ・くじ": GREEN}
SEQ_BLUE = ["#0e3d7e", "#1b64be", "#338ced", "#6aabf1"]  # dark -> light (blue 700/550/400/300)
REF_GRAY = "#8c8c8c"  # reference / "other" series

W, H, DPI = 3840, 2160, 200


def setup() -> str:
    names = {f.name for f in font_manager.fontManager.ttflist}
    for cand in ("Yu Gothic", "BIZ UDPGothic", "Meiryo"):
        if cand in names:
            break
    else:
        raise SystemExit("no Japanese font found")
    plt.rcParams.update({
        "font.family": cand, "axes.unicode_minus": False,
        "font.size": 18, "axes.titlesize": 24, "axes.titleweight": "bold",
        "axes.labelsize": 19, "xtick.labelsize": 17, "ytick.labelsize": 17,
        "legend.fontsize": 17, "text.color": INK, "axes.labelcolor": INK,
        "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": AXIS,
        "axes.linewidth": 1.0, "hatch.linewidth": 1.6,
    })
    return cand


def new_fig():
    return plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor="#ffffff")


def style(ax, grid_axis="both"):
    ax.set_facecolor("#ffffff")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if grid_axis:
        ax.grid(True, axis=grid_axis, color=GRID, lw=1.0, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(length=4, width=1, color=AXIS)


def group_of(game_id: str) -> str:
    if game_id.startswith("jra"):
        return "JRA"
    if game_id.startswith(("boatrace", "keirin", "autorace")):
        return "公営競技"
    return "宝くじ・くじ"


def header(fig, title: str, subtitle: str | None = None):
    fig.text(0.035, 0.965, title, ha="left", va="top", fontsize=32, weight="bold", color=INK)
    if subtitle:
        fig.text(0.035, 0.895, subtitle, ha="left", va="top", fontsize=19, color=MUTED)


def footer(fig, lines: list[str], y0: float = 0.050, step: float = 0.030):
    for i, ln in enumerate(lines):
        fig.text(0.035, y0 - i * step, ln, ha="left", va="top", fontsize=16, color=INK2)


def _texts(fig):
    out = []
    for t in fig.findobj(matplotlib.text.Text):
        if t.get_visible() and t.get_text().strip() and t.get_alpha() in (None, 1, 1.0):
            out.append(t)
    return out


def self_check(fig, margin: float = 20.0) -> list[tuple]:
    """Every text inside the canvas (margin px) and no two texts overlapping."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    items = []
    for t in _texts(fig):
        bb = t.get_window_extent(r)
        if bb.width < 1:
            continue
        items.append((t, bb))
    probs = []
    for t, bb in items:
        if bb.x0 < margin or bb.y0 < margin or bb.x1 > W - margin or bb.y1 > H - margin:
            probs.append(("OUTSIDE", t.get_text()[:40], tuple(round(v) for v in bb.extents)))
    for (t1, b1), (t2, b2) in itertools.combinations(items, 2):
        if b1.overlaps(b2):
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 1.5 and oy > 1.5:
                probs.append(("OVERLAP", t1.get_text()[:30], t2.get_text()[:30]))
    return probs


def save(fig, name: str) -> Path:
    probs = self_check(fig)
    path = OUT / name
    fig.savefig(path, dpi=DPI, facecolor="#ffffff")
    plt.close(fig)
    size = Image.open(path).size
    assert size == (W, H), size
    if probs:
        for p in probs:
            print("  SELF-CHECK", p)
        raise SystemExit(f"self-check failed for {name}: {len(probs)} problem(s)")
    print(f"saved {path.relative_to(ROOT)} {size} self-check ok")
    return path


def fmt_pct(v: float) -> str:
    if v >= 1:
        return f"{v:.1f}%"
    if v >= 0.1:
        return f"{v:.2f}%"
    return f"{v:.2g}%"  # 2 significant digits: 0.0024%, 0.043%, 0.0004%
