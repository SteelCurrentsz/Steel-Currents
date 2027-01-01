"""305 mm/52 triple turret, MK-3-12, of the Gangut class as the Marat, Oktyabrskaya Revolutsiya and Parizhskaya Kommuna carried it: off a photograph of the Marat's fore turret from ahead in 1925 (the tall face laid back, three high oval ports rimmed with laced canvas, the ladder between two of them, the row of box hoods along the roof's front) and one of her sister's guns from abreast (the great bags of canvas hanging under them, the barrels' two steps, the pale bands); this game's own earlier turret (soviet_big.py) gives plan and pitch; gun length, lift and recoil are published figures. The outside only."""
from jdetail import *
from plates41 import rsm
GX = (-2.28, 0, 2.28); L = 12.35
SPEC = dict(name='305 mm/52 triple turret, MK-3-12 (Gangut class)', category='Main battery', caliber_mm=305, bore_length_m=15.24, barrel_count=3, spacing=2.28, trunnion=(0, 2.75, 1.62), muzzle=L, recoil=1.27, elev=(-5, 40), traverse=(-150, 150),
            view=3.35, centre=(-.3, 3.6, 1.9), ortho=32, side=(0, 2.0, 1.3), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.4), show=12, clear_r=0, gap=.02, mz=2.6)
W = Facets([(3.55, 4.95), (4.75, 2.55), (5.05, .20), (4.85, -2.70), (3.90, -4.90), (2.90, -5.70)], (.55, .42, .36, .36, .36, .25), ((2.70, 2.72), (-2.6, 2.95)), 2.80)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); h.dome = base.dome = 4; covered(W); footing(base, h, W, 4.75, hi); PW, P0, P1 = .66, 1.28, 2.52; yr = W.YR; n = len(W.L); sg = U.sg
    W.solid(h, [(x, stad(PW, P0, P1, 34 if hi else 14)) for x in GX], chamfer=.045); h.lathe([(3.9, .10), (4.85, .10), (4.85, .15), (3.9, .15)], (0, 0, 0), Z, sg(80)); roofplates(h, W, (1.3, -.6, -2.6, -4.2), hi, cuts=(1.7,))
    for q in (-1, 1):
        joints(h, W, q, hi)
        for i in range(1, n):                                                    # a broad butt strap over each corner of the flank
            a, b = W.G[i], W.T[i]; nn = (W.L[i][0]+W.L[i-1][0]).normalized(); N = V((q*nn.x, nn.y, nn.z)); F = lambda p: V((q*p.x, p.y, p.z)); t = (b-a).normalized(); h.bar([F(a+t*.10)+N*.004, F(b-t*.10)+N*.004], N, .24, .024); s = V((-N.y, N.x, 0)).normalized(); hi and [h.rivets([F(a+t*.22)+N*.022+s*e, F(b-t*.20)+N*.022+s*e], N, .26, .020) for e in (-.075, .075)]
        for y, z, r, l in ((3.1, 1.55, .17, .46), (-.2, 1.72, .17, .46), (-3.1, 1.72, .16, .42)): sight2(h, W.frame(W.which(y), q, y, z), r, l)
        y = -1.45; i = W.which(y); p, nn = W.side(i, q, y, .30); ladder(h, p, W.side(i, q, y, W.top(0, y).z-.08)[0], nn, w=.38, mat='rail'); E = W.edge(q, .48); E[0] = E[0].lerp(E[1], .30); E[-1] = E[-2].lerp(E[-1], .94); rope(h, E, .80, 1.05)
        for i in range(1, n): a, b = W.G[i].lerp(W.G[i+1], .14), W.G[i].lerp(W.G[i+1], .86); P = [W.side(i, q, yy, .80) for yy in (a.y, b.y)]; (P[0][0]-P[1][0]).length > 1.2 and hi and [h.tube([p[0]+p[1]*.10 for p in P], .019, 6, 'rail')]+[h.tube([p[0], p[0]+p[1]*.10], .016, 5, 'rail') for p in P]
        for y in (1.2, yr+.8): lug(h, *W.side(W.which(y), q, y, .5))
        for x, y in ((3.55, 1.95), (1.15, 2.05)): boxhood(h, W.top(q*x, y), W.roofn(y), .74, .62, .40)
        hatch(h, W.top(q*2.5, -1.6), .85, .85, W.roofn(-1.6)); cowl(h, W.top(q*3.7, -.3), .20, .26); cowl(h, W.top(q*2.4, -4.0), .22, .28); eye(h, W.top(q*3.9, 1.0), W.roofn(1.0), Y); eye(h, W.top(q*2.9, -4.7), W.roofn(-4.7), Y); hi and h.rivets([W.side(W.which(y), q, y, W.top(0, y).z-.24)[0] for y in [lerp(3.9, 2.8, i/3) for i in range(4)]], lambda p: W.side(W.which(p.y), q, p.y, p.z)[1], .30, .020)
        hi and h.rivets([W.face(q*(lerp(W.G[0].x, W.T[0].x, v/W.slant)-.14), v) for v in (.15, 1.2, 2.3)], W.nf, .26, .020)
    dome(h, W.top(0, 2.15), .30, .40); booth(h, W.top(0, -2.9)); cowl(h, W.top(0, -.9), .22, .28); f = W.G[0].x; h.box((2*f-.2, .30, .04), F_(W.face(0, .03)+Y*.15, Z, Y), c=.008 if hi else 0)
    for x in (-1.14,): ladder(h, W.face(x, .22), W.face(x, W.slant-.03), W.nf, w=.40, top=V((0, -1, 0)), mat='rail')
    for x in GX: R = [W.M(x) @ V((u, v, .0)) for u, v in rsm(stad(PW+.10, P0, P1, 36), .17)]; h.tube([p+W.nf*.02 for p in R], .034, 7 if hi else 3, closed=True); hi and [h.rivet(W.M(x) @ V((u, v, .012)), W.nf, .024) for u, v in rsm(stad(PW+.24, P0, P1, 36), .26)]
    nb = V(W.back[0]).normalized(); backdoor(h, yr+.12, 0, 1.28, nb); o = W.G[-1]; zt = W.T[-1].z; xx = W.G[-1].x; at = lambda x, z: (V((x, (nb.dot(o)-nb.z*z)/nb.y, z)), nb); rearwall(h, at, [q*x for x in (.62, xx*.86) for q in (-1, 1)], W.H0+.06, zt-.05, hi, rails=((.85, .85, xx*.78), (.85, -.85, -xx*.78)), lines=((zt-.16, -xx*.95, xx*.95),)); [louvres(h, at(q*xx*.55, 1.75)[0]-Y*.02, nb, .7, .55) for q in (-1, 1)]; lamp(h, at(.85, zt-.45)[0], nb, hi)
    # --- the bags: a great sack under each gun, drawn up to it in hanging folds, its front edge gathered on the barrel
    for i, x in enumerate(GX):
        drape(c, W.M(x), PW+.06, P0, P1, .52, seed=i+31, folds=19); o = T0+X*x; k = 76 if hi else 18; m = 14 if hi else 5; vs = []
        for j in range(m+1):
            t = j/m; y = lerp(.55, 2.55, t); r = lerp(.50, .575, t); d = .46*math.sin(pi*min(1, .18+t*.80))**1.2*(1-t*.55)
            for a in range(k): u = 2*pi*a/k; lo = max(0, -math.sin(u)); f = .050*(.35-abs(math.sin(u*9+.9*math.sin(2*u+i))))*(.3+.7*lo)*(1-.35*t); vs.append(o+V(((r+f)*math.cos(u)*(1-.10*lo*d), y+.05*lo*math.sin(4*u), (r+f)*math.sin(u)-d*lo**1.3)))
        g.add(vs, [(j*k+a, j*k+(a+1) % k, j*k+k+(a+1) % k, j*k+k+a) for j in range(m) for a in range(k)]+[tuple(range(k))[::-1], tuple(m*k+a for a in range(k))], 'canvas')
        hi and g.tube([o+V((.592*math.cos(a), 2.48, .592*math.sin(a))) for a in [2*pi*q_/30 for q_ in range(30)]], .016, 5, 'dark', closed=True)
    r = [(.500, .6), (.506, .66), (.506, 2.95), (.498, 3.0), (.470, 5.55), (.440, 5.62), (.425, 7.30), (.385, 7.36), (.300, 11.2), (.268, L-.9), (.266, L-.34), (.276, L-.30), (.276, L-.04), (.268, L)]
    return finish(S, base, h, c, g, GX, r, .1525, ((5.60, .444, .09, .010), (7.33, .400, .08, .010), (L-.17, .276, .16, .008)), None)
