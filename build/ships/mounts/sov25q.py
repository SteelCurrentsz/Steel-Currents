"""25 mm four-gun mounting, BL-120 (4M-120), designed for the Stalingrad and the battleships after her: no photograph of one has been found, so the house keeps the plan and heights the game's ship has off the owner's own pictures, and its guns, their sprung sleeves and flared mouths are those of the 2M-3 mounting of the same gun, off a photograph.
A box of armour plate, low before and high behind, the four guns abreast across it on one cradle, the two layers' seats in it behind their sights. The outside only."""
from smallguns import *
from sovturret import *
GX = (-.51, -.17, .17, .51); YT, ZT = .10, 1.32; L = 1.95
SPEC = dict(name='25 mm four-gun mounting, BL-120', category='Light AA', caliber_mm=25, bore_length_m=2.0, barrel_count=4, spacing=.34, trunnion=(0, YT, ZT), muzzle=L, recoil=.10, elev=(-5, 88), traverse=(-180, 180),
            view=1.15, centre=(0, .4, 1.1), ortho=8, side=(0, .4, 1.2), hero=(-4.0, 5.0, 2.7), hero2=(4.0, 5.0, 2.7), rear=(-4.0, -4.6, 3.2), show=14, check_elev=True, clear_r=0, gap=.005, mz=1.6)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3
    base.lathe([(.4, 0), (1.06, 0), (1.06, .04), (.98, .05), (.98, .10), (.94, .11), (.94, .13), (.4, .13)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .04), Z, 1.02, 36, .012, .011)
    q_ = [(1.02, -1.0), (1.08, -.55), (1.08, .62), (.66, 1.04)]; H = [1.98, 1.98, 1.32, 1.04]; t_ = .028; n = 2*len(q_); O_ = q_+[(-x, y) for x, y in reversed(q_)]; HH = H+H[::-1]; I_ = [(x-math.copysign(t_*1.3, x), y*(1-t_*1.3)) for x, y in O_]
    lo = [V((x*.96, y*.96, .15)) for x, y in O_]; mid = [V((x, y, .62)) for x, y in O_]; up = [V((x, y, z)) for (x, y), z in zip(O_, HH)]; iu = [V((x, y, z)) for (x, y), z in zip(I_, HH)]; il = [V((x*.96, y*.96, .30)) for x, y in I_]
    for a, b in ((lo, mid), (mid, up), (up, iu), (iu, il)): h.add(a+b, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'paint')
    h.add(lo, [tuple(range(n))[::-1]], 'paint'); h.add(il, [tuple(range(n))], 'tread'); h.tube([(a+b)/2+Z*.006 for a, b in zip(up, iu)], .020, kk, closed=True); h.lathe([(.4, .13), (.90, .13), (.90, .16), (.4, .16)], (0, 0, 0), Z, sg(64))
    ce = lambda p: V((p.x, p.y, 0)).normalized()
    for a, b, m_ in zip(lo, up, mid): hi and h.tube([a, m_, b], .011, 5)
    for i in range(n): hi and h.rivets([lo[i].lerp(lo[(i+1) % n], .06)+Z*.06, lo[i].lerp(lo[(i+1) % n], .94)+Z*.06], lambda p: V((p.x, p.y, 0)).normalized(), .16, .013); hi and h.rivets([mid[i].lerp(mid[(i+1) % n], .06)+Z*.05, mid[i].lerp(mid[(i+1) % n], .94)+Z*.05], lambda p: V((p.x, p.y, 0)).normalized(), .16, .012)
    for q in (-1, 1):
        # the door in her flank, the irons, the seat within, its pedals and wheel, the layer's ring sight on its arm
        F = F_(V((q*1.081, .02, .92)), X*q, Z); h.box((.56, .52, .022), F, c=.02 if hi else 0); [h.lathe([(0, -.06), (.018, -.06), (.018, .06), (0, .06)], F @ V((-.29, e*.16, .018)), Z, 10 if hi else 5) for e in (-1, 1)]; grab(h, F @ Matrix.Translation(V((.20, 0, .022))) @ Matrix.Rotation(pi/2, 4, 'Z'), .16, .05, .010)
        h.tube([V((q*1.08, -.42, .55)), V((q*1.14, -.42, .57)), V((q*1.14, -.14, .57)), V((q*1.08, -.14, .55))], .012, kk); h.tube([V((q*1.085, -.45, 1.86)), V((q*1.15, -.45, 1.86)), V((q*1.15, .45, 1.44)), V((q*1.085, .45, 1.40))], .012, kk)
        x = q*.46; h.box((.34, .32, .05), F_(V((x, -.58, .74)), Z, Y), c=.02 if hi else 0); h.box((.32, .30, .035), F_(V((x, -.58, .79)), Z, Y), 'bloomer', c=.015 if hi else 0); h.bar([V((x, -.58, .30)), V((x, -.58, .74))], Y, .09, .09); h.box((.34, .34, .035), F_(V((x, -.78, 1.06)), V((0, .97, .25)), Z), 'bloomer', c=.02 if hi else 0); h.bar([V((x, -.74, .76)), V((x, -.80, 1.10))], X, .06, .03); h.box((.36, .22, .02), F_(V((x, -.10, .42)), V((0, -.4, .9)), Y), 'tread', c=0); [h.bar([V((x+e*.14, -.10, .30)), V((x+e*.14, -.10, .42))], Y, .03, .03) for e in (-1, 1)]
        carve(h, (x-.10, -.30, .30), (x+.10, -.16, .84), [], c=.012); w = V((x, -.335, .80)); wheel(h, w, -Y, .13) if 'wheel' in globals() and wheel.__code__.co_argcount == 4 else h.tube([w+V((.13*math.cos(a), 0, .13*math.sin(a))) for a in [2*pi*i/20 for i in range(20)]], .010, kk, closed=True)
        h.plate([V((q*.80, y, z)) for y, z in ((-.30, .30), (.52, .30), (.26, 1.44), (-.06, 1.44))], X*q, .05); h.lathe([(0, 0), (.11, 0), (.11, .025), (.05, .035), (0, .035)], V((q*.85, YT, ZT)), X*q, sg(24)); hi and bolts(h, V((q*.875, YT, ZT)), X*q, .085, 8, .009, .008)
        F = F_(V((q*.50, -1.005, 1.02)), -Y, Z); h.box((.62, 1.25, .022), F, c=.03 if hi else 0); [h.lathe([(0, -.07), (.02, -.07), (.02, .07), (0, .07)], F @ V((-q*.33, e*.42, .018)), Z, 10 if hi else 5) for e in (-1, 1)]; grab(h, F @ Matrix.Translation(V((q*.22, 0, .022))) @ Matrix.Rotation(pi/2, 4, 'Z'), .18, .055, .010)
        o = V((x, -.20, 1.92)); h.tube([V((q*.80, -.12, 1.40)), V((q*.76, -.18, 1.66)), V((x, -.20, 1.74)), o-Z*.105], .014, kk); [h.tube([o+V((r*math.cos(a), 0, r*math.sin(a))) for a in [2*pi*i/(24 if hi else 10) for i in range(24 if hi else 10)]], .0040, 4, 'dark', closed=True) for r in (.035, .07, .105)]; [h.tube([o+V((.008*math.cos(a), 0, .008*math.sin(a))), o+V((.105*math.cos(a), 0, .105*math.sin(a)))], .003, 3, 'dark') for a in [pi/4+pi/2*k for k in range(4)]]
        eye(h, V((q*1.0, -.95, 1.99)), Z, Y, .035)
    seam(h, V((0, 1.041, .64)), V((0, 1.041, 1.02)), Y, .010); F = F_(V((0, 1.042, .80)), Y, Z); h.box((.50, .30, .018), F, c=.02 if hi else 0); hi and [hexb(h, F @ V((a, b, .018)), Y, .013, .012, False) for a in (-.21, 0, .21) for b in (-.11, .11)]
    # --- what lifts: the cradle across her, the four guns, each in its sprung sleeve, the boxes their belts come from
    g.lathe([(0, -.735), (.075, -.735), (.075, .735), (0, .735)], T0, X, sg(22)); carve(g, (-.70, YT-.10, ZT-.10), (.70, YT+.22, ZT+.02), [], c=.015); bars = []
    for i, x in enumerate(GX):
        o = T0+V((x, 0, .09)); carve(g, (x-.065, YT-.42, ZT+.00), (x+.065, YT+.24, ZT+.17), [(V((0, YT-.42, ZT+.12)), V((0, -.7, .7)))], c=.008); g.lathe([(.03, .22), (.056, .22), (.056, .36), (.03, .36)], o, Y, sg(20)); g.box((.10, .18, .07), F_(o+V((0, -.06, .08)), Z, Y), c=.01 if hi else 0); hi and [hexb(g, o+V((e*.066, y, -.02)), X*e, .009, .008, False) for e in (-1, 1) for y in (-.30, -.10, .12)]
        b = Part('Barrel_Recoil_0%d' % (i+1), o); bars.append(b); k = 12 if hi else 5; sp = [p for j in range(k) for p in ((.030, .38+.34*j/k), (.040, .38+.34*(j+.25)/k), (.040, .38+.34*(j+.6)/k), (.030, .38+.34*(j+.85)/k))]
        b.lathe([(.02, .30), (.030, .30)]+sp+[(.044, .725), (.044, .76), (.028, .78), (.024, L-.20), (.022, L-.17), (.026, L-.15), (.042, L-.015), (.042, L), (.030, L), (.0125, L-.05)], o, Y, sg(22), 'gun'); b.lathe([(.0125, L-.05), (.0125, L-.2), (0, L-.2)], o, Y, sg(14), 'bore')
    for q in (-1, 1): carve(g, (q*.34-.055, YT-.34, ZT+.02), (q*.34+.055, YT+.10, ZT+.20), [], c=.01); g.tube([T0+V((q*.34, -.10, .20)), T0+V((q*.34, -.12, .24)), T0+V((q*.17, -.12, .24)), T0+V((q*.17, -.10, .17))], .022, kk, 'dark'); g.tube([T0+V((q*.42, -.24, .17)), T0+V((q*.51, -.24, .20))], .018, kk, 'dark')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, .09)) for x in GX], soot=(L-.25, L-.005))
