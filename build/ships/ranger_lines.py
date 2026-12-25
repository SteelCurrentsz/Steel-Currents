"""USS Ranger's lines, read off the Navy's booklet of her general plans as corrected in July 1944
(archive.org cv4bogp1944): her half-breadths at her forecastle, main, second, third and fourth
decks, her platform deck and the lines her hold's plan gives aft, with her profiles and her table
of dimensions. Feet over her base line; frames four feet apart, frame 0 at her forward
perpendicular. Her side goes up to her forecastle deck forward of frame 50 and stops at her main
deck, the floor of her open hangar, abaft it."""
from kitship import table, lerp
from hullform import Broken, fair

FR = [1, 2, 4, 7, 10, 13, 16, 20, 25, 31, 37, 43, 50, 56, 62, 70, 80, 91, 100, 110, 120, 128, 135, 142, 149, 155, 161, 166, 170, 174, 177, 180]
def row(s): return [float(v) if v != '-' else None for v in s.split()]
HB = {18.0: row('.6 .9 1.7 3 4.2 5.4 6.7 8.6 11 14.2 17.5 21 25.1 28.4 31.4 35 38.2 39.7 39.7 39.3 38.5 37 35 32.2 28 23.4 20 17 13.4 8.4 5.4 -'),
      26.0: row('.7 1.0 1.8 3.1 4.4 5.9 7.4 9.6 12.6 16.6 20.5 24.2 28.1 31.2 33.9 36.8 39 40 40 39.8 39.2 38.4 37.4 36.1 34.2 32.1 29.2 26.4 23 18.7 14.3 9.1'),
      34.0: row('.9 1.4 2.4 4.1 5.8 7.6 9.5 12.2 15.5 19.5 23.5 27.2 30.9 33.7 36 38.2 39.7 40.3 40.4 40.3 40.1 39.5 38.7 37.7 36.7 35.4 33.4 30.9 28.2 24.3 20.4 15'),
      42.0: row('1.9 2.8 4.4 6.6 8.7 10.9 13.4 16.9 21.2 25.3 29.1 32.3 35.6 37.6 39 40.2 41 41.3 41.3 41.3 41.1 40.9 40.7 40.5 40.2 39.6 38.4 36.8 34.9 32 28.9 24.3'),
      51.0: row('6 7.3 10.1 13.9 17.4 20.8 23.7 27.4 31.5 35.5 38.7 41.2 43.3 44.4 45 45.2 45.3 45.3 45.3 45.3 45.2 45.2 45.2 45.1 45 44.9 44.7 44.2 43.1 40.6 37.4 33'),
      59.2: row('16.4 18 20.6 23.8 26.7 29.3 31.7 34.7 37.6 40.5 42.5 44 45.2 45.4 45.5 45.6 45.6 45.6 45.6 45.6 45.6 45.6 45.6 45.6 45.5 45.4 45.2 44.7 43.6 41.2 38 33.6')}
# her keel, and abaft it the line of her counter from the end of her skeg up over her rudder
KEEL = [(.6, .5), (2.2, 0), (153.4, 0), (154.6, 2.2), (156, 5.0), (157.6, 6.7), (160.2, 7.9), (165.5, 10.3), (170, 12.6), (174.9, 15.1), (181.4, 18.9), (182.5, 20.8), (184.6, 26), (185.4, 34), (185.8, 42), (186.0, 51)]
UPPER = [(-5.6, 61.2), (0, 60.8), (5, 60.3), (10, 59.9), (15, 59.6), (22, 59.3), (30, 59.2), (200, 59.2)]; MAIN = [(-5.6, 51), (200, 51)]
STEP = (153.4, 154, 154.8, 155.6, 156.4, 157.6, 159)
i_ = FR.index(149); j_ = FR.index(161)
for r_ in HB.values(): f_ = table([(FR[k], r_[k]) for k in range(i_-1, j_+2) if r_[k] is not None]); r_[i_+1:j_] = [f_(f) for f in STEP]
FR[i_+1:j_] = STEP
k = table(KEEL); H0 = 18.0


def section(f):
    """A frame: what the plans give of it, and her bottom under the lowest of them, hard in the bilge amidships and drawn up fine at her ends."""
    i = FR.index(f); foot = k(f); q = [(h, r[i]) for h, r in sorted(HB.items()) if r[i] is not None and h > foot+1.0]
    b0 = q[0][1]; h0 = q[0][0]; u = min(1, b0/38.5)**1.1; low = [(foot, max(.34, b0*lerp(.14, .62, u) if f < 149 else .34))]
    for t, e, m in ((.05, .28, .8), (.16, .45, .885), (.36, .68, .95), (.65, .86, .985)): low.append((foot+(h0-foot)*t, max(.35, b0*lerp(e, m, u))))
    return low+q


BRK = 50.0
L = Broken(fair({f: section(f) for f in FR}, KEEL, UPPER, along=.05, up=.02, n=34, hold=(149, *STEP)), keel=KEEL, deck=UPPER, main=MAIN, brk=BRK,
           stem=[(0, 1.4), (.5, .85), (2, .4), (5, .15), (10, .02), (24, 0), (31, -.02), (34, -.1), (38, -.32), (42, -.75), (46, -1.55), (50.6, -2.7), (56, -4.15), (61.2, -5.55)],
           stern=[(18.7, 181.2), (20.6, 182.5), (23, 183.6), (26, 184.6), (30, 185.1), (34, 185.4), (42, 185.8), (51, 186.0), (59.2, 186.2)],
           plan=[(0, 0), (.04, .08), (.15, .15), (.4, .25), (.8, .355), (1.5, .5), (2.4, .66), (3.5, .81), (4.7, .93), (6.0, 1.0)],
           space=1.2192, f0=90.6, base=-20.583*.3048, k0=(.5, 18.7), bar=.14, camber=.0)
STATIONS = [-5.55, -5.3, -4.9, -4.4, -3.8, -3.1, -2.3, -1.5, -.6, .3, 1.2, 2.2, 3.4, 4.8, 6.4, 8.2, 10.2, 12.4, 14.6, 17, 19.5, 22, 24.5, 27, 30, 33, 36, 39, 42, 45, 47.5, 50, 53, 56, 60, 64, 68, 72, 77, 82, 87, 92, 98, 104, 110, 115, 120, 125, 130, 134, 138, 142, 145.5, 149, 151.5, 153.4, 154.2, 155, 156, 157.6, 159.5, 161.5, 163.5, 165.5, 167.5, 169.5, 171.5, 173.5, 175.4, 177.2, 178.7, 180]
STERN = [5.2, 4.5, 3.8, 3.1, 2.5, 2.0, 1.5, 1.1, .8, .55, .35, .2, .1, .03, 0]
