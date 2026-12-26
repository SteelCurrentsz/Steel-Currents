"""The Akagi's lines. She was laid down as a battlecruiser of the Amagi class and finished as a carrier
on that hull. No body plan of her is to be had here, so her sections are filled out for the game between
her published figures -- 260.67 m over all, 31.32 m in the beam over her blisters, 8.71 m of draught --
and the outline her photographs show (from the air to starboard and from abeam to port, 1939; from ahead,
April 1942): a stem that hollows forward under a round head, a long fine run in, sides upright amidships
over a blister that swells out at her waterline, a low overhanging stern, four screws.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 8.71 m under her
waterline. Her upper deck runs from her stem to frame 251.6; abaft it is her quarterdeck, a deck lower."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 8.71, 130.34, 251.6
M = lambda rows: [(a, b/FT) for a, b in rows]
UPT = [(0, 9.15), (12, 8.8), (22, 8.6), (46, 8.25), (80, 8.1), (262, 8.1)]                    # her upper deck, over the water
KEEL = [(10.5, 3.0), (12, 1.95), (14.5, .92), (17.5, .3), (21, 0), (206, 0), (214, .3), (222, 1.15), (230, 2.6), (238, 4.45), (245, 6.3), (250, 7.55), (253.5, 8.25), (256.4, 8.75)]
DECK = [(f, h+T0) for f, h in UPT]
MAIN = [(0, 5.4+T0), (262, 5.4+T0)]
WL = table([(6.2, 0), (8, .3), (12, 1.05), (20, 2.9), (30, 5.3), (42, 8.1), (54, 10.55), (66, 12.5), (78, 13.95), (90, 14.95), (104, 15.55), (116, 15.66), (150, 15.66), (164, 15.5), (178, 14.95), (192, 13.9), (206, 12.3), (220, 10.1), (232, 7.8), (242, 5.6), (250, 3.6), (256.5, 1.6)])
TOP = table([(0, .12), (1, 1.0), (3, 2.1), (8, 3.85), (16, 5.75), (22, 6.85), (32, 8.4), (44, 10.0), (56, 11.35), (68, 12.35), (82, 13.1), (96, 13.45), (110, 13.55), (160, 13.55), (175, 13.4), (190, 12.95), (205, 12.1), (220, 10.85), (232, 9.55), (242, 8.25), (250, 6.85), (256.5, 5.2)])
SOFT = table([(0, 0), (12, .04), (30, .16), (50, .42), (70, .74), (90, .94), (108, 1), (156, 1), (172, .93), (190, .72), (206, .44), (222, .2), (240, .05), (260, 0)])      # how full a section is
VEE = table([(0, .7), (30, .72), (60, .72), (100, .75), (170, .8), (215, .92), (240, .85), (260, .6)])
HOLLOW = table([(0, 1.7), (14, 1.6), (34, 1.4), (54, 1.1), (72, .7), (88, .42), (104, .34), (164, .34), (184, .45), (204, .7), (222, 1.0), (262, 1.0)])      # under 1: her blister, drawn in over the water to her side
FR = [11.5, 13.5, 16.5, 20.5, 25, 31, 38, 46, 55, 65, 76, 88, 100, 112, 126, 142, 156, 168, 180, 191, 202, 212, 221, 229, 236, 242, 247.5, 252, 255]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**7.0)**.42; out.append((k+(T0-k)*u, max(.14, w*b)))
    for v in (.06, .13, .22, .33, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.8+v*.2)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.01,
           stem=S_([(3.0, 10.5), (4.2, 9.1), (5.7, 7.9), (7.2, 6.95), (8.71, 6.25), (10.2, 5.8), (11.8, 5.2), (13.4, 4.35), (15.0, 3.2), (16.4, 1.75), (17.3, .65), (17.86, 0)]),
           stern=S_([(8.75, 256.4), (9.4, 257.5), (10.4, 258.7), (11.6, 259.6), (12.8, 260.25), (14.1, 260.67), (17.0, 260.67)]),
           plan=[(0, 0), (.05, .14), (.15, .25), (.35, .39), (.7, .55), (1.2, .7), (1.9, .83), (2.8, .92), (3.8, .985), (5.0, 1.03), (6.5, 1.07)],
           space=1.0, f0=F0, base=-T0, k0=(3.0/FT, 8.75/FT), bar=.24)
STATIONS = [.0, .3, .7, 1.2, 1.8, 2.6, 3.6, 4.8, 6.2, 7.8, 9.6, 11.6, 14, 16.6, 19.4, 22.4, 26, 30, 34, 38.5, 43, 48, 53, 58, 63.5, 69, 75, 81, 87, 94, 101, 108, 116, 126, 136, 146, 154, 161, 168, 175, 182, 189, 196, 202, 208, 214, 219.5, 225, 230, 235, 239.5, 243.5, 247, 249.6, 251.6, 253, 254.2, 255]
STERN = [5.0, 4.3, 3.6, 3.0, 2.45, 1.95, 1.52, 1.15, .84, .6, .4, .25, .14, .06, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-126, 124, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 10.5), 256.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/31.32/T0), 'Cp %.3f' % (v/max(A)/250.4))
    print([(z, round(L.half(z, 8), 2), round(L.half(z, 5.4), 2), round(L.half(z, 2), 2), round(L.half(z, .5), 2)) for z in (126, 118, 109, 98, 84, 60, 20, -40, -74, -90, -105, -118, -124, -128)])
