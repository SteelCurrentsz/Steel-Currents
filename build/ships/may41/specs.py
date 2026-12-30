"""Single source of truth for every height, station and mount of the Bismarck (May 1941 fit).
1 unit = 1 m. +Y bow, +X starboard, +Z up. Waterline Z=0, origin amidships on the centreline.
glTF export (+Y up) maps bow (+Y) to -Z and starboard to +X, the three.js 'forward is -Z' convention."""
from math import pi
SHIP = "KMS Bismarck, May 1941"
LOA, BEAM, DRAFT = 250.5, 36.0, 9.3
# deck elevations
D1, D2, D3, D4 = 8.3, 10.8, 13.4, 19.1      # superstructure deck, lower bridge, bridge deck, chart-house top
W2, W3 = 13.4, 16.1                           # forward: walkway round the armoured front, conning-tower deck
AB, MB, TB = 22.15, 25.55, 28.78               # admiral's bridge, searchlight/flak platform, foretop
CT_ROOF, FUNNEL_PLAT, FUNNEL_TOP = 19.1, 18.4, 27.2
MASTHEAD = 50.0
# main battery: (name, y, z of the training ring, facing)
MAIN = [("A", 71.5, 7.55, 0), ("B", 53.3, 11.0, 0), ("C", -56.6, 11.0, pi), ("D", -74.8, 7.45, pi)]
MAIN_TRUNNION = (0, 2.7, 1.55); MAIN_GUN_X = 1.42; MAIN_LEN = 17.4
# 15 cm twins (x, y, facing) stood on the main deck
SEC = [(10.4, 29.6, 0), (14.0, 9.4, 0), (13.9, -23.6, pi)]
SEC_Z = 7.05; SEC_TRUNNION = (0, 1.4, 1.35); SEC_GUN_X = .95
# 10.5 cm twins on the superstructure deck
HA = [(11.4, 19.2, 0), (13.3, .6, 0), (11.7, -17.0, pi), (10.4, -33.2, pi)]
HA_Z = D1 + .06; HA_TRUNNION = (0, .1, 1.75)
# 3.7 cm twins (x, y, z, facing) and 2 cm singles, 2 cm fourfold
F37 = [(6.0, 43.8, D1, .5), (5.5, 23.4, W3, .9), (6.7, -36.6, D2, pi/2), (6.9, -49.2, D1, 2.2)]
F20C = [(0, -28.2, 17.1, pi), (0, -48.4, 14.4, pi)]           # centreline tubs aft
F20 = [(9.6, 46.8, None, .6), (5.0, 30.0, W3, .7), (5.0, -43.6, D2, 2.0), (3.6, -94.0, None, 2.7)]
F20Q = [(5.2, 16.75, AB, 1.2)]
# directors: (name, x, y, z of ring, rangefinder half length, facing)
DIRECTORS = [("Director_Fwd", 0, 27.6, CT_ROOF+.3, 3.9, 0), ("Director_Foretop", 0, 16.4, 31.7, 5.6, 0), ("Director_Aft", 0, -38.3, 16.2, 5.6, pi)]
DOMES = [(7.9, 16.4, 16.3, 2.55, "column"), (5.35, 1.9, 19.7, 2.55, "funnel")]
AFT_HA_DIRECTORS = [(4.7, -27.6, 14.6)]
# the Tirpitz is drawn by the same scripts (tirpitz43.py sets these): her tubes want the superstructure deck cut back in her waist,
# her second 10.5 cm pair stands further out, and what stood on her after drums was changed
SISTER = False; WAIST = 14.3; S3A = 86; H2R = 3.7
FUNNEL_Y = -.4; FOREMAST_Y = 10.1; MAINMAST_Y = -22.4
CATAPULT_Y = -10.0; CRANE = (14.6, -5.9)
LIMITS = {"main": {"traverse_deg": 145, "elevation_deg": [-5.5, 30]}, "secondary": {"traverse_deg": 135, "elevation_deg": [-10, 40]},
          "heavy_aa": {"traverse_deg": 180, "elevation_deg": [-8, 80]}, "light_aa": {"traverse_deg": 360, "elevation_deg": [-10, 85]}}

def tab(rows):
    rows = sorted(rows)
    def f(q):
        if q <= rows[0][0]: return rows[0][1]
        if q >= rows[-1][0]: return rows[-1][1]
        for i in range(len(rows)-1):
            (a, b), (c, d) = rows[i], rows[i+1]
            if a <= q <= c:
                h = c-a; t = (q-a)/h; s = (d-b)/h
                s0 = (d-rows[i-1][1])/(c-rows[i-1][0]) if i else s
                s1 = (rows[i+2][1]-b)/(rows[i+2][0]-a) if i+2 < len(rows) else s
                if s == 0: s0 = s1 = 0
                else:                                   # monotone cubic: no overshoot, no kinks
                    s0 = 0 if s0*s <= 0 else (min(abs(s0), 3*abs(s))*(1 if s > 0 else -1))
                    s1 = 0 if s1*s <= 0 else (min(abs(s1), 3*abs(s))*(1 if s > 0 else -1))
                return b*(2*t**3-3*t*t+1)+h*s0*(t**3-2*t*t+t)+d*(3*t*t-2*t**3)+h*s1*(t**3-t*t)
    return f
# Hull lines: the deck outline measured off the owner's top view, the body off the game's own faired offsets.
# heights below are over the keel (baseline = -DRAFT)
KEEL = tab([(119.6, 0), (-68, 0), (-73, .16), (-78, .7), (-84, 1.95), (-90, 3.45), (-96, 4.9), (-102, 6.15), (-108, 7.2), (-114, 8.1), (-119.4, 8.75), (-120.85, 9.3), (-122.35, 10.2), (-123.7, 11.5), (-124.6, 13), (-125.1, 14.5), (-125.25, 15.5)])
SHEER = tab([(125.25, 18.3), (121, 17.95), (115, 17.4), (106, 16.65), (97, 16.05), (87, 15.55), (76, 15.2), (62, 15.03), (45, 15.0), (-45, 15.0), (-75, 15.05), (-95, 15.18), (-112, 15.35), (-125.25, 15.5)])
_Y = [120.5, 113.6, 108, 99.7, 91.4, 83, 74.8, 66.4, 58, 49.8, 41.5, 33, 25, 16, 6, -16, -30, -41.6, -53.4, -65.2, -77, -85, -92.5, -99.7, -106.5, -112.3, -117.2]
_W = {.05: [.2, .5, .7, 1.0, 1.7, 2.7, 4.3, 6.2, 8.4, 10.6, 12.4, 13.6, 14.4, 15.0, 15.2, 15.0, 13.4, 11.0, 7.8, 4.2, 1.6, .5, .4, .4, .4, .4, .4],
      .5: [.75, 1.3, 1.55, 2.05, 2.95, 4.4, 6.3, 8.4, 10.6, 12.6, 14.3, 15.6, 16.4, 16.85, 17, 16.8, 15.6, 16.1, 14.2, 11.7, 8.8, 6.5, .5, .5, .5, .5, .5],
      2: [1.2, 1.85, 2.25, 2.95, 4.1, 5.8, 7.8, 9.95, 12.05, 13.95, 15.45, 16.6, 17.3, 17.68, 17.8, 17.7, 16.9, 15.3, 12.9, 9.8, 5.8, 3.0, .9, .6, .5, .5, .5],
      5: [.75, 1.45, 2.05, 3.1, 4.6, 6.5, 8.6, 10.8, 12.85, 14.6, 15.95, 16.95, 17.57, 17.9, 18, 17.95, 17.5, 16.45, 14.75, 12.4, 9.3, 6.9, 4.3, 1.4, .6, .5, .5],
      9.3: [.3, 1.2, 2.0, 3.4, 5.15, 7.2, 9.4, 11.55, 13.5, 15.05, 16.25, 17.08, 17.62, 17.92, 18, 18, 17.75, 16.7, 15.35, 13.75, 11.75, 10.1, 8.45, 6.7, 4.95, 3.3, 1.7],
      12.3: [.75, 1.95, 2.95, 4.55, 6.35, 8.35, 10.35, 12.2, 13.95, 15.3, 16.35, 17.12, 17.62, 17.92, 18, 18, 17.8, 16.85, 15.6, 14.25, 12.5, 11.1, 9.7, 8.3, 6.75, 5.25, 3.7],
      15.4: [1.8, 3.6, 4.85, 6.65, 8.35, 9.98, 11.5, 13.0, 14.4, 15.55, 16.45, 17.15, 17.62, 17.92, 18, 18, 17.8, 16.85, 15.75, 14.5, 12.9, 11.65, 10.4, 9.2, 7.9, 6.65, 5.3]}
_WT = {h: tab(list(zip(_Y, v))) for h, v in _W.items()}
STEM = tab([(h, 125.25-a) for h, a in [(0, 6.0), (.35, 4.9), (.9, 4.1), (1.9, 3.6), (3, 3.7), (4.3, 4.1), (6, 4.35), (8, 4.4), (9.3, 4.2), (11, 3.65), (13, 2.75), (15, 1.75), (17, .65), (18.3, 0)]])
STERNP = tab([(8.0, -118.5), (8.75, -119.4), (9.3, -120.85), (10.2, -122.35), (11.5, -123.7), (13, -124.6), (14.4, -125.08), (15.5, -125.25)])
PLAN = tab([(0, 0), (.05, .13), (.15, .2), (.3, .27), (.7, .36), (1.5, .46), (2.4, .56), (3.2, .63), (4.4, .73), (5.3, .805), (6.1, .87), (7, .935), (8.05, 1.0)])
def half(y, h):
    """half-breadth at station y, h over the baseline"""
    top = SHEER(y); hh = h if h <= 12.3 else 12.3+(h-12.3)/(top-12.3)*3.1
    w = tab([(q, t(y)) for q, t in _WT.items()])(hh)
    w *= 1-.045*max(0, 1-hh/9.3)*min(1, max(0, (abs(y)-20)/60))
    s = STEM(h)
    if y > 113.6:                                        # fine entry closing on the raked stem
        w0 = tab([(q, t(113.6)) for q, t in _WT.items()])(hh); d = max(0, (s-y))/(s-113.6)
        w = w0*d**(.82 if h > 6 else .62)
    if h > 8.0 and y < -112: w *= PLAN(max(0, y-STERNP(h)))
    return max(w, 0)
def deck_z(y, x=0):
    e = max(.3, half(y, SHEER(y))); return SHEER(y)-DRAFT+.30*(1-min(1, abs(x)/e)**2)*min(1, e/14)
