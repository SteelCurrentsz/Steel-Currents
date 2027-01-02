"""Steel Currents: Naval Battles. (Remodeled) What the ships drawn off the owner's sheets of 2 Jan 2027 share: walls with their windows cut through, so a bridge
is a room one can see into and stand in, and small things those pictures show on all of them."""
from common import *
from bismarck import shield
S_ = (1, -1)


def frame_of(a, b, out):
    "a wall's length and the frame at its middle foot, x along it, z away from `out`'s side"
    d = (b[0]-a[0], b[1]-a[1]); l = math.hypot(*d); n = (d[1]/l, -d[0]/l); m = ((a[0]+b[0])/2, (a[1]+b[1])/2)
    if (n[0]*(out[0]-m[0])+n[1]*(out[1]-m[1])) > 0: n = (-n[0], -n[1])
    return l, T(m[0], 0, m[1]) @ RY(math.atan2(*n))


def glazed(p, line, y0, sill, head, y1, pitch=1.0, inside=None, th=.09, mull=.1, mat='grey', closed=False, blank=(), hood=.0, cross=False):
    """A plain wall along `line` from y0 to y1 with a row of windows cut clean through between `sill` and `head`, a mullion between each two. `inside` is a point in the
    room; `blank` the lengths left whole; `hood` how far a thin visor stands out over the windows."""
    line = list(line); c = inside or (sum(x for x, _ in line)/len(line), sum(z for _, z in line)/len(line)); N = len(line) if closed else len(line)-1
    for i in range(N):
        a, b = line[i], line[(i+1) % len(line)]; l, M = frame_of(a, b, c)
        with p.at(M):
            e = l+th*.5
            if i in blank or l < .5: p.cube(e, y1-y0, th, 0, (y0+y1)/2, -th/2, mat); continue
            p.cube(e, sill-y0, th, 0, (y0+sill)/2, -th/2, mat); p.cube(e, y1-head, th, 0, (y1+head)/2, -th/2, mat); n = max(1, round(l/pitch))
            for k in range(n+1): x = lerp(-l/2, l/2, k/n); w = mull*(1.3 if k in (0, n) else 1); p.cube(w, head-sill, th*1.3, max(-e/2+w/2, min(e/2-w/2, x)), (sill+head)/2, -th/2, mat)
            p.cube(e, .05, .07, 0, sill-.02, .03, mat)
            if cross: p.cube(e, .04, th*.8, 0, lerp(sill, head, .62), -th/2, mat)
            if hood: p.cube(e, .045, hood, 0, head+.06, hood/2, mat)


# ---- solids that find out for themselves which way is out -----------------------------------------------------------------------------------------------------
def body(p, rings, mat='grey', caps=True, top=None):
    "a closed body through `rings` (each the same count of points, in order round it); wound outward whatever the order; `top` another stuff for its upper lid"
    n = len(rings[0]); V = [tuple(v) for r in rings for v in r]; m = len(rings); F = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m-1) for j in range(n)]; A, B = tuple(range(n))[::-1], tuple(range((m-1)*n, m*n))
    c = [sum(v[i] for v in V)/len(V) for i in range(3)]; vol = 0
    for f in F+[A, B]:
        a = [V[f[0]][i]-c[i] for i in range(3)]
        for u, w in zip(f[1:], f[2:]): b, d = [V[u][i]-c[i] for i in range(3)], [V[w][i]-c[i] for i in range(3)]; vol += a[0]*(b[1]*d[2]-b[2]*d[1])-a[1]*(b[0]*d[2]-b[2]*d[0])+a[2]*(b[0]*d[1]-b[1]*d[0])
    k = (lambda f: f) if vol > 0 else (lambda f: f[::-1]); p.add(V, [k(f) for f in F]+([k(A)]+([] if top else [k(B)]) if caps else []), mat)
    if top: p.add(rings[-1], [k(tuple(range(n)))], top)
def flat(o, y): return [(x, y(x, z) if callable(y) else y, z) for x, z in o]
def post_(p, o, y0, y1, mat='grey', bead=.03, top=None): body(p, [flat(o, y0), flat(o, y1)], mat, top=top); p.tube(flat(o, y1), bead, 5, mat, closed=True) if bead else None
def plate3(p, V, th=.06, mat='grey'):
    "one flat plate through V, `th` thick"
    a, b, c = (Vector(v) for v in V[:3]); n = (b-a).cross(c-a).normalized()*th/2; body(p, [[tuple(Vector(v)-n) for v in V], [tuple(Vector(v)+n) for v in V]], mat)
def knee(p, root, tip, drop, th=.06, hole=True, mat='grey'):
    "a three-cornered bracket under a stage: from the wall at `root` out to `tip`, `drop` deep at the wall"
    a, b = Vector(root), Vector(tip); plate3(p, [a, b, b-Vector((0, .1, 0)), a-Vector((0, drop, 0))], th, mat)
    d = (b-a); l = d.length
    if hole and l > 1: n = d.cross(Vector((0, 1, 0))).normalized(); c = a+d*.27-Vector((0, drop*.3, 0)); r = min(l, drop)*.13; q = [c+d.normalized()*r*math.cos(t)+Vector((0, r*math.sin(t), 0)) for t in [2*pi*i/16 for i in range(16)]]; [p.tube([v+n*e for v in q], .018, 4, 'grey', closed=True) for e in (-.035, .035)]; [p.add([tuple(v+n*e) for v in q], [tuple(range(16)) if e > 0 else tuple(range(16))[::-1]], 'dark') for e in (-.034, .034)]
def ring2(R, n=40, a0=0.0, a1=2*pi, x=0.0, z=0.0): return [(x+R*math.sin(lerp(a0, a1, i/n)), z+R*math.cos(lerp(a0, a1, i/n))) for i in range(n if abs(a1-a0-2*pi) < 1e-6 else n+1)]


# ---- what the two Admiralty designs of 1921 carry alike in the owner's pictures ---------------------------------------------------------------------------------
def director(p, x, y, z, yaw=0.0, k=1.0, arm=True, aerial=False, low=1.9, collar=False, slots=1):
    """An armoured director: a round drum, on it a round house whose face leans back from a broad box (her rangefinder, its ends boxed) up to a flat crown, and behind the crown a raised
    hood with a row of small lights in it. `low` how high the drum is under the house; all of it at scale k."""
    with p.at(T(x, y, z) @ RY(yaw)):
        R = 1.84*k; p.lathe([(R, 0), (R, low), (R*.985, low+.03)], ax='y', seg=56, mat='grey'); p.lathe([(R+.05, 0), (R+.05, .14), (R, .17)], ax='y', seg=56, mat='grey'); h = low
        if collar: p.lathe([(R, h*.42), (R+.5, h*.42), (R+.55, h*.45), (R+.5, h*.48), (R, h*.48)], ax='y', seg=56, mat='deck'); [(p.push(RY(a)), p.cube(.3, .15, .03, 0, h*.56, R+.005, 'black'), p.pop()) for a in (-1.1, -.37, .37, 1.1, 2.0, -2.0)]; [(p.push(RY(a)), plate3(p, [(0, h*.48, R), (0, h*.48, R+.48), (0, h*.72, R)], .05), p.pop()) for a in [2*pi*(i+.5)/12 for i in range(12)]]
        n = 48; C = lambda r, f: [(r*math.sin(t), f(r*math.cos(t)) if callable(f) else f, r*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]
        t0, t1, zf, zb = h+1.0*k, h+2.0*k, 1.62*k, .55*k; top = lambda w: lerp(t1, t0, max(0, min(1, (w-zb)/(zf-zb))))
        body(p, [C(R*1.02, h-.02), C(R*1.06, h+.08), C(R*1.06, lambda w: top(w)-.07), C(R*1.0, top)]); p.tube(C(R*1.064, lambda w: top(w)-.08), .022*k+.008, 5, 'grey', closed=True); [p.tube(C(R*1.062, v), .016, 4, 'grey', closed=True) for v in (h+.42*k,)]
        # the raised hood at the back of the crown, its lights, a hatch beside them
        q = [(r*math.sin(t), r*math.cos(t)) for r, a, b in ((R*1.0, 2.0, 2*pi-2.0), (R*.62, 2*pi-2.35, 2.35)) for t in [lerp(a, b, i/14) for i in range(15)]]; q = [(r*math.sin(t), r*math.cos(t)) for r, t in [(R*.99, lerp(1.95, 2*pi-1.95, i/22)) for i in range(23)]]
        body(p, [flat(q, t1-.02), flat(q, t1+.42*k), flat([(a*.94, lerp(b, -R*.6, .07)) for a, b in q], t1+.5*k)]); zq = R*.99*math.cos(1.95); [p.cube(.2*k, .13*k, .03, e, t1+.25*k, zq+.012, 'black') for e in [lerp(-R*.72, R*.72, i/5) for i in range(6)]]; p.lathe([(.44*k, 0), (.44*k, .16*k), (.4*k, .2*k), (0, .2*k)], R*.28, t1+.48*k, -R*.62, 'y', 26, 'grey')
        # the leaning face: a dark slot or two and a round hatch
        d = Vector((0, t0-t1, zf-zb)); L_ = d.length; M = T(0, (t0+t1)/2, (zf+zb)/2) @ RX(-math.atan2(zf-zb, t1-t0))
        with p.at(M):
            for e in ([-.28*k] if slots == 1 else [-.36*k, -.02*k]): p.cube(.13*k, L_*.74, .03, e, 0, .012, 'black'); [p.cube(.05*k, L_*.8, .07, e+s*.1*k, 0, .03, 'grey') for s in S_]
            p.lathe([(.24*k, 0), (.24*k, .05), (.2*k, .07), (0, .07)], .55*k, -.08, 0, 'z', 24, 'grey')
        if arm:
            w = 2.15*k; yb = t0-.28*k; c = .3*k; zz = R*.86; sec = [(-.34, -.3), (.34, -.3), (.34, .12), (.2, .3), (-.34, .3)]; body(p, [[(u, yb+b*k, zz+a*k) for a, b in sec] for u in (-w, -w*.33, w*.33, w)]); [p.tube([(u, yb+b*k, zz+a*k) for a, b in sec], .018, 4, 'grey', closed=True) for u in (-w*.99, -w*.5, w*.5, w*.99)]
            for s in S_: p.box(.5*k, .72*k, .74*k, s*(w+.28*k), yb, zz+.02, .05*k, 'grey'); p.cube(.3*k, .3*k, .03, s*(w+.28*k), yb, zz+.4*k, 'black'); p.box(.56*k, .05, .2, s*(w+.28*k), yb+.24*k, zz+.45*k, .01, 'grey')
        else:
            for s in S_: p.cyl(.17*k, .8*k, s*R*1.32, t0-.3*k, R*.2, 'x', 18, .015, 'grey'); p.cyl(.2*k, .14*k, s*R*1.56, t0-.3*k, R*.2, 'x', 18, .012, 'grey')
        p.push(RY(pi*.62)); p.rungs(0, .3, t1-.1, R*1.07, 'z+', .38, .32, .09); p.pop()
        if aerial: trough(p, 0, t1+1.15*k, .55*k, 2.5*k, [(-.75*k, t1+.02, .5*k), (.75*k, t1+.02, .5*k)])


def trough(p, x, y, z, w, feet=(), rods=14):
    "a gunnery set's aerial: two long troughs side by side, each a half pipe with its dipoles, on trestles down to `feet`"
    for dz, dy in ((-.3, .1), (.3, -.1)):
        A = [(x-w/2, x+w/2)]; q = [(.24*math.cos(t), .24*math.sin(t)) for t in [lerp(.6, pi+.6, i/9) for i in range(10)]]; q2 = [(a*.86, b*.86) for a, b in q[::-1]]; body(p, [[(e, y+dy-b, z+dz+a) for a, b in q+q2] for e in (x-w/2, x+w/2)]); [p.ring(.25, .018, x+e, y+dy, z+dz, 'x', 18, 4, 'grey') for e in (-w*.48, -w*.16, w*.16, w*.48)]; p.rod((x-w/2, y+dy, z+dz), (x+w/2, y+dy, z+dz), .022, 5, 'dark')
        for i in range(rods): e = lerp(-w*.46, w*.46, i/(rods-1)); p.rod((x+e, y+dy-.1, z+dz+.0), (x+e, y+dy+.06, z+dz+.42), .012, 4, 'grey')
    for a, b, c in feet: [p.rod((a, b, c), (x+(a-x)*1.0, y-.16, z+e), .035, 6, 'grey') for e in (-.28, .28)]


def hacs_cab(p, x, y, z, yaw=0.0, k=1.0, frame=0.0, side_arm=1.55, lids='white'):
    """The high-angle director's cab: a many-sided house of upright plates, its foot drawn in, a low step before it, a hipped roof drawn up to a ridge, her rangefinder's ends out through its
    sides and a locker on its back. `frame` how high the set's trestle stands over the roof."""
    with p.at(T(x, y, z) @ RY(yaw)):
        o = [(.95, 1.45), (1.18, 1.0), (1.18, -1.0), (.8, -1.5)]; o = [(a*k, b*k) for a, b in o]; o = o+[(-a, b) for a, b in o[::-1]]; h = 1.72*k; body(p, [flat([(a*.94, b*.94) for a, b in o], .0), flat(o, .1), flat(o, h)]); [p.tube(flat([(a*1.006, b*1.006) for a, b in o], v), .018, 4, 'grey', closed=True) for v in (.12, h*.42)]
        q = [(a*1.07, b*1.07) for a, b in o]; r = [(.5*k*(1 if a > 0 else -1), max(-.5*k, min(.25*k, b*.35))-.25*k) for a, b in o]; body(p, [flat(q, h), flat(q, h+.05), flat(r, h+.62*k)], 'grey'); p.tube(flat(q, h+.025), .03, 5, 'grey', closed=True)
        for s in S_:                                                                  # the two white lids let into the slope of her roof before her layers' heads
            a, b = (s*1.02*k, h+.07, 1.3*k), (s*.5*k, h+.6*k, -.1*k); plate3(p, [(s*.2*k, h+.13*k, 1.44*k), (s*.98*k, h+.1*k, 1.4*k), (s*.55*k, h+.6*k, -.08*k), (s*.2*k, h+.63*k, -.05*k)], .05, lids)
            p.cyl(.15*k, (side_arm-1.1)*k, s*(side_arm+1.1)/2*k, h*.72, .42*k, 'x', 18, .015, 'grey'); p.cyl(.18*k, .2*k, s*side_arm*k, h*.72, .42*k, 'x', 18, .02, 'grey'); p.cyl(.11*k, .03, s*(side_arm+.11)*k, h*.72, .42*k, 'x', 16, .005, 'glass')
            p.box(.05, h*.62, .74*k, s*1.2*k, h*.48, -.42*k, .02, 'grey'); p.rungs(s*1.18*k, .15, h-.1, -.05*k, X__(s), .3, .28, .08)
        p.box(1.0*k, h*.46, .4*k, 0, h*.24, 1.62*k, .04, 'grey'); p.box(.62*k, h*.4, .05, 0, h*.72, 1.47*k, .02, 'grey'); [p.cube(.2*k, .13*k, .03, e*k, h*.84, 1.46*k, 'black') for e in (-.34, 0, .34)]; p.box(1.3*k, h*.5, .5*k, 0, h*.6, -1.74*k, .05, 'grey')
        if frame:
            w = 1.25*k; Y = h+.6*k
            for s in S_: p.rod((s*w*.9, h+.1, -.9*k), (s*w*.9, Y+frame, -.35*k), .04, 6, 'grey'); p.rod((s*w*.9, h+.1, .9*k), (s*w*.9, Y+frame, -.3*k), .03, 5, 'grey'); p.rod((s*w*.9, h+.15, -.9*k), (0, Y+frame, -.33*k), .025, 5, 'grey')
            p.rod((0, h+.5*k, -.35*k), (0, Y+frame, -.33*k), .035, 6, 'grey'); trough(p, 0, Y+frame+.14, -.33*k, 2.7*k)
        else: trough(p, 0, h+.9*k, -.2*k, 2.5*k, [(-.5*k, h+.5*k, -.2*k), (.5*k, h+.5*k, -.2*k)])
def X__(s): return 'x+' if s > 0 else 'x-'


def conning_(p, y, z, top, k=1.0, foot=0.0):
    """Her armoured conning tower: a flat-sided block, chamfered before, its after sides drawn in, a long slit in every face, a thin flat lid standing proud; small periscopes on the lid, and abaft them
    a round cupola that narrows from a belt of bolts to a flat crown, its hooded sights in the slope of its face. z the middle of the cupola."""
    with p.at(T(0, 0, z)):
        o = [(1.25, -1.9), (2.6, .0), (2.4, 3.2), (1.05, 4.35)]; o = o+[(-a, b) for a, b in o[::-1]]; body(p, [flat([(a*.97, b) for a, b in o], y), flat(o, top-.12)]); q = [(a*1.05+.0, b+(.14 if b > 2 else -.1)) for a, b in o]; body(p, [flat(q, top-.13), flat(q, top-.02), flat([(a*.98, b*.985) for a, b in q], top)]); p.tube(flat(q, top-.07), .05, 6, 'grey', closed=True); N = len(o)
        for i in range(N):
            a, b = o[i], o[(i+1) % N]; l, M = frame_of(a, b, (0, 1.2))
            if l < 1: continue
            with p.at(M): p.cube(l*.72, .1, .05, 0, top-.62, .006, 'black'); p.cube(l*.78, .05, .1, 0, top-.53, .03, 'grey'); p.tube([(-l/2, y+.1, .0), (-l/2, top-.15, .0)], .03, 5, 'grey')
        for a, b, h in ((.0, 3.6, .55), (.9, 3.1, .4), (-.9, 3.1, .4), (1.5, 2.1, .45), (-1.5, 2.1, .45), (.55, 2.4, .6), (-1.9, .9, .35), (1.9, .9, .35)): p.lathe([(.1, 0), (.1, .06), (.06, .1), (.055, h), (.085, h+.01), (.085, h+.13), (0, h+.15)], a, top, b, 'y', 12, 'grey')
        R = 1.66*k; p.lathe([(R+.1, top-.01), (R+.1, top+.12), (R, top+.15), (R, top+.62), (R+.05, top+.64), (R+.05, top+.68), (R+.08, top+.7), (R+.1, top+1.05), (R*.98, top+1.5), (R*.66, top+2.62), (R*.56, top+2.72), (0, top+2.74)], 0, 0, 0, 'y', 56, 'grey')
        for i in range(24): t = 2*pi*(i+.5)/24; p.cyl(.05, .04, (R+.09)*math.sin(t), top+.86, (R+.09)*math.cos(t), 'z', 8, .005, 'dark') if 0 else p.lathe([(.055, -.02), (.055, .0), (0, .012)], (R+.085)*math.sin(t), top+.84, (R+.085)*math.cos(t), 'y', 8, 'black')
        for a in (-2.2, -1.35, -.45, .45, 1.35, 2.2): [(p.push(RY(a+e)), p.cube(.2, .11, .05, 0, top+.36, R, 'black'), p.pop()) for e in (-.2, -.1, 0, .1, .2)]; p.push(RY(a)); p.pop()
        p.push(T(0, top+2.02, R*.84) @ RX(-.35)); p.box(.95, .95, .12, 0, 0, 0, .03, 'grey'); [p.cube(.2, .3, .04, e, .18, .06, 'black') for e in (-.24, .24)]; [p.cyl(.07, .16, e, -.2, .1, 'z', 12, .01, 'dark') for e in (-.24, .24)]; p.pop(); p.push(RY(pi)); p.rungs(0, top+.2, top+1.4, R+.06, 'z+', .4, .3, .1); p.pop()


def bundle(p, m, l=2.1, r=.3):
    "a rolled screen lashed along a bulwark: a roll of pale canvas, its lashings and their tails up to the rail"
    with p.at(m):
        p.lathe([(0, -l/2), (r*.9, -l/2), (r, -l/2+.05), (r, l/2-.05), (r*.9, l/2), (0, l/2)], 0, 0, r, 'x', 20, 'canvas'); [p.tube([(-l/2, r*math.cos(t)*.98, r+r*math.sin(t)*.98), (l/2, r*math.cos(t)*.98, r+r*math.sin(t)*.98)], .05, 5, 'canvas') for t in [2*pi*i/12 for i in range(12)]]
        for e in (-.28, 0, .28): p.ring(r+.045, .03, e*l, 0, r, 'x', 22, 5, 'dark'); p.rod((e*l, r, r*.6), (e*l+.12, r+.62, .03), .018, 4, 'dark')


def cased(p, m, w, h, d, n=2):
    "a boxed trunk up a wall, louvred under its lid"
    with p.at(m): p.box(w, h, d, 0, h/2, d/2, .03, 'grey'); p.box(w+.1, .08, d+.1, 0, h+.02, d/2, .02, 'grey'); p.cube(w*.8, .3, .03, 0, h-.26, d+.008, 'dark'); [p.cube(w*.8, .03, .06, 0, h-.26+e, d+.02, 'grey') for e in (-.1, 0, .1)]


def drum_(p, x, y, z, h=1.9, r=.48):
    "a tall round canvas-covered reel on end, as she carries along her upper deck"
    p.lathe([(r*.86, 0), (r, .08), (r, h-.34), (r*.9, h-.12), (r*.5, h), (0, h+.02)], x, y, z, 'y', 26, 'canvas'); [p.ring(r+.012, .022, x, y+v, z, 'y', 24, 4, 'canvas') for v in (.3, h*.5, h-.4)]; p.ring(.13, .03, x, y+h+.13, z, 'x', 14, 5, 'grey')


def grating(p, m, w=1.5, h=.5):
    "a pair of barred openings let into her side"
    with p.at(m):
        for s in S_: p.cube(w*.46, h, .04, s*w*.26, 0, .02, 'dark'); [p.cube(w*.46, .035, .07, s*w*.26, e, .05, 'grey') for e in [lerp(-h/2, h/2, i/5) for i in range(6)]]; [p.cube(.05, h+.06, .09, s*w*(.26+.23*q), 0, .05, 'grey') for q in S_]


def ribbed(p, pts, y, h, out=1, every=1.25, lean=.8):
    "a wave breaker from a house to her side: a plate, its lip, a row of three-cornered knees abaft it"
    top = lambda x, z: y(x, z)+h; p.wall(pts, lambda x, z: y(x, z)-.06, top, .06); p.tube([(x, top(x, z), z) for x, z in pts], .045, 6, 'grey')
    for (a, b), (c, d) in zip(pts, pts[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l*out, -(c-a)/l*out; k = max(1, round(l/every))
        for i in range(k): t = (i+.5)/k; x, z = lerp(a, c, t), lerp(b, d, t); plate3(p, [(x, y(x, z)+h*.94, z), (x+nx*lean, y(x, z), z+nz*lean), (x, y(x, z), z)], .06)


def coned(p, x, z, y0, yf, R=3.0, foot=1.32, rail=.95, every=1.1, lockers=()):
    "a round gun platform on a stalk: the stalk, a cone flaring to its rim, planked floor, a plated screen leaning out a little"
    p.lathe([(foot, y0-.02), (foot, lerp(y0, yf, .34)), (foot*1.04, lerp(y0, yf, .36)), (R*.97, yf-.24), (R, yf-.2), (R, yf), (0, yf)], x, 0, z, 'y', 60, 'grey'); p.lathe([(R-.1, yf+.01), (0, yf+.01)], x, 0, z, 'y', 48, 'wood'); p.lathe([(foot+.07, y0), (foot+.07, y0+.2), (foot, y0+.22)], x, 0, z, 'y', 48, 'dark')
    n = 48; a = [(x+R*math.sin(t), yf-.02, z+R*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; b = [(x+(R+.1)*math.sin(t), yf+rail, z+(R+.1)*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; c = [(x+(R-.045)*math.sin(t), yf-.02, z+(R-.045)*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]; d = [(x+(R+.055)*math.sin(t), yf+rail, z+(R+.055)*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]
    V = a+b+c+d; p.add(V, [g for i in range(n) for j in [(i+1) % n] for g in ((i, j, n+j, n+i), (2*n+j, 2*n+i, 3*n+i, 3*n+j), (n+i, n+j, 3*n+j, 3*n+i))], 'grey'); p.tube(b, .04, 6, 'grey', closed=True); k = 18
    for i in range(k): t = 2*pi*i/k; u, v = math.sin(t), math.cos(t); p.beam((x+R*.99*u, yf, z+R*.99*v), (x+(R+.1)*u, yf+rail, z+(R+.1)*v), .05, .07, 'grey'); p.beam((x+foot*1.06*u, lerp(y0, yf, .37), z+foot*1.06*v), (x+R*.965*u, yf-.27, z+R*.965*v), .035, .035, 'grey')
    for t in lockers: p.push(T(x, yf, z) @ RY(t)); p.box(.9, .6, .36, 0, .31, R-.35, .03, 'grey'); p.pop()
    p.rungs(x, y0+.3, yf-1.2, z-foot, 'z-', .4, .32, .1)


def gunring(p, x, z, y, R=2.9, h=1.0, a0=0.0, a1=2*pi, mat='wood', lockers=()):
    "a low round screen on a deck about a gun, open between its two ends"
    o = ring2(R, 48, a0, a1, x, z); shield(p, o, y-.02, y+h, closed=abs(a1-a0-2*pi) < 1e-6, every=1.15)
    for t in lockers: p.push(T(x, y, z) @ RY(t)); p.box(1.0, .7, .5, 0, .35, R+.34, .03, 'grey'); p.pop()


def funnel(p, x, z, w, l, y0, y1, hood=1.0, pipes=(), bands=4, ladder_=1, cage=True, feet=.0, mat='grey', siren=True, stage=None):
    """Her funnel: flat sides and round ends, plated in strakes, its head a dark ring that flares out and in again round an open uptake with her gratings in it, a cage of hoops over that; steam pipes
    up it each with its clips and its turned head; a railed stage and her sirens on its fore side."""
    from kgv import capsule
    O = lambda d, v: [(x+a, v, b) for a, b in capsule(w+d, l+d, z, 16)]; n = len(O(0, 0)); H = y1-hood; body(p, [O(feet, y0-.02), O(0, y0+.4), O(0, H)], mat, caps=False)
    B = [O(.0, H), O(.12, H+.05), O(.26, H+hood*.45), O(.24, H+hood*.62), O(.06, y1), O(-.1, y1), O(-.14, y1-.3), O(-.16, y1-4.5)]; p.loft(B, 'black', caps=False) if 0 else body_(p, B, 'black'); c = O(-.15, y1-4.4); p.add(c, [tuple(range(n)), tuple(range(n))[::-1]], 'black'); p.tube(O(.27, H+hood*.53), .05, 6, 'black', closed=True)
    for i in range(1, bands+1): v = lerp(y0, H, i/(bands+.6)); p.tube(O(.015, v), 1, mat='grey', closed=True, sq=(.16, .045)); p.tube(O(.03, v), .02, 4, 'grey', closed=True)
    for i in range(0, n, 3): q = O(.0, 0)[i]; p.beam((q[0], y0+.4, q[2]), (q[0], H, q[2]), .05, .02, 'grey')
    for e in [lerp(-(l-w), l-w, i/3) for i in range(4)]: [p.beam((x+s*(w+.003), y0+.4, z+e), (x+s*(w+.003), H, z+e), .016, .05, 'grey') for s in S_]
    for e in [lerp(-l+.8, l-.8, i/5) for i in range(6)]: ww = math.sqrt(max(.05, w*w-max(0, abs(e)-(l-w))**2))-.16; p.beam((x-ww, y1-1.1, z+e), (x+ww, y1-1.1, z+e), .07, .2, 'dark')
    p.beam((x, y1-1.1, z-l+.2), (x, y1-1.1, z+l-.2), .1, .2, 'dark'); [p.tube(flat([(x+e+.42*math.cos(t), z+f+.42*math.sin(t)) for t in [2*pi*i/14 for i in range(14)]], y1-.7), .05, 5, 'dark', closed=True) for e, f in ((.8, l*.5), (-.8, l*.5), (.8, -l*.5), (-.8, -l*.5))]
    if cage:
        K = O(.02, y1+.62); p.tube(K, .06, 7, 'dark', closed=True); p.tube(O(-.5, y1+.74), .045, 6, 'dark', closed=True); [p.rod(O(0, y1-.05)[i], K[i], .035, 5, 'dark') for i in range(0, n, 3)]
        for e in [lerp(-l*.72, l*.72, i/4) for i in range(5)]: ww = math.sqrt(max(.05, w*w-max(0, abs(e)-(l-w))**2)); p.tube([(x+ww*math.cos(t), y1+.62+.3*math.sin(t), z+e) for t in [pi*i/12 for i in range(13)]], .04, 5, 'dark')
        p.tube([(x, y1+.62+.3*min(1, 4*min(i/12, 1-i/12)), lerp(z-l, z+l, i/12)) for i in range(13)], .04, 5, 'dark')
    for a, top, r, kind in pipes:                                       # a: round her from right ahead; where the pipe stands off her plates
        u, v = math.sin(a), math.cos(a); s = l-w; px, pz = x+u*(w+r+.1) if abs(v) > .12 or s < .01 else x+u*(w+r+.1), z+v*(w+r+.1)+(s if v > .2 else -s if v < -.2 else 0); q = [(px, y0+.05, pz), (px, top, pz)]
        if kind == 'bent': q = [(px+u*1.2, y0+.05, pz+.9), (px+u*.15, y0+2.3, pz+.05), (px, y0+3.1, pz), (px, top, pz)]
        p.tube(q, r, 16, 'grey'); p.lathe([(r, 0), (r*1.25, .05), (r*1.3, .35), (r*.9, .62), (r*.9, .8), (r*1.5, .95), (r*1.5, 1.0), (0, 1.0)] if kind != 'plain' else [(r, 0), (r*1.25, .03), (r*1.25, .3), (r*.7, .36), (r*.7, .1)], px, top-.05, pz, 'y', 18, 'grey'); [p.beam((px, yy, pz), (px-u*(r+.16), yy, pz-v*(r+.16)), .1, .14, 'grey') for yy in [lerp(y0+3.4, top-.5, i/4) for i in range(5)]]
    if ladder_: p.push(T(x+.9, 0, z+(l if ladder_ > 0 else -l)-.17)); p.rungs(0, y0+.3, H, 0, 'z+' if ladder_ > 0 else 'z-', .42, .34, .16); [p.rod((e, y0+.3, .5*ladder_), (e, H, .5*ladder_), .016, 4, 'rail') for e in (-.34, .34)]; [p.tube([(-.34*1, v, .15*ladder_), (-.34, v, .5*ladder_), (0, v, .72*ladder_), (.34, v, .5*ladder_), (.34, v, .15*ladder_)], .016, 4, 'rail') for v in [y0+2.4+1.1*i for i in range(int((H-y0-2.6)/1.1))]]; p.pop()
    if siren:
        v = stage or lerp(y0, H, .74); F = z+l; o = [(x+a, F-.25+b) for a, b in ((1.7, -.55), (1.5, .55), (.8, 1.35), (-.8, 1.35), (-1.5, .55), (-1.7, -.55))]; deck_plate(p, o, v, .09); rails(p, o, v, closed=False, every=.9); [knee(p, (x+e, v-.08, F-.02), (x+e*1.1, v-.08, F+.98), 1.1, .05, False) for e in (-.75, .75)]
        for s in S_: p.rod((x+s*.5, v, F+.5), (x+s*.5, v+1.5, F+.5), .07, 8, 'grey'); p.beam((x+s*.5, v+1.3, F+.5), (x+s*.5, v+1.3, F-.1), .07, .07, 'grey'); p.lathe([(.07, 0), (.1, .3), (.24, .72), (.28, .78), (.2, .76), (.05, .3)], x+s*.5, v+1.62, F+.32, 'z', 18, 'grey')
def body_(p, R, mat):
    "an open skin through rings, wound so that its first rings face outward from the middle of them"
    n = len(R[0]); V = [tuple(v) for r in R for v in r]; c = [sum(v[i] for v in R[0])/n for i in (0, 2)]; a, b, d = Vector(R[0][0]), Vector(R[0][1]), Vector(R[1][0]); s = (b-a).cross(d-a) if (d-a).length > 1e-6 else Vector((1, 0, 0)); o = Vector((a.x-c[0], 0, a.z-c[1])); up = Vector(R[2][0])-a; s = (b-a).cross(up); k = s.dot(o) > 0
    p.add(V, [(q if k else q[::-1]) for i in range(len(R)-1) for j in range(n) for q in [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)]], mat)


def basket(p, x, y, z, fd=-1):
    "the look-out's cage at a masthead, its bracket, the slant spar before it"
    plate3(p, [(x, y-.9, z), (x, y, z), (x, y, z+fd*1.5), (x, y-.25, z+fd*1.5), (x, y-.9, z+fd*.55)], .1); deck_plate(p, [(x+.42, z+fd*.2), (x+.42, z+fd*1.55), (x-.42, z+fd*1.55), (x-.42, z+fd*.2)], y+.05, .06); o = [(x+.4, z+fd*.25), (x+.4, z+fd*1.5), (x-.4, z+fd*1.5), (x-.4, z+fd*.25)]
    [p.tube(flat(o, y+v), .022, 4, 'grey', closed=True) for v in (.35, .7, 1.05)]; [p.rod((a, y, b), (a, y+1.05, b), .022, 4, 'grey') for a, b in o+[(x+.4, z+fd*.66), (x+.4, z+fd*1.08), (x-.4, z+fd*.66), (x-.4, z+fd*1.08), (x, z+fd*1.5)]]; p.rod((x, y-.1, z+fd*.9), (x, y+1.75, z+fd*3.3), .05, 7, 'grey')
def setyard(p, y, z, hy, dz=.3):
    "a yard of a wireless set: twin light spars across the pole with their end pieces"
    for e in (-dz, dz): p.rod((-hy, y, z+e), (hy, y, z+e), .035, 6, 'grey')
    for s in S_: p.rod((s*hy, y, z-dz*1.7), (s*hy, y, z+dz*1.7), .03, 5, 'grey')
    p.rod((0, y, z-dz), (0, y, z+dz), .05, 6, 'grey')


def lantern_(p, y, z, fd=-1, k=1.0):
    "the warning set's tall glazed lantern: a boxed foot, a bracketed gallery with its rail, a round cabin of long narrow lights, a flat lid with its vents"
    with p.at(T(0, y, z) @ RY(0)):
        o = [(1.0*k, .9*k), (1.0*k, -.9*k), (-1.0*k, -.9*k), (-1.0*k, .9*k)]; post_(p, o, 0, 1.9*k); R = 1.16*k; Y = 1.95*k; p.lathe([(R*1.5, Y-.1), (R*1.5, Y), (0, Y)], ax='y', seg=40, mat='grey'); p.lathe([(R*1.45, Y+.01), (0, Y+.01)], ax='y', seg=40, mat='deck')
        rails(p, ring2(R*1.44, 16), Y, closed=True, every=.9); [(p.push(RY(2*pi*i/16)), knee(p, (0, Y-.1, .95*k), (0, Y-.1, R*1.42), .5, .05, False), p.pop()) for i in range(16)]
        h = 2.15*k; p.lathe([(R, Y), (R, Y+.45*k), (R*.93, Y+.47*k)], ax='y', seg=48, mat='grey'); p.lathe([(R*.93, Y+.4*k), (R*.93, Y+h-.2*k)], ax='y', seg=48, mat='glass'); p.lathe([(R*.93, Y+h-.25*k), (R, Y+h-.22*k), (R, Y+h), (R*.94, Y+h+.08), (0, Y+h+.12)], ax='y', seg=48, mat='grey')
        for i in range(18): a = 2*pi*i/18; p.beam((R*.97*math.cos(a), Y+.4*k, R*.97*math.sin(a)), (R*.97*math.cos(a), Y+h-.2*k, R*.97*math.sin(a)), .09, .09, 'grey')
        for e in (-.35, .35): p.tube([(e, Y+h+.05, -.2), (e, Y+h+.4, -.2), (e+.1, Y+h+.52, -.2), (e+.25, Y+h+.44, -.2)], .07, 8, 'grey')
        p.push(RY(pi/2)); p.door(0, .1, 1.0*k, 'z+', .6, 1.4); p.pop()


def starfish_(p, y, z, r, arms=(0, .9, 1.57, 2.25, pi, -2.25, -1.57, -.9), mat='dark'):
    "the long thin gussets her shrouds are spread on, drawn to points about her mast"
    for a, R in zip(arms, r): u, v = math.sin(a), math.cos(a); w = .34; body(p, [[(R*u, y, z+R*v), (R*u, y+.05, z+R*v), (R*u+v*.02, y+.05, z+R*v-u*.02)], [(w*v, y-.85, z-w*u), (0, y+.06, z), (-w*v, y-.1, z+w*u)]], mat) if 0 else body(p, [[(w*v, y+.05, z-w*u), (R*u, y+.05, z+R*v), (-w*v, y+.05, z+w*u)], [(w*v*.5, y-.75, z-w*u*.5), (R*u*.985, y-.02, z+R*v*.985), (-w*v*.5, y-.75, z+w*u*.5)]], mat)


def gunscreen(b):
    "the open-backed shield of her single high-angle guns: two tall cheeks rounded up into a hood, a slot for the barrel between them"
    V = [(1.55, .5), (1.72, .5), (1.62, 2.0), (1.05, 3.0), (.1, 3.45), (-.95, 3.35)]
    for s in S_:
        for a, c in zip(V, V[1:]): plate3(b, [(s*.34, a[1], a[0]), (s*1.32, a[1], a[0]-.35), (s*1.32, c[1], c[0]-.35), (s*.34, c[1], c[0])], .05)
        W = [(1.3, .5)]+[(z-.35, y) for z, y in V[1:]]+[(-1.5, 2.6), (-1.35, .5)]; plate3(b, [(s*1.34, y, z) for z, y in W], .05); b.tube([(s*1.34, y, z) for z, y in W], .03, 5, 'grey', closed=True); b.box(.05, .7, .5, s*1.38, 2.3, .6, .02, 'grey')


def foredeck(F, on, me, o, k, v2, lk, thin):
    """The forecastle the G3's and the N3's pictures share, whatever lies `o` metres further forward and `k` times as broad on the one than on the other: three cables in
    their hawse pans, a bonnet over each hole they go down by, a capstan among them; a bowed breakwater with a raft-topped house behind one wing of it, a raft-topped box behind the other."""
    from kriegsmarine import mushroom, hosereel, ready_box
    from bismarck import capstan
    from kgv_up import float_
    cx = lambda x, z: math.copysign(min(abs(x)*k, me(z+o)-.55), x); A = lambda x, z: (cx(x, z), z+o); up = lambda x, z, h=0.0: (*A(x, z)[:1], on(*A(x, z))+h, z+o)
    for q in (((1.45, 114.0), (1.75, 108.0), (2.75, 99.0), (2.9, 95.0)), ((-1.6, 114.2), (-1.2, 107.0), (-.55, 99.0), (-.35, 94.6)), ((-2.9, 109.0), (-2.8, 104.0), (-2.75, 98.6), (-3.1, 94.2))):
        pt = lambda t: next((lerp(a[0], b[0], (t-a[1])/(b[1]-a[1])), t) for a, b in zip(q, q[1:]) if t >= b[1]-1e-6); z0, z1 = q[0][1], q[-1][1]; zz = [lerp(z0, z1+.9, i/40) for i in range(41)]
        F.cable([up(*pt(z), .2) for z in zz], .115); w = .34; s0 = [up(*pt(z), .025) for z in zz[3:]]; F.add([(x+w, y, z) for x, y, z in s0]+[(x-w, y, z) for x, y, z in s0[::-1]], [tuple(range(2*len(s0)))[::-1]], 'deck')
        # the pan round her hawse, a ship's-boat shape with a raised lip; the cable's clamps; the bonnet; the holder on its plate
        x, y, z = up(*pt(z0-.6)); g = [(x+.52*math.sin(t)*(1 if math.cos(t) > 0 else .8), y, z+1.65*math.cos(t)) for t in [2*pi*i/32 for i in range(32)]]; F.tube([(a, b+.05, c) for a, b, c in g], .1, 8, 'grey', closed=True); F.add([(a, b+.04, c) for a, b, c in g], [tuple(range(32))[::-1]], 'grey'); F.lathe([(.27, .0), (.33, .05), (.27, .1), (.2, .05), (0, .05)], x, y+.02, z+.5, 'y', 20, 'dark')
        for u in (z0-4.6, z0-8.6): x, y, z = up(*pt(u)); [F.box(.09, .42, .4, x+e, y+.2, z, .02, 'grey') for e in (-.24, .24)]; F.cube(.6, .07, .2, x, y+.44, z, 'grey')
        x, y, z = up(*pt(98.6)); M = T(x, y, z); F.push(M); F.lathe([(.78, 0), (.78, .07), (.66, .1), (0, .1)], ax='y', seg=32, mat='grey')
        a = [[(.5*math.cos(t)*w_, h, .5*math.sin(t)*w_+d) for t in [pi*i/10 for i in range(11)]]+[(-.5*w_, h, -.32*w_+d*.4), (.5*w_, h, -.32*w_+d*.4)] for w_, h, d in ((1, .08, .0), (.94, .45, -.08), (.66, .85, -.2), (.2, 1.08, -.34))]; body(F, [r[::-1] for r in a]); F.pop()
        x, y, z = up(*pt(z1)); F.box(1.5, .09, 2.5, x, y+.04, z+.15, .03, 'grey'); F.lathe([(.56, .06), (.56, .16), (.42, .22), (.4, .5), (.5, .62), (.62, .68), (.62, .8), (.5, .9), (0, .92)], x, y, z, 'y', 36, 'grey'); [F.beam((x+.41*math.cos(t), y+.2, z+.41*math.sin(t)), (x+.47*math.cos(t), y+.66, z+.47*math.sin(t)), .07, .07, 'grey') for t in [2*pi*i/6 for i in range(6)]]
        F.lathe([(.3, .08), (.28, .2), (.16, .25), (.14, .75), (.24, .8), (.24, .88), (0, .9)], x+.1, y, z-1.55, 'y', 18, 'grey')
    capstan(F, cx(1.25, 101.2), 101.2+o, .72); [F.lathe([(.2, 0), (.2, .05), (.12, .1), (.11, .72), (.18, .78), (.18, .86), (0, .88)], *[v for v in up(x, z)][:3], 'y', 16, 'grey') for x, z in ((1.15, 102.6), (1.2, 99.8), (.35, 100.3))]
    for x, z in ((.0, 108.3), (.05, 106.8)): F.lathe([(.3, 0), (.3, .06), (.24, .1), (.24, .62), (.34, .66), (.34, .78), (.25, .84), (0, .86)], *up(x, z), 'y', 24, 'grey')
    x, y, z = up(.45, 104.6); F.box(.8, .72, 1.9, x, y+.36, z, .04, 'grey'); F.box(.86, .05, 1.96, x, y+.73, z, .02, 'grey'); F.lathe([(.1, 0), (.1, .5), (0, .52)], x, y, z+1.25, 'y', 12, 'red')
    for x, z in ((3.0, 110.6), (5.0, 103.6), (-4.4, 101.0), (-3.9, 106.6)): F.lathe([(.22, 0), (.22, .3), (.28, .34), (.28, .42), (0, .46)], *up(x, z), 'y', 18, 'grey')
    # the breakwater: bowed across, its wings as high as the box and the house behind them, then low and thin out to her side
    hi, h1, h2 = 1.2, 1.2, .62; R_ = [(2.5*i/5, 91.0-.25*(i/5)**2) for i in range(6)]+[(4.2, 89.4), (6.9, 86.1)]
    for s in S_:
        w = [(s*x, z) for x, z in R_]; w = [A(x, z) for x, z in w]; F.wall(w, lambda x, z: on(x, z)-.05, lambda x, z: on(x, z)+hi, .06); F.tube([(x, on(x, z)+hi, z) for x, z in w], .045, 6, 'grey')
        e = [A(s*6.9, 86.1), (s*(me(83.4+o)-.12), 83.4+o)]; F.wall(e, lambda x, z: on(x, z)-.05, lambda x, z: on(x, z)+h2*(1 if abs(x) < abs(e[1][0])-.3 else .8), .05); F.tube([(x, on(x, z)+h2, z) for x, z in e], .035, 6, 'grey')
        for t in (.2, .5, .8): x, z = lerp(e[0][0], e[1][0], t), lerp(e[0][1], e[1][1], t); plate3(F, [(x, on(x, z)+h2*.9, z), (x, on(x, z), z), (x-s*.25, on(x, z), z-.5)], .04)
        for x, z in ((1.2, 90.75), (2.5, 90.6)): x, y, z = up(s*x, z); plate3(F, [(x, y+1.1, z), (x, y, z), (x, y, z-.8)], .05)
    b = [A(x, z) for x, z in ((4.0, 89.45), (6.84, 86.1), (5.3, 85.0), (2.9, 87.6))]; v = on(*b[2])+hi; F.prism(b, lambda x, z: on(x, z)-.03, v, 'grey', bottom=False); F.tube([(x, v, z) for x, z in b], .03, 5, 'grey', closed=True)
    (x0, z0), (x1, z1) = b[0], b[1]; c = (sum(q[0] for q in b)/4, sum(q[1] for q in b)/4); yw = math.atan2(-(z1-z0), x1-x0); float_(F, T(c[0], v, c[1]) @ RY(yw) @ RX(-pi/2), 2.9, 1.25)
    b = [A(x, z) for x, z in ((-3.6, 88.9), (-5.4, 86.9), (-3.7, 84.9), (-1.9, 86.9))][::-1]; v = on(*b[0])+2.0; F.prism(b, lambda x, z: on(x, z)-.03, v, 'grey', bottom=False); F.prism([(c_[0]*1.0, c_[1]) for c_ in b], v, v+.05, 'grey'); c = (sum(q[0] for q in b)/4, sum(q[1] for q in b)/4); float_(F, T(c[0], v+.05, c[1]) @ RY(pi/4) @ RX(-pi/2), 2.2, 1.15)
    m, n = b[3], b[0]; mid = ((m[0]+n[0])/2, (m[1]+n[1])/2); yw = math.atan2(-(c[0]-mid[0]), -(c[1]-mid[1])); g = on(*mid); F.push(T(mid[0], 0, mid[1]) @ RY(yw)); F.box(.62, .6, .05, .1, g+1.3, .02, .02, 'grey'); F.cube(.48, .46, .02, .1, g+1.3, .055, 'glass'); F.lathe([(0, -.35), (.17, -.35), (.17, .35), (0, .35)], -.7, g+.5, .28, 'x', 18, 'dark'); [F.box(.05, .55, .3, -.7+e, g+.35, .24, .01, 'grey') for e in (-.38, .38)]; F.pop(); F.lathe([(.5, 0), (.5, .85), (.44, .95), (0, .97)], *up(-2.5, 89.3), 'y', 28, 'grey')
    M = T((b[1][0]+b[2][0])/2, 0, (b[1][1]+b[2][1])/2); hosereel(F, *up(-3.4, 84.0), .3, .34, .5); [F.lathe([(.16, 0), (.16, .5), (.26, .56), (.26, .7), (0, .74)], *up(x, z), 'y', 16, 'grey') for x, z in ((-1.4, 86.2), (-1.1, 85.6), (-.75, 85.9))]
    # the long ready lockers, in threes; her second, low breakwater, and the thin ones running out to her side
    def lockers(x0, z0, x1, z1, w, h, n):
        a, b_ = Vector((x0, z0)), Vector((x1, z1)); l = (b_-a).length; yw = math.atan2(x1-x0, z1-z0)
        for i in range(n): p = a.lerp(b_, (i+.5)/n); F.push(T(p.x, on(p.x, p.y), p.y) @ RY(yw)); F.box(w, h, l/n-.1, 0, h/2+.04, 0, .03, 'grey'); F.box(w+.06, .05, l/n-.06, 0, h+.05, 0, .02, 'grey'); [F.box(.04, .14, .09, w/2+.01, h*.8, e, .01, 'grey') for e in (-l/n*.28, l/n*.28)]; F.pop()
    lockers(.5*k, 82.6+o, .5*k, 79.3+o, 1.9, .95, 2)
    for s in S_:
        a = [(0, v2), (s*1.9, v2), (s*7.6, v2-3.7)]; F.wall(a, lambda x, z: on(x, z)-.04, lambda x, z: on(x, z)+.75, .05); F.tube([(x, on(x, z)+.75, z) for x, z in a], .035, 6, 'grey'); lockers(s*3.5, v2-.9, s*5.2, v2-2.0, 1.2, .8, 2); lockers(s*lk[0], lk[1], s*lk[2], lk[3], .95, .8, 3)
        for (x0, z0), (x1, z1) in thin:
            x1 = me(z1)-.12; a = [(s*x0, z0), (s*x1, z1)]; F.wall(a, lambda x, z: on(x, z)-.04, lambda x, z: on(x, z)+(.85 if abs(x) < x0+1 else .4), .05); F.tube([(x, on(x, z)+(.85 if abs(x) < x0+1 else .4), z) for x, z in a], .035, 6, 'grey')
        x, z = thin[-1][0][0]-1.0, thin[-1][0][1]+4.2; F.push(T(s*x, on(x, z), z) @ RY(s*.5)); F.lathe([(.46, -.5), (.46, -.45), (.3, -.45), (.3, .45), (.46, .45), (.46, .5), (0, .5)], 0, .55, 0, 'x', 24, 'dark'); [F.box(.06, .6, .5, e, .3, 0, .01, 'grey') for e in (-.56, .56)]; F.pop()
        for x, z in ((6.0, v2-7.4), (7.0, v2-6.4), (1.3, v2+.9), (.3, v2+1.7), (4.0, v2-4.2)): F.lathe([(.18, 0), (.18, .62), (.3, .7), (.3, .88), (.2, .94), (0, .96)], s*x, on(x, z), z, 'y', 18, 'grey')


def anchored(F, M, tilt=0.0):
    "a stockless anchor home in its hawse: the swollen pad round the pipe, the shank up it, the crown across its lip and the two flukes lying back against the plating; `tilt` swings the crown along the side"
    with F.at(M):
        F.lathe([(1.06, -.3), (1.12, -.1), (1.08, .08), (.94, .2), (.78, .17), (.68, .02), (.66, -.25)], ax='z', seg=36, mat='grey'); F.lathe([(.67, -.06), (0, -.06)], ax='z', seg=28, mat='black')
    with F.at(M @ RZ(tilt)):
        F.lathe([(.11, -1.0), (.15, -.6), (.15, .55), (0, .6)], 0, 0, .16, 'y', 14, 'grey'); F.box(.34, .4, .36, 0, -1.02, .24, .06, 'grey'); F.lathe([(0, -.72), (.15, -.7), (.19, -.3), (.19, .3), (.15, .7), (0, .72)], 0, -1.1, .26, 'x', 16, 'grey')
        for q in (-1, 1):
            r = lambda y, w, z0, z1: [(q*.52-w, y, z0), (q*.52+w, y, z0), (q*.52+w*.7, y, z1), (q*.52-w*.7, y, z1)]; body(F, [r(-1.16, .2, .1, .42), r(-.75, .24, .13, .46), r(-.1, .2, .2, .42), r(.42, .05, .24, .32)])
