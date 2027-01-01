"""Richelieu's lines, drawn for the game: her published sizes (247.85 m over all, 33 m in the beam, 9.7 m of draught) and, between
them, her waterline, deck's edge, stem, stern and sheer as they were read off the owner's three pictures of her (1 Jan 2027) through a
camera solved for each. Her weather deck is three: the forecastle's from her stem to abreast her bridge, one higher from there to her
after turrets, the quarterdeck's one lower. Her side goes up and down with it in a step at each place.

Metres here: a frame is a metre, frame 0 at the tip of her stem, and heights are taken from her keel, 9.7 m under her waterline."""
from hullform import Stepped, FT
from kitship import table

T0, F0 = 9.7, 123.94
BRK, STEP = -83.3, 6.2                                                                 # where her side steps: down to the quarterdeck, up to the deck her bridge stands on
e_ = .02
inv = lambda rows: sorted((F0-z, v) for z, v in rows)
DECK = [(f, v+T0) for f, v in inv([(123.94, 8.25), (121, 8.02), (115, 7.72), (106, 7.45), (94, 7.25), (80, 7.02), (64, 6.78), (48, 6.55), (30, 6.42), (STEP+e_, 6.4), (STEP-e_, 8.7), (-10, 8.66), (-45, 8.62), (BRK+e_, 8.66), (BRK-e_, 6.65), (-95, 6.22), (-106, 5.9), (-116, 5.68), (-124.2, 5.6)])]
OVER = [(f, v+T0) for f, v in inv([(123.94, 8.25), (121, 8.02), (115, 7.72), (106, 7.45), (94, 7.28), (80, 7.2), (60, 7.35), (40, 7.85), (20, 8.4), (0, 8.68), (-40, 8.7), (-70, 8.68), (-84, 8.3), (-96, 7.1), (-106, 6.2), (-114, 5.75), (-124.2, 5.6)])]
KEEL = [(f, v+T0) for f, v in inv([(118.3, -9.7), (-66, -9.7), (-72, -9.45), (-79, -8.6), (-87, -7.3), (-95, -6.1), (-103, -5.1), (-110, -4.3), (-115.5, -3.55), (-119, -2.75), (-121.4, -1.75), (-122.4, -1.05)])]
WL = table(inv([(120.48, 0), (118, .12), (114, .42), (107.6, 1.05), (101, 2.0), (94, 3.2), (87, 4.55), (79.3, 6.0), (71.4, 7.45), (63, 8.95), (54.4, 10.55), (45, 12.1), (35, 13.5), (24, 14.9), (12.6, 15.9), (0, 16.4), (-12, 16.5), (-28, 16.4), (-40, 15.9), (-52, 15.0), (-64, 13.8), (-75, 12.4), (-84, 11.2), (-92, 10.0), (-99, 8.8), (-105.6, 7.4), (-111.5, 5.8), (-117, 3.9), (-120, 2.5), (-122.4, .9)]))
TOP = table(inv([(123.94, .12), (122.6, 1.35), (121.4, 2.25), (119.4, 3.35), (116.4, 4.45), (112, 5.5), (105, 6.5), (98, 7.35), (90, 8.35), (81, 9.55), (72, 10.8), (65, 11.85), (56.5, 13.15), (47, 14.45), (37, 15.4), (26, 16.05), (14, 16.4), (0, 16.5), (-15, 16.5), (-32, 16.3), (-42, 15.85), (-54, 14.95), (-65, 13.9), (-75, 12.8), (-83, 11.95), (-88, 11.75), (-95, 11.25), (-102.7, 10.45), (-109, 9.4), (-114, 8.2), (-118.5, 6.4), (-121.3, 4.75), (-122.6, 3.7)]))
SOFT = table(inv([(123, 0), (110, .03), (95, .12), (80, .28), (62, .55), (45, .8), (28, .96), (12, 1), (-25, 1), (-42, .93), (-58, .72), (-74, .42), (-90, .2), (-106, .1), (-123, 0)]))        # how full a section is: 0 a V, 1 her midship section
VEE = table(inv([(124, .72), (104, .82), (84, .86), (40, .8), (-40, .85), (-80, .95), (-104, .8), (-123, .6)]))
HOLLOW = table(inv([(124, 2.2), (112, 1.9), (98, 1.5), (78, 1.2), (50, 1.0), (-124, 1.0)]))
FR = [F0-z for z in (118.2, 116, 112, 107.6, 102, 96, 89, 81, 72, 63, 53, 42, 31, 20, 10, 0, -9, -19, -30, -42, -53, -63, -72, -79.5, -87.5, -93, -98, -104, -109.5, -114, -117.5, -120)]
M = lambda rows: [(a, b/FT) for a, b in rows]


def section(f):
    k, d = table(KEEL)(f), table(DECK)(f); w, t = WL(f), TOP(f); m, e, r = SOFT(f), VEE(f), HOLLOW(f); out = []
    for u in (0, .012, .03, .06, .1, .17, .26, .37, .5, .64, .78, .9, 1.0):
        b = (1-m)*u**e+m*(1-(1-u)**4.6)**(1/2.8); out.append((k+(T0-k)*u, max(.16, w*b)))
    for v in (1.0, 2.0, 3.2, 4.5, 5.8): out.append((T0+v, w+(t-w)*(min(1, v/(min(d-T0, 8.4)-.02))**r*.7+min(1, v/(d-T0))*.3)))
    return [(h/FT, b/FT) for h, b in out if h < d-.12]+[(d/FT, t/FT)]


S = {f: section(f) for f in FR}
S_ = lambda rows: [((h+T0)/FT, F0-z) for h, z in rows]
L = Stepped(S, over=M(OVER), keel=M(KEEL), deck=M(DECK),
         stem=S_([(-9.7, 118.4), (-7.6, 119.1), (-5.35, 119.72), (-3.4, 120.06), (-1.5, 120.3), (0, 120.48), (1.33, 120.68), (2.9, 121.05), (4.2, 121.5), (5.6, 122.05), (6.8, 122.62), (7.6, 123.3), (8.25, 123.94)]),
         stern=S_([(-1.05, -122.35), (-.4, -122.85), (.4, -123.3), (1.4, -123.68), (2.6, -123.9), (4.0, -124.0), (5.6, -123.94)]),
         plan=[(0, 0), (.05, .22), (.15, .38), (.35, .55), (.7, .72), (1.2, .85), (1.9, .95), (2.8, 1.01), (3.9, 1.06)],
         space=1.0, f0=F0, base=-T0, k0=(0.0, (T0-1.05)/FT), bar=.2)
STATIONS = [.0, .25, .6, 1.0, 1.5, 2.1, 2.8, 3.6, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.4, 28, 32, 36, 40.5, 45, 50, 55, 60, 65, 70, 76, 82, 88, 94, 100, 106, 112, F0-STEP-e_, F0-STEP+e_, 122, 128, 134, 140, 146, 152, 158, 164, 170, 176, 182, 187, 192, 197, 202, F0-BRK-e_, F0-BRK+e_, 211, 215, 219, 223, 227, 230.5, 233.5, 236.5, 239, 241.5, 243.9]
STERN = [3.2, 2.7, 2.25, 1.85, 1.5, 1.2, .92, .68, .48, .31, .18, .08, .025, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-121, 118, 1.0)
    for z in zs:
        ys = np.linspace(-T0, 0, 40); k = L.k(min(max(L.f(z), 5.6), 246.2))*FT-T0; A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/33/T0), 'Cp %.3f' % (v/max(A)/240)); print([round(L.edge(z), 2) for z in range(-123, 124, 8)]); print([round(L.sheer(z), 2) for z in range(-123, 124, 8)])
