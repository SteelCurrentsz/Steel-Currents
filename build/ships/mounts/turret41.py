"""41 cm/45 twin turret of the Nagato and Mutsu as rebuilt in the 1930s: its plates, the ladder between the guns, the white canvas and the long rangefinder on the roof off photographs of the Nagato's turrets from ahead,
from above and from astern, and of the Mutsu's old No. 4 ashore at Etajima. The outside only."""
from jturret import *
def shape(S, W, GX, port, B, ringr, rf, ears, roof, prof, bore, hoops, band, seed, ribs=()):
    """The twin battleship turrets, both sizes. rf: (y, height over the roof, half length, half depth, half height) of the rangefinder, or None."""
    hi, T0, base, h, c, g = start(S); ring(base, ringr); PW, P0, P1 = port; yr = W.YR; n = len(W.L)
    W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX]); h.lathe([(ringr-.9, .07), (ringr+.16, .07), (ringr+.16, .14), (ringr-.9, .14)], (0, 0, 0), Z, U.sg(96))
    for q in (-1, 1):
        joints(h, W, q, hi); [ear(h, W.frame(W.which(y), q, y, z), r, l) for y, z, r, l in ears]
        y = roof['rungs']; i = W.which(y); p, nn = W.side(i, q, y, .30); steps(h, p, W.side(i, q, y, W.top(0, y).z-.10)[0], nn, w=.42)
        for y in ribs: i = W.which(y); a, nn = W.side(i, q, y, .22); b = W.side(i, q, y, W.top(0, y).z-.10)[0]; seam(h, a, b, nn, .012); hi and [h.rivets([a+Y*e, b+Y*e], nn, .28, .024) for e in (-.09, .09)]
        E = W.edge(q, .40); E[0] = E[0].lerp(E[1], .05); E[-1] = E[-2].lerp(E[-1], .94); rope(h, E, .76, 1.05)
        for y in (-.4, yr+.8): lug(h, *W.side(W.which(y), q, y, .5))
        for i in range(1, n): a, b = W.G[i].lerp(W.G[i+1], .12), W.G[i].lerp(W.G[i+1], .88); z = .95; P = [W.side(i, q, yy, z) for yy in (a.y, b.y)]; (P[0][0]-P[1][0]).length > 1.2 and hi and [h.tube([p[0]+p[1]*.09 for p in P], .019, 7, 'rail')]+[h.tube([p[0], p[0]+p[1]*.09], .016, 6, 'rail') for p in P]
    seams(h, W, roof['seams'], hi)
    a, b = W.face(0, .22), W.face(0, W.slant-.03); ladder(h, a, b, W.nf, w=.34, top=V((0, -1, 0)), mat='paint'); hi and [[hexb(h, W.M(x) @ V((u, v, 0)), W.nf, .024, .022, False) for u, v in rsm(stad(PW+.13, P0, P1, 36), .34)] for x in GX]; h.box((2*W.G[0].x-.3, .16, .05), F_(W.face(0, .03), -Z, Y), c=.01 if hi else 0)
    for x in GX: brow(h, W, x, PW*1.08, P1+PW*.62, .24)
    for x, y in roof['domes']: [dome(h, W.top(q*x, y), .28, .38) for q in ((-1, 1) if x else (1,))]
    for x, y in roof['hatches']: [hatch(h, W.top(q*x, y), .85, .85, W.roofn(y)) for q in ((-1, 1) if x else (1,))]
    for x, y, r in roof['vents']: [cowl(h, W.top(q*x, y), r, r*1.25) for q in ((-1, 1) if x else (1,))]
    for x, y in roof['eyes']: [eye(h, W.top(q*x, y), W.roofn(y), Y) for q in (-1, 1)]
    if rf:
        y, up, half, a, b = rf; z = W.top(0, y).z+up+b; k = 5 if hi else 2; loft(h, [rsec(x, y, z, a*.62, b*.62, b*.5, k) for x in (-half+.6, half-.6)]); [h.plate([V((x+e, y+u, zz)) for u, zz in ((-a*.95, W.top(0, y-a).z-.03), (a*.95, W.top(0, y+a).z-.03), (a*.45, z-.05), (-a*.45, z-.05))], X, .05) for x in (-half*.55, -half*.2, half*.2, half*.55) for e in (0,)]
        for q in (-1, 1): earbox(h, q, y, z, [(half-.95, a, b), (half-.12, a, b), (half, a-.05, b-.05)], r=.16, win=(.62, b*1.05)); hi and [h.tube(rsec(q*x, y, z, a*.62+.012, b*.62+.012, b*.5, 3), .02, 5, closed=True) for x in (half*.25, half*.5)]
    nb = W.back[0]; backdoor(h, yr+.10, 0, 1.28, nb); [louvres(h, V((q*W.G[-1].x*.55, yr+.14, 1.7)), nb, .9, .7) for q in (-1, 1)]; booth(h, W.top(0, roof['booth']))
    bags(c, g, W, S, GX, B, seed); return finish(S, base, h, c, g, GX, prof, bore, hoops, band)
def rsm(P, step): return [(p.x, p.y) for p in resample([V((a, b, 0)) for a, b in P], step, closed=True)]
GX = (-1.22, 1.22); L = 14.55
SPEC = dict(name='41 cm/45 3rd Year Type, twin (Nagato class)', category='Main battery', caliber_mm=410, bore_length_m=18.45, barrel_count=2, spacing=1.22, trunnion=(0, 2.85, 1.50), muzzle=L, recoil=1.15, elev=(-3, 43), traverse=(-150, 150),
            view=3.5, centre=(-.3, 4.9, 2.0), ortho=34, side=(0, 2.9, 1.5), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.4), show=12, clear_r=0, gap=.02, mz=3.0)
W = Facets([(3.35, 5.55), (5.30, 1.80), (5.45, -1.60), (4.55, -6.30), (4.05, -7.00)], (.95, .85, .80, .60, .25), ((2.75, 2.60), (-1.9, 3.02)), 2.90)
def build():
    r = [(.610, .5), (.616, .56), (.616, 3.05), (.610, 3.10), (.590, 3.14), (.570, 5.55), (.565, 5.60), (.500, 5.64), (.490, 7.85), (.430, 7.92), (.372, 11.3), (.308, L-.95), (.308, L-.62), (.345, L-.38), (.350, L-.08), (.342, L)]
    return shape(SPEC, W, GX, (.70, 1.52, 2.90), (.80, 1.60, 2.70, .70, .26, .60, .84, 1.90, .665), 5.0, (-5.35, .34, 5.15, .52, .46), ((3.35, 1.40, .26, .46), (-.3, 1.55, .24, .42)),
        dict(rungs=-2.9, seams=(1.4, -.3, -1.9, -3.9, -6.0), domes=((3.15, 1.2), (0, 1.9)), hatches=((2.3, -2.9),), vents=((3.6, -.6, .24), (1.3, -1.1, .20), (2.9, -4.3, .22)), eyes=((3.5, .6), (3.2, -6.2)), booth=-3.4), r, .205, ((3.09, .611, .045, .008), (5.58, .566, .045, .008), (7.88, .492, .04, .007)), (1.90, 3.02, .616), 21, ribs=(.2, -4.0))
