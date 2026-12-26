"""Aquila's lines. She was the liner Roma of 1926, and no body plan of her is to be had here: her sections are drawn
for the game between her published figures (207.3 m between perpendiculars and 231.5 m over all with her
flight deck, a liner's hull 25.2 m in the beam with bulges either side out to 29.4 m, 7.3 m of draught at
27,800 tonnes) and what photographs taken of her at Genoa and La Spezia between 1943 and 1951 show: the
raked cutter stem she was given with her new bow, upright sides, the bulge standing out of the water amidships
under a rounded shoulder, a liner's counter tucked up over her rudder.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 7.3 m under her waterline."""
from hullform import Form, FT
from kitship import table

T0, F0 = 7.3, 115.75
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(9.6, 1.5), (10.4, .7), (11.8, .2), (13.6, 0), (184, 0), (190, .2), (196, 1.0), (202, 2.5), (207, 4.6), (210.6, 6.6), (211.4, 7.2)]
DECK = [(0, 21.7), (8, 21.1), (20, 20.5), (40, 19.9), (60, 19.6), (100, 19.5), (170, 19.5), (200, 19.6), (222, 19.75)]
WL = table([(9.2, 0), (11, .35), (16, 1.35), (24, 3.1), (34, 5.4), (46, 8.0), (58, 10.2), (70, 11.7), (82, 12.4), (94, 12.6), (150, 12.6), (162, 12.3), (174, 11.4), (185, 9.7), (194, 7.6), (201, 5.4), (207, 3.0), (210.8, 1.2)])
TOP = table([(0, .14), (1, 1.2), (3, 2.45), (7, 4.2), (13, 6.1), (20, 7.8), (30, 9.6), (42, 11.1), (54, 12.0), (66, 12.45), (80, 12.6), (160, 12.6), (174, 12.4), (186, 11.7), (196, 10.5), (204, 9.0), (211, 7.0), (216, 5.0), (219.5, 3.0), (221.5, 1.1)])
BULGE = table([(0, 0), (34, 0), (46, .35), (58, 1.0), (72, 1.7), (86, 2.05), (100, 2.1), (142, 2.1), (156, 1.85), (170, 1.2), (182, .5), (192, .05), (196, 0), (222, 0)])
SOFT = table([(0, 0), (14, .08), (30, .3), (46, .6), (62, .86), (78, .98), (92, 1), (146, 1), (160, .86), (174, .56), (188, .24), (200, .06), (222, 0)])
VEE = table([(0, .68), (24, .62), (46, .55), (80, .45), (150, .48), (176, .6), (196, .8), (222, .8)])
HOLLOW = table([(0, 1.7), (12, 1.55), (30, 1.3), (50, 1.05), (70, 1), (222, 1)])
FR = [11.8, 14, 18, 23, 29, 36, 44, 53, 62, 72, 84, 96, 110, 124, 138, 150, 161, 171, 180, 188, 195, 201, 206, 209.4]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t, g = WL(f), TOP(f), BULGE(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    bg = lambda h: g*max(0, 1-abs((h-5.0)/(5.2 if h > 5.0 else 5.4))**2.6)**.8               # the bulge: fullest two metres under water, a shoulder just clear of it
    for u in (0, .02, .05, .1, .17, .26, .36, .47, .58, .7, .82, .92, 1.0):
        h = k+(T0-k)*u; b = w*((1-m)*u**e+m*(1-(1-u)**9.0)**.38); out.append((h, max(.14, b+bg(h))))
    for v in (.05, .1, .16, .21, .26, .34, .46, .6, .74, .88, 1.0): h = T0+(d-T0)*v; out.append((h, w+(t-w)*(v**r*.75+v*.25)+bg(h)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
         stem=S_([(1.5, 9.6), (3.0, 9.0), (5.0, 8.6), (7.3, 8.2), (10.0, 7.0), (13.0, 5.1), (16.0, 3.0), (19.0, 1.2), (21.7, 0)]),
         stern=S_([(7.2, 211.4), (8.6, 212.4), (10.4, 213.6), (12.2, 215.2), (14.0, 217.2), (15.8, 219.2), (17.4, 220.8), (18.6, 221.7), (19.8, 222.0)]),
         plan=[(0, 0), (.05, .15), (.15, .28), (.35, .44), (.7, .64), (1.2, .85), (2.0, 1.08), (3.0, 1.3), (4.4, 1.5), (6.0, 1.66), (8.0, 1.8)],
         space=1.0, f0=F0, base=-T0, k0=(1.5/FT, 7.2/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 25, 29, 34, 39, 44.5, 50, 56, 62, 68, 74, 80, 87, 94, 101, 108, 115, 122, 129, 136, 143, 150, 156, 162, 168, 173, 178, 183, 187.5, 192, 196, 199.5, 202.5, 205, 207]
STERN = [6.6, 5.7, 4.9, 4.15, 3.5, 2.9, 2.35, 1.85, 1.4, 1.05, .75, .5, .32, .18, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-95, 106, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 9.6), 211.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/29.4/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 20, 4) for y in np.linspace(-6, 7, 30))))
    print([(z, round(L.sheer(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2), round(L.half(z, 4), 2)) for z in (115, 108, 100, 80, 60, 40, 0, -50, -70, -85, -95, -102, -105)])
