"""Fusō's lines as she was after her two rebuildings of 1930-35. No body plan of her is to be had
here, so her sections are filled out for the game between her published figures -- 212.75 m over
all, 33.1 m over her bulges, 9.69 m of draught at 39,782 tonnes -- and the outlines the US Navy
drew of her class on its recognition plate (ONI 41-42) and its intelligence drawing of 1938: a
long forecastle deck, a stem that rakes out over the water, a bulge the length of her turrets and
a quarterdeck that runs out to a small round stern. Her run aft and her counter are drawn over a picture of
her as she was in 1944: a keel that rises gently to a deep, nearly upright stern. (The other ships that
borrow her lines keep fuso_lines.py.)

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.69 m
under her waterline. Her side is plated flush to frame 34; abaft that her shell stops at the ledge
and her casemates stand inboard of it, and from about frame 154 it is her quarterdeck."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.69, 106.375, 34
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(4.4, 7.2), (5.0, 5.2), (6.2, 3.2), (8.4, 1.5), (11.4, .45), (15.6, 0), (171, 0), (178, .4), (184, 1.6), (189, 3.0), (193.5, 4.05), (197.6, 4.85), (202.8, 5.65), (207, 6.25), (209.4, 6.75)]
DECK = [(0, 18.35), (9, 17.8), (22, 17.2), (34, 16.8), (52, 16.4), (70, 16.3), (213, 16.3)]
MAIN = [(0, 12.9), (34, 12.8), (48, 12.65), (128, 12.65), (140, 12.85), (152, 13.09), (190, 13.09), (213, 13.25)]
WL = table([(3.4, 0), (5, .35), (9, 1.3), (15, 2.85), (22, 4.75), (30, 6.95), (38, 9.35), (46, 11.75), (54, 13.85), (62, 15.35), (70, 16.15), (80, 16.5), (120, 16.55), (130, 16.2), (140, 15.2), (150, 13.7), (160, 11.95), (170, 10.0), (180, 7.95), (188, 6.3), (196, 4.75), (202, 3.4), (206.5, 2.3), (209, .3)])
AFT = table([(34, 9.55), (42, 11.4), (50, 13.1), (58, 14.6), (66, 15.65), (76, 16.25), (86, 16.45), (120, 16.5), (130, 16.2), (140, 15.3), (150, 14.0), (160, 12.55), (170, 10.95), (180, 9.2), (188, 7.6), (196, 5.75), (202, 4.35), (207, 3.0)])      # at her ledge and her quarterdeck
FORE = table([(0, .1), (1, .95), (2.4, 1.8), (6.0, 3.5), (14, 5.95), (24, 8.3), (34, 10.05), (42, 11.5), (50, 13.1), (58, 14.6), (213, 16.4)])   # at her forecastle deck
SOFT = table([(0, 0), (14, .06), (28, .26), (42, .6), (56, .9), (70, .99), (84, 1), (126, 1), (142, .93), (158, .72), (174, .4), (188, .15), (210, 0)])
VEE = table([(0, .62), (24, .66), (46, .62), (78, .6), (140, .6), (174, .72), (198, .7), (210, .55)])
HOLLOW = table([(0, 1.8), (12, 1.75), (24, 1.55), (34, 1.3), (48, 1.05), (213, 1.0)])
FR = [6.2, 8.4, 11.4, 15.6, 20, 26, 34, 42, 51, 61, 72, 85, 100, 115, 128, 140, 151, 162, 172, 180, 188, 195, 201, 205.4]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**7.5)**.41; out.append((k+(T0-k)*u, max(.14, w*b)))
    if f <= 34:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    else:
        t = AFT(f)
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*(1-(1-v)**1.8)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(7.2, 4.4), (8.4, 3.85), (9.69, 3.4), (11.2, 2.85), (12.8, 2.2), (14.3, 1.6), (15.8, .95), (17.2, .4), (18.35, 0)]),
           stern=S_([(6.75, 209.4), (7.3, 210.6), (8.2, 211.6), (9.2, 212.15), (9.69, 212.3), (11.4, 212.6), (13.25, 212.75), (16.3, 212.75)]),
           plan=[(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(7.2/FT, 6.75/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 31, 34, 37, 40, 43.5, 47, 51, 55, 60, 65, 71, 77, 84, 91, 98, 105, 112, 119, 125, 131, 137, 143, 149, 155, 160, 165, 169, 173, 177, 180, 183, 186, 189, 192, 195, 198, 201, 203.4, 205.4]
STERN = [6.8, 5.9, 5.1, 4.4, 3.75, 3.15, 2.6, 2.1, 1.65, 1.25, .92, .65, .43, .26, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-105, 103, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 4.4), 209.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/33.1/T0), 'Cp %.3f' % (v/max(A)/209))
