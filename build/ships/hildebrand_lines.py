"""KMS Hildebrand's lines (Remodeled): 252 m over all, 28.2 m across, floating at 8.45 m: a large cruiser after the O class, narrower and a little
shorter. She was never built and no body plan of her is known: her length is the one the game has always given her; her breadth, her draught, the
sheer and the cut of both her ends are read off the owner's pictures of her through a solved camera each, her body worked out as her navy drew its
big ships: a long fine entrance under a flared clipper bow, a flat floor amidships, sides nearly upright over the
water, twin rudders and three screws under a rounded stern. Metres: M turns them into the feet hullform.py is in;
frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 126.0; F = lambda z: BOW-z; DR = 8.45
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(119.6, 0), (110, 0), (-74, 0), (-81, .35), (-87, 1.45), (-92, 2.95), (-96, 4.1), (-101, 4.85), (-106, 5.35), (-111.2, 5.74), (-116.7, 6.13), (-120, 6.55), (-122.3, 7.1)])
DECK = fr([(126, 16.35), (119.6, 16.17), (110.9, 15.94), (101.6, 15.66), (93.4, 15.39), (85.5, 15.15), (77.7, 14.92), (70, 14.72), (54, 14.38), (37.6, 14.05), (15.5, 13.8), (-6.5, 13.65), (-54, 13.65), (-97, 13.72), (-126, 13.66)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .75, 1.5, 3.05, 5.3, 8.6 (her water line, near enough), 11.1, 13.1 m over her keel, and at her deck
ROWS = {
 117.2: (.28, .3, .34, .42, .5, .75, 1.5, 3.6), 113.8: (.5, .58, .68, .8, 1.05, 1.5, 2.5, 4.8), 109.8: (.7, .85, 1.0, 1.2, 1.55, 2.1, 3.15, 5.6), 104: (.95, 1.2, 1.55, 2.0, 2.55, 3.15, 4.3, 6.65), 98: (1.3, 1.7, 2.3, 2.9, 3.65, 4.35, 5.5, 7.6), 84: (2.1, 2.95, 4.1, 5.1, 6.2, 7.0, 8.25, 9.75),
 70: (3.3, 4.7, 6.15, 7.4, 8.6, 9.35, 10.35, 11.25), 50: (5.3, 7.3, 9.15, 10.4, 11.4, 11.85, 12.35, 12.6), 25: (8.4, 10.6, 12.2, 13.0, 13.45, 13.5, 13.5, 13.45), 0: (10.3, 12.3, 13.45, 13.95, 14.1, 14.08, 13.98, 13.85),
 -25: (7.9, 10.4, 12.3, 13.3, 13.65, 13.65, 13.55, 13.4), -50: (4.1, 6.8, 9.5, 11.2, 12.0, 12.2, 12.25, 12.15), -70: (1.7, 3.5, 6.5, 8.9, 10.3, 10.7, 10.85, 10.85), -84: (.8, 1.7, 4.2, 7.1, 8.8, 9.3, 9.6, 9.6), -93: (0, .75, 2.5, 5.6, 7.75, 8.35, 8.7, 8.75),
 -101.8: (0, 0, 0, 2.5, 6.0, 6.95, 7.5, 7.6), -108.8: (0, 0, 0, 0, 4.75, 5.6, 6.15, 6.25), -114.8: (0, 0, 0, 0, 3.2, 4.15, 4.75, 4.9), -119.2: (0, 0, 0, 0, 1.9, 2.9, 3.6, 3.8)}
LV = (.75, 1.5, 3.05, 5.3, 8.6, 11.1, 13.1)

def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -86: q += [(foot+.05, r[0]*.62)]
    else:
        nx = next((w for h, w in zip(LV, r) if h > foot+1.6 and w > 0), r[4])                       # (never fuller than her next line up, or she would swell and narrow again)
        q += [(foot+a, min(r[4]*b, nx*c)) for a, b, c in ((.22, .34, .42), (.75, .62, .72), (1.5, .82, .92)) if foot+a < 8.6-.35 and foot > 3]
    q += [(h, w) for h, w in zip(LV, r) if h > max(a for a, _ in q)+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 119.6), (1.5, 119.66), (4.3, 119.9), (7.05, 120.45), (8.45, 120.92), (10.2, 121.75), (12.5, 123.1), (14.3, 124.55), (15.5, 125.45), (16.35, 126.0)]],
         stern=[(h*M, F(z)) for h, z in [(7.1, -122.3), (7.5, -123.15), (8.8, -124.5), (10.9, -125.45), (12.4, -125.8), (13.66, -126.0)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 7.1*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 181, 188, 195, 201, 206, 211, 215.5, 220, 224, 228, 231, 234.5, 237.5, 240, 242, 244, F(-119.2)]
STERN = [3.4, 2.9, 2.4, 1.95, 1.55, 1.15, .82, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -120+240*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*240/400; wp += 2*L.half(z, 0)*240/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(122), L.sheer(-105), L.edge(44))
