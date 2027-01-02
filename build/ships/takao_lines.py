"""The Takao's lines. Her sections are filled out for the game between her published
figures as she was rebuilt, 203.76 m over all, 20.73 m of beam with her bulges and 6.32 m of draught, and what
drawings and photographs show of her outline: the wave of her deck, the curve of her stem, her cut-up and her
stern, the breadth of her deck along her.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 6.32 m under her
waterline. Her sides are carried up a deck higher amidships: that is takao.py's `shelter`. The run of her deck over her waterline is as the owner's pictures of her have it (2 Jan 2027)."""
from hullform import Form, FT
from kitship import table

T0, F0 = 6.32, 101.9
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(5.0, 2.7), (6.2, 1.5), (7.8, .62), (9.8, .16), (12.6, 0), (166, 0), (171, .2), (176, .9), (182, 2.0), (188, 3.3), (194, 4.75), (198.4, 5.75), (200.6, 6.3), (201.6, 6.5)]
DECK = [(0, 13.45), (2.5, 12.75), (6, 12.3), (12, 11.72), (19, 11.2), (27, 10.78), (35, 10.52), (44, 10.38), (54, 10.32), (66, 10.3), (80, 10.28), (138, 10.28), (152, 10.24), (166, 10.12), (180, 9.95), (194, 9.68), (203.8, 9.5)]       # read off the owner's pictures
WL = table([(2.2, 0), (4, .24), (8, .86), (14, 1.86), (22, 3.24), (32, 4.94), (43, 6.6), (54, 8.05), (65, 9.3), (76, 10.05), (88, 10.37), (120, 10.37), (133, 10.12), (145, 9.5), (157, 8.45), (169, 7.05), (180, 5.45), (189, 3.85), (196, 2.3), (201, 1.0)])
TOP = table([(0, .16), (1, 1.05), (2.6, 1.8), (6, 2.9), (11, 3.95), (19, 4.9), (29, 5.85), (40, 6.75), (51, 7.65), (62, 8.6), (74, 9.35), (86, 9.7), (126, 9.7), (139, 9.45), (151, 8.95), (163, 8.25), (174, 7.35), (184, 6.2), (193, 4.7), (199, 3.3)])
SOFT = table([(0, 0), (13, .02), (28, .15), (44, .46), (57, .8), (70, .97), (83, 1), (116, 1), (130, .93), (143, .72), (157, .42), (172, .16), (204, 0)])
VEE = table([(0, .7), (20, .68), (42, .64), (76, .66), (130, .66), (161, .7), (184, .64), (204, .54)])
HOLLOW = table([(0, 2.2), (10, 2.05), (24, 1.7), (43, 1.3), (66, 1.0), (205, 1.0)])
FR = [7, 9.4, 12.4, 16, 21, 27, 34, 42, 51, 62, 75, 90, 105, 119, 132, 143, 154, 163, 171.5, 179, 185.5, 191.5, 195.6, 198.4]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**5.6)**(1/2.35); out.append((k+(T0-k)*u, max(.12, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.7+v*.3)))
    return [(h/FT, b/FT) for h, b in out]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK),
         stem=S_([(2.7, 5.0), (3.8, 3.4), (5.0, 2.5), (6.3, 2.2), (8.0, 1.9), (9.6, 1.4), (11.4, .66), (12.6, .22), (13.45, 0)]),
         stern=S_([(6.5, 201.6), (7.0, 202.6), (7.7, 203.35), (8.5, 203.72), (9.5, 203.6)]),
         plan=[(0, 0), (.05, .16), (.15, .28), (.35, .43), (.7, .6), (1.2, .76), (1.9, .9), (2.7, 1.02), (3.6, 1.12), (5, 1.24)],
         space=1.0, f0=F0, base=-T0, k0=(2.7/FT, 6.5/FT), bar=.18)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 44.5, 49, 54, 59, 64, 70, 76, 82, 88, 94, 100, 106, 112, 118, 124, 130, 135, 139.5, 143.5, 147, 150.5, 154, 157.5, 161, 164.5, 168, 171.5, 175, 178.5, 182, 185.5, 188.5, 191.5, 194, 196, 197.4, 198.4]
STERN = [3.9, 3.3, 2.75, 2.25, 1.8, 1.42, 1.1, .83, .6, .42, .28, .17, .09, .04, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-101, 101, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 5.0), 201.6))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/20.74/T0), 'Cp %.3f' % (v/max(A)/198)); print([round(L.edge(z), 2) for z in (100, 97, 92, 80, 69, 57, 39, 10, -20, -41, -59, -73, -85, -95, -99)], [round(L.sheer(z), 2) for z in (100, 92, 80, 66, 58, 50, 36, 25, 0, -56, -70, -99)])
