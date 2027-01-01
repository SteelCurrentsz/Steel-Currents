"""Steel Currents: Naval Battles. The Admiral Nakhimov's hull as the owner's four pictures of her have it (1 Jan 2027). A camera was solved for each, all four
together with her waterline, and her deck edges, her waterline, her stem with the sonar's bulb, the breaks of her decks and her stern were read through them.
Her side is one surface, half(z, y); three decks are laid on it, each at its own level, with a slant of plate where one leaves off. Metres."""
import math
from hullform import FT, spline
from kitship import table

F0 = 126.0
up = lambda rows: sorted((a, b) for a, b in rows)
def smooth(rows): r = up(rows); f = spline([a for a, _ in r], [b for _, b in r]); lo, hi = r[0][0], r[-1][0]; return lambda z: f(min(hi, max(lo, z)))
ZF0, ZF1, ZA0, ZA1 = 70.2, 68.7, -83.4, -88.0                                           # the break of her forecastle, head and foot; that of her quarterdeck
FC = table(up([(69, 13.1), (80, 13.35), (92, 13.75), (104, 14.25), (115, 14.8), (126.2, 15.4)]))            # her forecastle deck, her main deck, her quarterdeck
MN = table(up([(80, 10.75), (69, 10.5), (55, 10.3), (42, 10.1), (20, 9.6), (0, 9.2), (-40, 9.0), (-90, 9.2)]))
QD = table(up([(-83, 7.4), (-100, 7.12), (-126.5, 6.8)]))
def TOP(z):
    "how high her side stands"
    if z >= ZF0: return FC(z)
    if z > ZF1: t = (z-ZF1)/(ZF0-ZF1); return MN(ZF1)+t*(FC(ZF0)-MN(ZF1))
    if z >= ZA0: return MN(z)
    if z > ZA1: t = (z-ZA1)/(ZA0-ZA1); return QD(ZA1)+(MN(ZA0)-QD(ZA1))*t**2.2
    return QD(z)
EDGE = smooth([(126.05, .1), (124.2, .95), (121, 2.5), (115, 4.7), (107.8, 6.75), (101, 7.95), (94, 9.05), (87, 9.95), (79.5, 10.7), (69, 11.25), (59, 11.6), (50, 11.9), (43, 12.25), (30, 12.65), (15, 12.95), (0, 13.0), (-20, 12.95), (-40, 12.95), (-53, 13.1), (-71, 13.35), (-83.5, 13.6), (-90, 13.75), (-98, 13.7), (-108, 13.35), (-115, 12.8), (-121.2, 11.9), (-128, 10.6)])
WL = smooth([(108.35, 0), (106, .5), (100, 1.5), (95, 2.45), (90, 3.4), (85, 4.4), (80, 5.5), (75, 6.5), (70, 7.5), (65, 8.4), (60, 9.08), (55, 9.82), (50, 10.6), (40, 11.58), (30, 12.2), (20, 12.6), (10, 12.85), (0, 13.02), (-20, 13.0), (-40, 12.86), (-60, 12.75), (-80, 12.72), (-90, 12.55), (-100, 12.2), (-110, 11.7), (-118, 11.05), (-128, 9.9)])
KEEL = table(up([(112, -9.1), (-62, -9.1), (-72, -8.7), (-82, -7.5), (-92, -5.8), (-102, -4.1), (-112, -2.6), (-119, -1.75), (-128, -1.2)]))
KN = table(up([(126, 13.6), (105, 10.9), (90, 10.6), (83, 9.2), (75, 7.8), (68, 7.0), (44, 7.2), (31, 7.0), (-53, 6.5), (-76, 6.42), (-77.4, 6.3), (-83.6, 3.3), (-85, 3.15), (-128, 2.9)]))   # the long fold along her side
SOFT = smooth([(112, .02), (95, .12), (80, .38), (65, .66), (50, .86), (30, .97), (0, 1), (-30, .98), (-55, .8), (-70, .6), (-85, .42), (-105, .36), (-128, .36)])
STEM = table([(-9.2, 100.0), (-6.5, 105.0), (-4, 107.2), (-2.1, 108.0), (0, 108.35), (.4, 108.8), (4.4, 112.2), (8.8, 117.15), (12.9, 122.7), (15.5, 126.2)])
STEMY = table([(100.0, -9.2), (105.0, -6.5), (107.2, -4), (108.0, -2.1), (108.35, 0), (112.2, 4.4), (117.15, 8.8), (122.7, 12.9), (126.2, 15.4)])


class Hull:
    last, f0, bar = 236, F0, .16
    def z(s, f): return F0-f
    def f(s, z): return F0-z
    def y(s, h): return h*FT-9.1
    def sheer(s, z): return TOP(z)
    def edge(s, z): return max(.06, EDGE(z))
    def deck(s, x, z, camber=.0): return (FC if z > ZF0 else MN if z > ZA0 else QD)(z)
    def k(s, f): return (KEEL(F0-f)+9.1)/FT
    def half(s, z, y):
        t = TOP(z); y = min(y, t); e = s.edge(z)
        if z > 108.35 or (z > 99 and y < 0 and y <= STEMY(z)):                            # over her rake, or under her forefoot
            a = STEMY(z)
            if y <= max(a, 0): return .08
            y -= a; t -= a; kn = KN(z)-a; w = .08
        else: w = max(.08, WL(z)); kn = KN(z)
        if y < 0:
            k = max(KEEL(z), STEMY(z) if z > 100 else -99); u = min(1, max(0, (y-k)/(-k))); m = SOFT(z); g = max(0, 1-(1-u)**3.6)**(1/1.6); return max(.08, w*((1-m)*u**1.15+m*g))
        hol = 1+.75*max(0, min(1, (z-35)/50)); q = .9 if z > 0 else .86        # a hollow flare to the fold, all but upright over it
        if .3 < kn < t-.3: b = w+(e-w)*q; return w+(b-w)*(y/kn)**hol if y < kn else b+(e-b)*(y-kn)/(t-kn)
        return w+(e-w)*(y/t)**hol

    def levels(s, z):
        k = KEEL(z); t, kn = TOP(z), KN(z); kn = min(kn, t-.35)
        lo = [k+(0-k)*(i/15)**1.35 for i in range(16)]; return lo+[.3, .6]+[.6+(kn-.6)*i/9 for i in range(1, 10)]+[kn+(t-kn)*i/4 for i in range(1, 5)]
    def shell(s, p):
        Z = [126.2, 125.9, 125.4, 124.7, 123.8, 122.7, 121.3, 119.6, 117.6, 115.4, 113, 110.5, 108, 105.5, 103, 100.5, 98, 95, 92, 89, 86, 83, 80, 77, 74, 72, ZF0, 69.95, 69.7, 69.2, ZF1, 67, 64.5]+[62-3.0*i for i in range(48)]+[-81, ZA0, -83.9, -84.5, -85.2, -86, -86.9, ZA1, -90, -92.5, -95, -98, -101, -104, -107, -110, -113, -115.5, -117.5]
        V, G = [], []; top0 = Z[0]; rows = None; sg0 = []
        def col(zd):
            L_ = s.levels(zd); o = []; fade = max(0, 1-(top0-zd)/46)**1.35
            for y in L_:
                zz = zd+(STEM(y)-top0)*fade if zd > top0-46 else zd; yy = min(y, TOP(zz)) if y > 9 else y; o.append((s.half(zz, yy) if zd < top0 else .08, yy, zz))
            return o
        cols = [col(z) for z in Z]; n0 = len(cols); ys = s.levels(-117.5); E = s.edge(-121.2)
        # her transom: its plan at each level the deck's own, raked forward as it goes down
        for x0, z0 in ((12.15, -119.8), (11.9, -121.2), (11.0, -122.5), (9.4, -123.9), (7.9, -125.0), (6.4, -125.9), (3.5, -126.2), (0, -126.25)):
            o = []
            for y in ys: r = max(0, (6.8-y))*.48; zz = z0+r; zz = max(zz, -126.3); o.append((x0/E*min(s.half(-121.2+r, y), 99) if x0 else 0.0, y, zz))
            cols.append(o)
        n, m = len(cols), len(ys)
        for sg in (1, -1):
            o = len(V); V += [(sg*x, y, z) for c in cols for x, y, z in c]
            for i in range(n-1):
                for j in range(m-1): q = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G.append(q if sg > 0 else q[::-1])
        o = n*m
        for j in range(m-1): G.append((j, j+1, o+j+1, o+j))
        for i in range(n-1): G.append((i*m, o+i*m, o+(i+1)*m, (i+1)*m))
        s.add(p, V, G, 'hull'); s.top = [c[-1] for c in cols]; s.bottom = [c[0] for c in cols]
    def add(s, p, V, F, mat):
        key = {}; W = []; idx = []
        for v in V:
            k = tuple(round(a, 4) for a in v)
            if k not in key: key[k] = len(W); W.append(v)
            idx.append(key[k])
        out = []
        for f in F:
            q = []; [q.append(idx[i]) for i in f if not q or idx[i] != q[-1]]
            if len(q) > 1 and q[0] == q[-1]: q.pop()
            if len(set(q)) > 2: out.append(tuple(q))
        p.add(W, out, mat)


L = Hull()
if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-122, 108, 1.0)
    for z in zs: ys = np.linspace(KEEL(z), 0, 50); A.append(2*np.trapezoid([L.half(z, y) for y in ys], ys))
    print('tonnes', round(sum(A)*1.025), 'Cm %.3f' % (max(A)/26/9.1)); print([(z, round(L.half(z, 0), 2), round(L.half(z, 7), 2), round(L.edge(z), 2)) for z in range(-120, 127, 20)])
