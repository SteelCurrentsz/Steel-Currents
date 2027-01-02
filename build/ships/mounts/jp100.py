"""10 cm/65 twin in its closed house, Type 98 model A, of the Akizuki class, the Oyodo and the Taiho: traced off two photographs of the Harutsuki's forward mounting in dock, from her side and from ahead: raked face and high upright walls with two rivet bands, the eaves dropping round the front corners, the hipped roof with its seams side by side, the two slots, the fine louvres under rolled hoods, the round light to starboard and the long hooded one to port; the guns 66 cm apart. The outside only."""
from jphouse import *
GX = (-.33, .33); L = 4.95; T0 = V((0, .42, 1.62))
SPEC = dict(name='10 cm/65 Type 98, twin model A (Akizuki class)', category='Dual-purpose', caliber_mm=100, bore_length_m=6.73, barrel_count=2, spacing=.33, trunnion=tuple(T0), muzzle=L, recoil=.49, elev=(-10, 90), traverse=(-180, 180),
            view=2.0, centre=(0, .7, 1.5), ortho=15, side=(0, .8, 1.1), hero=(-5.4, 6.0, 2.9), hero2=(5.4, 6.0, 2.9), rear=(-4.5, -6.2, 3.6), show=12, check_elev=True, clear_r=0, gap=.006, mz=1.6)
ZB, ZW, ZT, XC = .16, 1.80, 2.60, .96
SEC = [(2.06, ZB), (2.04, .42), (1.83, 1.46), (1.58, 1.82), (1.16, 2.16), (.72, 2.43), (.30, ZT), (-1.25, ZT), (-2.62, ZW), (-2.68, .42), (-2.66, ZB)]
def slats(h, F, w, d, n, hi):
    """A fine louvre in its frame."""
    M = lambda x, y, z=0: F @ V((x, y, z)); ax = F.col[0].xyz.normalized(); up = F.col[1].xyz.normalized(); nn = F.col[2].xyz.normalized(); h.box((w, d, .016), F_(M(0, 0, .008), nn, up), 'dark', c=0); [h.box((.040, d+.08, .045), F_(M(e*(w/2+.02), 0, .022), nn, up), c=.005 if hi else 0) for e in (-1, 1)]; h.box((w+.08, .040, .045), F_(M(0, -d/2-.02, .022), nn, up), c=.005 if hi else 0)
    for i in range(n): h.box((w, d/n*.80, .007), F_(M(0, lerp(-d/2, d/2, (i+.5)/n), .030), (nn*.80+up*.60).normalized(), up), c=0)
    hi and [hexb(h, M(e*(w/2+.02), b, .045), nn, .012, .010, False) for e in (-1, 1) for b in (-d*.45, -d*.15, d*.15, d*.45)]
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 4; B = Bent(SEC); kk = 7 if hi else 3; w = .185
    R = 1.95; base.lathe([(R-.5, 0), (R+.16, 0), (R+.16, .03), (R+.02, .045), (R+.02, .10), (R-.5, .10)], (0, 0, 0), Z, sg(88)); hi and bolts(base, (0, 0, .031), Z, R+.09, 44, .015, .013); h.lathe([(0, .11), (R-.02, .11), (R-.02, .17), (0, .17)], (0, 0, 0), Z, sg(72))
    va, vb = B.v_z(1.00), B.D[6]+.24; E_ = B.D[-1]; cols = [(-XC, GX[0]-w), (GX[0]+w, GX[1]-w), (GX[1]+w, XC)]
    for a, b in cols: [B.sheet(h, a, b, v0, v1) for v0, v1 in ((0, B.D[1]), (B.D[1]+.004, B.D[2]), (B.D[2]+.004, B.D[4]), (B.D[4]+.004, vb), (vb+.004, B.D[7]), (B.D[7]+.004, B.D[8]), (B.D[8]+.004, E_))]
    for x in GX:
        [B.sheet(h, x-w+.002, x+w-.002, v0, v1) for v0, v1 in ((0, B.D[1]), (B.D[1]+.004, va), (vb, B.D[7]), (B.D[7]+.004, B.D[8]), (B.D[8]+.004, E_))]; L_ = B.part(va-.05, vb+.05)
        for e in (-1, 1): B.lip(h, x+e*w, va, vb); h.bar([V((x+e*(w+.055), p.y, p.z)) for p, n in L_], lambda i: L_[i][1], .09, .016); hi and [h.rivet(V((x+e*(w+.055), p.y, p.z))+n*.016, n, .011) for p, n in [B.at(lerp(va, vb, i/16)) for i in range(17)]]
        for v in (va, vb): p = B.at(v)[0]; h.tube([V((x-w, p.y, p.z)), V((x+w, p.y, p.z))], .016, kk)
    top = V((XC, -.42, ZT))                                                                               # where the hip off the front corner meets the crown
    for q in (-1, 1):
        S = lambda p: V((q*p[0], p[1], p[2])); sn = X*q
        def pan(P, rv=True, step=.13, e=.045):
            P = [S(p) for p in P]; n = (P[1]-P[0]).cross(P[2]-P[0]); m_ = sum(P, V())/len(P); n = (n if n.dot(V((m_.x, m_.y*.6, m_.z*.55))) > 0 else -n).normalized(); h.plate(P, n, .022); hi and rv and h.rivets(inset(P, n, e), n, step, .011, closed=True); return n
        f = lambda i: (XC, *SEC[i]); lo = [(XC, 2.06, ZB), (1.98, 2.02, ZB), (2.20, 1.66, ZB), (2.24, -2.00, ZB), (1.86, -2.62, ZB), (XC, -2.66, ZB)]; mid = [(XC, 2.04, .42), (2.01, 2.00, .42), (2.24, 1.64, .42), (2.28, -2.00, .42), (1.88, -2.65, .42), (XC, -2.68, .42)]
        up = [(XC, 1.83, 1.46), (1.99, 1.80, 1.46), (2.20, 1.42, 1.60), (2.25, -1.98, ZW), (1.86, -2.60, ZW), (XC, -2.62, ZW)]; cn = (2.23, .96, 1.74)          # the eave falls from the corner post forward
        for a in range(5): pan((lo[a], lo[a+1], mid[a+1], mid[a]))
        pan((mid[0], mid[1], up[1], up[0])); pan((mid[1], mid[2], up[2]), False); pan((mid[1], up[2], up[1]), False); pan((mid[2], mid[3], up[3], cn), False); pan((mid[2], cn, up[2]), False); pan((mid[3], mid[4], up[4], up[3])); pan((mid[4], mid[5], up[5], up[4]))
        # the roof: front corner in bent strips, the long side, the after corner, the back
        j1, j2, j3 = (1.99, 1.70, 1.60), (2.10, 1.42, 1.72), cn; pan((f(2), up[1], j1, f(3)), False); pan((up[1], up[2], j1), False); pan((f(3), j1, j2, f(4)), False); pan((j1, up[2], j2), False); pan((f(4), j2, j3, f(5)), False); pan((up[2], j3, j2), False); pan((f(5), j3, f(6)), False); pan((f(6), j3, tuple(top)), False); pan((tuple(top), j3, up[3], (XC, -1.25, ZT))); pan((up[3], up[4], (XC, -1.25, ZT)), False); pan((up[4], up[5], (XC, -1.25, ZT)), False)
        fn = V((q*.42, .55, .72)).normalized(); sd = V((q*(ZT-ZW), 0, 1.27)).normalized(); sq = [V((q*.45, -.1, .9)).normalized(), V((q*.40, .15, .9)).normalized()]
        for A, B_, n in ((cn, tuple(top), sq[1]), (up[3], (XC, -1.25, ZT), sq[0]), (up[4], (XC, -1.25, ZT), V((q*.25, -.55, .8)).normalized())):                     # the hips under their straps, two rows of rivets on each
            A, B_ = S(A), S(B_); h.bar([A+n*.004, B_+n*.004], n, .13, .012); s_ = (B_-A).normalized().cross(n).normalized(); hi and [h.rivets([A+s_*e+n*.016, B_+s_*e+n*.016], n, .12, .011) for e in (-.042, .042)]
        ev = [up[0], up[1], up[2], cn, up[3], up[4], up[5]]; h.tube([S(p) for p in ev], .016, kk); h.tube([S(p)+V((q*.012, 0, 0)) for p in mid], .013, kk); h.tube([S(p) for p in lo], .014, kk); hi and h.rivets([S(p)+V((q*.002, 0, -.055)) for p in ev[2:5]], sn, .11, .011); hi and [h.rivets([S(p)+V((q*.002, 0, .05)) for p in mid[2:4]], sn, .11, .011)]
        # the seam along the side under the lights, and the roof's three seams standing side by side
        W = lambda y, z, o=.0: V((q*(lerp(2.24, 2.28, (1.64-y)/3.64)-lerp(0, .035, max(0, (z-.42)/1.36))+o), y, z)); a, b = W(1.50, 1.24, .003), W(-1.98, 1.30, .003); h.bar([a, b], sn, .07, .008); hi and [h.rivets([a+Z*e+sn*.006, b+Z*e+sn*.006], sn, .11, .010) for e in (-.02, .02)]
        if hi:
            for y in (-.50, -1.0, -1.45) if 0 else (.10, -.55, -1.10):
                t0 = S((lerp(2.23, 2.25, (.96-y)/2.94), y, lerp(1.74, ZW, (.96-y)/2.94))); yt = y; d = V((q*(XC-abs(t0.x)), 0, ZT-t0.z)); k_ = 1.0 if y <= -.42 else (.96-y)/(.96+.42); t1 = t0+d*k_; n = sd; seam(h, t0+n*.003, t1+n*.003, n, .008); [h.rivets([t0+Y*e+n*.002, t1+Y*e+n*.002], n, .11, .011) for e in (-.045, .045)]
            for y in (1.0, .10, -.90): a, b = W(y, .46, .002), W(y, 1.20, .002); [h.rivets([a+Y*e, b+Y*e], sn, .12, .010) for e in (-.04, .04)]
        for y in (1.16, -.30, -1.55): roundport(h, W(y, 1.40, .002), sn, .115)
        # the rolled hood on the after end of the side, the two hauling lugs low down
        k = 8 if hi else 4; A = [lerp(-.15, pi*.80, i/k) for i in range(k+1)]; P0 = W(-1.90, 1.38); loft(h, [[P0+V((q*(.15*math.sin(a)+.01), y, .17*math.cos(a)-.02)) for a in A]+[P0+V((-q*.01, y, -.20))] for y in (-.10, .16)]); [lug(h, W(y, .30, -.01), sn, .045, .08) for y in (1.2, -1.2)]
        # ahead: the fine louvre under its rolled hood, hand irons
        F = B.frame(q*1.36, B.v_z(1.06)); slats(h, F, .50, .66, 17 if hi else 6, hi); G = F_(F.translation+F.col[1].xyz.normalized()*.40+F.col[2].xyz.normalized()*.05, F.col[2].xyz, Z); A = [lerp(0, pi*.62, i/k) for i in range(k+1)]; loft(h, [[G @ V((x, .16*math.sin(a)-.04, .11*math.cos(a))) for a in A]+[G @ V((x, -.06, -.06))] for x in (-.29, .29)]); [grabs(h, B.frame(q*x, B.v_z(z)), 1) for x, z in ((.80, 1.30), (1.80, 1.30), (.80, .78))]
        grabs(h, B.frame(q*.78, B.D[3]+.25), 3, .22, .06, .30)
    # the lights in the front of the roof, the round one to starboard
    F = B.frame(1.20, B.D[3]+.24); roundport(h, F.translation+F.col[2].xyz*.02, F.col[2].xyz, .20, False); h.lathe([(.20, -.04), (.245, -.04), (.245, .08), (.20, .08)], F.translation+F.col[2].xyz*.02, F.col[2].xyz, sg(28)); hi and bolts(h, F.translation+F.col[2].xyz*.10, F.col[2].xyz, .222, 10, .010, .009)
    F = B.frame(-1.22, B.D[3]+.34); h.box((.66, .24, .08), F, c=.03 if hi else 0); h.box((.52, .11, .012), F @ Matrix.Translation(V((0, -.01, .077))), 'glass'); [h.box((.60, .025, .03), F @ Matrix.Translation(V((0, b, .075))), c=0) for b in (-.085, .068)]; h.box((.74, .035, .15), F @ Matrix.Translation(V((0, .135, .01))), c=.008 if hi else 0)
    [hatch(h, V((x, -.72, ZT+.01)), .52, .52) for x in (-.5, .5)]; [eye(h, V((x, y, ZT)), Z, Y, .045) for x in (-.84, .84) for y in (.18, -1.15)]
    backdoor(h, -2.67, 0, 1.0, V((0, -1, .03)).normalized()); [(lambda F: slats(h, F, .46, .36, 9 if hi else 4, hi))(F_(V((x, -2.675, 1.30)), V((0, -1, .03)), Z)) for x in (-1.15, 1.15)]; [lamp(h, V((x, -2.66, 1.60)), -Y, hi) for x in (-.55, .55)]
    for x in GX: well(h, B, T0, x, w, .810, va, vb); shutter(g, T0, x, w-.014, .800, -132, 131); g.lathe([(.16, .785), (.172, .81), (.160, .90), (.13, 1.03), (.118, 1.05), (.10, 1.05)], T0+X*x, Y, sg(28), 'canvas')
    g.lathe([(0, -.55), (.10, -.55), (.10, .55), (0, .55)], T0, X, sg(18), 'dark')
    return finish(SPEC, base, h, c, g, GX, [(.112, .60), (.112, 1.5), (.104, 1.54), (.100, 2.4), (.094, 2.44), (.072, L-.24), (.070, L-.14), (.080, L-.08), (.080, L-.02), (.074, L)], .050, (), None)
