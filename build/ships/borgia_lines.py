"""The Cesare Borgia's lines. She was never built, so they are drawn for the game on what her navy built and
drew: the raked cutter stem, the long forecastle deck broken down abreast the funnels and the round
stern are those of the Garibaldi off the US Navy's recognition plate of her (ONI 202, June 1943), the hull
drawn out to 215 m and 22 m for a third superfiring triple and a fourth, as the studies for the Costanzo
Ciano class grew hers; her sections are filled out to 16,500 tonnes full on 6.9 m.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
import types
import musashi_lines as m
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 6.9, 107.5, 116.5
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(7.2, 1.7), (8.0, .95), (9.4, .4), (11.2, .08), (13.6, 0), (175, 0), (180, .2), (186, .95), (192, 2.2), (198, 3.7), (204, 5.1), (209, 6.1), (212.4, 6.6), (213.8, 6.8)]
DECK = [(0, 16.3), (5, 16.0), (13, 15.55), (25, 15.05), (40, 14.65), (56, 14.4), (75, 14.25), (95, 14.15), (116.5, 14.1), (150, 14.0), (215, 14.0)]
MAIN = [(0, 12.9), (40, 12.2), (80, 11.75), (116.5, 11.6), (150, 11.5), (180, 11.5), (200, 11.55), (215, 11.6)]
WL = table([(5.3, 0), (7.5, .3), (12, 1.0), (18, 2.1), (25, 3.45), (33, 4.95), (43, 6.7), (54, 8.25), (65, 9.45), (76, 10.3), (87, 10.8), (98, 10.98), (120, 11.0), (136, 10.75), (150, 10.1), (163, 9.05), (175, 7.65), (186, 6.0), (195, 4.4), (203, 2.95), (209, 1.75), (213.6, .8)])
SIDE = table([(0, .1), (2, .8), (6, 1.85), (12, 3.2), (20, 4.75), (30, 6.35), (42, 7.95), (54, 9.2), (66, 10.1), (78, 10.7), (90, 10.95), (104, 11.0), (122, 11.0), (138, 10.8), (152, 10.25), (164, 9.4), (175, 8.35), (185, 7.15), (194, 5.9), (202, 4.65), (208, 3.6), (212, 2.75), (215, 1.9)])
TOP = table([(0, .14), (.8, 1.1), (2.2, 2.0), (5, 2.95), (9, 4.0), (13.5, 4.95), (19.5, 5.95), (27, 6.95), (36, 7.9), (46, 8.75), (57, 9.5), (68, 10.15), (79, 10.65), (91, 10.95), (104, 11.0), (122, 11.0), (138, 10.8), (152, 10.25), (164, 9.4), (175, 8.35), (185, 7.15), (194, 5.9), (202, 4.65), (208, 3.6), (212, 2.75), (215, 1.9)])
BULGE = table([(0, 0), (215, 0)])
SOFT = table([(0, 0), (16, .05), (32, .18), (48, .42), (62, .64), (78, .84), (92, .94), (118, .94), (134, .8), (150, .56), (166, .3), (182, .1), (198, .02), (215, 0)])
VEE = table([(0, .68), (22, .66), (45, .6), (75, .5), (130, .52), (155, .62), (178, .68), (198, .6), (215, .5)])
BULB = table([(0, 0), (215, 0)])
FR = [9.4, 11.5, 15, 20, 26, 34, 43, 53, 64, 76, 89, 102, 112, 116.5, 126, 137, 148, 159, 169, 178, 186, 193, 199, 204, 208.5]
form = types.FunctionType(m.section.__code__, {**m.__dict__, **{k: v for k, v in globals().items() if k.isupper()}})
section = lambda f: form(f)
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(1.7, 7.2), (2.8, 6.35), (4.4, 5.65), (6.9, 5.1), (8.6, 4.5), (10.4, 3.55), (12.2, 2.4), (14.0, 1.25), (15.4, .45), (16.3, 0)]),
           stern=S_([(6.8, 213.8), (7.5, 214.3), (8.6, 214.8), (10.0, 215.0), (11.6, 214.95), (14.0, 214.9)]),
           plan=[(0, 0), (.05, .15), (.15, .26), (.35, .4), (.7, .56), (1.2, .715), (1.9, .865), (2.6, .965), (3.4, 1.055), (4.2, 1.13)],
           space=1.0, f0=F0, base=-T0, k0=(1.7/FT, 6.8/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.6, 28.5, 33, 38, 43, 48, 54, 60, 66, 72, 78, 84, 90, 96, 102, 108, 112.5, 116.5, 121, 127, 133, 139, 145, 151, 157, 162.5, 168, 173, 177.5, 181.5, 185, 188.5, 192, 195, 198, 201, 203.6, 206, 208.2, 210, 211.4]
STERN = [2.9, 2.5, 2.1, 1.72, 1.4, 1.12, .86, .64, .46, .31, .2, .11, .05, .015, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-106, 101, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 7.2), 213.8))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/22/T0), 'Cb %.3f' % (v/209/22/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 10, 4) for y in np.linspace(-6, 7, 30))))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (106, 95, 80, 60, 50, 40, 30, 10, -8, -10, -45, -57, -70, -86, -100)])
