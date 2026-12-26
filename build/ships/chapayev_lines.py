"""The Chapayev's lines. No body plan of her is to be had here: her sections are drawn for the game between
her published figures (199 m over all, 18.73 m in the beam, 6.93 m of draught at 14,100 tonnes full, two
screws and one rudder) and what photographs of her sisters show of her: a straight raked stem with
little flare, a forecastle carried aft to her fore funnel and a deck lower from there, a rounded stern.
Her profile was read by eye off a small published side view of her as she was finished in 1950.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
import types
import trento_lines as m
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 6.93, 99.5, 86.0
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(4.1, .9), (4.8, .5), (6.0, .15), (8.0, .02), (10, 0), (166, 0), (172, .12), (176.5, .6), (180, 1.7), (184, 3.2), (188.5, 4.75), (192.5, 5.85), (195.5, 6.5), (196.8, 6.75)]
DECK = [(0, 14.25), (6, 14.05), (15, 13.8), (30, 13.6), (50, 13.5), (86, 13.45), (120, 13.45), (199, 13.5)]
MAIN = [(0, 12.0), (40, 11.75), (86, 11.5), (120, 11.35), (160, 11.12), (199, 10.98)]
WL = table([(1.8, 0), (4, .26), (9, .9), (16, 1.95), (23, 3.05), (31, 4.35), (40, 5.75), (50, 7.05), (60, 8.1), (70, 8.8), (80, 9.2), (90, 9.36), (104, 9.36), (118, 9.25), (131, 8.9), (143, 8.25), (155, 7.3), (166, 6.15), (176, 4.85), (185, 3.45), (191, 2.35), (195, 1.45), (197, .85)])
TOP = table([(0, .1), (.8, .85), (2.2, 1.5), (4.5, 2.15), (8, 2.95), (12.5, 3.85), (18, 4.85), (25, 5.95), (33, 7.0), (42, 7.9), (52, 8.6), (63, 9.08), (75, 9.32), (86, 9.4), (104, 9.4), (118, 9.3), (131, 9.05), (143, 8.6), (155, 7.95), (166, 7.1), (175, 6.2), (183, 5.2), (190, 4.05), (195, 2.9), (198, 1.9), (199, 1.3)])
SOFT = table([(0, 0), (14, .04), (28, .16), (42, .4), (56, .68), (70, .9), (84, 1), (106, 1), (120, .93), (135, .72), (150, .42), (165, .16), (180, .04), (199, 0)])
VEE = table([(0, .72), (22, .78), (44, .72), (74, .6), (122, .62), (152, .78), (176, .8), (199, .6)])
HOLLOW = table([(0, 1.7), (12, 1.6), (28, 1.4), (48, 1.15), (70, 1.0), (199, 1.0)])
FR = [6.0, 8.2, 11, 15, 20, 26, 33, 41, 50, 60, 71, 82, 94, 106, 118, 130, 142, 152, 161, 169, 176, 182, 187.5, 192, 195]
form = types.FunctionType(m.section.__code__, {**m.__dict__, **{k: v for k, v in globals().items() if k.isupper()}})
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: form(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.03,
           stem=S_([(.9, 4.1), (2.0, 3.5), (4.4, 2.55), (6.93, 1.8), (9.2, 1.25), (11.6, .66), (14.25, 0)]),
           stern=S_([(6.75, 196.8), (7.3, 197.5), (8.2, 198.15), (9.4, 198.7), (10.98, 199.0), (13.5, 199.0)]),
           plan=[(0, 0), (.05, .15), (.15, .27), (.35, .42), (.7, .58), (1.2, .73), (1.9, .87), (2.7, .97), (3.6, 1.06), (4.5, 1.14)],
           space=1.0, f0=F0, base=-T0, k0=(.9/FT, 6.75/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.8, 15.4, 18.4, 21.8, 25.6, 30, 34.5, 39, 44, 49, 54.5, 60, 66, 72, 79, 86, 91, 96.5, 102, 108, 114, 120, 126, 131.5, 137, 142, 147, 152, 156.5, 160.5, 164.5, 168, 171.5, 174.5, 177.5, 180.5, 183.5, 186.4, 189, 191.4, 193.4, 194.8]
STERN = [3.4, 2.9, 2.45, 2.05, 1.7, 1.4, 1.1, .84, .6, .4, .24, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-97, 97, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 4.1), 196.8))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/18.73/T0), 'Cb %.3f' % (v/195/18.73/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-20, 20, 4) for y in np.linspace(-6, 4, 30))))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (98, 90, 75, 57, 40, 14, 10, -20, -48, -61, -80, -92, -97)])
