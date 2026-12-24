"""USS Atlanta's lines. Her profile, her deck's sheer, both her ends, her keel and her
outlines at each deck are off the Navy's booklet of general plans for her class (Reno,
1946). The booklet holds no cross sections, so the body between is worked out: her beam of
53 feet, the breadth her deckhouses and passages need, her displacement, and the shape of
her in the photograph of her launch (fine and hollow at her foot, a knuckle along her bow
from the hawse aft, deep rise of floor, a wide square transom). Feet over the moulded base
line; frames four feet apart, 0 at her forward perpendicular, 132.5 at her after one."""
from hullform import Form
from kitship import table

WL = 18.75
KEEL = [(-.1, .9), (.4, .35), (1.4, 0), (60, 0), (88, 0), (92, .15), (96, .95), (100, 2.35), (104, 4.0), (108, 5.85), (112, 7.65), (116, 9.4), (124, 12.55), (131.0, 15.25), (132.4, 15.8)]
DECK = [(-1.76, 46.4), (0, 45.9), (2, 45.2), (5, 44.3), (10, 42.7), (15, 41.45), (21, 40.25), (28, 38.85), (35, 37.5), (42, 36.25), (49, 35.1), (56, 34.2), (63, 33.6), (72, 33.15), (84, 32.85), (100, 32.85), (112, 33.05), (124, 33.5), (133.8, 34.0)]
HALF = table([(0, 2.7), (2, 5.0), (5, 7.9), (10, 11.3), (15, 14.0), (21, 16.8), (28, 19.6), (35, 22.0), (42, 23.9), (49, 25.3), (56, 26.1), (63, 26.4), (80, 26.4), (88, 26.1), (96, 25.2), (104, 23.7), (112, 21.7), (120, 19.2), (128, 16.2), (131, 15.0)])
LOAD = table([(0, .5), (2, 1.15), (5, 2.55), (10, 5.0), (15, 7.6), (21, 10.9), (28, 14.8), (35, 18.5), (42, 21.7), (49, 24.1), (56, 25.7), (63, 26.4), (72, 26.5), (80, 26.45), (88, 26.1), (96, 25.1), (104, 23.3), (112, 20.7), (120, 17.3), (128, 13.4), (131, 11.8)])
FULL = table([(2, 1.05), (10, 1.12), (21, 1.32), (35, 1.75), (49, 2.35), (63, 2.75), (80, 2.65), (92, 2.35), (104, 2.1), (116, 2.0), (131, 2.0)])   # how full she is under water, frame by frame
kh, dh = table(KEEL), table(DECK)


def section(f):
    k, d, b, w, n = kh(f), dh(f), HALF(f), LOAD(f), FULL(f); out = []; foot = min(1.9, .25+f*.16) if f < 96 else 1.2
    for t in (0, .025, .07, .14, .23, .34, .46, .6, .76, 1): out.append((k+(WL-k)*t, foot+(w-foot)*(1-(1-t)**n)**(1/n)))
    fwd = max(0, 1-f/46)**.5; kn = WL+(d-WL)*.63; h = b-w                      # over it: flared to the knuckle, near upright from there
    a = .63+.35*fwd; out.append((lerp_(WL, kn, .34), w+h*(.34*.63*(1-fwd)+.2*fwd))); out.append((lerp_(WL, kn, .72), w+h*(.72*.63*(1-fwd)+.58*fwd))); out.append((lerp_(WL, kn, .93), w+h*(.93*.63*(1-fwd)+.885*fwd)))
    out += [(kn, w+h*a), (kn+.3, w+h*(a+.004)), (lerp_(kn, d, .5), w+h*(1+a)/2), (d-.9, b-.0), (d-.3, b-.08), (d, b-.5 if f > 12 else b-.12)]
    return out


def lerp_(a, b, t): return a+(b-a)*t


L = Form({f: section(f) for f in (2, 5, 10, 15, 21, 28, 35, 42, 49, 56, 63, 72, 80, 88, 96, 104, 112, 120, 128, 131)}, keel=KEEL, deck=DECK,
         stem=[(.9, -.05), (2.5, -.27), (4.8, -.33), (7.5, -.24), (10, -.12), (19, -.12), (23, -.16), (28.5, -.36), (33, -.62), (37.4, -.92), (42, -1.28), (46.4, -1.66)],
         stern=[(15.8, 132.3), (18.5, 132.5), (22, 132.75), (26, 133.05), (30, 133.4), (34, 133.75)],
         plan=[(0, 0), (.02, .3), (.05, .52), (.1, .7), (.18, .8), (.3, .87), (.5, .925), (.8, .96), (1.2, .985), (1.8, 1.0)],
         space=1.2192, f0=80.5/1.2192, base=-6.1, k0=(.9, 15.8), bar=.25)
STATIONS = [-1.66, -1.4, -1.05, -.6, -.1, .4, 1, 1.7, 2.6, 3.7, 5, 6.5, 8.2, 10, 12, 14.2, 16.6, 19, 21.5, 24, 26.6, 29.2, 32, 35, 38, 41, 44, 47, 50, 53, 56, 59.5, 63, 66.5, 70, 73.5, 77, 80.5, 84, 87, 90, 92.5, 95, 97.5, 100, 102.5, 105, 107.5, 110, 112.5, 115, 117.5, 120, 122.3, 124.5, 126.5, 128.3, 129.8, 131]
STERN = [2.2, 1.8, 1.45, 1.15, .88, .65, .46, .32, .21, .13, .08, .045, .02, 0]

if __name__ == '__main__':
    v = 0; N = 400
    for i in range(N):
        f = 131*(i+.5)/N; k = L.foot(f); d = L.d(f); s = 0; M = 60
        for j in range(M): h = k+(20-k)*(j+.5)/M; s += 2*L.b(f, (h-k)/(d-k))*(20-k)/M
        v += s*131*4/N
    print('displacement at 20 ft', round(v/35), 'tons; stem z', L.z(-1.66), 'stern z', L.z(133.75))
