"""Großer Kurfürst's lines: a ship drawn and never laid down. Her deck's outline, her waterline, her sheer
and the profile of both her ends are measured off the general arrangement of the H class (final design of
1939, side and plan; set against the navy's own sheet, "Schlachtschiff H", 1:500) and set to the figures of
the H-41 that followed it: 282 m over all, 39 m across, floating here at 11.1 m. Her body below the water is
worked out: the Scharnhorst's sections at the same share of her length, made her width, faired to 70,000
cubic metres. Metres: M turns them into the feet hullform.py is in; frames are metres aft of her stem."""
from kitship import table
from hullform import Form, fair
import scharnhorst_lines as sc

M = 1/.3048; BOW = 141.0; F = lambda z: BOW-z; DR = 11.1
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(131.4, 0), (120, 0), (-58, 0), (-66, .15), (-74, .7), (-82, 1.6), (-90, 2.8), (-98, 4.1), (-106, 5.5), (-113, 6.7), (-119, 7.45), (-125, 7.9), (-130, 8.3), (-134, 9.1), (-136.2, 10.1)])
DECK = fr([(141, 20.75), (136, 20.2), (125, 19.25), (107, 18.45), (90, 18.0), (71, 17.72), (45, 17.45), (10, 17.3), (-60, 17.3), (-110, 17.32), (-141, 17.45)])
k, d = table(KEEL), table(DECK)
EDGE = table(fr([(140.4, .5), (136, 2.75), (128.8, 4.75), (121.7, 6.35), (107.4, 9.4), (93, 12.25), (83, 14.35), (77, 15.35), (71.6, 15.95), (57.3, 17.15), (43, 18.2), (28.7, 19.05), (15, 19.45), (0, 19.5), (-25, 19.5), (-40, 19.25), (-50, 18.85), (-57, 18.4), (-64.3, 17.75), (-71.4, 16.95), (-78.6, 16.05), (-85.7, 15.05), (-92.9, 14.0), (-100, 12.85), (-107.2, 11.65), (-114.4, 10.4), (-121.5, 9.0), (-128.7, 7.25), (-133, 5.9), (-136, 4.7)]))
WL = table(fr([(132.9, .3), (128.8, 1.35), (121.7, 3.0), (107.4, 6.6), (93, 9.85), (83, 12.1), (71.6, 14.4), (57.3, 16.5), (43, 17.95), (28.7, 19.0), (15, 19.45), (0, 19.5), (-25, 19.5), (-40, 19.2), (-50, 18.75), (-57, 18.2), (-64.3, 17.45), (-71.4, 16.55), (-78.6, 15.35), (-85.7, 14.05), (-92.9, 12.7), (-100, 11.2), (-107.2, 9.6), (-114.4, 7.9), (-121.5, 5.9), (-128.7, 3.4), (-133, 1.7), (-136, .5)]))
KZ = sc.BOW/BOW
def share(t, z):
    """How wide a level of her body is against her waterline, off the Scharnhorst at the same share of her length."""
    f = sc.F(z*KZ*(.97 if z > 0 else 1)); return min(1.6, t(f)/max(.4, sc.WL(f)))
UP = DR/sc.DR
AT = [130.5, 127, 122.5, 117, 111, 104, 96, 88, 80, 72, 64, 55, 45, 34, 22, 9, -5, -18, -30, -41, -51, -61, -70, -78, -86, -93, -100, -107, -114, -120, -125.5, -130.5, -135]


def section(z):
    f = F(z); foot, top = k(f), d(f); w = WL(f); hi = lambda h: w+(EDGE(f)-w)*((h-DR)/(top-DR))**1.25
    if z > -78: q = [(foot, .15), (foot+.06, w*share(sc.FLOOR, z)), (.6, w*share(sc.HALF, z)), (2.45, w*share(sc.TWO, z)), (6.1, w*share(sc.FIVE, z)), (DR, w), (14.2, hi(14.2)), (top, EDGE(f))]
    else: q = [(foot, .15), (foot+.3, w*.36), (foot+1.0, w*.64), (foot+1.9, w*.84)]+[(h, v) for h, v in ((DR, w), (14.2, hi(14.2)), (top, EDGE(f))) if h > foot+2.4]
    return [(h*M, b*M) for h, b in q]


S = fair({F(z): section(z) for z in AT}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, F(z)) for h, z in [(0, 130.9), (.4, 131.5), (1.5, 131.8), (4, 132.1), (7, 132.6), (9.2, 133.1), (11.1, 133.8), (13, 135.0), (15, 136.6), (17, 138.3), (19, 139.9), (20.75, 141.0)]],
         stern=[(h*M, F(z)) for h, z in [(10.1, -136.2), (11.1, -138.0), (12.2, -139.2), (13.6, -140.1), (15.2, -140.7), (16.4, -140.95), (17.45, -141.0)]],
         plan=[(0, 0), (.03, .16), (.1, .27), (.25, .4), (.5, .53), (.9, .655), (1.5, .765), (2.4, .86), (3.7, .94), (4.8, .98), (5.95, 1.0)],
         space=1.0, f0=BOW, base=-DR, k0=(.02, 10.1*M), bar=.5)
STATIONS = [0, .4, .9, 1.6, 2.4, 3.4, 4.6, 6, 7.6, 9.4, 11.5, 14, 17, 20, 24, 28, 32, 36.5, 41, 46, 51, 56, 61, 66, 71, 77, 83, 89, 95, 101, 108, 115, 122, 130, 138, 146, 154, 162, 170, 177, 184, 190, 196, 202, 208, 213, 218, 223, 228, 233, 238, 242.5, 247, 251, 254.5, 258, 261, 264, 266.5, 269, 271, 273, 274.7, F(-135)]
STERN = [6.0, 5.3, 4.65, 4.05, 3.5, 3.0, 2.5, 2.05, 1.6, 1.2, .85, .55, .35, .2, .1, .04, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(500):
        z = -138+272*(i+.5)/500; a = 0
        for j in range(60): y = -DR+DR*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*DR/60*2
        v += a*272/500; wp += 2*L.half(z, 0)*272/500
    print('volume', round(v), 'waterplane', round(wp), 'beam', 2*L.half(0, 0), 'deck', L.sheer(0), L.sheer(139), L.edge(44))
