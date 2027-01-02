"""The Cesare Borgia's own guns as the owner's pictures of her have them: her 152 mm triple, and her 75 mm in a round house and behind a tall
shield open at its back. Plain plate. Foot at the origin, laid along +Z; outer shapes for a game."""
from regia import *
import regia as rg


def flat(b, pts, out, mat='grey'):
    """One flat plate by its corners, facing away from the place `out`."""
    v = [Vector(q) for q in pts]; n = (v[1]-v[0]).cross(v[2]-v[0]); c = sum(v, Vector())/len(v)
    b.add([tuple(q) for q in (v if n.dot(c-Vector(out)) > 0 else v[::-1])], [tuple(range(len(v)))], mat)


def strip(b, x, w, L, out, mat='dark', m=8):
    """A strip of leather up the middle of a face and over its edge, let into a slot: `L` its (y, z), `out` how far it bulges."""
    k = len(L); V = []
    for i, (y, z) in enumerate(L):
        a, c = L[max(0, i-1)], L[min(k-1, i+1)]; dy, dz = c[0]-a[0], c[1]-a[1]; l = math.hypot(dy, dz); ny, nz = -dz/l, dy/l
        for j in range(m+1): u = 2*j/m-1; o = .012+out[i]*(1-abs(u)**2.4); V.append((x+u*w, y+ny*o, z+nz*o))
    f = [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j) for i in range(k-1) for j in range(m)]; a, c, d = (Vector(V[q]) for q in f[0][:3]); up = (c-a).cross(d-a).z > 0
    b.add(V, f if up else [q[::-1] for q in f], mat)


def turret152b(b, g):
    """Three 152 mm in a house of flat plates: an upright-sided wedge, its roof rising to a crest and falling away aft; a doorway and a square box for the rangefinder either side, a sight on her starboard roof."""
    ty, tz = 1.06, 1.1; GX = (-.97, 0, .97); O = (0, .9, -1.2)
    F = [(1.74, .03, 2.98), (2.24, .03, -1.4), (2.34, .03, -3.95), (2.02, .03, -4.35), (1.5, .03, -4.6), (.8, .03, -4.77)]; H = [(1.56, 1.62, 2.34), (2.14, 2.16, -1.4), (2.22, 1.84, -3.9), (1.93, 1.79, -4.26), (1.43, 1.76, -4.49), (.76, 1.74, -4.65)]; mx = lambda v: (-v[0], v[1], v[2])
    for s in (0, 1):
        q = (lambda v: v) if s == 0 else mx
        for i in range(len(F)-1): flat(b, [q(F[i]), q(F[i+1]), q(H[i+1]), q(H[i])], O)
    flat(b, [F[0], H[0], mx(H[0]), mx(F[0])], O); flat(b, [F[-1], H[-1], mx(H[-1]), mx(F[-1])], O); flat(b, [H[0], H[1], mx(H[1]), mx(H[0])], O); flat(b, H[1:]+[mx(v) for v in H[:0:-1]], O); flat(b, F+[mx(v) for v in F[::-1]], O, 'dark')
    b.tube([H[1], mx(H[1])], .018, 4, 'grey')
    for x in GX: strip(b, x, .25, [(.5, 2.79), (.62, 2.74), (.9, 2.63), (1.2, 2.51), (1.5, 2.39), (1.615, 2.33), (1.67, 2.2), (1.76, 1.5)], [.0, .05, .1, .1, .06, .03, .02, .0], 'black')
    for q in (-1, 1):
        # the doorway, dark, and abaft it the box: its fore face open, its roof falling outboard, its after corner cut away
        b.box(.05, 1.16, .5, q*2.235, .98, -1.95, .02, 'dark')
        I = [(2.2, 0), (2.28, 0)]; lo, z0, z1, z2 = .02, -2.3, -4.1, -4.45
        bx = [(2.2, z0), (3.3, z0), (3.05, z1), (2.8, z2), (1.9, z2)]; top = [1.88, 1.52, 1.47, 1.66, 1.74]; V = [(q*x, lo, z) for x, z in bx]+[(q*x, t, z) for (x, z), t in zip(bx, top)]; c = (q*2.6, .8, -3.3)
        for i in range(1, 4): flat(b, [V[i], V[i+1], V[i+6], V[i+5]], c)
        flat(b, V[5:], c); flat(b, V[:5], c); flat(b, [V[0], V[1], V[6], V[5]], c)
        b.cube(.74, 1.12, .04, q*2.78, .82, z0+.01, 'dark'); b.cube(.3, .56, .03, q*2.95, .9, z0+.035, 'black'); b.cube(.2, .4, .02, q*2.95, .92, z0+.055, 'glass'); b.beam((q*3.2, lo, z0+.03), (q*3.2, 1.54, z0+.03), .09, .07, 'grey')

    b.lathe([(.36, -.08), (.36, .1), (0, .1)], -1.28, 1.98, -1.75, 'y', 24, 'grey'); b.box(1.2, .5, .85, -1.28, 2.32, -1.8, .15, 'grey')
    for e in (-.24, .24): b.cube(.24, .13, .03, -1.28+e*1.15, 2.33, -1.37, 'black')
    b.door(0, .2, -4.9, 'z-', .6, 1.2)
    for x in GX: g.lathe([(0, 1.1), (.15, 1.1), (.15, 1.5), (.145, 3.9), (.125, 5.6), (.108, 6.7), (.105, 7.0), (.117, 7.08), (.117, 7.2), (.075, 7.2), (.073, 7.05), (.073, 6.7), (0, 6.7)], x, ty, tz, 'z', 22, 'grey'); g.lathe([(0, .6), (.21, .6), (.21, 1.3), (.15, 1.42)], x, ty, tz, 'z', 18, 'dark')
    return ty, tz


def house75b(b, g):
    """A 75 mm in a round house: its wall leans out behind and in before, its rim high behind and low before, a shallow cone of plate over it, the gun's leather boot laid from the peak down the front of it; a hooded sight either side of the barrel."""
    ty, tz = 1.2, -.1; N = 48; A_ = [2*pi*i/N for i in range(N)]; c_ = lambda a: math.cos(a)
    rim = lambda a: 1.3+(.38*c_(a)**2 if c_(a) < 0 else -.2*c_(a)**1.4); foot = [(1.58*math.sin(a), 0, .1+(1.75*c_(a) if c_(a) > 0 else 1.95*c_(a))) for a in A_]; head = [(1.54*math.sin(a), rim(a), .1+(1.45*c_(a) if c_(a) > 0 else 2.5*c_(a))) for a in A_]
    V = foot+head; b.add(V, [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], 'grey'); pk = (0, 2.0, -.75)
    mid = [tuple(lerp(p, q, .5)+(.05 if k == 1 else 0) for k, (p, q) in enumerate(zip(v, pk))) for v in head]; b.add(head+mid+[pk], [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)]+[(N+i, N+(i+1) % N, 2*N) for i in range(N)], 'grey')
    b.add([(x*1.01, 0, z) for x, _, z in foot], [tuple(range(N))[::-1]], 'dark')
    h0, m0 = head[0], mid[0]; L = [(h0[1]-.22, h0[2]+.06), (h0[1], h0[2])]+[(lerp(h0[1], m0[1], t), lerp(h0[2], m0[2], t)) for t in (.35, .7, 1)]+[(lerp(m0[1], pk[1], t), lerp(m0[2], pk[2], t)) for t in (.5, .96)]
    strip(b, 0, .38, L, [.05, .24, .24, .2, .16, .1, .03], 'black')
    for q in (-1, 1):
        with b.at(RY(q*.5) @ T(0, .98, 1.3)):                                                                       # its hood: a square frame stood on the slope, a dark glass in it, a pale lamp under
            b.box(.46, .42, .42, 0, .0, -.06, .05, 'grey', RX(-.2)); b.cube(.28, .26, .03, 0, .02, .16, 'black', RX(-.2)); b.cube(.16, .16, .02, 0, .02, .182, 'glass', RX(-.2)); b.box(.24, .16, .12, 0, -.32, .18, .02, 'canvas')
    g.lathe([(0, 1.0), (.1, 1.0), (.1, 1.75), (.078, 1.8), (.062, 2.85), (.07, 2.9), (.07, 3.1), (.038, 3.1), (.037, 2.9), (0, 2.9)], 0, ty, tz, 'z', 16, 'grey'); g.lathe([(0, .7), (.2, .7), (.17, 1.35), (.11, 1.6)], 0, ty, tz, 'z', 16, 'dark')
    return ty, tz


def tubes4b(b, g):
    """Four 533 mm tubes side by side: long spoons drawn to a point, plank walks between them, the layers' post and two saddles on top, on a low turntable with a curved bar out of either side."""
    h, d, r = .98, .7, .315; X = [(i-1.5)*d for i in range(4)]
    b.lathe([(0, 0), (1.15, 0), (1.15, .1), (.95, .14), (.95, .42), (0, .42)], ax='y', seg=40, mat='grey'); b.box(2.9, .2, 3.0, 0, .52, .1, .05, 'grey'); [b.box(3.0, .34, .2, 0, .76, z, .03, 'grey') for z in (-1.3, 0, 1.25)]
    for q in (-1, 1): b.tube([(q*(1.5+.55*math.sin(pi*t)), .22, lerp(-1.5, 1.5, t)) for t in [i/12 for i in range(13)]], .13, 8, 'grey'); [b.beam((q*1.2, .3, e), (q*1.9, .24, e), .2, .12, 'grey') for e in (-.7, .7)]
    for x in X:
        b.lathe([(0, -4.0), (.14, -3.98), (.27, -3.9), (.35, -3.84), (.35, -3.68), (r, -3.66), (r, -1.3), (.332, -1.28), (.332, -1.14), (r, -1.12), (r, .7), (.34, .72), (.34, .95), (r, .97), (r, 1.9), (.29, 1.9), (.285, 1.2), (0, 1.2)], x, h, 0, 'z', 22, 'grey'); b.lathe([(.283, 1.25), (0, 1.26)], x, h, 0, 'z', 18, 'black')
        N, m = 9, 8; V = []; F = []; M = 2*(m+1)
        for k in range(N+1):
            t = k/N; z = 1.88+2.3*t; w = r*(1-.72*t**1.7); A = lerp(pi*.99, pi*.3, t**.6)
            for rr_ in (0, .022): V += [(x+(w-rr_)*math.sin(a), h+(r*.5*t*t)+(r*(1-.5*t*t)-rr_)*math.cos(a), z) for a in [lerp(-A, A, j/m) for j in range(m+1)]]
        for k in range(N):
            for j in range(m): F += [(k*M+j, (k+1)*M+j, (k+1)*M+j+1, k*M+j+1), (k*M+m+1+j, k*M+m+2+j, (k+1)*M+m+2+j, (k+1)*M+m+1+j)]
            F += [(k*M, k*M+m+1, (k+1)*M+m+1, (k+1)*M), (k*M+m, (k+1)*M+m, (k+1)*M+2*m+1, k*M+2*m+1)]
        b.add(V, F+[(N*M+j, N*M+m+1+j, N*M+m+2+j, N*M+j+1) for j in range(m)], 'grey')
        b.handwheel(.16, x, h, -4.06, ax='z', mat='dark', knob=False); b.lathe([(0, -3.4), (.08, -3.38), (.1, -3.3), (.1, -2.2), (0, -2.14)], x, h+.42, 0, 'z', 12, 'grey'); [b.cube(.16, .12, .06, x, h+.33, z, 'grey') for z in (-3.1, -2.5)]; b.box(.16, .1, .2, x, h+.33, -3.7, .02, 'dark')
    for x in (-d, 0, d): b.cube(.24, .03, 1.5, x, h+.24, -1.95, 'wood'); b.cube(.24, .03, .85, x, h+.24, 1.5, 'wood'); [b.cube(.3, .05, .06, x, h+.21, z, 'grey') for z in (-2.5, -1.5, 1.2, 1.8)]
    for z in (-1.2, -2.3): b.beam((-1.45, h+.36, z), (1.45, h+.36, z), .09, .05, 'dark')
    b.box(.34, .2, .5, .7, h+.4, .6, .03, 'grey'); b.box(2.5, .1, .16, 0, h+.38, .82, .02, 'grey'); b.lathe([(.06, 0), (.06, 1.1), (.09, 1.14), (.09, 1.3), (0, 1.32)], -1.05, h+.3, .82, 'y', 10, 'grey'); [b.ring(.11, .025, x, h+.62, .7, 'z', 14, 5, 'brass') for x in (-.9, -.3, .3, .9)]
    for x in (-1.2, 1.1): b.lathe([(.05, 0), (.05, .4), (.17, .44), (.15, .5), (0, .5)], x, h+.28, -.25, 'y', 14, 'grey'); b.tube([(x-.16, h+.78, -.42), (x-.16, h+1.02, -.46), (x+.16, h+1.02, -.46), (x+.16, h+.78, -.42)], .025, 5, 'grey')
    return h, 0.0


def leaf(b, pts, mat='grey', t=.035):
    "a flat plate given by its corners, both faces of it and its own thickness apart"
    u, v = Vector(pts[1])-Vector(pts[0]), Vector(pts[2])-Vector(pts[0]); n = u.cross(v).normalized()*(t/2); k = len(pts); b.add([tuple(Vector(q)+n) for q in pts]+[tuple(Vector(q)-n) for q in pts], [tuple(range(k)), tuple(range(k, 2*k))[::-1]]+[(i, k+i, k+(i+1) % k, (i+1) % k) for i in range(k)], mat)


def shield75b(b, g):
    """The same gun behind a tall shield: two cheeks like sentry boxes with a glazed window in each leaning face, a deep notch between them for the barrel, open behind."""
    ty, tz = 1.5, .05
    b.lathe([(0, 0), (.95, 0), (.95, .07), (.86, .12), (.7, .16), (.62, .6), (0, .6)], ax='y', seg=32, mat='grey'); b.bolts(16, .88, 0, .09, 0, r=.022)
    for q in (-1, 1):
        # the low front plate, the cheek's leaning face with its window, the notch's wall, the side, the sloping roof
        a = lambda x, y, z: (q*x, y, z)
        leaf(b, [a(0, .28, 1.12), a(1.12, .28, 1.0), a(1.08, 1.12, .94), a(0, 1.12, 1.08)]); leaf(b, [a(0, 1.12, 1.08), a(.24, 1.12, 1.04), a(.24, 1.3, .2), a(0, 1.3, .2)])
        x0, x1 = .24, 1.08; f = lambda u, v: a(lerp(x0, x1, u), lerp(1.12, 2.12, v), lerp(lerp(1.04, .94, u), .56, v)); w0, w1, h0, h1 = .24, .74, .16, .82
        for c in ([(0, 0), (1, 0), (1, h0), (0, h0)], [(0, h1), (1, h1), (1, 1), (0, 1)], [(0, h0), (w0, h0), (w0, h1), (0, h1)], [(w1, h0), (1, h0), (1, h1), (w1, h1)]): leaf(b, [f(*p) for p in c])
        b.tube([f(u, v) for u, v in ((w0, h0), (w1, h0), (w1, h1), (w0, h1))], .03, 5, 'grey', closed=True); flat(b, [tuple(p+d for p, d in zip(f(u, v), (0, -.02, -.1))) for u, v in ((w0, h0), (w1, h0), (w1, h1), (w0, h1))], (0, 1.4, -1), 'black'); b.cube(.16, .2, .06, q*.7, 1.62, .66, 'glass')
        leaf(b, [a(.24, 1.12, 1.04), a(.24, 2.12, .56), a(.24, 2.16, -.35), a(.24, 1.28, -.35)]); leaf(b, [a(1.12, .28, 1.0), a(1.08, 1.12, .94), a(1.06, 2.12, .56), a(1.06, 2.16, -.35), a(1.12, 1.2, -1.05), a(1.14, .28, -1.05)])
        leaf(b, [a(.24, 2.12, .56), a(1.06, 2.12, .56), a(1.06, 2.16, -.35), a(.24, 2.16, -.35)]); leaf(b, [a(.24, 2.16, -.35), a(1.06, 2.16, -.35), a(1.1, 1.62, -.78), a(.5, 1.62, -.78)])
        b.box(.3, .05, .3, q*.66, .74, -.62, .02, 'dark'); b.beam((q*.5, .5, -.2), (q*.66, .72, -.62), .05, .08, 'grey'); b.side([(-.34, .55), (.36, .55), (.2, ty+.14), (-.2, ty+.14)], .06, q*.24, mat='grey'); b.handwheel(.14, q*.62, 1.1, .0, ax='z', mat='dark', knob=False)
    g.box(.36, .3, 1.1, 0, ty, tz-.05, .04, 'grey'); g.box(.28, .26, .3, 0, ty, tz-.7, .03, 'dark'); g.cyl(.06, .9, 0, ty+.2, tz+.5, 'z', 12, .01, 'grey')
    g.lathe([(0, .35), (.12, .35), (.12, 1.2), (.09, 1.3), (.065, 2.1), (.078, 2.14), (.078, 2.3), (.038, 2.3), (.037, 2.1), (0, 2.1)], 0, ty, tz, 'z', 16, 'grey'); return ty, tz


KINDS = {**rg.KINDS, 'tt4b': (tubes4b, 4), 't152b': (turret152b, 3), 's75h': (house75b, 1), 's75o': (shield75b, 1)}
