"""The Z1's lines: the Type 1934 destroyer as her navy published her, 119 m over all and 11.3 m broad, 6.4 m deep to her
main deck, floated at 4.23 m. Her straight raked stem, her forecastle carried back past her bridge, her flat run aft to
twin screws and the raked transom are drawn after photographs of her class; no body plan is to be had here. Metres: a
frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 4.23, 59.5, 44.6
DR, BOW = T0, F0
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(2.4, 1.0), (2.9, .4), (3.7, .1), (5, 0), (92, 0), (97, .22), (102, .8), (107, 1.45), (111, 1.9), (115.4, 2.3), (116.2, 2.4)]
DECK = [(0, 9.75), (5, 9.45), (12, 9.15), (22, 8.95), (44.6, 8.8), (119, 8.7)]
MAIN = [(0, 6.7), (40, 6.4), (90, 6.35), (119, 6.45)]
WL = table([(1.6, 0), (4, .55), (8, 1.25), (14, 2.2), (20, 3.05), (27, 3.9), (35, 4.72), (44, 5.33), (54, 5.62), (66, 5.63), (76, 5.5), (86, 5.13), (95, 4.6), (103, 4.02), (110, 3.42), (115, 2.95), (118, 2.75)])
SIDE = table([(40, 5.4), (46, 5.58), (54, 5.65), (66, 5.65), (78, 5.54), (88, 5.24), (98, 4.75), (108, 4.12), (115, 3.6), (119, 3.3)])
FORE = table([(0, .1), (1, .5), (3, 1.1), (6, 1.9), (10, 2.72), (15, 3.5), (21, 4.25), (28, 4.95), (36, 5.4), (44.6, 5.62), (119, 5.65)])
SOFT = table([(0, 0), (8, .05), (16, .2), (26, .45), (36, .68), (46, .82), (60, .88), (72, .84), (84, .7), (96, .55), (108, .5), (119, .5)])
VEE = table([(0, .72), (10, .66), (24, .56), (40, .5), (60, .5), (85, .5), (100, .45), (119, .42)])
HOLLOW = table([(0, 1.7), (8, 1.6), (20, 1.35), (34, 1.1), (44.6, 1.0), (119, 1.0)])
FR = [4.5, 7, 10, 14, 18.5, 23, 28, 33, 38.5, 44.6, 51, 58, 66, 74, 81, 87.5, 93.5, 99, 104, 108.5, 112.5, 115.2]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .025, .06, .11, .18, .27, .38, .5, .63, .77, .89, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**4.6)**.5; out.append((k+(T0-k)*u, max(.09, w*b)))
    if f <= BRK:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.55+v*.45)))
    else:
        t = SIDE(f)
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*(1-(1-v)**1.5)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.02,
           stem=S_([(1.0, 2.4), (2.0, 2.05), (4.23, 1.55), (6.0, 1.1), (8.0, .5), (9.75, 0)]),
           stern=S_([(2.4, 116.2), (3.2, 116.75), (4.23, 117.4), (5.4, 118.2), (6.45, 119.0), (8.7, 119.0)]),
           plan=[(0, 0), (.03, 2.35), (.1, 2.7), (.25, 2.9), (.5, 3.05), (.9, 3.2), (1.4, 3.35), (2.1, 3.5), (3.0, 3.7), (4.2, 4.0)],
           space=1.0, f0=F0, base=-T0, k0=(1.0/FT, 2.4/FT), bar=.12)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.5, 22, 24.5, 27, 30, 33, 36, 39, 42, 44.6, 47, 50, 53, 57, 61, 65, 69, 73, 77, 80.5, 84, 87, 90, 92.5, 95, 97.5, 100, 102.5, 104.8, 107, 109, 110.8, 112.4]
STERN = [4.6, 3.9, 3.2, 2.5, 1.9, 1.4, 1.0, .65, .38, .2, .1, .05, .02, 0]
if __name__ == '__main__':
    import numpy as np
    A = [2*np.trapezoid([L.half(z, y) if y >= (L.k(min(max(L.f(z), 2.5), 116))*FT-T0) else 0 for y in np.linspace(-T0, 0, 40)], np.linspace(-T0, 0, 40)) for z in np.arange(-57, 57.5, .5)]
    print('tonnes', round(sum(A)*.5*1.025), 'beam', 2*L.half(-3, 0), 'tip', L.half(-59.3, 2))
