"""The ground underfoot: sand, turf, forest floor, rock and churned earth.

  python build/land/ground.py <out dir>         (needs numpy, pillow)

Five pictures, each a few metres of ground that meets itself at its edges, laid
piece by piece (every blade, leaf and pebble is drawn) with a height kept beside
the colour, which its relief comes from. Written one under another:
  ground.png   colour        groundn.png   slope x, slope z, height
`<out>/photo/<layer>.png` and `<layer>-h.png`, if they are there, are used in
place of what is drawn here.
"""
import math, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
OUT = sys.argv[1]
N, SS = 512, 2
W = N * SS
LAYERS = ['sand', 'turf', 'litter', 'rock', 'earth']


def noise(cells, seed, octs=5, gain=.5, w=W):
    """fbm that wraps: a lattice of `cells` across, doubled each octave."""
    rng = np.random.default_rng(seed); out = np.zeros((w, w), np.float32); amp, tot = 1., 0.
    for _ in range(octs):
        if cells > w // 2: break
        g = rng.random((cells, cells), np.float32)
        t = np.arange(w) * cells / w; i = t.astype(int); f = t - i; f = f * f * (3 - 2 * f); j = (i + 1) % cells
        a = g[np.ix_(i, i)] * (1 - f) + g[np.ix_(i, j)] * f
        b = g[np.ix_(j, i)] * (1 - f) + g[np.ix_(j, j)] * f
        out += (a * (1 - f[:, None]) + b * f[:, None]) * amp; tot += amp; amp *= gain; cells *= 2
    return out / tot


class Pad:
    """Colour and height drawn together, wrapped round the edges."""
    def __init__(s, rgb, h):
        s.c = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)); s.h = Image.fromarray(np.clip(h, 0, 255).astype(np.uint8))
        s.dc, s.dh = ImageDraw.Draw(s.c), ImageDraw.Draw(s.h)
    def poly(s, pts, col, h):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        for ox in (-W, 0, W):
            if max(xs) + ox < 0 or min(xs) + ox > W: continue
            for oy in (-W, 0, W):
                if max(ys) + oy < 0 or min(ys) + oy > W: continue
                q = [(x + ox, y + oy) for x, y in pts]
                s.dc.polygon(q, fill=tuple(int(np.clip(v, 0, 255)) for v in col)); s.dh.polygon(q, fill=int(np.clip(h, 0, 255)))
    def blade(s, x, y, a, L, w, col, h0, h1, bend, n=5):
        l, r = [], []
        for i in range(n + 1):
            t = i / n; k = w / 2 * (1 - t) ** .7
            l.append((x - math.sin(a) * k, y + math.cos(a) * k)); r.append((x + math.sin(a) * k, y - math.cos(a) * k))
            x += math.cos(a) * L / n; y += math.sin(a) * L / n; a += bend / n
        for i in range(n):
            k = .78 + .34 * i / n
            s.poly([l[i], l[i + 1], r[i + 1], r[i]], [c * k for c in col], h0 + (h1 - h0) * math.sin((i + .5) / n * 2.4))
    def leaf(s, x, y, a, L, w, col, h):
        P = lambda t, k: (x + math.cos(a) * L * t - math.sin(a) * w * k, y + math.sin(a) * L * t + math.cos(a) * w * k)
        up = [P(t, .5 * math.sin(math.pi * t) ** .75) for t in np.linspace(0, 1, 7)]
        dn = [P(t, -.5 * math.sin(math.pi * t) ** .75) for t in np.linspace(0, 1, 7)]
        s.poly(up + [P(.5, 0)], [c * 1.12 for c in col], h + 14); s.poly(dn + [P(.5, 0)], [c * .84 for c in col], h)
    def stone(s, x, y, r, col, h, rng):
        n = 9; k = [r * (.8 + .35 * rng.random()) for _ in range(n)]
        sq = .65 + .35 * rng.random(); rot = rng.random() * 6.28
        for j, f in enumerate((1, .8, .58, .34)):
            q = [(x + math.cos(i / n * 6.283 + rot) * k[i] * f - r * .07 * j, y + math.sin(i / n * 6.283 + rot) * k[i] * f * sq - r * .09 * j) for i in range(n)]
            s.poly(q, [c * (.66 + .17 * j) for c in col], h + r * 3.2 * (.35 + .25 * j))
    def arrays(s): return np.asarray(s.c).astype(np.float32), np.asarray(s.h).astype(np.float32)


def lay(rgb, k): return np.asarray(rgb, np.float32) * k[..., None]


def sand():
    rng = np.random.default_rng(1)
    f = noise(5, 1, 5); y = np.arange(W)[:, None] / W; x = np.arange(W)[None] / W
    # Wind ripples a hand apart, bent about and dying out in places.
    ph = (y * 21 + x * 3) + (noise(3, 2, 4) - .5) * 4.6
    rip = (1 - np.abs(np.sin(ph * math.pi))) ** 1.5 * np.clip((noise(3, 3, 3) - .36) * 4, 0, 1)
    gr = rng.random((W, W)); gr = np.where(gr > .985, 1.5, np.where(gr < .03, .62, .93 + .14 * rng.random((W, W))))
    k = (.86 + .24 * f + .09 * rip) * gr
    P = Pad(lay((172, 156, 126), k), 90 + 46 * rip + 50 * (f - .5) + 10 * (gr - 1))
    for _ in range(420):
        c = [(150, 140, 124), (196, 186, 166), (112, 104, 94), (170, 142, 112)][rng.integers(4)]
        P.stone(rng.random() * W, rng.random() * W, 1.5 + 5 * rng.random() ** 4, c, 100, rng)
    for _ in range(60):
        P.blade(rng.random() * W, rng.random() * W, rng.random() * 6.28, 20 + 60 * rng.random(), 2.4, (112, 92, 66), 110, 135, rng.normal() * .8)
    return P.arrays()


def turf():
    rng = np.random.default_rng(2)
    f = noise(6, 4, 5); d = noise(4, 5, 4)
    P = Pad(lay((92, 78, 56), .62 + .5 * f), 20 + 40 * f)
    cols = np.array([(104, 108, 58), (124, 120, 68), (150, 136, 88), (86, 96, 50), (138, 118, 76)], float)
    n = 23000
    for i in range(n):
        x, y = rng.random(2) * W; g = d[int(y), int(x)]
        if rng.random() > .32 + 2.2 * (g - .28): continue
        t = i / n
        j = rng.choice(5, p=[.26, .26, .2, .18, .1]) if g > .5 else rng.choice(5, p=[.14, .22, .34, .08, .22])
        P.blade(x, y, rng.random() * 6.28, 20 + 38 * rng.random(), 2.2 + 2.6 * rng.random(), cols[j] * (.50 + .58 * t) * (.86 + .28 * rng.random()), 45 + 90 * t, 90 + 140 * t, rng.normal() * .9)
    return P.arrays()


def litter():
    rng = np.random.default_rng(3); f = noise(5, 6, 6)
    P = Pad(lay((66, 54, 40), .55 + .8 * f), 20 + 60 * f)
    cols = np.array([(110, 86, 56), (88, 66, 44), (132, 108, 72), (74, 62, 44), (84, 84, 48), (62, 70, 40)], float)
    n = 4300
    for i in range(n):
        t = i / n; x, y = rng.random(2) * W; L = 15 + 24 * rng.random()
        if i % 26 == 0:
            P.blade(x, y, rng.random() * 6.28, 70 + 150 * rng.random(), 5 + 4 * rng.random(), np.array((84, 70, 54)) * (.6 + .5 * t), 80 + 60 * t, 110 + 100 * t, rng.normal() * .5)
        P.leaf(x, y, rng.random() * 6.28, L, L * (.32 + .22 * rng.random()), cols[rng.choice(6, p=[.26, .24, .14, .18, .1, .08])] * (.46 + .56 * t) * (.8 + .4 * rng.random()), 40 + 150 * t)
    return P.arrays()


def facets(n, seed, warp, tilt, squash=1.):
    """Broken faces: wrapped cells, each a flat tipped its own way. Height about 0, and how near an edge."""
    rng = np.random.default_rng(seed); pts = rng.random((n, 2)); tl = rng.normal(size=(n, 2)) * tilt; lv = rng.normal(size=n)
    y, x = np.mgrid[0:W, 0:W].astype(np.float32) / W
    x = x + (noise(4, seed + 1, 6) - .5) * warp; y = y + (noise(4, seed + 2, 6) - .5) * warp
    d1 = np.full((W, W), 9., np.float32); d2 = d1.copy(); h = np.zeros((W, W), np.float32)
    for p, t, l in zip(pts, tl, lv):
        dx = (x - p[0] + .5) % 1 - .5; dy = (y - p[1] + .5) % 1 - .5; d = np.hypot(dx, dy * squash)
        m = d < d1
        d2 = np.where(m, d1, np.minimum(d2, d)); h = np.where(m, dx * t[0] + dy * t[1] + l * .25, h); d1 = np.where(m, d, d1)
    return h, d2 - d1


def rock():
    big, e1 = facets(9, 21, .30, 5, 1.6); mid, e2 = facets(46, 25, .16, 9, 1.8); small, e3 = facets(240, 29, .08, 14, 1.5)
    f, g = noise(7, 10, 7, .62), noise(40, 11, 4, .65)
    h = 1.0 * big + .60 * mid + .30 * small + 1.1 * (f - .5) + .8 * (g - .5)
    # Weathered: only here and there does a joint open.
    open_ = np.clip((noise(4, 33, 4) - .50) * 6, 0, 1)
    h = h - .9 * open_ * np.exp(-(e1 / .008) ** 2) - .35 * open_ * np.exp(-(e2 / .006) ** 2)
    h = (h - h.min()) / (h.max() - h.min())
    k = .60 + .50 * h + .34 * (g - .5) + .30 * (f - .5)
    c = lay((126, 121, 110), k); rust = np.clip((noise(3, 34, 6) - .52) * 5, 0, 1)[..., None] * .35
    c = c * (1 - rust) + lay((132, 108, 80), k) * rust
    m = np.clip((noise(6, 12, 6, .6) - .54) * 8, 0, 1)[..., None] * .5
    return c * (1 - m) + lay((92, 94, 66), k) * m, h * 255


def earth():
    rng = np.random.default_rng(5); f = noise(6, 13, 6, .58); g = noise(30, 14, 5, .62)
    clod, e = facets(420, 41, .10, 10); fine, e3 = facets(1400, 45, .05, 16)
    h = .55 * np.clip(e * 26, 0, 1) * (.4 + clod.clip(-1, 1) * .5) + .30 * np.clip(e3 * 50, 0, 1) + 1.5 * (f - .5) + .9 * (g - .5)
    h = (h - h.min()) / (h.max() - h.min())
    P = Pad(lay((112, 93, 70), .45 + .80 * h + .25 * (g - .5)), 255 * h)
    for i in range(520):
        x, y = rng.random(2) * W; r = 2 + 9 * rng.random() ** 4
        c = np.array([(112, 98, 78), (104, 90, 70), (124, 114, 98)][rng.integers(3)], float) * (.75 + .3 * rng.random())
        n = 8; q = [(x + math.cos(i_ / n * 6.283) * r * (.75 + .4 * rng.random()), y + math.sin(i_ / n * 6.283) * r * (.55 + .4 * rng.random())) for i_ in range(n)]
        hh = float(h[int(y), int(x)]) * 255
        P.poly([(a + r * .25, b + r * .25) for a, b in q], c * .45, hh - 12); P.poly(q, c, hh + 22)
        P.poly([(x + (a - x) * .55 - r * .12, y + (b - y) * .55 - r * .12) for a, b in q], c * 1.14, hh + 32)
    for _ in range(130):
        P.blade(rng.random() * W, rng.random() * W, rng.random() * 6.28, 20 + 70 * rng.random(), 2.6, (92, 76, 54), 150, 180, rng.normal())
    return P.arrays()


STEEP = dict(sand=1.0, turf=1.5, litter=1.4, rock=2.0, earth=1.9)


def make(k):
    ph = f'{OUT}/photo/{k}.png'
    if os.path.exists(ph):
        c = np.asarray(Image.open(ph).convert('RGB').resize((N, N), Image.LANCZOS)).astype(np.float32)
        h = np.asarray(Image.open(ph[:-4] + '-h.png').convert('L').resize((N, N), Image.LANCZOS)).astype(np.float32)
    else:
        c, h = globals()[k]()
        box = lambda a: np.asarray(a).reshape(N, SS, N, SS, -1).mean((1, 3)).squeeze()
        c, h = box(c), box(h)
    # Hollows lie in shade; and the broad light and dark is taken out, so the
    # tile does not show when it is laid a hundred times over.
    def soft(a, r):
        q = np.fft.fftfreq(N) ** 2
        return np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * (math.pi * r) ** 2 * (q[:, None] + q[None]))).real
    c = c * (1 + np.clip((h - soft(h, 5)) / 120, -.4, .22))[..., None]
    lum = c.mean(-1); c = c * ((lum.mean() / soft(lum, 60)) ** .85)[..., None]
    q = STEEP[k] * 5
    h = (h - h.min()) / (h.max() - h.min()) * 255
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 255 * q; dz = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 255 * q
    n = np.dstack([127.5 + 127.5 * np.clip(dx / 2, -1, 1), 127.5 + 127.5 * np.clip(dz / 2, -1, 1), h])
    return np.clip(c, 0, 255).astype(np.uint8), np.clip(n, 0, 255).astype(np.uint8)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(3) as ex: R = list(ex.map(make, LAYERS))
    Image.fromarray(np.vstack([r[0] for r in R])).save(f'{OUT}/ground.png'); Image.fromarray(np.vstack([r[1] for r in R])).save(f'{OUT}/groundn.png')
    for k, r in zip(LAYERS, R): print(k, 'mean', r[0].reshape(-1, 3).mean(0).round(1))
