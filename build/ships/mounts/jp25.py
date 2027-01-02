"""25 mm/60 Type 96 (the Hotchkiss design built at Yokosuka), on its open mountings for three guns, two and one: off photographs of a triple ashore seen from behind, of two twins ashore, one with a man in its seat, of a triple in a museum from ahead, and of a single lying ready at Guam from the side, which gives the gun's own outline: the ribbed barrel, the long flash cone, the box magazine standing on it. The outside only: casings are plain solids."""
from jpha import *
L = 1.78
def spec(n, name, zt, **k):
    return dict(dict(name=name, category='Light AA', caliber_mm=25, bore_length_m=1.5, barrel_count=n, spacing=.0 if n == 1 else (.29 if n == 3 else .15), trunnion=(0, -.05, zt), muzzle=L, recoil=.06, elev=(-10, 85), traverse=(-180, 180),
            view=.85, centre=(0, .2, .95), ortho=5.4, side=(0, .4, .9), hero=(-3.6, 4.2, 2.1), hero2=(3.6, 4.2, 2.1), rear=(-3.0, -4.2, 2.5), show=18, check_elev=True, clear_r=0, gap=.004, mz=1.25), **k)
def gun25(g, T0, name, x):
    """One gun: casing, magazine, the gas tube under, and the barrel with its ribs and cone."""
    hi = not U.LOD; sg = U.sg; o = T0+X*x; M = lambda a, y, z: o+V((a, y, z)); c = .006 if hi else 0
    g.box((.085, .74, .135), F_(M(0, -.20, -.075), Z, Y), 'dark', c=c); g.box((.070, .20, .10), F_(M(0, -.66, -.055), Z, Y), 'dark', c=c); g.lathe([(.02, .16), (.046, .16), (.046, .26), (.040, .28), (.02, .28)], o, Y, sg(20), 'gun'); g.lathe([(0, .14), (.020, .14), (.020, .92), (.026, .925), (.026, .97), (0, .97)], M(0, 0, -.058), Y, sg(12), 'dark'); hi and [g.box((.03, .03, .05), F_(M(0, y, -.065), Z, Y), 'dark') for y in (.40, .90)]
    # the magazine: a flat curved box leaning a little forward, two round windows in its flank, its lip
    F = F_(M(0, -.16, .06), V((0, -.10, 1)).normalized(), Y); g.box((.062, .215, .33), F, 'dark', c=c); g.box((.070, .23, .03), F, 'dark', c=c); g.box((.068, .222, .018), F @ Matrix.Translation(V((0, 0, .318))), 'dark', c=c)
    for q in (-1, 1): [(g.lathe([(0, 0), (.030, 0), (.030, .003), (0, .003)], F @ V((q*.031, 0, z)), X*q, sg(18), 'brass'), hi and g.lathe([(.030, 0), (.036, 0), (.036, .005), (.030, .005)], F @ V((q*.031, 0, z)), X*q, 18, 'dark')) for z in (.11, .23)]; hi and [hexb(g, M(q*.0425, y, z), X*q, .007, .006, False) for y in (-.50, -.34, .08) for z in (-.04, .03)]; g.box((.02, .34, .022), F_(M(q*.050, -.22, -.03), Z, Y), 'dark')
    b = Part(name, o); n = 15 if hi else 6; rib = [p for i in range(n) for p in ((.026, .30+.42*i/n), (.036, .30+.42*(i+.18)/n), (.036, .30+.42*(i+.55)/n), (.026, .30+.42*(i+.75)/n))]
    b.lathe([(.01, .27), (.026, .27)]+rib+[(.026, .725), (.0225, .74), (.0195, L-.36), (.024, L-.355), (.024, L-.30), (.020, L-.29), (.022, L-.25), (.036, L-.02), (.036, L), (.032, L), (.0135, L-.20)], o, Y, sg(20), 'gun'); b.lathe([(.0135, L-.20), (.0125, L-.28), (0, L-.28)], o, Y, sg(12), 'bore'); return b
def sight(h, o, hi, r=.14):
    n = 28 if hi else 12; [h.tube([o+V((q*math.cos(a), 0, q*math.sin(a))) for a in [2*pi*i/n for i in range(n)]], .0045, 4, 'rail', closed=True) for q in (.035, .085, r)]; [h.tube([o+V((.006*math.cos(a), 0, .006*math.sin(a))), o+V((r*math.cos(a), 0, r*math.sin(a)))], .0035, 3, 'rail') for a in [pi/2*k for k in range(4)]]
def multi(S, GX):
    """The carriage: off a photograph of a twin from behind and above (its two round columns with the trunnion bearings on them, the bridge with its slots, the lattice arms, the bucket seats, the wheel to starboard and the crank on its box to port) and one of a triple in a museum from ahead (the raked legs, the two cross tubes with a case chute for each gun between them, the collared cylinder across the foot)."""
    hi, T0, base, h, c, g = start(S); sg = U.sg; h.dome = base.dome = 4; kk = 6 if hi else 3; n = len(GX); W = abs(GX[-1])+.185; ZT = T0.z; R = .70 if n == 3 else .58; cb = .012 if hi else 0; M = lambda x, y, z: T0+V((x, y, z))
    base.lathe([(.2, 0), (R, 0), (R, .03), (R-.07, .045), (R-.09, .10), (.2, .10)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .031), Z, R-.03, 20, .013, .012); h.lathe([(0, .11), (R-.10, .11), (R-.08, .13), (R-.08, .19), (R-.12, .22), (0, .22)], (0, 0, 0), Z, sg(60))
    yc = T0.y-.07; zl = .22
    for q in (-1, 1):
        x = q*W
        h.lathe([(0, 0), (.058, 0), (.058, .05), (.044, .06), (.044, .30), (.052, .305), (.052, .335), (.044, .34), (.044, .56), (.052, .565), (.052, .60), (.044, .605), (.044, ZT-.10-zl), (.030, ZT-.05-zl), (0, ZT-.04-zl)], V((x+q*.012, yc, zl)), Z, sg(24))             # the column
        leg = [(yc-.05, ZT-.20), (yc-.03, ZT+.04), (T0.y-.01, ZT+.075), (T0.y+.05, ZT+.05), (T0.y+.08, ZT-.04), (.24, .62), (.40, .40), (.45, .30), (.45, .22), (.33, .22), (.30, .32), (.16, .55), (T0.y+.03, ZT-.22)]
        h.plate([V((x-q*.012, y, z)) for y, z in leg], X*q, .040); hi and [h.lathe([(.018, 0), (.030, 0), (.030, .004), (.018, .004)], V((x+q*.030, y, z)), X*q, 14, 'dark') for y, z in ((.085, .79), (.145, .705), (.205, .62))]
        h.bar([V((x, yc, .25)), V((x, .36, .25))], Z, .05, .05); h.bar([V((x, yc, .58)), V((x, .17, .58))], Z, .04, .03)
        h.lathe([(0, 0), (.070, 0), (.070, .030), (.045, .045), (.045, .07), (.030, .08), (0, .08)], V((x+q*.030, T0.y, ZT)), X*q, sg(24)); hi and bolts(h, V((x+q*.060, T0.y, ZT)), X*q, .057, 6, .008, .007)
        # his place: the foot arm with its two pedals, the floor beside the column, the seat with its round back
        xs = q*(W+.30); h.tube([V((x, .41, .285)), V((q*(W+.46), .44, .27))], .026, kk); [(h.lathe([(0, 0), (.040, 0), (.040, .09), (0, .09)], V((q*(W+.17+e*.24), .43, .275)), X*q, sg(16), 'dark'), h.box((.09, .17, .014), F_(V((q*(W+.215+e*.24), .40, .345)), V((0, -.55, .83)).normalized(), X), 'tread', c=0)) for e in (0, 1)]
        h.bar([V((x, -.30, .25)), V((q*(W+.44), -.30, .25))], Z, .05, .035); h.bar([V((x, .10, .25)), V((q*(W+.40), .10, .25))], Z, .05, .03); h.bar([V((q*(W+.40), .40, .25)), V((q*(W+.40), -.30, .25))], Z, .04, .03)
        if q > 0: h.box((.30, .36, .012), F_(V((q*(W+.20), -.10, .272)), Z, Y), 'tread', c=0); hi and [h.lathe([(.022, 0), (.032, 0), (.032, .003), (.022, .003)], V((q*(W+.10+.10*i), -.20+.10*j, .278)), Z, 12, 'dark') for i in range(3) for j in range(3)]
        else: [h.box((.30, .045, .016), F_(V((q*(W+.20), -.25+.065*i, .272)), Z, Y), 'tread', c=0) for i in range(6)]
        h.lathe([(0, 0), (.026, 0), (.026, .22), (0, .22)], V((xs, -.30, .265)), Z, sg(14)); h.lathe([(0, 0), (.05, 0), (.145, .018), (.155, .040), (.148, .042), (.05, .020), (0, .020)], V((xs, -.27, .485)), Z, sg(26), 'dark')
        m = 9 if hi else 5; bk = [[V((xs+.150*math.sin(t)*(1.0+.10*v), -.28-.140*math.cos(t)-.045*v, .565+.165*v*(1-.38*(t/1.15)**2))) for v in (0, .5, 1)] for t in [lerp(-1.15, 1.15, i/(m-1)) for i in range(m)]]
        fl = [p for r_ in bk for p in r_]; w_ = 3; qs = [(i*w_+j, (i+1)*w_+j, (i+1)*w_+j+1, i*w_+j+1) for i in range(m-1) for j in range(w_-1)]; h.add(fl, qs, 'dark'); h.add(fl, [tuple(reversed(f)) for f in qs], 'dark'); h.tube([r_[0] for r_ in bk]+[r_[2] for r_ in reversed(bk)], .010, kk, 'dark', closed=True); [h.tube([V((xs+e*.10, -.34, .50)), V((xs+e*.105, -.385, .58))], .010, kk, 'dark') for e in (-1, 1)]
        top = V((xs, .19, .80)); h.bar([V((q*(W+.34), .36, .27)), top-Z*.05], X, .05, .05)
        if q > 0: d = V((0, -.22, .97)).normalized(); h.lathe([(0, -.06), (.022, -.06), (.022, .02), (0, .02)], top, d, sg(12), 'dark'); wheel(h, top+d*.015, d, .15, 4, w=.014)
        else: h.box((.20, .14, .055), F_(top+Z*.0, V((0, -.12, 1)).normalized(), Y), c=cb); h.lathe([(0, 0), (.022, 0), (.022, .008), (0, .008)], top+V((-.05, -.01, .030)), Z, sg(12), 'white'); h.tube([top+V((.10, 0, -.02)), top+V((.17, 0, -.02)), V((-W-.02, .07, .74))], .015, kk, 'dark')
    # across the front: two tubes, a chute for each gun above and below the upper one, the collared cylinder at the foot
    for y, z, r in ((.25, .600, .024), (.355, .405, .024)): h.lathe([(0, -W), (r, -W), (r, W), (0, W)], V((0, y, z)), X, sg(14))
    h.lathe([(0, -W+.02), (.050, -W+.02), (.050, W-.02), (0, W-.02)], V((0, .40, .285)), X, sg(22)); [h.lathe([(.05, -.012), (.064, -.012), (.064, .012), (.05, .012)], V((lerp(-W+.09, W-.09, i/4), .40, .285)), X, sg(22)) for i in range(5)]; h.box((.10, .05, .07), F_(V((0, .465, .26)), Z, Y), c=cb)
    for x in GX:
        for p in ([(.155, .735), (.185, .700), (.215, .655), (.235, .622)], [(.268, .575), (.290, .535), (.315, .480), (.335, .428)]):
            h.bar([V((x, y, z)) for y, z in p], X, .115, .008); [h.bar([V((x+e*.060, y+.006, z+.008)) for y, z in p], X, .008, .030) for e in (-1, 1)]
    h.plate([V((-W+.04, .335, .39)), V((W-.04, .335, .39)), V((W-.04, .375, .30)), V((-W+.04, .375, .30))], V((0, .9, .4)).normalized(), .010)
    # what lifts: the cradle, the bridge before the magazines with a slot over each gun, the sight arms
    g.lathe([(0, -W+.045), (.045, -W+.045), (.045, W-.045), (0, W-.045)], T0, X, sg(16)); g.box((2*abs(GX[-1])+.10, .34, .045), F_(M(0, -.18, -.125), Z, Y), c=cb); g.box((2*abs(GX[-1])+.09, .05, .17), F_(M(0, .10, -.12), Z, Y), c=cb); wi = W-.085
    for q in (-1, 1):
        g.plate([M(q*wi, y, z) for y, z in ((.18, -.09), (.34, -.02), (.34, .05), (.16, .10), (.00, .095), (-.05, .07), (-.42, -.01), (-.66, -.17), (-.66, -.24), (-.36, -.16), (-.06, -.13))], X*q, .018); hi and [g.lathe([(0, 0), (.022, 0), (.022, .003), (0, .003)], M(q*(wi+.009), y, z), X*q, 12, 'dark') for y, z in ((-.30, -.06), (-.44, -.11), (-.57, -.18))]
        g.box((.07, .13, .05), F_(M(q*(wi-.045), -.61, -.215), V((0, -.5, .87)).normalized(), Y), c=cb)
    g.bar([M(-wi, .025, .088), M(0, .010, .105), M(wi, .025, .088)], Z, .045, .022); g.bar([M(-wi, .165, .088), M(wi, .165, .088)], Z, .040, .022); ends = [-wi+.02]+[(a+b)/2 for a, b in zip(GX, GX[1:])]+[wi-.02]; [g.box((.055 if 0 < i < len(ends)-1 else .04, .15, .022), F_(M(x, .095, .088), Z, Y), c=0) for i, x in enumerate(ends)]
    [(g.lathe([(0, .05), (.024, .05), (.024, .30), (.028, .302), (.028, .33), (0, .335)], M(x+e, 0, .012), Y, sg(14))) for x in [(a+b)/2 for a, b in zip(GX, GX[1:])] for e in ((-.036, .036) if n == 2 else (0,))]
    g.tube([M(-wi, -.40, -.17), M(-wi, -.60, -.32), M(-wi+.04, -.63, -.34), M(wi-.04, -.63, -.34), M(wi, -.60, -.32), M(wi, -.40, -.17)], .012, kk, 'dark')
    for q in ((-1, 1) if n == 2 else (1,)):
        x0, x1 = q*wi, q*(W+.33); A = M(x0, .30, .045); B = M(x1, .30, .045); [g.bar([A+Z*e, B+Z*e*.8], Y, .020, .008) for e in (-.032, .032)]; k = 8; hi and g.tube([A.lerp(B, i/k)+Z*(.028 if i % 2 else -.028) for i in range(k+1)], .004, 4)
        g.lathe([(0, -.14), (.016, -.14), (.021, -.10), (.021, .10), (.016, .14), (0, .14)], B, Y, sg(14)); g.tube([B+Y*.13, B+Y*.30], .008, kk, 'dark'); sight(g, B+Y*.30, hi); g.tube([B-Y*.13, B+V((0, -.16, .035))], .006, kk, 'dark')
    if n == 3:                                                                                            # the layer's sight to port: a round computing head, two dials, the rod down to the gearing at the foot
        xs = -(W+.22); h.tube([V((-W-.10, T0.y, ZT)), V((xs, .02, ZT+.03)), V((xs, .06, ZT+.12))], .024, kk); hd = V((xs, .06, ZT+.12)); h.lathe([(0, 0), (.10, 0), (.135, .03), (.135, .07), (.115, .09), (.115, .11), (.06, .15), (0, .16)], hd, Z, sg(30)); h.lathe([(0, 0), (.055, 0), (.055, .012), (0, .012)], hd+V((0, -.13, .06)), -Y, sg(18), 'white'); h.lathe([(0, 0), (.075, 0), (.075, .03), (0, .035)], hd+V((.17, -.02, .05)), V((.3, -.6, .6)).normalized(), sg(20)); h.bar([hd+V((.10, 0, .03)), hd+V((.17, -.01, .04))], Z, .05, .03)
        h.tube([hd+V((-.02, .11, .02)), V((xs+.06, .36, .32))], .011, kk); h.lathe([(0, 0), (.04, 0), (.04, .07), (0, .07)], V((xs+.06, .37, .27)), Z, sg(14)); h.tube([hd+V((0, .05, .15)), hd+V((0, .20, .26))], .010, kk, 'dark'); sight(h, hd+V((0, .22, .36)), hi, .11)
    arc(g, T0, W-.13, .30, 190, 285, .025); names = {3: 'LCR', 2: 'LR'}[n]; bars = [gun25(g, T0, 'Barrel_Recoil_'+a, x) for a, x in zip(names, GX)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.3, L-.005))
def single(S):
    hi, T0, base, h, c, g = start(S); sg = U.sg; h.dome = base.dome = 4; kk = 6 if hi else 3; ZT = T0.z; M = lambda x, y, z: T0+V((x, y, z))
    base.lathe([(.05, 0), (.34, 0), (.34, .025), (.29, .04), (.17, .10), (.115, .24), (.10, ZT-.42), (.125, ZT-.40), (.125, ZT-.34), (.05, ZT-.34)], (0, 0, 0), Z, sg(40)); hi and bolts(base, (0, 0, .026), Z, .315, 10, .013, .012); [base.plate([V((math.cos(a)*r, math.sin(a)*r, z)) for r, z in ((.11, .30), (.31, .035), (.11, .035))], V((-math.sin(a), math.cos(a), 0)), .016) for a in [pi/4+pi/2*i for i in range(4)]]
    h.lathe([(0, ZT-.33), (.11, ZT-.33), (.11, ZT-.27), (.06, ZT-.24), (0, ZT-.24)], (0, 0, 0), Z, sg(28)); [h.plate([V((q*.085, y, z)) for y, z in ((-.10, ZT-.28), (.08, ZT-.28), (.02, ZT-.16), (T0.y+.06, ZT-.01), (T0.y+.03, ZT+.045), (T0.y-.03, ZT+.045), (T0.y-.055, ZT-.03))], X*q, .018) for q in (-1, 1)]; [h.lathe([(0, 0), (.04, 0), (.04, .018), (0, .022)], V((q*.085, T0.y, ZT)), X*q, sg(16)) for q in (-1, 1)]; h.box((.17, .20, .03), F_(V((0, .0, ZT-.29)), Z, Y))
    g.lathe([(0, -.062), (.026, -.062), (.026, .062), (0, .062)], T0, X, sg(12)); b = gun25(g, T0, 'Barrel_Recoil_C', 0)
    for q in (-1, 1): g.tube([M(q*.03, -.50, -.05), M(q*.16, -.66, -.07), M(q*.18, -.98, -.10)], .013, kk, 'dark'); P = [M(q*.18, -.98+.075*math.cos(a)*.5-.02, -.14-.10*math.sin(a)) for a in [pi*i/6-pi/2 for i in range(7)]]; g.tube([M(q*.18, -.96, -.10), M(q*.18, -1.03, -.14), M(q*.18, -1.05, -.24), M(q*.18, -1.01, -.32)], .020, kk, 'canvas')
    g.tube([M(-.18, -.90, -.095), M(.18, -.90, -.095)], .012, kk, 'dark'); g.tube([M(0, .22, .05), M(-.02, .24, .16), M(-.02, .24, .20)], .010, kk, 'dark'); sight(g, M(-.02, .24, .34), hi, .13); g.tube([M(-.02, -.62, .03), M(-.02, -.62, .33)], .007, kk, 'dark')
    return dict(apart=1, parts=[base, h, g, b], spec=S, trunnion=T0, muzzles=[T0+V((0, L, 0))], soot=(L-.3, L-.005))
