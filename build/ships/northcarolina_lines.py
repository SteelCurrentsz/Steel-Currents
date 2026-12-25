"""USS North Carolina's lines. Her keel, her sheer, her stem, her counter, the head and the foot
of her belt are off the Navy's outboard profile of her class (Bureau of Construction and Repair,
4 May 1937, National Archives 31491079); her main deck's outline is off a plan of her as she
stood in 1942 (navsource.net 015595). No body plan of her is to be had here: her sections are
the Montana's (montana_lines.py, off the Navy's own sheet), the class drawn from hers, at the
same share of her length, taken in to her own breadths and between her own keel, belt and deck.
A plumb side over a belt that leans in, a blister swelling out under it, a full forefoot, a
broad flat counter; her two skegs are pieces by themselves (northcarolina.py). Feet over the
moulded base line; frames four feet apart, frame 0 at her forward perpendicular."""
import montana_lines as M
from kitship import table, lerp
from hullform import Form, batten

KEEL = [(1.0, .3), (2.2, 0), (138, 0), (142, .5), (145, 2.6), (147, 5.2), (150.1, 8.6), (154.8, 13.2), (159.1, 16.3), (163, 18.4), (167, 20.3), (171.1, 22.6), (174, 24.9), (176.1, 26.7), (177.6, 28.2), (178.4, 29.9)]
DECK = [(-2.02, 61.8), (5, 59.6), (10, 58.4), (18, 56.1), (28, 54.0), (39, 52.3), (48, 51.2), (56, 50.6), (66, 50.0), (78, 49.7), (100, 49.4), (130, 49.4), (150, 49.6), (162, 50.0), (172, 50.6), (180.4, 51.2)]
FOOT = [(-2.02, 25.0), (39, 24.4), (60, 23.6), (80, 23.0), (110, 23.2), (149, 24.3), (160, 25.6), (170, 28.4), (180.4, 35.0)]       # the foot of her belt, and the line it runs out along beyond it
HEAD = [(-2.02, 45.2), (6, 42.9), (18, 41.0), (28, 40.0), (39.5, 39.3), (80, 38.8), (149, 39.0), (160, 40.6), (180.4, 42.4)]        # her second deck, at her side: the head of it
k, d, foot, head = table(KEEL), table(DECK), table(FOOT), table(HEAD)
MAIN = table(batten([(-1.4, 3.6), (-.4, 6.0), (1, 8.4), (3.8, 11.9), (7, 14.9), (11.5, 18.4), (15, 20.8), (20, 23.7), (26.9, 27.7), (32, 31.1), (37, 34.0), (42, 36.8), (47, 39.8), (52, 42.6), (58, 45.6), (65, 48.6), (72, 50.9), (80, 52.4), (88, 53.4), (96, 54.0), (106, 54.1), (118, 53.7), (126, 52.4), (134, 50.4), (141, 47.8), (148, 44.4), (154, 40.7), (160, 36.6), (165, 32.6), (170, 28.1)], 40, ()))
SPAN = 222/178.5; T_ = 170, 208.5                                                       # her frame, on the Montana's


def there(f): return f*SPAN if f < 149 else lerp(149*SPAN, T_[1], (f-149)/(T_[0]-149))


def section(f):
    g = there(f); q = M.section(g); a = [M.k(g), M.foot(g), M.head(g), M.d(g)]; b = [k(f), foot(f), head(f), d(f)]; r = MAIN(f)/M.MAIN(g); out = []
    for h, w in q:
        i = 0 if h <= a[1] else 1 if h <= a[2] else 2; H = b[i]+(h-a[i])/(a[i+1]-a[i])*(b[i+1]-b[i])
        s = lerp(.62, 1, min(1, f/16)) if H < 22 else lerp(lerp(.62, 1, min(1, f/16)), 1, min(1, (H-22)/18))              # a finer forefoot than the Montana's bulb
        out.append((H, max(.12, w*r*s)))
    return [p for i, p in enumerate(out) if i == 0 or p[0] > out[i-1][0]+.008]


FR = [.5, 1, 2, 4, 6.5, 9.5, 13, 17, 22, 27, 32, 37, 40, 43, 47, 53, 60, 68, 78, 90, 104, 118, 130, 138, 144, 149, 154, 159, 163, 167, 170]
L = Form({f: section(f) for f in FR}, keel=KEEL, deck=DECK,
         stem=[(0, 1.05), (.35, .55), (1.2, .2), (3, .04), (6, 0), (34, 0), (38, -.1), (41, -.27), (43.6, -.48), (47.5, -.82), (51.5, -1.18), (56.5, -1.6), (61.8, -2.02)],
         stern=[(28.2, 177.6), (29.9, 178.35), (31.3, 178.6), (36, 179.0), (42.1, 179.42), (46.6, 179.85), (51.2, 180.4)],
         plan=[(0, 0), (.03, .12), (.12, .2), (.4, .285), (.9, .385), (1.8, .5), (3.4, .67), (5.2, .8), (7.6, .91), (10.4, 1.0)],
         space=1.2192, f0=89.19, base=-9.62, k0=(.35, 28.2), bar=.26, knots=[(.6, FOOT), (.62, [(f, h+.12) for f, h in FOOT]), (.84, [(f, h-.4) for f, h in HEAD]), (.86, HEAD)])
STATIONS = [-2.02, -1.8, -1.5, -1.1, -.6, 0, .5, 1, 1.6, 2.4, 3.6, 5, 6.5, 8, 9.5, 11.2, 13, 15, 17, 19.5, 22, 24.5, 27, 29.5, 32, 34.5, 37, 39, 41, 43, 45, 47, 50, 53, 56.5, 60, 64, 68, 73, 78, 84, 90, 97, 104, 111, 118, 124, 130, 134, 138, 141, 144, 146.5, 149, 151.5, 154, 156.5, 159, 161, 163, 165, 167, 168.5, 170]
STERN = [9.0, 7.7, 6.5, 5.5, 4.6, 3.8, 3.1, 2.5, 2.0, 1.55, 1.15, .8, .52, .3, .15, .05, 0]
