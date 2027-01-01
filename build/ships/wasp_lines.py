"""USS Wasp's lines, read off the Navy's booklet of her general plans as corrected in September 1942
(archive.org cv7bogp1942): her half-breadths at her forecastle, main, second, third and fourth decks,
her two platforms and her hold, with her profile and its table of heights. She was built broader to
port than to starboard above her third deck, by nine feet at her main deck, to carry the weight of
her island: her port sections and her starboard ones are given apart. Feet over her base line;
frames four feet apart, frame 0 at her forward perpendicular. Her side goes up to her forecastle deck
forward of frame 37.6 and stops at her main deck, the floor of her hangar, abaft it."""
from kitship import table, lerp
from hullform import fair, lopsided

FR = (1, 2, 4, 7, 10, 13, 16, 20, 25, 31, 37, 43, 50, 56, 62, 68, 76, 86, 98, 110, 118, 126, 133, 139, 147, 155, 161, 167, 170, 172, 174, 175.5)
def row(s): return [float(v) if v != '-' else None for v in s.split()]
BOTH = {11.25: row('1.1 1.6 2.0 2.45 3.0 3.85 4.9 6.6 9.1 13 17 21 26 30 33.4 35.8 38.2 39.5 39.2 36.9 33.8 28.4 22 15.2 9.1 3.6 - - - - - -'),
        19.25: row('.5 .9 1.6 2.5 3.6 5.05 6.75 9.2 12.5 17 21.6 25.8 30.2 33 35.8 38.2 40 40.8 40.9 40.6 39.8 38.5 36 33.1 27 20 14.5 7.6 3.2 - - -'),
        27.0: row('.9 1.4 2.5 4.2 6 7.8 9.7 12.4 16.1 20.4 24.7 28.5 32.3 35.2 37.6 39.3 40.5 40.9 41 41 40.9 40.7 40 38.6 35.2 29.6 23 14 8.5 4.9 - -')}
PORT = {35.8: row('3.3 4.5 6.3 8.8 11.1 13.2 15.5 18.5 22.2 26.5 30.6 34 37.2 39.4 41 42 42.7 43 42.9 42.8 42.6 42.1 41.6 41 39.3 36.1 31.9 23.6 17.9 13.6 4 -'),
        44.2: row('5 6.6 9.4 13.3 16.9 20.3 23.2 26.4 30.1 34.4 38.1 40.8 43.4 45.2 46.2 46.6 46.9 47 47.1 47.1 46.8 46.4 45.8 45.2 43.8 41.1 37.9 33.3 29.2 24.6 15.8 -'),
        53.0: row('14.3 16.4 19.7 24.1 27.5 30.7 33.7 37 40.5 44 46.8 48.6 49.7 50 50.2 50.3 50.3 50.3 50.3 50.2 50.2 50.2 50 49.6 48.7 46.8 44.8 42.1 40.2 36.6 27.5 17.5'),
        61.4: row('21.7 24 28.2 32.7 36.7 40.1 43.2 46.4 49 50.6 51.6 52 52.2 52.2 52.2 52.2 52.2 52.2 52.2 52.2 52 52 51.8 51.4 50.4 48.6 46.6 43.8 41.8 38.2 29.2 19')}
STBD = {35.8: row('3.3 4.5 6.3 8.8 11.1 13.2 15.4 18.2 21.8 25.8 29.6 32.6 35.4 37.6 39.4 40.3 40.8 41 41.1 41.2 41.2 41.2 41 40.5 38.8 35.8 31.8 23.6 17.9 13.6 4 -'),
        44.2: row('5 6.6 9.4 13.2 16.6 19.6 22.2 25.2 28.8 32.4 35.1 37 38.6 39.5 40.2 40.6 40.9 41 41.1 41.3 41.5 41.6 41.6 41.4 40.7 39.3 37 33 29 24.4 15.6 -'),
        53.0: row('13.8 15.7 18.8 23 26.4 29.4 31.9 34.7 37.4 39.2 40.1 40.4 40.6 40.7 40.7 40.8 40.9 41.1 41.6 42 42.1 42.2 42.4 42.5 42.5 42.3 42 41.4 39.8 35.8 26.9 17.1'),
        61.4: row('21 23.2 27.1 31.6 35 37.8 40.3 42.8 45.2 46.1 46.4 46.4 46.4 46.2 46 45.6 45.4 45.2 45.2 45 45 45 45 45 44.8 44.4 43.8 42.8 41 37.2 28.4 18.4')}
# where her skeg ends her keel lifts eleven feet in five frames: sections between the drawn ones hold her side steady over it
STEP = (155.6, 156.1, 156.6, 157.1, 157.6, 158.4, 159.4, 160.2); i_ = FR.index(155)
for R_ in (BOTH, PORT, STBD):
    for r_ in R_.values(): a_, b_ = r_[i_], r_[i_+1] if r_[i_+1] is not None else .4; r_[i_+1:i_+1] = [lerp(a_, b_, (f-155)/6) for f in STEP]
FR = FR[:i_+1]+STEP+FR[i_+1:]
KEEL = [(.6, .35), (2.2, 0), (155.6, 0), (156.6, 5.0), (157.6, 9.4), (160.8, 11.6), (163.8, 13.3), (168, 15), (170.6, 16.9), (172.3, 18.7), (173.3, 23), (174.1, 33), (175.2, 42.9), (176.4, 53)]
UPPER = [(-3.4, 61.4), (200, 61.4)]; MAIN = [(-3.4, 52.85), (200, 52.85)]
k = table(KEEL)


def section(f, side):
    """A frame: what the plans give of it, and her bottom under the lowest of them, hard in the bilge amidships and drawn up fine at her ends."""
    i = FR.index(f); foot = k(f); q = [(h, r[i]) for h, r in sorted({**BOTH, **side}.items()) if r[i] is not None and h > foot+1.0]
    b0 = q[0][1]; h0 = q[0][0]; u = min(1, b0/39.5)**1.15; low = [(foot, max(.34, b0*lerp(.16, .66, u) if f < 150 else .34))]
    for t, e, m in ((.05, .3, .845), (.18, .48, .915), (.42, .73, .967), (.7, .89, .989)): low.append((foot+(h0-foot)*t, max(.35, b0*lerp(e, m, u))))
    return low+q


def faired(side): return fair({f: section(f, side) for f in FR if f <= 172}, KEEL, UPPER, along=.05, up=.02, n=34, hold=(155, *STEP, 161))


BRK = 37.6
L = lopsided(faired(PORT), faired(STBD), keel=KEEL, deck=UPPER, main=MAIN, brk=BRK,
             stem=[(0, 1.0), (.6, .55), (3, .18), (7, 0), (24, 0), (27.1, -.08), (31, -.2), (35.8, -.46), (40, -.78), (44, -1.2), (48, -1.62), (53, -2.24), (57, -2.75), (61.4, -3.35)],
             stern=[(18.7, 172.3), (19.6, 172.68), (21, 172.98), (23, 173.28), (27, 173.65), (33, 174.25), (38, 174.8), (42.9, 175.35), (48, 175.95), (52.85, 176.55), (61.4, 177.5)],
             plan=[(0, 0), (.04, .1), (.12, .175), (.3, .27), (.6, .375), (1.05, .48), (1.6, .585), (2.5, .75), (3.4, .885), (4.55, 1.0)],
             space=1.2192, f0=87.5, base=-22.1667*.3048, k0=(.6, 18.7), bar=.12, camber=.0)
# her stern rounds in from frame 172: her deck edge at 174 and 175.5 is what the plan above is drawn through
STATIONS = [-3.35, -3.1, -2.8, -2.4, -1.9, -1.3, -.6, .2, 1.0, 1.9, 2.9, 4, 5.4, 7, 8.6, 10.4, 12.4, 14.6, 17, 19.5, 22, 24.5, 27, 29.5, 32, 34.5, 36, 37.6, 40, 42.5, 45, 48, 51, 54, 58, 62, 66, 70, 75, 80, 86, 92, 98, 104, 110, 115, 120, 125, 129, 133, 136, 139, 142, 145, 148, 151, 153.5, 155.5, 156.6, 157.6, 159, 160.8, 162.4, 163.8, 165.4, 167, 168.6, 170, 171.2, 172]
STERN = [3.9, 3.3, 2.7, 2.2, 1.7, 1.3, 1.0, .8, .6, .42, .28, .16, .07, .02, 0]
