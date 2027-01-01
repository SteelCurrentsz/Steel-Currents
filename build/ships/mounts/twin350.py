"""3-inch/50 twin rapid-fire mounting, Mark 33, open, of the ships after the war: drawn from photographs, the one at the museum in Mesa, USS Juneau's from above in 1952 and USS Pyro's; its overall sizes are
judged from them against the gun's known length. The outside only: slides, loaders and gear cases are plain solids."""
from smallguns import *
G = 1.20; T0 = V((0, -.05, 1.62)); L = 3.02; ZP = .40
SPEC = dict(name='3-inch/50 twin, Mark 33', category='Heavy AA', caliber_mm=76, bore_length_m=3.81, barrel_count=2, spacing=G, trunnion=tuple(T0), muzzle=L, recoil=.28, elev=(-15, 85), traverse=(-180, 180),
            view=.80, centre=(0, .15, 1.25), ortho=7.0, side=(0, .5, .2), hero=(-6.6, 7.4, 4.2), hero2=(7.0, 7.0, 4.2), rear=(-6.0, -7.0, 4.8), show=25, check_elev=True, clear_r=.17, gap=.004, mz=1.0)
S = SPEC
def spring(b, o, y0, y1, r, k):
    """The big coil round the barrel: turns of round bar."""
    hi = not U.LOD
    if not hi: b.lathe([(0, y0), (r, y0), (r, y1), (0, y1)], o, Y, 10, 'dark'); return
    b.lathe([(r-.030, y0), (r-.030, y1)], o, Y, 20, 'bore'); n = 16*k; b.tube([o+V((r*.93*math.cos(2*pi*k*i/n), lerp(y0+.012, y1-.012, i/n), r*.93*math.sin(2*pi*k*i/n))) for i in range(n+1)], .0165, 5, 'dark')
def gununit(g, q):
    """One gun's slide with the loader on its back: the two toothed drums that hold the rounds, tray, side plates."""
    hi = not U.LOD; o = T0+X*q*G/2; M = lambda x, y, z: o+V((x, y, z)); sg = U.sg
    case(g, M(-.19, -.42, -.19), M(.19, .42, .17), c=.03); g.lathe([(0, .40), (.165, .40), (.165, .50), (.15, .53), (0, .53)], o, Y, sg(30)); hi and bolts(g, o+Y*.53, Y, .135, 10, .010, .009); case(g, M(-.15, -.98, -.17), M(.15, -.42, .12), c=.02); case(g, M(-.10, -1.06, -.12), M(.10, -.97, .07), 'dark', .01)
    for e in (-1, 1): g.lathe([(0, -.36), (.055, -.36), (.055, .64), (.042, .66), (.042, .74), (0, .74)], M(e*.135, 0, -.225), Y, sg(18)); g.lathe([(0, 0), (.11, 0), (.11, .09), (0, .09)], M(e*.19, 0, 0), X*e, sg(26)); hi and [hexb(g, M(e*.19, y, z), X*e, .011, .009, False) for y in (-.34, -.20, .20, .34) for z in (-.14, .12)]
    # the loader: tall side plates, its two drums with their sprockets, a hopper each side, the motor case atop
    for e in (-1, 1): g.plate([M(e*.235, y, z) for y, z in ((-.30, .10), (-.22, .42), (-.30, .66), (-.52, .74), (-.80, .68), (-.96, .46), (-.98, .16), (-.86, -.02), (-.46, -.02))], X*e, .020); hi and [hexb(g, M(e*.235, y, z), X*e, .011, .009, False) for y, z in ((-.33, .14), (-.28, .40), (-.36, .62), (-.55, .69), (-.78, .63), (-.91, .44), (-.92, .18), (-.82, .03), (-.50, .03))]; h_ = M(e*.255, -.62, .36); g.lathe([(0, -.02), (.15, -.02), (.15, .04), (.12, .06), (.07, .065), (.07, .12), (0, .12)], h_, X*e, sg(26)); hi and bolts(g, h_+X*e*.04, X*e, .135, 8, .010, .009)
    for x in (-.105, .105):
        c = M(x, -.60, .40); g.lathe([(0, -.28), (.055, -.28), (.055, .22), (0, .22)], c, Y, sg(14))
        for y in (-.22, -.02, .16):
            n = 5; P = []
            for i in range(n*4): a = 2*pi*i/(n*4); P.append(c+V(((.125 if i % 4 in (0, 1) else .075)*math.cos(a), y, (.125 if i % 4 in (0, 1) else .075)*math.sin(a))))
            g.plate(P, Y, .035, 'gun')
    for e in (-1, 1): g.plate([M(e*.25, -.36, .58), M(e*.25, -.86, .58), M(e*.43, -.86, .74), M(e*.43, -.36, .74)], V((-e*.16, 0, .18)), .014); g.plate([M(e*.25, -.86, .58), M(e*.43, -.86, .74), M(e*.43, -.86, .82), M(e*.25, -.86, .74)], Y, .012)
    case(g, M(-.13, -.20, .17), M(.13, .22, .30), c=.02, bolted=(0, 0, 1)); g.lathe([(0, 0), (.095, 0), (.095, .05), (.125, .06), (.125, .22), (.10, .27), (.05, .29), (0, .29)], M(.02, -.02, .30), Z, sg(26)); hi and bolts(g, M(.02, -.02, .36), Z, .112, 8, .009, .008); case(g, M(-.24, -.24, .44), M(.24, -.34, .62), c=.02); hi and line(g, [M(.10, .0, .42), M(.20, .1, .36), M(.21, .28, .22), M(.17, .40, .12)], .013); hi and line(g, [M(-.13, .05, .24), M(-.215, .12, .18), M(-.215, .30, .0), M(-.20, .40, -.08)], .012)
    for e in (-1, 1): k = 12 if hi else 5; A = [lerp(-.98*pi, -.30*pi, i/k) for i in range(k+1)]; (e == q) and g.plate([M(e*.25, .36*math.cos(a), .36*math.sin(a)) for a in A]+[M(e*.25, .27*math.cos(a), .27*math.sin(a)) for a in A[::-1]], X*e, .05, 'dark')
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg; n = 56 if hi else 22
    base.lathe([(.70, 0), (1.12, 0), (1.12, .03), (1.05, .04), (1.0, .15), (1.03, .16), (1.03, .185), (.70, .185)], (0, 0, 0), Z, n); hi and bolts(base, (0, 0, .035), Z, 1.085, 28, .018, .018)
    # --- the round platform: deep skirt ahead, its open wings each side aft, lightening holes
    R = 1.68; h.lathe([(0, .19), (1.10, .19), (1.14, .22), (1.14, .25), (0, .25)], (0, 0, 0), Z, n); m = 30 if hi else 12; F = [V((R*math.cos(a), R*math.sin(a), ZP)) for a in [lerp(-.14, pi+.14, i/m) for i in range(m+1)]]; W_ = [V((-1.95, -.34, ZP)), V((-1.95, -1.28, ZP)), V((-1.35, -1.72, ZP)), V((1.35, -1.72, ZP)), V((1.95, -1.28, ZP)), V((1.95, -.34, ZP))]
    O = F+W_; h.plate(O, Z, .018, 'tread'); h.bar(F, lambda i: F[i]-V((0, 0, F[i].z)), .17, .016) if False else None
    sk = [V((p.x, p.y, .315)) for p in F]; h.bar(sk, lambda i: V((sk[i].x, sk[i].y, 0)), .175, .018); h.bar([V((p.x, p.y, .355)) for p in W_], lambda i: ((-1, 0, 0), (-1, 0, 0), (-.3, -1, 0), (.3, -1, 0), (1, 0, 0), (1, 0, 0))[i], .09, .016)
    for a in (.55, 1.05, pi-1.05, pi-.55, pi/2): d = V((math.cos(a), math.sin(a), 0)); hi and h.lathe([(.055, 0), (.055, .006), (0, .006)], d*(R+.018)+Z*.315, d, 16, 'dark'); h.plate([d*1.1+Z*.245, d*(R-.02)+Z*.30, d*(R-.02)+Z*.382, d*1.1+Z*.382], V((-d.y, d.x, 0)), .016)
    for q in (-1, 1): [h.plate([V((q*1.0, y, .25)), V((q*1.88, y, .33)), V((q*1.88, y, .382)), V((q*1.0, y, .382))], Y, .016) for y in (-.5, -.95, -1.35)]
    # --- four cheeks that carry the two guns, the gear cases and motors crowded between and ahead
    for q in (-1, 1):
        for e in (-1, 1):
            x = q*G/2+e*.335; P = [(.62, ZP), (.58, ZP+.30), (.22, T0.z-.12), (.16, T0.z+.07), (-.24, T0.z+.07), (-.26, T0.z-.10), (-.24, ZP+.40), (-.62, ZP)]; h.plate([V((x+e*.03, y, z)) for y, z in P], X*e, .06); h.bar([V((x+e*.03, y, z)) for y, z in P[:4]], X*e, .05, .035); h.bar([V((x+e*.03, y, z)) for y, z in P[4:]], X*e, .05, .035)
            o = V((x, T0.y, T0.z)); h.lathe([(0, -.04), (.14, -.04), (.14, .07), (.11, .09), (0, .09)], o, X*e, sg(28)); hi and bolts(h, o+X*e*.07, X*e, .125, 8, .011, .010)
        h.plate([V((q*G/2+a, .56, z)) for a, z in ((-.31, ZP), (.31, ZP), (.31, ZP+.30), (.20, ZP+.40), (-.20, ZP+.40), (-.31, ZP+.30))], Y, .05); h.lathe([(0, 0), (.13, 0), (.13, .05), (.165, .06), (.165, .34), (.14, .37), (0, .37)], (q*G/2-q*.02, .58, ZP+.22), Y, sg(24)); hi and [h.lathe([(.160, y), (.180, y+.005), (.180, y+.02), (.160, y+.025)], (q*G/2-q*.02, .58, ZP+.22), Y, 24) for y in (.10, .17, .24, .31)]
        # outboard ahead: tall gear head with its round covers, the box on a stalk, wheels
        x = q*1.22; case(h, (x-.17, .30, ZP), (x+.17, .78, ZP+.52), c=.035, bolted=(0, 1, 0)); h.lathe([(0, 0), (.17, 0), (.17, .12), (.14, .15), (0, .16)], (x, .78, ZP+.30), Y, sg(26)); hi and bolts(h, (x, .90, ZP+.30), Y, .155, 8, .011, .010); case(h, (x-.13, .36, ZP+.50), (x+.13, .66, ZP+.86), c=.04); h.lathe([(0, 0), (.11, 0), (.11, .10), (.07, .15), (0, .16)], (x, .52, ZP+.86), Z, sg(22)); wheel(h, (x, .24, ZP+.72), -Y, .15, 4); h.lathe([(0, 0), (.03, 0), (.03, .14), (0, .14)], (x, .36, ZP+.72), -Y, sg(10), 'dark')
        pad(h, (x, -.30, ZP+.50), post=ZP, a=.18, rest=.34); case(h, (q*1.58-.12, .02, ZP+.48), (q*1.58+.12, .22, ZP+.92), c=.02, bolted=(0, 1, 0)); h.tube([(q*1.58, .12, ZP), (q*1.58, .12, ZP+.49)], .028, sg(10)); hi and line(h, [(q*1.52, .12, ZP+.49), (q*1.47, .25, ZP+.30), (q*1.38, .40, ZP+.20)], .014)
        # the sight in front of him: open rings on a stalk
        p = V((x, .50, ZP+1.02)); h.tube([p, p+Z*.34], .018, sg(8)); c = p+Z*.44; [h.tube([c+V((r*math.cos(a), 0, r*math.sin(a))) for a in [2*pi*i/(20 if hi else 8) for i in range(20 if hi else 8)]], .006, 5 if hi else 3, 'dark', closed=True) for r in ((.10, .055) if hi else (.10,))]; [h.tube([c+d*.10, c-d*.10], .004, 4 if hi else 3, 'dark') for d in (X, Z)]
        # lockers and the regulator aft, the loaders' rails
        case(h, (q*1.84, -.55, ZP), (q*1.56, -1.12, ZP+.62), c=.02, bolted=(q, 0, 0)); rails(h, [(q*1.90, -.40, ZP), (q*1.90, -1.24, ZP), (q*1.36, -1.66, ZP), (q*.78, -1.66, ZP)], 1.0); rails(h, [(q*1.62, .28, ZP), (q*1.44, .78, ZP), (q*1.05, 1.24, ZP)], .78, True); case(h, (q*.98, -1.36, ZP), (q*1.34, -1.62, ZP+.40), c=.02)
    # between the guns: the middle standard, drive shafts, a drum of a motor, the bundle of pipes
    case(h, (-.16, -.44, ZP), (.16, .42, ZP+.62), c=.03, bolted=(0, 1, 0)); case(h, (-.13, -.30, ZP+.60), (.13, .26, ZP+.96), c=.03, bolted=(0, 1, 0)); h.lathe([(0, 0), (.15, 0), (.15, .30), (.12, .33), (0, .33)], (0, .42, ZP+.32), Y, sg(24)); hi and bolts(h, (0, .74, ZP+.32), Y, .10, 6, .010, .009); h.lathe([(0, 0), (.10, 0), (.10, .06), (.13, .07), (.13, .40), (.10, .43), (0, .43)], (0, -.78, ZP), Z, sg(22)); h.lathe([(0, -1.25), (.030, -1.25), (.030, 1.25), (0, 1.25)], (0, .50, ZP+.58), X, 10 if hi else 5, 'gun')
    for s in (-1, 1): h.plate([V((s*.215, y, z)) for y, z in ((.55, ZP), (.70, ZP+.10), (.64, ZP+.55), (.46, ZP+.72), (.28, ZP+.55), (.30, ZP))], X*s, .045)
    if hi:
        for s in (-1, 1): line(h, [(s*.10, .40, ZP+.66), (s*.20, .66, ZP+.80), (s*.26, .80, ZP+.45), (s*.30, .72, ZP+.06)], .014); line(h, [(s*.14, -.40, ZP+.50), (s*.24, -.66, ZP+.42), (s*.50, -.84, ZP+.10), (s*.95, -.9, ZP+.04)], .014); line(h, [(s*.42, .72, ZP+.04), (s*.80, .95, ZP+.04), (s*1.1, .84, ZP+.10)], .016)
        for a in (.35, .8, 1.25, pi-1.25, pi-.8, pi-.35): d = V((math.cos(a), math.sin(a), 0)); hexb(h, d*1.55+Z*ZP, Z, .030, .035)
    for q in (-1, 1): gununit(g, q)
    g.lathe([(0, -.27), (.06, -.27), (.06, .27), (0, .27)], T0, X, sg(20)); g.lathe([(0, -.19), (.045, -.19), (.045, .19), (0, .19)], T0+V((0, .26, -.02)), X, sg(16))
    # the small radar dish that rides on the starboard slide
    o = T0+V((G/2+.02, .52, .30)); g.bar([T0+V((G/2+.02, .30, .16)), o+V((0, -.10, .02)), o+V((0, .0, .12))], X, .05, .05); pr = [(.30*t, .10*t*t) for t in (0, .25, .5, .75, 1)]; c = o+V((0, .02, .22)); g.lathe([(0, 0)]+pr[1:]+[(.31, .10)]+[(r, a-.012) for r, a in pr[:0:-1]]+[(0, -.012)], c, Y, sg(32)); g.lathe([(0, -.14), (.06, -.14), (.06, -.0), (0, 0)], c, Y, sg(16)); [g.tube([c+V((.20*math.cos(a), .05, .20*math.sin(a))), c+V((0, .26, 0))], .006, 4 if hi else 3, 'dark') for a in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]; g.lathe([(0, .22), (.022, .22), (.022, .29), (0, .29)], c, Y, sg(10), 'dark')
    bars = []
    for q in (-1, 1):
        o = T0+X*q*G/2; b = Part('Barrel_Recoil_'+'L R'[q+1], o); bars.append(b); n = sg(28); spring(b, o, .56, 1.22, .128, 10); b.lathe([(0, 1.22), (.105, 1.22), (.118, 1.235), (.118, 1.30), (.095, 1.33), (.085, 1.36), (.078, 1.9), (.066, L-.10), (.066, L-.095), (.072, L-.09), (.072, L-.012), (.066, L), (.048, L), (.038, L-.01), (.038, L-.04)], o, Y, n); b.lathe([(.038, L-.04), (.0375, L-.30), (0, L-.30)], o, Y, n, 'bore')
        b.lathe([(0, .54), (.085, .54), (.085, 1.24), (0, 1.24)], o, Y, sg(18), 'dark')
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((q*G/2, L, 0)) for q in (-1, 1)], soot=(L-.4, L-.02))
