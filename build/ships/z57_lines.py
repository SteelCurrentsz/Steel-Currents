"""The Z-57's lines: the Type 1944, 126 m over all and 12.4 m broad, floated at 4 m: a clipper bow with a deep flare, a
forecastle whose deck runs down in one slope into her main deck abreast her fore funnel, one long centre skeg between her
twin screws, two rudders, a raked transom. After the design as published. Metres: a frame is a metre, frame 0 at the
head of her stem; heights are over her keel."""
from hullform import Form, fair, FT
from kitship import table

T0, F0 = 4.0, 63.0
DR, BOW = T0, F0
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.6, 1.6), (6.4, .8), (7.6, .28), (9.4, .05), (11, 0), (100, 0), (106, .1), (111, .75), (114.5, 1.55), (118, 1.85), (121.6, 2.2)]
DECK = [(0, 10.55), (6, 9.85), (14, 9.25), (24, 8.75), (36, 8.42), (47, 8.3), (54.0, 8.28), (55.6, 8.18), (57.5, 7.75), (59.5, 7.1), (61.2, 6.75), (63, 6.68), (90, 6.6), (126, 6.75)]
WL = table([(5.0, 0), (7, .42), (10, 1.0), (15, 1.95), (21, 2.95), (28, 3.95), (36, 4.88), (45, 5.65), (55, 6.08), (66, 6.2), (78, 6.12), (90, 5.72), (100, 5.12), (110, 4.35), (118, 3.68), (124, 3.2)])
TOP = table([(0, .1), (1.2, .7), (3, 1.5), (6, 2.55), (10, 3.55), (15, 4.4), (21, 5.05), (29, 5.6), (38, 5.95), (48, 6.12), (58, 6.18), (70, 6.2), (82, 6.12), (94, 5.8), (104, 5.3), (114, 4.62), (121, 4.05), (126, 3.6)])
SOFT = table([(0, 0), (10, .02), (18, .16), (28, .42), (38, .66), (48, .82), (62, .9), (76, .86), (90, .74), (102, .62), (114, .55), (126, .5)])
VEE = table([(0, .75), (12, .68), (26, .56), (42, .5), (62, .5), (90, .5), (108, .46), (126, .42)])
HOLLOW = table([(0, 1.7), (10, 1.9), (22, 1.7), (36, 1.25), (50, 1.0), (126, 1.0)])
FR = [7.4, 10, 13.5, 17.5, 22, 27, 32, 38, 44, 50, 54.5, 57, 59.5, 62, 67, 74, 81, 88, 94.5, 100.5, 106, 111, 115.5, 119.5, 121.8]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); t = TOP(f); out = []
    for u in (0, .025, .06, .11, .18, .27, .38, .5, .63, .77, .89, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**4.6)**.5; out.append((k+(T0-k)*u, max(.09, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.6+v*.4)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
         stem=S_([(1.6, 5.6), (2.6, 5.15), (4.0, 4.5), (5.6, 3.55), (7.4, 2.25), (9.2, .95), (10.55, 0)]),
         stern=S_([(2.2, 121.6), (3.0, 122.5), (4.0, 123.5), (5.4, 124.85), (6.75, 126.0)]),
         plan=[(0, 0), (.03, 2.5), (.1, 2.95), (.25, 3.15), (.5, 3.3), (.9, 3.45), (1.4, 3.6), (2.1, 3.75), (3.0, 3.95), (4.2, 4.25)],
         space=1.0, f0=F0, base=-T0, k0=(1.6/FT, 2.2/FT), bar=.12)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.5, 22, 24.5, 27, 30, 33, 36, 39, 42, 45, 48, 51, 53.2, 54.6, 55.6, 56.5, 57.5, 58.5, 59.5, 60.4, 61.2, 62.2, 64, 67, 71, 75, 79, 83, 86.5, 90, 93, 96, 99, 102, 104.5, 107, 109.5, 112, 114.5, 116.5, 118]
STERN = [5.6, 4.6, 3.8, 3.1, 2.4, 1.8, 1.3, .9, .6, .36, .2, .1, .05, .02, 0]
if __name__ == '__main__':
    import numpy as np
    A = [2*np.trapezoid([L.half(z, y) if y >= (L.k(min(max(L.f(z), 5.7), 121.5))*FT-T0) else 0 for y in np.linspace(-T0, 0, 40)], np.linspace(-T0, 0, 40)) for z in np.arange(-60, 58, .5)]
    print('tonnes', round(sum(A)*.5*1.025), 'beam', 2*L.half(-3, 0), 'deck', L.sheer(0), L.sheer(20))
