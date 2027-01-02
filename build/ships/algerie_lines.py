"""Algérie (Remodeled)
Algérie's lines. No body plan of her is to be had here, so her sections are drawn for the
game: her deck's outline, her sheer, her stem and her rounded stern are off the US Navy's
recognition plate of her (ONI 203, October 1942), and her sections are filled out between
them and her published figures: 186.20 m over all, 20 m in the beam, 6.12 m of draught at
10,931 tonnes, eight metres of freeboard at her stem, five and a half amidships and six and
four tenths at her stern, her stem raked and hollow above the water, her stern a cruiser's.

Metres here: a frame is a metre, frame 0 at the tip of her stem, and heights are taken from
her keel, 6.15 m under her waterline."""
from hullform import Form, FT
from kitship import table

T0, F0 = 6.15, 93.1
DW = 7.1                                                                # how deep she floats: her sections are drawn off the six metres fifteen of her trials, and she sits .95 m lower in the owner's pictures of her
M = lambda rows: [(a, b/FT) for a, b in rows]                                       # (frame, metres over her keel) in the feet Form works in
KEEL = [(3.5, 3.45), (3.9, 2.3), (4.4, 1.45), (5.4, 1.06), (7.2, 1.0), (23, .9), (60, .62), (100, .32), (128, .16), (152, .05), (156, .25), (161, .95), (167, 2.2), (174, 3.75), (180, 5.0), (184.2, 5.85), (185.2, 6.05)]
DECK = [(0, 14.15), (5, 13.72), (13, 13.2), (25, 12.65), (40, 12.15), (58, 11.8), (80, 11.65), (110, 11.62), (130, 11.75), (148, 12.0), (165, 12.3), (180, 12.52), (186.2, 12.6)]
WL = table([(2.98, 0), (4, .24), (8, .92), (14, 1.88), (20, 2.95), (28, 4.4), (38, 6.15), (48, 7.65), (58, 8.85), (68, 9.65), (78, 9.97), (88, 10.0), (108, 10.0), (122, 9.78), (135, 9.2), (148, 8.15), (160, 6.75), (170, 5.25), (178, 3.75), (183, 2.45), (184.6, 1.85)])
TOP = table([(0, .1), (1, .95), (2.4, 1.85), (5.7, 3.1), (12.6, 5.15), (24, 7.1), (36.4, 8.4), (53.7, 9.45), (68, 9.92), (83, 10.05), (113, 10.05), (134, 9.75), (152, 8.85), (159, 8.25), (166, 7.45), (174.8, 6.05), (180.8, 4.5), (184, 3.3)])
SOFT = table([(0, 0), (12, .02), (28, .12), (45, .4), (62, .78), (78, .97), (88, 1), (102, 1), (116, .88), (130, .6), (145, .28), (160, .08), (185, 0)])         # how full a section is: 0 a V, 1 her midship section
VEE = table([(0, .75), (20, .84), (40, .86), (70, .8), (120, .85), (150, .95), (170, .85), (185, .6)])
HOLLOW = table([(0, 1.9), (10, 1.8), (25, 1.6), (45, 1.3), (70, 1.0), (186, 1.0)])   # her flare: over 1, hollow under her deck
FR = [5.2, 7.2, 10, 14, 19, 25, 32, 40, 50, 60, 72, 86, 100, 112, 124, 134, 143, 151, 158, 165, 171, 176, 180, 182.6]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .02, .05, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**2.7)**(1/1.72); out.append((k+(T0-k)*u, max(.14, w*b)))
    for v in (.12, .28, .46, .64, .82, 1.0): out.append((T0+(d-T0)*v, w+(t-w)*(v**r*.75+v*.25)))
    return [(h/FT, b/FT) for h, b in out]


S = {f: section(f) for f in FR}
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Form(S, keel=M(KEEL), deck=M(DECK),
         stem=S_([(3.45, 3.5), (4.9, 3.2), (6.15, 2.98), (6.9, 2.85), (8.4, 2.48), (10.4, 1.9), (12.42, 1.02), (13.3, .48), (14.15, 0)]),
         stern=S_([(6.05, 185.1), (6.8, 185.7), (8.2, 186.2), (9.6, 186.1), (11, 185.6), (12.6, 184.95)]),
         plan=[(0, 0), (.05, .15), (.15, .26), (.35, .4), (.7, .56), (1.2, .715), (1.9, .865), (2.6, .965), (3.4, 1.055), (4.2, 1.13)],
         space=1.0, f0=F0, base=-DW, k0=(3.45/FT, 6.05/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 31.1, 35, 38.5, 42.1, 45.5, 49, 54, 59, 64, 70, 76, 82, 88, 94, 100, 106, 112, 118, 123, 128, 133, 138, 143, 146.5, 149.5, 152, 154, 156, 158, 160, 162, 164.4, 167, 170.2, 173.2, 175.8, 178.2, 180.2, 181.6, 182.6]
STERN = [2.4, 2.05, 1.72, 1.4, 1.12, .86, .64, .46, .31, .2, .11, .05, .015, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-92, 91, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 3.5), 185.2))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/20/T0), 'Cp %.3f' % (v/max(A)/183)); print([round(L.edge(z), 2) for z in (92, 90, 87, 80, 69, 57, 39, 10, -20, -41, -59, -73, -82, -88, -91)], [round(L.sheer(z), 2) for z in (93, 60, 30, 0, -40, -91)])
