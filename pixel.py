#!/usr/bin/env python3
"""Studio-themed pixel banner for Awesome Craft Creative. Original scene, no brand marks."""
import random
from pathlib import Path

random.seed(21)
P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "V": ["101", "101", "101", "101", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.eq{animation:eq .6s steps(2) infinite}
.eq2{animation:eq .7s steps(2) infinite .15s}
.eq3{animation:eq .5s steps(2) infinite .3s}
@keyframes eq{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.35)}}
.film{animation:film 4s steps(8) infinite}
@keyframes film{0%{transform:translateX(0)}100%{transform:translateX(-16px)}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Warm loft wall, dusk
wall = ["#1a1020", "#221428", "#2a1830", "#321c38", "#3a2040", "#422448", "#4a2850"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
# Slightly warmer lower wall
r(0, 28, W, 6, "#3a2430")

# Window, upper left: evening sky (keep clear of the title band on the right)
r(3, 9, 16, 12, "#0f172a")
r(4, 10, 14, 10, "#1e3a5f")
# sunset band
r(4, 16, 14, 2, "#9a3412")
r(4, 18, 14, 2, "#c2410c")
# sun
r(14, 15, 3, 3, "#fbbf24", "glow")
r(15, 16, 1, 1, "#fef3c7", "glow2")
# window frame
r(3, 9, 16, 1, "#7c2d12")
r(3, 20, 16, 1, "#7c2d12")
r(3, 9, 1, 12, "#7c2d12")
r(18, 9, 1, 12, "#7c2d12")
r(10, 9, 1, 12, "#7c2d12")
r(3, 14, 16, 1, "#7c2d12")

# String lights under the title band
for i, x in enumerate(range(4, 96, 5)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#fde68a", "#fdba74", "#fca5a5", "#93c5fd"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Title: CRAFT CREATIVE
title = "CRAFT CREATIVE"
# 15 glyphs * 4 = 60, start at 20
tx, ty = 20, 2


def glyph(ch, x, y, col="#fff7ed"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#fff7ed")

# Easel on the left-centre, with a small original painting
# easel legs
r(26, 26, 1, 5, "#92400e")
r(38, 26, 1, 5, "#78350f")
r(32, 24, 1, 7, "#92400e")
# canvas frame
r(24, 12, 17, 13, "#e7e5e4")
r(25, 13, 15, 11, "#0f172a")
# painting: hills, sun, a tree — original geometric scene
r(25, 13, 15, 5, "#1e3a5f")
r(35, 14, 3, 3, "#fbbf24", "glow")
r(36, 15, 1, 1, "#fef3c7", "glow2")
r(25, 18, 15, 6, "#14532d")
r(25, 20, 15, 4, "#166534")
r(25, 22, 15, 2, "#15803d")
# simple tree
r(29, 17, 1, 4, "#78350f")
r(28, 16, 3, 2, "#16a34a")
r(29, 15, 1, 1, "#22c55e")
# easel tray
r(23, 24, 19, 2, "#a16207")

# Desk across the right
r(44, 24, 53, 2, "#78350f")
r(44, 26, 53, 5, "#3b1c14")
# desk front highlight
r(44, 26, 53, 1, "#9a3412")

# Color palette (a round dish of wells) on the desk
r(46, 20, 13, 5, "#d6d3d1")
r(47, 21, 11, 3, "#e7e5e4")
wells = [
    (48, 21, "#ef4444", "glow"),
    (50, 21, "#f59e0b", "glow2"),
    (52, 21, "#eab308", "glow3"),
    (54, 21, "#22c55e", "glow"),
    (56, 21, "#3b82f6", "glow2"),
    (49, 22, "#8b5cf6", "glow3"),
    (51, 22, "#ec4899", "glow"),
    (53, 22, "#14b8a6", "glow2"),
    (55, 22, "#f8fafc", "glow3"),
]
for x, y, c, cls in wells:
    r(x, y, 2 if False else 1, 1, c, cls)
# brush
r(60, 19, 1, 5, "#a8a29e")
r(60, 18, 1, 1, "#111827")
r(60, 17, 1, 1, "#3b82f6", "pulse")

# Vector curve: a simple bezier-like path in cyan above the desk
# dots and segments, no logo
pts = [(64, 12), (68, 10), (73, 14), (78, 11), (83, 13)]
for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
    # rough pixel line
    steps = max(abs(x2 - x1), abs(y2 - y1))
    for s in range(steps + 1):
        x = x1 + round((x2 - x1) * s / steps)
        y = y1 + round((y2 - y1) * s / steps)
        r(x, y, 1, 1, "#67e8f9")
for x, y in pts:
    r(x, y, 1, 1, "#ecfeff", "pulse")

# Small audio waveform on the right of the desk
wx, wy = 86, 18
r(wx, wy, 11, 6, "#0f172a")
r(wx, wy, 11, 1, "#334155")
r(wx, wy + 5, 11, 1, "#334155")
bars = [2, 4, 3, 5, 2, 4, 3, 5, 2]
for i, h in enumerate(bars):
    cls = ["eq", "eq2", "eq3"][i % 3]
    r(wx + 1 + i, wy + 5 - h, 1, h, "#34d399", cls, extra=f' style="transform-origin:{((wx+1+i)*P)+P/2}px {(wy+5)*P}px"')

# Film strip along the very bottom, with a sliding group
r(0, 30, W, 4, "#0b0f16")
out.append('<g class="film">')
for x in range(0, W + 10, 5):
    # sprocket row
    r(x, 30, 4, 1, "#111827")
    r(x, 30, 1, 1, "#9ca3af")
    r(x + 3, 30, 1, 1, "#9ca3af")
    r(x, 33, 4, 1, "#111827")
    r(x, 33, 1, 1, "#9ca3af")
    r(x + 3, 33, 1, 1, "#9ca3af")
    # frame colour
    col = ["#fb7185", "#fbbf24", "#34d399", "#60a5fa", "#c084fc"][(x // 5) % 5]
    r(x, 31, 4, 2, col)
    r(x + 4, 30, 1, 4, "#0b0f16")
out.append("</g>")

# Status bar just above the film strip
out.append(
    f'<text x="{8}" y="{(H-4)*P-2}" font-family="monospace" font-size="12" fill="#fdba74">'
    f"&gt; open-source creative apps, ready to try"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-creative.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
