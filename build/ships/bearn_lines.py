"""Béarn's lines. She was begun as the fifth Normandie, and her hull is that battleship's. No
body plan of her is to be had here, so her sections are filled out for the game between her
published figures -- 176.4 m of hull, 27.1 m in the beam, 9.3 m of draught at 28,400 tonnes --
and the outlines her photographs show (Le Havre, July 1928; her starboard side in 1935): a
stem that rakes a little and steps back at the water, sides upright amidships, a full rounded
stern tucked in under itself, four screws.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.3 m
under her waterline. Her upper deck runs from her stem to frame 160.5; abaft it is her quarterdeck."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.3, 89.5, 160.5
UPD, QTR = 7.7, 4.6                                                                  # her upper deck amidships and her quarterdeck, over the water
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.2, 6.6), (3.7, 4.6), (4.8, 2.7), (6.6, 1.2), (9, .35), (12, 0), (141, 0), (147, .3), (153, 1.35), (159, 3.0), (165, 5.1), (170, 7.0), (173, 8.35), (174.6, 9.2)]
DECK = [(0, 17.4), (10, 17.25), (30, 17.08), (50, 17.0), (180, 17.0)]
MAIN = [(0, 13.9), (180, 13.9)]
WL = table([(2.2, 0), (4, .42), (8, 1.35), (14, 2.95), (22, 5.35), (32, 8.1), (42, 10.35), (52, 12.05), (62, 13.1), (74, 13.55), (106, 13.55), (120, 13.15), (132, 12.2), (144, 10.6), (154, 8.7), (162, 6.85), (168, 5.15), (172, 3.7), (174.4, 2.6)])
TOP = table([(0, .1), (1, .85), (2.4, 1.65), (6, 3.25), (12, 5.4), (20, 7.75), (30, 9.95), (40, 11.6), (50, 12.7), (60, 13.3), (74, 13.55), (110, 13.55), (124, 13.2), (136, 12.35), (148, 11.05), (156, 9.85), (163, 8.6), (168, 7.45), (172, 6.1), (174.6, 4.6)])
SOFT = table([(0, 0), (10, .04), (24, .2), (40, .52), (56, .84), (72, .98), (88, 1), (106, 1), (118, .92), (132, .68), (146, .36), (160, .12), (175, 0)])      # how full a section is
VEE = table([(0, .7), (20, .78), (40, .8), (70, .75), (120, .8), (150, .92), (170, .8), (176, .6)])
HOLLOW = table([(0, 1.6), (10, 1.5), (25, 1.35), (45, 1.1), (70, 1.0), (180, 1.0)])
FR = [4.8, 6.6, 9, 13, 18, 24, 31, 39, 48, 58, 70, 84, 98, 110, 122, 132, 141, 149, 156, 162, 167, 171, 173.4]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**8.0)**.4; out.append((k+(T0-k)*u, max(.14, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(6.6, 3.2), (7.8, 2.85), (9.0, 2.45), (10.6, 2.0), (11.6, 1.72), (13, 1.25), (14.6, .78), (16, .36), (17.4, 0)]),
           stern=S_([(9.2, 174.6), (10, 175.25), (11, 175.8), (12.4, 176.25), (13.9, 176.4), (17.0, 176.4)]),
           plan=[(0, 0), (.05, .12), (.15, .22), (.35, .35), (.7, .5), (1.2, .65), (1.9, .8), (2.8, .92), (3.8, 1.02), (5.0, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(6.6/FT, 9.2/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 44.5, 49, 54, 59, 64, 70, 76, 82, 88, 94, 100, 106, 112, 118, 123, 128, 133, 138, 143, 147.5, 151.5, 155, 158, 160.5, 162.5, 164.5, 166.4, 168.2, 169.8, 171.2]
STERN = [5.2, 4.5, 3.8, 3.15, 2.6, 2.1, 1.66, 1.28, .96, .7, .48, .31, .18, .09, .03, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-88, 87, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.2), 174.6))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/27.1/T0), 'Cp %.3f' % (v/max(A)/174))
    print([round(L.half(z, 7), 2) for z in (89, 85, 78, 69, 57, 39, 10, -20, -41, -59, -73)], [round(L.half(z, 4.5), 2) for z in (-71, -76, -80, -84, -86)])
