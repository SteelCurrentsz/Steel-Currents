"""The town's surfaces. python build/town/tiles.py <dir> [name ...]"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from kit import Tile, P, lin

W0, W1, S0, S1 = 1.02, 2.18, 0.92, 2.56        # an ordinary sash window


def common(t):
    m = {}
    m['paint'] = t.mat('paint', '#e6e0d2', 0.6, 0, var=0.1, grime=0.5, bump=0.12)
    m['dark'] = t.mat('dark', '#2b3330', 0.55, 0, var=0.12, grime=0.3, bump=0.12)
    m['stone'] = t.mat('stone', '#c9c1ae', 0.88, 0.35, var=0.14, grime=0.6, bump=0.35, streak=0.4)
    m['glass'] = t.mat('glass', '#27302f', 0.08, 0, 1, var=0.06, grime=0.1, bump=0)
    m['iron'] = t.mat('iron', '#23262a', 0.5, 0, var=0.15, grime=0.2, bump=0.2)
    m['wood'] = t.mat('wood', '#8b7355', 0.85, 0, var=0.2, grime=0.5, bump=0.4)
    m['tape'] = t.mat('tape', '#cfc3a2', 0.9, 0, var=0.08, grime=0.3, bump=0.05)
    m['cloth'] = t.mat('cloth', '#b9b09a', 0.95, 0, var=0.1, grime=0.1, bump=0.1)
    m['black'] = t.mat('black', '#0c0c0c', 0.95, 0, var=0.1, grime=0, bump=0)
    return m


def sash(t, m, x0, x1, z0, z1, y=0.13, frame='paint', panes=(2, 2), raised=0.0, tape=False, bar=0.022):
    f = m[frame]
    w = 0.055
    t.plane(y + 0.24, m['black'], x0 - 0.02, x1 + 0.02, z0 - 0.02, z1 + 0.02)
    # The box it slides in.
    t.box(x0, x0 + w, z0, z1, y - 0.03, y + 0.1, f)
    t.box(x1 - w, x1, z0, z1, y - 0.03, y + 0.1, f)
    t.box(x0, x1, z1 - w, z1, y - 0.03, y + 0.1, f)
    t.box(x0, x1, z0, z0 + 0.045, y - 0.03, y + 0.1, f)
    mid = (z0 + z1) / 2
    for k, (a, b, yy) in enumerate(((z0 + 0.04 + raised, mid + 0.025 + raised, y + 0.055), (mid - 0.025, z1 - w, y))):
        a0, a1 = x0 + w, x1 - w
        t.plane(yy + 0.02, m['glass'], a0, a1, a, b)
        t.box(a0, a0 + 0.045, a, b, yy, yy + 0.04, f, 0.006)
        t.box(a1 - 0.045, a1, a, b, yy, yy + 0.04, f, 0.006)
        t.box(a0, a1, a, a + (0.07 if k == 0 else 0.045), yy, yy + 0.04, f, 0.006)
        t.box(a0, a1, b - 0.045, b, yy, yy + 0.04, f, 0.006)
        nx, nz = panes
        for i in range(1, nx):
            x = a0 + (a1 - a0) * i / nx
            t.box(x - bar / 2, x + bar / 2, a, b, yy + 0.004, yy + 0.034, f, 0.004)
        for i in range(1, nz):
            z = a + (b - a) * i / nz
            t.box(a0, a1, z - bar / 2, z + bar / 2, yy + 0.004, yy + 0.034, f, 0.004)
        if tape:
            for i in range(nx):
                for j in range(nz):
                    px0, px1 = a0 + (a1 - a0) * i / nx, a0 + (a1 - a0) * (i + 1) / nx
                    pz0, pz1 = a + (b - a) * j / nz, a + (b - a) * (j + 1) / nz
                    cx, cz, L = (px0 + px1) / 2, (pz0 + pz1) / 2, math.hypot(px1 - px0, pz1 - pz0) / 2
                    an = math.atan2(pz1 - pz0, px1 - px0)
                    for s in (1, -1):
                        t.box(cx - L, cx + L, cz - 0.016, cz + 0.016, yy + 0.012, yy + 0.016, m['tape'], 0.001, tilt=s * an)


def sill(t, mat, x0, x1, z, h=0.09, out=0.09, over=0.09):
    t.box(x0 - over, x1 + over, z - h, z, -out, 0.16, mat, 0.012)


def keyed(t, mat, x0, x1, z, h=0.2, out=0.02, n=9, key=True):
    """A flat arch: its stones fanned from a point below."""
    cx = (x0 + x1) / 2
    over = 0.12
    a, b = x0 - over, x1 + over
    V, F, C = [], [], []
    r = 1.2
    for i in range(n):
        u0, u1 = a + (b - a) * i / n + 0.004, a + (b - a) * (i + 1) / n - 0.004
        k = key and i == n // 2
        top, o = z + h + (0.05 if k else 0), out + (0.03 if k else 0)
        s0, s1 = cx + (u0 - cx) * r, cx + (u1 - cx) * r
        i0 = len(V)
        for y in (-o, 0.1):
            V += [(u0, y, z), (u1, y, z), (s1, y, top), (s0, y, top)]
        F += [tuple(i0 + q for q in f) for f in ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))]
        C += [[1 + t.rng.gauss(0, 0.07)] * 3] * 8
    t.mesh(V, F, mat, np.array(C))


def door(t, m, x0, x1, z1, y=0.14, colour='#2f4238', glazed=True):
    d = t.mat('door', colour, 0.5, 0, var=0.14, grime=0.4, bump=0.2)
    t.plane(y + 0.1, m['black'], x0, x1, 0, z1)
    t.box(x0, x0 + 0.07, 0, z1, y - 0.05, y + 0.1, m['paint'])
    t.box(x1 - 0.07, x1, 0, z1, y - 0.05, y + 0.1, m['paint'])
    t.box(x0, x1, z1 - 0.07, z1, y - 0.05, y + 0.1, m['paint'])
    top = z1 - 0.07
    if glazed:
        t.box(x0, x1, z1 - 0.5, z1 - 0.43, y - 0.05, y + 0.1, m['paint'])
        t.plane(y + 0.03, m['glass'], x0 + 0.07, x1 - 0.07, z1 - 0.43, z1 - 0.07)
        for i in (1, 2, 3):
            x = x0 + 0.07 + (x1 - x0 - 0.14) * i / 4
            t.box(x - 0.012, x + 0.012, z1 - 0.43, z1 - 0.07, y, y + 0.03, m['paint'], 0.003)
        top = z1 - 0.5
    t.box(x0 + 0.07, x1 - 0.07, 0.02, top, y + 0.02, y + 0.07, d, 0.004)
    w = (x1 - x0 - 0.14)
    for i in range(2):
        a = x0 + 0.07 + w * (0.09 + 0.45 * i)
        b = a + w * 0.37
        for z0, z in ((0.22, 0.85), (1.05, top - 0.15)):
            for q in ((a, b, z0, z0 + 0.03), (a, b, z - 0.03, z), (a, a + 0.03, z0, z), (b - 0.03, b, z0, z)):
                t.box(*q, y + 0.002, y + 0.03, d, 0.006)
            t.box(a + 0.06, b - 0.06, z0 + 0.06, z - 0.06, y + 0.006, y + 0.03, d, 0.015)
    t.box(x1 - 0.2, x1 - 0.15, 1.0, 1.05, y - 0.05, y + 0.03, t.mat('brass', '#8d7434', 0.35, 0, var=0.1, grime=0.2, bump=0), 0.015)
    t.box(x0 - 0.1, x1 + 0.1, 0, 0.06, -0.1, 0.2, m['stone'], 0.01)


# ---------------------------------------------------------------- walls

def brick(t, kind):
    m = common(t)
    b = t.mat('brick', '#d9cfc6', 0.92, 1, var=0.14, grime=0.4, bump=0.5, streak=0.3)
    j = t.mat('joint', '#a39a89', 0.96, 0.15, var=0.12, grime=0.5, bump=0.5)
    if kind == 'g':
        h = t.opening(1.05, 2.15, 0.0, 2.5)
        t.brickwork([h], b, j)
        door(t, m, *h[:2], h[3])
        keyed(t, m['stone'], h[0], h[1], h[3], 0.22)
        return
    if kind == 'p':
        t.brickwork([], b, j)
        return
    h = t.opening(W0, W1, S0, S1)
    t.brickwork([h], b, j)
    sash(t, m, *h, raised=0.34 if kind == 'b' else 0, tape=kind == 'b')
    sill(t, m['stone'], h[0], h[1], h[2])
    keyed(t, m['stone'], h[0], h[1], h[3], 0.23)


def stucco(t, kind):
    m = common(t)
    s = t.mat('stucco', '#ebe5d8', 0.95, 1, var=0.1, grime=0.55, bump=0.6, streak=0.55)
    sh = t.mat('shutter', '#7d8a7c', 0.75, 0.12, var=0.16, grime=0.5, bump=0.3)
    if kind == 'p':
        t.slab([], 0, s)
        return
    if kind == 'g':
        h = t.opening(1.02, 2.18, 0.0, 2.55)
        t.slab([h], 0, s)
        door(t, m, *h[:2], h[3], colour='#5a3f2c')
        for x in (h[0] - 0.17, h[1]):
            t.box(x, x + 0.17, 0, h[3] + 0.17, -0.035, 0.08, m['stone'])
        t.box(h[0], h[1], h[3], h[3] + 0.17, -0.035, 0.08, m['stone'])
        return
    h = t.opening(1.08, 2.12, 0.72, 2.55)
    t.slab([h], 0, s)
    sash(t, m, *h, panes=(2, 3))
    for x in (h[0] - 0.13, h[1]):
        t.box(x, x + 0.13, h[2] - 0.02, h[3] + 0.13, -0.025, 0.06, m['stone'])
    t.box(h[0], h[1], h[3], h[3] + 0.13, -0.025, 0.06, m['stone'])
    sill(t, m['stone'], h[0], h[1], h[2], 0.08, 0.1, 0.16)
    w = (h[1] - h[0]) / 2
    for s_ in (0, 1):
        if kind == 'a':
            x0 = h[0] - 0.06 - w if s_ == 0 else h[1] + 0.06
            y = -0.075
        else:
            x0 = h[0] + w * s_
            y = 0.03
        L = [(x0, x0 + 0.055, h[2], h[3], y, y + 0.045, 1), (x0 + w - 0.055, x0 + w, h[2], h[3], y, y + 0.045, 1)]
        for z in (h[2], (h[2] + h[3]) / 2 - 0.03, h[3] - 0.07):
            L.append((x0, x0 + w, z, z + 0.07, y, y + 0.045, 1))
        n = 30
        for i in range(n):
            z = h[2] + 0.08 + (h[3] - h[2] - 0.16) * i / n
            L.append((x0 + 0.05, x0 + w - 0.05, z, z + 0.05, y + 0.005, y + 0.02, 1 + t.rng.gauss(0, 0.05), (0.6, 0, 0)))
        t.boxes(L, sh, 0.004)


def ashlar(t, mat, joint, holes, rows=8, w=0.8, deep=0.0, var=0.07, chamfer=0.008):
    t.slab(holes, 0.012, joint)
    h = P / rows
    L = []
    n = round(P / w)
    for r in range(rows):
        for i in range(n):
            x = i * P / n + (r % 2) * P / n / 2
            for off in (0, -P):
                a0, a1 = x + off + 0.004, x + off + P / n - 0.004
                if a1 < 0 or a0 > P:
                    continue
                z0, z1 = r * h + 0.004, (r + 1) * h - 0.004
                cut = [(a0, a1, z0, z1)]
                for hx0, hx1, hz0, hz1 in holes:
                    nxt = []
                    for c0, c1, d0, d1 in cut:
                        if c1 <= hx0 or c0 >= hx1 or d1 <= hz0 or d0 >= hz1:
                            nxt.append((c0, c1, d0, d1))
                            continue
                        if c0 < hx0 - 0.03:
                            nxt.append((c0, hx0, d0, d1))
                        if c1 > hx1 + 0.03:
                            nxt.append((hx1, c1, d0, d1))
                        a, b = max(c0, hx0), min(c1, hx1)
                        if d0 < hz0 - 0.03:
                            nxt.append((a, b, d0, hz0))
                        if d1 > hz1 + 0.03:
                            nxt.append((a, b, hz1, d1))
                    cut = nxt
                rr = np.random.RandomState(t.seed * 1000 + r * 50 + i)
                s = 1 + rr.normal(0, var)
                c = np.array([s, s * (1 + rr.normal(0, 0.012)), s * (1 + rr.normal(0, 0.025))])
                for q in cut:
                    L.append((*q, -deep + rr.uniform(-0.002, 0.002), 0.1, c))
    keep = t.boxes
    t._raw_b = chamfer
    k = t.mesh
    t.mesh = lambda v, f, mm, cc=None, smooth=False, wrap=True: k(v, f, mm, cc, smooth, False)
    keep(L, mat, chamfer)
    t.mesh = k


def stone(t, kind):
    m = common(t)
    a = t.mat('ashlar', '#e6decd', 0.9, 1, var=0.12, grime=0.55, bump=0.45, streak=0.5)
    j = t.mat('joint', '#8f8676', 0.96, 0.6, var=0.1, grime=0.4, bump=0.3)
    if kind == 'p':
        ashlar(t, a, j, [])
        return
    if kind == 'g':
        h = t.opening(0.85, 2.35, 0.55, 2.62)
        ashlar(t, a, j, [h], rows=6, w=1.07, deep=0.03, chamfer=0.028)
        sash(t, m, *h, panes=(3, 2), y=0.18, frame='dark')
        keyed(t, a, h[0], h[1], h[3], 0.42, 0.05, 9)
        sill(t, a, h[0], h[1], h[2], 0.14, 0.1, 0.06)
        L = [(x, x + 0.022, h[2], h[2] + 0.8, 0.02, 0.045, 1) for x in np.arange(h[0] + 0.1, h[1], 0.13)]
        t.boxes(L + [(h[0], h[1], h[2] + z, h[2] + z + 0.03, 0.022, 0.05, 1) for z in (0.12, 0.7)], m['iron'], 0.005)
        return
    h = t.opening(W0, W1, 0.86, 2.6)
    ashlar(t, a, j, [h])
    sash(t, m, *h, panes=(2, 2), raised=0.2 if kind == 'b' else 0, tape=kind == 'b')
    for x in (h[0] - 0.16, h[1]):
        t.box(x, x + 0.16, h[2], h[3], -0.05, 0.08, a)
    sill(t, a, h[0], h[1], h[2], 0.12, 0.13, 0.22)
    for x in (h[0] - 0.12, h[1] + 0.0):
        t.box(x, x + 0.12, h[2] - 0.32, h[2] - 0.12, -0.09, 0.08, a, 0.03)
    t.box(h[0] - 0.18, h[1] + 0.18, h[3], h[3] + 0.17, -0.055, 0.08, a)
    t.box(h[0] - 0.24, h[1] + 0.24, h[3] + 0.17, h[3] + 0.22, -0.12, 0.08, a)
    t.box(h[0] - 0.29, h[1] + 0.29, h[3] + 0.22, h[3] + 0.27, -0.115, 0.08, a)


def deco(t, kind):
    m = common(t)
    c = t.mat('cast', '#e9e2d2', 0.9, 1, var=0.09, grime=0.55, bump=0.35, streak=0.6)
    j = t.mat('joint', '#8f8676', 0.96, 0.6, var=0.1, grime=0.4, bump=0.3)
    if kind == 'g':
        h = t.opening(0.62, 2.58, 0.5, 2.7)
        ashlar(t, c, j, [h], rows=5, w=1.6, deep=0.02, chamfer=0.02)
        sash(t, m, *h, panes=(4, 2), y=0.16, frame='dark')
        for k in range(3):
            t.box(h[0] - 0.08 * (k + 1), h[0] - 0.08 * k, 0, h[3] + 0.08 * (k + 1), -0.06 + 0.02 * k, 0.1, c)
            t.box(h[1] + 0.08 * k, h[1] + 0.08 * (k + 1), 0, h[3] + 0.08 * (k + 1), -0.06 + 0.02 * k, 0.1, c)
            t.box(h[0] - 0.08 * k, h[1] + 0.08 * k, h[3] + 0.08 * k, h[3] + 0.08 * (k + 1), -0.06 + 0.02 * k, 0.1, c)
        return
    h = t.opening(0.62, 2.58, 0.95, 2.72)
    t.slab([h, (0.5, 2.7, 0.05, 0.86)], 0, c)
    ashlar(t, c, j, [(0.42, 2.78, -1, 5)], rows=4, w=3.2)
    # Three lights between piers, a spandrel panel under them.
    n = 3
    w = (h[1] - h[0]) / n
    for i in range(n):
        sash(t, m, h[0] + w * i + 0.02, h[0] + w * (i + 1) - 0.02, h[2], h[3], panes=(1, 2), y=0.17, frame='dark',
             raised=0.3 if kind == 'b' and i == 1 else 0, tape=kind == 'b')
    sill(t, c, h[0], h[1], h[2], 0.09, 0.05, 0.03)
    t.box(0.5, 2.7, 0.05, 0.86, 0.05, 0.2, c)
    L = []
    for i in range(9):
        x = 0.62 + i * 0.22
        L.append((x + 0.02, x + 0.17, 0.12, 0.8, 0.02, 0.12, 1))
        L.append((x + 0.06, x + 0.13, 0.2, 0.72, -0.004, 0.12, 1))
    t.boxes(L, c, 0.02)
    for x in (0.0, 0.14, 0.28):
        t.box(x + 0.02, x + 0.12, 0, P, -0.075 + x * 0.12, 0.1, c, 0.015)
        t.box(P - x - 0.12, P - x - 0.02, 0, P, -0.075 + x * 0.12, 0.1, c, 0.015)


def wood(t, kind):
    m = common(t)
    w = t.mat('clap', '#e8e4da', 0.8, 1, var=0.1, grime=0.45, bump=0.35, streak=0.45, scale=1.4)
    h = None
    if kind == 'g':
        h = t.opening(1.08, 2.12, 0.0, 2.4)
    elif kind != 'p':
        h = t.opening(W0 + 0.03, W1 - 0.03, 0.9, 2.45)
    n = 22
    L = []
    for i in range(n):
        z = i * P / n
        joint = t.rng.uniform(0.2, 3.0)
        s = 1 + t.rng.gauss(0, 0.05)
        for a, b in ((joint - P + 0.003, joint - 0.003), (joint + 0.003, joint + P - 0.003)):
            segs = [(max(a, -0.2), min(b, P + 0.2))]
            if h and z + 0.1 > h[2] and z < h[3]:
                segs = [q for s0, s1 in segs for q in ((s0, min(s1, h[0])), (max(s0, h[1]), s1)) if q[1] - q[0] > 0.03]
            for s0, s1 in segs:
                L.append((s0, s1, z, z + P / n + 0.02, -0.012, 0.012, s, (-0.13, 0, 0)))
    k = t.mesh
    t.slab([h] if h else [], 0.02, w)
    t.mesh = lambda v, f, mm, cc=None, smooth=False, wrap=True: k(v, f, mm, cc, smooth, False)
    t.boxes(L, w, 0.003)
    t.mesh = k
    if kind == 'p':
        return
    if kind == 'g':
        door(t, m, h[0], h[1], h[3], y=0.08, colour='#4b2c25', glazed=False)
    else:
        sash(t, m, *h, panes=(3, 2), y=0.07, raised=0.4 if kind == 'b' else 0)
        sill(t, m['paint'], h[0], h[1], h[2], 0.05, 0.08, 0.13)
    for x in (h[0] - 0.12, h[1]):
        t.box(x, x + 0.12, h[2], h[3] + 0.0, -0.045, 0.06, m['paint'])
    t.box(h[0] - 0.14, h[1] + 0.14, h[3], h[3] + 0.14, -0.05, 0.06, m['paint'])
    t.box(h[0] - 0.17, h[1] + 0.17, h[3] + 0.14, h[3] + 0.17, -0.09, 0.06, m['paint'])


def ware(t, kind):
    m = common(t)
    b = t.mat('brick', '#cfc3b8', 0.93, 1, var=0.16, grime=0.6, bump=0.55, streak=0.55)
    j = t.mat('joint', '#8d8373', 0.96, 0.15, var=0.12, grime=0.6, bump=0.5)
    if kind == 'g':
        h = t.opening(0.6, 2.6, 0.0, 2.55)
        t.brickwork([h], b, j, bond='english')
        L = [(0.6 + 2.0 * i / 12 + 0.004, 0.6 + 2.0 * (i + 1) / 12 - 0.004, 0.02, 2.5, 0.14, 0.18, 1 + t.rng.gauss(0, 0.1)) for i in range(12)]
        g = t.mat('green', '#4c5a48', 0.8, 0, var=0.22, grime=0.6, bump=0.4, streak=0.5)
        t.boxes(L, g, 0.006)
        for z in (0.25, 1.2, 2.2):
            t.box(0.62, 1.58, z, z + 0.14, 0.105, 0.15, g)
            t.box(1.62, 2.58, z, z + 0.14, 0.105, 0.15, g)
        for x in (0.62, 1.62):
            for z in (0.31, 2.26):
                t.box(x, x + 0.7, z, z + 0.05, 0.09, 0.12, m['iron'], 0.004)
        t.box(0.3, 2.9, 2.55, 2.83, -0.02, 0.2, m['iron'])
        for i in range(9):
            t.box(0.42 + i * 0.29, 0.47 + i * 0.29, 2.66, 2.71, -0.04, 0.1, m['iron'], 0.015)
        t.box(0.5, 2.7, 0, 0.06, -0.06, 0.2, m['stone'])
        return
    h = t.opening(0.68, 2.52, 0.8, 2.6)
    t.brickwork([h], b, j, bond='english')
    t.plane(0.4, m['black'], 0.6, 2.6, 0.7, 2.7)
    # Iron casements, small panes: some gone, one or two mended with board.
    nx, nz = 6, 5
    for i in range(nx):
        for k in range(nz):
            x0, x1 = h[0] + (h[1] - h[0]) * i / nx, h[0] + (h[1] - h[0]) * (i + 1) / nx
            z0, z1 = h[2] + (h[3] - h[2]) * k / nz, h[2] + (h[3] - h[2]) * (k + 1) / nz
            r = t.rng.random()
            if r < 0.12:
                continue
            t.plane(0.175, m['wood'] if r < 0.17 else m['glass'], x0, x1, z0, z1)
    L = [(h[0] + (h[1] - h[0]) * i / nx - 0.014, h[0] + (h[1] - h[0]) * i / nx + 0.014, h[2], h[3], 0.14, 0.18, 1) for i in range(nx + 1)]
    L += [(h[0], h[1], h[2] + (h[3] - h[2]) * k / nz - 0.014, h[2] + (h[3] - h[2]) * k / nz + 0.014, 0.142, 0.18, 1) for k in range(nz + 1)]
    t.boxes(L, m['iron'], 0.004)
    sill(t, m['stone'], h[0], h[1], h[2], 0.12, 0.07, 0.08)
    keyed(t, b, h[0], h[1], h[3], 0.23, 0.012, 21, False)
    t.box(-0.23, 0.23, 0, P, -0.055, 0.1, b, 0.01, 0.9)


def shop(t, kind):
    m = common(t)
    p = t.mat('front', '#cfcabf', 0.55, 1, var=0.12, grime=0.45, bump=0.12)
    h = t.opening(0.3, 2.9, 0.62, 2.35)
    t.slab([h, (0.2, 3.0, 2.45, 2.92)], 0, p)
    t.box(0.0, 0.2, 0, P, -0.07, 0.1, p)
    t.box(3.0, 3.2, 0, P, -0.07, 0.1, p)
    # The fascia, the cornice over it, a stall riser of tiles.
    t.box(0.2, 3.0, 2.45, 2.92, -0.02, 0.1, p)
    t.box(-0.1, 3.3, 2.94, 3.0, -0.11, 0.1, p)
    t.box(-0.1, 3.3, 3.0, 3.06, -0.12, 0.1, p)
    tile = t.mat('tile', '#3e4c44', 0.25, 0, var=0.12, grime=0.4, bump=0.05)
    t.boxes([(0.2 + i * 0.2 + 0.004, 0.4 + i * 0.2 - 0.004, 0.06 + k * 0.17, 0.225 + k * 0.17, -0.02, 0.05, 1 + t.rng.gauss(0, 0.08)) for i in range(14) for k in range(3)], tile, 0.006)
    t.box(0.2, 3.0, 0, 0.06, -0.04, 0.1, m['stone'])
    t.box(0.2, 3.0, 0.57, 0.63, -0.06, 0.2, m['wood'])
    if kind == 'b':
        # Boarded over, with what planks there were.
        L = []
        z = 0.63
        while z < 2.36:
            w = t.rng.uniform(0.13, 0.2)
            L.append((0.22 + t.rng.uniform(0, 0.1), 2.98 - t.rng.uniform(0, 0.12), z, z + w - 0.008, 0.02, 0.05, 1 + t.rng.gauss(0, 0.16), (0, t.rng.gauss(0, 0.008), 0)))
            z += w
        t.boxes(L, m['wood'], 0.005)
        for x in (0.7, 2.4):
            t.box(x, x + 0.12, 0.6, 2.4, -0.01, 0.03, m['wood'], 0.005, 0.8)
        return
    t.plane(0.42, m['black'], 0.2, 3.0, 0.6, 2.4)
    t.plane(0.09, m['glass'], 0.3, 2.9, 0.62, 2.35)
    for x in (0.3, 1.13, 2.03, 2.86):
        t.box(x - 0.02, x + 0.035, 0.62, 2.35, 0.05, 0.12, m['dark'], 0.006)
    t.box(0.3, 2.9, 1.93, 1.97, 0.05, 0.12, m['dark'], 0.006)
    for k in range(3):
        cx, cz, L = 0.72 + 0.87 * k, 1.28, 0.75
        for s in (1, -1):
            t.box(cx - L, cx + L, cz - 0.02, cz + 0.02, 0.084, 0.088, m['tape'], 0.001, tilt=s * 0.98)


# ---------------------------------------------------------------- roofs

def clay(t, _):
    c = t.mat('clay', '#e0d2c6', 0.9, 1, var=0.2, grime=0.5, bump=0.4, streak=0.3)
    t.plane(0.12, t.mat('under', '#3a332c', 1, 0, bump=0))
    nx, nz = 14, 10
    w, h = P / nx, P / nz
    a = np.linspace(0, 1, 13)
    # A pantile: a deep trough and a roll over its neighbour's edge.
    prof = np.where(a < 0.66, 0.02 * np.cos(a / 0.66 * 2 * math.pi) - 0.0, 0.02 + 0.032 * np.sin((a - 0.66) / 0.34 * math.pi))
    for i in range(nx):
        for k in range(nz):
            V, F = [], []
            j, s = t.rng.gauss(0, 0.004), 1 + t.rng.gauss(0, 0.14)
            for z, dy in ((-0.05, -0.022), (h + 0.02, 0.024)):
                for q, pr in zip(a, prof):
                    V.append((i * w + q * w * 1.04, dy + j - pr, k * h + z))
            V += [(v[0], v[1] + 0.022, v[2]) for v in V[:13]]
            F += [(q, q + 1, q + 14, q + 13) for q in range(12)] + [(q + 26, q + 27, q + 1, q) for q in range(12)]
            c3 = np.clip([s * (1 + t.rng.gauss(0, 0.05)), s, s * (1 - abs(t.rng.gauss(0, 0.05)))], 0.4, 1.4)
            t.mesh(V, F, c, np.tile(c3, (len(V), 1)), smooth=False)


def slate(t, _):
    s = t.mat('slate', '#dcdee2', 0.6, 1, var=0.16, grime=0.35, bump=0.4, streak=0.35)
    t.plane(0.1, t.mat('under', '#1d1d1f', 1, 0, bump=0))
    nx, nz = 12, 16
    L = []
    for k in range(nz):
        for i in range(nx):
            x, z = (i + 0.5 * (k % 2)) * P / nx, k * P / nz
            L.append((x + 0.003, x + P / nx - 0.003, z - 0.01, z + P / nz * 1.9, -0.005 + t.rng.uniform(-0.002, 0.002), 0.004, (1 + t.rng.gauss(0, 0.13)) * np.array([1, 1, 1 + t.rng.gauss(0, 0.04)]), (-0.035, t.rng.gauss(0, 0.005), 0)))
    for q in L:
        t.boxes([q], s, 0.003)


def felt(t, _):
    f = t.mat('felt', '#cfcac2', 0.96, 1, var=0.22, grime=0.6, bump=0.8)
    p = t.mat('pitch', '#6d6962', 0.6, 0.8, var=0.2, grime=0.3, bump=0.3)
    for i in range(4):
        t.box(i * 0.8 - 0.05, i * 0.8 + 0.8, 0, P, -0.004 * (i % 2) - 0.003, 0.05, f, 0.0005, 1 + t.rng.gauss(0, 0.05))
        t.box(i * 0.8 - 0.09, i * 0.8 - 0.03, 0, P, -0.012, 0.05, p, 0.0005)


def sheet(t, _):
    r = t.mat('tin', '#cdd0cf', 0.55, 1, var=0.2, grime=0.7, bump=0.15, streak=0.9)
    n = 42
    for k in range(2):
        for i in range(4):
            V, F = [], []
            x0, x1 = i * 0.8 - 0.02, i * 0.8 + 0.8
            xs = np.linspace(x0, x1, 80)
            s = 1 + t.rng.gauss(0, 0.1)
            for z, dy in ((k * 1.6 - 0.06, -0.012), (k * 1.6 + 1.62, 0.006)):
                for x in xs:
                    V.append((x, dy - 0.003 * (i % 2) - 0.012 * math.sin(x / P * n * 2 * math.pi), z))
            m = len(xs)
            F = [(q, q + 1, q + m + 1, q + m) for q in range(m - 1)]
            t.mesh(V, F, r, np.full((len(V), 3), s))
    b = t.mat('bolt', '#8a8580', 0.5, 0.6)
    t.boxes([(i * 0.4 + 0.05, i * 0.4 + 0.085, z, z + 0.035, -0.03, 0, 1) for i in range(8) for z in (0.1, 0.8, 1.7, 2.4)], b, 0.01)
    t.plane(0.05, r)


# ---------------------------------------------------------------- concrete, wreck, ground

def concrete(t, _):
    c = t.mat('conc', '#d9d5cb', 0.94, 1, var=0.2, grime=0.7, bump=0.55, streak=0.7)
    L = []
    n = 20
    for i in range(n):
        s = 1 + t.rng.gauss(0, 0.045)
        L.append((-0.2, P + 0.2, i * P / n + 0.0015, (i + 1) * P / n - 0.0015, t.rng.uniform(-0.003, 0.003), 0.08, s))
    k = t.mesh
    t.mesh = lambda v, f, mm, cc=None, smooth=False, wrap=True: k(v, f, mm, cc, smooth, False)
    t.boxes(L, c, 0.002)
    t.mesh = k
    t.plane(0.006, c)
    d = t.mat('hole', '#4a463f', 1, 0.5)
    t.boxes([(x, x + 0.035, z, z + 0.035, -0.005, 0.05, 1) for x in (0.8, 2.4) for z in (0.8, 2.4)], d, 0.012)


def chunk(rng, r, n=2):
    """A broken lump: a cube cut by planes at random."""
    import bmesh, bpy
    from mathutils import Vector
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.6)
    for _ in range(9):
        d = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        g = bm.verts[:] + bm.edges[:] + bm.faces[:]
        res = bmesh.ops.bisect_plane(bm, geom=g, plane_co=d * rng.uniform(0.55, 0.95), plane_no=d, clear_outer=True)
        ed = [e for e in res['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if ed:
            bmesh.ops.contextual_create(bm, geom=ed)
    bm.verts.index_update()
    V = np.array([v.co[:] for v in bm.verts]) * np.array([r, r, r])
    F = [tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    return V, F


def rubble(t, kind):
    """Dropped in from big to small, each lying on what is under it."""
    from kit import rot
    b = t.mat('brick', '#a8705a', 0.95, 0.55, var=0.2, grime=0.5, bump=0.5)
    c = t.mat('conc', '#aaa294', 0.96, 0.3, var=0.2, grime=0.5, bump=0.6)
    d = t.mat('dust', '#8d8474', 1, 0.35, var=0.25, grime=0.4, bump=1, scale=1.6)
    w = t.mat('wood', '#5f4d3a', 0.9, 0, var=0.25, grime=0.4, bump=0.5)
    t.plane(0.2, d)
    R = t.rng
    G = 64
    H = np.full((G, G), 0.2)

    def drop(V, F, mat, s, cx, cz, sink=0.35):
        r = max(V[:, 0].max(), V[:, 2].max())
        i0, k0 = int(cx / P * G), int(cz / P * G)
        n = max(1, int(r / P * G * 0.7))
        ii = np.arange(i0 - n, i0 + n + 1) % G
        kk = np.arange(k0 - n, k0 + n + 1) % G
        lie = np.percentile(H[np.ix_(ii, kk)], 40)
        y = lie - V[:, 1].max() * (1 - sink)
        y = max(y, -0.1 - V[:, 1].min())
        t.mesh(V + np.array([cx, y, cz]), F, mat, np.full((len(V), 3), s))
        H[np.ix_(ii, kk)] = np.minimum(H[np.ix_(ii, kk)], y + V[:, 1].min() * 0.6)
    big = 26 if kind == 'c' else 10
    for _ in range(big):
        V, F = chunk(R, R.uniform(0.14, 0.4))
        V = V * np.array([1, 0.6, 1])
        drop(V, F, c, 1 + R.gauss(0, 0.12), R.uniform(0, P), R.uniform(0, P))
    for _ in range(5):
        from kit import beveled
        V, F = beveled(R.uniform(0.7, 1.7), 0.07, R.uniform(0.07, 0.16), 0.006)
        V = V @ rot(R.gauss(0, 0.15), R.uniform(0, 3.1), R.gauss(0, 0.08)).T
        drop(V, F, w, 1 + R.gauss(0, 0.2), R.uniform(0, P), R.uniform(0, P), 0.2)
    for _ in range(820 if kind == 'b' else 260):
        from kit import beveled
        half = R.random() < 0.45
        V, F = beveled(0.225 * (R.uniform(0.35, 0.8) if half else 1), 0.075, 0.108, 0.006)
        V = V @ rot(R.gauss(0, 0.5), R.uniform(0, 6.28), R.gauss(0, 0.5)).T
        drop(V, F, b, max(0.4, 1 + R.gauss(0, 0.2)), R.uniform(0, P), R.uniform(0, P))
    for _ in range(420):
        V, F = chunk(R, R.uniform(0.02, 0.075))
        drop(V, F, c if R.random() < 0.6 else b, 1 + R.gauss(0, 0.18), R.uniform(0, P), R.uniform(0, P))


def planks(t, _):
    w = t.mat('wood', '#cbb89a', 0.88, 0.8, var=0.25, grime=0.5, bump=0.5)
    n = 16
    t.plane(0.06, t.mat('under', '#1a1713', 1, 0, bump=0))
    L = []
    for i in range(n):
        j = t.rng.uniform(0, P)
        for a, b in ((j - P + 0.004, j - 0.004), (j + 0.004, j + P - 0.004)):
            L.append((a, b, i * P / n + 0.004, (i + 1) * P / n - 0.004, t.rng.uniform(-0.004, 0.004), 0.04, 1 + t.rng.gauss(0, 0.14)))
    k = t.mesh
    t.mesh = lambda v, f, mm, cc=None, smooth=False, wrap=True: k(v, f, mm, cc, smooth, False)
    t.boxes(L, w, 0.005)
    t.mesh = k


def setts(t, _):
    s = t.mat('sett', '#b9b3a8', 0.8, 1, var=0.2, grime=0.4, bump=0.7)
    t.plane(0.028, t.mat('sand', '#6b6252', 1, 0.5, bump=1, scale=2))
    nx, nz = 16, 24
    for k in range(nz):
        L = []
        for i in range(nx):
            x, z = (i + 0.5 * (k % 2)) * P / nx, k * P / nz
            g = lambda: t.rng.uniform(0.005, 0.014)
            sh = 1 + t.rng.gauss(0, 0.15)
            L.append((x + g(), x + P / nx - g(), z + g(), z + P / nz - g(), t.rng.uniform(-0.008, 0.008), 0.08, [sh, sh, sh * (1 + t.rng.gauss(0, 0.05))], (t.rng.gauss(0, 0.03), t.rng.gauss(0, 0.02), t.rng.gauss(0, 0.03))))
        for q in L:
            t.boxes([q], s, 0.02)


def flags(t, _):
    s = t.mat('flag', '#c6c0b4', 0.88, 1, var=0.16, grime=0.6, bump=0.5)
    t.plane(0.02, t.mat('sand', '#5d564a', 1, 0.5, bump=1))
    rows = [0, 0.62, 1.3, 1.86, 2.56, 3.2]
    for r in range(5):
        x = t.rng.uniform(0, 0.8)
        end = x + P
        while x < end - 0.01:
            w = min(end - x, t.rng.uniform(0.6, 1.0))
            if end - x - w < 0.4:
                w = end - x
            sh = 1 + t.rng.gauss(0, 0.08)
            t.boxes([(x + 0.005, x + w - 0.005, rows[r] + 0.005, rows[r + 1] - 0.005, t.rng.uniform(-0.003, 0.003), 0.06, sh, (t.rng.gauss(0, 0.004), 0, t.rng.gauss(0, 0.004)))], s, 0.007)
            x += w


def tarmac(t, _):
    a = t.mat('tar', '#a5a29c', 0.95, 1, var=0.25, grime=0.55, bump=1, scale=2.2)
    t.plane(0.0, a)
    for _ in range(700):
        V, F = chunk(t.rng, t.rng.uniform(0.008, 0.02))
        t.mesh(V + np.array([t.rng.uniform(0, P), 0.004, t.rng.uniform(0, P)]), F, a, np.full((len(V), 3), 1 + t.rng.gauss(0.05, 0.2)))


def breach(t, kind):
    """A shell hole through a brick wall, its edge broken course by course. What is round it is
    left out (alpha), so it is laid over any wall."""
    b = t.mat('brick', '#a56b54', 0.95, 0.0, var=0.2, grime=0.5, bump=0.6)
    j = t.mat('mortar', '#9d9382', 1, 0.0, var=0.2, grime=0.4, bump=1)
    k = t.mat('black', '#0a0908', 1, 0, bump=0)
    R = t.rng
    ph = [R.uniform(0, 6.28) for _ in range(5)]

    def edge(a, r):
        return r * (1 + 0.13 * math.sin(2 * a + ph[0]) + 0.1 * math.sin(3 * a + ph[1]) + 0.08 * math.sin(5 * a + ph[2]) + 0.05 * math.sin(9 * a + ph[3]))
    c = P / 2
    r0 = 0.78
    course, L = 0.0762, []
    rows = int(P / course)
    for w, (rin, rout, y) in enumerate(((1.0, 1.28, 0.03), (0.86, 1.1, 0.14), (0.74, 0.98, 0.25))):
        for r in range(rows):
            for i in range(-1, 16):
                x = (i + 0.5 * ((r + w) % 2)) * 0.2286
                q = x + 0.112
                z = r * course + course / 2
                a = math.atan2(z - c, q - c)
                d = math.hypot(z - c, q - c) + R.gauss(0, 0.03)
                if edge(a, r0 * rin) < d < edge(a, r0 * rout) + 0.12:
                    s = max(0.35, 1 + R.gauss(0, 0.22) - 0.25 * w)
                    loose = d < edge(a, r0 * rin) + 0.12
                    e = 0.22 if loose else 0.02
                    L.append((x + 0.006, x + (0.222 if R.random() > 0.3 else 0.13), r * course + 0.005, (r + 1) * course - 0.005, y + R.uniform(0, 0.015), y + 0.1, s, (R.gauss(0, e * 0.4), R.gauss(0, e * 0.6), R.gauss(0, e))))
    t.boxes(L, b, 0.008)
    n = 72
    for rin, rout, y in ((0.0, 1.0, 0.41), (0.84, 1.24, 0.045), (0.76, 1.08, 0.155), (0.7, 1.0, 0.265)):
        V, F = [], []
        for i in range(n):
            a = i / n * 2 * math.pi
            for r in (rin, rout):
                q = edge(a, r0 * r) if r else 0.0
                V.append((c + math.cos(a) * q, y, c + math.sin(a) * q))
        F = [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)]
        t.mesh(V, F, k if rin == 0 else j, wrap=False)


def wear(t, _):
    """Not a surface: where a wall loses its skin first (its red), and how it cracks (its depth)."""
    m = t.mat('wear', '#ffffff', 0.9, 1, var=0.9, grime=0, bump=0.2, scale=0.9)
    t.plane(0, m)


LIST = [
    ('brick_a', brick, 'a', 3), ('brick_b', brick, 'b', 4), ('brick_g', brick, 'g', 5),
    ('stucco_a', stucco, 'a', 6), ('stucco_b', stucco, 'b', 7), ('stucco_g', stucco, 'g', 8),
    ('stone_a', stone, 'a', 9), ('stone_b', stone, 'b', 10), ('stone_g', stone, 'g', 11),
    ('deco_a', deco, 'a', 12), ('deco_b', deco, 'b', 13), ('deco_g', deco, 'g', 14),
    ('wood_a', wood, 'a', 15), ('wood_b', wood, 'b', 16), ('wood_g', wood, 'g', 17),
    ('ware_a', ware, 'a', 18), ('ware_b', ware, 'b', 28), ('ware_g', ware, 'g', 19),
    ('shop_a', shop, 'a', 20), ('shop_b', shop, 'b', 21),
    ('brick', brick, 'p', 22), ('stone', stone, 'p', 23), ('plaster', stucco, 'p', 24), ('boards', wood, 'p', 25),
    ('clay', clay, '', 26), ('slate', slate, '', 27), ('felt', felt, '', 29), ('tin', sheet, '', 30),
    ('concrete', concrete, '', 31), ('rubble_b', rubble, 'b', 32), ('rubble_c', rubble, 'c', 33), ('planks', planks, '', 34),
    ('setts', setts, '', 35), ('flags', flags, '', 36), ('tarmac', tarmac, '', 37),
    ('hole_a', breach, 'a', 38), ('hole_b', breach, 'b', 41), ('wear', wear, '', 40),
]

if __name__ == '__main__':
    out = sys.argv[1]
    only = sys.argv[2:]
    os.makedirs(out, exist_ok=True)
    for name, fn, kind, seed in LIST:
        if only and name not in only:
            continue
        t = Tile(name, seed)
        fn(t, kind)
        t.shoot(out, int(os.environ.get('SIZE', 512)))
        json.dump({'rects': t.rects}, open(os.path.join(out, name + '.json'), 'w'))
        print('BAKED', name, flush=True)
