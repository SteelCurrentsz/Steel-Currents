"""KMS Beowulf's lines (Remodeled): 238 m over all, 25.8 m across, floating at 9.8 m. She was never built and no body
plan of her is known: her stem, her stern, the run of her deck and the breadth of it and of her waterline are off the
owner's five pictures of her, through the cameras solved for them; her body under the water is worked out between
those as her navy drew its big ships at the end: a flat floor amidships, sides nearly upright over the water, a broad
round stern over a single rudder. Metres: M turns them into the feet hullform.py is in; frames are metres aft of the
tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 119.0; F = lambda z: BOW-z; DR = 9.8
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(112.2, 0), (105, 0), (-92, 0), (-97.8, 0), (-98.2, .6), (-98.8, 1.9), (-99.5, 3.35), (-101.3, 4.7), (-102.9, 5.6), (-104.9, 6.25), (-108, 7.05), (-111.1, 7.85), (-113.5, 8.65), (-115.3, 9.55), (-116.6, 10.7)])
DECK = fr([(119, 17.5), (111, 17.05), (103.6, 16.68), (91.5, 16.2), (80, 15.72), (69, 15.38), (54, 15.06), (37, 14.79), (16.5, 14.55), (-4, 14.42), (-25, 14.4), (-50, 14.45), (-67, 14.55), (-78, 14.72), (-89, 15.02), (-100, 15.22), (-119, 15.28)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.75, 3.5, 6.1, 9.8 (her water line), 11.8, 14.2 m over her keel, and at her deck
ROWS = {
 111: (.18, .22, .27, .32, .67, 1.21, 2.25, 3.55),
 109: (0.29, 0.36, 0.45, 0.59, 1.08, 1.68, 2.76, 3.96),
 104: (0.52, 0.66, 0.85, 1.21, 2.15, 2.91, 4.12, 5.24),
 98: (0.75, 1.03, 1.41, 2, 3.18, 4.05, 5.35, 6.53),
 90: (0.99, 1.49, 2.19, 2.98, 4.31, 5.26, 6.63, 7.83),
 80: (1.45, 2.32, 3.4, 4.44, 5.93, 6.93, 8.26, 9.29),
 70: (2.33, 3.5, 4.66, 5.89, 7.38, 8.27, 9.41, 10.17),
 55: (4.24, 5.8, 7.07, 8.25, 9.47, 10.06, 10.83, 11.2),
 40: (6.65, 8.36, 9.5, 10.22, 11.02, 11.35, 11.73, 11.87),
 20: (9.14, 10.72, 11.72, 12.21, 12.5, 12.53, 12.45, 12.36),
 0: (9.95, 11.51, 12.44, 12.83, 12.87, 12.87, 12.73, 12.58),
 -20: (9.47, 11.11, 12.14, 12.58, 12.68, 12.58, 12.34, 12.19),
 -45: (6.87, 8.95, 10.4, 11.4, 11.8, 11.8, 11.7, 11.65),
 -65: (3.37, 5.2, 7.02, 9.06, 10.27, 10.52, 10.57, 10.57),
 -80: (1.6, 2.8, 5.0, 7.6, 8.9, 9.2, 9.35, 9.37),
 -90: (.65, 1.3, 3.2, 5.95, 7.35, 7.7, 7.92, 7.94),
 -98: (.4, .42, 1.05, 4.3, 6.1, 6.6, 6.9, 6.96),
 -105: (0, 0, 0, 0, 4.7, 5.3, 5.5, 5.53),
 -111: (0, 0, 0, 0, 3.1, 3.9, 4.26, 4.28),
 -115: (0, 0, 0, 0, .7, 2.1, 2.95, 3.11)}
LV = (.8, 1.75, 3.5, 6.1, 9.8, 11.8, 14.2)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -94: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 111.9), (.25, 112.2), (4.3, 112.4), (7.6, 112.75), (9.8, 113.35), (10.8, 113.75), (12.2, 114.4), (13.65, 115.5), (15.3, 117.15), (16.6, 118.3), (17.5, 119.0)]],
         stern=[(h*M, F(z)) for h, z in [(10.7, -116.5), (11.6, -117.4), (12.6, -117.95), (13.7, -118.3), (14.6, -118.42), (15.28, -118.45)]],
         plan=[(0, 0), (.05, .2), (.15, .33), (.45, .46), (.95, .64), (1.45, .755), (2.45, .915), (3.45, 1.0)], nose=[(0, 0), (.4, 1.6), (1.2, 2.3), (2.5, 1.9), (4.5, 1.0), (7.5, 0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 10.7*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 180, 186, 191, 196, 200.5, 205, 209, 213, 217, 220.5, 224, 227, 230, 232.5, F(-115)]
STERN = [3.0, 2.6, 2.2, 1.8, 1.45, 1.1, .8, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -116+229*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*229/400; wp += 2*L.half(z, 0)*229/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(116), L.sheer(-100), L.edge(44))
