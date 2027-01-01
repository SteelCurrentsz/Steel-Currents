"""The Suzuya's lines, and with them the Mogami's. No body plan of the class is to be had here, so her
sections are filled out for the game between her published figures as she was rebuilt, 200.6 m over all,
20.2 m of beam and 6.15 m of draught, and what is seen of her: the photograph of her on her trials of
November 1935 and the one of her at anchor in 1939, both square off her side, for the wave of her deck,
her stem and her stern; the photograph of her from the air in 1935 for her deck's outline.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 6.15 m
under her waterline. Her sides are carried up a deck higher amidships: that is suzuya.py's `shelter`."""
from hullform import Form, FT
from kitship import table

T0, F0 = 6.15, 100.3
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.4, 2.6), (6.4, 1.4), (7.8, .55), (10, .12), (13, 0), (158, 0), (163, .18), (170, .9), (177, 1.95), (184, 3.2), (190, 4.3), (194.4, 5.2), (197.2, 5.65), (198.4, 5.85)]
DECK = [(0, 14.1), (2.5, 13.84), (6, 13.46), (12, 12.92), (19, 12.4), (27, 11.94), (35, 11.58), (44, 11.28), (54, 11.06), (66, 10.92), (80, 10.86), (140, 10.86), (150, 10.62), (160, 10.38), (172, 10.22), (186, 10.16), (200.7, 10.22)]
WL = table([(2.4, 0), (4, .2), (8, .74), (14, 1.66), (22, 3.0), (32, 4.78), (43, 6.6), (54, 8.1), (65, 9.24), (76, 9.84), (88, 10.1), (118, 10.1), (130, 9.86), (142, 9.2), (154, 7.98), (166, 6.56), (177, 4.9), (186, 3.24), (192.6, 1.8), (197.4, .8)])
TOP = table([(0, .14), (1, 1.05), (2.6, 1.85), (6, 2.9), (11, 4.02), (19, 5.32), (29, 6.6), (40, 7.66), (51, 8.48), (62, 9.08), (74, 9.42), (88, 9.55), (125, 9.55), (138, 9.28), (150, 8.66), (162, 7.72), (174, 6.55), (184, 5.24), (192, 3.92), (196, 3.05)])
SOFT = table([(0, 0), (13, .02), (28, .15), (44, .48), (57, .82), (70, .98), (83, 1), (113, 1), (127, .92), (140, .7), (154, .38), (169, .14), (201, 0)])
VEE = table([(0, .7), (20, .68), (42, .64), (76, .66), (128, .66), (159, .7), (181, .64), (201, .54)])
HOLLOW = table([(0, 2.2), (10, 2.05), (24, 1.7), (43, 1.3), (66, 1.0), (202, 1.0)])
FR = [7, 9.4, 12.4, 16, 21, 27, 34, 42, 51, 62, 75, 90, 105, 119, 131, 142, 152, 160.5, 168.5, 176, 182.5, 188.5, 192.6, 195.4]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**5.6)**(1/2.35); out.append((k+(T0-k)*u, max(.12, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.7+v*.3)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
         stem=S_([(2.6, 5.4), (3.8, 3.9), (5.0, 2.95), (6.23, 2.4), (8.0, 1.8), (10, 1.22), (12, .62), (13.2, .2), (14.1, 0)]),
         stern=S_([(5.85, 198.4), (6.6, 199.5), (7.6, 200.25), (8.8, 200.6), (10.22, 200.48)]),
         plan=[(0, 0), (.05, .16), (.15, .28), (.35, .43), (.7, .6), (1.2, .76), (1.9, .9), (2.7, 1.02), (3.6, 1.12), (5, 1.24)],
         space=1.0, f0=F0, base=-T0, k0=(2.6/FT, 5.85/FT), bar=.18)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 44.5, 49, 54, 59, 64, 70, 76, 82, 88, 94, 100, 106, 112, 118, 124, 130, 135, 139.5, 143.5, 147, 150.5, 154, 157.5, 161, 164.5, 168, 171.5, 175, 178.5, 182, 185.5, 188.5, 191, 193, 194.4, 195.4]
STERN = [3.9, 3.3, 2.75, 2.25, 1.8, 1.42, 1.1, .83, .6, .42, .28, .17, .09, .04, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-99, 99, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 5.4), 198.4))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/20.2/T0), 'Cp %.3f' % (v/max(A)/198)); print([round(L.edge(z), 2) for z in (100, 97, 92, 80, 69, 57, 39, 10, -20, -41, -59, -73, -85, -95, -99)], [round(L.sheer(z), 2) for z in (100, 92, 80, 66, 58, 50, 36, 25, 0, -56, -70, -99)])
