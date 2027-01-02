"""41 cm/45 twin turret of the Nagato and Mutsu as rebuilt in the 1930s: its plates, the ladder between the guns, the white canvas and the long rangefinder on the roof off photographs of the Nagato's turrets from ahead,
from above and from astern, and of the Mutsu's old No. 4 ashore at Etajima. The outside only."""
from jdetail import *
def shape(S, W, GX, port, B, ringr, rf, ears, roof, prof, bore, hoops, band, seed, ribs=()):
    """The twin battleship turrets, both sizes. rf: (y, height over the roof, half length, half depth, half height) of the rangefinder, or None."""
    hi, T0, base, h, c, g = start(S); h.dome = base.dome = 4; covered(W); footing(base, h, W, ringr, hi); PW, P0, P1 = port; yr = W.YR; n = len(W.L)
    W.solid(h, [(x, stad(PW, P0, P1, 34 if hi else 14)) for x in GX], chamfer=.045); h.lathe([(ringr-.9, .10), (ringr+.10, .10), (ringr+.10, .15), (ringr-.9, .15)], (0, 0, 0), Z, U.sg(80)); slabs(h, W, hi, side_in=.27); keys(h, W, hi, step=.34); roofplates(h, W, roof['seams'], hi, cuts=roof.get('cuts', ()))
    for q in (-1, 1):
        [sight2(h, W.frame(W.which(y), q, y, z), r, l) for y, z, r, l in ears]
        y = roof['rungs']; i = W.which(y); p, nn = W.side(i, q, y, .30); ladder(h, p, W.side(i, q, y, W.top(0, y).z-.08)[0], nn, w=.38, mat='rail')
        for y in ribs: i = W.which(y); a, nn = W.side(i, q, y, .22); b = W.side(i, q, y, W.top(0, y).z-.42)[0]; h.bar([a, b], nn, .18, .018); hi and [h.rivets([a+Y*e+nn*.018, b+Y*e+nn*.018], nn, .24, .018) for e in (-.055, .055)]
        E = W.edge(q, .46); E[0] = E[0].lerp(E[1], .05); E[-1] = E[-2].lerp(E[-1], .94); rope(h, E, .76, 1.0)
        for y in (-.4, yr+.8): lug(h, *W.side(W.which(y), q, y, .5))
        for i in range(1, n): a, b = W.G[i].lerp(W.G[i+1], .18), W.G[i].lerp(W.G[i+1], .82); z = .95; P = [W.side(i, q, yy, z) for yy in (a.y, b.y)]; (P[0][0]-P[1][0]).length > 1.2 and hi and [h.tube([p[0]+p[1]*.10 for p in P], .019, 7, 'rail')]+[h.tube([p[0], p[0]+p[1]*.10], .016, 6, 'rail') for p in (P[0], (P[0][0].lerp(P[1][0], .5), P[0][1]), P[1])]
    a, b = W.face(0, .22), W.face(0, W.slant-.03); ladder(h, a, b, W.nf, w=.34, top=V((0, -1, 0)), mat='rail'); hi and [[hexb(h, W.M(x) @ V((u, v, 0)), W.nf, .026, .030, False) for u, v in rsm(stad(PW+.19, P0, P1, 36), .29)] for x in GX]; f = W.G[0].x; h.box((2*f-.2, .36, .04), F_(W.face(0, .03)+Y*.18, Z, Y), c=.008 if hi else 0); h.box((2*f-.2, .06, .08), F_(W.face(0, .03)+Y*.350, Y, Z), c=.008 if hi else 0)
    for x in [GX[0]-PW-.28, GX[0]+PW+.02, GX[1]-PW-.02, GX[1]+PW+.28]: abs(x) < f-.1 and gusset(h, W, x, .50, .36)
    for x in GX: colander(h, W, x, PW*1.20, P1+PW*.50, .46, rows=3)
    for x, y in roof['domes']: [dome(h, W.top(q*x, y), .28, .40) for q in ((-1, 1) if x else (1,))]
    for x, y in roof.get('boxes', ()): [boxhood(h, W.top(q*x, y), W.roofn(y)) for q in ((-1, 1) if x else (1,))]
    for x, y in roof['hatches']: [hatch(h, W.top(q*x, y), .85, .85, W.roofn(y)) for q in ((-1, 1) if x else (1,))]
    for x, y, r in roof['vents']: [cowl(h, W.top(q*x, y), r, r*1.25) for q in ((-1, 1) if x else (1,))]
    for x, y in roof['eyes']: [eye(h, W.top(q*x, y), W.roofn(y), Y) for q in (-1, 1)]
    if rf: y, up, half, a, b = rf; rfbody(h, W, y, W.top(0, y).z+up+b, half, a, b, hi, **roof.get('rf', {}))
    if roof.get('aerial'): aerial(h, W, *roof['aerial'])
    nb = W.back[0]; backdoor(h, yr+.12, 0, 1.28, nb); [louvres(h, V((q*W.G[-1].x*.55, yr+.18, 1.7)), nb, .9, .7) for q in (-1, 1)]; booth(h, W.top(0, roof['booth']))
    n = V(nb).normalized(); o = W.G[-1]; zt = W.T[-1].z; xx = W.G[-1].x; at = lambda x, z: (V((x, (n.dot(o)-n.z*z)/n.y, z)), n); rearwall(h, at, [q*x for x in (xx*.27, xx*.84) for q in (-1, 1)], W.H0+.06, zt-.05, hi, rails=((.85, xx*.34, xx*.78), (.85, -xx*.34, -xx*.78)), lines=((zt-.16, -xx*.95, xx*.95), (W.H0+.10, -xx*.97, xx*.97))); [lamp(h, at(q*xx*.27*1.5, zt-.42)[0], n, hi) for q in (-1, 1)]
    bagged(c, g, W, S, GX, B, seed, 6); return finish(S, base, h, c, g, GX, prof, bore, hoops, band)
def rsm(P, step): return [(p.x, p.y) for p in resample([V((a, b, 0)) for a, b in P], step, closed=True)]
GX = (-1.22, 1.22); L = 14.55
SPEC = dict(name='41 cm/45 3rd Year Type, twin (Nagato class)', category='Main battery', caliber_mm=410, bore_length_m=18.45, barrel_count=2, spacing=1.22, trunnion=(0, 2.85, 1.50), muzzle=L, recoil=1.15, elev=(-3, 43), traverse=(-150, 150),
            view=3.5, centre=(-.3, 4.9, 2.0), ortho=34, side=(0, 2.9, 1.5), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.4), show=12, clear_r=0, gap=.02, mz=3.0)
W = Facets([(3.35, 5.55), (5.30, 1.80), (5.45, -1.60), (4.55, -6.30), (4.05, -7.00)], (.95, .85, .80, .60, .25), ((2.75, 2.60), (-1.9, 3.02)), 2.90)
def build():
    r = [(.610, .5), (.616, .56), (.616, 3.05), (.610, 3.10), (.590, 3.14), (.570, 5.55), (.565, 5.60), (.500, 5.64), (.490, 7.85), (.430, 7.92), (.372, 11.3), (.308, L-1.05), (.306, L-.80), (.318, L-.60), (.352, L-.34), (.358, L-.27), (.358, L-.09), (.346, L-.05), (.346, L)]
    return shape(SPEC, W, GX, (.70, 1.52, 2.90), (.80, 1.60, 2.70, .66, .26, .74, .585, 1.98, .635), 5.0, (-5.35, .30, 5.25, .58, .52), ((3.35, 1.40, .26, .46), (-.3, 1.55, .24, .42)),
        dict(rungs=-2.9, seams=(1.4, -.3, -1.9, -3.9, -6.0), domes=((3.15, 1.2), (0, 1.9)), hatches=((2.5, -2.9),), vents=((3.6, -.6, .24), (1.3, -1.1, .20), (2.9, -4.3, .22)), eyes=((3.5, .6), (3.2, -6.2)), booth=-3.2, cuts=(1.5,), aerial=(lambda y: 4.0 if y > -4 else 3.5, (.9, -1.5, -3.7), 1.55)), r, .205, ((3.09, .611, .045, .008), (5.58, .566, .045, .008), (7.88, .492, .04, .007)), None, 21, ribs=(.2, -4.0))
