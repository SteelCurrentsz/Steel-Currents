"""Kongō's lines as she was after her second rebuilding of 1935-37. No body plan of her is to be had
here, so her sections are filled out for the game between her published figures -- 222.05 m over all,
31.0 m over her bulges, 9.7 m of draught at 36,600 tonnes -- and what photographs and small drawings
of her show: the clipper stem Thurston gave her, fine ends, a long forecastle deck that stops short of
the aeroplane deck, a ledge along her side at the level of her casemates, bulges the length of her
machinery, and the stern that was drawn out eight metres.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.7 m under
her waterline. Her side is plated flush to frame 29; abaft that her shell stops at the ledge and her
casemates stand inboard of it, and from about frame 149 it is her quarterdeck."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.7, 111.025, 29
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.4, 6.6), (6.0, 4.6), (7.4, 2.6), (9.8, 1.1), (13, .3), (17, 0), (180, 0), (187, .35), (194, 1.6), (201, 3.6), (208, 6.0), (213, 7.7), (216, 8.7), (217.4, 9.25)]
DECK = [(0, 18.6), (9, 17.9), (20, 17.35), (32, 17.0), (50, 16.8), (150, 16.75), (223, 16.75)]
MAIN = [(0, 13.7), (29, 13.65), (120, 13.6), (145, 13.8), (170, 14.1), (223, 14.5)]
WL = table([(4.4, 0), (6, .35), (10, 1.2), (16, 2.6), (24, 4.55), (32, 6.55), (40, 8.55), (50, 10.9), (60, 12.85), (70, 14.2), (80, 15.05), (92, 15.42), (130, 15.45), (140, 15.1), (150, 14.1), (160, 12.7), (170, 11.0), (180, 9.1), (190, 7.05), (200, 4.9), (208, 3.05), (214, 1.5), (218, .35)])
AFT = table([(29, 8.6), (36, 9.75), (44, 10.9), (52, 11.95), (60, 12.8), (70, 13.55), (80, 13.95), (92, 14.05), (130, 14.05), (140, 13.85), (150, 13.3), (160, 12.45), (170, 11.3), (180, 9.85), (190, 8.15), (200, 6.2), (208, 4.4), (213, 2.95), (216, 1.9)])      # at her ledge and her quarterdeck
FORE = table([(0, .12), (1, .85), (2.6, 1.7), (6.4, 3.2), (13, 5.15), (21, 7.05), (29, 8.6), (44, 10.9), (223, 14.0)])                    # at her forecastle deck
SOFT = table([(0, 0), (14, .05), (30, .22), (46, .52), (62, .82), (76, .95), (90, 1), (132, 1), (148, .92), (164, .7), (180, .38), (194, .14), (218, 0)])
VEE = table([(0, .62), (24, .68), (48, .64), (82, .6), (146, .6), (182, .74), (206, .72), (218, .55)])
HOLLOW = table([(0, 1.9), (12, 1.85), (24, 1.6), (34, 1.3), (48, 1.05), (223, 1.0)])
LEDGE = (T0+2.05, T0+2.3)                                                         # her bulge's top: its outer and its inner edge
FR = [7.4, 9.8, 13, 17, 22, 29, 37, 46, 56, 67, 79, 92, 107, 122, 136, 148, 159, 169, 178, 187, 195, 202, 208, 212.6]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**7.0)**.42; out.append((k+(T0-k)*u, max(.14, w*b)))
    if f <= BRK:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    else:                                                                       # her bulge stands full to a narrow ledge 2.2 m over the water; over that her side goes straight up
        t = AFT(f)
        q = lambda h: w+(t-w)*(1-(1-(h-T0)/(md-T0))**1.8) if t >= w else w*(1-.013*((h-T0)/2.05)**2) if h < LEDGE[1] else t
        for h in (T0+.7, T0+1.4, LEDGE[0], LEDGE[1], T0+3.1, md): out.append((h, q(h)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(6.6, 5.4), (8.0, 4.9), (9.7, 4.4), (11.2, 3.75), (12.8, 2.95), (14.4, 2.1), (16.0, 1.2), (17.4, .5), (18.6, 0)]),
           stern=S_([(9.25, 217.4), (9.7, 218.4), (10.6, 219.9), (11.8, 221.1), (13.0, 221.8), (14.5, 222.05), (16.75, 222.05)]),
           plan=[(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(6.6/FT, 9.25/FT), bar=.2, knots=[(.7, [(0, LEDGE[0]/FT), (223, LEDGE[0]/FT)]), (.73, [(0, LEDGE[1]/FT), (223, LEDGE[1]/FT)])])
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24, 26.5, 29, 32, 36, 40, 44, 48.5, 53, 58, 63, 69, 75, 82, 89, 96, 104, 112, 120, 127, 133, 139, 145, 150, 155, 160, 165, 170, 174, 178, 182, 186, 189.5, 193, 196.5, 200, 203, 206, 208.5, 211, 213]
STERN = [7.6, 6.7, 5.9, 5.1, 4.4, 3.7, 3.1, 2.5, 2.0, 1.55, 1.15, .82, .56, .35, .19, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-107, 105, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 5.4), 217.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/31.0/T0), 'Cp %.3f' % (v/max(A)/214))
