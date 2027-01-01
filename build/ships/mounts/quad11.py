"""1.1-inch/75 quadruple anti-aircraft mounting, Mark 2, of the early war: the outline off the dimensioned sheet in Ordnance Pamphlet 1112, its gear off photographs of the one at Freedom Park, Omaha, and of USS Wasp's
in 1941. The outside only: receivers, hoppers and gear cases are plain solids."""
from smallguns import *
I = I_; G = 9.63*I; XS = [(-1.5+i)*G for i in range(4)]; T0 = V((0, -7*I, 55.5*I)); L = 80.28*I; LN = 'LMNR'
SPEC = dict(name='1.1-inch/75 quadruple, Mark 2', category='Medium AA', caliber_mm=28, bore_length_m=2.1, barrel_count=4, spacing=G, trunnion=tuple(T0), muzzle=L, recoil=3.25*I, elev=(-15, 90), traverse=(-180, 180),
            view=.60, centre=(0, .15, 1.02), ortho=5.0, side=(0, .35, .15), hero=(-5.0, 5.4, 3.3), hero2=(5.4, 5.0, 3.2), rear=(-4.4, -5.0, 3.4), show=22, check_elev=True, clear_r=.17, gap=.004, mz=.7)
S = SPEC
def cradle(h, c, q):
    """The bucket seat on its bent arm out from the base, rests for the feet."""
    hi = not U.LOD; p = V(c); k = 10 if hi else 5; rows = [(0, .19, .00), (-.14, .20, .00), (-.235, .20, .045), (-.275, .195, .16), (-.30, .17, .30), (-.315, .10, .42)]; vs = []; n = len(rows)
    for d in (0, .014):
        for y, w, z in rows: vs += [p+V((w*(2*i/k-1), y+d*(z > .05), z+.05*(2*i/k-1)**2+(d if z < .05 else 0))) for i in range(k+1)]
    m = k+1; f = lambda s, r, i: s*n*m+r*m+i; F = []
    for r in range(n-1):
        for i in range(k): F += [(f(1, r, i), f(1, r, i+1), f(1, r+1, i+1), f(1, r+1, i)), (f(0, r, i+1), f(0, r, i), f(0, r+1, i), f(0, r+1, i+1))]
        F += [(f(0, r, 0), f(1, r, 0), f(1, r+1, 0), f(0, r+1, 0)), (f(1, r, k), f(0, r, k), f(0, r+1, k), f(1, r+1, k))]
    for i in range(k): F += [(f(0, 0, i), f(0, 0, i+1), f(1, 0, i+1), f(1, 0, i)), (f(0, n-1, i+1), f(0, n-1, i), f(1, n-1, i), f(1, n-1, i+1))]
    h.add(vs, [f_[::-1] for f_ in F]); a = [V((q*.72, p.y-.02, .24)), V((q*1.05, p.y-.02, .24)), V((q*1.18, p.y-.02, .30)), V((q*1.26, p.y-.02, .46)), V((p.x, p.y-.06, p.z-.01))]; h.bar(spline(a, 4 if hi else 1), lambda i: (0, 1, 0), .10, .045); h.bar([a[0]+V((0, .02, -.07)), a[2]+V((0, .02, -.05))], Y, .03, .06)
    for e in (-1, 1): h.tube([p+V((e*.13, -.02, 0)), p+V((e*.16, .16, -.06)), p+V((e*.16, .30, -.34)), p+V((e*.14, .42, -.50))], .013, 7 if hi else 3, 'rail')
    for e in (-1, 1): o = p+V((e*.14, .47, -.52)); F_2 = Matrix.Translation(o) @ Matrix.Rotation(math.radians(28), 4, 'X'); h.box((.11, .26, .014), F_2, 'tread', c=0)
def side(h, g, q):
    """One side of the cradle: the bearing head on the leg, the gear case with its worm, the wheel, the arm with the sight."""
    hi = not U.LOD; x = q*.60; sg = U.sg; o = V((x, T0.y, T0.z)); h.lathe([(0, -.05), (.125, -.05), (.125, .13), (.105, .15), (.105, .18), (0, .185)], o, X*q, sg(28)); hi and bolts(h, o+X*q*.15, X*q, .115, 10, .010, .010)
    case(h, (q*.56, .00, .86), (q*.80, .26, 1.14), c=.03, bolted=(q, 0, 0)); h.lathe([(0, 0), (.085, 0), (.085, .30), (.065, .32), (0, .32)], (q*.70, .12, .58), Z, sg(22)); h.lathe([(0, 0), (.10, 0), (.10, .07), (.08, .09), (0, .09)], (q*.79, .13, 1.0), X*q, sg(22)); hi and bolts(h, (q*.86, .13, 1.0), X*q, .09, 6, .009, .008); h.lathe([(0, 0), (.035, 0), (.035, .30), (0, .30)], (q*.74, .24, 1.02), (q*.35, 1, 0), sg(12)); wheel(h, (q*.845, .55, 1.03), (q*.35, 1, 0), .17, 3, 'rail', .014)
    # the bracket outboard with the sight head on its end, the link rod between both sides
    P = [V((q*.62, T0.y+.10, T0.z+.02)), V((q*1.43, T0.y+.16, T0.z+.16)), V((q*1.43, T0.y+.16, T0.z+.26)), V((q*.95, T0.y+.14, T0.z+.24)), V((q*.62, T0.y+.12, T0.z+.30))]; h.plate([V((p.x, T0.y+.16, p.z)) for p in P], Y, .035, holes=[[V((q*.78, T0.y+.16, T0.z+.11)), V((q*1.16, T0.y+.16, T0.z+.17)), V((q*.92, T0.y+.16, T0.z+.19)), V((q*.74, T0.y+.16, T0.z+.24))]] if hi else ()); h.bar([V((q*.62, T0.y+.143, T0.z+.02)), V((q*1.43, T0.y+.143, T0.z+.16))], (0, 0, 1), .11, .018)
    e = V((q*1.38, T0.y+.16, T0.z+.26)); h.lathe([(.07, -.10), (.07, .02), (.085, .03), (.085, .06), (.045, .08), (0, .08)], e, Z, sg(18)); case(h, e+V((-.07, -.10, .07)), e+V((.07, .12, .24)), c=.025); h.lathe([(.055, 0), (.055, .05), (.040, .055), (0, .055)], e+V((0, .12, .155)), Y, sg(18), 'dark'); h.lathe([(0, .056), (.038, .056), (.038, .058), (0, .058)], e+V((0, .12, .155)), Y, sg(16), 'glass'); h.lathe([(.03, 0), (.05, .05), (.05, .09), (0, .09)], e+V((0, -.10, .155)), -Y, sg(16), 'dark')
    c = V((q*.625, T0.y+.06, T0.z+.13)); h.lathe([(.09, 0), (.09, .16), (.11, .17), (.11, .21), (.06, .24), (0, .24)], c, Z, sg(20)); hi and bolts(h, c+Z*.21, Z, .095, 8, .009, .008); h.tube([c+V((q*.05, .05, .17)), e+V((-q*.05, .0, .16))], .018, sg(10)); case(h, c+V((-q*.02, -.20, .0)), c+V((q*.14, -.08, .16)), c=.02)
    cradle(h, (q*1.34, -.42, .62), q); hi and line(h, [(q*.70, .2, .58), (q*.82, .30, .40), (q*.78, .42, .28), (q*.60, .50, .24)], .012)
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); c = .012 if hi else 0; sg = U.sg
    base.lathe([(0, 0), (.72, 0), (.72, .022), (.66, .03), (.62, .075), (0, .075)], (0, 0, 0), Z, 48 if hi else 20); hi and bolts(base, (0, 0, .022), Z, .69, 20, .016, .016)
    # --- the eight-sided bed, its lid, the cable box, the round end of its drive
    O = [(.46, .74), (.84, .44), (.84, -.40), (.42, -.78), (-.42, -.78), (-.84, -.40), (-.84, .44), (-.46, .74)]; h.plate([V((x, y, .31)) for x, y in O], Z, .225); h.plate([V((x*1.012, y*1.012, .325)) for x, y in O], Z, .016); hi and [h.rivet(V((a[0]*1.0, a[1]*1.0, .20)).lerp(V((b[0], b[1], .20)), t), V((b[1]-a[1], a[0]-b[0], 0))*(-1 if (b[1]-a[1])*a[0]+(a[0]-b[0])*a[1] < 0 else 1), .014) for a, b in zip(O, O[1:]+O[:1]) for t in (.12, .88)]
    h.lathe([(0, .325), (.52, .325), (.52, .338), (.49, .342), (0, .342)], (0, -.02, 0), Z, 44 if hi else 18); hi and bolts(h, (0, -.02, .340), Z, .505, 18, .010, .009); case(h, (-.25, .18, .33), (.25, .62, .41), c=.02, bolted=(0, 0, 1)); case(h, (-.30, .60, .12), (.30, .76, .28), c=.02); hi and [h.lathe([(0, 0), (.022, 0), (.022, .02), (.012, .024), (0, .024)], (x, .62, .37), Y, 10) for x in (-.18, -.09, 0, .09, .18)]
    k = 14 if hi else 6; E = [(.42+.13*math.cos(a), .17+.13*math.sin(a)) for a in [pi/2+pi*i/k for i in range(k+1)]]+[(.72+.13*math.cos(a), .17+.13*math.sin(a)) for a in [-pi/2+pi*i/k for i in range(k+1)]]; h.plate([V((x, -.90, z)) for x, z in E], -Y, .16); hi and [hexb(h, V((x, -.90, .17)), -Y, .014, .012, False) for x in (.34, .80)]
    # --- two arched frames fore and aft of each leg meeting at the trunnions, the cross beam between
    for q in (-1, 1):
        x = q*.56; n = 12 if hi else 5; inn = [V((x, .02+.33*math.cos(a), .36+.44*math.sin(a))) for a in [pi*i/n for i in range(n+1)]]; out = [V((x, y, z)) for y, z in ((.62, .33), (.60, .62), (.46, .88), (.20, 1.06), (.02, T0.z-.02), (.0, T0.z+.07), (T0.y-.10, T0.z+.07), (T0.y-.16, T0.z-.06), (-.36, 1.0), (-.44, .66), (-.46, .33))]; h.plate([p+X*q*.05 for p in out+[V((x, -.33, .33))]+inn[::-1]+[V((x, .37, .33))]], X*q, .10)
        h.bar([p+X*q*.05 for p in out[:5]], lambda i: (0, .6, .8), .125, .018); h.bar([p+X*q*.05 for p in out[7:]], lambda i: (0, -1, .2), .125, .018); hi and [hexb(h, V((x+q*.05, y, z)), X*q, .014, .012) for y, z in ((.50, .42), (.49, .58), (.40, .82), (-.395, .42), (-.39, .62), (-.30, .92))]
        side(h, g, q)
    h.lathe([(0, -.55), (.06, -.55), (.06, .55), (0, .55)], (0, .47, .80), X, sg(16)); h.plate([V((a, .505, z)) for a, z in ((-.52, .70), (.52, .70), (.52, .90), (.30, .96), (-.30, .96), (-.52, .90))], Y, .05); h.tube([(-.60, T0.y+.10, T0.z+.33), (.60, T0.y+.10, T0.z+.33)], .020, sg(12)) if False else None; [h.tube(spline([V((e*.10, .56, .40)), V((e*.10, .60, .60)), V((e*.13, .56, .82)), V((e*.3, .50, .95))], 4 if hi else 1), .014, 6 if hi else 3, 'dark') for e in (-1, 1)]
    # --- what lifts: the cradle's cross frame, four long receivers, over each its hopper for the clips, the toothed arc beneath
    M = lambda x, y, z: T0+V((x, y, z)); case(g, M(-.48, -.10, -.12), M(.48, .14, -.035), c=.02); case(g, M(-.48, .30, -.09), M(.48, .42, -.02), c=.015); [case(g, M(q*.465-.022, -.30, -.12), M(q*.465+.022, .46, .09), c=.01) for q in (-1, 1)]; [g.lathe([(0, 0), (.09, 0), (.09, .06), (0, .06)], M(q*.48, 0, 0), X*q, sg(22)) for q in (-1, 1)]; hi and [hexb(g, M(q*.487, y, z), X*q, .010, .009, False) for q in (-1, 1) for y in (-.24, .18, .32, .42) for z in (-.08, .05)]
    for x in XS:
        case(g, M(x-.062, -.36, -.075), M(x+.062, .46, .062), c=.012); g.lathe([(0, .46), (.056, .46), (.056, .52), (.044, .535), (0, .535)], M(x, 0, 0), Y, sg(20)); case(g, M(x-.070, -.84, -.080), M(x+.070, -.36, .070), c=.012); case(g, M(x-.060, -.985, -.072), M(x+.060, -.84, .060), c=.014); g.lathe([(0, 0), (.032, 0), (.032, .012), (0, .012)], M(x, -.985, -.006), -Y, sg(16), 'dark')
        hi and [hexb(g, M(x+e*.05, y, .070), Z, .008, .007, False) for e in (-1, 1) for y in (-.40, -.78)]; hi and [hexb(g, M(x+e*.045, y, .062), Z, .008, .007, False) for e in (-1, 1) for y in (-.28, .0, .22, .40)]
        for e in (-1, 1): g.plate([M(x+e*a, y, z) for a, y, z in ((.035, -.50, .065), (.035, -.80, .065), (.050, -.80, .20), (.078, -.79, .33), (.078, -.53, .33), (.050, -.50, .20))], X*e, .006); g.plate([M(x+e*.052, y, z) for y, z in ((-.56, .07), (-.74, .07), (-.66, .24), (-.63, .24))], X*e, .010)
        g.plate([M(x+a, -.495, z) for a, z in ((-.036, .065), (.036, .065), (.05, .20), (.066, .28), (-.066, .28), (-.05, .20))], Y, .006); g.plate([M(x+a, -.80, z) for a, z in ((-.030, .065), (.030, .065), (.012, .25), (-.012, .25))], -Y, .012)
        hi and line(g, [M(x+.035, .44, .066), M(x+.045, .62, .070), M(x+.040, .85, .060), M(x+.03, 1.02, .05)], .008)
    o = M(.0, 0, 0)
    for q in (-1, 1):
        n = 14 if hi else 6; A = [lerp(-1.50*pi, -.72*pi, i/n) for i in range(n+1)] if False else [lerp(-.95*pi, -.38*pi, i/n) for i in range(n+1)]; P = [M(q*.44, .30*math.cos(a), .30*math.sin(a)) for a in A]; g.plate(P+[M(q*.44, .22*math.cos(a), .22*math.sin(a)) for a in A[::-1]], X*q, .04); hi and [g.box((.04, .020, .016), F_(M(q*.44-q*.02, .299*math.cos(a), .299*math.sin(a)), (0, math.cos(a), math.sin(a)), (0, -math.sin(a), math.cos(a))), 'dark', c=0) for a in [lerp(A[0], A[-1], (i+.5)/24) for i in range(24)]]
    hi and line(g, [M(-.37, .52, .07), M(-.20, .58, .12), M(0, .60, .13), M(.20, .58, .12), M(.37, .52, .07)], .012)
    bars = []
    for i, x in enumerate(XS):
        b = Part('Barrel_Recoil_0'+str(i+1), T0+X*x); o = T0+X*x; n = sg(20); b.lathe([(0, .48), (.040, .48), (.043, .50), (.043, 1.10), (.047, 1.105), (.047, 1.15), (.040, 1.16), (.033, 1.20), (.033, L-.36), (.036, L-.355), (.036, L-.325), (.030, L-.31), (.024, L-.28), (.024, L-.135), (.033, L-.13), (.033, L-.105), (.022, L-.095), (.022, L-.065), (.034, L), (.029, L), (.017, L-.05), (.0165, L-.06)], o, Y, n, 'gun'); b.lathe([(.0165, L-.06), (.0160, L-.22), (0, L-.22)], o, Y, n, 'bore'); bars.append(b)
        b.tube([o+V((0, .56, -.052)), o+V((0, 1.12, -.052)), o+V((0, 1.20, -.045)), o+V((0, L-.34, -.045))], .009, 6 if hi else 3, 'gun'); hi and [b.lathe([(.030, y-.012), (.0365, y-.010), (.0365, y+.010), (.030, y+.012)], o, Y, n, 'gun') for y in (1.32, 1.52)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in XS], soot=(L-.3, L))
