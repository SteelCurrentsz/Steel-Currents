"""The Ise's lines as she was after her rebuilding of 1935-37. No body plan of her is to be had here, so her sections are
filled out for the game between her published figures -- 215.8 m over all, 33.8 m over her bulges, 9.2 m of draught at
40,169 tonnes -- on the frames of the Fusos she was drawn from (fuso_lines.py), a class built two years earlier in the
same yards. Hers differ in this: her forecastle deck stops abreast her third turret, and from there aft her upper deck, a
deck lower, runs clear to her stern; her quarter was drawn out seven and a half metres.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.2 m under her waterline. Her side
is plated flush to frame 34; abaft that her shell stops at the ledge over her bulge and her casemates stand inboard of it."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.2, 107.9, 34
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(4.4, 6.8), (5.0, 4.9), (6.2, 3.0), (8.4, 1.4), (11.4, .4), (15.6, 0), (172, 0), (180, .4), (187.5, 1.7), (194.5, 3.6), (202, 5.8), (207, 7.3), (210, 8.3), (211.4, 8.8)]
DECK = [(0, 17.45), (9, 17.05), (20, 16.75), (34, 16.55), (52, 16.4), (216, 16.4)]
MAIN = [(0, 12.9), (34, 13.0), (48, 13.0), (106, 13.05), (114, 13.35), (124, 14.15), (136, 14.3), (190, 14.35), (216, 14.5)]
WL = table([(3.45, 0), (5.07, 0.357), (9.13, 1.327), (15.22, 2.91), (22.32, 4.85), (30.43, 7.097), (38.54, 9.548), (46.66, 11.998), (54.77, 14.143), (62.89, 15.675), (71, 16.492), (81.15, 16.849), (121.72, 16.9), (131.86, 16.543), (142.01, 15.521), (152.15, 13.99), (162.29, 12.203), (172.44, 10.211), (182.58, 8.118), (190.7, 6.229), (198.81, 4.187), (204.9, 2.502), (209.46, 1.174), (212, 0.306)])
AFT = table([(34.49, 9.752), (42.6, 11.641), (50.72, 13.377), (58.83, 14.909), (66.95, 15.981), (77.09, 16.594), (87.23, 16.798), (121.72, 16.849), (131.86, 16.543), (142.01, 15.624), (152.15, 14.296), (162.29, 12.815), (172.44, 11.182), (182.58, 9.395), (190.7, 7.761), (198.81, 5.872), (204.9, 4.136), (209.97, 2.4)])                    # at her ledge and her upper deck
FORE = table([(0, 0.102), (1.01, 0.969), (2.43, 1.836), (6.09, 3.57), (14.2, 6.069), (24.34, 8.466), (34.49, 10.251), (42.6, 11.73), (50.72, 13.362), (58.83, 14.892), (216.05, 16.728)])                    # at her forecastle deck
SOFT = table([(0, 0), (14.2, 0.06), (28.4, 0.26), (42.6, 0.6), (56.8, 0.9), (71, 0.99), (85.2, 1), (127.81, 1), (144.04, 0.93), (160.27, 0.72), (176.49, 0.4), (190.7, 0.15), (213.01, 0)])
VEE = table([(0, 0.62), (24.34, 0.66), (46.66, 0.62), (79.12, 0.6), (142.01, 0.6), (176.49, 0.72), (200.84, 0.7), (213.01, 0.55)])
HOLLOW = table([(0, 1.8), (12.17, 1.75), (24.34, 1.55), (34.49, 1.3), (48.69, 1.05), (216.05, 1)])
FR = [6.2, 8.4, 11.4, 15.6, 20, 26, 34, 42, 51, 61, 72, 85, 100, 115, 129, 142, 153, 164, 174, 183, 191, 198, 204, 208.4]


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
           stem=S_([(6.8, 4.4), (7.95, 3.85), (9.2, 3.4), (10.7, 2.85), (12.2, 2.2), (13.6, 1.6), (15.0, .95), (16.4, .4), (17.45, 0)]),
           stern=S_([(8.8, 211.4), (9.2, 212.4), (10.0, 213.7), (11.2, 214.9), (12.6, 215.6), (14.5, 215.8), (16.4, 215.8)]),
           plan=[(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(6.8/FT, 8.8/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 31, 34, 37, 40, 43.5, 47, 51, 55, 60, 65, 71, 77, 84, 91, 98, 105, 112, 119, 125, 131, 137, 143, 149, 155, 160, 165, 169, 173, 177, 180, 183, 186, 189, 192, 195, 198, 201, 203.4, 206, 208.4]
STERN = [6.8, 5.9, 5.1, 4.4, 3.75, 3.15, 2.6, 2.1, 1.65, 1.25, .92, .65, .43, .26, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-106, 104, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 4.4), 211.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/33.8/T0), 'Cp %.3f' % (v/max(A)/212))
