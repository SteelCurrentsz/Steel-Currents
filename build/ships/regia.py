"""Steel Currents: Naval Battles. What the Italian Navy's ships carry: her gunhouses, the light
guns, the directors, the round tower's gear. Off photographs of the time and published sizes.
The same rules as usn_cruiser.py: foot at the origin, laid along +Z, what trains in `b`, what
elevates about (0, ty, tz) in `g`. Outer shapes for a game: nothing inside them is drawn."""
from ijn import *
from ijn import rungs_, rings_, side_
from marine import rivets_
from usn_battleship import side
from usn_cruiser import raft_flat
from kriegsmarine import smooth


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


def turret381(b, g, tub=False, floats=0, GX=(-2.64, 0, 2.64), W=1.0, bk=1.0, bl=1.0, dx=0.0, sw=.74):
    """A house of flat plates: a sloping face, flanks that lean in to a ridge across the roof two metres abaft its middle, the roof
    falling from it fore and aft; behind the ridge the rangefinder's two great rounded boxes hang outboard. `tub`: the high round
    stand of two 37 mm twins on her after roof; `floats`: how many life floats lie on the fore one. `GX`: where her barrels stand; `W`: how broad the
    house is, `dx`: how far in the boxes stand; `bk`, `bl`: how thick and how long the barrels are; `sw`: half the breadth of a slot."""
    ty, tz = 1.6, 2.4; S = R381; F, H = [Vector((x*W, .1, z)) for x, z in S['foot']], [Vector((x*W, h, z)) for (x, z), h in zip(S['head'], S['h'])]; mx = lambda v: Vector((-v.x, v.y, v.z)); c0 = (0, 1.4, -2)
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
        x0, x1, z0, z1, y0, y1 = 3.6-dx, 6.65-dx, -9.95, -5.7, .42, 2.5; r = .3; n = 4
        def slab_(k, y): o = rrect(x0+k, z0+k, x1-k, z1-k, max(.06, r-k), n); return [(q*x, y-.1*max(0, (x-5.2+dx)/1.5)*(1 if y > 1.5 else 0), z) for x, z in o]
        R = [slab_(.3, y0), slab_(.14, y0+.05), slab_(.03, y0+.16), slab_(0, y0+.34), slab_(0, y1-.3), slab_(.04, y1-.13), slab_(.15, y1-.03), slab_(.32, y1)]; b.loft(R if q > 0 else [w[::-1] for w in R], 'grey')
        zc = (z0+z1)/2; b.box(.16, .16, z1-z0-1.0, q*(x1+.02), y0+.62, zc, .04, 'grey'); b.box(1.05, 1.2, .16, q*(x1-.85), 1.5, z1+.02, .05, 'grey'); b.cube(.82, .94, .04, q*(x1-.85), 1.5, z1+.1, 'black'); b.cube(.5, .5, .03, q*(x1-.85), 1.5, z1+.125, 'glass'); b.cube(1.2, .06, .34, q*(x1-.85), 2.17, z1+.16, 'grey')
        for z in (-9.0, -6.7): b.side([(z-.14, .55), (z+.14, .55), (z+.14, .05), (z-.14, .05)], 1.1, q*(4.9-dx), mat='grey', c=.02)
        b.lathe([(.5, 0), (.5, .16), (.42, .24), (0, .27)], q*(5.7-dx), y1-.06, zc+.9, 'y', 24, 'grey'); b.handwheel(.16, q*(5.0-dx), y1+.1, zc-1.1, ax='y', mat='dark', knob=False); b.box(.8, .1, .8, q*(5.0-dx), y1+.02, zc-1.1, .03, 'grey')
        for z in (z0+.9, z0+2.0, z0+3.1): b.cube(.03, 1.5, .1, q*(x1+.008), 1.48, z, 'grey')
        for z in (z0+.45, z1-.45): [b.lathe([(.035, 0), (.03, .03), (0, .036)], q*x1, y0+.5+.3*k, z, 'x' if q > 0 else '-x', 6, 'grey') for k in range(5)]
        for v in (.9, 1.25, 1.6, 1.95): b.tube([(q*(x1-.02), v, z0+1.25), (q*(x1+.13), v, z0+1.25), (q*(x1+.13), v, z0+1.62), (q*(x1-.02), v, z0+1.62)], .017, 4, 'rail')
        # the platform's grab rail abaft her, a door in her rear plate
        b.tube([(q*5.6*W, .08, -3.4), (q*5.95*W, .95, -3.6), (q*5.95*W, .95, -5.0), (q*5.6*W, .08, -5.2)], .025, 6, 'rail')
        x, z = 2.3*W, -11.18; w = math.atan2(3.5-1.4, -(-10.8+11.6)*-1); b.push(T(q*x, .18, z-.02) @ RY(q*(pi-math.atan2(.8, 2.1)))); b.door(0, 0, .0, 'z+', .72, 1.55); b.pop()
        for x, z, r_ in (((3.0, 1.6, .24), (3.1, -4.4, .26)) if floats < 3 else ((3.1, -4.4, .26),)): b.lathe([(r_*.75, -.05), (r_*.75, .26), (r_, .3), (r_, .46), (r_*.7, .56), (0, .58)], q*x, roof(z), z, 'y', 18, 'grey')
        z = -.6
        if floats < 3: b.push(T(q*1.7, roof(z), z) @ RX(rs(z))); b.box(.95, .16, .95, 0, .06, 0, .04, 'grey'); b.cyl(.03, .66, 0, .13, -.5, 'x', 8, .005, 'dark'); b.handwheel(.15, 0, .2, 0, ax='y', mat='dark', knob=False); b.pop()
    # her face: x across it, v up it; the three slots, each with its leather boot hanging under the barrel
    s = math.atan2(1.1, 2.4); LF = math.hypot(1.1, 2.4); Q = lambda x, v, o=0.0: (x, .1+v*math.cos(s)+o*math.sin(s), 6.3-v*math.sin(s)+o*math.cos(s))
    for x in GX:
        w, v0, v1 = sw, .3, LF-.16; fr = [Q(x-w, v0, .03), Q(x-w, v1, .03), Q(x+w, v1, .03), Q(x+w, v0, .03)]; b.tube(fr, .06, 6, 'grey', closed=True); b.add([Q(x-w, v0, .012), Q(x+w, v0, .012), Q(x+w, v1, .012), Q(x-w, v1, .012)], [(0, 1, 2, 3)], 'black')
        n, m = 20, 18; rows = []
        for j in range(n+1):
            t = j/n; v = lerp(v0+.03, v1-.03, t); y_ = math.sin(pi*min(1, t*1.02))**.5; rows.append([Q(x+(w-.03)*k*(1-.1*y_*(1-k*k)), v-.26*y_*(1-t)*(1-k*k), .05+(.82*y_*(1-abs(k)**2.4)**.7*(1-.55*max(0, t-.5))+.3*math.exp(-((t-.45)/.2)**2)*(1-k*k))*(1+.05*math.cos(13*pi*t+2*k)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
        for k in range(8): v = lerp(v0+.12, v1-.12, k/7); [b.cube(.07, .07, .06, *Q(x+q*w, v, .06), 'dark', RX(-s)) for q in (-1, 1)]
    for x in [(a+c)/2 for a, c in zip(GX, GX[1:])]: b.beam(Q(x, .12, .02), Q(x, LF-.05, .02), .2, .04, 'grey'); [b.tube([Q(x-.16, v, 0), Q(x-.16, v, .13), Q(x+.16, v, .13), Q(x+.16, v, 0)], .016, 4, 'rail') for v in (.4, .75, 1.1, 1.45, 1.8, 2.15, 2.5)]
    for i in range(20): b.lathe([(.032, 0), (.026, .024), (0, .03)], *Q((-4.2+8.4*i/19)*W, .12, .0), 'z', 6, 'grey')
    # on her roof: the butt straps, the sighting hood by the ridge, her floats
    for z, w in ((2.9, 3.85), (.4, 4.1), (-4.9, 3.95), (-7.4, 3.75)):
        if tub and z < -4: continue
        with b.at(T(0, roof(z), z) @ RX(rs(z))): b.box(2*w*W, .04, .32, 0, .015, 0, .01, 'grey'); [rivets_(b, ((-w+.2)*W, .035, e), ((w-.2)*W, .035, e), 18, 'y', .024) for e in (-.1, .1)]
    b.beam((-4.3*W, 3.39, -2.3), (4.3*W, 3.39, -2.3), .34, .05, 'grey'); b.box(1.0, .46, .9, 0, 3.5, -3.3, .07, 'grey'); b.cube(.66, .18, .03, 0, 3.56, -2.84, 'glass'); b.cube(.84, .05, .2, 0, 3.72, -2.8, 'grey')
    for i in range(floats):
        x, z = (2*(i % 2)-1)*2.05, ((2.75, -.55, -4.2, -7.3) if floats > 4 else (3.1, -.35))[i//2]                                    # round, under lashed canvas
        with b.at(T(x, roof(z)+.02, z) @ RX(rs(z))): b.lathe([(1.3, -.02), (1.3, .05), (1.38, .09), (1.42, .2), (1.38, .32), (1.26, .39), (.9, .43), (.4, .46), (0, .465)], ax='y', seg=44, mat='canvas'); [b.beam((1.39*math.sin(a), .03, 1.39*math.cos(a)), (1.43*math.sin(a), .24, 1.43*math.cos(a)), .05, .03, 'wood') for a in [2*pi*(k+.5)/16 for k in range(16)]]
    if tub:                                                                                                                  # its floor well up over the after roof, two and two steps up to it
        z, y = -9.1, 4.15; o = lambda k: [(x*k, z+w*k) for x, w in oval(2.05, 3.95, 44, .5)]; o2 = lambda k: [(w*k, z+x*k) for x, w in oval(2.05, 3.95, 44, .5)][::-1]; q_ = o2(1.0); b.prism(o2(.96), 2.3, y-.12, 'grey', bottom=False, top=False); b.prism(q_, y-.13, y, 'grey', top=False); b.prism(q_, y, y+.002, 'deck', bottom=False)
        sh = outset(q_, .0, True); shield(b, q_ if sum(a[0]*c[1]-c[0]*a[1] for a, c in zip(q_, q_[1:]+q_[:1])) < 0 else q_[::-1], y-.13, y+1.12, closed=True, every=1.2)
        b.tube([(x*1.003, 3.3, w) for x, w in o2(.965)], .03, 5, 'grey', closed=True)
        for q in (-1, 1): b.box(.8, .6, .45, q*.95, y+.32, z-1.35, .03, 'grey'); b.box(.8, .6, .45, q*2.75, y+.32, z+.0 if False else z-.0, .03, 'grey', RY(pi/2)) if False else None
        [b.tube([(x-.17, v, z+1.99), (x-.17, v, z+2.15), (x+.17, v, z+2.15), (x+.17, v, z+1.99)], .017, 4, 'rail') for x in (0,) for v in (3.5, 3.85, 4.2, 4.55, 4.9)]
    for x in GX:                                                                                                                        # her barrels: a long smooth taper out of the boot, the step where the jacket ends, the plain rounded muzzle
        B_ = lambda o: [(r_*bk, 3.1+(z_-3.1)*bl) for r_, z_ in o]
        g.lathe(B_([(.9, 3.1), (.93, 3.55), (.86, 3.9), (.78, 4.15), (.7, 4.3), (.6, 4.35)]), x, ty, tz, 'z', 30, 'dark'); g.lathe(B_([(0, 3.2), (.68, 3.2), (.68, 4.6), (.65, 4.75), (.63, 4.77), (.6, 6.9), (.555, 9.0), (.5, 11.2), (.435, 13.4), (.375, 14.95), (.365, 15.35), (.355, 15.55), (.32, 15.62), (.205, 15.62), (.195, 15.4), (.195, 14.4), (0, 14.4)]), x, ty, tz, 'z', 34, 'grey'); [g.ring(r_, .022, x, ty, tz+z, 'z', 34, 5, 'grey') for r_, z in B_(((.69, 4.65), (.605, 6.9)))]; r_, z = B_([(.66, 4.8)])[0]; g.ring(r_, .05, x, ty, tz+z, 'z', 30, 6, 'canvas')
    return ty, tz


def turret381t(b, g): return turret381(b, g, True, 4)
def turret381f(b, g): return turret381(b, g, False, 8)
# the twin 457 mm of a ship never finished: the same navy's house, two broad slots in its face
def turret457(b, g): return turret381(b, g, False, 2, GX=(-1.95, 1.95), W=.94, bk=1.2, bl=1.1, dx=.35, sw=.92)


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
def house90(b, g, GX=(0,), R=2.02):
    """A drum cut off aslant: low before the gun, high behind it, one tall slot up the slope of it for the long slim barrel, an ear-shaped sighting port
    low on either bow; under it the platform's skirt of canvas."""
    ty, tz = 1.12, .1; Rz = 2.18; N = 64; a_ = [2*pi*i/N for i in range(N)]; low, high = .72, 2.42; zf, zb = 1.95, -1.85
    top = lambda z: min(high, max(low, lerp(low, high, (zf-z)/(zf-zb))))
    ring = lambda k, y=None, dy=0.0: [(R*k*math.sin(t), (top(Rz*k*math.cos(t)) if y is None else y)+dy, Rz*k*math.cos(t)) for t in a_]
    b.loft([ring(1.0, .0), ring(1.0, .1), ring(.985, .55), ring(.97), ring(.94, None, .035), ring(.86, None, .06), ring(.4, None, .07), ring(.02, None, .07)], 'grey')
    e = R-2.02; b.lathe([(0, -.36), (2.1+e, -.36), (2.32+e, -.3), (2.36+e, -.02), (2.28+e, .03), (0, .03)], ax='y', seg=56, mat='grey')                                       # the working ring it stands in, the canvas laced round it
    n = 72; w = lambda i, y: 2.385+e+.022*math.sin(i*2.1)+.012*math.sin(i*5.3+y*7); V = [(w(i, y)*math.sin(2*pi*i/n), y, w(i, y)*math.cos(2*pi*i/n)) for y in (-.02, -.2, -.42) for i in range(n)]; b.add(V, [((j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n, j*n+i) for j in range(2) for i in range(n)], 'canvas'); b.ring(2.4+e, .03, 0, -.03, 0, 'y', 56, 5, 'grey')
    s = math.atan2(high-low, zf-zb); Q = lambda x, z, o=0.0: (x, top(z)+.05+o*math.cos(s), z+o*math.sin(s))
    for x0 in GX: [b.tube([Q(x0+x, z, .03) for z in (1.86, 1.0, 0, -.9, -1.5)], .035, 5, 'grey') for x in (-.3, .3)]                                                         # the slot, its lips, the black behind them
    for x0 in GX: b.tube([Q(x0-.3, -1.5, .03), Q(x0, -1.68, .03), Q(x0+.3, -1.5, .03)], .035, 5, 'grey'); b.add([Q(x0+x, z, .028) for z in (1.86, .9, 0, -.9, -1.5) for x in (-.29, .29)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)], 'black'); b.box(.62, .5, .1, x0, .42, Rz*math.sqrt(max(.2, 1-(x0/R)**2)), .03, 'grey')
    [b.tube([(.985*R*math.sin(t), .56, .985*Rz*math.cos(t)) for t in a_], .02, 4, 'grey', closed=True)]
    for q in (-1, 1):
        t = q*(.74 if len(GX) < 2 else 1.02); x, z = R*math.sin(t), Rz*math.cos(t)                                                                                                       # the ear-shaped ports, their brows
        with b.at(T(x*.985, .5, z*.985) @ RY(t)): b.lathe([(.27, -.03), (.27, .07), (.2, .09), (.2, .03), (0, .03)], ax='z', seg=22, mat='grey'); b.lathe([(.19, .035), (0, .035)], ax='z', seg=16, mat='black'); b.tube([(-.3, .02, .06), (-.26, .24, .1), (0, .34, .11), (.26, .24, .1), (.3, .02, .06)], .035, 6, 'grey')
        t = q*2.5; x, z = R*math.sin(t)*.98, Rz*math.cos(t)*.98
        with b.at(T(x, .12, z) @ RY(t)): b.door(0, 0, 0, 'z+', .6, 1.35)
        for k in range(5): v = .35+.36*k; t = q*1.72; c = lambda r_, d: (R*.985*r_*math.sin(t+d), v, Rz*.985*r_*math.cos(t+d)); b.tube([c(.99, -.08), c(1.06, -.08), c(1.06, .08), c(.99, .08)], .015, 4, 'rail')
        for z in (.7, -.5): b.lathe([(.1, 0), (.1, .1), (.06, .14), (0, .14)], *Q(q*(1.0 if len(GX) < 2 else 1.35), z, .02), 'y', 12, 'grey')
    for t in (1.25, -1.25, 2.75, -2.75, 3.14): b.tube([(R*k_*math.sin(t), y, Rz*k_*math.cos(t)) for k_, y in ((1.003, .1), (.99, .55), (.974, top(Rz*.97*math.cos(t))))], .016, 4, 'grey')
    [b.lathe([(.024, 0), (.02, .02), (0, .025)], R*1.0*math.sin(t), .16, Rz*1.0*math.cos(t), 'y', 5, 'grey') for t in a_[::2]]
    # the barrel, its jacket, the shutter it carries up the slot
    for x0 in GX:
        g.lathe([(0, .5), (.16, .5), (.16, 1.75), (.13, 1.82), (.12, 2.6), (.1, 3.3), (.085, 4.1), (.085, 4.2), (.1, 4.24), (.1, 4.38), (.088, 4.42), (.05, 4.42), (.048, 4.2), (0, 4.2)], x0, ty, tz, 'z', 18, 'grey'); g.ring(.165, .02, x0, ty, tz+1.75, 'z', 18, 4, 'grey')
        g.lathe([(.28, 1.62), (.26, 1.75), (.2, 1.86), (.16, 1.9), (0, 1.9)], x0, ty, tz, 'z', 16, 'canvas')
    return ty, tz


def house90d(b, g): return house90(b, g, (-.52, .52), 2.3)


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


# ---- the 203 mm twin of the Trento class ------------------------------------------------------------------------------------------------
def turret203i(b, g):
    """Two 203 mm close together in one cradle: a low skirt, over it a house of flat plates laid back all round, its face in two flats
    with a round-headed slot for each gun, its roof rising to a ridge two thirds aft; the rangefinder's boxes at its after corners."""
    ty, tz = 1.16, .75; GX = (-.52, .52); V_ = lambda *q: [Vector(v) for v in q]; c0 = (0, 1.1, -.3)
    A = V_((1.95, .06, 2.95), (2.45, .06, 1.7), (2.5, .06, -2.3), (1.75, .06, -3.1)); F = V_((1.95, .5, 2.95), (2.45, .5, 1.7), (2.5, .5, -2.3), (1.75, .5, -3.1)); H = V_((1.5, 1.72, 2.05), (1.98, 1.98, 1.1), (2.08, 2.42, -1.5), (1.5, 2.2, -2.95))
    mx = lambda v: Vector((-v.x, v.y, v.z)); b.lathe([(0, -.14), (2.66, -.14), (2.76, -.08), (2.76, .02), (2.68, .07), (0, .07)], ax='y', seg=56, mat='grey'); b.ring(2.78, .022, 0, -.03, 0, 'y', 56, 5, 'grey'); b.bolts(40, 2.6, 0, .07, 0, r=.022)
    for q in (0, 1):
        a, f, h = ([mx(v) for v in o] for o in (A, F, H)) if q else (A, F, H)
        for i in range(3): facet(b, [a[i], a[i+1], f[i+1], f[i]], n=c0); facet(b, [f[i], f[i+1], h[i+1], h[i]], n=c0)
    for a, c in ((A, F), (F, H)): facet(b, [a[0], c[0], mx(c[0]), mx(a[0])], n=c0); facet(b, [a[3], c[3], mx(c[3]), mx(a[3])], n=c0)
    for i in range(3): facet(b, [H[i], H[i+1], mx(H[i+1]), mx(H[i])], n=(0, -9, 0))
    roof = lambda z: lerp(1.98, 2.42, (1.1-z)/2.6) if z > -1.5 else lerp(2.42, 2.2, (-1.5-z)/1.45); rs = lambda z: math.atan2(.44, 2.6) if z > -1.5 else -math.atan2(.22, 1.45)
    b.tube([(x*1.004, .5, z*1.004) for x, z in mirror([(v.x, v.z) for v in F])], .03, 5, 'grey', closed=True); b.tube([(x*1.004, .1, z*1.004) for x, z in mirror([(v.x, v.z) for v in A])], .026, 5, 'grey', closed=True)
    for z in (.2, -1.5): w = lerp(1.98, 2.08, (1.1-z)/2.6); b.tube([(-w, roof(z), z), (w, roof(z), z)], .018, 4, 'grey')
    for q in (-1, 1):
        s = lambda v: (q*v.x, v.y, v.z); b.tube([s(v) for v in H], .024, 5, 'grey'); X = 'x' if q > 0 else '-x'
        for i in range(4): b.tube([s(A[i]), s(F[i]), s(H[i])], .022, 5, 'grey')
        P_ = lambda i, u, t: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[i], F[i+1], H[i], H[i+1], u, t); at = lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))
        rivets_(b, s(A[1].lerp(F[1], .5)+Vector((.012, 0, -.1))), s(A[2].lerp(F[2], .5)+Vector((.012, 0, .1))), 20, X, .018); rivets_(b, s(F[1].lerp(H[1], .1)+Vector((.014, 0, -.1))), s(F[2].lerp(H[2], .1)+Vector((.014, 0, .1))), 20, X, .018)
        for u in (.36, .7): b.tube([at(1, u, .02, .012), at(1, u, .5, .016), at(1, u, .98, .012)], .015, 4, 'grey')
        for k in range(6): t = .1+.155*k; a, c = P_(1, .74, t), P_(1, .81, t); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, .13))), tuple(c @ Vector((0, 0, 0)))], .014, 4, 'rail')
        M_ = P_(0, .5, .62); c = M_ @ Vector((0, 0, 0)); n = (M_ @ Vector((0, 0, 1)))-c                                      # the layer's and the trainer's ports in the corner plates
        with b.at(T(*c) @ RY(math.atan2(n.x, n.z)) @ RX(-math.asin(n.y))): b.box(.42, .32, .12, 0, 0, .03, .025, 'grey'); b.cube(.28, .14, .03, 0, 0, .09, 'black'); b.cube(.5, .04, .18, 0, .19, .09, 'grey')
        # the rangefinder's box, its shuttered window, its brackets
        z0, z1, x0, x1, y0, y1 = -3.02, -1.75, 1.9, 3.12, 1.62, 2.42; n = 4; r = .16
        def ring_(k, y): return [(q*x, y, z) for x, z in rrect(x0+k, z0+k, x1-k, z1-k, max(.04, r-k), n)]
        R = [ring_(.14, y0), ring_(.04, y0+.05), ring_(0, y0+.16), ring_(0, y1-.16), ring_(.04, y1-.05), ring_(.14, y1)]; b.loft(R if q > 0 else [w[::-1] for w in R], 'grey')
        b.box(.52, .46, .1, q*2.78, 2.04, z1+.02, .02, 'grey'); b.cube(.38, .3, .03, q*2.78, 2.04, z1+.075, 'black'); b.cube(.24, .18, .02, q*2.78, 2.04, z1+.095, 'glass'); b.cube(.62, .035, .2, q*2.78, 2.3, z1+.1, 'grey')
        for z in (-2.8, -1.98): b.side([(z-.05, 1.62), (z+.05, 1.62), (z+.05, 1.1), (z-.05, 1.1)], .5, q*2.42, mat='grey', c=.01)
        for k in range(4): b.cube(.016, .5, .05, q*(x1+.006), 2.02, z0+.22+.28*k, 'grey')
        with b.at(T(q*1.0, .62, -3.09) @ RY(pi) @ RX(-.08)): b.door(0, 0, 0, 'z+', .62, 1.3)
        b.push(T(q*1.05, roof(-.7), -.7) @ RX(rs(-.7))); b.box(.66, .1, .66, 0, .03, 0, .03, 'grey'); b.cyl(.022, .48, 0, .08, -.36, 'x', 8, .004, 'dark'); b.handwheel(.11, 0, .12, 0, ax='y', mat='dark', knob=False); b.pop()
        for z, r_ in ((.5, .16), (-2.2, .18)): b.lathe([(r_*.7, -.06), (r_*.7, .16), (r_, .2), (r_, .32), (r_*.65, .4), (0, .42)], q*(1.35 if z > 0 else 1.15), roof(z), z, 'y', 16, 'grey')
        b.tube([(q*1.45, roof(-2.6)-.02, -2.6), (q*1.45, roof(-2.6)+.34, -2.6), (q*1.6, roof(-1.7)+.34, -1.7), (q*1.6, roof(-1.7)-.02, -1.7)], .016, 5, 'rail')
    b.lathe([(.2, 0), (.2, .1), (.15, .14), (.15, .36), (.22, .42), (.22, .52), (.14, .6), (0, .62)], 0, roof(-1.9), -1.9, 'y', 18, 'grey')
    # her face: a round-headed slot for each gun, a canvas apron in it, the barrels
    A0, B0 = F[0], H[0]; l = math.hypot(A0.z-B0.z, B0.y-A0.y); a_ = math.atan2(A0.z-B0.z, B0.y-A0.y); Q = lambda x, v, o=0.0: (x, A0.y+v*math.cos(a_)+o*math.sin(a_), A0.z-v*math.sin(a_)+o*math.cos(a_))
    for x in GX:
        w, v0, v1 = .4, .1, l-.1; arc = [(w*math.cos(t), v1-w+w*math.sin(t)) for t in [pi*i/12 for i in range(13)]]; o = [(w, v0)]+arc+[(-w, v0)]
        b.tube([Q(x+u, v, .02) for u, v in o], .035, 5, 'grey', closed=True); b.add([Q(x+u, v, .01) for u, v in o], [tuple(range(len(o)))], 'black')
        n, m = 14, 12; rows = []
        for j in range(n+1):
            t = j/n; v = lerp(v0+.03, v1-.03, t); wv = w-.03 if v < v1-w else max(.02, math.sqrt(max(0, w*w-(v-v1+w)**2))-.03); y_ = math.sin(pi*t)**.5; rows.append([Q(x+wv*k, v, .03+.42*y_*(1-abs(k)**2.6)**.8*(1-.45*max(0, t-.5))*(1+.05*math.cos(9*pi*t)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
        g.lathe([(.36, 1.5), (.38, 1.95), (.35, 2.2), (.32, 2.34), (.26, 2.38)], x, ty, tz, 'z', 20, 'dark'); g.lathe([(0, 1.8), (.3, 1.8), (.3, 2.9), (.265, 2.96), (.25, 4.1), (.21, 4.2), (.18, 6.4), (.145, 8.5), (.14, 8.72), (.165, 8.9), (.165, 9.14), (.15, 9.2), (.108, 9.2), (.104, 8.9), (.104, 8.3), (0, 8.3)], x, ty, tz, 'z', 24, 'grey'); g.ring(.28, .025, x, ty, tz+2.93, 'z', 24, 5, 'canvas')
    return ty, tz


# ---- the 100 mm twin, light guns of 13 mm ---------------------------------------------------------------------------------------------------
def twin100i(b, g):
    """Two 100 mm guns close together in one cradle, behind a tall narrow shield open at the back: its face bent over into its roof in one long
    curve, its upright edges rounded, a slot up the middle for the pair of them."""
    ty, tz = 1.6, -.15; W, r, w, ft = 1.2, .34, .44, .3; X = lambda q: 'x' if q > 0 else '-x'
    b.lathe([(0, 0), (1.0, 0), (1.0, .07), (.9, .11), (.9, .2), (0, .2)], ax='y', seg=40, mat='grey'); b.bolts(24, .95, 0, .07, 0, r=.02); b.lathe([(.55, .18), (.45, .7), (.38, 1.15), (0, 1.15)], ax='y', seg=24, mat='dark')
    b.prism(mirror([(1.0, -1.35), (W-.03, -1.1), (W-.03, .9), (.8, 1.2)]), ft-.05, ft, 'dark')
    c = [(1.18, ft), (1.18, .8), (1.18, 1.3)]+[(1.18-1.05*(1-math.cos(a)), 1.3+1.05*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 9)]]+[(-.5, 2.38), (-1.3, 2.38)]           # the plate's run from her foot over to the back of her roof
    N = []
    for i, (z, y) in enumerate(c): a, d = c[max(0, i-1)], c[min(len(c)-1, i+1)]; t = Vector((d[0]-a[0], d[1]-a[1])).normalized(); N.append((t.y, -t.x))                                  # out of the plate
    xs = [w, .6, .74, W-r]+[W-r+r*math.sin(pi/2*k/5) for k in range(1, 6)]; dp = lambda x: r-math.sqrt(max(0, r*r-max(0, x-(W-r))**2))
    for q in (-1, 1):
        for e in (0, .028):
            V = [(q*(x-(e if x > W-.01 else 0)), y-n[1]*(dp(x)+e), z-n[0]*(dp(x)+e)) for (z, y), n in zip(c, N) for x in xs]; m = len(xs); fs = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(len(c)-1) for i in range(m-1)]; flip = (q > 0) == (e > 0); b.add(V, [f[::-1] if flip else f for f in fs], 'grey')
        ed = [(z-n[0]*r, y-n[1]*r) for (z, y), n in zip(c, N)]; fl = ed+[(-1.3, .95), (-.95, ft)]; b.side(fl, .03, q*(W-.016), mat='grey', c=.005); b.tube([(q*(W-.01), y, z) for z, y in fl[-3:]], .02, 5, 'grey'); b.tube([(q*w, y-n[1]*.01, z-n[0]*.01) for (z, y), n in zip(c, N)], .028, 5, 'grey')
        b.tube([(q*w, 2.38, -1.3), (q*(W-r), 2.38, -1.3), (q*(W-.1), 2.28, -1.3), (q*W, 2.04, -1.3)], .022, 5, 'grey')
        for z in (-.75, -.15, .42): b.box(.026, 1.6, .06, q*(W+.008), 1.16, z, .008, 'grey')
        rivets_(b, (q*(W+.004), ft+.1, .78), (q*(W+.004), ft+.1, -.85), 12, X(q), .016); rivets_(b, (q*(W+.004), 1.9, .3), (q*(W+.004), 1.98, -1.2), 10, X(q), .016)
        b.push(T(q*(W+.004), 1.45, .14) @ RY(q*pi/2)); b.box(.4, .32, .05, 0, 0, .012, .015, 'grey'); b.cube(.26, .16, .02, 0, 0, .04, 'black'); b.cube(.46, .03, .13, 0, .18, .055, 'grey'); b.pop()
        for k in range(5): v = .5+.32*k; b.tube([(q*(W-.01), v, -.95), (q*(W+.12), v, -.95), (q*(W+.12), v, -1.22), (q*(W-.01), v, -1.22)], .013, 4, 'rail')
        b.box(.24, .42, .3, q*.86, .95, .3, .03, 'grey'); b.handwheel(.16, q*.86, 1.02, .08, ax='z', mat='dark', knob=True); b.rod((q*.86, 1.02, .28), (q*.86, 1.02, .08), .02, 6, 'dark'); b.rod((q*.86, ft, -.3), (q*.86, .72, -.3), .032, 8, 'grey'); b.box(.3, .05, .28, q*.86, .75, -.3, .02, 'canvas'); b.box(.28, .24, .04, q*.86, .95, -.46, .015, 'canvas'); b.cyl(.04, .42, q*.86, 1.4, .42, 'z', 12, .008, 'dark')
        b.box(.3, .66, .4, q*.88, .63, -.98, .03, 'grey'); [b.lathe([(.07, 0), (.07, .05), (.05, .06), (0, .06)], q*(.79+.18*k), .96, -.98, 'y', 12, 'brass') for k in (0, 1)]
        b.side([(-.4, .8), (.42, .8), (.22, ty+.13), (-.2, ty+.13)], .06, q*.5, mat='grey'); b.cyl(.13, .09, q*.55, ty, tz, 'x', 18, .015, 'grey')
        b.box(.26, .2, .05, q*.82, .72, 1.19, .012, 'grey'); b.cube(.15, .07, .02, q*.82, .73, 1.22, 'black')
    b.box(2*w+.06, .34, .04, 0, ft+.17, 1.17, .01, 'grey'); b.beam((-w, 2.38, -1.3), (w, 2.38, -1.3), .05, .06, 'grey')
    g.box(.8, .38, 1.4, 0, ty, tz-.1, .05, 'grey'); g.box(.74, .32, .28, 0, ty, tz-.92, .04, 'dark')
    for x in (-.25, .25): g.box(.22, .28, .4, x, ty, tz-1.02, .03, 'grey'); g.lathe([(.07, 0), (.07, .03), (0, .03)], x, ty, tz-1.22, '-z', 12, 'brass')
    for x in (-.25, 0, .25): g.cyl(.07 if x else .085, 1.4, x, ty+.27, tz+.1, 'z', 16, .015, 'grey'); g.cyl(.045, .1, x, ty+.27, tz+.85, 'z', 12, .01, 'dark')
    R = .8; k = 10; V = [(e*.41, ty+R*math.sin(a), tz+R*math.cos(a)) for a in [lerp(-.6, .95, i/k) for i in range(k+1)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(k)], 'grey')
    for e in (-1, 1): g.add([(e*.41, ty, tz)]+[(e*.41, ty+R*math.sin(a), tz+R*math.cos(a)) for a in [lerp(-.6, .95, i/k) for i in range(k+1)]], [((0, i+1, i+2) if e < 0 else (0, i+2, i+1)) for i in range(k)], 'grey')
    for x in (-.25, .25): g.lathe([(0, .7), (.145, .7), (.145, 1.3), (.125, 1.35), (.125, 1.95), (.108, 2.0), (.095, 2.9), (.08, 3.7), (.092, 3.76), (.092, 3.9), (.082, 3.94), (.052, 3.94), (.05, 3.84), (.05, 3.2), (0, 3.2)], x, ty, tz, 'z', 20, 'gun'); g.ring(.132, .012, x, ty, tz+1.33, 'z', 18, 5, 'grey')
    g.beam((-.25, ty+.1, tz+1.1), (.25, ty+.1, tz+1.1), .1, .08, 'grey'); return ty, tz


def twin13i(b, g):
    """The 13 mm Breda twin on its thin column: two guns side by side, their curved magazines over them, two arched shoulder rests."""
    ty, tz = 1.35, 0.0; b.lathe([(0, 0), (.36, 0), (.36, .04), (.26, .08), (.13, .24), (.1, .5), (.1, 1.02), (.15, 1.06), (.15, 1.14), (0, 1.14)], ax='y', seg=18, mat='grey'); b.bolts(8, .31, 0, .04, 0, r=.016)
    for a in (0, pi/2, pi, -pi/2): b.push(RY(a)); b.side([(.1, .06), (.32, .06), (.1, .42)], .025, 0, mat='grey'); b.pop()
    for q in (-1, 1): b.side([(-.09, 1.1), (.09, 1.1), (.06, ty+.06), (-.06, ty+.06)], .025, q*.17, mat='grey'); b.cyl(.04, .04, q*.19, ty, tz, 'x', 12, .006, 'grey')
    g.box(.3, .1, .26, 0, ty, tz, .015, 'grey')
    for q in (-1, 1):
        x = q*.1; g.box(.075, .11, .6, x, ty+.02, tz-.2, .012, 'gun'); g.lathe([(0, .05), (.036, .05), (.036, .3), (.024, .33), (.02, .95), (.028, .98), (.034, 1.12), (.026, 1.12), (.01, 1.04), (0, 1.04)], x, ty+.02, tz, 'z', 10, 'gun'); [g.ring(.03, .005, x, ty+.02, tz+.36+.09*k, 'z', 8, 3, 'gun') for k in range(5)]
        g.tube([(x, ty+.06, tz-.14), (x, ty+.22, tz-.12), (x, ty+.36, tz-.04)], .035, 4, 'gun', sq=(.05, .13)); g.tube([(x, ty, tz-.45), (q*.16, ty-.04, tz-.62), (q*.2, ty-.1, tz-.72), (q*.2, ty-.3, tz-.74)], .018, 5, 'dark')
    g.ring(.12, .005, 0, ty+.3, tz+.02, 'z', 14, 3, 'dark'); g.rod((0, ty+.05, tz+.02), (0, ty+.42, tz+.02), .007, 4, 'dark'); g.rod((-.12, ty+.3, tz+.02), (.12, ty+.3, tz+.02), .005, 4, 'dark'); return ty, tz


# ---- the 320 mm of the rebuilt Dorias and Cavours -----------------------------------------------------------------------------------------
def turret320(b, g, n=3, stand_=False, sight_=False):
    """The old 305 mm houses with their guns bored out: plumb sides rounded in to a face that is laid back, a roof level aft and falling
    ahead. Three guns or two. `stand_`: the broad round-ended stand of two 37 mm twins over the rangefinder at its rear; `sight_`: the
    round armoured director on its roof."""
    ty, tz = 1.35, 1.9; W = 1.0 if n == 3 else .86; GX = (-2.3, 0, 2.3) if n == 3 else (-1.15, 1.15); V_ = lambda q: [Vector((x*W, y, z)) for x, y, z in q]; c0 = (0, 1.2, -1.5)
    F = V_(((2.75, .08, 4.15), (3.25, .08, 3.85), (3.62, .08, 3.2), (3.85, .08, 1.9), (3.9, .08, -2.2), (3.85, .08, -6.1), (3.6, .08, -6.75), (3.0, .08, -7.1))); H = V_(((2.55, 1.95, 3.15), (3.05, 1.98, 2.85), (3.4, 2.04, 2.3), (3.62, 2.16, 1.3), (3.72, 2.76, -2.0), (3.72, 2.8, -6.0), (3.48, 2.8, -6.62), (2.9, 2.8, -6.98)))
    mx = lambda v: Vector((-v.x, v.y, v.z)); m = len(F); b.lathe([(0, -.2), (4.86, -.2), (5.0, -.12), (5.0, .0), (4.9, .06), (0, .06)], ax='y', seg=72, mat='grey'); b.ring(5.02, .028, 0, -.06, 0, 'y', 72, 5, 'grey'); b.bolts(60, 4.75, 0, .06, 0, r=.03)
    for q in (0, 1):
        f, h = ([mx(v) for v in F], [mx(v) for v in H]) if q else (F, H)
        for i in range(m-1): facet(b, [f[i], f[i+1], h[i+1], h[i]], n=c0)
    for i in (0, m-1): facet(b, [F[i], H[i], mx(H[i]), mx(F[i])], n=c0)
    e = .09; hi = [Vector((v.x-e*(1.1 if i < 6 else .5), v.y+.04, v.z+(-e if i < 2 else e if i > 5 else 0))) for i, v in enumerate(H)]
    for a, c in ((H, hi), ([mx(v) for v in H], [mx(v) for v in hi])): [facet(b, [a[i], a[i+1], c[i+1], c[i]], n=(0, 0, -2)) for i in range(m-1)]
    for i in (0, m-1): facet(b, [H[i], mx(H[i]), mx(hi[i]), hi[i]], n=(0, 0, -2))
    for i in range(m-1): facet(b, [hi[i], hi[i+1], mx(hi[i+1]), mx(hi[i])], n=(0, -9, 0))
    roof = lambda z: .04+(lerp(1.98, 2.16, (2.85-z)/1.55) if z > 1.3 else lerp(2.16, 2.76, (1.3-z)/3.3) if z > -2 else 2.8); rs = lambda z: math.atan2(.6, 3.3) if -2 < z < 1.3 else math.atan2(.18, 1.55) if z >= 1.3 else 0
    b.tube([(x*1.004, .14, z*1.003) for x, z in mirror([(v.x, v.z) for v in F])], .05, 6, 'grey', closed=True)
    for z in (1.3, -2.0, -4.4): w = 3.55*W; b.tube([(-w, roof(z)+.004, z), (w, roof(z)+.004, z)], .02, 4, 'grey')
    for q in (-1, 1):
        s = lambda v: (q*v.x, v.y, v.z); b.tube([s(v) for v in H], .03, 5, 'grey'); X = 'x' if q > 0 else '-x'
        for i in (0, 3, 4, 5, 7): b.tube([s(F[i]), s(H[i])], .026, 5, 'grey')
        P_ = lambda i, u, t: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[i], F[i+1], H[i], H[i+1], u, t); at = lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))
        for i, k in ((3, 18), (4, 18)): rivets_(b, s(F[i].lerp(H[i], .09)+Vector((.02, 0, -.1))), s(F[i+1].lerp(H[i+1], .09)+Vector((.02, 0, .1))), k, X, .026); rivets_(b, s(F[i].lerp(H[i], .93)+Vector((.012, 0, -.1))), s(F[i+1].lerp(H[i+1], .93)+Vector((.012, 0, .1))), k, X, .022)
        for i, u in ((3, .5), (4, .5)): b.tube([at(i, u, .02, .008), at(i, u, .98, .008)], .02, 4, 'grey')
        for k in range(8): t = .1+.105*k; a, c = P_(4, .12, t), P_(4, .19, t); b.tube([tuple(a @ Vector((0, 0, 0))), tuple(a @ Vector((0, 0, .15))), tuple(c @ Vector((0, 0, .15))), tuple(c @ Vector((0, 0, 0)))], .017, 4, 'rail')
        for t in (.36, .7): b.tube([at(3, .12, t), at(3, .13, t, .12), at(3, .85, t, .12), at(3, .86, t)], .018, 5, 'rail')
        for i, u, t in ((2, .5, .6), (3, .3, .52)):                                                                             # the layers' ports, each under a brow
            M_ = P_(i, u, t); c = M_ @ Vector((0, 0, 0)); v = (M_ @ Vector((0, 0, 1)))-c
            with b.at(T(*c) @ RY(math.atan2(v.x, v.z)) @ RX(-math.asin(v.y))): b.box(.6, .42, .16, 0, 0, .03, .03, 'grey'); b.cube(.4, .18, .03, 0, -.01, .12, 'black'); b.cube(.74, .05, .24, 0, .25, .1, 'grey')
        if stand_:
            # the rangefinder's box out of either flank under the stand, its shuttered window ahead
            x0, x1, z0, z1, y0, y1 = 3.0*W, 5.05, -6.95, -4.75, 1.35, 2.62; r = .22; ring_ = lambda k, y: [(q*x, y, z) for x, z in rrect(x0+k, z0+k, x1-k, z1-k, max(.05, r-k), 4)]; R = [ring_(.2, y0), ring_(.05, y0+.06), ring_(0, y0+.2), ring_(0, y1-.14), ring_(.04, y1-.04), ring_(.1, y1)]; b.loft(R if q > 0 else [w[::-1] for w in R], 'grey')
            b.box(.86, .74, .12, q*(x1-.62), 1.98, z1+.02, .03, 'grey'); b.cube(.64, .52, .03, q*(x1-.62), 1.98, z1+.085, 'black'); b.cube(.4, .3, .03, q*(x1-.62), 1.98, z1+.105, 'glass'); b.cube(.98, .05, .26, q*(x1-.62), 2.4, z1+.13, 'grey'); [b.cube(.02, .9, .07, q*(x1+.008), 1.98, z0+.35+.5*k, 'grey') for k in range(4)]
            for z in (-6.3, -5.4): b.side([(z-.07, y0+.05), (z+.07, y0+.05), (z+.07, .5), (z-.07, .5)], .9, q*3.75, mat='grey', c=.02)
            b.lathe([(1.18, 2.92), (1.18, 2.98), (0, 2.98)], q*3.35, 0, -5.8, 'y', 32, 'grey')
            for x, z, r_ in ((2.5, 1.9, .2),): b.lathe([(r_*.75, -.05), (r_*.75, .22), (r_, .26), (r_, .4), (r_*.7, .5), (0, .52)], q*x*W, roof(z), z, 'y', 16, 'grey')
        else:
            # the arms of its rangefinder low through its flanks, a hooded square end to each
            b.lathe([(.5, 3.7), (.5, 3.98), (.34, 4.06), (.32, 5.2), (.4, 5.24), (.4, 5.62), (.34, 5.7), (0, 5.7)], 0, 1.2, -5.3, 'x' if q > 0 else '-x', 22, 'grey'); b.box(.42, .56, .34, q*5.38, 1.2, -4.98, .03, 'grey'); b.cube(.28, .32, .03, q*5.38, 1.2, -4.8, 'glass'); b.cube(.56, .04, .3, q*5.38, 1.52, -4.9, 'grey')
            for x, z, r_ in ((2.5, 1.9, .2), (2.7, -4.9, .24), (1.2, -6.2, .2)): b.lathe([(r_*.75, -.05), (r_*.75, .22), (r_, .26), (r_, .4), (r_*.7, .5), (0, .52)], q*x*W, roof(z), z, 'y', 16, 'grey')
            b.tube([(q*3.3, 2.82, -2.4), (q*3.3, 3.2, -2.4), (q*3.3, 3.2, -5.6), (q*3.3, 2.82, -5.6)], .02, 5, 'rail')
        for z in ((-1.0,) if sight_ else (-1.0, -3.3)): b.push(T(q*1.55*W, roof(z), z) @ RX(rs(z))); b.box(.86, .13, .86, 0, .04, 0, .04, 'grey'); b.cyl(.028, .6, 0, .1, -.46, 'x', 8, .005, 'dark'); b.handwheel(.14, 0, .16, 0, ax='y', mat='dark', knob=False); b.pop()
        with b.at(T(q*1.7*W, .16, -7.06) @ RY(pi) @ RX(-.04)): b.door(0, 0, 0, 'z+', .7, 1.6)
        b.rungs(q*.55, .3, 2.7, -7.05, 'z-', .36, .33, .12) if q > 0 else None
    if not stand_: b.lathe([(.3, 0), (.3, .1), (.22, .16), (.22, .6), (.34, .68), (.34, .86), (.2, 1.0), (0, 1.02)], 0, 2.84, -5.0, 'y', 20, 'grey')
    # her face: a tall round-headed slot for each gun, a leather boot, the barrel
    A0, B0 = F[0], H[0]; l = math.hypot(A0.z-B0.z, B0.y-A0.y); a_ = math.atan2(A0.z-B0.z, B0.y-A0.y); Q = lambda x, v, o=0.0: (x, A0.y+v*math.cos(a_)+o*math.sin(a_), A0.z-v*math.sin(a_)+o*math.cos(a_))
    for x in GX:
        w, v0, v1 = .62, .3, l-.06; arc = [(w*math.cos(t), v1-w+w*math.sin(t)) for t in [pi*i/14 for i in range(15)]]; o = [(w, v0)]+arc+[(-w, v0)]; b.tube([Q(x+u, v, .03) for u, v in o], .05, 5, 'grey', closed=True); b.add([Q(x+u, v, .014) for u, v in o], [tuple(range(len(o)))], 'black'); k_, j_ = 14, 12; rows = []
        for j in range(k_+1):
            t = j/k_; v = lerp(v0+.03, v1-.03, t); wv = w-.04 if v < v1-w else max(.03, math.sqrt(max(0, w*w-(v-v1+w)**2))-.04); y_ = math.sin(pi*t)**.5; rows.append([Q(x+wv*k, v, .04+.62*y_*(1-abs(k)**2.6)**.8*(1-.4*max(0, t-.5))*(1+.04*math.cos(9*pi*t)*(t < .5))) for k in [2*i/j_-1 for i in range(j_+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(j_+1)+i, j*(j_+1)+i+1, (j+1)*(j_+1)+i+1, (j+1)*(j_+1)+i) for j in range(k_) for i in range(j_)], 'dark')
        g.lathe([(.5, 1.6), (.54, 2.1), (.5, 2.4), (.46, 2.6), (.4, 2.66)], x, ty, tz, 'z', 22, 'dark'); g.lathe([(0, 1.9), (.44, 1.9), (.44, 3.1), (.4, 3.2), (.38, 4.6), (.345, 4.7), (.31, 7.2), (.25, 10.0), (.245, 10.25), (.28, 10.42), (.28, 10.66), (.255, 10.72), (.17, 10.72), (.165, 10.3), (.165, 9.5), (0, 9.5)], x, ty, tz, 'z', 26, 'grey'); g.ring(.42, .032, x, ty, tz+3.14, 'z', 24, 5, 'canvas')
    if stand_:
        y = 2.92; o = mirror(smooth([(1.2, -7.35), (3.6, -7.35), (4.7, -7.0), (5.2, -5.9), (4.9, -4.7), (4.0, -4.25), (2.2, -4.3), (.8, -4.25)], 3)); b.prism(o, y-.12, y, 'grey', top=False); b.prism(o, y-.002, y+.0, 'deck', bottom=False); shield(b, o, y-.12, y+.92, closed=True, every=1.05); [b.beam((q*x, 2.7, -7.0), (q*x, 2.7, -4.6), .08, .2, 'grey') for q in (-1, 1) for x in (1.2, 2.6)]
        for q in (-1, 1): b.box(.8, .66, .42, q*1.7, y+.34, -6.9, .03, 'grey'); b.box(.8, .66, .42, q*1.7, y+.34, -4.75, .03, 'grey')
        b.box(1.0, .5, .7, 0, y+.25, -5.8, .04, 'grey')
    if sight_:
        z = .2; y = roof(z); b.lathe([(1.5, y-.3), (1.5, y+.16), (1.3, y+.3), (1.26, y+1.35), (1.3, y+1.4), (1.3, y+2.55), (1.24, y+2.66), (.8, y+2.76), (0, y+2.8)], 0, 0, z, 'y', 44, 'grey'); [b.ring(r_, .026, 0, y+v, z, 'y', 44, 5, 'grey') for r_, v in ((1.51, .1), (1.31, 1.42), (1.31, 2.5))]
        for k in range(10): b.push(T(0, 0, z) @ RY(2*pi*(k+.5)/10)); b.cube(.12, 1.0, .018, 0, y+1.95, 1.304, 'grey'); b.pop()
        for a in (0, .7, -.7, 1.5, -1.5): b.push(T(0, y+2.1, z) @ RY(a)); b.box(.56, .3, .14, 0, 0, 1.32, .03, 'grey'); b.cube(.4, .13, .03, 0, 0, 1.4, 'black'); b.cube(.66, .04, .22, 0, .19, 1.38, 'grey'); b.pop()
        b.lathe([(.2, 0), (.2, .18), (.13, .22), (.13, .55), (.2, .6), (.2, .76), (0, .8)], .3, y+2.76, z+.3, 'y', 14, 'dark'); b.push(T(0, 0, z) @ RY(pi)); b.rungs(0, y+.3, y+2.6, 1.3, 'z+', .34, .33, .11); b.pop()
    return ty, tz


def turret320t(b, g): return turret320(b, g, 3)
def turret320w(b, g): return turret320(b, g, 2, True, True)
def turret320x(b, g): return turret320(b, g, 2, True)


# ---- the 135 mm triple ----------------------------------------------------------------------------------------------------------------------
def turret135(b, g, GX=(-1.02, 0, 1.02), W=1.0):
    """Three 135 mm close together in a low house: round behind, its sides drawn in to a narrow face laid back in two flats, its roof a little domed."""
    ty, tz = 1.15, 1.0; arc = [pi/2+pi/2*i/7 for i in range(8)]; pl = lambda k, h, r, zf, xf: [(xf*W, h, zf), ((xf+.35*k)*W, h, zf-.3)]+[(r*W*math.sin(a), h, -.35+r*1.02*math.cos(a)) for a in arc]
    A = pl(1, .1, 2.42, 2.95, 1.72); B_ = pl(1, 1.0, 2.36, 2.75, 1.66); C = pl(.9, 1.78, 2.16, 1.85, 1.6); D_ = pl(.8, 1.95, 1.75, 1.45, 1.3); mx = lambda o: [(-x, y, z) for x, y, z in o]; full = lambda o: o[:-1]+[(0, o[0][1], o[-1][2])]+mx(o[:-1])[::-1]
    b.lathe([(0, -.14), (2.6, -.14), (2.7, -.08), (2.7, .02), (2.62, .08), (0, .08)], ax='y', seg=52, mat='grey'); b.ring(2.72, .022, 0, -.03, 0, 'y', 52, 5, 'grey'); b.bolts(36, 2.55, 0, .08, 0, r=.022); b.loft([full(o)[::-1] for o in (A, B_, C, D_)], 'grey'); [b.tube(full(o), .022, 5, 'grey', closed=True) for o in (B_, C)]; b.tube([(x*1.005, .14, z*1.004) for x, _, z in full(A)], .032, 5, 'grey', closed=True)
    for q in (-1, 1):
        s = lambda v: (q*v[0], v[1], v[2])
        for i in (0, 1, 3, 5, 7): b.tube([s(A[i]), s(B_[i]), s(C[i]), s(D_[i])], .018, 4, 'grey')
        b.push(T(q*1.9*W, 1.38, 2.18) @ RY(q*.72) @ RX(-.5)); b.box(.46, .34, .14, 0, 0, .02, .03, 'grey'); b.cube(.3, .15, .03, 0, 0, .1, 'black'); b.cube(.56, .04, .2, 0, .2, .08, 'grey'); b.pop()
        for k in range(4): b.tube([(q*2.36*W, .35+.36*k, -.2), (q*(2.36*W+.14), .35+.36*k, -.2), (q*(2.36*W+.14), .35+.36*k, -.56), (q*2.36*W, .35+.36*k, -.56)], .015, 4, 'rail')
        b.push(T(q*1.5*W, .16, -2.14) @ RY(pi-q*.68)); b.door(0, 0, .04, 'z+', .62, 1.2); b.pop(); b.box(.66, .1, .66, q*.95, 1.98, -.7, .03, 'grey'); b.handwheel(.11, q*.95, 2.08, -.7, ax='y', mat='dark', knob=False); b.lathe([(.13, 0), (.13, .2), (.19, .24), (.19, .36), (.12, .42), (0, .44)], q*1.2, 1.94, .6, 'y', 14, 'grey')
    b.lathe([(.26, 0), (.26, .1), (.2, .14), (.2, .32), (.28, .38), (.28, .5), (.18, .58), (0, .6)], 0, 1.95, -1.3, 'y', 18, 'grey')
    A0, B0 = Vector(B_[0]), Vector(C[0]); l = math.hypot(A0.z-B0.z, B0.y-A0.y); a_ = math.atan2(A0.z-B0.z, B0.y-A0.y); Q = lambda x, v, o=0.0: (x, A0.y+v*math.cos(a_)+o*math.sin(a_), A0.z-v*math.sin(a_)+o*math.cos(a_))
    for x in GX:
        w, v0, v1 = .34, -.04, l-.08; o = [(w, v0), (w, v1-.12), (w-.12, v1), (-w+.12, v1), (-w, v1-.12), (-w, v0)]; b.tube([Q(x+u, v, .025) for u, v in o], .032, 5, 'grey', closed=True); b.add([Q(x+u, v, .012) for u, v in o], [tuple(range(len(o)))], 'black'); n, m = 12, 10; rows = []
        for j in range(n+1): t = j/n; v = lerp(v0+.02, v1-.03, t); y_ = math.sin(pi*t)**.5; rows.append([Q(x+(w-.03)*k, v, .03+.36*y_*(1-abs(k)**2.6)**.8*(1-.4*max(0, t-.45))*(1+.05*math.cos(9*pi*t)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
        b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
        g.lathe([(.28, 1.3), (.3, 1.6), (.27, 1.85), (.23, 1.96), (.2, 2.0)], x, ty, tz, 'z', 18, 'dark'); g.lathe([(0, 1.5), (.22, 1.5), (.22, 2.3), (.195, 2.36), (.18, 3.2), (.155, 4.4), (.122, 5.6), (.115, 5.78), (.135, 5.9), (.135, 6.06), (.12, 6.1), (.072, 6.1), (.07, 5.9), (.07, 5.4), (0, 5.4)], x, ty, tz, 'z', 20, 'grey'); g.ring(.21, .02, x, ty, tz+2.32, 'z', 20, 5, 'canvas')
    return ty, tz


def turret135d(b, g): return turret135(b, g, (-.62, .62), .86)


def capped_funnel(A, zc, a_, b_, yb, yr, yt, ca, cb, foot='plain', N=56, hoops=6, bars=(-.8, 0, .8)):
    """One of her rebuilt ships' funnels: a tall oval of plate in hoops, a collar at its mouth, a black hood over that slants up from its after edge
    and is plumb in front; steam pipes up its fore and after faces, rungs, sirens. (a_, b_): its half-breadths at foot and head, each as (foot, head)."""
    a = lambda y: lerp(*a_, (y-yb)/(yr-yb)); b = lambda y: lerp(*b_, (y-yb)/(yr-yb)); ring = lambda y, k=1.0, e=0.0: [(x*k+e*x/a(y), y, zc+q*k+e*q/b(y)) for x, q in oval(a(y), b(y), N, .32)]; y0 = yb+.7
    A.loft([ring(yb-.02, 1.06), ring(yb+.5, 1.06), ring(yb+.7, 1.0)], 'grey', caps=False); A.tube(ring(yb+.5, 1.063), .034, 5, 'grey', closed=True); A.tube(ring(yb+.05, 1.066), .036, 5, 'grey', closed=True)
    lv = [lerp(y0, yr, i/hoops) for i in range(hoops+1)]; A.loft([ring(y) for y in lv], 'grey', caps=False)
    for y in lv[1:-1]: A.tube(ring(y, 1, .006), .026, 5, 'grey', closed=True)
    for i in range(0, N, 4): A.tube([ring(y, 1, .006)[i] for y in (lv[0], yr-.3)], .02, 4, 'grey')
    A.loft([ring(yr-.3), ring(yr-.12, 1, .14), ring(yr, 1, .18), ring(yr+.08, 1, .14), ring(yr+.08, .9)], 'grey', caps=False); A.tube(ring(yr-.02, 1, .18), .05, 6, 'grey', closed=True)
    H = yt-yr; zt = lambda q: min(1, max(0, (q+cb)/(2*cb*.86)))**.62; hood = lambda y_, k: [(x*k, y_, zc+q*k) for x, q in oval(ca, cb, N, .25)]
    lip = [(x*(.985-.1*zt(q)), yr+.1+(H-.1)*zt(q)*(1-.06*(abs(x)/ca)**2.4), zc+q*.985-.12*zt(q)) for x, q in oval(ca, cb, N, .25)]; inn = [(x*.955, y-.04, zc+(z-zc)*.955) for x, y, z in lip]; lowr = [(x*.9, yr+.12, zc+(z-zc)*.9) for x, y, z in lip]
    md = [tuple(lerp(p, q, .55) for p, q in zip(u, v)) for u, v in zip(hood(yr+.02, 1.0), lip)]; A.loft([hood(yr-.05, 1.0), hood(yr+.12, 1.0), md, lip], 'black', caps=False); A.loft([lip, inn, lowr], 'black', caps=False); A.prism([(x, z) for x, _, z in lowr], yr+.05, yr+.12, 'black', bottom=False); A.tube(lip, .045, 6, 'black', closed=True)
    top = lambda q: yr+.1+(H-.1)*zt(q)
    for e in bars: A.tube([(e, top(q*cb)-.12, zc+q*cb*.95) for q in (-.9, -.5, -.12, .28, .66, .93)], .04, 5, 'black')
    for q in (-.6, -.2, .2, .6): w = ca*math.sqrt(max(0, 1-abs(q)**2.4))*.9; A.beam((-w, top(q*cb)-.16, zc+q*cb*.95), (w, top(q*cb)-.16, zc+q*cb*.95), .05, .1, 'black')
    at = lambda i, y, e: ring(y, 1, e)[i % N]
    for i, r_, y1 in ((12, .12, yr+.9), (16, .12, yr+.9), (9, .09, yr-1.2), (19, .09, yr-1.2), (40, .14, yr+.8), (44, .14, yr+.8), (37, .1, yr-.8), (47, .1, yr-.8)):
        top_ = min(y1, yr-.35); pts = [at(i, y, r_+.04) for y in (lv[0]+.02, lerp(lv[0], yr, .4), lerp(lv[0], yr, .75)) if y < top_-.05]+[at(i, top_, r_+.04)]
        if y1 > yr: pts += [at(i, yr-.1, r_+.26), at(i, y1, r_+.26)]
        A.tube(pts, r_, 10, 'grey'); [A.box(r_*2+.1, .06, r_*2+.12, *at(i, lerp(lv[0], yr, t), r_*.7), .01, 'grey') for t in (.2, .5, .8)]; A.ring(r_+.01, .022, *pts[-1], 'y', 10, 4, 'black')
    for s, i in ((1, 0), (-1, N//2)):
        for k in range(int((yr-.5-lv[0])/.36)): y = lv[0]+.3+.36*k; p, m = at(i, y, 0), at(i, y, .13); A.tube([(p[0], y, p[2]-.2), (m[0], y, m[2]-.2), (m[0], y, m[2]+.2), (p[0], y, p[2]+.2)], .016, 4, 'rail')
        p = at(i, yr-2.4, .0); A.push(T(p[0], p[1], p[2]-1.0) @ RY(s*pi/2)); A.box(.7, .5, .08, 0, 0, .03, .03, 'grey'); A.cube(.5, .05, .1, 0, .16, .08, 'grey'); A.pop()
        q = at(i, yr-.9, .42); A.lathe([(.05, 0), (.06, .12), (.1, .2), (.2, .46), (.22, .48), (.18, .44), (0, .28)], q[0]-s*.38, q[1], q[2]+.9, 'x' if s > 0 else '-x', 16, 'brass')


def turret152m(b, g):
    """The same three 152 mm as a cruiser's turret: a rangefinder's arms low through its rear, a hooded end to each."""
    r = turret152(b, g, False)
    for q in (-1, 1): b.lathe([(.42, 2.55), (.42, 2.84), (.28, 2.9), (.27, 3.5), (.34, 3.54), (.34, 3.92), (.28, 3.98), (0, 3.98)], 0, 1.3, -2.45, 'x' if q > 0 else '-x', 20, 'grey'); b.box(.38, .5, .3, q*3.7, 1.3, -2.16, .03, 'grey'); b.cube(.24, .28, .03, q*3.7, 1.3, -2.0, 'glass'); b.cube(.5, .04, .28, q*3.7, 1.59, -2.08, 'grey')
    return r


# ---- the 75 mm of the last studies: in a low round house, and on a pedestal behind a shield open at its back ----------------------------------
def barrel75(g, ty, tz):
    g.lathe([(0, .35), (.13, .35), (.13, 1.25), (.108, 1.3), (.1, 1.9), (.078, 2.5), (.066, 2.92), (.1, 2.97), (.1, 3.2), (.086, 3.24), (.04, 3.24), (.038, 3.0), (0, 3.0)], 0, ty, tz, 'z', 18, 'grey'); g.ring(.132, .016, 0, ty, tz+1.22, 'z', 18, 4, 'grey'); g.cyl(.07, 1.0, 0, ty+.2, tz+.75, 'z', 12, .015, 'grey')


def house75(b, g):
    """A low round house of light plate, its roof a shallow dome, one slot up the front of it, the layer's and the trainer's ports either side, a door behind."""
    ty, tz = 1.12, .1; R = 1.42; N = 48; H = 1.72; prof = [(R+.06, .0), (R+.06, .08), (R, .12), (R, .86), (R-.02, H-.34), (R-.09, H-.14), (R-.24, H), (R-.6, H+.12), (.4, H+.19), (0, H+.2)]
    b.lathe(prof, ax='y', seg=N, mat='grey'); b.lathe([(0, -.16), (R+.12, -.16), (R+.2, -.1), (R+.2, 0), (R+.05, .03), (0, .03)], ax='y', seg=N, mat='grey'); b.bolts(24, R+.12, 0, .015, 0, r=.02); b.tube([(R*1.004*math.sin(a), .88, R*1.004*math.cos(a)) for a in [2*pi*i/N for i in range(N)]], .02, 5, 'grey', closed=True)
    pr = lambda y: R if y < .86 else lerp(R, R-.02, (y-.86)/(H-1.2)) if y < H-.34 else R-.02-.5*max(0, y-(H-.34))**1.1
    rows = [(x, y, math.sqrt(max(0, pr(y)**2-x*x))+.012) for y in (.62, .9, 1.2, H-.3) for x in (-.24, 0, .24)]+[(x, H-.05, R-.32) for x in (-.24, 0, .24)]+[(x, H+.14, .55) for x in (-.24, 0, .24)]
    b.add(rows, [(3*j+i, 3*j+i+1, 3*j+i+4, 3*j+i+3) for j in range(5) for i in range(2)], 'black')
    for x in (-.27, .27): b.tube([(x, y, z+.012) for _, y, z in rows[1::3]], .034, 6, 'grey')
    b.tube([(-.27, .6, rows[0][2]+.01), (.27, .6, rows[2][2]+.01)], .034, 6, 'grey'); b.tube([(-.27, H+.15, .52), (0, H+.17, .42), (.27, H+.15, .52)], .034, 6, 'grey')
    for q in (-1, 1):
        with b.at(RY(q*.66)): b.box(.46, .34, .16, 0, 1.16, R+.0, .03, 'grey'); b.cube(.3, .15, .03, 0, 1.15, R+.085, 'black'); b.cube(.56, .04, .24, 0, 1.36, R+.05, 'grey')
        with b.at(RY(q*1.9)): b.port(0, 1.14, R, 'z+', .11)
        for k in range(4): v = .34+.32*k; c = lambda r_, d: ((R+r_)*math.sin(q*1.35+d), v, (R+r_)*math.cos(q*1.35+d)); b.tube([c(-.01, -.1), c(.11, -.1), c(.11, .1), c(-.01, .1)], .013, 4, 'rail')
        for a in (.33, 1.05, 1.6, 2.2, 2.75): b.tube([((r_+.006)*math.sin(q*a), y, (r_+.006)*math.cos(q*a)) for r_, y in ((R, .1), (R, .86), (R-.02, H-.34), (R-.09, H-.14))], .012, 4, 'grey')
        b.lathe([(.12, 0), (.12, .1), (.16, .13), (.16, .22), (.1, .28), (0, .29)], q*.72, H+.1, -.35, 'y', 14, 'grey')
    with b.at(RY(pi)): b.door(0, .12, R, 'z+', .56, 1.24); b.box(.5, .3, .08, .62, .55, R-.18, .02, 'grey', RY(.45))
    b.box(.5, .1, .5, 0, H+.2, -.35, .03, 'grey'); b.handwheel(.11, 0, H+.31, -.35, ax='y', mat='dark', knob=False)
    barrel75(g, ty, tz); g.lathe([(.25, 1.0), (.27, 1.2), (.22, 1.38), (.15, 1.46), (0, 1.46)], 0, ty, tz, 'z', 16, 'canvas'); return ty, tz


def shield75(b, g):
    """The same gun on a tall pedestal: a carriage of two plate cheeks, a shield laid back round its front and sides and open behind, the men's seats and wheels in plain sight."""
    ty, tz = 1.3, -.1; W = .98
    b.lathe([(0, 0), (.95, 0), (.95, .07), (.84, .11), (.7, .16), (.56, .5), (.52, .68), (.62, .74), (.62, .84), (0, .84)], ax='y', seg=36, mat='grey'); b.bolts(18, .89, 0, .07, 0, r=.022)
    c = [(.42, 1.02), (.8, .82), (W, .5), (W+.03, -.05), (W+.03, -.75)]; lo, hi = .42, 1.95; lean = lambda y: 1-.12*(y-lo)/(hi-lo); pt = lambda x, z, y, q, e=0.0: (q*(x*lean(y)-e*(.5 if z > .6 else 1)), y, z*lean(y)-(.14*(y-lo) if z > 0 else 0)-e*(1 if z > .6 else 0))
    for q in (-1, 1):
        for e in (0, .03):
            V = [pt(x, z, y, q, e) for y in (lo, 1.2, hi) for x, z in c]; m = len(c); f = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(2) for i in range(m-1)]; b.add(V, [k[::-1] if (q > 0) == (e > 0) else k for k in f], 'grey')
        rf = [pt(x, z, hi, q) for x, z in c]; b.add([(0*q, p[1]+.02, p[2]) for p in rf]+[(p[0], p[1]+.02, p[2]) for p in rf], [((i, i+1, m+i+1, m+i) if q < 0 else (i, m+i, m+i+1, i+1)) for i in range(m-1)], 'grey') if False else None
        b.tube([pt(x, z, hi, q) for x, z in c], .03, 6, 'grey'); b.tube([pt(x, z, lo, q) for x, z in c], .025, 5, 'grey'); b.tube([pt(*c[0], y, q) for y in (lo, 1.2, hi)], .028, 5, 'grey'); b.tube([pt(*c[-1], y, q) for y in (lo, 1.2, hi)], .025, 5, 'grey')
        for i in (1, 2, 3): b.tube([pt(*c[i], y, q, -.008) for y in (lo, 1.2, hi)], .016, 4, 'grey')
        for y in (.75, 1.2, 1.65): b.rod(pt(c[-1][0]-.03, -.3, y, q), (q*.42, .95+.2*(y-.75), -.1), .022, 5, 'grey') if y != 1.2 else None
        b.box(.3, .18, .06, q*.62, 1.5, .72, .015, 'grey', RY(q*.5)); b.cube(.2, .08, .03, q*.64, 1.5, .77, 'black')
        b.side([(-.36, .82), (.4, .82), (.2, ty+.12), (-.2, ty+.12)], .06, q*.33, mat='grey'); b.cyl(.11, .1, q*.38, ty, tz, 'x', 18, .015, 'grey'); b.box(.2, .3, .24, q*.56, 1.0, .12, .03, 'grey'); b.handwheel(.15, q*.62, 1.06, -.12, ax='z', mat='dark', knob=True); b.rod((q*.62, 1.06, .1), (q*.62, 1.06, -.12), .018, 6, 'dark')
        b.beam((q*.4, .78, -.2), (q*.62, .56, -.72), .05, .08, 'grey'); b.box(.3, .05, .28, q*.62, .72, -.72, .02, 'canvas'); b.box(.28, .22, .04, q*.62, .9, -.86, .015, 'canvas'); b.beam((q*.62, .3, -.35), (q*.62, .3, .25), .2, .03, 'dark'); b.rod((q*.62, .3, -.1), (q*.4, .7, -.05), .025, 6, 'grey')
        b.cyl(.035, .36, q*.6, 1.5, .28, 'z', 12, .008, 'dark')
    b.beam((-.42, hi, c[0][1]*.88-.21), (.42, hi, c[0][1]*.88-.21), .05, .06, 'grey') if False else b.tube([pt(*c[0], hi, -1), pt(*c[0], hi, 1)], .028, 5, 'grey')
    g.box(.5, .32, 1.0, 0, ty, tz-.05, .04, 'grey'); g.box(.32, .28, .34, 0, ty, tz-.68, .03, 'dark'); g.lathe([(.06, 0), (.06, .03), (0, .03)], 0, ty, tz-.85, '-z', 12, 'brass'); g.box(.3, .05, .5, 0, ty-.2, tz-.95, .01, 'dark')
    R = .92; k = 8; V = [(e*.36, ty+R*math.sin(a), tz+R*math.cos(a)) for a in [lerp(-.55, .8, i/k) for i in range(k+1)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(k)], 'grey')
    barrel75(g, ty, tz); return ty, tz


def tubes533q(b, g):
    """Four 533 mm tubes side by side on one turntable."""
    from marine import tubes550
    return tubes550(b, g, 4)


# ---- the Aquila's: the 135 mm single behind its shield, the 65 mm high-angle single, the 20 mm in sixes ---------------------------------------
def single135(b, g):
    """One 135 mm gun behind a tall shield of flat plates: a face laid back, cheeks turned aft, a roof falling ahead, open behind over the loaders' platform."""
    ty, tz = 1.42, .35; c0 = (0, 1.2, -.6)
    b.lathe([(0, -.16), (1.9, -.16), (2.02, -.1), (2.02, .02), (1.94, .08), (0, .08)], ax='y', seg=52, mat='grey'); b.bolts(28, 1.92, 0, .06, 0, r=.024); b.lathe([(.75, .06), (.62, .7), (0, .7)], ax='y', seg=28, mat='dark')
    F = [Vector(v) for v in ((.95, .1, 2.0), (1.52, .1, 1.45), (1.72, .1, .2), (1.72, .1, -1.75))]; H = [Vector(v) for v in ((.8, 2.0, 1.28), (1.3, 2.12, .85), (1.5, 2.46, -.1), (1.5, 2.52, -1.6))]; mx = lambda v: Vector((-v.x, v.y, v.z))
    for q in (0, 1):
        f, h = ([mx(v) for v in o] for o in (F, H)) if q else (F, H)
        for i in range(3):
            facet(b, [f[i], f[i+1], h[i+1], h[i]], n=c0); e = [(v+(Vector((0, 1.2, -.6))-v).normalized()*.035) for v in (f[i], f[i+1], h[i+1], h[i])]; facet(b, e, n=tuple(sum(e, Vector())/4*2-Vector(c0)))
    facet(b, [F[0], H[0], mx(H[0]), mx(F[0])], n=c0); [facet(b, [H[i], H[i+1], mx(H[i+1]), mx(H[i])], n=(0, -9, 0)) for i in range(3)]; [facet(b, [H[i]-Vector((0, .04, 0)), H[i+1]-Vector((0, .04, 0)), mx(H[i+1])-Vector((0, .04, 0)), mx(H[i])-Vector((0, .04, 0))], n=(0, 9, 0)) for i in range(3)]
    for q in (-1, 1):
        s = lambda v: (q*v.x, v.y, v.z); b.tube([s(v) for v in H], .028, 5, 'grey'); b.tube([s(v) for v in F], .03, 5, 'grey'); [b.tube([s(F[i]), s(H[i])], .024, 5, 'grey') for i in range(4)]; X = 'x' if q > 0 else '-x'
        rivets_(b, s(F[2]+Vector((.012, .14, -.05))), s(F[3]+Vector((.012, .14, .08))), 9, X, .018); rivets_(b, s(H[2]+Vector((.014, -.1, -.05))), s(H[3]+Vector((.014, -.1, .08))), 8, X, .016)
        M_ = Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[1], F[2], H[1], H[2], .45, .66); c = M_ @ Vector((0, 0, 0)); v = (M_ @ Vector((0, 0, 1)))-c
        with b.at(T(*c) @ RY(math.atan2(v.x, v.z)) @ RX(-math.asin(v.y))): b.box(.48, .38, .16, 0, 0, .03, .03, 'grey'); b.cube(.32, .16, .03, 0, 0, .12, 'black'); b.cube(.58, .04, .24, 0, .22, .1, 'grey')
        for k in range(5): y = .45+.36*k; b.tube([(q*lerp(1.72, 1.5, (y-.1)/2.4)-q*.01, y, -.95), (q*(lerp(1.72, 1.5, (y-.1)/2.4)+.12), y, -.95), (q*(lerp(1.72, 1.5, (y-.1)/2.4)+.12), y, -1.25), (q*lerp(1.72, 1.5, (y-.1)/2.4)-q*.01, y, -1.25)], .014, 4, 'rail')
        b.box(.28, .5, .36, q*1.2, 1.0, .3, .03, 'grey'); b.handwheel(.17, q*1.2, 1.1, .02, ax='z', mat='dark', knob=True); b.rod((q*1.2, .1, -.5), (q*1.2, .62, -.5), .035, 8, 'grey'); b.box(.34, .06, .32, q*1.2, .66, -.5, .02, 'canvas'); b.side([(-.5, .1), (.75, .1), (.45, ty+.16), (.05, ty+.16)], .07, q*.44, mat='grey'); b.cyl(.15, .1, q*.5, ty, tz, 'x', 20, .015, 'grey')
        b.tube([(q*1.6, .08, -1.8), (q*1.6, .95, -1.8), (q*.5, .95, -2.05), (q*.5, .08, -2.05)], .02, 5, 'rail'); b.box(.6, .6, .4, q*1.1, .4, -1.5, .03, 'grey')
    A, B_ = F[0], H[0]; l = math.hypot(A.z-B_.z, B_.y-A.y); a_ = math.atan2(A.z-B_.z, B_.y-A.y); Q = lambda x, v, o=0.0: (x, A.y+v*math.cos(a_)+o*math.sin(a_), A.z-v*math.sin(a_)+o*math.cos(a_)); w, v0, v1 = .36, .75, l-.08
    b.tube([Q(-w, v0, .02), Q(-w, v1, .02), Q(w, v1, .02), Q(w, v0, .02)], .036, 5, 'grey', closed=True); b.add([Q(-w, v0, .012), Q(w, v0, .012), Q(w, v1, .012), Q(-w, v1, .012)], [(0, 1, 2, 3)], 'black')
    n, m = 12, 10; rows = []
    for j in range(n+1): t = j/n; y_ = math.sin(pi*t)**.55; rows.append([Q(x*(w-.02), lerp(v0+.02, v1-.02, t), .04+.32*y_*(1-abs(x)**2.6)**.8*(1+.05*math.cos(9*pi*t)*(t < .5))) for x in [2*i/m-1 for i in range(m+1)]])
    b.add([p for r_ in rows for p in r_], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')
    g.box(.62, .5, 1.2, 0, ty, tz-.5, .05, 'grey'); g.lathe([(.12, 0), (.12, .05), (0, .05)], 0, ty, tz-1.1, '-z', 14, 'brass'); g.lathe([(.28, 1.2), (.3, 1.5), (.26, 1.68), (.2, 1.74)], 0, ty, tz, 'z', 18, 'dark'); g.lathe([(0, .1), (.21, .1), (.21, 2.1), (.18, 2.16), (.165, 3.2), (.13, 4.6), (.12, 5.0), (.145, 5.08), (.145, 5.25), (.13, 5.3), (.07, 5.3), (.068, 5.0), (0, 5.0)], 0, ty, tz, 'z', 20, 'grey'); return ty, tz


def single65(b, g):
    """The 65 mm: the 75's pedestal and shield a size down."""
    k = .9
    with b.at(Matrix.Scale(k, 4)):
        with g.at(Matrix.Scale(k, 4)): ty, tz = shield75(b, g)
    return ty*k, tz*k


def sextuple20(b, g):
    """Six 20 mm in two rows of three on a stabilised cradle: a round turntable, two cheeks, the men either side behind a low bent shield, drums over the breeches."""
    ty, tz = 1.3, -.05
    b.lathe([(0, 0), (1.02, 0), (1.02, .07), (.92, .12), (.78, .16), (.74, .34), (.82, .4), (.82, .5), (0, .5)], ax='y', seg=36, mat='grey'); b.bolts(18, .96, 0, .07, 0, r=.018)
    for q in (-1, 1):
        b.side([(-.42, .48), (.46, .48), (.24, ty+.14), (-.24, ty+.14)], .06, q*.62, mat='grey'); b.cyl(.12, .1, q*.68, ty, tz, 'x', 18, .015, 'grey'); b.box(.22, .34, .3, q*.84, .92, .1, .03, 'grey'); b.handwheel(.14, q*.9, .98, -.16, ax='z', mat='dark', knob=True); b.rod((q*.9, .98, .08), (q*.9, .98, -.16), .018, 6, 'dark')
        b.beam((q*.7, .46, -.25), (q*.95, .4, -.8), .06, .08, 'grey'); b.box(.32, .05, .3, q*.95, .62, -.82, .02, 'canvas'); b.rod((q*.95, .4, -.8), (q*.95, .6, -.82), .03, 6, 'grey'); b.box(.3, .24, .04, q*.95, .8, -.97, .015, 'canvas'); b.beam((q*.95, .28, -.45), (q*.95, .28, .1), .2, .03, 'dark'); b.rod((q*.95, .28, -.2), (q*.6, .46, -.05), .024, 6, 'grey')
        o = [(.72, .92), (1.08, .74), (1.24, .3), (1.24, -.2)]; m = len(o)
        for e in (0, .025): V = [(q*(x*(1-.06*j)-e), y, z-(.1 if z > .5 else .02)*j-e*(z > .5)) for j, y in enumerate((.42, 1.0, 1.42)) for x, z in o]; f = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(2) for i in range(m-1)]; b.add(V, [k[::-1] if (q > 0) == (e > 0) else k for k in f], 'grey')
        for j, y in ((0, .42), (2, 1.42)): b.tube([(q*x*(1-.06*j), y, z-(.1 if z > .5 else .02)*j) for x, z in o], .02, 5, 'grey')
        b.rod((q*1.2, .75, .1), (q*.72, .7, .05), .022, 5, 'grey'); b.rod((q*.86, .7, .7), (q*.66, .6, .3), .022, 5, 'grey'); b.rod((q*.7, ty+.1, -.05), (q*.92, 1.72, .18), .018, 5, 'dark'); b.ring(.12, .01, q*.92, 1.78, .2, 'z', 16, 4, 'dark'); [b.rod((q*.92-.12*c, 1.78-.12*s_, .2), (q*.92+.12*c, 1.78+.12*s_, .2), .006, 3, 'dark') for c, s_ in ((1, 0), (0, 1))]
    g.box(1.12, .52, .7, 0, ty, tz-.02, .04, 'grey'); g.cube(1.0, .4, .3, 0, ty, tz-.5, 'dark')
    for x in (-.36, 0, .36):
        for y in (-.14, .14):
            g.lathe([(0, .3), (.05, .3), (.05, .62), (.036, .66), (.032, 1.2), (.026, 1.72), (.04, 1.76), (.04, 1.92), (.03, 1.94), (.014, 1.94), (.013, 1.8), (0, 1.8)], x, ty+y, tz, 'z', 12, 'gun'); g.box(.12, .1, .3, x, ty+y, tz-.74, .015, 'dark')
        g.box(.2, .2, .3, x, ty+.34, tz-.1, .03, 'grey'); [g.cube(.14, .012, .24, x, ty+.45+.0*k, tz-.1, 'brass') for k in (0,)]
    return ty, tz


def gufo(B, x, y, z, yaw=0.0):
    """The EC.3 ter "Gufo" set's aerial: a turning post, two boxes side by side, each with a horn's square mouth."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.lathe([(.62, 0), (.62, .12), (.42, .2), (.36, .7), (.46, .76), (.46, .92), (0, .92)], ax='y', seg=26, mat='grey'); B.box(2.5, .1, .5, 0, .98, 0, .02, 'grey')
        for x_ in (-.66, .66):
            G = [[(x_+sx*w/2, 1.62+sy*h/2, z_) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z_, w, h in ((-.62, .34, .34), (-.2, .42, .42), (.62, 1.12, 1.12), (.68, 1.16, 1.16))]; B.loft(G, 'grey', caps=False); B.add(G[0], [(3, 2, 1, 0)], 'grey'); B.tube(G[3], .03, 5, 'grey', closed=True); B.add([(x_+sx*.42, 1.62+sy*.42, .24) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], 'black')
            for t in (-.28, 0, .28): B.rod((x_+t, 1.08, .66), (x_+t, 2.16, .66), .014, 4, 'rail'); B.rod((x_-.54, 1.62+t, .66), (x_+.54, 1.62+t, .66), .014, 4, 'rail')
            B.box(.4, .36, .3, x_, 1.62, -.72, .03, 'dark'); [B.beam((x_+q*.3, 1.02, 0), (x_+q*.24, 1.36, 0), .06, .1, 'grey') for q in (-1, 1)]


KINDS = {'t457': (turret457, 2), 't135d': (turret135d, 2), 'h90d': (house90d, 2), 's135i': (single135, 1), 's65i': (single65, 1), 'aa20x': (sextuple20, 6), 't152m': (turret152m, 3), 's75r': (house75, 1), 's75p': (shield75, 1), 'tt4i': (tubes533q, 4), 't381': (turret381, 3), 't381f': (turret381f, 3), 't381t': (turret381t, 3), 't152i': (turret152, 3), 'h90': (house90, 1), 'aa37i': (twin37, 2), 'aa37is': (single37, 1), 'aa20i': (twin20, 2),
         't203i': (turret203i, 2), 's100i': (twin100i, 2), 'aa13i': (twin13i, 2),
         't320t': (turret320t, 3), 't320w': (turret320w, 2), 't320x': (turret320x, 2), 't135i': (turret135, 3)}
