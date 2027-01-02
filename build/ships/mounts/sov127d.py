"""12.7 mm machine gun, DShK, on its naval post: shaped off two photographs (the one in the Central Museum of the Armed Forces, Moscow, by V. Yakubov, broad on; one aboard a G-5 class boat), its size off the published length. The outside only, solid throughout."""
from smallguns import *
from sovturret import *
YT, ZT = -.24, 1.24; L = 1.22
SPEC = dict(name='12.7 mm machine gun, DShK, on its post', category='Light AA', caliber_mm=12.7, bore_length_m=1.07, barrel_count=1, spacing=0, trunnion=(0, YT, ZT), muzzle=L, recoil=.02, elev=(-20, 85), traverse=(-180, 180),
            view=.8, centre=(0, .1, .8), ortho=5, side=(0, .2, .8), hero=(-3.8, 4.6, 1.9), hero2=(3.8, 4.6, 1.9), rear=(-3.8, -4.6, 2.2), show=14, check_elev=True, clear_r=0, gap=.003, mz=1.2)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3
    base.lathe([(0, 0), (.215, 0), (.215, .018), (.205, .022), (.195, .05), (.188, .055), (.060, .60), (.056, .61), (.056, .965), (0, .965)], (0, 0, 0), Z, sg(44)); hi and bolts(base, (0, 0, .018), Z, .200, 10, .010, .010); base.tube([V((0, -.187, .06)), V((0, -.0605, .595))], .004, 4)
    for z, w_ in ((.62, .045), (.86, .035)): base.lathe([(.05, z-.03), (.064, z-.03), (.064, z+.03), (.05, z+.03)], (0, 0, 0), Z, sg(32), 'dark'); base.box((w_, .05, .045), F_(V((0, .062, z)), Y, Z), 'dark', c=.004 if hi else 0)
    F = F_(V((0, .11, .62)), Y, Z); base.lathe([(0, 0), (.014, 0), (.014, .05), (0, .05)], V((0, .08, .62)), Y, 10, 'dark'); base.lathe([(0, 0), (.050, 0), (.055, .010), (.055, .022), (.046, .032), (0, .032)], V((0, .115, .62)), Y, 9, 'dark'); base.tube([V((-.06, -.03, .86)), V((-.10, -.08, .865)), V((-.13, -.17, .875))], .007, kk, 'dark')
    # the head that trains: a disc, the fork on it, the brake handles
    h.lathe([(0, .968), (.070, .968), (.084, .985), (.084, 1.005), (.078, 1.012), (.078, 1.03), (0, 1.03)], (0, 0, 0), Z, sg(40), 'gun'); h.tube([V((.0, .075, 1.0)), V((.02, .125, .99)), V((.02, .135, .90))], .008, kk, 'dark')
    for q in (-1, 1): h.plate([V((q*.078, y, z)) for y, z in ((.075, 1.025), (.075, 1.075), (-.02, 1.10), (YT+.05, ZT+.035), (YT-.035, ZT+.035), (YT-.045, ZT-.02), (-.075, 1.025))], X*q, .014, 'gun'); h.lathe([(0, 0), (.030, 0), (.030, .014), (0, .014)], T0+X*q*.078, X*q, sg(18), 'gun')
    h.box((.156, .045, .03), Matrix.Translation(V((0, .050, 1.02))), 'gun')
    w = V((.108, YT+.12, ZT-.085)); h.lathe([(0, 0), (.022, 0), (.022, .018), (0, .018)], w-X*.016, X, sg(16), 'gun'); h.lathe([(.060, 0), (.080, 0), (.080, .014), (.060, .014)], w, X, sg(32), 'gun', closed=True); [h.bar([w+X*.007, w+X*.007+V((0, math.cos(t)*.066, math.sin(t)*.066))], X, .012, .008, 'gun') for t in [2*pi*k/5 for k in range(5)]]; h.tube([w+V((.014, .05, .04)), w+V((.055, .05, .04))], .009, kk, 'dark')
    # --- what lifts: the receiver, the belt's box, the shoulder pieces, the ring sight
    bx = lambda x0, x1, y0, y1, z0, z1, m='gun', c=.004: g.box((x1-x0, y1-y0, z1-z0), Matrix.Translation(T0+V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=c if hi else 0)
    bx(-.042, .042, -.42, .12, -.045, .035); bx(-.036, .036, -.36, -.02, .035, .062); bx(-.050, .050, -.26, -.08, .030, .078, c=.014); g.lathe([(0, -.056), (.034, -.056), (.034, .056), (0, .056)], T0+V((0, -.17, .055)), X, sg(20), 'gun'); bx(-.030, .030, -.48, -.42, -.035, .030); g.lathe([(0, -.044), (.018, -.044), (.018, .044), (0, .044)], T0, X, sg(16), 'gun')
    for y in (-.33, -.05, .05): hi and [hexb(g, T0+V((q*.042, y, -.01)), X*q, .008, .005, False) for q in (-1, 1)]
    bx(-.265, -.052, -.41, -.14, -.085, .155, 'paint', .006); [bx(-.269, -.048, -.414, -.136, z, z+.010, 'paint', 0) for z in (.125,)]; g.box((.16, .03, .008), F_(T0+V((-.16, -.275, .155)), Z, X), c=0); bx(-.275, -.265, -.30, -.25, .06, .13, 'dark', 0)
    for q in (-1, 1): g.tube([T0+V((q*.040, .02, -.066)), T0+V((q*.040, -.16, -.16)), T0+V((q*.055, -.44, -.165)), T0+V((q*.08, -.52, -.06)), T0+V((q*.10, -.60, .07)), T0+V((q*.12, -.62, .14))], .008, kk, 'dark')
    for z, t in ((.16, .25), (-.055, -.35)):
        P_ = [V((x, .030*math.cos(x/.13*1.2)+0, 0)) for x in [lerp(-.13, .13, i/8) for i in range(9)]]; u = V((0, math.sin(t), math.cos(t))); g.plate([T0+V((p.x, -.70+p.y*-1, z))+u*.045 for p in P_]+[T0+V((p.x, -.70+p.y*-1, z))-u*.045 for p in reversed(P_)], Y, .028, 'dark'); g.tube([T0+V((0, -.68, z)), T0+V((0, -.62, z*.6)), T0+V((0, -.50, 0))], .012, kk, 'dark')
    g.tube([T0+V((-.12, -.62, .14)), T0+V((.12, -.62, .14))], .009, kk, 'dark'); bx(-.05, .05, -.52, -.45, .02, .11); [g.tube([T0+V((q*.05, -.52, -.14)), T0+V((q*.06, -.64, -.15))], .012, kk, 'dark') for q in (-1, 1)]; g.lathe([(0, 0), (.016, 0), (.018, .08), (0, .085)], T0+V((-.06, -.60, -.148)), -Y, 12, 'dark')
    g.tube([T0+V((0, .24, .03)), T0+V((0, .22, .115)), T0+V((-.0, .10, .125))], .009, kk, 'dark'); bx(-.018, .018, .10, .26, .100, .125, 'dark'); o = T0+V((0, .10, .31)); g.tube([T0+V((0, .11, .12)), o-Z*.085], .006, kk, 'dark')
    for r in (.022, .048, .070, .092): g.tube([o+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*i/(28 if hi else 10) for i in range(28 if hi else 10)]], .0028, 4 if hi else 3, 'dark', closed=True)
    [g.tube([o+V((math.cos(t)*.012, 0, math.sin(t)*.012)), o+V((math.cos(t)*.092, 0, math.sin(t)*.092))], .0022, 3, 'dark') for t in [pi*k/3 for k in range(6)]]; g.tube([o+V((.100*math.cos(t), 0, .100*math.sin(t))) for t in [lerp(-pi, 0, i/10) for i in range(11)]], .006, kk, 'dark'); g.box((.014, .014, .06), F_(o+V((-.11, 0, -.06)), Z, Y), 'dark')
    # the barrel: ringed with fins, the gas tube beneath, the foresight, the bulb at its mouth
    b = Part('Barrel_Recoil_L', T0); fins = [p for i in range(26 if hi else 9) for p in (lambda y, d: ((.020, y), (.029, y+d*.1), (.029, y+d*.5), (.020, y+d*.6)))(.16+i*(.60/(26 if hi else 9)), .60/(26 if hi else 9))]
    b.lathe([(0, .10), (.032, .10), (.032, .155)]+fins+[(.020, .77), (.020, .84), (.017, .85), (.0155, 1.05), (.022, 1.055), (.044, 1.065), (.044, 1.075), (.018, 1.085), (.016, 1.12)]+[(.016+.020*math.sin(pi*k/8)**.8, 1.12+.085*k/8) for k in range(1, 8)]+[(.022, L), (.008, L), (.008, L-.05), (0, L-.05)], T0, Y, sg(24), 'gun')
    b.lathe([(0, .11), (.013, .11), (.013, .58), (.018, .585), (.018, .70), (.012, .71), (0, .71)], T0-Z*.052, Y, sg(14), 'gun'); [b.box((.016, .03, .05), Matrix.Translation(T0+V((0, y, -.055))), 'gun') for y in (.62, .30)]; b.lathe([(.016, .84), (.027, .84), (.027, .885), (.016, .885)], T0, Y, sg(18), 'gun'); b.box((.012, .025, .075), Matrix.Translation(T0+V((0, .862, .018))), 'gun'); b.box((.020, .030, .030), Matrix.Translation(T0+V((0, .862, .085))), 'gun')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.2, L-.005))
