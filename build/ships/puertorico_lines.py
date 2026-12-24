"""USS Puerto Rico's lines, off the General Board's preliminary design CA2-D of 18 January 1940
(Navy photograph S-511-6): a cruiser of twelve 12-inch, 850 feet on the waterline, 104 feet
6 inches over her blisters, drawing 31 feet 3. The sheet gives her profile, the outline of
her main deck and one section, amidships: her side plumb down to her second deck, a belt
leaning in 19 degrees to its foot, a blister swelling out under it. It gives no body plan:
between that section and her ends she is faired as the Montanas were (montana_lines.py), the
same Bureau's hull of the next year with the same folds in its side, let down to her
draught and her breadths. Feet over the base line; frames four feet, frame 0 at her
forward perpendicular, 212.5 at her after one."""
import math
import montana_lines as BB
from kitship import table, lerp
from hullform import Form

KEEL = [(1.0, .35), (2.2, 0), (151, 0), (155, .7), (160, 2.7), (165, 5.2), (170, 8.2), (174, 10.2), (180, 12.9), (187.7, 17.0), (195, 20.0), (203, 22.9), (207, 24.6), (210, 26.4), (212, 29.0), (212.8, 32.0)]
DECK = [(-2.3, 62.4), (0, 61.4), (6, 58.9), (12, 56.8), (20, 54.4), (29, 52.0), (38, 50.2), (45, 49.2), (55, 48.6), (70, 48.3), (120, 48.25), (150, 48.4), (168, 48.9), (180, 49.4), (195, 50.3), (210, 51.6), (214.1, 52.0)]
FOOT = [(-2.3, 27.0), (30, 27.2), (60, 27.4), (152, 27.4), (175, 27.8), (190, 29.0), (199.5, 31.4), (207, 35.0), (214.1, 40.0)]                  # the foot of her belt, and the line it runs out along beyond it
HEAD = [(-2.3, 52.2), (6, 49.4), (14, 46.6), (24, 43.8), (36, 41.6), (48, 40.6), (62, 40.2), (150, 40.2), (170, 41.0), (190, 43.0), (205, 44.8), (214.1, 46.2)]     # her second deck at her side: the head of it
k, d, foot, head = table(KEEL), table(DECK), table(FOOT), table(HEAD)
MAIN = table([(-2, 3.0), (0, 8.6), (4, 9.9), (8, 11.2), (12, 12.5), (16, 13.9), (21.4, 15.8), (26, 18.0), (32, 21.4), (38, 24.9), (42.8, 27.8), (50, 32.6), (57, 37.3), (64, 41.6), (70, 44.4), (76, 46.8), (83, 48.8), (89.5, 50.2), (98, 51.5), (106.4, 52.2), (117, 52.25), (128, 52.25), (142, 52.25), (150, 52.0), (160, 51.1), (170, 49.3), (178, 46.9), (185, 44.0), (191.3, 40.7), (197, 36.0), (199.5, 33.6)])
S, D_ = 222/212.5, 31.25/36                                                                 # her frames against the Montanas', her draught against theirs
R = lambda f: MAIN(f)/BB.MAIN(f*S)
TWO = lambda f: BB.TWO(f*S)*R(f)*(1-.05*max(0, 1-f/30)); KNEE = lambda f: BB.KNEE(f*S)*R(f)*(1-.018*min(1, max(0, (f-40)/40)))
LEVELS = {round(h*D_, 2): (lambda f, t=t: t(f*S)*R(f)*(1-.12*max(0, 1-f/14))) for h, t in BB.LEVELS.items()}; FLAT = lambda f: BB.FLAT(f*S)*R(f)*(1-.12*max(0, 1-f/14))
FR = [.5, 1, 2, 4, 7, 11, 14, 18, 22, 28, 35, 42, 48, 53, 58, 66, 76, 88, 100, 113, 126, 139, 151, 159, 166.5, 172.5, 178, 184, 189.5, 194.5, 199.5]


def section(f):
    a, h0, h1, h2 = k(f), foot(f), head(f), d(f); q = [(a, .3), (a+.03, FLAT(f)*.6), (a+.1, FLAT(f))]
    for h in sorted(LEVELS):
        if h > a+(.8 if a < 1 else 1.5) and h < h0-1.2 and LEVELS[h](f) > q[-1][1]+(.2 if a > 1 else -99): q.append((h, LEVELS[h](f)))
    b0, b1, b2 = KNEE(f), TWO(f), MAIN(f); w = min(1, max(0, (f-40)/14))*min(1, max(0, (176-f)/22)); up = [.06, .14, .25, .4, .55, .7, .85]
    r = (h1-h0)/(h2-h0); g = .1; p = min(3.4, max(1.15, math.log(max(1e-3, ((b1-b0)/(b2-b0)-g*r)/(1-g)))/math.log(r))) if b2 > b0+.01 else 1.15
    A = ((b1-b0)/(b2-b0)-r*r)/(r-r*r); rise = (lambda t: g*t+(1-g)*t**p) if f < 100 else (lambda t: A*t+(1-A)*t*t)      # hollow under her flare forward, full under her counter aft
    free = [(h0+(h2-h0)*t, b0+(b2-b0)*rise(t)) for t in up]
    e = .9*w; belt = lambda h: b0+.75*e+(b1+.25*e-b0)*(h-h0)/(h1-h0) if h < h1 else b1+(b2-b1)*(h-h1)/(h2-h1)
    lip = lambda q: [(h, b) for h, b in q if abs(h-h0-.12) > .02 and abs(h-h1+.4) > .02]+([(h0+.12, b0+.75*e), (h1-.4, b1+e)] if e else [])      # her belt's thickness standing out over the blister and under her second deck
    if w > .5: q += [(h0-.7, b0+(q[-1][1]-b0)*min(1, .7/(h0-q[-1][0]))**.62), (h0-.05, b0+.02), (h0, b0)]
    else: q += [(h0-1.4, b0+(q[-1][1]-b0)*.26*min(1, 3.2/(h0-q[-1][0])) if f < 100 else lerp(b0, q[-1][1], .97*1.4/max(1.4, h0-q[-1][0]))), (h0, b0)]
    return sorted(lip(q+[(h, lerp(b, belt(h), w)) for h, b in free if abs(h-h1) > .6]+[(h1, lerp(b0+(b2-b0)*rise(r), b1, w)), (h2, b2)]))


L = Form({f: section(f) for f in FR}, keel=KEEL, deck=DECK,
         stem=[(0, 1.2), (.35, .6), (1.2, .12), (3, -.12), (6, -.2), (11, -.16), (16, -.05), (21, 0), (31, 0), (35, -.06), (40, -.32), (46, -.82), (52, -1.36), (58, -1.92), (62.4, -2.3)],
         stern=[(26, 209.6), (29, 211.8), (32, 212.7), (36, 213.2), (42, 213.6), (52.2, 214.1)],
         plan=[(0, 0), (.03, .06), (.1, .11), (.3, .185), (.7, .275), (1.3, .36), (2.1, .45), (3.2, .54), (4.7, .635), (6.4, .725), (8.6, .82), (11.4, .915), (14.6, 1.0)],
         space=1.2192, f0=105.9, base=-9.525, k0=(.35, 27.5), bar=.3, knots=[(.6, FOOT), (.62, [(f, h+.12) for f, h in FOOT]), (.84, [(f, h-.4) for f, h in HEAD]), (.86, HEAD)])
STATIONS = [-2.3, -2.1, -1.8, -1.4, -1.0, -.5, 0, .5, 1, 1.6, 2.4, 3.6, 5, 7, 9.5, 12, 15, 18, 22, 26, 30, 34, 38, 42, 45, 48, 51, 55, 59, 63, 67, 71, 75, 79, 84, 89, 94, 99, 105, 111, 118, 125, 131, 137, 142, 147, 152, 156, 160, 164, 168, 172, 176, 180, 184, 188, 191.5, 194.5, 197.5, 199.5]
STERN = [12.6, 11.0, 9.6, 8.4, 7.3, 6.2, 5.2, 4.4, 3.6, 2.9, 2.3, 1.8, 1.35, .95, .62, .36, .17, .05, 0]
