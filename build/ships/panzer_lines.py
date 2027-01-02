"""The lines of the Panzerschiffe Admiral Graf Spee and Admiral Scheer: 186 m over all, 21.6 m through her
bulges, floating here at 7.95 m, as the two of them shared it. Her profile, both her ends, her deck's
outline, its sheer and the step down to her quarterdeck are read off the owner's pictures of them through solved cameras; her body is worked out: the bulge low on her side, the belt's hollow over it, the flare to her deck, and
the long cut-up of her keel aft. Metres: M turns them into the feet hullform.py is in; frames are metres
aft of the tip of her stem."""
from common import lerp
from kitship import table
from hullform import Broken, fair

M = 1/.3048; BOW = 93.0; F = lambda z: BOW-z; DR = 7.95; ZB = -55.0
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(90.6, 0), (80, 0), (-42, 0), (-47, .22), (-52, .85), (-57, 1.5), (-63, 1.95), (-70, 2.35), (-74, 2.85), (-76, 3.2), (-78.5, 3.95), (-81.5, 4.4), (-84.5, 4.95), (-87, 5.95), (-89, 6.9), (-91.0, 7.9)])
DECK = fr([(93, 14.35), (92, 14.3), (88, 14.15), (81, 14.05), (72, 13.85), (61.5, 13.55), (49.6, 13.29), (38, 12.99), (26, 12.82), (0, 12.75), (-19, 12.82), (-35, 12.85), (-53, 12.9), (-60, 12.9), (-93, 12.9)])
MAIN = fr([(93, 10.6), (0, 10.6), (-55, 10.6), (-62, 10.67), (-67, 10.83), (-75, 11.0), (-82, 11.21), (-87, 11.25), (-93, 11.27)])
k, d = table(KEEL), table(DECK)
WL = table([(-91, .46), (-89, .93), (-84, 1.97), (-79, 3.06), (-74, 3.94), (-68, 4.87), (-62, 5.69), (-55, 6.67), (-46, 7.9), (-34, 9.0), (-20, 9.75), (-8, 9.95), (7, 9.95), (17, 9.67), (26, 9.1), (34, 8.85), (47, 8.23), (57, 6.79), (66, 4.82), (74, 3.49), (81, 1.97), (87, .5)])
WD = table([(-91.7, 1.54), (-88.6, 2.63), (-86, 3.24), (-84, 3.67), (-79, 4.3), (-75, 4.85), (-71, 5.35), (-68, 5.66), (-65, 5.95), (-62, 6.25), (-58.7, 6.75), (-55, 7.35), (-48, 8.5), (-37.6, 9.49), (-33, 9.84), (-28.5, 10.04), (-18, 10.38), (0, 10.3), (17.7, 10.26), (21.4, 10.07), (28.7, 9.6), (41.7, 9.3), (47.7, 8.86), (53, 8.54), (58.4, 8.13), (63, 7.5), (67, 7.2), (73, 6.36), (78, 5.1), (81.4, 4.76), (84.5, 4.16), (87.3, 3.2), (90, 2.1), (91.5, 1.45)])      # at her quarterdeck aft
# half-breadths under water: at .6, 1.5, 3, 5.25 m over her keel; her water line and her deck are read off WL and WD
ROWS = {
 88: (.28, .3, .3, .3), 86: (.5, .58, .62, .66), 82: (.9, 1.2, 1.4, 1.55), 76: (1.5, 2.1, 2.55, 2.85), 70: (2.2, 3.05, 3.7, 4.05), 63: (3.0, 4.25, 5.15, 5.6), 56: (3.95, 5.5, 6.6, 7.1), 48: (4.8, 6.7, 7.95, 8.5), 38: (5.9, 7.9, 9.15, 9.6), 26: (6.9, 9.0, 9.95, 10.3),
 14: (7.3, 9.45, 10.3, 10.65), 0: (7.4, 9.5, 10.4, 10.75), -14: (6.7, 8.8, 9.95, 10.45), -26: (5.2, 7.35, 9.0, 9.8), -38: (3.7, 5.75, 7.6, 8.55), -48: (2.0, 4.0, 6.0, 7.2), -56: (0, 1.3, 4.1, 5.7), -62: (0, 0, 2.5, 4.5), -68: (0, 0, 1.2, 3.35), -74: (0, 0, 0, 2.3), -80: (0, 0, 0, .8), -85: (0, 0, 0, 0), -89: (0, 0, 0, 0)}
LV = (.6, 1.5, 3, 5.25, 7.95, 10.6)


def section(z):
    foot, top = k(F(z)), d(F(z)); w, e = WL(z), WD(z); r = ROWS[z]+(w, lerp(w, e, .45)); q = [(foot, .1)]
    if z < ZB: e += .22
    if z > -50: q += [(foot+.05, r[0]*.62)]
    q += [(h, b) for h, b in zip(LV, r) if h > foot+.3 and b > 0]+[(top, e)]
    return [(h*M, b*M) for h, b in q]


ENDS = [(7.9, -91.0), (8.5, -91.5), (9.3, -92.2), (10.2, -92.7), (11.15, -93.0), (12.9, -93.0)]
PLAN = [(0, 0), (.04, .2), (.12, .34), (.3, .5), (.6, .65), (1.0, .765), (1.6, .87), (2.4, .94), (3.3, .98), (4.2, 1.0)]
S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Broken(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK], main=[(a, b*M) for a, b in MAIN], brk=F(ZB), camber=.018,
           stem=[(h*M, F(z)) for h, z in [(0, 89.7), (.4, 90.75), (1.0, 91.4), (1.8, 91.75), (4.7, 92.1), (7.95, 92.42), (11, 92.72), (14.35, 93.0)]],
           stern=[(h*M, F(z)) for h, z in ENDS], plan=PLAN,
           space=1.0, f0=BOW, base=-DR, k0=(.02, 7.9*M), bar=.3)
STATIONS = [0, .3, .7, 1.2, 1.9, 2.8, 3.9, 5.2, 6.8, 8.6, 10.6, 12.8, 15.2, 18, 21, 24, 27.5, 31, 35, 39, 43.5, 48, 53, 58, 63, 68, 74, 80, 86, 92, 98, 104, 110, 116, 122, 128, 134, 139, 144, F(ZB), 154, 158, 162, 166, 170, 173, 176, 178.5, 180.5, F(-89)]
STERN = [3.6, 3.1, 2.6, 2.1, 1.7, 1.3, .95, .65, .42, .24, .12, .05, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -91+183*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*183/400; wp += 2*L.half(z, 0)*183/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(120)), 'deck', L.deck(0, 0), L.deck(0, 90), L.deck(0, -80))
