"""Steel Currents: Naval Battles. The Guangzhou's hull as the owner's three pictures of her have it (2 Jan 2027). A camera was solved for each, all three at once
with her stem and her stern set her length apart; her deck edge, her waterline, her cut-away forefoot with the sonar under it and her stern were read through them.
Her side is one surface, half(z, y), under one deck that climbs to her bow. Metres: x to port, y over the waterline, z ahead of her middle."""
from hullform import FT
from kitship import table
from nakhimov_lines import Hull as Hull_, up, smooth

F0, T0 = 77.0, 5.0
MN = smooth([(77, 9.62), (74, 9.3), (70, 8.92), (66, 8.52), (62, 8.13), (58, 7.75), (54, 7.38), (50, 7.02), (46, 6.67), (40, 6.17), (34, 5.72), (28, 5.28), (22, 4.88), (16, 4.57), (8, 4.36), (0, 4.28), (-10, 4.24), (-25, 4.18), (-40, 4.1), (-50, 4.02), (-60, 3.9), (-70, 3.8), (-77, 3.75)])
TOP = FC = MN
EDGE = smooth([(77, .08), (75.8, .6), (74, 1.18), (70, 2.25), (66, 3.28), (62, 4.22), (58, 5.03), (54, 5.72), (50, 6.28), (46, 6.74), (40, 7.25), (32, 7.74), (22, 8.08), (10, 8.27), (0, 8.3), (-15, 8.28), (-28, 8.18), (-36, 8.06), (-41, 7.97), (-46, 7.86), (-51, 7.7), (-56, 7.45), (-61, 7.1), (-66, 6.75), (-71, 6.38), (-77, 5.9)])
WL = smooth([(70.2, 0), (68, .28), (64.4, .66), (59, 1.45), (54.4, 2.26), (48, 3.4), (42.1, 4.38), (36, 5.15), (31.6, 5.66), (23.2, 6.5), (15.5, 7.12), (8, 7.56), (0, 7.8), (-10, 7.86), (-20, 7.8), (-30, 7.55), (-38, 7.2), (-46, 6.85), (-54, 6.5), (-62, 6.15), (-68, 5.85), (-77, 5.3)])
KEEL = table(up([(69, -4.95), (65.3, -4.95), (55, -5.0), (-28, -5.0), (-36, -4.75), (-44, -4.3), (-52, -3.6), (-60, -2.85), (-67, -2.3), (-72, -1.95), (-78, -1.8)]))
SOFT = smooth([(70, .03), (60, .1), (52, .26), (44, .5), (34, .74), (22, .9), (8, .97), (-8, .98), (-22, .93), (-34, .9), (-46, .9), (-58, .93), (-78, .95)])
STEMY = table([(65.2, -4.95), (65.4, -4.85), (68.0, -3.0), (70.2, 0), (72.4, 3.2), (74.7, 6.45), (77.0, 9.62)])
STEM = table([(-5.0, 65.1), (-4.85, 65.4), (-3.0, 68.0), (0, 70.2), (3.2, 72.4), (6.45, 74.7), (9.62, 77.0), (10, 77.1)])
# her stern's plan at the deck: (half breadth, z); upright to a fold, then sloped in under her to the waterline
STERN = [(6.28, -72.3), (6.05, -73.3), (5.55, -74.4), (4.55, -75.45), (3.2, -76.35), (1.6, -76.9), (0, -77.0)]
Z1 = -71.0
def rake(y): return (3.77-y)*.3 if y > 2.9 else .26+(2.9-y)*1.07


class Hull(Hull_):
    f0 = F0; Z1 = Z1
    def z(s, f): return F0-f
    def f(s, z): return F0-z
    def y(s, h): return h*FT-T0
    def sheer(s, z): return TOP(z)
    def edge(s, z): return max(.06, EDGE(z))
    def deck(s, x, z, camber=.0): return MN(z)
    def k(s, f): return (KEEL(F0-f)+T0)/FT
    def half(s, z, y):
        t = MN(z); e = s.edge(z); y = min(y, t)
        if z > 70.2 or (z > 65.1 and y < 0 and y <= STEMY(z)):
            a = STEMY(z)
            if y <= max(a, 0): return .08
            y -= a; t -= a; w = .08
        else: w = max(.08, WL(z))
        if y < 0:
            k = max(KEEL(z), STEMY(z) if z > 65.1 else -99); u = min(1, max(0, (y-k)/(-k))); m = SOFT(z); g = max(0, 1-(1-u)**3.2)**(1/1.7); return max(.08, w*((1-m)*u**1.1+m*g))
        return w+(e-w)*(min(1, y/max(.2, t)))**(1+.45*max(0, min(1, (z-15)/40)))

    def levels(s, z): k = KEEL(z); t = TOP(z); lo = [k+(0-k)*(i/15)**1.3 for i in range(16)]; return lo+[.3, .6]+[.6+(t-.6)*i/11 for i in range(1, 12)]
    def shell(s, p):
        Z = [76.98, 76.7, 76.3, 75.7, 75.0, 74.1, 73.0, 71.8, 70.6, 69.4, 68.2, 66.9, 65.6, 64.3, 62.9, 61.5, 60, 58.5, 57, 55.4, 53.8, 52.2, 50.6]+[48.8-2.1*i for i in range(57)]+[-70.0, Z1]
        V, G = [], []; top0 = Z[0]
        def col(zd):
            o = []; fade = max(0, 1-(top0-zd)/30)**1.35
            for y in s.levels(zd): zz = zd+(STEM(y)-top0)*fade if zd > top0-30 else zd; yy = min(y, TOP(zz)) if y > 6 else y; o.append((s.half(zz, yy) if zd < top0 else .08, yy, zz))
            return o
        cols = [col(z) for z in Z]; ys = s.levels(Z1); E = s.edge(Z1)
        for x0, z0 in STERN:
            o = []
            for y in ys: zz = min(Z1-.02-.03*(1-x0/6.1), z0+rake(y)); o.append((x0/E*s.half(zz, y)*(E/s.edge(zz)) if x0 else 0.0, y, zz))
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
