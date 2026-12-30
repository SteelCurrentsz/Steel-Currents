"""What the US Navy's twin and quadruple 40 mm Bofors mountings share: a pair of guns with their loaders, the carriage that holds a
pair, the pointer's and the trainer's stations, the loaders' platform and its rail. Drawn off the Bureau of Ordnance's own pictures
(Naval Ordnance and Gunnery, OP 820) and photographs aboard ship; scaled on the 9.568 inches between two guns and the 60 between two
pairs. The outside only, for the game: every casing is a plain solid with nothing in it."""
from mountkit import *
import mountkit as U
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1)); G = .243; M = 2.22; REC = .20                # between the guns; the mouths ahead of the trunnions; the recoil
def bolt(p, at, n, r=.014, h=.013, mat='paint'): n = V(n).normalized(); p.lathe([(r, -.002), (r*.92, h), (0, h)], at, n, 6 if not U.LOD else 4, mat)
def bolts(p, o, n, r, k, s=.012, h=.011, a0=0, mat='paint'):
    n = V(n).normalized(); u = n.orthogonal().normalized(); w = n.cross(u)
    if not U.LOD: [bolt(p, V(o)+u*r*math.cos(a0+2*pi*i/k)+w*r*math.sin(a0+2*pi*i/k), n, s, h, mat) for i in range(k)]
def cub(p, a, b, mat='paint', c=.01):
    """A chamfered block between two corners."""
    a, b = V(a), V(b); lo = V((min(a.x, b.x), min(a.y, b.y), min(a.z, b.z))); hi = V((max(a.x, b.x), max(a.y, b.y), max(a.z, b.z))); p.box((hi.x-lo.x, hi.y-lo.y, hi.z-lo.z), Matrix.Translation(V(((lo.x+hi.x)/2, (lo.y+hi.y)/2, lo.z))), mat, c=0 if U.LOD else min(c, .45*min(hi-lo)))
def drum(p, o, ax, r, h, mat='paint', seg=18, lip=.012, k=8):
    """A round casing with a flanged lid and its ring of bolts."""
    p.lathe([(0, 0), (r, 0), (r, h-lip*1.6), (r+lip, h-lip*1.6), (r+lip, h-lip*.4), (r+lip*.6, h), (r*.55, h), (r*.5, h+lip*.6), (0, h+lip*.6)] if not U.LOD else [(0, 0), (r, 0), (r, h), (0, h)], o, ax, U.sg(seg), mat); bolts(p, V(o)+V(ax).normalized()*h, ax, r*.82, k, .009, .008)
def pipe(p, pts, r=.014, mat='dark', n=5, k=3): p.tube(spline(pts, k if not U.LOD else 1), r, n if not U.LOD else 3, mat)
def hbar(p, pts, r=.0215, mat='rail', closed=False): p.tube(pts, r, 8 if not U.LOD else 4, mat, closed=closed)
# ------------------------------------------------------------------------------------------------------------------ what lifts: a pair of guns
def pair(g, T, x0, tag):
    """Two guns side by side in their slides at x0; gives back the two barrels, which recoil."""
    hi = not U.LOD; sg = U.sg; bars = []; at = lambda x, y, z: T+V((x0+x, y, z))
    for q, s in ((-1, 'L'), (1, 'R')):
        c = q*G/2; b = Part(f'Barrel_Recoil_{tag}{s}', at(c, 0, 0)); bars.append(b); o = at(c, 0, 0)
        # the barrel in its water jacket, the neck and the flash hider
        b.lathe([(0, .55), (.050, .55), (.050, 1.262), (.081, 1.262), (.084, 1.27), (.084, 1.318), (.078, 1.328), (.060, 1.332), (.058, 1.345), (.0565, 1.62), (.0555, 1.63), (.053, 1.90), (.046, 1.945), (.044, 1.985), (.050, 1.988), (.050, 2.012), (.040, 2.016), (.037, 2.03), (.037, 2.052), (.046, 2.056), (.046, 2.076), (.038, 2.082), (.042, 2.10), (.066, M-.006), (.069, M), (.064, M)] if hi else
                [(0, .55), (.050, .55), (.050, 1.262), (.083, 1.265), (.083, 1.325), (.058, 1.335), (.053, 1.90), (.042, 1.98), (.038, 2.082), (.068, M), (.063, M)], o, Y, sg(18), 'gun'); b.lathe([(.064, M), (.036, 2.10), (.021, 2.09)] if hi else [(.063, M), (.022, 2.09)], o, Y, sg(18), 'dark'); b.lathe([(.021, 2.09), (.020, 2.03), (0, 2.03)], o, Y, sg(18), 'bore')
        if hi: [bolt(b, o+V((.056*math.cos(a), 1.70, .056*math.sin(a))), (math.cos(a), 0, math.sin(a)), .010, .008, 'gun') for a in (pi/2, -pi/2)]; b.lathe([(.055, 1.40), (.060, 1.402), (.060, 1.422), (.055, 1.424)], o, Y, 16, 'gun')
        # the recoil spring round the barrel, wound of flat bar, and the round end of the slide it butts on
        if hi:
            n = 15; pr = [(.050, .628)]
            for k in range(n): y = .632+.0415*k; pr += [(.063, y), (.0795, y+.006), (.0795, y+.030)]
            g.lathe(pr+[(.063, 1.255), (.050, 1.258)], o, Y, 14, 'gun')
        else: g.lathe([(.05, .63), (.077, .635), (.077, 1.255), (.05, 1.258)], o, Y, 9, 'gun')
        g.lathe([(.05, .640), (.098, .640), (.104, .632), (.104, .575), (.094, .568), (.094, .16)], o, Y, sg(20)); g.lathe([(.096, .50), (.101, .498), (.101, .462), (.096, .46)], o, Y, sg(20)) if hi else None
        # the recoil cylinder slung under it
        r = o+V((0, 0, -.152)); g.lathe([(0, .10), (.044, .10), (.044, .60), (.050, .604), (.050, .64), (.040, .648), (.026, .65), (.026, .69), (.017, .694), (.017, .735), (0, .738)], r, Y, sg(14)); cub(g, o+V((-.05, .56, -.13)), o+V((.05, .62, -.06)), c=.006)
        # the slide: a long casing, its top door, side door, hand lever and the levers and studs on its flank
        ou = q*(.1215); cub(g, at(q*.001, .175, -.172), at(q*.243, -1.30, .118), c=.012); cub(g, o+V((-.088, .150, .112)), o+V((.088, -.24, .142)), c=.010); cub(g, o+V((-.070, .02, .138)), o+V((.070, -.21, .156)), c=.008); f = q*.243
        if hi:
            g.tube([o+V((-.045, -.03, .15)), o+V((-.045, -.03, .185)), o+V((-.045, -.13, .185)), o+V((-.045, -.13, .15))], .007, 5, 'rail'); [g.lathe([(.011, -.09), (.011, .09), (0, .09)], o+V((0, y, .146)), X, 8) for y in (.03, -.235)]
            g.plate([at(f+q*.007, y, z) for y, z in ((-.12, .075), (-.12, -.085), (-.40, -.085), (-.40, .075))], (q, 0, 0), .010); [bolt(g, at(f+q*.006, y, z), (q, 0, 0), .009, .008) for y in (-.145, -.375) for z in (.055, -.065)]
            for y in (-.46, -.86): g.plate([at(f+q*.005, a, z) for a, z in ((y, .10), (y, -.155), (y-.022, -.155), (y-.022, .10))], (q, 0, 0), .007)
            for y, z, r_ in ((-1.17, .045, .026), (-1.17, -.045, .032), (-1.24, .075, .016), (-1.08, .060, .015)): g.lathe([(r_, -.002), (r_, .010), (r_*.75, .014), (r_*.75, .026), (r_*.5, .030), (0, .030)], at(f, y, z), (q, 0, 0), 12, 'dark')
            [bolt(g, at(f, y, z), (q, 0, 0), .008, .007) for y in (-.52, -.68, -.84, -1.0, -1.27) for z in (.095, -.150)]
        g.bar([at(f+q*.012, -.135, .070), at(f+q*.020, -.62, -.030), at(f+q*.012, -.98, -.115)], (q, 0, 0), .020, .009, 'rail'); g.lathe([(0, 0), (.020, 0), (.022, .02), (.018, .05), (0, .054)], at(f+q*.012, -.98, -.115), (q, 0, 0), sg(10), 'dark'); g.bar([at(f+q*.004, -1.09, -.10), at(f+q*.012, -1.20, -.145)], (q, 0, 0), .018, .008, 'rail')
        # the trunnion on the outer flank
        g.lathe([(.108, 0), (.108, .018), (.098, .022), (.070, .024), (.066, .034), (.044, .036), (.044, .135)], at(f, 0, -.02), (q, 0, 0), sg(22)); bolts(g, at(f+q*.022, 0, -.02), (q, 0, 0), .086, 10, .009, .009)
        # the loader: guides standing over the slide, the clip of four rounds in them
        cub(g, o+V((-.098, -.42, .110)), o+V((.098, -1.06, .158)), c=.008)
        for e in (-1, 1):
            for y0, y1, z1, z2 in ((-.455, -.505, .425, .385), (-.640, -.760, .415, .450), (-.965, -1.045, .450, .425)):
                xx = o.x+e*.066; g.plate([V((xx+e*.013, T.y+y, T.z+z)) for y, z in ((y0, .150), (y0+.0, z1), (y1, z2), (y1-.018, .150))], (e, 0, 0), .024); hi and [bolt(g, V((xx+e*.013, T.y+(y0+y1)/2, T.z+z)), (e, 0, 0), .007, .006) for z in (.19, .37)]
            g.bar([o+V((e*.083, -.450  , .360)), o+V((e*.083, -1.045  , .360))], (e, 0, 0), .024, .007)
        g.plate([o+V((x, -1.062, z)) for x, z in ((-.088, .150), (.088, .150), (.080, .445), (-.080, .445))], (0, -1, 0), .016)
        for k in range(4 if hi else 2):
            z = .205+.066*k if hi else .24+.13*k; g.lathe([(0, .012), (.031, .012), (.031, .018), (.0275, .020), (.029, .030), (.0275, .215), (.0205, .262)] if hi else [(0, .012), (.031, .012), (.021, .262)], o+V((0, -1.052, z)), Y, 10 if hi else 6, 'brass'); g.lathe([(.0200, .262), (.0200, .315), (.0165, .365), (.0075, .425), (0, .427)] if hi else [(.02, .262), (0, .427)], o+V((0, -1.052, z)), Y, 10 if hi else 6, 'dark')
        # the rear door and the spout under it that turns the empty cases down
        cub(g, o+V((-.100, -1.300, -.150)), o+V((.100, -1.322, .100)), c=.006); cub(g, o+V((-.046, -1.31, -.150)), o+V((.046, -1.350, -.03)), c=.008); [bolt(g, o+V((x, -1.322, z)), (0, -1, 0), .009, .008) for x in (-.085, .085) for z in (-.13, .08) if hi]
        # hoses to the water jacket
        pipe(g, [o+V((-q*0+q*.03, 1.0, -.075)), o+V((q*.10, .92, -.13)), o+V((q*.145, .70, -.15)), o+V((q*.150, .38, -.10)), o+V((q*.150, .19, -.03))], .015); g.lathe([(.015, -.02), (.021, -.018), (.021, .018), (.015, .02)], o+V((q*.150, .30, -.075)), (0, 1, .4), sg(8), 'brass')
    # the web that ties the slides: a strap over the spring housings, the pan under them, the toothed arc that lifts them
    g.bar([at(-.225, .600, .030), at(-.225, .600, .108), at(.225, .600, .108), at(.225, .600, .030)], (0, 1, 0), .05, .035) if False else cub(g, at(-.232, .505, .080), at(.232, .565, .118), c=.01); cub(g, at(-.235, .16, -.188), at(.235, -.42, -.165), c=.008); cub(g, at(-.205, .20, -.165), at(.205, .13, .10), c=.01)
    R0, R1 = .33, .50; n = 22 if hi else 9; A = [lerp(math.radians(-118), math.radians(-22), k/n) for k in range(n+1)]
    for x, t in ((.030, .060), ): g.plate([at(x, R1*math.cos(a), R1*math.sin(a)) for a in A]+[at(x, R0*math.cos(a), R0*math.sin(a)) for a in A[::-1]], X, t, 'paint')
    if hi:
        for k in range(32): a = lerp(A[0]+.02, A[-1]-.02, k/31); d = V((0, math.cos(a), math.sin(a))); g.box((.060, .022, .016), frame(at(0, 0, 0)+d*(R1-.003), d, X)@Matrix.Rotation(pi/2, 4, 'Z'), 'gun')
        for a in (A[0], A[-1]): d = V((0, math.cos(a), math.sin(a))); g.bar([at(.03, 0, 0)+d*.16-d.cross(X)*.010, at(.03, 0, 0)+d*(R1-.01)-d.cross(X)*.010], d.cross(X), .07, .02)
    return bars
def sight(g, T, x0, q, xs):
    """A ring sight inside its guard, on a pipe from the top of the slide out to the side."""
    hi = not U.LOD; sg = U.sg; at = lambda x, y, z: T+V((x0+x, y, z))
    zc = .055; pp = [at(0, .300, .165), at(q*.225, .300, .165), at(q*.34, .315, .155), at(q*.46, .40, .085), at(q*.56, .47, .050), at(xs-q*.02, .50, .040)]; g.tube([pp[0]]+spline(pp[1:], 4 if hi else 1), .024, sg(10), 'paint')
    for x in (q*.12,): cub(g, at(x-.035, .27, .13), at(x+.035, .33, .195), c=.008)
    c = at(xs, .74, zc+.055); g.tube([at(xs, .36, .040), at(xs, .76, .040)], .016, sg(8), 'paint'); g.lathe([(0, -.03), (.030, -.03), (.030, .03), (0, .03)], at(xs, .50, .040), Y, sg(10)); g.tube([at(xs, .74, .040), c-V((0, 0, .098))], .009, 6 if hi else 4, 'gun') if hi else None; ng = 20 if hi else 10; c = c+V((0, 0, .03))
    for r, w in ((.105, .0058), (.066, .0035), (.030, .0035)) if hi else ((.105, .007),): g.tube([c+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*k/ng for k in range(ng)]], w, 4 if hi else 3, 'gun', closed=True)
    for k in range(4 if hi else 2): a = pi*k/(4 if hi else 2); d = V((math.cos(a), 0, math.sin(a))); g.tube([c-d*.105, c+d*.105], .003, 3, 'gun')
    e = at(xs, .37, .040); g.tube([e, V((e.x, e.y, c.z-.01))], .009, 6 if hi else 4, 'gun'); g.lathe([(.006, .012), (.022, .012), (.026, 0), (.020, -.016), (.006, -.016)], V((e.x, e.y, c.z)), Y, sg(12), 'dark')
    for y in (.62, .86): g.tube([at(xs-.135, y, .040), at(xs-.135, y, .12)]+[at(xs, y, .12)+V((.135*math.cos(t), 0, .15*math.sin(t))) for t in [pi*(1-k/(8 if hi else 4)) for k in range(1, 8 if hi else 4)]]+[at(xs+.135, y, .12), at(xs+.135, y, .040)], .0085, 6 if hi else 4, 'rail')
    for e_ in (-1, 1): g.tube([at(xs+e_*.135, .62, .040), at(xs+e_*.135, .86, .040)], .0085, 6 if hi else 4, 'rail')
    for y in (.62, .86): g.tube([at(xs-.135, y, .040), at(xs+.135, y, .040)], .0085, 6 if hi else 4, 'rail')
# ------------------------------------------------------------------------------------------------------------------ what trains
CK = [(.42, .47), (.42, 1.10), (.36, 1.36), (.20, 1.62), (.130, 1.80), (.130, 1.93), (.075, 2.00), (-.075, 2.00), (-.130, 1.93), (-.130, 1.78), (-.24, 1.58), (-.46, 1.46), (-.86, 1.40), (-1.00, 1.30), (-1.06, 1.16), (-1.06, .90), (-.92, .72), (-.70, .60), (-.62, .47)]
HL = [(-.30, 1.36), (-.80, 1.28), (-.90, 1.20), (-.94, 1.10), (-.94, .96), (-.84, .84), (-.62, .78), (-.36, .78), (-.28, .84), (-.24, 1.24)]
def carriage(h, T, x0, front=True):
    """The two cheeks of a pair, the box between their feet, the trunnion caps."""
    hi = not U.LOD; dy, dz = T.y, T.z-1.88; at = lambda x, y, z: V((x0+x, y+dy, z+(dz if z > 1.5 else 0)))
    for q in (-1, 1):
        x = q*.372; o = [at(x, y, z) for y, z in CK]; hl = [at(x, y, z) for y, z in HL]; h.plate(o, (q, 0, 0), .032, holes=[hl]); h.bar(o[1:-1], lambda i: V((q, 0, 0)), .030, .022) if False else None
        if hi:
            m = [p-V((q*.016, 0, 0)) for p in o]; h.bar(m[1:17], lambda i, m=m: (m[min(i+2, 17)]-m[i]).cross(V((q, 0, 0)))*q, .075, .010); c = sum(hl, V())/len(hl); m = [p-V((q*.016, 0, 0)) for p in hl]; h.bar(m+[m[0]], lambda i, m=m, c=c: c-m[i % len(m)], .06, .008, cap=False)
            for y, z in ((.34, .56), (.34, .74), (.34, .92), (.34, 1.10), (-.12, .56), (-.12, .72), (-.16, .92), (-.16, 1.12), (.10, 1.40), (-.05, 1.40)): bolt(h, at(x, y, z), (q, 0, 0), .013, .012)
        t = V((x0+q*.340, T.y, T.z-.02)); h.lathe([(.046, -.004), (.112, -.004), (.112, .075), (.100, .085), (.060, .087), (.056, .105), (.030, .108), (0, .108)] if hi else [(.046, -.004), (.11, -.004), (.11, .08), (.05, .09), (0, .105)], t, (q, 0, 0), U.sg(22)); bolts(h, t+V((q*.086, 0, 0)), (q, 0, 0), .080, 8, .010, .010)
        cub(h, V((x0+q*.335, T.y-.135, T.z-.035)), V((x0+q*.410, T.y+.135, T.z-.005)), c=.004); hi and [bolt(h, V((x0+q*.372, T.y+e*.123, T.z-.005)), Z, .013, .022) for e in (-1, 1)]
    cub(h, at(-.40, .43, .43), at(.40, -.62, .475), c=.006); h.plate([at(x, .425, z) for x, z in ((-.36, .47), (.36, .47), (.36, 1.18), (.27, 1.30), (-.27, 1.30), (-.36, 1.18))], (0, 1, 0), .020); h.plate([at(x, .26, z) for x, z in ((-.36, .47), (.36, .47), (.36, .80), (-.36, .80))], (0, -1, 0), .02)
    if front:                                                  # the round stop-firing casing on its face, the boxes and shafts below it (as the quad's picture has them)
        o = at(-.03, .425, 1.02); drum(h, o, Y, .205, .085, seg=26, k=14); cub(h, o+V((-.10, .09, -.06)), o+V((.10, .17, .07)), c=.012); h.lathe([(0, 0), (.05, 0), (.05, .05), (.03, .056), (0, .056)], o+V((-.03, .17, .01)), Y, U.sg(14)); cub(h, at(-.32, .425, .60), at(-.16, .56, .84), c=.012); cub(h, at(.06, .425, .56), at(.26, .54, .74), c=.012)
        h.lathe([(0, 0), (.055, 0), (.055, .13), (.066, .134), (.066, .154), (.05, .16), (0, .16)], at(-.24, .50, .84), Z, U.sg(14)); pipe(h, [at(-.20, .52, .90), at(-.14, .57, .94), at(-.08, .56, .98)], .012); pipe(h, [at(.16, .50, .74), at(.18, .54, .86), at(.12, .53, .98)], .012)
        for e in (-1, 1) if hi else (): [bolt(h, at(e*x, .425, z), Y, .012, .011) for x, z in ((.33, .53), (.33, .70), (.33, .88), (.33, 1.06), (.29, 1.23), (.12, 1.265))]
def chutes(h, T, x0):
    """The pipes behind a pair that take the empty cases down and forward."""
    PT = [(-1.58, 2.12), (-1.575, 1.90), (-1.56, 1.66), (-1.525, 1.44), (-1.475, 1.24), (-1.455, 1.04), (-1.47, .84), (-1.52, .70)]
    for q in (-1, 1):
        x = x0+q*G/2; P = [V((x, T.y+y, z)) for y, z in PT]; h.tube(P if not U.LOD else P[::2]+[P[-1]], .058, U.sg(12), 'gun', cap=False)
        for e, d in ((P[0], V((0, .02, 1))), (P[-1], V((0, -.34, -.94)))): h.lathe([(.057, -.006), (.063, -.004), (.063, .022), (.053, .022), (.053, -.10), (0, -.10)] if not U.LOD else [(.058, 0), (.053, .004), (.053, -.1), (0, -.1)], e, d, U.sg(12), 'dark')
    h.bar([V((x0-.26, T.y-1.655, 1.86)), V((x0+.26, T.y-1.655, 1.86))], (0, -1, 0), .05, .010); h.bar([V((x0-.26, T.y-1.645, 1.52)), V((x0+.26, T.y-1.645, 1.52))], (0, -1, 0), .05, .010)
def station(h, q, x, y0, pump=False):
    """A layer's place, x to its handwheel's plane, q his side (-1 pointer, 1 trainer): gear column, control boxes, wheel, seat, pedals, power drive below."""
    hi = not U.LOD; sg = U.sg; at = lambda dx, y, z: V((x+q*dx, y0+y, z)); xi = -.30        # inboard of the wheel
    drum(h, at(xi, .20, .775), Z, .165, .175, k=10); h.lathe([(0, 0), (.115, 0), (.115, .16), (.135, .165), (.135, .19), (.092, .20), (.092, .36), (.110, .365), (.110, .39), (.075, .40), (.075, .50), (0, .50)] if hi else [(0, 0), (.115, 0), (.115, .19), (.09, .2), (.09, .5), (0, .5)], at(xi, .20, .95), Z, sg(18)); bolts(h, at(xi, .20, 1.14), Z, .122, 8, .009, .02); bolts(h, at(xi, .20, 1.34), Z, .100, 6, .008, .02)
    cub(h, at(xi-.10, .10, 1.36), at(xi+.10, .32, 1.56), c=.014); cub(h, at(xi-.13, .33, 1.02), at(xi+.13, .42, 1.30), c=.014); hi and [bolt(h, at(xi+a, .42, b), Y, .009, .008) for a in (-.105, .105) for b in (1.05, 1.27)]
    for k in range(5 if hi else 2): a = -.09+.045*k; h.lathe([(0, 0), (.013, 0), (.013, .03), (0, .03)], at(xi+a, .375, 1.02), -Z, 6); pipe(h, [at(xi+a, .375, 1.0), at(xi+a+.01, .40, .93), at(xi+a*.5+.12, .42, .88), at(xi+.22+a*.3, .36, .84)], .009, n=5)
    # the cease-firing indicator on its post, with a glazed face
    cub(h, at(xi-.075, .16, 1.56), at(xi+.085, .27, 1.70), c=.012); h.plate([at(xi+a, .155, b) for a, b in ((-.045, 1.60), (.055, 1.60), (.055, 1.665), (-.045, 1.665))][::q], -Y, .004, 'glass')
    # the cross shaft, the worm box and the handwheel with its knob; it stands outboard, its plane fore and aft
    h.lathe([(0, 0), (.036, 0), (.036, .13), (.048, .134), (.048, .16), (.026, .166), (.026, .30-.005)], at(xi+.0, .26, 1.40), (q, 0, 0), sg(12)); w = at(0, .26, 1.40); r = .165; k = sg(24); h.tube([w+V((0, r*math.cos(t), r*math.sin(t))) for t in [2*pi*i/k for i in range(k)]], .0125, 7 if hi else 4, 'gun', closed=True); h.lathe([(0, -.02), (.034, -.02), (.034, .018), (.02, .024), (0, .024)], w, (q, 0, 0), sg(12))
    for a in (.5, .5+2*pi/3, .5-2*pi/3): d = V((0, math.cos(a), math.sin(a))); h.bar([w+d*.025, w+d*(r-.006)], (q, 0, 0), .026, .011)
    h.lathe([(0, 0), (.009, 0), (.009, .02), (.016, .024), (.018, .05), (.013, .085), (0, .088)], w+V((0, -.105, .125)), (q, 0, 0), sg(10), 'dark'); h.tube([at(xi+.10, .24, 1.22), at(xi+.20, .22, 1.24), at(xi+.27, .20, 1.31)], .010, 6 if hi else 3, 'gun'); h.lathe([(0, 0), (.017, .01), (.017, .06), (0, .07)], at(xi+.27, .20, 1.31), (q*.4, -.1, .9), sg(8), 'dark')
    # the seat on its bent stalk, a pan with raised edges, and the back strap
    s = at(-.05, -.42, 1.29); h.tube([at(-.05, -.42, 1.28), at(-.05, -.42, 1.10), at(-.05, -.34, .97), at(-.05, -.20, .885)], .026, sg(10)); n = 14 if hi else 8
    rim = [s+V((.205*math.cos(t)*(1 if math.sin(t) < .2 else .86), .165*math.sin(t), .045+.030*abs(math.cos(t))-.022*max(0, math.sin(t)))) for t in [2*pi*i/n for i in range(n)]]; mid = [s+V((.11*math.cos(t), .095*math.sin(t), .008)) for t in [2*pi*i/n for i in range(n)]]
    for dz, f in ((0, 1), (-.008, -1)): v = [p+V((0, 0, dz)) for p in rim+mid]; F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))]; h.add(v, [t[::f] for t in F], 'gun')
    h.add([p for p in rim]+[p-V((0, 0, .008)) for p in rim], [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], 'gun')
    # the pedals: two soles with a heel on the bent pipe that comes forward from the platform
    h.tube([at(.02, .02, .84), at(.02, .34, .84), at(.02, .50, .82), at(.02, .66, .89)] if not hi else spline([at(.02, .02, .84), at(.02, .34, .84), at(.02, .50, .83), at(.02, .66, .89)], 4), .034, sg(10)); h.tube([at(-.13, .66, .895), at(.17, .66, .895)], .020, sg(10))
    for a in (-.065, .105):
        F = frame(at(a, .675, .90), (0, -.86, .50), (0, .5, .86)); L = [(-.045, -.045), (.045, -.045), (.050, .06), (.052, .15), (.040, .205), (0, .225), (-.040, .205), (-.052, .15), (-.050, .06)]; h.plate([F @ V((u, v, .016)) for u, v in L], F.to_3x3() @ Z, .014, 'gun'); h.bar([F @ V((-.045, -.045, .016)), F @ V((.045, -.045, .016))], F.to_3x3() @ Z, .012, .03, 'gun')
        if hi: [h.bar([F @ V((-.04, v, .0165)), F @ V((.04, v, .0165))], F.to_3x3() @ Z, .012, .005, 'gun') for v in (.02, .06, .10, .14, .18)]
    # the power drive under the platform: gear case, the motor lying fore and aft with its cooling ribs, the starter box with two round switches
    cub(h, at(-.44, .46, .47), at(-.04, -.26, .782), c=.02); m = at(-.24, -.26, .635); h.lathe([(0, 0), (.09, 0), (.09, .03), (.135, .036), (.135, .34), (.120, .36), (.075, .372), (0, .374)] if hi else [(0, 0), (.13, 0), (.13, .35), (0, .37)], m, -Y, sg(20))
    if hi:
        for k in range(14): a = 2*pi*k/14; d = V((math.cos(a), 0, math.sin(a))); h.bar([m-Y*.06+d*.133, m-Y*.33+d*.133], d, .010, .013)
        for k in range(8): a = 2*pi*k/8; d = V((math.cos(a), 0, math.sin(a))); h.bar([m-Y*.366+d*.03, m-Y*.352+d*.105], -Y, .012, .008, 'dark')
        [bolt(h, at(a, .46, b), Y, .011, .010) for a in (-.41, -.24, -.07) for b in (.50, .77)]; h.rivets([at(-.04, .44, .50), at(-.04, -.24, .50)], (q, 0, 0), .12, .011)
    cub(h, at(-.03, .50, .52), at(.16, .30, .79), c=.012); [h.lathe([(0, 0), (.034, 0), (.034, .025), (.024, .03), (.015, .032), (.015, .055), (0, .057)], at(a, .50, .735), Y, sg(12), 'dark') for a in (.02, .11)]; pipe(h, [at(.06, .40, .52), at(.05, .36, .46), at(-.08, .25, .45), at(-.20, .15, .47)], .013)
def loop_off(P, d):
    """An open run of points (x, y) carried d to its left."""
    out = []
    for i, p in enumerate(P):
        a = P[max(i-1, 0)]; b = P[min(i+1, len(P)-1)]; n1 = V((p[1]-a[1], a[0]-p[0], 0)) if i else V((b[1]-p[1], p[0]-b[0], 0)); n2 = V((b[1]-p[1], p[0]-b[0], 0)) if i < len(P)-1 else n1; n1.normalize(); n2.normalize(); m = (n1+n2); m = m/max(m.dot(n1), .3); out.append((p[0]-m.x*d, p[1]-m.y*d))
    return out
def platform(h, loops, runs, z=.80, rail=1.06):
    """Chequered plates (outer loops of x, y), a deep edge all round, the rail along `runs`, posts bolted to the edge."""
    hi = not U.LOD
    for L in loops:
        a = sum(L[i][0]*L[(i+1) % len(L)][1]-L[(i+1) % len(L)][0]*L[i][1] for i in range(len(L))); L = L if a > 0 else L[::-1]; h.plate([V((x, y, z)) for x, y in L], Z, .010); P = [V((x, y, z)) for x, y in L]+[V((*L[0], z))]
        for a, b in zip(P, P[1:]): n = (b-a).cross(Z); h.bar([a-Z*.055, b-Z*.055], n, .110, .008)
    for R in runs:
        L_ = [V((x, y, z)) for x, y in R]
        for a, b in zip(L_, L_[1:]):
            n = (b-a).cross(Z).normalized(); s = 1 if n.dot(a+(b-a)/2) > 0 else -1; n = n*s; h.bar([a-Z*.045+n*.008, b-Z*.045+n*.008], n, .165, .007); hi and h.rivets([a.lerp(b, .04)-Z*.09+n*.015, b.lerp(a, .04)-Z*.09+n*.015], n, .13, .009)
        hbar(h, [p+Z*rail for p in L_]); hbar(h, [p+Z*rail*.52 for p in L_], .016) if hi else None
        for i, p in enumerate(resample(L_, 1.0) if False else L_):
            hbar(h, [p-Z*.10, p+Z*rail]); hi and [h.lathe([(.0215, -.02), (.030, -.018), (.030, .018), (.0215, .02)], p+Z*k, Z, 10, 'rail') for k in (rail*.52,)]
        for a, b in zip(L_, L_[1:]):
            if (b-a).length > 1.15: m = (a+b)/2; hbar(h, [m-Z*.10, m+Z*rail])
def rack(h, o, n, w=.30, k=3):
    """A box of ready clips hung on the rail: open at the top, the noses of the shells in it."""
    F = frame(o, n); hi = not U.LOD; h.box((w-.006, .190, .014), F @ Matrix.Translation(V((0, .002, .003))), c=0); h.box((w-.004, .012, .104), F @ Matrix.Translation(V((0, -.092, .004))), c=0); [h.box((.012, .20, .114), F @ Matrix.Translation(V((e*(w/2-.006), 0, 0))), c=0) for e in (-1, 1)]; h.box((w-.004, .13, .012), F @ Matrix.Translation(V((0, -.029, .10))), c=0)
    for i in range(k if hi else 0):
        x = lerp(-w/2+.06, w/2-.06, i/max(1, k-1)); p = F @ V((x, -.09, .056)); u = (F.to_3x3() @ Y); h.lathe([(0, 0), (.0285, 0), (.0285, .20), (.021, .245), (.020, .285)], p, u, 8, 'brass'); h.lathe([(.020, .285), (.020, .32), (.008, .405), (0, .407)], p, u, 8, 'dark')
def tank(h, o, sx=.42, sy=.30, sz=.50):
    """The cooling water's tank with its filler, gauge and hand pump."""
    o = V(o); cub(h, o+V((-sx/2, -sy/2, 0)), o+V((sx/2, sy/2, sz)), c=.03); h.lathe([(0, 0), (.05, 0), (.05, .03), (.058, .032), (.058, .05), (0, .055)], o+V((-sx*.25, 0, sz)), Z, U.sg(14)); h.lathe([(0, 0), (.045, 0), (.045, .10), (.055, .104), (.055, .125), (.03, .135), (.03, .20), (.012, .205), (.012, .28), (0, .28)], o+V((sx*.24, 0, sz)), Z, U.sg(14)); h.bar([o+V((sx*.24, -.02, sz+.27)), o+V((sx*.24, .20, sz+.33))], Z, .024, .012, 'rail')
    if not U.LOD: [h.bar([o+V((e*sx/2, y, .02)), o+V((e*sx/2, y, sz-.02))], (e, 0, 0), .03, .008) for e in (-1, 1) for y in (-sy*.3, sy*.3)]; h.rivets([o+V((-sx/2+.03, -sy/2, .05)), o+V((sx/2-.03, -sy/2, .05))], -Y, .07, .010); h.rivets([o+V((-sx/2+.03, -sy/2, sz-.05)), o+V((sx/2-.03, -sy/2, sz-.05))], -Y, .07, .010)
def stand(b, h, r):
    """The ring bolted to the deck, the roller path's cover with its straps, and the ring that turns on it."""
    hi = not U.LOD; sg = U.sg; n = 48 if hi else 24; b.lathe([(r-.16, 0), (r+.04, 0), (r+.04, .022), (r+.032, .030), (r-.06, .033)], (0, 0, 0), Z, n); b.lathe([(r-.055, .030), (r-.075, .165)], (0, 0, 0), Z, n, 'dark'); b.lathe([(r-.09, .150), (r-.005, .150), (r-.005, .176), (r-.03, .180), (r-.03, .188), (r-.06, .192), (r-.06, .372), (r-.075, .384), (r-.13, .388), (r-.13, .30)], (0, 0, 0), Z, n)
    for k in range(16 if hi else 8):
        a = 2*pi*(k+.5)/(16 if hi else 8); d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); b.plate([d*(r-.085)+t*.014+Z*.028, d*(r+.025)+t*.014+Z*.028, d*(r-.008)+t*.014+Z*.155, d*(r-.085)+t*.014+Z*.155], t, .028)
        if hi:
            e = a+pi/16; d = V((math.cos(e), math.sin(e), 0)); bolt(b, d*(r+.004)+Z*.030, Z, .022, .022)
            if k % 2 == 0: b.bar([d*(r-.058)+Z*.186, d*(r-.058)+Z*.376, d*(r-.09)+Z*.389], lambda i, d=d: d if i < 2 else Z, .055, .008); [bolt(b, d*(r-.050)+Z*z, d, .010, .008) for z in (.21, .35)]
    h.lathe([(0, .405), (r-.088, .405), (r-.088, .426), (r-.105, .432), (0, .432)], (0, 0, 0), Z, n)
