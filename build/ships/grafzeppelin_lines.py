"""KMS Graf Zeppelin's lines to her upper deck, 6 m over the water, on which her sides stand flush to her flight deck
(grafzeppelin.py draws those): 262.5 m over all to the tip of her foredeck, the bulges she was fitted with in 1942 carrying her 32 m across, floating
at 8.5 m. After what is published of her: the clipper bow and round foot of her navy's big ships, a long fine entrance,
two rudders, four screws, a cruiser's round stern. Metres: M turns them into the feet hullform.py is in; frames are
metres aft of the tip of her stem at that deck."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 129.5; F = lambda z: BOW-z; DR = 8.5; UD = 6.0
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(122.5, 0), (110, 0), (-90, 0), (-94, .6), (-99, 1.5), (-104, 2.2), (-107.1, 2.75), (-109.4, 4.1), (-112, 4.7), (-116, 5.15), (-119.5, 5.45), (-122, 5.75), (-124, 6.2), (-126, 7.05), (-127.5, 8.4), (-128.5, 9.9), (-128.85, 10.7)])
DECK = fr([(129.5, 14.5), (0, 14.5), (-129.25, 14.5)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.7, 3.3, 5.5, 8.5 (her water line), 11, 14 m over her keel, and at her upper deck
ROWS = {
 118: (.4, .42, .45, .52, .72, 1.1, 2.4, 4.3), 114: (.7, .8, .9, 1.05, 1.4, 1.95, 3.5, 5.6), 108: (1.05, 1.3, 1.6, 1.9, 2.4, 3.05, 4.9, 7.0), 100: (1.5, 2.0, 2.6, 3.05, 3.75, 4.5, 6.5, 8.3), 91: (2.1, 2.9, 3.75, 4.5, 5.4, 6.2, 8.2, 9.7), 80: (3.0, 4.2, 5.5, 6.3, 7.3, 8.1, 10.0, 11.4),
 65: (4.7, 6.4, 8.0, 9.0, 9.9, 10.5, 11.8, 12.7), 45: (7.6, 9.6, 11.5, 12.8, 13.1, 12.95, 13.2, 13.5), 20: (10.6, 12.8, 14.6, 15.4, 15.4, 14.6, 13.95, 13.75), 0: (11.6, 13.7, 15.2, 15.95, 16.0, 15.1, 14.1, 13.85), -25: (10.4, 12.8, 14.6, 15.8, 15.9, 15.0, 14.1, 13.8),
 -50: (6.4, 9.0, 11.6, 13.4, 14.2, 13.9, 13.8, 14.0), -65: (3.6, 6.0, 8.9, 11.0, 12.3, 12.6, 13.4, 13.7), -80: (1.5, 3.0, 6.2, 8.6, 10.3, 11.1, 12.6, 13.1), -92: (.6, 1.3, 3.8, 6.4, 8.4, 9.5, 11.5, 12.2), -101: (0, .3, 1.9, 4.4, 6.9, 8.3, 10.5, 11.3),
 -109: (0, 0, 0, 1.0, 5.0, 6.9, 9.3, 10.3), -116: (0, 0, 0, .3, 4.5, 6.7, 8.6, 9.1), -122: (0, 0, 0, 0, 3.6, 5.9, 7.5, 7.8), -126.2: (0, 0, 0, 0, 2.0, 4.6, 6.2, 6.5)}
LV = (.8, 1.7, 3.3, 5.5, 8.7, 11.1, 13.2)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -94: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 121.9), (.4, 122.35), (1.4, 122.75), (3.5, 123.4), (6, 124.35), (8.5, 125.5), (11, 126.85), (13.2, 128.35), (14.5, 129.5)]],
         stern=[(h*M, F(z)) for h, z in [(10.7, -128.85), (11.3, -129.1), (12.2, -129.2), (13.4, -129.25), (14.5, -129.25)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 10.6*M), bar=.36)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 181, 188, 195, 201, 207, 212.5, 218, 223, 227.5, 232, 236, 240, 243.5, 246.5, 249.5, 252, F(-126.2)]
STERN = [2.9, 2.4, 1.95, 1.55, 1.15, .82, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -124+247*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*247/400; wp += 2*L.half(z, 0)*247/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.edge(44))
