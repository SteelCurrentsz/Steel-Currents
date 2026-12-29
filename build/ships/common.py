"""Steel Currents: Naval Battles. What every ship here is put together with: deckhouses,
decks standing out over them, shields and tubs, ports along a wall, a lookout's chair,
flag bags, whips, strut arms, and her mountings stood on their seats."""
from usn import *


def mirror(a): return a+[(-x, z) for x, z in reversed(a) if abs(x) > 1e-6]


def house(p, out, y0, y1, mat='grey', top='deck', lip=.05, over=0.0):
    """A deckhouse: its walls, its roof plate standing out by `lip`, a rubbing strake at its foot."""
    p.prism(out, y0, y1, mat, bottom=False, top=False)
    p.prism(out, y1, lambda x, z: (y1(x, z) if callable(y1) else y1)+.001, top, bottom=False)
    ring = [(x, (y1(x, z) if callable(y1) else y1), z) for x, z in out]; p.tube(ring, .035, 5, 'grey', closed=True)


def deck_plate(p, out, y, th=.08, mat='deck', edge=True, bottom='grey'):
    """A deck standing out over what carries it: its plate, its edge angle."""
    f = (lambda x, z: y(x, z)-th) if callable(y) else y-th
    p.prism(out, f, y, bottom, top=False); p.prism(out, y, (lambda x, z: y(x, z)+.001) if callable(y) else y+.001, mat, bottom=False)
    if edge: p.tube([(x, (y(x, z) if callable(y) else y)-.01, z) for x, z in out], .035, 5, 'grey', closed=True)


def lines_on(p, pts, y, **k): stanchions(p, [(x, y(x, z) if callable(y) else y, z) for x, z in pts], **k)


def foil(p, a, b, chord, th):
    """A strut arm, streamlined, from a to b, its chord along her."""
    prof = [(t, 1.4845*math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.5075*t**4) for t in (0, .04, .14, .3, .55, .8, 1)]
    u = (b-a).normalized(); s = u.cross(Vector((0, 0, 1))).normalized(); rs = []
    for c in (a, b): h = [(th*k, chord*(.4-t)) for t, k in prof]; rs.append([tuple(c+s*w+Vector((0, 0, q))) for w, q in h]+[tuple(c-s*w+Vector((0, 0, q))) for w, q in reversed(h[1:-1])])
    p.loft(rs, 'hull')


def lookout(p, x, y, z, yaw):
    """A sky lookout's chair: reclining seat, its arms and the glasses on their bracket."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .05), (.1, .1), (.09, .42), (0, .42)], ax='y', seg=16, mat='grey'); p.box(.52, .07, .5, 0, .46, 0, .02, 'grey'); p.box(.5, .9, .07, 0, .86, -.38, .02, 'grey', RX(-.45)); p.box(.42, .78, .05, 0, .87, -.33, .02, 'canvas', RX(-.45)); p.box(.42, .05, .42, 0, .52, .02, .02, 'canvas')
        for q in (-1, 1): p.tube([(q*.28, .46, .18), (q*.28, .8, .16), (q*.28, .86, -.3)], .02, 6, 'grey')
        p.tube([(.28, .82, .1), (.28, 1.12, .3), (0, 1.2, .3)], .022, 6, 'grey'); [p.cyl(.05, .3, q*.06, 1.2, .34, 'z', 12, .008, 'dark') for q in (-1, 1)]


def flagbag(p, x, y, z, w):
    """A signal flag bag: a sloping rack of pigeonholes, the rolled hoists standing in it, their toggles over the lip."""
    p.side([(z+.32, y+.02), (z+.32, y+.95), (z-.05, y+.95), (z-.32, y+.35), (z-.32, y+.02)], w, x, mat='grey', c=.02); n = max(8, round(w/.11)); hue = ('white', 'blue', 'red', 'yellow', 'white', 'red', 'blue', 'canvas', 'yellow', 'blue', 'white', 'red')
    for i in range(n):
        X = x-w/2+w*(i+.5)/n; h = hue[(i*5+int(abs(z)*3)) % 12]; g = hue[(i*7+3) % 12]; p.cube(w/n*.72, .035, .3, X, y+.96, z+.14, h); p.cube(w/n*.62, .5, .035, X, y+.66, z-.2, g, RX(.42)); p.cube(.012, .02, .34, X-w/n/2, y+.965, z+.14, 'grey'); p.cube(w/n*.3, .03, .03, X, y+.99, z-.03, 'wood')
    p.beam((x-w/2-.03, y+.97, z-.06), (x+w/2+.03, y+.97, z-.06), .03, .04, 'grey')


def whip9(p, x, y, z, h):
    p.box(.14, .3, .14, x, y, z, .02, 'dark'); p.lathe([(.035, .1), (.03, h*.35), (.018, h*.7), (.008, h), (0, h)], x, y, z, 'y', 7, 'grey')


def stand(parts, seats, kinds, crease=35, crease_by={}):
    """Each mounting as two nodes on its seat, turned to its rest; drawn once a kind and copied."""
    made = {}
    for kind, name, x, y, z, rest in seats:
        if kind not in made: b, g = P(kind), P(kind+'_g'); tr = kinds[kind][0](b, g); turn_out(b); turn_out(g); made[kind] = (b, g, tr)
        b, g, _ = made[kind]
        for src, nm in ((b, name), (g, name+'_Guns')):
            if not src.V: continue
            q = P(nm); M = T(x, y, z) @ RY(rest); q.V = [tuple(M @ Vector(v)) for v in src.V]; q.F, q.M, q.mats, q.solid = src.F, src.M, src.mats, True; q.crease = crease_by.get(kind, crease); parts.append(q)
    return {k: v[2] for k, v in made.items()}


def ring_of(x, z, r, a0=0.0, a1=2*pi, n=24):
    """Points round a tub from its after side, outboard on her port side first."""
    full = abs(a1-a0-2*pi) < 1e-6; return [(x+r*math.sin(a), z-r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n if full else n+1)]]


def outset(pts, d, closed=False):
    """A line stood off by `d` metres, outward as the outlines here are wound."""
    n = len(pts); out = []
    for i, (x, z) in enumerate(pts):
        e = [(pts[j], pts[(j+1) % n]) for j in (i-1, i) if closed or 0 <= j < n-1]; N = []
        for (ax, az), (bx, bz) in e:
            l = math.hypot(bx-ax, bz-az)
            if l > 1e-9: N.append(((bz-az)/l, -(bx-ax)/l))
        a, b = sum(q[0] for q in N), sum(q[1] for q in N); l = math.hypot(a, b) or 1; a, b = a/l, b/l; k = d/max(.4, a*N[0][0]+b*N[0][1]); out.append((x+a*k, z+b*k))
    return out


def shield(p, pts, y0, y1, closed=False, every=1.3, th=.035, ribs=True, foot=True):
    """A splinter shield along points (her port side aft to forward, as every outline here): plate, coping, its stiffeners inside."""
    pts = outset(pts, .012, closed); p.wall(pts, y0-.008, y1, th, closed=closed); q = list(pts)
    p.tube([(x, y1, z) for x, z in q], .042, 5, 'grey', closed=closed)
    if foot: p.tube([(x, y0+.03, z) for x, z in q], .03, 4, 'grey', closed=closed)
    if not ribs: return
    e = q+[q[0]] if closed else q; carry = every*.5
    for (ax, az), (bx, bz) in zip(e, e[1:]):
        L_ = math.hypot(bx-ax, bz-az)
        if L_ < 1e-6: continue
        nx, nz = (bz-az)/L_, -(bx-ax)/L_; t = carry
        while t < L_: x, z = lerp(ax, bx, t/L_), lerp(az, bz, t/L_); p.beam((x-nx*.06, y0+.02, z-nz*.06), (x-nx*.06, y1-.03, z-nz*.06), .035, .09, 'grey'); t += every
        carry = t-L_


def tub(p, x, y, z, r, h=1.05, a0=0.0, a1=2*pi, n=24, floor=.1, cone=0.0, mat='deck'):
    """A gun's tub: its floor, its shield, the cone of plating under it."""
    if floor: c = ring_of(x, z, r, n=n); p.prism(c, y-floor, y, 'grey', top=False); p.prism(c, y-.001, y+.001, mat, bottom=False)
    if cone: p.lathe([(r*.985, y-floor), (.34, y-floor-cone), (0, y-floor-cone)], x, 0, z, 'y', n, 'grey')
    shield(p, ring_of(x, z, r, a0, a1, n), y-floor, y+h, closed=abs(a1-a0-2*pi) < 1e-6, every=1.5)


def wallspot(a, b, t):
    """A place on a wall from a to b (port side, aft to forward), `t` of the way: x, z, the bearing it faces."""
    dx, dz = b[0]-a[0], b[1]-a[1]; return lerp(a[0], b[0], t), lerp(a[1], b[1], t), math.atan2(dz, -dx)


def ports(p, a, b, y, ts, r=.16, sides=(1, -1)):
    for t in ts:
        x, z, w = wallspot(a, b, t)
        for sg in sides: p.port(sg*(x+.004*math.sin(w)), y, z+.004*math.cos(w), sg*w, r)


def doors(p, a, b, y, ts, w=.68, h=1.55, sides=(1, -1)):
    for t in ts:
        x, z, q = wallspot(a, b, t)
        for sg in sides: p.push(T(sg*x, y, z) @ RY(sg*q)); p.door(0, 0, 0, 'z+', w, h); p.pop()


def bracket(p, a, b, y, drop, th=.05):
    """A triangular knee under a platform: from the wall at a (x, z) out to b, `drop` deep at the wall."""
    d = Vector((b[0]-a[0], 0, b[1]-a[1])); l = d.length; w = math.atan2(d.x, d.z)
    with p.at(T(a[0], y, a[1]) @ RY(w)): p.side([(0, 0), (l, 0), (l, -.1), (0, -drop)], th, 0, mat='grey')


def pillar(p, x, y0, y1, z, r=.07): p.tube([(x, y0, z), (x, y1, z)], r, 8, 'grey'); p.lathe([(r*2, 0), (r*2, .03), (r, .08)], x, y0, z, 'y', 8, 'grey')


def raft_rack(p, x, y, z, yaw, lean=1.2, w=1.45, l=2.9, nest=2):
    """Carley floats leant on their skids at a wall that faces `yaw`."""
    with p.at(T(x, y, z) @ RY(yaw)):
        carley(p, 0, .72, .34, RY(pi/2) @ RZ(lean), w, l, .19, nest=nest)
        for q in (-.8, .8): p.beam((q, .0, .02), (q, .05, .8), .07, .07, 'grey'); p.beam((q, .05, .76), (q, .42, .9), .05, .05, 'grey')


def runs(pts, holes, closed=True):
    """An outline cut where it passes inside circles [(x, z, r)...]: the lengths left of it, their order kept."""
    e = list(zip(pts, pts[1:]+pts[:1])) if closed else list(zip(pts, pts[1:])); out, cur = [], []
    for (ax, az), (bx, bz) in e:
        dx, dz = bx-ax, bz-az; A = dx*dx+dz*dz
        if A < 1e-12: continue
        ts = [0.0, 1.0]
        for x, z, r in holes:
            B = 2*(dx*(ax-x)+dz*(az-z)); C = (ax-x)**2+(az-z)**2-r*r; q = B*B-4*A*C
            if q > 0: ts += [t for t in ((-B-math.sqrt(q))/2/A, (-B+math.sqrt(q))/2/A) if 0 < t < 1]
        ts.sort()
        for t0, t1 in zip(ts, ts[1:]):
            m = (t0+t1)/2; mx, mz = ax+dx*m, az+dz*m
            if t1-t0 < 1e-9: continue
            if any((mx-x)**2+(mz-z)**2 < r*r for x, z, r in holes):
                if len(cur) > 1: out.append(cur)
                cur = []; continue
            a, b = (ax+dx*t0, az+dz*t0), (ax+dx*t1, az+dz*t1)
            if not cur: cur = [a]
            cur.append(b)
    if len(cur) > 1: out.append(cur)
    if closed and len(out) > 1 and math.dist(out[0][0], out[-1][-1]) < 1e-6: out[0] = out.pop()[:-1]+out[0]
    return out


def shields(p, pts, y0, y1, holes=(), closed=True, **k):
    r = runs(pts, holes, closed)
    if len(r) == 1 and closed and math.dist(r[0][0], r[0][-1]) < 1e-6: return shield(p, r[0][:-1], y0, y1, closed=True, **k)
    for q in r: shield(p, q, y0, y1, **k)


def rails(p, pts, y, holes=(), closed=True, **k):
    for q in runs(pts, holes, closed): lines_on(p, q, y, **k)


def oval_skirt(p, z, hl, hw, HL, HW, y0, y1, y2, rake=0.0, sq=.35, n=40):
    """The casing round a funnel's foot: up from the deck, over a rounded shoulder, in to the funnel."""
    A, B = oval(HW, HL, n, sq), oval(hw, hl, n, sq)
    def ring(t, y, o=0): return [(lerp(a[0], b[0], t)*(1+o), y(lerp(a[0], b[0], t), z+lerp(a[1], b[1], t)) if callable(y) else y, z+lerp(a[1], b[1], t)*(1+o)-rake*((y if not callable(y) else y1)-y1)) for a, b in zip(A, B)]
    p.loft([ring(0, y0), ring(0, y1-.12), ring(0, y1-.06, .03), ring(0, y1, .03), ring(.06, y1+.06), ring(1, y2)], 'grey', caps=False)
    p.tube(ring(0, y1-.03, .035), .045, 6, 'grey', closed=True); p.tube(ring(1, y2, .01), .04, 6, 'grey', closed=True)


def side_port(p, L, sg, z, y, r=.17):
    """A scuttle in her side, laid to her plating's flare."""
    h = .6; x = L.half(z, y); a = math.atan2(L.half(z-h, y)-L.half(z+h, y), 2*h); b = math.atan2(L.half(z, y+.3)-L.half(z, y-.3), .6)
    with p.at(T(sg*x, y, z) @ RY(sg*(pi/2-a)) @ RX(b)): p.port(0, 0, .014, 0, r)


class Scuttles:
    """Her scuttles, seated on her side as it is drawn (H, her hull): each square to the plate there and clear of every
    bend in it under the rim. On her smooth lines alone a flat plate bows out past the glass and swallows part of it.
    Called as `scuttle` while her side is drawn, and put in by `done` when all else is on it: one that would come behind a
    ladder, a pipe or an anchor moves along or a little up to clear it, or is left out."""
    def __init__(s, H): s.hull = s.tree(H); s.want = []
    def __call__(s, F, sg, z, v, r=.16): s.want.append((F, sg, z, v, r))
    @staticmethod
    def tree(p):
        from mathutils.bvhtree import BVHTree
        return BVHTree.FromPolygons([Vector(v) for v in p.V], p.F)
    def at(s, t, sg, z, v): h = t.ray_cast(Vector((sg*40, v, z)), Vector((-sg, 0, 0))); return h[0] if h[0] and h[0][0]*sg > .3 else None
    def done(s):
        U = Vector((0, 1, 0)); on = {}
        for F, sg, z0, v, r in s.want:
            t = on.setdefault(id(F), None) or on.__setitem__(id(F), s.tree(F)) or on[id(F)]; ring = lambda z, v, k, n: [(z+r*k*math.cos(2*pi*i/n), v+r*k*math.sin(2*pi*i/n)) for i in range(n)]
            z, v = next(((z0+d, v+e) for e in (0, .35, -.35) for d in (0, .55, -.55, .85, -.85) if not any(s.at(t, sg, *p) for k in (.4, 1, 1.7) for p in ring(z0+d, v+e, k, 16))), (None, v))
            if z is None: continue
            q = [s.at(s.hull, sg, *p) for p in ring(z, v, 1.25, 12)]; c = s.at(s.hull, sg, z, v)
            if c is None or None in q: continue
            n = (q[0]-q[6]).cross(q[3]-q[9]).normalized(); n = n if n[0]*sg > 0 else -n; c = c+n*max((p-c).dot(n) for p in q+[c]); x = U.cross(n).normalized(); y = n.cross(x)
            with F.at(Matrix(((x[0], y[0], n[0], c[0]), (x[1], y[1], n[1], c[1]), (x[2], y[2], n[2], c[2]), (0, 0, 0, 1)))): F.port(0, 0, 0, 'z+', r)
