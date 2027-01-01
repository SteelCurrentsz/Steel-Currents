"""41 cm/45 twin turret of the Nagato class, traced: the camera was worked out for a photograph of the turret's shell in a large model's parts and for the turret drawing on that kit's sheet, 50 marks in all
solved together, and the house, its three-strip roof, the joints, steps, hood and rangefinder set where the marks fall; canvas, ladder, jacket lugs and muzzles off the photographs of the Nagato's bow and
stern turrets in the 1930s. Scaled by the guns' spacing. The outside only."""
from traced import *
F0 = .42; GX = (-1.22, 1.22); T0 = V((0, 2.05, F0+.84)); L = 14.75; z = lambda v: F0+v
SPEC = dict(name='41 cm/45 3rd Year Type, twin (Nagato class)', category='Main battery', caliber_mm=410, bore_length_m=18.45, barrel_count=2, spacing=1.22, trunnion=tuple(T0), muzzle=L, recoil=1.15, elev=(-3, 43), traverse=(-150, 150),
            view=4.5, centre=(-.1, 3.6, 2.0), ortho=34, side=(0, 2.9, 1.5), hero=(-6.2, 5.6, 3.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.6), show=5, clear_r=0, gap=.02, mz=3.0)
W = Strips([(2.95, 1.47, z(2.37), 2.79, z(1.70)), (-.30, 1.47, z(2.52), 3.10, z(2.05)), (-2.94, 1.47, z(2.74), 3.25, z(2.20)), (-5.26, 1.47, z(2.88), 3.26, z(2.28)), (-7.40, 1.47, z(2.96), 3.20, z(2.30))],
           [(2.73, 4.56), (3.62, 3.35), (4.22, 1.95), (4.55, .30), (4.62, -1.30), (4.45, -3.60), (4.18, -5.60), (3.92, -7.35)], .42, F0)
def sheet(c, x, hi, seed):
    """The white canvas over a slot: laced flat all round its edge, its head standing out like a box with a stiff step across it, the rest drawn down and out to the gun's collar."""
    w, k, m = .79, 64 if hi else 16, 20 if hi else 5; rnd = random.Random(seed); ph = [rnd.uniform(0, 6) for _ in range(5)]; zt, zb = z(2.34), z(.06); o = T0+X*x; d = 3.86; rc = .655
    def edge(a): u, v = math.cos(a), math.sin(a); n = 8; f = (abs(u)**n+abs(v)**n)**(-1/n); return V((x+w*u*f, 0, lerp(zb, zt, (v*f+1)/2)))
    yc = T0.y+d; ht = lambda y: lerp(zt+.03, zt-.10, (y-2.95)/.72) if y < 3.67 else lerp(zt-.10, zt-.47, min(1, (y-3.67)/.16)) if y < 3.95 else lerp(zt-.47, o.z+rc, ((y-3.95)/(yc-3.95))**.9)
    vs = []
    for j in range(m+1):
        t = j/m; sm = t**1.25
        for i in range(k):
            a = 2*pi*i/k; p = edge(a); p.y = W.fy(p.z)+.045; e = o+V((rc*math.cos(a), d, rc*math.sin(a))); r = V((lerp(p.x, e.x, sm), lerp(p.y, e.y, t), lerp(p.z, e.z, t))); v = (p.z-zb)/(zt-zb)
            if v > .5: g_ = min(1, (v-.5)/.42); g_ = g_*g_*(3-2*g_)*min(1, t*9); r.z = lerp(r.z, ht(r.y), g_)
            r.x += math.cos(a)*.10*math.sin(pi*t); f = (.022*math.sin(7*a+ph[0]+5*t)+.014*math.sin(15*a+ph[1]-8*t)+.026*math.sin(3*a+ph[2]+3*t)+(.05*abs(math.sin(4.5*a+ph[3]))*t if v < .6 else 0))*math.sin(pi*min(1, t*1.05)); vs.append(r+V((math.cos(a), .3, math.sin(a)))*f)
    for i in range(k): a = 2*pi*i/k; vs.append(o+V((.03*math.cos(a), d-.10, .03*math.sin(a))))
    m += 1; c.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)], 'white'); E = [edge(2*pi*i/k) for i in range(k)]; [setattr(p, 'y', W.fy(p.z)+.03) for p in E]; c.tube(E, .030, 6 if hi else 3, 'white', closed=True)
    if hi: return resample(E, .16, closed=True)
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg; W.build(h, [(x, .72) for x in GX], hi)
    base.lathe([(3.8, 0), (5.00, 0), (5.00, .05), (4.94, .07), (4.90, F0-.16), (3.8, F0-.16)], (0, 0, 0), Z, sg(110)); h.lathe([(3.8, F0-.14), (5.02, F0-.14), (5.06, F0-.13), (5.06, F0-.09), (4.98, F0-.06), (4.3, F0-.06), (4.3, F0+.0), (3.9, F0+.0)], (0, 0, 0), Z, sg(110)); hi and bolts(base, (0, 0, .05), Z, 4.97, 60, .018, .012)
    for x in GX:                                                                       # the slots behind the canvas: cheeks and a dark floor
        for e in (-1, 1): flat(h, [W.ft(x+e*.72, z(0)), W.ft(x+e*.72, z(2.37)), V((x+e*.72, 2.4, z(2.37))), V((x+e*.72, 3.2, z(0)))], V((-e, 0, 0)))
        R = sheet(c, x, hi, 5 if x < 0 else 8); hi and [h.rivet(p+W.nf*.0, W.nf, .020) for p in [V((q.x+(.07 if q.x > x else -.07), 0, q.z)) for q in R] if not setattr(p, 'y', W.fy(p.z)) and abs(p.x) > .55 and p.z < z(2.2)]
    for q in (-1, 1):
        # the flank's seams, a hooded sight in the forward part, rungs, studs round the foot and under the rim
        for y in (-.30, -4.10):
            zr = W.at(y)[4]; a, n = W.flank(q, y, F0+.05); b, _ = W.flank(q, y, zr-.05); seam(h, a, b, n, .014); hi and [h.rivets([W.flank(q, y+e, F0+.10)[0], W.flank(q, y+e, zr-.12)[0]], n, .28, .019) for e in (-.10, .10)]
        if hi: [h.rivets([W.wall(q, .03+.94*i/16, v)[0] for i in range(17)], lambda p, v=v: W.wall(q, .5, v)[1], .36, .019) for v in (.06, .95)]
        p, n = W.flank(q, 2.30, z(1.02)); F = F_(p, n, Z); h.lathe([(.40, 0), (.40, .03), (.36, .05), (.33, .05), (.31, .16), (0, .16)], p, n, sg(26)); hi and bolts(h, p+n*.03, n, .365, 12, .012, .010); dn = (n+V((0, .9, -.1))).normalized(); h.lathe([(0, -.1), (.20, -.1), (.20, .30), (.23, .31), (.23, .36), (.17, .36)], p+n*.16, dn, sg(20)); h.lathe([(.17, .355), (0, .30)], p+n*.16, dn, sg(20), 'glass')
        a, n = W.flank(q, -4.6, z(.12)); b, _ = W.flank(q, -4.6, z(2.15)); treads(h, a, b, n, w=.42, step=.27)
        E = W.rimz(q, .16); hi and h.rivets(E, W.roofn(q*3, -3), .30, .018); S_ = [W.top(q*(W.at(y)[3]-.24), y) for y in (2.2, .9, -.4, -1.7, -3.0)]; slackrope(h, S_, ht=.92, sag=.05)
        # the roof's joints fore and aft, steps set across it
        for (ya, *_), (yb, *_) in zip(W.st, W.st[1:]): seam(h, W.top(q*1.47, ya-.05), W.top(q*1.47, yb+(.0 if yb > -7 else .2)), (W.roofn(q*1.3, -1)+W.roofn(q*1.7, -1)), .016)
        for x in [1.75, 2.0, 2.25, 2.5, 2.75]: h.bar([W.top(q*x, -1.50), W.top(q*x, -1.82)], W.roofn(q*x, -1.6), .05, .035)
        for x, y in ((2.55, .45), (2.20, .90), (2.60, 1.35), (2.15, 1.80), (2.45, 2.20)): (q > 0 or y > 1.2) and h.bar([W.top(q*(x-.13), y+.13), W.top(q*(x+.13), y-.13)], W.roofn(q*x, y), .05, .035)
        lug(h, *W.flank(q, 1.0, z(.45))); eye(h, W.top(q*2.9, -.1), W.roofn(q*2.9, -.1), Y)
    for x in (-1.2, -.9, -.6, -.3, 0, .3, .6, .9, 1.2): h.bar([W.top(x, -1.50), W.top(x, -1.82)], Z, .05, .035)
    for y in (-.30, -2.94):
        P = [W.top(x, y) for x in (-3.0, -1.47, 1.47, 3.0)]; [seam(h, a, b, W.roofn((a.x+b.x)/2, y-.03), .018) for a, b in zip(P, P[1:])]; hi and [[h.rivets([a+Y*e, b+Y*e], W.roofn((a.x+b.x)/2, y+e), .24, .018) for a, b in zip(P, P[1:])] for e in (-.10, .10)]
    # the ladder up the face between the guns, its strings over the head of the roof; the little periscope behind it
    for e in (-1, 1): h.bar([W.ft(e*.26, z(.06)), W.ft(e*.26, z(2.34)), W.top(e*.26, 2.72)], lambda i: (W.nf, (W.nf+Z).normalized(), Z)[i], .07, .07)
    for i in range(10 if hi else 5): a = W.ft(0, lerp(z(.18), z(2.25), i/(9 if hi else 4)))+W.nf*.045; h.tube([a-X*.26, a+X*.26], .020, 7 if hi else 3)
    for e in (-1, 1): h.bar([W.ft(e*.44, z(.03)), W.ft(e*.44, z(2.35))], W.nf, .07, .035); hi and h.rivets([W.ft(e*.44, z(.10))+W.nf*.035, W.ft(e*.44, z(2.28))+W.nf*.035], W.nf, .16, .015)
    o = W.top(0, 2.02); h.box((.42, .42, .04), F_(o, Z, Y), c=.01 if hi else 0); h.box((.28, .28, .26), F_(o+Z*.03, Z, Y), c=.03 if hi else 0); h.box((.17, .10, .012), F_(o+V((0, .14, .19)), Y, Z), 'glass', c=0)
    # the trainer's hood on the port strip: a long low shelter with an arched head over its door
    p = W.top(-2.20, -1.66); n = W.roofn(-2.16, -1.62); F = F_(p, n, V((.27, 1, 0))); M = lambda a, b, c_: F @ V((a, b, c_)); n3 = F.to_3x3()
    h.box((.64, 1.92, .05), F, c=.012 if hi else 0); h.box((.46, 1.76, .66), F @ Matrix.Translation(V((.02, 0, .04))), c=.05 if hi else 0); k = 12 if hi else 5
    for xx, t_, m_ in ((-.245, .07, 'paint'), (.20, .05, 'paint')): h.plate([M(xx, -.27-.36*1.0, .60)]+[M(xx, -.27+.36*math.cos(a), .60+.34*math.sin(a)) for a in [lerp(pi, 0, i/k) for i in range(k+1)]]+[M(xx, -.27+.36, .60)], n3 @ -X, t_)
    for i in range(k): a, b = lerp(pi, 0, i/k), lerp(pi, 0, (i+1)/k); h.add([M(u, -.27+.36*math.cos(v), .60+.34*math.sin(v)) for u in (-.30, .20) for v in (a, b)], [(0, 1, 3, 2)])
    A = [M(-.312, -.27-.17, .10)]+[M(-.312, -.27+.17*math.cos(a), .58+.17*math.sin(a)) for a in [lerp(pi, 0, i/8) for i in range(9)]]+[M(-.312, -.27+.17, .10)]; h.tube(A, .018, 6 if hi else 3); h.plate(A, n3 @ -X, .012); h.box((.30, .16, .02), F_(M(-.212, .52, .42), n3 @ -X, n), c=.005 if hi else 0); h.box((.24, .09, .010), F_(M(-.234, .52, .42), n3 @ -X, n), 'glass', c=0); hi and [hexb(h, M(a*.28, b, .05), n, .014, .012, False) for a in (-1, 1) for b in (-.86, -.4, .05, .5, .86)]
    rangefinder(h, hi)
    # the back: a door and louvres under the rangefinder's overhang
    B, T_ = W.backs; nb = V((0, -1, .04)).normalized(); yb = -7.35-W.tail; backdoor(h, yb-.02, 0, z(1.10), nb); [louvres(h, (B[4+q*3]+T_[4+q*3])/2+V((-q*.32, -.03, .1)), V((q*.16, -1, .04)), .70, .55) for q in (-1, 1)]; [lamp(h, V((q*.75, yb-.0, z(2.1))), nb, hi) for q in (-1, 1)]
    prof = [(.43, .9), (.44, 1.0), (.44, 3.0), (.50, 3.2), (.50, 3.76), (.66, 3.82), (.66, 5.86), (.58, 5.94), (.545, 6.35), (.530, 6.41), (.430, 10.2), (.352, L-.95), (.350, L-.70), (.362, L-.50), (.372, L-.10), (.356, L-.03), (.345, L)]
    M_ = finish(SPEC, base, h, c, g, GX, prof, .205, (), None)
    for b, x in zip(M_['parts'][4:], GX):
        o = T0+X*x; b.lathe([(.44, 2.75), (.57, 3.15), (.60, 3.30), (.60, 3.83)], o, Y, sg(44), 'white'); [b.lathe([(.655, s-.10), (.705, s-.085), (.705, s+.085), (.655, s+.10)], o, Y, sg(44)) for s in (4.02, 4.60, 5.18, 5.74)]
        for a in (pi/2-.32, pi/2+.32, -pi/2-.5, -pi/2+.5, 0, pi):
            n = V((math.cos(a), 0, math.sin(a))); b.bar([o+n*.66+Y*3.96, o+n*.66+Y*5.79], n, .11, .075 if a not in (0, pi) else .055); hi and [hexb(b, o+n*(.735 if a not in (0, pi) else .715)+Y*s, n, .026, .022, False) for s in (4.02, 4.60, 5.18, 5.74)]
        for e in (-1, 1): a = pi/2+e*.32; n = V((math.cos(a), 0, math.sin(a))); b.plate([o+n*r_+Y*s for r_, s in ((.70, 5.26), (.70, 5.80), (.88, 5.76), (.92, 5.60), (.84, 5.36))], V((-n.z, 0, n.x)), .07)
        b.lathe([(.368, L-.42), (.376, L-.40), (.376, L-.34), (.368, L-.32)], o, Y, sg(40)); hi and b.lathe([(.25, L+.002), (.33, L-.002), (.33, L-.012)], o, Y, sg(40), 'gun')
    for x in GX: g.lathe([(.50, 1.9), (.50, 2.2), (0, 2.2)], T0+X*x, Y, sg(24), 'dark')
    return M_
def rangefinder(h, hi):
    """The long rangefinder carried athwart the roof: a deck-like box, deep ahead and thin aft, its square glazed heads thrown forward at the ends."""
    zt = z(4.06); yf, yr = -4.62, -7.22; c = .03 if hi else 0; P = [(-4.45, yf), (4.45, yf), (4.62, yf-.35), (5.13, yr+.55), (5.13, yr), (-5.13, yr), (-5.13, yr+.55), (-4.62, yf-.35)]; lo = lambda x, y: lerp(z(3.36), z(3.00), (y-yr)/(yf-yr)); T = [V((x, y, zt+(y-yf)*-.00)) for x, y in P]; B = [V((x, y, lo(x, y))) for x, y in P]
    house(h, T+B, [tuple(range(8)), tuple(range(8, 16))[::-1]]+[(i, 8+i, 8+(i+1) % 8, (i+1) % 8) for i in range(8)], chamfer=.03); h.tube([p-Z*.02 for p in T], .020, 6 if hi else 3, closed=True); h.bar([V((-4.3, yf+.005, zt-.16)), V((4.3, yf+.005, zt-.16))], Y, .05, .025)
    # its foot on the roof, the brackets under its arms
    y1, y2 = yf-.06, yr+.25; E = [V((x, y, W.z(x, y)-.05)) for x, y in ((-3.18, y1), (3.18, y1), (3.18, y2), (-3.18, y2))]; G = [V((x, y, lo(x, y)+.05)) for x, y in ((-3.18, y1), (3.18, y1), (3.18, y2), (-3.18, y2))]; mid = [V((s*1.47, y, W.z(1.47, y)-.05)) for y, s in ((y1, -1), (y1, 1), (y2, 1), (y2, -1))]
    flat(h, [G[0], E[0], mid[0], mid[1], E[1], G[1]], Y); flat(h, [G[2], E[2], mid[2], mid[3], E[3], G[3]], -Y); flat(h, [G[1], E[1], E[2], G[2]], X); flat(h, [G[3], E[3], E[0], G[0]], -X); hi and [h.rivets([V((s*3.0, y1+.002, zz)), V((-s*3.0, y1+.002, zz))], Y, .24, .018) for s, zz in ((1, z(3.10)),)]; hi and h.rivets([V((-4.2, yf+.002, z(3.9))), V((4.2, yf+.002, z(3.9)))], Y, .24, .016); hi and h.rivets([V((-3.9, yf+.002, z(3.14))), V((3.9, yf+.002, z(3.14)))], Y, .24, .016)
    for q in (-1, 1):
        for y in (-4.95, -5.9, -6.8): h.plate([V((q*3.18, y, lo(0, y)+.03)), V((q*4.5, y, lo(0, y)+.03)), V((q*3.18, y, W.z(3.18, y)+.25))], Y, .035)
        # the head: a trunk, its flared frame, the four panes
        x0 = q*4.74; f = .0; S_ = [(-4.95, .38, .52, 3.52), (-4.45, .40, .58, 3.50), (-3.75, .47, .74, 3.42), (-3.52, .50, .84, 3.40)]; loft(h, [rsec2(x0+q*.03*i, y, z(zc), a, b, .12, 4 if hi else 2) for i, (y, a, b, zc) in enumerate(S_)], caps=True); F = F_(V((x0+q*.09, -3.52, z(3.40))), Y, Z); R = [(s*.46, t*.80) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        h.tube([F @ V((a*1.0, b*1.0, .01)) for a, b in rsq(.47, .81, .12, 4 if hi else 2)], .050, 7 if hi else 3, closed=True); h.box((.80, 1.46, .012), F, 'glass', c=0); h.box((.045, 1.50, .035), F, c=.006 if hi else 0); h.box((.84, .045, .035), F, c=.006 if hi else 0); h.box((1.02, .22, .05), F_(V((x0+q*.09, -3.50, z(4.27))), Z, Y), c=.012 if hi else 0)
        h.box((.72, .05, .10), F_(V((q*3.95, yf-.10, zt)), Z, Y), c=.01 if hi else 0); h.box((.95, 1.0, .05), F_(V((q*4.48, yf-.62, zt)), Z, Y), c=.012 if hi else 0); S = [V((q*(5.00), y, zt)) for y in (yf-.9, yf-1.7, yr+.1)]; slackrope(h, S, ht=.75, sag=.03); hi and [h.rivets([V((q*5.132, yr+.08, zz)), V((q*5.132, yr+.5, zz))], X*q, .14, .014) for zz in (z(3.5), z(3.95))]
    for x in (-3.9, -2.9, -2.05, -1.15, -.2, .25, 1.15, 2.0, 2.9, 3.9): seam(h, V((x, yf-.08, zt)), V((x, yr+.05, zt)), Z, .016); hi and h.rivets([V((x+.08, yf-.15, zt)), V((x+.08, yr+.12, zt))], Z, .26, .015)
    k = 12 if hi else 5; h.tube([V((1.75+.62*math.cos(a), yf-.25-.85*math.sin(a), zt+.012)) for a in [lerp(0, pi, i/k) for i in range(k+1)]], .016, 5 if hi else 3); h.lathe([(0, 0), (.24, 0), (.24, .03), (.17, .05), (.11, .55), (.13, .56), (.13, .62), (0, .64)], (.15, yr+.30, zt), Z, U.sg(20)); S = [V((x, yr+.10, zt)) for x in (-4.7, -3.1, -1.5, 1.7, 3.2, 4.7)]; slackrope(h, S[:3], ht=.75, sag=.05); slackrope(h, S[3:], ht=.75, sag=.05)
def rsq(a, b, r, k):
    return [(sx*(a-r)+r*math.cos(t), sy*(b-r)+r*math.sin(t)) for sx, sy, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for t in [t0+pi/2*i/k for i in range(k+1)]]
def rsec2(x, y, zc, a, b, r, k): return [V((x+u, y, zc+v)) for u, v in rsq(a, b, r, k)]
