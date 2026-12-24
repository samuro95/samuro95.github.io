"""Draw the home page figure: exact flow matching trajectories in 2D.

X_t = (1 - t) Z + t Y, with Z ~ N(0, I) in the plane and Y uniform on six
irregularly placed points. The noise spreads well beyond them. The velocity is known
in closed form, so no network is involved. Each curve starts at a small dot (noise) and is
coloured by the point it reaches.

The banner is wider than tall: the horizontal axis is simply scaled, which amounts
to noise with a larger horizontal variance, so the trajectories remain exact.

Usage: python3 scripts/make_flow_figure.py
"""
import math
from pathlib import Path
from statistics import NormalDist

ATOMS = [(1.85, 0.3), (0.75, 1.2), (-1.75, 0.55), (-0.85, -1.0), (1.05, -1.15), (-0.3, 0.35)]
COLORS = ["#1c4fd8", "#0fa3b1", "#2a9d5c", "#f59f00", "#e5383b", "#b5449c"]
N, STEPS = 380, 500
W, H = 1400, 300
SCALE_X, SCALE_Y = 232, 46


def velocity(x, y, t):
    s = 1 - t
    logs = [-((x - t * a) ** 2 + (y - t * b) ** 2) / (2 * s * s) for a, b in ATOMS]
    m = max(logs)
    p = [math.exp(l - m) for l in logs]
    total = sum(p)
    return ((sum(q * a for q, (a, _) in zip(p, ATOMS)) / total - x) / s,
            (sum(q * b for q, (_, b) in zip(p, ATOMS)) / total - y) / s)


def trajectory(x, y):
    # Time grid refined near t = 1, where the velocity becomes stiff.
    ts = [1 - (1 - k / STEPS) ** 2 for k in range(STEPS)]
    pts = [(0.0, x, y)]
    for a, b in zip(ts, ts[1:]):
        h = b - a
        u, v = velocity(x, y, a)
        u, v = velocity(x + h * u / 2, y + h * v / 2, a + h / 2)
        x, y = x + h * u, y + h * v
        pts.append((b, x, y))
    return pts


def project(x, y):
    return f"{W / 2 + x * SCALE_X:.1f} {H / 2 - y * SCALE_Y:.1f}"


lines, starts = [[] for _ in ATOMS], [[] for _ in ATOMS]
# Low-discrepancy (R2) sequence mapped to Gaussian quantiles: irregular, but
# without the clumps of independent draws.
gauss, g = NormalDist().inv_cdf, 1.32471795724474602596
for i in range(1, N + 1):
    x, y = gauss((0.5 + i / g) % 1), gauss((0.5 + i / g ** 2) % 1)
    if abs(x) * SCALE_X > W / 2 - 10 or abs(y) * SCALE_Y > H / 2 - 5:
        continue  # starts outside the picture
    pts = trajectory(x, y)
    _, x, y = pts[-1]
    dest = min(range(6), key=lambda j: math.dist(ATOMS[j], (x, y)))
    keep, last = [], -1
    for t, x, y in pts + [(1.0, *ATOMS[dest])]:
        if t - last >= 0.02 or t == 1.0:
            keep.append(project(x, y))
            last = t
    lines[dest].append("M" + "L".join(keep))
    starts[dest].append(f"M{keep[0]}h0")

# Lines are dense near their data point and fade out towards the noise.
defs, groups = [], []
for j, atom in enumerate(ATOMS):
    c = COLORS[j]
    x, y = project(*atom).split()
    defs.append(f'<radialGradient id="g{j}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" '
                f'gradientTransform="translate({x} {y}) scale({2.1 * SCALE_X:.0f} {2.1 * SCALE_Y:.0f})">'
                f'<stop stop-color="{c}" stop-opacity=".85"/>'
                f'<stop offset="1" stop-color="{c}" stop-opacity=".22"/></radialGradient>')
    groups.append(f'<path stroke="url(#g{j})" d="{"".join(lines[j])}"/>')
    groups.append(f'<path stroke="{c}" stroke-opacity=".75" stroke-width="2.6" d="{"".join(starts[j])}"/>')
for j, atom in enumerate(ATOMS):
    spot = f'd="M{project(*atom)}h0"'
    groups.append(f'<path stroke="#fff" stroke-width="19" {spot}/>')
    groups.append(f'<path stroke="{COLORS[j]}" stroke-width="14" {spot}/>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
       f'preserveAspectRatio="none" fill="none" stroke-width=".9" stroke-linecap="round" stroke-linejoin="round">\n'
       '<style>path{vector-effect:non-scaling-stroke}</style>\n'
       f'<defs>{"".join(defs)}</defs>\n'
       + "\n".join(groups) + '\n</svg>\n')
out = Path(__file__).resolve().parent.parent / "assets/media/flow.svg"
out.write_text(svg)
print(out, len(svg), [len(p) for p in lines])
