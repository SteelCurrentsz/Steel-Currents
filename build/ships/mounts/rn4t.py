"""4-inch/45 triple mounting, Mark I (Mark IX guns), of the Renown and the Repulse, traced off photographs: one in its makers' shop (Beardmore) from the bow quarter with its shield on, the same shop from astern with it off, one of the Repulse's from above, the Renown's from the air.
Three guns side by side that lift on their own, in a tall shield open behind: an upright front with a slot for each gun and a cranked window for each sight, a slope, a roof. The outside only."""
from rnopen import *
GX = (-.80, 0, .80); SX = (-1.20, -.40, .40, 1.20); L = 3.75; Y0, ZT = -.02, 1.58; W = 1.52
SPEC = dict(name='4-inch/45 triple mounting, Mark I (Renown class: Repulse)', category='Secondary battery', caliber_mm=102, bore_length_m=4.57, barrel_count=3, spacing=.80, trunnion=(0, Y0, ZT), muzzle=L, recoil=.38, elev=(-10, 30), traverse=(-120, 120),
            view=1.45, centre=(0, .5, 1.3), ortho=10.5, side=(0, .6, 1.3), hero=(-5.0, 5.4, 2.5), hero2=(4.9, 5.3, 2.7), rear=(-3.6, -5.4, 2.6), show=12, clear_r=0, gap=.008, mz=1.4)
ZB, ZK, ZR = .56, 1.74, 2.44; YF, YK, YR = .98, .18, -.96                                            # the shield's foot, its knuckle, its roof; its front, the roof's fore edge, its open back
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); sg = U.sg
    # the fixed ring, the rollers that show all round, the turning frame over them
    base.lathe([(.75, 0), (1.24, 0), (1.24, .10), (1.20, .12), (1.06, .12), (1.06, .17), (.75, .17)], (0, 0, 0), Z, sg(80)); n = 24 if hi else 12
    for k in range(n): a = 2*pi*(k+.5)/n; d = V((math.cos(a), math.sin(a), 0)); base.lathe([(0, -.10), (.055, -.10), (.055, .01), (.040, .022), (.018, .016), (0, .016)], d*1.02+Z*.225, d, sg(18), 'dark')
    h.lathe([(.80, .275), (1.06, .275), (1.06, .31), (.99, .33), (.99, .42), (1.04, .44), (1.04, .47), (.80, .47)], (0, 0, 0), Z, sg(80)); hi and bolts(h, (0, 0, .31), Z, 1.03, 40, .012, .010); hi and h.rivets([V((.99*math.cos(a), .99*math.sin(a), .375)) for a in [2*pi*i/60 for i in range(61)]], lambda p: V((p.x, p.y, 0)), .11, .010)
    fl = [(-W+.06, YF-.05), (W-.06, YF-.05), (W-.06, -.62), (.95, -1.18), (-.95, -1.18), (-W+.06, -.62)]; h.plate([V((x, y, .53)) for x, y in fl], Z, .05, 'tread'); h.tube([V((x, y, .505)) for x, y in fl], .026, 6 if hi else 3, closed=True)
    for x in (-1.2, -.4, .4, 1.2): h.bar([V((x, -1.0, .44)), V((x, .88, .44))], Z, .08, .05)
    # the shield: the front with seven openings, the slope behind it, the roof, two cheeks
    sl = V((0, YK-YF, ZR-ZK)); ln = sl.length; us = sl.normalized(); ns = V((0, us.z, -us.y)); k = 10 if hi else 4; gw, gl, gh = .175, 1.14, .63; sw = .13
    f = lambda x, z: V((x, YF, z)); s_ = lambda x, v, o=0: V((x, YF, ZK))+us*v+ns*o
    def strip(x0, x1):                                                                        # the front between two openings is one plate bent over the knuckle
        h.plate([f(x0, ZB), f(x1, ZB), f(x1, ZK), f(x0, ZK)], Y, .02); h.plate([s_(x0, 0), s_(x1, 0), s_(x1, ln), s_(x0, ln)], ns, .02)
    ops = sorted([(x, gw, gl, gh, 1) for x in GX]+[(x, sw, 1.30, .46, 0) for x in SX]); e = [-W]+[v for o in ops for v in (o[0]-o[1], o[0]+o[1])]+[W]
    for i in range(0, len(e), 2): strip(e[i], e[i+1])
    for x, w, lo, up, rd in ops:
        if rd:                                                                                # a gun's slot, round at both ends
            A = [(x+w*math.cos(a), lo+w+w*math.sin(a)) for a in [pi+pi*i/k for i in range(k+1)]]; h.plate([f(x-w, ZB), f(x+w, ZB)]+[f(a, b) for a, b in A[::-1]], Y, .02); B = [(x+w*math.cos(a), up-w+w*math.sin(a)) for a in [pi*i/k for i in range(k+1)]]; h.plate([s_(x+w, ln), s_(x-w, ln)]+[s_(a, b) for a, b in B[::-1]], ns, .02)
            R = [f(a, b) for a, b in A]+[f(x+w, ZK)]+[s_(a, b) for a, b in B]+[s_(x-w, 0), f(x-w, ZK)]; h.tube(R[:-1], .022, 7 if hi else 3, closed=True)
            h.box((.30, .62, .022), F_(f(x+w+.19 if x < .5 else x+w+.22, .86)+Y*.001, Y, Z)) if False else None
        else:                                                                                 # a sight's window, cranked over the knuckle, its clip at the foot, the lid hung down below it
            h.plate([f(x-w, ZB), f(x+w, ZB), f(x+w, lo), f(x-w, lo)], Y, .02); h.plate([s_(x-w, up), s_(x+w, up), s_(x+w, ln), s_(x-w, ln)], ns, .02); h.tube([f(x-w, lo), f(x+w, lo), f(x+w, ZK), s_(x+w, up), s_(x-w, up), f(x-w, ZK)], .015, 6 if hi else 3, closed=True); h.box((.15, .05, .03), F_(f(x, lo-.03), Y, Z)); h.box((.05, .07, .05), F_(f(x, lo-.07), Y, Z))
            h.box((2*w+.10, .64, .024), F_(f(x, .88), Y, Z), c=.008 if hi else 0); hi and [hexb(h, f(x+a*(w+.01), .88+b)+Y*.024, Y, .012, .010, False) for a in (-1, 1) for b in (-.25, 0, .25)]; eye(h, f(x, 1.10)+Y*.022, Y, Z, .035)
    h.plate([V((-W, YK, ZR)), V((W, YK, ZR)), V((W, YR, ZR-.02)), V((-W, YR, ZR-.02))], Z, .02)
    for q in (-1, 1):
        C = [(YF, ZB), (YF, ZK), (YK, ZR), (YR, ZR-.02), (-.80, ZB)]; pt = [V((q*W, a, b)) for a, b in C]; h.plate(pt, X*q, .02, holes=[[V((q*W, y, z)) for y, z in ((.10, 1.62), (.20, 1.62), (.20, 1.70), (.10, 1.70))]] if hi else ()); h.tube(pt, .014, 5 if hi else 3, closed=True)
        if hi:
            cc = V((q*W, 0, 1.4)); [h.rivets([a.lerp(cc, .05), b.lerp(cc, .05)], X*q, .12, .012) for a, b in zip(pt, pt[1:]+pt[:1])]; h.rivets([f(q*(W-.045), ZB+.05), f(q*(W-.045), ZK-.04)], Y, .12, .012); h.rivets([s_(q*(W-.045), .05), s_(q*(W-.045), ln-.05)], ns, .12, .012); h.rivets([V((q*(W-.045), YK-.05, ZR)), V((q*(W-.045), YR+.05, ZR-.018))], Z, .12, .012)
        P = [V((q*(W+.03), lerp(-.80, YR, t)+.10, lerp(ZB, ZR, t))) for t in (.08, .9)]; h.tube(P, .013, 6 if hi else 3, 'rail'); [h.box((.05, .05, .035), F_(P[0].lerp(P[1], t)-X*q*.03, X*q, Z)) for t in (0, .33, .67, 1)]; h.lathe([(0, 0), (.04, 0), (.04, .018), (0, .022)], (q*W, .30, .84), X*q, sg(16))
        h.bar([V((q*(W-.025), YR+.05, ZR-.06)), V((q*(W-.025), -.62, .56))], V((0, -1, 0)), .05, .02); hatch(h, V((q*.85, -.42, ZR-.01)), .62, .62)
    hi and [h.rivets([V((-W+.08, y, ZR-.0)), V((W-.08, y, ZR-.0))], Z, .12, .012) for y in (YK-.05, YR+.05)]; hi and h.rivets([s_(-W+.08, ln-.05), s_(W-.08, ln-.05)], ns, .12, .012); hi and h.rivets([f(-W+.06, ZB+.045), f(W-.06, ZB+.045)], Y, .12, .012); hi and [h.rivets([f(x+e, ZB+.10), f(x+e, 1.06)], Y, .11, .010) for x in GX for e in (-.03, .03)]
    # four brackets, the sights' frames over the breeches, the layers' wheels and seats, the trainer's
    for x in SX:
        bracket(h, x, [(.62, .53), (.30, ZT+.02), (.16, ZT+.13), (-.16, ZT+.13), (-.26, ZT), (-.86, .53)], .05, .12, 1 if x > 0 else -1); scope(h, V((x, .56, 1.72)), l=.42, r=.030); h.bar([V((x, .40, 1.62)), V((x, .28, 1.45))], Y, .05, .03)
    for x in GX: h.bar([V((x-.36, .30, ZT+.30)), V((x-.34, .30, ZT+.58)), V((x+.34, .30, ZT+.58)), V((x+.36, .30, ZT+.10))], lambda i: Z if 0 < i < 3 else X, .22, .02, 'dark'); wheel(h, V((x+.30, -.30, 1.16)), X, .13, 4)
    for q in (-1, 1): pad(h, V((q*1.34, -.66, .98)), post=.53, a=.15, rest=.2); wheel(h, V((q*1.34, -.28, 1.30)), V((0, -.5, 1)).normalized(), .17, 4); h.bar([V((q*1.34, -.26, .53)), V((q*1.34, -.26, 1.28))], Y, .08, .06); case(h, (q*1.34-.12, -.16, .53), (q*1.34+.12, .22, .92), c=.02)
    h.tube([V((-.22, -1.10, .50)), V((-.17, -1.26, .48)), V((-.15, -1.26, .22)), V((.15, -1.26, .22)), V((.17, -1.26, .48)), V((.22, -1.10, .50))], .022, 7 if hi else 3); [h.plate([V((x-.24, -1.16, .53)), V((x+.24, -1.16, .53)), V((x+.24, -1.46, .55)), V((x-.24, -1.46, .55))], Z, .018, 'tread') for x in (-.42, .42)]
    # what lifts: each gun's round cradle, the big cylinder over it, its arc below
    M = lambda x, y, z: T0+V((x, y, z)); bars = []
    for i, x in enumerate(GX):
        o = T0+X*x; g.lathe([(0, -.325), (.06, -.325), (.06, .325), (0, .325)], o, X, sg(16)); g.lathe([(0, -.62), (.155, -.62), (.165, -.60), (.165, .58), (.150, .62), (0, .62)], o, Y, sg(30)); cyl(g, M(x, 0, .245), -.95, .22, .078); case(g, M(x-.06, -.50, .14), M(x+.06, .05, .22), c=.01); [g.lathe([(.160, y-.03), (.180, y-.026), (.180, y+.026), (.160, y+.03)], o, Y, sg(30)) for y in (-.42, .10, .52)]; [cyl(g, M(x+e*.10, 0, -.19), -.55, .30, .040, 16) for e in (-1, 1)]
        A = [lerp(-.93*pi, -.42*pi, j/12) for j in range(13)]; g.plate([M(x+.19, .46*math.cos(a), .46*math.sin(a)) for a in A]+[M(x+.19, .38*math.cos(a), .38*math.sin(a)) for a in A[::-1]], X, .03, 'dark')
        b = tube_('Barrel_Recoil_'+'LCR'[i], o, [(.10, .5), (.142, .52), (.140, .92), (.130, .95), (.122, 2.0), (.098, 3.0), (.086, L-.16), (.086, L-.11), (.098, L-.09), (.098, L-.01), (.092, L)], .051, L); b.lathe([(0, -.96), (.13, -.96), (.145, -.94), (.145, -.60), (.10, -.58)], o, Y, sg(30)); b.lathe([(0, 0), (.095, 0), (.095, .02), (.06, .03), (0, .03)], o-Y*.96, -Y, sg(20), 'gun'); b.tube([M(x+.05, -.985, .02), M(x+.14, -1.01, .04), M(x+.20, -1.03, .10)], .014, 6 if hi else 3, 'dark'); bars.append(b)
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.45, L-.01))
