"""Yukikaze's lines. No body plan of the Kagerō class is to be had here, so her sections are filled
out for the game between the class's published figures -- 118.5 m over all, 10.8 m of beam, 6.46 m
of depth, 3.76 m of draught at 2,490 tonnes on trials -- and what photographs show: Shiranui in dry
dock in September 1942, her side plumb over a long easy bilge; Yukikaze's own bows at her berth in
1947, a stem that hooks forward at its head, a hollow flare, a forecastle deck that falls to the
break abaft her bridge.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 3.76 m
under her waterline."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 3.76, 59.25, 35.5
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.3, 1.55), (3.9, .8), (5.0, .28), (6.6, .06), (8.6, 0), (87, 0), (92, .2), (97, .72), (102, 1.42), (107, 2.18), (111.5, 2.84), (114.8, 3.28), (116.2, 3.45)]
DECK = [(0, 10.62), (4, 10.28), (9, 9.88), (15, 9.47), (21, 9.17), (27, 8.98), (35.5, 8.82), (118.5, 8.7)]
MAIN = [(0, 6.9), (30, 6.52), (45, 6.46), (90, 6.42), (118.5, 6.5)]
WL = table([(2.6, 0), (4, .27), (7, .8), (11, 1.42), (16, 2.18), (22, 3.05), (29, 3.98), (36, 4.7), (43, 5.13), (51, 5.36), (60, 5.4), (69, 5.36), (77, 5.18), (85, 4.82), (92, 4.36), (99, 3.74), (105, 3.06), (110, 2.32), (113.5, 1.62), (116, .9), (117.2, .3)])
SIDE = table([(30, 4.62), (36, 5.02), (43, 5.28), (51, 5.4), (60, 5.42), (69, 5.4), (77, 5.28), (85, 5.05), (92, 4.72), (99, 4.26), (105, 3.72), (110, 3.08), (114, 2.32), (117, 1.42), (118.5, .6)])   # at her main deck
FORE = table([(0, .12), (.6, .66), (1.6, 1.16), (3.4, 1.72), (6.5, 2.4), (11, 3.12), (16, 3.72), (22, 4.27), (29, 4.77), (36, 5.12), (43, 5.3), (118, 5.4)])                                  # at her forecastle deck
SOFT = table([(0, 0), (10, 0), (18, .05), (27, .22), (36, .48), (45, .72), (54, .84), (66, .84), (76, .7), (86, .42), (96, .2), (106, .1), (118, .1)])
VEE = table([(0, .7), (8, .66), (20, .6), (40, .58), (60, .6), (80, .6), (95, .52), (107, .42), (118, .4)])
HOLLOW = table([(0, 2.0), (6, 1.95), (14, 1.75), (24, 1.45), (35.5, 1.15), (118, 1.0)])
FR = [5, 7.5, 10.5, 14, 18, 22.5, 27, 31, 35.5, 41, 47, 54, 61, 68, 75, 82, 88, 94, 100, 105, 109.5, 113, 115.4]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .025, .06, .11, .18, .27, .38, .5, .63, .77, .89, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**4.6)**.5; out.append((k+(T0-k)*u, max(.1, w*b)))
    if f <= BRK:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.6+v*.4)))
    else:
        t = SIDE(f)
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*(1-(1-v)**1.6)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.02,
           stem=S_([(1.55, 3.3), (2.6, 2.92), (3.76, 2.6), (5.2, 2.24), (6.7, 1.84), (8.1, 1.32), (9.3, .72), (10.1, .28), (10.62, 0)]),
           stern=S_([(3.45, 116.2), (3.76, 117.2), (4.4, 117.95), (5.2, 118.35), (6.5, 118.5), (8.7, 118.5)]),
           plan=[(0, 0), (.03, .1), (.1, .2), (.25, .33), (.5, .47), (.9, .63), (1.4, .78), (2.1, .94), (3.0, 1.1), (4.2, 1.26)],
           space=1.0, f0=F0, base=-T0, k0=(1.55/FT, 3.45/FT), bar=.12)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.5, 22, 24.5, 27, 29.5, 31.5, 33.5, 35.5, 37.5, 40, 43, 46, 49.5, 53, 57, 61, 65, 69, 73, 77, 80.5, 84, 87, 90, 92.5, 95, 97.5, 100, 102.5, 104.8, 107, 109, 110.8, 112.4]
STERN = [5.0, 4.3, 3.7, 3.15, 2.65, 2.2, 1.8, 1.45, 1.13, .85, .61, .41, .25, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-58, 57, .5)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.3), 116.2))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A)*.5; print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/10.8/T0), 'Cp %.3f' % (v/max(A)/115))
