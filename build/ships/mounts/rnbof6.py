"""40 mm Bofors, six-barrelled, Mark VI, of the Vanguard and the last British carriers: off the Elswick photograph of one from ahead in the shop at Scotswood, and one of the Albion's firing, from above.
Two banks of three guns, the middle ones set close and back; a folded-plate cab either side, the port one (the aimer's) glazed above; racks of six clips sloping in to each bank. The outside only."""
from rnbof import *
T0 = V((0, -.10, 1.90)); EL = (-10, 90)
GUNS = [(q*a, y, z) for a, y, z in ((.60, .10, .40), (.155, -.34, .05), (.56, .10, -.34)) for q in (-1, 1)]
SPEC = dict(name='40 mm Bofors, six-barrelled, Mark VI', category='Medium AA', caliber_mm=40, bore_length_m=2.25, barrel_count=6, spacing=1.2, trunnion=tuple(T0), muzzle=L+.10, recoil=.20, elev=EL, traverse=(-180, 180),
            view=1.5, centre=(0, .1, 1.5), ortho=9.6, side=(0, .6, .1), hero=(-6.2, 7.4, 3.9), hero2=(6.3, 7.2, 3.8), rear=(-5.0, -6.6, 4.7), show=24, check_elev=True, clear_r=.10, gap=.004, mz=1.0)
M = lambda x, y, z: T0+V((x, y, z))
def rack(h, q, y0, hi):
    """Six clips in their slots, the whole sloping in and down to the guns."""
    F0 = F_(V((q*1.22, y0, 1.98)), V((q*-.50, 0, .87)), Y); P = lambda a, b, c_: F0 @ V((a, b, c_)); zz = F0.to_3x3() @ Z; xx = F0.to_3x3() @ X
    c = .008 if hi else 0; A = F0 @ Matrix.Translation(V((0, 0, -.06))); h.box((.66, .52, .03), A, c=c); [h.box((.03, .52, .20), A @ Matrix.Translation(V((e*.33, 0, 0))), c=c) for e in (-1, 1)]; [h.box((.66, .024, .16), A @ Matrix.Translation(V((0, b, 0))), c=c) for b in (-.25, .25)]
    for i in range(6 if hi else 3): a = -.27+.108*i*(1 if hi else 2); clip(h, P(a, -.20, .02), (F0.to_3x3() @ Y), hi, zz, 2); hi and h.box((.012, .50, .14), A @ Matrix.Translation(V((a+.054, 0, 0))))
    [h.tube([P(e*.33, b, .16), P(e*.33, -b, .16)], .012, 5 if hi else 3, 'rail') for e, b in ((1, .25), (-1, .25))]; hi and [h.lathe([(0, 0), (.018, 0), (.018, .03), (0, .03)], P(e*.345, b, .05), xx*e, 8, 'dark') for e in (-1, 1) for b in (-.2, .2)]
    h.tube([P(0, 0, -.06), V((q*1.02, y0, 1.30)), V((q*1.02, y0, .62))], .045, 9 if hi else 4); h.lathe([(0, 0), (.11, 0), (.11, .02), (.05, .04), (0, .04)], V((q*1.02, y0, .62)), Z, 18 if hi else 8)
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg; n = 72 if hi else 26; kk = 7 if hi else 3; c = .012 if hi else 0
    base.lathe([(1.20, 0), (1.72, 0), (1.72, .035), (1.62, .05), (1.60, .24), (1.20, .24)], (0, 0, 0), Z, n); hi and bolts(base, (0, 0, .037), Z, 1.675, 48, .016, .015)
    h.lathe([(0, .25), (1.66, .25), (1.68, .27), (1.68, .36), (1.58, .38), (0, .38)], (0, 0, 0), Z, n)
    # the platform and the skirts beneath the cabs: cut square ahead, round behind
    zf = .62; A = [lerp(.02*pi, .98*pi, i/(16 if hi else 8)) for i in range(17 if hi else 9)]; arc = [(2.24*math.cos(a), -.35-1.75*math.sin(a)) for a in A]; out = [V((x, y, zf)) for x, y in [(-2.18, .90), (-1.55, 1.62), (1.55, 1.62), (2.18, .90)]+arc]; k = len(out); well = [V((x, y, zf)) for x, y in ((-.86, .90), (.86, .90), (.86, -1.00), (-.86, -1.00))]
    h.plate(out, Z, .02, 'tread', holes=[well]); lo = [V((p.x*.72, p.y*.80, .36)) for p in out]; cc = V((0, 0, .5)); up = [p-Z*.12 for p in out]
    for i in range(k): j = (i+1) % k; n_ = ((out[i]+out[j])/2-Z*zf).normalized(); h.plate([up[i], up[j], out[j], out[i]], n_, .014); h.plate([lo[i], lo[j], up[j], up[i]], (n_-Z*.9).normalized(), .012)
    hi and [h.rivets([out[i]-Z*.06, out[(i+1) % k]-Z*.06], ((out[i]+out[(i+1) % k])/2-Z*zf).normalized(), .12, .008) for i in range(4)]; case(h, (-1.10, 1.58, .40), (1.10, 1.70, .62), c=.02, bolted=Y); h.lathe([(0, 0), (.05, 0), (.05, .10), (0, .10)], V((0, 1.66, .41)), -Z, sg(14))
    # the cabs
    for q in (-1, 1):
        x = lambda v: q*v; zt = 2.02 if q > 0 else 1.96; lo_ = [(x(.94), 1.50), (x(1.52), 1.50), (x(2.10), .86), (x(2.10), -.28)]; m0 = [(a, b, zf) for a, b in lo_]; m1 = [(a, b, 1.72) for a, b in lo_]; t = [(x(.94), 1.24, zt+.12), (x(1.44), 1.24, zt+.12), (x(1.94), .74, zt+.12), (x(1.94), -.28, zt+.12)]; cc = V((x(1.5), .5, 1.2))
        F = [[a[i], a[i+1], b[i+1], b[i]] for a, b in ((m0, m1), (m1, t)) for i in range(3)]+[[t[0], t[1], t[2], t[3], (x(.94), -.28, zt+.12)], [m0[0], m1[0], t[0], (x(.94), -.28, zt+.12), (x(.94), -.28, 1.35), (x(.94), .40, 1.10), (x(.94), .40, zf)]]
        if q < 0: F = F[:6]+F[7:]                                                  # the aimer's has a glazed hood in its roof's place
        skin(h, F, .014, c=cc)
        for P in ((m1[0], m1[1], m1[2], m1[3]), (m0[1], m1[1], t[1]), (m0[2], m1[2], t[2]), (t[0], t[1], t[2], t[3])): P = [V(p) for p in P]; nn = lambda i, P=P: (P[i]-cc).normalized(); h.bar(P, nn, .05, .014); hi and [h.rivets([p*.97+r*.03+nn(0)*.016, p*.03+r*.97+nn(0)*.016], nn(0), .14, .009) for p, r in zip(P, P[1:])]
        for a, b in ((-.24, .02), (.30, .58)): w = V((q*.66, .75, 0)).normalized(); u = V((q*.75, -.66, 0)).normalized(); o = V((x(1.81), 1.18, .98))+u*((a+b)/2); h.box((b-a, .34, .02), F_(o+w*.008, w, Z), c=c); hi and h.box((b-a-.08, .24, .008), F_(o+w*.026, w, Z), 'dark')
        [h.box((.34, .30, .02), F_(V((x(1.24), 1.508, .95)), Y, Z), c=c)]; hi and h.box((.26, .22, .008), F_(V((x(1.24), 1.528, .95)), Y, Z), 'dark')
        s = V((x(1.50), .02, 1.12)); pad(h, s, post=.48, a=.19, rest=.32); h.tube([V((x(1.50), .70, zf)), V((x(1.50), .52, 1.10)), V((x(1.50), .42, 1.30))], .02, kk, 'rail'); case(h, (min(x(1.25), x(1.75)), .80, zf), (max(x(1.25), x(1.75)), 1.15, 1.42), c=.03); hi and [h.lathe([(0, 0), (.07, 0), (.07, .012), (0, .014)], V((x(1.50+e*.13), .80, 1.28)), -Y, 18, 'dark') for e in (-1, 1)]
        if q < 0:
            b_ = [(-.98, 1.20), (-1.46, 1.20), (-1.90, .74), (-1.90, -.10), (-.98, -.10)]; z0, z1 = zt+.12, zt+.62; T_ = [(-1.00, .98), (-1.40, .98), (-1.74, .62), (-1.74, -.10), (-1.00, -.10)]; B0 = [V((a, b, z0)) for a, b in b_]; B1 = [V((a, b, z1)) for a, b in T_]; c0 = V((-1.4, .4, z0+.2))
            skin(h, [[B0[i], B0[i+1], B1[i+1], B1[i]] for i in range(3)]+[[B0[4], B0[0], B1[0], B1[4]]], .008, 'glass', c=c0); skin(h, [B1], .010, 'glass', c=c0)
            for i in range(5): h.bar([B0[i], B1[i]], (B0[i]-c0).normalized(), .045, .020); i < 4 and h.bar([B0[i], B0[i+1]], ((B0[i]+B0[i+1])/2-c0).normalized(), .05, .020)
            h.bar(B1+[B1[0]], Z, .05, .020); hi and [h.rivets([a*.96+b*.04+Z*.02, a*.04+b*.96+Z*.02], Z, .10, .007) for a, b in zip(B1, B1[1:]+B1[:1])]
            o = V((-1.42, .44, z0+.16)); h.box((.24, .18, .16), Matrix.Translation(o), 'dark', c=.01 if hi else 0); h.tube([o+V((0, -.10, .08)), o+V((0, -.26, .08))], .03, sg(12), 'dark')
        [rack(h, q, y0, hi) for y0 in (-.66,)]; rack_ = V((q*1.22, -1.24, 0)); rack(h, q, -1.24, hi)
    # the two carriages between the cabs, gear between their feet
    for q in (-1, 1):
        xb = q*.875; C = [(1.05, .38), (1.00, .90), (.44, 1.72), (.16, 2.06), (-.30, 2.06), (-.52, 1.80), (-.66, .90), (-.80, .38)]; h.plate([V((xb+q*.02, a, b)) for a, b in C], X*q, .04, holes=[[V((xb+q*.02, .22+r*math.cos(t), z+r*math.sin(t))) for t in [2*pi*i/18 for i in range(18)]] for z, r in ((.86, .17), (1.34, .12))] if hi else ()); h.bar([V((xb+q*.035, a, b)) for a, b in C], lambda i: (0, C[i][0]-.12, C[i][1]-1.2), .07, .012); h.lathe([(0, 0), (.15, 0), (.15, .03), (.10, .05), (.10, .08), (0, .08)], V((xb+q*.035, T0.y, T0.z)), X*q, sg(28)); hi and bolts(h, V((xb+q*.065, T0.y, T0.z)), X*q, .125, 10, .011, .010)
    case(h, (-.40, 1.02, .62), (.40, 1.50, 1.08), c=.03, bolted=Y); case(h, (.0, 1.06, 1.08), (.34, 1.40, 1.28), c=.03, bolted=Z); h.lathe([(0, 0), (.16, 0), (.16, .05), (.13, .06), (.13, .28), (0, .30)], V((-.20, 1.24, 1.08)), Z, sg(24)); hi and [h.tube([V((a, 1.48, .70)), V((a, 1.60, .66)), V((a+.05, 1.62, .62))], .016, 6, 'dark') for a in (-.30, -.20, .18, .28)]
    # the crew's rails round behind
    R = [V((x_, y, zf)) for x_, y in arc[2 if hi else 1:-2 if hi else -1]]; rails(h, R[::3] if hi else R[::2], 1.05, True, .020)
    # what lifts: two side plates, the cross pieces, the toothed arcs, six guns
    for q in (-1, 1):
        P = [(.42, .58), (.42, -.50), (-.05, -.62), (-.46, -.52), (-.46, .56), (.0, .66)]; g.plate([M(q*.775, a, b) for a, b in P], X*q, .03); g.bar([M(q*.765, a, b) for a, b in P]+[M(q*.765, *P[0])], lambda i: (0, P[i % 6][0], P[i % 6][1]), .06, .012); g.lathe([(0, 0), (.11, 0), (.11, .07), (0, .07)], M(q*.78, 0, 0), X*q, sg(22))
        m = 20 if hi else 8; A = [lerp(math.radians(-175), math.radians(-60), i/m) for i in range(m+1)]; g.plate([M(q*.34, .74*math.cos(a), .74*math.sin(a)) for a in A]+[M(q*.34, .62*math.cos(a), .62*math.sin(a)) for a in A[::-1]], X*q, .06, 'dark'); [g.bar([M(q*.34, .30*math.cos(a), .30*math.sin(a)), M(q*.34, .64*math.cos(a), .64*math.sin(a))], X*q, .07, .05) for a in (A[2], A[-2])]
    for y, z in ((.34, .17), (-.36, .17), (.34, -.58), (-.36, -.58), (-.30, -.14), (.34, -.14)): g.box((1.55, .10, .05), Matrix.Translation(M(0, y, z)), c=c)
    bars = [gun(g, M(*p), f'Barrel_Recoil_0{i+1}', sg, hi, block=True) for i, p in enumerate(GUNS)]; hi and [line(g, [M(q*.155+q*e, .58, .16), M(q*.155+q*e*1.6, .80, .26), M(q*.155+q*e, .98, .20), M(q*(.155+.03), 1.04, .11)], .010) for q in (-1, 1) for e in (.03, .07)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[M(x, y+L, z) for x, y, z in GUNS], soot=(L-.2, L+.1))
