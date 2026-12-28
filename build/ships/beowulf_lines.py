"""KMS Beowulf's lines: 238 m over all, 25.8 m across, floating at 8.5 m. She was never built and no body plan of
her is known: her outline, her sheer and the cut of both her ends are the ones the game has always given her, her
body is worked out as her navy drew its big ships at the end: the swell of the forefoot, a flat floor amidships,
sides nearly upright over the water, a round stern over a single rudder. Metres: M turns them into the feet
hullform.py is in; frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 119.0; F = lambda z: BOW-z; DR = 8.5
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(111.8, 0), (105, 0), (-86, 0), (-92, .25), (-96, 1.6), (-99, 3.9), (-102, 5.7), (-106, 7.0), (-110, 8.0), (-113.5, 9.4), (-116, 11.5), (-117.4, 13.2)])
DECK = fr([(119, 17.5), (112, 17.15), (104, 16.8), (96, 16.35), (88, 15.9), (80, 15.45), (70, 15.05), (58, 14.8), (45, 14.7), (0, 14.65), (-60, 14.7), (-90, 14.85), (-119, 15.1)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .7, 1.5, 3, 5.3, 8.5 (her water line), 10.5, 13.3 m over her keel, and at her deck
ROWS = {
 111: (.22, .26, .29, .3, .46, .95, 2.05, 3.65), 109: (.38, .44, .48, .5, .8, 1.25, 2.4, 4.25), 104: (.62, .76, .88, 1.05, 1.62, 2.2, 3.5, 5.35), 98: (.88, 1.18, 1.5, 1.88, 2.62, 3.3, 4.7, 6.45), 90: (1.2, 1.75, 2.45, 3.1, 4.05, 4.85, 6.3, 7.75), 80: (1.7, 2.65, 3.65, 4.65, 5.85, 6.75, 8.1, 9.15),
 70: (2.4, 3.75, 5.05, 6.2, 7.45, 8.25, 9.3, 10.1), 55: (4.0, 5.75, 7.3, 8.4, 9.45, 9.95, 10.7, 11.15), 40: (5.9, 7.85, 9.35, 10.3, 11.0, 11.35, 11.75, 11.95), 20: (8.0, 10.0, 11.35, 12.15, 12.4, 12.48, 12.5, 12.5), 0: (8.6, 10.6, 11.95, 12.75, 12.88, 12.88, 12.8, 12.75),
 -20: (7.9, 10.2, 11.7, 12.5, 12.65, 12.62, 12.55, 12.5), -45: (4.6, 7.35, 9.75, 11.1, 11.6, 11.7, 11.7, 11.7), -65: (2.1, 3.9, 6.7, 9.0, 10.05, 10.3, 10.45, 10.5), -80: (.95, 1.8, 3.9, 6.8, 8.4, 8.75, 9.0, 9.1), -90: (.4, .85, 1.95, 4.7, 6.95, 7.4, 7.7, 7.85),
 -98: (0, 0, 0, 1.8, 5.35, 5.95, 6.35, 6.5), -105: (0, 0, 0, 0, 3.35, 4.5, 5.05, 5.25), -111: (0, 0, 0, 0, .7, 2.65, 3.7, 3.95), -115: (0, 0, 0, 0, 0, .2, 2.05, 2.5)}
LV = (.7, 1.5, 3, 5.3, 8.5, 10.5, 13.3)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -88: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 111.0), (.4, 111.8), (1.4, 112.2), (3.5, 112.45), (6, 112.7), (8.5, 113.15), (10.5, 114.0), (12.5, 115.2), (14.5, 116.6), (16.2, 117.9), (17.5, 119.0)]],
         stern=[(h*M, F(z)) for h, z in [(13.2, -117.4), (13.7, -118.1), (14.2, -118.55), (14.7, -118.85), (15.1, -119.0)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 13.2*M), bar=.34)
STATIONS = [0, .3, .7, 1.3, 2.1, 3.1, 4.3, 5.8, 7.5, 9.5, 11.8, 14.4, 17.2, 20.5, 24, 28, 32.5, 37, 42, 47, 52, 58, 64, 70, 76, 83, 90, 97, 104, 111, 118, 125, 132, 139, 146, 153, 160, 167, 174, 180, 186, 191, 196, 200.5, 205, 209, 213, 217, 220.5, 224, 227, 230, 232.5, F(-115)]
STERN = [3.0, 2.6, 2.2, 1.8, 1.45, 1.1, .8, .55, .33, .16, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -116+229*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*229/400; wp += 2*L.half(z, 0)*229/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(116), L.sheer(-100), L.edge(44))
