"""Steel Currents: Naval Battles. The Slava's hull as the owner's three pictures of her have it (1 Jan 2027). A camera was solved for each, all three together with
her waterline, and her deck edges, her waterline, her stem and the sonar under it, the fall of her side to the quarterdeck and her stern were read through them.
Her side is one surface, half(z, y). Metres: x to port, y over the waterline, z ahead of her middle."""
import math
from hullform import FT, spline
from kitship import table
from nakhimov_lines import Hull as Hull_, up, smooth

F0, T0 = 93.0, 6.4
ZA0, ZA1 = -65.6, -70.4                                                                  # where her side begins to fall to the quarterdeck, and where it has
MN = table(up([(93, 10.5), (88, 10.08), (82, 9.58), (75, 9.0), (66, 8.35), (55, 7.66), (42, 7.0), (28, 6.72), (10, 6.6), (-10, 6.5), (-95, 6.45)]))
QD = table([(-95, 4.05), (-60, 4.05)])
def TOP(z):
    "how high her side stands"
    if z >= ZA0: return MN(z)
    if z > ZA1: t = (z-ZA1)/(ZA0-ZA1); return 4.05+(MN(ZA0)-4.05)*t**1.75
    return 4.05
EDGE = smooth([(93.0, .1), (91.4, .8), (88, 2.05), (82, 4.3), (75, 6.15), (66, 7.72), (55, 8.95), (42, 9.72), (28, 10.05), (10, 10.25), (-10, 10.15), (-30, 9.95), (-50, 9.75), (-65, 9.6), (-73, 9.3), (-79, 8.85), (-84, 8.4), (-87.4, 8.0), (-95, 6.9)])
WL = smooth([(81.5, 0), (79, .45), (75, 1.1), (70, 1.97), (65, 2.9), (60, 3.75), (55, 4.66), (50, 5.56), (45, 6.3), (40, 7.02), (35, 7.6), (30, 8.05), (25, 8.38), (20, 8.62), (10, 8.95), (0, 9.08), (-15, 9.17), (-30, 9.12), (-45, 8.94), (-55, 8.74), (-65, 8.4), (-75, 7.85), (-82, 7.25), (-88, 6.55), (-95, 5.6)])
KEEL = table(up([(94, -7.92), (72.6, -7.92), (70.8, -7.66), (68, -7.05), (65, -6.55), (61.5, -6.35), (58, -6.3), (-44, -6.3), (-52, -6.0), (-60, -5.2), (-68, -4.35), (-76, -3.55), (-84, -2.85), (-95, -1.95)]))
SOFT = smooth([(83, .02), (70, .12), (58, .36), (46, .64), (34, .84), (20, .95), (0, 1), (-22, .97), (-40, .84), (-55, .68), (-70, .56), (-82, .52), (-95, .52)])
STEM = table([(-7.95, 73.6), (-7.86, 74.3), (-7.36, 75.7), (-6.44, 76.7), (-3.71, 78.83), (0, 81.5), (2.06, 83.44), (5.16, 86.5), (7.76, 89.4), (10.6, 92.96)])
STEMY = table([(73.6, -7.95), (74.3, -7.86), (75.7, -7.36), (76.7, -6.44), (78.83, -3.71), (81.5, 0), (83.44, 2.06), (86.5, 5.16), (89.4, 7.76), (92.96, 10.5)])
# her transom's plan at the deck: (half breadth, z); raked forward as it goes down
STERN = [(7.98, -87.9), (7.85, -89.1), (7.6, -90.0), (6.35, -91.2), (5.6, -91.72), (3.2, -91.94), (0, -92.0)]


class Hull(Hull_):
    f0 = F0; Z1 = -87.4
    def z(s, f): return F0-f
    def f(s, z): return F0-z
    def y(s, h): return h*FT-T0
    def sheer(s, z): return TOP(z)
    def edge(s, z): return max(.06, EDGE(z))
    def deck(s, x, z, camber=.0): return (MN if z > ZA0-.3 else QD)(z)
    def k(s, f): return (KEEL(F0-f)+T0)/FT
    def half(s, z, y):
        t = MN(z) if z > ZA1-14 else 4.05; e = s.edge(z); y = min(y, TOP(z))
        if z > 81.5 or (z > 73.6 and y < 0 and y <= STEMY(z)):
            a = STEMY(z)
            if y <= max(a, 0): return .08
            y -= a; t -= a; w = .08
        else: w = max(.08, WL(z))
        if y < 0:
            k = max(KEEL(z), STEMY(z) if z > 73.6 else -99); u = min(1, max(0, (y-k)/(-k))); m = SOFT(z); g = max(0, 1-(1-u)**3.4)**(1/1.7); return max(.08, w*((1-m)*u**1.15+m*g))
        return w+(e-w)*(min(1, y/max(.2, t)))**(1+.45*max(0, min(1, (z-20)/45)))

    def levels(s, z): k = KEEL(z); t = TOP(z); lo = [k+(0-k)*(i/15)**1.35 for i in range(16)]; return lo+[.3, .6]+[.6+(t-.6)*i/11 for i in range(1, 12)]
    def shell(s, p):
        Z = [92.96, 92.7, 92.3, 91.7, 90.9, 90.0, 88.8, 87.4, 85.8, 84, 82, 80, 78, 76, 74, 72, 69.5, 67]+[64.5-2.4*i for i in range(54)]+[ZA0, -65.9, -66.3, -66.8, -67.4, -68.1, -68.9, -69.7, ZA1, -72, -74, -76.5, -79, -81.5, -84, -86, s.Z1]
        V, G = [], []; top0 = Z[0]
        def col(zd):
            o = []; fade = max(0, 1-(top0-zd)/34)**1.35
            for y in s.levels(zd): zz = zd+(STEM(y)-top0)*fade if zd > top0-34 else zd; yy = min(y, TOP(zz)) if y > 6 else y; o.append((s.half(zz, yy) if zd < top0 else .08, yy, zz))
            return o
        cols = [col(z) for z in Z]; ys = s.levels(s.Z1); E = s.edge(s.Z1)
        for x0, z0 in STERN:
            o = []
            for y in ys: r = max(0, 4.05-y)*(.34 if y > 0 else .34)+max(0, -y)*.3; zz = z0+r*(1 if z0 < -88 else .5); o.append((x0/E*s.half(s.Z1+r*.5, y) if x0 else 0.0, y, zz))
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
