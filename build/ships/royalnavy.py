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


def turret14(b, g, quad=False, crown=False, tri=False):
    ty, tz, L = (1.5, .05, 16.8) if tri else (1.34, .05, 15.35); B, R = (B16L, R16L) if tri else (B14Q, R14Q) if quad else (B14, R14); tops = T16L if tri else [2.3, 2.88, 2.62, 2.54, 2.5, 2.5] if quad else [2.54, 2.93, 2.95, 2.95, 2.95, 2.95]; cq = 1.14 if tri else 1; quad = quad or tri
    m = 12; V = shell_(b, B, R, .06, tops, bead=.032, bolts=.42); zf = B[0][1]; rb = 6.0 if tri else 5.7 if quad else 4.55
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
    gx = (-2.5, 0, 2.5) if tri else (-3.66, -1.22, 1.22, 3.66) if quad else (-1.22, 1.22)
    # the straps over the joints of her roof's plates, bolted either side
    for z in ((0, -2.3, -4.5) if quad else (0, -2.0, -4.0)):
        x = wide(z)-.12; b.box(2*x, .03, .2, 0, top(z)+.012, z, .008, 'grey'); n = int(2*x/.32)
        for i in range(n): u = lerp(-x+.15, x-.15, i/(n-1)); [b.lathe([(.03, 0), (.027, .02), (0, .024)], u, top(z)+.024, z+e, 'y', 6, 'grey') for e in (-.065, .065)]
    zc, e_, xo = (-5.1, .95, 7.1) if tri else (-4.85, .92, 6.95) if quad else (-4.6, .74, 5.02); hb = 1.2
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
    w = .84 if tri else .74; zr = 1.75 if quad else 1.9
    for x in gx:
        P_ = [(zf+.02, .32), (zf+.3, .5), (zf+.52, .95), (zf+.5, 1.62), (zf+.18, top(zf)+.02), (lerp(zf, zr, .5), top(lerp(zf, zr, .5))+.24), (zr+.35, top(zr)+.14), (zr, top(zr)+.0)]
        rings = [[(x+u, y-(.06 if abs(u) > w-.1 else 0)*(k not in (0, 7)), z-(.1 if abs(u) > w-.1 and k in (1, 2, 3) else 0)) for k, (z, y) in enumerate(P_)] for u in (-w, -w+.14, -.3, 0, .3, w-.14, w)]
        n = len(P_); V_ = [p for r in rings for p in r]; F_ = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(6) for j in range(n-1)]; b.add(V_, F_, 'dark')
        for u in (-w, w):                                     # its cheeks down to the plate, and the batten that holds its edge
            e = 0 if u < 0 else 6; lo = [(x+u, max(.3, min(y, top(max(zr, min(zf, z))))) if k not in (1, 2, 3) else y, min(z, zf)) for k, (z, y) in enumerate(P_)]; b.add(rings[e]+lo, [(j, j+1, n+j+1, n+j) for j in range(n-1)], 'dark')
            b.tube([(x+u*1.05, .28, zf+.03), (x+u*1.05, top(zf)-.0, zf+.03), (x+u*1.05, top(zr)+.03, zr)], .04, 5, 'grey'); [b.cube(.05, .06, .06, x+u*1.1, lerp(.4, top(zf)-.1, k/5), zf+.05, 'grey') for k in range(6)]; [b.cube(.05, .05, .06, x+u*1.1, top(lerp(zf, zr, (k+.5)/6))+.03, lerp(zf, zr, (k+.5)/6), 'grey') for k in range(6)]
        for k in (1, 3, 4, 5): z, y = P_[k]; b.tube([(x+u, y+.012-(.06 if abs(u) > w-.1 else 0), z+.012-(.1 if abs(u) > w-.1 and k in (1, 3) else 0)) for u in (-w, -w+.14, -.3, 0, .3, w-.14, w)], .022, 5, 'dark')
        boot(g, x, ty, zf+.3, zf+1.55, .43*cq, [(0, .62*cq, .6*cq, .62*cq), (.3, .58*cq, .56*cq, .58*cq), (.62, .5*cq, .5*cq, .5*cq), (.86, .45*cq, .45*cq, .45*cq), (1, .445*cq, .445*cq, .445*cq)], mat='dark', beads=(.18, .46, .72))
        barrel(g, x, ty, tz, [(q_*cq, v+(L-15.35)*v/15.35) for q_, v in ((.43, 3.4), (.43, 5.6), (.425, 5.7), (.405, 7.8), (.36, 7.9), (.345, 9.6), (.29, 14.7), (.285, 14.85))], .203 if tri else .178, L, 40)
        for v, r in ((5.65, .432), (7.86, .41)): g.ring(r*cq, .013, x, ty, tz+v*L/15.35, 'z', 28, 4, 'grey')
    slate(b, g); return ty, tz


def turret14q(b, g): return turret14(b, g, True)


# the 16-inch Mark II of the Lion's design, three guns in a house of the same family, off the 1938 sheer drawing and the plan of her
B16L = [(4.2, 4.9), (5.65, .9), (5.75, -4.4), (5.1, -6.7), (3.95, -7.8), (2.9, -8.4)]
R16L = [(3.7, 4.9), (5.0, .9), (5.1, -4.3), (4.65, -6.55), (3.65, -7.65), (2.7, -8.28)]
T16L = [2.72, 3.22, 3.4, 3.32, 3.28, 3.28]


def turret16l(b, g): return turret14(b, g, tri=True)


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


# ---- the 16-inch triple, Mark I ----------------------------------------------------------------------------------
# From the Rodney's own profile as fitted (an eighth of an inch to the foot) and photographs of her: flat plates, a face that
# leans well back, a rear cut under, three tall round-headed ports for forty degrees of elevation, her rangefinder's ends boxed
# out at the after corners. B's roof carries a tub for a pom-pom.
B16 = [(3.95, 5.75), (5.72, 2.75), (5.74, -5.7), (4.35, -7.05)]
R16 = [(3.62, 4.4), (5.24, 1.95), (5.3, -6.9), (4.15, -8.5)]
T16 = [2.42, 2.62, 2.7, 2.7]


def turret16(b, g, tub=False):
    ty, tz, L = 1.25, .05, 16.45; m = 8; V = shell_(b, B16, R16, .06, T16, bead=.034, bolts=.4); rb = 5.0
    b.lathe([(0, -.2), (rb, -.2), (rb, -.04), (rb-.12, .0), (rb-.12, .1), (0, .1)], ax='y', seg=80, mat='grey'); b.bolts(56, rb-.06, 0, -.04, 0, r=.034)
    H = [(z, h) for (x, z), h in zip(R16, T16)]
    top = lambda z: next((lerp(h0, h1, (z0-z)/(z0-z1)) for (z0, h0), (z1, h1) in zip(H, H[1:]) if z1 <= z <= z0), T16[-1] if z < 0 else T16[0])
    wide = lambda z: next((lerp(x0, x1, (z0-z)/(z0-z1)) for (x0, z0), (x1, z1) in zip(R16, R16[1:]) if z1 <= z <= z0), 3.6)
    # straps over the joints of her roof plates, rivets either side of each; two more fore and aft
    for z in (1.95, -.9, -3.7, -6.9):
        x = wide(z)-.14; b.box(2*x, .03, .24, 0, top(z)+.012, z, .008, 'grey'); n = int(2*x/.3)
        for i in range(n): u = lerp(-x+.15, x-.15, i/(n-1)); [b.lathe([(.032, 0), (.028, .02), (0, .024)], u, top(z)+.025, z+e, 'y', 6, 'grey') for e in (-.075, .075)]
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        # the rangefinder's end: an armoured box standing out at the after corner, its window forward under a brow
        zc = -5.7; h1 = 2.42; sec = lambda x, e, lo, hi: [(q*x, y, zc+z) for z, y in rrect(-e, lo, e, hi, .08, 3)]
        r = [sec(4.9, .72, 1.05, h1), sec(6.42, .72, 1.05, h1), sec(6.5, .64, 1.13, h1-.08)]; b.loft(r if q > 0 else [k[::-1] for k in r], 'grey'); [b.tube(sec(x, .735, 1.035, h1+.015), .022, 5, 'grey', closed=True) for x in (5.75, 6.38)]
        b.push(T(q*6.1, 1.78, zc+.72)); b.box(.56, .62, .07, 0, 0, 0, .03, 'grey'); b.box(.36, .4, .05, 0, 0, .035, .02, 'glass'); b.box(.64, .05, .2, 0, .37, .07, .012, 'grey'); [b.cyl(.025, .07, e, .36, .02, 'x', 7, .004, 'dark') for e in (-.22, .22)]; b.pop()
        b.push(T(q*6.5, 1.74, zc)); b.box(.05, .9, .9, 0, 0, 0, .06, 'grey'); [b.bolt(q*.025, a, c, .035, ax='x' if q > 0 else '-x', mat='grey') for a in (-.34, 0, .34) for c in (-.34, .34)]; b.pop(); b.beam((q*5.6, .5, zc), (q*6.3, 1.05, zc), .1, .9, 'grey')
        # the layers' and trainers' sighting ports, round-headed castings on her slanting shoulder and her side
        for i, u, v in ((0, .45, .55), (1, .12, .62)):
            with b.at(at_(i, u, v)): b.lathe([(.34, 0), (.33, .1), (.24, .28), (0, .34)], 0, 0, 0, 'z', 24, 'grey'); b.box(.32, .2, .16, 0, .02, .28, .05, 'grey'); b.cube(.22, .09, .02, 0, .02, .365, 'black'); b.box(.42, .035, .22, 0, .15, .3, .01, 'grey')
        for u in (.0, .28, .56, .84) if False else (.28, .56, .84): a, c = [at_(1, u, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c+Vector((q*.012, 0, 0))), .03, .2, 'grey')
        for i in (1,):                                      # rungs up her side, a rail each side of them, her door aft
            for v in range(7):
                with b.at(at_(i, .42, .1+.13*v)): b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail')
            with b.at(at_(i, .2, .5)): b.tube([(-1.0, 0, 0), (-.94, 0, .1), (.94, 0, .1), (1.0, 0, 0)], .018, 5, 'rail')
            with b.at(at_(i, .7, .72)): b.tube([(-.9, 0, 0), (-.84, 0, .1), (.84, 0, .1), (.9, 0, 0)], .018, 5, 'rail')
        with b.at(at_(2, .5, .06)): b.door(0, 0, .0, 'z+', .72, 1.45)
        for z in (1.2, -2.4, -6.2): b.ring(.1, .028, q*(wide(z)-.35), top(z)+.09, z, 'x', 12, 5, 'dark')
        x, z = 3.9, -2.4; b.push(T(q*x, top(z), z)); b.box(.95, .09, .95, 0, .04, 0, .03, 'grey'); b.box(.78, .06, .78, 0, .1, 0, .02, 'grey'); [b.cyl(.03, .18, .42, .11, e, 'z', 8, .005, 'dark') for e in (-.2, .2)]; b.tube([(-.16, .12, .22), (-.16, .19, .22), (.16, .19, .22), (.16, .12, .22)], .013, 4, 'dark'); b.pop()
        for x, z in ((2.1, .6), (4.4, .2), (4.5, -5.0)) if not tub else () if tub == 'bare' else ((2.1, .6), (4.4, .2)): b.lathe([(.16, 0), (.16, .2), (.3, .24), (.3, .37), (.19, .44), (0, .46)], q*x, top(z), z, 'y', 18, 'grey')
        b.rail([(q*(wide(z)-.14), top(z), z) for z in (1.6, -.9, -3.7, -6.7)], .5, 2, 1.2) if tub != 'bare' else None
        # a carley float laid either hand of her roof
        if not tub:
            b.push(T(q*2.4, top(-5.4)+.24, -5.4)); b.tube([(x, 0, z) for x, z in rrect(-.75, -1.35, .75, 1.35, .62, 5)], .2, 10, 'canvas', closed=True); [b.beam((-.7, -.06, e), (.7, -.06, e), .1, .05, 'wood') for e in (-1.0, -.6, -.2, .2, .6, 1.0)]; [b.tube([(e_*.95, -.2, e), (e_*.95, .06, e), (e_*.72, .21, e), (e_*.5, .06, e)], .02, 4, 'dark') for e in (-.8, .8) for e_ in (-1, 1)]; b.pop()
    b.push(T(0, 1.35, -7.78) @ RX(-.5)); b.box(1.3, 1.1, .08, 0, 0, -.02, .04, 'grey'); [b.bolt(x, y, -.06, .03, ax='-z', mat='grey') for x in (-.5, -.17, .17, .5) for y in (-.45, .45)]; b.pop()
    # three ports: a round-headed slot up the leaning face and back into her roof, its rim standing proud, black within
    w = .72; f0, f1 = Vector((0, .06, 5.75)), Vector((0, T16[0], 4.4)); up = (f1-f0).normalized(); nf = Vector((0, -up.z, up.y)); zr = 3.2; slope = (top(3.2)-top(4.4))/-1.2
    face = lambda x, h, o=0.0: tuple(f0+up*h+nf*o+Vector((x, 0, 0))); hh = (f1-f0).length; roof_ = lambda x, z, o=0.0: (x, top(z)+o, z)
    for x in (-2.52, 0, 2.52):
        O = [face(x-w, .32, .042), face(x-w, hh+.03, .042)]+[roof_(x-w*math.cos(t), 3.75-.5*math.sin(t), .042) for t in [pi*k/12 for k in range(13)]]+[face(x+w, hh+.03, .042), face(x+w, .32, .042)]
        b.add([O[0], O[1], O[-2], O[-1]], [(0, 1, 2, 3)], 'black'); b.add([O[1]]+O[2:-2]+[O[-2]], [tuple(range(15))], 'black')
        rim = [face(x-w, .32, .03)]+[face(x-w, hh+.01, .03)]+[roof_(x-w*math.cos(t), 3.75-.5*math.sin(t), .03) for t in [pi*k/12 for k in range(13)]]+[face(x+w, hh, .03), face(x+w, .32, .03)]; b.tube(rim, .075, 7, 'grey', closed=True)
        for s in (1, -1): [b.lathe([(.032, 0), (.028, .024), (0, .03)], 0, 0, 0, 'z', 6, 'grey', r=T(*face(x+s*(w+.17), .3+.3*k, .0)) @ RX(-math.atan2(nf.y, nf.z))) for k in range(8)]
        # the shield that turns with the gun and closes the port, the barrel in its steps
        g.cyl(1.02, 2*w-.1, x, ty, 3.55, 'x', 40, .04, 'dark')
        g.lathe([(0, 4.35), (.62, 4.35), (.62, 4.62), (.55, 4.7), (0, 4.7)], x, ty, 0, 'z', 32, 'dark'); [g.bolt(x+.57*math.cos(a), ty+.57*math.sin(a), 4.62, .028, ax='z', mat='dark') for a in [2*pi*k/14 for k in range(14)]]
        barrel(g, x, ty, tz, [(.56, 4.5), (.55, 7.0), (.545, 7.05), (.49, 7.2), (.48, 9.6), (.47, 9.7), (.43, 9.85), (.33, 15.4), (.33, 15.7), (.355, 15.95)], .203, L, 40)
        for v, r in ((7.0, .562), (9.62, .492)): g.ring(r, .014, x, ty, tz+v, 'z', 28, 4, 'grey')
    if tub and tub != 'bare':                              # the round screen for B's pom-pom on her roof, its lockers
        z = -3.55; b.lathe([(2.5, 2.6), (2.5, 2.98), (0, 2.98)], 0, 0, z, 'y', 56, 'grey'); r_ = 2.75; b.lathe([(r_-.05, 2.6), (r_, 2.6), (r_, 3.95), (r_-.05, 3.95), (r_-.05, 2.98)], 0, 0, z, 'y', 64, 'grey'); b.ring(r_, .035, 0, 3.95, z, 'y', 64, 6, 'grey'); [b.beam(((r_+.02)*math.cos(a), 2.66, z+(r_+.02)*math.sin(a)), ((r_+.02)*math.cos(a), 3.9, z+(r_+.02)*math.sin(a)), .05, .05, 'grey') for a in [2*pi*(k+.5)/18 for k in range(18)]]
        b.box(3.0, 1.15, 1.35, 0, 3.27, -7.2, .05, 'grey'); [b.box(1.3, 1.0, .05, e, 3.25, -7.89, .02, 'grey') for e in (-.75, .75)]; b.box(3.1, .05, 1.45, 0, 3.86, -7.2, .015, 'grey')
        for q in (1, -1): b.rungs(q*2.75, 2.75, 3.9, z, 'x+' if q > 0 else 'x-', .4, .3, .1)
    slate(b, g); return ty, tz


def turret16t(b, g): return turret16(b, g, True)


# ---- the 6-inch twin, Mark XVIII ------------------------------------------------------------------------------------
# From the Rodney's profile, a plan of her and photographs: a flat face that leans back with two open-headed ports, shoulders
# cut off, her sides drawn round into a half-circle behind.
def twin6(b, g):
    ty, tz, L = 1.42, .1, 6.75; arc = [(2.66*math.cos(a), -.55-2.75*math.sin(a)) for a in [pi/2*k/8 for k in range(8)]]
    base = [(1.95, 2.72), (2.6, 1.75), (2.7, .4)]+arc; roof = [(1.78, 1.72), (2.3, .98), (2.42, .2)]+[(x*.9, -.55+(z+.55)*.93) for x, z in arc]; n = len(base); m = 2*n; tops = [2.42, 2.5, 2.56]+[2.6]*8; V = shell_(b, base, roof, .05, tops, bead=.024, bolts=.3)
    b.lathe([(0, -.14), (2.42, -.14), (2.42, -.02), (2.34, .0), (2.34, .08), (0, .08)], ax='y', seg=56, mat='grey'); b.bolts(36, 2.38, 0, -.02, 0, r=.022)
    H = [(z, h) for (x, z), h in zip(roof, tops)]; top = lambda z: next((lerp(h0, h1, (z0-z)/(z0-z1)) for (z0, h0), (z1, h1) in zip(H, H[1:]) if z1 <= z <= z0), 2.6 if z < 0 else 2.42)
    for z, x in ((.3, 2.25), (-1.5, 2.05)): b.box(2*x, .025, .16, 0, top(z)+.01, z, .006, 'grey'); [b.lathe([(.024, 0), (.02, .015), (0, .018)], lerp(-x+.1, x-.1, i/14), top(z)+.02, z+e, 'y', 6, 'grey') for i in range(15) for e in (-.055, .055)]
    f0, f1 = Vector((0, .05, 2.72)), Vector((0, 2.42, 1.72)); up = (f1-f0).normalized(); nf = Vector((0, -up.z, up.y)); face = lambda x, h, o=0.0: tuple(f0+up*h+nf*o+Vector((x, 0, 0))); hh = (f1-f0).length; w = .37; tilt = -math.atan2(nf.y, nf.z)
    for q in (1, -1):
        x = q*1.04; O = [face(x-w, .62, .036), face(x-w, hh+.02, .036)]+[(x-w*math.cos(t), top(1.25-.35*math.sin(t))+.034, 1.25-.35*math.sin(t)) for t in [pi*k/10 for k in range(11)]]+[face(x+w, hh+.02, .036), face(x+w, .62, .036)]; lo = [(x+w*math.cos(t), .62-.3*math.sin(t)) for t in [pi*k/10 for k in range(11)]]
        b.add([O[0], O[1], O[-2], O[-1]], [(0, 1, 2, 3)], 'black'); b.add([O[1]]+O[2:-2]+[O[-2]], [tuple(range(13))], 'black'); b.add([face(a, h, .036) for a, h in lo], [tuple(range(11))[::-1]], 'black')
        b.tube([face(x-w, .62, .02), face(x-w, hh+.01, .02)]+[(a, h+.012, c) for a, h, c in O[2:-2]]+[face(x+w, hh+.01, .02), face(x+w, .62, .02)]+[face(a, h, .02) for a, h in lo[1:-1]], .038, 6, 'grey', closed=True)
        g.cyl(.62, 2*w-.05, x, ty, tz+1.35, 'x', 32, .03, 'dark'); g.lathe([(0, 1.85), (.3, 1.85), (.3, 2.1), (.26, 2.16), (0, 2.16)], x, ty, tz, 'z', 24, 'dark')
        barrel(g, x, ty, tz, [(.235, 2.0), (.23, 3.3), (.215, 3.36), (.205, 4.2), (.185, 4.28), (.135, L-.35), (.13, L-.25), (.145, L-.12)], .076, L, 26); g.ring(.236, .01, x, ty, tz+3.3, 'z', 22, 4, 'grey')
        # the sighting ports in her shoulders, flaps on her roof, rungs and a door in her round back
        i0 = 0 if q > 0 else m-2; at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        with b.at(at_(0, .5, .62)): b.box(.44, .4, .06, 0, 0, .01, .03, 'grey'); b.cube(.26, .16, .02, 0, 0, .045, 'black'); b.box(.5, .035, .18, 0, .22, .06, .01, 'grey')
        for k in range(6):
            with b.at(at_(3, .5, .1+.15*k)): b.tube([(-.18, 0, -.02), (-.18, 0, .12), (.18, 0, .12), (.18, 0, -.02)], .014, 5, 'rail')
        with b.at(at_(1, .5, .55)): b.tube([(-.5, 0, 0), (-.45, 0, .09), (.45, 0, .09), (.5, 0, 0)], .015, 5, 'rail')
        b.lathe([(.12, 0), (.12, .16), (.22, .19), (.22, .29), (.14, .34), (0, .36)], q*1.7, top(-.4), -.4, 'y', 16, 'grey'); b.push(T(q*.95, top(-2.1), -2.1)); b.box(.75, .08, .75, 0, .04, 0, .025, 'grey'); b.box(.6, .05, .6, 0, .09, 0, .015, 'grey'); b.tube([(-.13, .1, .18), (-.13, .16, .18), (.13, .16, .18), (.13, .1, .18)], .012, 4, 'dark'); b.pop()
        for z in (.7, -2.4): b.ring(.07, .02, q*1.3, top(z)+.06, z, 'x', 12, 5, 'dark')
    # the block between her two guns, its flaps; the officer's hood on her roof
    with b.at(T(*face(0, 1.35, .04)) @ RX(tilt)): b.box(.86, 1.5, .1, 0, 0, 0, .03, 'grey'); [(b.box(.3, .34, .05, e, .3, .06, .015, 'grey'), b.cyl(.02, .3, e, .49, .08, 'x', 7, .004, 'dark')) for e in (-.2, .2)]; b.box(.6, .3, .05, 0, -.35, .06, .015, 'grey')
    b.box(.7, .34, .6, 0, top(-.55)+.16, -.55, .06, 'grey'); b.box(.44, .11, .03, 0, top(-.55)+.2, -.24, .01, 'glass'); b.box(.6, .04, .5, 0, top(-.55)+.35, -.55, .012, 'grey')
    slate(b, g); return ty, tz


# ---- the 4.7-inch high-angle gun, Mark VIII, on its open mounting, Mark XII ------------------------------------------------
# From photographs of the Rodney's: a broad round platform, tall cheeks, the recoil cylinder and the run-out spring over the
# barrel, the loading tray and its rammer on her left, the fuze setter behind.
def ha47(b, g):
    ty, tz, L = 1.92, .0, 3.62
    b.lathe([(0, 0), (1.25, 0), (1.25, .07), (1.12, .11), (1.02, .3), (1.02, .4), (0, .4)], ax='y', seg=44, mat='grey'); b.bolts(26, 1.18, 0, .07, 0, r=.024)
    o = [(1.5*math.cos(a), -.25+1.75*math.sin(a)) for a in [2*pi*i/32 for i in range(32)]]; b.prism(o, .4, .46, 'dark'); b.tube([(x, .43, z) for x, z in o], .028, 5, 'grey', closed=True)
    for i in range(8): a = 2*pi*(i+.5)/8; b.beam((1.0*math.cos(a), .18, 1.0*math.sin(a)), (1.38*math.cos(a), .42, -.2+1.5*math.sin(a)), .05, .1, 'grey')
    for q in (1, -1):
        c = [(-.78, .46), (.74, .46), (.5, 1.15), (.28, ty+.22), (-.2, ty+.22), (-.46, 1.15)]; b.side(c, .09, q*.46, mat='grey'); b.tube([(q*.46, y, z) for z, y in c], .024, 5, 'grey', closed=True); b.side([(-.46, .58), (.44, .58), (.24, 1.12), (-.22, 1.12)], .12, q*.46, mat='grey')
        b.cyl(.21, .14, q*.54, ty, tz, 'x', 20, .016, 'grey'); b.cyl(.1, .2, q*.56, ty, tz, 'x', 14, .01, 'dark'); [b.bolt(q*.61, ty+.15*math.sin(a), tz+.15*math.cos(a), .018, ax='x' if q > 0 else '-x', mat='dark') for a in [2*pi*k/6 for k in range(6)]]
        # layer to one hand, trainer to the other: gearbox, wheels, seat, telescope on its arm
        b.box(.34, .7, .5, q*.78, .84, .36, .035, 'grey'); b.cyl(.19, .12, q*.98, 1.02, .4, 'x', 18, .014, 'grey'); b.handwheel(.2, q*1.08, 1.02, .4, ax='x', mat='dark', knob=False); b.handwheel(.16, q*.8, 1.32, .72, ax='z', mat='dark', knob=False); b.rod((q*.8, 1.32, .7), (q*.78, 1.16, .5), .025, 6, 'dark')
        b.rod((q*1.0, .46, -.35), (q*1.0, .86, -.35), .04, 8, 'grey'); b.box(.36, .07, .36, q*1.0, .9, -.35, .025, 'canvas'); b.box(.34, .3, .05, q*1.0, 1.12, -.56, .02, 'canvas')
        b.beam((q*.56, ty-.05, .1), (q*.92, 1.86, .2), .06, .06, 'grey'); b.cyl(.055, .62, q*.92, 1.88, .4, 'z', 12, .008, 'dark'); b.cyl(.07, .1, q*.92, 1.88, .04, 'z', 12, .008, 'dark')
        b.tube([(q*1.36, .46, -.7), (q*1.36, 1.3, -.7), (q*.8, 1.3, -1.7), (q*.8, .46, -1.7)], .02, 5, 'rail'); b.rod((q*1.3, .46, -.8), (q*1.3, 1.3, -.8), .018, 5, 'rail')
    b.beam((-.44, .8, .5), (.44, .8, .5), .14, .16, 'grey'); b.beam((-.44, .72, -.55), (.44, .72, -.55), .12, .14, 'grey')
    b.box(.4, .62, .5, -1.0, .77, -1.15, .03, 'grey'); b.cyl(.13, .34, -1.0, 1.2, -1.15, 'z', 16, .012, 'grey'); b.handwheel(.13, -1.24, 1.0, -1.15, ax='x', mat='dark', knob=False); [b.lathe([(0, 0), (.06, 0), (.06, .3), (.03, .44), (0, .5)], .95+.16*k, .46, -1.2, 'y', 10, 'brass') for k in range(2)]
    # the gun: its long cradle, the two cylinders over it, breech ring and block, the tray that swings with it
    g.cyl(.14, .92, 0, ty, tz, 'x', 18, .012, 'grey'); g.box(.4, .3, 1.7, 0, ty-.22, .22, .04, 'grey'); g.lathe([(0, -.55), (.26, -.55), (.27, -.5), (.27, .95), (.25, 1.0), (0, 1.0)], 0, ty, tz, 'z', 26, 'grey'); [g.ring(.275, .014, 0, ty, tz+v, 'z', 24, 4, 'grey') for v in (-.2, .3, .9)]
    for y, r, z0, z1 in ((.36, .115, -.5, 1.25), (.6, .095, -.35, 1.05)): g.lathe([(0, z0), (r, z0), (r+.012, z0+.05), (r+.012, z0+.14), (r, z0+.16), (r, z1-.16), (r+.012, z1-.14), (r+.012, z1-.04), (r-.02, z1), (0, z1)], 0, ty+y, tz, 'z', 18, 'grey')
    [g.box(.3, .5, .08, 0, ty+.36, z, .02, 'grey') for z in (-.12, .78)]; g.box(.46, .5, .5, 0, ty, -.86, .05, 'grey'); g.box(.32, .34, .16, 0, ty, -1.16, .03, 'dark'); g.cyl(.055, .06, 0, ty, -1.25, 'z', 12, .008, 'dark'); g.tube([(.24, ty+.1, -.9), (.36, ty+.14, -.94), (.38, ty+.34, -1.0)], .025, 6, 'dark')
    g.box(.62, .5, .3, 0, ty-.12, -1.42, .05, 'grey') if False else None
    T_ = [(.17*math.cos(t), .17*math.sin(t)) for t in [lerp(-pi, 0, i/8) for i in range(9)]]; g.loft([[(-.36+x, ty-.02+y, z) for x, y in T_]+[(-.36+x*.86, ty-.02+y*.86, z) for x, y in T_[::-1]] for z in (-1.85, -.7)], 'dark'); g.cyl(.05, 1.3, -.62, ty-.02, -1.2, 'z', 10, .008, 'grey'); [g.beam((-.2, ty-.14, z), (-.62, ty-.12, z), .05, .05, 'grey') for z in (-.75, -1.5)]
    g.box(.5, .34, .22, 0, ty+.5, -.72, .04, 'grey')                                                   # the balance weight over her breech
    g.lathe([(0, .9), (.2, .9), (.19, 1.5), (.165, 1.56), (.12, L-.3), (.112, L-.24), (.128, L-.12), (.128, L-.02), (.12, L), (.06, L), (.06, L-.5), (0, L-.5)], 0, ty, tz, 'z', 24, 'smooth'); g.ring(.196, .012, 0, ty, tz+1.48, 'z', 22, 4, 'grey')
    slate(b, g); return ty, tz


# ---- the 6-inch triple, Mark XXIII, of the Colonies ---------------------------------------------------------------------
# From the Fiji's own profile and forecastle deck (an eighth of an inch to the foot) and photographs of the Belfast's: a
# flat house with a leaning face, three deep slots cut up through it into her roof, the middle gun set two and a half feet
# back, her sides swelling to a corner a yard abaft the face and drawing in to a many-sided back.
B6T_ = [(2.52, 3.52), (3.52, 1.05), (3.62, .1), (3.62, -1.2), (3.1, -3.75), (1.75, -4.5), (.62, -4.7)]
R6T_ = [(2.36, 2.5), (3.24, .7), (3.36, 0), (3.38, -1.2), (2.92, -3.6), (1.66, -4.3), (.6, -4.5)]
T6T = [2.34, 2.38, 2.4, 2.42, 2.3, 2.24, 2.22]
def turret6t(b, g, cabin=False, quad=False):
    ty, tz, L = 1.33, .55, 7.4 if quad else 6.5; w_ = .62 if quad else 0; B6T, R6T = ([(x+w_, z) for x, z in o] for o in (B6T_, R6T_)); n = len(B6T); m = 2*n; V = shell_(b, B6T, R6T, .05, T6T, bead=.022, bolts=.3); rb = 3.3+w_*.6
    b.lathe([(0, -.62), (rb-.12, -.62), (rb-.12, -.1), (rb, -.08), (rb, .0), (rb-.08, .06), (0, .06)], ax='y', seg=64, mat='grey'); b.bolts(48, rb-.04, 0, .0, 0, r=.02)
    H = [(z, h) for (x, z), h in zip(R6T, T6T)]; top = lambda z: next((lerp(h0, h1, (z0-z)/(z0-z1)) for (z0, h0), (z1, h1) in zip(H, H[1:]) if z1 <= z <= z0), T6T[-1] if z < 0 else T6T[0])
    wide = lambda z: next((lerp(x0, x1, (z0-z)/(z0-z1)) for (x0, z0), (x1, z1) in zip(R6T, R6T[1:]) if z1 <= z <= z0), 1.6)
    for z in (.55, -1.2, -2.7):
        x = wide(z)-.1; b.box(2*x, .024, .17, 0, top(z)+.009, z, .006, 'grey'); k = int(2*x/.22); [b.lathe([(.023, 0), (.019, .014), (0, .017)], lerp(-x+.1, x-.1, i/(k-1)), top(z)+.018, z+e, 'y', 6, 'grey') for i in range(k) for e in (-.055, .055)]
    f0, f1 = Vector((0, .05, 3.52)), Vector((0, T6T[0], 2.5)); up = (f1-f0).normalized(); nf = Vector((0, -up.z, up.y)); hh = (f1-f0).length; tilt = -math.atan2(nf.y, nf.z); w = .39
    face = lambda x, h, o=0.0: tuple(f0+up*h+nf*o+Vector((x, 0, 0)))
    for x, back in ((-2.58, 0), (-.86, 0), (.86, 0), (2.58, 0)) if quad else ((-1.99, 0), (0, .76), (1.99, 0)):
        zc = 1.98-back*.9; lo = [(x+w*math.cos(t), .62-.36*math.sin(t)) for t in [pi*k/12 for k in range(13)]]; arc = [(x-w*math.cos(t), top(zc-.35*math.sin(t)), zc-.35*math.sin(t)) for t in [pi*k/12 for k in range(13)]]
        # the slot: black within, a coaming round it that stands well proud of the face, its flat cheeks
        b.add([face(x-w, .62, .03), face(x-w, hh+.01, .03), face(x+w, hh+.01, .03), face(x+w, .62, .03)], [(0, 1, 2, 3)], 'black'); b.add([face(a, h, .03) for a, h in lo], [tuple(range(13))[::-1]], 'black')
        b.add([(x-w, top(2.5)+.03, 2.5)]+[(a, h+.03, z) for a, h, z in arc]+[(x+w, top(2.5)+.03, 2.5)], [tuple(range(15))], 'black')
        rim = [face(x-w, .62, .05), face(x-w, hh+.03, .05)]+[(a, h+.05, z) for a, h, z in arc]+[face(x+w, hh+.03, .05), face(x+w, .62, .05)]+[face(a, h, .05) for a, h in lo[1:-1]]; b.tube(rim, .05, 7, 'grey', closed=True)
        for s in (1, -1):
            e = x+s*(w+.03); P_ = [face(0, .5, 0), face(0, hh+.02, 0), (0, top(zc)+.0, zc), (0, top(zc)+.16, zc+.1), face(0, hh+.16, .02), face(0, hh-.05, .24), face(0, .75, .2), face(0, .5, .06)]
            b.side([(z, y) for _, y, z in P_], .05, e, mat='grey'); [b.lathe([(.022, 0), (.018, .016), (0, .019)], 0, 0, 0, 'z', 6, 'grey', r=T(*face(x+s*(w+.15), .55+.24*k, .0)) @ RX(tilt)) for k in range(8)]
        gz = tz-back; g.cyl(.7, 2*w-.06, x, ty, gz+1.15, 'x', 36, .03, 'dark'); g.lathe([(0, 1.7), (.33, 1.7), (.33, 1.98), (.28, 2.05), (0, 2.05)], x, ty, gz, 'z', 26, 'dark')
        barrel(g, x, ty, tz-back, [(.25, 1.9), (.245, 3.0), (.23, 3.06), (.215, 3.9), (.195, 3.98), (.138, L-.4), (.132, L-.28), (.148, L-.14)], .085 if quad else .076, L, 28)
        for v, r in ((3.02, .25), (3.94, .22)): g.ring(r, .009, x, ty, gz+v, 'z', 24, 4, 'grey')
    # between the slots: the little hatches with their handles, high on her face
    for x in (-1.72, 0, 1.72) if quad else (-1.0, 1.0):
        with b.at(T(*face(x, 1.72, .012)) @ RX(tilt)): b.box(.62, .34, .05, 0, 0, 0, .025, 'grey'); [b.box(.2, .06, .07, e, .1, .04, .012, 'grey') for e in (-.17, .17)]; [b.tube([(e-.07, -.05, .02), (e-.07, -.05, .09), (e+.07, -.05, .09), (e+.07, -.05, .02)], .012, 5, 'dark') for e in (-.17, .17)]
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        # the layers' and trainers' telescopes in her slanting shoulder, each under its lid
        for u in (.32, .72):
            with b.at(at_(0, u, .66)): b.box(.36, .32, .07, 0, 0, .01, .03, 'grey'); b.cube(.22, .13, .02, 0, 0, .05, 'black'); b.box(.42, .03, .17, 0, .19, .07, .01, 'grey'); [b.bolt(a, c, .05, .014, ax='z', mat='grey') for a in (-.14, .14) for c in (-.12, .12)]
        for i, u in ((2, .6), (3, .35), (3, .75)):
            with b.at(at_(i, u, .5)): b.box(.05, 2.0, .03, 0, 0, .004, .008, 'grey')
        with b.at(at_(3, .55, .05)): b.door(0, 0, 0, 'z+', .62, 1.5)
        for k in range(7):
            with b.at(at_(3, .2, .08+.13*k)): b.tube([(-.17, 0, -.02), (-.17, 0, .11), (.17, 0, .11), (.17, 0, -.02)], .013, 5, 'rail')
        with b.at(at_(3, .55, .9)): b.tube([(-.6, 0, 0), (-.55, 0, .08), (.55, 0, .08), (.6, 0, 0)], .014, 5, 'rail')
        with b.at(at_(2, .45, .9)): b.tube([(-.5, 0, 0), (-.45, 0, .08), (.45, 0, .08), (.5, 0, 0)], .014, 5, 'rail')
        with b.at(at_(4, .5, .55)): b.box(.8, .95, .05, 0, 0, 0, .03, 'grey'); [b.bolt(a, c, .03, .02, ax='z', mat='grey') for a in (-.32, 0, .32) for c in (-.4, .4)]
        # her roof: a vent, a hatch, eyes to lift the plates by, a float laid across the after corner
        b.lathe([(.11, 0), (.11, .15), (.21, .18), (.21, .27), (.13, .32), (0, .34)], q*(2.75+w_), top(-.35), -.35, 'y', 16, 'grey'); b.lathe([(.09, 0), (.09, .12), (.17, .14), (.17, .22), (0, .27)], q*.95, top(.1), .1, 'y', 14, 'grey')
        b.push(T(q*(2.45+w_), top(-1.75), -1.75)); b.box(.72, .07, .72, 0, .03, 0, .025, 'grey'); b.box(.58, .05, .58, 0, .08, 0, .015, 'grey'); b.tube([(-.12, .1, .17), (-.12, .155, .17), (.12, .155, .17), (.12, .1, .17)], .011, 4, 'dark'); [b.cyl(.024, .14, .33, .085, e, 'z', 8, .004, 'dark') for e in (-.17, .17)]; b.pop()
        for x, z in ((3.0+w_, .3), (2.95+w_, -2.6), (1.3+w_, -4.0)): b.ring(.065, .018, q*x, top(z)+.055, z, 'x', 12, 5, 'dark')
        if not cabin:
            b.push(T(q*1.75, top(-3.3)+.2, -3.15) @ RY(-q*.62)); b.tube([(x, 0, z) for x, z in rrect(-.55, -1.0, .55, 1.0, .48, 5)], .16, 10, 'canvas', closed=True); [b.beam((-.5, -.05, e), (.5, -.05, e), .08, .04, 'wood') for e in (-.7, -.35, 0, .35, .7)]; [b.tube([(e_*.72, -.16, e), (e_*.72, .05, e), (e_*.55, .17, e), (e_*.38, .05, e)], .015, 4, 'dark') for e in (-.55, .55) for e_ in (-1, 1)]; b.pop()
    if cabin:                                              # the after control's cabinet on her roof, its scuttles and the periscope's box
        o = [(1.05, .85), (1.05, -1.45), (.75, -1.65)]; o = o+[(-x, z) for x, z in o[::-1]]; t0, t1 = 2.3, 3.85; b.prism(o, t0, t1, 'grey'); b.tube([(x, t1, z) for x, z in o], .025, 5, 'grey', closed=True); b.box(1.0, .4, .82, 0, t1+.2, .3, .035, 'grey'); b.box(.72, .14, .03, 0, t1+.22, .72, .01, 'glass'); b.box(1.1, .03, .92, 0, t1+.41, .3, .01, 'grey')
        for q in (1, -1): b.port(q*1.05, 3.15, -.1, 'x+' if q > 0 else 'x-', .14); b.box(.05, .3, .5, q*1.06, 3.2, -1.0, .02, 'grey'); b.rungs(q*.45, 2.35, 3.8, -1.66, 'z-', .34, .3, .1) if q > 0 else None; b.box(.44, .2, .05, q*.5, 3.35, .86, .02, 'grey'); b.cube(.34, .1, .02, q*.5, 3.35, .89, 'black')
        b.box(1.5, .05, .1, 0, 3.55, .9, .01, 'grey')
    slate(b, g); return ty, tz


def turret6x(b, g): return turret6t(b, g, True)


# ---- the 21-inch triple tubes, Mark IX, of the cruisers -------------------------------------------------------------------
def tubes21(b, g):
    """Three tubes abreast on a turntable, as in the Fiji's profile (24 ft 9 in over all): spoons at their mouths; the trainer
    sits astride their after half behind a low open-backed shield, his gear box and sight before him."""
    from mathutils import Matrix
    b.push(Matrix.Diagonal((1.0, .96, .925, 1.0))); h, z_ = tubes533(b, g, 3, False); b.pop(); h *= .96; t = h+.32
    b.prism([(.95, -1.95), (.95, -.35), (-.95, -.35), (-.95, -1.95)][::-1], t, t+.04, 'dark')
    o = [(.98, -1.25), (.98, -.5), (.68, -.2), (-.68, -.2), (-.98, -.5), (-.98, -1.25)]; b.wall(o, t, t+.68, .025); [b.tube([(x, t+v, z) for x, z in o], .022, 5, 'grey') for v in (.02, .68)]
    for q in (1, -1):
        for e in (-1.15, -.6): [b.lathe([(.018, 0), (.014, .013), (0, .016)], q*.995, t+.08+.11*k, e, 'x' if q > 0 else '-x', 5, 'grey') for k in range(6)]
        b.tube([(q*.97, t+.03, -1.9), (q*.97, t+.64, -1.9), (q*.97, t+.64, -1.25)], .018, 5, 'rail'); b.beam((q*.9, .5, .4), (q*.9, .5, 1.6), .1, .2, 'grey')
    b.box(.36, .5, .4, 0, t+.27, -.62, .03, 'grey'); [b.handwheel(.17, q*.26, t+.4, -.66, ax='x', mat='dark') for q in (1, -1)]; b.rod((0, t, -1.3), (0, t+.36, -1.3), .035, 8, 'grey'); b.box(.38, .06, .34, 0, t+.4, -1.3, .02, 'canvas'); b.box(.36, .26, .05, 0, t+.58, -1.47, .02, 'canvas')
    b.rod((0, t+.5, -.62), (0, t+.76, -.62), .03, 8, 'grey'); b.beam((-.4, t+.77, -.6), (.4, t+.77, -.6), .05, .05, 'grey'); [b.cyl(.03, .3, q*.36, t+.82, -.55, 'z', 10, .005, 'dark') for q in (1, -1)]
    return h, 0.0


def turret45bd(b, g):
    """The twin 4.5-inch in its between-deck mounting, Mark II (the Illustrious, the Renown): a low round house whose roof falls away
    in facets to all sides, most of it below the deck beside it, two barrels well apart in slots that run up over the roof."""
    ty, tz, L = .56, .15, 5.06; R, R1, h0, h1 = 2.13, 1.62, .92, 1.5; q = [(.86, 1.98), (1.56, 1.47), (2.1, .56), (2.1, -.56), (1.5, -1.5), (.6, -2.05)]; o = q+[(-x, z) for x, z in q[::-1]]; n = len(o)
    rg = lambda r, y: [(x*r/R, y, z*r/R) for x, z in o]
    b.lathe([(0, -.5), (2.28, -.5), (2.28, .0), (2.2, .05), (0, .05)], ax='y', seg=56, mat='grey'); b.bolts(36, 2.24, 0, .02, 0, r=.02)
    V = rg(R, .04)+rg(R, h0)+rg(R1, h1); F = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in (0, 1) for i in range(n)]+[tuple(range(2*n, 3*n))]; b.add(V, F, 'grey')
    [b.tube([(x, y+.004, z) for x, y, z in r], .02, 5, 'grey', closed=True) for r in (rg(R, h0), rg(R1, h1), rg(R+.01, .1))]
    for i in range(n): p, q = V[i], V[n+i]; b.beam((p[0]*1.004, p[1], p[2]*1.004), (q[0]*1.004, q[1], q[2]*1.004), .05, .02, 'grey'); p, q = V[n+i], V[2*n+i]; b.beam((p[0]*1.004, p[1]+.01, p[2]*1.004), (q[0]*1.004, q[1]+.01, q[2]*1.004), .05, .02, 'grey')
    zf = 1.98; zr = zf*R1/R
    for x in (-.5, .5):
        w = .24; q = [(zf+.012, .34), (zf+.012, h0), (zr+.012, h1+.012), (.1, h1+.012)]
        for (za, ya), (zb, yb) in zip(q, q[1:]): b.add([(x-w, ya, za), (x+w, ya, za), (x+w, yb, zb), (x-w, yb, zb)], [(0, 1, 2, 3)], 'black')
        for s in (1, -1): b.tube([(x+s*(w+.02), y, z) for z, y in q], 1, mat='grey', sq=(.05, .1))
        b.beam((x-w, .33, zf+.03), (x+w, .33, zf+.03), .06, .08, 'grey'); b.beam((x-w, h1+.03, .08), (x+w, h1+.03, .08), .06, .06, 'grey')
        g.cyl(.3, .4, x, ty, 1.35, 'x', 28, .02, 'dark'); g.lathe([(0, 1.3), (.2, 1.3), (.2, 1.78), (.16, 1.9), (0, 1.9)], x, ty, tz, 'z', 22, 'dark')
        barrel(g, x, ty, tz, [(.165, 1.75), (.16, 2.3), (.135, 2.36), (.125, 3.1), (.098, 3.2), (.082, L-.12), (.09, L-.05)], .0565, L, 24)
    # sighting hoods in its shoulders, the hatches and the vents in its roof, the doors behind
    for s in (1, -1):
        with b.at(T(s*1.63, h0+.27, .9) @ RY(s*1.03) @ RX(-.62)): b.box(.52, .3, .3, 0, 0, 0, .04, 'grey'); b.cube(.38, .1, .03, 0, .02, .16, 'black')
        b.box(.55, .05, .6, s*.95, h1+.02, -.35, .02, 'grey'); [b.cyl(.03, .1, s*.95+e, h1+.05, -.62, 'x', 8, .005, 'dark') for e in (-.18, .18)]; b.lathe([(.14, 0), (.14, .1), (.24, .13), (.24, .2), (.18, .25), (0, .26)], s*.62, h1, -.98, 'y', 20, 'grey')
        with b.at(RY(pi-s*.546)): b.box(.6, .72, .05, 0, .5, 2.04, .03, 'grey'); [b.cyl(.025, .12, -.31, .5+e, 2.07, 'y', 8, .005, 'dark') for e in (-.2, .2)]; b.box(.12, .04, .05, .18, .5, 2.09, .01, 'dark')
        b.tube([(s*1.0, h1+.02, .5), (s*1.0, h1+.16, .5), (s*1.0, h1+.16, .1), (s*1.0, h1+.02, .1)], .02, 6, 'rail')
    b.box(.9, .04, .5, 0, h1+.018, -.1, .015, 'grey')
    slate(b, g); return ty, tz


# ---- the 15-inch twin, Mark I, as it was altered to elevate to thirty degrees --------------------------------------------
# The house of all her navy's 15-inch ships but the Hood. Its plan and the slope of its roof off the Office of Naval
# Intelligence's scaled sheet of the Renown and off photographs of her: round cheeks to its widest at the training centre,
# sides that draw in behind, a roof that climbs from its face to its rear, hooded gun ports let up into the roof.
B15M = [(1.95, 4.95), (2.75, 4.35), (3.5, 3.55), (4.15, 2.6), (4.62, 1.5), (4.86, .3), (4.86, -.7), (4.6, -2.0), (4.15, -3.4), (3.75, -5.0), (3.5, -6.3), (2.55, -7.15)]
R15M = [(1.8, 3.35), (2.5, 2.85), (3.1, 2.2), (3.66, 1.45), (4.08, .6), (4.3, -.25), (4.32, -1.0), (4.14, -2.1), (3.78, -3.4), (3.45, -4.95), (3.24, -6.1), (2.42, -6.85)]


def turret15m(b, g, wide=False, rafts=True, zc=-5.7):
    ty, tz, L = 1.28, 2.2, 12.3; n = len(B15M); m = 2*n; C_ = table([(-7, 3.02), (-5, 2.98), (-1, 2.78), (1.5, 2.55), (3.4, 2.3)]); E_ = [C_(z)-.05-.09*min(1, abs(x)/4) for x, z in R15M]
    V = shell_(b, B15M, R15M, .1, E_, bead=.028, bolts=.36); r = R15M; wr = table([(z_, x_) for x_, z_ in r[::-1]])
    b.lathe([(0, -.16), (4.75, -.16), (4.75, -.04), (4.6, .0), (4.6, .14), (0, .14)], ax='y', seg=72, mat='grey'); b.bolts(56, 4.68, 0, -.04, 0, r=.034)
    c = [(0, C_(z), z) for x, z in r]; U = [(x, h, z) for (x, z), h in zip(r, E_)]+[(-x, h, z) for (x, z), h in zip(r, E_)]+c
    b.add(U, [(k, k+1, 2*n+k+1, 2*n+k) for k in range(n-1)]+[(n+k, 2*n+k, 2*n+k+1, n+k+1) for k in range(n-1)]+[(0, 2*n, n)], 'grey')
    top = lambda x, z: C_(z)-(.05+.09*min(1, wr(z)/4))*min(1, abs(x)/max(wr(z), .1))
    # her roof's plates: straps across it and down its middle, bolts either side of them
    for z in (1.1, -1.4, -3.9):
        w = wr(z)-.12
        for q in (1, -1): b.beam((q*.03, top(.03, z)+.012, z), (q*w, top(w, z)+.012, z), .2, .03, 'grey'); [b.lathe([(.03, 0), (.027, .02), (0, .024)], q*lerp(.2, w-.1, i/12), top(lerp(.2, w-.1, i/12), z)+.026, z+e, 'y', 6, 'grey') for i in range(13) for e in (-.065, .065)]
    for z0, z1 in ((1.0, -1.3), (-1.5, -3.8)): b.beam((0, C_(z0)+.012, z0), (0, C_(z1)+.012, z1), .2, .03, 'grey')
    # the ports' hoods: a boss of plate raised over each gun, running back into the roof, so that it can elevate
    for x in (-1.143, 1.143):
        y0, y1 = 2.0, 2.72; S_ = [(3.75, y0, y1-.1, .72), (3.3, y0, y1+.04, .74), (1.9, y0, y1+.1, .74), (.9, y0, C_(.9)-.03, .72)]
        b.loft([[(x+u, v, z) for u, v in rrect(-w, a, w, h, min(.2, (h-a)*.4), 4)] for z, a, h, w in S_], 'grey'); [b.tube([(x+q*w*.98, h-.08, z) for z, a, h, w in S_[:3]], .02, 5, 'grey') for q in (1, -1)]; [b.bolt(x+u, y1+.06, z, .026, ax='y', mat='grey') for u in (-.5, 0, .5) for z in (2.2, 2.9)]
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        with b.at(at_(1, .5, .6)): b.box(.6, .34, .1, 0, 0, .03, .03, 'grey'); b.cube(.42, .16, .02, 0, 0, .085, 'black'); b.box(.7, .05, .22, 0, .2, .09, .015, 'grey')
        with b.at(at_(3, .5, .62)): b.box(.44, .3, .08, 0, 0, .03, .025, 'grey'); b.cube(.3, .13, .02, 0, 0, .075, 'black'); b.box(.52, .045, .18, 0, .18, .08, .012, 'grey')
        for v in range(8):
            with b.at(at_(8, .5, .08+.115*v)): b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail')
        for i in (6, 7, 8, 9):                                             # a grab rail along her side, its plates' straps
            with b.at(at_(i, .5, .72)): l = (Vector(V[(i if q > 0 else m-2-i)])-Vector(V[(i if q > 0 else m-2-i)+1])).length*.42; b.tube([(-l, 0, 0), (-l+.06, 0, .1), (l-.06, 0, .1), (l, 0, 0)], .018, 5, 'rail'); [b.rod((e, 0, 0), (e, 0, .1), .014, 4, 'rail') for e in (-l*.4, l*.4)]
        for i in (2, 4, 7, 9): a, c_ = [at_(i, .99, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c_+Vector((q*.012, 0, 0))), .03, .16, 'grey')
        with b.at(at_(9, .55, .06)): b.door(0, 0, .0, 'z+', .7, 1.35)
        with b.at(at_(10, .5, .55)): b.box(.6, .7, .08, 0, 0, .02, .04, 'grey'); [b.bolt(a, c_, .06, .024, ax='z', mat='grey') for a in (-.22, .22) for c_ in (-.26, .26)]
        for i in (6, 8) if rafts else ():                                  # carley floats lashed to its side
            with b.at(at_(7, .5, .42) @ T(0, 0, .2)) if i == 6 else b.at(at_(5, .5, .42) @ T(0, 0, .0)): (b.tube([(x, y, 0) for x, y in rrect(-.62, -.5, .62, .5, .4, 5)], .13, 9, 'canvas', closed=True), [b.beam((e, -.46, .0), (e, .46, .0), .08, .04, 'wood') for e in (-.4, -.13, .13, .4)]) if i == 6 else b.box(.5, .4, .06, 0, 0, .02, .03, 'grey')
        for z in (.6, -4.4): b.ring(.08, .024, q*(wr(z)-.35), top(wr(z)-.35, z)+.07, z, 'x', 12, 5, 'dark')
        x, z = q*1.9, -2.6; b.push(T(x, top(x, z), z)); b.box(.86, .09, .86, 0, .04, 0, .03, 'grey'); b.box(.7, .06, .7, 0, .1, 0, .02, 'grey'); [b.cyl(.03, .18, .38, .11, e, 'z', 8, .005, 'dark') for e in (-.2, .2)]; b.tube([(-.16, .12, .2), (-.16, .18, .2), (.16, .18, .2), (.16, .12, .2)], .013, 4, 'dark'); b.pop()
        b.lathe([(.15, -.05), (.15, .2), (.27, .24), (.27, .36), (.17, .43), (0, .45)], q*3.0, top(3.0, -2.6), -2.6, 'y', 16, 'grey')
        b.rail([(q*3.0, top(3.0, -5.6)-.02, -5.6), (q*4.1, top(4.1, -1.1)-.02, -1.1), (q*3.85, top(3.85, .6)-.02, .6), (q*2.7, top(2.7, 2.2)-.02, 2.2)], .62, 2, 1.25)
    # the rangefinder across her rear: fifteen feet under a low hood, or on B thirty feet in an armoured box with its arms out over her sides
    oa = 4.9 if wide is True else wide; y0 = C_(zc)-.12; hw, hh = (3.0, .95) if wide else (1.75, .72)
    b.loft([[(x, y, zc+z) for z, y in rrect(-.72, y0, .72, y0+hh, .22, 5)] for x in (-hw, hw)], 'grey'); [b.tube([(x, y, zc+z) for z, y in rrect(-.74, y0, .74, y0+hh+.02, .22, 5)], .024, 5, 'grey', closed=True) for x in (-hw, hw)]
    for x in ((-1.9, -.6, .6, 1.9) if wide else (-1.0, 0, 1.0)): b.push(T(x, y0+hh*.62, zc+.72)); b.box(.52, .24, .06, 0, 0, 0, .03, 'grey'); b.cube(.36, .1, .02, 0, 0, .035, 'black'); b.box(.56, .04, .14, 0, .15, .04, .01, 'grey'); b.pop()
    for q in (1, -1):
        if wide:
            R = [[(q*x, y, zc+z) for z, y in rrect(-e, y0+h0, e, y0+h1, min(.2, e*.5), 5)] for x, e, h0, h1 in ((2.98, .5, .08, .84), (oa, .5, .08, .84), (oa+.1, .42, .14, .78), (oa+.14, .3, .24, .68))]; b.loft(R if q > 0 else [k[::-1] for k in R], 'grey'); [b.tube([(q*x, y, zc+z) for z, y in rrect(-.52, y0+.06, .52, y0+.86, .2, 5)], .022, 5, 'grey', closed=True) for x in (3.5, 4.2)]
            b.push(T(q*(oa-.3), y0+.46, zc+.5)); b.box(.46, .4, .07, 0, 0, .0, .03, 'grey'); b.box(.3, .26, .05, 0, 0, .035, .02, 'glass'); b.box(.5, .05, .14, 0, .23, .05, .012, 'grey'); b.pop(); b.beam((q*min(3.5, oa-.5), 2.3, zc), (q*(oa-.5), y0+.08, zc), .1, .14, 'grey')
        else: b.push(T(q*1.42, y0+.4, zc+.73)); b.box(.36, .32, .05, 0, 0, .0, .03, 'grey'); b.box(.22, .2, .04, 0, 0, .03, .02, 'glass'); b.pop()
        b.box(.6, .06, .6, q*.8, y0+hh+.02, zc, .02, 'grey'); [b.cyl(.03, .14, q*.8+e, y0+hh+.05, zc-.3, 'x', 8, .005, 'dark') for e in (-.16, .16)]
    # her guns: each in its tall port, a canvas bag gathered from the port's edge on to the chase
    fz = lambda y: lerp(4.95, 3.35, (y-.1)/(E_[0]-.1)); k_ = .8
    for x in (-1.143, 1.143):
        o = rrect(x-.7, .34, x+.7, 2.3, .4, 6); b.add([(u, v, fz(v)+.03) for u, v in o], [tuple(range(len(o)))], 'dark'); b.tube([(u, v, fz(v)+.04) for u, v in o], .045, 6, 'grey', closed=True)
        [b.cube(.05, .05, .05, u, v, fz(v)+.07, 'grey') for u, v in rrect(x-.76, .28, x+.76, 2.36, .44, 4)]
        boot(g, x, ty, fz(ty)+.06, 6.7, .5, [(0, .66, .98, .7), (.16, .69, 1.0, .74), (.36, .65, .86, .71), (.56, .6, .7, .64), (.74, .55, .58, .57), (.88, .525, .53, .53), (1, .515, .515, .515)], beads=(.14, .32, .5, .68, .84))
        barrel(g, x, ty, tz, [(.52, .6), (.52, 4.5), (.5, 4.95), (.47, 5.05), (.455, 7.0), (.435, 7.08), (.4, 9.2), (.385, 9.26), (.335, 11.9)], .19, L, 36)
        for v, r_ in ((5.0, .505), (7.04, .462), (9.23, .408)): g.ring(r_, .014, x, ty, tz+v, 'z', 28, 4, 'grey')
    slate(b, g); return ty, tz


def turret15mu(b, g): return turret15m(b, g, True)


# ---- the 13.5-inch twin, Mark II, of the Iron Duke -----------------------------------------------------------------------
# Off her own yard's profile, decks and sections of her as fitted: a face that leans well back between round cheeks, sides
# drawing in to a blunt point behind, a roof pitched like a shed's, three sighting hoods at its fore end and the
# rangefinder's low hood at its after end.
B135 = [(1.75, 4.28), (2.72, 3.3), (3.4, 2.35), (3.9, 1.25), (4.13, -.05), (3.53, -3.25), (3.05, -5.8), (.03, -6.6)]
R135 = [(1.6, 3.3), (2.4, 2.45), (2.92, 1.68), (3.3, .8), (3.48, -.1), (3.07, -3.2), (2.75, -5.62), (.03, -6.4)]


S135 = dict(B=B135, R=R135, E=[1.72, 1.72, 1.72, 1.72, 1.74, 1.98, 2.02, 2.14], C=[(-6.4, 2.62), (-3.2, 2.62), (-.1, 2.3), (3.3, 1.8)], gun=(.82, 1.3, 12.35), ring=4.2, xs=1.15, port=(.6, .16, 1.62),
            seams=(-.1, -3.2), hoods=[(0, 2.55), (2.0, 1.95), (-2.0, 1.95)], rf=([(1.62, -4.4), (1.62, -6.05), (.9, -6.25)], 2.2, 2.98, 1.1), hatch=(1.7, -1.6), vent=(1.9, -3.6), rail=[(2.7, -5.4), (3.3, -.2), (2.75, 1.6)],
            prof=[(.47, .5), (.47, 3.6), (.455, 3.7), (.43, 5.9), (.375, 5.98), (.35, 8.6), (.28, 12.0)], rings=((3.64, .474), (5.94, .436)), bore=.172, bag=1.0)


def turret135(b, g, S=S135):
    ty, tz, L = S['gun']; m = 16; E_ = S['E']; C_ = table(S['C']); R135 = S['R']; hf = E_[0]; zb, zt = S['B'][0][1], R135[0][1]
    V = shell_(b, S['B'], R135, .04, E_, bead=.032, bolts=.34)
    b.lathe([(0, -.1), (S['ring'], -.1), (S['ring'], 0), (S['ring']-.1, .05), (0, .05)], ax='y', seg=72, mat='grey')
    # the roof: a ridge from end to end, its plates butted and strapped
    n = 8; r = [(x, z) for x, z in R135]; c = [(0, C_(z)-.0, z) for x, z in r]; U = [(x, h, z) for (x, z), h in zip(r, E_)]+[(-x, h, z) for (x, z), h in zip(r, E_)]+c
    b.add(U, [(k, k+1, 2*n+k+1, 2*n+k) for k in range(n-1)]+[(n+k, 2*n+k, 2*n+k+1, n+k+1) for k in range(n-1)]+[(0, 2*n, n)], 'grey')
    def top(x, z):
        q = table([(z_, abs(x_)) for x_, z_ in r[::-1]])(z); e = table([(z_, h) for (x_, z_), h in list(zip(r, E_))[::-1]])(z); t = min(1, abs(x)/max(q, .1)); return lerp(C_(z), e, t)
    pitch = lambda x, z: math.atan2(top(abs(x)-.2, z)-top(abs(x)+.2, z), .4)*(1 if x > 0 else -1)
    b.tube([(0, C_(z)+.01, z) for z in (R135[-1][1]+.1, *S['seams'][::-1], zt-.1)], .05, 6, 'grey')
    for z in S['seams']:
        w = table([(z_, x_) for x_, z_ in r[::-1]])(z)-.12
        for q in (1, -1): b.beam((q*.06, top(.06, z)+.012, z), (q*w, top(w, z)+.012, z), .2, .03, 'grey'); [b.lathe([(.03, 0), (.026, .02), (0, .024)], q*lerp(.2, w-.1, i/11), top(lerp(.2, w-.1, i/11), z)+.026, z+e, 'y', 6, 'grey') for i in range(12) for e in (-.065, .065)]
    # three sighting hoods along her roof's fore end, a slit ahead in each
    for x, z in S['hoods']:
        y = top(x, z)-.06
        with b.at(T(x, y, z) @ RZ(-pitch(x, z) if x else 0)): b.loft([[(x_, y_, z_) for x_, y_ in rrect(-w, -.1, w, h, min(.16, w*.6), 4)] for z_, w, h in ((-.72, .24, .12), (-.5, .33, .34), (.3, .36, .42), (.5, .34, .36), (.56, .3, .28))], 'grey'); b.cube(.4, .07, .02, 0, .26, .555, 'black'); b.box(.5, .035, .12, 0, .36, .56, .01, 'grey')
    # the rangefinder's hood over the back of her, a window in each cheek of it
    o, y0, y1, wx = S['rf']; zf, zm = o[0][1], sum(q[1] for q in o[:2])/2; O = o+[(-x, z) for x, z in o[::-1]]; b.prism(O[::-1], y0, y1-.1, 'grey', bottom=False); b.prism([(x*.94, zm+(z-zm)*.92) for x, z in O][::-1], y1-.1, y1, 'grey', bottom=False); b.tube([(x, y1-.1, z) for x, z in O], .03, 5, 'grey', closed=True)
    for q in (1, -1): b.box(.5, .24, .05, q*wx, y1-.22, zf+.02, .02, 'grey'); b.cube(.36, .13, .02, q*wx, y1-.22, zf+.05, 'black'); b.box(.6, .04, .16, q*wx, y1-.08, zf+.06, .01, 'grey')
    b.box(.7, .06, .7, 0, y1+.02, zm, .02, 'grey'); [b.cyl(.03, .16, e, y1+.05, zm-.36, 'x', 8, .005, 'dark') for e in (-.2, .2)]
    for q in (1, -1):
        at_ = lambda i, u, v: onface(V, i if q > 0 else m-2-i, m, u if q > 0 else 1-u, v)
        for v in range(6):                                          # rungs, a rail, the seams down her long side, the low doors at her back
            with b.at(at_(5, .5, .1+.15*v)): b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail')
        with b.at(at_(4, .55, .74)): b.tube([(-1.2, 0, 0), (-1.12, 0, .1), (1.12, 0, .1), (1.2, 0, 0)], .018, 5, 'rail'); [b.rod((e, 0, 0), (e, 0, .1), .014, 4, 'rail') for e in (-.7, 0, .7)]
        for u in (.5, .99):
            a, c_ = [at_(4, u, v).to_translation() for v in (.02, .98)]; b.beam(tuple(a+Vector((q*.012, 0, 0))), tuple(c_+Vector((q*.012, 0, 0))), .03, .18, 'grey')
        with b.at(at_(6, .45, .04)): b.door(0, 0, 0, 'z+', .7, 1.3)
        with b.at(at_(6, .16, .55)): b.box(.44, .5, .06, 0, 0, .02, .03, 'grey')
        for z in (1.0, -4.0): b.ring(.08, .024, q*(top_x(r, z)-.35), top(top_x(r, z)-.35, z)+.07, z, 'x', 12, 5, 'dark')
        x, z = q*S['hatch'][0], S['hatch'][1]; b.push(T(x, top(x, z), z) @ RZ(-pitch(x, z))); b.box(.86, .09, .86, 0, .04, 0, .03, 'grey'); b.box(.7, .06, .7, 0, .1, 0, .02, 'grey'); [b.cyl(.03, .18, .38, .11, e, 'z', 8, .005, 'dark') for e in (-.2, .2)]; b.pop()
        b.lathe([(.14, -.05), (.14, .2), (.26, .24), (.26, .36), (.16, .43), (0, .45)], q*S['vent'][0], top(*S['vent']), S['vent'][1], 'y', 16, 'grey')
        b.rail([(q*u, top(u, v)-.02, v) for u, v in S['rail']], .6, 2, 1.3)
    # her guns, each in its tall port, a short bag gathered on to the chase
    fz = lambda y: lerp(zb, zt, (y-.04)/(hf-.04)); w_, p0, p1 = S['port']; k_ = S['bag']
    for x in (-S['xs'], S['xs']):
        o = rrect(x-w_, p0, x+w_, p1, .34, 6); b.add([(u, v, fz(v)+.02) for u, v in o], [tuple(range(len(o)))], 'dark'); b.tube([(u, v, fz(v)+.03) for u, v in o], .04, 6, 'grey', closed=True)
        boot(g, x, ty, fz(ty)-.12, fz(ty)+1.25*(1+1.2*(k_-1)), .46, [(0, .56*k_, .72*k_, .6*k_), (.2, .58*k_, .74*k_, .6*k_), (.45, .54*k_, .62*k_, .56*k_), (.7, .5, .53, .51), (1, S['prof'][0][0]+.005,)*1+(S['prof'][0][0]+.005,)*2], beads=(.2, .45, .7))
        barrel(g, x, ty, tz, S['prof'], S['bore'], L, 34); [g.ring(r_, .014, x, ty, tz+v, 'z', 28, 4, 'grey') for v, r_ in S['rings']]
    slate(b, g); return ty, tz


# ---- the 12-inch twin of the Agincourt, her makers' own mounting -------------------------------------------------------------
# From photographs of her roofs and quarterdeck: a long house of flat plates whose roof climbs from her gun ports to an upright
# back, round cheeks before, three hooded sights along its fore edge, the rangefinder's hood right across its after end.
_h = lambda z: 1.9+.117*(3.3-z)
S12E = dict(B=[(1.7, 3.75), (2.65, 3.2), (3.45, 2.2), (3.95, .9), (4.06, -.3), (3.62, -3.0), (3.2, -5.6), (.03, -6.0)], R=[(1.6, 3.3), (2.45, 2.8), (3.2, 1.9), (3.62, .75), (3.72, -.35), (3.35, -3.0), (2.98, -5.45), (.03, -5.85)],
            E=[_h(z) for z in (3.3, 2.8, 1.9, .75, -.35, -3.0, -5.45, -5.85)], C=[(z, _h(z)+.02) for z in (-5.85, 3.3)], gun=(1.08, 1.0, 10.3), ring=4.15, xs=1.06, port=(.62, .2, 1.76), seams=(-.35, -3.0),
            hoods=[(0, 1.85), (2.25, 1.35), (-2.25, 1.35)], rf=([(2.3, -4.3), (2.3, -5.15), (1.75, -5.4)], 2.7, 3.5, 1.55), hatch=(1.9, -1.4), vent=(1.2, -3.5), rail=[(2.9, -4.0), (3.3, -.6), (3.0, .9)],
            prof=[(.43, .5), (.43, 3.9), (.41, 4.0), (.385, 6.1), (.335, 6.18), (.31, 7.8), (.25, 9.95)], rings=((3.95, .434), (6.14, .39)), bore=.1525, bag=1.18)


def turret12e(b, g): return turret135(b, g, S12E)


def top_x(r, z): return table([(z_, x_) for x_, z_ in r[::-1]])(z)


# ---- the 6-inch, Mark VII, on its pedestal in the Iron Duke's battery ----------------------------------------------------
# Off the same plans: a round shield that turns with the gun and fills the port, the pedestal and the breech behind it.
def bl6c(b, g):
    ty, tz, L = 1.3, .1, 4.85
    b.lathe([(0, 0), (.62, 0), (.62, .06), (.5, .1), (.4, .55), (.44, .72), (.5, .8), (0, .8)], ax='y', seg=32, mat='grey'); b.bolts(16, .56, 0, .06, 0, r=.022)
    R, a0 = 1.24, 1.12; A = [lerp(-a0, a0, i/20) for i in range(21)]; ring = lambda rr, y: [(rr*math.sin(a), y, rr*math.cos(a)) for a in A]
    b.loft([ring(R, .72)+ring(R-.07, .72)[::-1], ring(R, 1.7)+ring(R-.07, 1.7)[::-1], ring(R-.3, 2.02)+ring(R-.37, 2.02)[::-1], ring(.35, 2.05)+ring(.3, 2.0)[::-1]], 'grey')
    for y, rr in ((.72, R), (1.7, R)): b.tube(ring(rr+.01, y), .022, 5, 'grey')
    for i in (0, -1): a = A[i]; b.beam((R*math.sin(a), .72, R*math.cos(a)), (R*math.sin(a), 1.7, R*math.cos(a)), .06, .06, 'grey')
    for q in (1, -1):
        a = q*.62; b.push(T(R*math.sin(a), 1.42, R*math.cos(a)) @ RY(a)); b.box(.34, .22, .05, 0, 0, .0, .02, 'grey'); b.cube(.24, .11, .02, 0, 0, .03, 'black'); b.box(.4, .035, .12, 0, .13, .04, .01, 'grey'); b.pop()
        for k in range(5): a = q*(.32+.18*k); b.bolt(R*math.sin(a)+q*.0, .84, R*math.cos(a)+.02, .024, ax='z', mat='grey')
        b.beam((q*.3, .7, 0), (q*.3, ty+.1, 0), .1, .34, 'grey'); b.box(.16, .4, .4, q*.52, 1.1, -.1, .03, 'grey'); b.handwheel(.15, q*.68, 1.1, -.1, ax='x', mat='dark', knob=False)
    b.tube([(x, y, z) for x, y, z in [( .3*math.cos(t), ty+.36*math.sin(t), math.sqrt(R*R-.09*math.cos(t)**2)+.02) for t in [2*pi*i/24 for i in range(24)]]], .03, 5, 'grey', closed=True)
    o = [(.28*math.cos(t), ty+.34*math.sin(t), math.sqrt(R*R-.078*math.cos(t)**2)+.012) for t in [2*pi*i/24 for i in range(24)]]; b.add(o, [tuple(range(24))], 'dark')
    g.cyl(.3, .9, 0, ty, tz-.05, 'z', 26, .03, 'grey'); g.box(.44, .46, .42, 0, ty, -.72, .05, 'grey'); g.box(.32, .32, .12, 0, ty, -.98, .03, 'dark')
    g.cyl(.07, 1.1, 0, ty+.26, .1, 'z', 14, .012, 'grey'); boot(g, 0, ty, 1.12, 1.62, .2, [(0, .25, .3, .3), (.4, .24, .27, .27), (1, .205, .205, .205)], beads=(.35, .7))
    barrel(g, 0, ty, tz, [(.2, .3), (.2, 1.7), (.18, 1.76), (.165, 2.7), (.14, 2.76), (.105, L-.35)], .076, L, 26); [g.ring(r_, .01, 0, ty, tz+v, 'z', 22, 4, 'grey') for v, r_ in ((1.73, .2), (2.73, .166))]
    slate(b, g); return ty, tz


# ---- the 3-inch 20-hundredweight high-angle gun, Mark I, on its Mark II mounting -------------------------------------------
def ha3(b, g):
    ty, tz, L = 1.48, .0, 3.3
    b.lathe([(0, 0), (.72, 0), (.72, .05), (.62, .08), (.4, .3), (.3, .78), (.34, .9), (.4, .94), (0, .94)], ax='y', seg=32, mat='grey'); b.bolts(14, .66, 0, .05, 0, r=.02)
    for q in (1, -1):
        c = [(-.36, .9), (.3, .9), (.2, ty+.14), (-.18, ty+.14)]; b.side(c, .06, q*.24, mat='grey'); b.tube([(q*.24, y, z) for z, y in c], .018, 5, 'grey', closed=True); b.cyl(.13, .1, q*.3, ty, tz, 'x', 18, .012, 'grey')
        b.box(.2, .3, .34, q*.44, 1.12, .12, .025, 'grey'); b.handwheel(.17, q*.6, 1.14, .1, ax='x', mat='dark', knob=False); b.cyl(.035, .5, q*.46, ty+.22, .14, 'z', 10, .006, 'dark'); b.beam((q*.3, ty, .05), (q*.46, ty+.2, .1), .04, .04, 'grey')
        b.rod((q*.28, .6, -.12), (q*.78, .76, -.3), .03, 6, 'grey'); b.box(.3, .05, .3, q*.8, .78, -.3, .02, 'canvas')
    g.lathe([(0, -.55), (.17, -.55), (.18, -.5), (.18, .62), (.16, .68), (0, .68)], 0, ty, tz, 'z', 22, 'grey'); g.cyl(.09, 1.25, 0, ty+.25, .1, 'z', 16, .02, 'grey'); [g.box(.2, .3, .06, 0, ty+.15, z, .015, 'grey') for z in (-.3, .5)]; g.box(.28, .3, .26, 0, ty, -.68, .035, 'grey'); g.box(.2, .2, .08, 0, ty, -.84, .02, 'dark')
    barrel(g, 0, ty, tz, [(.12, .5), (.115, 1.3), (.095, 1.36), (.066, L-.35)], .038, L, 22)
    slate(b, g); return ty, tz


# ---- the 4-inch triple, Mark IX guns on Mark I mountings --------------------------------------------------------------------
# From the Repulse's own profile as fitted (1936), a plan of her in 1941 and photographs of her port triple at drill: a wide
# flat shield open behind, three guns side by side through ports in it, the crew on a round platform that trains with them.
def tri4(b, g):
    ty, tz, L = 1.62, -.2, 3.2; W = 1.98; xs = (-1.12, 0, 1.12)
    b.lathe([(0, 0), (1.55, 0), (1.55, .08), (1.42, .12), (1.3, .34), (1.3, .44), (0, .44)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.48, 0, .08, 0, r=.024)
    o = [(2.0*math.cos(a), -.5+2.0*math.sin(a)) for a in [pi+pi*i/20 for i in range(21)]]; o = [(W, .55), (-W, .55)]+o; b.prism(o, .44, .5, 'dark'); b.tube([(x, .47, z) for x, z in o], .03, 5, 'grey', closed=True)
    for i in range(10): a = 2*pi*(i+.5)/10; b.beam((1.28*math.cos(a), .2, 1.28*math.sin(a)), (1.8*math.cos(a), .46, -.4+1.6*math.sin(a)*.9), .05, .12, 'grey')
    # the shield: its face in one plate leaning back a little, a roof sloped up behind it, cheeks cut away aft
    F_ = [(.68, .46), (.7, .52), (.42, 2.18), (-.78, 2.52)]                                             # (z, y) of its skin from its foot over its roof
    th = .05
    b.loft([[(x, y, z) for z, y in F_]+[(x, y-th*1.4, z-th) for z, y in F_[::-1]] for x in (-W, W)], 'grey'); [b.tube([(x, y, z) for z, y in F_], .028, 5, 'grey') for x in (-W, W)]
    for z, y in (F_[0], F_[2], F_[3]): b.tube([(-W, y+.01, z), (W, y+.01, z)], .026, 5, 'grey')
    for q in (1, -1):
        c = [(.68, .46), (.7, .52), (.42, 2.18), (-.78, 2.52), (-.84, 2.2), (-.5, 1.1), (-.42, .46)]; b.side(c, .05, q*(W-.02), mat='grey'); b.tube([(q*W, y, z) for z, y in c], .024, 5, 'grey', closed=True)
        [b.bolt(q*(W+.01), lerp(.62, 2.1, k/6), lerp(.6, .36, k/6), .02, ax='x' if q > 0 else '-x', mat='grey') for k in range(7)]
        b.beam((q*(W-.08), 2.35, -.62), (q*(W-.08), .5, -1.1), .06, .06, 'grey')
    for i in range(12): b.bolt(lerp(-1.85, 1.85, i/11), 2.22, .32, .02, mat='grey')
    fy = lambda y: lerp(.7, .42, (y-.52)/(2.18-.52))                                                   # her face at that height
    for x in xs:                                                                                     # a tall port to each gun, a frame round it, black behind
        for y0, y1, w in ((1.05, 2.08, .5),):
            b.add([(x-w/2, y0, fy(y0)+.012), (x+w/2, y0, fy(y0)+.012), (x+w/2, y1, fy(y1)+.012), (x-w/2, y1, fy(y1)+.012)], [(0, 1, 2, 3)], 'black'); b.tube([(x-w/2, y0, fy(y0)+.02), (x+w/2, y0, fy(y0)+.02), (x+w/2, y1, fy(y1)+.02), (x-w/2, y1, fy(y1)+.02)], .026, 5, 'grey', closed=True)
        b.add([(x-.25, 2.2, .37), (x+.25, 2.2, .37), (x+.25, 2.32, -.05), (x-.25, 2.32, -.05)], [(0, 1, 2, 3)], 'dark') if False else None
    for x in (-.56, .56):                                                                            # sighting ports between them under their hoods
        y = 1.72; b.push(T(x, y, fy(y)+.02) @ RX(-.17)); b.box(.34, .3, .05, 0, 0, 0, .02, 'grey'); b.cube(.22, .17, .02, 0, 0, .035, 'black'); b.box(.4, .035, .14, 0, .19, .06, .01, 'grey'); b.pop()
        b.box(.3, .22, .1, x, .85, fy(.85)+.03, .02, 'grey'); [b.rod((x+e, .6, fy(.6)+.03), (x+e, 1.45, fy(1.45)+.03), .015, 5, 'rail') for e in (-.2, .2)]
    b.lathe([(.14, 0), (.14, .06), (.06, .12), (0, .12)], -1.5, 2.36, -.2, 'y', 14, 'grey'); b.lathe([(.14, 0), (.14, .06), (.06, .12), (0, .12)], 1.5, 2.36, -.2, 'y', 14, 'grey')
    # brackets of each gun's cradle, the layers' wheels and seats, the trainer's box, shells ready in their rack across the back
    for x in xs:
        for q in (1, -1): b.side([(-.5, .5), (.34, .5), (.18, ty+.12), (-.34, ty+.12)], .06, x+q*.27, mat='grey', off=tz*.4) if False else b.side([(-.62, .5), (.2, .5), (.0, ty+.14), (-.4, ty+.14)], .06, x+q*.27, mat='grey')
        b.handwheel(.15, x+.42, 1.2, -.36, ax='x', mat='dark', knob=False); b.box(.12, .24, .24, x+.35, 1.2, -.36, .02, 'grey'); b.rod((x+.44, .5, -.95), (x+.44, .86, -.95), .035, 7, 'grey'); b.box(.28, .06, .28, x+.44, .9, -.95, .02, 'canvas')
        b.cyl(.04, .5, x+.4, ty+.24, -.1, 'z', 10, .006, 'dark')
    b.box(2.2, .5, .34, 0, .76, -2.12, .03, 'grey'); [b.lathe([(0, 0), (.055, 0), (.055, .3), (.03, .44), (0, .5)], lerp(-.95, .95, i/8), 1.0, -2.12, 'y', 9, 'brass') for i in range(9)]
    b.tube([(1.86, .5, -1.4), (1.86, 1.4, -1.4), (1.45, 1.4, -1.85), (1.45, .5, -1.85)], .02, 5, 'rail'); b.tube([(-1.86, .5, -1.4), (-1.86, 1.4, -1.4), (-1.45, 1.4, -1.85), (-1.45, .5, -1.85)], .02, 5, 'rail')
    for x in xs:
        g.lathe([(0, -.55), (.18, -.55), (.19, -.5), (.19, .52), (.17, .58), (0, .58)], x, ty, tz, 'z', 22, 'grey'); g.cyl(.085, 1.05, x, ty-.25, tz+.05, 'z', 14, .02, 'grey'); [g.box(.2, .3, .06, x, ty-.13, tz+z, .015, 'grey') for z in (-.36, .44)]
        g.cyl(.08, .54, x, ty, tz, 'x', 14, .01, 'grey'); g.box(.28, .3, .24, x, ty, tz-.66, .03, 'grey'); g.box(.2, .2, .08, x, ty, tz-.82, .02, 'dark'); g.tube([(x+.14, ty+.05, tz-.7), (x+.26, ty+.08, tz-.72), (x+.28, ty+.24, tz-.76)], .02, 5, 'dark')
        g.box(.42, .86, .05, x, ty, tz+.7, .03, 'grey') if False else None
        barrel(g, x, ty, tz, [(.13, .5), (.128, 1.15), (.11, 1.2), (.085, 2.0), (.072, L-.35)], .05, L, 22); g.ring(.132, .01, x, ty, tz+1.13, 'z', 20, 4, 'grey')
    slate(b, g); return ty, tz


# ---- the 4-inch high-angle gun, Mark V, on its Mark III mounting --------------------------------------------------------------
# From photographs of hers and the Hood's: a cone of a pedestal, two tall flat cheeks, the long cradle with its recoil cylinder
# under the barrel and two run-out cylinders over it, layer and trainer either side behind their wheels.
def ha4(b, g):
    ty, tz, L = 1.66, .0, 3.55
    b.lathe([(0, 0), (1.0, 0), (1.0, .07), (.9, .11), (.78, .16), (.52, .62), (.5, .74), (.64, .8), (.64, .88), (0, .88)], ax='y', seg=40, mat='grey'); b.bolts(20, .94, 0, .07, 0, r=.024)
    for i in range(8): b.push(RY(2*pi*(i+.5)/8)); b.side([(.5, .62), (.92, .1), (.7, .1)], .04, 0, mat='grey'); b.pop()
    for q in (1, -1):
        c = [(-.52, .86), (.48, .86), (.3, 1.3), (.24, ty+.2), (-.24, ty+.2), (-.36, 1.3)]; b.side(c, .08, q*.34, mat='grey'); b.tube([(q*.34, y, z) for z, y in c], .022, 5, 'grey', closed=True)
        b.cyl(.18, .12, q*.42, ty, tz, 'x', 20, .014, 'grey'); [b.bolt(q*.48, ty+.12*math.sin(a), tz+.12*math.cos(a), .016, ax='x' if q > 0 else '-x', mat='dark') for a in [2*pi*k/6 for k in range(6)]]
        b.box(.26, .46, .42, q*.56, 1.16, .16, .03, 'grey'); b.handwheel(.19, q*.76, 1.2, .16, ax='x', mat='dark', knob=False); b.handwheel(.14, q*.6, 1.42, .46, ax='z', mat='dark', knob=False)
        b.beam((q*.42, ty+.05, .05), (q*.72, ty+.12, .12), .05, .05, 'grey'); b.cyl(.048, .56, q*.74, ty+.13, .24, 'z', 12, .008, 'dark'); b.cyl(.06, .08, q*.74, ty+.13, -.08, 'z', 12, .008, 'dark')
        b.rod((q*.4, .84, -.1), (q*.98, .56, -.5), .045, 7, 'grey'); b.box(.34, .05, .3, q*1.0, .42, .0, .015, 'dark'); b.rod((q*.98, .44, -.5), (q*.98, .94, -.5), .035, 7, 'grey'); b.box(.32, .06, .32, q*.98, .97, -.5, .02, 'canvas'); b.beam((q*.98, .5, -.5), (q*1.0, .42, 0), .05, .05, 'grey')
    b.beam((-.32, 1.0, .38), (.32, 1.0, .38), .1, .12, 'grey'); b.beam((-.32, 1.0, -.44), (.32, 1.0, -.44), .1, .12, 'grey'); b.box(.3, .4, .3, -.62, 1.04, -.5, .025, 'grey')
    g.cyl(.12, .66, 0, ty, tz, 'x', 18, .012, 'grey'); g.lathe([(0, -.62), (.21, -.62), (.22, -.56), (.22, .8), (.2, .86), (0, .86)], 0, ty, tz, 'z', 26, 'grey'); [g.ring(.224, .012, 0, ty, tz+v, 'z', 22, 4, 'grey') for v in (-.3, .25, .78)]
    g.cyl(.1, 1.4, 0, ty-.29, tz+.12, 'z', 16, .02, 'grey'); [g.cyl(.075, 1.25, q*.13, ty+.29, tz+.1, 'z', 14, .02, 'grey') for q in (1, -1)]; [g.box(.4, .7, .07, 0, ty, tz+z, .03, 'grey') for z in (-.42, .66)]
    g.box(.36, .4, .38, 0, ty, tz-.82, .045, 'grey'); g.box(.26, .27, .12, 0, ty, tz-1.05, .025, 'dark'); g.tube([(.18, ty+.06, -.85), (.31, ty+.1, -.9), (.33, ty+.3, -.96)], .022, 6, 'dark')
    A = [(.13*math.cos(t), .13*math.sin(t)) for t in [lerp(-pi, 0, i/8) for i in range(9)]]; g.loft([[(-.3+x, ty+y, z) for x, y in A]+[(-.3+x*.85, ty+y*.85, z) for x, y in A[::-1]] for z in (-1.55, -.7)], 'dark')
    barrel(g, 0, ty, tz, [(.155, .8), (.15, 1.5), (.128, 1.56), (.095, L-.35)], .05, L, 24); g.ring(.154, .011, 0, ty, tz+1.47, 'z', 22, 4, 'grey')
    slate(b, g); return ty, tz


def vick05(b, g):
    """The four-barrelled half-inch machine gun, Mark III, that trains and lays: barrels one over another, drums beside them."""
    ty, tz = 1.52, 0
    b.lathe([(0, 0), (.62, 0), (.62, .06), (.5, .1), (.4, .16), (.32, .9), (.4, .96), (0, .96)], ax='y', seg=26, mat='grey'); b.bolts(12, .56, 0, .06, 0, r=.016)
    for q in (-1, 1): c = [(-.2, .94), (.24, .94), (.12, 1.66), (-.08, 1.66)]; b.side(c, .05, q*.4, mat='grey'); b.tube([(q*.4, y, z) for z, y in c], .014, 4, 'grey', closed=True); b.cyl(.1, .08, q*.43, ty, 0, 'x', 14, .008, 'grey')
    b.box(.36, .3, .3, .7, 1.12, -.1, .03, 'grey'); b.handwheel(.13, .7, 1.12, -.3, ax='z', mat='dark', knob=False); b.rod((.7, .5, -.6), (.3, .5, -.2), .03, 6, 'grey'); b.box(.32, .05, .3, .7, .8, -.6, .02, 'canvas'); b.rod((.7, .5, -.6), (.7, .78, -.6), .03, 6, 'grey'); b.box(.3, .22, .3, .6, .42, -.1, .02, 'grey')
    g.cyl(.06, .8, 0, ty, 0, 'x', 12, .006, 'dark'); g.side([(-.42, ty-.36), (.3, ty-.36), (.3, ty+.36), (-.42, ty+.36)], .09, -.06, mat='grey')
    for i in range(4):
        v = ty-.27+.18*i; g.box(.13, .13, .72, .06, v, -.2, .015, 'gun'); g.cyl(.036, .82, .06, v, .52, 'z', 10, .005, 'gun'); g.cyl(.022, .3, .06, v, 1.02, 'z', 8, .003, 'gun'); g.lathe([(.03, 0), (.055, .16), (.05, .16), (.02, .04)], .06, v, 1.16, 'z', 12, 'gun'); g.cyl(.15, .12, .2+.02*(i % 2), v, -.12-.12*(i % 2), 'x', 16, .01, 'dark')
    [g.ring(r, .006, .3, ty+.52, .42, 'z', 14, 4, 'dark') for r in (.06, .13)]; g.rod((.06, ty+.3, .3), (.3, ty+.52, .42), .012, 5, 'dark'); g.rod((.12, ty+.2, -.56), (.42, ty+.2, -.62), .02, 5, 'dark'); g.rod((.12, ty-.2, -.56), (.42, ty-.2, -.62), .02, 5, 'dark')
    slate(b, g); return ty, tz


KINDS = {'tri4': (tri4, 3), 'ha4': (ha4, 1), 'vick05': (vick05, 4), 'bl15m': (turret15m, 2), 'bl15mu': (turret15mu, 2), 'bl135': (turret135, 2), 'bl6c': (bl6c, 1), 'ha3': (ha3, 1), 'qf45': (turret45bd, 2), 'tt3b': (tubes21, 3), 'bl6t': (turret6t, 3), 'bl6x': (turret6x, 3), 'bl15': (turret15, 2), 'bl15u': (turret15u, 2), 'qf4': (dp4, 2), 'pom8': (pom8, 8), 'up20': (up20, 20), 'bl14q': (turret14q, 4), 'bl14': (turret14, 2), 'qf525': (qf525, 2), 'bl16': (turret16, 3), 'bl16t': (turret16t, 3), 'bl6': (twin6, 2), 'ha47': (ha47, 1)}


# ---- the 40 mm Bofors of the last years of the war and after ---------------------------------------------------------------
# From the building sheets of two kits of the Vanguard and photographs of her: the six-barrelled Mark VI in its high-sided
# box, the self-aiming twin with the dish on its back (STAAG), the single Mark VII with the layer in his cab beside it.
def bofors_(g, x, y, tz, L=2.45, clip=1):
    """One gun of them about its trunnion: its body, its automatic loader with a clip in it, the barrel, its spring, its flash hider."""
    g.box(.19, .27, 1.0, x, y, tz-.4, .02, 'grey'); g.box(.15, .2, .34, x, y-.02, tz-1.05, .02, 'dark'); g.box(.18, .26, .34, x, y+.24, tz-.38, .02, 'grey'); g.cyl(.04, .6, x, y-.13, tz+.42, 'z', 10, .006, 'grey')
    if clip: [g.lathe([(0, -.16), (.03, -.16), (.03, .06), (.02, .1), (.019, .15), (0, .2)], x, y+.44, tz-.5+.08*k, 'y', 7, 'brass') for k in range(4)]
    g.lathe([(0, .08), (.09, .08), (.09, .3), (.072, .34), (.072, .5), (.058, .54), (.05, 1.3), (.038, L-.36), (.038, L-.3), (.072, L), (.064, L), (.02, L-.26), (0, L-.26)], x, y, tz, 'z', 16, 'gun')
    for k in range(9): g.ring(.066-.0012*k, .009, x, y, tz+.52+.085*k, 'z', 14, 4, 'dark')


def sheet_(b, V, th=.03, mat='grey'):
    """A flat plate of any outline, given at its middle, with a thickness of its own."""
    V = [Vector(v) for v in V]; n = (V[1]-V[0]).cross(V[2]-V[0]).normalized()*(th/2); m = len(V)
    b.add([tuple(v+n) for v in V]+[tuple(v-n) for v in V], [tuple(range(m)), tuple(range(2*m-1, m-1, -1))]+[(i, m+i, m+(i+1) % m, (i+1) % m) for i in range(m)], mat)


def bof6(b, g):
    ty, tz = 1.62, .05
    b.lathe([(0, 0), (1.5, 0), (1.5, .07), (1.38, .1), (1.34, .3), (0, .3)], ax='y', seg=44, mat='grey'); b.bolts(28, 1.44, 0, .07, 0, r=.022)
    o = mirror([(1.05, 1.55), (1.95, 1.2), (2.12, .5), (2.12, -1.35), (1.55, -2.05), (.6, -2.2)]); b.prism(o, .3, .37, 'dark'); b.tube([(x, .335, z) for x, z in o], .03, 5, 'grey', closed=True)
    for q in (1, -1):
        c = [(-.85, .37), (.75, .37), (.42, 1.05), (.22, ty+.2), (-.2, ty+.2), (-.46, 1.05)]; b.side(c, .1, q*1.02, mat='grey'); b.tube([(q*1.02, y, z) for z, y in c], .024, 5, 'grey', closed=True); b.cyl(.21, .13, q*1.1, ty, tz, 'x', 22, .015, 'grey'); b.cyl(.09, .18, q*1.13, ty, tz, 'x', 14, .008, 'dark')
        # the box round her crew: a front plate cut away for the guns, tall sides, a cab at each fore corner with its sloped roof and window
        P_ = [(q*1.16, 1.5), (q*1.97, 1.18), (q*2.14, .5), (q*2.14, -1.35), (q*1.58, -2.08)]
        for (a, c_), (d, e), h0, h1 in zip(P_, P_[1:], (1.55, 1.95, 1.95, 1.3), (1.95, 1.95, 1.3, 1.1)):
            V = [(a, .37, c_), (d, .37, e), (d, h1, e), (a, h0, c_)]; n = Vector((e-c_, 0, -(d-a))).normalized()*.022; b.add([tuple(Vector(v)+n) for v in V]+[tuple(Vector(v)-n) for v in V], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 'grey'); b.tube([V[3], V[2]], .028, 5, 'grey'); b.tube([V[1], V[2]], .024, 5, 'grey')
        sheet_(b, [(q*1.2, 1.56, 1.47), (q*1.97, 1.97, 1.16), (q*1.24, 1.97, .5)]); sheet_(b, [(q*1.97, 1.97, 1.16), (q*2.14, 1.97, .5), (q*1.24, 1.97, .5)]); b.tube([(q*1.2, 1.56, 1.47), (q*1.24, 1.97, .5), (q*2.14, 1.97, .5)], .024, 5, 'grey')
        m_ = T(q*1.58, 1.2, 1.36) @ RY(q*.38); b.push(m_); b.box(.46, .34, .05, 0, 0, 0, .02, 'grey'); b.cube(.34, .22, .03, 0, 0, .02, 'glass'); b.box(.5, .035, .14, 0, .2, .05, .008, 'grey'); b.pop()
        for z, h in ((.1, 1.9), (-.55, 1.6), (-1.2, 1.32)): b.beam((q*2.165, .4, z), (q*2.165, h-.1, z), .04, .06, 'grey')
        b.rod((q*1.62, .37, .5), (q*1.62, .8, .5), .045, 8, 'grey'); b.box(.38, .07, .36, q*1.62, .84, .5, .025, 'canvas'); b.box(.36, .32, .05, q*1.62, 1.08, .3, .02, 'canvas'); b.beam((q*1.62, .9, .95), (q*1.62, 1.12, .82), .04, .05, 'dark')
        # ready clips in their racks along the side, the loaders' rail abaft them
        for k in range(3):
            b.box(.34, .05, .5, q*1.86, .62+.4*k, -.75, .01, 'dark') if k < 2 else None
            if k < 2: [b.lathe([(0, 0), (.032, 0), (.032, .2), (.02, .24), (.019, .3), (0, .34)], q*(1.76+.12*(j % 2)), .65+.4*k, -.95+.1*(j//2), 'y', 7, 'brass') for j in range(8)]
        b.box(.5, .55, .7, q*.62, .66, -1.5, .035, 'grey'); b.box(.36, .1, .5, q*.62, .98, -1.5, .02, 'grey')
        b.tube([(q*.72, .37, -2.14), (q*.72, 1.2, -2.14), (q*1.5, 1.12, -2.06)], .02, 5, 'rail')
    b.tube([(-.72, 1.2, -2.14), (.72, 1.2, -2.14)], .02, 5, 'rail'); b.box(1.7, .4, .5, 0, .6, .5, .04, 'grey'); b.beam((-1.0, .85, .55), (1.0, .85, .55), .1, .12, 'grey')
    sheet_(b, [(-1.1, .37, 1.52), (1.1, .37, 1.52), (1.1, .95, 1.44), (-1.1, .95, 1.44)]); b.tube([(-1.1, .95, 1.44), (1.1, .95, 1.44)], .026, 5, 'grey')
    # her six guns: three over three, the lower row a hand to the right, in the one cradle
    g.cyl(.13, 1.96, 0, ty, tz, 'x', 18, .012, 'grey'); [g.box(.06, .98, .9, x, ty, tz-.25, .02, 'grey') for x in (-.9, .9)]; g.box(1.8, .07, .5, 0, ty-.5, tz-.25, .015, 'grey'); g.box(1.84, .05, .1, 0, ty, tz+.36, .01, 'grey')
    for y, e in ((.27, -.06), (-.27, .06)): [bofors_(g, x+e, ty+y, tz) for x in (-.58, 0, .58)]
    slate(b, g); return ty, tz


def staag(b, g):
    ty, tz = 1.55, .1
    b.lathe([(0, 0), (1.15, 0), (1.15, .07), (1.04, .1), (1.0, .28), (0, .28)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.1, 0, .07, 0, r=.02); o = mirror([(1.0, 1.05), (1.45, .6), (1.45, -1.5), (.95, -1.9)]); b.prism(o, .28, .35, 'dark'); b.tube([(x, .315, z) for x, z in o], .026, 5, 'grey', closed=True)
    for q in (1, -1):
        c = [(-1.0, .35), (.62, .35), (.36, 1.05), (.2, ty+.2), (-.25, ty+.2), (-.9, 1.7)]; b.side(c, .1, q*.62, mat='grey'); b.tube([(q*.62, y, z) for z, y in c], .022, 5, 'grey', closed=True); b.cyl(.19, .12, q*.7, ty, tz, 'x', 20, .014, 'grey')
        b.box(.62, 1.1, 1.5, q*1.06, .92, -.3, .05, 'grey'); b.box(.5, .3, .6, q*1.06, 1.6, -.6, .05, 'grey'); b.box(.02, .7, .5, q*1.378, .9, -.05, .008, 'grey'); [b.cyl(.02, .1, q*1.39, y, -.28, 'y', 7, .003, 'dark') for y in (.66, 1.14)]
        b.push(T(q*1.06, 1.12, .47)); b.box(.4, .3, .04, 0, 0, 0, .02, 'grey'); b.cube(.28, .18, .03, 0, 0, .012, 'glass'); b.pop()
        b.tube([(q*1.4, .35, -1.4), (q*1.4, 1.25, -1.4), (q*.92, 1.25, -1.84), (q*.92, .35, -1.84)], .02, 5, 'rail'); b.rungs(q*.98, .5, 1.4, -1.06, 'z-', .34, .28, .1)
    b.box(1.1, .95, .7, 0, .82, -1.2, .05, 'grey'); b.beam((-.6, .8, .42), (.6, .8, .42), .1, .12, 'grey')
    g.cyl(.12, 1.2, 0, ty, tz, 'x', 18, .012, 'grey'); g.box(.86, .5, .8, 0, ty-.05, tz-.35, .04, 'grey'); [bofors_(g, x, ty, tz) for x in (-.22, .22)]
    # the dish that aims it, over the guns' tails, its horn on three stays
    g.beam((0, ty+.2, tz-.3), (0, ty+.95, tz-.42), .16, .2, 'grey'); y, z = ty+1.12, tz-.34; g.box(.34, .3, .3, 0, y, z-.16, .03, 'grey')
    g.lathe([(0, 0), (.2, .02), (.4, .09), (.56, .2), (.58, .2), (.41, .06), (.2, -.02), (0, -.03)], 0, y, z, 'z', 30, 'grey'); [g.rod((.5*math.cos(a), y+.5*math.sin(a), z+.16), (0, y, z+.44), .014, 5, 'dark') for a in (pi/2, pi*7/6, pi*11/6)]; g.cyl(.05, .1, 0, y, z+.44, 'z', 10, .005, 'dark')
    slate(b, g); return ty, tz


def bof1(b, g):
    ty, tz = 1.32, .0
    b.lathe([(0, 0), (.72, 0), (.72, .06), (.62, .09), (.56, .34), (0, .34)], ax='y', seg=32, mat='grey'); b.bolts(16, .67, 0, .06, 0, r=.02); o = [(.62, .55), (1.25, .5), (1.3, -.95), (.5, -1.15), (-.55, -1.0), (-.8, -.4), (-.62, .45)]; b.prism(o[::-1], .34, .4, 'dark'); b.tube([(x, .37, z) for x, z in o], .022, 5, 'grey', closed=True)
    for q in (1, -1): c = [(-.45, .4), (.4, .4), (.2, ty+.16), (-.2, ty+.16)]; b.side(c, .07, q*.26, mat='grey'); b.tube([(q*.26, y, z) for z, y in c], .018, 5, 'grey', closed=True); b.cyl(.13, .1, q*.32, ty, tz, 'x', 18, .012, 'grey')
    # the layer's cab at the gun's side: a slanted front with its glass, a side, a low back; his seat and column
    x0, x1 = .42, 1.27; F_ = [(.52, .4), (.62, 1.0), (.3, 1.86)]
    for (z, y), (z2, y2) in zip(F_, F_[1:]): sheet_(b, [(x0, y, z), (x1, y, z), (x1, y2, z2), (x0, y2, z2)])
    S_ = [(.52, .4), (.62, 1.0), (.3, 1.86), (-.1, 1.86), (-.9, 1.1), (-.9, .4)]
    b.side(S_, .03, x1, mat='grey'); b.tube([(x1, y, z) for z, y in S_], .022, 5, 'grey', closed=True); b.side([(.52, .4), (.62, 1.0), (.3, 1.86), (.1, 1.86), (.1, .4)], .03, x0, mat='grey'); [b.tube([(x0, y, z), (x1, y, z)], .02, 5, 'grey') for z, y in F_[1:]]
    b.push(T((x0+x1)/2, 1.42, .475) @ RX(-.356)); b.box(.6, .5, .04, 0, 0, .0, .02, 'grey'); b.cube(.48, .38, .03, 0, 0, .012, 'glass'); b.pop(); sheet_(b, [(x0, 1.86, .3), (x1, 1.86, .3), (x1, 1.86, -.1), (x0, 1.86, -.1)])
    b.rod((.85, .4, -.4), (.85, .78, -.4), .04, 8, 'grey'); b.box(.38, .07, .36, .85, .82, -.4, .025, 'canvas'); b.box(.36, .32, .05, .85, 1.06, -.6, .02, 'canvas'); b.rod((.85, .4, .2), (.85, 1.0, .05), .024, 6, 'dark')
    b.box(.4, .5, .5, -.5, .65, -.35, .03, 'grey'); b.tube([(-.6, .4, -.98), (-.6, 1.2, -.98), (.45, 1.2, -1.12), (.45, .4, -1.12)], .018, 5, 'rail')
    g.cyl(.09, .56, 0, ty, tz, 'x', 16, .01, 'grey'); g.box(.3, .1, .7, 0, ty-.2, tz-.2, .02, 'grey'); bofors_(g, 0, ty, tz)
    slate(b, g); return ty, tz


KINDS.update({'bl12e': (turret12e, 2), 'bl16l': (turret16l, 3), 'bof6': (bof6, 6), 'staag': (staag, 2), 'bof1': (bof1, 1)})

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
