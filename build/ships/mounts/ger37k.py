"""The parts of the 3.7 cm Flak M42 and its mountings, the single LM 42 and the twin DLM 42: traced off scale drawings of each from the side and from above (Wikimedia Commons, by NZSnowman) and photographs of the U-995's single and the U-190's twin; the scale from the gun's published 69 calibres. The outside only, every casing a plain solid."""
from smallguns import *
from sovturret import *
YT, ZT = -.224, 1.327; L = 2.39
def gun37(g, T0, x, name, sg, hi):
    """One gun: its long box, the clip guides standing over it, the barrel and its flash hider."""
    o = T0+X*x; kk = 6 if hi else 3; B = lambda x0, x1, y0, y1, z0, z1, m='paint', c=.008: g.box((x1-x0, y1-y0, z1-z0), Matrix.Translation(o+V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=c if hi else 0)
    B(-.115, .115, -1.09, -.17, -.155, .13); B(-.125, .125, -1.10, -1.07, -.158, .14); loft(g, [[o+V((x*a, y, z0 if z < 0 else z1)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, a, z0, z1 in ((-.172, .115, -.155, .13), (.0, .112, -.145, .13), (.17, .094, -.105, .115), (.34, .066, -.062, .062))]); g.lathe([(.03, .33), (.057, .33), (.057, .505), (.03, .505)], o, Y, sg(24)); g.lathe([(.04, .50), (.072, .50), (.072, .76), (.060, .78), (.04, .78)], o, Y, sg(24)); B(-.075, .075, -.95, -.20, .13, .155)
    for y in (-.28, -.45, -.62, -.96): B(-.122, .122, y-.012, y+.012, -.16, .136, c=0)
    # the clip's guides over the loading tray: both lean forward as they rise, the rear one taller with a stay behind it
    B(-.085, .085, -.72, -.47, .15, .205, c=.012); fy = lambda y0, t, z: y0+t*(z-.15)
    for q in (-1, 1):
        for y, t, z1, d in ((-.50, .31, .46, .085), (-.775, .34, .57, .045)): g.plate([o+V((q*.066, fy(y, t, z), z)) for z in (.16, z1)]+[o+V((q*.066, fy(y, t, z)-d, z)) for z in (z1-.03, .16)], X*q, .010)
        g.plate([o+V((q*.055, a, b)) for a, b in ((-.825, .15), (-.93, .15), (-.72, .42))], X*q, .010); hi and [g.box((.016, .012, .030), F_(o+V((q*.072, fy(-.50, .31, z)-.006, z)), X*q, Z), 'dark', c=0) for z in (.20, .245, .29, .335, .38, .425)]
        hi and [hexb(g, o+V((q*.115, y, z)), X*q, .009, .006, False) for y in (-1.0, -.8, -.55, -.35) for z in (-.12, .09)]
    g.plate([o+V((x, fy(-.80, .34, z), z)) for x, z in ((-.05, .16), (.05, .16), (.05, .55), (.02, .60), (-.02, .60), (-.05, .55))], Y, .010); B(-.05, .05, -.685, -.655, .50, .535) if 0 else None
    for i in range(5 if hi else 2): z = .235+.062*i; g.lathe([(0, 0), (.020, 0), (.021, .22), (.0185, .26), (.0185, .30), (.010, .36), (0, .365)], o+V((0, fy(-.785, .34, z), z)), Y, 10 if hi else 6, 'brass')
    # the levers along the port flank, the small one on top, the bolt's slot beside the tray
    L_ = lambda a, b, w_, x_: g.bar([o+V((x_, *a)), o+V((x_, *b))], X, w_, .010); e = -1 if x <= 0 else 1; L_((-.31, .095), (-.67, -.145), .036, e*.130); L_((-.985, .165), (-.68, -.055), .024, e*.130); [g.lathe([(0, 0), (.020, 0), (.020, .012), (.011, .020), (0, .020)], o+V((e*.115, a, b)), X*e, sg(12), 'dark') for a, b in ((-.31, .095), (-.68, -.055), (-.55, -.065))]
    g.tube([o+V((.02, -.12, .135)), o+V((.02, -.06, .165)), o+V((.02, .01, .265))], .009, kk); g.lathe([(0, 0), (.022, 0), (.022, .02), (0, .024)], o+V((.02, -.13, .13)), Z, sg(12)); g.plate([o+V((0, a, b)) for a, b in ((-.36, .15), (-.40, .15), (-.365, .26))], X, .012); B(-.045, .045, -1.02, -.90, .128, .134, 'bore', 0)
    b = Part(name, o); b.lathe([(.02, .76), (.052, .76), (.052, .84), (.046, .86), (.036, 1.95), (.043, 1.96), (.043, 1.99), (.036, 2.0), (.036, 2.02), (.044, 2.03), (.044, 2.15), (.050, 2.16), (.078, L-.02), (.080, L), (.070, L), (.040, 2.18), (.0185, 2.16), (.0185, 2.05), (0, 2.05)], o, Y, sg(24), 'gun')
    if hi: [b.box((.016, .09, .006), F_(o+V((.0435*math.cos(a), 2.09, .0435*math.sin(a))), V((math.cos(a), 0, math.sin(a))), Z.cross(V((math.cos(a), 0, math.sin(a)))) if abs(math.sin(a)) < .9 else X), 'bore', c=0) for a in (.0, pi/2, pi, 1.5*pi)]; [b.lathe([(0, 0), (.006, 0), (.006, .002), (0, .002)], o+V((lerp(.052, .072, i/4)*math.cos(a), 2.19+.045*i, lerp(.052, .072, i/4)*math.sin(a))), V((math.cos(a), -.15, math.sin(a))), 6, 'bore') for i in range(4) for a in (.2, pi/2, pi-.2, pi+.2, 1.5*pi, -.2)]
    return b
def mount(SPEC, GX, W, twin):
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; w = .172 if not twin else .172+GX[1]
    base.lathe([(0, 0), (.45, 0), (.45, .022), (.43, .028), (.43, .045), (.415, .05), (.415, .125), (.40, .135), (0, .135)], (0, 0, 0), Z, sg(56)); hi and bolts(base, (0, 0, .135), Z, .36, 16, .013, .012)
    R = lambda y, r, z: [V((r*math.cos(a), y+r*math.sin(a)*(1.0), z)) for a in [2*pi*i/sg(32) for i in range(sg(32))]]; r0 = .17 if not twin else .205; yb = r0-.04; loft(h, [R(yb, r0, .137), R(yb, r0*.985, .30), R(yb+.025, r0*.76, .93), R(yb+.025, r0*.76, .99)]); h.lathe([(0, .96), (r0*.84, .96), (r0*.84, 1.02), (0, 1.02)], (0, yb+.025, 0), Z, sg(32))
    # the saddle: a bed, two cheeks back to the trunnions, the toothed arc below the gun lifts with it
    h.box((2*w+.12, .36, .065), Matrix.Translation(V((0, .15, 1.0))), c=.015 if hi else 0); h.box((2*r0+.03, .29, .155), Matrix.Translation(V((0, .128, .80))), c=.025 if hi else 0)
    for q in (-1, 1):
        if twin: C = [(.44, 1.0), (.40, 1.12), (.06, 1.44), (-.16, 1.44), (YT-.10, ZT+.09), (YT-.10, ZT-.09), (-.10, 1.0)]; xc = w
        else: C = [(.328, 1.03), (.320, 1.146), (.480, 1.155), (.430, 1.33), (.24, 1.49), (.207, 1.60), (.14, 1.697), (.085, 1.752), (.040, 1.776), (-.005, 1.779), (-.035, 1.765), (-.047, 1.735), (-.047, 1.03)]; xc = .146
        h.plate([V((q*xc, y, z)) for y, z in C], X*q, .030 if twin else .014); hi and twin and h.tube([V((q*(w-.015), y, z)) for y, z in C], .012, 5, closed=True); hi and [hexb(h, V((q*(xc+(.015 if twin else .007)), a, 1.075)), X*q, .012, .010) for a in (.02, .28)]
        # the arm that holds the trunnion from outside, its boss
        xa = w+(.022 if twin else .056); G_ = [(.130, 1.490), (.075, 1.480), (-.075, 1.475), (-.17, 1.435), (-.232, 1.385), (-.275, 1.35), (-.283, 1.31), (-.255, 1.272), (-.205, 1.262), (-.165, 1.29), (-.155, 1.33), (-.10, 1.372), (.0, 1.400), (.060, 1.425), (.130, 1.430)]; h.plate([V((q*xa, a, b)) for a, b in G_], X*q, .016 if twin else .030)
        if twin: h.plate([V((q*(w+.006), a, b)) for a, b in ((.22, 1.277), (.22, 1.492), (-.275, 1.492), (-.275, 1.277))], X*q, .030)
        else: h.tube([V((q*.14, .108, 1.460)), V((q*(xa+.01), .108, 1.460))], .026, sg(14)); h.bar([V((q*.222, .115, 1.46)), V((q*.222, .13, 1.20)), V((q*.222, .13, 1.0))], X*q, .07, .014)
        h.lathe([(0, 0), (.055, 0), (.055, .016), (.030, .024), (.030, .034), (0, .034)], V((q*(xa+.008), YT, ZT)), X*q, sg(20)); hi and [hexb(h, V((q*(xa+.008), YT, ZT))+V((q*.016, .039*math.cos(a), .039*math.sin(a))), X*q, .006, .005, False) for a in [2*pi*i/6 for i in range(6)]]
        # his seat on its bent pipe, the grip, the sight head over it with its link to the gun's side
        ys = -.108 if q > 0 else -.24; h.tube(spline([V((q*.40, .40, .95)), V((q*.44, .398, .74)), V((q*.53, .34, .585)), V((q*.60, .22, .54)), V((q*.60, ys-.03, .54))], 5 if hi else 1), .025, kk+1); h.bar([V((q*(r0*.9), .30, .95)), V((q*.42, .40, .95))], Z, .06, .06); h.box((.10, .09, .12), Matrix.Translation(V((q*.40, .40, .86))), c=.01 if hi else 0); h.box((.02, .17, .145), Matrix.Translation(V((q*.40, .50, .70))), c=0)
        h.lathe([(0, .42), (.016, .42), (.016, .64), (0, .64)], V((q*.60, ys, 0)), Z, sg(12)); h.box((.06, .06, .13), Matrix.Translation(V((q*.60, ys, .475))), c=.008 if hi else 0); hi and [h.tube([V((q*.632, a, .535)), V((q*.650, a-.005, .53)), V((q*.650, a-.035, .455))], .008, 6, 'dark') for a in (ys-.005, ys+.20)]
        # the dished saddle, pear-shaped from above, its neck forward, its rim turned up behind
        s = V((q*.60, ys, .645)); k = 24 if hi else 10; pr = lambda t, f: V(((.145*math.sin(t)*(1 if math.cos(t) < 0 else 1-.62*math.cos(t)**1.0))*f, (.155*math.cos(t) if math.cos(t) > 0 else .115*math.cos(t))*f, .034*f*f*(.45+.55*abs(math.sin(t)))+(.022*f*f if math.cos(t) < -.3 else 0))); rows = [[s+pr(2*pi*i/k, f) for i in range(k)] for f in (1, .78, .5, .22)]
        vs = [v for r in rows for v in r]+[s]; n_ = len(vs); fc = [(a*k+i, a*k+(i+1) % k, (a+1)*k+(i+1) % k, (a+1)*k+i) for a in range(3) for i in range(k)]+[(3*k+i, 3*k+(i+1) % k, n_-1) for i in range(k)]; h.add(vs, fc, 'dark'); h.add([v-Z*.010 for v in vs], [f[::-1] for f in fc], 'dark'); h.tube([v-Z*.005 for v in rows[0]], .009, 6 if hi else 3, 'dark', closed=True); hi or None
        p = V((q*.60, .15, 1.43)); h.tube(spline([V((q*(w+.01), .33, 1.13)), V((q*(w+.12), .30, 1.28)), V((q*.47, .20, 1.40)), p-X*q*.06], 4 if hi else 1), .026, kk+1); h.box((.14, .092, .26), Matrix.Translation(p-Z*.134), c=.030 if hi else 0); h.lathe([(0, -.095), (.034, -.095), (.040, -.085), (.040, .135), (.044, .14), (.044, .150), (0, .150)], p, Y, sg(18), 'dark'); h.lathe([(0, 0), (.030, 0), (.024, .035), (0, .035)], p+V((0, -.095, 0)), -Y, sg(14), 'dark'); h.lathe([(0, .1505), (.034, .1505), (.034, .1525), (0, .1525)], p, Y, sg(14), 'glass')
        hi and [h.tube([p+V((q*.045, a, .035)), p+V((q*.045, a, .11))], .006, 6) for a in (.075, .12)]; hi and h.tube([p+V((q*.045, .05, .11)), p+V((q*.045, .145, .11))], .006, 6); hi and [hexb(h, p+V((q*.07, a, b)), X*q, .007, .006, False) for a in (-.03, .03) for b in (-.09, .09)]
    # the trainer's long shaft to starboard with its wheel behind; the layer's wheel to port
    xs_ = .30 if not twin else .395
    for z, r in ((.81, .042), (.875, .016)): h.tube([V((xs_, .10, z)), V((xs_, -.58, z))], r, kk+2)
    h.box((.13, .15, .15), Matrix.Translation(V((xs_+.01, .06, .74))), c=.02 if hi else 0); h.tube([V((xs_, -.57, .81)), V((.45, -.57, .81)), V((.60, -.60, .81))], .045, kk+2); h.lathe([(0, 0), (.06, 0), (.06, .10), (0, .10)], V((.60, -.55, .81)), -Y, sg(18)); wheel(h, V((.60, -.70, .81)), -Y, .17, 4); wheel(h, V((-(w+.10), .36, 1.05)), X, .10, 5) if twin else wheel(h, V((-.40, .30, .91)), -Y, .165, 4); h.tube([V((-(w+.0), .36, 1.05)), V((-(w+.10), .36, 1.05))], .018, kk) if twin else h.lathe([(0, 0), (.05, 0), (.05, .03), (.02, .04), (.02, .07), (0, .07)], V((-.40, .360, .91)), -Y, sg(18))
    # --- the shield: bent in two heights, cut away where the guns rise and where the sights look through; its stays and hinges
    S = [(.74, .38), (.345, 1.565), (.31, 1.68), (-.005, 2.02)]; at = lambda x, t: (lambda i, f: V((x, lerp(S[i][0], S[i+1][0], f), lerp(S[i][1], S[i+1][1], f))))(min(int(t), 2), t-min(int(t), 2)); nn = [V((0, S[i+1][1]-S[i][1], S[i][0]-S[i+1][0])).normalized() for i in range(3)]
    gs = [(x-.095, x+.095) for x in GX]; cuts = sorted([-W]+[e for p in gs for e in p]+[W]); strips = list(zip(cuts[0::2], cuts[1::2]))
    xh = .236 if not twin else .40; GS = [(.48, 1.16), (.345, 1.565), (.31, 1.68), (-.005, 2.02), (.055, 1.82), (.11, 1.775), (.165, 1.73), (.207, 1.686), (.255, 1.60), (.290, 1.51), (.318, 1.42), (.334, 1.333), (.372, 1.157)]
    for q in (-1, 1):
        h.plate([V((q*(xh-.03), a-.006, b)) for a, b in GS], X*q, .010); hi and [h.box((.030, .006, .09), F_(V((q*(xh-.045), a, b)), V((0, *d)), X), c=0) for a, b, d in ((.405, 1.27, (.95, .3)), (.385, 1.20, (.95, .3)), (.30, 1.62, (.9, .45)), (.13, 1.81, (.8, .6)))]
        hi and h.bar([at(q*xh, .01)+nn[0]*.006, at(q*xh, .995)+nn[0]*.006], nn[0], .010, .004, 'dark'); c_ = at(q*(xh+.16), .30)+nn[0]*.03; m_ = [(.055, .025), (.055, -.025), (-.055, -.025), (-.055, .025)]; u_ = (at(0, 1)-at(0, 0)).normalized(); hi and h.tube([c_+X*a+u_*b for a, b in m_], .007, 6, closed=True); hi and h.tube([c_-X*q*.055, at(q*(xh+.07), .30)+nn[0]*.01], .010, 6)
    a, b = (V((-.235, .14, 1.0)), V((-.26, .335, .20))) if not twin else (V((-.36, .44, 1.0)), V((-.30, .44, .22))); h.tube([a, b], .012, kk); h.lathe([(0, 0), (.022, 0), (.026, .02), (.022, .10), (.012, .12), (0, .12)], b, (a-b).normalized(), sg(12)); h.box((.09, .09, .05), Matrix.Translation(V((b.x, b.y, .165))), c=.01 if hi else 0); h.bar([V((b.x*.55, b.y*.55, .150)), V((b.x, b.y, .150))], Z, .08, .025)
    for a, b in strips:
        out = a < -.4 or b > .4; q = 1 if b > .4 else -1; u, v = (.52, .72)
        h.plate([at(a, 0), at(b, 0), at(b, .80), at(a, .80)], nn[0], .010)
        cols = [(a, b)] if not out else ([(a, u), (v, b)] if q > 0 else [(a, -v), (-u, b)])
        for c0, c1 in cols: h.plate([at(c0, .80), at(c1, .80), at(c1, 1), at(c0, 1)], nn[0], .010); h.plate([at(c0, 1), at(c1, 1), at(c1, 2), at(c0, 2)], nn[1], .010); h.plate([at(c0, 2), at(c1, 2), at(c1, 2.35), at(c0, 2.35)], nn[2], .010)
        h.plate([at(a, 2.35), at(b, 2.35), at(b, 3), at(a, 3)], nn[2], .010); hi and h.tube([at(a, 0), at(a, 1), at(a, 2), at(a, 3), at(b, 3), at(b, 2), at(b, 1), at(b, 0)], .008, 5, closed=True)
        hi and [hexb(h, at(x, t)+nn[0]*.0, nn[0], .010, .008, False) for x in (a+.04, b-.04) for t in (.08, .30, .55, .74)]
        if out:
            for t in (.14, .58, .96): F = F_(at(q*xh, t)+nn[0]*.0, nn[0], X); h.box((.05, .14, .035), F, c=.006 if hi else 0); h.lathe([(0, -.05), (.014, -.05), (.014, .05), (0, .05)], F @ V((0, 0, .04)), X, 8)
            e = X*q; p0 = at(q*W, .30); P = [p0, p0+e*.055, at(q*W, .42)+e*.055, at(q*W, .42)]; h.tube(P, .009, kk); h.tube([V((q*.10, .30, .55)), at(q*.45, .05)-nn[0]*.02], .018, kk); h.tube([V((q*w, .38, 1.06)), at(q*.45, .62)-nn[0]*.02], .018, kk); h.tube([at(q*.45, .05)-nn[0]*.02, at(q*.45, .62)-nn[0]*.02], .016, kk)
    # --- what lifts
    xe = .287 if twin else .188; g.lathe([(0, -xe), (.05, -xe), (.05, xe), (0, xe)], T0, X, sg(20)); P2 = lambda r, a: (r*math.cos(a), r*math.sin(a)); a0, a1 = (-22, -135) if twin else (-57, -137); n = 24 if hi else 10
    for q in (-1, 1):
        A = [math.radians(lerp(3, -141, i/n)) for i in range(n+1)]; O = [P2(.302, a) for a in A]; I = [P2(.175, a) for a in [math.radians(lerp(-22, -118, i/n)) for i in range(n+1)]]; F2 = lambda P, t=.014: g.plate([T0+V((q*xe, a, b)) for a, b in P], X*q, t); k = n//2
        m = [P2(.302, math.radians(lerp(-22, -118, i/n))) for i in range(n+1)]; F2(m+I[::-1]); F2([(.302, .016), P2(.302, math.radians(-10)), m[0], I[0], (.10, -.045), (.10, .016)]); F2([P2(.085, 2*pi*i/20) for i in range(20)], .018); F2([(.10, .016), (.10, -.045), (.03, -.085), (-.05, -.085), (-.06, .04), (.0, .05)]); F2([m[-1], P2(.302, math.radians(-130)), P2(.302, math.radians(-141)), (-.285, -.13), (-.235, .0), (-.12, .03), (-.05, .03), (-.05, -.085), I[-1]])
        B2 = [math.radians(lerp(a0, a1, i/n)) for i in range(n+1)]; g.plate([T0+V((q*(xe+.002), *P2(.308, a))) for a in B2]+[T0+V((q*(xe+.002), *P2(.285, a))) for a in B2[::-1]], X*q, .014, 'brass'); nt = 40 if twin else 30; hi and [g.box((.014, .009, .010), F_(T0+V((q*(xe-.005), *P2(.310, a))), V((0, math.cos(a), math.sin(a))), X), 'brass', c=0) for a in [math.radians(lerp(a0-.8, a1+.8, i/nt)) for i in range(nt+1)]]; hi and [hexb(g, T0+V((q*xe, a, b)), X*q, .010, .005, False) for a, b in ((-.15, -.045), (-.19, -.10))]
    bars = [gun37(g, T0, x, 'Barrel_Recoil_'+('L' if not twin or x < 0 else 'R'), sg, hi) for x in GX]; twin and g.box((2*GX[1]-.10, .30, .15), Matrix.Translation(T0+V((0, -.10, -.08))), c=.01 if hi else 0)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.24, L-.005))
