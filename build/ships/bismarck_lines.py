"""KMS Bismarck's lines: her deck's outline, her sheer and both her ends off the plate of
her class in the United States Navy's recognition book of August 1942 (ONI 204), her length,
beam, depth, draught and the places of her turrets off her builders' figures. Her body below
the water is worked out: faired through her beam, her flat of bottom and the waterplane,
midship section and displacement on record, and the shape of her bow and her counter in the
photographs of her in dock in July 1940. Abaft her mainmast her deck was drawn again on
30 December 2026, off a picture from over her that the owner supplied: one even curve in to a narrow, rounded stern. Metres: M turns them into the feet hullform.py is
in. On 2 January 2027 her deck's edge, the rise of her floor, her bilge and her forefoot were corrected to the owner's pictures from straight above, ahead and astern.
Frames are metres aft of the tip of her stem; her own frame numbers are metres forward
of her after perpendicular, z = frame - 121."""
from kitship import table
from hullform import Form, fair

M = 1/.3048; BOW = 125.25; F = lambda z: BOW-z                                     # her frame here at a place along her
fr = lambda rows: [(F(z), v) for z, v in sorted(rows, reverse=True)]
KEEL = fr([(119.6, 0), (110, 0), (-68, 0), (-73, .16), (-78, .7), (-84, 1.95), (-90, 3.45), (-96, 4.9), (-102, 6.1), (-108, 7.0), (-114, 7.75), (-118, 8.5), (-119.4, 8.85)])
DECK = fr([(125.25, 18.25), (121, 17.75), (117.2, 17.35), (108, 16.62), (95.6, 16.0), (83.5, 15.62), (72, 15.49), (60, 15.37), (45, 15.28), (30, 15.23), (0, 15.26), (-25, 15.43), (-47, 15.72), (-58, 15.95), (-69.5, 16.2), (-81, 16.4), (-93, 16.74), (-105, 17.05), (-117.5, 17.35), (-125.25, 17.5)])
k, d = table(KEEL), table(DECK)
# half-breadths along her at a height over her keel
EDGE = table(fr([(124.7, .55), (121.9, 1.42), (119.1, 2.2), (113.6, 3.6), (108, 4.85), (99.7, 6.65), (91.4, 8.35), (83, 9.98), (74.8, 11.5), (66.4, 13.0), (58, 14.4), (49.8, 15.55), (41.5, 16.45), (33, 17.15), (25, 17.62), (16, 17.92), (6, 18.0), (-16, 18.0), (-30, 17.8), (-41.6, 16.85), (-53.4, 15.75), (-65.2, 14.5), (-77, 12.9), (-85, 11.65), (-92.5, 10.4), (-99.7, 9.2), (-106.5, 7.9), (-112.3, 6.65), (-117.2, 5.3)]))
HIGH = table(fr([(120.5, .75), (113.6, 1.95), (108, 2.95), (99.7, 4.55), (91.4, 6.35), (83, 8.35), (74.8, 10.35), (66.4, 12.2), (58, 13.95), (49.8, 15.3), (41.5, 16.35), (33, 17.12), (25, 17.62), (16, 17.92), (6, 18.0), (-16, 18.0), (-30, 17.8), (-41.6, 16.85), (-53.4, 15.6), (-65.2, 14.25), (-77, 12.5), (-85, 11.1), (-92.5, 9.7), (-99.7, 8.3), (-106.5, 6.75), (-112.3, 5.25), (-117.2, 3.7)]))
WL = table(fr([(120.5, 0.1), (113.6, 1.05), (108, 2.0), (99.7, 3.4), (91.4, 5.15), (83, 7.2), (74.8, 9.4), (66.4, 11.55), (58, 13.5), (49.8, 15.05), (41.5, 16.25), (33, 17.08), (25, 17.62), (16, 17.92), (6, 18.0), (-16, 18.0), (-30, 17.75), (-41.6, 16.7), (-53.4, 15.35), (-65.2, 13.75), (-77, 11.75), (-85, 10.1), (-92.5, 8.45), (-99.7, 6.7), (-106.5, 4.95), (-112.3, 3.3), (-117.2, 1.7)]))
FIVE = table(fr([(120.5, 0.12), (113.6, 0.85), (108, 1.6), (99.7, 2.9), (91.4, 4.6), (83, 6.5), (74.8, 8.6), (66.4, 10.8), (58, 12.85), (49.8, 14.6), (41.5, 15.95), (33, 16.95), (25, 17.57), (16, 17.9), (6, 18.0), (-16, 17.95), (-30, 17.5), (-41.6, 16.1), (-53.4, 14.2), (-65.2, 11.7), (-77, 8.8), (-85, 6.5), (-92, 4.4)]))
TWO = table(fr([(120.5, 0.12), (113.6, 0.68), (108, 1.3), (99.7, 2.45), (91.4, 3.9), (83, 5.8), (74.8, 7.8), (66.4, 9.95), (58, 12.05), (49.8, 13.95), (41.5, 15.45), (33, 16.6), (25, 17.3), (16, 17.68), (6, 17.8), (-16, 17.7), (-30, 16.9), (-41.6, 15.3), (-53.4, 12.9), (-65.2, 9.8), (-77, 5.8), (-84, 3.2)]))
HALF = table(fr([(120.5, 0.12), (113.6, 0.5), (108, 0.95), (99.7, 1.75), (91.4, 2.8), (83, 4.4), (74.8, 6.3), (66.4, 8.4), (58, 10.6), (49.8, 12.6), (41.5, 14.3), (33, 15.6), (25, 16.4), (16, 16.85), (6, 17.0), (-16, 16.8), (-30, 15.6), (-41.6, 13.5), (-53.4, 10.6), (-65.2, 7.2), (-74, 4.0)]))
FLOOR = table(fr([(120.5, 0.1), (108, 0.5), (99.7, 1.0), (83, 2.7), (66.4, 6.2), (49.8, 10.6), (33, 13.6), (16, 15.0), (6, 15.2), (-16, 15.0), (-30, 13.4), (-41.6, 11.0), (-53.4, 7.8), (-65.2, 4.2), (-74, 1.8)]))
# what her pictures say of those breadths: every one of them, less or more by so much along her
at_ = lambda rows: table(fr(rows))
DW = at_([(120, 0), (108, -.35), (100, -.4), (92, -.6), (84, -.5), (76, -.55), (68, -.5), (60, -.75), (52, -1.15), (44, -1.3), (36, -1.45), (28, -1.35), (20, -.95), (12, -.75), (4, -.5), (-12, -.45), (-28, -.25), (-44, .3), (-60, .7), (-68, 1.15), (-84, 1.3), (-97, .7), (-110, 0)])
DE = at_([(120, 0), (108, -.1), (100, -.25), (92, -.75), (84, -1.05), (76, -1.2), (68, -1.2), (60, -1.3), (50, -1.55), (40, -1.7), (30, -1.4), (20, -1.05), (12, -.85), (0, -.6), (-20, -.6), (-30, -.75), (-45, -.55), (-75, -.5), (-85, -.5), (-105, -.25), (-115, -.1)])
import os
if os.environ.get('SISTER') == 'tirpitz':                                   # the Tirpitz, by her own pictures: fuller amidships, a little finer forward
    _w, _e = DW, DE; more = at_([(112, 0), (100, -.3), (80, -.35), (62, 0), (48, .35), (30, .6), (0, .62), (-32, .65), (-45, .3), (-60, 0)])
    DW, DE = (lambda f: _w(f)+.6*more(f)), (lambda f: _e(f)+more(f))
# and what the picture from straight above each of them says of her deck's edge (2 January 2027): fuller forward than the first tracing had it
TIRPITZ = os.environ.get('SISTER') == 'tirpitz'
DK = at_([(125, .45), (120, .1), (114, -.1), (108, -.2), (104, .1), (100, .4), (96, .73), (92, 1.05), (86, 1.25), (78, 1.25), (72, 1.12), (68, .94), (64, .72), (60, .53), (56, .4), (48, .32), (36, .29), (28, .15), (20, .02), (8, -.06), (-8, -.18), (-20, -.34), (-32, -.46), (-40, -.25), (-48, .12), (-56, .34), (-72, .36), (-84, .43), (-92, .3), (-100, -.04), (-108, -.35), (-117.2, -.45)]
         if TIRPITZ else [(125, .5), (120, .36), (112, .36), (104, .46), (100, .57), (96, .73), (88, .8), (80, .95), (74, .95), (68, .65), (60, .5), (52, .53), (44, .6), (36, .57), (28, .4), (20, .3), (12, .39), (4, .5), (-8, .5), (-16, .37), (-24, .23), (-36, .15), (-60, .18), (-80, .13), (-96, .12), (-104, 0), (-112, -.24), (-117.2, -.4)])
_we, _ee = DW, DE; DE = lambda f: _ee(f)+DK(f); DW = lambda f: _we(f)+DK(f)*(1-.55*min(1, max(0, (abs(F(f))-40)/30)))
def put_(t, d, k=1.0): return lambda f: max(.05, t(f)+d(f)*k)
EDGE, HIGH, WL, FIVE, TWO, HALF, FLOOR = put_(EDGE, DE), put_(HIGH, lambda f: (DW(f)+DE(f))/2), put_(WL, DW), put_(FIVE, DW), put_(TWO, DW, .95), put_(HALF, DW, .85), put_(FLOOR, DW, .6)
# the rise of her floor and the round of her bilge, off the pictures from right ahead and right astern, and the swelling at her forefoot
_lo = lambda a, b: (lambda f: a+(1-a)*min(1, max(0, (F(f)-62)/32, (-34-F(f))/34)) if b is None else a)
rise = lambda t, a: (lambda f, t=t, q=_lo(a, None): t(f)*q(f))
swell_ = at_([(125, 0), (118.5, .35), (115, 1.0), (110, 1.0), (102, .5), (94, 0), (-125, 0)]); BL = 1.0 if TIRPITZ else .6
FLOOR = (lambda g: lambda f: g(f)+.75*BL*swell_(f))(rise(FLOOR, .36)); HALF = (lambda g: lambda f: g(f)+.8*BL*swell_(f))(rise(HALF, .76)); TWO = (lambda g: lambda f: g(f)+.45*BL*swell_(f))(rise(TWO, .955))
AT = [115.8, 112.5, 108, 103, 97.5, 91.4, 85, 78, 70, 62, 54, 45, 35, 25, 13, 0, -13, -25, -35, -45, -54, -62, -70, -77, -84, -90, -96, -102, -108, -113, -117.2]


def section(z):
    f = F(z); foot, top = k(f), d(f); q = []
    if z > -76: q = [(foot, .12), (foot+.05, FLOOR(f)), (.5, HALF(f)), (2, TWO(f)), (5, FIVE(f)), (9.3, WL(f)), (12.3, HIGH(f)), (top, EDGE(f))]
    else:
        # her run: broad and nearly flat across, rounding up into her side
        w = WL(f) if foot < 7 else HIGH(f)*.8; q = [(foot, .12), (foot+.26, w*.34), (foot+.85, w*.62), (foot+1.6, w*.82)]
        q += [(h, t(f)) for h, t in ((5, FIVE), (9.3, WL), (12.3, HIGH), (top, EDGE)) if h > foot+2.2 and t(f) > w*.84]
    e = min(1, max(0, (abs(z)-8)/52)); slim = lambda h: 1-.075*e*e*(3-2*e)*min(1, max(0, (12-h)/2.7))      # to her displacement: 47,900 tonnes at 9.3 m
    return [(h*M, b*slim(h)*M) for h, b in q]


S = fair({F(z): section(z) for z in AT}, [(a, b*M) for a, b in KEEL], [(a, b*M) for a, b in DECK], along=.5, up=.4)
PLAN = [(0, 0), (.05, .13), (.15, .2), (.3, .27), (.7, .36), (1.5, .46), (2.4, .56), (3.2, .63), (4.4, .73), (5.3, .805), (6.1, .87), (7, .935), (8.05, 1.0)] if TIRPITZ else [(0, 0), (.05, .07), (.15, .1), (.3, .125), (.7, .18), (1.2, .245), (2, .36), (3, .485), (4, .595), (5, .69), (6, .785), (7, .885), (8.05, 1.0)]
L = Form(S, keel=[(a, b*M) for a, b in KEEL], deck=[(a, b*M) for a, b in DECK],
         stem=[(h*M, f) for h, f in [(0, 9.0), (.12, 8.05), (.5, 7.7), (1.6, 7.43), (3.35, 7.17), (5.65, 6.68), (8.5, 6.07), (10.25, 5.47), (11.75, 4.85), (13.7, 3.7), (15.6, 2.15), (17.2, .75), (18.25, 0)]],
         stern=[(h*M, F(z)) for h, z in [(8.85, -119.4), (9.6, -120.6), (10.5, -121.75), (11.6, -123.0), (12.8, -123.95), (14.0, -124.55), (15.5, -124.95), (17.5, -125.25)]],
         plan=PLAN,
         space=1.0, f0=BOW, base=-9.3, k0=(.02, 8.75*M), bar=.42)
STATIONS = [0, .35, .8, 1.4, 2.1, 3.0, 4.0, 5.2, 6.6, 8.2, 10, 12, 14.3, 17, 20, 23, 26.5, 30, 34, 38, 42, 46.5, 51, 55.5, 60, 65, 70, 75, 80, 85, 90, 96, 102, 108, 114, 120, 126, 132, 138, 144, 150, 155, 160, 165, 170, 175, 180, 184.5, 189, 193, 197, 200.5, 204, 207.5, 211, 214, 217, 220, 223, 226, 229, 231.5, 234, 236.2, 238.2, 240, 241.4, F(-117.2)]
STERN = [7.2, 6.4, 5.7, 5.0, 4.4, 3.8, 3.25, 2.75, 2.3, 1.85, 1.45, 1.1, .8, .55, .35, .2, .1, .04, 0]
if __name__ == '__main__':
    v = wp = 0
    for i in range(500):
        z = -121+242*(i+.5)/500; a = 0
        for j in range(60): y = -9.3+9.3*(j+.5)/60; a += (L.half(z, y) if y > L.y(L.foot(F(z))) else 0)*9.3/60*2
        v += a*242/500; wp += 2*L.half(z, 0)*242/500
    print('volume', round(v), 'waterplane', round(wp), 'beam', 2*L.half(0, 0))
