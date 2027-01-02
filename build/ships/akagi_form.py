"""Steel Currents: Naval Battles. The Akagi's hull as the owner's five pictures of her have it (2 Jan 2027): one lens and five cameras were solved for them together, and her deck edge, the
fold of her blister, the long shelf of her 20 cm, her stem and her stern were read through them. Under the water she is the body akagi_lines.py drew, which lay on the pictures already.
Her sheer goes down in steps: a forecastle, a promenade deck from abreast her fore lift to abaft her high-angle guns, the low shelf her 20 cm stand on, her quarterdeck. Metres."""
from kitship import table
from akagi_lines import KEEL, WL, SOFT, VEE, T0, F0
from stepform import StepHull, lin

PD, LD, QD = 8.95, 4.72, 6.1                                                          # her promenade deck, the shelf, her quarterdeck
ZP0, ZP1, ZL1 = 59.6, -32.5, -98.0
sheer = lin([(130.34, 8.0), (127, 7.35), (123, 7.05), (117, 6.92), (100, 6.85), (80, 6.8), (64.9, 6.78), (61.6, 7.7), (ZP0, PD), (ZP1, PD), (-34.5, LD+.02), (-37, LD), (-60, LD+.08), (-85, LD+.12), (-96, LD+.12), (ZL1, LD+.3), (-103.6, QD-.08), (-112, QD), (-121, QD+.12), (-131, QD+.32)])
up_ = lambda r: table(sorted(r))
TOPZ = up_([(130.34, .12), (129.4, 1.0), (127.5, 2.0), (123, 3.45), (118.5, 4.6), (111, 6.25), (102, 7.85), (96, 8.7), (89.5, 9.65), (82, 10.3), (74, 11.05), (65, 12.1), (57, 13.05), (48, 14.0), (38, 14.95), (30, 15.5), (12, 15.85), (-4, 16.1), (-25, 16.3), (-34, 16.3),
             (-41, 16.05), (-47.7, 15.6), (-55, 15.1), (-61, 14.4), (-70.4, 13.3), (-77, 12.5), (-83, 11.5), (-88, 10.7), (-92.7, 9.85), (-99, 8.85), (-104, 7.95), (-110, 6.85), (-117, 5.45), (-122, 4.3), (-126, 3.15), (-128.5, 2.15), (-130.3, 1.2), (-130.67, .0)])
B2 = up_([(124.8, 0), (123, .35), (117, 1.75), (110, 3.3), (100, 5.6), (90, 7.75), (80, 9.75), (70, 11.5), (60, 12.95), (50, 14.0), (40, 14.65), (28, 15.0), (10, 15.15), (-20, 15.15), (-34, 15.0), (-45, 14.6), (-60, 13.6), (-75, 12.15), (-90, 9.95), (-100, 8.0), (-110, 5.9), (-118, 4.0), (-124, 2.2), (-129, 0)])
BLG = up_([(130, 0), (100, 0), (84, .12), (66, .3), (50, .32), (-60, .34), (-80, .25), (-98, .08), (-131, 0)])                       # how far the fold stands out past her waterline
W0 = lambda z: min(WL(F0-z), 15.66-BLG(z))
def B1(z): o = BLG(z); k = min(1, o/.12); return (W0(z)+o)*k+(W0(z)*.4+B2(z)*.6)*(1-k)


def under(z, u): f = F0-z; m, e = SOFT(f), VEE(f); return W0(z)*((1-m)*u**e+m*(1-(1-u)**7.0)**.42)
def keel(z): k = table(KEEL)(F0-z)-T0; return -8.6 if z > 104 else -8.6*(z-84)/20+k*(104-z)/20 if z > 84 else min(-.01, k)
L = StepHull([(0, W0), (.62, lambda z: W0(z)*.6+B1(z)*.4), (1.55, B1), (2.5, B2)], under, keel, sheer, TOPZ,
             stem=lin([(-8.7, 117.4), (-8.13, 117.9), (-3.69, 120.6), (0, 122.85), (1.5, 124.0), (3.0, 124.95), (4.6, 126.1), (6.2, 128.2), (7.3, 129.9), (7.7, 130.25), (8.0, 130.34)]),
             stern=lin([(.04, -127.45), (.7, -128.3), (1.7, -128.95), (2.9, -129.4), (4.1, -129.85), (5.4, -130.2), (6.42, -130.33)]),
             head=130.34, tail=-130.33, fore=95, aft=-108, flare=lambda z: 1+.5*max(0, min(1, (z-62)/50)))
ZS = [130.34, 130.2, 129.9, 129.4, 128.7, 127.8, 126.7, 125.4, 123.9, 122, 120, 117.5, 115, 112, 108.5, 105, 101, 97, 93, 89, 85, 81, 77, 73, 69, 64.9, 61.6, ZP0, 56, 52, 47, 42, 36, 30, 24, 18, 11, 4, -3, -10, -17, -24, -29, ZP1, -34.5, -37, -41, -46, -51, -56, -61, -66, -71, -76, -81, -86, -91, -96, ZL1, -100, -101.8, -103.6, -106, -108.5, -111, -113.5, -116, -118.5, -120.8, -123, -124.8, -126.3, -127.5, -128.5, -129.2, -129.7, -130.0, -130.2, -130.33]
if __name__ == '__main__':
    for z in (122, 110, 95, 80, 62, 58, 40, 10, -20, -33, -36, -60, -80, -97, -105, -118, -126): print(z, round(sheer(z), 2), [round(L.half(z, y), 2) for y in (-6, -3, -1, 0, 1.55, 2.5, 4.6, sheer(z))])
