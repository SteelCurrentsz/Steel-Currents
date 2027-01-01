"""12-inch/50 triple turret of the Alaska and Guam: the outside sizes off the sheet in the Navy's mount catalogue, its plates and roof off a photograph of the unfinished Hawaii in
January 1947, its sights, rungs, raft and canvas off one of the Guam at Pearl Harbor in February 1945. The outside only."""
from flatturret import *
GX = (-2.49, 0, 2.49); L = 11.43
SPEC = dict(name='12-inch/50 Mark 8, triple (Alaska class)', category='Main battery', caliber_mm=305, bore_length_m=15.24, barrel_count=3, spacing=2.49, trunnion=(0, 2.44, 1.29), muzzle=L, recoil=.91, elev=(-3, 45), traverse=(-150, 150),
            view=3.2, centre=(-.3, 4.2, 2.0), ortho=28, side=(0, 2.0, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=3.0)
W = Walls((3.62, 4.57), (4.72, -.10), (3.66, -7.85), .10, .06, ((2.55, 2.62), (-.2, 2.84)), tip=.16, under=(-5.7, .36))
def build():
    hi = not U.LOD; S = SPEC; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 4.45); PW, P0, P1 = .62, 1.24, 2.34; xs = lambda y: W.side('rs', 1, y, 2.0)[0].x
    W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX])
    for q in (-1, 1):
        straps(h, W, q, hi); pr = lambda y, z, w='rs': W.side(w, q, y, z)
        F = W.frame('fs', q, 1.45, 2.02); sight(h, F, .66, .58, .48, q); sight(h, W.frame('fs', q, .75, 1.20), .66, .58, .48, q); sight(h, W.frame('rs', q, -1.15, 1.90), .62, .54, .46, q)
        a, n = pr(-2.05, .42); b, _ = pr(-2.05, W.H-.04); ladder(h, a, b, n, top=V((-q, 0, 0))); floatr(h, W.frame('rs', q, -3.55, 1.62), 2.05, 1.10, .18)
        rangebox(h, q, xs(-6.05), -6.80, -5.30, W.H-.14, W.H-1.42, 1.85, xs); hoopr(h, [V((q*(xs(y)-.12), y, W.H)) for y in (-.6, -2.9)], .28); hoopr(h, [V((q*(xs(y)-.12), y, W.H)) for y in (-3.3, -5.0)], .28)
        for y in (-2.9, -4.5): lug(h, pr(y, W.H-.24)[0], n)
        L_ = [pr(y, .58 if y > -5.7 else .80)[0]+n*.14 for y in (-5.2, -7.5)]; h.tube([L_[0]-n*.14]+L_+[L_[1]-n*.14], .022, 7 if hi else 3, 'rail')
    for y in (1.15, -1.55):                                                       # the broad welded straps across the roof, their countersunk studs in pairs
        x = xs(min(y, -.3))-.28 if y < 0 else 3.95; h.bar([W.top(-x, y)+Z*.001, W.top(x, y)+Z*.001], Z if y < W.YB else W.rf[0], .40, .014); hi and [h.rivet(W.top(u+e, y+f)+Z*.014, Z, .026) for u in [-x+.35+(2*x-.7)*i/6 for i in range(7)] for e in (-.08, .08) for f in (-.10, .10)]
    for y in (-3.9, -5.9): seam(h, W.top(-xs(y)+.15, y), W.top(xs(y)-.15, y), Z, .010)
    for x in (-1.245, 1.245): steps(h, W.face(x, .25), W.face(x, W.slant-.10), W.nf, w=.36)
    for x in (-3.42, 3.42): hi and h.rivets([W.face(x, .3), W.face(x, W.slant-.3)], W.nf, .30, .024)
    h.box((6.9, .16, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0); hoopr(h, [W.top(x, 2.40) for x in (-3.3, -1.3)], .24); hoopr(h, [W.top(x, 2.40) for x in (1.3, 3.3)], .24)
    for x in (-1.15, 1.15): hi and periscope(h, W.top(x, -2.1), .11, .92); hi or h.lathe([(.12, 0), (.12, .92), (0, .92)], W.top(x, -2.1), Z, 8)
    periscope(h, W.top(.55, 1.72), .17, .34); [periscope(h, W.top(q*3.3, .55), .15, .38) for q in (-1, 1)]; [hatch(h, W.top(q*2.15, -3.0), .82, .82) for q in (-1, 1)]; hatch(h, W.top(0, -6.9), .80, .80); [cowl(h, W.top(q*2.5, -7.0), .20, .28) for q in (-1, 1)]
    for q in (-1, 1): eye(h, W.top(q*2.9, 1.75), W.rf[0], Y); eye(h, W.top(q*2.9, -7.4), Z, Y); louvres(h, V((q*2.0, W.cen(1.8)+.16*2.0/3.66, 1.85)), V((q*W.back[0].x, W.back[0].y, 0)), .95, .62)
    nb = V((W.back[0].x, W.back[0].y, 0)); steps(h, V((.55, W.cen(1)+.024, .62)), V((.55, W.cen(1)+.024, W.H-.08)), nb); seam(h, V((0, W.cen(1)-.001, .55)), V((0, W.cen(1)-.001, W.H-.05)), -Y)
    for i, x in enumerate(GX):
        bag(c, W.M(x), .84, 1.24, 2.36, .74, .32, seed=i+71); o = T0+X*x; sock(g, o, .80, .80, 2.12, .560, seed=i+71); collar(g, o, 2.15, .525)
        prof = [(.476, .70), (.482, .75), (.482, 3.00), (.476, 3.05), (.455, 3.08), (.440, 4.10), (.412, 5.00), (.406, 5.04), (.388, 5.07), (.335, 7.20), (.285, 9.30), (.250, 10.9), (.246, L-.20), (.244, L)]
        bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, prof, .1524, hoops=((3.03, .479, .035, .007), (5.03, .406, .03, .006)), band=(2.26, 2.98, .482)))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-1.1, L-.05))
