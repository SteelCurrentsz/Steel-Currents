"""Steel Currents: Naval Battles. The Sovremenny's hull as the owner's three pictures of her have it (1 Jan 2027). A camera was solved for each, all three at once
with every pair of port and starboard corners lying square across her middle; her deck edges, waterline, stem, the sonar under it and her stern were read through them.
Her side is one surface, half(z, y). Metres: x to port, y over the waterline, z ahead of her middle."""
from hullform import FT
from kitship import table
from nakhimov_lines import Hull as Hull_, up, smooth

F0, T0 = 78.2, 5.9
ZB0, ZB1 = 25.0, 23.1                                                                    # where the side of her forecastle falls to the main deck, and where it has
FC = table(up([(79, 8.53), (78.2, 8.5), (70, 8.3), (64, 8.05), (55, 7.58), (48, 7.28), (43, 7.08), (37, 6.82), (31, 6.6), (22, 6.35)]))
MN = table(up([(30, 4.2), (16, 4.25), (0, 4.3), (-20, 4.33), (-35, 4.5), (-50, 4.72), (-65, 4.9), (-79, 5.15)]))
def TOP(z):
    if z >= ZB0: return FC(z)
    if z > ZB1: t = (z-ZB1)/(ZB0-ZB1); return MN(ZB1)+(FC(ZB0)-MN(ZB1))*t**1.15
    return MN(z)
EDGE = smooth([(78.2, .1), (77, .62), (75, 1.45), (70, 3.05), (62, 5.05), (54, 6.45), (46, 7.35), (38, 7.9), (31, 8.15), (23, 8.35), (12, 8.58), (0, 8.65), (-15, 8.65), (-30, 8.55), (-45, 8.42), (-58, 8.3), (-68, 8.15), (-76.4, 7.95), (-79, 7.85)])
WL = smooth([(69.7, 0), (67.5, .8), (63.5, 1.62), (59.4, 2.47), (55, 3.15), (50, 3.9), (45, 4.55), (40, 5.35), (34, 6.15), (28, 6.85), (21, 7.55), (15, 8.1), (8, 8.45), (0, 8.65), (-10, 8.62), (-20, 8.52), (-35, 8.32), (-50, 8.16), (-62, 7.85), (-69, 7.5), (-76, 6.9), (-79, 6.6)])
KEEL = table(up([(70, -8.2), (64.2, -8.2), (62.8, -8.25), (60.7, -7.98), (57.6, -6.85), (54.6, -5.95), (50, -5.9), (-34, -5.9), (-44, -5.6), (-54, -4.75), (-62, -3.7), (-70, -2.45), (-78, -1.15), (-80, -.85)]))
SOFT = smooth([(72, .02), (60, .14), (50, .38), (40, .64), (28, .84), (14, .95), (0, .98), (-18, .95), (-34, .84), (-48, .7), (-60, .58), (-80, .52)])
STEMY = table([(63.4, -8.2), (64.2, -8.05), (65.3, -7.17), (66.8, -4.39), (68.3, -1.38), (69.07, -.81), (69.7, 0), (72.63, 3.21), (75.23, 5.69), (78.2, 8.42)])
STEM = table([(-8.25, 63.2), (-8.05, 64.2), (-7.17, 65.3), (-4.39, 66.8), (-1.38, 68.3), (-.81, 69.07), (0, 69.7), (3.21, 72.63), (5.69, 75.23), (8.42, 78.2), (9, 78.3)])
# her transom's plan at the deck: (half breadth, z); raked forward as it goes down
STERN = [(7.9, -77.0), (7.6, -77.7), (7.05, -78.0), (4.5, -78.08), (2.2, -78.1), (0, -78.1)]


class Hull(Hull_):
    f0 = F0; Z1 = -76.4
    def z(s, f): return F0-f
    def f(s, z): return F0-z
    def y(s, h): return h*FT-T0
    def sheer(s, z): return TOP(z)
    def edge(s, z): return max(.06, EDGE(z))
    def deck(s, x, z, camber=.0): return (FC if z > ZB0-.2 else MN)(z)
    def k(s, f): return (KEEL(F0-f)+T0)/FT
    def half(s, z, y):
        t = FC(z) if z > 20 else MN(z); e = s.edge(z); y = min(y, max(TOP(z), 0))
        if z > 69.7 or (z > 63.2 and y < 0 and y <= STEMY(z)):
            a = STEMY(z)
            if y <= max(a, 0): return .08
            y -= a; t -= a; w = .08
        else: w = max(.08, WL(z))
        if y < 0:
            k = max(KEEL(z), STEMY(z) if z > 63.2 else -99); u = min(1, max(0, (y-k)/(-k))); m = SOFT(z); g = max(0, 1-(1-u)**3.4)**(1/1.7); return max(.08, w*((1-m)*u**1.1+m*g))
        return w+(e-w)*(min(1, y/max(.2, t)))**(1+.35*max(0, min(1, (z-20)/45)))

    def levels(s, z): k = KEEL(z); t = TOP(z); lo = [k+(0-k)*(i/15)**1.35 for i in range(16)]; return lo+[.3, .6]+[.6+(t-.6)*i/11 for i in range(1, 12)]
    def shell(s, p):
        Z = [78.16, 77.9, 77.5, 76.9, 76.1, 75.2, 74.1, 72.8, 71.4, 69.9, 68.3, 66.6, 64.9, 63.2, 61.5, 59.8, 58, 56.2, 54.4, 52.6, 50.8]+[48.8-2.15*i for i in range(12)]+[ZB0, 24.8, 24.5, 24.2, 23.9, 23.6, 23.3, ZB1]+[21.2-2.2*i for i in range(44)]+[-75.0, s.Z1]
        V, G = [], []; top0 = Z[0]
        def col(zd):
            o = []; fade = max(0, 1-(top0-zd)/30)**1.35
            for y in s.levels(zd): zz = zd+(STEM(y)-top0)*fade if zd > top0-30 else zd; yy = min(y, TOP(zz)) if y > 6 else y; o.append((s.half(zz, yy) if zd < top0 else .08, yy, zz))
            return o
        cols = [col(z) for z in Z]; ys = s.levels(s.Z1); E = s.edge(s.Z1); h = MN(-77)
        for x0, z0 in STERN:
            o = []
            for y in ys: r = max(0, h-y)*.13+max(0, -y)*.25; o.append((x0/E*s.half(s.Z1+r*.4, y) if x0 else 0.0, y, z0+r*(1 if z0 < -77.4 else .5)))
            cols.append(o)
        n, m = len(cols), len(ys)
        for sg in (1, -1):
            o = len(V); V += [(sg*x, y, z) for c in cols for x, y, z in c]
            for i in range(n-1):
                for j in range(m-1): q = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G.append(q if sg > 0 else q[::-1])
        o = n*m
        for j in range(m-1): G.append((j, j+1, o+j+1, o+j))
        for i in range(n-1): G.append((i*m, o+i*m, o+(i+1)*m, (i+1)*m))
        s.add(p, V, G, 'hull')


L = Hull()
