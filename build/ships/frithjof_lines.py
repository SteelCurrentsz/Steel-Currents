"""KMS Frithjof's lines (Remodeled): 240 m over all, 30.2 m across, floating at 10.5 m. She was never built and no body
plan of her is known: her raked clipper stem, her round stern, the run of her deck and the breadth of it and of her
waterline are off the owner's five pictures of her, through the cameras solved for them; her body under the water is
worked out between those after the Scharnhorst's, whose hull hers is carried on from: a flat floor amidships, sides
nearly upright, a long skeg for her middle shaft and a pair of rudders under a flat run aft. Metres: M turns them into
the feet hullform.py is in; frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 120.0; F = lambda z: BOW-z; DR = 10.5
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(112.1, 0), (104, 0), (-61, 0), (-66, .25), (-72, 1.1), (-78, 2.35), (-84, 3.6), (-90, 4.6), (-96, 5.4), (-102, 6.1), (-107, 6.7), (-111.5, 7.45), (-114.6, 8.5), (-116.2, 9.5)])
DECK = fr([(120, 18.3), (112, 17.6), (106, 17.0), (100, 16.65), (95, 16.35), (82, 15.75), (72, 15.25), (55, 14.85), (38, 14.45), (20, 14.35), (0, 14.3), (-20, 14.3), (-40, 14.35), (-57, 14.55), (-67, 14.75), (-78, 15.0), (-100, 15.25), (-120, 15.4)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.75, 3.5, 6.1, 8.5, 10.5 (her water line), 12.5 m over her keel, and at her deck
ROWS = {
 110.5: (.28, .34, .4, .45, .55, .8, 1.75, 3.85), 107: (.42, .52, .62, .72, .85, 1.15, 2.3, 4.75), 103: (.58, .74, .9, 1.05, 1.25, 1.65, 2.95, 5.55), 98: (.78, 1.02, 1.3, 1.6, 1.95, 2.45, 3.8, 6.4), 91: (1.1, 1.5, 2.0, 2.6, 3.1, 3.7, 5.05, 7.5), 83: (1.6, 2.3, 3.15, 4.1, 4.75, 5.4, 6.65, 8.8),
 75: (2.3, 3.4, 4.6, 5.8, 6.55, 7.2, 8.3, 10.0), 66: (3.5, 5.1, 6.7, 8.1, 8.8, 9.35, 10.2, 11.15), 56: (5.4, 7.45, 9.2, 10.5, 11.05, 11.35, 11.75, 12.05), 45: (7.9, 10.1, 11.6, 12.5, 12.8, 12.9, 12.95, 12.9), 32: (10.5, 12.6, 13.6, 14.05, 14.15, 14.15, 14.0, 13.7), 18: (12.5, 14.0, 14.65, 14.85, 14.88, 14.85, 14.65, 14.3),
 2: (13.3, 14.55, 15.05, 15.1, 15.1, 15.08, 14.95, 14.65), -14: (12.7, 14.15, 14.95, 15.1, 15.1, 15.08, 14.95, 14.68), -28: (10.6, 12.6, 14.1, 14.7, 14.85, 14.85, 14.75, 14.55), -40: (7.7, 10.1, 12.4, 13.7, 14.05, 14.12, 14.15, 14.12), -52: (4.7, 7.1, 10.1, 12.1, 12.7, 12.9, 13.15, 13.35),
 -64: (1.9, 3.7, 7.1, 10.0, 11.0, 11.35, 11.7, 12.05), -74: (0, .7, 3.7, 7.5, 9.1, 9.65, 10.05, 10.5), -83: (0, 0, .4, 4.3, 7.1, 7.95, 8.5, 9.1), -91: (0, 0, 0, 1.5, 5.4, 6.55, 7.2, 7.85), -99: (0, 0, 0, .3, 3.6, 5.2, 5.95, 6.65), -106: (0, 0, 0, 0, 1.9, 3.85, 4.75, 5.4), -111.5: (0, 0, 0, 0, .8, 2.5, 3.5, 4.1), -115.4: (0, 0, 0, 0, 0, .95, 2.2, 2.85)}
LV = (.8, 1.75, 3.5, 6.1, 8.5, 10.5, 12.5)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -68: q += [(foot+.05, r[0]*.66)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 111.85), (.3, 112.15), (2.75, 112.5), (5.5, 112.85), (8.1, 113.5), (10.45, 114.4), (12.6, 115.6), (14.7, 117.2), (16.6, 118.85), (18.3, 120.0)]],
         stern=[(h*M, F(z)) for h, z in [(9.5, -116.2), (10.45, -117.6), (11.5, -118.55), (12.6, -119.2), (14.0, -119.7), (15.4, -120.0)]],
         plan=[(0, 0), (.04, .15), (.12, .26), (.3, .4), (.6, .53), (1.0, .65), (1.7, .78), (2.7, .88), (4.0, .95), (5.2, .985), (6.2, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 9.5*M), bar=.4)
STATIONS = [0, .35, .8, 1.4, 2.2, 3.1, 4.2, 5.6, 7.2, 9.0, 11, 13.4, 16, 19, 22.5, 26, 30, 34.5, 39, 44, 49, 54, 59, 64.5, 70, 76, 82, 88, 95, 102, 109, 116, 123, 130, 137, 144, 151, 158, 165, 172, 179, 185, 191, 196, 200, 204, 208, 212, 216, 219.5, 223, 226, 229, 231.5, 234, F(-115.4)]
STERN = [4.4, 3.8, 3.2, 2.7, 2.2, 1.75, 1.35, 1.0, .7, .45, .25, .1, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -117+231*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*231/400; wp += 2*L.half(z, 0)*231/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(116), L.sheer(-100), L.edge(44))
