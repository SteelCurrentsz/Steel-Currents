"""KMS Admiral Hipper's lines as she was after her Atlantic bow of 1939: 205.9 m over all, 21.3 m across,
floating at 7.2 m. Her deck's outline, her sheer and both her ends are off photographs of her (Bundesarchiv
DVM 10 Bild-23-63-24, Bild 101I-757-0037N-26A) and her published plan; her body is worked out: the slight
swell of her forefoot, the bulge that dies into her side a little over the water, the cut-up of her keel
before the rudder. Metres: M turns them into the feet hullform.py is in; frames are metres aft of the tip of
her stem."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 102.95; F = lambda z: BOW-z; DR = 7.2
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(98.6, 0), (90, 0), (-60, 0), (-67, .15), (-73, .8), (-78, 2.2), (-82, 3.7), (-86, 4.75), (-91, 5.45), (-95.5, 6.15), (-99, 6.95), (-100.2, 7.35)])
DECK = fr([(102.95, 15.45), (98, 14.9), (91, 14.25), (83, 13.75), (74, 13.35), (62, 13.05), (48, 12.88), (30, 12.8), (-60, 12.8), (-80, 12.86), (-102.95, 13.05)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .7, 1.5, 3, 5.2, 7.2 (her water line), 9, 11.2 m over her keel, and at her deck
ROWS = {
 98: (.42, .62, .62, .5, .42, .55, 1.05, 2.3), 94: (.7, 1.05, 1.1, 1.0, 1.05, 1.3, 1.95, 3.3), 90: (.85, 1.4, 1.55, 1.6, 1.75, 2.05, 2.75, 4.05), 85: (1.05, 1.8, 2.15, 2.4, 2.65, 3.0, 3.7, 4.9), 80: (1.25, 2.2, 2.8, 3.2, 3.55, 3.95, 4.6, 5.75), 74: (1.45, 2.75, 3.6, 4.2, 4.6, 5.0, 5.65, 6.6),
 68: (1.7, 3.35, 4.5, 5.2, 5.6, 5.95, 6.6, 7.4), 60: (2.2, 4.3, 5.7, 6.5, 6.85, 7.05, 7.6, 8.25), 50: (2.9, 5.5, 7.05, 7.85, 8.05, 8.15, 8.55, 9.05), 40: (3.9, 6.6, 8.15, 8.95, 9.0, 8.95, 9.25, 9.65), 28: (5.0, 7.6, 9.1, 9.85, 9.8, 9.5, 9.75, 10.1), 14: (5.7, 8.3, 9.65, 10.35, 10.3, 9.8, 10.0, 10.3),
 0: (5.9, 8.5, 9.9, 10.6, 10.55, 9.95, 10.1, 10.4), -14: (5.4, 8.1, 9.6, 10.4, 10.4, 9.9, 10.05, 10.35), -28: (4.1, 6.9, 8.9, 9.95, 10.0, 9.6, 9.8, 10.1), -40: (2.7, 5.2, 7.7, 9.2, 9.35, 9.1, 9.4, 9.7), -50: (1.5, 3.5, 6.2, 8.3, 8.6, 8.55, 8.95, 9.3),
 -60: (.7, 1.9, 4.4, 7.1, 7.75, 7.8, 8.3, 8.65), -68: (.3, .9, 2.7, 5.9, 6.95, 7.15, 7.65, 8.0), -75: (0, .1, 1.4, 4.5, 6.05, 6.45, 6.95, 7.3), -82: (0, 0, 0, 2.6, 4.95, 5.6, 6.15, 6.5), -89: (0, 0, 0, 0, 3.4, 4.5, 5.15, 5.55), -95: (0, 0, 0, 0, 1.75, 3.2, 4.0, 4.45), -99: (0, 0, 0, 0, .5, 1.95, 2.95, 3.4)}
LV = (.7, 1.5, 3, 5.2, 7.2, 9, 11.2)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -62: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.25 and w > 0]+[(top, r[7])]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 97.9), (.4, 98.6), (1.3, 98.95), (3, 99.1), (5, 99.35), (7.2, 99.85), (9, 100.5), (11.2, 101.35), (13.3, 102.15), (15.45, 102.95)]],
         stern=[(h*M, F(z)) for h, z in [(7.35, -100.2), (8.0, -101.1), (8.9, -101.8), (10.0, -102.35), (11.4, -102.75), (13.05, -102.95)]],
         plan=[(0, 0), (.04, .19), (.12, .32), (.3, .47), (.6, .61), (1.0, .72), (1.7, .84), (2.6, .925), (3.6, .975), (4.6, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 7.35*M), bar=.32)
STATIONS = [0, .3, .7, 1.2, 1.9, 2.8, 3.9, 5.2, 6.8, 8.6, 10.6, 12.8, 15.2, 18, 21, 24.5, 28, 32, 36, 40.5, 45, 50, 55, 60, 65, 71, 77, 83, 89, 95, 101, 107, 113, 119, 125, 131, 137, 143, 148, 153, 158, 163, 167.5, 172, 176, 180, 184, 187.5, 191, 194, 197, 199.5, F(-99)]
STERN = [3.8, 3.3, 2.8, 2.3, 1.85, 1.45, 1.1, .78, .5, .3, .15, .06, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -100+200*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*200/400; wp += 2*L.half(z, 0)*200/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(120)), 'deck', L.sheer(0), L.sheer(100), L.sheer(-80), L.edge(44))
