"""Steel Currents: Naval Battles. The Soryu's hull as the owner's five pictures of her have it (2 Jan 2027): one lens and five cameras were solved for them together, and her sheer, the breadth of
her decks, her stem and her stern were read through them. Under the water she is the cruiser's body soryu_lines.py drew. Her sheer goes down and up in steps: a forecastle falling to her
fore hangar, a long upper deck under her hangars, her quarterdeck. Metres: z from her middle, y over her waterline."""
from kitship import table
from soryu_lines import L as OLD, T0
from hullform import FT
from stepform import StepHull, lin

FC, PD, QD = 6.5, 7.6, 5.35                                                              # her forecastle abreast her hangar, her upper deck, her quarterdeck
ZS1, ZB = 61.5, -93.4
sheer = lin([(113.2, 8.45), (110, 8.1), (106.6, 7.8), (102.6, 7.5), (98, 7.12), (93.8, 6.85), (88, 6.62), (78, 6.5), (ZS1+.6, 6.36), (ZS1+.5, 7.88), (51.2, 7.87), (16, 7.85), (-55, 7.65), (ZB, 7.53), (ZB-.5, 5.33), (-97, QD), (-103, 5.5), (-108, 5.66), (-110.3, 5.95), (-113.2, 6.2)])
up_ = lambda r: table(sorted(r))
TOPZ = up_([(113.2, .1), (112.6, 1.5), (111.2, 2.75), (109, 3.9), (106, 4.9), (103, 5.5), (98, 6.75), (92.3, 8.15), (86, 9.05), (79.4, 9.9), (73.9, 10.55), (67, 11.05), (60, 11.1), (50, 11.1), (20, 11.1), (-40, 11.1), (-60, 11.05), (-70, 10.9), (-76, 10.65), (-84, 10.15), (-90, 9.45), (-93.3, 8.95), (-94, 8.1), (-97, 7.98), (-100, 7.6), (-104, 6.4), (-107, 5.35), (-109, 4.55), (-111, 3.25), (-112.6, 1.6), (-113.2, 0)])
LOW = up_([(113.2, .08), (110, 1.2), (106, 2.35), (102, 3.3), (98, 4.2), (92, 5.55), (86, 6.85), (78, 8.4), (70, 9.6), (62, 10.4), (52, 10.85), (40, 11.05), (-40, 11.05), (-60, 10.85), (-76, 10.2), (-86, 9.0), (-94, 7.3), (-100, 6.1), (-105, 4.6), (-109, 2.6), (-111.5, 1.0), (-113.2, 0)])
def keel(z): return min(-.02, OLD.foot(OLD.f(z))*FT+OLD.base)
def W0(z): return OLD.half(z, .0)
def under(z, u):
    k = keel(z); return OLD.half(z, min(0, k*(1-u)))
L = StepHull([(0, W0), (1.35, lambda z: W0(z)*.55+LOW(z)*.45), (3.9, LOW), (5.1, lambda z: LOW(z)*.25+TOPZ(z)*.75 if sheer(z) > 6.9 else LOW(z)*.6+TOPZ(z)*.4)], under, keel, sheer, TOPZ,
             stem=lin([(-7.7, 100.5), (-7.3, 103.5), (-6.2, 106.4), (-4.6, 108.4), (-2, 109.8), (0, 110.45), (2.5, 110.95), (5.8, 111.75), (7.2, 112.5), (8.45, 113.2)]),
             stern=lin([(-.3, -110.25), (.6, -110.5), (2.1, -110.95), (3.6, -111.9), (5, -112.85), (6.2, -113.2)]), head=113.2, tail=-113.2, fore=84, aft=-97)
ZS = [113.2, 113.0, 112.6, 112, 111.2, 110.2, 109, 107.6, 106, 104, 102, 99.8, 97.4, 95, 92, 89, 86, 83, 80, 77, 74, 71, 68, 65, ZS1+.6, ZS1+.5, 58, 54.5, 51.2, 47, 43, 38, 32, 26, 20, 14, 8, 2, -4, -10, -16, -22, -28, -34, -40, -45, -50, -55, -60, -65, -70, -75, -80, -84, -88, -91, ZB, ZB-.5, -95.4, -97, -98.8, -100.6, -102.4, -104.2, -106, -107.6, -109, -110.2, -111.2, -112, -112.6, -113.0, -113.2]
if __name__ == '__main__':
    for z in (111, 108, 104, 98, 90, 80, 70, 62, 55, 40, 0, -50, -70, -85, -93, -98, -104, -109, -112): print(z, round(sheer(z), 2), round(keel(z), 2), [round(L.half(z, y), 2) for y in (-7, -6, -4, -2, -.5, 0, 1.35, 3.9, 5.1, sheer(z))])
