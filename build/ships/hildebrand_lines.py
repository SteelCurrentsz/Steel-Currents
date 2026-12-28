"""KMS Hildebrand's lines: 252 m over all, 28.2 m across, floating at 9 m: a large cruiser after the O class, as deep and
narrower. She was never built and no body plan of her is known: her length, her beam, her draught, the
sheer and the cut of both her ends the ones the game has always given her, her body worked out as her navy drew its
big ships: a long fine entrance under a flared clipper bow, a flat floor amidships, sides nearly upright over the
water, twin rudders and three screws under a rounded stern. Metres: M turns them into the feet hullform.py is in;
frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 126.0; F = lambda z: BOW-z; DR = 9.0
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(119.6, 0), (110, 0), (-88, 0), (-92, .5), (-95.5, 1.6), (-99, 3.4), (-102.5, 4.9), (-106, 5.6), (-110, 6.0), (-114, 6.4), (-117, 6.9), (-119.6, 7.8), (-121.4, 9.0), (-122.8, 10.6)])
DECK = fr([(126, 16.1), (118, 15.7), (110, 15.35), (98, 14.95), (84, 14.5), (68, 14.05), (48, 13.6), (28, 13.45), (-60, 13.45), (-95, 13.5), (-126, 13.7)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .75, 1.5, 3, 5.25, 8.2 (her water line), 10.5, 13.5 m over her keel, and at her deck
ROWS = {
 118: (.28, .3, .34, .42, .56, .9, 1.65, 3.4), 114.5: (.45, .5, .62, .8, 1.1, 1.55, 2.6, 4.6), 111: (.6, .75, .95, 1.2, 1.6, 2.2, 3.3, 5.3), 105: (.95, 1.2, 1.6, 2.05, 2.75, 3.4, 4.7, 6.55), 95: (1.4, 2.0, 2.85, 3.65, 4.65, 5.35, 6.7, 8.2), 85: (2.0, 2.95, 4.1, 5.2, 6.55, 7.35, 8.6, 9.75),
 70: (3.5, 4.85, 6.4, 7.7, 9.2, 9.95, 10.95, 11.6), 50: (5.8, 7.7, 9.6, 10.85, 11.75, 12.1, 12.6, 12.8), 25: (9.1, 11.0, 12.6, 13.3, 13.6, 13.65, 13.6, 13.55), 0: (10.4, 12.4, 13.45, 13.95, 14.1, 14.05, 13.95, 13.85),
 -25: (6.9, 9.5, 11.9, 13.0, 13.5, 13.5, 13.4, 13.35), -50: (3.5, 6.1, 8.9, 10.9, 11.9, 12.05, 12.1, 12.05), -70: (1.7, 3.2, 6.1, 8.6, 10.2, 10.55, 10.7, 10.7), -85: (.7, 1.6, 4.1, 6.9, 8.85, 9.2, 9.4, 9.4), -93: (0, .6, 2.6, 5.5, 7.85, 8.3, 8.55, 8.6),
 -104: (0, 0, 0, 1.6, 5.9, 6.6, 6.85, 6.9), -111: (0, 0, 0, 0, 4.2, 4.95, 5.35, 5.45), -116: (0, 0, 0, 0, 2.6, 3.7, 4.25, 4.4), -119.4: (0, 0, 0, 0, 0, 2.3, 3.2, 3.5)}
LV = (.75, 1.5, 3, 5.2, 9, 11, 12.6)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -86: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 119.3), (.4, 119.7), (1.4, 120.0), (3.5, 120.3), (6, 120.6), (9.0, 121.2), (11, 122.2), (13, 123.6), (14.8, 125.1), (16.1, 126.0)]],
         stern=[(h*M, F(z)) for h, z in [(10.6, -122.8), (11.4, -124.0), (12.2, -124.9), (13.0, -125.6), (13.7, -126.0)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 10.6*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 181, 188, 195, 201, 206, 211, 215.5, 220, 224, 228, 231, 234.5, 237.5, 240, 242, 244, F(-119.4)]
STERN = [3.4, 2.9, 2.4, 1.95, 1.55, 1.15, .82, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -120+240*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*240/400; wp += 2*L.half(z, 0)*240/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(122), L.sheer(-105), L.edge(44))
