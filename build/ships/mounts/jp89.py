"""12.7 cm/40 Type 89 twin behind its open shield, as the battleships, cruisers and carriers had it: off photographs of one left ashore at Balikpapan (the four round-nosed cylinders over the guns, the bent plates, the irons) and of the Haguro's port battery from abaft her bridge (the shield's shape from the side: the face that leans, the rolled brow, the roof with its flap run out behind);
the guns 68 cm apart. The outside only."""
from jphouse import *
from rnopen import tray
GX = (-.34, .34); L = 3.85; T0 = V((0, .30, 1.78)); ZB = .42
def sec(k=9): return [(1.55, ZB), (1.50, 1.20), (1.40, 1.75)]+[(.52+.84*math.cos(a), 1.96+.84*math.sin(a)) for a in [lerp(.12, pi/2, i/k) for i in range(k+1)]]+[(-.70, 2.83)]
BORE = .0635
def PROF(L): return [(.160, .60), (.160, 1.10), (.150, 1.14), (.140, 1.85), (.134, 1.90), (.100, L-.26), (.098, L-.18), (.112, L-.11), (.114, L-.03), (.106, L)]
SPEC = dict(name='12.7 cm/40 Type 89 twin, open shield (model A1)', category='Dual-purpose', caliber_mm=127, bore_length_m=5.284, barrel_count=2, spacing=.34, trunnion=tuple(T0), muzzle=L, recoil=.45, elev=(-8, 90), traverse=(-180, 180),
            view=1.9, centre=(0, .5, 1.6), ortho=13, side=(0, .7, 1.4), hero=(-5.0, 5.8, 2.9), hero2=(5.0, 5.8, 2.9), rear=(-4.0, -5.6, 3.2), show=14, check_elev=True, clear_r=0, gap=.004, mz=1.6)
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 4; B = Bent(sec(9 if hi else 4)); kk = 7 if hi else 3; w = .215; W = 1.56; YB = -.70; E_ = B.D[-1]
    base.lathe([(.6, 0), (1.32, 0), (1.32, .035), (1.22, .05), (1.20, .12), (.6, .12)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .036), Z, 1.27, 32, .016, .014); base.lathe([(0, .02), (.95, .02), (.95, .03), (0, .03)], (0, 0, 0), Z, sg(48), 'dark'); h.lathe([(.96, .13), (1.22, .13), (1.24, .16), (1.24, .30), (1.18, .33), (.96, .33), (.96, .13)], (0, 0, 0), Z, sg(72))
    va = B.v_z(1.12); vb = E_-.10; vm = B.v_z(1.20)
    for a, b in ((-W, -.72), (-.72+.004, GX[0]-w), (GX[0]+w, GX[1]-w), (GX[1]+w, .72-.004), (.72, W)): [B.sheet(h, a, b, v0, v1) for v0, v1 in ((0, vm), (vm+.004, E_))]
    for x in GX: B.sheet(h, x-w+.002, x+w-.002, 0, va); B.sheet(h, x-w+.002, x+w-.002, vb, E_, riv=(0, 0, 0, 0)); well(h, B, T0, x, w, .86, va, vb); [(B.lip(h, x+e*w, va, vb), h.bar([V((x+e*(w+.05), p.y, p.z)) for p, n in B.part(va, vb)], lambda i, L_=B.part(va, vb): L_[i][1], .08, .014)) for e in (-1, 1)]
    for q in (-1, 1):
        # the flank: the section itself, its after edge raked, bars along it; lights and irons; the roof's flap behind
        P = [V((q*W, p.y, p.z)) for p, n in B.part(0, E_)]+[V((q*W, YB-.10, 2.45)), V((q*W, -.42, ZB))]; h.plate(P, X*q, .022); h.tube(P, .016, kk, closed=True); hi and h.rivets(inset(P, X*q, .05), X*q, .12, .011, closed=True)
        for z in (.98, 1.84): h.bar([V((q*W, lerp(1.50, 1.38, (z-1)/.9), z)), V((q*W, lerp(-.42, YB-.1, (z-ZB)/2.03), z))], X*q, .07, .035)
        hi and [h.bar([V((q*W, y, ZB+.05)), V((q*W, y-.10, 2.35))], X*q, .05, .014) for y in (.95, .42, -.10)]
        h.plate([V((q*.02, YB, 2.825)), V((q*W, YB, 2.825)), V((q*(W-.25), -1.35, 2.66)), V((q*.02, -1.35, 2.66))], V((0, -.25, 1)).normalized(), .018); [h.bar([V((q*x, -1.25, 2.67)), V((q*x, YB+.05, 2.42))], X, .04, .03) for x in (.9, 1.3)]
        for z in (.72, 1.0, 1.28, 1.56): F = B.frame(q*1.34, B.v_z(z)); grabs(h, F, 1, .26, .07)
        for x, v, a, b in ((q*.98, B.v_z(1.55), .30, .36), (q*1.02, E_*.66, .34, .22)): F = B.frame(x, v); h.box((a, b, .02), F, c=.012 if hi else 0); h.box((a*.74, b*.72, .010), F @ Matrix.Translation(V((0, 0, .018))), 'glass'); h.box((a+.08, .03, .12), F @ Matrix.Translation(V((0, b/2+.02, 0))), c=.005 if hi else 0)
        F = B.frame(q*.42, E_*.60); grabs(h, B.frame(q*1.36, E_*.62), 3, .26, .07, .28); eye(h, V((q*1.1, -.3, 2.84)), Z, Y, .05); lug(h, V((q*W, .6, .60)), X*q, .045, .08)
        # within, seen from behind: the cheek that carries the trunnion, the layer's gear, wheel and seat, the platform the loaders stand on
        h.plate([V((q*.80, y, z)) for y, z in ((-.45, .33), (.95, .33), (.52, T0.z+.02), (.42, T0.z+.16), (.18, T0.z+.16), (.08, T0.z+.02))], X*q, .09); h.lathe([(0, 0), (.15, 0), (.15, .04), (.09, .06), (0, .06)], V((q*.80, T0.y, T0.z)), X*q, sg(24)); hi and bolts(h, V((q*.84, T0.y, T0.z)), X*q, .12, 8, .011, .010)
        h.box((.30, .34, .44), F_(V((q*1.12, .55, 1.06)), Z, Y), c=.02 if hi else 0); wheel(h, V((q*1.12, .33, 1.34)), -Y, .17, 4); scope(h, V((q*1.10, .72, 1.72)), l=.5, r=.035); h.bar([V((q*1.12, .58, 1.48)), V((q*1.12, .70, 1.66))], Y, .06, .04); pad(h, V((q*1.14, -.15, .98)), post=.60, a=.17, rest=.24)
        fl = [V((q*.66, -1.50, .36)), V((q*1.62, -1.35, .36)), V((q*1.66, .95, .36)), V((q*1.15, 1.25, .36)), V((q*.66, 1.1, .36))]; h.plate(fl, Z, .025, 'tread'); h.tube(fl, .016, kk, closed=True); [h.bar([V((q*.9, y, .28)), V((q*1.6, y, .30))], Z, .09, .05) for y in (-1.0, 0, .8)]
    # what lifts: the two guns in their sleeves, the curved plates in the slots, the cylinders, the breeches and the loading trays behind
    g.lathe([(0, -.67), (.11, -.67), (.11, .67), (0, .67)], T0, X, sg(20))
    for i, x in enumerate(GX):
        o = T0+X*x; s_ = -1 if i == 0 else 1; shutter(g, T0, x, w-.012, .85, -62, 138); g.lathe([(.10, -.75), (.20, -.75), (.20, .58), (.17, .62), (.17, .92), (.10, .92)], o, Y, sg(34)); [capsule(g, o+V((e*.100, 0, .285)), -.90, 1.20, .082) for e in (-1, 1)]; g.box((.34, .30, .24), F_(o+V((0, -.48, .10)), Z, Y), c=.02 if hi else 0)
        tray(g, lambda a, y, z: o+V((a, y, z)), s_*.25, -1.22, -.70, .02, .07); g.bar([o+V((s_*.16, -.72, -.05)), o+V((s_*.30, -.80, -.07))], Z, .10, .04)
    bars = finish(SPEC, base, h, c, g, GX, PROF(L), BORE, (), None)
    for b, x in zip(bars['parts'][-2:], GX): o = T0+X*x; b.box((.38, .34, .40), F_(o+V((0, -.98, -.21)), Z, Y), c=.025 if hi else 0); b.lathe([(.05, -.85), (.155, -.85), (.155, -.72), (.05, -.72)], o, Y, sg(28)); b.lathe([(0, 0), (.10, 0), (.10, .015), (.05, .03), (0, .03)], o-Y*1.15, -Y, sg(20), 'gun')
    return bars
