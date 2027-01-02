"""Steel Currents: Naval Battles. The Taiho's hull as the owner's five pictures of her have it (2 Jan 2027): one lens and five cameras were solved for them together, and her side was read through
them: the two strakes along her, the shelf that stands out of her side from abreast her fore lift to a little abaft her island with the wall set back over it, the flare of her shut-in bow up to
her flight deck, her low quarterdeck under the deck's after end. Under the water she is the body taiho_lines.py drew, drawn in to the breadth the pictures give her at the water. Metres: z from
her middle, y over her waterline."""
from kitship import table
from taiho_lines import L as OLD, T0
from hullform import FT
from stepform import StepHull, lin

TOP, SH, QD = 12.47, 7.92, 6.5                                                # under her flight deck, her shelf, her quarterdeck
Z1, Z2, ZB = 78.7, -13.7, -103.5                                              # her shelf's ends; the wall over her quarterdeck
E_ = .02
sheer = lin([(132, TOP), (Z1+E_, TOP), (Z1, SH), (Z2, SH), (Z2-E_, TOP), (ZB, TOP), (ZB-E_, 6.55), (-114, 6.55), (-122, 6.42), (-131.2, 6.35)])
up_ = lambda r: table(sorted(r))
WL = up_([(124.3, .0), (122, .18), (120, .3), (112.7, 1.04), (105, 2.25), (92, 3.94), (77.7, 6.3), (66, 8.6), (56, 10.3), (48, 11.1), (40, 11.6), (32, 12.0), (20, 12.62), (8, 12.68), (-17, 12.65), (-36, 12.55), (-55, 12.25), (-66, 11.9), (-75, 11.45), (-87, 10.4), (-97, 9.15), (-105, 8.0), (-112.5, 6.1), (-118, 4.4), (-123.6, 2.6), (-126.8, 1.5), (-128.6, .3)])
B54 = up_([(125.7, .1), (124, .85), (117, 2.7), (106, 4.25), (98, 5.15), (90, 6.35), (84, 7.35), (78.7, 8.6), (74.5, 9.35), (68.7, 9.95), (59, 10.6), (51, 11.55), (43, 12.4), (34, 13.0), (24, 13.25), (10, 13.35), (-6, 13.3), (-17, 12.95), (-36, 12.8), (-60, 12.6), (-76, 12.25), (-87.5, 11.55), (-97.6, 10.65), (-107, 9.75), (-115.5, 8.65), (-120, 7.55), (-123, 6.5), (-126.8, 4.7), (-129, 2.9), (-130.3, 1.4), (-130.9, 0)])
WALK = lin([(Z1, 11.2), (78.4, 14.0), (75.3, 14.6), (69.5, 15.2), (65.5, 15.55), (59.2, 16.45), (49.7, 17.0), (28, 17.05), (17.5, 16.8), (.5, 16.6), (Z2, 16.4)])
F76 = up_([(126.95, .1), (126.2, .8), (124.6, 2.2), (123, 3.1), (117.4, 4.5), (106, 5.7), (98, 6.45), (90, 7.45), (84.4, 8.3), (81.2, 9.3), (Z1, 10.6)])
FTOP = up_([(131.35, .1), (131.15, 2.0), (130.7, 3.8), (129.8, 5.9), (128, 7.5), (125.5, 8.9), (122.8, 9.85), (117, 10.35), (111, 10.9), (105, 11.65), (99, 12.25), (92.5, 12.75), (86, 13.3), (79.4, 13.75), (70, 13.8)])
A76 = up_([(Z2, 13.5), (-28, 13.4), (-43, 13.35), (-60, 13.25), (-70, 13.1), (-80, 12.85), (-88, 12.45), (-96, 12.05), (ZB, 11.65), (-108, 11.2), (-114, 10.4), (-118, 9.5), (-122, 8.2), (-125, 6.7), (-128, 4.6), (-130, 2.6), (-131.1, 0)])
AT_ = up_([(Z2, 14.75), (-28, 14.5), (-38, 14.3), (-50, 14.3), (-62, 14.3), (-74, 14.4), (-84, 14.6), (-92, 14.8), (ZB, 15.0)])
QE = up_([(ZB, 10.75), (-108.7, 10.3), (-114.7, 9.7), (-118, 8.95), (-122, 7.55), (-125, 6.1), (-128, 4.15), (-130, 2.3), (-131.2, 0)])
def B76(z): return F76(z) if z > Z1 else B54(z)+(WALK(z)-B54(z))*.87 if z >= Z2 else A76(z)
def B102(z):
    if z > Z1: a = F76(z); return a+(FTOP(z)-a)*(.3 if z > 110 else .3+(110-z)/31*.18)
    if z >= Z2: a = B76(z); return a+(WALK(z)-a)*(10.2-7.6)/(SH-7.6)
    return A76(z)+(AT_(z)-A76(z))*.62
def TOPZ(z): return FTOP(z) if z > Z1 else WALK(z) if z >= Z2 else AT_(z) if z >= ZB-.01 else QE(z)
def keel(z): return min(-.02, OLD.foot(OLD.f(z))*FT+OLD.base)
def under(z, u):
    k = keel(z); w = OLD.half(z, -.01) or .01; return OLD.half(z, min(0, k*(1-u)))*max(.3, min(1.15, WL(z)/w))
L = StepHull([(0, WL), (5.4, B54), (7.6, B76), (10.2, B102)], under, keel, sheer, TOPZ,
             stem=lin([(-9.7, 122.6), (-9.3, 123.6), (-8.6, 124.3), (-6, 124.5), (-3, 124.35), (0, 124.33), (1.35, 124.4), (3.2, 124.8), (5.5, 125.7), (7.9, 127.1), (9.16, 128.0), (10.8, 129.75), (11.5, 130.55), (TOP, 131.35)]),
             stern=lin([(-.3, -128.6), (0, -128.75), (3.9, -130.5), (6.35, -131.2)]), head=131.35, tail=-131.2, fore=96, aft=-112, flare=lambda z: 1.35 if z > Z1 else 1.0)
ZS = [131.35, 131.1, 130.7, 130.1, 129.3, 128.3, 127, 125.4, 123.5, 121.3, 118.8, 116, 113, 109.8, 106.5, 103, 99.5, 96, 92.5, 89, 86, 83, 81, Z1+E_, Z1, 78.4, 76.8, 75.3, 72, 68.7, 65.5, 62, 59, 55, 51, 47, 43, 38, 32, 26, 20, 13, 6, 0, -7, Z2, Z2-E_, -17, -22, -28, -36, -43, -50, -56, -62, -68, -74, -79, -84, -88, -92, -96, -100, ZB, ZB-E_, -106, -109, -112, -114.7, -117.2, -119.6, -121.8, -123.8, -125.6, -127.2, -128.6, -129.7, -130.5, -130.95, -131.2]
