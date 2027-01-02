"""The parts of the 3.7 cm Flak M42 and its mountings, the single LM 42 and the twin DLM 42: traced off scale drawings of each from the side and from above (Wikimedia Commons, by NZSnowman) and photographs of the U-995's single and the U-190's twin; the scale from the gun's published 69 calibres. The outside only, every casing a plain solid."""
from smallguns import *
from sovturret import *
YT, ZT = -.224, 1.327; L = 2.39
def gun37(g, T0, x, name, sg, hi):
    """One gun: its long box, the clip guides standing over it, the barrel and its flash hider."""
    o = T0+X*x; kk = 6 if hi else 3; B = lambda x0, x1, y0, y1, z0, z1, m='paint', c=.008: g.box((x1-x0, y1-y0, z1-z0), Matrix.Translation(o+V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=c if hi else 0)
    B(-.115, .115, -1.09, .18, -.155, .13); B(-.125, .125, -1.10, -1.07, -.158, .14); B(-.085, .085, .18, .52, -.10, .09); g.lathe([(.04, .50), (.072, .50), (.072, .76), (.060, .78), (.04, .78)], o, Y, sg(24)); B(-.075, .075, -.95, -.20, .13, .155)
    for y in (-.28, -.45, -.62, -.96): B(-.122, .122, y-.012, y+.012, -.16, .136, c=0)
    for q in (-1, 1):
        for y, t, z1 in ((-.62, .10, .52), (-.90, .22, .60)): g.plate([o+V((q*.07, y-t*z, z)) for z in (.14, z1)]+[o+V((q*.07, y-.10-t*z, z)) for z in (z1-.05, .14)], X*q, .008); g.plate([o+V((q*.07+e*q*.03, y-t*.33, z)) for e, z in ((0, .30), (1, .30), (1, .36), (0, .36))], Y, .010)
        hi and [hexb(g, o+V((q*.115, y, z)), X*q, .009, .006, False) for y in (-1.0, -.8, -.55, -.35, -.1, .1) for z in (-.12, .09)]
    for i in range(5 if hi else 2): z = .20+.062*i; g.lathe([(0, 0), (.020, 0), (.021, .22), (.0185, .26), (.0185, .30), (.010, .36), (0, .365)], o+V((0, -.98-.10*z, z)), Y, 10 if hi else 6, 'brass')
    g.bar([o+V((.13, -.30, .05)), o+V((.15, -.62, -.18))], X, .05, .012); g.lathe([(0, -.03), (.022, -.03), (.022, .03), (0, .03)], o+V((.16, -.64, -.19)), X, sg(12), 'dark'); B(-.07, .07, -1.05, -.90, -.161, -.150, 'bore', 0)                         # the cocking lever; the mouth the spent cases fall out of
    g.lathe([(0, -.62), (.032, -.62), (.032, .46), (0, .46)], o-Z*.13+X*0, Y, sg(14)) if False else None
    b = Part(name, o); b.lathe([(.02, .76), (.052, .76), (.052, .84), (.046, .86), (.036, 1.95), (.043, 1.96), (.043, 1.99), (.036, 2.0), (.036, 2.02), (.044, 2.03), (.044, 2.15), (.050, 2.16), (.078, L-.02), (.080, L), (.070, L), (.040, 2.18), (.0185, 2.16), (.0185, 2.05), (0, 2.05)], o, Y, sg(24), 'gun')
    if hi: [b.box((.016, .09, .006), F_(o+V((.0435*math.cos(a), 2.09, .0435*math.sin(a))), V((math.cos(a), 0, math.sin(a))), Z.cross(V((math.cos(a), 0, math.sin(a)))) if abs(math.sin(a)) < .9 else X), 'bore', c=0) for a in (.0, pi/2, pi, 1.5*pi)]; [b.lathe([(0, 0), (.006, 0), (.006, .002), (0, .002)], o+V((lerp(.052, .072, i/4)*math.cos(a), 2.19+.045*i, lerp(.052, .072, i/4)*math.sin(a))), V((math.cos(a), -.15, math.sin(a))), 6, 'bore') for i in range(4) for a in (.2, pi/2, pi-.2, pi+.2, 1.5*pi, -.2)]
    return b
def mount(SPEC, GX, W, twin):
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; w = .172 if not twin else .172+GX[1]
    base.lathe([(0, 0), (.45, 0), (.45, .022), (.43, .028), (.43, .045), (.415, .05), (.415, .125), (.40, .135), (0, .135)], (0, 0, 0), Z, sg(56)); hi and bolts(base, (0, 0, .135), Z, .36, 16, .013, .012)
    R = lambda y, r, z: [V((r*math.cos(a), y+r*math.sin(a)*(1.0), z)) for a in [2*pi*i/sg(32) for i in range(sg(32))]]; r0 = .17 if not twin else .205; yb = r0-.04; loft(h, [R(yb, r0, .137), R(yb, r0*.985, .30), R(yb+.025, r0*.76, .93), R(yb+.025, r0*.76, .99)]); h.lathe([(0, .96), (r0*.84, .96), (r0*.84, 1.02), (0, 1.02)], (0, yb+.025, 0), Z, sg(32))
    # the saddle: a bed, two cheeks back to the trunnions, the toothed arc below the gun lifts with it
    h.box((2*w+.12, .36, .09), Matrix.Translation(V((0, .15, 1.0))), c=.015 if hi else 0)
    for q in (-1, 1):
        C = [(.44, 1.0), (.40, 1.12), (.06, 1.44), (-.16, 1.44), (YT-.10, ZT+.09), (YT-.10, ZT-.09), (-.10, 1.0)]; h.plate([V((q*w, y, z)) for y, z in C], X*q, .030); hi and h.tube([V((q*(w-.015), y, z)) for y, z in C], .012, 5, closed=True); h.lathe([(0, 0), (.075, 0), (.075, .025), (.045, .035), (.045, .05), (0, .05)], V((q*w, YT, ZT)), X*q, sg(20)); hi and [hexb(h, V((q*w, YT, ZT))+V((q*.025, .058*math.cos(a), .058*math.sin(a))), X*q, .007, .006, False) for a in [2*pi*i/6 for i in range(6)]]
        # his seat on its bent pipe, the grip, the sight head over it with its link to the gun's side
        h.tube(spline([V((q*.12, .28, .62)), V((q*.30, .34, .50)), V((q*.55, .22, .46)), V((q*.60, .05, .48)), V((q*.60, -.14, .48))], 4 if hi else 1), .027, kk+1); h.bar([V((q*.60, -.06, .46)), V((q*.60, -.06, .62))], X, .05, .05); s = V((q*.60, -.09, .65)); k = 18 if hi else 8; h.plate([s+V((.14*math.cos(t), .17*math.sin(t)-.02, .018*math.sin(t))) for t in [2*pi*i/k for i in range(k)]], Z, .020, 'dark')
        p = V((q*.62, .30, 1.44)); h.tube(spline([V((q*w, .30, 1.15)), V((q*(w+.12), .30, 1.30)), V((q*.48, .30, 1.40)), p-X*q*.06], 4 if hi else 1), .030, kk+1); h.box((.11, .12, .24), Matrix.Translation(p-Z*.13), c=.02 if hi else 0); h.lathe([(0, -.13), (.045, -.13), (.050, -.11), (.050, .10), (.042, .12), (0, .12)], p+V((0, -.06, .0)), Y, sg(18), 'dark'); h.lathe([(0, 0), (.036, 0), (.030, .05), (0, .05)], p+V((0, -.19, 0)), -Y, sg(14), 'dark'); h.lathe([(0, .121), (.034, .121), (.034, .124), (0, .124)], p+V((0, -.06, 0)), Y, sg(14), 'glass')
    # the trainer's long shaft to starboard with its wheel behind; the layer's wheel to port
    xs_ = .30 if not twin else .395
    for z, r in ((.81, .042), (.875, .016)): h.tube([V((xs_, .10, z)), V((xs_, -.58, z))], r, kk+2)
    h.box((.13, .15, .15), Matrix.Translation(V((xs_+.01, .06, .74))), c=.02 if hi else 0); h.tube([V((xs_, -.57, .81)), V((.45, -.57, .81)), V((.60, -.60, .81))], .045, kk+2); h.lathe([(0, 0), (.06, 0), (.06, .10), (0, .10)], V((.60, -.55, .81)), -Y, sg(18)); wheel(h, V((.60, -.70, .81)), -Y, .17, 4); wheel(h, V((-(w+.10), .36, 1.05)), X, .10, 5) if twin else wheel(h, V((-.36, -.30, .95)), -Y, .12, 4); h.tube([V((-(w+.0), .36, 1.05)), V((-(w+.10), .36, 1.05))], .018, kk) if twin else h.tube([V((-.20, .05, .95)), V((-.36, .02, .95)), V((-.36, -.30, .95))], .022, kk)
    # --- the shield: bent in two heights, cut away where the guns rise and where the sights look through; its stays and hinges
    S = [(.74, .38), (.345, 1.565), (.31, 1.68), (-.005, 2.02)]; at = lambda x, t: (lambda i, f: V((x, lerp(S[i][0], S[i+1][0], f), lerp(S[i][1], S[i+1][1], f))))(min(int(t), 2), t-min(int(t), 2)); nn = [V((0, S[i+1][1]-S[i][1], S[i][0]-S[i+1][0])).normalized() for i in range(3)]
    gs = [(x-.095, x+.095) for x in GX]; cuts = sorted([-W]+[e for p in gs for e in p]+[W]); strips = list(zip(cuts[0::2], cuts[1::2]))
    for a, b in strips:
        out = a < -.4 or b > .4; q = 1 if b > .4 else -1; u, v = (.52, .72)
        h.plate([at(a, 0), at(b, 0), at(b, .80), at(a, .80)], nn[0], .010)
        cols = [(a, b)] if not out else ([(a, u), (v, b)] if q > 0 else [(a, -v), (-u, b)])
        for c0, c1 in cols: h.plate([at(c0, .80), at(c1, .80), at(c1, 1), at(c0, 1)], nn[0], .010); h.plate([at(c0, 1), at(c1, 1), at(c1, 2), at(c0, 2)], nn[1], .010); h.plate([at(c0, 2), at(c1, 2), at(c1, 2.35), at(c0, 2.35)], nn[2], .010)
        h.plate([at(a, 2.35), at(b, 2.35), at(b, 3), at(a, 3)], nn[2], .010); hi and h.tube([at(a, 0), at(a, 1), at(a, 2), at(a, 3), at(b, 3), at(b, 2), at(b, 1), at(b, 0)], .008, 5, closed=True)
        hi and [hexb(h, at(x, t)+nn[0]*.0, nn[0], .010, .008, False) for x in (a+.04, b-.04) for t in (.08, .30, .55, .74)]
        if out:
            for t in (.14, .58, .96): F = F_(at(q*(W-.18), t)+nn[0]*.0, nn[0], X); h.box((.05, .14, .035), F, c=.006 if hi else 0); h.lathe([(0, -.05), (.014, -.05), (.014, .05), (0, .05)], F @ V((0, 0, .04)), X, 8)
            e = X*q; p0 = at(q*W, .30); P = [p0, p0+e*.055, at(q*W, .42)+e*.055, at(q*W, .42)]; h.tube(P, .009, kk); h.tube([V((q*.10, .30, .55)), at(q*.45, .05)-nn[0]*.02], .018, kk); h.tube([V((q*w, .38, 1.06)), at(q*.45, .62)-nn[0]*.02], .018, kk); h.tube([at(q*.45, .05)-nn[0]*.02, at(q*.45, .62)-nn[0]*.02], .016, kk)
    # --- what lifts
    g.lathe([(0, -w+.035), (.06, -w+.035), (.06, w-.035), (0, w-.035)], T0, X, sg(20)); A = [math.radians(a) for a in range(195, 346, 10 if hi else 25)]; xs = (w-.05,) if twin else (-.10, .10) if 0 else (.0,)
    for x in xs: g.plate([T0+V((x, .22*math.cos(a), .22*math.sin(a))) for a in A]+[T0+V((x, .165*math.cos(a), .165*math.sin(a))) for a in A[::-1]], X, .03); hi and [g.box((.022, .030, .012), F_(T0+V((x-.015, .219*math.cos(a), .219*math.sin(a))), V((0, math.cos(a), math.sin(a))), X), 'brass', c=0) for a in [math.radians(lerp(198, 342, i/26)) for i in range(27)]]; g.plate([T0+V((x, y, z)) for y, z in ((.20, -.10), (-.20, -.10), (-.155, -.15), (.155, -.15))], X, .03)
    bars = [gun37(g, T0, x, 'Barrel_Recoil_'+('L' if not twin or x < 0 else 'R'), sg, hi) for x in GX]; twin and g.box((2*GX[1]-.10, .30, .15), Matrix.Translation(T0+V((0, -.10, -.08))), c=.01 if hi else 0)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.24, L-.005))
