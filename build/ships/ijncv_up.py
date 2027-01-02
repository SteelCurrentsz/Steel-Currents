"""Steel Currents: Naval Battles. What the carriers drawn over the owner's pictures share (2 Jan 2027): the canvas screens spread at a flight deck's edge, lattice wireless masts, small railed
stages, the lamps an aeroplane lands by, boats on round davits, tubs bent round a light gun, a white director's tub, tapered pillars, trussed girders. Metres; x port, y up, z ahead."""
from common import *
from scharnhorst_up import at_, body, deck_, rail_, plate_ as _plate, solid
from kurfurst_up import eye, arc
from repulse_up import vent_, float_
S_ = (1, -1)
def plate_(p, q, *a, **k): _plate(p, [v for i, v in enumerate(q) if i == 0 or math.dist(v, q[i-1]) > 1e-3], *a, **k)
def sd(q, s): return q if s > 0 else [(-x, z) for x, z in q[::-1]]
def run(a, b, step): n = max(1, round(abs(b-a)/step)); return [lerp(a, b, i/n) for i in range(n+1)]
def smooth(q, n=5, closed=False):
    "an outline eased round its corners (Catmull and Rom)"
    m = len(q); o = []
    for i in range(m if closed else m-1):
        g = lambda k: q[k % m] if closed else q[max(0, min(m-1, k))]; a, b, c, d = g(i-1), g(i), g(i+1), g(i+2)
        for j in range(n): t = j/n; o.append(tuple(.5*((2*b[k])+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(2)))
    return o if closed else o+[q[-1]]
def scut_(F, L, s, z, v, r=.16):
    "a scuttle let into her curved side"
    x = L.half(z, v); a = math.atan2(-(L.half(z+.4, v)-L.half(z-.4, v)), .8); b = math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6)
    with F.at(T(s*(x+.005), v, z) @ RY(s*(pi/2+(-a if s > 0 else -a))) @ RX(b)): F.port(0, 0, 0, 'z+', r)


def awning(p, a, b, n, sag=.16, mat='canvas'):
    """A canvas screen between two lines: a = (inner end, inner end), b the same outboard; `n` bays, a bent rib between each. Points (x, y, z), ordered along her."""
    A0, A1, B0, B1 = map(Vector, (*a, *b)); m, k = max(1, n)*6, 7; V = []
    f = lambda t, u: A0.lerp(A1, t).lerp(B0.lerp(B1, t), u)-Vector((0, sag*4*u*(1-u)+(0 if n < 1 else sag*.45*abs(math.sin(pi*t*n))), 0))
    for d in (0, .03): V += [tuple(f(i/m, j/k)+Vector((0, d, 0))) for i in range(m+1) for j in range(k+1)]
    w = k+1; o = (m+1)*w; up = (B0-A0).cross(A1-A0).y > 0
    F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(m) for j in range(k)]; p.add(V, [f_[::-1] if up else f_ for f_ in F]+[tuple(q+o for q in (f_ if up else f_[::-1])) for f_ in F], mat)
    ring = [i*w for i in range(m+1)]+[m*w+j for j in range(1, k+1)]+[i*w+k for i in range(m-1, -1, -1)]+[j for j in range(k-1, 0, -1)]; has = {(q[i], q[(i+1) % 4]) for q in ([f_[::-1] if up else f_ for f_ in F]) for i in range(4)}; W = [(b, a, a+o, b+o) if (a, b) in has else (a, b, b+o, a+o) for a, b in zip(ring, ring[1:]+ring[:1])]; q = min(min(g) for g in p.F[-2*len(F):]); p.F += [tuple(q+i for i in w) for w in W]; p.M += [p.M[-1]]*len(W)      # its hems, so that it is a shut skin
    for i in range(n+1):
        t = i/n; c = [f(t, j/k)-Vector((0, .05, 0)) for j in range(k+1)]; p.tube([tuple(v) for v in c], .06, 6, 'grey')
    return f


def stage(p, s, E, z0, z1, y, w=1.15, rail=True):
    "a small railed stage hung outside her deck's edge"
    zs = run(z0, z1, 1.6); xi = lambda z: E(z)-.35; o = [(xi(z), z) for z in zs]+[(E(z)+w, z) for z in zs[::-1]]; o = sd(o, s); a = sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(o, o[1:]+o[:1]))
    p.prism(o, y-.1, y-.004, 'grey', top=False); p.prism(o, y-.005, y, 'deck', bottom=False); p.tube(at_(o, y-.05), .05, 5, 'grey', closed=True)
    q = [(s*(xi(z0)+.3), z0), (s*(E(z0)+w-.04), z0), *[(s*(E(z)+w-.04), z) for z in zs[1:-1]], (s*(E(z1)+w-.04), z1), (s*(xi(z1)+.3), z1)]; lines_on(p, q, y, h=.95, wires=3, every=1.35)
    for z in zs[::2]: p.beam((s*(E(z)+w-.15), y-.1, z), (s*(E(z)-.5), y-.75, z), .07, .1, 'grey'); p.beam((s*(E(z)-.6), y-.1, z), (s*(E(z)+w-.1), y-.1, z), .08, .12, 'grey')


def wmast(p, x, y0, z, H, s, top=4.9, bays=7):
    """A lattice wireless mast: its block at her deck's edge, four legs drawn in, the square frame on them, the pole, its yard, its stays."""
    yb = y0+.55; ym = y0+H*.46; p.loft([[(x+sx*1.0*k, v, z+sz*1.0*k) for sx, sz in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for v, k in ((y0-.5, .95), (y0+.1, .95), (yb, .72))], 'grey')
    c = lambda t, i: Vector((x, lerp(yb-.05, ym, t), z))+Vector(((-1, 1, 1, -1)[i], 0, (-1, -1, 1, 1)[i]))*lerp(.52, .3, t)
    for i in range(4): p.tube([tuple(c(0, i)), tuple(c(1, i))], .07, 6, 'grey')
    for k in range(bays):
        a, b = k/bays, (k+1)/bays
        for i in range(4): j = (i+1) % 4; p.rod(tuple(c(b, i)), tuple(c(b, j)), .035, 4, 'grey'); p.rod(tuple(c(a, i if k % 2 else j)), tuple(c(b, j if k % 2 else i)), .035, 4, 'grey')
    r = 1.05; q = [(x-r, z), (x, z+r), (x+r, z), (x, z-r)]; p.tube([(a, ym, b) for a, b in q], .055, 6, 'grey', closed=True); [p.rod((a, ym, b), (x, ym-.05, z), .045, 5, 'grey') for a, b in q]; [p.rod((a, ym-.02, b), (x+(a-x)*.3, ym-.95, z+(b-z)*.3), .035, 5, 'grey') for a, b in q]
    yt = y0+H; yy = y0+H*.845; p.tube([(x, ym-.3, z), (x, lerp(ym, yt, .6), z), (x, yt, z)], .095, 8, 'grey'); p.lathe([(.16, 0), (.16, .25), (0, .3)], x, yy-.12, z, 'y', 10, 'grey')
    p.rod((x-1.55, yy, z), (x+1.55, yy, z), .06, 7, 'grey'); [p.rod((x+e*1.45, yy, z), (x, yt-.15, z), .014, 4, 'rail') for e in S_]; [p.rod((a, ym, b), (x, yy-.1, z), .016, 4, 'rail') for a, b in q]
    return yt, yy


def lamps_row(p, s, a, b, n, hue, h=.5):
    "the lamps an aeroplane is brought down by: boxes on a boom from a (inboard) to b"
    A, B = Vector(a), Vector(b); p.beam(a, b, .16, .2, 'white'); p.beam(tuple(A+Vector((0, -.5, 0))), tuple(B+Vector((0, -.05, 0))), .08, .08, 'white')
    for i in range(n):
        v = A.lerp(B, .45+.55*i/max(1, n-1)); p.rod(tuple(v), tuple(v+Vector((0, h, 0))), .04, 6, 'white'); p.box(.62, .44, .6, v.x, v.y+h+.16, v.z, .04, 'white'); p.cube(.44, .3, .02, v.x, v.y+h+.16, v.z-.3, hue)
def lamps_tower(p, x, y0, z, H, hue, s, foot=None):
    "the same on a lattice post"
    for d in (-.28, .28): p.beam((x, y0, z+d), (x, y0+H, z+d*1.3), .09, .09, 'white')
    n = 6
    for i in range(n): a, b = y0+H*i/n, y0+H*(i+1)/n; d = .28 if i % 2 else -.28; p.beam((x, a, z-d), (x, b, z+d), .06, .06, 'white')
    p.beam((x, y0+H, z-.9), (x, y0+H, z+.9), .1, .1, 'white'); [p.box(.5, .44, .6, x, y0+H+.28, z+d, .04, 'white') for d in (-.72, .72)]; [p.cube(.34, .3, .02, x, y0+H+.28, z+d-.3, hue) for d in (-.72, .72)]; p.beam((x, y0, z-.28), (x, y0, z+1.5), .1, .1, 'white'); p.beam((x, y0+.9, z+.3), (x, y0, z+1.5), .07, .07, 'white')
    if foot: p.beam((x, y0+.1, z), foot, .1, .12, 'white'); p.beam((x, y0+H*.45, z), (foot[0], y0+H*.45, z), .1, .1, 'white')


def davit_r(p, s, x, y, z, h, o, r=.13):
    "a round-headed davit, pale"
    p.lathe([(.26, 0), (.26, .12), (r+.03, .3), (r, .5), (0, .5)], x, y, z, 'y', 14, 'rail'); k = .7; p.tube([(x, y+.3, z), (x, y+h-k, z)]+[(x+s*k*(1-math.cos(t)), y+h-k+k*math.sin(t), z) for t in [pi/2*i/5 for i in range(1, 6)]]+[(x+s*o, y+h, z)], r, 9, 'rail'); p.cube(.13, .3, .13, x+s*(o-.08), y+h-.3, z, 'dark')
def lobed(p, q, yf, yr, yb, inner, s, mat='deck', lip=.045, seat=True):
    """A gallery with lobes in its edge: q its rim from fore to after end (x outboard, z), floor yf, rim yr, the foot of its skirt yb, `inner`(z) where her wall stands. Its underside is drawn in."""
    o = sd(q, s); _plate(p, o, yb, yr, th=.05); z0, z1 = q[0][1], q[-1][1]; w = [(inner(z)-.12, z) for z in run(z1, z0, 2.0)]; f = q+w; f = f if s > 0 else [(-x, z) for x, z in f]; p.prism(f, yb, yb+.06, 'grey', top=False); p.prism(f, yf-.01, yf, mat, bottom=False)
    for (x, z) in (q[0], q[-1]): p.wall([(s*(inner(z)-.1), z), (s*x, z)], yb, yr, .05)
def strut(p, a, b, r, mat='grey'):
    p.tube([a, b], r, 14, mat); d = (Vector(b)-Vector(a)).normalized(); p.tube([tuple(Vector(b)-d*.5), tuple(Vector(b)-d*.02)], r*1.18, 14, mat)


def truss(p, x0, x1, yt, yb, z, n, r=.07):
    "a trussed girder across her: booms, posts, crossed ties"
    p.beam((x0, yt, z), (x1, yt, z), .16, .18, 'grey'); p.beam((x0*.94, yb, z), (x1*.94, yb, z), .14, .16, 'grey')
    for i in range(n+1): x = lerp(x0, x1, i/n); p.beam((x*.94, yb, z), (x, yt, z), .09, .1, 'grey')
    for i in range(n): a, b = lerp(x0, x1, i/n), lerp(x0, x1, (i+1)/n); p.beam((a*.94 if i % 2 else a, yb if i % 2 else yt, z), (b if i % 2 else b*.94, yt if i % 2 else yb, z), .07, .08, 'grey')
def truss_z(p, x, yt, h, z0, z1, n):
    "the same fore and aft; yt a height along her"
    X = x if callable(x) else (lambda z: x); zs = [lerp(z0, z1, i/n) for i in range(n+1)]
    for i, (a, b) in enumerate(zip(zs, zs[1:])):
        for d in (0, h): p.beam((X(a), yt(a)-d, a), (X(b), yt(b)-d, b), .1, .12, 'grey')
        p.beam((X(a), yt(a), a), (X(a), yt(a)-h, a), .07, .08, 'grey'); p.beam((X(a), yt(a)-(h if i % 2 else 0), a), (X(b), yt(b)-(0 if i % 2 else h), b), .06, .07, 'grey')
def pillar_(p, a, b, hx0, hz0, hx1, hz1, n=28, sq=1.0):
    "a pillar leaning from a to b, an oval (sq 1) or a box (sq small) in section"
    def ring(c, hx, hz): return [(c[0]+hx*math.copysign(abs(math.cos(t))**sq, math.cos(t)), c[1], c[2]+hz*math.copysign(abs(math.sin(t))**sq, math.sin(t))) for t in [2*pi*i/n for i in range(n)]]
    A, B = Vector(a), Vector(b); p.loft([ring(A.lerp(B, t), lerp(hx0, hx1, t), lerp(hz0, hz1, t)) for t in (0, .01, .33, .34, .66, .67, 1)], 'grey'); p.tube(ring((a[0], a[1]+.05, a[2]), hx0+.06, hz0+.06), .07, 6, 'grey', closed=True)


def ha_sight(p, x, y, z, yaw, r=1.55, h=1.5, arm=2.9, mat='grey', lid='dark'):
    "her high-angle director: a round tub with slots, its finder's arms through it with pale ends, a dished lid"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*1.04, 0), (r*1.04, .18), (r, .24), (r, h-.1), (r*1.03, h-.05), (r*1.03, h), (r*.97, h+.04), (0, h+.1)], ax='y', seg=44, mat=mat); p.lathe([(r*.93, h+.05), (r*.93, h+.055), (0, h+.105)], ax='y', seg=36, mat=lid)
        for s in S_:
            X = 'x' if s > 0 else '-x'; p.lathe([(.2, r*.9), (.2, r+.45), (.14, r+.5), (.14, arm-.55), (.2, arm-.5), (.24, arm), (0, arm)], 0, h*.55, .1, X, 16, 'rail')
        for a in (-.6, -.2, .2, .6): p.push(RY(a) @ T(0, h*.62, r)); p.cube(.3, .36, .03, 0, 0, .012, 'black'); p.tube([(-.16, -.19, .03), (.16, -.19, .03), (.16, .19, .03), (-.16, .19, .03)], .022, 4, mat, closed=True); p.pop()
        p.box(.5, .1, .6, .35, h+.11, -.35, .02, mat)
def winged(p, x, y, z, yaw=0.0, h=1.25):
    "a pair of big glasses on its post"
    p.lathe([(.22, 0), (.22, .05), (.1, .12), (.08, h-.1), (.12, h), (0, h)], x, y, z, 'y', 14, 'grey')
    with p.at(T(x, y+h+.1, z) @ RY(yaw) @ RX(-.15)): p.box(.3, .2, .26, 0, 0, 0, .03, 'dark'); [p.lathe([(.075, -.34), (.075, .2), (.1, .28), (.1, .42), (0, .42)], e, 0, 0, 'z', 12, 'dark') for e in (-.11, .11)]
def loop_aerial(p, x, y, z, c, r=.55, yaw=0.0, legs=True, r0=.62):
    "a loop aerial, eight-sided, on a stand"
    with p.at(T(x, 0, z) @ RY(yaw)):
        o = [(r*math.cos(a+pi/8), c+r*math.sin(a+pi/8), 0) for a in [pi/4*i for i in range(8)]]; p.tube(o, .065, 7, 'rail', closed=True); p.rod((0, c-r, 0), (0, c-r-.35, 0), .07, 8, 'rail'); p.box(.26, .22, .26, 0, c-r-.3, 0, .03, 'rail')
        for a in ((1, 1), (1, -1), (-1, 1), (-1, -1)) if legs else (): p.rod((a[0]*.06, c-r-.3, a[1]*.06), (a[0]*r0, y, a[1]*r0), .045, 6, 'rail')
        if legs: p.tube([(a*r0*.55, lerp(y, c-r-.3, .45), b*r0*.55) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))], .03, 5, 'rail', closed=True)
def buoy(p, x, y, z, ax): p.ring(.3, .07, x, y, z, ax, 18, 7, 'white'); [p.ring(.3, .073, x, y, z, ax, 18, 7, 'red') for _ in ()]
def bitts_(p, x, y, z, yaw=0.0):
    with p.at(T(x, y, z) @ RY(yaw)): p.box(.95, .16, 1.9, 0, .08, 0, .04, 'rail'); [p.lathe([(.3, 0), (.25, .1), (.25, .62), (.33, .68), (.33, .8), (.2, .86), (0, .86)], 0, .12, e, 'y', 18, 'rail') for e in (-.5, .5)]
def winch(p, x, y, z, yaw=0.0):
    "a cable holder with its worm's casing"
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.85, 0), (.85, .12), (.55, .22), (.45, .55), (.7, .8), (.7, 1.0), (.4, 1.12), (0, 1.12)], ax='y', seg=26, mat='rail'); p.box(1.3, .6, 1.5, 0, .3, -1.35, .14, 'rail'); p.box(.7, .8, .6, .2, .4, -2.3, .1, 'rail')
def louvred(p, s, x, y0, y1, z0, z1, n=4, rake=0.0):
    "a dark grating let into her wall in a pale frame"
    p.add([(s*(x+.02), y0, z0), (s*(x+.02), y0, z1), (s*(x+.02), y1, z1+rake), (s*(x+.02), y1, z0+rake)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], 'black'); p.tube([(s*(x+.04), y0, z0), (s*(x+.04), y0, z1), (s*(x+.04), y1, z1+rake), (s*(x+.04), y1, z0+rake)], .06, 6, 'rail', closed=True)
    [p.beam((s*(x+.04), y0, lerp(z0, z1, i/n)), (s*(x+.04), y1, lerp(z0, z1, i/n)+rake), .05, .09, 'grey') for i in range(1, n)]; m = int((y1-y0)/.2); [p.beam((s*(x+.035), lerp(y0, y1, j/m), z0), (s*(x+.035), lerp(y0, y1, j/m), z1), .03, .04, 'dark') for j in range(1, m)]
def low20(b, g):
    "a 20 cm in a low round house on her shelf: a flat front, a slot for the gun, its canvas a pale cone drawn over the barrel"
    ty, tz, H, R = .95, .2, 1.62, 1.55; o = [(R*math.sin(t), R*math.cos(t)) for t in [lerp(.62, 2*pi-.62, i/40) for i in range(41)]]; n = len(o); cut = [(-.5, o[0][1]+.18), (.5, o[0][1]+.18)]; o = o+cut
    b.lathe([(R+.08, 0), (R+.08, .07), (0, .07)], ax='y', seg=44, mat='grey'); b.prism(o, .05, H, 'grey', bottom=False); b.tube([(x, H-.01, z) for x, z in o], .045, 6, 'grey', closed=True); b.prism([(x*.9, z*.9) for x, z in o], H, H+.03, 'dark', bottom=False)
    z = cut[0][1]; b.cube(.62, 1.1, .03, 0, .92, z+.01, 'black'); b.tube([(-.34, .36, z+.03), (.34, .36, z+.03), (.34, 1.48, z+.03), (-.34, 1.48, z+.03)], .035, 5, 'grey', closed=True); b.cube(.26, .34, .03, .95, .95, z-.12, 'black') if False else None
    for q in (-1, 1): b.push(RY(q*1.15)); b.cube(.26, .34, .03, 0, .95, R+.005, 'black'); b.pop()
    n = 20; prof = [(1.0, .34, .5), (1.5, .36, .48), (2.1, .3, .36), (2.8, .22, .24), (3.3, .175, .175)]; g.loft([[(hx*math.cos(t), ty+hy*math.sin(t), tz+z_) for t in [2*pi*i/n for i in range(n)]] for z_, hx, hy in prof], 'canvas')
    g.lathe([(0, .4), (.17, .4), (.17, 3.3), (.15, 3.5), (.125, 6.0), (.11, 7.95), (.13, 8.0), (.13, 8.1), (.1, 8.12), (.085, 8.12), (.085, 7.2), (0, 7.2)], 0, ty, tz, 'z', 22, 'gun'); g.box(.5, .5, 1.4, 0, ty, tz-.3, .05, 'grey')
    return ty, tz


def both(p):
    "every open skin of a piece given its other side too: boats one looks down into, lids, screens"
    import faceout, collections
    E = collections.defaultdict(set); R = faceout.runs(p); rep = {}; at = [rep.setdefault(tuple(round(c, 4) for c in v), i) for i, v in enumerate(p.V)]
    for f, g in zip(p.F, R): E[g].update((at[a], at[b]) for a, b in zip(f, tuple(f[1:])+tuple(f[:1])) if at[a] != at[b])
    shut = {g for g, e in E.items() if all((b, a) in e for a, b in e)}; n = len(p.F)
    for k in range(n):
        if R[k] not in shut: p.F.append(tuple(p.F[k])[::-1]); p.M.append(p.M[k])
