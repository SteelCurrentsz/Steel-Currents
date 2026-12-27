"""What the screens are made of: aged chart paper, worn brass and cast keys.

Nothing here is drawn as a gradient. Every piece is a height, a paint and a
metal, lit from over the left shoulder, so its edges, scratches and screws take
the light together. Writes the pictures into style.css between its MATERIALS
marks.

  NODE_PATH=<playwright's> node build/ui/icons.mjs <dir>
  python3 build/ui/materials.py <dir>          (numpy, scipy, pillow)
"""
import base64, io, json, os, re, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

W = sys.argv[1]
CSS = os.path.join(os.path.dirname(__file__), '../../client/css/style.css')
rng = np.random.default_rng(1942)
K = 3            # picture pixels to a css pixel


def noise(n, m, beta, lo=0.0, stretch=1.0, seed=0):
    """Noise that repeats: `beta` how much of it is broad, unit deviation."""
    r = np.random.default_rng(1942 + seed)
    fy = np.fft.fftfreq(n)[:, None] * n * stretch
    fx = np.fft.fftfreq(m)[None, :] * m
    f = np.hypot(fx, fy)
    f[0, 0] = 1
    a = np.where(f > lo, f ** -beta, 0)
    a[0, 0] = 0
    o = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, m))) * a).real
    return o / o.std()


def tiled(f, n, m):
    return np.tile(f, (n // f.shape[0] + 2, m // f.shape[1] + 2))[:n, :m]


def step(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def light(h, albedo, metal, rough, ao=None):
    """Light a height field (in pixels) from over the left shoulder."""
    gy, gx = np.gradient(h)
    nz = 1 / np.sqrt(1 + gx * gx + gy * gy)
    nx, ny = -gx * nz, -gy * nz
    L = np.array([-0.42, -0.66, 0.62]); L /= np.linalg.norm(L)
    H = L + np.array([0, 0, 1]); H /= np.linalg.norm(H)
    diff = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    ndh = np.clip(nx * H[0] + ny * H[1] + nz * H[2], 0, 1)
    p = 2 / np.maximum(rough, 0.05) ** 2
    spec = ndh ** p * (0.25 + 0.05 * np.sqrt(p))
    # what the metal sees: grey sky over it, the dark of the bridge below
    ry = -2 * nz * ny
    rx = -2 * nz * nx
    env = 0.20 + 0.62 * step(-0.15, 0.95, ry) + 0.16 * step(0.0, 0.9, rx) + 0.10 * step(0.5, 1.0, -ry)
    if ao is None:
        ao = 1.0
    else:
        ao = ao[..., None]
    m = metal[..., None]
    paint = albedo * (0.34 + 0.86 * diff[..., None]) + 0.10 * spec[..., None]
    metalc = albedo * (1.14 * env + 0.46 * diff + 0.95 * spec)[..., None]
    return np.clip((paint * (1 - m) + metalc * m) * ao, 0, 1)


def rgb(*c):
    return np.array(c, float) / 255


def mix(a, b, t):
    return a * (1 - t[..., None]) + b * t[..., None]


def sdbox(n, m, inset, r):
    """How far inside a round-cornered box each pixel is (minus outside)."""
    y, x = np.mgrid[0:n, 0:m] + 0.5
    qx = np.abs(x - m / 2) - (m / 2 - inset - r)
    qy = np.abs(y - n / 2) - (n / 2 - inset - r)
    return r - np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) - np.minimum(np.maximum(qx, qy), 0)


BRASS, BRASS_WORN, BRASS_DARK = rgb(146, 116, 70), rgb(222, 194, 140), rgb(64, 50, 32)
STEEL, STEEL_WORN, STEEL_DARK = rgb(150, 150, 146), rgb(226, 224, 214), rgb(50, 50, 50)
COPPER = rgb(190, 104, 62)


def aged(n, m, wear, seed, base=BRASS, worn=BRASS_WORN, dark=BRASS_DARK):
    """Old brass: brown in the hollows, rubbed bright where hands and cloths go."""
    a = tiled(noise(192, 192, 1.1, seed=seed), n, m)
    b = tiled(noise(192, 192, 0.3, seed=seed + 1), n, m)
    t = np.clip(0.42 + 0.17 * a + 0.05 * b - 0.9 * wear, 0, 1)
    c = mix(np.broadcast_to(base, (n, m, 3)), dark, t * 0.8)
    return mix(c, worn, np.clip(wear * 1.25 + 0.06 * b, 0, 1))


def save(img, name, q=88, alpha=None):
    a = (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)
    if alpha is not None:
        a = np.dstack([a, (np.clip(alpha, 0, 1) * 255 + 0.5).astype(np.uint8)])
    im = Image.fromarray(a)
    im.save(f'{W}/{name}.png')
    f = io.BytesIO()
    im.save(f, 'WEBP', quality=q, method=6, alpha_quality=92)
    print(f'{name:12} {im.size} {len(f.getvalue()) // 1024} KB')
    return 'url(data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode() + ')'


out = {}


# ---- paper -----------------------------------------------------------------
def fibres(n, count, length, seed):
    r = np.random.default_rng(seed)
    f = np.zeros((n, n))
    for _ in range(count):
        x, y, a, c = r.random() * n, r.random() * n, r.random() * 7, r.normal(0, 0.02)
        s = r.random() * 0.8 + 0.2
        for _ in range(int(length * (0.4 + r.random()))):
            f[int(y) % n, int(x) % n] = max(f[int(y) % n, int(x) % n], s)
            a += c
            x += np.cos(a)
            y += np.sin(a)
    return nd.gaussian_filter(f, 0.6, mode='wrap')


def paper(n, base, stain, fleck, seed, depth, folds):
    broad = noise(n, n, 1.7, seed=seed)
    grain = noise(n, n, 0.55, lo=6, seed=seed + 1)
    fine = noise(n, n, 0.0, seed=seed + 2)
    fb = fibres(n, n * 2, 46, seed)
    h = 0.16 * grain + 0.16 * nd.gaussian_filter(fine, 0.7, mode='wrap') + 0.6 * fb
    y, x = np.mgrid[0:n, 0:n]
    crease = np.zeros((n, n))
    if folds:      # an old crease or two, soft: where the sheet was folded away
        for ax, at in ((x, 0.31), (y, 0.64)):
            d = (ax - at * n) + 1.6 * broad
            h += -0.5 * np.exp(-(d / 2.2) ** 2)
            crease += np.exp(-(d / 5) ** 2)
    c = mix(np.broadcast_to(base, (n, n, 3)), stain, np.clip(0.30 + 0.20 * broad, 0, 1))
    c = c * (1 + 0.035 * grain + 0.02 * fine)[..., None]
    c = mix(c, fleck, np.clip(fb * 0.16 + crease * 0.04, 0, 1))
    r = np.random.default_rng(seed + 9)   # foxing
    fox = np.zeros((n, n))
    for _ in range(14):
        fox[r.integers(n), r.integers(n)] = r.random() * 90
    c = mix(c, stain * 0.7, np.clip(nd.gaussian_filter(fox, 2.6, mode='wrap') * 0.9, 0, 0.35))
    pad = np.pad(h * depth, 4, mode='wrap')
    lit = light(pad, np.pad(c, ((4, 4), (4, 4), (0, 0)), mode='wrap'), np.zeros_like(pad), np.full_like(pad, 0.8))
    return lit[4:-4, 4:-4]


# The dark sheet: a plotting chart browned by a red lamp and other men's pipes.
out['sheet'] = save(paper(640, rgb(56, 49, 36), rgb(33, 29, 21), rgb(120, 104, 74), 3, 0.35, True), 'sheet', 80)
# The buff one the charts were printed on.
out['buff'] = save(np.clip(paper(640, rgb(226, 207, 162), rgb(188, 159, 108), rgb(248, 236, 204), 21, 0.40, False) * 0.92, 0, 1), 'buff', 78)


# ---- frames ------------------------------------------------------------------
def screw(n, m, cy, cx, r, ang, h, albedo, metal, ao):
    y, x = np.mgrid[0:n, 0:m] + 0.5
    d = np.hypot(x - cx, y - cy)
    sink = np.exp(-((d - r * 1.12) / (r * 0.16)) ** 2)
    ao *= 1 - 0.75 * sink
    inside = d < r
    dome = np.sqrt(np.clip(1 - (d / (r * 1.25)) ** 2, 0, 1)) * r * 0.55
    u = (x - cx) * np.cos(ang) + (y - cy) * np.sin(ang)
    slot = np.exp(-(u / (r * 0.17)) ** 4)
    h[inside] = (h + dome - slot * r * 0.4)[inside]
    a = aged(n, m, np.clip(0.35 - 0.3 * (d / r), 0, 1), 60)
    albedo[inside] = a[inside]
    ao[inside] *= (1 - 0.78 * slot)[inside]


def frame(bar, pad, length, r, seed, screws):
    """A brass moulding round nothing: corners `pad`, sides that repeat."""
    n = (2 * pad + length) * K
    d = sdbox(n, n, 0.0, r * K)
    b = bar * K
    corner = np.zeros((n, n))
    if screws:       # a plate let into each corner
        y, x = np.mgrid[0:n, 0:n] + 0.5
        ex, ey = np.minimum(x, n - x), np.minimum(y, n - y)
        p = pad * K - 2
        corner = p - np.maximum(ex, ey) - np.maximum(0, (ex + ey) - 1.62 * p) * 0.72
        corner = np.where((ex < p) & (ey < p), corner, -1)
        t = np.maximum(np.minimum(d, b - d), np.minimum(d, corner))
    else:
        t = np.minimum(d, b - d)
    cover = np.clip(t + 0.5, 0, 1)
    round_ = min(b * 0.42, 5.0)
    e = np.clip(t / round_, 0, 1)
    h = np.sqrt(1 - (1 - e) ** 2) * round_ * 0.95
    if not screws:
        pass
    else:            # a bead run along the middle of the moulding
        bead = np.exp(-((d - b * 0.5) / (b * 0.13)) ** 2) * (corner < 3)
        h -= bead * 1.3
    h += 0.05 * tiled(nd.gaussian_filter(noise(192, 192, 0.9, lo=3, seed=seed), 1.2, mode='wrap'), n, n)
    lines = tiled(noise(192, 192, 0.0, stretch=0.02, seed=seed + 5), n, n)
    h += 0.018 * lines
    wear = np.clip(0.34 * (1 - np.abs(e - 0.55) * 2) + 0.10 * tiled(noise(192, 192, 1.0, seed=seed + 3), n, n), 0, 1)
    col = aged(n, n, wear, seed + 7)
    ao = 0.45 + 0.55 * np.clip(t / (round_ * 0.7), 0, 1)
    if screws:
        ao *= 1 - 0.45 * np.exp(-((d - b * 0.5) / (b * 0.13)) ** 2) * (corner < 3)
        c = pad * K * 0.42
        for i, (cy, cx) in enumerate(((c, c), (c, n - c), (n - c, c), (n - c, n - c))):
            screw(n, n, cy, cx, 2.9 * K, (0.5, 2.1, 1.2, 2.7)[i], h, col, None, ao)
    lit = light(h, col, np.full((n, n), 0.92), np.full((n, n), 0.38), ao)
    # the shadow it throws on the sheet it is screwed to
    sh = nd.gaussian_filter(np.clip(nd.shift(cover, (2.4, 1.6), order=1), 0, 1), 2.2) * (d > 0)
    a = cover + (1 - cover) * sh * 0.62
    lit = lit * (cover / np.maximum(a, 1e-3))[..., None]
    return lit, a


f, a = frame(5, 14, 64, 2.5, 100, True)
out['frame'] = save(f, 'frame', 90, a)
f, a = frame(3, 8, 64, 1.5, 130, False)
out['rim'] = save(f, 'rim', 90, a)


# ---- keys ----------------------------------------------------------------------
def key(state):
    """A key of the set: a cast bezel round a crackle-painted face."""
    n = (2 * 12 + 32) * K
    d = sdbox(n, n, 0.5, 4 * K)
    bez = 2.8 * K
    cover = np.clip(d + 0.5, 0, 1)
    e = np.clip(d / (bez * 0.5), 0, 1)
    up = np.sqrt(1 - (1 - e) ** 2)
    g = np.clip((d - bez) / (1.0 * K), 0, 1)          # down into the well
    down = state == 'on'
    face = step(bez + 0.8 * K, bez + 2.2 * K, d)      # and the face stands in it
    h = up * 4.2 - 5.0 * step(0, 1, g) + face * (1.4 if down else 4.2)
    is_face = step(bez + 0.4 * K, bez + 1.0 * K, d)
    crackle = tiled(noise(96, 96, 0.35, lo=7, seed=200), n, n)
    crackle = nd.gaussian_filter(crackle, 0.6, mode='wrap')
    h += is_face * 0.10 * crackle + (1 - is_face) * 0.05 * tiled(nd.gaussian_filter(noise(96, 96, 0.8, lo=3, seed=201), 1.2, mode='wrap'), n, n)
    wear_b = np.clip(0.42 * np.exp(-((d - bez * 0.42) / (bez * 0.30)) ** 2) + 0.09 * tiled(noise(96, 96, 1.0, seed=202), n, n), 0, 1)
    brass = aged(n, n, wear_b, 210)
    enamel = {'up': rgb(47, 43, 34), 'on': rgb(92, 70, 34), 'red': rgb(126, 30, 22)}[state]
    face_c = np.broadcast_to(enamel, (n, n, 3)) * (1 + 0.05 * crackle + 0.05 * tiled(noise(96, 96, 1.3, seed=204), n, n))[..., None]
    col = mix(brass, 1.0 * face_c, is_face)
    metal = 0.92 * (1 - is_face)
    ao = 0.5 + 0.5 * np.clip(d / (0.5 * K), 0, 1)
    ao *= 1 - 0.72 * np.exp(-((d - (bez + 1.1 * K)) / (0.9 * K)) ** 2)
    rough = 0.38 * (1 - is_face) + 0.42 * is_face
    lit = light(h, col, metal, rough, ao)
    y = (np.mgrid[0:n, 0:n][0] + 0.5) / n
    lit *= (1.10 - 0.24 * y)[..., None]
    if down:                                         # lamp behind it
        yy, xx = np.mgrid[0:n, 0:n] / n - 0.5
        glow = np.exp(-(xx ** 2 + yy ** 2) / 0.09) * is_face
        lit = lit + glow[..., None] * rgb(120, 78, 22) * 0.75
        lit = lit + (np.exp(-((d - bez * 0.45) / (bez * 0.4)) ** 2) * 0.28)[..., None] * rgb(255, 214, 130)
    return lit, cover


for s in ('up', 'on', 'red'):
    f, a = key(s)
    out['key-' + s] = save(f, 'key-' + s, 88, a)


# ---- gauges -------------------------------------------------------------------
def gauge():
    """A slot milled in the plate with a thin brass lip round it."""
    n, w = 20 * K, 48 * K
    d = sdbox(n, w, 0.5, 1.6 * K)
    lip = 2.4 * K
    t = np.minimum(d, lip - d)
    e = np.clip(t / (lip * 0.45), 0, 1)
    slot = step(lip - 0.5, lip + 0.5, d)
    h = np.sqrt(1 - (1 - e) ** 2) * 2.6 * (1 - slot)
    h += 0.05 * tiled(nd.gaussian_filter(noise(96, 96, 0.8, lo=3, seed=401), 1.2, mode='wrap'), n, w)
    col = aged(n, w, np.clip(0.40 * np.exp(-((d - lip * 0.4) / (lip * 0.3)) ** 2), 0, 1), 410)
    col = mix(col, rgb(20, 16, 11), slot)
    lit = light(h, col, 0.92 * (1 - slot), np.full((n, w), 0.38), 0.5 + 0.5 * np.clip(d / 2, 0, 1))
    y = np.mgrid[0:n, 0:w][0] + 0.5
    shade = step(lip, lip + 3.2 * K, y)             # the lip's shadow in the slot
    lit = lit * (1 - slot * (1 - (0.35 + 0.65 * shade)))[..., None]
    return lit, np.clip(d + 0.5, 0, 1)


f, a = gauge()
out['gauge'] = save(f, 'gauge', 90, a)


def bar(colour, worn, seed):
    """What fills one: a flat strip of metal, brushed along its length."""
    n, w = 10 * K, 120 * K
    y = (np.mgrid[0:n, 0:w][0] + 0.5) / n
    brush = tiled(noise(96, 360, 0.25, stretch=14, seed=seed), n, w)
    broad = tiled(noise(360, 360, 1.5, seed=seed + 1), n, w)
    e = np.clip(np.minimum(y, 1 - y) / 0.16, 0, 1)
    h = np.sqrt(1 - (1 - e) ** 2) * 2.4 + 0.10 * brush
    c = mix(np.broadcast_to(colour, (n, w, 3)), worn, np.clip(0.26 + 0.09 * brush + 0.07 * broad, 0, 1))
    return light(h, c, np.full((n, w), 0.55), np.full((n, w), 0.42)) * 1.06


for name, c, wn in (('brass', (196, 158, 92), (244, 218, 160)), ('amber', (190, 104, 34), (240, 166, 84)),
                    ('red', (150, 34, 24), (214, 88, 66)), ('sea', (62, 106, 116), (140, 184, 186))):
    out['bar-' + name] = save(bar(rgb(*c), rgb(*wn), 430), 'bar-' + name, 86)


# ---- the jewel lamp that says a key wants pressing ---------------------------
def jewel(colour):
    n = 14 * K * 2
    y, x = np.mgrid[0:n, 0:n] + 0.5
    x, y = (x - n / 2) / (n / 2), (y - n / 2) / (n / 2)
    d = np.hypot(x, y)
    R0 = 0.62
    ring = step(R0, R0 + 0.05, d) * (1 - step(0.86, 0.90, d))
    glass = 1 - step(R0 - 0.02, R0 + 0.02, d)
    z = np.sqrt(np.clip(1 - (d / R0) ** 2, 0, 1))
    c = colour * (0.42 + 0.65 * np.clip(0.55 * z + 0.6 * (x * 0.5 + y * 0.7), 0, 1))[..., None]
    c = c + (np.exp(-((x + 0.2) ** 2 + (y + 0.24) ** 2) / 0.012) * 0.85)[..., None]
    t = (d - 0.74) / 0.12
    hh = np.sqrt(np.clip(1 - t * t, 0, 1)) * 6
    r = light(hh, np.broadcast_to(BRASS * 1.1, (n, n, 3)), np.ones((n, n)), np.full((n, n), 0.4))
    img = c * glass[..., None] + r * (1 - glass)[..., None]
    return img, np.clip(glass + ring, 0, 1)


f, a = jewel(rgb(70, 214, 128))
out['jewel'] = save(f, 'jewel', 90, a)

# ---- the castings on the keys ---------------------------------------------------
icons = json.load(open(f'{W}/icons.json'))
Q = 36 * K
strip, stripa = [], []
METALS = {0: (BRASS * 1.12, BRASS_WORN, BRASS_DARK), 1: (STEEL, STEEL_WORN, STEEL_DARK), 2: (COPPER, rgb(244, 172, 124), rgb(84, 40, 22)),
          3: (rgb(34, 28, 20), rgb(70, 58, 40), rgb(14, 11, 8)), 4: (rgb(196, 42, 30), rgb(255, 130, 100), rgb(90, 14, 10)), 5: (rgb(255, 214, 132), rgb(255, 238, 190), rgb(200, 140, 60))}
for name, layers in icons.items():
    N = 432
    u = N / 32
    H = np.zeros((N, N)); C = np.zeros((N, N, 3)); M = np.zeros((N, N)); A = np.zeros((N, N)); G = np.zeros((N, N))
    AO = np.ones((N, N))
    for i, l in enumerate(layers):
        mask = np.asarray(Image.open(f'{W}/{name}-{i}.png').convert('L'), float) / 255
        inside = nd.distance_transform_edt(mask > 0.5)
        e = np.clip(inside / (l['r'] * u), 0, 1)
        hh = np.sqrt(1 - (1 - e) ** 2) * l['h'] * u * 0.62
        hh = nd.gaussian_filter(hh, 1.2)
        on = mask > 0.5
        if l['m'] == 3:                # cut in, not standing up
            hh = np.maximum(H.max() * 0.0, H - 0.25 * u + 0.25 * hh) if i else hh * 0.5
        base, worn, dark = METALS[l['m']]
        wear = np.clip(0.50 * np.exp(-((e - 0.45) / 0.35) ** 2) + 0.09 * tiled(noise(192, 192, 0.9, seed=300 + i), N, N), 0, 1)
        if l['m'] == 3:
            wear = wear * 0.3
        c = aged(N, N, wear, 310 + i, base, worn, dark)
        rim = np.exp(-(inside / (0.28 * u)) ** 2)
        AO = np.where(on, 1 - 0.45 * rim, AO)
        H = np.where(on, hh if l['m'] != 3 else hh, H)
        C = np.where(on[..., None], c, C)
        M = np.where(on, {3: 0.35, 4: 0.25, 5: 0.0}.get(l['m'], 0.95), M)
        G = np.where(on, 1.0 if l['m'] == 5 else 0.0, G)
        A = np.maximum(A, mask)
    H += 0.30 * tiled(nd.gaussian_filter(noise(192, 192, 0.9, lo=2, seed=330), 2.0, mode='wrap'), N, N) * (A > 0.5)
    lit = light(nd.gaussian_filter(H, 0.8), C, M, np.full((N, N), 0.42), AO)
    lit = np.clip(lit * 1.22, 0, 1)
    lit = mix(lit, C, G * 0.85)
    # what it throws on the face of the key
    sh = nd.gaussian_filter(nd.shift(A, (0.62 * u, 0.42 * u), order=1), 0.5 * u) * 0.8
    aa = A + (1 - A) * sh
    img = np.dstack([lit * A[..., None], aa])
    s = N // Q
    small = img.reshape(Q, s, Q, s, 4).mean((1, 3))
    strip.append(small[..., :3] / np.maximum(small[..., 3:], 1e-3)); stripa.append(small[..., 3])
out['icons'] = save(np.hstack(strip), 'icons', 90, np.hstack(stripa))
order = list(icons)

css = ['/* MATERIALS: written by build/ui/materials.py; do not edit by hand. */', ':root {']
css += [f'  --m-{k}: {v};' for k, v in out.items()]
css += [f"  --ki-botsoff: {100 * order.index('botsoff') / (len(order) - 1):.4f}%;"]
css += ['}']
css += [f'.ki-{k} {{ background-position: {100 * i / (len(order) - 1):.4f}% 0; }}' for i, k in enumerate(order)]
css += [f'.ki {{ background-size: {len(order) * 100}% 100%; }}', '/* END MATERIALS */']
css = '\n'.join(css) + '\n'
t = open(CSS).read()
if '/* MATERIALS:' in t:
    t = re.sub(r'/\* MATERIALS:.*?/\* END MATERIALS \*/\n', lambda _: css, t, flags=re.S)
else:
    at = t.index('/* =====================================================================\n   THE CHART ROOM')
    t = t[:at] + css + '\n' + t[at:]
open(CSS, 'w').write(t)
print('css', len(css) // 1024, 'KB')
