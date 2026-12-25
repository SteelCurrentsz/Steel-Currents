"""Nagato's lines as she was after her rebuilding of 1934-36. No body plan of her is to be had
here, so her sections are filled out for the game between her published figures -- 224.94 m over
all, 34.6 m over her bulges, 9.5 m of draught at 43,580 tonnes -- and the outlines the US Navy
drew of her on its recognition plate (ONI 41-42, October 1942) and photographed in 1945 and 1946:
a stem that rakes, bulges that stand out under a broad ledge from abreast her turrets to her
mainmast, a long low quarterdeck drawn in to a small round stern.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.5 m
under her waterline. Her forecastle's side is plated flush to frame 46; abaft that her shell stops
at the ledge and her casemates stand inboard of it, and from frame 134 it is her quarterdeck."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.5, 112.47, 46
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.9, 6.6), (4.6, 4.4), (6.0, 2.5), (8.2, 1.1), (11, .3), (15, 0), (182, 0), (189, .35), (196, 1.5), (203, 3.35), (210, 5.6), (215, 7.3), (218.5, 8.5), (220, 9.05)]
DECK = [(0, 17.95), (10, 17.45), (24, 16.95), (46, 16.45), (62, 16.0), (72, 15.9), (225, 15.9)]
MAIN = [(0, 12.95), (46, 12.85), (60, 12.8), (128, 12.8), (138, 13.15), (150, 13.4), (200, 13.6), (225, 13.9)]
WL = table([(3.2, 0), (5, .4), (9, 1.35), (15, 2.9), (22, 4.75), (30, 6.9), (38, 9.1), (46, 11.15), (54, 13.35), (62, 15.2), (70, 16.35), (80, 17.05), (90, 17.3), (128, 17.3), (138, 16.8), (148, 15.7), (158, 14.2), (168, 12.65), (178, 10.8), (188, 8.8), (198, 6.6), (207, 4.4), (214, 2.45), (219, 1.0), (221, .3)])
AFT = table([(46, 11.55), (54, 13.5), (62, 15.25), (70, 16.35), (80, 17.0), (90, 17.25), (128, 17.25), (138, 16.8), (148, 15.75), (158, 14.5), (168, 13.1), (178, 11.6), (188, 9.95), (198, 8.05), (207, 5.95), (214, 3.95), (219, 2.2)])      # at her ledge and her quarterdeck
FORE = table([(0, .1), (1, 1.0), (2.4, 1.85), (6.2, 3.75), (15.6, 6.6), (24.9, 8.9), (35.6, 10.95), (46, 12.0), (54, 13.6), (62, 15.25), (225, 17.25)])   # at her forecastle deck
SOFT = table([(0, 0), (14, .06), (28, .24), (44, .58), (60, .88), (76, .98), (92, 1), (136, 1), (152, .93), (168, .72), (184, .4), (198, .15), (222, 0)])
VEE = table([(0, .62), (24, .66), (50, .62), (85, .6), (150, .6), (185, .72), (210, .7), (222, .55)])
HOLLOW = table([(0, 1.75), (12, 1.7), (28, 1.5), (46, 1.2), (60, 1.0), (225, 1.0)])
FR = [6.0, 8.2, 11, 15.5, 21, 28, 36, 46, 56, 66, 78, 92, 108, 124, 138, 150, 162, 173, 183, 192, 200, 207, 212.5, 216.5]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**7.5)**.41; out.append((k+(T0-k)*u, max(.14, w*b)))
    if f <= 46:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    else:
        t = AFT(f)
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*(1-(1-v)**1.8)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(6.6, 3.9), (8, 3.55), (9.5, 3.2), (11, 2.72), (12.6, 2.12), (14, 1.55), (15.4, .95), (16.8, .4), (17.95, 0)]),
           stern=S_([(9.05, 220.0), (9.5, 221.4), (10.4, 222.9), (11.6, 224.2), (12.8, 224.8), (13.9, 224.94), (15.9, 224.94)]),
           plan=[(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(6.6/FT, 9.05/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 43, 46, 49.5, 53, 57, 61, 66, 71, 77, 83, 90, 97, 104, 111, 118, 125, 131, 137, 143, 149, 155, 161, 167, 172, 177, 182, 186, 189, 192, 195, 198, 201, 204, 207, 210, 212.5, 214.6, 216.5]
STERN = [7.4, 6.5, 5.7, 4.9, 4.2, 3.55, 2.95, 2.4, 1.9, 1.45, 1.08, .78, .52, .33, .18, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-111, 110, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.9), 220))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/34.6/T0), 'Cp %.3f' % (v/max(A)/221))
    print([round(L.half(z, 3.3), 2) for z in (70, 64, 50, 30, 0, -22, -40, -60, -80, -95, -105, -110)], [round(L.edge(z), 2) for z in (112, 108, 100, 90, 78, 67)])
