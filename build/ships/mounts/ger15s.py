"""15 cm/55 single in its shield, MPL C/28, of the Deutschland class: off photographs of the Admiral Graf Spee's own guns (broad on at Montevideo in December 1939 with her crew beside them, for the size; and her No.4 from above after the scuttling, February 1940, for the plan, the face and its fittings).
A shield of flat plates: one sloped face with an arched slot and a shuttered port either side, a flat roof with a narrow sloped strip down each edge, upright flanks, doors behind. The outside only."""
from smallguns import *
from sovturret import *
YT, ZT = .30, 1.42; L = 6.15; W, WR, ZS, ZR, Z0, YA = 1.26, .90, 2.06, 2.34, .30, -1.80; YF, YR = 1.72, .98; SW = .31
fy = lambda z: lerp(YF, YR, (z-Z0)/(ZR-Z0))
SPEC = dict(name='15 cm/55 single in its shield, MPL C/28 (Graf Spee)', category='Secondary battery', caliber_mm=150, bore_length_m=7.8, barrel_count=1, spacing=0, trunnion=(0, YT, ZT), muzzle=L, recoil=.37, elev=(-10, 35), traverse=(-150, 150),
            view=2.0, centre=(0, 1.3, 1.2), ortho=16, side=(0, 1.3, 1.6), hero=(-4.9, 5.8, 2.6), hero2=(4.9, 5.8, 2.6), rear=(-4.6, -5.0, 3.0), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.8)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; t = .03; nf = V((0, ZR-Z0, YF-YR)).normalized(); uf = V((0, YR-YF, ZR-Z0)).normalized()
    base.lathe([(.5, 0), (1.05, 0), (1.05, .05), (.96, .07), (.96, .18), (.90, .20), (.5, .20)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .05), Z, 1.0, 30, .016, .015); h.lathe([(.4, .20), (.86, .20), (.86, .33), (.4, .33)], (0, 0, 0), Z, sg(56))
    fp = lambda x, z: V((x, fy(z), z)); zs0, zs1 = .62, 2.275; arc = [fp(SW*math.cos(a), zs1-SW+SW*math.sin(a)) for a in [pi*i/(14 if hi else 6) for i in range(15 if hi else 7)]]; slot = [fp(-SW, zs0), fp(SW, zs0)]+arc; port = lambda q: [fp(q*x, z) for x, z in ((.56, 1.44), (.96, 1.44), (.96, 1.90), (.56, 1.90))][::q]
    out = [fp(-W, Z0), fp(W, Z0), fp(W, ZS), fp(WR, ZR), fp(-WR, ZR), fp(-W, ZS)]; h.plate(out, nf, t, holes=[slot, port(1), port(-1)])
    for q in (-1, 1):
        fl = [V((q*W, y, z)) for y, z in ((YA, Z0), (YF, Z0), (fy(ZS), ZS), (YA, ZS))]; h.plate(fl, X*q, t); st = [V((q*W, YA, ZS)), V((q*W, fy(ZS), ZS)), V((q*WR, YR, ZR)), V((q*WR, YA, ZR))]; n = (st[1]-st[0]).cross(st[3]-st[0]); n = (n if n.z > 0 else -n).normalized(); h.plate(st, n, t)
        h.tube([fl[1], fl[2], st[2]], .016, kk); h.tube([st[0], st[1]], .014, kk); h.tube([st[3], st[2]], .014, kk); h.tube([fl[0], st[0], st[3]], .020, kk); h.bar([V((q*(W+.005), YA, Z0+.06)), V((q*(W+.005), YF-.04, Z0+.06))], X*q, .12, .018)
        hi and [hexb(h, V((q*(W+.002), y, z)), X*q, .018, .012, False) for z in (.62, 1.95) for y in [lerp(-1.65, 1.0, i/9) for i in range(10)]]; hi and [hexb(h, V((q*(W+.002), fy(z)-.10, z)), X*q, .018, .012, False) for z in (.8, 1.1, 1.4, 1.7)]
        # the port's frame, its two shutters folded back, the eave over it
        P = [p+nf*.012 for p in port(q)]; h.tube(P, .016, kk, closed=True); F = F_(fp(q*.76, 1.94)+nf*.03, nf, uf); h.box((.52, .03, .14), F, c=.006 if hi else 0); F = F_(fp(q*.76, 1.41)+nf*.03, (nf*.5-uf*.8), nf); h.box((.40, .24, .018), F, c=.008 if hi else 0); [h.lathe([(0, -.05), (.018, -.05), (.018, .05), (0, .05)], fp(q*(.76+e*.14), 1.425)+nf*.03, X, 10 if hi else 5) for e in (-1, 1)]; h.box((.52, .62, .02), F_(fp(q*.76, 1.67)-nf*.30, nf, uf), 'dark', c=0)
        for x, z in ((.50, 2.18), (.44, 1.72), (.44, 1.30), (1.10, 1.98), (1.10, 1.45), (.46, .95), (1.08, .80)): o = fp(q*x, z); [h.box((.018, .11, .055), F_(o+X*e*.03, nf, uf), c=0) for e in (-1, 1)]
        for y in (.55, -1.35): h.lathe([(0, 0), (.055, 0), (.055, .02), (.030, .035), (0, .035)], V((q*.74, y, ZR)), Z, sg(18))
        h.tube([V((q*(W-.02), -.9, 1.45)), V((q*(W+.07), -.9, 1.45)), V((q*(W+.07), .3, 1.45)), V((q*(W-.02), .3, 1.45))], .016, kk)
        # behind: a leaf of the door either side, swung out a little; the seat and wheel within
        d = [V((q*.60, YA, .36)), V((q*(W-.05), YA, .36)), V((q*(W-.05), YA, 1.92)), V((q*.60, YA, 1.92))]; h.plate(d, -Y, t); hi and h.tube(d, .012, 5, closed=True); [h.lathe([(0, -.09), (.024, -.09), (.024, .09), (0, .09)], V((q*(W-.04), YA-.03, z)), Z, 10 if hi else 5) for z in (.62, 1.66)]; grab(h, F_(V((q*.70, YA-.03, 1.15)), -Y, X), .24, .07, .013)
        h.bar([V((q*.72, -.55, .33)), V((q*.72, -.55, .78))], X, .09, .09); h.lathe([(0, 0), (.17, 0), (.18, .03), (.15, .055), (0, .05)], V((q*.72, -.55, .78)), Z, sg(20)); w = V((q*.66, .42, 1.12)); wheel(h, w, V((0, -1, .3)), .17)
        h.plate([V((q*.37, y, z)) for y, z in ((-.50, .33), (.62, .33), (YT+.20, ZT+.16), (YT-.20, ZT+.16))], X*q, .09); h.lathe([(0, 0), (.16, 0), (.16, .04), (.07, .055), (0, .055)], V((q*.46, YT, ZT)), X*q, sg(28))
    roof = [V((-WR, YA, ZR)), V((WR, YA, ZR)), V((WR, YR, ZR)), V((-WR, YR, ZR))]; h.plate(roof, Z, t); h.plate([V((-W, YA, 1.94)), V((W, YA, 1.94)), V((W, YA, ZS)), V((WR, YA, ZR)), V((-WR, YA, ZR)), V((-W, YA, ZS))], -Y, t); [h.tube([V((-WR, y, ZR)), V((WR, y, ZR))], .018, kk) for y in (YR, YA)]
    for y, x in ((-.55, -.10), (-1.05, .22)): grab(h, F_(V((x, y, ZR)), Z, X), .30, .06, .012)
    h.box((2*W-.1, YF-YA-.5, .03), F_(V((0, -.25, .33)), Z, Y), 'tread', c=0); hi and h.tube([p+nf*.010 for p in slot], .018, 6, closed=True)
    # --- what lifts: the cradle and its curved guard that fills the slot, the breech, a plain solid, the gun
    rg = .86; A = [pi/180*a for a in range(-30, 59, 8 if hi else 14)]; m = len(A); g.add([T0+V((e*(SW-.035), rg*math.cos(a), rg*math.sin(a))) for a in A for e in (-1, 1)]+[T0+V((e*(SW-.035), (rg-.05)*math.cos(a), (rg-.05)*math.sin(a))) for a in A for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]+[(2*m+2*i, 2*m+2*i+2, 2*m+2*i+3, 2*m+2*i+1) for i in range(m-1)], 'paint')
    carve(g, (-.25, YT-1.30, ZT-.26), (.25, YT+.55, ZT+.26), [], c=.04); carve(g, (-.19, YT-1.48, ZT-.18), (.19, YT-1.28, ZT+.20), [], c=.03); g.lathe([(0, -.27), (.10, -.27), (.10, .27), (0, .27)], T0, X, sg(20)); g.lathe([(0, -.9), (.085, -.9), (.085, .86), (0, .86)], T0+Z*.36, Y, sg(18)); g.lathe([(.18, .5), (.245, .5), (.245, .98), (.230, 1.0), (.18, 1.0)], T0, Y, sg(36)); [g.bar([T0+V((e*.13, -1.0, -.34)), T0+V((e*.13, .5, -.34))], X*e, .10, .05) for e in (-1, 1)]
    b = Part('Barrel_Recoil_L', T0); b.lathe([(.12, .9), (.212, .9), (.212, 3.25), (.198, 3.27), (.170, 3.29), (.128, L-.30), (.124, L-.05), (.116, L), (.075, L), (.075, L-.02)], T0, Y, sg(40)); b.lathe([(.075, L-.02), (.075, L-.7), (0, L-.7)], T0, Y, sg(20), 'bore'); hi and b.tube([T0+V((.214*math.cos(a), 3.21, .214*math.sin(a))) for a in [2*pi*i/32 for i in range(32)]], .008, 5, closed=True)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.45, L-.01))
