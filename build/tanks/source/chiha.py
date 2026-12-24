"""Type 97 Chi-Ha Shinhoto: the medium tank with the long 47 mm Type 1 in its new three-man turret (1942).
5.52 m by 2.33, plates 8 to 25 mm riveted to angle irons; Hara's bell-crank suspension with its springs laid along the hull."""
from tankkit import *
import marks
FY = 1.180; DK = 1.47; RING = (-.13, DK, .16); TRUN = (0, .335, .86); TX = 1.005; WY, WR = .335, .270
WZ = [1.76, 1.03, .36, -.32, -.99, -1.70]; SPR = (2.42, .80); IDY = .645; ROLL = [(1.36, .905, .085), (.05, .905, .085), (-1.30, .895, .085)]

def seam(p, a, b, n, step=.075, r=.0095):
    """A row of rivets along a plate's edge."""
    L = (Vector(b)-Vector(a)).length; bolts_line(p, a, b, max(2, round(L/step)), n, r, fn='riv')
def plate(p, pts, th, out, rows=(), mat=None, inset=.028):
    """A riveted plate: rows of rivets a little in from the edges named."""
    P = [Vector(q) for q in pts]; m_ = (P[1]-P[0]).cross(P[2]-P[0]).normalized()
    if m_.dot(Vector(out)) < 0: P = P[::-1]; m_ = -m_; rows = [(len(P)-2-i) % len(P) for i in rows]
    if all(abs((q-P[0]).dot(m_)) < .0015 for q in P): slab(p, pts, th, out=out, mat=mat)
    else:       # a plate that is not flat is folded along whichever diagonal stands out
        o_ = Vector(out); k = 0 if (P[0]+P[2]).dot(o_) > (P[1]+P[3]).dot(o_) else 1
        for t in ((k, k+1, k+2), (k+2, k+3, k+4)): slab(p, [tuple(P[i % 4]) for i in t], th, out=out, mat=mat, c=.0008)
    c = sum(P, Vector((0, 0, 0)))/len(P); n = (P[1]-P[0]).cross(P[2]-P[1]).normalized(); n = n if n.dot(Vector(out)) > 0 else -n
    for i in rows:
        a, b = P[i], P[(i+1) % len(P)]; e = (b-a).normalized(); inn = n.cross(e); inn = inn if inn.dot(c-a) > 0 else -inn; seam(p, a+inn*inset+e*.05, b+inn*inset-e*.05, n)

def hull(p):
    p.mat = 'paint'
    side = [(2.66, .92), (2.30, 1.15), (-2.10, 1.18), (-2.50, 1.08), (-2.62, .86), (-2.40, .46), (-2.18, .34), (2.12, .34), (2.50, .46), (2.68, .70)]
    def half(p):
        p.mat = 'paint'
        p.side(side, .015, .745, mat='plain'); seam(p, (.754, .40, -2.05), (.754, .40, 2.05), (1, 0, 0)); seam(p, (.754, 1.10, -2.0), (.754, 1.10, 2.2), (1, 0, 0))
        # track guards: flat, a rolled edge, dropping at the ends
        S = [(2.44, FY-.02), (2.30, FY), (-2.42, FY), (-2.62, 1.11), (-2.80, .98)]; sheet(p, S, .755, 1.165, .008); p.tube([(1.165, y, z) for z, y in S], .008, 6)
        for z in (2.1, 1.35, .6, -.15, -.9, -1.65, -2.3): p.side([(z-.006, 0), (z+.006, 0), (z+.006, .1), (z-.006, .1)], .1, 0) if 0 else p.bar((.76, 1.04, z), (1.10, FY-.008, z), .03, .008, 'plain'); p.rivet(.86, FY+.004, z, .010); p.rivet(1.06, FY+.004, z, .010)
        # superstructure's sloping side, narrowing aft along the engine
        plate(p, [(1.09, FY, 1.10), (.835, DK, 1.02), (.815, DK, -.38), (1.115, FY, -.38)], .020, (1, .8, 0), (1, 2, 3))
        plate(p, [(1.115, FY, -.38), (.815, DK, -.38), (.755, 1.385, -1.90), (.80, FY, -1.90)], .012, (1, .8, 0), (0, 1, 3)); plate(p, [(.80, FY, -1.90), (.755, 1.385, -1.90), (.75, 1.20, -2.32), (.75, FY, -2.32)], .012, (1, .3, 0), (0,))
        # the final drive's cover forward, idler bracket aft
        p.lathe([(0, -.05), (.235, -.05), (.235, .04), (.21, .075), (.13, .09), (.12, .14), (0, .14)], .76, SPR[1], SPR[0]-.0, 'x', 40, 'cast'); p.bolts(12, .215, .805, SPR[1], SPR[0], 'x', .012); p.box(.09, .16, .34, .80, IDY, IDZ+.10, .02, 'cast'); p.cyl(.05, .16, .84, IDY, IDZ, 'x', 20, .008, 'steel')
        for z, y, r in ROLL: p.box(.05, .13, .12, .775, y, z, .01, 'cast'); p.cyl(.03, .22, .88, y, z, 'x', 14, .004, 'steel')
        # suspension. The four middle wheels: pairs on a rocking beam, each hung on a bell crank whose other arm works a spring lying along the hull
        for s, zc in ((1, .695), (-1, -.655)):
            zp, yp = zc+s*.32, .735
            for x in (.845, .925): p.side([(zp-s*.055, yp+.05), (zp+s*.055, yp+.05), (zp+s*.065, yp-.02), (zc+s*.05, .50), (zc-s*.05, .50), (zc-s*.05, yp-.08), (zc-s*.04, yp+.03)], .018, x, c=.004, mat='wheel')
            p.cyl(.050, .20, .86, yp, zp, 'x', 20, .008, 'cast'); p.cyl(.032, .15, .885, yp-.02, zc-s*.05, 'x', 14, .005, 'steel')
            for x in (.875, 1.135) if 0 else (.875,): p.side([(zc-.375, WY-.035), (zc-.375, WY+.040), (zc-.10, .515), (zc+.10, .515), (zc+.375, WY+.040), (zc+.375, WY-.035), (zc+.12, .425), (zc-.12, .425)], .045, x, c=.008, mat='wheel')
            p.cyl(.045, .16, .885, .475, zc, 'x', 20, .008, 'cast'); p.bolt(.967, .475, zc, .022, ax='x', mat='steel'); p.bolt(.965, yp, zp, .024, ax='x', mat='steel')
            p.cyl(.020, .20, .885, yp-.02, zc-s*.15, 'z', 12, .003, 'steel')
        p.lathe([(.0, -.50), (.060, -.50), (.072, -.485), (.072, .485), (.060, .50), (0, .50)], .885, .715, .02, 'z', 28); [p.ring(.074, .008, .885, .715, .02+q, 'z', 28, 6) for q in (-.42, 0, .42)]; [p.box(.12, .05, .06, .80, .715, .02+q, .008) for q in (-.35, .35)]
        # and the end ones, each on its own crank with a spring in a tube slanting in
        for s, zw in ((1, WZ[0]), (-1, WZ[-1])):
            zp, yp = zw+s*.045, .700; a = Vector((.875, .735, zw+s*.02)); b = Vector((.875, .585, zw-s*.72))
            for x in (.84, .915): p.side([(zp-.05, yp+.09), (zp+.05, yp+.09), (zp+.10, yp-.04), (zw+.05, WY-.04), (zw-.05, WY-.04), (zp-.10, yp-.04)], .018, x, c=.004, mat='wheel')
            d = (b-a).normalized()
            with p.at(frame(a, d)): p.lathe([(0, .06), (.058, .06), (.068, .075), (.068, .60), (.055, .615), (.055, .66), (0, .66)], ax='z', seg=26); [p.ring(.070, .007, 0, 0, q, 'z', 26, 6) for q in (.12, .54)]; p.cyl(.02, .12, 0, 0, .02, 'z', 12, .003, 'steel')
            p.box(.16, .10, .08, .82, b.y+.02, b.z+s*.03, .012, 'cast'); p.cyl(.045, .18, .86, yp-.02, zp, 'x', 20, .008, 'cast'); p.bolt(.955, yp-.02, zp, .022, ax='x', mat='steel'); p.cyl(.042, .14, .89, WY, zw, 'x', 18, .006, 'cast')
        # mufflers over the after guards, in perforated guards; the pipe from the engine, the tail
        with p.at(T(.965, 1.285, -2.13)):
            p.lathe([(0, -.31), (.05, -.31), (.088, -.285), (.092, -.27), (.092, .27), (.088, .285), (.05, .31), (0, .31)], ax='z', seg=32, mat='burnt'); p.tube([(0, 0, .28), (.0, .0, .36), (-.05, 0, .43), (-.18, .02, .44)], .034, 14, 'burnt'); p.tube([(0, 0, -.29), (0, 0, -.37), (.012, -.01, -.46)], .030, 14, 'burnt'); p.cyl(.025, .004, .0125, -.0105, -.4605, 'z', 14, .001, 'bore')
            A = [-.35+(pi+.70)*i/14 for i in range(15)]; o = [(.118*math.cos(a), .112*math.sin(a)) for a in A]
            p.loft([[(x, y, z) for x, y in o]+[(x*.965, y*.965, z) for x, y in o[::-1]] for z in (-.29, .29)], 'paint', strip=True)
            for i in range(9):
                for j in range(7): a = .15+(pi-.30)*(j+.5*(i % 2))/6.5; q = .1165; p.cyl(.0105, .0025, q*math.cos(a)*1.012, q*.952*math.sin(a)*1.012, -.24+.06*i, 'z', 8, .0005, 'dark', r=frame((0, 0, 0), (math.cos(a), math.sin(a), 0)))
            for z in (-.27, .27): p.tube([(x*1.02, y*1.02, z) for x, y in o], .01, 4, 'steel', sq=(.028, .005)); p.box(.24, .02, .04, 0, -.095, z, .004)
        # towing hooks
        p.side([(2.55, .60), (2.74, .60), (2.79, .56), (2.79, .50), (2.75, .47), (2.70, .50), (2.72, .54), (2.55, .52)], .035, .52, c=.006, mat='cast'); p.box(.12, .16, .02, .52, .56, 2.585, .006, 'cast', RX(.3)); p.side([(-2.42, .62), (-2.62, .60), (-2.67, .55), (-2.66, .49), (-2.60, .47), (-2.57, .51), (-2.42, .52)], .035, .55, c=.006, mat='cast')
    both(p, half)
    W = .742
    p.box(1.47, .010, 4.3, 0, .348, -.03, .002, 'plain')
    # nose: the long glacis, the plate that turns under, its lower half
    plate(p, [(-W, 1.150, 2.30), (W, 1.150, 2.30), (W, .925, 2.655), (-W, .925, 2.655)], .017, (0, 1, .7), (0, 1, 2, 3)); plate(p, [(-W, .925, 2.655), (W, .925, 2.655), (W, .70, 2.675), (-W, .70, 2.675)], .025, (0, 0, 1), (1, 3)); plate(p, [(-W, .70, 2.675), (W, .70, 2.675), (W, .46, 2.495), (-W, .46, 2.495)], .020, (0, -.5, 1), (0, 1, 3)); slab(p, [(-W, .46, 2.495), (W, .46, 2.495), (W, .34, 2.11), (-W, .34, 2.11)], .012, out=(0, -1, .3), mat='plain')
    sh = lambda z: 1.150+(FY+.03-1.150)*(2.30-z)/1.05       # her foredeck, over the gearbox
    plate(p, [(-.80, sh(1.0), 1.0), (.80, sh(1.0), 1.0), (.755, 1.150, 2.30), (-.755, 1.150, 2.30)], .012, (0, 1, 0), (1, 2, 3))
    for s in (-1, 1):       # the gearbox doors, their hinges and catches
        with p.at(T(s*.36, sh(1.98), 1.98) @ RX(math.atan(.06/1.05))): p.flat(rrect(-.245, -.19, .245, .19, .03, 3), .014, .010, c=.004); [hinge(p, x, .016, -.195, .12, .013) for x in (-.14, .14)]; handle(p, (-.05, .017, .10), (.05, .017, .10), .035, .008); [p.box(.03, .02, .06, x, .022, .175, .004, 'steel') for x in (-.17, .17)]
    lamp(p, 0, 1.245, 2.44, .098, .15, .05); p.lathe([(.104, -.02), (.110, -.02), (.110, .03), (.104, .03), (.104, -.02)], 0, 1.245, 2.44, 'z', 32)
    # superstructure front: the gunner's flat plate to port, the driver's rounded box to starboard
    pl = [(1.09, 1.10), (.93, 1.255), (.13, 1.270), (-.02, 1.38), (-.12, 1.52), (-.30, 1.625), (-.52, 1.625), (-.72, 1.54), (-.90, 1.34), (-1.02, 1.17), (-1.09, 1.10)]
    pt = [(.835, 1.02), (.74, 1.130), (.13, 1.150), (.02, 1.27), (-.10, 1.42), (-.31, 1.530), (-.51, 1.530), (-.66, 1.45), (-.755, 1.26), (-.80, 1.10), (-.835, 1.02)]
    def smooth(P, y): return [(x, y, z) for x, z in P]
    B, U = smooth(pl, 1.175), smooth(pt, DK-.007); inn = lambda P: [(x*.97, y, z-.022) for x, y, z in P]
    p.loft([a+b for a, b in ((B, inn(B)[::-1]), (U, inn(U)[::-1]))], strip=True)
    C = Vector((0, 0, .3))
    for P, Q, f in ((B, U, .10), (B, U, .90)):
        R = [Vector(a).lerp(Vector(b), f) for a, b in zip(P, Q)]
        for i, (a, b) in enumerate(zip(R, R[1:])):
            t = (b-a).normalized(); u = (Vector(U[i])-Vector(B[i])).normalized(); n = t.cross(u); n = n if n.dot(a-C) > 0 else -n; seam(p, a+t*.03, b-t*.03, n)
    plate(p, smooth([(x*1.004, z+.005) for x, z in pt], DK)+[(-.815, DK, -.38), (.815, DK, -.38)], .012, (0, 1, 0), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12))
    # bow gun in its ball, a Type 97 in its armoured jacket
    n = Vector((0, .125, DK-FY)).normalized(); n = Vector((0, n.y, n.z)); zf = lambda y: 1.262-(y-1.175)*.42
    with p.at(frame((.42, 1.325, zf(1.325)), (0, .39, 1))):
        p.front(rrect(-.21, -.125, .21, .125, .02, 3), .014, .008, (), 'paint'); [p.rivet(x, y, .015, .010, ax='z') for x in (-.18, -.06, .06, .18) for y in (-.10, .10)]
        cast(p, [[(r*math.cos(t), r*math.sin(t), z) for t in [2*pi*i/14 for i in range(14)]] for r, z in ((.122, .0), (.120, .03), (.105, .058), (.088, .066), (.078, .060))], 56, 4, 'cast', .001)
    with p.at(T(.42, 1.335, zf(1.325)+.03)): mg97(p)
    # driver's port: a hinged shutter with its slit; his pistol port to starboard of it
    with p.at(frame((-.41, 1.345, 1.575), (0, .32, 1))): p.front(rrect(-.115, -.075, .115, .075, .015, 3), .022, .012, (), 'paint', .005); p.box(.15, .008, .01, 0, .005, .022, .002, 'dark'); hinge(p, 0, .082, .010, .18, .012, RX(pi/2)); [p.box(.02, .03, .02, x, -.075, .022, .004, 'steel') for x in (-.07, .07)]
    with p.at(frame((-.80, 1.33, 1.375), (-.75, .35, .55))): p.front(rrect(-.07, -.055, .07, .055, .012, 3), .02, .010, (), 'paint', .004); p.box(.09, .007, .01, 0, 0, .02, .002, 'dark'); hinge(p, 0, .06, .010, .10, .010, RX(pi/2))
    for s, z in ((1, .20), (-1, .20), (1, -.10)):
        q = Vector((s*(1.10-.27*.52), 1.325, z))
        with p.at(frame(q, (s, 1.0, 0))): p.lathe([(.055, -.004), (.055, .010), (.045, .016), (0, .018)], ax='z', seg=22); p.cyl(.012, .02, 0, 0, .02, 'z', 10, .003, 'steel')
    with p.at(T(-.40, DK, 1.14)): p.flat(rrect(-.22, -.16, .22, .16, .03, 3), .014, .010, c=.004); [hinge(p, x, .016, -.17, .10, .012) for x in (-.12, .12)]; handle(p, (-.05, .016, .08), (.05, .016, .08), .035, .008)
    p.lathe([(.60, 0), (.60, .035), (.56, .035)], RING[0], DK, RING[2], 'y', 64, 'plain')
    # engine deck: falling aft in two slopes, louvred doors, side intakes under their hoods
    y = lambda z: DK-(DK-1.385)*(-.38-z)/1.52
    plate(p, [(-.815, DK, -.38), (.815, DK, -.38), (.755, 1.385, -1.90), (-.755, 1.385, -1.90)], .010, (0, 1, 0), (1, 2, 3)); plate(p, [(-.755, 1.385, -1.90), (.755, 1.385, -1.90), (.75, 1.20, -2.32), (-.75, 1.20, -2.32)], .010, (0, 1, -.4), (0, 1, 2, 3))
    with p.at(T(0, y(-1.22), -1.22) @ RX(-math.atan(.085/1.52))):
        p.box(.52, .016, 1.02, 0, .010, 0, .004); p.box(.42, .006, .92, 0, .020, 0, .001, 'dark'); [p.box(.42, .030, .008, 0, .030, -.44+.88*i/19, .002, r=RX(.6)) for i in range(20)]
        for x in (-.235, .235): p.box(.05, .030, 1.02, x, .024, 0, .005); [p.rivet(x, .038, q, .009) for q in (-.45, -.27, -.09, .09, .27, .45)]
        for z in (-.485, .485): p.box(.52, .030, .05, 0, .0245, z, .005)
        for s in (-1, 1): p.box(.30, .014, .40, s*.47, .009, .22, .003); [hinge(p, s*.47+q, .014, .43, .08, .011) for q in (-.09, .09)]; handle(p, (s*.47-.05, .015, .06), (s*.47+.05, .015, .06), .035, .008); p.box(.30, .014, .40, s*.47, .009, -.25, .003); [p.rivet(s*.47+a*.13, .016, -.25+b*.17, .009) for a in (-1, 0, 1) for b in (-1, 1)]; p.lathe([(.06, 0), (.06, .02), (.045, .03), (0, .032)], s*.47, .016, -.22, 'y', 22)
    with p.at(T(0, 1.292, -2.11) @ RX(-math.atan(.185/.42))): p.flat(rrect(-.56, -.15, .56, .15, .03, 3), .012, .010, c=.003); [hinge(p, x, .015, .155, .13, .013) for x in (-.36, 0, .36)]; [handle(p, (x-.05, .016, -.08), (x+.05, .016, -.08), .035, .008) for x in (-.28, .28)]
    for s in (-1, 1):
        for i in range(6): z = -.62-.105*i; k = (-.38-z)/1.52; xb = 1.115-.315*k; xt = .815-.06*k; ym = 1.30; f = (ym-FY)/(DK-.05-FY); x = xb+(xt-xb)*f; p.box(.012, .13, .070, s*(x+.004), ym, z, .003, 'dark', RZ(s*.80)); p.box(.035, .012, .080, s*(x+.030), ym+.035, z, .003, r=RZ(-s*.3))
    # stern plates, the starting crank's cover, the tow rope looped on its hooks, tail lamp
    plate(p, [(-.75, 1.20, -2.32), (.75, 1.20, -2.32), (.742, 1.08, -2.50), (-.742, 1.08, -2.50)], .012, (0, 1, -1), (1, 3)); plate(p, [(-W, 1.08, -2.50), (W, 1.08, -2.50), (W, .86, -2.62), (-W, .86, -2.62)], .012, (0, .4, -1), (0, 1, 2, 3)); plate(p, [(-W, .86, -2.62), (W, .86, -2.62), (W, .46, -2.40), (-W, .46, -2.40)], .020, (0, -.4, -1), (0, 1, 3)); slab(p, [(-W, .46, -2.40), (W, .46, -2.40), (W, .34, -2.18), (-W, .34, -2.18)], .012, out=(0, -1, -.3), mat='plain')
    with p.at(frame((0, .97, -2.56), (0, .48, -1))): p.lathe([(.11, 0), (.11, .014), (.095, .02), (0, .022)], ax='z', seg=36); p.bolts(6, .085, 0, 0, .018, 'z', .010)
    cable(p, [(.10, .74, -2.575), (.24, .72, -2.575), (.44, .78, -2.60), (.52, .92, -2.61), (.42, 1.035, -2.565), (.18, 1.075, -2.545), (-.18, 1.075, -2.545), (-.42, 1.035, -2.565), (-.52, .92, -2.61), (-.44, .78, -2.60), (-.24, .72, -2.575), (-.10, .74, -2.575)], .012, n=7)
    for x in (-.50, .50): p.box(.05, .03, .06, x, .93, -2.615, .006, 'steel')
    lamp(p, .66, 1.17, -2.45, .032, .05, .04, (0, 0, -1))
    # what is strapped on her guards, which are only a hand wide beside the fighting compartment: the shovel and the sledge aft, where her side draws in
    shovel(p, T(1.055, FY+.004, -1.12) @ RY(pi+.115), .95); crowbar(p, T(1.137, FY+.004, .32), 1.35, .013); sledge(p, T(-1.108, FY+.004, -.60) @ RY(pi-.075), .70); jack(p, T(-1.01, FY+.072, -1.30) @ RZ(0) @ RX(pi/2) @ T(0, -.23, 0), .72); [p.box(.03, .10, .035, -1.01+q, FY+.05, -1.30, .004) for q in (-.085, .085)]
    p.box(.24, .15, .48, 1.0, FY+.08, 1.62, .008); p.box(.25, .012, .49, 1.0, FY+.158, 1.62, .003); [p.box(.03, .05, .006, 1.0+q, FY+.135, 1.868, .002, 'steel') for q in (-.07, .07)]; p.box(.20, .10, .30, -1.01, FY+.055, 1.80, .008, 'wood'); [p.box(.21, .008, .03, -1.01, FY+.109, 1.80+q, .002, 'steel') for q in (-.09, .09)]
    aerial(p, .97, FY, -.20 if 0 else .95, 1.6)
def mg97(p, L=.42):
    """The 7.7 mm Type 97: only its ribbed armoured jacket shows."""
    p.lathe([(.066*math.sin(t), .066*math.cos(t)) for t in [pi*.6*(1-i/8) for i in range(9)]], ax='z', seg=28, mat='cast')
    p.lathe([(.030, .03), (.030, .06), (.038, .065), (.038, L-.06), (.030, L-.03), (.018, L-.01), (.014, L), (.005, L), (.005, L-.04)], ax='z', seg=20, mat='gun'); [p.lathe([(.040, z), (.0425, z+.004), (.0425, z+.012), (.040, z+.016)], ax='z', seg=20, mat='gun') for z in (.09, .15, .21, .27, .33)]; p.cyl(.011, .012, .045, .025, .045, 'z', 12, .002, 'dark')

def turret(p):
    p.lathe([(.575, 0), (.575, .05), (.5, .05)], ax='y', seg=64, mat='plain'); p.mat = 'paint'
    H = [(.545, -.965), (.640, -.40), (.665, .05), (.640, .32), (.545, .60), (.40, .82), (.345, .905)]
    plan = H+[(-x, z) for x, z in H[::-1]]; ZT, ZR = .56, -.12
    def yt(z): return .625 if ZR <= z <= ZT else .625-(ZR-z)*.075 if z < ZR else .625-(z-ZT)*.42
    def up(x, z, k=1.): return (x*(1-.22*k), z*(1-.05*k) if z > 0 else z+.055*k)
    T0 = [(x, .042, z) for x, z in plan]; T1 = [(up(x, z)[0], yt(up(x, z)[1]), up(x, z)[1]) for x, z in plan]
    p.loft([T0, T1])
    m = len(plan)
    for f in (.07, .93):
        for i in range(m):
            a, b = [Vector(T0[j]).lerp(Vector(T1[j]), f) for j in (i, (i+1) % m)]; t = (b-a).normalized(); u = (Vector(T1[i])-Vector(T0[i])).normalized(); n = u.cross(t); n = n if n.dot(a-Vector((0, .3, 0))) > 0 else -n
            if (b-a).length > .12 and i != len(H)-1: seam(p, a+t*.03, b-t*.03, n, .085)
    # her roof: three plates, falling fore and aft
    for zs, n in (((ZT, ZR), (0, 1, 0)), ((ZR, -.905), (0, 1, -.1)), ((.855, ZT), (0, 1, .4))):
        def xw(z):
            for (x0, y0, z0), (x1, y1, z1) in zip(T1[:len(H)], T1[1:len(H)]):
                if z0 <= z <= z1: return x0+(x1-x0)*(z-z0)/(z1-z0)
            return T1[0][0] if z < 0 else T1[len(H)-1][0]
        a, b = zs; Z = sorted({a, b} | {z for _, _, z in T1[:len(H)] if b < z < a}, reverse=True); L = [(xw(z)-.006, yt(z)+.004, z) for z in Z]; slab(p, L+[(-x, y, z) for x, y, z in L[::-1]], .010, out=n)
        for s in (-1, 1): [seam(p, (s*(q[0]-.03), q[1]+.001, q[2]-.03), (s*(r_[0]-.03), r_[1]+.001, r_[2]+.03), n, .085) for q, r_ in zip(L, L[1:]) if (Vector(q)-Vector(r_)).length > .12]
    for z in (ZT-.02, ZR+.02): seam(p, (-.40, yt(z)+.005, z), (.40, yt(z)+.005, z), (0, 1, 0), .09)
    # front: a flat plate that carries the gun, its frame bolted on
    with p.at(T(0, .335, .905) @ RX(-.09)): p.front(rrect(-.335, -.275, .335, .215, .03, 3), .03, .0, [rrect(-.235, -.20, .235, .165, .05, 4)[::-1]], 'paint', .006); [p.bolt(x, y, .015, .013, ax='z') for x in (-.30, .30) for y in (-.22, -.12, -.02, .08, .18)]; [p.bolt(x, y, .015, .013, ax='z') for x in (-.16, 0, .16) for y in (-.245, .19)]
    p.box(.52, .42, .03, 0, .32, .86, .004, 'dark')
    # commander's cupola to starboard, its lid in two leaves, slits all round
    with p.at(T(-.235, .622, .13)):
        p.lathe([(.345, -.02), (.345, .012), (.325, .02), (.320, .165), (.335, .172), (.335, .192), (.300, .196), (.300, .17)], ax='y', seg=60, mat='paint'); p.bolts(20, .334, 0, .014, 0, 'y', .0085, fn=lambda x, y, z, r, ax, mat: p.rivet(x, y, z, r=.0095, ax='y'))
        for i in range(6):
            t = pi/2+2*pi*i/6
            with p.at(frame((.323*math.cos(t), .095, .323*math.sin(t)), (math.cos(t), 0, math.sin(t)))): p.box(.13, .06, .012, 0, 0, .002, .004); p.box(.09, .007, .008, 0, 0, .008, .001, 'dark')
        for s in (-1, 1): A = [-pi/2+.02+(pi-.04)*i/22 for i in range(23)]; p.flat([(s*.296*math.cos(t)+s*.004, .296*math.sin(t)) for t in A], .012, .200, c=.003); hinge(p, s*.28, .204, 0, .16, .013, RY(pi/2)); handle(p, (s*.08, .205, .10), (s*.08, .205, .20), .03, .007)
        p.lathe([(.055, .20), (.055, .225), (.045, .235), (0, .237)], .12, 0, -.13, 'y', 20); p.box(.09, .05, .07, -.10, .230, .12, .010); p.box(.065, .025, .006, -.10, .235, .157, .002, 'glass')
    with p.at(T(.28, .626, .20)): p.flat(rrect(-.165, -.255, .165, .255, .03, 3), .014, .010, c=.004); [hinge(p, .175, .010, z, .11, .012, RY(pi/2)) for z in (-.15, .15)]; handle(p, (-.09, .017, -.05), (-.09, .017, .05), .035, .008); p.box(.03, .016, .05, -.14, .022, .16, .004, 'steel')
    p.lathe([(.075, 0), (.075, .012), (.06, .02), (.06, .05), (.072, .055), (.068, .075), (0, .085)], .10, yt(-.45), -.45, 'y', 30, 'cast'); p.lathe([(.05, 0), (.05, .02), (.035, .03), (.03, .09), (0, .09)], .17, yt(.62), .62, 'y', 18, 'steel')      # ventilator; pintle for the machine gun
    # stern: the big door to starboard, the machine gun's ball to port
    zb = lambda y: -.965+.055*(y-.042)/.56-.002; al = math.atan(.055/.56)
    with p.at(T(-.21, .315, zb(.315)) @ RY(pi) @ RX(-al)): p.front(rrect(-.215, -.20, .215, .20, .05, 4), .020, .009, (), 'paint', .005); [hinge(p, -.225, q, .008, .11, .015, RX(pi/2) @ RY(pi/2)) for q in (-.12, .12)]; handle(p, (.13, -.06, .019), (.13, .06, .019), .04, .009, (0, 0, 1)); p.lathe([(.045, .018), (.045, .03), (.03, .036), (0, .037)], ax='z', seg=20); p.box(.06, .006, .01, 0, .10, .019, .001, 'dark')
    with p.at(T(.265, .335, zb(.335)) @ RY(pi) @ RX(-al)): cast(p, [[(r*math.cos(t), r*math.sin(t), z) for t in [2*pi*i/14 for i in range(14)]] for r, z in ((.150, -.01), (.146, .03), (.122, .066), (.092, .076), (.080, .068))], 56, 4, 'cast', .001); p.bolts(8, .128, 0, 0, .055, 'z', .011); p.push(T(0, 0, .035)); mg97(p); p.pop()
    for s in (-1, 1):       # vision slit and pistol port either side, the rail she is climbed by
        with p.at(frame((s*.600, .36, .02), (s, .27, .02))): p.front(rrect(-.075, -.055, .075, .055, .015, 3), .016, .008, (), 'paint', .004); p.box(.09, .008, .008, 0, 0, .016, .001, 'dark'); hinge(p, 0, .06, .008, .10, .010, RX(pi/2))
        with p.at(frame((s*.578, .30, -.48), (s, .26, -.16))): p.lathe([(.050, -.006), (.050, .012), (.04, .018), (0, .02)], ax='z', seg=22); p.cyl(.012, .02, 0, 0, .02, 'z', 10, .003, 'steel')
        q = Vector((s*.545, .34, .53)); 
        with p.at(frame(q, (s*.95, .25, .36))): p.box(.10, .008, .012, 0, 0, .004, .001, 'dark'); p.box(.13, .03, .012, 0, .022, .004, .004)
    for x, z in ((.40, -.80), (-.40, -.80), (.0, .70)): lift(p, x, yt(z)-.005, z, RY(pi/2 if z < 0 else 0), .62, .015)
def cradle(p):
    """The rounded shield and the armoured trough over her recoil gear."""
    drum(p, .185, -.225, .225, 1.05, -.02, 'cast', .010, 20)
    p.loft([[(x*k, y*k, z) for x, y in rrect(-.088, -.165, .088, .085, .030, 4)] for z, k in ((.12, 1.12), (.17, 1.12), (.185, 1.0), (.58, 1.0), (.665, .93), (.675, .90))], 'paint'); [p.bolt(s*.092, y, .30+.12*i, .010, ax='x' if s > 0 else '-x') for s in (-1, 1) for y in (-.12, .045) for i in range(3)]
    p.lathe([(.060, .66), (.060, .715), (.052, .722), (.040, .722)], ax='z', seg=30, mat='cast'); p.lathe([(.026, .17), (.026, .205), (.017, .210), (.013, .205), (0, .20)], .165, .035, 0, 'z', 18, 'cast'); p.cyl(.02, .02, .165, .035, .175, 'z', 14, .004, 'cast')
def gun(p):
    """47 mm Type 1, 2.25 m of tube."""
    M = 1.735; p.lathe([(.044, .55), (.044, .86), (.041, .90), (.0325, M-.10), (.0325, M-.085), (.040, M-.078), (.040, M-.008), (.036, M), (.0235, M), (.0235, M-.02)], ax='z', seg=36, mat='paint'); p.lathe([(.0235, M-.01), (.0235, M-.5), (0, M-.5)], ax='z', seg=22, mat='bore')

def wheel(p):
    """Twin 54 cm dished discs with rubber tyres, a gap between them for the horn."""
    for s in (-1, 1):
        with p.at(T(s*.075, 0, 0) @ (RY(pi) if s < 0 else Matrix.Identity(4))):
            p.lathe([(.222, -.034), (.258, -.037), (.268, -.030), (.270, -.018), (.270, .024), (.268, .034), (.258, .041), (.222, .038), (.222, -.034)], ax='x', seg=52, mat='rubber'); p.lathe([(.223, -.034), (.228, -.042), (.212, -.042), (.206, -.018), (.10, .006), (.08, .006), (.08, .034), (.10, .034), (.200, .014), (.212, .046), (.228, .046), (.223, .038), (.223, -.034)], ax='x', seg=52, mat='wheel')
            for i in range(6): a = pi/3*i; p.cyl(.026, .003, .0285, .150*math.cos(a), .150*math.sin(a), 'x', 14, .0005, 'dark') if s > 0 else None
    p.lathe([(0, -.115), (.06, -.115), (.066, -.10), (.066, .10), (.075, .108), (.075, .128), (.055, .142), (.035, .150), (0, .152)], ax='x', seg=32, mat='wheel'); p.bolts(6, .092, .108, 0, 0, 'x', .0095, mat='wheel'); p.bolts(6, .062, .130, 0, 0, 'x', .007, mat='steel')
def sprocket(p):
    n = 17; Rp = .3247; poly = []
    for i in range(n):
        a = 2*pi*i/n
        for da, r in ((-.5, Rp-.030), (-.34, Rp-.024), (-.20, Rp+.006), (-.10, Rp+.030), (.10, Rp+.030), (.20, Rp+.006), (.34, Rp-.024)): t = a+da*2*pi/n; poly.append((r*math.cos(t), r*math.sin(t)))
    for x in (-.105, .105): p.plate(poly, .022, [circ(.225, 40)], T(x, 0, 0) @ AX['x'], .004, 'steel'); p.bolts(12, .250, x+(.011 if x > 0 else -.011), 0, 0, 'x' if x > 0 else '-x', .010, mat='steel')
    p.mat = 'wheel'; p.lathe([(.235, -.10), (.235, .10), (.215, .10), (.215, -.10), (.235, -.10)], ax='x', seg=44); p.lathe([(0, -.04), (.23, .02), (.23, .035), (.10, .075), (.10, .10), (.085, .125), (.05, .135), (0, .137)], ax='x', seg=48)
    for i in range(6): a = pi/3*i+.5; p.cyl(.032, .004, .058, .165*math.cos(a), .165*math.sin(a), 'x', 16, .001, 'dark'); 
    p.bolts(8, .092, .106, 0, 0, 'x', .009, mat='steel')
def idler(p):
    p.mat = 'wheel'
    for s in (-1, 1):
        with p.at(T(s*.075, 0, 0) @ (RY(pi) if s < 0 else Matrix.Identity(4))): p.lathe([(.230, -.035), (.262, -.036), (.265, -.028), (.265, .030), (.262, .038), (.230, .036), (.226, .01), (.10, .020), (.08, .02), (.08, 0), (.10, 0), (.226, -.008), (.230, -.035)], ax='x', seg=48); [p.box(.018, .15, .012, .022, .165*math.cos(a), .165*math.sin(a), .003, r=RX(a)) for a in [pi/4*i for i in range(8)]]
    p.lathe([(0, -.11), (.07, -.11), (.075, -.09), (.075, .10), (.065, .125), (.04, .135), (0, .137)], ax='x', seg=32); p.bolts(6, .055, .124, 0, 0, 'x', .008, mat='steel')
def roller(p):
    p.mat = 'wheel'
    for s in (-1, 1): p.lathe([(.05, s*.075-.03), (.080, s*.075-.03), (.085, s*.075-.022), (.085, s*.075+.022), (.080, s*.075+.03), (.05, s*.075+.03), (.05, s*.075-.03)], ax='x', seg=32)
    p.lathe([(0, -.105), (.045, -.105), (.045, .105), (.03, .118), (0, .12)], ax='x', seg=24); p.bolts(4, .028, .112, 0, 0, 'x', .006, mat='steel')
def link(p):
    """Cast shoe 330 by 120 mm, one horn between the wheels, a sprocket window either side."""
    p.mat = 'track'; P = .120; W = .165
    for a, b in ((-W, -.128), (-.082, .082), (.128, W)): p.box(b-a, .018, .092, (a+b)/2, -.002, 0, .004)
    for z in (-.034, .034): p.box(W*2-.004, .017, .026, 0, -.0025, z, .004)
    for a, b, s in ((-.165, -.115, -1), (-.055, .055, -1), (.115, .165, -1), (-.113, -.058, 1), (.058, .113, 1)): p.cyl(.014, b-a, (a+b)/2, 0, s*P/2, 'x', 10, .003); p.box(b-a, .020, .030, (a+b)/2, 0, s*(P/2-.016), .003)
    p.loft([[(-.024, .004, -.040), (.024, .004, -.040), (.024, .004, .040), (-.024, .004, .040)], [(-.018, .045, -.028), (.018, .045, -.028), (.018, .045, .028), (-.018, .045, .028)], [(-.010, .072, -.012), (.010, .072, -.012), (.010, .072, .012), (-.010, .072, .012)]])
    p.box(W*2-.01, .022, .016, 0, -.020, 0, .005); [p.box(.014, .014, .080, x, -.016, 0, .004) for x in (-.155, .155, -.045, .045)]; [p.cyl(.009, .010, s*(W+.004), 0, -P/2, 'x', 8, .002, 'steel') for s in (-1, 1)]

CIR, TRACK = belt([(SPR[0], SPR[1], .3247), (WZ[0], WY, WR+.022), (WZ[-1], WY, WR+.022), (-2.42, IDY, .265+.020)]+[(z, y, r+.020) for z, y, r in ROLL[::-1]], {3: .02, 4: .035, 5: .035, 6: .02}, 96, .120, 3)
IDZ = CIR[3][0]
INFO = dict(ring=RING, trunnion=TRUN, muzzle=1.735, bore=.047, stroke=.20, track=dict(TRACK, x=TX, teeth=17, phase=0, links=['chiha_link']),
    seats=dict(chiha_wheel=[(s*TX, WY, z, s < 0) for s in (1, -1) for z in WZ], chiha_sprocket=[(s*TX, SPR[1], SPR[0], s < 0) for s in (1, -1)], chiha_idler=[(s*TX, IDY, IDZ, s < 0) for s in (1, -1)], chiha_roller=[(s*TX, y, z, s < 0) for s in (1, -1) for z, y, _ in ROLL]))
def build():
    P = []
    def part(n, fn, piv=(0, 0, 0), par=None): q = Part('chiha_'+n, piv, par and 'chiha_'+par); fn(q); P.append(q)
    part('hull', hull); part('turret', turret, RING); part('cradle', cradle, TRUN, 'turret'); part('gun', gun, (0, 0, 0), 'cradle')
    for n, f in (('wheel', wheel), ('sprocket', sprocket), ('idler', idler), ('roller', roller), ('link', link)): part(n, f)
    return P, INFO
def paints(TF):
    st = marks.star('ijastar', (196, 160, 66)); num, ar = marks.text('38', 'n38', font=marks.FONT); M = [(st, (0, .83, 2.665), (1, 0, 0), (0, 1, 0), .13, .13)]
    for s in (1, -1): M.append((num, (RING[0]+s*.585, DK+.21, RING[2]-.23), (0, 0, -s), (0, 1, 0), .15*ar, .15))
    return TF.usual(0x6b5f3a, camo=[(0x4b3a26, 4, 1.05, .40, .012), (0x45512f, 11, 1.15, .36, .012), (0x8d7b4c, 17, 1.3, .16, .012)], marks=M, wear=.5, dirt=.6, mud=(.1, .95, .75), mudcol=0x6a5238)
VIEWS = [((4.0, 2.4, 5.6), (0, .95, .3), 46), ((-4.8, 2.9, -4.8), (0, .95, -.3), 46), ((8.8, 1.2, 0), (0, 1.1, 0), 48), ((0, 10, .1), (0, 0, 0), 50), ((2.3, 1.2, 3.6), (.7, .75, 1.5), 45), ((2.0, 3.2, -1.8), (0, 1.9, 0), 40), ((-1.5, 2.2, 4.6), (0, 1.1, 1.4), 42), ((-2.2, 2.6, 2.3), (-.6, 1.4, .9), 24)]
