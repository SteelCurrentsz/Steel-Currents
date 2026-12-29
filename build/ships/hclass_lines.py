"""An H-class destroyer's lines, as the Harvester: 98.45 m over all, 10.1 m broad, 6.2 m deep to her upper deck, floated at
3.78 m at her full load. Her straight raked stem, her forecastle carried back past her bridge, her run aft to twin screws and her
rounded stern are drawn after photographs of her class and pictures of older models; no body plan is to be had here. Metres: a
frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 3.78, 49.22, 34.6
DR, BOW = T0, F0
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(2.9, .9), (3.3, .35), (4.0, .08), (5, 0), (81, 0), (84, .32), (88, 1.05), (92, 1.85), (95.4, 2.55), (96.3, 2.75)]
DECK = [(0, 8.95), (5, 8.75), (12, 8.6), (22, 8.48), (34.6, 8.45), (98.45, 8.4)]
MAIN = [(0, 6.4), (34, 6.22), (75, 6.18), (98.45, 6.26)]
WL = table([(1.5, 0), (3.3, .55), (7.2, 1.45), (11, 2.25), (15.2, 2.98), (19, 3.55), (23.2, 4.05), (28, 4.45), (33.2, 4.75), (40, 4.95), (47, 5.03), (56, 5.04), (64, 4.98), (72, 4.8), (78, 4.55), (84, 4.15), (89, 3.68), (93, 3.15), (96, 2.6), (97.6, 2.15)])
SIDE = table([(30, 4.7), (38, 4.84), (46, 4.9), (56, 4.9), (66, 4.86), (74, 4.74), (82, 4.5), (88, 4.15), (92, 3.8), (95, 3.35), (97.4, 2.7), (98.45, 2.2)])
FORE = table([(0, .1), (.8, .6), (2.4, 1.45), (4.6, 2.4), (7.2, 3.2), (11, 3.95), (15.2, 4.42), (20, 4.66), (26, 4.76), (34.6, 4.82), (98.45, 4.85)])
SOFT = table([(0, 0), (7, .0), (14, .05), (22, .14), (30, .26), (38, .38), (50, .45), (60, .4), (70, .3), (80, .2), (90, .25), (98.45, .4)])
VEE = table([(0, .8), (8, .76), (20, .68), (33, .6), (50, .57), (70, .6), (83, .56), (98.45, .46)])
HOLLOW = table([(0, 1.7), (7, 1.6), (17, 1.35), (28, 1.1), (34.6, 1.0), (98.45, 1.0)])
FR = [4.2, 6.2, 8.8, 12, 15.6, 19.4, 23.4, 27.4, 31, 34.6, 40, 46, 53, 60, 66.5, 72, 77, 81.5, 85.5, 89, 92.2, 94.8, 96.2]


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
           stem=S_([(.9, 2.9), (1.8, 2.3), (3.78, 1.45), (5.6, .85), (7.4, .35), (8.95, 0)]),
           stern=S_([(2.75, 96.3), (3.2, 97.0), (3.78, 97.75), (4.8, 98.25), (6.26, 98.45), (8.4, 98.45)]),
           plan=[(0, 0), (.03, 1.5), (.1, 1.95), (.25, 2.35), (.5, 2.75), (.9, 3.15), (1.4, 3.5), (2.1, 3.8), (3.0, 4.05), (4.2, 4.3)],
           space=1.0, f0=F0, base=-T0, k0=(.9/FT, 2.9/FT), bar=.1)
STATIONS = [.0, .2, .5, .9, 1.4, 2.0, 2.7, 3.5, 4.5, 5.7, 7.1, 8.7, 10.5, 12.5, 14.7, 17, 19.5, 22, 24.5, 27, 30, 32.5, 34.6, 37, 40, 43, 46.5, 50, 53.5, 57, 60.5, 64, 67.5, 71, 74, 77, 79.5, 82, 84.2, 86.2, 88.2, 90, 91.6, 93]
STERN = [4.6, 3.9, 3.2, 2.5, 1.9, 1.4, 1.0, .65, .38, .2, .1, .05, .02, 0]
if __name__ == '__main__':
    import numpy as np
    A = [2*np.trapezoid([L.half(z, y) if y >= (L.k(min(max(L.f(z), 3.0), 96.2))*FT-T0) else 0 for y in np.linspace(-T0, 0, 40)], np.linspace(-T0, 0, 40)) for z in np.arange(-47, 47.5, .5)]
    print('tonnes', round(sum(A)*.5*1.025), 'beam', 2*L.half(-3, 0), 'tip', L.half(-49.0, 2))
