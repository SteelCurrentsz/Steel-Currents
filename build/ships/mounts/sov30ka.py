"""30 mm twin six-barrelled mounting of the Kortik (Kashtan) battery: shaped off four photographs (the maker's picture from dead ahead, two of her starboard bow aboard the Kuznetsov's and a corvette's mountings, the Neustrashimy's from below), its height off the published figure. Drawn as the photographs have it with no missiles aboard.
Two fat drums either side of a hollowed pedestal, a gun in its box on the end of each, the pierced baskets that catch its cases slung beneath; on the pedestal the head with its long eight-sided dish, the small dish to starboard among its boxes, the lenses to port. The outside only."""
from smallguns import *
from sovturret import *
GX = (-1.31, 1.31); ZT = .60; L = 1.72; GZ = .06
SPEC = dict(name='30 mm twin six-barrelled mounting, Kortik (Kashtan)', category='Close-in battery', caliber_mm=30, bore_length_m=1.62, barrel_count=2, spacing=2.62, trunnion=(0, 0, ZT), muzzle=L, recoil=.013, elev=(-10, 85), traverse=(-180, 180),
            view=1.5, centre=(0, .2, 1.05), ortho=9, side=(0, .2, 1.2), hero=(3.6, 5.4, 1.9), hero2=(-3.6, 5.4, 1.9), rear=(-3.6, -5.0, 2.6), show=14, check_elev=True, clear_r=0, gap=.006, mz=1.6)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; B = lambda p, x0, x1, y0, y1, z0, z1, m='paint', c=.012: carve(p, (min(x0, x1), y0, z0), (max(x0, x1), y1, z1), [], c=c) if m == 'paint' else p.box((abs(x1-x0), y1-y0, z1-z0), Matrix.Translation(V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=0)
    base.lathe([(.5, 0), (.86, 0), (.86, .035), (.80, .04), (.80, .075), (.5, .075)], (0, 0, 0), Z, sg(80)); hi and bolts(base, (0, 0, .035), Z, .83, 44, .010, .010)
    h.lathe([(.5, .075), (.76, .075), (.76, .11), (.70, .12), (.70, .15), (0, .15)], (0, 0, 0), Z, sg(72)); hi and bolts(h, (0, 0, .11), Z, .73, 36, .009, .009)
    # the pedestal: a block between the drums, hollowed above, its front laid back a little
    carve(h, (-.56, -.60, .14), (.56, .64, .70), [(V((0, .64, .40)), V((0, 1, .28))), (V((.56, .5, .4)), V((.5, .5, 0))), (V((-.56, .5, .4)), V((-.5, .5, 0)))], c=.015)
    for q in (-1, 1):
        h.lathe([(0, .40), (.555, .40), (.555, .56), (.50, .57)], T0, X*q, sg(56)); hi and bolts(h, T0+X*q*.40, X*-q, .52, 28, .008, .007)
        F = F_(V((q*.245, .642, .385)), V((0, 1, .28)).normalized(), Z); h.box((.44, .36, .012), F, c=.03 if hi else 0); hi and [hexb(h, F @ V((a, b, .012)), F.to_3x3() @ Z, .009, .008, False) for a in (-.19, -.06, .06, .19) for b in (-.15, .15)]; hi and [hexb(h, F @ V((a, b, .012)), F.to_3x3() @ Z, .009, .008, False) for a in (-.19, .19) for b in (-.05, .05)]
        # a drum: its bands and the short ribs pressed round it
        h.lathe([(.50, .56), (.50, .60), (.515, .605), (.515, .64), (.50, .645), (.50, .95), (.515, .955), (.515, 1.02), (.50, 1.03), (.50, 1.06), (.30, 1.06)], T0, X*q, sg(64)); nb = 26 if hi else 13
        for i in range(nb): t = 2*pi*(i+.5)/nb; u = V((0, math.cos(t), math.sin(t))); s = X.cross(u); h.box((.20, .050, .013), F_(T0+X*q*.79+u*.498, u, s), c=.006 if hi else 0)
        hi and bolts(h, T0+X*q*1.02, X*q, .508, 30, .007, .006)
        h.lathe([(0, .30), (.045, .30), (.045, .80), (.055, .805), (.055, .85), (0, .85)], V((q*.93, .56, ZT-.35)), Z, sg(18)); B(h, q*.85, q*1.01, .44, .62, ZT-.16, ZT+.02); h.box((.10, .10, .02), F_(V((q*.93, .62, ZT-.07)), Y, Z), c=0)
        # the basket: a pierced box before, its roof falling forward; a railed trough behind, rising aft
        x0, x1 = q*1.55, q*2.24; zb = .10; A = [V((x0, .12, zb)), V((x1, .12, zb)), V((x1-q*.03, .98, zb)), V((x0, .98, zb))]; T_ = [V((x0, .12, .47)), V((x1-q*.10, .12, .47)), V((x1-q*.14, .82, .31)), V((x0, .82, .31))]; house(h, A+T_, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], .008)
        def holes(a, b, c_, d, nu, nv):
            n = (b-a).cross(d-a).normalized(); ce = (a+b+c_+d)/4; n = n if n.dot(ce-V((q*1.78, .5, .25))) > 0 else -n
            for i in range(nu):
                for j in range(nv): u, v = (i+.6)/(nu+.2), (j+.6)/(nv+.2); p = a.lerp(b, u).lerp(d.lerp(c_, u), v); s = n.cross(Z if abs(n.z) < .9 else Y).normalized(); t_ = n.cross(s); m = 6 if hi else 4; h.add([p+n*.0045+s*.015*math.cos(2*pi*k/m)+t_*.015*math.sin(2*pi*k/m) for k in range(m)], [tuple(range(m))], 'bore')
        holes(T_[0], T_[1], T_[2], T_[3], 7, 8); holes(T_[3], T_[2], A[2], A[3], 7, 3); holes(T_[1], T_[2], A[2], A[1], 8, 3)
        P = lambda y, z: V((lerp(x1, x1-q*.10, max(0, z-zb)/.37), y, z)); hz = lambda y: lerp(.47, .86, ((.12-y)/.75)**.8) if y > -.63 else lerp(.86, .60, (-.63-y)/.25); ys = [.12, -.08, -.28, -.46, -.63, -.76, -.88]
        h.add([P(y, zb) for y in ys]+[P(y, hz(y)) for y in ys], [(i, i+1, len(ys)+i+1, len(ys)+i)[::(1 if q > 0 else -1)] for i in range(len(ys)-1)], 'paint'); h.add([P(y, zb)-X*q*.012 for y in ys]+[P(y, hz(y))-X*q*.012 for y in ys], [(i, len(ys)+i, len(ys)+i+1, i+1)[::(1 if q > 0 else -1)] for i in range(len(ys)-1)], 'paint')
        h.tube([P(y, hz(y)) for y in ys]+[P(-.88, zb)], .016, kk); [h.tube([P(y, lerp(zb, hz(y), f)) for y in ys], .011, kk) for f in (.33, .66)]; [h.tube([P(y, zb), P(y, hz(y))], .011, kk, cap=False) for y in ys[1:-1:2]]; h.tube([A[3]-Z*.01, A[2]-Z*.01, P(-.88, zb-.01), V((x0, -.88, zb-.01))], .016, kk, closed=True); h.box((.72, 1.0, .012), F_(V(((x0+x1)/2, -.38, zb)), Z, Y), 'tread', c=0)
        for y in (-.50, .50): h.tube([V((q*.62, y*1.05, .17)), V((x0, y, zb))], .020, kk); h.tube([V((q*.56, y*1.25, .15)), V((x0+q*.2, y*1.25, zb-.02))], .016, kk)
    F = F_(V((0, .66, .215)), Y, Z); h.lathe([(0, -.33), (.036, -.33), (.036, -.20), (.048, -.195), (.048, -.06), (.030, -.055), (.030, .06), (.048, .065), (.048, .20), (.036, .205), (.036, .33), (0, .33)], V((0, .70, .215)), X, sg(20)); [h.box((.05, .09, .07), F @ Matrix.Translation(V((e*.25, -.0, -.03))), c=0) for e in (-1, 1)]
    h.box((.80, 1.0, .01), F_(V((0, 0, .705)), Z, Y), 'dark', c=0); [B(h, x-.05, x+.05, .25, .42, .70, .80) for x in (-.2, .05, .22)]
    # the head: a neck, its box, the long dish and its feed on four struts
    carve(h, (-.33, -.42, .70), (.33, .20, 1.34), [(V((0, .20, 1.1)), V((0, .7, .5)))], c=.03); carve(h, (-.27, -.50, 1.10), (.27, .22, 2.02), [(V((0, -.50, 1.8)), V((0, -.5, .5)))], c=.03); zd, yd = 1.69, .46
    oc = [(.125, .70), (.355, .345), (.355, -.335), (.15, -.70), (-.15, -.70), (-.355, -.335), (-.355, .345), (-.125, .70)]; bowl = lambda x, z: yd-.18+.42*(x*x*1.3+z*z*.62); R_ = [[(x*f, z*f) for i, (x, z) in enumerate(sum([[a, ((a[0]+b[0])/2, (a[1]+b[1])/2)] for a, b in zip(oc, oc[1:]+oc[:1])], []))] for f in (.12, .36, .6, .82, 1)]; w = 16
    for o, fl in ((0, 1), (-.016, -1)): VS = [V((x, bowl(x, z)+o, zd+z)) for r in R_ for x, z in r]; h.add(VS, [(i*w+j, i*w+(j+1) % w, (i+1)*w+(j+1) % w, (i+1)*w+j)[::fl] for i in range(4) for j in range(w)]+[tuple(range(w))[::-fl]], 'paint')
    h.tube([V((x, bowl(x, z)-.008, zd+z)) for x, z in R_[-1]], .011, kk, closed=True); h.lathe([(0, 0), (.20, 0), (.16, -.14), (0, -.14)], V((0, yd-.20, zd)), Y, sg(24)); fd = V((0, yd+.34, zd)); h.lathe([(0, -.52), (.034, -.52), (.034, -.10), (.045, -.09), (.045, .0), (.028, .01), (0, .01)], fd, Y, sg(18), 'gun')
    for x, z in ((.33, .33), (-.33, .33), (.27, -.42), (-.27, -.42)): h.tube([V((x, bowl(x, z), zd+z)), fd-Y*.05+V((x*.10, 0, z*.10))], .013, kk)
    for z in (-.35, .30): h.tube([V((-.18, yd-.14, zd+z)), V((-.18, .15, zd+z*.6))], .018, kk); h.tube([V((.18, yd-.14, zd+z)), V((.18, .15, zd+z*.6))], .018, kk)
    # to starboard: the round-backed case, the little dish, the boxes and horns packed about them
    h.lathe([(0, .27), (.20, .27), (.20, .36)], V((0, -.10, 1.56)), X, sg(28)); h.lathe([(0, .36), (.43, .36), (.45, .38), (.45, .80), (.43, .82), (0, .82)], V((0, -.16, 1.56)), X, sg(44)); hi and bolts(h, V((.82, -.16, 1.56)), X, .40, 20, .010, .010); B(h, .40, .90, -.10, .24, 1.12, 1.42); B(h, .40, .92, .0, .24, 1.42, 2.02)
    for x0_, x1_, y0, y1, z0, z1 in ((.92, 1.0, .02, .20, 1.66, 1.92), (.92, 1.02, -.20, .16, 1.46, 1.58), (.92, 1.02, -.20, .18, 1.32, 1.44), (.84, .96, -.02, .20, 1.16, 1.30), (.55, .75, -.10, .08, 2.02, 2.12), (.60, .74, .04, .20, 2.10, 2.28), (.44, .54, -.24, .04, 1.98, 2.10)): B(h, x0_, x1_, y0, y1, z0, z1, c=.008)
    o = V((.72, .36, 1.66)); el = [(.20*math.cos(t), .315*math.sin(t)) for t in [2*pi*i/(24 if hi else 12) for i in range(24 if hi else 12)]]; w = len(el); bo = lambda x, z: -.07+.9*(x*x+z*z*.5)
    for o_, fl in ((0, -1), (-.012, 1)): h.add([o+V((0, bo(0, 0)+o_, 0))]+[o+V((x*f, bo(x*f, z*f)+o_, z*f)) for f in (.5, 1) for x, z in el], [(0, 1+j, 1+(j+1) % w)[::-fl] for j in range(w)]+[(1+j, 1+w+j, 1+w+(j+1) % w, 1+(j+1) % w)[::-fl] for j in range(w)], 'paint')
    h.tube([o+V((x, bo(x, z)-.006, z)) for x, z in el], .008, kk, closed=True); h.lathe([(0, -.08), (.026, -.08), (.026, .17), (.034, .175), (.034, .22), (0, .22)], o, Y, sg(14), 'gun'); [h.tube([o+V((x, bo(x, z), z)), o+V((x*.1, .18, z*.1))], .008, kk) for x, z in ((.16, .19), (-.16, .19), (0, -.30))]; h.lathe([(0, -.14), (.10, -.14), (.07, -.07), (0, -.07)], o, Y, sg(16))
    for x, z, r in ((.58, 2.06, .05), (.90, 2.06, .045)): h.lathe([(0, -.14), (r*.7, -.14), (r*.7, 0), (r, .04), (r, .10), (r*.8, .10), (r*.6, .03), (0, .03)], V((x, .20, z)), Y, sg(18))
    h.lathe([(0, 0), (.02, 0), (.095, .10), (.095, .115), (.085, .115), (.01, .01)], V((.47, .22, 2.09)), Y, sg(20))
    hi and [h.tube(wobble_(a, b_, d_), .009, 5, 'bloomer') for a, b_, d_ in ((V((.95, .20, 1.86)), V((.82, .26, 1.44)), .10), (V((.98, .18, 1.72)), V((.98, .18, 1.40)), .08), (V((.60, .24, 2.02)), V((.86, .24, 1.80)), .07), (V((.98, .0, 1.66)), V((1.0, -.1, 1.30)), .09), (V((.5, .24, 1.50)), V((.60, .24, 1.20)), .06))]
    # to port: the sight's case, its great lens and the small one under it
    h.lathe([(0, .27), (.20, .27), (.20, .40)], V((0, -.10, 1.60)), -X, sg(28)); B(h, -.38, -.56, -.20, .30, 1.20, 1.86); B(h, -.56, -.94, -.16, .36, 1.52, 1.92); B(h, -.56, -.90, -.10, .30, 1.20, 1.52); B(h, -.62, -.90, -.06, .30, 1.92, 2.08); B(h, -.38, -.46, .10, .34, 1.24, 1.56, c=.008)
    for x, z, r, y in ((-.78, 1.72, .125, .36), (-.74, 1.38, .065, .30), (-.80, 2.0, .05, .30)): h.lathe([(r*.5, -.02), (r+.022, -.02), (r+.022, .05), (r, .05), (r, .012), (r*.5, .012)], V((x, y, z)), Y, sg(28)); h.lathe([(r, .010), (r*.6, .022), (0, .030)], V((x, y, z)), Y, sg(24), 'glass')
    for a in ((-.94, -1.02, .0, .22, 1.58, 1.74), (-.90, -.98, -.06, .16, 1.24, 1.42), (-.34, -.46, .24, .36, 1.98, 2.12)): B(h, *a, c=.008)
    eye(h, V((0, -.2, 2.02)), Z, X, .035)
    # --- what lifts: on each drum's end the arm, the gun's case, the empty rails over it, the six barrels in their jacket
    bars = []; pass
    for i, x in enumerate(GX):
        q = 1 if x > 0 else -1; o = T0+V((x, 0, GZ)); g.lathe([(0, 1.072), (.40, 1.072), (.40, 1.11), (0, 1.11)], T0, X*q, sg(44)); hi and bolts(g, T0+X*q*1.11, X*q, .36, 18, .012, .010)
        carve(g, (x-.19, -.56, ZT-.17), (x+.19, .34, ZT+.27), [(V((0, .34, ZT+.05)), V((0, .9, -.35))), (V((0, -.56, ZT)), V((0, -.9, -.3)))], c=.02); carve(g, (x-.14, .28, ZT-.08), (x+.14, .52, ZT+.20), [], c=.03); g.lathe([(0, .46), (.115, .46), (.115, .56), (.10, .58), (0, .58)], o, Y, sg(28)); hi and bolts(g, o+Y*.56, Y, .100, 10, .009, .008)
        xs = x+q*.192; hub = V((xs, -.14, ZT+.05)); g.lathe([(0, 0), (.11, 0), (.11, .018), (.06, .028), (0, .028)], hub, X*q, sg(24)); [g.bar([hub+V((0, math.cos(t)*.12, math.sin(t)*.12)), hub+V((0, math.cos(t)*.19, math.sin(t)*.19))], X*q, .018, .014) for t in [pi*k/6 for k in range(12)]]; g.box((.17, .26, .014), F_(V((xs, -.43, ZT+.05)), X*q, Z), c=.01 if hi else 0); g.box((.16, .20, .014), F_(V((xs, .16, ZT+.05)), X*q, Z), c=.01 if hi else 0)
        zt = ZT+.27; [g.bar([V((x+e*.15, -.66, zt+.055)), V((x+e*.15, .30, zt+.055))], Z, .05, .035) for e in (-1, 1)]; [g.bar([V((x-.20, y, zt+.03)), V((x+.20, y, zt+.03))], Z, .05, .05) for y in (-.58, -.28, .06, .26)]; g.box((.30, .34, .012), F_(V((x, -.14, zt+.06)), Z, Y), 'tread', c=0); [g.box((.05, .07, .06), F_(V((x+e*.15, .30, zt+.075)), Z, Y), c=0) for e in (-1, 1)]
        g.tube([V((x-q*.10, .44, ZT-.10)), V((x-q*.14, .30, ZT-.22)), V((x-q*.10, -.10, ZT-.22)), V((x-q*.10, -.25, ZT-.14))], .030, kk)
        b = Part('Barrel_Recoil_'+'LR'[i], o); bars.append(b); b.lathe([(.05, .5), (.072, .5), (.072, 1.16), (.086, 1.165), (.086, 1.23), (.078, 1.235), (.078, 1.42), (.088, 1.425), (.088, L-.02), (.082, L), (.026, L), (.026, L-.03), (0, L-.03)], o, Y, sg(32), 'gun')
        for k in range(6): t = 2*pi*k/6; p = o+V((.053*math.cos(t), 0, .053*math.sin(t))); b.lathe([(.023, L-.002), (.023, L+.008), (.0165, L+.009), (.0165, L-.01)], p, Y, sg(16), 'gun'); b.lathe([(.0165, L+.006), (.0165, L-.06), (0, L-.06)], p, Y, sg(12), 'bore')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, GZ)) for x in GX], soot=(L-.3, L-.005))
def wobble_(a, b, d): return [a.lerp(b, t)+(V((.5, .8, 0)))*d*math.sin(pi*t) for t in [i/8 for i in range(9)]]
