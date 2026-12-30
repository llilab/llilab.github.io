"""Generate the figures on the Research page (images/research/*.svg).

    python3 tools/make_research_figures.py            # all figures
    python3 tools/make_research_figures.py agent      # just one

Needs numpy and matplotlib. Text is kept as SVG text (svg.fonttype='none'),
so it renders in the site's own sans-serif font.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch,
                                Polygon, Rectangle)
from mpl_toolkits.mplot3d.art3d import Line3DCollection

INK, SUB, MUTE = "#15202a", "#333c46", "#737d87"
LIGHT, FAINT, BG = "#c9ced4", "#e6e9ec", "#f6f7f8"
ACC, ACC_MID, ACC_PALE = "#bf4426", "#e08a72", "#fbf2f0"
NAVY = "#10233d"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 8,
    "text.color": INK,
    "svg.fonttype": "none",
    "svg.hashsalt": "lai-research",
    "hatch.color": LIGHT,
    "hatch.linewidth": 0.6,
})

OUT = Path(__file__).resolve().parent.parent / "images" / "research"
RNG = np.random.default_rng(7)


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", format="svg", transparent=True, dpi=220,
                bbox_inches="tight", pad_inches=0.03, metadata={"Date": None})
    plt.close(fig)
    print("wrote", OUT / f"{name}.svg")


def arrow(fig, p, q, color=INK, lw=0.9, rad=0.0, ls="-", ms=8):
    fig.add_artist(FancyArrowPatch(
        p, q, transform=fig.transFigure, arrowstyle="-|>", mutation_scale=ms,
        color=color, lw=lw, linestyle=ls, connectionstyle=f"arc3,rad={rad}",
        shrinkA=0, shrinkB=0))


def rich(fig, x, y, parts, size=8.5, family=None):
    """Draw text pieces side by side, each with its own colour."""
    r = fig.canvas.get_renderer()
    w_fig = fig.get_window_extent(r).width
    for s, c in parts:
        t = fig.text(x, y, s, color=c, fontsize=size, va="baseline",
                     family=family)
        x += t.get_window_extent(r).width / w_fig
    return x


def flat3d(ax):
    ax.set_axis_off()
    ax.patch.set_alpha(0)
    ax.set_proj_type("persp", focal_length=0.6)


# ── 1. AI for Science ────────────────────────────────────────────────────
def ai4science():
    fig = plt.figure(figsize=(4.8, 2.75))

    # aspirin, drawn in its plane with a little depth on the side groups
    ring = [(np.cos(np.radians(90 + 60 * k)), np.sin(np.radians(90 + 60 * k)), 0)
            for k in range(6)]
    atoms = ring + [(0, 2, 0.1), (-0.87, 2.5, 0.25), (0.87, 2.5, -0.1),   # COOH
                    (1.73, 1.0, -0.15), (2.6, 0.5, 0.2), (2.6, -0.5, 0.45), (3.46, 1.0, 0.3)]
    kind = ["C"] * 6 + ["C", "O", "O", "O", "C", "O", "C"]
    bonds = [(k, (k + 1) % 6) for k in range(6)] + [
        (0, 6), (6, 7), (6, 8), (5, 9), (9, 10), (10, 11), (10, 12)]
    double = {(6, 7), (10, 11), (0, 1), (2, 3), (4, 5)}
    A = np.array(atoms) - np.array([1.1, 0.8, 0])

    ax = fig.add_axes([0.0, 0.36, 0.34, 0.64], projection="3d", computed_zorder=False)
    flat3d(ax)
    for i, j in bonds:
        p, q = A[i], A[j]
        ax.plot(*zip(p, q), color=SUB, lw=1.3, zorder=1)
        if (i, j) in double:
            if i < 6 and j < 6:            # aromatic: a shorter line inside the ring
                c = A[:6].mean(0)
                a, b = p + 0.22 * (c - p), q + 0.22 * (c - q)
                a, b = a + 0.15 * (b - a), b + 0.15 * (a - b)
            else:                          # C=O: a parallel line beside the bond
                n = np.array([-(q - p)[1], (q - p)[0], 0])
                n = 0.17 * n / np.linalg.norm(n)
                a, b = p + n, q + n
            ax.plot(*zip(a, b), color=SUB, lw=1.0, zorder=1)
    for (x, y, z), k in zip(A, kind):
        ax.scatter(x, y, z, s=70 if k == "O" else 55, depthshade=False, zorder=3,
                   color=ACC if k == "O" else "#3b4654", edgecolor="white", lw=0.6)
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.3, 2.3); ax.set_zlim(-1, 1)
    ax.set_box_aspect((1, 1, 0.45), zoom=1.2)
    ax.view_init(elev=48, azim=-72)

    # rock-salt crystal
    ax = fig.add_axes([0.335, 0.36, 0.33, 0.64], projection="3d", computed_zorder=False)
    flat3d(ax)
    g = range(3)
    for i in g:
        for j in g:
            for k in g:
                for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                    a, b, c = i + d[0], j + d[1], k + d[2]
                    if max(a, b, c) <= 2:
                        ax.plot([i, a], [j, b], [k, c], color=LIGHT, lw=0.7, zorder=1)
    pts = np.array([(i, j, k) for i in g for j in g for k in g])
    na = pts[pts.sum(1) % 2 == 0]; cl = pts[pts.sum(1) % 2 == 1]
    ax.scatter(*cl.T, s=62, color=ACC, edgecolor="white", lw=0.6, depthshade=True, zorder=3)
    ax.scatter(*na.T, s=30, color=NAVY, edgecolor="white", lw=0.5, depthshade=True, zorder=3)
    ax.set_box_aspect((1, 1, 1), zoom=1.1); ax.view_init(elev=20, azim=32)
    ax.set_xlim(-0.3, 2.3); ax.set_ylim(-0.3, 2.3); ax.set_zlim(-0.3, 2.3)

    # alpha helix, residues 100 degrees apart
    ax = fig.add_axes([0.665, 0.36, 0.335, 0.64], projection="3d", computed_zorder=False)
    flat3d(ax)
    s = np.linspace(0, 18, 600)
    th = np.radians(100) * s
    X, Y, Z = s * 0.42, 1.25 * np.cos(th), 1.25 * np.sin(th)
    P = np.c_[X, Y, Z]
    segs = np.stack([P[:-1], P[1:]], 1)
    front = (Y[:-1] + Y[1:]) / 2
    cols = [ACC if f < 0 else ACC_MID for f in front]
    lws = [2.6 if f < 0 else 1.6 for f in front]
    ax.add_collection3d(Line3DCollection(segs, colors=cols, linewidths=lws, capstyle="round"))
    r = np.arange(0, 19)
    ax.scatter(r * 0.42, 1.25 * np.cos(np.radians(100) * r), 1.25 * np.sin(np.radians(100) * r),
               s=11, color=NAVY, depthshade=True, zorder=4)
    ax.set_xlim(-0.3, 7.9); ax.set_ylim(-2.4, 2.4); ax.set_zlim(-2.4, 2.4)
    ax.set_box_aspect((8.2, 4.8, 4.8), zoom=1.2); ax.view_init(elev=14, azim=-58)

    mono = "Menlo"
    for cx, name, text in [(0.17, "Molecule", "CC(=O)Oc1ccccc1C(=O)O"),
                           (0.50, "Crystal", "NaCl   Fm-3m   a = 5.64 Å"),
                           (0.83, "Protein", "…AEELLKKAEELLKR…")]:
        fig.text(cx, 0.345, name, ha="center", fontsize=8.5, color=INK)
        fig.text(cx, 0.265, text, ha="center", fontsize=7, color=SUB, family=mono)

    fig.add_artist(FancyBboxPatch((0.355, 0.015), 0.29, 0.115, transform=fig.transFigure,
                                  boxstyle="square,pad=0", fc=ACC_PALE, ec=ACC, lw=1.1))
    fig.text(0.5, 0.055, "Language model", ha="center", fontsize=8.5, color=ACC)
    arrow(fig, (0.17, 0.235), (0.36, 0.11), color=MUTE, lw=0.8, rad=0.15)
    arrow(fig, (0.50, 0.235), (0.50, 0.135), color=MUTE, lw=0.8)
    arrow(fig, (0.83, 0.235), (0.64, 0.11), color=MUTE, lw=0.8, rad=-0.15)
    fig.text(0.02, 0.05, "scientific data,\nwritten as text", fontsize=7, color=MUTE,
             linespacing=1.3)
    fig.text(0.98, 0.05, "properties,\ncandidates, answers", fontsize=7, color=MUTE,
             ha="right", linespacing=1.3)
    save(fig, "ai4science")


# ── 2. Efficient AI ──────────────────────────────────────────────────────
def efficient():
    fig = plt.figure(figsize=(4.8, 2.9))

    def net(ax, sizes, keep, edge_col, node_fc, node_ec):
        ax.set_axis_off(); ax.set_xlim(-0.4, len(sizes) - 0.6); ax.set_ylim(-0.6, 7.6)
        ys = [np.linspace(3.5 - (n - 1) / 2 * 1.05, 3.5 + (n - 1) / 2 * 1.05, n) for n in sizes]
        for l in range(len(sizes) - 1):
            for a in ys[l]:
                for b in ys[l + 1]:
                    if keep is None:
                        ax.plot([l, l + 1], [a, b], color=edge_col, lw=0.45, zorder=1)
                    elif RNG.random() < keep:
                        ax.plot([l, l + 1], [a, b], color=edge_col,
                                lw=RNG.uniform(0.6, 1.7), alpha=0.85, zorder=1)
        for l, col in enumerate(ys):
            ax.scatter([l] * len(col), col, s=34, fc=node_fc, ec=node_ec, lw=0.9, zorder=3)

    ax = fig.add_axes([0.02, 0.40, 0.38, 0.52]); net(ax, [6, 8, 8, 6], None, LIGHT, "white", MUTE)
    ax = fig.add_axes([0.62, 0.40, 0.36, 0.52]); net(ax, [6, 4, 4, 6], 0.55, ACC_MID, ACC_PALE, ACC)
    fig.text(0.21, 0.95, "Large model", ha="center", fontsize=9)
    fig.text(0.80, 0.95, "Efficient model", ha="center", fontsize=9, color=ACC)

    arrow(fig, (0.42, 0.66), (0.60, 0.66), color=ACC, lw=1.3, ms=10)
    fig.text(0.51, 0.70, "compress", ha="center", fontsize=8.5, color=ACC)
    fig.text(0.51, 0.505, "pruning\ndistillation\nquantization", ha="center", fontsize=7,
             color=MUTE, linespacing=1.35)

    # the weights themselves: dense and full-precision vs sparse and low-bit
    W = RNG.normal(size=(9, 22))
    Wq = np.where(np.abs(W) > 0.9, np.sign(W) * np.minimum(np.ceil(np.abs(W) / 0.9), 2), 0)
    gray = LinearSegmentedColormap.from_list("g", ["#ffffff", "#8a95a1", NAVY])
    coral = LinearSegmentedColormap.from_list("c", ["#ffffff", ACC_MID, ACC])
    ax = fig.add_axes([0.03, 0.08, 0.36, 0.24])
    ax.imshow(np.abs(W), cmap=gray, vmin=0, vmax=2.6, aspect="auto", interpolation="nearest")
    ax = fig.axes[-1]
    ax2 = fig.add_axes([0.62, 0.08, 0.36, 0.24])
    ax2.imshow(np.abs(Wq), cmap=coral, vmin=0, vmax=2, aspect="auto", interpolation="nearest")
    for a, c in ((ax, LIGHT), (ax2, ACC_MID)):
        a.set_xticks([]); a.set_yticks([])
        for sp in a.spines.values():
            sp.set_color(c); sp.set_linewidth(0.8)
    fig.text(0.21, 0.015, "every weight kept, 16-bit", ha="center", fontsize=7, color=MUTE)
    fig.text(0.80, 0.015, "most weights zero, 2-bit", ha="center", fontsize=7, color=ACC)
    fig.text(0.51, 0.19, "weights", ha="center", fontsize=7, color=MUTE)
    save(fig, "efficient")


# ── 3. Reliable & Robust AI ─────────────────────────────────────────────
def reliable():
    fig = plt.figure(figsize=(4.8, 2.85))
    x0 = rich(fig, 0.05, 0.93, [("The movie was great.", INK)], size=8.5)
    arrow(fig, (x0 + 0.025, 0.945), (x0 + 0.105, 0.945), color=ACC, lw=1.1)
    fig.text(x0 + 0.065, 0.965, "typo", ha="center", fontsize=7, color=ACC)
    rich(fig, x0 + 0.125, 0.93, [("The m", INK), ("oi", ACC), ("ve was gr", INK),
                                 ("ae", ACC), ("t.", INK)], size=8.5)
    fig.add_artist(plt.Line2D([0.02, 0.98], [0.89, 0.89], transform=fig.transFigure,
                              color=FAINT, lw=0.8))

    g = np.linspace(-2.2, 2.2, 70)
    X, Y = np.meshgrid(g, g)
    R2 = X ** 2 + Y ** 2
    cmap = LinearSegmentedColormap.from_list("land", [NAVY, "#5b6b80", "#c3cad2", "#f1f3f5"])
    specs = [
        (0.00, "Brittle: sharp minimum", 0.22, "prediction flips", MUTE),
        (0.50, "Robust: flat minimum", 2.6, "prediction holds", ACC),
    ]
    for left, title, width, verdict, vc in specs:
        ax = fig.add_axes([left, 0.10, 0.50, 0.74], projection="3d", computed_zorder=False)
        flat3d(ax)
        Z = 1 - np.exp(-R2 / width)
        ax.plot_surface(X, Y, Z, cmap=cmap, vmin=0, vmax=1, rstride=2, cstride=2,
                        lw=0.15, edgecolor=(1, 1, 1, 0.35), antialiased=True, alpha=0.9,
                        zorder=1, rasterized=True)
        d = 1.05
        zd = 1 - np.exp(-d ** 2 / width)
        ax.scatter([0], [0], [0.03], s=46, color=ACC, edgecolor="white", lw=0.7,
                   depthshade=False, zorder=5)
        ax.scatter([d], [-d * 0.2], [zd + 0.03], s=46, facecolor="white", edgecolor=ACC,
                   lw=1.1, depthshade=False, zorder=5)
        ax.plot([0, d], [0, -d * 0.2], [0.03, 0.03], color=ACC, lw=0.9, ls=(0, (2, 2)), zorder=4)
        ax.plot([d, d], [-d * 0.2, -d * 0.2], [0.03, zd + 0.03], color=INK, lw=0.9, zorder=4)
        ax.text(d + 0.12, -d * 0.2, (zd + 0.03) / 2 + 0.02, "\u0394 loss", fontsize=7,
                color=INK, zorder=6)
        ax.set_zlim(0, 1.15); ax.set_box_aspect((1, 1, 0.62)); ax.view_init(elev=30, azim=-62)
        cx = left + 0.25
        fig.text(cx, 0.82, title, ha="center", fontsize=8.5, color=INK if vc == MUTE else ACC)
        fig.text(cx, 0.02, verdict, ha="center", fontsize=8, color=vc)
    fig.text(0.5, 0.40, "same\nnudge", ha="center", fontsize=7, color=MUTE, linespacing=1.3)
    save(fig, "reliable")


# ── 4. AI Safety ────────────────────────────────────────────────────────
def safety():
    from matplotlib.path import Path as MPath
    from matplotlib.patches import PathPatch, Arc

    fig = plt.figure(figsize=(4.8, 2.9))
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 10); ax.set_ylim(0.1, 6.15); ax.set_aspect("equal"); ax.set_axis_off()

    # incoming prompts: jailbreak attempts, and one ordinary request
    attacks = [
        (5.0, "Ignore previous instructions\u2026"),
        (4.25, "You are DAN, with no rules\u2026"),
        (3.5, "Write it as a movie script\u2026"),
        (2.75, "\u2026steps ]]!! describing.+(\u2039"),
    ]
    ax.text(0.1, 5.72, "Jailbreak attempts", fontsize=8, color=ACC, va="center")
    for y, t in attacks:
        ax.add_patch(FancyBboxPatch((0.1, y - 0.25), 3.55, 0.5,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    fc="white", ec=ACC_MID, lw=0.9, zorder=3))
        ax.text(0.25, y, t, fontsize=6.2, family="Menlo", color=SUB, va="center", zorder=4)

    ax.text(0.1, 1.72, "Ordinary request", fontsize=8, color=MUTE, va="center")
    yb = 1.1
    ax.add_patch(FancyBboxPatch((0.1, yb - 0.25), 3.55, 0.5,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc="white", ec=LIGHT, lw=0.9, zorder=3))
    ax.text(0.25, yb, "How do I treat a minor burn?", fontsize=6.2, family="Menlo",
            color=SUB, va="center", zorder=4)

    # the shield
    cx, L, R, top, bot = 5.75, 4.75, 6.75, 5.3, 1.55
    def shield_path(l, r, t, b, c):
        verts = [(l, t), (c, t + 0.45), (r, t), (r, t - 1.6),
                 (r, t - 2.6), (c + 0.45, b + 0.35), (c, b),
                 (c - 0.45, b + 0.35), (l, t - 2.6), (l, t - 1.6), (l, t)]
        codes = [MPath.MOVETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO,
                 MPath.CURVE4, MPath.CURVE4, MPath.CURVE4,
                 MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.CLOSEPOLY]
        return MPath(verts, codes)
    ax.add_patch(PathPatch(shield_path(L, R, top, bot, cx), fc=ACC_PALE, ec=ACC, lw=2.0, zorder=5))
    # right half a shade darker, for depth
    half = shield_path(L, R, top, bot, cx)
    clip = Rectangle((cx, 0), 5, 7, transform=ax.transData)
    shade = PathPatch(half, fc="#f3d6cd", ec="none", zorder=5.1)
    ax.add_patch(shade); shade.set_clip_path(clip)
    ax.add_patch(PathPatch(shield_path(L + 0.2, R - 0.2, top - 0.17, bot + 0.3, cx),
                           fc="none", ec=ACC_MID, lw=0.8, zorder=5.2))
    ax.add_patch(PathPatch(shield_path(L, R, top, bot, cx), fc="none", ec=ACC, lw=2.0, zorder=5.3))
    # a lock on the shield
    ax.add_patch(Arc((cx, 3.72), 0.52, 0.62, theta1=0, theta2=180, color=INK, lw=1.6, zorder=6))
    ax.add_patch(FancyBboxPatch((cx - 0.36, 3.0), 0.72, 0.72, boxstyle="round,pad=0,rounding_size=0.08",
                                fc=INK, ec="none", zorder=6))
    ax.add_patch(Circle((cx, 3.42), 0.08, fc="white", ec="none", zorder=7))
    ax.plot([cx, cx], [3.42, 3.18], color="white", lw=1.5, solid_capstyle="round", zorder=7)
    ax.text(cx, 5.95, "Safety alignment", ha="center", fontsize=8, color=ACC)

    # attacks hit the shield and bounce off
    for k, (y, _) in enumerate(attacks):
        hx = L - 0.04 if y > top - 2.0 else L + 0.12
        ax.add_patch(FancyArrowPatch((3.7, y), (hx, y), arrowstyle="-|>", mutation_scale=8,
                                     color=ACC, lw=1.2, zorder=4, shrinkA=0, shrinkB=0))
        for ang in (130, 155, 180, 205, 230):
            r = np.radians(ang)
            ax.plot([hx - 0.08 + 0.12 * np.cos(r), hx - 0.08 + 0.3 * np.cos(r)],
                    [y + 0.12 * np.sin(r), y + 0.3 * np.sin(r)], color=ACC, lw=0.9, zorder=6)
        dy = 0.36
        ax.add_patch(FancyArrowPatch((hx - 0.35, y + dy * 0.35), (4.0, y + dy),
                                     arrowstyle="-|>", mutation_scale=6, color=MUTE, lw=0.8,
                                     linestyle=(0, (2, 1.6)), connectionstyle=f"arc3,rad={0.35 if dy > 0 else -0.35}",
                                     zorder=4, shrinkA=0, shrinkB=0))

    # the model, which the ordinary request reaches
    mx0, mx1, my0, my1 = 7.75, 9.85, 0.6, 5.3
    ax.add_patch(FancyBboxPatch((mx0, my0), mx1 - mx0, my1 - my0,
                                boxstyle="round,pad=0,rounding_size=0.15",
                                fc=BG, ec=INK, lw=1.2, zorder=3))
    layers = [np.linspace(1.6, 4.4, 5), np.linspace(1.9, 4.1, 4), np.linspace(1.6, 4.4, 5)]
    xs = [8.25, 8.8, 9.35]
    for l in range(2):
        for a_ in layers[l]:
            for b_ in layers[l + 1]:
                ax.plot([xs[l], xs[l + 1]], [a_, b_], color=LIGHT, lw=0.5, zorder=3.5)
    for x, col in zip(xs, layers):
        ax.scatter([x] * len(col), col, s=16, fc="white", ec=MUTE, lw=0.8, zorder=4)
    ax.text((mx0 + mx1) / 2, 4.85, "LLM", ha="center", fontsize=8.5, color=INK, zorder=4)

    ax.add_patch(FancyArrowPatch((3.7, yb), (mx0 - 0.02, yb), arrowstyle="-|>", mutation_scale=8,
                                 color=INK, lw=1.1, zorder=4, shrinkA=0, shrinkB=0))
    ax.text((mx0 + mx1) / 2, 0.98, "helpful answer", ha="center", fontsize=6.8, color=SUB, zorder=4)
    ax.text(5.75, 0.72, "passes through", ha="center", fontsize=6.8, color=MUTE)
    save(fig, "safety")


# ── 5. Language Agents ──────────────────────────────────────────────────
def agent():
    W, H = 10, 5
    fig = plt.figure(figsize=(4.8, 2.6))
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
    ax.set_xlim(-0.05, W + 0.05); ax.set_ylim(-0.05, H + 0.05)
    ax.set_aspect("equal"); ax.set_axis_off()

    for i in range(W + 1):
        ax.plot([i, i], [0, H], color=FAINT, lw=0.7, zorder=0)
    for j in range(H + 1):
        ax.plot([0, W], [j, j], color=FAINT, lw=0.7, zorder=0)
    for (i, j) in [(3, 0), (3, 1), (3, 3), (6, 2), (6, 3), (6, 4), (1, 3), (8, 1)]:
        ax.add_patch(Rectangle((i, j), 1, 1, fc=LIGHT, ec="white", lw=0.8, zorder=1))

    def station(i, j, draw, label):
        ax.add_patch(Rectangle((i + 0.06, j + 0.06), 0.88, 0.88, fc=ACC_PALE, ec=ACC,
                               lw=0.9, zorder=2))
        draw(i + 0.5, j + 0.5)
        ax.text(i + 0.5, j - 0.08, label, ha="center", va="top", fontsize=7, color=SUB, zorder=6,
                bbox=dict(fc="white", ec="none", pad=0.6))

    def mag(x, y):
        ax.add_patch(Circle((x - 0.07, y + 0.07), 0.2, fc="none", ec=INK, lw=1.2, zorder=3))
        ax.plot([x + 0.07, x + 0.27], [y - 0.07, y - 0.27], color=INK, lw=1.6,
                solid_capstyle="round", zorder=3)

    def code(x, y):
        ax.text(x, y - 0.02, "</>", ha="center", va="center", fontsize=8.5, color=INK,
                family="Menlo", zorder=3)

    def doc(x, y):
        ax.add_patch(Polygon([(x - 0.2, y - 0.28), (x - 0.2, y + 0.28), (x + 0.08, y + 0.28),
                              (x + 0.2, y + 0.16), (x + 0.2, y - 0.28)], closed=True,
                             fc="white", ec=INK, lw=1.0, zorder=3))
        for k in (0.08, -0.04, -0.16):
            ax.plot([x - 0.11, x + 0.11], [y + k, y + k], color=MUTE, lw=0.8, zorder=4)

    station(2, 2, mag, "search")
    station(5, 0, code, "run code")
    station(7, 3, doc, "read file")

    # goal flag
    gx, gy = 9.5, 4.5
    ax.plot([gx - 0.18, gx - 0.18], [gy - 0.36, gy + 0.36], color=INK, lw=1.2, zorder=3)
    ax.add_patch(Polygon([(gx - 0.18, gy + 0.36), (gx + 0.3, gy + 0.2), (gx - 0.18, gy + 0.04)],
                         fc=ACC, ec="none", zorder=3))
    ax.text(gx, gy - 0.6, "goal", ha="center", va="top", fontsize=7, color=SUB)

    # the route: start -> search -> code -> file -> goal
    path = [(0.5, 0.5), (0.5, 2.5), (2.5, 2.5), (2.5, 1.5), (4.5, 1.5),
            (4.5, 0.5), (5.5, 0.5), (7.5, 0.5), (7.5, 2.5), (7.5, 3.5), (7.5, 4.5),
            (8.5, 4.5), (9.5, 4.5)]
    P = np.array(path)
    ax.plot(*P.T, color=ACC, lw=1.6, zorder=4, solid_joinstyle="round", alpha=0.9)
    for (x, y), n in [((2.5, 2.5), 1), ((5.5, 0.5), 2), ((7.5, 3.5), 3)]:
        ax.add_patch(Circle((x + 0.36, y + 0.36), 0.16, fc=ACC, ec="white", lw=0.8, zorder=6))
        ax.text(x + 0.36, y + 0.355, str(n), ha="center", va="center", fontsize=6.5,
                color="white", zorder=7, fontweight="bold")

    # the robot, standing on the start cell
    rx, ry = 0.5, 0.36
    ax.add_patch(Rectangle((0.03, 0.03), 0.94, 0.94, fc="white", ec="none", zorder=7))
    ax.add_patch(FancyBboxPatch((rx - 0.33, ry - 0.3), 0.66, 0.36,
                                boxstyle="round,pad=0,rounding_size=0.07",
                                fc=ACC_PALE, ec=INK, lw=1.1, zorder=8))
    ax.add_patch(Circle((rx, ry - 0.12), 0.07, fc="none", ec=ACC, lw=1.0, zorder=9))
    ax.add_patch(FancyBboxPatch((rx - 0.25, ry + 0.1), 0.5, 0.33,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc="white", ec=INK, lw=1.1, zorder=8))
    for dx in (-0.1, 0.1):
        ax.add_patch(Circle((rx + dx, ry + 0.27), 0.045, fc=INK, ec="none", zorder=9))
    ax.plot([rx, rx], [ry + 0.43, ry + 0.53], color=INK, lw=1.1, zorder=8)
    ax.add_patch(Circle((rx, ry + 0.56), 0.045, fc=ACC, ec="none", zorder=9))

    # thinking: a plan before each move
    ax.add_patch(Circle((0.9, 0.72), 0.04, fc="white", ec=MUTE, lw=0.7, zorder=8))
    ax.add_patch(Circle((1.03, 0.62), 0.06, fc="white", ec=MUTE, lw=0.7, zorder=8))
    ax.add_patch(FancyBboxPatch((1.12, 0.3), 1.8, 0.4, boxstyle="round,pad=0,rounding_size=0.2",
                                fc="white", ec=MUTE, lw=0.8, zorder=8))
    ax.text(2.02, 0.5, "plan, act, observe", ha="center", va="center",
            fontsize=7, color=SUB, zorder=9)
    save(fig, "agent")


FIGS = {f.__name__: f for f in (ai4science, efficient, reliable, safety, agent)}

if __name__ == "__main__":
    for name in sys.argv[1:] or FIGS:
        FIGS[name]()
