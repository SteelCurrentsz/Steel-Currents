"""8.8 cm/45 SK C/35 deck gun of the Type VII U-boats, Ubts LC/35: off photographs, the gun broad on at a yard with its crew (shape of the carriage, breech casing, sights), the U-33's from ahead of the beam, the U-47's outline (height and reach), and the U-570's from above; the scale from the gun's published 3.985 m. The outside only, the breech a plain solid."""
from smallguns import *
from sovturret import *
YT, ZT = -.05, 1.02; L = 2.84
SPEC = dict(name='8.8 cm/45 deck gun, SK C/35 (Type VII U-boat)', category='Deck gun', caliber_mm=88, bore_length_m=3.7, barrel_count=1, spacing=0, trunnion=(0, YT, ZT), muzzle=L, recoil=.30, elev=(-10, 30), traverse=(-180, 180),
            view=1.0, centre=(0, .7, .8), ortho=7, side=(0, .8, .8), hero=(-4.2, 4.8, 2.0), hero2=(4.2, 4.8, 2.0), rear=(-4.2, -4.4, 2.2), show=10, check_elev=True, clear_r=0, gap=.005, mz=1.1)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3
    base.lathe([(0, 0), (.50, 0), (.50, .02), (.44, .05), (.385, .16), (.385, .185), (0, .185)], (0, 0, 0), Z, sg(56)); hi and bolts(base, (0, 0, .02), Z, .475, 20, .012, .010)
    # the carriage: a skirt on the ring, two tapering cheeks with the plate that joins them before and behind
    h.lathe([(0, .19), (.40, .19), (.43, .215), (.43, .245), (.37, .28), (0, .28)], (0, 0, 0), Z, sg(48)); W = .225
    for q in (-1, 1):
        C = [(.40, .26), (.33, .62), (.18, ZT+.12), (-.26, ZT+.12), (-.34, .62), (-.44, .26)]; h.plate([V((q*(W+.03*(1-(z-.26)/.9)), y, z)) for y, z in C], X*q, .045); hi and h.tube([V((q*(W-.012), y, z)) for y, z in C], .014, 5); h.bar([V((q*(W+.02), -.44, .32)), V((q*(W+.02), .40, .32))], X*q, .06, .012); hi and [hexb(h, V((q*(W+.02), y, z)), X*q, .011, .009, False) for y, z in ((-.38, .40), (-.30, .66), (-.25, .90), (.34, .40), (.28, .66), (.20, .90), (0, .40), (0, .62))]
        h.lathe([(0, 0), (.115, 0), (.115, .025), (.09, .035), (.05, .035), (.05, .055), (0, .06)], V((q*W, YT, ZT)), X*q, sg(26)); hi and [hexb(h, V((q*(W+.025), YT, ZT))+V((0, .1*math.cos(a), .1*math.sin(a))), X*q, .008, .006, False) for a in [2*pi*i/8 for i in range(8)]]
        # the padded rest the layer leans in, on its bent arm
        P = spline([V((q*(W+.02), -.10, .66)), V((q*.42, -.16, .70)), V((q*.56, -.32, .80)), V((q*.56, -.42, 1.02))], 4 if hi else 1); h.tube(P, .020, kk); A = [lerp(-.6, pi-.35, i/10) for i in range(11)]; h.tube([V((q*(.50+.0), -.42, 1.04))+V((q*.19*math.cos(a)*1, -.19*math.sin(a), 0)) for a in A], .034, kk+1, 'dark')
        # his wheels on the case of their gear
        x = q*.40; h.box((.16, .18, .22), Matrix.Translation(V((q*.31, .22, .56))), c=.02 if hi else 0); h.tube([V((q*.34, .22, .70)), V((q*.44, .22, .76)), V((q*.47, .14, .84))], .018, kk); wheel(h, V((q*.47, .12, .86)), V((0, -1, .35)), .15, 4)
    [h.plate([V((x, y, z)) for x, z in ((-W, z0), (W, z0), (W, z1), (-W, z1))], Y*s, .03) for y, z0, z1, s in ((.36, .27, .60, 1), (-.39, .27, .47, -1))]
    # the sights: a bridge over the gun on the cheek's top, a telescope either side, the optical head with its eye shade, the range wheel
    h.bar([V((-W, -.10, ZT+.11)), V((-W, -.10, ZT+.36)), V((.10, -.10, ZT+.40))], lambda i: (0, 1, 0), .12, .05); h.box((.30, .34, .10), Matrix.Translation(V((-.20, -.12, ZT+.31))), c=.02 if hi else 0); h.lathe([(0, -.05), (.085, -.05), (.095, -.03), (.095, .03), (.085, .05), (0, .05)], V((-.30, -.36, ZT+.42)), X, sg(22)); hi and bolts(h, V((-.35, -.36, ZT+.42)), -X, .07, 8, .007, .006); wheel(h, V((-.30, -.58, ZT+.46)), -Y, .07, 3); h.tube([V((-.30, -.36, ZT+.42)), V((-.30, -.57, ZT+.46))], .015, kk)
    for x in (-.30, .30): scope(h, V((x, .08, ZT+.43)), l=.52, r=.038, mat='paint'); h.tube([V((x, -.05, ZT+.43)), V((x*.6, -.08, ZT+.38))], .025, kk)
    h.tube([V((-.10, -.10, ZT+.40)), V((.30, -.08, ZT+.40))], .03, kk+1); h.lathe([(0, 0), (.05, 0), (.085, .03), (.095, .10), (.08, .15), (0, .15)], V((-.30, .36, ZT+.46)), V((0, .15, 1)), sg(18), 'dark'); h.tube(spline([V((-.30, .36, ZT+.42)), V((-.30, .55, ZT+.39)), V((-.30, .66, ZT+.45))], 4 if hi else 1), .030, kk+1, 'dark')
    # --- what lifts: the cradle on its trunnions, recoil cylinders over and under, the big square breech casing with its plain block
    g.lathe([(0, -W+.05), (.06, -W+.05), (.06, W-.05), (0, W-.05)], T0, X, sg(18)); g.lathe([(0, -.62), (.135, -.62), (.135, .62), (.125, .64), (0, .64)], T0, Y, sg(32)); [g.lathe([(0, a), (r*.8, a), (r, a+.02), (r, b-.02), (r*.8, b), (0, b)], T0+Z*z, Y, sg(20)) for z, r, a, b in ((.175, .055, -.62, .40), (-.175, .060, -.60, .46))]; hi and [g.lathe([(.13, y-.012), (.146, y-.008), (.146, y+.008), (.13, y+.012)], T0, Y, 28) for y in (-.45, .30, .56)]
    carve(g, (-.17, YT-1.14, ZT-.23), (.17, YT-.62, ZT+.19), [], c=.045); g.box((.24, .03, .26), Matrix.Translation(T0+V((0, -1.145, -.14))), 'dark', c=.01 if hi else 0); g.bar([T0+V((.18, -.95, .02)), T0+V((.20, -.98, .20)), T0+V((.20, -1.06, .24))], X, .035, .018); g.tube([T0+V((-.171, -.80, -.08)), T0+V((-.21, -.80, -.08)), T0+V((-.21, -1.02, -.08)), T0+V((-.171, -1.02, -.08))], .010, kk, 'rail')
    b = Part('Barrel_Recoil_L', T0); b.lathe([(.06, .60), (.108, .60), (.108, 1.18), (.100, 1.20), (.094, 1.21), (.066, L-.20), (.064, L-.16), (.074, L-.14), (.074, L-.01), (.070, L), (.044, L), (.044, L-.02)], T0, Y, sg(32)); b.lathe([(.044, L-.02), (.044, L-.4), (0, L-.4)], T0, Y, sg(18), 'bore'); hi and b.lathe([(.104, .95), (.114, .955), (.114, .995), (.104, 1.0)], T0, Y, 32)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.3, L-.01))
