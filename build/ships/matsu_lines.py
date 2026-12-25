"""Matsu's lines. No body plan of her class is to be had here, so her sections are filled out for the
game between the class's published figures -- 100 m over all, 9.35 m of beam, 5.7 m of depth, 3.3 m of
draught at 1,530 tonnes on trials -- and what photographs show: Take square off her side in September
1944, Maki and Momo the same autumn, Sugi in dock: a plain straight stem, a forecastle deck that
runs level and turns up sharply at the bow, a break abaft the bridge, a flat square stern.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 3.3 m
under her waterline."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 3.3, 50.0, 32.3
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.3, 1.2), (4.1, .55), (5.4, .16), (7.2, .02), (9, 0), (71, 0), (75.5, .14), (80, .5), (85, 1.16), (90, 1.98), (94, 2.66), (97, 3.12), (98.8, 3.36)]
DECK = [(0, 8.86), (3, 8.56), (6, 8.24), (9, 7.93), (11.5, 7.68), (14, 7.52), (18, 7.46), (24, 7.45), (32.3, 7.45), (100, 7.45)]
MAIN = [(0, 6.4), (24, 5.75), (36, 5.7), (72, 5.7), (84, 5.76), (100, 5.88)]
WL = table([(1.75, 0), (3, .24), (6, .74), (10, 1.36), (15, 1.98), (21, 2.7), (28, 3.4), (35, 3.96), (42, 4.33), (50, 4.51), (58, 4.54), (66, 4.48), (74, 4.32), (82, 4.05), (88, 3.76), (93, 3.44), (97, 3.12), (100, 2.86)])
SIDE = table([(24, 4.05), (32, 4.42), (40, 4.62), (50, 4.67), (66, 4.67), (76, 4.6), (84, 4.44), (90, 4.2), (95, 3.88), (98.8, 3.56), (100, 3.46)])
FORE = table([(0, .12), (.7, .56), (1.9, .98), (4, 1.52), (8, 2.32), (13, 3.08), (19, 3.72), (26, 4.24), (33, 4.54), (40, 4.66), (100, 4.67)])
SOFT = table([(0, 0), (9, 0), (15, .06), (22, .25), (30, .48), (38, .72), (46, .85), (56, .86), (65, .73), (74, .48), (83, .26), (92, .16), (100, .12)])
VEE = table([(0, .72), (7, .68), (17, .61), (33, .58), (60, .58), (78, .5), (90, .4), (100, .34)])
HOLLOW = table([(0, 1.7), (6, 1.62), (13, 1.45), (22, 1.24), (34, 1.05), (100, 1.0)])
FR = [4.2, 6.4, 9, 12, 15.5, 19.5, 23.5, 28, 32.3, 38, 44, 50, 56, 62, 68, 73.5, 79, 84, 88.5, 92.5, 96, 98.8]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    foot = min(k, T0-.12)
    if k < T0-.35:
        for u in (0, .025, .06, .11, .18, .27, .38, .5, .63, .77, .89, 1.0):
            b = (1-m)*u**e+m*(1-(1-u)**4.4)**.5; out.append((k+(T0-k)*u, max(.1, w*b)))
    else:                                                                                # her counter, all but clear of the water: a flat floor turned up into her side
        for u in (0, .04, .12, .25, .45, .7, 1.0): out.append((k+(T0+.55-k)*u, max(.1, lerp_(.0, L_(f, T0+.55), u**.34))))
    t = FORE(f) if f <= BRK else SIDE(f); top = d if f <= BRK else md; h0 = out[-1][0]; w0 = out[-1][1]
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((h0+(top-h0)*v, w0+(t-w0)*(v**r*.6+v*.4) if f <= BRK else w0+(t-w0)*(1-(1-v)**1.5)))
    if f > BRK: out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


def lerp_(a, b, t): return a+(b-a)*t
def L_(f, h): t = (h-T0)/(table(MAIN)(f)-T0); return WL(f)+(SIDE(f)-WL(f))*(1-(1-t)**1.5)


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.022,
           stem=S_([(1.2, 3.3), (2.0, 2.62), (2.7, 2.14), (3.3, 1.78), (4.2, 1.44), (5.4, 1.04), (6.6, .68), (7.8, .32), (8.86, 0)]),
           stern=S_([(3.36, 99.72), (4.2, 99.8), (5.2, 99.9), (5.88, 100), (7.45, 100)]),
           plan=[(0, 0), (.02, .32), (.05, .55), (.09, .7), (.15, .8), (.25, .88), (.4, .94), (.65, .975), (.95, .992), (1.2, 1.0)],
           space=1.0, f0=F0, base=-T0, k0=(1.2/FT, 3.36/FT), bar=.1)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.3, 21.6, 24, 26.4, 28.6, 30.6, 32.3, 34, 36.5, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 69, 71.6, 74, 76.4, 78.8, 81.2, 83.6, 86, 88.4, 90.6, 92.6, 94.4, 96, 97.3, 98.2]
STERN = [1.45, 1.2, .98, .78, .6, .45, .32, .21, .13, .08, .045, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-49.5, 48, .5)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.3), 98.8))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A)*.5; print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/9.1/T0), 'Cp %.3f' % (v/max(A)/98))
