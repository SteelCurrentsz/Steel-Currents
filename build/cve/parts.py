"""Steel Currents: Naval Battles. What both escort carriers are put together from:
the hull off her waterlines, the flight deck and what hangs round it, masts and
radars, and the guns' tubs. Each ship's own shape and arrangement is in her own
file (casablanca.py, bogue.py)."""
from ship import *

FT = .3048


# ---- hull --------------------------------------------------------------------------
class Lines:
    """Her lines: waterlines [(y, z of her stern there, z of her stem there, half-breadth table)],
    lowest first; `main` the height her side runs up to all along; `top(z)` where her
    plating ends (above `main` over her forecastle), off the waterline at `hi`."""
    def __init__(s, wl, main, hi, top, N=150):
        s.wl = [(y, a, b, table(t)) for y, a, b, t in wl]; s.main, s.top = main, top
        s.hi = (hi[0], hi[1], table(hi[2]))
        s.u = [i/N for i in range(N+1)]        # closer together at her ends, where her lines turn
        s.u = [t-.055*math.sin(2*pi*t) for t in s.u]

    def at_level(s, k, u):
        y, a, b, f = s.wl[k]; z = lerp(a, b, u); return (f(z), y, z)

    def half(s, z, y):
        """Her half-breadth at a station and a height."""
        L = s.wl
        if y >= s.main:
            a = L[-1][3](min(z, L[-1][2])) if z <= L[-1][2] else 0
            t = (y-s.main)/(s.hi[0]-s.main); b = s.hi[2](z)
            return a+(b-a)*t**1.25 if z > 30 else a
        # up her side on the curve her shell is drawn on: between lines close together, straight
        w = lambda k: 0 if z < L[k][1] or z > L[k][2] else L[k][3](z)
        for k in range(len(L)-1):
            if L[k][0] <= y <= L[k+1][0] and L[k+1][0]-L[k][0] < .3: return lerp(w(k), w(k+1), (y-L[k][0])/(L[k+1][0]-L[k][0]))
        return table([(q[0], w(k)) for k, q in enumerate(L)])(y)

    def stem(s, y):
        """Where her stem is at a height over her main deck."""
        y0, z0 = s.wl[-1][0], s.wl[-1][2]; return lerp(z0, s.hi[1], (y-y0)/(s.hi[0]-y0))


def hull(p, L, brk, fc, sub=3, inner=True):
    """Her shell to her main deck, her forecastle's sides over it from `brk` forward,
    her decks. fc = (z of the bulkhead at its break, height of the forecastle deck as fn(z))."""
    U = L.u; n = len(U)
    # the rows between two waterlines run on a smooth curve through the lines above and below
    Y = [w[0] for w in L.wl]
    cols = [[L.at_level(k, u) for k in range(len(L.wl))] for u in U]
    fx = [(table([(c[k][1], c[k][0]) for k in range(len(c))]), table([(c[k][1], c[k][2]) for k in range(len(c))])) for c in cols]
    ys = []
    for a, b in zip(Y, Y[1:]):
        m = sub if b-a > .9 else 1; ys += [lerp(a, b, q/m) for q in range(m)]
    ys.append(Y[-1])
    # a sharp turn (her counter over the rudder) stays sharp: straight between lines set close together
    def pt(i, y):
        for k in range(len(Y)-1):
            if Y[k] <= y <= Y[k+1] and Y[k+1]-Y[k] < .3: t = (y-Y[k])/(Y[k+1]-Y[k]); a, b = cols[i][k], cols[i][k+1]; return (lerp(a[0], b[0], t), y, lerp(a[2], b[2], t))
        return (fx[i][0](y), y, fx[i][1](y))
    V, F = [], []; W = len(ys)
    for sg in (1, -1):
        o = len(V)
        for i in range(n):
            for y in ys: x, yy, z = pt(i, y); V.append((sg*x, yy, z))
        for i in range(n-1):
            for j in range(W-1):
                q = (o+i*W+j, o+i*W+j+1, o+(i+1)*W+j+1, o+(i+1)*W+j); F.append(q[::-1] if sg > 0 else q)
    o = n*W
    for i in range(n-1): F.append((i*W, (i+1)*W, o+(i+1)*W, o+i*W))                                            # bottom
    for j in range(W-1): F.append((j, o+j, o+j+1, j+1)); e = (n-1)*W; F.append((e+j, e+j+1, o+e+j+1, o+e+j))   # stern, stem
    zb, fcy = fc; top = W-1; mainrow = [V[i*W+top] for i in range(n)]
    ib = next(i for i in range(n) if mainrow[i][2] >= brk)
    # main deck from her stern to the forecastle's bulkhead and on under it
    for i in range(n-1): F.append((i*W+top, o+i*W+top, o+(i+1)*W+top, (i+1)*W+top))
    p.add(V, F, 'hull')
    # ---- the forecastle's sides, from the break to her stem
    m = 7; V, F = [], []; J = range(ib, n)
    for sg in (1, -1):
        for i in J:
            x0, _, z0 = mainrow[i]; e = (z0-brk)/(mainrow[-1][2]-brk)
            for j in range(m+1):
                t = j/m; yt = L.top(z0+(L.hi[1]-mainrow[-1][2])*e**6); y = lerp(L.main, yt, t); z = z0+(L.stem(y)-mainrow[-1][2])*e**6
                V.append((sg*(L.half(z, y) if i < n-1 else lerp(x0, .3, t)), y, z))
    w = m+1; c = len(J); o = c*w
    for s_, b in ((0, 0), (1, o)):
        for i in range(c-1):
            for j in range(m): q = (b+i*w+j, b+i*w+j+1, b+(i+1)*w+j+1, b+(i+1)*w+j); F.append(q if s_ else q[::-1])
    e = (c-1)*w
    for j in range(m): F.append((e+j, e+j+1, o+e+j+1, o+e+j))
    p.add(V, F, 'hull')
    edge = [V[i*w+m] for i in range(c)]
    p.tube([(a, b+.02, q) for a, b, q in edge]+[(-a, b+.02, q) for a, b, q in reversed(edge)], .07, 5, 'grey')
    # inside of the bulwark, and the forecastle deck within it
    I = [i for i in range(c) if V[i*w][2] >= zb-.01]; ins = []
    for i in I:
        x, yt, z = V[i*w+m]; ins.append((max(.12, x-.1), yt, z-(.12 if i == c-1 else 0)))
    zs = [q[2] for q in ins]; D_ = [(max(.1, min(L.half(z, fcy(z))-.03, 99)) if i < len(ins)-1 else .12, fcy(z), z) for i, z in enumerate(zs)]
    V2 = [(sg*a, y, z) for sg in (1, -1) for a, y, z in D_]; k = len(D_)
    p.add(V2, [(i, k+i, k+i+1, i+1) for i in range(k-1)], 'deck')
    for sg in (1, -1):
        V3 = [(sg*(min(a, d[0])), y, z) for (a, y, z), d in zip(ins, D_)]+[(sg*min(d[0], a), d[1]-.02, d[2]) for (a, y, z), d in zip(ins, D_)]
        p.add(V3, [((i, i+1, k+i+1, k+i) if sg > 0 else (i, k+i, k+i+1, i+1)) for i in range(k-1)], 'grey')
    # and of the sweep abaft it, over the main deck
    I = [i for i in range(c) if V[i*w][2] <= zb+.01+1.2]
    for sg in (1, -1):
        V3 = [(sg*(V[i*w+j][0]-.1), V[i*w+j][1], V[i*w+j][2]) for i in I for j in (0, 3, m)]
        p.add(V3, [((a*3+j, (a+1)*3+j, (a+1)*3+j+1, a*3+j+1) if sg > 0 else (a*3+j, a*3+j+1, (a+1)*3+j+1, (a+1)*3+j)) for a in range(len(I)-1) for j in (0, 1)], 'grey')
    # the bulkhead at the break
    hb = lambda y: L.half(zb, y)-.05
    q = [lerp(L.main-.05, fcy(zb), t/4) for t in range(5)]
    p.add([(hb(y), y, zb) for y in q]+[(-hb(y), y, zb) for y in q], [(j, 5+j, 6+j, j+1) for j in range(4)], 'grey')
    return mainrow


def bilge_keel(p, L, z0, z1, y=None, d=.42):
    """A bilge keel each side, square off the turn of her bilge."""
    N = 26
    for sg in (1, -1):
        a, b = [], []
        for i in range(N+1):
            z = lerp(z0, z1, i/N); yy = y(z) if callable(y) else y
            x = L.half(z, yy); h = .25; nx, ny = h*2, -(L.half(z, yy+h)-L.half(z, yy-h)); l = math.hypot(nx, ny); nx, ny = nx/l, ny/l
            k = d*min(1, i/3, (N-i)/3)
            a.append((x-nx*.08, yy-ny*.08, z)); b.append((x+nx*k, yy+ny*k, z))
        V = [(sg*q[0], q[1]+e, q[2]) for e in (.03, -.03) for r in (a, b) for q in r]; n = N+1; F = []
        for i in range(N):
            F += [(i, i+1, n+i+1, n+i), (2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1), (n+i, n+i+1, 3*n+i+1, 3*n+i)]
        p.add(V, F, 'hull')


def onside(L, z, y):
    """A frame on her side at (z, y): x there, and how far her plating is turned off square (radians)."""
    h = .6; x = L.half(z, y); return x, math.atan2(L.half(z-h, y)-L.half(z+h, y), 2*h), math.atan2(L.half(z, y+.4)-L.half(z, y-.4), .8)


def scuttles(p, L, zs, y, r=.15):
    for z in zs:
        x, a, b = onside(L, z, y)
        for sg in (1, -1):
            p.port(sg*(x+.01), y, z, sg*(pi/2-a), r)


def anchor(p, L, z, y, size=1.0):
    """Her stockless bowers, hove up into their hawse pipes."""
    x, a, b = onside(L, z, y)
    for sg in (1, -1):
        with p.at(T(sg*x, y, z) @ RY(sg*(pi/2-a)) @ RX(-(-b)) @ Matrix.Scale(size, 4)):
            p.lathe([(.62, -.25), (.66, .02), (.58, .14), (.42, .1), (.38, -.25)], 0, .55, 0, 'z', 18, 'grey')
            p.beam((0, .6, .16), (0, -1.05, .3), .26, .24, 'dark')
            p.side([(.1, -1.35), (.62, -1.3), (.62, -.95), (.1, -.85)], 1.35, 0, mat='dark')
            for q in (-1, 1):
                p.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .42) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


# ---- flight deck ----------------------------------------------------------------------
def rect_less(x0, x1, z0, z1, wells):
    """The rectangle less the lifts' wells on her centreline, as rectangles."""
    out = []; z = z0
    for (c, hw, hd) in sorted(wells):
        out += [(x0, x1, z, c-hd), (x0, -hw, c-hd, c+hd), (hw, x1, c-hd, c+hd)]; z = c+hd
    return out+[(x0, x1, z, z1)]


def flight_deck(p, FD, z0, z1, hw, wells, wall, lip=.5, aft=.35):
    """Her flight deck: the plate the game takes up and lays its own runway over, its
    edge, its underside with beams and girders, and the round of its ends.
    wall = (half-breadth, z0, z1) of the hangar it stands on."""
    for a, b, c, d in rect_less(-hw, hw, z0, z1, wells):
        n = max(1, round((d-c)/12)); V, F = [], []
        for i in range(n+1): V += [(a, FD, lerp(c, d, i/n)), (b, FD, lerp(c, d, i/n))]
        p.add(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], 'flight')
    U = FD-.5
    for a, b, c, d in rect_less(-hw+.02, hw-.02, z0+.02, z1-.02, [(c, w+.35, e+.35) for c, w, e in wells]):
        p.add([(a, U, c), (b, U, c), (b, U, d), (a, U, d)], [(0, 1, 2, 3)], 'dark')
    # the edge: a skirt under her planking, with the waterway's half round along its top
    for sg in (1, -1):
        p.slab(sg*(hw-.06), sg*hw, U-.18, FD+.0, z0, z1, 'grey')
        p.slab(sg*(hw-.02), sg*(hw+.14), U-.18, U-.1, z0, z1, 'grey')
        p.tube([(sg*(hw+.03), FD-.05, z0), (sg*(hw+.03), FD-.05, z1)], .06, 5, 'grey')
        # tie-down cleats' line and drains
        z = z0+3
        while z < z1-2: p.slab(sg*hw, sg*(hw+.05), FD-.36, FD-.2, z, z+.35, 'dark'); z += 6
    # the ends: rolled down
    for z, d, r in ((z1, 1, lip), (z0, -1, aft)):
        n = 6; V = []
        for i in range(n+1):
            a = pi/2*i/n; V += [(-hw, FD-r+r*math.cos(a), z+d*r*math.sin(a)), (hw, FD-r+r*math.cos(a), z+d*r*math.sin(a))]
        V += [(-hw, U-.45, z+d*r), (hw, U-.45, z+d*r), (-hw, U-.45, z-d*.1), (hw, U-.45, z-d*.1)]; m = len(V)//2
        F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]
        p.add(V, F if d > 0 else [f[::-1] for f in F], 'grey')
        for q in (0, 1): c = [2*i+q for i in range(m)]; p.add(V, [tuple(c) if (q == 0) == (d > 0) else tuple(c[::-1])], 'grey')
        k = -hw+1.2
        while k < hw-1: p.slab(k, k+.5, FD-r*.75, FD-r*.6, z+d*(r-.02), z+d*(r+.03), 'dark'); k += 3.1
    # beams across her under the overhangs, and out to her deck edge abreast the hangar
    w, a, b = wall; z = z0+1.4
    while z < z1-1:
        if a < z < b:
            for sg in (1, -1):
                q = [(sg*(w-.05), U), (sg*(hw-.1), U), (sg*(hw-.1), U-.22), (sg*(w-.05), U-1.45)]
                p.front(q, .07, z, mat='grey')
        else: p.slab(-hw+.1, hw-.1, U-.42, U, z-.05, z+.05, 'grey'); p.slab(-hw+.4, hw-.4, U-.45, U-.41, z-.16, z+.16, 'grey')
        z += 3.05
    for zz0, zz1 in ((z0+.4, a), (b, z1-.4)):
        for x in (-8.2, -3.0, 3.0, 8.2): p.slab(x-.07, x+.07, U-.8, U, zz0, zz1, 'grey'); p.slab(x-.2, x+.2, U-.84, U-.8, zz0, zz1, 'grey')


def pillar(p, x, z, y0, y1, r=.2):
    p.lathe([(r*1.7, y0), (r*1.7, y0+.08), (r, y0+.3), (r, y1-.3), (r*1.7, y1-.08), (r*1.7, y1)], x, 0, z, 'y', 10, 'grey')


def brace(p, x0, z0, x1, z1, y0, y1, r=.07):
    p.rod((x0, y0, z0), (x1, y1, z1), r, 6, 'grey'); p.rod((x0, y1, z0), (x1, y0, z1), r, 6, 'grey')


# ---- galleries ---------------------------------------------------------------------------
def catwalk(p, sg, z0, z1, x0, w, y, gaps=(), h=1.05, screen=False):
    """The walk outboard of her flight deck's edge: grating, coaming, its rail, brackets
    under it. gaps [(z0, z1)] are where a tub or her island breaks the outer rail."""
    x1 = x0+w
    p.slab(sg*x0, sg*x1, y-.05, y, z0, z1, 'dark'); p.slab(sg*(x1-.05), sg*x1, y-.16, y+.1, z0, z1, 'grey')
    z = z0+.7
    while z < z1:
        p.front([(sg*(x0-.1), y-.05), (sg*(x1-.03), y-.05), (sg*(x1-.03), y-.14), (sg*(x0-.1), y-.75)], .05, z, mat='grey'); z += 3.05
    runs = []; a = z0
    for g0, g1 in sorted(gaps):
        if g0 > a+.4: runs.append((a, g0))
        a = max(a, g1)
    if z1 > a+.4: runs.append((a, z1))
    for a, b in runs:
        if screen: p.slab(sg*(x1-.04), sg*x1, y+.1, y+h, a, b, 'grey')
        else: p.rail([(sg*(x1-.03), y+.1, a), (sg*(x1-.03), y+.1, b)], h-.1, 3, 2.2)


def step_up(p, sg, z, x, y, FD):
    """The short ladder from a gallery up to her flight deck's edge."""
    p.rungs(sg*(x+.06), y, FD-.05, z, 'x+' if sg > 0 else 'x-', .5, .28, .1)


def gun_tub(p, sg, z, x, y, r, side, FD, foot=1.7, ready=True):
    """A tub outside her deck edge, on a cone of plating back to her side at half-breadth `side`."""
    p.tub(sg*x, y, z, r, 1.02, n=20 if r > 1.7 else 14, ribs=10 if r > 1.7 else 7)
    n = 12; V = []
    for i in range(n+1):
        a = -pi/2+pi*i/n; V.append((sg*(x+r*.98*math.cos(a)), y-.1, z+r*.98*math.sin(a)))
    for i in range(n+1):
        a = -pi/2+pi*i/n; V.append((sg*(side+.15*math.cos(a)), y-.1-foot, z+r*.55*math.sin(a)))
    F = [(i, i+1, n+2+i, n+1+i) for i in range(n)]
    p.add(V, F if sg < 0 else [f[::-1] for f in F], 'grey')
    for q in (0, n): p.add([V[q], V[n+1+q], (sg*(side-.1), y-.1, V[q][2]), (sg*(side-.1), y-.1-foot, V[n+1+q][2])], [(0, 1, 3, 2) if (q == 0) == (sg > 0) else (2, 3, 1, 0)], 'grey')
    if ready and r > 1.7:
        for i in range(9):       # clips of ready rounds in their racks round the shield
            a = D(-64+16*i); p.locker(sg*(x+(r-.2)*math.cos(a)), y+.25, z+(r-.2)*math.sin(a), .4, .42, .16, yaw=(pi/2-a) if sg > 0 else (pi/2+a)+0, mat='dark')
    elif ready: p.locker(sg*(x-.45), y, z+r-.42, .5, .55, .3, mat='grey')


def raft_row(p, sg, x, y, zs):
    """Carley floats hung on edge outside a gallery, on their skids."""
    for z in zs:
        p.raft(sg*(x+.26), y, z, 1.45, 2.75, .2, RZ(sg*(pi/2-.12)))
        for q in (-.8, .8): p.beam((sg*(x-.02), y+.75, z+q), (sg*(x+.06), y-.85, z+q), .07, .07, 'grey')


def sponson(p, sg, side, w, y, z0, z1, deep=2.1, cut=2.0, rail=True, gaps=()):
    """A platform on her side: deck, its raking underside with triangular ends. side(z): her half-breadth."""
    s0, s1 = side(z0), side(z1); X = max(s0, s1)+w
    n = 6; zs = [lerp(z0, z1, i/n) for i in range(n+1)]
    V = []
    for i, z in enumerate(zs):
        e = 0 if 0 < i < n else 1
        zz = z+(cut if i == 0 else -cut if i == n else 0)
        V += [(sg*(side(z)-.2), y, z), (sg*X, y, z), (sg*X, y-.3, z), (sg*(side(zz)-.2), y-deep, zz)]
    F = []
    for i in range(n):
        a, b = i*4, i*4+4
        F += [(a, b, b+1, a+1), (a+1, b+1, b+2, a+2), (a+2, b+2, b+3, a+3)]
    F += [(0, 1, 2, 3), (n*4+3, n*4+2, n*4+1, n*4)]
    if sg < 0: F = [f[::-1] for f in F]
    p.add(V, F, 'grey')
    for i in range(1, n): p.beam((sg*(X+.0), y-.3, zs[i]), (sg*(side(zs[i])-.1), y-deep, zs[i]), .06, .1, 'grey')
    if rail:
        a = z0+.05
        for g0, g1 in list(gaps)+[(z1-.05, z1)]:
            if g0 > a: p.rail([(sg*(X-.05), y, a), (sg*(X-.05), y, g0)], 1.0, 3, 1.8)
            a = g1
        for z in (z0+.05, z1-.05): p.rail([(sg*(side(z)+.1), y, z), (sg*(X-.05), y, z)], 1.0, 3, 1.4)
    return X


# ---- aloft ------------------------------------------------------------------------------------
def lattice(p, x, z, y0, y1, w0, w1, d0=None, d1=None, bays=5, r=.07):
    """A four-legged lattice mast, square or w x d in plan."""
    d0 = d0 or w0; d1 = d1 or w1
    c = lambda t, a, b: (x+a*lerp(w0, w1, t)/2, lerp(y0, y1, t), z+b*lerp(d0, d1, t)/2)
    K = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for a, b in K: p.tube([c(0, a, b), c(1, a, b)], r, 6, 'grey')
    for i in range(bays):
        t0, t1 = i/bays, (i+1)/bays
        for k in range(4):
            A, B = K[k], K[(k+1) % 4]
            p.rod(c(t1, *A), c(t1, *B), r*.6, 4, 'grey'); p.rod(c(t0, *A), c(t1, *B), r*.5, 4, 'grey'); p.rod(c(t0, *B), c(t1, *A), r*.5, 4, 'grey')


def band(p, ring, y, r=.05):
    p.tube([(a, y, b) for a, b in ring], r, 4, 'grey', closed=True)


def platform(p, x, y, z, r, h=1.0, n=14, mat='grey'):
    p.lathe([(0, -.08), (r, -.08), (r, 0), (0, 0)], x, y, z, 'y', n, mat)
    p.rail([(x+(r-.04)*math.cos(2*pi*i/n), y, z+(r-.04)*math.sin(2*pi*i/n)) for i in range(n)], h, 2, 1.6, closed=True)


def yard(p, x, y, z, half, r=.07):
    p.tube([(x-half, y, z), (x-half*.4, y, z), (x+half*.4, y, z), (x+half, y, z)], r, 6, 'grey')
    for q in (-1, 1):
        p.tube([(x+q*half*.92, y-.35, z), (x+q*half*.5, y-.45, z), (x+q*.2, y-.35, z)], .015, 3, 'rail')
        for k in (.35, .55, .75, .95): p.rod((x+q*half*k, y, z), (x+q*half*k, y-.42, z), .014, 3, 'rail')
        p.lathe([(.09, 0), (.09, .2), (0, .25)], x+q*half*.97, y+.06, z, 'y', 8, 'glass')
        p.lathe([(.12, -.03), (.12, .03), (0, .05)], x+q*half*.97, y+.05, z, 'y', 8, 'grey')


def radar_sc(p, x, y, z, yaw=0, w=4.57, h=1.37):
    """SC-2: a 15 ft by 4 ft 6 in bedspring of dipoles before a mesh, its IFF array on top."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.28, 0), (.28, .3), (.14, .4), (.14, .9), (0, .9)], ax='y', seg=10, mat='grey')
        y0 = .75
        for yy in (y0, y0+h/2, y0+h): p.beam((-w/2, yy, -.12), (w/2, yy, -.12), .06, .06, 'grey')
        for i in range(9): xx = lerp(-w/2, w/2, i/8); p.beam((xx, y0, -.12), (xx, y0+h, -.12), .04, .04, 'grey')
        for i in range(17): xx = lerp(-w/2, w/2, i/16); p.rod((xx, y0, -.1), (xx, y0+h, -.1), .009, 3, 'rail')
        for j in range(7): yy = lerp(y0, y0+h, j/6); p.rod((-w/2, yy, -.1), (w/2, yy, -.1), .009, 3, 'rail')
        for i in range(8):
            for j in range(2):
                xx = lerp(-w/2, w/2, (i+.5)/8); yy = lerp(y0, y0+h, (j+.5)/2); p.rod((xx, yy, -.12), (xx, yy, .26), .02, 4, 'grey'); p.rod((xx, yy-.24, .26), (xx, yy+.24, .26), .025, 4, 'dark')
        for i in range(6): xx = lerp(-w/2+.6, w/2-.6, i/5); p.rod((xx, y0+h, -.12), (xx, y0+h+.45, .02), .015, 3, 'grey')
        p.beam((-w/2+.6, y0+h+.45, .02), (w/2-.6, y0+h+.45, .02), .04, .04, 'grey')
        for q in (-1, 1): p.beam((0, .5, 0), (q*w*.32, y0+.1, -.14), .05, .05, 'grey'); p.beam((0, .85, 0), (q*w*.25, y0+h-.1, -.14), .04, .04, 'grey')


def radar_sg(p, x, y, z, yaw=0):
    """SG: a cut paraboloid, 4 ft by 15 in, and its horn."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.26, 0), (.26, .42), (.16, .5), (.16, .7), (0, .7)], ax='y', seg=12, mat='grey')
        n, m = 10, 4; V = []
        for i in range(n+1):
            for j in range(m+1): a = lerp(-.61, .61, i/n); b = lerp(-.19, .19, j/m); V.append((a, .92+b, -.28+(a*a+b*b)*.62))
        F = [(i*(m+1)+j, (i+1)*(m+1)+j, (i+1)*(m+1)+j+1, i*(m+1)+j+1) for i in range(n) for j in range(m)]
        k = len(V); p.add(V+[(a, b, c-.03) for a, b, c in V], F+[tuple(q+k for q in f[::-1]) for f in F], 'grey')
        p.tube([(0, .7, 0), (0, .72, .22), (0, .84, .34)], .03, 5, 'grey'); p.cube(.14, .1, .1, 0, .9, .3, 'dark'); p.beam((0, .7, 0), (0, .9, -.3), .1, .06, 'grey')


def radar_ye(p, x, y, z):
    """YE homing beacon: a drum of eight reflectors."""
    p.lathe([(.12, 0), (.12, .35), (0, .35)], x, y, z, 'y', 8, 'grey')
    for i in range(8):
        a = 2*pi*i/8
        with p.at(T(x, y+.62, z) @ RY(a)): p.cube(.32, .55, .03, 0, 0, .34, 'grey'); p.rod((0, 0, 0), (0, 0, .34), .015, 3, 'grey')
    for yy in (.35, .9): p.ring(.4, .02, x, y+yy, z, 'y', 16, 4, 'grey')


def director(p, x, y, z, yaw=0):
    """Mk 51 director: its stand, handlebars and Mk 14 sight."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .05), (.12, .12), (.1, .95), (.16, 1.0), (.16, 1.1), (0, 1.1)], ax='y', seg=10, mat='grey')
        p.box(.36, .3, .42, 0, 1.28, .05, .03, 'grey'); p.box(.2, .18, .2, 0, 1.52, .08, .02, 'dark')
        for q in (-1, 1): p.tube([(q*.15, 1.28, -.1), (q*.26, 1.3, -.45), (q*.26, 1.42, -.6)], .02, 4, 'dark')


def whip(p, x, y, z, h, r=.05):
    """A wireless mast at her deck edge, hinged at its foot."""
    p.cube(.4, .3, .4, x, y+.1, z, 'grey'); p.lathe([(r*1.5, .2), (r, h*.5), (r*.6, h), (0, h)], x, y, z, 'y', 6, 'grey')
    p.cube(.5, .03, .03, x, y+h*.93, z, 'rail')


def crane(p, x, y, z, yaw, L=9.0, h=4.6, elev=.75):
    """A boat and aircraft derrick: A-frame, boom, its topping lift and hook."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.5, 0), (.5, .1), (.34, .25), (.34, .6), (0, .6)], ax='y', seg=12, mat='grey')
        for q in (-1, 1): p.tube([(q*.9, 0, -1.5), (0, h, 0)], .07, 6, 'grey')
        p.tube([(0, .4, 0), (0, h, 0)], .1, 6, 'grey')
        e = Vector((0, .5+L*math.sin(elev), .3+L*math.cos(elev))); s_ = Vector((0, .5, .3))
        for q in (-1, 1): p.tube([(q*.2, .5, .3), (q*.14, *((s_+(e-s_)*.5))[1:]), (q*.05, e.y, e.z)], .06, 5, 'grey')
        for i in range(1, 9): c = s_+(e-s_)*(i/9); p.rod((-.17+.012*i, c.y, c.z), (.17-.012*i, c.y, c.z), .03, 4, 'grey')
        for q in (-.05, .05): p.rod((q, h, 0), (q, e.y, e.z), .015, 3, 'dark')
        p.cube(.16, .3, .22, 0, e.y, e.z, 'dark'); p.rod((0, e.y, e.z), (0, e.y-2.6, e.z), .015, 3, 'dark'); p.lathe([(0, 0), (.12, .06), (.12, .3), (0, .4)], 0, e.y-3.0, e.z, 'y', 8, 'dark')
        p.box(1.0, .8, .8, 0, .4, -.9, .04, 'grey'); p.cyl(.26, .8, 0, .9, -.9, 'x', 12, .01, 'dark')


def uptake(p, sg, x, y0, z, FD, w=1.0, d=1.6):
    """One of her smoke pipes: out of her side under the gallery, up past the deck edge and turned out."""
    pts = [(x-1.2, y0), (x, y0+.5), (x+.25, FD-.5), (x+.45, FD+.15), (x+.95, FD+.6)]
    r = []
    for i, (a, b) in enumerate(pts):
        a0, b0 = pts[max(0, i-1)]; a1, b1 = pts[min(len(pts)-1, i+1)]; l = math.hypot(a1-a0, b1-b0); nx, ny = -(b1-b0)/l, (a1-a0)/l
        ring = []
        for k in range(16):
            t = 2*pi*k/16; c, s_ = math.cos(t), math.sin(t); c = math.copysign(abs(c)**.6, c); s_ = math.copysign(abs(s_)**.6, s_)
            ring.append((sg*(a+nx*c*w/2), b+ny*c*w/2, z+s_*d/2))
        r.append(ring)
    p.loft(r[:-1]+[r[-1]], 'grey', caps=False)
    # inside of it, black, and the rim
    c = Vector(sum((Vector(q) for q in r[-1]), Vector((0, 0, 0)))/16)
    inn = [tuple(c+(Vector(q)-c)*.86) for q in r[-1]]; c2 = Vector(sum((Vector(q) for q in r[-2]), Vector((0, 0, 0)))/16); deep = [tuple(c2+(Vector(q)-c2)*.8) for q in r[-2]]
    p.loft([r[-1], inn], 'grey', caps=False); p.loft([inn, deep], 'black', caps=False); p.add(deep, [tuple(range(16))], 'black')
    for k in (1, 2, 3): p.tube([tuple(Vector(q)) for q in r[k]], .04, 4, 'grey', closed=True)


def guns_at(parts, kinds, seats):
    """Each mounting as two pieces, `<name>` and `<name>_Guns`, turned to its rest and stood
    on its seat. seats: [(kind, name, x, y, z, rest)]. Drawn once a kind and copied."""
    made = {}
    for kind, name, x, y, z, rest in seats:
        if kind not in made:
            b, g = P(kind), P(kind+'_g'); fn = kinds[kind][0]; tr = fn(b, g); turn_out(b); turn_out(g); made[kind] = (b, g, tr)
        b, g, _ = made[kind]
        for src, nm in ((b, name), (g, name+'_Guns')):
            q = P(nm); M = T(x, y, z) @ RY(rest); q.V = [tuple(M @ Vector(v)) for v in src.V]; q.F = src.F; q.M = src.M; q.mats = src.mats
            q.solid = True; parts.append(q)
    return {k: v[2] for k, v in made.items()}


def rudder(p, le, te, thick, x=0.0, mat='hull', n=9):
    """A rudder blade: a streamlined section between her leading and after edges, each a list
    of (y, z) from the heel up. She hangs by her stock; the stock's boss is the hull's."""
    a, b = table([(y, z) for y, z in le]), table([(y, z) for y, z in te]); y0, y1 = le[0][0], le[-1][0]
    prof = [(t, 1.4845*math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.5075*t**4) for t in (0, .02, .06, .13, .24, .4, .6, .8, .95, 1)]
    rings = []
    for i in range(n+1):
        y = lerp(y0, y1, i/n); f, r = a(y), b(y); c = f-r; w = thick*(.82+.18*i/n)
        half = [(w*k, f-c*t) for t, k in prof]
        rings.append([(x+h, y, z) for h, z in half]+[(x-h, y, z) for h, z in reversed(half[1:-1])])
    p.loft(rings, mat)
