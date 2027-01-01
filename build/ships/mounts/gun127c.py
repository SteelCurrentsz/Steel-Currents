"""12.7 cm/50 twin, Model C, the gun of the Shiratsuyu, Asashio and Kagero class destroyers, in the shield stiffened after 1935: the outline off the arrangement drawing in the Naval Technical Mission's report on the
Navy's mounts, its bands, rails, hatches and ventilators off a published drawing in perspective. The outside only."""
from hoodturret import *
GX = (-.475, .475); L = 5.10; W_ = 2.04
SPEC = dict(name='12.7 cm/50 twin, Model C (Kagero class)', category='Main battery', caliber_mm=127, bore_length_m=6.265, barrel_count=2, spacing=.475, trunnion=(0, .58, 1.52), muzzle=L, recoil=.50, elev=(-7, 55), traverse=(-180, 180),
            view=1.72, centre=(-.1, 1.1, 1.3), ortho=14, side=(0, .6, .8), hero=(-5.9, 6.3, 3.3), hero2=(5.7, 6.0, 3.6), rear=(-4.9, -7.0, 3.5), show=8, clear_r=0, gap=.01, mz=1.6)
def block(h, O, zb, zt, c=.02, k=1.0, ang=30):
    """A body with upright walls round the outline O, its foot and its top each a plane that falls or rises fore and aft. zb, zt: (height at y = 0, rise a metre ahead)."""
    n = len(O); VS = [V((x, y, zb[0]+zb[1]*y)) for x, y in O]+[V((x*k, y, zt[0]+zt[1]*y)) for x, y in O]; house(h, VS, [tuple(range(n)), tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], c, ang=ang)
def through(a, b):
    """The plane through (y, z) a and b as (height at 0, slope)."""
    m = (a[1]-b[1])/(a[0]-b[0]); return a[1]-m*a[0], m
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); K = 7 if hi else 3; Z0 = .22; rc = .46; sg = U.sg
    base.lathe([(1.0, 0), (1.62, 0), (1.62, .03), (1.52, .04), (1.48, .13), (1.52, .14), (1.52, .18), (1.0, .18)], (0, 0, 0), Z, 60 if hi else 24); hi and bolts(base, (0, 0, .035), Z, 1.57, 30, .018, .018); h.lathe([(0, .185), (1.56, .185), (1.56, .24), (0, .24)], (0, 0, 0), Z, 60 if hi else 24)
    fr = [(W_-rc+rc*math.cos(t), 2.31-rc+rc*math.sin(t)) for t in [pi/2*i/K for i in range(K+1)]]; mir = lambda P: P+[(-x, y) for x, y in P[::-1]]; ya, yb, yc = .42, -.55, -2.83; xc = 1.48; yr = -3.11; ym = -1.75; xm = lerp(W_, xc, (yb-ym)/(yb-yc)); rear = [(xc*math.cos(t)**.8 if t < pi/2-.01 else 0, yc+(yr-yc)*math.sin(t)) for t in [pi/2*i/K for i in range(K+1)]]
    shelf = through((2.31, .98), (.42, 1.50)); r1, r2 = through((1.80, 1.88), (ym, 2.26)), through((ym, 2.26), (yr, 2.00)); foot = (Z0, 0)
    block(h, [(W_, ya)]+fr+[(-x, y) for x, y in fr[::-1]]+[(-W_, ya), (-.80, ya), (-.80, 1.10), (.80, 1.10), (.80, ya)], foot, shelf)
    block(h, [(W_, ya), (W_, yb), (xm, ym), (-xm, ym), (-W_, yb), (-W_, ya), (-.97, ya), (-.97, .03), (.97, .03), (.97, ya)], foot, r1); block(h, [(xm, ym)]+rear+[(-x, y) for x, y in rear[::-1] if x > 0]+[(-xm, ym)], foot, r2, ang=34)
    rs = .30; sh = [(1.0, ya-.02), (1.0, 1.72)]+[(W_-.02-rs+rs*math.cos(t), 1.72-rs+rs*math.sin(t)) for t in [pi/2*(1-i/4) for i in range(5)]]+[(W_-.02, ya-.02)]; [block(h, [(q*x, y) for x, y in sh], (.9, 0), (r1[0]-.004, r1[1])) for q in (-1, 1)]
    roofz = lambda y: r1[0]+r1[1]*y if y > ym else r2[0]+r2[1]*y; half = lambda y: W_ if y >= yb else lerp(W_, xc, (yb-y)/(yb-yc)); rn = lambda y: V((0, -(r1 if y > ym else r2)[1], 1)).normalized(); top = lambda x, y, o=0: V((x, y, roofz(y)+o))
    # --- the middle of the face, bent back over the guns
    H = Hood(1.0, (1.62, 1.12), (1.20, 1.66), (.36, 2.16), (.30, (.05, 1.0)), -.02, GX, .235, S['trunnion'], S['elev'], .155, H0=.9, soft=.62); H.solid(h, depth=.08); [H.boot(c, j, .16, 7, at=.45) for j in (0, 1)]
    for x in (-.93, 0, .93): H.rungs(h, x, .05 if x else .10, .25, .12)
    for q in (-1, 1):
        n = X*q; d = V((q*(xc-W_), yc-yb, 0)).normalized(); nt = V((-d.y, d.x, 0)); nt = nt if nt.x*q > 0 else -nt
        # the bands round the shield, the rail at the roof's edge on its posts
        for z, w in ((.34, .05), (.78, .05), (1.20, .05), (1.66, .045)):
            P = ([V((0, 2.31, z))]+[V((q*x, y, z)) for x, y in fr[::-1]] if z < .95 else [V((q*W_, 1.15 if z < 1.4 else 1.3, z))])+[V((q*W_, yb, z)), V((q*xc, yc, z))]+[V((q*x, y, z)) for x, y in rear[1:]]; N = [Y]*(z < .95)+([V((q*math.cos(t), math.sin(t), 0)) for t in [pi/2*(1-i/K) for i in range(K+1)]] if z < .95 else [n])+[(n+nt).normalized(), nt]+[V((q*x/xc, (y-yc)/.28*.9, 0)).normalized() for x, y in rear[1:]]; h.bar(P, lambda i, N=N: N[i], .022, w)
        E = [V((q*(half(y)-.03), y, roofz(y))) for y in (1.35, .4, yb, ym, yc+.05)]+[V((q*x*.97, y+.04, roofz(y))) for x, y in rear[2:]]; h.tube([p+Z*.15 for p in E], .016, 7 if hi else 3, 'rail'); [h.tube([p-Z*.02, p+Z*.15], .012, 5 if hi else 3, 'rail', cap=False) for p in resample(E, .48)]
        # round ports in the flank under their lids, rungs, the hand rail
        for y, z in ((.95, 1.46), (-.15, 1.44), (-1.45, 1.44)):
            p, m = V((q*half(y), y, z)), (n if y > yb else nt); h.lathe([(.16, 0), (.16, .025), (.135, .035), (.125, .035), (.125, .02), (0, .02)], p, m, sg(24)); h.lathe([(0, .021), (.122, .021), (.122, .045), (.10, .055), (0, .06)], p, m, sg(22)); hi and [h.lathe([(0, -.05), (.018, -.05), (.018, .05), (0, .05)], p+Z*.165+m*.03, Z.cross(m), 8), bolts(h, p+m*.03, m, .147, 8, .009, .008)]
        p0 = V((q*half(-.95), -.95, 0)); steps(h, p0+Z*.35, p0+Z*(roofz(-.95)-.05), nt, w=.34, step=.27); D = V((q*half(-2.25), -2.25, 1.14)); F = F_(D, nt, Z); h.box((.66, 1.44, .045), F, c=.03 if hi else 0); h.box((.56, 1.32, .035), F @ Matrix.Translation(V((0, 0, .04))), c=.02 if hi else 0); hi and grab(h, F @ Matrix.Translation(V((.18, 0, .075))), .2, .06, .010)
        hi and [h.tube([V((q*(W_+.07), y, 1.0)) for y in (1.5, -.45)], .013, 6, 'rail')]+[h.tube([V((q*W_, y, 1.0)), V((q*(W_+.07), y, 1.0))], .011, 5, 'rail') for y in (1.5, .55, -.45)]; hi and h.rivets([V((q*W_, 1.6, .28)), V((q*W_, yb, .28)), V((q*xc, yc, .28))], n, .15, .012)
        # the sights' hatches in the shoulder's front: two leaves in a studded frame, glass between, a shelf lamp's hood above
        x = q*1.42; F = F_((x, 1.72, 1.50), Y, Z); h.box((.64, .62, .045), F, c=.02 if hi else 0); [h.box((.25, .50, .035), F @ Matrix.Translation(V((e*.145, 0, .04))), c=.012 if hi else 0) for e in (-1, 1)]; [h.box((.15, .16, .006), F @ Matrix.Translation(V((e*.145, .08, .075))), 'glass') for e in (-1, 1)]; hi and [hexb(h, F @ V((a*.295, b, .045)), Y, .010, .009, False) for a in (-1, 1) for b in (-.25, -.12, 0, .12, .25)]
        h.bar([V((x-.36, 1.72, 1.84)), V((x+.36, 1.72, 1.84))], Y, .02, .13)
        for a, b, r in ((1.55, 2.02, .12),): z = shelf[0]+shelf[1]*b; cowl(h, V((q*a, b, z-.01)), r, .13)
        for a, b, r in ((1.55, .85, .11), (1.35, -.35, .12), (.62, -1.1, .12), (1.15, -1.95, .12), (.55, -2.55, .12)): cowl(h, top(q*a, b), r, .13)
        hoopr(h, [top(q*.95, .15), top(q*.95, -.75)], .17, r=.012); eye(h, top(q*1.7, .25), rn(0), Y, .05); eye(h, top(q*1.25, -2.5), rn(-2.5), Y, .05); [lug(h, V((q*half(y)*1.0, y, .30)), n if y > yb else nt, .04, .05) for y in (1.5, -2.6)]
        seam(h, V((q*W_, .42, .3)), V((q*W_, .42, roofz(.42)-.04)), n, .010); seam(h, V((q*W_, yb, .3)), V((q*W_, yb, roofz(yb)-.04)), n, .010)
    for y in (.28, yb, ym): seam(h, top(-half(y)+.05, y), top(half(y)-.05, y), rn(y-.01), .010); hi and [h.rivets([top(-half(y)+.15, y+e), top(half(y)-.15, y+e)], rn(y+e), .16, .011) for e in (-.06, .06)]
    hatch(h, top(0, -.25), .62, .62, rn(0)); hatch(h, top(0, -2.15), .66, .66, rn(-2.15)); hi and h.rivets([V((x, 2.33, .30)) for x in (-1.5, 1.5)], Y, .15, .012); [h.tube([V((x-.16, 2.30, z)), V((x-.16, 2.40, z)), V((x+.16, 2.40, z)), V((x+.16, 2.30, z))], .012, 5 if hi else 3, 'rail') for x in (0,) for z in (.45, .68, .90)]
    F = F_((0, yr-.004, 1.18), -Y, Z); h.box((.84, 1.46, .05), F, c=.03 if hi else 0); h.box((.72, 1.34, .035), F @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, F @ V((a*.39, b, .05)), -Y, .013, .011, False) for a in (-1, 1) for b in (-.62, -.31, 0, .31, .62)]
    for i, x in enumerate(GX): o = T0+X*x; sock(g, o, .55, .225, 1.22, .165, seed=i+30, mat='canvas'); collar(g, o, 1.24, .140)
    return finish(S, base, h, c, g, GX, [(.138, .3), (.142, .33), (.142, 1.78), (.137, 1.81), (.122, 2.20), (.118, 2.24), (.104, 2.27), (.090, 3.6), (.078, L-.22), (.078, L-.15), (.092, L-.09), (.094, L-.03), (.090, L)], .0635, ((1.795, .138, .022, .005), (2.23, .118, .022, .005)), (1.26, 1.74, .142))
