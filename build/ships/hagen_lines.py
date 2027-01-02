"""KMS Hagen's lines (Remodeled): 256.4 m over all, 30.2 m across, floating at 8.95 m: the O-class battlecruiser as Plan Z sized
her. None was laid down and no body plan of one is known: her length, her beam and her draught are the design's, the
sheer and the cut of both her ends read off the owner's pictures of her through a solved camera each, her body worked out as her navy drew its
big ships: a long fine entrance under a flared clipper bow, a flat floor amidships, sides nearly upright over the
water, twin rudders and three screws under a rounded stern. Metres: M turns them into the feet hullform.py is in;
frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 128.2; F = lambda z: BOW-z; DR = 8.95
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(121.43, 0), (112, 0), (-76, 0), (-83, .35), (-89, 1.5), (-94, 3.1), (-98, 4.45), (-102, 5.25), (-106, 5.65), (-111, 6.1), (-115, 6.45), (-119, 6.8), (-122, 7.15), (-124.3, 7.65)])
DECK = fr([(128.2, 17.55), (121, 17.25), (112, 17.05), (103.6, 16.88), (94, 16.6), (85, 16.3), (70.6, 15.6), (64, 15.42), (47.6, 15.2), (28.7, 14.82), (15, 14.72), (-60, 14.72), (-95, 14.78), (-111, 14.8), (-128.2, 14.77)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.6, 3.25, 5.65, 9.1 (her water line, near enough), 11.6, 13.9 m over her keel, and at her deck
ROWS = {
 119.4: (.28, .3, .34, .42, .5, .75, 1.6, 3.6), 116: (.5, .58, .68, .8, 1.05, 1.5, 2.6, 4.9), 112: (.7, .85, 1.0, 1.2, 1.55, 2.1, 3.3, 5.7), 106: (1.0, 1.25, 1.6, 2.05, 2.6, 3.2, 4.5, 6.85), 100: (1.3, 1.7, 2.3, 2.95, 3.75, 4.45, 5.75, 7.9), 85: (2.1, 3.0, 4.2, 5.3, 6.45, 7.3, 8.65, 10.4),
 70: (3.4, 4.9, 6.45, 7.75, 9.0, 9.8, 10.95, 12.0), 50: (5.5, 7.6, 9.6, 11.0, 12.05, 12.55, 13.15, 13.4), 25: (8.8, 11.2, 13.0, 13.9, 14.35, 14.45, 14.45, 14.4), 0: (11.0, 13.2, 14.4, 14.95, 15.1, 15.08, 14.95, 14.8),
 -25: (8.6, 11.3, 13.4, 14.5, 14.85, 14.85, 14.75, 14.6), -50: (4.6, 7.5, 10.5, 12.4, 13.25, 13.45, 13.5, 13.4), -70: (1.8, 3.8, 7.1, 9.7, 11.25, 11.7, 11.9, 11.9), -85: (.85, 1.8, 4.5, 7.6, 9.4, 9.95, 10.25, 10.25), -95: (0, .75, 2.6, 5.9, 8.05, 8.7, 9.05, 9.1),
 -104: (0, 0, 0, 2.5, 6.0, 6.95, 7.5, 7.6), -111: (0, 0, 0, 0, 4.75, 5.6, 6.15, 6.25), -117: (0, 0, 0, 0, 3.2, 4.15, 4.75, 4.9), -121.4: (0, 0, 0, 0, 1.9, 2.9, 3.6, 3.8)}
LV = (.8, 1.6, 3.25, 5.65, 9.1, 11.6, 13.9)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -88: q += [(foot+.05, r[0]*.62)]
    else:
        nx = next((w for h, w in zip(LV, r) if h > foot+1.6 and w > 0), r[4])                       # (never fuller than her next line up, or she would swell and narrow again)
        q += [(foot+a, min(r[4]*b, nx*c)) for a, b, c in ((.22, .34, .42), (.75, .62, .72), (1.5, .82, .92)) if foot+a < 9.1-.35 and foot > 3]
    q += [(h, w) for h, w in zip(LV, r) if h > max(a for a, _ in q)+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 121.43), (1.5, 121.48), (3.3, 121.6), (5.6, 121.82), (7.7, 122.2), (8.95, 122.6), (10.9, 123.48), (13, 124.75), (15.3, 126.35), (16.5, 127.3), (17.55, 128.2)]],
         stern=[(h*M, F(z)) for h, z in [(7.65, -124.3), (8.3, -125.3), (9.2, -126.1), (11.2, -127.2), (13.15, -127.9), (14.77, -128.2)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 7.65*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 181, 188, 195, 201, 206, 211, 215.5, 220, 224, 228, 231.5, 235, 238, 241, 244, 246.5, F(-121.4)]
STERN = [3.4, 2.9, 2.4, 1.95, 1.55, 1.15, .82, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -122+244*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*244/400; wp += 2*L.half(z, 0)*244/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(124), L.sheer(-105), L.edge(44))
