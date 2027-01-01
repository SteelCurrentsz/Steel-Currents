"""21-inch quintuple torpedo tubes of the United States Navy's destroyers: the Mark 15 with its round blast hood, and (tubes21o.py) the open
Mark 14. Off the Bureau of Ordnance's picture of the Mark 14, the pair aboard USS Kidd, the mount of USS Foote at Fredericksburg and a
photograph into the mouths of USS Stevens'. The outside only, for the game: barrels are plain pipes, torpedoes plain solids."""
from mountkit import *
import mountkit as U
from bofors import cub, drum, pipe, hbar, X, Y, Z
from gunhouse127 import grab
def bolt(p, at, n, r=.012, h=.012, mat='paint'): U.LOD or p.rivet(V(at)+V(n).normalized()*.003, n, r*1.1)                 # domes, not hexagons: a bank has some eight hundred
def bolts(p, o, n, r, k, s=.012, h=.011, a0=0, mat='paint'):
    n = V(n).normalized(); u = n.orthogonal().normalized(); w = n.cross(u); [bolt(p, V(o)+u*r*math.cos(a0+2*pi*i/k)+w*r*math.sin(a0+2*pi*i/k), n, s) for i in range(k)]
HT, R, D = 1.06, .286, .70; LANES = [(i-2)*D for i in range(5)]; YB, YA, YR, YC, YM = -4.05, -.75, .45, 1.55, 4.35          # breech, after flange, saddle ring, spoon joint, lip
SPEC = dict(name='21-inch quintuple torpedo tubes, Mark 15', category='Torpedo tubes', caliber_mm=533, bore_length_m=8.4, barrel_count=5, spacing=D, trunnion=(0, 0, HT), muzzle=YM, recoil=0, elev=(0, 0), traverse=(-180, 180),
            view=1.0, centre=(0, .05, 1.15), ortho=11.0, side=(0, .1, .35), hero=(-7.4, 10.6, 3.9), hero2=(5.6, 11.4, .55), rear=(-6.2, -8.8, 4.6), show=0, check_elev=True, clear_r=0, gap=.004, mz=1.4, train_check=True)
S = SPEC; T0 = V(S['trunnion'])
def ringy(p, x, r, y0, y1, mat='paint', r0=None): p.lathe([(r0 or R-.004, y0), (r, y0), (r, y1), (r0 or R-.004, y1)], (x, 0, HT), Y, U.sg(20), mat)
def wheel(p, c, ax, r, w=.012, spokes=3, a0=.4):
    ax = V(ax).normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u); k = U.sg(20); c = V(c); p.tube([c+(u*math.cos(t)+v*math.sin(t))*r for t in [2*pi*i/k for i in range(k)]], w, 6 if not U.LOD else 3, 'gun', closed=True); p.lathe([(0, -.02), (r*.2, -.02), (r*.2, .018), (0, .02)], c, ax, U.sg(10))
    for i in range(spokes): t = a0+2*pi*i/spokes; d = u*math.cos(t)+v*math.sin(t); p.bar([c+d*r*.15, c+d*r*.97], ax, r*.15, .010)
def spoon(h, x):
    """The upper part of the tube run on past its mouth, its lower edges rising to a rounded lip."""
    TT = [0, .008, .025, .055, .09, .14, .21, .30, .40, .50, .60, .70, .79, .87, .92, .955, .98, .993, 1] if not U.LOD else [0, .15, .4, .7, .92, 1]; n, m = len(TT)-1, 14 if not U.LOD else 8; L = YM-YC; th = .013; V_, F = [], []; k = m+1
    for ri in (R, R-th):
        for i in range(n+1):
            t = TT[i]; y = YC+L*t; e = max(0, (t-.90)/.10); A = math.acos(max(-1, min(1, -1+1.52*t)))*.999*(1-.62*(1-math.sqrt(max(0, 1-e*e))))
            for j in range(k): a = -A+2*A*j/m; V_.append((x+ri*math.sin(a), y, HT+ri*math.cos(a)))
    q = k*(n+1); f = lambda s, i, j: s*q+i*k+j
    for i in range(n):
        for j in range(m): F += [(f(0, i, j), f(0, i+1, j), f(0, i+1, j+1), f(0, i, j+1)), (f(1, i, j), f(1, i, j+1), f(1, i+1, j+1), f(1, i+1, j))]
        F += [(f(0, i, 0), f(1, i, 0), f(1, i+1, 0), f(0, i+1, 0)), (f(0, i, m), f(0, i+1, m), f(1, i+1, m), f(1, i, m))]
    for j in range(m): F += [(f(0, n, j), f(1, n, j), f(1, n, j+1), f(0, n, j+1)), (f(0, 0, j), f(0, 0, j+1), f(1, 0, j+1), f(1, 0, j))]
    h.add(V_, F)
    if not U.LOD:                                            # a doubling strip along each edge, riveted
        for j, s in ((0, -1), (m, 1)):
            E = [V(V_[f(0, i, j)]) for i in range(1, n-3)]; h.bar([p+V((p.x-x, 0, p.z-HT)).normalized()*.001 for p in E], lambda i, E=E: V((E[i].x-x, 0, E[i].z-HT)), .036, .006); h.rivets([p+V((p.x-x, 0, p.z-HT)).normalized()*.007 for p in E], lambda p: V((p.x-x, 0, p.z-HT)), .24, .012)
def tube(h, g, x, i):
    """One barrel with what is on it; its torpedo goes to g."""
    hi = not U.LOD; sg = U.sg; o = V((x, 0, HT)); top = HT+R
    h.lathe([(0, YB+.07), (R, YB+.07), (R, YC), (R-.016, YC), (R-.016, YC-.02)], o, Y, sg(20)); h.lathe([(R-.016, YC-.02), (R-.016, 1.17), (0, 1.17)], o, Y, sg(20), 'dark'); spoon(h, x)
    for y in (YA, YC): ringy(h, x, R+.040, y-.028, y-.002); ringy(h, x, R+.040, y+.002, y+.028) if y == YA else None; bolts(h, o+Y*(y-.028), -Y, R+.020, 12, .012, .012); bolts(h, o+Y*(y+(.028 if y == YA else -.002)), Y, R+.020, 12, .012, .012) if y == YA else None
    hi and ringy(h, x, R+.026, YR-.022, YR+.022); ringy(h, x, R+.016, -2.62, -2.56) if hi else None
    # the breech ring, its dished door, the dogs with their levers, the hinge and the latch
    h.lathe([(R, YB+.24), (R+.014, YB+.235), (R+.030, YB+.10), (R+.030, YB+.05), (R+.012, YB+.040), (R-.03, YB+.040)], o, Y, sg(20)); h.lathe([(0, YB-.050), (.10, YB-.047), (.20, YB-.030), (.262, YB-.004), (.268, YB+.010), (R+.004, YB+.012), (R+.004, YB+.045), (0, YB+.045)], o, Y, sg(20))
    if hi:
        h.lathe([(0, -.012), (.05, -.012), (.05, 0), (0, 0)], o+Y*(YB-.046), Y, 14); holds = lambda a, r: o+V((r*math.cos(a), YB, r*math.sin(a)))
        for a in (35, 85, 135, 205, 275, 325):
            a = math.radians(a); d = V((math.cos(a), 0, math.sin(a))); t = V((-d.z, 0, d.x)); c = o+d*(R+.012)+Y*(YB+.02); h.box((.075, .045, .050), frame(c-Y*(-.02)+d*.012, d, Y), c=.006); h.lathe([(0, -.045), (.013, -.045), (.013, .045), (0, .045)], c+d*.040-Y*.012, t, 8); h.bar([c+d*.040-Y*.012, c+d*.020-Y*.060, c-d*.055-Y*.070], t if False else -Y, .034, .020); h.tube([c+d*.040-Y*.030, c+d*.055-Y*.115, c+d*.045-Y*.20], .0105, 6, 'gun'); h.lathe([(0, 0), (.015, .004), (.015, .05), (0, .055)], c+d*.045-Y*.195, -Y, 7, 'dark')
        for z in (.10, -.10): cub(h, o+V((-R-.055, YB-.005, z-.03)), o+V((-R*.62, YB+.055, z+.03)), c=.006)
        h.lathe([(0, -.15), (.017, -.15), (.017, .15), (0, .15)], o+V((-R-.060, YB+.025, 0)), Z, 9, 'gun'); grab(h, frame(o+V((.06, YB-.045, .02)), -Y, X), .16, .05, .009, 5)
    # the rib along the top that holds the torpedo's guide stud, its rivets, the rod and clips beside it
    h.bar([V((x, YB+.22, top-.006)), V((x, YC-.04, top-.006))], Z, .115, .020); h.bar([V((x, YB+.22, top+.012)), V((x, YC-.04, top+.012))], Z, .058, .034); h.bar([V((x, YC+.02, top-.004)), V((x, YM-.10, top-.004))], Z, .105, .014); h.bar([V((x, YC+.02, top+.008)), V((x, YM-.05, top+.008))], Z, .040, .032)
    for e in (-1, 1): h.rivets([V((x+e*.044, YB+.28, top+.013)), V((x+e*.044, YC-.08, top+.013))], Z, .21, .012); h.rivets([V((x+e*.040, YC+.08, top+.010)), V((x+e*.040, YM-.16, top+.010))], Z, .24, .012)
    if hi: h.lathe([(0, 0), (.02, 0), (.02, .02), (.013, .03), (0, .034)], V((x, YM-.075, top+.038)), Z, 8); [h.lathe([(0, 0), (.05, 0), (.05, .02), (.035, .026), (0, .026)], V((x+.0, y, HT-R-.004)), -Z, 10) for y in (-3.0, 1.1)]
    # the pinned joint over the spoon's flange
    for e in (-1, 1): h.plate([V((x+e*.075+.011, YC+y, top+z)) for y, z in ((-.13, .0), (.13, .0), (.10, .06), (.05, .105), (-.05, .105), (-.10, .06))], X, .022)
    h.lathe([(0, -.115), (.026, -.115), (.026, .115), (0, .115)], (x, YC, top+.066), X, sg(10), 'gun'); hi and [h.lathe([(.030, a), (.038, a+.004), (.038, a+.018), (.030, a+.022)], (x, YC, top+.066), X, 10, 'gun') for a in (-.055, -.022, .011, .044-.011)]
    # the stop mechanism: a slant-topped casing astride the rib over the saddle
    P = [V((x+.072, YR+y, top+z)) for y, z in ((-.42, .02), (.02, .02), (.02, .12), (-.02, .165), (-.20, .165), (-.27, .075), (-.42, .060))]; h.plate(P, X, .144)
    if hi:
        for e in (-1, 1): [bolt(h, V((x+e*.072, YR+y, top+z)), (e, 0, 0), .010, .008) for y, z in ((-.38, .042), (-.24, .045), (-.02, .05), (-.02, .125), (-.17, .14))]; h.lathe([(0, 0), (.032, 0), (.032, .014), (.016, .018), (.016, .035), (0, .036)], V((x+e*.072, YR-.10, top+.095)), (e, 0, 0), 12, 'dark')
        h.lathe([(0, 0), (.011, 0), (.011, .16), (.017, .165), (.017, .20), (0, .205)], V((x+.03, YR+.02, top+.12)), (0, .9, .5), 8, 'gun')
    # the firing chamber: a flanged pot standing on the barrel, its elbow bent over aft, the firing valve on the end
    c = V((x, YB+.62, HT+R-.05)); h.lathe([(.125, 0), (.125, .085), (.155, .09), (.155, .112), (.155, .116), (.155, .138), (.118, .142), (.118, .20), (.108, .235)], c, Z, sg(16)); bolts(h, c+Z*.138, Z, .137, 10, .011, .012); e_ = [c+Z*.225, c+V((0, -.012, .275)), c+V((0, -.055, .315)), c+V((0, -.12, .325)), c+V((0, -.30, .325))]; h.tube(e_ if hi else e_[::2], .078 if hi else .08, sg(14)); h.lathe([(0, -.07), (.07, -.055), (.10, -.01), (.108, .02), (.10, .05), (0, .055)], c+Z*.235, Z, sg(16)) if hi else None
    b = c+V((0, -.29, .325)); h.lathe([(.078, 0), (.094, .002), (.094, .022), (.064, .026), (.064, .14), (.074, .144), (.074, .17), (.04, .176), (.04, .21), (0, .212)], b, -Y, sg(14)); hi and [bolts(h, b-Y*.022, -Y, .080, 6, .008, .008), h.tube([b+V((.04, -.16, 0)), b+V((.10, -.18, -.03)), b+V((.12, -.10, -.18)), b+V((.13, .02, -.33))], .008, 5, 'gun'), h.tube([b+V((-.05, -.10, .03)), b+V((-.12, -.12, .05)), b+V((-.13, -.12, .13))], .009, 5, 'gun')]
    # the torpedo lying in it
    g.lathe([(0, 1.25), (.257, 1.25), (.257, 2.42), (.255, 2.60), (.246, 2.76), (.222, 2.90), (.185, 3.01), (.135, 3.085), (.075, 3.125), (0, 3.14)] if hi else [(0, 1.25), (.255, 1.25), (.255, 2.5), (.222, 2.9), (.12, 3.1), (0, 3.14)], o, Y, sg(24), 'gun'); hi and g.lathe([(.2572, 1.92), (.2585, 1.923), (.2585, 1.937), (.2572, 1.94)], o, Y, 24, 'gun')
def mount(hood=True):
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); hi = not U.LOD; sg = U.sg; W = 2*D+R; xo = LANES[-1]; top = HT+R
    # --- the stand on deck and the ring that turns on it
    n = 48 if hi else 22; base.lathe([(.80, 0), (1.20, 0), (1.20, .030), (1.185, .040), (1.06, .044), (1.035, .075), (1.02, .20), (1.045, .215), (1.09, .220), (1.09, .275), (1.075, .285), (.80, .285)], (0, 0, 0), Z, n)
    if hi:
        for k in range(24): a = 2*pi*(k+.5)/24; d = V((math.cos(a), math.sin(a), 0)); bolt(base, d*1.135+Z*.041, Z, .022, .022); t = V((-d.y, d.x, 0)); (k % 2 == 0) and base.plate([d*1.03+t*.010+Z*.042, d*1.16+t*.010+Z*.042, d*1.055+t*.010+Z*.21, d*1.03+t*.010+Z*.21], t, .020)
    h.lathe([(.70, .292), (1.10, .292), (1.10, .335), (1.075, .345), (1.00, .350), (.98, .40), (.94, .47), (.70, .49)], (0, 0, 0), Z, n); hi and bolts(h, (0, 0, .345), Z, 1.045, 20, .014, .013)
    # the training circle's clamp shoes and the pinion's guard
    for a in (25, 155, 205, 335): a = math.radians(a); F = frame(V((math.cos(a)*1.085, math.sin(a)*1.085, .322)), (math.cos(a), math.sin(a), 0)); h.box((.20, .046, .045), F, c=.008); hi and [h.box((.030, .13, .02), F @ Matrix.Translation(V((e, 0, .045))), c=.004) for e in (-.06, 0, .06)]
    # --- the saddle: a box casting hollowed for the five barrels, two webs across, a keel plate under them
    for y0, y1 in ((YA+.03, YA+.11), (YR-.11, YR-.03), (-.20, -.12)):
        up = [(-xo-R-.030, HT+.02)]
        for x in LANES: up += [(x+(R+.004)*math.cos(a), HT+(R+.004)*math.sin(a)) for a in [lerp(pi, 2*pi, j/(12 if hi else 6)) for j in range(13 if hi else 7)]]
        up += [(xo+R+.030, HT+.02)]; low = [(xo+R+.030, HT-.12), (xo+.10, HT-R-.14), (1.02, .50), (.92, .44), (-.92, .44), (-1.02, .50), (-xo-.10, HT-R-.14), (-xo-R-.030, HT-.12)]; h.plate([V((x, y1, z)) for x, z in up+low], Y, y1-y0)
    for q in (-1, 1): h.plate([V((q*x, YA+.10, z)) for x, z in ((1.02, .52), (xo+.10, HT-R-.12), (xo+.10, HT-R-.145), (1.02, .485))], -Y, 0.001) if False else h.bar([V((q*1.00, -.15, .487)), V((q*(xo+.10), -.15, HT-R-.146))], (q*.45, 0, -.9), YR-YA-.10, .014)
    h.plate([V((x, y, .455)) for x, y in ((-.95, YA+.05), (.95, YA+.05), (.95, YR-.05), (-.95, YR-.05))], Z, .02)
    # ties between the barrels at each flange, bolted ears
    for i in range(len(LANES)-1):
        x = (LANES[i]+LANES[i+1])/2; g0 = D/2-R+.012
        for y, z0, z1 in ((YA, -.10, .15), (YR, -.02, .17), (YC-.015, -.16, .16)): h.plate([V((x+a, y+.016, HT+z)) for a, z in ((-g0-.02, z1), (g0+.02, z1), (g0, z0), (-g0, z0))], Y, .032); hi and [bolt(h, V((x+a, y+.016, HT+z)), Y, .012, .010) for a in (-.032, .032) for z in (z0+.05, z1-.045)]
        h.bar([V((x, -3.38, HT+.05)), V((x, -3.26, HT+.05))], Z, 2*g0, .02)
    for i, x in enumerate(LANES): tube(h, g, x, i)
    # --- along both sides: the rod in its clips from breech to spoon, the hand rail under the saddle, wing plates at the spoon flange
    for q in (-1, 1):
        a = math.radians(52); d = V((q*math.cos(a), 0, math.sin(a))); o = V((q*xo, 0, HT)); P = [o+d*(R+.052)+Y*y for y in (YB+.12, YM-.55)]; h.tube(P, .017, 8 if hi else 4, 'rail')
        for y in (-3.75, -2.9, -2.0, -1.1, -.25, .85, 1.75, 2.55, 3.35): h.bar([o+d*(R-.002)+Y*y, o+d*(R+.070)+Y*y], Y, .040, .018) if hi else None
        h.tube([V((q*(xo+.18), YA+.02, HT-.27)), V((q*(xo+R+.16), YA+.10, HT-.36)), V((q*(xo+R+.18), -.10, HT-.38)), V((q*(xo+R+.16), YR-.05, HT-.36)), V((q*(xo+.18), YR+.02, HT-.27))], .021, 8 if hi else 4, 'rail')
        for y in (1.0, -3.55): m = V((q*xo, y, HT-R)); hi and [h.plate([m+V((e*.045+.007, a_, b)) for a_, b in ((-.06, .03), (.06, .03), (.035, -.075), (-.035, -.075))], X, .014) for e in (-1, 1)]; h.lathe([(0, -.036), (.040, -.036), (.040, .036), (0, .036)], m-Z*.055, X, sg(12), 'dark')
    # --- the power drive hung under the port barrel, abaft the stand: gear box, ribbed motor, the little pump box behind; hand brake cable
    x = -xo+.02; cub(h, (x-.24, -1.62, .36), (x+.22, -1.02, HT-R-.06), c=.025); [h.plate([V((x+a+.02, y, z)) for y, z in ((-1.16+b, HT-R-.07), (-1.02+b, HT-R-.07), (-1.0+b, HT-R*.72), (-1.18+b, HT-R*.72))], X, .04) for a in (-.17, .13) for b in (0, -.40)]
    m = V((x, -1.62, .56)); h.lathe([(0, 0), (.17, 0), (.17, .03), (.135, .036), (.135, .36), (.155, .366), (.155, .40), (.10, .43), (0, .435)], m, -Y, sg(20)); hi and [h.lathe([(.134, a), (.158, a+.004), (.158, a+.014), (.134, a+.018)], m, -Y, 20, 'gun') for a in [.06+.034*k for k in range(9)]]; cub(h, (x-.10, -2.32, .42), (x+.11, -2.05, .70), c=.015); h.lathe([(0, 0), (.04, 0), (.04, .07), (.025, .08), (0, .08)], (x, -2.19, .42), -Z, sg(12))
    hi and [bolt(h, V((x-.24, y, z)), -X, .013, .012) for y in (-1.57, -1.32, -1.07) for z in (.41, .66)]; True and pipe(h, [(x+.1, -2.1, .68), (x+.30, -1.9, .70), (x+.45, -1.4, .66), (x+.6, -.95, .56)], .018)
    # --- across the barrels: the shafts that set all five torpedoes at once, a geared box on each barrel
    for y, z, r in ((-.93, .085, .016), (-3.02, .075, .014)): h.lathe([(0, -xo-.16), (r, -xo-.16), (r, xo+.16), (0, xo+.16)], (0, y, top+z), X, 8 if hi else 4, 'gun')
    for x in LANES:
        cub(h, (x-.085, -1.00, top+.0), (x+.085, -.86, top+.125), c=.012); h.lathe([(0, 0), (.052, 0), (.052, .03), (.03, .036), (.03, .065), (0, .068)], (x-.01, -.93, top+.125), Z, sg(12)); cub(h, (x-.06, -3.08, top), (x+.06, -2.96, top+.11), c=.010)
        if hi: [bolt(h, V((x+a, b, top+.125)), Z, .009, .008) for a in (-.07, .07) for b in (-.985, -.875)]; h.lathe([(0, 0), (.045, 0), (.045, .02), (0, .024)], (x+.115, -.70, top-.045), (.55, 0, .83), 12, 'dark'); h.lathe([(0, 0), (.038, 0), (.038, .05), (.05, .054), (.05, .075), (0, .08)], (x-.12, -.52, top-.05), (-.5, 0, .86), 12)
    if hi:
        for q in (-1, 1): h.tube([V((q*(xo+.16), -.93, top+.085)), V((q*(xo+.20), -.93, top+.085)), V((q*(xo+.20), -.93, top+.19))], .010, 6, 'gun')
    (blast if hood else station)(h, top)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g], spec=S, trunnion=T0, muzzles=[V((x, YM, HT)) for x in LANES], tips=[(f'Muzzle_Tip_0{i+1}', V((x, YM, HT)), 'Elev_Group') for i, x in enumerate(LANES)], soot=(40, 50))
def blast(h, top):
    """The Mark 15's round hood over the men, off USS Foote's: lapped plates, a cone of a roof with its hand rail."""
    hi = not U.LOD; sg = U.sg; c = V((0, -1.98, 0)); r = 1.06; z0, z1 = top+.040, top+1.52; n = 48 if hi else 22; pr = [(0, z0), (r+.02, z0), (r+.02, z0+.045), (r, z0+.05)]; k = 7
    for i in range(1, k): z = lerp(z0, z1-.10, i/k); pr += [(r, z-.012), (r+.007, z-.010), (r+.007, z+.010), (r, z+.012)] if hi else []
    pr += [(r, z1-.12), (r+.012, z1-.118), (r+.012, z1-.02), (r+.040, z1-.012), (r+.040, z1+.012), (.16, z1+.235), (.13, z1+.245), (0, z1+.245)]; h.lathe(pr, c, Z, n)
    at = lambda a, z, o=0: c+V(((r+o)*math.cos(a), (r+o)*math.sin(a), z)); nr = lambda p: V((p.x-c.x, p.y-c.y, 0)); m = 14
    for i in range(m if hi else 0): a = 2*pi*(i+.5)/m; d = V((math.cos(a), math.sin(a), 0)); h.bar([c+d*(r+.030)+Z*(z1+.014), c+d*.19+Z*(z1+.229)], (d*.2+Z).normalized(), .024, .008)
    if hi:
        [h.rivets([at(2*pi*i/60, z, .012) for i in range(61)], nr, .14, .010) for z in (z1-.095, z1-.045)]; h.rivets([at(2*pi*i/60, z0+.025, .020) for i in range(61)], nr, .16, .011)
        for a in (.5, 2.2, 3.6, 5.4): h.bar([at(a, z0+.05), at(a, z1-.12)], nr(at(a, 0)), .050, .008); [h.rivets([at(a+e, z0+.09, .008), at(a+e, z1-.15, .008)], nr, .11, .008) for e in (-.014, .014)]
    # the ring of rail on its arched feet
    q = 32 if hi else 12; h.tube([c+V((.78*math.cos(t), .78*math.sin(t), z1+.215)) for t in [2*pi*i/q for i in range(q)]], .024, 8 if hi else 4, 'rail', closed=True)
    for i in range(8): a = 2*pi*(i+.5)/8; d = V((math.cos(a), math.sin(a), 0)); h.tube([c+d*.90+Z*(z1+.045), c+d*.86+Z*(z1+.15), c+d*.78+Z*(z1+.215), c+d*.68+Z*(z1+.17), c+d*.62+Z*(z1+.115)][::1 if hi else 2], .016, 6 if hi else 3, 'rail')
    # doors: a sliding one on either side toward the breech; ports with their lids; the mouse holes along the foot for shafts and rods
    def panel(a0, a1, zl, zh, o, t, mat='paint', arch=False):
        s = 8 if hi else 4; A = [lerp(a0, a1, i/s) for i in range(s+1)]; zt = lambda a: zh-(((a-a0)/(a1-a0)-.5)*2)**2*(zh-zl)*.35 if arch else zh; v = [at(a, z(a), oo) for oo in (o, o+t) for z in (lambda a: zl, zt) for a in A]; w = s+1; F = []
        for i in range(s): F += [(2*w+i, 2*w+i+1, 3*w+i+1, 3*w+i), (w+i, w+i+1, i+1, i), (3*w+i, 3*w+i+1, w+i+1, w+i), (i, i+1, 2*w+i+1, 2*w+i)]
        h.add(v, F+[(0, 2*w, 3*w, w), (s, w+s, 3*w+s, 2*w+s)], mat); return A
    for s_, cz in ((1, 0), (-1, pi)):
        a = -.62 if s_ > 0 else pi+.62; panel(a-.30, a+.30, z0+.16, z1-.20, .009, .018); [panel(a-.42, a+.62, z-.018, z+.018, .009, .030) for z in (z0+.13, z1-.17)]; p = at(a+.20, z0+.75, .027); hi and grab(h, frame(p, nr(p), Z), .16, .05, .010, 5)
    for a, w, z, hh in ((pi/2, .17, .98, .17), (pi/2-.72, .11, 1.00, .13), (pi/2+.72, .11, 1.00, .13), (-pi/2, .11, 1.00, .13), (0, .10, 1.0, .13), (pi, .10, 1.0, .13)):
        panel(a-w-.035, a+w+.035, z0+z-.03, z0+z+hh+.03, .009, .012); panel(a-w, a+w, z0+z, z0+z+hh, .021, .003, 'dark'); d = nr(at(a, 0)).normalized(); t = V((-d.y, d.x, 0)); p = at(a, z0+z+hh+.02, .022); L = w*r*1.75; h.plate([p-t*L/2+Z*.0, p+t*L/2, p+t*L/2+d*.12+Z*.055, p-t*L/2+d*.12+Z*.055], (Z-d*.4).normalized(), .010); hi and h.lathe([(0, -L/2), (.010, -L/2), (.010, L/2), (0, L/2)], p, t, 7)
    for x in LANES[1:4]:
        for s_ in (-1, 1): a = math.atan2(s_*math.sqrt(max(0, r*r-x*x)), x); panel(a-.062, a+.062, z0+.006, z0+.17, .021, .003, 'dark', True)
    for a in (.24, pi-.24): panel(a-.035, a+.035, z0+.28, z0+.38, .009, .003, 'dark', True)
    for a in (-1.15, -1.99): hi and [grab(h, frame(at(a, z0+z, .008), nr(at(a, 0)), Z), .26, .06, .011, 5) for z in (.30, .62, .94, 1.26)]
def station(h, top):
    """The Mark 14's open station: the trainer's bench, his wheels and indicator, the gyro setter's column beside it."""
    hi = not U.LOD; sg = U.sg; c = V((-.16, -1.55, top)); G = lambda x, y, z: c+V((x, y, z))
    h.plate([V((x, y, top+.052)) for x, y in ((-1.02, -2.55), (.98, -2.55), (.98, -1.12), (-1.02, -1.12))], Z, .012); [h.bar([V((-1.05, y, top+.032)), V((1.0, y, top+.032))], Z, .06, .012) for y in (-2.45, -1.9, -1.25)]
    drum(h, G(0, 0, .05), Z, .185, .06, seg=20, k=10); h.lathe([(.15, 0), (.15, .30), (.165, .305), (.165, .33), (.13, .34), (.115, .60), (0, .60)], G(0, 0, .11), Z, sg(16)); cub(h, G(-.17, -.15, .62), G(.17, .15, .86), c=.025); hi and [bolt(h, G(e*.17, y, z), (e, 0, 0), .010, .009) for e in (-1, 1) for y in (-.11, .11) for z in (.66, .82)]
    for q in (-1, 1): o = G(q*.17, -.02, .76); h.lathe([(0, 0), (.035, 0), (.035, .07), (.055, .075), (.19, .080), (.20, .088), (.20, .104), (.19, .110), (.05, .114), (0, .116)], o, (q, 0, 0), sg(24)); h.lathe([(0, 0), (.010, 0), (.010, .03), (.018, .034), (.020, .07), (.014, .115), (0, .118)], o+V((q*.11, -.10, .10)), (q, 0, 0), sg(10), 'dark')
    # the course indicator on its bent stalk, its faces and knobs
    h.tube(spline([G(0, .12, .80), G(0, .30, .84), G(0, .36, 1.0)], 3), .055, sg(12)); B = Matrix.Translation(G(0, .36, 1.17)) @ Matrix.Rotation(math.radians(-14), 4, 'X'); h.box((.38, .22, .34), B @ Matrix.Translation(V((0, 0, -.17))), c=.03)
    fr = B.to_3x3(); h.lathe([(.115, 0), (.125, .006), (.125, .018), (.100, .022), (.100, .012), (0, .012)], B @ V((0, -.11, .02)), fr @ -Y, sg(16)); h.lathe([(0, .0125), (.099, .0125), (.099, .010)], B @ V((0, -.11, .02)), fr @ -Y, sg(16), 'glass')
    if hi: [h.lathe([(0, 0), (.026, 0), (.026, .03), (.018, .036), (0, .036)], B @ V((e*.13, -.11, z)), fr @ -Y, 10, 'dark') for e in (-1, 1) for z in (-.11, .11)]; [h.lathe([(0, 0), (.045, 0), (.045, .018), (.030, .024), (0, .024)], B @ V((e*.19, 0, 0)), fr @ V((e, 0, 0)), 14) for e in (-1, 1)]; grab(h, B @ Matrix.Translation(V((0, 0, .17))), .16, .05, .009, 5); [h.lathe([(.011, 0), (.011, .02), (0, .02)], B @ V((x, .11, z)), fr @ Y, 6) for x in (-.15, .15) for z in (-.13, .13)]
    # the hand brake wheel on the column's face, the open sight on the box
    wheel(h, G(0, -.24, .42), -Y, .11); h.lathe([(0, 0), (.022, 0), (.022, .13), (0, .13)], G(0, -.11, .42), -Y, sg(10)); s = B @ V((0, 0, .20)); h.tube([s-fr @ Y*.22, s+fr @ Y*.24], .008, 6 if hi else 3, 'gun'); [h.tube([s+fr @ (Y*a), s+fr @ (Y*a+Z*.09)], .005, 5, 'gun') for a in (-.21, .23) if hi]
    # his bench on its two bent frames, pads for his feet
    b = G(0, -.70, .40); L = [(-.36, -.10), (-.30, -.16), (.30, -.16), (.36, -.10), (.36, .10), (.30, .16), (-.30, .16), (-.36, .10)]; T_ = [b+V((x, y, .02+y*.35)) for x, y in L]; n_ = V((0, -.35, 1)).normalized(); h.plate([p+n_*.045 for p in T_], n_, .055, 'dark'); h.plate([p-n_*.010 for p in T_], n_, .012)
    for x in (-.24, .24): h.tube([b+V((x, .10, .02)), b+V((x, .16, -.12)), b+V((x, .20, -.34))], .018, sg(8)); h.tube([b+V((x, -.10, -.05)), b+V((x, -.26, -.20)), b+V((x, -.34, -.34))], .018, sg(8)); h.bar([b+V((x, .185, -.26)), b+V((x, -.30, -.26))], X, .03, .012)
    for q in (-1, 1):
        F = Matrix.Translation(G(q*.28, .02, .13)) @ Matrix.Rotation(math.radians(38), 4, 'X'); h.box((.17, .30, .016), F); hi and [h.bar([F @ V((-.08, y, .016)), F @ V((.08, y, .016))], F.to_3x3() @ Z, .012, .007) for y in [-.13+.0325*k for k in range(9)]]; h.tube([F @ V((0, .13, 0)), G(q*.28, .13, .06)], .013, 6 if hi else 3)
    # the gyro setter's column with its crank head, the depth setter's levers in a row
    d = G(.52, -.02, .05); h.lathe([(.14, 0), (.14, .03), (.09, .05), (.065, .12), (.055, .62), (.09, .66), (.10, .70), (.10, .90), (.085, .94), (.05, .95), (.05, 1.0), (.03, 1.01), (0, 1.01)], d, Z, sg(16)); [h.tube([d+Z*.55, d+V((a*.26, b_*.2, .0))], .018, sg(8)) for a, b_ in ((1, .4), (-.7, .9))] ; h.lathe([(0, 0), (.05, 0), (.05, .06), (.03, .07), (.03, .10), (0, .10)], d+V((0, -.09, .80)), -Y, sg(12)); h.bar([d+V((0, -.19, .80)), d+V((.13, -.19, .86))], -Y, .03, .012, 'gun'); h.lathe([(0, 0), (.014, 0), (.018, .05), (.012, .09), (0, .09)], d+V((.13, -.20, .86)), -Y, 8, 'dark'); h.lathe([(0, 0), (.055, 0), (.055, .03), (0, .03)], d+V((.09, 0, .80)), X, sg(14), 'dark')
    cub(h, G(.28, -1.0, .05), G(.95, -.80, .20), c=.02)
    for k in range(5 if hi else 3): x = .34+.135*k*(1 if hi else 2); a = (.12, -.10, .05, -.16, .1)[k]; p = G(x, -.90, .20); h.bar([p, p+V((0, a, .24))], X, .03, .012, 'gun'); h.lathe([(0, 0), (.017, .01), (.017, .06), (0, .07)], p+V((0, a, .23)), V((0, a, .24)), 8, 'dark')
    cub(h, G(-.78, -.55, .05), G(-.52, -.15, .34), c=.02); hi and [h.lathe([(0, 0), (.045, 0), (.045, .02), (.035, .024), (0, .02)], G(-.65, y, .34), Z, 14, 'glass') for y in (-.45, -.26)]; pipe(h, [G(-.55, -.2, .30), G(-.40, -.10, .42), G(-.24, -.05, .52), G(-.12, -.03, .60)], .016)
    # a low guard rail round the back of the platform
    P = [G(-.86, .43-.0, .05), G(-.86, -1.0, .05), G(1.14, -1.0, .05), G(1.14, .43, .05)]; hbar(h, [p+Z*.62 for p in P], .017); [hbar(h, [p, p+Z*.62], .017) for p in P+[P[1].lerp(P[2], .5)]]
def build(): return mount(True)
