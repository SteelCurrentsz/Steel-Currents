"""The Amagi's lines, had she been finished and rebuilt. Her sister became the carrier Akagi, whose hull is the
nearest thing there is to a record of her; no body plan of either is to be had here, so her sections are filled
out for the game between her published design figures -- 252.4 m over all, 30.8 m in the beam, 9.5 m of draught --
and the run of the Akagi's side in her photographs: a stem raked and hollowed in the manner her class was drawn
with after 1920, a long fine run in, sides that lean in a little over a low bulge, a small round overhanging
stern, four screws. Her forecastle's side is plated flush to abreast her No.2 turret; abaft that her shell stops
at a ledge and her casemates stand inboard of it, till her quarterdeck.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.5 m under her waterline."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.5, 126.0, 73
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(8.7, 5.6), (9.3, 4.4), (10.1, 3.2), (11.2, 2.1), (12.7, 1.25), (15, .65), (19, .2), (23, 0), (202, 0), (209, .35), (217, 1.55), (225, 3.4), (233, 5.7), (239, 7.4), (243.5, 8.5), (246.4, 9.05)]
DECK = [(0, 18.0), (12, 17.45), (26, 17.0), (46, 16.6), (73, 16.2), (90, 16.05), (253, 16.0)]
MAIN = [(0, 13.2), (73, 13.1), (86, 13.0), (150, 13.0), (163, 13.1), (178, 13.25), (225, 13.45), (253, 13.75)]
WL = table([(7.0, 0), (9, .4), (13, 1.35), (20, 2.9), (30, 5.15), (42, 7.85), (54, 10.3), (66, 12.35), (78, 13.95), (90, 14.95), (102, 15.35), (112, 15.4), (150, 15.4), (163, 15.1), (176, 14.4), (189, 13.2), (202, 11.6), (214, 9.6), (225, 7.4), (234, 5.3), (241, 3.4), (246.4, 1.7), (248, .9)])
AFT = table([(73, 13.35), (82, 14.3), (92, 14.95), (104, 15.25), (150, 15.25), (163, 15.0), (176, 14.4), (189, 13.45), (202, 12.2), (214, 10.7), (225, 9.0), (234, 7.2), (241, 5.4), (246, 3.7), (249.4, 2.1)])
FORE = table([(0, .1), (1, 1.05), (3, 2.15), (8, 3.9), (16, 5.85), (26, 7.65), (38, 9.4), (50, 10.9), (62, 12.1), (73, 12.75), (90, 14.4), (253, 15.2)])
SOFT = table([(0, 0), (14, .04), (30, .16), (50, .42), (70, .74), (90, .94), (106, 1), (154, 1), (170, .93), (188, .72), (204, .42), (220, .17), (249, 0)])
VEE = table([(0, .7), (30, .7), (60, .7), (100, .72), (165, .74), (210, .85), (236, .8), (249, .6)])
HOLLOW = table([(0, 1.8), (14, 1.7), (34, 1.5), (54, 1.25), (73, 1.0), (253, 1.0)])
FR = [10.2, 12.2, 15, 19, 24, 30, 37, 45, 54, 63, 73, 84, 96, 110, 126, 142, 156, 169, 181, 192, 202, 211, 219, 226.5, 233, 238.5, 242.8]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w = WL(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**7.0)**.41; out.append((k+(T0-k)*u, max(.14, w*b)))
    if f <= BRK:
        t = FORE(f)
        for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.78+v*.22)))
    else:
        t = AFT(f)
        for v in (.2, .4, .6, .8, 1.0): out.append((T0+(md-T0)*v, w+(t-w)*(1-(1-v)**1.8)))
        out.append((d, t))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L_STEM = S_([(5.6, 8.7), (6.6, 8.25), (8, 7.65), (9.5, 7.0), (11, 6.3), (12.6, 5.3), (14.2, 3.95), (15.6, 2.45), (16.9, 1.05), (17.6, .35), (18.0, 0)])
L_STERN = S_([(9.05, 246.4), (9.5, 247.9), (10.4, 249.6), (11.6, 251.1), (12.6, 251.8), (13.75, 252.0), (16.0, 252.0)])
PLAN = [(0, 0), (.05, .1), (.15, .19), (.35, .3), (.7, .43), (1.2, .56), (2.0, .7), (3.0, .82), (4.4, .93), (6.0, 1.02), (8.4, 1.13)]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=L_STEM,
           stern=L_STERN,
           plan=PLAN,
           space=1.0, f0=F0, base=-T0, k0=(5.6/FT, 9.05/FT), bar=.22)
STATIONS = [.0, .3, .7, 1.2, 1.8, 2.6, 3.6, 4.8, 6.2, 7.8, 9.6, 11.6, 14, 16.6, 19.4, 22.4, 26, 30, 34, 38.5, 43, 48, 53, 58, 63, 68, 73, 77, 81, 86, 92, 99, 107, 116, 126, 136, 145, 153, 160, 167, 174, 181, 188, 195, 201.5, 208, 214, 219.5, 225, 230, 234.5, 238.5, 242, 244.8]
STERN = [7.2, 6.3, 5.5, 4.8, 4.1, 3.5, 2.9, 2.35, 1.85, 1.42, 1.05, .76, .51, .32, .18, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-122, 120, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 9.6), 246.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/30.8/T0), 'Cp %.3f' % (v/max(A)/241))
    print([(z, round(L.half(z, 3.5), 2), round(L.edge(z), 2)) for z in (120, 110, 100, 85, 66, 54, 48, 35, 20, 0, -30, -45, -60, -80, -100, -115)])
