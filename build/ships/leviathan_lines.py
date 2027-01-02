"""HMS Leviathan's lines (Remodeled): 210 m over all, 23.6 m across, floating at 7.4 m. She is an invented ship: her raked
stem and the forefoot under it, the run of her deck, its breadth and that of her waterline, her flat transom, the deadwood
cut up before her rudder are off the owner's five pictures of her, through the cameras solved for them; her body under
the water is worked out between those on the practice of her navy's cruisers of the forties. Metres: M turns them into the
feet hullform.py is in; frames are metres aft of the tip of her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 105.0; F = lambda z: BOW-z; DR = 7.4
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(103.5, 0), (95, 0), (-78, 0), (-83.6, 0), (-84.1, .55), (-84.8, 1.15), (-86.0, 1.7), (-87.5, 1.95), (-89.5, 2.2), (-91, 2.75), (-92.6, 3.3), (-94.0, 4.4), (-95, 5.3), (-97.3, 5.8), (-100, 6.35), (-104, 7.1)])
DECK = fr([(105, 16.15), (98, 15.75), (91, 15.35), (84, 15.0), (75, 14.68), (65, 14.4), (55, 14.25), (40, 14.2), (20, 14.25), (0, 14.35), (-23, 14.45), (-40, 14.58), (-60, 14.65), (-80, 14.72), (-95, 14.8), (-105, 14.87)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .8, 1.75, 3.2, 5.0, 6.3, 7.4 (her water line), 9.2 m over her keel, and at her deck
LV = (.8, 1.75, 3.2, 5.0, 6.3, 7.4, 9.2)
ROWS = {
 101.5: (.16, .17, .18, .2, .25, .35, .8, 2.3),
 98: (0.24, 0.26, 0.3, 0.37, 0.45, 0.56, 1.07, 2.89),
 94: (0.36, 0.41, 0.47, 0.58, 0.68, 0.82, 1.5, 3.62),
 89: (0.51, 0.63, 0.78, 0.94, 1.09, 1.29, 2.17, 4.57),
 82: (0.73, 1, 1.37, 1.73, 1.96, 2.19, 3.19, 5.66),
 75: (1.09, 1.59, 2.19, 2.78, 3.1, 3.33, 4.37, 6.7),
 67: (1.74, 2.56, 3.48, 4.17, 4.49, 4.72, 5.68, 7.78),
 58: (3.15, 4.41, 5.07, 5.74, 6.02, 6.21, 7.02, 8.92),
 48: (5.13, 6.3, 6.85, 7.42, 7.61, 7.75, 8.38, 9.91),
 37: (7.5, 8.33, 8.72, 9.01, 9.1, 9.15, 9.49, 10.65),
 25: (9.17, 9.72, 9.97, 10.11, 10.16, 10.16, 10.4, 11.23),
 12: (10.29, 10.72, 10.89, 10.99, 11.06, 11.12, 11.18, 11.6),
 -2: (10.64, 11.03, 11.2, 11.3, 11.37, 11.43, 11.46, 11.76),
 -16: (10.28, 10.72, 10.94, 11.08, 11.16, 11.23, 11.33, 11.67),
 -29: (9.07, 9.72, 10.07, 10.4, 10.52, 10.6, 10.8, 11.32),
 -41: (7.6, 8.6, 9.15, 9.5, 9.62, 9.7, 10.01, 10.83),
 -52: (6.0, 7.55, 8.35, 8.75, 8.9, 9.0, 9.3, 10.28),
 -62: (3.4, 5.4, 6.95, 7.7, 7.97, 8.12, 8.52, 9.5),
 -70: (1.1, 2.9, 5.2, 6.6, 7.05, 7.28, 7.72, 8.71),
 -76: (.35, 1.2, 3.75, 5.5, 6.2, 6.55, 7.0, 8.04),
 -80.6: (.3, .6, 2.3, 4.5, 5.5, 6.0, 6.45, 7.48),
 -86: (0, 0, .5, 2.85, 4.5, 5.2, 5.7, 6.72),
 -91.5: (0, 0, 0, 1.0, 3.2, 4.5, 5.05, 5.88),
 -94.5: (0, 0, 0, 0.1, 2.3, 3.95, 4.62, 5.44),
 -97: (0, 0, 0, 0, 1.6, 3.55, 4.25, 5.07),
 -101: (0, 0, 0, 0, 0, 2.75, 3.6, 4.41),
 -103.4: (0, 0, 0, 0, 0, 2.1, 3.05, 4)}


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -68: q += [(foot+.3, max(.24, min(1.0, r[0]*.3)))]                    # her bar keel's fairing, then a floor that rises a little to a hard bilge
    if -60 < z < 62: q += [(foot+.5, r[0]*.72)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 103.5), (.15, 103.8), (.9, 103.85), (2.2, 103.42), (3.6, 103.0), (4.2, 103.02), (7.4, 103.58), (11.3, 104.2), (16.15, 105.0)]],
         stern=[(h*M, F(z)) for h, z in [(6.95, -104.1), (7.25, -104.42), (8.0, -104.5), (10.0, -104.54), (13.0, -104.58), (14.87, -104.6)]],
         plan=[(0, .0), (.02, .97), (.06, .985), (.2, .99), (.6, 1.0), (1.3, 1.0)],     # her transom is flat from corner to corner
         space=1.0, f0=BOW, base=-DR, k0=(.02, 7.1*M), bar=.3)
STATIONS = [0, .35, .8, 1.4, 2.2, 3.1, 4.2, 5.6, 7.2, 9.0, 11, 13.4, 16, 19, 22.5, 26, 30, 34.5, 39, 44, 49, 54, 59, 64.5, 70, 76, 82, 88, 95, 102, 109, 116, 123, 130, 137, 144, 151, 157, 163, 168, 173, 177, 181, 184, 185.6, 186.3, 187.2, 188.4, 190, 192, 194.3, 196.5, 199, 202, 205, F(-102.9)]
STERN = [1.15, .9, .6, .3, .1, .06, .02, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -103.4+206*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*206/400; wp += 2*L.half(z, 0)*206/400
    print('tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(-10, -DR+h/10) for h in range(140)), 'deck', L.sheer(0), L.sheer(100), L.sheer(-100), L.edge(44))
