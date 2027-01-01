"""Mutsu's lines as she was before her rebuilding of 1934-36: her sister's hull as they were both
built, without the bulges and the lengthened stern the Nagato fought the war with. No body plan of
her is to be had here, so her sections are filled out for the game between her published figures --
215.8 m over all, 29.0 m in the beam, 9.1 m of draught -- on the Nagato's own stem and frames
(nagato_lines.py), which were the same steel; her sides stand plumb where the bulges would come, and
her quarterdeck is drawn in to a rounded cruiser stern over her two rudders.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.1 m under
her waterline. She is drawn on the Nagato's frames and set back amidships as a whole (mutsu.py), so
z here is the Nagato's."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.1, 112.47, 46
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(3.9, 6.2), (4.6, 4.0), (6.0, 2.2), (8.2, .9), (11, .25), (15, 0), (178, 0), (185, .4), (192, 1.7), (199, 3.8), (204.5, 5.8), (208.5, 7.4), (211, 8.45), (212, 8.9)]
DECK = [(0, 17.55), (10, 17.05), (24, 16.55), (46, 16.05), (62, 15.6), (72, 15.5), (216, 15.5)]
MAIN = [(0, 12.55), (46, 12.45), (60, 12.4), (128, 12.4), (138, 12.75), (150, 13.0), (190, 13.15), (216, 13.4)]
WL = table([(3.2, 0), (5, .4), (9, 1.35), (15, 2.85), (22, 4.6), (30, 6.6), (38, 8.55), (46, 10.3), (54, 11.8), (62, 12.95), (70, 13.75), (80, 14.25), (90, 14.45), (128, 14.45), (138, 14.15), (148, 13.4), (158, 12.2), (168, 10.75), (178, 9.05), (188, 7.0), (196, 5.05), (203, 3.1), (208, 1.6), (211, .7), (213, .25)])
AFT = table([(46, 11.4), (54, 12.75), (62, 13.65), (70, 14.2), (80, 14.45), (90, 14.5), (128, 14.5), (138, 14.3), (148, 13.7), (158, 12.8), (168, 11.65), (178, 10.2), (188, 8.4), (196, 6.65), (203, 4.75), (208, 3.05), (211, 1.75)])      # at her ledge and her quarterdeck
FORE = table([(0, .1), (1, 1.0), (2.4, 1.85), (6.2, 3.75), (15.6, 6.6), (24.9, 8.9), (35.6, 10.95), (46, 12.0), (54, 12.9), (62, 13.7), (216, 14.5)])   # at her forecastle deck
SOFT = table([(0, 0), (14, .06), (28, .22), (44, .52), (60, .82), (76, .95), (92, 1), (132, 1), (148, .92), (164, .7), (178, .4), (192, .15), (214, 0)])
VEE = table([(0, .62), (24, .66), (50, .62), (85, .6), (146, .6), (180, .72), (203, .7), (214, .55)])
HOLLOW = table([(0, 1.75), (12, 1.7), (28, 1.5), (46, 1.2), (60, 1.0), (216, 1.0)])
FR = [6.0, 8.2, 11, 15.5, 21, 28, 36, 46, 56, 66, 78, 92, 108, 124, 138, 150, 161, 171, 180, 188, 195, 201, 205.5, 209]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**6.5)**.42; out.append((k+(T0-k)*u, max(.14, w*b)))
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
           stem=S_([(6.2, 3.9), (7.6, 3.55), (9.1, 3.2), (10.6, 2.72), (12.2, 2.12), (13.6, 1.55), (15.0, .95), (16.4, .4), (17.55, 0)]),
           stern=S_([(8.9, 212.0), (9.4, 213.3), (10.3, 214.6), (11.4, 215.4), (12.5, 215.75), (13.4, 215.8), (15.5, 215.8)]),
           plan=[(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(6.2/FT, 8.9/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 43, 46, 49.5, 53, 57, 61, 66, 71, 77, 83, 90, 97, 104, 111, 118, 125, 131, 137, 143, 149, 155, 160, 165, 169, 173, 177, 181, 184, 187, 190, 193, 196, 199, 201.5, 204, 206, 207.8, 209]
STERN = [6.8, 6.0, 5.3, 4.6, 3.95, 3.35, 2.8, 2.3, 1.85, 1.42, 1.06, .77, .52, .33, .18, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-101, 110, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.9), 212))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/29.0/T0), 'Cp %.3f' % (v/max(A)/212))
