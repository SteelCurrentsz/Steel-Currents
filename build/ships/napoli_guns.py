"""The Napoli's own guns: her 254 mm triple, her 152 mm triple with a rangefinder's box at each after corner, the 37 mm twin in
its closed house. She was never built: how each looks and how big it is was worked out off three pictures of a model of her,
and every face is drawn new. Foot at the origin, laid along +Z; outer shapes for a game."""
from regia import *
import regia as rg


def plated(b, F, H, R, c0, e=.03):
    """A house of flat plates: `F` its foot and `H` its head from the face aft (port side), `R` the edge of its flat roof; each plate's edges beaded."""
    mx = lambda v: Vector((-v.x, v.y, v.z)); F, H, R = ([Vector(v) for v in o] for o in (F, H, R)); n = len(F)
    for q in (0, 1):
        f, h, r = ([mx(v) for v in o] for o in (F, H, R)) if q else (F, H, R)
        for i in range(n-1): facet(b, [f[i], f[i+1], h[i+1], h[i]], n=c0); facet(b, [h[i], h[i+1], r[i+1], r[i]], n=(0, 0, c0[2]))
        for o in (h, r): b.tube([tuple(v) for v in o], e, 5, 'grey')
        for i in range(n): b.tube([tuple(f[i]), tuple(h[i]), tuple(r[i])], e*.9, 5, 'grey')
    for a, c in ((F, H), (H, R)): facet(b, [a[0], c[0], mx(c[0]), mx(a[0])], n=c0); facet(b, [a[-1], c[-1], mx(c[-1]), mx(a[-1])], n=c0)
    for i in range(n-1): facet(b, [R[i], R[i+1], mx(R[i+1]), mx(R[i])], n=(0, -20, c0[2]))
    o = mirror([(v.x, v.z) for v in F]); b.tube([(x*1.004, F[0].y+.05, z*1.004) for x, z in o], e*1.3, 5, 'grey', closed=True); b.tube([tuple(H[0]), tuple(mx(H[0]))], e, 5, 'grey'); b.tube([tuple(R[0]), tuple(mx(R[0]))], e, 5, 'grey')
    for i in range(1, n-1): b.tube([tuple(R[i]), tuple(mx(R[i]))], e*.8, 4, 'grey')


def channel(b, x, w, L, out, n=18, m=10):
    """A slot up a sloping face and over its head on to the roof, a dark leather boot bulging from it. `L`: (y, z) up the middle of the face; `out`: how far the boot stands out at each."""
    k = len(L); nm = []
    for i in range(k): a, c = L[max(0, i-1)], L[min(k-1, i+1)]; dy, dz = c[0]-a[0], c[1]-a[1]; l = math.hypot(dy, dz); nm.append((-dz/l, dy/l))
    P_ = lambda i, u, o: (x+u*w, L[i][0]+nm[i][0]*o, L[i][1]+nm[i][1]*o)
    b.tube([P_(i, -1, .03) for i in range(k)]+[P_(i, 1, .03) for i in reversed(range(k))], .05, 6, 'grey', closed=True)
    def at(t): s = t*(k-1); i = min(k-2, int(s)); f = s-i; return i, f
    rows = []
    for j in range(n+1):
        i, f = at(j/n); o = lerp(out[i], out[i+1], f)*(1+.05*math.cos(j*2.6)); rows += [tuple(lerp(a, c, f) for a, c in zip(P_(i, u, .012+o*(1-abs(u)**2.6)**.7), P_(i+1, u, .012+o*(1-abs(u)**2.6)**.7))) for u in [.97*(2*q/m-1) for q in range(m+1)]]
    b.add(rows, [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')


def barrels(g, GX, ty, tz, prof, boot):
    for x in GX: g.lathe(boot, x, ty, tz, 'z', 26, 'dark'); g.lathe(prof, x, ty, tz, 'z', 30, 'grey')


def turret254(b, g):
    """Three 254 mm side by side: a face laid back at forty-five degrees with a channel for each, flanks widening aft, a roof rising to a low ridge, three life floats down its middle."""
    ty, tz = 1.32, 1.9; GX = (-1.6, 0, 1.6); c0 = (0, 1.3, -2)
    b.lathe([(0, -.1), (3.8, -.1), (3.98, -.04), (3.98, .08), (3.82, .16), (0, .16)], ax='y', seg=72, mat='grey'); b.ring(3.99, .025, 0, .02, 0, 'y', 72, 5, 'grey'); b.bolts(54, 3.66, 0, .16, 0, r=.026)
    F = [(2.62, .2, 3.35), (3.12, .2, -1.4), (3.4, .2, -5.3), (2.5, .2, -6.35), (1.2, .2, -6.7)]; H = [(2.52, 2.12, 1.75), (2.95, 2.5, -1.4), (3.2, 2.66, -5.2), (2.35, 2.62, -6.2), (1.1, 2.6, -6.5)]; R = [(2.3, 2.2, 1.6), (2.3, 2.98, -1.5), (2.4, 2.92, -4.9), (1.9, 2.84, -5.8), (.9, 2.8, -6.05)]
    plated(b, F, H, R, c0, .032); roof = lambda z: lerp(2.2, 2.98, (1.6-z)/3.1) if z > -1.5 else lerp(2.98, 2.9, (-1.5-z)/3.4); rs = .246
    for x in GX: channel(b, x, .43, [(.42, 3.2), (.9, 2.8), (1.3, 2.46), (1.75, 2.08), (2.13, 1.72), (2.26, 1.45), (2.42, .8)], [.3, .62, .6, .3, .14, .08, .02])
    for x in (-.8, .8): b.beam((x, .3, 3.28), (x, 2.16, 1.74), .24, .05, 'grey')
    fl = [Vector(v) for v in F[:3]]; hd = [Vector(v) for v in H[:3]]
    for q in (-1, 1):
        P_ = lambda i, u, t, q=q: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(fl[i], fl[i+1], hd[i], hd[i+1], u, t); at = lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))
        for i, u in ((0, .45), (1, .4), (1, .78)): b.tube([at(i, u, .03, .004), at(i, u, .98, .004)], .016, 4, 'grey')
        for i, n in ((0, 22), (1, 18)): rivets_(b, at(i, .03, .06, .01), at(i, .97, .06, .01), n, 'x' if q > 0 else '-x', .022)
        for k in range(8): a, c = P_(1, .5, .08+.11*k), P_(1, .58, .08+.11*k); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .14))), tuple(c @ Vector((0, 0, .14))), tuple(c @ Vector((0, 0, 0)))], .016, 4, 'rail')
        b.tube([at(0, .1, .5), at(0, .11, .5, .1), at(0, .7, .5, .1), at(0, .71, .5)], .015, 5, 'rail')
        # the rangefinder's ends, low boxes near her after corners with a shuttered glass before each
        x, z = 3.42, -4.35; b.box(.72, .62, 1.05, q*x, 1.72, z, .06, 'grey'); b.cyl(.27, .24, q*(x+.1), 1.72, z+.6, 'z', 20, .03, 'grey'); b.cyl(.19, .03, q*(x+.1), 1.72, z+.73, 'z', 16, 0, 'glass'); b.cube(.62, .05, .3, q*(x+.1), 2.06, z+.6, 'grey'); b.bolts(8, .22, q*(x+.1), 1.72, z+.72, 'z', r=.014)
        b.side([(z-.4, 1.4), (z+.4, 1.4), (z+.3, 1.05), (z-.3, 1.05)], .08, q*3.3, mat='grey')
        b.push(T(q*1.85, .3, -6.55) @ RY(pi-q*.26)); b.door(0, 0, 0, 'z+', .62, 1.5); b.pop(); b.lathe([(.14, 0), (.14, .24), (.24, .28), (.24, .4), (.15, .48), (0, .5)], q*1.85, roof(-4.9), -5.1, 'y', 16, 'grey')
        with b.at(T(q*1.5, roof(.35)+.02, .35) @ RX(rs)): b.box(.56, .1, .56, 0, .04, 0, .03, 'grey'); b.cyl(.02, .4, 0, .1, -.28, 'x', 6, 0, 'dark')
    for z, l in ((.45, rs), (-2.45, 0), (-4.95, 0)):                                                                                      # under laced covers, one behind another down her middle
        o = lambda k: [(1.42*k*math.cos(t), 1.22*k*math.sin(t)) for t in [-2*pi*i/32 for i in range(32)]]
        with b.at(T(0, roof(z)+.03, z) @ RX(l)): b.loft([[(a, v, c) for a, c in o(k)] for v, k in ((0, .9), (.09, .99), (.26, 1), (.34, .93), (.37, .8), (.39, .3))], 'canvas'); b.tube([(a, .17, c) for a, c in o(1.012)], .018, 4, 'rail', closed=True); [b.rod((q*1.3, 0, .5*q), (q*1.3, .3, .5*q), .02, 4, 'grey') for q in (-1, 1)]
    b.beam((-2.3, 3.0, -1.5), (2.3, 3.0, -1.5), .3, .04, 'grey')
    barrels(g, GX, ty, tz, [(0, 1.6), (.36, 1.6), (.36, 3.3), (.345, 3.4), (.33, 3.42), (.315, 5.4), (.28, 7.4), (.24, 9.4), (.205, 10.4), (.205, 10.75), (.195, 10.82), (.13, 10.82), (.127, 10.7), (.127, 9.9), (0, 9.9)], [(.52, 1.0), (.55, 1.6), (.5, 2.1), (.44, 2.6), (.4, 2.85), (.34, 2.9)])
    return ty, tz


def turret152n(b, g):
    """Three 152 mm in a low house of flat plates, a big square box standing out of each after corner for the ends of its rangefinder."""
    ty, tz = 1.12, 1.25; GX = (-.86, 0, .86); c0 = (0, 1, -1)
    b.lathe([(0, -.24), (2.72, -.24), (2.86, -.18), (2.86, -.02), (2.72, .06), (0, .06)], ax='y', seg=56, mat='grey'); b.ring(2.87, .022, 0, -.1, 0, 'y', 56, 5, 'grey'); b.bolts(40, 2.6, 0, .06, 0, r=.02)
    F = [(1.75, .1, 3.1), (2.2, .1, .2), (2.25, .1, -2.6), (1.6, .1, -3.7), (.8, .1, -3.95)]; H = [(1.62, 1.42, 2.35), (2.08, 1.72, .2), (2.1, 1.8, -2.6), (1.5, 1.7, -3.6), (.75, 1.68, -3.8)]; R = [(1.45, 1.55, 2.15), (1.4, 2.12, -.2), (1.4, 2.1, -2.4), (1.1, 1.95, -3.2), (.55, 1.9, -3.4)]
    plated(b, F, H, R, c0, .024)
    for x in GX: channel(b, x, .27, [(.28, 3.0), (.6, 2.83), (.9, 2.66), (1.2, 2.49), (1.43, 2.36), (1.57, 2.13), (1.72, 1.5)], [.18, .36, .34, .18, .1, .05, .02], 14, 8)
    fl = [Vector(v) for v in F[:3]]; hd = [Vector(v) for v in H[:3]]
    for q in (-1, 1):
        P_ = lambda i, u, t, q=q: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(fl[i], fl[i+1], hd[i], hd[i+1], u, t); at = lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))
        for i, u in ((0, .5), (1, .3)): b.tube([at(i, u, .03, .004), at(i, u, .98, .004)], .014, 4, 'grey')
        for i, n in ((0, 16), (1, 14)): rivets_(b, at(i, .03, .08, .01), at(i, .97, .08, .01), n, 'x' if q > 0 else '-x', .018)
        for k in range(5): a, c = P_(1, .1, .1+.19*k), P_(1, .22, .1+.19*k); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .12))), tuple(c @ Vector((0, 0, .12))), tuple(c @ Vector((0, 0, 0)))], .014, 4, 'rail')
        # her rangefinder's box, its fore face open to a dark glass under a brow
        x0, x1, z0, z1 = 1.95, 3.62, -3.5, -1.95; b.box(x1-x0, 1.3, z1-z0, q*(x0+x1)/2, 1.1, (z0+z1)/2, .07, 'grey'); b.box(.98, 1.02, .1, q*3.0, 1.1, z1+.02, .03, 'grey'); b.cube(.78, .82, .03, q*3.0, 1.1, z1+.075, 'black'); b.cube(.4, .44, .03, q*3.1, 1.12, z1+.095, 'glass'); b.cube(1.0, .05, .26, q*3.0, 1.66, z1+.14, 'grey'); b.beam((q*2.98, .7, z1+.1), (q*2.98, 1.52, z1+.1), .05, .03, 'grey')
        for z in (z0+.25, z0+.78, z1-.25): b.beam((q*(x1+.01), .5, z), (q*(x1+.01), 1.7, z), .07, .03, 'grey')
        b.beam((q*1.9, .2, -2.7), (q*3.2, .46, -2.7), .12, .1, 'grey'); b.box(.5, .08, .5, q*2.7, 1.79, -2.75, .03, 'grey')
        b.push(T(q*1.18, .16, -3.84) @ RY(pi-q*.3)); b.door(0, 0, 0, 'z+', .56, 1.2); b.pop(); b.lathe([(.11, 0), (.11, .18), (.18, .22), (.18, .32), (.11, .38), (0, .4)], q*.9, 2.1, -1.9, 'y', 14, 'grey'); b.box(.44, .1, .44, q*.8, 2.0, .35, .03, 'grey', RX(.24))
    barrels(g, GX, ty, tz, [(0, 1.1), (.2, 1.1), (.2, 2.3), (.19, 2.36), (.18, 2.38), (.165, 3.8), (.14, 5.2), (.115, 6.3), (.12, 6.45), (.12, 6.75), (.108, 6.8), (.078, 6.8), (.076, 6.7), (.076, 6.2), (0, 6.2)], [(.3, .9), (.31, 1.3), (.28, 1.6), (.25, 1.85), (.2, 1.9)])
    return ty, tz


def house37(b, g):
    """Two 37 mm in a closed house: four walls leaning in, a fore end cut with a slot for each barrel, a rounded hood over the layer on its roof."""
    ty, tz = 1.5, .35; c0 = (0, 1, -.3)
    b.lathe([(0, 0), (1.3, 0), (1.3, .06), (1.18, .1), (0, .1)], ax='y', seg=36, mat='grey'); b.bolts(20, 1.22, 0, .06, 0, r=.016)
    F = [(.86, .08, 1.5), (1.2, .08, 1.05), (1.24, .08, -1.25), (1.0, .08, -1.5)]; H = [(.78, 1.7, 1.22), (1.06, 1.86, .85), (1.1, 2.0, -1.15), (.9, 2.0, -1.36)]; R = [(.72, 1.86, .95), (.94, 2.02, .7), (.98, 2.1, -1.0), (.8, 2.1, -1.22)]
    plated(b, F, H, R, c0, .02)
    for x in (-.42, .42):
        for d in (-.2, .2): b.side([(1.3, .95), (1.62, 1.1), (1.46, 1.82), (1.1, 1.84)], .035, x+d, mat='grey')
        b.add([(x-.17, .8, 1.4), (x+.17, .8, 1.4), (x+.17, 1.72, 1.24), (x-.17, 1.72, 1.24)], [(0, 1, 2, 3)], 'black'); b.tube([(x-.19, .78, 1.41), (x+.19, .78, 1.41), (x+.19, 1.74, 1.25), (x-.19, 1.74, 1.25)], .022, 5, 'grey', closed=True)
        g.lathe([(0, .2), (.085, .2), (.085, 1.3), (.06, 1.36), (.052, 1.9), (.045, 2.5), (.055, 2.56), (.06, 2.84), (.045, 2.86), (.022, 2.86), (.021, 2.7), (0, 2.7)], x, ty, tz, 'z', 14, 'gun'); [g.ring(.07, .012, x, ty, tz+1.45+.13*k, 'z', 12, 4, 'gun') for k in range(5)]
    n = 10; pr = [(.52*math.cos(pi*i/n), .5*math.sin(pi*i/n)) for i in range(n+1)]; b.loft([[(x*k, 2.06+y*k, z) for x, y in pr] for z, k in ((-.98, .86), (-.9, .97), (-.8, 1), (.1, 1), (.2, .97), (.28, .86))], 'grey', closed=False, caps=False)
    for z, s in ((-.98, 1), (.28, -1)): v = [(x*.86, 2.06+y*.86, z) for x, y in pr]; b.add(v, [tuple(range(n+1))[::s]], 'grey')
    b.cube(.52, .14, .03, 0, 2.3, .29, 'glass'); b.cube(.62, .04, .2, 0, 2.42, .33, 'grey'); b.tube([(.53*math.cos(pi*i/n), 2.06+.51*math.sin(pi*i/n), -.34) for i in range(n+1)], .016, 4, 'grey')
    for q in (-1, 1):
        rivets_(b, (q*1.225, .2, .95), (q*1.255, .2, -1.15), 12, 'x' if q > 0 else '-x', .016); b.push(T(q*1.155, 1.02, .0) @ RY(q*pi/2) @ RX(-.07)); b.box(.52, .4, .05, 0, .2, .0, .02, 'grey'); [b.cube(.42, .025, .03, 0, .08+.08*k, .035, 'dark') for k in range(4)]; b.pop(); b.tube([(q*1.18, .6, -.5), (q*1.28, .6, -.5), (q*1.28, .6, -1.0), (q*1.18, .6, -1.0)], .014, 4, 'rail')
        b.lathe([(.08, 0), (.08, .12), (.13, .15), (.13, .22), (0, .27)], q*.72, 2.08, -.5, 'y', 12, 'grey')
    b.door(0, .2, -1.5, 'z-', .6, 1.3); return ty, tz


KINDS = {**rg.KINDS, 't254n': (turret254, 3), 't152n': (turret152n, 3), 'aa37h': (house37, 2)}
