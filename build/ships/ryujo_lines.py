"""The Ryujo's lines. No body plan of her is to be had here, so her sections are filled out for the game
between her published figures after her refits -- 179.9 m over all, 20.78 m in the beam, 7.08 m of draught
-- and the outline of the United States Navy's recognition drawing of 1935 and of the photographs taken
of her: from ahead and astern at Yokosuka in June 1933, on her trials in September 1934, and at anchor
in 1936 with the deck added to her forecastle: a cruiser's hull, a stem that hooks forward at its head
over hollow bows, bulges amidships, a low rounded stern, two screws.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 7.08 m under her
waterline. Forward of frame 31 she is plated up to her forecastle; abaft it her side stops at her main deck."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 7.08, 89.95, 31.0
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.6, 2.6), (6.8, 1.55), (8.6, .7), (11, .2), (14, 0), (138, 0), (146, .25), (153, 1.0), (160, 2.35), (166, 3.8), (171, 5.05), (175, 6.1), (177.2, 6.75)]
FCS = [(0, 8.0), (4, 7.62), (9, 7.24), (15, 6.92), (21, 6.66), (31, 6.4), (180, 6.4)]              # her forecastle deck, over the water
MN = [(0, 5.6), (12, 4.9), (22, 4.3), (31, 3.95), (45, 3.75), (120, 3.7), (130, 3.52), (150, 2.92), (162, 2.76), (180, 2.86)]     # and her main deck
DECK = [(f, h+T0) for f, h in FCS]; MAIN = [(f, h+T0) for f, h in MN]
WL = table([(2.7, 0), (4.5, .24), (8, .82), (13, 1.85), (20, 3.4), (28, 5.15), (37, 6.95), (46, 8.4), (55, 9.45), (64, 10.08), (74, 10.36), (86, 10.39), (102, 10.39), (112, 10.2), (122, 9.7), (132, 8.95), (142, 8.0), (152, 6.8), (161, 5.4), (168, 4.05), (173, 2.8), (176.6, 1.6), (178.6, .5)])
FORE = table([(0, .16), (.8, .95), (2, 1.62), (4.5, 2.62), (8, 3.8), (12, 4.95), (16, 5.95), (20, 6.8), (25, 7.7), (31, 8.55), (45, 9.7), (180, 10.3)])       # at her forecastle deck
SIDE = table([(0, .1), (8, 2.6), (16, 4.75), (24, 6.75), (31, 8.12), (40, 9.35), (50, 10.0), (62, 10.28), (76, 10.35), (120, 10.33), (134, 10.25), (146, 10.0), (156, 9.2), (164, 8.0), (170, 6.6), (174.5, 5.1), (177.5, 3.6), (180, 2.0)])     # at her main deck
SOFT = table([(0, 0), (12, .02), (22, .1), (34, .28), (46, .52), (58, .74), (70, .87), (106, .87), (118, .68), (130, .38), (142, .16), (154, .08), (168, .02), (180, 0)])
VEE = table([(0, .85), (20, .9), (44, .88), (70, .8), (110, .8), (140, 1.0), (160, 1.05), (180, .7)])
HOLLOW = table([(0, 1.9), (10, 1.85), (20, 1.5), (31, 1.08), (46, 1.0), (180, 1.0)])
FR = [7.6, 9.6, 12.5, 16, 20, 25, 31, 37, 43, 50, 58, 67, 77, 87, 97, 107, 116, 125, 133, 141, 148, 155, 161, 167, 171.5, 175]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**5.6)**.46; out.append((k+(T0-k)*u, max(.12, w*b)))
    t = SIDE(f); a = min(1, max(0, (f-26)/20))
    if f <= BRK:
        g = FORE(f); y1 = (md-T0)/(d-T0); q = lambda v: w+(g-w)*(v**r*.62+v*.38)
        for v in (.12, .28, .46): out.append((T0+(d-T0)*v, q(v)))
        for v in (.64, .82, 1.0): out.append((T0+(d-T0)*v, q(v)))
    else:
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*lerp_(v**1.3, 1-(1-v)**1.5, a)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


def lerp_(a, b, t): return a+(b-a)*t
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(2.6, 5.6), (3.8, 4.5), (5.2, 3.55), (7.08, 2.7), (8.7, 2.3), (10.3, 1.95), (11.8, 1.5), (13.1, .92), (14.2, .32), (15.08, 0)]),
           stern=S_([(6.75, 177.2), (7.08, 178.6), (7.7, 179.35), (8.5, 179.75), (9.94, 179.9), (15.0, 179.9)]),
           plan=[(0, 0), (.04, .13), (.12, .24), (.3, .39), (.6, .56), (1.1, .74), (1.8, .9), (2.6, 1.05), (3.6, 1.2), (4.8, 1.34)],
           space=1.0, f0=F0, base=-T0, k0=(2.6/FT, 6.75/FT), bar=.16)
STATIONS = [.0, .3, .7, 1.2, 1.8, 2.6, 3.6, 4.8, 6.2, 7.8, 9.6, 11.6, 14, 16.6, 19.4, 22.4, 25.4, 28.4, 31, 34, 37.5, 41, 45, 49, 53, 57.5, 62, 67, 72, 77, 82, 87, 92, 97, 102, 107, 112, 117, 122, 127, 132, 137, 142, 146.5, 151, 155, 159, 162.5, 166, 169, 171.6, 173.6]
STERN = [5.6, 4.7, 3.9, 3.2, 2.6, 2.05, 1.6, 1.2, .88, .62, .42, .26, .14, .06, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-88, 87, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 5.6), 177.2))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/20.78/T0), 'Cp %.3f' % (v/max(A)/175.4))
    print([(z, round(L.half(z, 6.4), 2), round(L.half(z, L.main_y(z)), 2), round(L.half(z, 2), 2), round(L.half(z, 0), 2)) for z in (88, 82, 74, 65, 60, 57, 45, 20, -20, -50, -61, -73, -82, -87, -89)])
