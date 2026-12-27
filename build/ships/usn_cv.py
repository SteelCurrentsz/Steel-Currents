"""Steel Currents: Naval Battles. What the American fleet carriers have alike (the Essex, the Lexington, the Midway): the
flight deck on its girders with its ends rolled down, the galleries hung along its edges with their guns, the hangar's walls
with their roller curtains, the sponsons out from her side, the lattice masts that lie down outboard, the lift that rides up
her side. Drawn in metres, +z her bow, +x her port side. A ship's own file has the tables of how wide things are."""
from usn_std import *
from usn_late import dish
from fine import lattice, knee, screen, framed, Line, wire, egg, tread
from parts import anchor, bilge_keel, rudder, radar_ye
import usn_cruiser as us


class Carrier:
    """L her lines; FD, UND the top and underside of her flight deck, GAL her galleries, MAIN her hangar deck; EP, ES tables of
    how far out her deck goes to port and to starboard at a place along her, WP, WS her hangar's walls under it."""
    def __init__(s, L, f, FD, UND, GAL, MAIN, EP, ES, WP, WS, lifts, z0, z1, d=.0):
        s.L, s.f, s.FD, s.UND, s.GAL, s.MAIN, s.EP, s.ES, s.WP, s.WS, s.lifts, s.z0, s.z1 = L, f, FD, UND, GAL, MAIN, EP, ES, WP, WS, lifts, z0, z1; s.wz = (-999, 999); s.K = Deck(L, None)
    def E(s, sg, z): return (s.EP if sg > 0 else s.ES)(z)
    def W(s, sg, z): return (s.WP if sg > 0 else s.WS)(z)
    def edge(s, sg, a, b, o=0.0, n=None):
        n = n or max(2, round(abs(b-a)/2.4)); return [(sg*(s.E(sg, z)+o), z) for z in [lerp(a, b, i/n) for i in range(n+1)]]

    # -------- the flight deck -----------------------------------------------------------------------------------------------
    def flight_deck(s, out, breaks=(), bents=(), quiet=lambda sg, z: False, steps=(), stringers=()):
        """Its plate (the game takes it up and lays its planking over the outline), its edge's trough, what it stands on. `breaks`: where its edge turns; `bents` (z, half length or None, depth);
        `quiet(sg, z)`: no edge there (an island's deck joins it); `stringers` (z0, z1): the open ends, where one sees the girders along her."""
        D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G); FD, UND = s.FD, s.UND
        def plate(p, v, mat, inset, wells, up):
            zs = {s.z0, s.z1, *breaks}
            for _, _, a, b in wells: zs |= {a, b}
            zs |= {lerp(s.z0, s.z1, i/52) for i in range(1, 52)}; zs = sorted(z for z in zs if s.z0 <= z <= s.z1)
            for a, b in zip(zs, zs[1:]):
                if b-a < 1e-6: continue
                c = (a+b)/2; hole = next((q for q in wells if q[2] < c < q[3]), None); e = 1e-4
                X = lambda k, z: -(s.E(-1, z)-inset) if k == 0 else s.E(1, z)-inset if k == 1 else hole[0]-hole[1] if k == 'a' else hole[0]+hole[1]
                for lo, hi in (((0, 1),) if not hole else ((0, 'a'), ('b', 1))):
                    V = [(X(lo, a+e), v, a), (X(hi, a+e), v, a), (X(hi, b-e), v, b), (X(lo, b-e), v, b)]
                    if V[1][0]-V[0][0] > .02: p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
        W_ = [(x, h, a, b) for x, h, a, b in s.lifts]; plate(D_, FD, 'deck', 0, W_, True); plate(G, UND, 'dark', .3, [(x, h+.3, a-.3, b+.3) for x, h, a, b in W_], False)
        for sg in (1, -1):
            zs = sorted({s.z0, s.z1, *breaks, *[lerp(s.z0, s.z1, i/40) for i in range(1, 40)]}); run = []
            for a, b in zip(zs, zs[1:]):
                if quiet(sg, (a+b)/2): continue
                o = [(sg*s.E(sg, a+1e-4), a), (sg*s.E(sg, b-1e-4), b)]; q = o if sg > 0 else o[::-1]
                if math.dist(*q) < 1e-3: continue
                F.wall(q, UND-.12, FD-.004, .06, 'grey'); F.tube([(x+sg*.05, FD-.09, z) for x, z in q], .075, 6, 'grey'); F.tube([(x+sg*.04, UND-.1, z) for x, z in q], .05, 5, 'grey')
            z = s.z0+3
            while z < s.z1-3:
                if not quiet(sg, z): x = sg*s.E(sg, z); F.cube(.08, .14, .4, x+sg*.03, FD-.3, z, 'dark'); F.box(.12, .12, .22, x+sg*.1, FD-.2, z+1.6, .02, 'grey')
                z += 3.4
        for z, hw, d in bents:
            a, b = (-hw, hw) if hw else (-(s.E(-1, z)-.15), s.E(1, z)-.15); G.slab(a, b, UND-d, UND, z-.05, z+.05, 'grey'); G.slab(a, b, UND-d-.05, UND-d, z-.2, z+.2, 'grey')
            for i in range(1, 14): x = lerp(a, b, i/14); G.beam((x, UND-d, z), (x, UND-.02, z), .05, .32, 'grey')
        for a, b in stringers:
            for x in (-9, -5.4, -1.8, 1.8, 5.4, 9): G.slab(x-.05, x+.05, UND-.75, UND, a, b, 'grey'); G.slab(x-.16, x+.16, UND-.8, UND-.75, a, b, 'grey')
        return F, G

    def brackets(s, G, sg, z0, z1, step=2.44, skip=lambda z: False, k=.17):
        """Out from her hangar's wall to her deck's edge."""
        z = z0
        while z < z1:
            w, e = s.W(sg, z), s.E(sg, z)
            if not skip(z) and e > w+.35: G.front([(sg*(w-.06), s.UND), (sg*(e-.08), s.UND), (sg*(e-.08), s.UND-.26), (sg*(w-.06), s.UND-min(2.4, .35+(e-w)*k*4))], .06, z, mat='grey')
            z += step

    def roll(s, F, z, z2, drop, wa, wb, n=9):
        """An end of the deck rolled down: from half breadth wa at z to wb at z2, `drop` lower."""
        FD, UND = s.FD, s.UND; fwd = z2 > z; R = []
        for i in range(n+1): t = pi/2*i/n; k = math.sin(t); R.append((lerp(wa, wb, k), FD-drop*(1-math.cos(t)), lerp(z, z2, k)))
        e = R[-1]; q = R+[(e[0], e[1]-.25, e[2]), (wb, UND-.2, lerp(z, z2, .55)), (wa, UND-.14, z)]; V = [v for w, h, k in q for v in ((-w, h, k), (w, h, k))]; m = len(q); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]
        F.add(V, [a[::-1] for a in FF] if fwd else FF, 'grey')
        for c in (0, 1): f = tuple(2*i+c for i in range(m)); F.add(V, [f if (c == 0) != fwd else f[::-1]], 'grey')
        for i in range(1, 14): x = lerp(-wb, wb, i/14); F.beam((x, FD-drop*.5, lerp(z, z2, .9)-.02*(1 if fwd else -1)), (x, e[1]-.2, e[2]-.03*(1 if fwd else -1)), .05, .12, 'grey')
        F.tube([(-wb, e[1]-.12, e[2]), (wb, e[1]-.12, e[2])], .07, 6, 'grey')

    # -------- the galleries -------------------------------------------------------------------------------------------------
    def walk(s, A, sg, z0, z1, wide=1.2, v=None, holes=(), rail=True, knees=True):
        """A gallery along her deck's edge: plates, a rail, struts up to her deck's underside or knees to her side."""
        v = s.GAL if v is None else v; n = max(1, round((z1-z0)/3.6)); zs = [lerp(z0, z1, i/n) for i in range(n+1)]; a = [(sg*(s.E(sg, z)-.35), z) for z in zs]; b = [(sg*(s.E(sg, z)+wide), z) for z in zs]
        for i in range(n): deck_plate(A, [a[i], b[i], b[i+1], a[i+1]], v, .07, 'dark', edge=False)
        A.tube([(x, v-.04, z) for x, z in b], .055, 5, 'grey')
        if rail: rails(A, [(x-sg*.04, z) for x, z in b], v, holes=holes, closed=False, every=1.7)
        z = z0+.7
        while z < z1-.2:
            w, e = s.W(sg, z), s.E(sg, z)+wide
            if knees and 0 < e-w < 7 and s.wz[0] < z < s.wz[1]: A.front([(sg*(w-.04), v-.07), (sg*(e-.05), v-.07), (sg*(e-.05), v-.2), (sg*(w-.04), v-min(2.6, .5+(e-w)*.62))], .05, z, mat='grey')
            else: A.rod((sg*(e-.1), v-.1, z), (sg*(s.E(sg, z)-.8), s.UND-.05, z), .05, 6, 'grey')
            z += 2.6

    def light_row(s, A, sg, zs, wide, v=None, h=1.18, r=1.25, seat_=.0):
        """Light guns side by side in a gallery behind one straight screen: its floor, the screen with its ends turned in, the plates between the guns, their ready lockers. The guns stand `r` in from the screen."""
        v = s.GAL if v is None else v; a, b = min(zs)-1.75, max(zs)+1.75; e = lambda z: s.E(sg, z)
        deck_plate(A, side([(e(a)-.35, a), (e(a)+wide, a), (e(b)+wide, b), (e(b)-.35, b)], sg), v+.012, .1)
        screen(A, side([(e(a)+.55, a), (e(a)+wide, a), (e(b)+wide, b), (e(b)+.55, b)], sg), v-.12, v+h, every=.95)
        for z in zs: oerlikon_seat(A, sg*(e(z)+wide-r), v+.012, z)
        for p_, q in zip(sorted(zs), sorted(zs)[1:]):
            m = (p_+q)/2; A.locker(sg*(e(m)+.28), v, m, .95, .85, .4, -sg*pi/2, 'grey')
            if q-p_ > 2.2: A.side([(m-.03, v), (m+.03, v), (m+.03, v+h), (m-.03, v+h)], .7, sg*(e(m)+wide-.4), mat='grey')
        for z in [lerp(a+.35, b-.35, i/max(1, round((b-a)/2.4))) for i in range(max(1, round((b-a)/2.4))+1)]:
            w = s.W(sg, z); o = e(z)+wide
            if o-w < 7 and s.wz[0] < z < s.wz[1]: A.front([(sg*(w-.04), v-.1), (sg*(o-.05), v-.1), (sg*(o-.05), v-.26), (sg*(w-.04), v-min(2.9, .6+(o-w)*.62))], .06, z, mat='grey')
            else: A.front([(sg*(e(z)-.4), s.UND), (sg*(o-.05), v-.1), (sg*(o-.05), v-.26), (sg*(e(z)-.5), v-.5), (sg*(e(z)-1.6), s.UND-.1)], .06, z, mat='grey')
        A.beam((sg*(e(a)+wide-.06), v-.18, a), (sg*(e(b)+wide-.06), v-.18, b), .08, .16, 'grey')

    def furnish(s, A, sg, z0, z1, wide=1.2, v=None, clear=lambda z: True, seed=0):
        """What hangs and stands along a gallery: flotation nets, hose reels, floats, lockers, ladders up to the deck."""
        v = s.GAL if v is None else v; z = z0+1.6; k = seed
        while z < z1-1.4:
            e = s.E(sg, z)+wide
            if clear(z):
                j = (k*7+seed) % 6
                if j in (0, 3, 5): netbasket(A, sg*(e+.4), v-.05, z, 2.6, .64, .72, 0)
                elif j == 1: hosereel(A, sg*(e-.55), v, z, sg*pi/2, .4, .55)
                elif j == 2: A.push(T(sg*(e+.26), v+.3, z) @ RZ(-sg*pi/2)); us.raft_flat(A, 0, 0, 0, 1.35, 2.4, .17); A.pop()
                else: A.stairs((sg*(e-.85), v, z-1.0), (sg*(e-.85), s.FD-.12, z+.7), .58)
            k += 1; z += 3.05

    # -------- the hangar's walls ----------------------------------------------------------------------------------------------
    def curtain(s, A, sg, z0, z1, y0, y1, up=0.0, x=None):
        """One of her roller curtains in its frame: its slats, its guides, the drum it winds on; `up` how far it is raised, the dark behind."""
        a, b = z0, z1; m = (a+b)/2; w = b-a; x = sg*(s.W(sg, m) if x is None else x); s0 = lerp(y0, y1, up)
        A.slab(x-sg*.02, x+sg*.035, y0, y1, a, b, 'black' if up else 'grey')
        for z in (a, b): A.beam((x+sg*.07, y0-.1, z), (x+sg*.07, y1+.5, z), .22, .2, 'grey')
        A.box(.5, .52, w+.3, x+sg*.2, y1+.27, m, .06, 'grey'); A.slab(x-sg*.02, x+sg*.12, y0-.12, y0, a-.1, b+.1, 'grey'); n = max(3, round((y1-s0)/.23))
        [A.beam((x+sg*.075, lerp(s0, y1, (i+.5)/n), a+.08), (x+sg*.075, lerp(s0, y1, (i+.5)/n), b-.08), .055, (y1-s0)/n*.8, 'grey') for i in range(n)]; A.slab(x+sg*.03, x+sg*.13, s0, s0+.12, a+.06, b-.06, 'grey')

    def hangar_wall(s, A, B, sg, zs, y0, y1, busy=(), rows=(1.55, 4.6), doors=(), every=3.4, floats=(), seed=1):
        """A run of plated wall from place to place (aft to forward), its butts, laps, pipes, scuttles; `busy` (z0, z1) where a curtain is."""
        o = [(s.W(sg, z), z) for z in zs]; q = side(o, sg); A.wall(q, y0, y1, .06); clear = lambda z, m=.5: not any(a-m < z < b+m for a, b in busy); X = 'x+' if sg > 0 else 'x-'; at = lambda z: s.W(sg, z)
        [A.tube([(x+sg*.02, v, z) for x, z in q], .045, 5, 'grey') for v in (y0+.05, lerp(y0, y1, .55), y1-.1)]
        z = zs[0]+.8; i = 0
        while z < zs[-1]-.6:
            if clear(z, .35): B.beam((sg*(at(z)+.03), y0+.08, z), (sg*(at(z)+.03), y1-.05, z), .06 if i % 2 else .1, .1 if i % 2 else .14, 'grey')
            i += 1; z += every/2
        z = zs[0]+1.4; i = seed
        while z < zs[-1]-1:
            if clear(z):
                for k, h in enumerate(rows):
                    if (i+k) % 3: B.port(sg*at(z), y0+h, z, X, .18)
            i += 1; z += 2.05
        for z in doors: B.door(sg*(at(z)+.02), y0+.16, z, X, .76, 1.7)
        for z in floats: B.push(T(sg*(at(z)+.3), lerp(y0, y1, .5), z) @ RZ(-sg*pi/2)); us.raft_flat(B, 0, 0, 0, 1.55, 2.7, .19); B.pop(); [B.beam((sg*(at(z)-.02), lerp(y0, y1, .5)-.82, z+e), (sg*(at(z)+.55), lerp(y0, y1, .5)-.82, z+e), .06, .09, 'grey') for e in (-.7, .7)]
        for k, z in enumerate([lerp(zs[0], zs[-1], (j+.5)/5) for j in range(5)]):
            if clear(z, .3): r = (.09, .06, .12)[k % 3]; B.tube([(sg*(at(z)+r+.04), y0+.1, z), (sg*(at(z)+r+.04), y1-.1, z)], r, 9, 'grey'); [B.cube(r*2+.12, .06, r*2+.12, sg*(at(z)+r+.02), lerp(y0, y1, t), z, 'grey') for t in (.15, .4, .65, .9)]

    # -------- what stands out from her side -----------------------------------------------------------------------------------
    def sponson(s, A, sg, x, z, v, r=2.62, gap=pi, foot=None, hw=2.0, depth=3.0, h=1.5):
        """A quad Bofors out from her side: its tub, the box of plating that carries it back to her, two webs under it, its ladder. `x` off her centreline."""
        wing_quad(A, sg*x, z, v, r, (gap, .85), n=10, h=h, cone=1.25); e = lambda q, y: s.L.half(q, y)-.12 if y < s.L.sheer_at(q) else s.W(sg, q)
        o = [(e(z-hw, v), z-hw), (x-.3, z-hw), (x-.3, z+hw), (e(z+hw, v), z+hw)]; deck_plate(A, side(o, sg), v-.004, .12)
        for q in (-hw+.12, 0, hw-.12): A.front([(sg*e(z+q, v-.1), v-.12), (sg*(x-.2), v-.12), (sg*(x-.2), v-.42), (sg*e(z+q, v-depth), v-depth)], .07, z+q, mat='grey')
        A.add([(sg*e(z+q, y), y, z+q) if k else (sg*(x-.25), v-.42, z+q) for q in (-hw+.1, hw-.1) for k, y in ((0, 0), (1, v-depth))], [(0, 1, 3, 2) if sg < 0 else (2, 3, 1, 0)], 'grey')
        lines_on(A, [(sg*(e(z+hw, v)+.1), z+hw-.05), (sg*(x-r*.6), z+hw-.05)], v, every=1.2); lines_on(A, [(sg*(e(z-hw, v)+.1), z-hw+.05), (sg*(x-r*.6), z-hw+.05)], v, every=1.2)

    def edge_lift(s, p, sg, x0, x1, z0, z1, y=None):
        """What carries a lift at her deck's edge: the two rails up her side with their girders, the platform's cantilevers and the cables' sheaves. The platform is the game's own, since it runs."""
        lo = s.MAIN-4.5
        for z in (z0+1.1, z1-1.1):
            w = max(s.L.half(z, s.MAIN), s.W(sg, z)); x = w+.05; p.slab(sg*x, sg*(x+.5), lo, s.UND-.4, z-.32, z+.32, 'grey'); p.slab(sg*(x+.5), sg*(x+.62), lo-.1, s.UND-.4, z-.5, z+.5, 'grey')
            for i in range(9): v = lerp(lo, s.UND-1.2, i/8); p.side([(z-.32, v), (z-1.6, v), (z-1.6, v-.14), (z-.32, v-.62)], .3, sg*(x+.2), mat='grey'); p.side([(z+.32, v), (z+1.6, v), (z+1.6, v-.14), (z+.32, v-.62)], .3, sg*(x+.2), mat='grey')
            for q in (-.12, .12): p.lathe([(.3, -.05), (.34, -.05), (.3, 0), (.34, .05), (.3, .05)], sg*(x+.35), s.UND-.75, z+q, 'z', 18, 'dark')

    def mast(s, p, sg, x, z, y0, h=13.4, w=1.05, arm=1.4):
        """One of the lattice radio masts at her deck's edge: its hinge and heel out on a bracket, four legs drawing in, the arms at its head. Returns the arms' ends."""
        lattice(p, (sg*x, y0, z), (sg*x, y0+h, z), w, .34, 11, r0=.062, r1=.036); p.box(1.5, .26, 1.5, sg*x, y0-.13, z, .03, 'grey')
        for q in (-.55, .55): p.front([(sg*(x-2.2), y0-.26), (sg*(x+.75), y0-.26), (sg*(x+.75), y0-.44), (sg*(x-2.2), y0-1.8)], .07, z+q, mat='grey'); p.cyl(.13, .3, sg*(x+.62), y0+.12, z+q, 'z', 12, .02, 'dark')
        p.beam((sg*(x-arm), y0+h, z), (sg*(x+arm), y0+h, z), .1, .12, 'grey'); [p.rod((sg*(x+k*arm*.9), y0+h, z), (sg*(x+k*.1), y0+h-1.0, z), .03, 5, 'grey') for k in (-1, 1)]; p.lathe([(.05, 0), (.03, 1.2), (0, 1.22)], sg*x, y0+h, z, 'y', 6, 'grey')
        return [(sg*(x+k*arm*.92), y0+h, z) for k in (-1, 0, 1)]

    def aerials(s, p, a, b, sag=.9):
        for u, v in zip(a, b): m0 = egg(p, u, v); m1 = egg(p, v, u); wire(p, m0, m1, sag)

    # -------- under her flight deck at either end ---------------------------------------------------------------------------
    def pillars(s, F, zs, y, inset=.55, r=.2, web=1.3, d=.95):
        """The posts at her rail that hold the ends of her flight deck up."""
        for z in zs:
            for sg in (1, -1): x = sg*(s.L.edge(z)-inset); v = y(z) if callable(y) else y; F.tube([(x, v, z), (x, s.UND-d, z)], r, 16, 'grey'); F.lathe([(r+.17, 0), (r+.17, .05), (r+.02, .3)], x, v, z, 'y', 16, 'grey'); F.front([(x, s.UND-d), (x-sg*web, s.UND-d), (x, s.UND-d-web)], .08, z, mat='grey')

    def ground_tackle(s, F, y, hawse, windlass, stop=2.4):
        """Her chains over the forecastle: hawse pipes, stoppers, the wildcats on their shafts. hawse, windlass (x, z)."""
        for sg in (1, -1):
            h, w = (sg*hawse[0], hawse[1]), (sg*windlass[0], windlass[1]); n = 18; yy = lambda z: y(z) if callable(y) else y; F.cable([(lerp(h[0], w[0], i/n), yy(lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(w[0]+sg*.05, yy(w[1])+.5, w[1]-.8)], .085); F.lathe([(.55, 0), (.55, .06), (.38, .1), (.34, -.1), (0, -.1)], h[0], yy(h[1])+.02, h[1], 'y', 20, 'grey')
            z = w[1]-1.5; F.lathe([(.95, -.02), (.95, .07), (.76, .12), (.62, .22), (.46, .34), (.42, .7), (.48, .96), (.68, 1.1), (.68, 1.22), (.55, 1.32), (0, 1.34)], w[0], yy(z), z, 'y', 26, 'grey')
            for t in (.3, .62): zz = lerp(h[1], w[1], t); xx = lerp(h[0], w[0], t); F.box(.46, .32, .95, xx, yy(zz)+.18, zz, .04, 'grey'); F.beam((xx, yy(zz)+.3, zz), (xx, yy(zz)+.62, zz-.38), .08, .08, 'dark')

    def bent_crane(s, B, sg, x, z, y, l=10.6, h=6.2, way=-1):
        """The boat crane whose plated post curves over into its jib, laid along her under the gallery."""
        xc = sg*x; B.lathe([(.95, 0), (.95, .12), (.78, .2), (.72, 1.0), (.8, 1.1), (.8, 1.25), (0, 1.27)], xc, y, z, 'y', 30, 'grey'); k = h/6.2
        c = [(z+way*a*l/10.6, y+b*k, w) for a, b, w in ((0, 1.2/k, .95), (.05, 2.6, 1.0), (.45, 4.0, 1.0), (1.4, 5.1, .92), (3.0, 5.65, .78), (6.0, 5.95, .6), (9.4, 6.15, .42), (10.6, 6.2, .34))]; R = []
        for i, (q, v, w) in enumerate(c):
            p0, p1 = c[max(0, i-1)], c[min(len(c)-1, i+1)]; tz, ty = p1[0]-p0[0], p1[1]-p0[1]; n = math.hypot(tz, ty); nz, ny = ty/n, -tz/n; R.append([(xc+a*w*.32, v+ny*b*w/2, q+nz*b*w/2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        B.loft(R, 'grey'); [B.tube([R[i][j] for i in range(len(R))], .045, 5, 'grey') for j in range(4)]; q, v = c[-1][0], c[-1][1]
        B.cyl(.3, .16, xc, v-.1, q-.1*way*-1, 'x', 18, .02, 'dark'); B.rod((xc, v-.3, q), (xc, v-1.5, q), .016, 4, 'rail'); B.box(.2, .4, .16, xc, v-1.7, q, .03, 'dark'); B.box(.9, .8, 1.1, xc-sg*1.2, y+.42, z-way*.9, .05, 'grey'); B.cyl(.3, .8, xc-sg*1.2, y+1.0, z-way*.9, 'x', 18, .02, 'dark')


def director_pit(p, x, y, z, y0, r=.95, R=1.18, yaw=0.0, h=1.05):
    """A light gun director's round tub at the head of a drum that stands on y0."""
    p.lathe([(r, y0), (r, y-.75), (R-.03, y-.12), (R-.03, y), (0, y)], x, 0, z, 'y', 30, 'grey'); shield(p, ring_of(x, z, R, n=30), y-.12, y+h, closed=True, every=1.2); mk51(p, x, y, z, yaw)
    if y-y0 > 2.4: p.push(T(x, 0, z) @ RY(yaw+pi/2)); p.rungs(0, y0+.3, y+h, r+.0, 'z+', .42, .33, .11); p.pop(); p.push(T(x, y0+.12, z) @ RY(yaw-pi/2)); p.door(0, 0, r-.03, 'z+', .62, 1.5); p.pop()


def glass_rail(p, pts, y, h=.52, step=.9):
    """A wind screen of glass panes in frames along the top of a bridge's plating."""
    ln = Line(pts); n = max(1, round(ln.L/step)); p.tube([(x, y+h, z) for x, z in pts], .028, 5, 'grey')
    for i in range(n+1):
        x, z = ln.at(ln.L*i/n); p.beam((x, y-.02, z), (x, y+h, z), .045, .045, 'grey')
        if i < n: c, d = ln.at(ln.L*(i+1)/n); p.push(T((x+c)/2, y+h*.52, (z+d)/2) @ RY(ln.yaw(ln.L*(i+.5)/n))); p.cube(math.dist((x, z), (c, d))-.09, h-.08, .02, 0, 0, 0, 'glass'); p.pop()


def cxam(p, x, y_, z, s=4.7):
    """The CXAM's flying bedspring: a square lattice frame turned upright, its rows of dipoles before it, on a trussed back."""
    p.lathe([(.62, 0), (.62, .1), (.44, .24), (.42, .8), (.54, .9), (.54, 1.02), (0, 1.02)], x, y_, z, 'y', 28, 'grey'); b, w = y_+1.0, s/2; n = 8
    [p.tube([(x-w, b, z+e), (x+w, b, z+e), (x+w, b+s, z+e), (x-w, b+s, z+e)], .045, 6, 'grey', closed=True) for e in (0, -.34)]; [p.rod((x+a*w, b+c*s, z), (x+a*w, b+c*s, z-.34), .03, 5, 'grey') for a in (-1, 0, 1) for c in (0, .5, 1)]
    for i in range(1, n): t = i/n; p.rod((x-w+s*t, b, z), (x-w+s*t, b+s, z), .022, 5, 'grey'); p.rod((x-w, b+s*t, z), (x+w, b+s*t, z), .022, 5, 'grey')
    for i in range(0, 4):
        for j in range(5): u, v = x-w+s*(i+.5)/4, b+s*(j+.5)/5; p.rod((u, v, z), (u, v, z+.4), .02, 5, 'grey'); p.rod((u-.42, v, z+.4), (u+.42, v, z+.4), .026, 5, 'dark')
    for q in (-1, 1): p.rod((x+q*.3, y_+.7, z-.3), (x+q*w*.8, b+s*.78, z-.34), .05, 6, 'grey'); p.rod((x+q*.3, y_+.7, z-.3), (x+q*w*.4, b+s, z-.34), .04, 6, 'grey'); p.rod((x+q*w, b, z-.34), (x-q*w, b+s, z-.34), .02, 5, 'grey')
