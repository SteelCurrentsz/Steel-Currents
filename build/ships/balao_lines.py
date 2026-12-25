"""Steel Currents: Naval Battles. USS Balao's lines, off the Navy's booklet of general plans
for her class: USS Sand Lance (SS-381), outboard and inboard profiles, main deck, platform deck
and hold, 1943, and the type cross sections of USS Clamagore (SS-343). A submarine has two
skins to draw: her pressure hull and tanks, round and closed on top, and the casing her crew
walk on, a light free-flooding deck stood along it. Frames (F gives their feet abaft her
forward perpendicular), feet of half-breadth, feet over her base line."""
import math
from kitship import table, lerp

FT = .3048; BASE = -5.1
_f = [(0, 0), (35, 70), (62, 137.5), (69, 151.5), (103, 236.5), (104, 238.5), (106, 243.5), (137, 305.5)]


def F(f):
    """Feet abaft her forward perpendicular of a frame: they are not all as far apart."""
    if f <= 0: return 2*f
    for (a, u), (b, v) in zip(_f, _f[1:]):
        if f <= b: return u+(v-u)*(f-a)/(b-a)
    return 305.5+2*(f-137)


def fr(X):
    if X <= 0: return X/2
    for (a, u), (b, v) in zip(_f, _f[1:]):
        if X <= v: return a+(b-a)*(X-u)/(v-u)
    return 137+(X-305.5)/2


BOW, END = -5.5, 306.17
MID = (BOW+END)/2
def ZX(X): return (MID-X)*FT
def Z(f): return ZX(F(f))
def XZ(z): return MID-z/FT
def y(h): return h*FT+BASE
def by(rows): return table([(F(f), v) for f, v in rows])


# her keel, the line under her tail, her stem
KEEL = table([(2.0, 14.4), (3.2, 13.2), (6.6, 10.2), (11.1, 7.7), (15.6, 6.1), (21.2, 4.75), (30.2, 3.7), (41.9, 2.6), (57.8, 1.35), (68.5, .5), (80, 0), (228.8, 0), (241.7, 2.05), (257.2, 4.75), (264.3, 6.05), (270, 7.05), (275.5, 7.85), (281, 8.7), (287, 9.55), (293, 10.35), (298, 11.0), (301, 11.55), (303.5, 12.5), (305.2, 13.8), (END, 15.5)])
STEM = table([(6.1, 15.6), (7.7, 11.1), (10.2, 6.6), (13.2, 3.2), (14.95, 1.5), (18.7, -1.3), (23.7, -4.55), (25.2, -5.25), (26.5, -5.5), (27.4, -5.1), (27.85, -3.9)])
# her hull: widest breadth, how high it is, where it closes on top; how full she is under it and over it
WIDE = table([(F(f), b) for f, b in ((1.9, .1), (2.4, .42), (3.3, .85), (4.6, 1.55), (7.2, 2.7), (10, 3.62), (13, 4.62), (16, 5.45), (20, 6.62), (26, 7.95), (30, 8.55), (34.5, 9.15), (38.6, 10.03), (43.3, 11.1), (47.5, 11.9), (52.6, 12.63), (57.7, 13.24), (61, 13.52), (65, 13.68), (71.8, 13.68), (75, 13.56), (80.3, 13.2), (86.7, 12.42), (93.7, 11.33), (100, 10.13), (104.5, 9.2), (110, 8.17), (115, 7.25), (120, 6.32), (125, 5.24), (128, 4.56), (131, 3.86), (133, 3.2), (134.5, 2.5), (135.75, 1.6), (136.6, .85), (137.0, .52))]+[(END, .12)])
HIGH = by([(0, 12.4), (10, 12.5), (20, 12.5), (26, 12.2), (45, 12.3), (85, 12.4), (100, 12.9), (113, 14.0), (120, 15.1), (130, 15.3), (137, 15.6)])
CLOSE = by([(10, 20.0), (20, 20.6), (30, 20.8), (45, 21.0), (90, 21.0), (110, 21.3), (120, 21.4), (125, 20.9), (130, 20.3), (133, 19.75), (134.6, 19.45), (135.6, 18.85), (136.4, 17.75), (136.95, 16.6), (137.3, 15.7)])
UNDER = by([(0, .95), (10, .86), (20, .73), (26, .77), (35, .68), (45, .6), (55, .55), (100, .55), (113, .57), (137, .5)])
OVER = by([(20, 2.0), (30, 2.0), (50, 2.6), (85, 2.6), (105, 2.0), (137, 2.0)])
FLAT = by([(0, .06), (8, .12), (20, .3), (35, .7), (45, .8), (100, .8), (104, .5), (112, .1), (137, .03)])
# her casing: its deck, its deck's edge, the planking on it, how high it meets her hull
DECK = table([(-3.9, 27.85), (-2, 27.75), (0, 27.6), (6, 27.4), (16, 27.0), (30, 26.4), (40, 26.0), (50, 25.7), (70, 25.0), (95, 24.45), (120, 23.95), (137.5, 23.6), (153.7, 23.35), (180, 23.0), (204, 22.75), (229, 22.55), (251.5, 22.5), (271.5, 22.45), (274.5, 22.35), (277.5, 22.05), (279.6, 21.6), (281, 21.15), (281.5, 20.92)])
EDGE = table([(-5.5, .35), (-4.8, .82), (-2.6, 1.41), (2.7, 2.45), (10, 3.59), (20, 4.95), (30, 6.12), (40, 6.94), (50, 7.55), (60, 7.95), (68, 8.08), (80, 8.15), (105, 8.12), (120, 8.05), (126, 7.92), (134, 7.62), (143, 7.3), (152, 7.15), (229, 7.15), (238, 7.0), (245, 6.65), (251.5, 6.06), (261.5, 4.95), (266.5, 4.15), (271.5, 3.2), (276.5, 2.05), (279.4, 1.25), (280.8, .6), (281.5, .0)])
PLANK = by([(-1.9, .1), (-1, .5), (1.36, 1.36), (5, 2.34), (10, 3.5), (15, 4.57), (20, 5.43), (25, 6.05), (35, 6.45), (40, 6.58), (50, 6.55), (57.7, 6.45), (62, 5.75), (65, 5.66), (100, 5.66), (104, 5.55), (107, 5.2), (110, 4.6), (115, 3.5), (117.5, 2.87), (120, 1.97), (121.2, 1.45)])
MEET = by([(0, 16.6), (13, 16.6), (35, 17.0), (45, 17.9), (55, 18.6), (62, 18.9), (90, 19.0), (106, 19.0), (112, 19.3), (118, 19.7), (122, 20.35), (124, 20.7), (125, 20.9)])
NOSE = 281.5                                                                          # where her casing begins, aft


def round_(h, X):
    """Half-breadth of her round hull, feet, at a height and a place along her."""
    k, m, t, B = KEEL(X), HIGH(X), CLOSE(X), WIDE(X); fl = min(FLAT(X), B*.5)
    if h <= k: return 0.0
    if h <= m: s = min(1, (m-h)/max(.01, m-k)); return fl+(B-fl)*(1-s*s)**UNDER(X)
    if h >= t: return 0.0
    u = (h-m)/(t-m); p = OVER(X); return B*(1-u**p)**(.55 if p > 2.3 else .5+.05*(p-2)/.6)


def flare(h, X):
    """Forward, where casing and hull are one side sweeping out to her deck."""
    m, d = HIGH(X), DECK(X)
    if h <= m: return round_(h, X)
    w = min(1, (h-m)/max(.01, d-m)); s = STEM(h); a = WIDE(max(2.6, X+STEM(m)-s)); b = EDGE(X+STEM(27.4)-s) if h < 27.4 else EDGE(X); w = w*w*(3-2*w)*.35+w*.65; return a+(b-a)*w


def hull(h, X):
    """Her side below her casing."""
    if X >= F(23): return round_(h, X)
    if X <= F(14.5): return flare(h, X)
    t = (X-F(14.5))/(F(23)-F(14.5)); t = t*t*(3-2*t); return lerp(flare(h, X), round_(h, X), t)


def foot(X):
    """The foot of her casing's side: how far out it stands where it meets her."""
    b = hull(MEET(X), X); return max(b+.03, lerp(b, EDGE(X), .8) if X < F(34) and X > F(16) else b+.03) if X < NOSE-1.2 else b


def casing(h, X):
    """Half-breadth of her casing's side, before its shoulder is rounded."""
    if X < F(14.5): return flare(h, X)
    m, d = MEET(X), DECK(X); t = min(1, max(0, (h-m)/max(.02, d-m))); a = foot(X); b = lerp(a, EDGE(X), t)
    if X < F(23): q = (X-F(14.5))/(F(23)-F(14.5)); q = q*q*(3-2*q); b = lerp(flare(h, X), b, q)
    return b


def shoulder(X): return min(1.35, .42*EDGE(X), .8*max(.02, DECK(X)-MEET(X)))


def blunt(h, X):
    """Her stem is a rounded bar, not an edge: how much of her breadth stands this near it."""
    d = X-STEM(max(6.1, min(27.85, h))); r = .3+.75*max(0, min(1, (h-14)/11))
    return 1.0 if d >= r else math.sqrt(max(0, 1-(1-max(0, d)/r)**2))


def side(h, X):
    """Half-breadth of all of her, feet: her casing over the line they meet at, her hull under it."""
    if X < 16: return whole(h, X)*blunt(h, X)
    return whole(h, X)


def whole(h, X):
    if X >= NOSE or h < MEET(X): return hull(h, X)
    d = DECK(X)
    if h > d: return 0.0
    r = shoulder(X); b = casing(h, X)
    if h > d-r: u = (h-d+r)/r; b = min(b, casing(d-r, X)-(casing(d-r, X)-EDGE(X)+r)*(1-math.sqrt(max(0, 1-u*u))))
    return b


class Lines:
    """What the kit asks of a ship's lines, in metres."""
    def half(s, z, v): return max(0.0, side((v-BASE)/FT, XZ(z)))*FT
    def deck(s, x, z): return y(DECK(XZ(z)))
    def edge(s, z): return EDGE(XZ(z))*FT
    def keel(s, z): return y(KEEL(XZ(z)))
    def f(s, z): return fr(XZ(z))


L = Lines()
