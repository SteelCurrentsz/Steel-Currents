"""USS Wichita's lines: the hull of the Brooklyns, on which she was built. Off the Navy's
booklet of general plans of USS Phoenix (CL-46): her outlines at the first platform and the
third deck from end to end, both profiles, her sheer, her stem, her counter and her square
stern. The booklet has no cross sections, so the turn of her bilge and the run of her flare
between those outlines follow the Baltimore's, the class drawn from her, taken at the same
share of her length. Feet over the moulded base line; frames four feet apart, frame 0 at
her forward perpendicular, 150 at her after one."""
from hullform import Form
from kitship import table
import baltimore_lines as B_

KEEL = [(.1, 4.3), (.35, 1.6), (.87, .1), (2, 0), (118, 0), (121.5, .7), (125, 3.6), (129, 6.9), (134, 9.45), (140, 12.45), (145, 14.95), (150, 17.4)]
DECK = [(-1.32, 51.1), (0, 50.4), (5, 48.65), (10, 47.2), (15, 46.0), (20, 44.95), (25, 44.1), (30, 43.45), (37, 42.95), (45, 42.6), (60, 42.3), (80, 42.2), (100, 42.2), (110, 42.35), (118, 42.75), (126, 43.35), (133, 44.0), (140, 44.6), (150.9, 45.4)]
LOW = table([(0, .2), (4, 1.2), (8.1, 3.1), (12.1, 5.0), (16.1, 6.8), (19, 8.4), (25.1, 11.9), (29.2, 14.3), (35, 17.7), (39, 19.8), (45, 22.8), (49, 24.7), (56, 27.3), (61, 28.6), (67, 29.8), (73, 30.5), (80, 30.85), (96, 30.85), (106, 30.1), (113, 29.0), (119, 27.3), (122, 26.3), (126, 24.6), (132, 22.8), (136, 21.4), (144, 18.3), (149, 16.2)])       # her first platform
MID = table([(0, .3), (4, 1.7), (8.1, 3.8), (12.1, 5.8), (16.1, 7.8), (19, 9.4), (25.1, 13.0), (29.2, 15.4), (35, 18.8), (39, 20.9), (45, 23.8), (49, 25.5), (56, 27.8), (61, 28.9), (67, 29.9), (73, 30.55), (80, 30.87), (96, 30.87), (106, 30.35), (113, 29.6), (119, 28.5), (122, 27.8), (126, 26.8), (132, 25.4), (136, 24.4), (144, 21.7), (149, 19.7)])     # her third deck
TOP = table([(0, 3.4), (2, 5.4), (6, 8.5), (10, 11.0), (14, 13.2), (22, 17.2), (30, 20.7), (39, 24.1), (46, 26.5), (53, 28.3), (61, 29.7), (70, 30.6), (80, 30.87), (96, 30.87), (106, 30.5), (113, 30.0), (119, 29.3), (126, 28.1), (132, 26.8), (136, 25.8), (144, 23.2), (149, 21.2)])                                # her main deck's edge
FR = [2, 6, 11, 17, 24, 31, 39, 46, 53, 61, 70, 80, 90, 100, 109, 116, 121, 126, 131, 136, 141, 145, 148]


def section(f):
    """The Baltimore's section at the same share of her length, eased out or in to this hull's own breadths."""
    k, d = table(KEEL)(f), table(DECK)(f); g = f*166/150; b = lambda t: B_.L.b(g, t); h1 = 17.6 if f < 123 else 20.9; hs = [h1, 26.6, d]; want = [LOW(f), MID(f), TOP(f)]
    at = [(h-k)/(d-k) for h in hs]; c = [w/max(.05, b(min(t, .975))) for w, t in zip(want, at)]; e = table(list(zip(at, c)))
    return [(k+t*(d-k), max(.04, b(min(t, .975))*e(max(t, at[0])))) for t in [0, .012, .03, .06, .1, .15, .21, .28, .36, .45, .55, .66, .78, .9, 1.0]]


S = {f: section(f) for f in FR}
L = Form(S, keel=KEEL, deck=DECK,
         stem=[(4.3, .2), (12, .1), (20.8, 0), (26.8, -.17), (32, -.38), (38.9, -.68), (45, -.99), (51.1, -1.32)],
         stern=[(17.4, 150.0), (21.8, 150.14), (32, 150.46), (45.4, 150.86)],
         plan=[(0, 0), (.02, .16), (.06, .32), (.14, .5), (.28, .67), (.5, .81), (.85, .9), (1.3, .95), (1.9, .98), (2.86, 1.0)],
         space=1.2192, f0=74.78, base=-7.24, k0=(4.3, 17.4), bar=.22)
STATIONS = [-1.3, -1.05, -.7, -.3, .15, .7, 1.4, 2.2, 3.2, 4.4, 5.8, 7.4, 9.2, 11.2, 13.4, 15.8, 18.4, 21.2, 24, 27, 30, 33, 36, 39, 42.5, 46, 49.5, 53, 57, 61, 65, 69, 73, 77, 81, 85, 89, 93, 97, 101, 105, 108.5, 112, 115, 118, 120.5, 123, 125.2, 127.2, 129.2, 131.4, 133.8, 136.2, 138.6, 141, 143.2, 145, 146.5, 147.6]
STERN = [2.7, 2.3, 1.95, 1.6, 1.3, 1.02, .78, .56, .38, .24, .13, .06, .02, 0]
