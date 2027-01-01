"""HMS Tiger's lines: the battlecruiser of 1914, as if she had been taken in hand and rebuilt in the 1930s with the Renown and
the Warspite. Her profile and her sheer are off the scaled side views of her drawn for the damage she took at Jutland, the break of her
forecastle and her turrets off two drawings of her rebuilt; no body plan of her is to be had here, so her sections are filled out for the game
to her published size (704 ft over all, 90 ft 6 in broad, 32 ft 5 in deep, 28,500 tons), with the shallow bulges the
rebuilt ships were given laid on outside, square-shouldered as the Warspite's.

A frame is a foot, frame 0 the foremost point of her stem; heights are feet over her keel. She is plated to her
forecastle deck forward of her aftermost 6-inch gun, and to her upper deck, a deck lower, abaft it. From that corner her forecastle deck runs in on
either side to a blunt point before X turret: that shape is off TZoli's drawing of her rebuilt (AFT and WALL in tiger.py)."""
import math
from hullform import Broken, FT
from kitship import table

T0F, F0 = 32.42, 352; BRK = F0+32.2/FT
T0 = T0F*FT
KEEL = [(14, .6), (17, .12), (21, 0), (616, 0), (624, 2.2), (634, 5.2), (647, 8.4), (660, 12.0), (671, 16.2), (680, 20.4), (687, 24.0), (693, 27.4), (698.6, 31.4)]
DECK = [(0, 63.4), (40, 62.2), (90, 60.7), (150, 59.2), (220, 58.0), (300, 57.5), (420, 57.3), (704, 57.3)]
MAIN = [(0, 54.6), (90, 52.0), (150, 50.6), (220, 49.6), (300, 49.1), (420, 48.9), (568, 48.9), (640, 49.2), (704, 49.9)]
WL = table([(.6, 0), (10, 1.3), (20, 3.1), (35, 6.1), (55, 10.4), (80, 15.8), (105, 20.2), (130, 24.8), (160, 30.2), (190, 35.4), (220, 40.2), (250, 44.6), (280, 47.7), (310, 49.0), (340, 49.2), (420, 49.2), (450, 48.5), (480, 46.8), (510, 44.2), (540, 40.7), (568, 36.8), (595, 32.2), (620, 27.0), (642, 21.6), (660, 16.6), (675, 11.8), (687, 7.2), (694, 3.8), (698.4, 1.0), (700.2, 0), (704, 0)])
PLAIN = table([(0, 99), (196, 99), (212, 39.6), (240, 42.0), (270, 43.9), (300, 44.9), (340, 45.2), (420, 45.2), (460, 44.4), (500, 42.4), (520, 41.1), (536, 40.2), (552, 99), (704, 99)])
SIDE = table([(0, .3), (10, 3.4), (22, 7.2), (38, 11.8), (55, 16.2), (80, 21.8), (105, 26.4), (130, 30.4), (160, 34.6), (190, 38.0), (220, 40.8), (250, 42.9), (280, 44.4), (310, 45.0), (340, 45.2), (420, 45.2), (460, 44.7), (500, 43.1), (540, 40.6), (568, 38.2), (600, 34.6), (630, 30.0), (655, 24.9), (675, 19.4), (688, 14.4), (697, 9.2), (702.6, 3.6), (704, .6)])
FORE = table([(0, .5), (4, 1.7), (10, 5.2), (22, 10.4), (38, 15.9), (55, 20.8), (80, 26.6), (105, 31.0), (130, 34.4), (160, 37.6), (190, 40.0), (220, 41.9), (250, 43.3), (280, 44.4), (310, 45.0), (340, 45.2), (420, 45.2), (460, 44.7), (500, 43.1), (540, 40.6), (568, 38.2), (704, 38.2)])
SOFT = table([(0, 0), (40, .04), (80, .14), (120, .34), (160, .58), (200, .76), (240, .92), (280, 1), (430, 1), (470, .86), (510, .64), (550, .4), (590, .24), (630, .08), (704, 0)])
VEE = table([(0, .6), (60, .66), (140, .6), (240, .45), (430, .45), (520, .55), (600, .66), (660, .6), (704, .55)])
FR = [18, 23, 31, 41, 54, 70, 90, 112, 137, 164, 192, 222, 252, 282, 318, 360, 402, 440, 474, 506, 536, 564, 590, 614, 634, 651, 665, 677, 686, 693]


LEDGE = (T0F+2.3, T0F+4.7)                                                               # the flat ledge along the top of her bulge: its foot and its head, two hard folds from end to end


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w, m, e = WL(f), SOFT(f), VEE(f); p = min(w, PLAIN(f)); g = w-p; s = SIDE(f); out = []; r = max(0, 1-f/160)
    for u in (0, .015, .04, .08, .14, .22, .32, .43, .55, .68, .82, 1.0):
        out.append((k+(T0F-k)*u, max(.45, p*((1-m)*u**e+m*(1-(1-u)**9)**.4)+g*max(0, 1-((max(0, .62-u))/.6)**2)**.8)))
    for h in sorted([T0F+(md-T0F)*v for v in (.05, .1, .3, .42, .56, .72, .87, 1.0)]+[LEDGE[0], LEDGE[1]]): v = (h-T0F)/(md-T0F); b = min(1, max(0, (LEDGE[1]-h)/(LEDGE[1]-LEDGE[0]))); out.append((h, p+(s-p)*v**(1+.7*r)+g*b))
    t = FORE(f) if f <= BRK+10 else s
    for v in (.3, .6, 1.0): out.append((md+(d-md)*v, s+(t-s)*v))
    return out


pi_ = math.pi
L = Broken({f: section(f) for f in FR}, keel=KEEL, deck=DECK, main=MAIN, brk=BRK, camber=.014,
           stem=[(.6, 14.0), (1.8, 9.6), (5, 5.0), (10, 2.2), (16, .7), (22, 0), (32.4, .3), (42, 1.3), (52, 2.4), (63.4, 3.6)],
           stern=[(31.4, 698.6), (33.0, 700.6), (35.4, 702.4), (38.6, 703.6), (42, 704), (46, 703.7), (49.9, 702.8), (57.3, 702.4)],
           plan=[(0, 0), (.3, .22), (1.0, .42), (2.4, .66), (4.6, .9), (7.6, 1.12), (12, 1.4)],
           space=FT, f0=F0, base=-T0, k0=(.6, 31.4), bar=.55, knots=[(.6, [(0, LEDGE[0]), (704, LEDGE[0])]), (.65, [(0, LEDGE[1]), (704, LEDGE[1])])])
# the bays her 6-inch look out of, her side cut away over each from her upper deck to her forecastle deck: metres ahead of amidships, aft end, fore end, the gun in it, and which way it lies
BAYS = [(-40.6, -32.2, -34.1, -1), (-11.2, -2.7, -9.3, 1), (-.6, 6.5, 1.3, 1), (9.4, 16.0, 11.7, 1), (20.4, 28.2, 22.3, 1)]
STATIONS = sorted({.0, .9, 2.2, 3.8, 5.6, 7.8, 10.4, 13.4, 17, 21, 26, 32, 39, 47, 56, 66, 78, 90, 104, 118, 134, 150, 168, 188, 208, 230, 252, 275, 300, 328, 356, 384, 410, 434, 456, 476, 496, 515, 530, 544, 557, 570, 583, 597, 610, 616, 623, 631, 640, 649, 657, 664, 671, 677, 683, 688} | {F0-z/FT for b in BAYS for z in b[:2]})
STERN = [12.5, 10.4, 8.4, 6.6, 5.2, 4.0, 3.0, 2.1, 1.4, .9, .5, .25, .09, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-106, 107, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 14), 698.6))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/30/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 20, 4) for y in np.linspace(-9, 4, 40))))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.main_y(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (106, 100, 80, 60, 52, 38, 20, 0, -30, -50, -65, -67, -72, -90, -103, -106)])
