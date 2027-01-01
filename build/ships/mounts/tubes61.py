"""61 cm torpedo tubes of the Imperial Navy's destroyers and cruisers, trained bodily in their thin shield: the quadruple Type 92 (this file's build) and the triple Type 90 (tubes61t.py). No close photograph of one turned up: the tubes' length, bore and
spacing, the shield's width, height, the fall of its front over the tubes, its ports, doors and ventilators are off this game's own earlier mount (ijn.py tubes61), drawn for the Kageros. The outside only: barrels are plain pipes, torpedoes plain solids."""
from smallguns import *
from jturret import loft
import tubes21 as T
HT, R, D = 1.02, .345, .79; YB, YM, YC, YF, YR = -4.34, 4.62, 3.55, 1.95, -2.86                             # breech, lip, spoon joint, the shield's front and rear
def spec(n, name, **k): return dict(dict(name=name, category='Torpedo tubes', caliber_mm=610, bore_length_m=8.9, barrel_count=n, spacing=D, trunnion=(0, 0, HT), muzzle=YM, recoil=0, elev=(0, 0), traverse=(-180, 180), view=1.0, centre=(0, .1, 1.15), ortho=11.6, side=(0, .1, .45),
    hero=(-7.6, 10.6, 4.3), hero2=(6.0, 11.6, 1.1), rear=(-6.4, -9.2, 4.6), show=0, check_elev=True, clear_r=0, gap=.004, mz=1.4, train_check=True), **k)
SPEC = spec(4, '61 cm quadruple torpedo tubes, Type 92')
def spoon(h, x):
    """tubes21.py's spoon at this bore."""
    keep = T.HT, T.R, T.YC, T.YM
    try: T.HT, T.R, T.YC, T.YM = HT, R, YC, YM; T.spoon(h, x)
    finally: T.HT, T.R, T.YC, T.YM = keep
NB = [14]                                                                                                   # bolts to a joint; fewer on the quadruple set, whose piece would be too big for the game's packing
def tube(h, g, x):
    hi = not U.LOD; sg = U.sg; o = V((x, 0, HT)); top = HT+R; h.lathe([(0, YB+.07), (R, YB+.07), (R, YC), (R-.018, YC), (R-.018, YC-.02)], o, Y, sg(24)); h.lathe([(R-.018, YC-.02), (R-.018, 3.0), (0, 3.0)], o, Y, sg(24), 'dark'); spoon(h, x)
    # flanged joints with their bolts, the bands between
    for y in ((-3.62, 2.72, YC) if hi else (2.72, YC)):
        h.lathe([(R-.004, y-.034), (R+.045, y-.034), (R+.045, y-.003), (R-.004, y-.003)], o, Y, sg(24)); bolts(h, o+Y*(y-.034), -Y, R+.024, NB[0], .012, .012)
        if y != YC: h.lathe([(R-.004, y+.003), (R+.045, y+.003), (R+.045, y+.034), (R-.004, y+.034)], o, Y, sg(24)); bolts(h, o+Y*(y+.034), Y, R+.024, NB[0], .012, .012)
    for y in ((2.16, 3.16) if hi else ()): h.lathe([(R-.004, y-.03), (R+.016, y-.024), (R+.016, y+.024), (R-.004, y+.03)], o, Y, 24)
    # the breech: its thick ring, the dished door, the clamps round it, the hand wheel, the hinge
    h.lathe([(R, YB+.30), (R+.016, YB+.29), (R+.038, YB+.13), (R+.038, YB+.06), (R+.014, YB+.045), (R-.03, YB+.045)], o, Y, sg(24)); h.lathe([(0, YB-.075), (.10, YB-.070), (.21, YB-.045), (.29, YB-.010), (.315, YB+.012), (R+.006, YB+.014), (R+.006, YB+.05), (0, YB+.05)], o, Y, sg(24))
    wheel(h, o+Y*(YB-.15), -Y, .15, 4); h.lathe([(0, 0), (.042, 0), (.042, .03), (.026, .04), (.026, .11), (0, .11)], o+Y*(YB-.055), -Y, sg(12))
    if hi:
        for k in range(8):
            a = 2*pi*(k+.5)/8; d = V((math.cos(a), 0, math.sin(a))); h.box((.070, .13, .040), F_(o+d*(R+.010)+Y*(YB+.035), d, Y), c=.008); h.box((.050, .085, .030), F_(o+d*(R-.035)+Y*(YB+.016), -Y, d), c=.006); hexb(h, o+d*(R+.050)+Y*(YB+.035), d, .016, .016, False)
        for z in (.11, -.11): h.box((.20, .050, .060), F_(o+V((-R+.02, YB+.045, z)), -Y, Z), c=.008)
        h.lathe([(0, -.17), (.020, -.17), (.020, .17), (0, .17)], o+V((-R-.055, YB+.03, 0)), Z, 10, 'gun')
    # the air flask that throws the torpedo out, lying along the top of the breech, its pipe and valve
    f = V((x, 0, top+.135)); h.lathe([(0, -4.02), (.055, -4.01), (.095, -3.96), (.110, -3.90), (.110, -3.16), (.095, -3.10), (.055, -3.05), (0, -3.04)], f, Y, sg(18)); [h.bar([V((x+.118*math.cos(a), y, f.z+.118*math.sin(a))) for a in [pi*i/8 for i in range(9)]], lambda i: V((math.cos(pi*i/8), 0, math.sin(pi*i/8))), .045, .010) for y in (-3.80, -3.26) if hi]; [h.box((.20, .07, .09), F_((x, y, top-.02), Z, Y), c=.01 if hi else 0) for y in (-3.80, -3.26)]
    h.lathe([(0, 0), (.045, 0), (.045, .05), (.060, .055), (.060, .085), (.030, .09), (.030, .12), (0, .125)], (x, -3.96, f.z+.09), Z, sg(12), 'dark'); line(h, [(x, -4.0, f.z), (x+.02, -4.10, f.z-.01), (x+.08, -4.14, top+.02), (x+.12, -4.10, top-.05)], .020)
    # the guide rib along the crown from the shield to the lip, the stop's casing before the flange
    h.bar([V((x, YF-.05, top-.006)), V((x, YC-.04, top-.006))], Z, .12, .022); h.bar([V((x, YF-.05, top+.014)), V((x, YC-.04, top+.014))], Z, .060, .036); h.bar([V((x, YC+.02, top-.004)), V((x, YM-.07, top-.004))], Z, .070, .030); hi and [h.rivets([V((x+e*.046, YF+.10, top+.016)), V((x+e*.046, YC-.08, top+.016))], Z, .16, .012) for e in (-1, 1)]
    case(h, (x-.085, 2.28, top), (x+.085, 2.60, top+.13), bolted=Z); hi and [h.lathe([(0, 0), (.034, 0), (.034, .018), (.018, .022), (.018, .05), (0, .052)], (x+e*.085, 2.44, top+.065), X*e, 12, 'dark') for e in (-1, 1)]
    # the torpedo lying in it, its nose plain and round
    g.lathe([(0, 3.02), (.300, 3.02), (.300, 3.36), (.292, 3.62), (.262, 3.86), (.212, 4.04), (.140, 4.17), (.070, 4.225), (0, 4.24)] if hi else [(0, 3.02), (.30, 3.02), (.292, 3.6), (.21, 4.04), (0, 4.24)], o, Y, sg(24), 'gun'); hi and g.lathe([(.3005, 3.26), (.3025, 3.264), (.3025, 3.276), (.3005, 3.28)], o, Y, 24, 'gun')
ZK, ZT = 1.47, 2.30                                                                                       # the knuckle over the tubes, the roof
SL = 1.10                                                                                                 # how far the front falls back between them
def front(z): return YF if z <= ZK else YF-SL*(z-ZK)/(ZT-ZK)
def outline(W, z, i, rf=.55, rr=.32):
    """Her shield's plan at z, drawn in by i: round corners ahead, tighter ones behind."""
    k = 7 if not U.LOD else 3; yf = front(z)-i; yr = YR+i+max(0, z-ZK)*.10; w = W-i-max(0, z-ZK)*.06; rf -= i; rr -= i*.8; C = ((w-rf, yf-rf, rf, 0), (-w+rf, yf-rf, rf, pi/2), (-w+rr, yr+rr, rr, pi), (w-rr, yr+rr, rr, 1.5*pi)); return [V((cx+r*math.cos(t), cy+r*math.sin(t), z)) for cx, cy, r, a in C for t in [a+pi/2*j/k for j in range(k+1)]]
def mount(n, S):
    hi = not U.LOD; NB[0] = 14 if n < 4 else 6; sg = U.sg; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); LN = [(i-(n-1)/2)*D for i in range(n)]; xo = LN[-1]; W = xo+.655; q_ = 60 if hi else 24
    # --- the ring on deck, the turntable, the two girders under the tubes, the saddles athwart
    rb = min(1.50, W-.14); base.lathe([(rb-.50, 0), (rb, 0), (rb, .035), (rb-.03, .045), (rb-.10, .050), (rb-.13, .09), (rb-.14, .20), (rb-.10, .215), (rb-.10, .25), (rb-.50, .25)], (0, 0, 0), Z, q_); hi and bolts(base, (0, 0, .045), Z, rb-.055, 28, .018, .018)
    h.lathe([(rb-.55, .258), (rb-.06, .258), (rb-.06, .305), (rb-.09, .315), (rb-.16, .32), (rb-.16, .40), (rb-.55, .40)], (0, 0, 0), Z, q_); teeth(h, (0, 0, .262), Z, rb-.045, .036, 90, .016)
    for q in (-1, 1): x = q*min(rb-.34, xo); [cub(h, (x-a, -3.55, z0), (x+a, 3.10, z1), c=.008) for a, z0, z1 in ((.085, .38, .41), (.012, .40, HT-R-.02), (.085, HT-R-.045, HT-R-.015))]; hi and [h.plate([V((x-.08, y, .41)), V((x+.08, y, .41)), V((x+.08, y, HT-R-.045)), V((x-.08, y, HT-R-.045))], Y, .012) for y in (-3.5, -3.1, 2.2, 2.65, 3.05)]
    for y in (-3.40, -3.02, 2.10, 2.94):
        up = [(-xo-R-.040, HT+.06)]; [up.extend([(x+(R+.003)*math.cos(a), HT+(R+.003)*math.sin(a)) for a in [lerp(pi, 2*pi, j/(12 if hi else 6)) for j in range(13 if hi else 7)]]) for x in LN]; up += [(xo+R+.040, HT+.06), (xo+R+.040, HT-.16), (xo+.10, HT-R-.10), (-xo-.10, HT-R-.10), (-xo-R-.040, HT-.16)]; h.plate([V((x, y+.03, z)) for x, z in up], Y, .06)
        for i in range(n-1): x = (LN[i]+LN[i+1])/2; G = D/2-R+.03; h.plate([V((x+a, y+.022, HT+z)) for a, z in ((-G-.03, .19), (G+.03, .19), (G-.01, .0), (-G+.01, .0))], Y, .044); hi and [hexb(h, V((x+a, y+.022, HT+z)), Y, .014, .012, False) for a in (-.04, .04) for z in (.05, .14)]
    for x in LN: tube(h, g, x)
    # --- the shield: foot, flanks, the knuckle over the tubes, the front falling back to the roof, its edge rolled
    Z_ = [.30, ZK, ZT-.09]; L = [outline(W, z, 0) for z in Z_]+[outline(W, ZT-.09+.09*math.sin(a), .09*(1-math.cos(a))) for a in [pi/2*i/(4 if hi else 2) for i in range(1, 5 if hi else 3)]]; loft(h, L)
    face = V((0, ZT-ZK, SL)).normalized(); F0 = lambda x, z: F_((x, front(z), z), face, Z); w_ = lambda z: W-max(0, z-ZK)*.06; nq = lambda q: X*q
    foot = outline(W+.014, .30, 0); h.bar([p+Z*.035 for p in foot+[foot[0]]], lambda i: (foot[(i+1) % len(foot)]-foot[i-1 if i % len(foot) else -2]).cross(Z), .07, .014, cap=False)
    if hi:
        for z, r in ((.335, .012), (ZK-.045, .012), (ZT-.15, .012)):
            P = outline(W+(.026 if z < .4 else .001), z, 0); P.append(P[0]); Q = resample(P, .145); m = len(Q)
            for i, p in enumerate(Q[:-1]): t = Q[(i+1) % (m-1)]-Q[i-1 if i else m-2]; nn = t.cross(Z).normalized(); nn = (nn+Z*.9*max(0, nn.y)) .normalized() if z > ZK else nn; h.rivet(p, nn, r)
        kn = [p+(Z*.004) for p in outline(W+.006, ZK+.004, 0)]; h.tube(kn, .014, 5, closed=True)
    # collars where the tubes come through her front and her rear
    for x in LN:
        for y, s in ((YF, 1), (YR, -1)): h.lathe([(R-.004, 0), (R+.052, 0), (R+.044, .020), (R+.020, .024), (R+.014, .060), (R-.004, .062)], (x, y-.002*s, HT), Y*s, sg(28)); bolts(h, V((x, y+.020*s, HT)), Y*s, R+.034, NB[0]+2, .009, .008)
    # the three men's ports in the slope under their brows: frame, glass, the lid on its hinge thrown up
    for x, w in ((0, .40), (-.62, .36), (.62, .36)):
        z = 1.93; F = F0(x, z); h.box((w, .30, .055), F, c=.014 if hi else 0); h.box((w*.72, .17, .008), F @ Matrix.Translation(V((0, -.01, .054))), 'glass'); h.box((w+.07, .03, .17), F @ Matrix.Translation(V((0, .17, -.01))), c=.006 if hi else 0); h.lathe([(0, -w*.4), (.013, -w*.4), (.013, w*.4), (0, w*.4)], F @ V((0, .145, .068)), X, sg(8), 'dark'); hi and [hexb(h, F @ V((a*w*.43, b*.125, .055)), face, .010, .008, False) for a in (-1, 0, 1) for b in (-1, 1)]
    hi and [steps(h, V((x, front(1.52), 1.52)), V((x, front(2.24), 2.24)), face, w=.26, step=.24, off=.08) for x in (-.31, .31)]
    # flanks: a sliding door aft, the rungs, the hand rail, round ports, seams between the plates, eyes at the foot
    for q in (-1, 1):
        N = X*q; p = lambda y, z, o=0: V((q*(w_(z)+o), y, z)); F = F_(p(-1.72, .98), N, Z); h.box((.70, 1.24, .034), F @ Matrix.Translation(V((0, 0, .016))), c=.02 if hi else 0); h.box((.58, 1.10, .020), F @ Matrix.Translation(V((0, 0, .046))), c=.012 if hi else 0); [cub(h, p(-2.14, z-.022, -.004), p(-.66, z+.022, .062), c=.006) for z in (.345, 1.63)]; grab(h, F @ Matrix.Translation(V((-q*.24, .02, .064))) @ Matrix.Rotation(pi/2, 4, 'Z'), .22, .055, .011)
        steps(h, p(.32, .40), p(.32, 2.15), N, w=.32, step=.27, off=.09); hi and [h.tube([p(y, 1.58, .06) for y in (1.12, .62)], .011, 6, 'rail')]+[h.tube([p(y, 1.58, -.005), p(y, 1.58, .06)], .010, 5, 'rail') for y in (1.12, .62)]
        for y, z, r in ((-.32, 1.74, .125), (-2.38, 1.74, .11)): c = p(y, z); h.lathe([(r+.035, 0), (r+.035, .022), (r+.010, .032), (r, .032), (r, .012), (0, .012)], c, N, sg(24)); h.lathe([(0, .013), (r-.004, .013), (r-.006, .016), (0, .017)], c, N, sg(20), 'glass'); bolts(h, c+N*.028, N, r+.020, 8, .008, .007); hi and h.bar([c+N*.03+(Y*math.cos(a)+Z*math.sin(a))*(r+.055) for a in [pi*(.12+.76*i/8) for i in range(9)]], N, .016, .035)
        for y in (.72, -1.10): seam(h, p(y, .40), p(y, 1.44), N, .011); seam(h, p(y, 1.50), p(y, 2.19), N, .011); hi and [h.rivets([p(y+e, .44, .001), p(y+e, 1.40, .001)], N, .13, .010) for e in (-.045, .045)]
        [lug(h, p(y, .48), N, .04, .05) for y in (1.1, -2.3)]; h.tube([p(y, z, .035) for y, z in ((1.25, .62), (-.55, .62))], .016, 7 if hi else 3, 'dark'); hi and [h.bar([p(y, .60, .0), p(y, .64, .0)], N, .05, .056) for y in (1.15, .55, -.05, -.50)]
        # the roof's rail on its stanchions, a little in from the edge
        yf = front(ZT)-.30; E = [V((q*.10, yf, ZT)), V((q*(W-.34), yf, ZT)), V((q*(W-.20), yf-.16, ZT)), V((q*(W-.20), YR+.50, ZT)), V((q*(W-.34), YR+.33, ZT)), V((q*.10, YR+.33, ZT))]; h.tube([e+Z*.30 for e in E], .014, 7 if hi else 3, 'rail'); [h.tube([e-Z*.004, e+Z*.30], .012, 6 if hi else 3, 'rail', cap=False) for e in resample(E, .62)]; hi and [h.lathe([(0, 0), (.034, 0), (.034, .012), (0, .016)], e, Z, 8) for e in resample(E, .62)]
        for x, y, r in ((W-.56, .28, .10), (W-.52, -1.02, .12), (W-.56, -2.10, .10)): cowl(h, V((q*x, y, ZT)), r, .16)
        eye(h, (q*(W-.10-.2), -.42, ZT), Z, Y, .045)
    # roof: the captain's low cupola with slits all round, hatches, the joints
    c = V((0, .18, ZT)); h.lathe([(.36, -.02), (.36, .03), (.32, .04), (.32, .25), (.345, .26), (.345, .285), (.30, .32), (.12, .365), (0, .37)], c, Z, sg(36)); hi and bolts(h, c+Z*.03, Z, .34, 14, .009, .008)
    for k in range(5): a = pi/2+(k-2)*.62; d = V((math.cos(a), math.sin(a), 0)); F = F_(c+d*.316+Z*.165, d, Z); h.box((.17, .085, .020), F, c=.006 if hi else 0); h.box((.135, .050, .005), F @ Matrix.Translation(V((0, 0, .020))), 'glass')
    hatch(h, (0, -.78, ZT), .60, .60); hatch(h, (0, -1.95, ZT), .60, .60)
    for y in (-.32, -1.38): seam(h, (-W+.12, y, ZT), (W-.12, y, ZT), Z, .011); hi and [h.rivets([V((-W+.20, y+e, ZT)), V((W-.20, y+e, ZT))], Z, .15, .010) for e in (-.05, .05)]
    # her rear: a door between the tubes' breeches and the roof, a bar step, pipes running down
    F = F_((0, YR+.045, 1.86), -Y, Z); h.box((.86, .56, .05), F @ Matrix.Translation(V((0, 0, -.01))), c=.02 if hi else 0); h.box((.74, .44, .018), F @ Matrix.Translation(V((0, 0, .038))), c=.01 if hi else 0); grab(h, F @ Matrix.Translation(V((0, -.10, .055))), .22, .05, .010); hi and [h.lathe([(0, -.07), (.016, -.07), (.016, .07), (0, .07)], F @ V((e*.27, .25, .046)), X, 8, 'dark') for e in (-1, 1)]
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g], spec=S, trunnion=T0, muzzles=[V((x, YM, HT)) for x in LN], tips=[(f'Muzzle_Tip_0{i+1}', V((x, YM, HT)), 'Elev_Group') for i, x in enumerate(LN)], soot=(40, 50))
def build(): return mount(4, SPEC)
