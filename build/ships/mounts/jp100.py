"""10 cm/65 twin in its closed house, Type 98 model A, of the Akizuki class, the Oyodo and the Taiho: traced off two photographs of the Harutsuki's forward mounting in dock, from her side and from ahead: upright walls with a band at the foot, a hipped roof of riveted plates, the two slots in it, the louvred boxes either side, the round light and the long hooded one over them; the guns 66 cm apart. The outside only."""
from jphouse import *
GX = (-.33, .33); L = 4.95; T0 = V((0, .42, 1.46))
SPEC = dict(name='10 cm/65 Type 98, twin model A (Akizuki class)', category='Dual-purpose', caliber_mm=100, bore_length_m=6.73, barrel_count=2, spacing=.33, trunnion=tuple(T0), muzzle=L, recoil=.49, elev=(-10, 90), traverse=(-180, 180),
            view=2.0, centre=(0, .7, 1.4), ortho=15, side=(0, .8, 1.1), hero=(-5.4, 6.0, 2.9), hero2=(5.4, 6.0, 2.9), rear=(-4.5, -6.2, 3.6), show=12, check_elev=True, clear_r=0, gap=.006, mz=1.6)
ZB, ZW, ZT, XC = .16, 1.50, 2.48, .96
SEC = [(2.06, ZB), (2.10, .42), (2.02, ZW-.07), (1.96, ZW), (.62, ZT-.02), (.54, ZT), (-1.02, ZT), (-2.66, ZW), (-2.70, .42), (-2.66, ZB)]
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 4; B = Bent(SEC); kk = 7 if hi else 3; w = .185
    R = 1.95; base.lathe([(R-.5, 0), (R+.16, 0), (R+.16, .03), (R+.02, .045), (R+.02, .10), (R-.5, .10)], (0, 0, 0), Z, sg(88)); hi and bolts(base, (0, 0, .031), Z, R+.09, 44, .015, .013); h.lathe([(0, .11), (R-.02, .11), (R-.02, .17), (0, .17)], (0, 0, 0), Z, sg(72))
    va, vb = B.v_z(.80), B.D[5]+.34; E_ = B.D[-1]; cols = [(-XC, GX[0]-w), (GX[0]+w, GX[1]-w), (GX[1]+w, XC)]
    for a, b in cols: [B.sheet(h, a, b, v0, v1) for v0, v1 in ((0, B.D[1]), (B.D[1]+.004, B.D[3]), (B.D[3]+.004, vb), (vb+.004, B.D[6]), (B.D[6]+.004, B.D[7]), (B.D[7]+.004, E_))]
    for x in GX: [B.sheet(h, x-w+.002, x+w-.002, v0, v1) for v0, v1 in ((0, B.D[1]), (B.D[1]+.004, va), (vb, B.D[6]), (B.D[6]+.004, B.D[7]), (B.D[7]+.004, E_))]; [(B.lip(h, x+e*w, va, vb), h.bar([V((x+e*(w+.055), p.y, p.z)) for p, n in B.part(va-.05, vb+.05)], lambda i, L_=B.part(va-.05, vb+.05): L_[i][1], .09, .016)) for e in (-1, 1)]; [h.tube([V((x-w, B.at(v)[0].y, B.at(v)[0].z)), V((x+w, B.at(v)[0].y, B.at(v)[0].z))], .016, kk) for v in (va, vb)]
    pl = [(XC, 2.02), (1.68, 2.00), (2.24, 1.46), (2.28, -1.95), (1.84, -2.64), (XC, -2.66)]; top = [V((XC, .60, ZT)), V((XC, -1.02, ZT))]
    for q in (-1, 1):
        S = lambda p: V((q*p[0], p[1], p[2] if len(p) > 2 else p.z)); lo = [V((x*.985, y*.985, ZB)) for x, y in pl]; mid = [V((x, y*1.02, .42)) for x, y in pl]; up = [V((x*.992, y*(.985 if y > 0 else 1), ZW)) for x, y in pl]
        for a, b in zip(range(5), range(1, 6)):
            for A, B_ in ((lo, mid), (mid, up)): P = [S(A[a]), S(A[b]), S(B_[b]), S(B_[a])]; n = (P[1]-P[0]).cross(P[3]-P[0]); m_ = sum(P, V())/4; n = (n if n.dot(V((m_.x, m_.y, 0))) > 0 else -n).normalized(); h.plate(P, n, .022); hi and h.rivets(inset(P, n, .045), n, .13, .011, closed=True)
        for idx, t_ in (((0, 1), (0,)), ((1, 2), (0,)), ((2, 3), (1, 0)), ((3, 4), (1,)), ((4, 5), (1,))): P = [S(up[i]) for i in idx]+[S(top[i]) for i in t_]; n = (P[1]-P[0]).cross(P[2]-P[0]); n = (n if n.z > 0 else -n).normalized(); h.plate(P, n, .022); hi and len(P) > 3 and h.rivets(inset(P, n, .045), n, .13, .011, closed=True); hi and len(P) == 3 and [h.rivets([a.lerp(sum(P, V())/3, .12), b.lerp(sum(P, V())/3, .12)], n, .13, .011) for a, b in zip(P, P[1:]+P[:1])]
        for a, t_ in ((1, 0), (2, 0), (3, 1), (4, 1)): h.bar([S(up[a])+Z*.004, S(top[t_])+Z*.004], lambda i: V((q*.45, .1 if t_ == 0 else -.1, .9)).normalized(), .10, .012)
        h.tube([S(p) for p in up], .016, kk); h.tube([S(p)+V((q*.012, 0, 0)) for p in mid], .013, kk); h.tube([S(p) for p in lo], .014, kk)
        sn = X*q; W = lambda y, z, o=.0: V((q*(lerp(pl[2][0], pl[3][0], (1.46-y)/3.41)*lerp(1, .992, max(0, (z-.42)/1.08))+o), y, z))
        if hi:
            for y in (.62, -.20, -1.06): a, b = W(y, .46, .001), W(y, ZW-.04, .001); seam(h, a, b, sn, .008); [h.rivets([a+Y*e, b+Y*e], sn, .12, .011) for e in (-.05, .05)]; a, b = S((2.26, y, ZW)), None; t = lerp(0, 1, .0); ys = lerp(.60, -1.02, (1.46-y)/3.41); b = S(V((XC, ys, ZT))); ns = V((q*(ZT-ZW), 0, 1.3)).normalized(); seam(h, a+ns*.001, b+ns*.001, ns, .008); d = (b-a).normalized(); e_ = ns.cross(d); [h.rivets([a+e_*e+d*.08, b+e_*e-d*.08], ns, .12, .011) for e in (-.05, .05)]
        for y in (1.02, -.30, -1.55): roundport(h, W(y, 1.22), sn, .115)
        ladder(h, W(.32, .30), W(.32, 1.42), sn, w=.34, step=.26, mat='rail'); lug(h, W(-.75, .30), sn, .045, .08); lug(h, W(1.2, .30), sn, .045, .08)
        # ahead: the louvred box with its rolled top, hand irons, the light over it
        F = B.frame(q*1.32, B.v_z(1.02)); louvres(h, F.translation, F.col[2].xyz, .52, .62); G = F_(F.translation+V((0, .05, .38)), Y, Z); k = 8 if hi else 4; A = [lerp(0, pi*.62, i/k) for i in range(k+1)]; loft(h, [[G @ V((x, .16*math.sin(a)-.04, .11*math.cos(a))) for a in A]+[G @ V((x, -.06, -.06))] for x in (-.29, .29)]); [grabs(h, B.frame(q*x, B.v_z(z)), 1) for x, z in ((.80, 1.18), (1.66, 1.30))]
        F = B.frame(q*.78, B.D[3]+.55); grabs(h, F, 3, .22, .06, .30)
    F = B.frame(-1.22, B.D[3]+.30); roundport(h, F.translation, F.col[2].xyz, .19, False); h.lathe([(.19, .0), (.23, .0), (.23, .07), (.19, .07)], F.translation, F.col[2].xyz, sg(28))
    F = B.frame(1.18, B.D[3]+.36); h.box((.56, .17, .05), F, c=.02 if hi else 0); h.box((.46, .09, .012), F @ Matrix.Translation(V((0, 0, .046))), 'glass'); h.box((.64, .03, .16), F @ Matrix.Translation(V((0, .12, 0))), c=.006 if hi else 0)
    F = B.frame(0, B.D[3]+.62); boxhood(h, V((0, .30, ZT+.02)), Z, .24, .34, .18); [hatch(h, V((x, -.55, ZT+.01)), .52, .52) for x in (-.5, .5)]; [cowl(h, V((x, -.05, ZT)), .10, .15) for x in (-.80, .80)]; [eye(h, V((x, y, ZT)), Z, Y, .045) for x in (-.86, .86) for y in (.35, -.9)]
    backdoor(h, -2.69, 0, .93, V((0, -1, .02)).normalized()); [louvres(h, V((x, -2.69, 1.16)), V((0, -1, .02)).normalized(), .50, .34) for x in (-1.15, 1.15)]; [lamp(h, V((x, -2.69, 1.38)), -Y, hi) for x in (-.55, .55)]
    for x in GX: well(h, B, T0, x, w, .885, va, vb); shutter(g, T0, x, w-.014, .875, -132, 131); g.lathe([(.16, .86), (.172, .88), (.160, .93), (.13, 1.03), (.118, 1.05), (.10, 1.05)], T0+X*x, Y, sg(28), 'canvas')
    g.lathe([(0, -.55), (.10, -.55), (.10, .55), (0, .55)], T0, X, sg(18), 'dark')
    return finish(SPEC, base, h, c, g, GX, [(.112, .60), (.112, 1.5), (.104, 1.54), (.100, 2.4), (.094, 2.44), (.072, L-.24), (.070, L-.14), (.080, L-.08), (.080, L-.02), (.074, L)], .050, (), None)
