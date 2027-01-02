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
KEEL = fr([(112.2, 0), (105, 0), (-92, 0), (-97.4, .05), (-98.6, 1.3), (-99.6, 2.9), (-101.2, 4.6), (-103.2, 5.8), (-106.2, 6.85), (-109.6, 7.9), (-112.6, 8.7), (-115.3, 9.8), (-116.6, 10.9)])
DECK = fr([(119, 17.5), (111, 17.05), (103.6, 16.68), (91.5, 16.2), (80, 15.72), (69, 15.38), (54, 15.06), (37, 14.79), (16.5, 14.55), (-4, 14.42), (-25, 14.4), (-50, 14.45), (-67, 14.55), (-78, 14.72), (-89, 15.02), (-100, 15.22), (-119, 15.28)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.75, 3.5, 6.1, 9.8 (her water line), 11.8, 14.2 m over her keel, and at her deck
ROWS = {
 111: (.2, .25, .3, .36, .75, 1.35, 2.45, 3.85), 109: (.34, .42, .52, .68, 1.25, 1.95, 3.2, 4.6), 104: (.58, .74, .95, 1.35, 2.4, 3.25, 4.6, 5.85), 98: (.86, 1.18, 1.62, 2.3, 3.65, 4.65, 6.15, 7.5), 90: (1.2, 1.8, 2.65, 3.6, 5.2, 6.35, 8.0, 9.45), 80: (1.75, 2.8, 4.1, 5.35, 7.15, 8.35, 9.95, 11.2),
 70: (2.5, 3.95, 5.5, 6.95, 8.7, 9.75, 11.1, 12.0), 55: (4.1, 6.0, 7.8, 9.1, 10.45, 11.1, 11.95, 12.35), 40: (6.0, 8.1, 9.75, 10.8, 11.65, 12.0, 12.4, 12.55), 20: (8.1, 10.2, 11.6, 12.45, 12.75, 12.78, 12.7, 12.6), 0: (8.7, 10.8, 12.1, 12.85, 12.9, 12.9, 12.75, 12.6),
 -20: (8.1, 10.4, 11.85, 12.65, 12.75, 12.65, 12.4, 12.25), -45: (4.9, 7.7, 10.1, 11.4, 11.8, 11.8, 11.7, 11.65), -65: (2.3, 4.2, 7.0, 9.3, 10.55, 10.8, 10.85, 10.85), -80: (1.0, 2.0, 4.2, 7.0, 8.95, 9.25, 9.35, 9.35), -90: (.42, .95, 2.2, 4.9, 7.15, 7.75, 7.98, 8.0),
 -98: (.06, .1, .7, 2.4, 5.75, 6.55, 7.05, 7.15), -105: (0, 0, 0, .9, 4.3, 5.35, 5.95, 6.1), -111: (0, 0, 0, 0, 2.55, 3.85, 4.6, 4.75), -115: (0, 0, 0, 0, .4, 1.9, 2.85, 3.1)}
LV = (.8, 1.75, 3.5, 6.1, 9.8, 11.8, 14.2)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -94: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 111.9), (.25, 112.2), (4.3, 112.4), (7.6, 112.75), (9.8, 113.35), (10.8, 113.75), (12.2, 114.4), (13.65, 115.5), (15.3, 117.15), (16.6, 118.3), (17.5, 119.0)]],
         stern=[(h*M, F(z)) for h, z in [(10.9, -116.6), (11.6, -117.4), (12.6, -118.1), (13.7, -118.6), (14.6, -118.87), (15.28, -119.0)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 10.9*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 180, 186, 191, 196, 200.5, 205, 209, 213, 217, 220.5, 224, 227, 230, 232.5, F(-115)]
STERN = [3.0, 2.6, 2.2, 1.8, 1.45, 1.1, .8, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -116+229*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*229/400; wp += 2*L.half(z, 0)*229/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(116), L.sheer(-100), L.edge(44))
