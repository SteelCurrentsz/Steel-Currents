"""Steel Currents: Naval Battles. The Royal Navy's guns and fittings, drawn from the yards' own drawings of her ships and
from photographs: the 15-inch turret, the 4-inch twin, the eight-barrelled pom-pom, the rocket mounting, her directors,
lamps and light guns. Each mounting is (b, g): what trains, and what elevates about the place it hands back."""
from kriegsmarine import *          # noqa: F401,F403
from kriegsmarine import barrel, slate


def shell_(p, base, roof, y0, tops, mat='grey', bead=.03, bolts=.34, skirt=True):
    """A gunhouse of flat plates that is many-sided in plan. base, roof: the half outlines, face first, (x, z); tops: how high
    the roof stands at each of its corners. A bead of weld along her edges, rows of bolts beside them."""
    n = len(base); o = [(x, z) for x, z in base]+[(-x, z) for x, z in base[::-1]]; r = [(x, z) for x, z in roof]+[(-x, z) for x, z in roof[::-1]]; h = list(tops)+list(tops[::-1]); m = 2*n
    V = [(x, y0, z) for x, z in o]+[(x, k, z) for (x, z), k in zip(r, h)]
    p.add(V, [(i, i+m, (i+1) % m+m, (i+1) % m) for i in range(m)], mat)
    p.add(V[m:], [(i, m-1-i, m-2-i, i+1) for i in range(n-1)], mat); p.add(V[:m], [tuple(range(m))], mat)
    p.tube([V[m+i] for i in range(m)], bead, 6, mat, closed=True)
    for i in range(m): p.tube([V[i], V[m+i]], bead*.8, 5, mat)
    if bolts:
        for i in range(m):                                  # along each plate, a hand below the roof's edge
            a, b_ = [lerp(Vector(V[i+j]), Vector(V[m+(i+j) % m]), .93) if i+j < m else lerp(Vector(V[0]), Vector(V[m]), .93) for j in (0, 1)]; nrm = (b_-a).cross(Vector(V[m+i])-Vector(V[i])); L = (b_-a).length
            if L < .3: continue
            nrm.normalize(); c = Vector((sum(q[0] for q in V)/len(V), 0, sum(q[2] for q in V)/len(V))); mid = (a+b_)/2
            if (mid.x-c.x)*nrm.x+(mid.z-c.z)*nrm.z < 0: nrm = -nrm
            yw, pt = math.atan2(nrm.x, nrm.z), -math.asin(nrm.y); k = max(1, int(L/bolts))
            for j in range(k): q = a.lerp(b_, (j+.5)/k); p.lathe([(.034, 0), (.03, .026), (0, .03)], 0, 0, 0, 'z', 6, mat, r=T(*q) @ RY(yw) @ RX(pt))
    return V


def onface(V, i, m, u, v):
    """The place `u` along and `v` up plate i of a shell_, and the frame that stands on it, +z outward."""
    a, b_, c, d = (Vector(V[k]) for k in (i, (i+1) % m, (i+1) % m+m, i+m)); q = a.lerp(b_, u).lerp(d.lerp(c, u), v); nrm = (b_-a).cross(d-a).normalized()
    if (q.x*nrm.x+(q.z+1.5)*nrm.z) < 0: nrm = -nrm
    return T(*q) @ RY(math.atan2(nrm.x, nrm.z)) @ RX(-math.asin(nrm.y))


# ---- the 15-inch twin, Mark II ------------------------------------------------------------------------------
# From the Hood's own sheer and profile (scale an eighth of an inch to the foot): the flat-roofed, many-sided house only she
# carried, her thirty-foot rangefinder across its rear under a hood, the big canvas bags round the guns.
B15 = [(1.95, 4.42), (3.62, 3.3), (4.56, 1.72), (4.86, .2), (4.86, -4.4), (3.75, -6.75), (3.05, -7.56)]
R15 = [(1.78, 3.0), (3.28, 2.16), (4.12, .94), (4.42, -.1), (4.5, -4.2), (3.52, -6.3), (2.86, -7.0)]


def turret15(b, g, up=False):
    ty, tz, L = 1.12, 2.3, 11.9; H = 2.78; m = 14; tops = [2.5, 2.66, 2.74, H, H, H-.04, H-.08]
    V = shell_(b, B15, R15, .1, tops, bead=.034, bolts=.36)
    b.lathe([(0, -.16), (4.66, -.16), (4.66, -.04), (4.52, .0), (4.52, .14), (0, .14)], ax='y', seg=72, mat='grey'); b.bolts(56, 4.6, 0, -.04, 0, r=.034)
    top = lambda x, z: H-.0 if -4.4 < z < 0 else (lerp(H, 2.5, min(1, z/3.0)) if z >= 0 else lerp(H, H-.08, min(1, (-4.2-z)/2.8)))
    # her roof's plates: butt straps across it and down its middle, bolts either side of them
    for z in (1.0, -1.5, -4.0):
        x = 4.05 if z > .5 else 4.35; b.box(2*x, .03, .2, 0, top(0, z)+.012, z, .008, 'grey')
        for i in range(26): u = lerp(-x+.15, x-.15, i/25); [b.lathe([(.03, 0), (.027, .02), (0, .024)], u, top(0, z)+.024, z+e, 'y', 6, 'grey') for e in (-.065, .065)]
    b.box(.2, .03, 2.45, 0, H+.012, -2.75, .008, 'grey'); b.box(.2, .03, 2.35, 0, H+.012, -.25, .008, 'grey')
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        # the sighting ports beside the guns: hooded slits in the plates either side of her face
        with b.at(at_(0, .62, .56)): b.box(.6, .34, .1, 0, 0, .03, .03, 'grey'); b.cube(.42, .16, .02, 0, 0, .085, 'black'); b.box(.7, .05, .22, 0, .2, .09, .015, 'grey'); [b.cube(.05, .3, .06, e, 0, .08, 'dark') for e in (-.27, .27)]
        with b.at(at_(1, .5, .6)): b.box(.44, .3, .08, 0, 0, .03, .025, 'grey'); b.cube(.3, .13, .02, 0, 0, .075, 'black'); b.box(.52, .045, .18, 0, .18, .08, .012, 'grey')
        # rungs up her side and a hand rail along it
        for v in range(8):
            with b.at(at_(3, .88, .1+.115*v)): b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail')
        with b.at(at_(3, .4, .72)):
            b.tube([(-1.5, 0, 0), (-1.42, 0, .1), (1.42, 0, .1), (1.5, 0, 0)], .018, 5, 'rail'); [b.rod((e, 0, 0), (e, 0, .1), .014, 4, 'rail') for e in (-.7, 0, .7)]
        with b.at(at_(3, .3, .3)): b.box(1.1, .52, .07, 0, 0, .02, .04, 'grey'); [b.bolt(a, c, .055, .026, ax='z', mat='grey') for a in (-.47, 0, .47) for c in (-.19, .19)]
        for u in (.25, .5, .75):                               # her side's vertical straps
            a, c = [at_(3, u, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c+Vector((q*.012, 0, 0))), .03, .18, 'grey')
        # her rear: a door low in the quarter plate, eyes for lifting
        with b.at(at_(4, .5, .06)): b.door(0, 0, .0, 'z+', .7, 1.35)
        with b.at(at_(5, .5, .55)): b.box(.5, .62, .08, 0, 0, .02, .04, 'grey'); [b.bolt(a, c, .06, .024, ax='z', mat='grey') for a in (-.19, .19) for c in (-.24, .24)]
        for z in (1.35, -.9, -3.6): b.ring(.08, .024, q*(3.55 if z > 1 else 4.1), top(0, z)+.07, z, 'x', 12, 5, 'dark')
        # the arms of her rangefinder: a round-topped casing out to either side, its window at the end, looking ahead
        zc = -5.05; R = []
        for x, e, h0, h1 in ((1.9, .7, H-.1, H+.92), (3.4, .7, H-.1, H+.92), (3.62, .5, H-.62, H+.44), (5.12, .5, H-.62, H+.44), (5.3, .42, H-.54, H+.36), (5.36, .28, H-.4, H+.22)): R.append([(q*x, y, zc+z) for z, y in rrect(-e, h0, e, h1, min(.3, e*.62), 5)])
        for r in ((R[0], R[1]), (R[2], R[3], R[4], R[5])): b.loft(list(r) if q > 0 else [k[::-1] for k in r], 'grey')
        for x in (3.66, 4.3, 5.0): b.tube([(q*x, y, zc+z) for z, y in rrect(-.52, H-.64, .52, H+.46, .31, 5)], .024, 5, 'grey', closed=True)
        b.push(T(q*4.82, H-.06, zc+.5)); b.box(.46, .46, .07, 0, 0, .0, .03, 'grey'); b.box(.3, .3, .05, 0, 0, .035, .02, 'glass'); b.box(.5, .05, .14, 0, .26, .05, .012, 'grey'); b.pop()
    # the hood over the middle of it, with the trainer's and the officer's slits and a hatch
    b.loft([[(x, y, zc_+z) for z, y in rrect(-.74, H-.1, .74, H+.96, .3, 5)] for x, zc_ in ((-1.95, -5.05), (1.95, -5.05))], 'grey')
    for x in (-1.2, 0, 1.2): b.push(T(x, H+.55, -4.31)); b.box(.52, .26, .06, 0, 0, 0, .03, 'grey'); b.cube(.36, .11, .02, 0, 0, .035, 'black'); b.box(.56, .04, .14, 0, .17, .04, .01, 'grey'); b.pop()
    b.box(.72, .06, .66, .95, H+.98, -5.05, .02, 'grey'); b.box(.72, .06, .66, -.95, H+.98, -5.05, .02, 'grey'); [b.cyl(.03, .16, x+e, H+1.01, -5.4, 'x', 8, .005, 'dark') for x in (-.95, .95) for e in (-.2, .2)]
    for x, z in ((-2.4, -3.0), (2.4, -3.0), (-2.6, .3), (2.6, .3)): b.push(T(x, H, z)); b.box(.86, .09, .86, 0, .04, 0, .03, 'grey'); b.box(.7, .06, .7, 0, .1, 0, .02, 'grey'); [b.cyl(.03, .18, .38, .11, e, 'z', 8, .005, 'dark') for e in (-.2, .2)]; b.tube([(-.16, .12, .2), (-.16, .18, .2), (.16, .18, .2), (.16, .12, .2)], .013, 4, 'dark'); b.pop()
    for x in (-1.1, 1.1): b.lathe([(.15, 0), (.15, .2), (.27, .24), (.27, .36), (.17, .43), (0, .45)], x, H, -3.4, 'y', 16, 'grey')
    b.rail([(-3.9, H, -.2), (-3.2, 2.7, 1.9), (-1.75, 2.52, 2.8), (1.75, 2.52, 2.8), (3.2, 2.7, 1.9), (3.9, H, -.2)], .62, 2, 1.25)
    if up:                                                     # B's: the round platform on the hood that her rocket mounting stands on
        y = H+1.75; b.lathe([(.95, H+.9), (.95, y-.35), (1.65, y), (1.72, y), (1.72, y+.06), (0, y+.06)], 0, 0, -5.05, 'y', 36, 'grey')
        for i in range(12): a = 2*pi*i/12; b.beam((.95*math.cos(a), y-.5, -5.05+.95*math.sin(a)), (1.62*math.cos(a), y-.05, -5.05+1.62*math.sin(a)), .03, .05, 'grey')
        o = [(1.68*math.cos(2*pi*i/24), y+.06, -5.05+1.68*math.sin(2*pi*i/24)) for i in range(24)]; b.rail(o, 1.0, 3, 1.3, closed=True)
        for i in range(6): b.rod((-.18, H+.3+.28*i, -5.9), (.18, H+.3+.28*i, -5.9), .014, 5, 'rail')
        [b.rod((e, H-.1, -5.9), (e, y+.9, -5.9), .018, 5, 'rail') for e in (-.2, .2)]
    # her guns: each in its tall port, a canvas bag gathered from the port's edge on to the chase
    face = math.atan2(4.42-3.0, 2.4); fz = lambda y: 4.42-(y-.1)*math.tan(face)
    for x in (-1.143, 1.143):
        o = rrect(x-.78, .28, x+.78, 2.28, .5, 6); b.add([(u, v, fz(v)+.03) for u, v in o], [tuple(range(len(o)))], 'dark'); b.tube([(u, v, fz(v)+.04) for u, v in o], .045, 6, 'grey', closed=True)
        [b.cube(.05, .05, .05, u, v, fz(v)+.07, 'grey') for u, v in rrect(x-.84, .22, x+.84, 2.34, .54, 4)]
        boot(g, x, ty, fz(ty)-tz+.12+tz, 7.3, .5, [(0, .72, 1.08, .74), (.16, .74, 1.12, .8), (.34, .7, .98, .78), (.52, .64, .78, .7), (.7, .57, .6, .59), (.86, .53, .54, .54), (1, .515, .515, .515)], beads=(.14, .3, .46, .62, .78))
        barrel(g, x, ty, tz, [(.52, .6), (.52, 4.6), (.5, 5.02), (.47, 5.1), (.455, 6.9), (.435, 6.98), (.4, 9.0), (.385, 9.06), (.335, 11.5)], .19, L, 36)
        for v, r in ((5.05, .505), (6.94, .462), (9.03, .408)): g.ring(r, .014, x, ty, tz+v, 'z', 28, 4, 'grey')
    slate(b, g); return ty, tz


def turret15u(b, g): return turret15(b, g, True)


# ---- the 4-inch twin, Mark XIX ----------------------------------------------------------------------------------
def dp4(b, g):
    ty, tz, L = 1.72, .1, 3.62
    b.lathe([(0, 0), (1.32, 0), (1.32, .07), (1.2, .1), (1.14, .22), (1.14, .34), (0, .34)], ax='y', seg=40, mat='grey'); b.bolts(28, 1.26, 0, .07, 0, r=.022)
    fl = mirror([(.62, 1.62), (1.52, 1.18), (1.66, .2), (1.66, -1.1), (1.2, -1.75), (.55, -1.9)]); b.prism(fl, .34, .4, 'dark'); b.tube([(x, .37, z) for x, z in fl], .028, 5, 'grey', closed=True)
    for q in (1, -1):
        # her trunnion brackets, stiffened, their caps bolted down; the training and laying gear boxed outside them
        c = [(-.72, .4), (.72, .4), (.42, 1.1), (.24, ty+.18), (-.12, ty+.18), (-.34, 1.1)]; b.side(c, .09, q*.66, mat='grey'); b.tube([(q*.66, y, z) for z, y in c], .024, 5, 'grey', closed=True); b.side([(-.4, .5), (.4, .5), (.2, 1.0), (-.16, 1.0)], .11, q*.66, mat='grey')
        b.cyl(.2, .14, q*.74, ty, tz, 'x', 20, .016, 'grey'); b.cyl(.09, .19, q*.76, ty, tz, 'x', 14, .01, 'dark'); [b.bolt(q*.82, ty+.145*math.sin(a), tz+.145*math.cos(a), .018, ax='x' if q > 0 else '-x', mat='dark') for a in [2*pi*k/6 for k in range(6)]]
        b.box(.46, .62, .78, q*1.08, .74, .34, .04, 'grey'); b.cyl(.2, .16, q*1.08, 1.0, .82, 'z', 18, .016, 'grey'); b.cyl(.13, .3, q*1.08, 1.16, .2, 'y', 14, .012, 'dark')
        # the shield: its front in two breaks beside the guns, swept back, a wing down the side, half a roof
        F = [(.5, .42, 1.62), (1.56, .42, 1.22), (1.5, 1.62, .98), (.5, 1.62, 1.36), (1.38, 2.36, .3), (.5, 2.36, .62), (1.34, 2.44, -.55), (.5, 2.44, -.42)]
        S_ = [(1.7, .42, .1), (1.7, .42, -.98), (1.62, 1.55, .0), (1.62, 1.35, -1.0), (1.46, 2.3, -.42), (1.36, 2.44, -.55)]
        A = [(q*x, y, z) for x, y, z in F]; B = [(q*x, y, z) for x, y, z in S_]
        faces = [[A[0], A[1], A[2], A[3]], [A[3], A[2], A[4], A[5]], [A[5], A[4], A[6], A[7]], [A[1], B[0], B[2], A[2]], [B[0], B[1], B[3], B[2]], [A[2], B[2], B[4], A[4]], [A[4], B[4], A[6]], [B[2], B[3], B[4]]]
        for f in faces:
            u = (Vector(f[1])-Vector(f[0])).cross(Vector(f[2])-Vector(f[0])).normalized()*.014; n = len(f); W = [tuple(Vector(v)+u) for v in f]+[tuple(Vector(v)-u) for v in f]; b.add(W, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], 'grey')
        for e in ([A[0], A[1], B[0], B[1], B[3], B[4], A[6], A[7], A[5], A[3], A[0]], [A[3], A[2], B[2], B[3]], [A[1], A[2], A[4], A[6]], [A[5], A[4], B[4]], [B[0], B[2], B[4]]): b.tube(e, .02, 5, 'grey')
        for (a_, c_) in ((A[0], A[3]), (A[1], A[2]), (A[3], A[5]), (A[2], A[4])):
            for i in range(7): v = Vector(a_).lerp(Vector(c_), (i+.5)/7); b.lathe([(.022, 0), (.018, .016), (0, .018)], v.x-q*(.07 if a_ in (A[1], A[2]) else -.06), v.y, v.z+.03, 'z', 5, 'grey')
        # the sight port in it, its flap lifted, and the ribs behind
        M_ = T(q*1.04, 1.18, 1.27) @ RY(q*.36) @ RX(-.2); b.push(M_); b.box(.46, .5, .04, 0, 0, .0, .02, 'grey'); b.cube(.34, .36, .02, 0, 0, .025, 'black'); b.push(T(0, .22, .04) @ RX(-1.05)); b.box(.44, .4, .025, 0, .2, 0, .008, 'grey'); b.pop(); [b.cube(.05, .06, .05, e, .24, .04, 'dark') for e in (-.16, .16)]; b.pop()
        b.beam((q*1.02, .44, 1.34), (q*1.0, 1.6, 1.08), .05, .05, 'grey'); b.beam((q*1.0, 1.6, 1.08), (q*.95, 2.34, .4), .05, .05, 'grey'); b.beam((q*1.62, .44, -.4), (q*1.52, 1.5, -.4), .05, .05, 'grey'); b.beam((q*1.5, .8, 1.0), (q*.72, .8, .3), .045, .045, 'grey')
        # layer and trainer: seat, wheels, telescope
        b.rod((q*1.12, .4, -.62), (q*1.12, .84, -.62), .04, 8, 'grey'); b.box(.38, .07, .36, q*1.12, .88, -.62, .025, 'canvas'); b.box(.36, .32, .05, q*1.12, 1.12, -.84, .02, 'canvas'); b.handwheel(.19, q*1.12, 1.2, -.14, ax='z', mat='dark', knob=False); b.rod((q*1.12, 1.2, -.14), (q*1.08, 1.1, .2), .024, 6, 'dark')
        b.cyl(.055, .62, q*.98, 1.5, .5, 'z', 12, .008, 'dark'); b.cyl(.07, .1, q*.98, 1.5, .14, 'z', 12, .008, 'dark')
        # the fuze setter and the loaders' step behind, ready rounds in their rack
        b.box(.34, .56, .42, q*1.32, .72, -1.24, .03, 'grey'); [b.lathe([(0, 0), (.055, 0), (.055, .5), (.03, .62), (0, .68)], q*(1.24+.13*(k % 2)), .98, -1.33+.17*(k//2), 'y', 10, 'brass') for k in range(4)]
        b.tube([(q*1.52, .4, -1.2), (q*1.52, 1.35, -1.2), (q*1.1, 1.35, -1.76), (q*1.1, .4, -1.76)], .02, 5, 'rail')
    b.beam((-.62, .8, .5), (.62, .8, .5), .14, .16, 'grey'); b.beam((-.62, .62, -.55), (.62, .62, -.55), .12, .14, 'grey'); b.tube([(-.5, 1.62, 1.36), (.5, 1.62, 1.36)], .022, 5, 'grey'); b.beam((-.5, .44, 1.62), (.5, .44, 1.62), .06, .05, 'grey'); b.side([(1.6, .44), (1.34, 1.0), (1.3, 1.0), (1.55, .44)], 1.0, 0, mat='grey')
    # the two guns, half a metre apart in the one cradle
    g.cyl(.13, 1.28, 0, ty, tz, 'x', 18, .012, 'grey'); g.box(1.06, .2, 1.5, 0, ty-.3, tz+.2, .04, 'grey'); g.box(1.02, .1, .8, 0, ty+.24, tz+.25, .03, 'grey')
    for x in (-.267, .267):
        g.box(.36, .46, .62, x, ty, tz-.62, .05, 'grey'); g.box(.3, .24, .2, x, ty+.02, tz-.98, .03, 'dark'); g.cyl(.055, .07, x, ty, tz-1.1, 'z', 14, .008, 'dark'); g.cyl(.17, 1.4, x, ty, tz+.42, 'z', 22, .02, 'grey'); [g.ring(.176, .014, x, ty, tz+v, 'z', 20, 4, 'grey') for v in (-.1, .5, 1.05)]
        g.cyl(.07, 1.5, x, ty+.27, tz+.24, 'z', 14, .012, 'grey'); g.cyl(.055, 1.5, x-.1, ty-.27, tz+.24, 'z', 12, .01, 'grey'); g.cyl(.055, 1.5, x+.1, ty-.27, tz+.24, 'z', 12, .01, 'grey')
        g.tube([(x-.13, ty-.2, tz-1.0), (x-.13, ty-.24, tz-1.62), (x+.13, ty-.24, tz-1.62), (x+.13, ty-.2, tz-1.0)], .018, 5, 'dark'); g.box(.24, .03, .6, x, ty-.16, tz-1.32, .008, 'dark')
        g.lathe([(0, 1.1), (.142, 1.1), (.138, 1.7), (.122, 1.74), (.105, 2.6), (.088, L-.16), (.098, L-.13), (.098, L-.02), (.09, L), (.051, L), (.051, L-.5), (0, L-.5)], x, ty, tz, 'z', 22, 'smooth')
    slate(b, g); return ty, tz


# ---- the eight-barrelled 2-pounder, Mark VI -----------------------------------------------------------------------
def pom8(b, g):
    ty, tz, L = 1.5, .1, 1.95
    b.lathe([(0, 0), (1.62, 0), (1.62, .08), (1.5, .12), (1.44, .24), (1.44, .32), (0, .32)], ax='y', seg=44, mat='grey'); b.bolts(32, 1.56, 0, .08, 0, r=.022); fl = [(1.86*math.cos(a), 1.86*math.sin(a)) for a in [2*pi*i/32 for i in range(32)]]; b.prism(fl, .32, .37, 'dark'); b.tube([(x, .345, z) for x, z in fl], .026, 5, 'grey', closed=True)
    for q in (1, -1):
        # side frames, trunnions; the ammunition trays that stand out from them, eight belts folded in
        c = [(-.85, .37), (.8, .37), (.52, 1.05), (.3, ty+.2), (-.2, ty+.2), (-.5, 1.05)]; b.side(c, .1, q*.88, mat='grey'); b.tube([(q*.88, y, z) for z, y in c], .024, 5, 'grey', closed=True); b.side([(-.5, .5), (.46, .5), (.26, .98), (-.26, .98)], .13, q*.88, mat='grey')
        b.cyl(.22, .14, q*.96, ty, tz, 'x', 22, .016, 'grey'); b.cyl(.1, .2, q*.98, ty, tz, 'x', 14, .01, 'dark')
        b.box(.62, .66, 1.36, q*1.32, 1.02, -.08, .035, 'grey')
        for k in range(4): z = -.56+.33*k; b.box(.6, .14, .27, q*1.32, 1.42, z, .015, 'dark'); [b.cyl(.026, .22, q*(1.08+.082*j), 1.5, z, 'z', 7, .004, 'brass') for j in range(7)]; b.cube(.66, .03, .025, q*1.32, 1.5, z+.165, 'grey')
        for z in (-.6, .1, .5): b.beam((q*1.64, .7, z), (q*1.64, 1.34, z), .025, .05, 'grey')
        b.beam((q*1.3, .36, .4), (q*1.3, .74, .4), .09, .09, 'grey'); b.beam((q*1.3, .36, -.55), (q*1.3, .74, -.55), .09, .09, 'grey')
        # layer and trainer before the trays, on tractor seats, with their cartwheel sights
        b.rod((q*1.2, .37, .98), (q*1.2, .74, .98), .04, 8, 'grey'); b.lathe([(0, 0), (.17, .01), (.2, .05), (.17, .04), (0, .03)], q*1.2, .74, .98, 'y', 14, 'grey'); b.handwheel(.17, q*1.12, 1.14, 1.28, ax='z', mat='dark', knob=False); b.rod((q*1.12, 1.14, 1.28), (q*1.0, .95, .6), .024, 6, 'dark')
        b.rod((q*1.02, ty, .2), (q*1.14, 2.08, .72), .022, 6, 'grey'); [b.ring(r, .009, q*1.14, 2.08, .74, 'z', 18, 4, 'dark') for r in (.06, .13, .2)]; [b.rod((q*1.14-.2*math.cos(a), 2.08-.2*math.sin(a), .74), (q*1.14+.2*math.cos(a), 2.08+.2*math.sin(a), .74), .006, 4, 'dark') for a in (0, pi/2)]
        b.tube([(q*.6, .37, -1.66), (q*.6, 1.22, -1.66), (q*1.45, 1.22, -1.02), (q*1.45, .37, -1.02)], .02, 5, 'rail')
    b.box(1.5, .5, .5, 0, .64, .2, .04, 'grey'); b.box(.9, .72, .62, 0, .74, -.9, .04, 'grey'); b.cyl(.2, .5, 0, 1.0, -1.18, 'x', 18, .02, 'grey'); b.beam((-.88, .8, .62), (.88, .8, .62), .1, .12, 'grey')
    g.cyl(.12, 1.7, 0, ty, tz, 'x', 18, .012, 'grey')
    for y in (-.19, .19):
        g.box(1.56, .32, .78, 0, ty+y, tz-.22, .03, 'grey'); [g.cube(.03, .34, .8, x, ty+y, tz-.22, 'dark') for x in (-.39, 0, .39)]
        for k in range(4): 
            x = -.6+.4*k; g.box(.27, .24, .34, x, ty+y, tz-.74, .025, 'dark'); g.cyl(.045, .08, x, ty+y, tz-.94, 'z', 10, .006, 'dark'); g.tube([(x+.1, ty+y+.02, tz-.6), (x+.17, ty+y+.1, tz-.6), (x+.17, ty+y+.1, tz-.46)], .012, 4, 'dark')
            g.lathe([(0, .16), (.112, .16), (.115, .2), (.115, 1.02), (.1, 1.06), (.075, 1.08), (.05, 1.12), (.046, 1.5), (.05, 1.52), (.058, 1.54), (.105, L), (.098, L), (.05, 1.6), (.02, 1.58), (0, 1.58)], x, ty+y, tz, 'z', 18, 'gun'); g.ring(.117, .01, x, ty+y, tz+.42, 'z', 16, 4, 'gun'); g.ring(.117, .01, x, ty+y, tz+.8, 'z', 16, 4, 'gun')
            g.tube([(x+.05, ty+y+.11, tz+.3), (x+.05, ty+y+.15, tz+.34), (x+.05, ty+y+.15, tz-.1)], .012, 4, 'dark')
    g.box(1.66, .05, .1, 0, ty, tz+.95, .01, 'grey'); [g.cube(.05, .5, .07, x, ty, tz+.95, 'grey') for x in (-.81, .81)]
    slate(b, g); return ty, tz


# ---- the rocket mounting: twenty tubes for the 7-inch unrotated projectile --------------------------------------------
def up20(b, g):
    ty, tz, L = 1.45, .1, 1.1
    b.lathe([(0, 0), (1.05, 0), (1.05, .08), (.92, .12), (.88, .3), (0, .3)], ax='y', seg=36, mat='grey'); b.bolts(20, .98, 0, .08, 0, r=.02); b.prism(mirror([(.8, 1.0), (1.05, .5), (1.05, -1.1), (.7, -1.35)]), .3, .35, 'dark')
    for q in (1, -1):
        c = [(-.5, .35), (.5, .35), (.26, ty+.18), (-.12, ty+.18)]; b.side(c, .07, q*.78, mat='grey'); b.tube([(q*.78, y, z) for z, y in c], .02, 5, 'grey', closed=True); b.cyl(.16, .1, q*.84, ty, tz, 'x', 18, .014, 'grey'); b.beam((q*.78, .42, -.3), (q*.78, 1.2, .12), .1, .05, 'grey')
        b.handwheel(.16, q*.9, 1.1, -.62, ax='x', mat='dark', knob=False)
    # the operator's cabin behind the tubes, its window and door
    P_ = [(-1.3, .35), (-.62, .35), (-.72, 1.75), (-.86, 1.98), (-1.22, 1.98), (-1.36, 1.7)]; b.side(P_, 1.1, 0, mat='grey'); [b.tube([(q*.55, y, z) for z, y in P_], .018, 5, 'grey', closed=True) for q in (-1, 1)]; b.push(T(0, 1.66, -.72)); b.box(.62, .2, .03, 0, 0, .01, .01, 'glass'); b.pop(); b.box(.03, 1.1, .46, .565, 1.0, -1.0, .01, 'grey')
    g.cyl(.08, 1.6, 0, ty, tz, 'x', 14, .008, 'grey'); g.box(1.24, .08, .8, 0, ty-.68, tz+.2, .02, 'grey'); [g.box(.06, 1.42, .22, x, ty, tz+z, .012, 'grey') for x in (-.6, .6) for z in (-.08, .62)]
    for i in range(4):
        for j in range(5):
            x, y = (i-1.5)*.26, ty+(j-2)*.26; g.lathe([(0, -.42), (.112, -.42), (.116, -.38), (.116, L-.03), (.122, L-.02), (.122, L), (.1, L), (.1, -.2), (0, -.2)], x, y, tz, 'z', 18, 'grey'); g.cyl(.03, .06, x, y, tz-.44, 'z', 8, .004, 'dark')
    for z in (.02, .72): g.tube([(x, ty+y, tz+z) for x, y in rrect(-.535, -.665, .535, .665, .06, 3)], .022, 5, 'grey', closed=True)
    slate(b, g); return ty, tz


# ---- the 14-inch mountings, Mark III of four guns and Mark II of two -------------------------------------------------
# From the yard's profile of the King George V of 1941 and a deck plan: slab sides leaning in, an upright face, a roof that
# falls to it, her rear drawn round, the rangefinder's arms out of either side near the back.
B14Q = [(5.52, 4.25), (6.08, 0), (5.95, -4.6), (5.2, -7.0), (4.0, -8.1), (2.9, -8.72)]
R14Q = [(4.86, 4.25), (5.3, 0), (5.2, -4.5), (4.72, -6.85), (3.7, -7.95), (2.7, -8.6)]
B14 = [(3.56, 4.62), (4.5, 0), (4.25, -4.0), (3.5, -5.9), (2.75, -6.7), (1.95, -7.1)]
R14 = [(2.66, 4.62), (3.62, 0), (3.4, -4.0), (3.0, -5.75), (2.4, -6.5), (1.75, -6.95)]


def turret14(b, g, quad=False, crown=False):
    ty, tz, L = 1.34, .05, 15.35; B, R = (B14Q, R14Q) if quad else (B14, R14); tops = [2.3, 2.88, 2.62, 2.54, 2.5, 2.5] if quad else [2.54, 2.93, 2.95, 2.95, 2.95, 2.95]
    m = 12; V = shell_(b, B, R, .06, tops, bead=.032, bolts=.42); zf = B[0][1]; rb = 5.7 if quad else 4.55
    b.lathe([(0, -.16), (rb, -.16), (rb, -.03), (rb-.12, .0), (rb-.12, .1), (0, .1)], ax='y', seg=80, mat='grey'); b.bolts(64 if quad else 52, rb-.06, 0, -.03, 0, r=.034)
    H = [(z, h) for (x, z), h in zip(R, tops)]
    def top(z):
        for (z0, h0), (z1, h1) in zip(H, H[1:]):
            if z <= z0 and z >= z1: return lerp(h0, h1, (z0-z)/(z0-z1))
        return H[-1][1] if z < 0 else H[0][1]
    def wide(z):
        for (x0, z0), (x1, z1) in zip(R, R[1:]):
            if z <= z0 and z >= z1: return lerp(x0, x1, (z0-z)/(z0-z1))
        return R[-1][0]
    gx = (-3.66, -1.22, 1.22, 3.66) if quad else (-1.22, 1.22)
    # the straps over the joints of her roof's plates, bolted either side
    for z in ((0, -2.3, -4.5) if quad else (0, -2.0, -4.0)):
        x = wide(z)-.12; b.box(2*x, .03, .2, 0, top(z)+.012, z, .008, 'grey'); n = int(2*x/.32)
        for i in range(n): u = lerp(-x+.15, x-.15, i/(n-1)); [b.lathe([(.03, 0), (.027, .02), (0, .024)], u, top(z)+.024, z+e, 'y', 6, 'grey') for e in (-.065, .065)]
    zc, e_, xo = (-4.85, .92, 6.95) if quad else (-4.6, .74, 5.02); hb = 1.2
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        # the rangefinder's arm: a square-shouldered armoured box out through her side, its window under a flap
        xi = wide(zc)-.4; h1 = top(zc)-.12; sec = lambda x, e, lo, hi: [(q*x, y, zc+z) for z, y in rrect(-e, lo, e, hi, .1, 3)]
        r = [sec(xi, e_, hb, h1), sec(xo-.1, e_, hb, h1), sec(xo, e_-.08, hb+.08, h1-.08)]; b.loft(r if q > 0 else [k[::-1] for k in r], 'grey')
        for x in (xi+.75, xo-.12): b.tube(sec(x, e_+.012, hb-.012, h1+.012), .022, 5, 'grey', closed=True)
        b.push(T(q*(xo-.42), (hb+h1)/2, zc+e_)); b.box(.52, .5, .07, 0, 0, .0, .03, 'grey'); b.box(.34, .32, .05, 0, 0, .035, .02, 'glass'); b.box(.58, .05, .16, 0, .29, .05, .012, 'grey'); [b.cyl(.025, .07, e, .3, .02, 'x', 7, .004, 'dark') for e in (-.2, .2)]; b.pop()
        b.push(T(q*xo, (hb+h1)/2, zc)); b.box(.05, .7, .9, 0, 0, 0, .06, 'grey'); [b.bolt(q*.025, a, c, .035, ax='x' if q > 0 else '-x', mat='grey') for a in (-.26, .26) for c in (-.34, 0, .34)]; b.pop()
        # the sighting ports in the fore part of her side: a round-headed casting, slit ahead
        for u, v in (((.2, .55), (.44, .6)) if quad else ((.3, .55),)):
            with b.at(at_(0, u, v)): b.lathe([(.36, 0), (.35, .12), (.26, .3), (0, .36)], 0, 0, 0, 'z', 24, 'grey'); b.box(.34, .2, .16, q*.0, .02, .3, .05, 'grey'); b.cube(.24, .09, .02, 0, .02, .385, 'black'); b.box(.42, .035, .2, 0, .15, .32, .01, 'grey')
        # a rail along her side with its feet, rungs to her roof, her door, an eye at each lifting place
        with b.at(at_(1, .3, .68)): b.tube([(-1.4, 0, 0), (-1.32, 0, .1), (1.32, 0, .1), (1.4, 0, 0)], .018, 5, 'rail'); [b.rod((e, 0, 0), (e, 0, .1), .014, 4, 'rail') for e in (-.7, 0, .7)]
        for v in range(8):
            with b.at(at_(1, .72, .08+.115*v)): b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail')
        for u in (.2, .5, .8): a, c = [at_(1, u, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c+Vector((q*.012, 0, 0))), .03, .18, 'grey')
        a, c = [at_(0, .7, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c+Vector((q*.012, 0, 0))), .03, .18, 'grey')
        with b.at(at_(2, .62, .04)): b.door(0, 0, .0, 'z+', .7, 1.4)
        with b.at(at_(3, .5, .55)): b.box(.5, .6, .08, 0, 0, .02, .04, 'grey'); [b.bolt(a, c, .06, .024, ax='z', mat='grey') for a in (-.19, .19) for c in (-.23, .23)]
        for z in (1.0, -1.6, -5.4): b.ring(.09, .026, q*(wide(z)-.3), top(z)+.08, z, 'x', 12, 5, 'dark')
        # hatches and mushroom vents
        x, z = (3.3, -3.2) if quad else (2.3, -2.9); b.push(T(q*x, top(z), z)); b.box(.9, .09, .9, 0, .04, 0, .03, 'grey'); b.box(.74, .06, .74, 0, .1, 0, .02, 'grey'); [b.cyl(.03, .18, .4, .11, e, 'z', 8, .005, 'dark') for e in (-.2, .2)]; b.tube([(-.16, .12, .22), (-.16, .19, .22), (.16, .19, .22), (.16, .12, .22)], .013, 4, 'dark'); b.pop()
        for z, x in ((-1.2, 2.2), (-6.0, 1.6)) if quad else ((-1.1, 1.3), (-5.2, 1.2)): b.lathe([(.16, 0), (.16, .2), (.29, .24), (.29, .37), (.18, .44), (0, .46)], q*x, top(z), z, 'y', 18, 'grey')
        if quad: b.box(1.0, .24, 1.1, q*1.5, top(-7.2)+.1, -7.2, .06, 'grey'); [b.cyl(.03, .3, q*1.5+k, top(-7.2)+.22, -7.7, 'x', 8, .005, 'dark') for k in (-.3, .3)]
    b.lathe([(.3, 0), (.3, .3), (.42, .34), (.42, .56), (.3, .7), (0, .76)], 0, top(-6.2), -6.2, 'y', 24, 'grey'); b.box(.36, .1, .03, 0, top(-6.2)+.44, -5.78, .008, 'glass')
    for q in (1, -1): b.rail([(q*(wide(z)-.12), top(z), z) for z in ((1.2, 0, -2.2, -3.6) if quad else (1.2, 0, -2, -3.5))], .5, 2, 1.2)
    # each gun's port: a deep slot in the face carried back into her roof, laced over with canvas that bags out round the gun
    w = .74; zr = 1.75 if quad else 1.9
    for x in gx:
        P_ = [(zf+.02, .32), (zf+.3, .5), (zf+.52, .95), (zf+.5, 1.62), (zf+.18, top(zf)+.02), (lerp(zf, zr, .5), top(lerp(zf, zr, .5))+.24), (zr+.35, top(zr)+.14), (zr, top(zr)+.0)]
        rings = [[(x+u, y-(.06 if abs(u) > w-.1 else 0)*(k not in (0, 7)), z-(.1 if abs(u) > w-.1 and k in (1, 2, 3) else 0)) for k, (z, y) in enumerate(P_)] for u in (-w, -w+.14, -.3, 0, .3, w-.14, w)]
        n = len(P_); V_ = [p for r in rings for p in r]; F_ = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(6) for j in range(n-1)]; b.add(V_, F_, 'dark')
        for u in (-w, w):                                     # its cheeks down to the plate, and the batten that holds its edge
            e = 0 if u < 0 else 6; lo = [(x+u, max(.3, min(y, top(max(zr, min(zf, z))))) if k not in (1, 2, 3) else y, min(z, zf)) for k, (z, y) in enumerate(P_)]; b.add(rings[e]+lo, [(j, j+1, n+j+1, n+j) for j in range(n-1)], 'dark')
            b.tube([(x+u*1.05, .28, zf+.03), (x+u*1.05, top(zf)-.0, zf+.03), (x+u*1.05, top(zr)+.03, zr)], .04, 5, 'grey'); [b.cube(.05, .06, .06, x+u*1.1, lerp(.4, top(zf)-.1, k/5), zf+.05, 'grey') for k in range(6)]; [b.cube(.05, .05, .06, x+u*1.1, top(lerp(zf, zr, (k+.5)/6))+.03, lerp(zf, zr, (k+.5)/6), 'grey') for k in range(6)]
        for k in (1, 3, 4, 5): z, y = P_[k]; b.tube([(x+u, y+.012-(.06 if abs(u) > w-.1 else 0), z+.012-(.1 if abs(u) > w-.1 and k in (1, 3) else 0)) for u in (-w, -w+.14, -.3, 0, .3, w-.14, w)], .022, 5, 'dark')
        boot(g, x, ty, zf+.3, zf+1.55, .43, [(0, .62, .6, .62), (.3, .58, .56, .58), (.62, .5, .5, .5), (.86, .45, .45, .45), (1, .445, .445, .445)], mat='dark', beads=(.18, .46, .72))
        barrel(g, x, ty, tz, [(.43, 3.4), (.43, 5.6), (.425, 5.7), (.405, 7.8), (.36, 7.9), (.345, 9.6), (.29, 14.7), (.285, 14.85)], .178, L, 40)
        for v, r in ((5.65, .432), (7.86, .41)): g.ring(r, .013, x, ty, tz+v, 'z', 28, 4, 'grey')
    slate(b, g); return ty, tz


def turret14q(b, g): return turret14(b, g, True)


# ---- the 5.25-inch twin, Mark I ----------------------------------------------------------------------------------
# From a photograph of the King George V's own: a round-backed house on a drum, a block with a sloping brow standing out
# between the two guns, each gun in a tall open slot with a cheek outside it.
def qf525(b, g):
    ty, tz, L = 2.02, .15, 6.25; yb = .52
    b.lathe([(0, 0), (2.36, 0), (2.36, .05), (2.24, .08), (2.2, .1), (2.2, yb), (0, yb)], ax='y', seg=64, mat='grey'); b.bolts(48, 2.3, 0, .05, 0, r=.02); b.ring(2.215, .02, 0, .3, 0, 'y', 64, 5, 'grey')
    # her body: sides, round back, a roof that falls at the back
    arc = [(2.34*math.cos(a), -.35-2.28*math.sin(a)) for a in [pi/2*k/8 for k in range(8)]]
    base = [(2.34, .95)]+arc; roof = [(2.14, .95)]+[(x*.915, -.35+(z+.35)*.94) for x, z in arc]; n = len(base); tops = [2.92]*(n)
    V = shell_(b, base, roof, yb-.06, tops, bead=.022, bolts=0)
    o = [(x*1.05, .6 if i == 0 else z*1.04-.02) for i, (x, z) in enumerate(roof)]; b.prism([(x, z) for x, z in o]+[(-x, z) for x, z in o[::-1]], 2.92, 2.97, 'grey')
    for z in (-.15, -1.25): b.box(2*(2.0 if z > -1 else 1.75), .025, .14, 0, 2.985, z, .008, 'grey')
    # the block between the guns
    P_ = [(.9, .42), (1.72, .42), (2.02, .56), (2.2, 1.0), (2.12, 2.12), (1.05, 2.93), (.9, 2.93)]; b.side(P_, 1.5, 0, mat='grey'); [b.tube([(q*.75, y, z) for z, y in P_[1:6]], .022, 5, 'grey') for q in (1, -1)]
    [b.tube([(-.75, y, z), (.75, y, z)], .02, 5, 'grey') for z, y in P_[2:6]]
    for x in (-.45, 0, .45):                                   # the three little flaps across it, with their clips
        with b.at(T(x, 1.72, 2.155) @ RX(-.07)): b.box(.26, .3, .04, 0, 0, .0, .015, 'grey'); b.tube([(-.17, -.17, .0), (-.17, -.17, .06), (.17, -.17, .06), (.17, -.17, 0)], .014, 4, 'dark'); b.tube([(-.17, .15, .0), (-.17, .15, .06), (.17, .15, .06), (.17, .15, 0)], .014, 4, 'dark'); b.cyl(.02, .3, 0, .165, .03, 'x', 7, .004, 'dark'); b.rod((-.17, -.17, .05), (-.17, .15, .05), .011, 4, 'dark')
    for x in (-.35, .35): b.rod((x, .62, 2.06), (x, 1.32, 2.185), .012, 4, 'grey')
    for q in (1, -1):
        # the cheek outside each gun, its slit window, and the dark of the slot beside it
        C = [(.9, yb), (1.5, yb), (1.78, .8), (1.78, 2.35), (1.3, 2.9), (.9, 2.92)]; b.side(C, .46, q*1.94, mat='grey'); [b.tube([(q*e, y, z) for z, y in C[1:5]], .02, 5, 'grey') for e in (1.71, 2.17)]
        [b.tube([(q*1.71, y, z), (q*2.17, y, z)], .018, 5, 'grey') for z, y in C[2:5]]; b.box(.1, .34, .03, q*1.94, 2.02, 1.79, .008, 'dark'); b.cube(.05, .28, .01, q*1.94, 2.02, 1.808, 'black')
        b.cube(.92, 2.3, .02, q*1.23, 1.75, .97, 'black'); b.box(.94, .3, .8, q*1.23, .62, 1.3, .03, 'grey')
        # her side: the officer's hood, doors in her back quarter, hand rails, clips, a vent
        b.push(T(q*2.285, 1.2, -.3) @ RZ(q*.083)); b.box(.05, 1.25, .62, 0, 0, 0, .02, 'grey'); b.pop(); [b.cyl(.026, .1, q*2.35, y, .03, 'y', 7, .004, 'dark') for y in (.8, 1.6)]; b.rod((q*2.38, 1.2, -.56), (q*2.38, 1.2, -.36), .016, 5, 'dark')
        for k in range(6): b.tube([(q*2.24, .74+.36*k, -.86), (q*2.42, .74+.36*k, -.88), (q*2.36, .74+.36*k, -1.22), (q*2.18, .74+.36*k, -1.18)], .014, 5, 'rail')
        b.push(T(q*1.45, 2.97, -.2)); b.box(.62, .26, .56, 0, .12, 0, .05, 'grey'); b.box(.42, .1, .03, 0, .16, .285, .01, 'glass'); b.box(.5, .04, .44, 0, .27, 0, .012, 'grey'); b.pop()
        b.lathe([(.11, 0), (.11, .16), (.2, .19), (.2, .28), (.12, .33), (0, .34)], q*.8, 2.97, -1.35, 'y', 14, 'grey'); b.box(.66, .06, .6, q*.55, 3.0, -.75, .02, 'grey'); b.cyl(.024, .4, q*.55, 3.03, -1.04, 'x', 8, .004, 'dark')
        b.tube([(q*2.02, 2.97, .3), (q*2.02, 3.12, .22), (q*1.98, 3.12, -1.0), (q*1.9, 2.97, -1.1)], .015, 5, 'rail')
    b.rod((-.5, 2.95, .8), (-.5, 3.28, .8), .04, 8, 'dark'); b.cyl(.06, .16, -.5, 3.3, .8, 'y', 10, .01, 'dark'); b.box(1.0, .62, .06, 0, 1.4, -2.62, .02, 'grey')
    for q in (1, -1):                                          # the guns, each in its own cradle, balance weights at the slot
        x = q*1.23; g.cyl(.52, .84, x, ty, tz+.45, 'x', 32, .03, 'grey'); g.box(.5, .62, .75, x, ty, tz+.8, .08, 'grey'); g.cyl(.27, .5, x, ty, tz+1.35, 'z', 26, .02, 'grey'); g.ring(.275, .02, x, ty, tz+1.55, 'z', 26, 5, 'grey')
        g.lathe([(0, .9), (.235, .9), (.225, 2.4), (.2, 2.46), (.185, 3.3), (.155, 3.36), (.118, L-.3), (.112, L-.24), (.15, L-.16), (.152, L-.02), (.14, L), (.07, L), (.07, L-.6), (0, L-.6)], x, ty, tz, 'z', 26, 'smooth'); [g.ring(r, .01, x, ty, tz+v, 'z', 22, 4, 'grey') for v, r in ((2.43, .222), (3.33, .188))]
        g.cyl(.06, .7, x+.24, ty+.18, tz+1.1, 'z', 12, .01, 'grey')
    slate(b, g); return ty, tz


KINDS = {'bl15': (turret15, 2), 'bl15u': (turret15u, 2), 'qf4': (dp4, 2), 'pom8': (pom8, 8), 'up20': (up20, 20), 'bl14q': (turret14q, 4), 'bl14': (turret14, 2), 'qf525': (qf525, 2)}


# ---- what stands about her decks -------------------------------------------------------------------------------------
def quad05(p, x, y, z, yaw=0.0, el=.35):
    """The four-barrelled half-inch machine gun, Mark III: barrels one over another, drums on their outer sides."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, 0), (.62, 0), (.62, .06), (.5, .1), (.4, .16), (.32, .9), (.4, .96), (0, .96)], ax='y', seg=24, mat='grey'); p.bolts(12, .56, 0, .06, 0, r=.016)
        for q in (-1, 1): p.side([(-.2, .94), (.24, .94), (.12, 1.66), (-.08, 1.66)], .05, q*.34, mat='grey')
        p.box(.36, .3, .3, .62, 1.12, -.1, .03, 'grey'); p.rod((.62, .5, -.55), (.3, .5, -.2), .03, 6, 'grey'); p.box(.32, .05, .3, .62, .8, -.55, .02, 'canvas'); p.rod((.62, .5, -.55), (.62, .78, -.55), .03, 6, 'grey'); p.handwheel(.13, .62, 1.12, -.3, ax='z', mat='dark', knob=False)
        with p.at(T(0, 1.52, 0) @ RX(-el)):
            p.cyl(.06, .8, 0, 0, 0, 'x', 12, .006, 'dark'); p.side([(-.42, -.36), (.3, -.36), (.3, .36), (-.42, .36)], .09, -.06, mat='grey')
            for i in range(4):
                v = -.27+.18*i; p.box(.13, .13, .72, .06, v, -.2, .015, 'gun'); p.cyl(.036, .82, .06, v, .52, 'z', 10, .005, 'gun'); p.cyl(.022, .3, .06, v, 1.02, 'z', 8, .003, 'gun'); p.lathe([(.03, 0), (.055, .16), (.05, .16), (.02, .04)], .06, v, 1.16, 'z', 12, 'gun'); p.cyl(.15, .12, .2+.02*(i % 2), v, -.12-.12*(i % 2), 'x', 16, .01, 'dark')
            [p.ring(r, .006, .42, .3, .42, 'z', 14, 4, 'dark') for r in (.06, .13)]; p.rod((.42, 0, .3), (.42, .3, .42), .012, 5, 'dark')


def hacs(p, x, y, z, yaw=0.0, r=1.55):
    """The high-angle director, Mark III: an open-topped round tub on its trunk, the fifteen-foot rangefinder through it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, 0), (r*.62, 0), (r*.62, .5), (r*.98, .62), (r, .66), (r, 1.62), (r-.05, 1.64), (r-.05, .72), (0, .72)], ax='y', seg=44, mat='grey'); p.ring(r, .03, 0, 1.62, 0, 'y', 44, 6, 'grey'); p.ring(r+.005, .02, 0, .9, 0, 'y', 44, 5, 'grey')
        p.lathe([(.17, -2.3), (.2, -2.28), (.2, -1.98), (.165, -1.9), (.165, 1.9), (.2, 1.98), (.2, 2.28), (.17, 2.3), (0, 2.3)], 0, 1.72, .15, 'x', 20, 'grey'); p.box(.5, .5, .5, 0, 1.66, .1, .05, 'grey'); [p.cyl(.09, .04, q*2.12, 1.72, .34, 'z', 14, .006, 'glass') for q in (-1, 1)]; [p.cyl(.12, .1, q*2.12, 1.72, .3, 'z', 16, .01, 'grey') for q in (-1, 1)]
        for q in (-1, 1): p.box(.26, .34, .3, q*.75, 1.5, .55, .03, 'dark'); p.cyl(.05, .5, q*.75, 1.78, .5, 'z', 12, .008, 'dark'); p.box(.34, .08, .34, q*.6, 1.12, -.5, .03, 'canvas'); p.beam((q*.6, .72, -.5), (q*.6, 1.1, -.5), .06, .06, 'grey')
        p.push(T(0, 1.62, r-.02) @ RX(-.35)); p.box(1.5, .4, .03, 0, .18, 0, .01, 'grey'); p.pop()
        for i in range(5): p.rod((-.2, .1+.3*i, -r-.12), (.2, .1+.3*i, -r-.12), .014, 5, 'rail')


def lamp44(p, x, y, z, yaw=0.0, pitch=-.12, r=.6):
    """A forty-four-inch searchlight on its turntable, trunnioned between two arms."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, 0), (.62, 0), (.62, .07), (.5, .1), (.42, .26), (0, .26)], ax='y', seg=28, mat='grey'); p.bolts(12, .56, 0, .07, 0, r=.018)
        for q in (-1, 1): p.beam((q*.3, .24, 0), (q*(r+.12), .55, 0), .09, .12, 'grey'); p.beam((q*(r+.12), .5, 0), (q*(r+.12), 1.16, 0), .07, .16, 'grey'); p.cyl(.09, .12, q*(r+.1), 1.12, 0, 'x', 14, .01, 'dark')
        with p.at(T(0, 1.12, 0) @ RX(pitch)):
            p.lathe([(0, -.5), (r*.5, -.47), (r*.86, -.34), (r, -.12), (r, .36), (r+.04, .38), (r+.04, .46), (r-.03, .47), (r-.03, .4)], ax='z', seg=36, mat='grey'); p.lathe([(r-.03, .41), (0, .43)], ax='z', seg=36, mat='glass'); [p.ring(r+.012, .014, 0, 0, v, 'z', 32, 4, 'grey') for v in (-.1, .14)]
            p.box(.3, .22, .5, 0, r+.1, -.05, .03, 'grey'); p.cyl(.1, .16, 0, r+.26, -.05, 'y', 12, .01, 'grey'); [p.beam((e, -r*.93, .42), (e, r*.93, .42), .014, .03, 'dark') for e in (-.2, .2)]; p.box(.24, .3, .2, r*.72, -r*.7, -.1, .02, 'dark')


def pomdir(p, x, y, z, yaw=0.0):
    """The pom-pom's own director, Mark III: a little open tub, two sights and a short rangefinder."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(0, 0), (.55, 0), (.55, .5), (.98, .58), (1.0, .62), (1.0, 1.42), (.96, 1.44), (.96, .66), (0, .66)], ax='y', seg=36, mat='grey'); p.ring(1.0, .025, 0, 1.42, 0, 'y', 36, 5, 'grey'); p.cyl(.09, 1.4, 0, 1.6, .1, 'x', 16, .012, 'grey'); p.box(.4, .5, .4, 0, 1.4, .1, .04, 'grey'); [p.ring(q, .008, .5, 1.8, .4, 'z', 16, 4, 'dark') for q in (.07, .15)]; p.rod((.5, 1.5, .3), (.5, 1.8, .4), .014, 5, 'dark'); [p.cyl(.05, .4, e, 1.52, .4, 'z', 12, .006, 'dark') for e in (-.45, .45)]


def carley(p, x, y, z, w=1.5, l=2.75, yaw=0.0, tilt=None):
    p.raft(x, y, z, w, l, .19, tilt)
