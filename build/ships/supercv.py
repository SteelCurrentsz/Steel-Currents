"""Steel Currents: Naval Battles. What the Navy's two great nuclear carriers, the Nimitz and the Gerald R. Ford, have alike: the edge of a flight deck that stands far out over the hull, the flared plating it stands on, her
lifts' wells and the hangar doors behind them, the walk under her deck's edge with its rafts and nets, sponsons, the open bays in her sides, her fantail, her shafts and rudders, and how an island's walls are dressed.

Read by eye off photographs and detailed models of the ships. Metres: x to port, z ahead of her middle, y over her water."""
from usn_decks import *
from usn_modern import *
import usn_modern as um, random
from hullform import FT, number
from kuznetsov import cut, slot
from pt import surf


class Big:
    """One of them: her lines `L`, her flight deck's height, its edge to port `PE` and to starboard `SE` [(z, out)], her lifts [(x, z, half its breadth, half its length)], her hangar's deck, how long her deck is either way."""
    def __init__(s, L, FD, PE, SE, PO, SO, LFT, HY, ZE): s.L, s.FD, s.PE, s.SE, s.PO, s.SO, s.LFT, s.HY, s.ZE = L, FD, PE, SE, PO, SO, LFT, HY, ZE
    def hx(s, z, y): return s.L.half(min(z, s.ZE-1.2), y)
    def out(s, sg, z): return (s.PO if sg > 0 else s.SO)(z)
    def lift(s, sg, z): return next((l for l in s.LFT if l[0]*sg > 0 and abs(z-l[1]) < l[3]), None)
    def X(s, sg, z):
        """Her deck's edge there, cut in where a lift comes up."""
        l = s.lift(sg, z); return abs(l[0])-l[2] if l else s.out(sg, z)
    def zlist(s):
        zs = {round(s.ZE-1.6*i, 3) for i in range(int(2*s.ZE/1.6)+1)} | {-s.ZE} | {z for z, _ in s.PE+s.SE} | {l[1]+e for l in s.LFT for e in (-l[3]-.0005, -l[3]+.0005, l[3]-.0005, l[3]+.0005)}; r = []
        for z in sorted(z for z in zs if -s.ZE <= z <= s.ZE):
            if not r or z-r[-1] > 5e-4: r.append(z)
        return r
    def runs(s, sg, a=None, b=None, gap=0.0):
        """What there is of her deck's edge on a side between her lifts, aft to forward: [(from, to)]."""
        a = -s.ZE if a is None else a; b = s.ZE if b is None else b; o = [(a, b)]
        for l in s.LFT:
            if l[0]*sg > 0: o = [q for u, v in o for q in ((u, min(v, l[1]-l[3]-gap)), (max(u, l[1]+l[3]+gap), v)) if q[1]-q[0] > .4]
        return o
    def edge(s, sg, a, b, st=2.4): q = s.PE if sg > 0 else s.SE; return [(s.out(sg, z), z) for z in sorted({a, b} | {z for z, _ in q if a < z < b} | {round(a+st*i, 2) for i in range(1, int((b-a)/st)+1) if a+st*i < b-.3})]

    # ---- her flight deck
    def flight_deck(s, out, bow):
        """The plate, its rolled or square edge, the girders and the flared plating it stands on. bow: from where forward its edge is rounded."""
        A = P('Flight_Deck'); A.solid = True; out.append(A); zz = s.zlist(); A.add([v for z in zz for v in ((s.X(1, z), s.FD, z), (-s.X(-1, z), s.FD, z))], [(2*i+1, 2*i, 2*i+2, 2*i+3)[::-1] for i in range(len(zz)-1)], 'deck')
        E = P('Deck_Edge'); out.append(E); E.crease = 30; FD = s.FD; RP = [(0, 0), (.3, -.04), (.56, -.18), (.74, -.42), (.82, -.75), (.82, -1.4), (.7, -1.7), (.4, -1.9), (-.2, -1.96)]; PP = [(0, 0), (.1, -.02), (.12, -.08), (.12, -1.2), (0, -1.26), (-.2, -1.26)]
        def run(pts, prof):
            n = len(pts); rows = []
            for i, (x, z) in enumerate(pts):
                a, b = pts[max(0, i-1)], pts[min(n-1, i+1)]; d1 = Vector((x-a[0], z-a[1])) if i else None; d2 = Vector((b[0]-x, b[1]-z)) if i < n-1 else None; d1 = (d1 or d2).normalized(); d2 = (d2 or d1).normalized(); m = Vector((d1.y+d2.y, -d1.x-d2.x)).normalized(); k = 1/max(.55, m.dot(Vector((d1.y, -d1.x)))); rows.append([(x+m.x*o*k, FD+h, z+m.y*o*k) for o, h in prof])
            m_ = len(prof); E.add([q for r in rows for q in r], [(i*m_+j, i*m_+j+1, (i+1)*m_+j+1, (i+1)*m_+j) for i in range(n-1) for j in range(m_-1)], 'grey')
            for r, f in ((rows[0], 1), (rows[-1], -1)): E.add(r, [tuple(range(m_))[::f]], 'grey')
            return [r[-1] for r in rows]
        st = lambda a, b: [(-x, z) for x, z in reversed(s.edge(-1, a, b))]
        feet = [run(s.edge(1, bow, s.ZE)+st(bow, s.ZE), RP)]
        for sg in (1, -1): feet += [run(s.edge(1, a, b) if sg > 0 else st(a, b), PP) for a, b in s.runs(sg, None, bow)]
        xe = [s.PO(-s.ZE), s.SO(-s.ZE)]; run([(lerp(-xe[1], xe[0], i/12), -s.ZE) for i in range(13)], [(0, 0), (.3, -.05), (.52, -.2), (.62, -.5), (.62, -2.4), (.5, -2.6), (-.4, -2.7)])
        for x, z, hw, hd in s.LFT:
            sg = 1 if x > 0 else -1; xi = abs(x)-hw; p = [(sg*xi, z-hd), (sg*xi, z+hd)]; run(p if sg > 0 else p[::-1], [(0, 0), (0, -1.2), (-.2, -1.26)])
            for q in (-1, 1): E.add([(sg*xi, FD, z+q*hd), (sg*s.out(sg, z+q*hd), FD, z+q*hd), (sg*s.out(sg, z+q*hd), FD-1.3, z+q*hd), (sg*xi, FD-1.3, z+q*hd)], [(0, 1, 2, 3) if q*sg > 0 else (3, 2, 1, 0)], 'grey'); E.box(.7, FD-1.4-s.HY+1.2, .9, sg*(xi-.1), (FD-1.4+s.HY-1.2)/2, z+q*(hd-.45), .06, 'grey'); E.beam((sg*(xi+.28), s.HY-1.0, z+q*(hd-.45)), (sg*(xi+.28), FD-1.3, z+q*(hd-.45)), .18, .4, 'dark')
        for ft in feet:                                                                    # its underside, in to her plating
            h = lambda q: math.copysign(max(.05, s.hx(q[2], q[1])-.06), q[0]); V = [v for q in ft for v in (q, (h(q), q[1], q[2]))]; E.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(len(ft)-1)], 'grey')
            for q in ft[1::2]:
                w = abs(q[0])-abs(h(q)); E.beam((q[0]*.995, q[1]-.18, q[2]), (h(q), q[1]-.18, q[2]), .14, .34, 'grey') if w > .8 else None
        # the box under her round-down
        z0, z1 = -s.ZE, -s.ZE+7; y0 = FD-2.65; o = [(s.PO(z1)-.25, z1), (s.PO(z0)-.2, z0), (-s.SO(z0)+.2, z0), (-s.SO(z1)+.25, z1)]; E.prism(o[::-1], y0, FD-1.2, 'grey', top=False)
        return E
    def flare(s, A, sg, rows, ribs=True):
        """The plating that carries her overhung deck, swelling out of her side: rows [(z, y where it leaves her, how far out it is at its shoulder, that shoulder's height)], aft to forward."""
        R = []
        for z, y0, x, yk in rows: a = s.hx(z, y0)-.12; R.append([(sg*a, y0, z), (sg*lerp(a, x, .94), lerp(y0, yk, .9), z), (sg*x, yk, z), (sg*(x+.05), s.FD-1.5, z)])
        m = 4; n = len(R); f = lambda q: q if sg > 0 else q[::-1]; A.add([v for r in R for v in r], [f((i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)[::-1]) for i in range(n-1) for j in range(m-1)], 'grey')
        for r, k in ((R[0], 1), (R[-1], -1)): z = r[0][2]; w = r+[(sg*(s.hx(z, s.FD-1.5)-.12), s.FD-1.5, z)]; A.add(w, [f(tuple(range(5))[::k])], 'grey')
        for j in (1, 2): A.tube([(r[j][0]+sg*.01, r[j][1], r[j][2]) for r in R], .04, 5, 'grey')
        if ribs:
            for a, b in zip(R, R[1:]):
                for t in (0, .5): q = [tuple(Vector(u).lerp(Vector(v), t)+Vector((sg*.012, 0, 0))) for u, v in zip(a, b)]; A.tube(q[:2], .022, 4, 'grey'); A.tube(q[2:], .022, 4, 'grey')
        return R

    # ---- the walk under her deck's edge
    def walk(s, A, sg, a, b, w=1.5, seed=1, stuff=True):
        """A walk hung out from her deck's edge a man's height under it, its rail, brackets, hoses, boxes and steps up."""
        y = s.FD-1.85; X = lambda z: s.out(sg, z)+.14; n = max(1, round((b-a)/2.4)); zz = [lerp(a, b, i/n) for i in range(n+1)]; V = [v for z in zz for v in ((sg*(X(z)-.6), y, z), (sg*(X(z)+w), y, z), (sg*(X(z)+w), y-.12, z), (sg*(X(z)-.6), y-.12, z))]
        F = [q for i in range(n) for q in ((4*i, 4*i+1, 4*i+5, 4*i+4), (4*i+1, 4*i+2, 4*i+6, 4*i+5), (4*i+2, 4*i+3, 4*i+7, 4*i+6))]; F = F if sg < 0 else [q[::-1] for q in F]; A.add(V, F[0::3], 'deck'); A.add(V, F[1::3]+F[2::3]+([(0, 1, 2, 3), tuple(4*n+3-i for i in range(4))] if sg < 0 else [(3, 2, 1, 0), tuple(4*n+i for i in range(4))]), 'grey')
        for z in zz: A.beam((sg*(X(z)+w-.05), y-.2, z), (sg*(X(z)-1.0), y-.2, z), .1, .2, 'grey'); A.rod((sg*(X(z)+w-.1), y-.24, z), (sg*(X(z)-.3), y-1.1, z), .05, 6, 'grey')
        q = [(sg*(X(z)+w-.06), z) for z in zz]; lines_on(A, q if sg > 0 else q[::-1], y, h=1.05, every=1.6); [lines_on(A, [(sg*(X(z)-.0), z), (sg*(X(z)+w-.1), z)], y, h=1.05, every=2) for z in (a+.05, b-.05)]
        if stuff:
            R = random.Random(seed); z = a+2.0
            while z < b-2:
                k = R.randrange(5)
                if k == 0: hosereel(A, sg*(X(z)+.45), y, z, sg*pi/2, .4, .6)
                elif k == 1: A.box(.5, 1.2, .9, sg*(X(z)+.3), y+.6, z, .04, 'grey'); A.cube(.02, .3, .5, sg*(X(z)+.56), y+.8, z, 'dark')
                elif k == 2: [A.lathe([(0, 0), (.15, 0), (.16, .05), (.16, 1.0), (.1, 1.12), (.05, 1.2), (0, 1.2)], sg*(X(z)+.25), y, z+e, 'y', 12, 'red' if e else 'grey') for e in (0, .36)]
                elif k == 3: A.stairs((sg*(X(z)+.8), y+.02, z-1.0), (sg*(X(z)+.8), s.FD-.05, z+.9), .62)
                else: put(A, T(sg*X(z), y+.05, z) @ RY(sg*pi/2), P.door, 0, 0, 0, 'z+', .66, 1.1)
                z += R.uniform(2.6, 4.6)
    def rafts(s, A, sg, a, b, rows=2):
        """Her life rafts in their canisters, side by side on sloping racks along the walk's outer edge."""
        n = int((b-a)/1.5)
        for i in range(n):
            z = a+1.5*(i+.5); x = s.out(sg, z)+2.15
            for k in range(rows):
                with A.at(T(sg*(x+.1*k), s.FD-1.5-.9*k, z) @ RZ(-sg*.12)): A.lathe([(0, -.68), (.3, -.67), (.37, -.6), (.37, -.04), (.395, -.03), (.395, .03), (.37, .04), (.37, .6), (.3, .67), (0, .68)], 0, 0, 0, 'z', 18, 'white'); [A.ring(.376, .016, 0, 0, q*.34, 'z', 18, 4, 'dark') for q in (-1, 1)]
            [A.beam((sg*(x-.6), s.FD-1.98-.9*k, z+e), (sg*(x+.5), s.FD-1.94-.9*k, z+e), .07, .08, 'grey') for k in range(rows) for e in (-.45, .45)]; A.beam((sg*(x-.5), s.FD-1.9, z), (sg*(x-.5), s.FD-1.1-.9*rows-.3, z), .08, .08, 'grey')
    def nets(s, A, sg, a, b, up=0.0):
        """Her nets laid out from the edge of her deck on their stanchions."""
        n = max(1, round((b-a)/2.2)); q = [(sg*(s.out(sg, z)+(.84 if up else .16)), s.FD-(.6 if up else .22), z) for z in [lerp(a, b, i/n) for i in range(n+1)]]; o = [(x+sg*1.25, v+.26, z) for x, v, z in q]; [A.rod(i, j, .035, 5, 'rail') for i, j in zip(q, o)]; [A.tube([tuple(lerp(i[k], j[k], t) for k in range(3)) for i, j in zip(q, o)], .018 if t < 1 else .03, 4, 'rail') for t in (.05, .28, .52, .76, 1.0)]
    def sponson(s, A, sg, st, plat, rail=1.05, rest=()):
        """A sponson out from her side: stations [(z, [(x, y), ..] from where it leaves her out and up to its platform's edge)], aft to forward or back; its deck at `plat`, a plate screen or a rail round it."""
        R = [[(sg*(max(q[0][0], s.hx(z, q[0][1])-.12)), q[0][1], z)]+[(sg*max(x, s.hx(z, y)+.02), y, z) for x, y in q[1:]] for z, q in sorted(st)]; m = len(R[0]); n = len(R); f = lambda q: q if sg > 0 else q[::-1]; A.add([v for r in R for v in r], [f((i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)[::-1]) for i in range(n-1) for j in range(m-1)], 'grey')
        for r, k in ((R[0], 1), (R[-1], -1)): z = r[0][2]; A.add(r+[(sg*(min(abs(r[-1][0])-.02, s.hx(z, plat)-.12)), plat, z)], [f(tuple(range(m+1))[::k])], 'grey')
        e = [(abs(r[-1][0]), r[-1][2]) for r in R]; V = [v for x, z in e for v in ((sg*min(x-.02, s.hx(z, plat)-.2), plat, z), (sg*x, plat, z))]; A.add(V, [f((2*i, 2*i+1, 2*i+3, 2*i+2)[::-1]) for i in range(n-1)], 'deck')
        o = [(min(e[0][0]-.05, s.hx(e[0][1], plat)+.05), e[0][1])]+e+[(min(e[-1][0]-.05, s.hx(e[-1][1], plat)+.05), e[-1][1])]; q = [(sg*(x-.05), z) for x, z in o]; q = q if sg > 0 else q[::-1]; q = [a for a, b in zip(q, q[1:]+[None]) if b is None or math.dist(a, b) > .08]
        if rail > 0: screen(A, q, plat-.06, plat+rail, every=1.1)
        else: lines_on(A, q, plat, h=1.05, every=1.5)
        [A.tube([(r[k][0]+sg*.01, r[k][1], r[k][2]) for r in R], .035, 5, 'grey') for k in range(1, m-1)]
        for r in R[1:-1]: A.tube([(x+sg*.012, y, z) for x, y, z in r], .025, 4, 'grey')

    # ---- what is cut in her side
    def openings(s, H, out, bays, fantail, doors):
        """Her hangar doors, the open bays in her sides and the long slot across her stern cut out of her shell; the bays' decks, walls and what stands in them, her mooring deck, the doors' frames."""
        L = s.L; DR = [(1 if x > 0 else -1, z-doors[0], z+doors[0], s.HY, doors[1]) for x, z, _, _ in s.LFT]; ps = [((min(sg*8, sg*30), y0-3, z0-9), (max(sg*8, sg*30), y1+3, z1+9), [((0, y0, 0), (0, 1, 0)), ((0, y1, 0), (0, 1, 0)), ((0, 0, z0), (0, 0, 1)), ((0, 0, z1), (0, 0, 1))]) for sg, z0, z1, y0, y1 in bays+DR]; w, f0, f1, zi = fantail
        ps.append(((-w-6, f0-2, -s.ZE-2), (w+6, f1+2, zi+4), [((0, f0, 0), (0, 1, 0)), ((0, f1, 0), (0, 1, 0)), ((w, 0, 0), (1, 0, 0)), ((-w, 0, 0), (1, 0, 0))])); zs = lambda y: L.z(L.stern((y-L.base)/FT)); lim = zs(f0)+1.6
        cut(H, lambda c: any(sg*c.x > 10 and z0 < c.z < z1 and y0 < c.y < y1 for sg, z0, z1, y0, y1 in bays+DR) or (c.z < lim and abs(c.x) < w and f0 < c.y < f1), ps); A = P('Side_Bays'); out.append(A)
        for sg, z0, z1, y0, y1 in bays:
            x0 = s.hx((z0+z1)/2, y0)-4.4; n = max(1, round((z1-z0)/6)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; X = lambda z, y: s.hx(z, y)-.03; f = lambda a: a if sg > 0 else a[::-1]
            for a, b in zip(zz, zz[1:]): A.add([(sg*x0, y0, a), (sg*X(a, y0), y0, a), (sg*X(b, y0), y0, b), (sg*x0, y0, b)], [f((3, 2, 1, 0))], 'deck'); A.add([(sg*x0, y1, a), (sg*X(a, y1), y1, a), (sg*X(b, y1), y1, b), (sg*x0, y1, b)], [f((0, 1, 2, 3))], 'grey'); A.add([(sg*x0, y0, a), (sg*x0, y0, b), (sg*x0, y1, b), (sg*x0, y1, a)], [f((3, 2, 1, 0))[::1]], 'grey')
            for z, k in ((z0, 1), (z1, -1)): A.add([(sg*x0, y0, z), (sg*X(z, y0), y0, z), (sg*X(z, y1), y1, z), (sg*x0, y1, z)], [f((0, 1, 2, 3)[::k])], 'grey')
            lines_on(A, [(sg*(X(z, y0)-.12), z) for z in (zz if sg > 0 else zz[::-1])], y0, h=1.05, every=2.0); fr = [(sg*(X(z, y)+.04), y, z) for y, z in ((y0, z0), (y0, z1), (y1, z1), (y1, z0))]; A.tube(fr, .09, 6, 'grey', closed=True)
            for i, (a, b) in enumerate(zip(zz, zz[1:])): m = (a+b)/2; put(A, T(sg*x0, y0+.12, m-1.2) @ RY(sg*pi/2), P.door, 0, 0, 0, 'z+', .8, 1.8); put(A, T(sg*x0, y0+1.4, m+1.2) @ RY(sg*pi/2), THINGS[('stow', 'hose', 'pipes', 'duct')[i % 4]][0]); A.tube([(sg*(x0+.2), y1-.4, a+.1), (sg*(x0+.2), y1-.4, b-.1)], .1, 8, 'grey'); hosereel(A, sg*(x0+1.6), y0, m+.6, 0, .36, .5) if i % 2 else mushroom(A, sg*(x0+1.4), y0, m, .3, .8)
        y0, y1 = f0, f1; a0, a1 = zs(y0)+.06, zs(y1)+.06; A.add([(-w, y0, a0), (w, y0, a0), (w, y0, zi), (-w, y0, zi)], [(3, 2, 1, 0)], 'deck'); A.add([(-w, y1, a1), (w, y1, a1), (w, y1, zi), (-w, y1, zi)], [(0, 1, 2, 3)], 'grey'); A.add([(-w, y0, zi), (w, y0, zi), (w, y1, zi), (-w, y1, zi)], [(3, 2, 1, 0)], 'grey')
        for q in (-1, 1): A.add([(q*w, y0, a0), (q*w, y0, zi), (q*w, y1, zi), (q*w, y1, a1)], [(0, 1, 2, 3)[::-q]], 'grey')
        lines_on(A, [(x, a0+.25) for x in [lerp(w-.1, -w+.1, i/12) for i in range(13)]], y0, h=1.05, every=2.2); [A.beam((x, y0, a0+.4), (x, y1, a1+.4), .34, .34, 'grey') for x in [lerp(-w, w, k/6) for k in range(1, 6)]]
        for x in (-w*.7, -w*.35, w*.35, w*.7): A.lathe([(.55, 0), (.55, .1), (.34, .2), (.32, .85), (.5, .98), (.5, 1.16), (0, 1.2)], x, y0, zi+3.0, 'y', 22, 'grey'); bitt_(A, x+1.6, y0, a0+1.6)
        for x in (-w*.55, 0, w*.55): put(A, T(x, y0+.1, zi-.0) @ RY(pi), P.door, 0, 0, 0, 'z+', .9, 1.9)
        for sg, z0, z1, ya, yb in DR:
            q = [(sg*(s.hx(z, y)+.05), y, z) for y, z in ((ya, z0), (yb, z0), (yb, z1), (ya, z1))]; A.tube(q, .1, 6, 'grey'); x = q[0][0]; A.beam((x+sg*.02, yb+.4, z0-2.2), (x+sg*.02, yb+.4, z1+2.2), .16, .5, 'grey'); A.beam((x+sg*.3, ya-.16, z0-.4), (x+sg*.3, ya-.16, z1+.4), .7, .3, 'grey')
        return A

    # ---- under water
    def underwater(s, out, shafts, rudders, bk=(-30, 30)):
        """Her bilge keels, four shafts in their A-brackets and two rudders. shafts [(where it leaves her, where its screw is), ..]; rudders [(x, its foot, its head, leading edge, trailing edge, thickness)]."""
        K = P('Keel'); K.crease = 40; out.append(K); L = s.L
        for sg in (1, -1):
            for a, b in shafts:
                a, b = Vector((sg*a[0], a[1], a[2])), Vector((sg*b[0], b[1], b[2])); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .42, 18, 'hull'); K.tube([tuple(a+Vector((0, .9, 0))), tuple(a+u*4), tuple(a+u*7), tuple(a+u*8.6)], .82, 20, 'hull')
                for z in (b.z+3.0, lerp(b.z, a.z, .5)):
                    q = c(z); K.tube([tuple(q-u*1.6), tuple(q-u*1.3), tuple(q+u*1.3), tuple(q+u*1.6)], .78, 20, 'hull')
                    for X in (abs(q.x)-2.7, abs(q.x)+2.7): X = max(.5, X); e = Vector((sg*X, 0, z+.3)); e.y = next((v for v in [q.y+.03*k for k in range(700)] if L.half(e.z, v) > X), q.y+4)+.4; foil(K, q, e, 1.9, .3)
            for x, y0, y1, zl, zt, th in rudders:
                R = []
                for i in range(7):
                    t = i/6; y = lerp(y0, y1, t); a, b = lerp(zl-1.1, zl, t), zt+.2*(1-t); prof = [(u, 1.4845*math.sqrt(u)-.63*u-1.758*u*u+1.4215*u**3-.5075*u**4) for u in (0, .03, .09, .18, .3, .45, .62, .8, 1)]; T_ = th*lerp(.62, 1, t); up = [(sg*x+T_*h, y, lerp(a, b, u)) for u, h in prof]; R.append(up+[(2*sg*x-px, py, pz) for px, py, pz in up[-2:0:-1]])
                K.loft(R, 'hull'); K.lathe([(.8, y1-.1), (.74, y1+2.2)], sg*x, 0, lerp(zl, zt, .36), 'y', 22, 'hull')
        bilge_keel(K, L, bk[0], bk[1], y=lambda z: -8.7, d=1.1); return K


def numbers(out, L, rows):
    """Her number painted on her bows and quarters, in a piece of its own, every face of it looking out from her side. rows: [(text, z, its foot, its height)]."""
    U = P('Hull_Numbers'); U.solid = True; out.append(U); [number(U, L, t, z, y, h, lift=.04) for t, z, y, h in rows]
    for i, f in enumerate(U.F):
        v = [Vector(U.V[k]) for k in f]; n = (v[1]-v[0]).cross(v[2]-v[0])
        if n.x*v[0].x < 0: U.F[i] = tuple(f)[::-1]


def bitt_(p, x, y, z):
    p.box(1.7, .12, .7, x, y+.06, z, .03, 'grey'); [p.lathe([(.22, 0), (.22, .74), (.3, .8), (.3, .9), (0, .92)], x+q*.5, y+.1, z, 'y', 16, 'grey') for q in (-1, 1)]


def block_(p, poly, y0, y1, seed=0, doors=(), what=('hose', 'jbox', 'pipes', 'lamp', 'stow', 'duct'), share=.6, gap=.7, plates=2.6, laps=(), roof=True, hang=True):
    """A house on any plan: poly in the order port side aft to forward, then back along her starboard side; its walls plated and hung with gear. doors: [(which wall, how far along)]. Returns its walls."""
    p.prism(poly, y0-.05, y1-.08, 'grey', top=False, bottom=False); n = len(poly); F = []
    for i in range(n):
        a, b = poly[i], poly[(i+1) % n]
        if math.dist(a, b) < .9: F.append(None); continue
        W = Face(p, (a[0], y0, a[1]), (b[0], y0, b[1]), (a[0], y1-.08, a[1]), (b[0], y1-.08, b[1]), sides=(1,)); [W.door(t) for k, t in doors if k == i]; F.append(W)
    for i, W in enumerate(F):
        if W and hang: W.fill(seed+i, what, gap, share); W.plates(plates, laps=laps)
    if roof: deck_plate(p, outset_(poly, .06), y1, .12)
    return F


def outset_(poly, d):
    """A closed outline moved out by d."""
    n = len(poly); A = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(poly, poly[1:]+poly[:1])); k = 1 if A > 0 else -1; r = []
    for i in range(n):
        a, b, c = (Vector(poly[j % n]) for j in (i-1, i, i+1)); u, v = (b-a).normalized(), (c-b).normalized(); m = Vector((u.y+v.y, -u.x-v.x)); m = m.normalized() if m.length > 1e-6 else Vector((u.y, -u.x)); q = b+m*d*k/max(.35, m.dot(Vector((u.y, -u.x)))); r.append((q.x, q.y))
    return r


def gallery_(p, run, y, w=1.3, h=1.15, solid=True, kn=1.0, every=2.0):
    """A walk along a house's wall, `run` the wall's line with what stands clear of it on the outer hand; its floor, screen or rails, knees under it."""
    o = [(a, b) for a, b in run]; q = outset(o, w); poly = o+q[::-1]; A = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(poly, poly[1:]+poly[:1])); deck_plate(p, poly if A > 0 else poly[::-1], y, .1); e = [o[0]]+outset(o, w-.05)+[o[-1]]; screen(p, e, y-.1, y+h, every=1.0) if solid else lines_on(p, e, y, h=1.05, every=1.4)
    if kn:
        a, b = Line(o), Line(q); n = max(1, round(a.L/every)); [knee(p, a.at(a.L*(i+.5)/n), tuple(lerp(u, v, .95) for u, v in zip(a.at(a.L*(i+.5)/n), b.at(b.L*(i+.5)/n))), y-.1, kn, .05, True) for i in range(n)]


def bridge_windows(p, run, y0, h, step=.95): framed(p, Line(run), y0, h, step, mull=.1, visor=.24, wipe=2)
