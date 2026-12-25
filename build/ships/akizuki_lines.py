"""Akizuki's lines. No body plan of her class is to be had here, so her sections are filled out for the
game between the class's published figures -- 134.2 m over all, 11.6 m of beam, 7.05 m of depth,
4.15 m of draught at 3,470 tonnes on trials -- and what photographs show: Harutsuki square off her
side in 1945 and again in 1947, Hanazuki off her bow in 1947; a clipper's stem with an easy flare,
a forecastle deck that falls to the break abaft her bridge.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 4.15 m
under her waterline."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 4.15, 67.1, 47.4
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.7, 1.7), (4.4, .85), (5.6, .3), (7.4, .06), (9.6, 0), (99, 0), (105, .22), (110.5, .78), (116, 1.55), (121.5, 2.38), (126.4, 3.1), (130, 3.62), (131.6, 3.84)]
DECK = [(0, 11.85), (4.5, 11.42), (10, 10.95), (17, 10.45), (24, 10.05), (31, 9.72), (40, 9.4), (47.4, 9.24), (134.2, 9.1)]
MAIN = [(0, 7.6), (34, 7.2), (51, 7.1), (102, 7.05), (134.2, 7.15)]
WL = table([(2.9, 0), (4.5, .3), (8, .88), (12.5, 1.56), (18, 2.38), (25, 3.32), (33, 4.32), (41, 5.08), (49, 5.53), (58, 5.76), (68, 5.8), (78, 5.76), (87, 5.58), (96, 5.22), (104, 4.74), (112, 4.08), (119, 3.34), (124.6, 2.54), (128.6, 1.78), (131.4, 1.0), (132.7, .34)])
SIDE = table([(34, 4.95), (41, 5.4), (49, 5.68), (58, 5.8), (68, 5.82), (78, 5.8), (87, 5.68), (96, 5.45), (104, 5.1), (112, 4.62), (119, 4.04), (124.6, 3.36), (129, 2.54), (132.5, 1.56), (134.2, .66)])
FORE = table([(0, .13), (.7, .72), (1.8, 1.25), (3.9, 1.85), (7.4, 2.58), (12.5, 3.36), (18, 4.0), (25, 4.6), (33, 5.12), (41, 5.5), (49, 5.7), (134, 5.8)])
SOFT = table([(0, 0), (11, 0), (20, .06), (31, .24), (41, .56), (51, .82), (61, .93), (75, .93), (86, .8), (97, .5), (109, .21), (120, .1), (134, .1)])
VEE = table([(0, .7), (9, .66), (23, .6), (45, .58), (68, .6), (91, .6), (108, .52), (121, .42), (134, .4)])
HOLLOW = table([(0, 1.9), (7, 1.85), (16, 1.65), (27, 1.4), (47, 1.12), (134, 1.0)])
FR = [5.6, 8.5, 12, 16, 20.5, 25.5, 30.5, 35.5, 41, 47.4, 54, 61, 68, 76, 84, 92, 99.5, 107, 113.5, 119, 124, 128, 130.8]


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
           stem=S_([(1.7, 3.7), (2.8, 3.24), (4.15, 2.88), (5.8, 2.44), (7.5, 1.96), (9.1, 1.4), (10.5, .72), (11.3, .28), (11.85, 0)]),
           stern=S_([(3.84, 131.6), (4.15, 132.7), (4.8, 133.5), (5.7, 134.0), (7.15, 134.2), (9.1, 134.2)]),
           plan=[(0, 0), (.03, .1), (.1, .2), (.25, .34), (.5, .5), (.9, .68), (1.4, .85), (2.1, 1.03), (3.0, 1.2), (4.2, 1.38)],
           space=1.0, f0=F0, base=-T0, k0=(1.7/FT, 3.84/FT), bar=.12)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.5, 22, 24.5, 27, 30, 33, 36, 39, 42, 45, 47.4, 50, 53, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 95.5, 99, 102, 105, 107.7, 110.4, 113, 115.5, 118, 120.4, 122.6, 124.6, 126.4, 128, 129.4]
STERN = [5.0, 4.3, 3.7, 3.15, 2.65, 2.2, 1.8, 1.45, 1.13, .85, .61, .41, .25, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-65.5, 64, .5)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.7), 131.6))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A)*.5; print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/11.6/T0), 'Cp %.3f' % (v/max(A)/132))
