"""Musashi's lines as she joined the fleet in 1942. No body plan of her is to be had here (her
yard burnt them), so her sections are filled out for the game between the figures published of
her class -- 263 m over all, 256 m on the water, 36.9 m broad there and 38.9 m over her bulges,
10.4 m of draught at 69,100 tonnes, freeboard 10 m at her stem, 8.67 m amidships -- and the
photographs of the Yamato on her trials (20 and 30 October 1941) and from above (March 1945): a
great bulb three metres ahead of her waterline, a stem that rakes far out over it, a bow
hollow to her No.1 turret and then very full, a deck that dips there and climbs to her stem,
and a broad round stern, cut down a deck's height for its last few metres under her crane.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 10.4 m
under her waterline."""
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 10.4, 131.5, 253.5
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.6, 1.1), (6.4, .6), (7.6, .18), (9.2, 0), (206, 0), (212, .3), (218, 1.15), (224, 2.35), (230, 3.65), (237, 5.25), (243, 6.75), (249, 8.35), (254, 9.6), (257, 10.1), (258.6, 10.35)]
DECK = [(0, 20.4), (6, 19.95), (14, 19.45), (24, 18.95), (36, 18.5), (50, 18.2), (64, 18.05), (80, 18.05), (94, 18.2), (108, 18.6), (122, 18.97), (134, 19.07), (196, 19.07), (212, 18.98), (228, 18.85), (263, 18.75)]
MAIN = [(0, 16.0), (30, 15.6), (60, 15.3), (200, 15.3), (263, 15.25)]
WL = table([(7.2, 0), (9, .3), (12, .85), (16, 1.65), (22, 2.95), (30, 4.75), (38, 6.9), (46, 9.1), (54, 11.25), (62, 13.25), (70, 15.05), (78, 16.45), (86, 17.45), (94, 18.05), (104, 18.35), (116, 18.45), (164, 18.45), (176, 18.2), (188, 17.55), (200, 16.4), (212, 14.7), (222, 12.8), (232, 10.4), (241, 7.8), (248, 5.7), (254, 3.75), (258, 2.2), (260.5, .9)])
SIDE = table([(0, .1), (3, .85), (8, 2.0), (16, 3.7), (26, 5.85), (36, 8.05), (46, 10.35), (56, 12.65), (66, 14.75), (76, 16.4), (86, 17.45), (96, 18.0), (108, 18.25), (124, 18.3), (166, 18.25), (178, 17.95), (190, 17.3), (202, 16.35), (214, 15.1), (226, 13.55), (236, 12.0), (245, 10.3), (251, 8.9), (256, 7.5)])      # at the ledge half way up her side
TOP = table([(0, .14), (1, .95), (3, 1.9), (7, 3.15), (14, 4.9), (24, 7.1), (34, 9.2), (44, 11.35), (54, 13.45), (64, 15.35), (74, 16.75), (84, 17.6), (94, 18.0), (106, 18.15), (124, 18.2), (166, 18.15), (178, 17.9), (190, 17.35), (202, 16.5), (214, 15.35), (226, 13.95), (236, 12.55), (245, 11.0), (253.5, 9.1), (256, 8.5)])
BULGE = table([(0, 0), (58, 0), (72, .28), (86, .72), (100, .97), (116, 1.0), (158, 1.0), (172, .9), (188, .55), (204, .18), (216, 0), (263, 0)])
SOFT = table([(0, 0), (16, .1), (30, .34), (44, .64), (58, .87), (70, .96), (84, 1), (98, 1), (168, 1), (182, .97), (194, .88), (206, .72), (218, .5), (231, .24), (244, .06), (263, 0)])
VEE = table([(0, .6), (26, .5), (50, .42), (90, .4), (160, .4), (196, .5), (222, .56), (244, .5), (263, .5)])
BULB = table([(0, 0), (5.6, 1.35), (6.4, 1.8), (7.6, 2.25), (9.2, 2.5), (12, 2.55), (16, 2.3), (22, 1.55), (30, .65), (38, .12), (44, 0), (263, 0)])
FR = [7.6, 9.2, 12, 16, 22, 30, 38, 46, 54, 62, 70, 78, 86, 95, 105, 118, 134, 150, 164, 176, 188, 200, 211, 221, 230, 238, 245, 251, 256]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w, m, e, g = WL(f), SOFT(f), VEE(f), BULGE(f); out = []
    for u in (0, .02, .05, .1, .17, .25, .34, .44, .55, .66, .77, .88, 1.0):
        h = k+(T0-k)*u; b = w*((1-m)*u**e+m*(1-(1-u)**11)**.36) if f > 7.2 else 0.0
        b += g*(max(0, 1-((u-.62)/(.6 if u < .62 else .4))**2)**1.15)                    # her bulge, fullest a third of the way down
        q = BULB(f)*max(0, 1-((h-3.3)/3.35)**2)**.5; out.append((h, max(.13, (b**2.4+q**2.4)**(1/2.4))))     # her bulb, a drop lying on her keel
    s, t = SIDE(f), TOP(f)
    for v in (.12, .27, .45, .65, .84, 1.0): r = min(1, max(0, (70-f)/60)); out.append((T0+(md-T0)*v, w+(s-w)*(v**(1+.9*r) if r else 1-(1-v)**1.4)))
    for v in (.25, .5, .75, 1.0): out.append((md+(d-md)*v, s+(t-s)*(v*(1-.12*(1-v)))))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.011,
           stem=S_([(1.1, 5.6), (1.6, 4.95), (2.3, 4.4), (3.3, 4.15), (4.3, 4.35), (5.3, 5.0), (6.3, 5.85), (7.4, 6.6), (8.6, 7.05), (9.8, 7.22), (10.4, 7.2), (11.6, 6.85), (13, 6.1), (14.6, 4.95), (16.2, 3.6), (17.8, 2.15), (19.2, .9), (20.4, 0)]),
           stern=S_([(10.35, 258.6), (10.7, 259.6), (11.4, 260.7), (12.4, 261.7), (13.6, 262.5), (15.25, 263), (18.75, 263)]),
           plan=[(0, 0), (.05, .13), (.15, .23), (.35, .35), (.7, .49), (1.2, .62), (2.0, .77), (3.0, .88), (4.4, .96), (6.0, 1.0), (8.0, 1.05)],
           space=1.0, f0=F0, base=-T0, k0=(1.1/FT, 10.35/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.6, 6.8, 8.2, 10, 12, 14.4, 17, 20, 23.5, 27.5, 32, 37, 42, 47.5, 53, 59, 65, 71, 77, 83, 90, 97, 105, 113, 122, 131, 140, 149, 158, 166, 173, 180, 187, 194, 201, 207, 213, 219, 224, 228.5, 233, 237, 241, 244.5, 248, 251, 253.5, 256]
STERN = [6.2, 5.4, 4.65, 3.95, 3.3, 2.7, 2.2, 1.75, 1.35, 1.0, .72, .48, .3, .16, .06, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-129, 128, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 5.6), 258.6))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/36.9/T0), 'breadth %.2f' % (2*max(L.half(z, y) for z in range(-60, 40, 4) for y in np.linspace(-8, 0, 30))))
