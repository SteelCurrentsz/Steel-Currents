"""8-inch/55 Mark 71, the lightweight gun tried aboard USS Hull in 1975: the cone of a house with its square tail off the maker's dimensioned drawing (from above, the side and ahead), the two flights of rungs up its front, the slot with its rounded rim, the banded skirt and the facets of the tail off photographs of it aboard the Hull from ahead, from her bow and from abeam. The outside only."""
from usshell import *
T0 = V((0, 0, 2.667)); L = 9.97; XS = .49; Z0, ZR = .74, 4.267
SPEC = dict(name='8-inch/55 Mark 71', category='Main battery', caliber_mm=203, bore_length_m=11.176, barrel_count=1, spacing=0, trunnion=tuple(T0), muzzle=L, recoil=.72, elev=(-5, 65), traverse=(-150, 150),
            view=2.0, centre=(0, .6, 2.1), ortho=18, side=(0, 1.8, 2.0), hero=(-6.6, 7.6, 3.2), hero2=(6.6, 7.6, 3.2), rear=(-5.6, -7.6, 3.8), show=10, check_elev=True, clear_r=0, gap=.01, mz=2.4)
yf = table([(Z0, 2.95), (1.5, 2.70), (2.3, 2.38), (3.0, 2.08), (3.5, 1.84), (3.8, 1.66), (4.0, 1.50), (4.14, 1.32), (4.23, 1.12), (ZR, .92)])
wd = table([(Z0, 2.96), (1.5, 2.61), (2.3, 2.21), (3.0, 1.84), (3.5, 1.56), (3.8, 1.37), (4.0, 1.20), (4.14, 1.05), (4.23, .90), (ZR, .74)])
yr = table([(Z0, -3.28), (1.1, -3.56), (1.6, -3.78), (2.2, -3.90), (2.9, -3.92), (3.5, -3.86), (3.85, -3.74), (4.05, -3.60), (4.18, -3.45), (ZR, -3.25)])
wt = table([(Z0, 1.40), (1.5, 1.44), (2.6, 1.36), (3.3, 1.24), (3.8, 1.10), (4.05, .99), (4.18, .88), (ZR, .72)])
def out(z):
    F, W, R, T = yf(z), wd(z), yr(z), wt(z); k = 0; rc = .42; tb = math.acos(max(-1, min(1, -math.sqrt(max(0, 1-(min(1, (T+.10)/W))**2))))); tb = max(tb, pi/2+.12); O = []
    for i in range(31): t = (tb)*i/30; c = math.cos(t); O.append(V((W*math.sin(t), (F if c > 0 else W)*c, z)))
    a = O[-1]; A = V((T, R+rc, z)); B = V((T-rc, R, z)); C = V((T, R, z)); m = V((min(a.x, T+.06), lerp(a.y, A.y, .30), z)); O += [a*(1-t)**2+m*2*t*(1-t)+A*t*t for t in [i/8 for i in range(1, 9)]]; O += [A*(1-t)**2+C*2*t*(1-t)+B*t*t for t in [i/6 for i in range(1, 7)]]; return O+[V((lerp(B.x, 0, i/4), R-.06*math.sin(pi/2*i/4), z)) for i in range(1, 5)]
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 8; kk = 7 if hi else 3; zs = [Z0, 1.1, 1.5, 1.98, 2.3, 2.6, 2.9, 3.2, 3.5, 3.7, 3.85, 3.97, 4.06, 4.13, 4.185, 4.23, 4.255, ZR] if hi else [Z0, 1.1, 1.98, 2.6, 3.2, 3.7, 3.97, 4.13, 4.23, ZR]
    S = Shell_(out, zs, XS, 1.98, -.62); S.build(h, hi, rim=False)
    # the swelling rim round the slot, the sloping apron below it
    for q in (-1, 1): P = [V((q*(XS+.04), S.front(z)-.01, z)) for z in zs if z >= 1.98]+[V((q*(XS+.04), y, ZR-.01)) for y in (.4, -.2, -.62)]; h.tube(P, .055, 9 if hi else 4)
    h.tube([V((e*(XS+.04), S.front(1.98)-.01, 1.97)) for e in (-1, 1)], .055, 9 if hi else 4); h.tube([V((e*(XS+.04), -.64, ZR-.01)) for e in (-1, 1)], .05, 9 if hi else 4)
    # the stand with its stiffeners, the roller path's bands turning on it
    base.lathe([(2.4, 0), (3.13, 0), (3.13, .03), (3.05, .045), (3.05, .30), (3.13, .31), (3.13, .36), (2.4, .36)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, 3.09, 60, .014, .012); hi and [base.plate([V((math.cos(a), math.sin(a), 0))*r+Z*z for r, z in ((3.04, .04), (3.11, .04), (3.11, .31), (3.04, .31))], V((-math.sin(a), math.cos(a), 0)), .014) for a in [2*pi*i/30 for i in range(30)]]
    h.lathe([(2.2, .38), (3.08, .38), (3.08, .50), (3.00, .515), (3.00, .56), (3.05, .575), (3.05, .66), (2.96, .68), (2.96, Z0+.01), (2.2, Z0+.01)], (0, 0, 0), Z, sg(96)); hi and [h.box((.30, .10, .012), F_(V((math.cos(a), math.sin(a), 0))*3.055+Z*.44+V((math.cos(a), math.sin(a), 0))*.022, V((math.cos(a), math.sin(a), 0)), Z), 'dark', c=0) for a in [2*pi*(i+.5)/22 for i in range(22)]]; hi and [h.rivet(V((math.cos(a), math.sin(a), 0))*3.05+Z*.617, V((math.cos(a), math.sin(a), 0)), .014) for a in [2*pi*i/56 for i in range(56)]]
    o = out(Z0); U_ = [V((q*p.x, p.y, Z0)) for q in (-1, 1) for p in (o if q > 0 else o[::-1]) if p.y < -2.0 or 1]; h.box((2.5, .60, .20), F_(V((0, -3.0, .60)), Z, Y), c=.03 if hi else 0)
    # the two flights of rungs up the front, more up the tail, the sloping strip across the skirt
    for q in (-1, 1): rungs_(h, hi, S, q*.95, [.95+.27*i for i in range(10)], w=.34); rungs_(h, hi, S, q*.80, [3.62, 3.82], w=.32); p, n = S.fore(q*2.1, .9); h.bar([p+n*.01+Z*-.15, p+n*.05-Z*.34, p+n*.14-Z*.52], n.cross(Z).normalized(), .03, .22) if False else None
    for q in (-1, 1):
        W = S.door(h, hi, q, -1.50, 1.62, .42, .70, k=.25); hi and [h.box((.11, .05, .03), F_(W(q_*.36, v, .035), S.at(q, -1.50, 1.62)[1], Z), 'dark', c=0) for q_ in (1,) for v in (-.4, 0, .4)]; h.tube([W(-.18, -.10, .03), W(-.18, -.10, .09), W(-.18, .12, .09), W(-.18, .12, .03)], .013, kk, 'dark')
        for y, z in ((-2.4, 3.3), (-2.4, 1.3), (-3.1, 2.4)): pt, nn = S.at(q, y, z); h.lathe([(0, 0), (.045, 0), (.045, .02), (.02, .03), (.02, .07), (0, .07)], pt, nn, sg(12))
        p = [S.at(q, y, 2.35)[0]+S.at(q, y, 2.35)[1]*.003 for y in (-2.1, -2.6, -3.1, -3.45)]; hi and h.tube(p, .006, 4); hi and h.tube([S.at(q, -2.15, z)[0]+S.at(q, -2.15, z)[1]*.002 for z in (.9, 1.6, 2.35, 3.1, 3.8, 4.05)], .006, 4); eye(h, V((q*.52, -1.4, ZR-.01)), Z, Y, .06); eye(h, V((q*.52, -2.9, ZR-.01)), Z, Y, .06)
    F = F_(V((0, yr(1.9)-.055, 1.9)), V((0, -1, -.16)).normalized(), Z); ov = [(.45*math.copysign(abs(math.cos(t))**.3, math.cos(t)), .62*math.copysign(abs(math.sin(t))**.3, math.sin(t))) for t in [2*pi*(i+.5)/24 for i in range(24)]]; h.plate([F @ V((x, y, .03)) for x, y in ov], F.to_3x3() @ Z, .09); hi and [h.box((.12, .05, .03), F @ Matrix.Translation(V((-.42, y, .03))), c=.005) for y in (-.35, .35)]; h.tube([F @ V((.30, y, d)) for y, d in ((-.1, .03), (-.1, .09), (.1, .09), (.1, .03))], .013, kk, 'dark')
    # the shield in the slot, the gun's cradle and collar, the sight's little box over it, the barrel
    shield_(g, hi, T0, 1.50, XS-.035, (28, 58, 84)); g.lathe([(0, 1.3), (.30, 1.3), (.30, 1.86), (.27, 1.90), (.27, 2.35), (.285, 2.37), (.285, 2.72), (.24, 2.78), (0, 2.78)], T0, Y, sg(40)); hi and bolts(g, T0+Y*2.72, Y, .262, 14, .013, .012); g.box((.34, .26, .34), F_(T0+V((0, 1.36, .56)), Y, Z), c=.03 if hi else 0); g.box((.26, .17, .01), F_(T0+V((0, 1.70, .57)), Y, Z), 'glass'); hi and [g.lathe([(0, 0), (.035, 0), (.035, .30), (0, .30)], T0+V((e*.20, 1.42, -.34)), Y, 14) for e in (-1, 1)]
    b = gun('Barrel_Recoil_C', T0, [(.205, 1.6), (.212, 1.7), (.212, 3.05), (.198, 3.09), (.186, 3.14), (.165, 6.0), (.150, L-.30), (.150, L-.05), (.145, L)], .1016, hoops=((3.06, .206, .03, .006), (L-.34, .1505, .025, .004)), lip=.015)
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.7, L-.01))
