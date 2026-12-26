"""HMS Fiji's lines. Her outline in profile and her decks' edges are her yard's own (John Brown, General arrangement as fitted,
an eighth of an inch to the foot, September 1940): her stem, her sheer, the break of her forecastle at her tubes, her square
stern, the cut-up of her keel. No body plan of hers was to be had, so her sections are *worked out*: a fine cruiser's, flat-floored
amidships and hollow in the bow, set to her deck, her breadth and what she weighed. In feet: frames aft of the tip of her stem,
heights over her keel aft. 555.5 ft over all, 62 ft across, floating at 17 ft 9 (5.42 m) as she would with her stores aboard."""
import math
from kitship import table
from hullform import Broken

FT = .3048; DR = 17.8; P = -5.7                                                  # P: the tip of her stem, feet forward of her fore perpendicular
lerp = lambda a, b, t: a+(b-a)*t
# heights over her base: her water line in the drawing stands 16.5 ft over it
KEEL = [(0, 1.6), (P*-1+4, 1.6), (120, 1.2), (300, .5), (470, 0), (484, .6), (500, 3.2), (520, 6.6), (538, 9.4), (548, 11.6), (553, 13.0), (556, 14.0)]
DECK = [(0, 46.95), (23.5, 45.7), (44.8, 44.1), (65.8, 42.8), (90, 41.8), (113.7, 41.2), (140, 40.75), (175, 40.5), (212, 40.35), (244, 40.2), (278, 40.5), (330, 40.4), (372, 40.2), (420, 40.3), (556, 42.0)]
MAIN = [(0, 38), (120, 33.6), (220, 32.4), (300, 32.3), (335, 32.35), (412, 32.25), (440, 32.7), (470, 33.0), (500, 33.4), (527, 33.95), (556, 34.8)]
EDGE = [(0, .3), (5, 2.2), (14, 5.8), (38, 13.7), (56, 18.0), (68, 20.6), (86, 23.6), (117, 26.8), (142, 28.4), (175, 29.6), (215, 30.5), (260, 31.0), (320, 31.0), (360, 30.7), (395, 29.6), (420, 28.2), (452, 25.6), (487, 21.3), (512, 16.9), (530, 13.0), (545, 9.8), (556, 7.4)]
WATER = [(0, 0), (8, .3), (22, 1.7), (45, 5.1), (70, 9.1), (100, 14.0), (130, 18.6), (165, 23.2), (200, 26.9), (235, 29.4), (270, 30.7), (310, 31.0), (345, 30.7), (380, 29.7), (415, 27.8), (450, 24.7), (480, 20.8), (508, 16.0), (530, 11.6), (546, 8.2), (556, 6.4)]
FULL = [(0, .62), (45, .72), (100, 1.0), (160, 1.75), (220, 2.9), (280, 3.9), (330, 3.9), (380, 3.0), (430, 2.0), (480, 1.35), (520, 1.1), (556, 1.0)]     # how square her bilge is turned
RAKE = [(0, .75), (45, .62), (100, .42), (160, .2), (230, .02), (400, 0), (460, .08), (556, .16)]                                                       # how much her side still leans out at her water line
k_, d_, e_, w_, n_, a_ = (table(q) for q in (KEEL, DECK, EDGE, WATER, FULL, RAKE)); m_ = table(MAIN)
def sec(f):
    """One section: a floor turned into a side at her bilge, run on over her water line with no corner there, flared to her deck."""
    k, d, e, w, n, a = k_(f), d_(f), e_(f), w_(f), n_(f), a_(f); r = []; T = max(1.0, DR-k); U = d-DR; s0 = a*w/T; c = (e-w)/U; s1 = 1.7*c-.35*s0 if c > 0 else c
    for i in range(41):
        h = lerp(k, d, (i/40)**1.3)
        if h <= DR: u = (h-k)/T; b = w*(a*u+(1-a)*(1-(1-u)**(1+n*.75))**(1/(1+n*.42*min(1, n/2.0))))
        else: u = (h-DR)/U; b = (2*u**3-3*u*u+1)*w+(u**3-2*u*u+u)*U*s0+(3*u*u-2*u**3)*e+(u**3-u*u)*U*s1
        r.append((h, max(.02 if f < 4 else .3*min(1, f/20), b)))
    return r
AT = [14, 24, 36, 50, 66, 84, 104, 126, 150, 176, 204, 234, 264, 294, 324, 354, 384, 412, 438, 462, 484, 504, 520, 532, 541, 547.5]
S = {q: sec(q) for q in AT}
PLAN = [(0, .9), (.2, .955), (.6, .985), (1.4, 1.0), (4, 1.0), (30, 1.0)]
BRK = 327.0
L = Broken(S, keel=KEEL, deck=DECK, main=MAIN, brk=BRK, camber=.02, stem=[(1.6, 11.5), (3, 10.0), (8, 8.6), (17.8, 6.9), (30, 4.3), (47.2, 0)], stern=[(12.6, 554.9), (14, 555.3), (18, 555.0), (34.5, 552.4), (42, 551.2)],
           plan=PLAN, space=FT, f0=277.75, base=-DR*FT, k0=(1.6, 13.9), bar=.3)
STATIONS = [0, .6, 1.4, 2.6, 4.2, 6.2, 8.8, 12, 16, 20.5, 25.5, 31, 37, 44, 51.5, 60, 69, 79, 89, 100, 111, 122, 134, 146, 158, 171, 184, 197, 210, 223, 236, 249, 262, 275, 288, 300, 309, 318, BRK, 338, 349, 361, 373, 385, 397, 408, 419, 430, 440, 450, 460, 470, 479, 488, 496, 504, 511, 518, 524, 530, 535, 540, 544, 547.5]
STERN = [3.6, 2.4, 1.4, .7, .3, 0]
if __name__ == '__main__':
    v = wp = 0; dr = DR*FT
    for i in range(500):
        z = -84.3+168.6*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*168.6/500; wp += 2*L.half(z, 0)*168.6/500
        if i in (250,): print('midship area share', a/(18.9*dr))
    print('volume', round(v), 'tonnes', round(v*1.026), 'waterplane', round(wp), 'beam', max(2*L.half(0, -dr+h/10) for h in range(130)))
    for z in (84, 80, 74, 66, 55, 40, 20, 0, -20, -40, -55, -65, -75, -82): print(z, 'deck', round(L.edge(z), 2), [round(float(L.half(z, y)), 2) for y in (7, 5, 3, 0, -2, -4, -5, -5.3)])
