"""The plants and rocks of the land, made for the game.

  python build/land/flora.py <out dir>          (needs: pip install bpy pillow numpy)
  node build/land/pack.mjs <out dir>            writes render/flora.data.js

Each is a real little model: a trunk and limbs of tapering tubes, and cards of
foliage off one sheet of leaves drawn here (leaf_sheet). The game draws that
model close to. Further off it draws a picture of a fuller one (three times the
foliage), taken here by Cycles from four sides at four heights: its colour with
the shade its own leaves throw into it, and which way it faces, so the battle's
own sun lights it.

Model frame: metres, y up, foot at the origin.
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
CELL = 128                     # a picture's side, pixels; a species has 4 x 4 of them
ELEV = [6, 30, 56, 84]         # how high each row looks from, degrees
# Its own shade darkens a crown by about a third; the battle's sky light would do it again.
GAIN = dict(rock=1.15, rocks=1.15, snag=1.2, palm=1.12, palm2=1.12, dune=1.2, meadow=1.25, fern=1.05)
SLOTS = ['palm', 'palm2', 'jungle', 'jungle2', 'fern', 'groveT', 'pine', 'oak',
         'hedge', 'groveM', 'rock', 'snag', 'dune', 'meadow', 'scrubT', 'rocks']


# ---------------------------------------------------------------- the leaves --
def leaf(d, x, y, a, L, W, col, bend=0.0, ss=1):
    """One leaf: a pointed blade from (x, y) along `a`, lit along one side of its rib."""
    n = 7
    pts, mid = [], []
    px, py, ang = x, y, a
    for i in range(n + 1):
        t = i / n
        mid.append((px, py, ang, W * math.sin(math.pi * min(1, t * 0.92 + 0.08)) ** 0.8 * (1 - t * 0.25)))
        px += math.cos(ang) * L / n
        py += math.sin(ang) * L / n
        ang += bend / n
    l = [(p[0] - math.sin(p[2]) * p[3] / 2, p[1] + math.cos(p[2]) * p[3] / 2) for p in mid]
    r = [(p[0] + math.sin(p[2]) * p[3] / 2, p[1] - math.cos(p[2]) * p[3] / 2) for p in mid]
    m = [(p[0], p[1]) for p in mid]
    c1 = tuple(int(min(255, c * 1.13)) for c in col)
    c2 = tuple(int(c * 0.80) for c in col)
    d.polygon(l + m[::-1], fill=c1 + (255,))
    d.polygon(r + m[::-1], fill=c2 + (255,))


def tone(rng, base, v=0.16, warm=0.10):
    k = 1 + rng.normal() * v * 0.6
    w = rng.normal() * warm
    return tuple(int(np.clip(c * k * f, 4, 250)) for c, f in zip(base, (1 + w, 1, 1 - w)))


def sheet(w, h, fn, seed, ss=3):
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), w * ss, h * ss, np.random.default_rng(seed), ss)
    return im.resize((w, h), Image.LANCZOS)


def frond(base, dead=0.0):
    def f(d, w, h, rng, ss):
        # Foot of the rib at the bottom, tip at the top.
        n = 74
        for i in range(n):
            t = i / (n - 1)
            y = h * (0.97 - t * 0.90)
            half = w * 0.47 * (math.sin(math.pi * min(1, 0.16 + t * 0.80)) ** 0.62) * (0.96 + rng.normal() * 0.05)
            for s in (-1, 1):
                if rng.random() < dead * 0.4: continue
                a = -math.pi / 2 + s * (1.18 - 0.62 * t + rng.normal() * 0.05)
                leaf(d, w / 2, y, a, half / max(0.5, abs(math.cos(a))) * (0.94 + rng.random() * 0.08),
                     w * 0.021, tone(rng, base), bend=s * (0.10 + 0.28 * rng.random()))
        rib = tuple(int(c * 1.25) for c in base)
        d.line([(w / 2, h * 0.995), (w / 2, h * 0.07)], fill=rib + (255,), width=int(w * 0.016))
    return f


def spray(base, L, W, n, twig=(74, 62, 48), droop=0.0, twigs=9):
    """A bough's end seen flat: twigs fanning up from the bottom middle, leafed all along."""
    def f(d, w, h, rng, ss):
        lines = []
        for i in range(twigs):
            a = -math.pi / 2 + (i / (twigs - 1) - 0.5) * 2.7 + rng.normal() * 0.08
            R = h * (0.60 + 0.30 * rng.random()) * (0.62 + 0.38 * math.cos((a + math.pi / 2) * 0.72))
            x, y = w / 2, h * 0.86
            pts = [(x, y)]
            for k in range(8):
                x += math.cos(a) * R / 8
                y += math.sin(a) * R / 8
                a += rng.normal() * 0.13
                pts.append((x, y))
            lines.append(pts)
            d.line(pts, fill=twig + (255,), width=max(1, int(w * 0.006)))
        todo = []
        for pts in lines:
            for _ in range(n // twigs):
                k = rng.random() ** 0.75 * (len(pts) - 1.001)
                i = int(k); u = k - i
                x = pts[i][0] * (1 - u) + pts[i + 1][0] * u
                y = pts[i][1] * (1 - u) + pts[i + 1][1] * u
                a = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])
                todo.append((x, y, a + rng.choice([-1, 1]) * (0.35 + rng.random() * 0.9)))
        rng.shuffle(todo)
        for j, (x, y, a) in enumerate(todo):
            # The undermost are drawn first, and are in the shade of the rest.
            k = 0.55 + 0.5 * j / len(todo)
            c = tuple(int(v * k) for v in tone(rng, base))
            leaf(d, x, y, a, w * L * (0.75 + rng.random() * 0.5), w * W * (0.8 + rng.random() * 0.4), c, bend=rng.normal() * 0.3)
    return f


def needles(base):
    def f(d, w, h, rng, ss):
        def twig(x, y, a, R, k):
            n = 16
            for i in range(n):
                t = i / n
                px, py = x + math.cos(a) * R * t, y + math.sin(a) * R * t
                for s in (-1, 1):
                    for q in range(3):
                        c = tuple(int(v * k * (0.75 + 0.4 * rng.random())) for v in base)
                        b = a + s * (0.45 + rng.random() * 0.45)
                        ln = w * 0.085 * (0.8 + rng.random() * 0.4)
                        d.line([(px, py), (px + math.cos(b) * ln, py + math.sin(b) * ln)], fill=c + (255,), width=max(1, int(w * 0.0065)))
            d.line([(x, y), (x + math.cos(a) * R, y + math.sin(a) * R)], fill=(78, 62, 46, 255), width=max(1, int(w * 0.008)))
        for layer in range(3):
            for i in range(11):
                t = i / 10
                y = h * (0.95 - 0.78 * t)
                for s in (-1, 1):
                    twig(w / 2, y, -math.pi / 2 + s * (0.95 + rng.normal() * 0.12), w * (0.44 - 0.27 * t), 0.62 + 0.2 * layer)
        twig(w / 2, h * 0.95, -math.pi / 2, h * 0.84, 1.0)
    return f


def grass(cols, n, seedheads=0.0, lean=0.42):
    def f(d, w, h, rng, ss):
        for i in range(n):
            x = w * (0.5 + np.clip(rng.normal() * 0.15, -0.36, 0.36))
            a = -math.pi / 2 + rng.normal() * lean * 0.55 + (x / w - 0.5) * 0.9
            L = h * (0.35 + 0.55 * rng.random()) * (0.75 + 0.25 * i / n)
            c = tone(rng, cols[rng.integers(len(cols))])
            c = tuple(int(v * (0.6 + 0.45 * i / n)) for v in c)
            leaf(d, x, h * 0.985, a, L, w * 0.013, c, bend=rng.normal() * 0.8)
            if rng.random() < seedheads:
                leaf(d, x + math.cos(a) * L * 0.9, h * 0.985 + math.sin(a) * L * 0.9, a, h * 0.09, w * 0.018, (150, 134, 92))
    return f


def leaf_sheet():
    """1024 square. Where each lies is LEAVES, below, in the same numbers."""
    S = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0))
    S.paste(sheet(256, 1024, frond((104, 114, 62)), 1), (0, 0))
    S.paste(sheet(256, 1024, frond((128, 108, 70), dead=0.6), 2), (256, 0))
    S.paste(sheet(256, 256, spray((74, 88, 46), 0.15, 0.062, 250), 3), (512, 0))
    S.paste(sheet(256, 256, spray((92, 101, 52), 0.105, 0.05, 340), 4), (768, 0))
    S.paste(sheet(256, 256, spray((84, 90, 48), 0.075, 0.046, 480), 5), (512, 256))
    S.paste(sheet(256, 256, needles((62, 74, 50)), 6), (768, 256))
    S.paste(sheet(256, 512, frond((78, 96, 46)), 7), (512, 512))
    S.paste(sheet(256, 256, grass([(152, 142, 92), (124, 124, 74), (168, 152, 106)], 230, 0.25), 8), (768, 512))
    S.paste(sheet(256, 256, grass([(102, 108, 58), (120, 116, 66), (142, 130, 82)], 300, 0.08), 9), (768, 768))
    return S


# name: (x0, y0, x1, y1) in the sheet, foot at the bottom middle
LEAVES = dict(frond=(0, 0, 256, 1024), dead=(256, 0, 512, 1024), big=(512, 0, 768, 256), mid=(768, 0, 1024, 256),
              small=(512, 256, 768, 512), needle=(768, 256, 1024, 512), fern=(512, 512, 768, 1024),
              dune=(768, 512, 1024, 768), meadow=(768, 768, 1024, 1024))


# ---------------------------------------------------------------- the models --
class Model:
    """Triangles: position, normal, and either a place in the sheet or a colour of its own."""
    def __init__(s):
        s.p, s.n, s.uv, s.c, s.f = [], [], [], [], []

    def v(s, p, n, uv, c):
        s.p.append(p); s.n.append(n); s.uv.append(uv); s.c.append(c)
        return len(s.p) - 1

    def tube(s, pts, rad, sides, col, rng, rough=0.0, rings=0.0):
        """A limb through `pts`, `rad` thick at each; coloured by hand (uv -1)."""
        pts = np.asarray(pts, float)
        prev = None
        for i, p in enumerate(pts):
            t = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
            t /= np.linalg.norm(t) + 1e-9
            a = np.cross(t, [0.31, 0.2, 0.93]); a /= np.linalg.norm(a)
            b = np.cross(t, a)
            row = []
            for k in range(sides + 1):
                th = 2 * math.pi * (k % sides) / sides
                d = a * math.cos(th) + b * math.sin(th)
                r = rad[i] * (1 + rough * rng.normal() * (k < sides))
                sh = 1 + 0.16 * math.sin(k * 2.4 + i * 1.7) + (rings if i % 2 else -rings)
                row.append(s.v(p + d * r, d, (-1, -1), tuple(np.clip(np.array(col) * sh, 0, 1))))
            if prev:
                for k in range(sides):
                    s.f += [(prev[k], prev[k + 1], row[k + 1]), (prev[k], row[k + 1], row[k])]
            prev = row

    def card(s, foot, along, out, w, l, kind, mid=None, bend=0.0, segs=1, shade=1.0, fold=0.0, tint=(1, 1, 1)):
        """A card of foliage from `foot` along `along`, facing `out`; `bend` droops it (radians
        over its length, towards -y), `fold` lifts its edges into a V. `mid` is the crown's
        middle, which its light is taken from."""
        x0, y0, x1, y1 = [v / 1024 for v in LEAVES[kind]]
        along = np.asarray(along, float); along = along / np.linalg.norm(along)
        out = np.asarray(out, float); out = out - along * out.dot(along)
        out /= np.linalg.norm(out) + 1e-9
        side = np.cross(along, out)
        p = np.asarray(foot, float).copy()
        rows = []
        across = (-1, 0, 1) if fold else (-1, 1)
        for i in range(segs + 1):
            t = i / segs
            row = []
            for u in across:
                q = p + side * (u * w / 2 * math.cos(fold)) + out * (abs(u) * w / 2 * math.sin(fold))
                n = out if mid is None else (q - mid) * np.array([1, 1.15, 1]) + np.array([0, 0.5, 0])
                n = n / (np.linalg.norm(n) + 1e-9)
                if mid is None: n = n * 0.6 + np.array([0, 0.5, 0]); n /= np.linalg.norm(n)
                row.append(s.v(q, n, (x0 + (x1 - x0) * (u + 1) / 2, y1 + (y0 - y1) * t), tuple(np.array(tint) * shade)))
            rows.append(row)
            if i < segs:
                # Turn the card down as it goes out.
                a = bend / segs
                down = np.array([0, -1.0, 0]); down = down - along * down.dot(along)
                ln = np.linalg.norm(down)
                if ln > 1e-3:
                    along = along * math.cos(a) + down / ln * math.sin(a)
                    along /= np.linalg.norm(along)
                    out = out - along * out.dot(along); out /= np.linalg.norm(out) + 1e-9
                    side = np.cross(along, out)
                p = p + along * l / segs
        for a, b in zip(rows, rows[1:]):
            for k in range(len(across) - 1):
                s.f += [(a[k], a[k + 1], b[k + 1]), (a[k], b[k + 1], b[k])]

    def add(s, o, at, yaw, k, shade=1.0):
        c, q = math.cos(yaw), math.sin(yaw)
        M = np.array([[c, 0, q], [0, 1, 0], [-q, 0, c]])
        b = len(s.p)
        s.p += list(np.asarray(o.p) @ M.T * k + np.asarray(at)); s.n += list(np.asarray(o.n) @ M.T)
        s.uv += o.uv; s.c += [tuple(np.array(v) * shade) for v in o.c]
        s.f += [(x + b, y + b, z + b) for x, y, z in o.f]


BARK = (0.36, 0.30, 0.235)
PALMBARK = (0.44, 0.39, 0.32)


def unit(rng):
    v = rng.normal(size=3)
    return v / np.linalg.norm(v)


def palm(seed, H, lean, full):
    rng = np.random.default_rng(seed); m = Model()
    a = rng.random() * 6.28
    n = 9
    pts = [np.array([math.sin(a) * lean * (t ** 1.7), H * t - lean * 0.12 * t * t, math.cos(a) * lean * (t ** 1.7)]) for t in np.linspace(0, 1, n)]
    m.tube(pts, [0.30] + [0.17 - 0.045 * t for t in np.linspace(0, 1, n - 1)], 7, PALMBARK, rng, 0.03, 0.06)
    top = pts[-1]
    N = 34 if full else 20
    for i in range(N):
        t = (i + 0.5) / N
        az = i * 2.399963 + rng.normal() * 0.1
        el = 1.25 - 1.95 * t ** 1.05
        d = np.array([math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)])
        dead = t > 0.90
        m.card(top + d * 0.12, d, np.array([0, 1, 0]) + d * -0.2, 1.75, 5.0 * (0.9 + 0.2 * rng.random()), 'dead' if dead else 'frond',
               mid=top - np.array([0, 2.2, 0]), bend=(1.25 if not dead else 0.5) * (0.8 + 0.4 * rng.random()), segs=6 if full else 5,
               shade=(0.86 + 0.26 * (1 - t)) * (0.94 + 0.12 * rng.random()), fold=-0.42)
    for i in range(7):   # nuts
        az = i * 0.95
        p = top + np.array([math.sin(az) * 0.3, -0.25 - 0.1 * (i % 2), math.cos(az) * 0.3])
        m.tube([p + [0, .14, 0], p + [0, .05, 0], p - [0, .08, 0], p - [0, .16, 0]], [0.02, 0.13, 0.12, 0.02], 5, (0.33, 0.31, 0.16), rng)
    return m


def broad(seed, H, spread, trunk, kind, cards, size, col=BARK, crown=(0.5, 0.36), limbs=9, tint=(1, 1, 1), flat=1.0, low=0.0):
    """A broad-leaved tree: limbs up and out into clumps, each clump a ball of sprays."""
    rng = np.random.default_rng(seed); m = Model()
    fork = H * trunk
    bend = rng.normal(size=2) * 0.05 * H
    stem = [np.array([bend[0] * t * t, fork * t, bend[1] * t * t]) for t in np.linspace(0, 1, 5)]
    r0 = 0.030 * H
    m.tube(stem, [r0 * 1.55, r0 * 1.05, r0 * .92, r0 * .84, r0 * .78], 8, col, rng, 0.05)
    mid = np.array([bend[0], H * crown[0] + fork * 0.35, bend[1]])
    clumps = []
    for i in range(limbs):
        az = i * 2.399963 + rng.normal() * 0.25
        t = (i + 0.5) / limbs
        el = math.asin(1 - (0.98 + low) * t)
        R = np.array([spread * math.sin(az) * math.cos(el), (H - mid[1]) * 0.86 * flat * math.sin(el) - 0.05 * H * (1 - math.sin(el)), spread * math.cos(az) * math.cos(el)])
        tip = mid + R * (0.72 + 0.16 * rng.random())
        a = stem[-1] * 1.0
        k = a * 0.45 + tip * 0.55 + np.array([0, 0.05 * H, 0]) * rng.random() + rng.normal(size=3) * 0.02 * H
        m.tube([a, a * 0.7 + k * 0.3 + [0, .01 * H, 0], k, tip], [r0 * .62, r0 * .46, r0 * .28, r0 * .08], 5, col, rng, 0.04)
        clumps.append((tip, spread * crown[1] * (0.85 + 0.35 * rng.random())))
    clumps.append((mid + [0, (H - mid[1]) * 0.45, 0], spread * crown[1] * 1.1))
    for i in range(cards):
        c, r = clumps[i % len(clumps)]
        d = unit(rng); d[1] = abs(d[1]) * 0.9 - 0.18 if rng.random() < 0.82 else d[1]
        d /= np.linalg.norm(d)
        p = c + d * r * np.array([1, 0.72 * flat, 1]) * (0.35 + 0.65 * rng.random() ** 0.5)
        along = d * 0.8 + unit(rng) * 0.65 + np.array([0, 0.12, 0])
        s = size * (0.8 + 0.45 * rng.random())
        depth = np.clip(np.linalg.norm((p - mid) / np.array([spread, H - mid[1], spread])), 0, 1.1)
        m.card(p - along / np.linalg.norm(along) * s * 0.4, along, d + unit(rng) * 0.5 + [0, 0.5, 0], s, s, kind, mid=(mid * 0.6 + c * 0.4) - [0, .1 * H, 0],
               shade=(0.60 + 0.45 * depth) * (0.88 + 0.24 * rng.random()), tint=tint)
    return m


def conifer(seed, H, full):
    """A wind-shaped coast pine: bare below, tiers of boughs above."""
    rng = np.random.default_rng(seed); m = Model()
    lean = rng.normal(size=2) * 0.03 * H
    P = lambda t: np.array([lean[0] * t * t, H * t, lean[1] * t * t])
    m.tube([P(t) for t in np.linspace(0, 1, 7)], [0.027 * H * (1.25 - 1.15 * t) for t in np.linspace(0, 1, 7)], 7, (0.35, 0.26, 0.20), rng, 0.05)
    tiers = 19 if full else 13
    for i in range(tiers):
        t = i / (tiers - 1)
        y = 0.24 + 0.72 * t
        R = H * 0.25 * (1 - t) ** 0.72 + 0.35
        n = 9 if full else 6
        for k in range(n):
            if rng.random() < 0.14: continue
            az = k * 6.283 / n + i * 1.1 + rng.normal() * 0.22
            el = 0.75 * t - 0.12 + rng.normal() * 0.16
            d = np.array([math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)])
            L = R * (0.75 + 0.45 * rng.random())
            m.card(P(y), d, [0, 1, 0], L * 0.95, L, 'needle', mid=P(y) - [0, 1.6, 0], bend=0.45, segs=2, shade=0.72 + 0.34 * t + 0.1 * rng.random(), fold=-0.25)
    for k in range(4):
        az = k * 1.57
        m.card(P(0.93), [math.sin(az) * 0.25, 1, math.cos(az) * 0.25], [math.sin(az), 0.2, math.cos(az)], 0.09 * H, 0.10 * H, 'needle', mid=P(0.8))
    return m


def bush(seed, R, H, kind, cards, size, tint=(1, 1, 1), stems=5):
    rng = np.random.default_rng(seed); m = Model()
    for i in range(stems):
        az = i * 2.4 + rng.normal() * 0.3
        m.tube([[0, 0, 0], [math.sin(az) * R * .3, H * .4, math.cos(az) * R * .3], [math.sin(az) * R * .55, H * .75, math.cos(az) * R * .55]], [.05, .035, .015], 4, BARK, rng)
    lobes = [(np.array([math.sin(i * 2.4) * R * .5 * (i > 0), H * (.40 + .16 * rng.random()), math.cos(i * 2.4) * R * .5 * (i > 0)]), .6 + .25 * rng.random()) for i in range(5)]
    for i in range(cards):
        c, k = lobes[i % 5]
        d = unit(rng); d[1] = abs(d[1]) * 1.1 - 0.15; d /= np.linalg.norm(d)
        p = c + d * np.array([R * k, H * k * .8, R * k]) * (.35 + .5 * rng.random())
        p[1] = max(p[1], 0.1)
        al = d * .7 + unit(rng) * .5 + [0, .45, 0]
        s = size * (.8 + .4 * rng.random())
        m.card(p - al / np.linalg.norm(al) * s * .45, al, d + unit(rng) * .5 + [0, .4, 0], s, s, kind, mid=np.array([0, -H * .2, 0]),
               shade=(.62 + .42 * np.clip(p[1] / H, 0, 1)) * (.88 + .24 * rng.random()), tint=tint)
    return m


def ferns(seed, n, L):
    rng = np.random.default_rng(seed); m = Model()
    for i in range(n):
        az = i * 2.399963; t = (i + .5) / n
        el = 1.25 - 0.95 * t
        d = np.array([math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)])
        m.card([0, 0.05, 0], d, [0, 1, 0], L * .36, L * (.75 + .4 * rng.random()), 'fern', mid=np.array([0, -.8, 0]), bend=1.0 + .4 * rng.random(), segs=4, shade=.8 + .3 * (1 - t), fold=-.3)
    return m


def tuft(seed, kind, n, H):
    rng = np.random.default_rng(seed); m = Model()
    for i in range(n):
        az = i * math.pi / n + rng.normal() * .1
        o = np.array([math.sin(az), 0, math.cos(az)])
        m.card(np.array([rng.normal() * .1, -.02, rng.normal() * .1]), [rng.normal() * .08, 1, rng.normal() * .08], o, H * 1.15, H, kind, mid=np.array([0, -H * 2, 0]))
    return m


def fbm(p, seed, octs=5):
    """Value noise in three dimensions, off a hash."""
    def h(i):
        n = (i[..., 0] * 374761393 + i[..., 1] * 668265263 + i[..., 2] * 2147483647 + seed * 1274126177) & 0xffffffff
        n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
        return ((n ^ (n >> 16)) & 0xffff) / 65535
    out, amp = 0, .5
    for _ in range(octs):
        i = np.floor(p).astype(np.int64); f = p - i; f = f * f * (3 - 2 * f)
        s = 0
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1):
                    s = s + h(i + np.array([a, b, c])) * np.where(a, f[..., 0], 1 - f[..., 0]) * np.where(b, f[..., 1], 1 - f[..., 1]) * np.where(c, f[..., 2], 1 - f[..., 2])
        out = out + s * amp; amp *= .5; p = p * 2.03 + 11.3
    return out


def ico(sub):
    t = (1 + 5 ** .5) / 2
    v = [np.array(a, float) / np.linalg.norm(a) for a in [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(sub):
        mid, g = {}, []
        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in mid:
                q = v[a] + v[b]; v.append(q / np.linalg.norm(q)); mid[k] = len(v) - 1
            return mid[k]
        for a, b, c in f:
            x, y, z = m(a, b), m(b, c), m(c, a)
            g += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        f = g
    return np.array(v), f


def boulder(seed, size, sub, col=(0.40, 0.385, 0.355)):
    """Weathered rock: a ball cut by a dozen flats, roughened, darker in its joints."""
    rng = np.random.default_rng(seed)
    v, f = ico(sub)
    r = np.full(len(v), 10.)
    for _ in range(15):
        n = unit(rng); d = .60 + .40 * rng.random()
        r = np.minimum(r, d / np.maximum(v @ n, 1e-3))
    r = np.minimum(r, 1.05)
    g = fbm(v * 2.4 + 5, seed)
    crack = np.abs(fbm(v * 1.9 + 31, seed + 3, 4) - .47)
    r = r * (.80 + .42 * g) - .035 * np.exp(-(crack / .012) ** 2)
    p = v * r[:, None] * np.asarray(size)
    n = np.zeros_like(p)
    F = np.array(f)
    fn = np.cross(p[F[:, 1]] - p[F[:, 0]], p[F[:, 2]] - p[F[:, 0]])
    for k in range(3): np.add.at(n, F[:, k], fn)
    n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    g2 = fbm(v * 7 + 2, seed + 9, 4)
    m = Model()
    for i in range(len(p)):
        k = (.62 + .62 * g2[i]) * (1 - .20 * math.exp(-(crack[i] / .015) ** 2)) * (.78 + .22 * max(0, n[i][1]))
        c = np.array(col) * k
        if n[i][1] > .55 and g[i] > .47: c = c * .6 + np.array([.27, .28, .17]) * .4   # lichen
        m.v(p[i], n[i], (-1, -1), tuple(np.clip(c, 0, 1)))
    m.f = [tuple(t) for t in f]
    return m


def snag(seed, H):
    """What shellfire leaves of a palm grove: a bare broken trunk, burnt up one side."""
    rng = np.random.default_rng(seed); m = Model()
    lean = rng.normal(size=2) * .06 * H
    n = 9
    pts = [np.array([lean[0] * t * t, H * t, lean[1] * t * t]) for t in np.linspace(0, 1, n)]
    m.tube(pts, [.33, .23, .21, .20, .19, .185, .18, .17, .05], 8, (.20, .175, .15), rng, .07, .04)
    for i in range(6):
        d = np.array([rng.normal() * .5, 1, rng.normal() * .5]); q = pts[-2]
        m.tube([q, q + d * .4, q + d * (.7 + rng.random() * .6)], [.08, .05, .008], 4, (.42, .34, .24), rng)
    for i in range(3):
        az = rng.random() * 6.28
        d = np.array([math.sin(az), -.25, math.cos(az)])
        m.card(pts[-1] - [0, .3, 0], d, [0, 1, 0], 1.5, 3.4, 'dead', bend=1.5, segs=4, shade=.55, fold=-.4)
    return m


def cluster(parts, seed, R, n, sink=0.0):
    rng = np.random.default_rng(seed); m = Model()
    at = []
    for i in range(4000):
        if len(at) >= n: break
        r = R * math.sqrt(rng.random()); a = rng.random() * 6.28
        p = np.array([math.sin(a) * r, 0, math.cos(a) * r]); o, gap = parts[len(at) % len(parts)]
        if all(np.linalg.norm(p - q) > (gap + g) / 2 for q, g in at):
            m.add(o, p - [0, sink, 0], rng.random() * 6.28, .82 + .34 * rng.random(), .9 + .2 * rng.random())
            at.append((p, gap))
    return m


OLIVE = (0.93, 0.95, 0.98)


def species(full):
    q = 3 if full else 1
    S = {}
    S['palm'] = palm(11, 12.5, 1.6, full)
    S['palm2'] = palm(23, 9.5, 4.2, full)
    S['jungle'] = broad(5, 15, 6.4, .46, 'big', 150 * q, 3.0 if not full else 2.3, crown=(.56, .40), flat=.75)
    S['jungle2'] = broad(8, 11, 4.4, .24, 'mid', 150 * q, 2.5 if not full else 1.9, crown=(.42, .48), limbs=10, low=.5)
    S['fern'] = ferns(3, 26 if full else 15, 1.7)
    S['pine'] = conifer(4, 13, full)
    S['oak'] = broad(17, 11.5, 4.9, .20, 'small', 190 * q, 2.4 if not full else 1.8, crown=(.40, .48), limbs=13, low=.55)
    S['hedge'] = bush(6, 2.0, 2.4, 'small', 60 * q, 1.25 if not full else 1.0, tint=OLIVE)
    S['rock'] = boulder(2, (1.5, 1.15, 1.25), 5 if full else 2)
    S['snag'] = snag(9, 5.6)
    S['dune'] = tuft(1, 'dune', 6 if full else 3, .85)
    S['meadow'] = tuft(2, 'meadow', 6 if full else 3, .55)
    S['scrubT'] = bush(12, 1.9, 1.9, 'mid', 56 * q, 1.3 if not full else 1.05)
    return S


def groves(S, F):
    """Woods a few dozen metres across, for far off: only ever drawn as pictures."""
    S['groveT'] = cluster([(F['jungle'], 7.6), (F['jungle2'], 6), (F['palm'], 5), (F['scrubT'], 4), (F['jungle2'], 6), (F['jungle'], 7.6)], 7, 19, 60)
    S['groveM'] = cluster([(F['pine'], 5), (F['oak'], 7), (F['hedge'], 4), (F['oak'], 6.6), (F['pine'], 5)], 5, 18, 64)


def rocks(k):
    m = Model(); rng = np.random.default_rng(4)
    for i, (x, z, s) in enumerate([(0, 0, 1.9), (3.1, .8, 1.2), (-2.6, 1.7, 1.05), (1.2, -2.9, .9), (-1.8, -2.4, .62), (4.3, -1.7, .55), (.9, 3.3, .7), (-4.2, -.5, .45)]):
        b = boulder(40 + i, (1.35, .95, 1.1), k if s > 1 else max(1, k - 1))
        m.add(b, [x, .15 * s, z], rng.random() * 6.28, s, .9 + .2 * rng.random())
    return m


# ------------------------------------------------------------ the photographs --
def shoot(models, sheet_im):
    import bpy
    from mathutils import Matrix
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    sc.cycles.samples = 24; sc.cycles.use_denoising = False
    sc.cycles.transparent_max_bounces = 40; sc.cycles.max_bounces = 40
    sc.cycles.pixel_filter_type = 'BOX' if hasattr(sc.cycles, 'pixel_filter_type') else 'BOX'
    sc.render.film_transparent = True
    sc.view_settings.view_transform = 'Raw'
    sc.render.resolution_x = sc.render.resolution_y = CELL * 4 * 2
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'
    p = os.path.join(OUT, 'leaves-raw.png'); sheet_im.save(p)
    img = bpy.data.images.load(p); img.colorspace_settings.name = 'Non-Color'; img.alpha_mode = 'CHANNEL_PACKED'

    def mat(mode):
        m = bpy.data.materials.new(mode); m.use_nodes = True
        t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new
        uv = N('ShaderNodeUVMap'); uv.uv_map = 'uv'
        tx = N('ShaderNodeTexImage'); tx.image = img; L(uv.outputs[0], tx.inputs[0])
        sx = N('ShaderNodeSeparateXYZ'); L(uv.outputs[0], sx.inputs[0])
        solid = N('ShaderNodeMath'); solid.operation = 'LESS_THAN'; L(sx.outputs[0], solid.inputs[0]); solid.inputs[1].default_value = -.5
        cut = N('ShaderNodeMath'); cut.operation = 'GREATER_THAN'; L(tx.outputs['Alpha'], cut.inputs[0]); cut.inputs[1].default_value = .45
        al = N('ShaderNodeMath'); al.operation = 'MAXIMUM'; L(solid.outputs[0], al.inputs[0]); L(cut.outputs[0], al.inputs[1])
        em = N('ShaderNodeEmission')
        if mode == 'col':
            vc = N('ShaderNodeAttribute'); vc.attribute_name = 'tint'
            mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(solid.outputs[0], mx.inputs[0]); L(tx.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (1, 1, 1, 1)
            mu = N('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; L(mx.outputs[2], mu.inputs[6]); L(vc.outputs[0], mu.inputs[7])
            ao = N('ShaderNodeAmbientOcclusion'); ao.samples = 8; ao.inputs['Distance'].default_value = 5
            pw = N('ShaderNodeMapRange'); L(ao.outputs['AO'], pw.inputs[0]); pw.inputs[1].default_value = .0; pw.inputs[2].default_value = .75; pw.inputs[3].default_value = .42; pw.inputs[4].default_value = 1.12
            L(mu.outputs[2], em.inputs[0]); L(pw.outputs[0], em.inputs[1])
        else:
            at = N('ShaderNodeAttribute'); at.attribute_name = 'nrm'
            vt = N('ShaderNodeVectorTransform'); vt.vector_type = 'NORMAL'; vt.convert_from = 'OBJECT'; vt.convert_to = 'WORLD'; L(at.outputs['Vector'], vt.inputs[0])
            ma = N('ShaderNodeVectorMath'); ma.operation = 'MULTIPLY_ADD'; L(vt.outputs[0], ma.inputs[0]); ma.inputs[1].default_value = (.5, .5, .5); ma.inputs[2].default_value = (.5, .5, .5)
            L(ma.outputs[0], em.inputs[0])
        tr = N('ShaderNodeBsdfTransparent'); sh = N('ShaderNodeMixShader'); L(al.outputs[0], sh.inputs[0]); L(tr.outputs[0], sh.inputs[1]); L(em.outputs[0], sh.inputs[2])
        o = N('ShaderNodeOutputMaterial'); L(sh.outputs[0], o.inputs[0])
        return m
    mats = {k: mat(k) for k in ('col', 'nrm')}
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'
    meta = {}
    for name, m in models.items():
        P = np.asarray(m.p, np.float32); F = np.asarray(m.f, np.int32)
        me = bpy.data.meshes.new(name)
        me.from_pydata(P.tolist(), [], F.tolist())
        ix = F.ravel()
        uv = np.asarray(m.uv, np.float32)[ix].copy(); uv[:, 1] = np.where(uv[:, 0] < -.5, 0, 1 - uv[:, 1])
        me.uv_layers.new(name='uv').data.foreach_set('uv', uv.ravel())
        a = me.attributes.new('tint', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.asarray(m.c, np.float32), np.ones(len(P), np.float32)].ravel())
        a = me.attributes.new('nrm', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(m.n, np.float32).ravel())
        lo, hi = P.min(0), P.max(0)
        lo[1] = max(lo[1], -.6)
        cy = (lo[1] + hi[1]) / 2
        half = max(np.percentile(np.hypot(np.hypot(P[:, 0], P[:, 2]), P[:, 1] - cy), 99.8), hi[1] - cy) * 1.03
        gap = half * 2
        obs = []
        for r, e in enumerate(ELEV):
            for c in range(4):
                o = bpy.data.objects.new(f'{name}{r}{c}', me)
                az = c * math.pi / 2; el = math.radians(e)
                # World: x right, y up, z to the eye. The eye stands at bearing az (atan2(x, z)) and el up.
                Rm = Matrix.Rotation(el, 4, 'X') @ Matrix.Rotation(-az, 4, 'Y') @ Matrix.Translation((0, -cy, 0))
                o.matrix_world = Matrix.Translation(((c - 1.5) * gap, (1.5 - r) * gap, 0)) @ Rm
                sc.collection.objects.link(o); obs.append(o)
        cam.location = (0, 0, half * 12); cam.data.ortho_scale = gap * 4; cam.data.clip_end = half * 30
        for k in ('col', 'nrm'):
            me.materials.clear(); me.materials.append(mats[k])
            sc.render.filepath = os.path.join(OUT, f'{name}-{k}.png')
            bpy.ops.render.render(write_still=True)
        for o in obs: bpy.data.objects.remove(o)
        meta[name] = dict(half=round(float(half), 3), cy=round(float(cy), 3), h=round(float(hi[1]), 2))
        print('shot', name, len(F), meta[name], flush=True)
    return meta


def spread_colour(rgb, a, rounds=24):
    """Carry the colour out past the edge, so a mip never pulls the empty sheet in."""
    rgb = rgb.astype(np.float32); have = (a > .35).astype(np.float32)
    col = rgb * have[..., None]
    for _ in range(rounds):
        s = np.zeros_like(col); w = np.zeros_like(have)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            s += np.roll(col, (dy, dx), (0, 1)); w += np.roll(have, (dy, dx), (0, 1))
        new = (have == 0) & (w > 0)
        col[new] = s[new] / w[new][:, None]; have[new] = 1
    mean = rgb[a > .35].mean(0) if (a > .35).any() else np.zeros(3)
    col[have == 0] = mean
    return col


if __name__ == '__main__':
    leaves = leaf_sheet()
    L = np.asarray(leaves).astype(np.float32)
    la = L[..., 3] / 255
    Image.fromarray(np.clip(spread_colour(L[..., :3], la), 0, 255).astype(np.uint8)).save(f'{OUT}/leaf.png')
    Image.fromarray(L[..., 3].astype(np.uint8)).save(f'{OUT}/leafa.png')
    lo, hi = species(False), species(True)
    groves(hi, lo)
    lo['rocks'], hi['rocks'] = rocks(2), rocks(4)
    only = os.environ.get('ONLY')
    if only: hi = {k: v for k, v in hi.items() if k in only.split(',')}
    meta = shoot(hi, leaves)
    mp = f'{OUT}/meta.json'
    if only and os.path.exists(mp): meta = {**json.load(open(mp))['kinds'], **meta}
    T = CELL * 4
    A = np.zeros((T * 4, T * 4, 3), np.uint8); B = np.zeros_like(A)
    for i, k in enumerate(SLOTS):
        if not os.path.exists(f'{OUT}/{k}-col.png'): continue
        rd = lambda q: np.asarray(Image.open(f'{OUT}/{k}-{q}.png').convert('RGBA').resize((T, T), Image.BOX)).astype(np.float32) / 255
        c, n = rd('col'), rd('nrm')
        c[..., :3] *= GAIN.get(k, 1.5)
        a = c[..., 3]
        y, x = i // 4 * T, i % 4 * T
        A[y:y + T, x:x + T] = np.clip(spread_colour(c[..., :3] * 255, a), 0, 255)
        nn = spread_colour(n[..., :3] * 255, a)
        B[y:y + T, x:x + T] = np.clip(np.dstack([nn[..., 0], nn[..., 1], a * 255]), 0, 255)
    Image.fromarray(A).save(f'{OUT}/far.png'); Image.fromarray(B).save(f'{OUT}/farn.png')
    json.dump(dict(slots=SLOTS, elev=ELEV, kinds=meta), open(mp, 'w'))
    near = {}
    for k, m in lo.items():
        near[k] = dict(p=np.asarray(m.p).round(4).tolist(), n=np.asarray(m.n).round(3).tolist(), uv=np.asarray(m.uv, float).round(5).tolist(),
                       c=np.asarray(m.c, float).round(3).tolist(), f=np.asarray(m.f).ravel().tolist())
        print('near', k, len(m.f), 'triangles')
    json.dump(near, open(f'{OUT}/near.json', 'w'))
