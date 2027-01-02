"""The Andrea Doria's lines as rebuilt. No body plan of her is to be had here, so they are worked out:
her deck's outline, her sheer, her stem's rake, the break of her deck abreast her after funnel and
where everything on her stands off the US Navy's recognition plate of her class of 1943 (ONI 202),
checked against photographs of her of 1943 and of her sister the Caio Duilio; her length, beam and
draught as published (186.9 m, 28.03 m, 9.4 m under her waterline here); her sections filled out to
29,000 tonnes at that draught, full amidships over the cylinders she was given against torpedoes, on the
long fine bow and the old round stern.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
import types
import musashi_lines as m
from hullform import Broken, FT
from kitship import table

T0, F0, BRK = 9.4, 93.45, 117.75
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(7.3, .9), (7.6, .35), (8.2, .1), (9.6, .02), (11.5, 0), (13.5, 0), (148, 0), (153, .15), (158, .4), (163, 1.0), (167, 1.9), (170, 3.1), (173, 4.7), (176, 6.0), (180, 7.1), (183, 8.15), (185, 8.95), (186.0, 9.3)]
DECK = [(0, 17.2), (4, 17.0), (10, 16.75), (18, 16.45), (28, 16.15), (40, 16.0), (52, 16.05), (70, 16.12), (95, 16.13), (117.75, 16.12), (150, 16.0), (186.9, 16.0)]
MAIN = [(0, 14.4), (40, 13.7), (80, 13.5), (117.75, 13.48), (150, 13.45), (186.9, 13.45)]
WL = table([(5.1, 0), (8, .32), (12, 1.05), (18, 2.3), (25, 3.95), (33, 5.8), (42, 7.75), (51, 9.4), (60, 10.8), (70, 12.1), (80, 13.1), (90, 13.75), (100, 14.0), (112, 14.0), (122, 13.75), (133, 13.15), (143, 12.2), (152, 10.95), (160, 9.5), (168, 7.7), (175, 5.8), (180, 4.1), (184, 2.5), (186.2, 1.3)])
SIDE = table([(0, .1), (2, .85), (6, 2.0), (12, 3.55), (20, 5.4), (30, 7.45), (42, 9.5), (54, 11.1), (66, 12.4), (78, 13.3), (90, 13.85), (102, 14.0), (114, 13.95), (117.75, 13.85), (128, 13.3), (139, 12.65), (148, 11.6), (156, 10.5), (164, 9.15), (171, 7.75), (178, 6.25), (183, 4.95), (186.9, 3.6)])
TOP = table([(0, .14), (.8, 1.05), (2.3, 2.1), (5, 2.8), (7.5, 3.2), (10, 3.95), (12, 4.45), (14.3, 5.0), (19, 6.0), (26, 7.3), (33.3, 8.4), (40.3, 9.35), (47.5, 10.2), (57, 11.2), (68, 12.2), (80, 13.1), (91, 13.7), (101, 13.97), (112, 13.98), (117.75, 13.82), (128, 13.3), (139, 12.6), (148, 11.6), (156, 10.5), (164, 9.15), (171, 7.75), (178, 6.25), (183, 4.95), (186.9, 3.6)])
BULGE = table([(0, 0), (186.9, 0)])
SOFT = table([(0, 0), (14, .08), (26, .26), (38, .5), (50, .72), (62, .88), (74, .97), (84, 1), (108, 1), (120, .93), (132, .76), (144, .52), (156, .3), (168, .14), (178, .04), (186.9, 0)])
VEE = table([(0, .6), (22, .56), (42, .5), (72, .42), (116, .42), (140, .5), (160, .56), (176, .5), (186.9, .5)])
BULB = table([(0, 0), (186.9, 0)])                          # her foot is sharp: the pictures show her stem run straight down to her keel
FR = [9.6, 11.5, 14.5, 19, 25, 32, 40, 48, 56, 64, 72, 82, 93, 104, 112, 117.75, 126, 135, 144, 152, 160, 167, 173, 178, 182]
form = types.FunctionType(m.section.__code__, {**m.__dict__, **{k: v for k, v in globals().items() if k.isupper()}})
section = lambda f: form(f)
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.014,
           stem=S_([(.9, 7.3), (3.0, 6.75), (5.0, 6.2), (7.2, 5.65), (9.4, 5.05), (11.0, 4.1), (12.6, 3.1), (14.2, 2.05), (15.8, .97), (17.2, 0)]),
           stern=S_([(9.3, 186.0), (9.9, 186.5), (10.8, 186.8), (11.8, 186.9), (13.45, 186.85), (16.0, 186.8)]),
           plan=[(0, 0), (.05, .13), (.15, .23), (.35, .35), (.7, .49), (1.2, .62), (2.0, .77), (3.0, .88), (4.4, .96), (6.0, 1.0), (8.0, 1.05)],
           space=1.0, f0=F0, base=-T0, k0=(.9/FT, 9.3/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.6, 6.8, 8.2, 10, 12, 14.4, 17, 20, 23.5, 27.5, 32, 37, 42, 47.5, 53, 59, 65, 71, 77, 83, 89, 95, 101, 107, 113, 117.75, 122, 127, 132, 137, 142, 146.5, 150.5, 154, 157, 160, 163, 166, 169, 172, 175, 177.5, 179.8, 181.8, 183.2]
STERN = [3.6, 3.1, 2.65, 2.2, 1.8, 1.45, 1.12, .84, .6, .4, .24, .13, .05, .01, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-92, 88, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 7.3), 186.0))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/28.03/T0), 'Cb %.3f' % (v/182/28.03/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 10, 4) for y in np.linspace(-8, 5, 30))))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (92, 84, 70, 50, 30, 10, -10, -24, -25, -45, -60, -75, -90)])
