"""Steel Currents: Naval Battles. What the Italian Navy's ships carry: her gunhouses, the light
guns, the directors, the round tower's gear. Off photographs of the time and published sizes.
The same rules as usn_cruiser.py: foot at the origin, laid along +Z, what trains in `b`, what
elevates about (0, ty, tz) in `g`. Outer shapes for a game: nothing inside them is drawn."""
from ijn import *
from ijn import rungs_, rings_, side_
from marine import rivets_
from usn_battleship import side
from usn_cruiser import raft_flat


# ---- the 381 mm triple of the Littorio class -------------------------------------------------------------------------------------
# half outlines from her face aft: foot, head, and how high the head stands over the foot at each corner
R381 = dict(foot=[(4.6, 6.3), (5.55, -.1), (5.55, -2.9), (4.75, -8.6), (3.5, -10.8), (1.4, -11.6)], head=[(3.87, 5.2), (4.45, -2.2), (4.43, -2.4), (3.8, -8.4), (2.85, -10.4), (1.15, -11.15)], h=[2.5, 3.35, 3.35, 2.62, 2.42, 2.35])


def facet(b, q, m='grey', n=(0, 0, 0)):
    """One flat plate through its corners, looking away from `n`."""
    V = [Vector(v) for v in q]; w = (V[1]-V[0]).cross(V[2]-V[0]); c = sum(V, Vector())/len(V)-Vector(n); b.add([tuple(v) for v in V], [tuple(range(len(V))) if w.dot(c) > 0 else tuple(range(len(V)))[::-1]], m)


def on_plate(a, c, d, e, u, t):
    """A place on a plate from foot edge a-c to head edge d-e: u along it, t up it, z axis out of it, y up it (port side, corners running aft)."""
    a, c, d, e = map(Vector, (a, c, d, e)); p = a.lerp(c, u).lerp(d.lerp(e, u), t); x = (c.lerp(e, t)-a.lerp(d, t)).normalized(); y = d.lerp(e, u)-a.lerp(c, u); n = x.cross(y).normalized(); y = n.cross(x)
    return Matrix(((x.x, y.x, n.x, p.x), (x.y, y.y, n.y, p.y), (x.z, y.z, n.z, p.z), (0, 0, 0, 1)))


def turret381(b, g, tub=False, floats=0):
    """A house of flat plates: a sloping face, flanks that lean in to a ridge across the roof two metres abaft its middle, the roof
    falling from it fore and aft; behind the ridge the rangefinder's two great rounded boxes hang outboard. `tub`: the high round
    stand of two 37 mm twins on her after roof; `floats`: how many life floats lie on the fore one."""
    ty, tz = 1.6, 2.4; GX = (-2.64, 0, 2.64); S = R381; F, H = [Vector((x, .1, z)) for x, z in S['foot']], [Vector((x, h, z)) for (x, z), h in zip(S['head'], S['h'])]; mx = lambda v: Vector((-v.x, v.y, v.z)); c0 = (0, 1.4, -2)
    b.lathe([(0, -.2), (6.72, -.2), (6.95, -.12), (6.95, .02), (6.8, .08), (0, .08)], ax='y', seg=80, mat='grey'); b.ring(6.97, .03, 0, -.05, 0, 'y', 80, 5, 'grey'); b.bolts(72, 6.6, 0, .08, 0, r=.035)
    for q in (0, 1):
        f, h = ([mx(v) for v in F], [mx(v) for v in H]) if q else (F, H)
        for i in range(5):
            if i == 0: facet(b, [f[0], f[1], h[1], h[0]], n=c0)
            else: facet(b, [f[i], f[i+1], h[i+1], h[i]], n=c0)
    facet(b, [F[0], H[0], mx(H[0]), mx(F[0])], n=c0); facet(b, [F[5], H[5], mx(H[5]), mx(F[5])], n=c0)
    e = .1; up = Vector((0, .03, 0))                                                                                     # the roof: a fore and an after plane, a bevel round their edge
    hi = [Vector((v.x-e*(1.2 if i < 4 else .5), v.y, v.z+(-e if i == 0 else e if i > 3 else 0)))+up for i, v in enumerate(H)]
    for a, c in ((H, hi), ([mx(v) for v in H], [mx(v) for v in hi])): [facet(b, [a[i], a[i+1], c[i+1], c[i]], n=(0, 0, -2)) for i in range(5)]
    facet(b, [H[0], mx(H[0]), mx(hi[0]), hi[0]], n=(0, 0, -2)); facet(b, [H[5], mx(H[5]), mx(hi[5]), hi[5]], n=(0, 0, -2)); facet(b, [hi[0], hi[1], mx(hi[1]), mx(hi[0])], n=(0, -9, 0)); facet(b, [hi[1], hi[2], mx(hi[2]), mx(hi[1])], n=(0, -9, 0)); facet(b, [hi[2], hi[3], hi[4], hi[5], mx(hi[5]), mx(hi[4]), mx(hi[3]), mx(hi[2])], n=(0, -9, 0))
    roof = lambda z: (lerp(2.5, 3.35, (5.2-z)/7.4) if z > -2.3 else lerp(3.35, 2.42, (-2.4-z)/8.0))+.03; rs = lambda z: math.atan2(.85, 7.4) if z > -2.3 else -math.atan2(.93, 8.0)
    L_ = mirror([(v.x, v.z) for v in F]); b.tube([(x*1.004, .16, z*1.004) for x, z in L_], .05, 6, 'grey', closed=True)
    for q in (-1, 1):                                                                                                      # her plates' joints: the corners, the head, rivets along her foot
        s = lambda v: (q*v.x, v.y, v.z)
        for i in (0, 1, 3, 4): b.tube([s(F[i]), s(H[i])], .032, 5, 'grey')
        b.tube([s(v) for v in H], .034, 5, 'grey'); b.tube([s(F[2]), s(H[2])], .032, 5, 'grey')
        for i, n in ((0, 26), (1, 9), (2, 22), (3, 8)):
            a, c = F[i].lerp(H[i], .07), F[i+1].lerp(H[i+1], .07); o = Vector((.02, 0, 0)); rivets_(b, s(a+o), s(c+o), n, 'x' if q > 0 else '-x', .03)
        P_ = lambda i, u, t: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[i], F[i+1], H[i], H[i+1], u, t)
        def at(i, u, t, o=0.0): v = P_(i, u, t) @ Vector((0, 0, o)); return tuple(v)
        for i, u in ((0, .33), (0, .68), (2, .5)): b.tube([at(i, u, .03, .004), at(i, u, .98, .004)], .02, 4, 'grey')               # her plates' butts
        for k in range(9): t = .1+.098*k; a, c = P_(2, .1, t), P_(2, .16, t); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .15))), tuple(c @ Vector((0, 0, .15))), tuple(c @ Vector((0, 0, 0)))], .018, 4, 'rail')
        for t in (.34, .7): b.tube([at(0, .1, t, 0), at(0, .11, t, .12), at(0, .55, t, .12), at(0, .56, t, 0)], .018, 5, 'rail')
        # the layers' ports low in her flank, each under a brow
        for u, t in ((.2, .52), (.8, .5)):
            M_ = P_(0, u, t); c = M_ @ Vector((0, 0, 0)); n = (M_ @ Vector((0, 0, 1)))-c; w = math.atan2(n.x, n.z); l = -math.asin(n.y)
            with b.at(T(*c) @ RY(w) @ RX(l)): b.box(.7, .46, .14, 0, 0, .04, .03, 'grey'); b.cube(.46, .2, .03, 0, -.01, .115, 'black'); b.cube(.84, .05, .26, 0, .27, .11, 'grey')
        # the rangefinder's box: boxy, every edge rounded, dark shutters on its fore face, its lookout's lid
        x0, x1, z0, z1, y0, y1 = 3.6, 6.65, -9.95, -5.7, .42, 2.5; r = .3; n = 4
        def slab_(k, y): o = rrect(x0+k, z0+k, x1-k, z1-k, max(.06, r-k), n); return [(q*x, y-.1*max(0, (x-5.2)/1.5)*(1 if y > 1.5 else 0), z) for x, z in o]
        R = [slab_(.3, y0), slab_(.14, y0+.05), slab_(.03, y0+.16), slab_(0, y0+.34), slab_(0, y1-.3), slab_(.04, y1-.13), slab_(.15, y1-.03), slab_(.32, y1)]; b.loft(R if q > 0 else [w[::-1] for w in R], 'grey')
        zc = (z0+z1)/2; b.box(.16, .16, z1-z0-1.0, q*(x1+.02), y0+.62, zc, .04, 'grey'); b.box(1.05, 1.2, .16, q*(x1-.85), 1.5, z1+.02, .05, 'grey'); b.cube(.82, .94, .04, q*(x1-.85), 1.5, z1+.1, 'black'); b.cube(.5, .5, .03, q*(x1-.85), 1.5, z1+.125, 'glass'); b.cube(1.2, .06, .34, q*(x1-.85), 2.17, z1+.16, 'grey')
        for z in (-9.0, -6.7): b.side([(z-.14, .55), (z+.14, .55), (z+.14, .05), (z-.14, .05)], 1.1, q*4.9, mat='grey', c=.02)
        b.lathe([(.5, 0), (.5, .16), (.42, .24), (0, .27)], q*5.7, y1-.06, zc+.9, 'y', 24, 'grey'); b.handwheel(.16, q*5.0, y1+.1, zc-1.1, ax='y', mat='dark', knob=False); b.box(.8, .1, .8, q*5.0, y1+.02, zc-1.1, .03, 'grey')
        for z in (z0+.9, z0+2.0, z0+3.1): b.cube(.03, 1.5, .1, q*(x1+.008), 1.48, z, 'grey')
        for z in (z0+.45, z1-.45): [b.lathe([(.035, 0), (.03, .03), (0, .036)], q*x1, y0+.5+.3*k, z, 'x' if q > 0 else '-x', 6, 'grey') for k in range(5)]
        for v in (.9, 1.25, 1.6, 1.95): b.tube([(q*(x1-.02), v, z0+1.25), (q*(x1+.13), v, z0+1.25), (q*(x1+.13), v, z0+1.62), (q*(x1-.02), v, z0+1.62)], .017, 4, 'rail')
        # the platform's grab rail abaft her, a door in her rear plate
        b.tube([(q*5.6, .08, -3.4), (q*5.95, .95, -3.6), (q*5.95, .95, -5.0), (q*5.6, .08, -5.2)], .025, 6, 'rail')
        x, z = 2.3, -11.18; w = math.atan2(3.5-1.4, -(-10.8+11.6)*-1); b.push(T(q*x, .18, z-.02) @ RY(q*(pi-math.atan2(.8, 2.1)))); b.door(0, 0, .0, 'z+', .72, 1.55); b.pop()
        for x, z, r_ in (((3.0, 1.6, .24), (3.1, -4.4, .26)) if floats < 3 else ((3.1, -4.4, .26),)): b.lathe([(r_*.75, -.05), (r_*.75, .26), (r_, .3), (r_, .46), (r_*.7, .56), (0, .58)], q*x, roof(z), z, 'y', 18, 'grey')
        z = -.6 if floats < 3 else -1.35; b.push(T(q*1.7, roof(z), z) @ RX(rs(z))); b.box(.95, .16, .95, 0, .06, 0, .04, 'grey'); b.cyl(.03, .66, 0, .13, -.5, 'x', 8, .005, 'dark'); b.handwheel(.15, 0, .2, 0, ax='y', mat='dark', knob=False); b.pop()
    # her face: x across it, v up it; the three slots, each with its leather boot hanging under the barrel
    s = math.atan2(1.1, 2.4); LF = math.hypot(1.1, 2.4); Q = lambda x, v, o=0.0: (x, .1+v*math.cos(s)+o*math.sin(s), 6.3-v*math.sin(s)+o*math.cos(s))
    for x in GX:
        w, v0, v1 = .74, .3, LF-.16; fr = [Q(x-w, v0, .03), Q(x-w, v1, .03), Q(x+w, v1, .03), Q(x+w, v0, .03)]; b.tube(fr, .06, 6, 'grey', closed=True); b.add([Q(x-w, v0, .012), Q(x+w, v0, .012), Q(x+w, v1, .012), Q(x-w, v1, .012)], [(0, 1, 2, 3)], 'black')
        n, m = 20, 18; rows = []
        for j in range(n+1):
            t = j/n; v = lerp(v0+.03, v1-.03, t); y_ = math.sin(pi*min(1, t*1.02))**.5; rows.append([Q(x+(w-.03)*k*(1-.1*y_*(1-k*k)), v-.26*y_*(1-t)*(1-k*k), .05+(.82*y_*(1-abs(k)**2.4)**.7*(1-.55*max(0, t-.5))+.3*math.exp(-((t-.45)/.2)**2)*(1-k*k))*(1+.05*math.cos(13*pi*t+2*k)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
        for k in range(8): v = lerp(v0+.12, v1-.12, k/7); [b.cube(.07, .07, .06, *Q(x+q*w, v, .06), 'dark', RX(-s)) for q in (-1, 1)]
    for x in (-1.32, 1.32): b.beam(Q(x, .12, .02), Q(x, LF-.05, .02), .2, .04, 'grey'); [b.tube([Q(x-.16, v, 0), Q(x-.16, v, .13), Q(x+.16, v, .13), Q(x+.16, v, 0)], .016, 4, 'rail') for v in (.4, .75, 1.1, 1.45, 1.8, 2.15, 2.5)]
    for i in range(20): b.lathe([(.032, 0), (.026, .024), (0, .03)], *Q(-4.2+8.4*i/19, .12, .0), 'z', 6, 'grey')
    # on her roof: the butt straps, the sighting hood by the ridge, her floats
    for z, w in ((2.9, 3.85), (.4, 4.1), (-4.9, 3.95), (-7.4, 3.75)):
        if tub and z < -4: continue
        with b.at(T(0, roof(z), z) @ RX(rs(z))): b.box(2*w, .04, .32, 0, .015, 0, .01, 'grey'); [rivets_(b, (-w+.2, .035, e), (w-.2, .035, e), 18, 'y', .024) for e in (-.1, .1)]
    b.beam((-4.3, 3.39, -2.3), (4.3, 3.39, -2.3), .34, .05, 'grey'); b.box(1.0, .46, .9, 0, 3.5, -3.3, .07, 'grey'); b.cube(.66, .18, .03, 0, 3.56, -2.84, 'glass'); b.cube(.84, .05, .2, 0, 3.72, -2.8, 'grey')
    for i in range(floats):
        x, z = ((-2.45, 3.4), (0, 3.4), (2.45, 3.4), (-2.45, .6), (0, .65), (2.45, .6))[i] if floats > 2 else ((-1.3, 3.0), (1.3, 3.0))[i]
        with b.at(T(x, roof(z)+.16, z) @ RX(rs(z))): raft_flat(b, 0, .06, 0, 1.75 if floats > 2 else 2.0, 2.5 if floats > 2 else 3.0, .17)
    if tub:                                                                                                                  # its floor well up over the after roof, two and two steps up to it
        z, y = -9.1, 4.15; o = lambda k: [(x*k, z+w*k) for x, w in oval(2.05, 3.95, 44, .5)]; o2 = lambda k: [(w*k, z+x*k) for x, w in oval(2.05, 3.95, 44, .5)][::-1]; q_ = o2(1.0); b.prism(o2(.96), 2.3, y-.12, 'grey', bottom=False, top=False); b.prism(q_, y-.13, y, 'grey', top=False); b.prism(q_, y, y+.002, 'deck', bottom=False)
        sh = outset(q_, .0, True); shield(b, q_ if sum(a[0]*c[1]-c[0]*a[1] for a, c in zip(q_, q_[1:]+q_[:1])) < 0 else q_[::-1], y-.13, y+1.12, closed=True, every=1.2)
        b.tube([(x*1.003, 3.3, w) for x, w in o2(.965)], .03, 5, 'grey', closed=True)
        for q in (-1, 1): b.box(.8, .6, .45, q*.95, y+.32, z-1.35, .03, 'grey'); b.box(.8, .6, .45, q*2.75, y+.32, z+.0 if False else z-.0, .03, 'grey', RY(pi/2)) if False else None
        [b.tube([(x-.17, v, z+1.99), (x-.17, v, z+2.15), (x+.17, v, z+2.15), (x+.17, v, z+1.99)], .017, 4, 'rail') for x in (0,) for v in (3.5, 3.85, 4.2, 4.55, 4.9)]
    for x in GX:                                                                                                                        # her barrels: a long smooth taper out of the boot, the step where the jacket ends, the plain rounded muzzle
        g.lathe([(.9, 3.1), (.93, 3.55), (.86, 3.9), (.78, 4.15), (.7, 4.3), (.6, 4.35)], x, ty, tz, 'z', 30, 'dark'); g.lathe([(0, 3.2), (.68, 3.2), (.68, 4.6), (.65, 4.75), (.63, 4.77), (.6, 6.9), (.555, 9.0), (.5, 11.2), (.435, 13.4), (.375, 14.95), (.365, 15.35), (.355, 15.55), (.32, 15.62), (.205, 15.62), (.195, 15.4), (.195, 14.4), (0, 14.4)], x, ty, tz, 'z', 34, 'grey'); [g.ring(r_, .022, x, ty, tz+z, 'z', 34, 5, 'grey') for z, r_ in ((4.65, .69), (6.9, .605))]; g.ring(.66, .05, x, ty, tz+4.8, 'z', 30, 6, 'canvas')
    return ty, tz


def turret381t(b, g): return turret381(b, g, True, 2)
def turret381f(b, g): return turret381(b, g, False, 6)


# ---- the 152 mm triple -------------------------------------------------------------------------------------------------------------
def turret152(b, g, tub=True):
    """Three 152 mm close together in a faceted house: a face laid back in two flats, flanks leaning in, the rear drawn in and cut down; a light twin's round stand on her roof."""
    ty, tz = 1.42, 1.45; GX = (-1.27, 0, 1.27)
    F = [Vector(v) for v in ((2.45, .1, 3.25), (2.85, .1, .2), (2.8, .1, -3.0), (1.85, .1, -4.5), (.9, .1, -4.75))]; K_ = [Vector(v) for v in ((2.3, 1.0, 3.0), (2.72, 1.3, .2), (2.68, 1.3, -2.95), (1.75, 1.15, -4.4), (.85, 1.1, -4.62))]; H = [Vector(v) for v in ((2.0, 2.15, 1.75), (2.22, 2.5, .1), (2.2, 2.5, -2.6), (1.45, 1.95, -3.95), (.7, 1.85, -4.15))]
    mx = lambda v: Vector((-v.x, v.y, v.z)); c0 = (0, 1.1, -.8)
    b.lathe([(0, -.14), (2.85, -.14), (2.95, -.08), (2.95, .02), (2.86, .08), (0, .08)], ax='y', seg=56, mat='grey'); b.ring(2.97, .024, 0, -.03, 0, 'y', 56, 5, 'grey')
    for q in (0, 1):
        f, k, h = ([mx(v) for v in o] for o in (F, K_, H)) if q else (F, K_, H)
        for i in range(4): facet(b, [f[i], f[i+1], k[i+1], k[i]], n=c0); facet(b, [k[i], k[i+1], h[i+1], h[i]], n=c0)
    for a, c in ((F, K_), (K_, H)): facet(b, [a[0], c[0], mx(c[0]), mx(a[0])], n=c0); facet(b, [a[4], c[4], mx(c[4]), mx(a[4])], n=c0)
    up = Vector((0, .02, 0)); facet(b, [H[0]+up*0, H[1], mx(H[1]), mx(H[0])], n=(0, -9, 0)); facet(b, [H[1], H[2], mx(H[2]), mx(H[1])], n=(0, -9, 0)); facet(b, [H[2], H[3], H[4], mx(H[4]), mx(H[3]), mx(H[2])], n=(0, -9, 0))
    b.tube([(x*1.005, .14, z*1.003) for x, z in mirror([(v.x, v.z) for v in F])], .035, 5, 'grey', closed=True)
    for q in (-1, 1):
        s = lambda v: (q*v.x, v.y, v.z)
        for o in (K_, H): b.tube([s(v) for v in o], .024, 5, 'grey')
        for i in range(4): b.tube([s(F[i]), s(K_[i]), s(H[i])], .022, 5, 'grey')
        P_ = lambda u, t, up_=0: Matrix.Scale(q, 4, (1, 0, 0)) @ (on_plate(F[1], F[2], K_[1], K_[2], u, t) if not up_ else on_plate(K_[1], K_[2], H[1], H[2], u, t))
        rivets_(b, s(F[1].lerp(K_[1], .1)+Vector((.015, 0, 0))), s(F[2].lerp(K_[2], .1)+Vector((.015, 0, 0))), 16, 'x' if q > 0 else '-x', .022)
        for u in (.3, .62): b.tube([tuple(P_(u, t) @ Vector((0, 0, .004))) for t in (.04, .98)]+[tuple(P_(u, t, 1) @ Vector((0, 0, .004))) for t in (.02, .97)], .018, 4, 'grey')
        b.push(T(q*2.83, .16, -2.1) @ RY(q*pi/2) @ RX(-.1)); b.door(0, 0, 0, 'z+', .66, 1.12); b.pop()
        for t in (.12, .5, .88): a, c = P_(.44, t), P_(.5, t); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, 0)))], .016, 4, 'rail'); a, c = P_(.44, t, 1), P_(.5, t, 1); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, 0)))], .016, 4, 'rail')
        # the layer's and the trainer's hoods in the slope of her flank
        M_ = P_(.13, .5, 1); c = M_ @ Vector((0, 0, 0)); n = (M_ @ Vector((0, 0, 1)))-c
        with b.at(T(*c) @ RY(math.atan2(n.x, n.z)) @ RX(-math.asin(n.y))): b.box(.56, .5, .24, 0, 0, .06, .04, 'grey'); b.cube(.36, .18, .03, 0, .03, .19, 'black'); b.cube(.66, .04, .2, 0, .28, .14, 'grey')
        b.push(T(q*1.35, .2, -4.66) @ RY(pi-q*.27) @ RX(-.1)); b.box(.8, .62, .1, 0, .4, .02, .02, 'grey'); [b.cube(.68, .03, .04, 0, .18+.09*k, .08, 'dark') for k in range(6)]; b.pop()
        b.lathe([(.16, 0), (.16, .24), (.22, .28), (.22, .4), (.14, .48), (0, .5)], q*1.75, 2.48, -2.1, 'y', 14, 'grey')
    # her face: three square ports in the upper flat, a canvas gaiter in each
    A, B_ = K_[0], H[0]; l = math.hypot(A.z-B_.z, B_.y-A.y); s = math.atan2(A.z-B_.z, B_.y-A.y); Q = lambda x, v, o=0.0: (x, A.y+v*math.cos(s)+o*math.sin(s), A.z-v*math.sin(s)+o*math.cos(s))
    for x in GX:
        w, v0, v1 = .4, -.02, l-.22; b.tube([Q(x-w, v0, .03), Q(x-w, v1, .03), Q(x+w, v1, .03), Q(x+w, v0, .03)], .04, 5, 'grey', closed=True); b.add([Q(x-w, v0, .012), Q(x+w, v0, .012), Q(x+w, v1, .012), Q(x-w, v1, .012)], [(0, 1, 2, 3)], 'black'); n, m = 14, 12; rows = []
        for j in range(n+1): t = j/n; v = lerp(v0+.02, v1-.02, t); y_ = math.sin(pi*t)**.55; rows.append([Q(x+(w-.02)*k, v-.05*y_, .04+(.34*y_*(1-abs(k)**2.6)**.8*(1-.6*max(0, t-.45))+.12*math.exp(-((t-.35)/.24)**2)*(1-k*k))*(1+.05*math.cos(9*pi*t)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
        g.lathe([(.34, 1.3), (.36, 1.7), (.33, 1.95), (.29, 2.08), (.24, 2.12)], x, ty, tz, 'z', 20, 'dark'); g.lathe([(0, 1.6), (.27, 1.6), (.27, 2.6), (.235, 2.66), (.215, 3.8), (.185, 5.4), (.145, 7.35), (.135, 7.58), (.15, 7.72), (.15, 7.9), (.135, 7.95), (.084, 7.95), (.08, 7.7), (.08, 7.2), (0, 7.2)], x, ty, tz, 'z', 22, 'grey'); g.ring(.255, .025, x, ty, tz+2.63, 'z', 22, 5, 'canvas')
    if tub:
        y = 2.78; c = ring_of(0, 0, 1.62, n=32); b.lathe([(1.25, 1.9), (1.25, y-.1), (0, y-.1)], 0, 0, 0, 'y', 32, 'grey'); b.prism(c, y-.1, y, 'grey', top=False); b.prism(c, y, y+.002, 'deck', bottom=False); shield(b, ring_of(0, 0, 1.62, 0, 2*pi, 32)[:32], y-.1, y+.62, closed=True, every=1.1)
        for a in (.7, -.7, 2.4, -2.4): b.push(T(0, 2.45, 0) @ RY(a)); b.side([(1.2, 0), (1.58, .22), (1.2, .22)], .05, 0, mat='grey'); b.pop()
    else: b.lathe([(.4, 0), (.4, .1), (.3, .14), (.3, .4), (.4, .46), (.4, .6), (.26, .7), (0, .72)], 0, 2.48, -1.2, 'y', 22, 'grey')
    return ty, tz


# ---- the 90 mm single in its stabilised house ----------------------------------------------------------------------------------------
def house90(b, g):
    """A drum cut off aslant: low before the gun, high behind it, one tall slot up the slope of it for the long slim barrel, an ear-shaped sighting port
    low on either bow; under it the platform's skirt of canvas."""
    ty, tz = 1.12, .1; R, Rz = 2.02, 2.18; N = 64; a_ = [2*pi*i/N for i in range(N)]; low, high = .72, 2.42; zf, zb = 1.95, -1.85
    top = lambda z: min(high, max(low, lerp(low, high, (zf-z)/(zf-zb))))
    ring = lambda k, y=None, dy=0.0: [(R*k*math.sin(t), (top(Rz*k*math.cos(t)) if y is None else y)+dy, Rz*k*math.cos(t)) for t in a_]
    b.loft([ring(1.0, .0), ring(1.0, .1), ring(.985, .55), ring(.97), ring(.94, None, .035), ring(.86, None, .06), ring(.4, None, .07), ring(.02, None, .07)], 'grey')
    b.lathe([(0, -.36), (2.1, -.36), (2.32, -.3), (2.36, -.02), (2.28, .03), (0, .03)], ax='y', seg=56, mat='grey')                                       # the working ring it stands in, the canvas laced round it
    n = 72; w = lambda i, y: 2.385+.022*math.sin(i*2.1)+.012*math.sin(i*5.3+y*7); V = [(w(i, y)*math.sin(2*pi*i/n), y, w(i, y)*math.cos(2*pi*i/n)) for y in (-.02, -.2, -.42) for i in range(n)]; b.add(V, [((j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n, j*n+i) for j in range(2) for i in range(n)], 'canvas'); b.ring(2.4, .03, 0, -.03, 0, 'y', 56, 5, 'grey')
    s = math.atan2(high-low, zf-zb); Q = lambda x, z, o=0.0: (x, top(z)+.05+o*math.cos(s), z+o*math.sin(s))
    for x in (-.3, .3): b.tube([Q(x, z, .03) for z in (1.86, 1.0, 0, -.9, -1.5)], .035, 5, 'grey')                                                         # the slot, its lips, the black behind them
    b.tube([Q(-.3, -1.5, .03), Q(0, -1.68, .03), Q(.3, -1.5, .03)], .035, 5, 'grey'); b.add([Q(x, z, .028) for z in (1.86, .9, 0, -.9, -1.5) for x in (-.29, .29)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)], 'black')
    b.box(.62, .5, .1, 0, .42, Rz+.0, .03, 'grey'); [b.tube([(.985*R*math.sin(t), .56, .985*Rz*math.cos(t)) for t in a_], .02, 4, 'grey', closed=True)]
    for q in (-1, 1):
        t = q*.74; x, z = R*math.sin(t), Rz*math.cos(t)                                                                                                       # the ear-shaped ports, their brows
        with b.at(T(x*.985, .5, z*.985) @ RY(t)): b.lathe([(.27, -.03), (.27, .07), (.2, .09), (.2, .03), (0, .03)], ax='z', seg=22, mat='grey'); b.lathe([(.19, .035), (0, .035)], ax='z', seg=16, mat='black'); b.tube([(-.3, .02, .06), (-.26, .24, .1), (0, .34, .11), (.26, .24, .1), (.3, .02, .06)], .035, 6, 'grey')
        t = q*2.5; x, z = R*math.sin(t)*.98, Rz*math.cos(t)*.98
        with b.at(T(x, .12, z) @ RY(t)): b.door(0, 0, 0, 'z+', .6, 1.35)
        for k in range(5): v = .35+.36*k; t = q*1.72; c = lambda r_, d: (R*.985*r_*math.sin(t+d), v, Rz*.985*r_*math.cos(t+d)); b.tube([c(.99, -.08), c(1.06, -.08), c(1.06, .08), c(.99, .08)], .015, 4, 'rail')
        for z in (.7, -.5): b.lathe([(.1, 0), (.1, .1), (.06, .14), (0, .14)], *Q(q*1.0, z, .02), 'y', 12, 'grey')
    for t in (1.25, -1.25, 2.75, -2.75, 3.14): b.tube([(R*k_*math.sin(t), y, Rz*k_*math.cos(t)) for k_, y in ((1.003, .1), (.99, .55), (.974, top(Rz*.97*math.cos(t))))], .016, 4, 'grey')
    [b.lathe([(.024, 0), (.02, .02), (0, .025)], R*1.0*math.sin(t), .16, Rz*1.0*math.cos(t), 'y', 5, 'grey') for t in a_[::2]]
    # the barrel, its jacket, the shutter it carries up the slot
    g.lathe([(0, .5), (.16, .5), (.16, 1.75), (.13, 1.82), (.12, 2.6), (.1, 3.3), (.085, 4.1), (.085, 4.2), (.1, 4.24), (.1, 4.38), (.088, 4.42), (.05, 4.42), (.048, 4.2), (0, 4.2)], 0, ty, tz, 'z', 18, 'grey'); g.ring(.165, .02, 0, ty, tz+1.75, 'z', 18, 4, 'grey')
    g.lathe([(.28, 1.62), (.26, 1.75), (.2, 1.86), (.16, 1.9), (0, 1.9)], 0, ty, tz, 'z', 16, 'canvas')
    return ty, tz


# ---- her directors, her tower's fittings ----------------------------------------------------------------------------------------------
def director90(p, x, y, z, yaw=0.0):
    """The stabilised guns' director: a plated drum, its lid a little domed, the long rangefinder across it with a box at either end, sighting ports under their brows."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.2, 0), (1.42, .06), (1.6, .3), (1.6, 1.95), (1.54, 2.06), (1.3, 2.16), (0, 2.28)], ax='y', seg=44, mat='grey'); [p.ring(1.612, .025, 0, v, 0, 'y', 44, 5, 'grey') for v in (.34, 1.1, 1.92)]
        for q in (-1, 1):
            p.lathe([(.26, 1.4), (.26, 2.3), (.33, 2.34), (.33, 2.78), (.27, 2.84), (0, 2.84)], 0, 1.42, .35, 'x' if q > 0 else '-x', 18, 'grey'); p.box(.3, .3, .1, q*2.56, 1.42, .68, .02, 'grey'); p.cube(.2, .2, .03, q*2.56, 1.42, .745, 'glass')
            p.push(RY(q*.5)); p.box(.5, .42, .14, 0, 1.5, 1.6, .03, 'grey'); p.cube(.34, .22, .03, 0, 1.48, 1.68, 'glass'); p.cube(.62, .05, .3, 0, 1.76, 1.68, 'grey'); p.pop(); p.push(RY(q*2.5)); p.door(0, .16, 1.57, 'z+', .56, 1.36) if q > 0 else p.rungs(0, .2, 2.0, 1.6, 'z+', .36, .33, .11); p.pop()
        p.box(.7, .34, .6, 0, 2.34, .35, .05, 'grey'); p.cube(.44, .14, .03, 0, 2.38, .66, 'glass'); p.lathe([(.18, 0), (.18, .2), (.24, .24), (.24, .34), (0, .4)], -.75, 2.16, -.5, 'y', 14, 'grey')


def director152(p, x, y, z, yaw=0.0):
    """The 152 mm battery's: a low square house open under a canvas roof, the fat round-ended rangefinder through the breast of it, its ports along the tube."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.15, 0), (1.15, .08), (.95, .16), (.95, .3), (0, .3)], ax='y', seg=34, mat='grey'); o = [(-1.35, -1.3), (-1.35, .55), (-1.05, .95), (1.05, .95), (1.35, .55), (1.35, -1.3)]; o = o[::-1]; p.prism(o, .28, 1.62, 'grey', top=False); p.prism(o, 1.62, lambda a, b: 1.72+.12*math.cos(a*1.1), 'canvas', bottom=False)
        p.tube([(a, 1.62, b) for a, b in o], .035, 5, 'grey', closed=True); p.tube([(a*1.01, .36, b*1.01) for a, b in o], .03, 5, 'grey', closed=True); p.lathe([(0, -2.02), (.22, -1.98), (.4, -1.82), (.47, -1.55), (.47, 1.55), (.4, 1.82), (.22, 1.98), (0, 2.02)], 0, 1.02, .72, 'x', 30, 'grey'); [p.ring(.482, .022, e, 1.02, .72, 'x', 30, 5, 'grey') for e in (-1.5, -.6, .6, 1.5)]
        for e in (-1.72, -1.05, 1.05, 1.72): p.lathe([(.13, .4), (.13, .5), (.1, .52), (.1, .47), (0, .47)], e, 1.06, .72, 'z', 14, 'grey') if abs(e) < 1.5 else p.box(.26, .24, .12, e, 1.06, 1.16, .02, 'grey'); p.lathe([(.09, .475), (0, .475)], e, 1.06, .72, 'z', 12, 'glass') if abs(e) < 1.5 else p.cube(.17, .15, .02, e, 1.06, 1.23, 'glass')
        for q in (-1, 1): p.push(T(q*1.36, .34, -.55) @ RY(q*pi/2)); p.box(.62, .9, .06, 0, .55, 0, .02, 'grey'); [p.cube(.08, .05, .04, .3, .3+.5*k, .04, 'dark') for k in (0, 1)]; p.pop()
        p.rungs(0, .4, 1.6, -1.31, 'z-', .38, .33, .11)


def fungo(p, x, y, z, r=.42, h=.86, wheel=False):
    """One of her deck's ventilators: a flat round lid over a tapered neck, standing on four splayed feet of plate."""
    p.lathe([(r*.62, 0), (r*.6, h*.18), (r*.78, h*.42), (r*.92, h*.52), (r*1.0, h*.56), (r*1.0, h*.66), (r*.94, h*.7), (r*.94, h*.78), (r*1.04, h*.8), (r*1.04, h*.88), (r*.8, h*.95), (r*.2, h), (0, h)], x, y, z, 'y', 22, 'grey')
    for k in range(4): p.push(T(x, y, z) @ RY(pi/4+pi/2*k)); p.side([(r*.55, 0), (r*1.12, 0), (r*.62, h*.38)], .035, 0, mat='grey'); p.pop()
    if wheel: p.rod((x, y+h, z), (x, y+h+.2, z), .025, 6, 'dark'); p.handwheel(r*.72, x, y+h+.2, z, ax='y', mat='dark', knob=False)


# ---- the light guns ------------------------------------------------------------------------------------------------------------------
def barrel37(g, x, ty, tz):
    """One long slim barrel, its spring casing, the tall cone at its muzzle."""
    g.lathe([(0, .16), (.075, .16), (.075, .5), (.058, .54), (.058, 1.1), (.044, 1.16), (.038, 1.7), (.036, 1.78), (.05, 1.84), (.074, 2.12), (.074, 2.16), (.058, 2.16), (.03, 1.9), (0, 1.9)], x, ty, tz, 'z', 14, 'gun')
    for z in (.56, .8, 1.04): g.ring(.06, .009, x, ty, tz+z, 'z', 12, 4, 'gun')


def twin37(b, g):
    """The 37 mm Breda twin: two guns a foot apart between tall curved cheeks, a hooded breech casing over them, the clips on their trays, a man's seat and his wheels either side."""
    ty, tz = 1.42, -.05
    b.lathe([(0, 0), (.78, 0), (.78, .05), (.7, .09), (.5, .14), (.46, .3), (.5, .34), (.5, .4), (0, .4)], ax='y', seg=32, mat='grey'); b.bolts(16, .72, 0, .05, 0, r=.022)
    for q in (-1, 1):
        o = [(-.52, .38), (.36, .38), (.3, .8), (.22, ty-.05), (.16, ty+.12), (0, ty+.2), (-.16, ty+.12), (-.26, ty-.1), (-.42, .9)]; b.side(o, .05, q*.4, mat='grey'); b.tube([(q*.4, y, z) for z, y in o], .02, 5, 'grey', closed=True); b.cyl(.1, .1, q*.45, ty, tz, 'x', 16, .012, 'grey')
        b.box(.2, .3, .36, q*.56, .86, .1, .03, 'grey'); b.handwheel(.17, q*.58, 1.0, -.2, ax='z', mat='dark', knob=True); b.rod((q*.58, 1.0, -.05), (q*.58, 1.0, -.2), .018, 6, 'dark'); b.lathe([(.12, 0), (.12, .1), (0, .1)], q*.66, .9, .16, 'x' if q > 0 else '-x', 14, 'dark')
        b.tube([(q*.44, .42, -.3), (q*.68, .5, -.6), (q*.7, .62, -.78)], .03, 7, 'grey'); b.lathe([(0, 0), (.16, 0), (.2, .04), (.18, .055), (0, .03)], q*.7, .66, -.78, 'y', 16, 'dark'); b.box(.32, .24, .035, q*.7, .94, -.96, .012, 'canvas'); [b.tube([(q*.7+e, .68, -.92), (q*.7+e, .94, -.98)], .013, 4, 'dark') for e in (-.09, .09)]
        b.box(.34, .03, .3, q*.7, .3, -.28, .006, 'dark'); b.tube([(q*.46, .36, -.2), (q*.7, .3, -.28)], .02, 5, 'grey')
        b.tube([(q*.42, 1.5, .02), (q*.5, 1.78, -.1)], .016, 5, 'grey'); [b.ring(r, .006, q*.5, 1.86, -.1, 'z', 14, 3, 'dark') for r in (.12, .06)]; b.rod((q*.5, 1.73, -.1), (q*.5, 1.99, -.1), .005, 4, 'dark'); b.rod((q*.38, 1.86, -.1), (q*.62, 1.86, -.1), .005, 4, 'dark')
    g.box(.66, .24, .52, 0, ty, tz-.1, .04, 'grey'); g.side([(-.62, -.06), (.08, -.06), (.08, .2), (-.12, .3), (-.44, .3), (-.62, .16)], .62, 0, mat='grey', c=.03) if False else None
    with g.at(T(0, ty, tz)): g.side([(-.66, -.12), (.14, -.12), (.14, .17), (-.08, .27), (-.46, .27), (-.66, .12)], .6, 0, mat='grey', c=.03); g.tube([(-.3, .2, -.12), (-.3, .31, -.2), (.3, .31, -.2), (.3, .2, -.12)], .02, 5, 'grey')
    for x in (-.17, .17):
        barrel37(g, x, ty, tz); g.cyl(.042, .95, x, ty-.13, tz+.55, 'z', 10, .008, 'grey'); g.box(.2, .03, .36, x*2.6, ty+.08, tz-.32, .006, 'dark'); [g.lathe([(.022, 0), (.022, .16), (.01, .23), (0, .24)], x*2.6, ty+.12, tz-.46+.07*k, 'y', 6, 'brass') for k in range(5)]
    return ty, tz


def single37(b, g):
    """The free-standing 37 mm of her forecastle: one gun on a low splayed stand, a round shield of plate cut for the barrel, the layer at its shoulder rests."""
    ty, tz = 1.2, 0.0; b.lathe([(0, 0), (.62, 0), (.62, .05), (.5, .08), (.3, .26), (.2, .5), (.18, .84), (.24, .88), (0, .88)], ax='y', seg=26, mat='grey'); b.bolts(12, .56, 0, .05, 0, r=.02)
    for a in range(5): b.push(RY(2*pi*a/5)); b.side([(.24, .06), (.56, .06), (.24, .4)], .024, 0, mat='grey'); b.pop()
    for q in (-1, 1): b.side([(-.14, .84), (.14, .84), (.12, ty+.08), (-.12, ty+.08)], .045, q*.2, mat='grey'); b.cyl(.07, .08, q*.23, ty, tz, 'x', 14, .01, 'grey')
    b.tube([(.22, .9, -.08), (.42, .7, -.44), (.42, .66, -.62)], .024, 6, 'grey'); b.lathe([(0, 0), (.15, 0), (.18, .04), (0, .03)], .42, .68, -.64, 'y', 14, 'dark'); b.handwheel(.14, .32, 1.02, -.18, ax='z', mat='dark', knob=True); b.box(.14, .2, .2, -.3, 1.02, -.05, .02, 'grey'); b.handwheel(.14, -.32, 1.02, -.2, ax='z', mat='dark', knob=True)
    g.box(.2, .22, .66, 0, ty, tz-.22, .03, 'grey'); barrel37(g, 0, ty, tz); g.cyl(.04, .9, 0, ty-.12, tz+.5, 'z', 10, .008, 'grey'); g.box(.24, .03, .32, .22, ty+.07, tz-.3, .006, 'dark'); [g.lathe([(.022, 0), (.022, .16), (.01, .23), (0, .24)], .24, ty+.1, tz-.42+.07*k, 'y', 6, 'brass') for k in range(4)]
    g.tube([(-.1, ty-.02, tz-.5), (-.24, ty-.06, tz-.8), (-.24, ty-.02, tz-1.0)], .02, 5, 'dark'); g.tube([(.1, ty-.02, tz-.5), (.24, ty-.06, tz-.8), (.24, ty-.02, tz-1.0)], .02, 5, 'dark'); [g.ring(r, .006, 0, ty+.3, tz-.1, 'z', 14, 3, 'dark') for r in (.1, .05)]; g.rod((0, ty+.1, tz-.1), (0, ty+.4, tz-.1), .008, 4, 'dark')
    return ty, tz


def twin20(b, g):
    """The 20 mm Breda twin: two guns, one set a little behind and over the other, on a turning stand; the layer's pan at the end of its long arm, the ring sight."""
    ty, tz = 1.3, .0; b.lathe([(0, 0), (.56, 0), (.56, .05), (.44, .09), (.28, .3), (.2, .52), (.2, .74), (.3, .8), (.3, .88), (0, .88)], ax='y', seg=24, mat='grey'); b.bolts(12, .5, 0, .05, 0, r=.018)
    for q in (-1, 1): b.side([(-.2, .84), (.2, .84), (.14, ty+.1), (-.12, ty+.1)], .04, q*.24, mat='grey'); b.cyl(.07, .07, q*.27, ty, tz, 'x', 14, .01, 'grey')
    b.tube([(0, .8, -.2), (0, .56, -.5), (0, .5, -.78)], .035, 7, 'grey'); b.lathe([(0, 0), (.16, 0), (.2, .04), (.18, .055), (0, .03)], 0, .56, -.8, 'y', 16, 'dark'); b.box(.32, .22, .035, 0, .84, -.98, .012, 'canvas'); [b.tube([(e, .6, -.92), (e, .84, -1.0)], .012, 4, 'dark') for e in (-.09, .09)]; [b.handwheel(.13, q*.3, 1.0, -.24, ax='z', mat='dark', knob=True) for q in (-1, 1)]; b.box(.5, .025, .2, 0, .24, -.6, .006, 'dark'); b.tube([(0, .5, -.5), (0, .25, -.6)], .02, 5, 'grey')
    g.box(.4, .16, .3, 0, ty, tz, .02, 'grey')
    for x, y, z in ((-.12, .06, 0), (.12, -.03, .02)):
        g.box(.1, .13, .62, x, ty+y, tz-.24, .015, 'gun'); g.lathe([(0, .05), (.045, .05), (.045, .34), (.03, .37), (.026, .8), (.022, 1.3), (.034, 1.34), (.04, 1.52), (.03, 1.52), (.012, 1.4), (0, 1.4)], x, ty+y, tz, 'z', 12, 'gun'); g.ring(.04, .008, x, ty+y, tz+.42, 'z', 10, 3, 'gun'); g.box(.3, .03, .12, x+(.17 if x > 0 else -.17), ty+y+.03, tz-.12, .006, 'brass')
    [g.ring(r, .005, 0, ty+.42, tz-.05, 'z', 14, 3, 'dark') for r in (.11, .055)]; g.rod((0, ty+.08, tz-.05), (0, ty+.53, tz-.05), .008, 4, 'dark'); g.rod((-.11, ty+.42, tz-.05), (.11, ty+.42, tz-.05), .005, 4, 'dark')
    return ty, tz


KINDS = {'t381': (turret381, 3), 't381f': (turret381f, 3), 't381t': (turret381t, 3), 't152i': (turret152, 3), 'h90': (house90, 1), 'aa37i': (twin37, 2), 'aa37is': (single37, 1), 'aa20i': (twin20, 2)}
