"""36 cm/45 twin turret of the Fuso class, traced off the photograph Samantha sent (a large display model of the turret): the camera was worked out from 27 marks on it, then the corners of the house, its
three roof panels, the curved back, the drum under it, the two fat vents, the gunlayers' hoods, the steps, the stanchions and the white canvas were set where the marks fall. Numbers off the photo are to
the scale of the guns' spacing. The outside only."""
from traced import *
F0 = 1.28; GX = (-1.19, 1.19); T0 = V((0, 2.95, F0+.72)); L = 12.20
SPEC = dict(name='36 cm/45 41st Year Type, twin (Fuso class)', category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=2, spacing=1.19, trunnion=tuple(T0), muzzle=L, recoil=1.0, elev=(-5, 43), traverse=(-150, 150),
            view=3.0, centre=(-.3, 3.4, 1.9), ortho=30, side=(0, 2.6, 1.3), hero=(-6.6, 5.2, 4.0), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.6), show=12, clear_r=0, gap=.02, mz=2.8)
z = lambda v: F0+v
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    W = House([(2.40, 3.55, z(1.57)), (3.22, 2.83, z(1.577)), (4.07, .18, z(1.605)), (3.22, -4.00, z(2.45)), (2.80, -6.52, z(2.46))], (.96, .92, z(2.44)), (.04, .10, .16, .14, .08), F0)
    W.walls(h, [(x, .66, F0+.16, 1.0) for x in GX])
    # the drum it turns on, three rolled hoops round its head
    base.lathe([(3.6, 0), (4.58, 0), (4.58, .05), (4.50, .07), (4.44, F0-.47), (3.6, F0-.47)], (0, 0, 0), Z, sg(96)); [base.lathe([(4.40, a), (r, a+.012), (r+.02, a+.05), (r, a+.088), (4.40, a+.10)], (0, 0, 0), Z, sg(96)) for a, r in ((F0-.47, 4.60), (F0-.345, 4.56))]; h.lathe([(3.6, F0-.235), (4.50, F0-.235), (4.52, F0-.19), (4.50, F0-.145), (4.30, F0-.13), (4.30, F0+.01), (3.6, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .048), Z, 4.545, 56, .018, .012)
    for q in (-1, 1):
        P = lambda x, y: W.top(q*x, y); nr = W.roofn
        E = W.edge(q, .30); at = lambda y: V((q*next(lerp(b.x*q, a.x*q, (y-b.y)/(a.y-b.y)) for a, b in zip(E, E[1:]) if b.y <= y <= a.y), y, W.z(y)+W.th))
        slackrope(h, [at(y) for y in (3.02, 1.95, .13, -1.35, -2.77, -4.30)]); slackrope(h, [at(y) for y in (-5.05, -5.95, -6.70)]); p = at(-6.70); h.tube([p+Z*1.0, V((p.x*.72, p.y-.42, W.z(p.y-.42)+W.th))], .014, 6 if hi else 3, 'rail')
        drumvent(h, P(1.66, -2.30), nr(-2.30), r=.45, l=.52, up=.74, base=.52); treads(h, P(.80, -5.52), P(2.66, -5.52), Z, w=.52, step=.26); n = W.side(q, -5.52, 1.5)[1]; treads(h, W.side(q, -5.52, z(2.30))[0], W.side(q, -5.52, z(.10))[0], n, w=.44, step=.27)
        t = V((.62*q, 1, 0)); F = F_(P(2.62, 2.10), nr(2.1), V((q*.75, .66, 0))); h.box((.98, .46, .05), F, c=.012 if hi else 0); M = lambda a, b, c_: F @ V((a, b, c_)); h.add([M(-.38, -.15, .05), M(.38, -.15, .05), M(.38, .17, .05), M(-.38, .17, .05), M(-.36, -.13, .17), M(.36, -.13, .17), M(.36, .05, .17), M(-.36, .05, .17)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]); hi and [hexb(h, M(a*.44, b*.17, .05), nr(2.1), .015, .013, False) for a in (-1, 1) for b in (-1, 1)]; h.box((.52, .075, .008), F_((M(0, .17, .05)+M(0, .05, .17))/2, M(0, .12, .12)-M(0, 0, 0), M(0, 0, 1)-M(0, 0, 0)), 'glass', c=0)
        # joints on the flanks where the plates meet, studs along the roof's rim, clips at the foot
        for i in (1, 2, 3, 4): a, b = W.G[i], W.T[i]; n = W.side(q, a.y-.02, z(1))[1]; n = (n+W.side(q, a.y+.02, z(1))[1]).normalized(); seam(h, V((q*a.x, a.y, a.z+.05)), V((q*b.x, b.y, b.z-.02)), n, .014)
        a, n = W.side(q, -4.95, F0+.06); b = W.side(q, -4.95, z(2.40))[0]; seam(h, a, b, n, .012)
        if hi:
            E = W.edge(q, .11); [h.rivets([a.lerp(b, .03), b.lerp(a, .03)], nr((a.y+b.y)/2), .30, .020) for a, b in zip(E, E[1:]) if (a-b).length > .3]
            for y0, y1 in ((2.6, .35), (0, -3.85), (-4.15, -4.85), (-5.9, -6.55)): [h.rivets([W.side(q, y, zz(y))[0] for y in [lerp(y0, y1, i/6) for i in range(7)]], W.side(q, (y0+y1)/2, z(1))[1], .34, .019) for zz in (lambda y: F0+.13, lambda y: W.z(y)-.10)]
            for y in (.18, -4.0): [h.rivets([W.side(q, y+e, F0+.25)[0], W.side(q, y+e, W.z(y)-.2)[0]], W.side(q, y+e, z(1))[1], .30, .019) for e in (-.11, .11)]
        for y in (1.4, -2.2): lug(h, *W.side(q, y, z(.42)))
    for x, y, yaw in ((-1.14, 1.16, -.38), (.84, 1.62, -.38)): periscopebox(h, W.top(x, y), W.roofn(y), yaw, t=.60)
    o = W.top(1.38, 2.14); h.lathe([(0, 0), (.24, 0), (.24, .05), (.19, .06), (.17, .34), (.20, .35), (.20, .42), (.16, .46), (0, .47)], o, W.roofn(2), sg(24)); h.box((.16, .09, .03), F_(o+V((-.07, .165, .25)), (-.38, .92, 0), Z), 'glass', c=0)
    # the after hood: a long box with a round lid, wings beside it
    F = F_(W.top(.20, -5.62), Z, Y); M = lambda a, b, c_: F @ V((a, b, c_)); h.box((1.20, 1.52, .05), F, c=.012 if hi else 0); h.box((1.00, 1.30, .46), F @ Matrix.Translation(V((0, 0, .04))), c=.05 if hi else 0); h.lathe([(0, .50), (.36, .50), (.36, .57), (.31, .62), (0, .65)], M(0, -.18, 0), Z, sg(26)); h.box((.50, .03, .16), F_(M(0, .64, .29), Y, Z), c=.006 if hi else 0); h.box((.42, .11, .012), F_(M(0, .666, .29), Y, Z), 'glass', c=0); grab(h, F_(M(0, -.18, .65), Z, X), .22, .05, .011); hi and [hexb(h, M(a*.55, b*1.2, .05), Z, .016, .014, False) for a in (-1, 1) for b in (-.55, -.18, .18, .55)]
    # joints of the roof's plates, steps up the face between the guns, a strap each side of the slots
    for y in (.18, -4.0): w = W._wx(W.T, y)-.05; seam(h, W.top(-w, y), W.top(w, y), W.roofn(y-.01), .016); hi and [h.rivets([W.top(-w+.2, y+e), W.top(w-.2, y+e)], W.roofn(y+e), .32, .019) for e in (-.10, .10)]
    for a, b in ((-3.95, .13),): seam(h, W.top(0, b), W.top(0, a), W.roofn(-2), .014); hi and [h.rivets([W.top(e, b-.15), W.top(e, a+.15)], W.roofn(-2), .32, .018) for e in (-.10, .10)]
    for x in (-2.15, 0, 2.15): seam(h, W.top(x, 2.75 if x else 2.6), W.top(x, .25), W.roofn(1), .014)
    treads(h, W.ft(0, F0+.18), W.ft(0, z(1.45)), W.nf, w=.40, step=.27); [treads(h, W.top(x, 3.42), W.top(x, 2.52), W.roofn(3), w=.30, step=.20) for x in (0,)]
    for x in GX: [h.bar([W.ft(x+e*.80, F0+.10), W.ft(x+e*.80, z(1.50))], W.nf, .09, .03) for e in (-1, 1)]; hi and [h.rivets([W.ft(x+e*.80, F0+.16)+W.nf*.03, W.ft(x+e*.80, z(1.46))+W.nf*.03], W.nf, .16, .016) for e in (-1, 1)]
    yb = W.T[-1].y; backdoor(h, yb+.03, 0, F0+1.15, (0, -1, 0)); [louvres(h, *[(p, n) for p, n in (W.side(q, yb+.28, F0+1.55),)][0], .62, .46) for q in (-1, 1)]
    for i, x in enumerate(GX):
        flat(c, [W.top(x+a, y)-Z*.03 for a, y in ((-.66, 3.56), (-.66, 2.73), (-.48, 2.55), (.48, 2.55), (.66, 2.73), (.66, 3.56))], Z, 'canvas'); o = T0+X*x; swags(c, o, [(.12, .10, .62, .60), (.30, .10, .84, .80), (.62, .06, .92, .95), (1.00, .14, 1.00, 1.08), (1.36, .12, .95, .98), (1.70, .0, .84, .80), (1.90, -.06, .62, .62)], [(.60, 1.86, .215, .30)], seed=3+i)
        swags(g, o, [(1.30, .07, .52, .52), (1.50, .04, .66, .60), (1.76, -.08, .77, .72), (2.05, -.24, .80, .84), (2.42, -.42, .82, .98), (2.75, -.34, .79, .90), (3.05, -.12, .70, .72), (3.28, .0, .615, .615), (3.42, .0, .60, .60)], [(2.00, 3.02, .20, .25)], seed=9+i); g.lathe([(.600, 3.36), (.640, 3.37), (.640, 3.45), (.600, 3.46)], o, Y, sg(36), 'dark')
    S = SPEC; r = [(.42, .72), (.43, .8), (.43, 2.0), (.52, 2.3), (.52, 3.2), (.575, 3.3), (.575, 5.02), (.50, 5.14), (.485, 5.56), (.470, 5.60), (.352, L-.50), (.352, L-.06), (.344, L)]
    W_ = finish(S, base, h, c, g, GX, r, .178, ((5.58, .483, .05, .008),), None)
    for b, x in zip(W_['parts'][4:], GX): jacket(b, T0+X*x, 3.44, 5.02, .585, r1=.505)
    return W_
