"""The Sevastopol's lines. She was Project 69, the Kronshtadt's sister, laid down in 1939 and never launched.
Her length over all and on the water, her beam and her draught (250.5, 240, 31.6 and 9.45 m) and her weight
(41,539 tonnes full) are the design's published figures; the run of her deck's edge, her sheer, her raked stem, her
spoon stern, the skeg her middle screw comes out of and the bulge folded into her sides low down were read by
eye off a small published copy of the design's own drawing, and her sections drawn for the game between them.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
from hullform import Form, FT
from kitship import table

T0, F0 = 9.45, 125.25
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(8.0, .9), (9.0, .35), (10.6, .06), (13, 0), (212, 0), (218, .12), (223, .6), (227, 1.5), (229.4, 2.7), (231.5, 4.9), (235, 6.3), (239, 7.9), (242.2, 9.1)]
DECK = [(0, 16.0), (8, 15.55), (20, 14.95), (36, 14.4), (56, 14.1), (80, 14.05), (250.5, 14.05)]
MID = [(0, 13.6), (36, 12.2), (80, 11.8), (250.5, 11.8)]
WL = table([(3.6, 0), (7, .5), (12, 1.35), (20, 2.75), (30, 4.6), (41, 6.7), (52, 8.75), (63, 10.6), (74, 12.1), (85, 13.3), (96, 14.1), (108, 14.6), (122, 14.8), (146, 14.8), (160, 14.45), (174, 13.55), (188, 11.95), (201, 9.85), (213, 7.4), (223, 5.1), (232, 2.95), (238, 1.45), (242.5, .2), (250.5, 0)])
TOP = table([(0, .12), (.9, .9), (2.6, 1.65), (5, 2.4), (8.3, 3.15), (13, 4.05), (19, 5.1), (26, 6.25), (35, 7.65), (45, 9.1), (56, 10.45), (68, 11.75), (80, 12.9), (92, 13.85), (105, 14.6), (120, 15.05), (146, 15.1), (160, 14.75), (174, 13.9), (188, 12.45), (201, 10.6), (213, 8.55), (223, 6.75), (232, 5.0), (239, 3.75), (250.5, 2.6)])
BULGE = table([(0, 0), (42, 0), (56, .2), (72, .55), (88, .88), (104, 1.0), (152, 1.0), (170, .8), (186, .45), (200, .14), (212, 0), (250.5, 0)])
SOFT = table([(0, 0), (16, .05), (30, .18), (46, .42), (60, .66), (74, .85), (90, .97), (104, 1), (148, 1), (162, .92), (176, .72), (190, .46), (204, .24), (218, .1), (232, .02), (250.5, 0)])
VEE = table([(0, .66), (28, .64), (56, .56), (90, .45), (150, .45), (180, .55), (206, .66), (226, .62), (250.5, .55)])
FR = [10.4, 12.6, 16, 21, 28, 36, 45, 55, 65, 76, 88, 101, 115, 130, 145, 158, 170, 181, 192, 202, 211, 219, 226, 231.5, 236, 240]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MID)(f); w, m, e, g, t = WL(f), SOFT(f), VEE(f), BULGE(f), TOP(f); out = []
    for u in (0, .015, .04, .08, .14, .21, .29, .38, .47, .56, .65, .74, .86, 1.0):
        b = w*((1-m)*u**e+m*(1-(1-u)**11)**.36)+g*max(0, 1-((u-.42)/(.42 if u < .42 else .33))**2)**1.1; out.append((k+(T0-k)*u, max(.14, b)))
    s = w+(t-w)*(.52-.16*max(0, 1-f/70)); r = max(0, 1-f/75)
    for v in (.15, .32, .5, .68, .85, 1.0): out.append((T0+(md-T0)*v, w+(s-w)*v**(1+.6*r)))
    for v in (.25, .5, .75, 1.0): out.append((md+(d-md)*v, s+(t-s)*(v*(1-.22*r*(1-v)))))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
         stem=S_([(.9, 8.0), (2.2, 7.2), (4.6, 5.95), (7.0, 4.75), (9.45, 3.55), (12.0, 2.15), (14.4, .85), (16.0, 0)]),
         stern=S_([(9.1, 242.2), (9.6, 244.2), (10.3, 246.3), (11.2, 248.2), (12.3, 249.6), (13.3, 250.25), (14.05, 250.5)]),
         plan=[(0, 0), (.06, .16), (.18, .28), (.4, .41), (.8, .55), (1.5, .7), (2.6, .85), (4.0, .97), (5.6, 1.05), (8.0, 1.12), (10.5, 1.18)],
         space=1.0, f0=F0, base=-T0, k0=(.9/FT, 9.1/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.8, 15.4, 18.4, 22, 26, 30.5, 35.5, 41, 47, 53, 59, 65, 71.5, 78, 85, 92, 99.5, 107, 115, 123, 131, 139, 147, 154, 161, 168, 175, 181.5, 188, 194, 200, 205.5, 211, 216, 220, 223.5, 226.5, 229, 231, 233, 235.5, 238, 240]
STERN = [8.4, 7.2, 6.1, 5.1, 4.2, 3.4, 2.7, 2.1, 1.6, 1.15, .8, .52, .3, .15, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-117, 121, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 8.0), 242.2))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/31.6/T0), 'Cb %.3f' % (v/240/31.6/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 20, 4) for y in np.linspace(-9, 4, 40))))
    print([(z, round(L.sheer(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (124, 112, 90, 69.5, 51, 24, 0, -35, -60, -72, -95, -110, -120, -124)])
