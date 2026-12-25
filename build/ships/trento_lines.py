"""The Trento's lines. No body plan of her is to be had here, so her sections are drawn for the
game: her deck's outline and her sheer are off the US Navy's recognition plate of her sister the
Trieste (ONI 202, February 1943), read off it every metre or so along her, her stem, her anchors'
notches and her stern off photographs of the two of them, and her sections are filled out between
them and her published figures: 196.96 m over all, 20.6 m in the beam, 6.8 m of draught at 13,548
tonnes full, on fine lines for thirty-five knots, with one unbroken deck from stem to stern.

Metres here: a frame is a metre, frame 0 at the tip of her stem, and heights are taken from
her keel, 6.8 m under her waterline."""
from hullform import Form, FT
from kitship import table

T0, F0 = 6.8, 98.48
M = lambda rows: [(a, b/FT) for a, b in rows]                                       # (frame, metres over her keel) in the feet Form works in
KEEL = [(3.3, 1.6), (4.0, .95), (5.2, .4), (7.0, .08), (9.4, 0), (160, 0), (165, .22), (170, .85), (175, 1.95), (180, 3.25), (186, 4.75), (191, 5.85), (194.3, 6.45), (195.7, 6.7)]
DECK = [(0, 14.05), (5, 13.85), (13, 13.5), (25, 13.15), (40, 12.9), (55, 12.65), (75, 12.4), (100, 12.2), (125, 11.9), (150, 11.55), (170, 11.25), (185, 11.08), (196.96, 11.0)]
WL = table([(1.2, 0), (3, .22), (8, .85), (14, 1.72), (20, 2.65), (28, 3.95), (38, 5.6), (48, 7.1), (58, 8.35), (68, 9.35), (78, 9.95), (88, 10.2), (98, 10.28), (114, 10.28), (128, 10.0), (141, 9.3), (153, 8.25), (165, 6.8), (175, 5.25), (184, 3.65), (190, 2.45), (194, 1.5), (195.6, 1.0)])
TOP = table([(0, .1), (.7, 1.12), (2, 1.84), (3.2, 2.13), (4.6, 2.46), (7, 2.98), (9.7, 3.48), (12, 3.95), (14.5, 4.27), (18, 4.76), (24.5, 5.66), (32, 6.45), (39.5, 7.1), (47, 7.75), (57, 8.42), (67, 9.02), (75, 9.42), (83, 9.88), (92, 10.13), (102, 10.28), (116, 10.28), (129, 10.02), (141, 9.52), (149, 8.93), (156, 8.27), (164, 7.5), (171, 6.72), (177, 5.96), (182, 5.18), (187, 4.3), (191, 3.52), (194, 2.8), (196, 2.1)])
SOFT = table([(0, 0), (14, .03), (30, .14), (46, .4), (62, .72), (78, .94), (90, 1), (106, 1), (120, .9), (134, .64), (150, .3), (166, .1), (196, 0)])         # how full a section is: 0 a V, 1 her midship section
VEE = table([(0, .7), (20, .8), (40, .84), (70, .8), (120, .85), (155, .95), (178, .85), (196, .6)])
HOLLOW = table([(0, 1.9), (10, 1.8), (25, 1.6), (45, 1.3), (70, 1.0), (197, 1.0)])   # her flare: over 1, hollow under her deck
FR = [5.2, 7.2, 10, 14, 19, 25, 32, 40, 50, 60, 72, 86, 100, 112, 124, 136, 147, 156, 164, 171, 177, 182, 187, 191, 193.6]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**2.7)**(1/1.9); out.append((k+(T0-k)*u, max(.14, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    return [(h/FT, b/FT) for h, b in out]


S = {f: section(f) for f in FR}
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form(S, keel=M(KEEL), deck=M(DECK),
         stem=S_([(1.6, 3.3), (2.8, 2.5), (4.4, 1.75), (6.8, 1.2), (8.6, .95), (10.4, .66), (12.4, .3), (14.05, 0)]),
         stern=S_([(6.7, 195.7), (7.4, 196.25), (8.6, 196.8), (9.8, 196.96), (11.0, 196.9)]),
         plan=[(0, 0), (.05, .15), (.15, .26), (.35, .4), (.7, .56), (1.2, .715), (1.9, .865), (2.6, .965), (3.4, 1.055), (4.2, 1.13)],
         space=1.0, f0=F0, base=-T0, k0=(1.6/FT, 6.7/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40, 44.5, 49, 54, 59, 64, 70, 76, 82, 88, 94, 100, 106, 112, 118, 124, 130, 135, 140, 145, 150, 154, 157.5, 160, 162.5, 165, 167.5, 170, 172.5, 175.5, 178.5, 181.5, 184.4, 187, 189.4, 191.4, 192.8, 193.8]
STERN = [2.9, 2.5, 2.1, 1.72, 1.4, 1.12, .86, .64, .46, .31, .2, .11, .05, .015, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-97, 97, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.3), 195.7))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/20.6/T0), 'Cp %.3f' % (v/max(A)/194)); print([round(L.edge(z), 2) for z in (97, 95, 92, 85, 73, 60, 40, 10, -20, -41, -59, -73, -82, -90, -95)], [round(L.sheer(z), 2) for z in (98, 60, 30, 0, -40, -95)])
