"""The lines of the Panzerschiffe Admiral Graf Spee and Admiral Scheer: 186 m over all, 21.6 m through her
bulges, floating here at 7 m. Her profile, both her ends, her deck's outline and the step down to her
quarterdeck are off photographs of the Graf Spee (NH 81110, NH 80897, NH 81737) and her published profile and
plan; her body is worked out: the bulge low on her side, the belt's hollow over it, the flare to her deck, and
the long cut-up of her keel aft. Metres: M turns them into the feet hullform.py is in; frames are metres
aft of the tip of her stem."""
from kitship import table
from hullform import Broken, fair

M = 1/.3048; BOW = 93.0; F = lambda z: BOW-z; DR = 7.0; ZB = -57.0
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(91.4, 0), (80, 0), (-42, 0), (-47, .22), (-52, .85), (-57, 1.5), (-63, 1.85), (-70, 2.1), (-76, 2.75), (-81, 4.0), (-85.5, 5.3), (-89, 6.45), (-90.2, 6.95)])
DECK = fr([(93, 13.6), (86, 13.42), (76, 13.18), (64, 12.95), (50, 12.8), (34, 12.72), (0, 12.7), (-60, 12.7), (-93, 12.8)])
MAIN = fr([(93, 10.6), (0, 10.3), (-57, 10.3), (-75, 10.34), (-93, 10.45)])
k, d = table(KEEL), table(DECK)
# half-breadths: at .6, 1.5, 3, 5.25, 7 (her water line), 9.75 m over her keel, and at her deck
ROWS = {
 90: (.42, .5, .55, .6, .66, 1.0, 1.95), 86: (.85, 1.05, 1.2, 1.32, 1.45, 1.95, 3.05), 82: (1.2, 1.6, 1.9, 2.12, 2.35, 2.95, 4.15), 76: (1.75, 2.45, 3.0, 3.42, 3.7, 4.35, 5.5), 70: (2.4, 3.35, 4.15, 4.7, 4.95, 5.6, 6.65),
 63: (3.1, 4.4, 5.45, 6.1, 6.35, 6.9, 7.75), 56: (3.95, 5.5, 6.7, 7.4, 7.5, 7.95, 8.6), 48: (4.8, 6.7, 7.95, 8.6, 8.4, 8.75, 9.3), 38: (5.9, 7.9, 9.15, 9.7, 9.1, 9.4, 9.9), 26: (6.9, 9.0, 9.95, 10.4, 9.6, 9.85, 10.3),
 14: (7.3, 9.45, 10.3, 10.7, 9.85, 10.05, 10.5), 0: (7.4, 9.5, 10.4, 10.8, 9.95, 10.15, 10.6), -14: (6.7, 8.8, 9.95, 10.45, 9.7, 9.95, 10.4), -26: (5.2, 7.35, 9.0, 9.7, 9.2, 9.5, 9.95), -38: (3.7, 5.75, 7.6, 8.5, 8.4, 8.75, 9.25),
 -48: (2.0, 4.0, 6.0, 7.25, 7.5, 8.0, 8.5), -56: (0, 1.3, 4.3, 6.0, 6.6, 7.2, 7.75), -62: (0, 0, 3.0, 5.0, 5.8, 6.5, 7.05), -68: (0, 0, 1.7, 3.95, 4.95, 5.75, 6.3), -74: (0, 0, .5, 2.8, 4.0, 4.95, 5.5), -80: (0, 0, 0, 1.45, 2.85, 4.0, 4.6), -85: (0, 0, 0, 0, 1.75, 3.05, 3.7), -89: (0, 0, 0, 0, .7, 2.2, 2.9)}
LV = (.6, 1.5, 3, 5.25, 7, 9.75)


def section(z):
    foot, top = k(F(z)), d(F(z)); r = ROWS[z]; q = [(foot, .1)]
    if z > -50: q += [(foot+.05, r[0]*.62)]
    q += [(h, w) for h, w in zip(LV, r) if h > foot+.3 and w > 0]+[(top, r[6])]
    return [(h*M, b*M) for h, b in q]


def clipper():
    """The Admiral Scheer's lines after her refit of 1940: the same hull with a raked, flared bow drawn out over the water."""
    rows = dict(ROWS); rows.pop(90); rows[88] = (.45, .6, .7, .8, .92, 1.5, 2.9); rows[86] = (.75, .95, 1.1, 1.22, 1.38, 2.0, 3.5); rows[82] = (1.15, 1.55, 1.85, 2.08, 2.32, 3.05, 4.6); rows[76] = (1.75, 2.45, 3.0, 3.42, 3.7, 4.45, 5.75)
    dk = fr([(93, 14.5), (89, 14.15), (82, 13.7), (74, 13.3), (62, 12.95), (48, 12.78), (34, 12.72), (0, 12.7), (-60, 12.7), (-93, 12.8)]); d_ = table(dk)
    def sec(z): foot, top = k(F(z)), d_(F(z)); r = rows[z]; q = [(foot, .1)]+([(foot+.05, r[0]*.62)] if z > -50 else [])+[(h, w) for h, w in zip(LV, r) if h > foot+.3 and w > 0]+[(top, r[6])]; return [(h*M, b*M) for h, b in q]
    s = fair({F(z): sec(z) for z in rows}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in dk], along=.5, up=.4)
    return Broken(s, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in dk], main=[(a, b*M) for a, b in MAIN], brk=F(ZB), camber=.018,
           stem=[(h*M, F(z)) for h, z in [(0, 88.6), (.4, 89.4), (1.2, 89.85), (3, 90.1), (5.5, 90.3), (7, 90.5), (9, 90.95), (11, 91.6), (13, 92.4), (14.5, 93.0)]],
           stern=[(h*M, F(z)) for h, z in ENDS], plan=PLAN, space=1.0, f0=BOW, base=-DR, k0=(.02, 6.95*M), bar=.3)


ENDS = [(6.95, -90.3), (7.5, -91.2), (8.3, -91.95), (9.3, -92.5), (10.4, -92.85), (12.8, -93.0)]
PLAN = [(0, 0), (.04, .2), (.12, .34), (.3, .5), (.6, .65), (1.0, .765), (1.6, .87), (2.4, .94), (3.3, .98), (4.2, 1.0)]
S = fair({F(z): section(z) for z in ROWS}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Broken(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK], main=[(a, b*M) for a, b in MAIN], brk=F(ZB), camber=.018,
           stem=[(h*M, F(z)) for h, z in [(0, 90.2), (.4, 91.0), (1.2, 91.45), (3, 91.75), (5.5, 91.95), (7, 92.1), (9, 92.35), (11.5, 92.72), (13.6, 93.0)]],
           stern=[(h*M, F(z)) for h, z in ENDS], plan=PLAN,
           space=1.0, f0=BOW, base=-DR, k0=(.02, 6.95*M), bar=.3)
STATIONS = [0, .3, .7, 1.2, 1.9, 2.8, 3.9, 5.2, 6.8, 8.6, 10.6, 12.8, 15.2, 18, 21, 24, 27.5, 31, 35, 39, 43.5, 48, 53, 58, 63, 68, 74, 80, 86, 92, 98, 104, 110, 116, 122, 128, 134, 139, 144, F(ZB), 154, 158, 162, 166, 170, 173, 176, 178.5, 180.5, F(-89)]
STERN = [3.6, 3.1, 2.6, 2.1, 1.7, 1.3, .95, .65, .42, .24, .12, .05, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(400):
        z = -91+183*(i+.5)/400; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*183/400; wp += 2*L.half(z, 0)*183/400
    print('volume', round(v), 'waterplane', round(wp), 'beam', max(2*L.half(0, -DR+h/10) for h in range(120)), 'deck', L.deck(0, 0), L.deck(0, 90), L.deck(0, -80))
