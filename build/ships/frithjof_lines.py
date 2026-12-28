"""KMS Frithjof's lines: 240 m over all, 29.2 m across, floating at 8.8 m. She was never built and no body plan of
her is known: her outline, her sheer and the cut of both her ends are the ones the game has always given her, her
body is worked out as her navy drew its big ships at the end: the swell of the forefoot, a flat floor amidships,
sides nearly upright over the water, a raked transom of a stern over twin rudders and three screws. Metres: M turns them into the feet
hullform.py is in; frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 120.0; F = lambda z: BOW-z; DR = 8.8
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(112.3, 0), (104, 0), (-84, 0), (-88, .35), (-92, 1.3), (-96, 2.9), (-99.5, 4.75), (-103, 6.05), (-108, 6.6), (-112, 7.1), (-114.6, 8.0), (-116.4, 9.4), (-117.6, 11.0)])
DECK = fr([(120, 18.0), (113, 17.35), (104, 16.6), (95, 15.95), (86, 15.45), (76, 15.05), (64, 14.75), (48, 14.45), (30, 14.3), (-60, 14.3), (-90, 14.5), (-120, 14.95)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .7, 1.5, 3, 5.3, 8.5 (her water line), 10.5, 13.3 m over her keel, and at her deck
ROWS = {
 110.6: (.42, .5, .56, .52, .52, .82, 1.8, 3.2), 107: (.62, .78, .85, .8, .8, 1.2, 2.3, 3.95), 103: (.95, 1.25, 1.45, 1.5, 1.6, 2.05, 3.3, 5.0), 97: (1.3, 1.85, 2.2, 2.4, 2.65, 3.15, 4.45, 6.15), 89: (1.8, 2.7, 3.4, 3.85, 4.4, 5.0, 6.3, 7.75), 80: (2.5, 3.95, 5.0, 5.7, 6.4, 7.0, 8.15, 9.3),
 69: (3.8, 5.85, 7.3, 8.2, 8.9, 9.4, 10.2, 10.9), 55: (6.0, 8.4, 9.9, 10.75, 11.3, 11.6, 12.0, 12.3), 40: (8.5, 10.7, 12.05, 12.8, 13.15, 13.25, 13.35, 13.45), 20: (10.9, 12.7, 13.75, 14.2, 14.35, 14.4, 14.35, 14.3), 0: (11.6, 13.3, 14.2, 14.55, 14.6, 14.6, 14.55, 14.5),
 -20: (10.6, 12.6, 13.7, 14.2, 14.4, 14.4, 14.3, 14.2), -45: (6.6, 9.4, 11.5, 12.5, 12.95, 13.05, 13.0, 12.95), -65: (3.0, 5.4, 8.3, 10.2, 11.0, 11.2, 11.2, 11.15), -80: (1.2, 2.5, 5.2, 8.0, 9.2, 9.5, 9.55, 9.5), -90: (0, .6, 2.6, 6.0, 7.75, 8.2, 8.35, 8.35),
 -98: (0, 0, 0, 2.2, 6.2, 6.85, 7.1, 7.15), -105: (0, 0, 0, 0, 4.6, 5.45, 5.8, 5.9), -111: (0, 0, 0, 0, 2.7, 4.0, 4.55, 4.7), -115: (0, 0, 0, 0, 0, 2.35, 3.35, 3.6)}
LV = (.7, 1.5, 3, 5.2, 8.8, 11, 13.4)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -88: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 111.9), (.4, 112.3), (1.4, 112.7), (3.5, 113.0), (6, 113.35), (8.8, 114.0), (10.6, 114.9), (12.4, 116.1), (14.4, 117.6), (16.4, 119.0), (18.0, 120.0)]],
         stern=[(h*M, F(z)) for h, z in [(11.0, -117.6), (12.0, -118.5), (13.0, -119.2), (14.0, -119.7), (14.95, -120.0)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 11.0*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 180, 186, 191, 196, 200.5, 205, 209, 213, 217, 220.5, 224, 227, 230, 232.5, F(-115)]
STERN = [3.0, 2.6, 2.2, 1.8, 1.45, 1.1, .8, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -116+229*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*229/400; wp += 2*L.half(z, 0)*229/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(116), L.sheer(-100), L.edge(44))
