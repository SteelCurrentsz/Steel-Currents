"""Steel Currents: Naval Battles. The Charles de Gaulle's hull as the owner's four pictures of her have it (2 Jan 2027). A camera was solved for each, all four together; her stem, the fold that runs up her bow, her waterline and her square
stern with the corner cut off it were read through them, and the edge of her flight deck. Her side is one surface, half(z, y), up to just under her flight deck. Metres: x to port, y over the waterline, z ahead of her middle."""
from hullform import FT
from kitship import table
from nakhimov_lines import Hull as Hull_, up, smooth

F0, T0 = 131.0, 9.4
FD = 18.0                                                                                # her flight deck
HT = 17.0                                                                                # how high her plating runs under it
TOP = lambda z: HT
EDGE = smooth([(130.7, 12.3), (126, 12.6), (118, 12.9), (108, 13.2), (99, 13.5), (90, 14.1), (82, 14.7), (69, 15.5), (61, 15.9), (50, 16.0), (40, 15.75), (20, 15.6), (-20, 15.6), (-70, 15.7), (-90, 16.1), (-110, 16.8), (-124, 17.1), (-131, 17.2)])
KB = smooth([(130.7, 11.2), (118, 11.7), (108, 12.5), (99, 13.1), (90, 13.8), (82, 14.3), (69, 15.2), (61, 15.6), (50, 15.75), (40, 15.6), (20, 15.5), (-20, 15.5), (-70, 15.5), (-90, 15.6), (-110, 15.8), (-124, 15.8), (-131, 15.7)])    # how broad she is along the fold
KN = table(up([(131, 16.2), (110, 16.1), (98.9, 15.4), (90, 13.9), (81.8, 12.3), (69.1, 8.7), (61.5, 6.1), (50.3, 4.6), (40, 4.3), (-80, 4.3), (-100, 5.0), (-116, 5.7), (-131, 5.7)]))
WL = smooth([(118.2, 0), (115, 1.0), (112, 2.0), (106, 3.55), (100, 5.0), (90, 7.3), (80, 9.3), (70, 11.6), (60, 13.8), (50, 15.1), (40, 15.6), (20, 15.75), (-40, 15.75), (-65, 15.6), (-85, 14.9), (-100, 13.8), (-115, 12.2), (-124, 10.6), (-131, 9.0)])
KEEL = table(up([(118.3, -8.0), (60, -8.5), (0, -9.1), (-60, -9.4), (-104, -9.4), (-106.5, -8.6), (-109, -6.9), (-112, -5.0), (-116, -2.9), (-119.5, -1.8), (-123, -1.15), (-127, -.5), (-131, -.15)]))
SOFT = smooth([(118, .02), (105, .1), (90, .28), (75, .5), (60, .74), (45, .9), (25, .98), (0, 1), (-40, .98), (-65, .84), (-85, .6), (-100, .42), (-112, .5), (-131, .9)])
STEM = table([(-9.5, 115.6), (-8.0, 116.0), (-7.0, 117.4), (-5.5, 118.2), (0, 118.2), (3, 118.2), (5.2, 118.9), (7.1, 120), (9.8, 122.6), (12.1, 126), (14.4, 130.3), (15.0, 130.7), (17.2, 130.75)])
STEMY = table([(115.6, -9.5), (116.0, -8.0), (117.4, -7.0), (118.2, -5.5), (118.22, 3), (118.9, 5.2), (120, 7.1), (122.6, 9.8), (126, 12.1), (130.3, 14.4), (130.75, 15.0)])
ZS = -130.75


class Hull(Hull_):
    f0, last = F0, 262
    def z(s, f): return F0-f
    def f(s, z): return F0-z
    def y(s, h): return h*FT-T0
    def sheer(s, z): return HT
    def edge(s, z): return max(.06, EDGE(z))
    def deck(s, x, z, camber=.0): return HT
    def k(s, f): return (KEEL(F0-f)+T0)/FT
    def half(s, z, y):
        z = max(z, -131); t = HT; y = min(y, t); e = s.edge(z); kb = KB(z); kn = KN(z)
        if z > 118.2 or (z > 115.7 and y < 0 and y <= STEMY(z)):
            a = STEMY(z)
            if y <= max(a, 0): return .1
            w = .1; kn = max(kn, a+.6); q = min(1, (y-a)/(kn-a)); return w+(kb-w)*q**(1.0-.45*min(1, (z-118.2)/12)) if y < kn else kb+(e-kb)*(y-kn)/max(.01, t-kn)
        w = max(.1, WL(z))
        if y < 0:
            k = max(KEEL(z), STEMY(z) if z > 115.7 else -99); u = min(1, max(0, (y-k)/(-k))); m = SOFT(z); g = max(0, 1-(1-u)**3.4)**(1/1.7); return max(.1, w*((1-m)*u**1.1+m*g))
        hol = 1+.75*max(0, min(1, (z-62)/40)); u = y/kn
        if z < -95: hol = lerp_(1, .62, min(1, (-95-z)/25))
        return w+(kb-w)*u**hol if y < kn else kb+(e-kb)*(y-kn)/(t-kn)
    def levels(s, z):
        k = KEEL(z); t = HT; kn = min(KN(z), t-.35)
        lo = [k+(0-k)*(i/15)**1.35 for i in range(16)]; return lo+[.3, .6]+[.6+(kn-.6)*i/10 for i in range(1, 11)]+[kn+(t-kn)*i/4 for i in range(1, 5)]
    def shell(s, p):
        Z = [130.7, 130.3, 129.6, 128.6, 127.4, 126, 124.4, 122.6, 120.8, 119, 117.2, 115, 112.6, 110, 107.4, 104.6, 101.8, 98.9, 96, 93, 90, 87, 84, 81.8, 79, 76, 72.6, 69.1, 65.4, 61.5, 57.6, 54, 50.3, 46, 42]+[38-4.0*i for i in range(28)]+[-73, -76, -80, -84, -88, -92, -96, -99, -102, -104, -105.5, -107, -109, -111, -113, -115, -117, -119.5, -122, -125, -128, ZS]
        V, G, top0 = [], [], Z[0]
        def col(zd):
            o = []; fade = max(0, 1-(top0-zd)/44)**1.3
            for y in s.levels(zd): zz = zd+(STEM(y)-top0)*fade if zd > top0-44 else zd; o.append((s.half(zz, y) if zd < top0 else .1, y, zz))
            return o
        cols = [col(z) for z in Z]; n, m = len(cols), len(cols[0])
        for sg in (1, -1):
            o = len(V); V += [(sg*x, y, z) for c in cols for x, y, z in c]
            for i in range(n-1):
                for j in range(m-1): q = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G.append(q if sg > 0 else q[::-1])
        o = n*m
        for j in range(m-1): G.append((j, j+1, o+j+1, o+j)); a = (n-1)*m+j; G.append((a, o+a, o+a+1, a+1))          # her stem's edge, and her flat stern
        for i in range(n-1): G.append((i*m, o+i*m, o+(i+1)*m, (i+1)*m))
        s.add(p, V, G, 'hull'); s.top = [c[-1] for c in cols]; s.bottom = [c[0] for c in cols]


def lerp_(a, b, t): return a+(b-a)*t
L = Hull()
# the edge of her flight deck, port and starboard: [z, how far out], from her bow aft
PE = [(130.75, 12.9), (130.3, 13.4), (129.6, 13.5), (100, 15.5), (69.5, 17.4), (60.3, 34.9), (59.4, 35.5), (42, 36.3), (31, 34.6), (20, 32.3), (4, 30.2), (-25, 28.7), (-50, 27.0), (-74, 24.5), (-97, 23.5), (-119, 21), (-129, 18.6), (-130.3, 18.0), (-130.75, 17.2)]
SE = [(130.75, 12.9), (130.3, 13.4), (129.6, 13.5), (116.5, 14.0), (98.9, 16.1), (85.6, 17.7), (80.9, 20.5), (74, 22.4), (66, 25.1), (56.6, 28.2), (38, 28.0), (26, 28.5), (10, 30.6), (-60, 30.6), (-83.5, 30.4), (-116.9, 27.6), (-117.1, 19.9), (-129.9, 18.1), (-130.4, 17.8), (-130.75, 17.2)]
po, so = table([(-z, b) for z, b in PE]), table([(-z, b) for z, b in SE])
PO = lambda z: po(-z); SO = lambda z: so(-z)
if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-128, 117, 1.0)
    for z in zs: ys = np.linspace(KEEL(z), 0, 50); A.append(2*np.trapezoid([L.half(z, y) for y in ys], ys))
    print('tonnes', round(sum(A)*1.025)); print([(z, round(L.half(z, 0), 2), round(L.half(z, 7), 2), round(L.half(z, 13), 2), round(L.edge(z), 2)) for z in range(-130, 131, 20)])
