"""8-inch/55 gun houses of the earlier cruisers, three guns (Indianapolis, Portland, the Northamptons, Pensacola's upper ones) or two (Pensacola's lower ones): the outside sizes off the sheets in the
Navy's mount catalogue, the round shoulders, the one opening for all the guns, the windows, shutters and straps off photographs of the Pensacola at Mare Island in July 1945 and the Portland from ahead in 1944.
The outside only: behind the opening is a shallow pocket, and the drum in it is a plain solid."""
from cruiserkit import *
L = 8.13; TY, TZ = 1.88, 1.69; YF, ZK = 3.07, 1.95; YK, ZF = 1.47, 3.06; YR, ZB = -7.32, 3.47; RS, RC = .95, .55; ZP0, ZP1 = 1.08, 2.58; SL = (ZF-ZK)/(YF-YK); YP1 = YF-(ZP1-ZK)/SL
BASE = dict(category='Main battery', caliber_mm=203, bore_length_m=11.18, spacing=1.17, trunnion=(0, TY, TZ), muzzle=L, recoil=.75, elev=(-5, 41), traverse=(-150, 150),
            view=2.7, centre=(-.2, 2.2, 1.9), ortho=24, side=(0, .8, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.01, mz=2.4)
SPEC = dict(BASE, name='8-inch/55 triple gun house (Portland, Northampton and Pensacola classes)', barrel_count=3)
zt = lambda y: lerp(ZF, ZB, (YK-y)/(YK-YR)); zb = lambda y: lerp(.12, .27, (YF-y)/(YF-YR)); NS = V((0, SL, 1)).normalized()
def shape(S, w, n):
    hi = not U.LOD; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; GX = [(i-(n-1)/2)*1.17 for i in range(n)]; a = GX[-1]+.44; ring(base, min(w, 2.95)-.02); K = 8 if hi else 3
    # the section's points, outermost and lowest first: x, and z either set or hung from the roof's height there
    prof = [(w, None, 'b'), (w, ZK, 'z')]+[(w-RS+RS*math.cos(t), -RS+RS*math.sin(t), 't') for t in [pi/2*i/K for i in range(K+1)]]+[(a, .030, 't'), (a*.5, .050, 't'), (0, .055, 't')]
    def pt(i, y, d=0.0):
        x, z, k = prof[i]; z = zb(y)+d*.8 if k == 'b' else z if k == 'z' else zt(y)+z
        if k == 't': c = V((w-RS, 0, zt(y)-RS)); e = V((x-c.x, 0, z-c.z)); e = e*(1-d/max(.2, e.length)) if x > w-RS+1e-6 else V((x-c.x, 0, z-c.z-d)); return V((c.x+e.x, y, c.z+e.z))
        return V((x-d, y, z))
    def front(i):
        x, z, k = prof[i]
        if k != 't': return V((x, YF, zb(YF) if k == 'b' else z))
        m = (ZF-ZB)/(YK-YR); y = (ZF-m*YK+z-ZK-SL*YF)/(-SL-m); return V((x, y, zt(y)+z))
    P = len(prof); R = [[front(i) for i in range(P)]]+[[pt(i, YR+RC-RC*math.sin(t), RC*(1-math.cos(t))) for i in range(P)] for t in [pi/2*j/K for j in range(K+1)]]; VS = [p for r in R for p in r]; half = len(VS); VS += [V((-p.x, p.y, p.z)) for p in VS]; FS = []; last = len(R)-1; ix = lambda s, j, i: s*half+j*P+i
    for s in (0, 1):
        for j in range(last):
            for i in range(P-1): FS.append((ix(s, j, i), ix(s, j, i+1), ix(s, j+1, i+1), ix(s, j+1, i)))
    A = len(VS); VS += [V((q*a, *p)) for q in (1, -1) for p in ((YF, zb(YF)), (YF, ZP0), (YF, ZK), (YP1, ZP1), (1.02, ZP1), (1.02, .84), (2.98, .84))]; o = lambda s, k: A+s*7+k; ia = P-3
    for s in (0, 1): FS += [(ix(s, 0, 0), ix(s, 0, 1), o(s, 2), o(s, 1), o(s, 0)), tuple([ix(s, 0, i) for i in range(1, ia+1)]+[o(s, 3), o(s, 2)]), tuple(o(s, k) for k in (1, 2, 3, 4, 5, 6))]
    FS += [(o(0, 0), o(0, 1), o(1, 1), o(1, 0)), (ix(0, 0, ia), ix(0, 0, ia+1), ix(0, 0, P-1), ix(1, 0, ia+1), ix(1, 0, ia), o(1, 3), o(0, 3)), (o(0, 3), o(0, 4), o(1, 4), o(1, 3)), (o(0, 4), o(0, 5), o(1, 5), o(1, 4)), (o(0, 5), o(0, 6), o(1, 6), o(1, 5)), (o(0, 6), o(0, 1), o(1, 1), o(1, 6))]
    FS += [tuple([ix(0, last, i) for i in range(P)]+[ix(1, last, i) for i in range(P-1)][::-1])]; fl = [ix(0, j, 0) for j in range(last+1)]; FS.append(tuple([o(0, 0)]+fl+[ix(1, j, 0) for j in range(last+1)][::-1]+[o(1, 0)]))
    lim = lambda i, y: prof[i][0]; m_ = {}                                       # the seam down the middle of the roof is shared by both halves
    mid = {ix(1, j, P-1): ix(0, j, P-1) for j in range(last+1)}; FS = [tuple(dict.fromkeys(mid.get(k, k) for k in f)) for f in FS]; use = sorted({k for f in FS for k in f}); m_ = {k: i for i, k in enumerate(use)}; house(h, [VS[k] for k in use], [tuple(m_[k] for k in f) for f in FS], .035)
    sec = lambda y, e=0.0: [V((q*p.x, p.y, p.z)) for q, r in ((1, range(1, P)), (-1, range(P-2, 0, -1))) for p in [pt(i, y) for i in r]]
    def band(y, wd=.20, th=.014):
        """A strap over the whole house at y, its two rows of rivets."""
        Q = [V((w, y, zb(y)+.03))]+sec(y)+[V((-w, y, zb(y)+.03))]; c = V((0, y, 1.6)); up = lambda p: V((p.x-max(-w+RS, min(w-RS, p.x)), 0, max(0, p.z-zt(y)+RS))).normalized() if p.z > ZK+.01 or abs(p.x) < w-.01 else V((1 if p.x > 0 else -1, 0, 0)); N = [up(p) for p in Q]; m = len(Q); vs = []
        for p, u in zip(Q, N): vs += [p+Y*wd/2-u*.01, p+Y*wd/2+u*th, p-Y*wd/2+u*th, p-Y*wd/2-u*.01]
        h.add(vs, [(i*4+k, i*4+(k+1) % 4, i*4+4+(k+1) % 4, i*4+4+k) for i in range(m-1) for k in range(4)]+[(3, 2, 1, 0), tuple((m-1)*4+k for k in range(4))])
        if hi:
            D = [0]; [D.append(D[-1]+(q-p).length) for p, q in zip(Q, Q[1:])]; k = int(D[-1]/.24)
            for j in range(k+1):
                s = .06+(D[-1]-.12)*j/k; i = next(i for i in range(m-1) if D[i+1] >= s); f = (s-D[i])/(D[i+1]-D[i]); p = Q[i].lerp(Q[i+1], f); u = N[i].lerp(N[i+1], f).normalized(); [h.rivet(p+Y*e+u*th, u, .019) for e in (-.055, .055)]
    for y in (.55, -2.05, -4.35): band(y)
    for q in (-1, 1):
        SN = V((q, 0, 0)); sd = lambda y, z: V((q*w, y, z))
        # the shuttered ports in the side: frame, dark glass, the leaf swung back against the plate
        for y, z in ((1.35, 1.66), (-5.95, 1.95)):
            F = F_(sd(y, z), SN, Z); u = 1 if (F.to_3x3() @ X).y > 0 else -1; h.box((.52, .74, .03), F, c=.01 if hi else 0); h.box((.40, .62, .006), F @ Matrix.Translation(V((0, 0, .028))), 'glass'); G = F @ Matrix.Translation(V((-u*.30, 0, .03))) @ Matrix.Rotation(u*.62, 4, 'Y') @ Matrix.Translation(V((-u*.24, 0, 0))); h.box((.46, .70, .025), G, c=.01 if hi else 0); hi and [h.lathe([(0, -.06), (.022, -.06), (.022, .06), (0, .06)], F @ V((-u*.29, e, .035)), Z, 8) for e in (-.24, .24)]; hi and [hexb(h, F @ V((a_*.235, b_, .03)), SN, .012, .011, False) for a_ in (-1, 1) for b_ in (-.33, 0, .33)]
        D = F_(sd(-3.25, 1.34), SN, Z); h.box((.80, 1.66, .045), D, c=.03 if hi else 0); h.box((.68, 1.52, .035), D @ Matrix.Translation(V((0, 0, .04))), c=.02 if hi else 0); hi and [hexb(h, D @ V((a_*.37, b_, .045)), SN, .014, .012, False) for a_ in (-1, 1) for b_ in (-.68, -.34, 0, .34, .68)]; hi and grab(h, D @ Matrix.Translation(V((.2, 0, .075))), .2, .06, .011)
        steps(h, sd(-.35, .45), sd(-.35, zt(-.35)-RS), SN, w=.36); c0 = V((q*(w-RS), -.35, zt(-.35)-RS)); [h.bar([p-Y*.18-u*.004, p-Y*.18+u*.09, p+Y*.18+u*.09, p+Y*.18-u*.004], u.cross(Y), .034, .012, 'dark', cap=False) for t in (.25, .62, .99, 1.36) for u in [V((q*math.cos(t), 0, math.sin(t)))] for p in [c0+u*RS]]
        rows_ = [[sd(y, .30+(YF-y)*.0145) for y in (YF-.15, YR+RC)], [sd(y, 2.08) for y in (YF-.45, YR+RC)]]; hi and [h.rivets(r, SN, .26, .019) for r in rows_]
        # the rangefinder's square end on its bracket, the window let into the slope, lifting eyes, the rail along the shoulder
        y, z = -5.33, 2.62; h.box((.95, .74, .70), F_(V((q*(w+.24), y, z-.35)), Z, Y), c=.05 if hi else .03); W_ = F_(V((q*(w+.42), y+.37, z)), Y, Z); h.box((.46, .50, .03), W_, c=.01 if hi else 0); h.box((.34, .36, .008), W_ @ Matrix.Translation(V((0, 0, .028))), 'glass'); E = F_(V((q*(w+.713), y, z)), SN, Z); h.box((.60, .56, .025), E, c=.008 if hi else 0); hi and [hexb(h, E @ V((a_*.26, b_*.24, .025)), SN, .013, .011, False) for a_ in (-1, 0, 1) for b_ in (-1, 0, 1) if a_ or b_]
        h.plate([V((q*(w-.02), y+.012, z-.35)), V((q*(w+.60), y+.012, z-.35)), V((q*(w-.02), y+.012, z-.95))], Y, .024)
        x = q*lerp(a, w, .52); M = Matrix(((1, 0, 0, x), (0, -NS.z, NS.y, YF), (0, NS.y, NS.z, ZK), (0, 0, 0, 1))); O = [M @ V((e*(.25-.04*t), .16+.52*t, 0)) for e, t in ((-1, 0), (1, 0), (1, 1), (-1, 1))]; h.plate([p+NS*.022 for p in O], NS, .026); c_ = sum(O, V())/4; h.plate([c_+(p-c_)*.74+NS*.030 for p in O], NS, .012, 'glass'); hi and h.rivets([c_+(p-c_)*.88+NS*.022 for p in O], NS, .15, .011, closed=True)
        eye(h, V((q*(w-RS-.1), 1.15, zt(1.15)+.01)), Z, Y); eye(h, V((q*(w-RS-.1), -6.6, zt(-6.6)+.01)), Z, Y)
        t = 1.2; pr = lambda y: V((q*(w-RS+RS*math.cos(t)), y, zt(y)-RS+RS*math.sin(t))); hoopr(h, [pr(y) for y in (-.9, -1.8)], .20, n=(q*math.cos(t), 0, math.sin(t))); hoopr(h, [pr(y) for y in (-2.4, -4.1)], .20, n=(q*math.cos(t), 0, math.sin(t))); louvres(h, V((q*1.45, YR, 2.15)), -Y, .85, .6)
    # the flap over the opening with its row of studs, the lip round it
    h.box((2*a+.22, .24, .03), Matrix(((1, 0, 0, 0), (0, -NS.z, NS.y, YP1-.10*NS.z), (0, NS.y, NS.z, ZP1+.10*NS.y), (0, 0, 0, 1))), c=.008 if hi else 0); hi and [hexb(h, V((x, YP1-.10*NS.z, ZP1+.10*NS.y))+NS*.03, NS, .019, .017, False) for x in [lerp(-a, a, i/(4*n+2)) for i in range(4*n+3)]]
    for q in (-1, 1): h.bar([V((q*(a+.045), YF, ZP0-.05))+Y*.001, V((q*(a+.045), YF, ZK))+Y*.001], Y, .07, .022); h.bar([V((q*(a+.045), YF, ZK))+NS*.001, V((q*(a+.045), YP1, ZP1))+NS*.001], NS, .07, .022)
    hoop = V((0, YF, ZP0-.035)); h.bar([hoop-X*(a+.08)+Y*.001, hoop+X*(a+.08)+Y*.001], Y, .07, .022); [lug(h, V((x, YF, .78)), Y, .04, .05) for x in GX]
    # on the roof: the two tall periscopes, hatches, ventilators, a raft lashed flat
    r_ = lambda x, y: V((x, y, zt(y)+.045)); periscope(h, r_(.75, -5.0), .11, .85); periscope(h, r_(-.5, -.25), .09, .45); [hatch(h, r_(q*.95, -1.15), .76, .76) for q in (-1, 1)]; hatch(h, r_(-.4, -3.2), .76, .76); [cowl(h, r_(q*1.0, -6.3), .17, .26) for q in (-1, 1)]; floatr(h, F_(V((.95, -3.2, zt(-3.2)+.02)), Z, X), 2.0, 1.1, .17)
    backdoor(h, YR, 0, 1.28); steps(h, V((.80, YR, .5)), V((.80, YR, 2.9)), -Y, w=.34)
    # what lifts: the drum the guns stand in, their collars, the barrels
    k = 56 if hi else 20; rd = .80; g.lathe([(0, -a+.03), (rd-.02, -a+.03), (rd, -a+.05), (rd, a-.05), (rd-.02, a-.03), (0, a-.03)], T0, X, k); bm = []
    for x in [(p+q)/2 for p, q in zip(GX, GX[1:])]: g.lathe([(rd-.02, x-.055), (rd+.012, x-.055), (rd+.012, x+.055), (rd-.02, x+.055)], T0, X, k)
    for i, x in enumerate(GX):
        o = T0+X*x; g.lathe([(0, .30), (.425, .30), (.425, .90), (.405, .93), (.405, 1.02), (.375, 1.05), (0, 1.05)], o, Y, U.sg(44)); hi and bolts(g, o+Y*.93, Y, .415, 16, .012, .012)
        pf = [(.352, .60), (.356, .65), (.356, 1.90), (.350, 1.95), (.338, 1.97), (.325, 3.10), (.318, 3.14), (.296, 3.17), (.262, 4.60), (.225, 6.2), (.192, 7.45), (.190, L-.40), (.200, L-.33), (.210, L-.24), (.210, L-.05), (.204, L)]; bars.append(gun('Barrel_Recoil_'+('LCR' if n == 3 else 'LR')[i], o, pf, .1016, hoops=((1.93, .353, .05, .010), (3.12, .322, .04, .009), (4.6, .262, .03, .006), (L-.42, .191, .025, .005)), band=(1.10, 1.84, .356)))
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.9, L-.04))
def build(): return shape(SPEC, 3.02, 3)
