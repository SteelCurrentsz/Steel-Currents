"""Batterie Todt: 38 cm SK C/34 in its Bettungsschiessgeruest C/39. Profile measured off the surviving mounting at Kristiansand (side on),
front off Harz's 1942 photograph of a Todt gun with the sentry before it, scaled by the bore and the 18.4 m tube. Pivot at the origin."""
from kit import *
RF, RR = 5.07, -13.9
LV = [(0, 6.77, 2.02, 2.30), (1.77, 6.77, 2.02, 2.30), (3.60, 4.43, 1.98, 2.28), (4.10, 3.85, 1.90, 2.26), (RF, 0.0, 1.30, 1.56)]     # height, face, half width of the face, of the sides
TY, TZ = 3.0, 1.47
def ring(y, f, wf, ws, d=0):
    b = .34; return [(wf-d*.5, y, f-d), (ws-d, y, f-b-d*.5), (ws-d, y, RR+d), (-(ws-d), y, RR+d), (-(ws-d), y, f-b-d*.5), (-(wf-d*.5), y, f-d)]
def at(y):                      # face, half width of face, half width of sides at a height
    for a, b in zip(LV, LV[1:]):
        if y <= b[0]: k = (y-a[0])/(b[0]-a[0]); return tuple(a[i]+(b[i]-a[i])*k for i in (1, 2, 3))
    return LV[-1][1:]
def build():
    B = Part('todt_base'); H = Part('todt_house'); G = Part('todt_cradle', (0, TY, TZ), 'todt_house'); R = Part('todt_barrel', (0, 0, 0), 'todt_cradle')
    # ==== ring let into the floor of the pit: sole plate, ball race, holding-down bolts, rack
    B.mat = 'dark'
    B.lathe([(0, .02), (4.55, .02), (4.62, .035), (4.62, .06), (4.45, .10), (4.05, .10), (4.0, .16), (3.6, .16), (3.58, .20), (0, .20)], 0, 0, 0, 'y', 96)
    B.bolts(72, 4.25, 0, .10, 0, 'y', .045); B.gear(3.98, .10, 180, 0, .17, 0, 'y', depth=.06, ri=3.7, mat='steel')
    B.lathe([(5.0, 0), (5.0, .012), (5.06, .02), (13.55, .02), (13.60, .012), (13.60, 0)], 0, 0, 0, 'y', 128, 'floor') if False else None
    B.lathe([(11.55, 0), (11.55, .03), (11.60, .04), (11.95, .04), (12.0, .03), (12.0, 0)], 0, 0, 0, 'y', 160, 'steel')                                             # path of the rear rollers
    # ==== the housing: flat plates, 1:1 faces off the profile; hollow, open for the gun, cut up under its after half
    H.mat = 'paint'
    def body(q): q.loft([ring(.10 if y == 0 else y, *a) for y, *a in LV])
    def cut(q):
        t = .05; I = [ring(-.3, 6.77, 2.02, 2.30, t)]+[ring(y-(t if y == RF else t*.6 if y > 3 else 0), *a, t) for y, *a in LV[1:]]; q.loft(I)
        o = [(-.68, 1.80), (.68, 1.80)]+[(.68-.30*(1-math.cos(a)), 3.63+.30*math.sin(a)) for a in [pi/2*i/6 for i in range(7)]]+[(-.68+.30*(1-math.cos(a)), 3.63+.30*math.sin(a)) for a in [pi/2*(1-i/6) for i in range(7)]]
        q.loft([[(x, y, z) for x, y in o] for z in (2.0, 8.5)])
        q.side([(-3.35, -.5), (-4.55, 1.42), (-15, 1.42), (-15, -.5)], 6, 0, c=.0001)
    H.diff(body, cut)
    H.side([(-3.42, .12), (-4.58, 1.45), (-13.85, 1.45)], .001, 9) if False else H.flat([(2.24, -4.6), (2.24, -13.86), (-2.24, -13.86), (-2.24, -4.6)], .05, 1.445)
    H.plate([(-2.24, 0), (2.24, 0), (2.24, 1.74), (-2.24, 1.74)], .04, (), T(0, .13, -3.44) @ RX(-math.atan2(1.13, 1.33)), .004)
    H.box(4.45, .05, 10.1, 0, .13, 1.62, .006)
    # lips round the port, stiffened, and the plate joints
    def fz(y): return at(y)[0]
    yy = [1.80, 2.4, 3.0, 3.60]
    for s in (-1, 1): H.tube([(s*.70, y, fz(y)+.012) for y in (1.79, 2.7, 3.58)], 0, sq=(.06, .03)); H.rivets((s*.80, 1.95, fz(1.95)+.012), (s*.80, 3.50, fz(3.50)+.012), 17, .016, 'z')
    for s in (-1, 1):
        # rows of rivets down each side of the corners and along the foot, as the sentry stands by
        for dx in (.07, .30): H.rivets((s*(2.02-dx), 1.86, fz(1.86)+.006), (s*(1.98-dx), 3.52, fz(3.52)+.006), 19, .016, 'z')
        H.rivets((s*(2.02-.07), .25, 6.775), (s*(2.02-.07), 1.70, 6.775), 14, .016, 'z')
        ax = 'x' if s > 0 else '-x'
        for z in [6.30-1.45*i for i in range(14)]:
            y0 = .25 if z > -3.3 else 1.55
            y1 = 1.70 if z > 5.6 else (min(4.02, 1.77+(6.45-z)*.78) if z > 3.4 else 4.02)
            for d in ((0,) if s < 0 and -8.6 < z < -5.4 else (-.045, .045)): H.rivets((s*2.302, y0, z+d), (s*(2.302 if y1 < 1.8 else 2.265+.0), y1, z+d), max(3, int((y1-y0)/.16)), .015, ax)
            H.box(.006, y1-y0+.1, .010, s*2.300, (y0+y1)/2, z, .001, 'dark') if z < 5 else None
            if z < 1: 
                for k in range(8): t = (k+.5)/8; H.rivet(s*(2.262-.70*t), 4.10+.97*t+.004, z, .015, 'y')
        H.rivets((s*2.265, 4.03, 3.3), (s*2.265, 4.03, -13.8), 100, .015, ax); H.rivets((s*2.305, .22, 6.2), (s*2.305, .22, -3.2), 58, .015, ax); H.rivets((s*2.305, 1.52, -4.7), (s*2.305, 1.52, -13.8), 56, .015, ax)
        # lifting sockets high on the wall
        for z in (3.2, .55, -3.35, -7.3+2.0, -10.85, -13.6):
            H.cyl(.055, .03, s*2.268, 3.86, z, 'x', 18, .006); H.cyl(.032, .034, s*2.268, 3.86, z, 'x', 12, .002, 'dark')
    H.rivets((-1.9, .22, 6.775), (1.9, .22, 6.775), 24, .016, 'z'); H.rivets((-1.9, 1.70, 6.775), (1.9, 1.70, 6.775), 24, .016, 'z')
    for x in (-1.9+.0, -.95, .95, 1.9): H.rivets((x*.98, 3.68, fz(3.68)+.01), (x*.97, 4.04, fz(4.04)+.01), 4, .016, 'z')
    # roof: joints with straps, and the hatch, ventilators and sight cover
    for z in [-.6-1.9*i for i in range(7)]: H.box(3.06, .014, .13, 0, RF+.006, z, .004); [H.rivets((-1.46, RF+.013, z+d), (1.46, RF+.013, z+d), 20, .015, 'y') for d in (-.04, .04)]
    H.box(.80, .05, .80, .55, RF+.025, -9.3, .015); H.box(.70, .03, .70, .55, RF+.06, -9.3, .012); H.cyl(.02, .70, .55, RF+.07, -9.72, 'x', 10); H.tube([(.40, RF+.07, -9.05), (.40, RF+.13, -9.05), (.70, RF+.13, -9.05), (.70, RF+.07, -9.05)], .014, 8)
    # ---- starboard: the hoist trunk's housing leaning out from the wall, its flap above, the little door forward
    x0 = -2.28; Z0, Z1 = -8.42, -5.66
    q = [(x0+.04, 4.06), (-3.14, 2.62), (-3.14, 1.30), (x0+.04, 1.30)]
    L = []
    for z, k in ((Z0, 1), (Z1, 1)): L.append([(x, y, z+(.26 if z < -7 else -.26)*max(0, (y-2.62)/1.44)) for x, y in q])
    H.loft(L)
    H.box(.92, .05, 2.86, -2.71, 1.29, -7.04, .01); H.tube([(-3.15, 2.62, Z0), (-3.15, 2.62, Z1)], 0, sq=(.012, .03), mat='dark')
    for z in (Z0+.07, Z1-.07): H.rivets((-3.142, 1.38, z), (-3.142, 2.56, z), 9, .015, '-x')
    H.rivets((-3.142, 1.36, Z0+.1), (-3.142, 1.36, Z1-.1), 18, .015, '-x')
    for y in (1.6, 2.2, 2.8, 3.4): H.box(.10, .05, .06, x0-.03-(4.06-max(y, 2.62))*.05, y, Z1+.0-.26*max(0, (y-2.62)/1.44)+.03, .01)
    for z in (Z0+.05, Z1-.05): H.side([(z-.03, 1.32), (z+.03, 1.32), (z+.03, 1.0), (z-.03, 1.1)], .03, -2.9)
    H.box(1.6, .22, 1.35, -2.55, 1.10, -7.0, .015, 'dark')
    n = Vector((-.97, .70, 0)).normalized(); a = math.atan2(.97, .70)
    H.box(.78, .035, .52, -2.02, 4.46, -7.40, .008, None, RZ(0)@RY(pi/2)) if False else H.plate([(-.40, 0), (.40, 0), (.40, .62), (-.40, .62)], .035, (), T(-2.40, 4.12, -7.42) @ RY(-pi/2) @ RX(.44), .006)
    for d in (-.36, .36): H.plate([(0, 0), (.36, .52), (.12, .60)], .02, (), T(-2.40, 4.12, -7.42+d), .002) if False else H.tube([(-2.42, 4.16, -7.42+d), (-2.10, 4.20, -7.42+d)], .012, 7)
    H.box(.01, .52, .66, -2.06, 4.36, -7.42, .002, 'black', RZ(-math.atan2(.70, .97)))
    H.box(.03, .70, .36, -2.305, 1.92, -.62, .008); H.box(.035, .60, .26, -2.312, 1.92, -.62, .006); 
    for y in (1.70, 2.14): H.cyl(.022, .10, -2.33, y, -.45, 'y', 10)
    H.tube([(-2.33, 1.86, -.73), (-2.37, 1.86, -.73), (-2.37, 1.98, -.73), (-2.33, 1.98, -.73)], .010, 7)
    # access doors, one a side aft, and grab irons
    for s, z in ((-1, -8.98), (1, -10.0), (1, -2.0)):
        y0 = 1.62 if z < -4 else .55; X = s*2.31
        P = rrect(-.42, 0, .42, 1.85, .16); M = T(X, y0, z) @ RY(s*pi/2); H.plate(P, .03, (), M, .006); H.tube([tuple(M @ Vector((x, y, .012))) for x, y in rrect(-.47, -.05, .47, 1.90, .2)], 0, closed=True, sq=(.05, .025))
        for y in (.35, 1.5): H.box(.05, .10, .16, X+s*.02, y0+y, z-.44, .01); H.cyl(.025, .16, X+s*.05, y0+y, z-.51, 'y', 12)
        for y in (.3, .95, 1.6): H.box(.03, .035, .16, X+s*.03, y0+y, z+.38, .006); H.cyl(.022, .05, X+s*.03, y0+y, z+.32, 'x', 12)
        H.ring(.09, .012, X+s*.05, y0+.95, z+.18, 'x', 24, 7)
    for i in range(6):
        y = .55+.33*i; H.tube([(2.30, y, 2.35), (2.38, y, 2.35), (2.38, y, 2.75), (2.30, y, 2.75)], .013, 7)
    for i in range(3): y = 2.53+.33*i; H.tube([(2.29, y, 2.35), (2.37, y, 2.35), (2.37, y, 2.75), (2.29, y, 2.75)], .013, 7)
    # rear doors for the shells, and rain strip
    H.box(2.7, .06, .10, 0, 4.02, RR-.03, .01)
    for s in (-1, 1):
        H.box(1.18, 2.25, .05, s*.62, 2.80, RR-.025, .01); H.rivets((s*.10, 1.8, RR-.05), (s*.10, 3.85, RR-.05), 13, .015, '-z'); H.rivets((s*1.13, 1.8, RR-.05), (s*1.13, 3.85, RR-.05), 13, .015, '-z')
        for y in (2.0, 2.8, 3.6): H.box(.34, .06, .02, s*1.02, y, RR-.06, .006); H.cyl(.026, .13, s*1.22, y, RR-.06, 'y', 12)
    H.tube([(.14, 2.6, RR-.05), (.14, 2.6, RR-.11), (.14, 3.0, RR-.11), (.14, 3.0, RR-.05)], .014, 8)
    # ---- walkway round the after end, with its rails, brackets and steps
    def walk(P, w, y=1.45): 
        for a, b in zip(P, P[1:]): H.box(abs(a[0]-b[0])+w, .04, abs(a[1]-b[1])+w, (a[0]+b[0])/2, y, (a[1]+b[1])/2, .006, 'steel')
    walk([(-2.75, -8.8), (-2.75, -14.3)], .85); walk([(2.75, -8.8), (2.75, -14.3)], .85); walk([(-1.9, -14.33), (1.9, -14.33)], .80)
    for s in (-1, 1):
        for z in (-9.2, -10.7, -12.2, -13.7): H.tube([(s*3.14, 1.42, z), (s*2.0, 1.02, z)], 0, sq=(.05, .06)); H.box(1.2, .06, .06, s*2.6, 1.40, z, .006)
    P = [(-3.15, -8.45), (-3.15, -14.70), (3.15, -14.70), (3.15, -8.45)]
    for h in (1.0, .52): H.tube([(x, 1.47+h, z) for x, z in P], .020 if h > .9 else .015, 8)
    for a, b in zip(P, P[1:]):
        n = max(1, round(math.dist(a, b)/1.45))
        for i in range(n+(b == P[-1])): x, z = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n; H.cyl(.020, 1.0, x, 1.97, z, 'y', 8, .003)
    H.tube([(x, 1.52, z) for x, z in P], 0, sq=(.012, .11))
    for x in (2.45, 2.95):  H.tube([(x, 1.45, -8.42), (x, .04, -7.60)], 0, sq=(.022, .13))
    for i in range(5): t = (i+1)/6; H.box(.48, .03, .22, 2.70, 1.45-1.41*t, -8.42+.82*t, .004, 'steel')
    # ---- what shows under the raised after end: the two girders, their ties, the roller bogies on the path
    for s in (-1, 1):
        H.side([(-2.6, .22), (-10.6, .55), (-13.6, 1.0), (-13.6, 1.42), (-2.6, 1.42)], .05, s*1.35, mat='dark'); H.box(.34, .04, 8.0, s*1.35, .385, -6.6, .006, 'dark', RX(.041))
        for z in (-5, -6.5, -8, -9.5): H.box(.16, 1.0, .04, s*1.35, .92, z, .005, 'dark')
        with H.at(T(s*1.35, .44, -11.70) @ RY(s*math.atan2(1.35, 11.7)*-1)):
            H.box(.70, .50, 1.5, 0, .52, 0, .03, 'dark')
            for z in (-.42, .42): H.lathe([(0, -.13), (.12, -.13), (.14, -.10), (.30, -.08), (.33, -.12), (.40, -.12), (.40, .12), (.33, .12), (.30, .08), (.14, .10), (.12, .13), (0, .13)], 0, 0, z, 'x', 36, 'steel'); [H.side([(z-.28, .45), (z+.28, .45), (z+.12, -.10), (z-.12, -.10)], .04, q*.24, mat='dark', c=.008) for q in (-1, 1)]; H.cyl(.07, .62, 0, 0, z, 'x', 18, mat='steel')
    for z in (-5.7, -8.7): H.box(2.7, .5, .06, 0, .95, z, .006, 'dark')
    H.lathe([(0, .22), (3.45, .22), (3.50, .26), (3.50, .50), (3.2, .60), (0, .60)], 0, 0, 0, 'y', 72, 'dark')
    # ==== cradle: the great sleeve seen in the port, trunnions, and the canvas behind it
    G.mat = 'gun'
    G.lathe([(.445, -2.6), (.62, -2.6), (.66, -2.5), (.66, .6), (.63, .9), (.60, 2.35), (.58, 2.62), (.55, 2.66), (.445, 2.66)], 0, 0, 0, 'z', 48); G.cyl(.30, 2.5, 0, 0, 0, 'x', 36)
    for x in (-.30, .30): G.cyl(.15, 3.9, x, .78, -.2, 'z', 24, .02); G.cyl(.075, .9, x, .78, 2.1, 'z', 16, mat='steel')
    for x in (-.38, .38): G.cyl(.13, 3.6, x, -.76, -.2, 'z', 24, .02)
    G.box(1.1, .16, .10, 0, .74, 1.6, .02); G.box(1.1, .16, .10, 0, -.72, 1.4, .02)
    Q = [-.665+1.33*i/8 for i in range(9)]; A = [-.60+1.20*j/14 for j in range(15)]; r0 = 1.55                    # buckler
    G.loft([[(x, r0*math.sin(a), r0*math.cos(a)) for x in Q]+[(x, (r0-.05)*math.sin(a), (r0-.05)*math.cos(a)) for x in Q[::-1]] for a in A], 'dark', strip=True)
    # ==== barrel: 18.4 m, its collar standing just before the port
    m = 15.10-TZ; R.mat = 'camo'; c = 6.0-TZ
    R.lathe([(.190, m-.006), (.203, m), (.268, m), (.275, m-.006), (.275, m-.03), (.292, m-.032), (.298, m-.045), (.298, m-.70), (.286, m-.74), (.352, 10.0-TZ), (.364, 9.94-TZ), (.418, c+.12), (.420, c+.10), (.452, c+.08), (.458, c+.06), (.458, c-.16), (.450, c-.18), (.415, c-.19), (.415, c-.20)], 0, 0, 0, 'z', 64)
    R.lathe([(.415, c-.19), (.410, c-.22), (.405, 1.2), (.44, 1.15), (.44, -2.9)], 0, 0, 0, 'z', 56, 'slide')
    R.lathe([(.1905, m-.004), (.1905, m-5), (0, m-5)], 0, 0, 0, 'z', 60, 'bore')
    for i in range(45): a = 2*pi*i/45; R.cube(.012, .008, 3.4, .1895*math.cos(a), .1895*math.sin(a), m-1.75, 'bore', RZ(a+pi/2))
    R.lathe([(.44, -2.9), (.70, -2.95), (.72, -3.0), (.72, -4.72), (.68, -4.77), (.20, -4.77), (.19, -4.6), (.19, -3.2), (0, -3.2)], 0, 0, 0, 'z', 48, 'gun')
    return [B, H, G, R], INFO
INFO = dict(elev={'todt_cradle': 4}, muzzle=15.10-TZ, stage=dict(kind='concrete', ground=0x9b968b))
VIEWS = [((-15.5, 3.6, 19.5), (0, 2.4, 2.2), 33), ((-31, 3.2, .8), (0, 2.5, .8), 36), ((-4.6, 1.35, 17.8), (-.2, 2.35, 5), 34), ((12, 5.2, -25), (0, 2.2, -4), 34), ((4.2, 2.2, 12.2), (.2, 2.75, 5.8), 30), ((-9, 3.6, -13.0), (-2, 2.3, -7.4), 32)]
def paints(f):
    M = f.material
    return dict(paint=M('paint', 0xa89c80, .72, 0, .35, .7, .3, streak=.5), dark=M('dark', 0x3a3a37, .6, .1, .3, .6, .3), steel=M('steel', 0x6a6a66, .45, .6, .3, .6, .35), gun=M('gun', 0x45484a, .45, .1, .3, .5, .1), slide=M('slide', 0x7b7d7e, .28, .9, 0, .4, .05), black=M('black', 0x101010, .7, 0, 0, .2, 0),
        camo=M('camo', 0x8f8670, .62, 0, .25, .4, .08, camo=[(0x2c2d2a, .47, 1.1, (.55, 1.25, .55), .13)], streak=.1), bore=M('bore', 0x24221f, .35, .7, 0, .4, .1, streak=0), floor=M('floor', 0x8e897e, .95, 0, 0, .8, 0))
