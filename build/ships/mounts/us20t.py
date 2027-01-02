"""Twin 20 mm Oerlikon, Mark 24: off the labelled photograph in the Bureau of Ordnance's pamphlet. A three-legged stand on its lugged ring, the two guns rolled apart so their drums clear, the shield in two halves, the gyro sight, the shoulder rests, the cartridge bag. The outside only."""
from usopen import *
import rno2
T0 = V((0, -.38, 1.46)); L = 1.66; GX = (-.0825, .0825)
SPEC = dict(name='Twin 20 mm Oerlikon, Mark 24', category='Light AA', caliber_mm=20, bore_length_m=1.4, barrel_count=2, spacing=.165, trunnion=tuple(T0), muzzle=L, recoil=0, elev=(-15, 85), traverse=(-180, 180),
            view=.98, centre=(0, .10, 1.15), ortho=5, side=(0, .3, 1.1), hero=(-2.7, 3.6, 2.3), hero2=(2.7, 3.6, 2.3), rear=(-2.4, -3.0, 2.4), show=20, check_elev=True, clear_r=0, gap=.005, mz=.5)
def join_(g, t, W):
    "another part's faces, turned and set by W, into g"
    for j, m in enumerate(t.mats):
        F = [f for f, i in zip(t.f, t.m) if i == j]; U_ = sorted({i for f in F for i in f}); k = {v: n for n, v in enumerate(U_)}; g.add([W @ V(t.v[i]) for i in U_], [tuple(k[i] for i in f) for f in F], m)
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 4; kk = 7 if hi else 3; cb = .010 if hi else 0; M = lambda x, y, z: T0+V((x, y, z))
    base.lathe([(.30, 0), (.42, 0), (.42, .035), (.41, .045), (.31, .045), (.30, .035)], (0, 0, 0), Z, sg(56))
    for i in range(8): a = 2*pi*(i+.5)/8; u = V((math.cos(a), math.sin(a), 0)); w = V((-u.y, u.x, 0)); base.plate([u*.40+w*.075+Z*.032, u*.54+w*.045+Z*.032, u*.54-w*.045+Z*.032, u*.40-w*.075+Z*.032], Z, .030)
    for i in range(6): a = 2*pi*(i+.25)/6; u = V((math.cos(a), math.sin(a), 0)); hexb(base, u*.36+Z*.044, Z, .022, .035, False)
    for i in range(3):
        a = pi/2+2*pi*i/3; u = V((math.cos(a), math.sin(a), 0)); w = V((-u.y, u.x, 0)); sec = lambda r, z, W, D: [u*(r+e*D)+w*f*W+Z*z for e, f in ((1, -.7), (1, .7), (.7, 1), (-.7, 1), (-1, .7), (-1, -.7), (-.7, -1), (.7, -1))]; loft(base, [sec(.365, .03, .070, .050), sec(.30, .22, .055, .045), sec(.155, .78, .050, .040), sec(.115, .90, .050, .040)]); base.box((.17, .15, .03), F_(u*.365+Z*.044, Z, w), c=cb)
    pg = [V((.24*math.cos(pi/2+2*pi*i/3), .24*math.sin(pi/2+2*pi*i/3), .34)) for i in range(3)]; [base.bar([pg[i], pg[(i+1) % 3]], Z, .05, .02) for i in range(3)]; base.lathe([(0, .74), (.10, .74), (.125, .76), (.145, .80), (.145, .90), (.12, .915), (0, .915)], (0, 0, 0), Z, sg(32))
    # the carriage: its round head, a fork reaching aft to the trunnions, the great spring cover to port
    h.lathe([(0, .92), (.15, .92), (.155, .928), (.155, .975), (.13, .985), (0, .985)], (0, 0, 0), Z, sg(36)); hi and bolts(h, (0, 0, .986), Z, .14, 8, .009, .008); h.box((.62, .14, .05), Matrix.Translation(V((0, .06, .975))), c=cb)
    for q in (-1, 1):
        x = q*.300; h.plate([V((x, a, b)) for a, b in ((.13, .97), (.13, 1.06), (-.35, 1.512), (-.41, 1.512), (-.432, 1.46), (-.42, 1.42), (-.36, 1.36), (-.24, 1.28), (-.01, .97))], X*q, .024); h.bar([V((x+q*.006, a, b)) for a, b in ((.13, .97), (.13, 1.06), (-.35, 1.512))], lambda i: ((0, 1, 0), (0, 1, .4), (0, .6, 1))[i], .05, .012)
        h.lathe([(0, 0), (.05, 0), (.05, .046), (.125, .046), (.13, .054), (.13, .094), (.118, .108), (.04, .110), (.03, .13), (0, .13)] if q < 0 else [(0, 0), (.07, 0), (.07, .03), (.05, .045), (0, .045)], V((x+q*.012, T0.y, T0.z)), X*q, sg(32)); hi and q < 0 and bolts(h, V((x-.121, T0.y, T0.z)), -X, .10, 8, .007, .006)
        # the shield's half on its two arms, leaned back a little
        up = V((0, -.17, 1)).normalized(); o = V((0, .40, .74)); f = lambda a, s: o+X*q*a+up*s; n = V((0, 1, .17)).normalized(); pl = [f(.19, 0), f(.60, 0), f(.60, 1.02), f(.19, 1.02)]; h.plate(pl if q > 0 else pl[::-1], n, .013); h.bar([f(.24, .18)-n*.014, f(.55, .30)-n*.014], n, .04, .012); [h.bar([f(.26, s)-n*.016, V((q*.312, .10, zz))], X, .05, .014) for s, zz in ((.20, 1.00), (.42, 1.06))]; h.bar([f(.25, .62)-n*.014, f(.55, .30)-n*.014], n, .035, .012); hi and [hexb(h, f(a, s)+n*.001, n, .012, .010, False) for a, s in ((.26, .20), (.52, .29), (.26, .42), (.26, .60))]
    # the sight's power unit hung ahead to port, its hoses
    h.box((.22, .17, .22), Matrix.Translation(V((-.41, .22, .80))), c=.02 if hi else 0); h.lathe([(0, 0), (.07, 0), (.07, .05), (.05, .06), (0, .06)], V((-.52, .22, .92)), -X, sg(20)); h.bar([V((-.30, .08, 1.0)), V((-.40, .20, 1.01))], Z, .06, .016); [line(h, [(-.42+.03*i, .15, 1.01), (-.45+.03*i, .02, 1.10), (-.40+.02*i, -.12, 1.28), (-.37+.008*i, -.20, 1.28+.03*i)], .010) for i in range(3)]; h.tube([V((-.33, .10, 1.03)), V((-.35, .02, 1.14)), V((-.37, -.14, 1.29))], .020, sg(10)); h.box((.06, .12, .06), Matrix.Translation(V((-.33, .09, .985))), c=cb)
    # what lifts
    for q in (-1, 1):
        t = Part('t', T0); t.dome = 4; rno2.oer(t, V((0, 0, 0)), sg, hi, q); Rm = Matrix.Translation(M(q*.0825, 0, 0)) @ Matrix.Rotation(q*math.radians(21), 4, 'Y'); join_(g, t, Rm)
        g.plate([M(q*.185, a, b) for a, b in ((.40, -.10), (.40, -.02), (.08, .07), (-.10, .07), (-.55, .0), (-.55, -.10), (-.0, -.16))], X*q, .020); g.lathe([(0, 0), (.045, 0), (.045, .070), (0, .070)], M(q*.195, 0, 0), X*q, sg(18))
    for y, z in ((.38, -.085), (.10, -.125), (-.30, -.11), (-.53, -.085)): g.box((.352, .06, .030), F_(M(0, y, z), Z, Y), c=cb)
    k = 14 if hi else 7; B = [[M(.15*s*math.cos(a)*(1+.04*math.cos(5*a)), -.20+.19*s*math.sin(a)*(1+.05*math.sin(4*a)), z) for a in [2*pi*i/k for i in range(k)]] for s, z in ((1.0, -.125), (1.03, -.22), (.96, -.32), (.80, -.40), (.55, -.425))]; loft(g, B[::-1], 'canvas')
    ba = M(0, -.66, -.03); g.tube([ba-X*.27, ba+X*.27], .017, sg(10), 'rail'); [g.bar([M(q*.165, -.50, -.05), M(q*.165, -.66, -.03)], X, .05, .018) for q in (-1, 1)]
    for q in (-1, 1):
        g.tube([ba+X*q*.20, ba+V((q*.20, -.10, .02)), ba+V((q*.20, -.20, .10))], .014, kk, 'rail'); cc = ba+V((q*.20, -.30, .06)); T_ = [lerp(-.95, 2.0, i/(14 if hi else 6)) for i in range(15 if hi else 7)]; A = [cc+V((0, .125*math.cos(t), .125*math.sin(t))) for t in T_]; g.bar(A, lambda i, A=A, cc=cc: A[i]-cc, .075, .010, 'gun'); g.bar([cc+(p-cc)*.89 for p in A], lambda i, A=A, cc=cc: A[i]-cc, .080, .016, 'dark'); g.tube([ba+X*q*.10, ba+V((q*.10, -.06, -.06)), ba+V((q*.10, -.12, -.12))], .013, kk, 'rail'); g.lathe([(0, 0), (.018, 0), (.018, .10), (0, .102)], ba+V((q*.10, -.12, -.12)), V((0, -.5, -1)).normalized(), sg(10), 'dark')
    S_ = [V((.16*math.cos(t), -.04, .17*math.sin(t))) for t in [lerp(pi, 2*pi, i/(12 if hi else 6)) for i in range(13 if hi else 7)]]; g.bar([ba+p for p in S_], lambda i: -S_[i], .045, .006, 'canvas')
    p = M(0, -.60, .235); [g.bar([M(q*.11, -.56, -.02), M(q*.11, -.60, .24)], Y, .035, .014) for q in (-1, 1)]; Q = [(-.20, 0), (.16, 0), (.16, .07), (-.02, .10), (-.08, .19), (-.20, .19)]; loft(g, [[p+V((x, a, b)) for a, b in Q] for x in (-.14, .14)]); g.lathe([(0, 0), (.035, 0), (.035, .02), (.015, .025), (.015, .05), (.028, .055), (.028, .07), (0, .07)], p+V((-.14, .04, .05)), -X, sg(16), 'dark'); g.plate([p+V((x, -.201, z)) for x, z in ((-.10, .09), (.10, .09), (.10, .17), (-.10, .17))], -Y, .006, 'glass'); hi and [line(g, [p+V((-.06+.06*i, .15, .03)), p+V((-.08+.04*i, .21, -.06)), p+V((-.16, .22+.02*i, -.20))], .009) for i in range(3)]
    return dict(parts=[base, h, g], spec=SPEC, trunnion=T0, muzzles=[M(x, L, 0) for x in GX], tips=[(f'Muzzle_Tip_0{i+1}', M(x, L, 0), 'Elev_Group') for i, x in enumerate(GX)], soot=(L-.14, L))
