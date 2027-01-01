"""Steel Currents: Naval Battles. What the Soviet Navy's cruisers carry: her gunhouses, the light
guns under their canvas, the directors. Off photographs of the time and published sizes.
The same rules as usn_cruiser.py: foot at the origin, laid along +Z, what trains in `b`, what
elevates about (0, ty, tz) in `g`. Outer shapes for a game: nothing inside them is drawn."""
from regia import *
from regia import facet, on_plate, side_
from marine import rivets_


def plates(b, F, H, c0, crown=.05, e=.12, mat='grey', beads=True):
    """A gunhouse of flat plates: `F`, `H` the corners of its foot and its head down her port side, face to back; the roof a shallow crown
    inside a bevelled edge; its corners and its roof's edge beaded."""
    mx = lambda v: Vector((-v.x, v.y, v.z)); n = len(F); F, H = [Vector(v) for v in F], [Vector(v) for v in H]
    for q in (0, 1):
        f, h = ([mx(v) for v in F], [mx(v) for v in H]) if q else (F, H)
        for i in range(n-1): facet(b, [f[i], f[i+1], h[i+1], h[i]], mat, c0)
    facet(b, [F[0], H[0], mx(H[0]), mx(F[0])], mat, c0); facet(b, [F[-1], H[-1], mx(H[-1]), mx(F[-1])], mat, c0)
    mid = sum((v.z for v in H), 0)/n; hi = [Vector((max(.05, v.x-e), v.y+crown, v.z+(-e if v.z > mid else e)*(i in (0, n-1)))) for i, v in enumerate(H)]
    for a, c in ((H, hi), ([mx(v) for v in H], [mx(v) for v in hi])): [facet(b, [a[i], a[i+1], c[i+1], c[i]], mat, (0, -2, mid)) for i in range(n-1)]
    facet(b, [H[0], mx(H[0]), mx(hi[0]), hi[0]], mat, (0, -2, mid)); facet(b, [H[-1], mx(H[-1]), mx(hi[-1]), hi[-1]], mat, (0, -2, mid))
    for i in range(n-1): facet(b, [hi[i], hi[i+1], mx(hi[i+1]), mx(hi[i])], mat, (0, -99, 0))
    if beads:
        for q in (-1, 1): s = lambda v: (q*v.x, v.y, v.z); [b.tube([s(F[i]), s(H[i])], .024, 5, 'grey') for i in range(n)]; b.tube([s(v) for v in H], .026, 5, 'grey')
    return F, H, hi


def boot(b, Q, x, w, v0, v1, deep=.42, n=16, m=12):
    """A gun slot and its canvas: Q(x, v, out) lays it on the face; the bag swells round the barrel and hangs in folds under it."""
    b.tube([Q(x-w, v0, .02), Q(x-w, v1, .02), Q(x+w, v1, .02), Q(x+w, v0, .02)], .035, 6, 'grey', closed=True); b.add([Q(x-w, v0, .008), Q(x+w, v0, .008), Q(x+w, v1, .008), Q(x-w, v1, .008)], [(0, 1, 2, 3)], 'black'); rows = []
    for j in range(n+1):
        t = j/n; v = lerp(v0+.02, v1-.02, t); s = math.sin(pi*min(1, t*1.02))**.5; rows.append([Q(x+(w-.02)*k*(1-.08*s*(1-k*k)), v-.1*s*(1-t)*(1-k*k), .03+deep*s*(1-abs(k)**2.4)**.7*(1-.45*max(0, t-.5))*(1+.06*math.cos(11*pi*t+2*k)*(t < .5))) for k in [2*i/m-1 for i in range(m+1)]])
    b.add([p for r in rows for p in r], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'dark')


# ---- the 152 mm triple of the post-war cruisers --------------------------------------------------------------------------------------
def turret152s(b, g):
    """A low house of flat plates, its face laid well back over three tall slots, its flanks leaning in to a narrow roof, and the long
    rangefinder through its rear, an arm of it standing out on either side; the sights' hoods on its shoulders."""
    ty, tz = 1.35, 1.5; GX = (-1.45, 0, 1.45)
    F, H, hi = plates(b, [(2.55, .06, 3.15), (3.3, .06, 1.7), (3.38, .06, -2.6), (2.55, .06, -4.7), (1.3, .06, -5.1)], [(2.2, 2.5, 1.5), (2.55, 2.62, .9), (2.6, 2.62, -2.7), (2.05, 2.5, -4.35), (1.1, 2.46, -4.7)], (0, 1.2, -1))
    b.lathe([(0, -.16), (3.15, -.16), (3.32, -.1), (3.32, .02), (3.2, .07), (0, .07)], ax='y', seg=64, mat='grey'); b.ring(3.33, .02, 0, -.04, 0, 'y', 64, 5, 'grey'); b.bolts(48, 3.1, 0, .07, 0, r=.026)
    s = math.atan2(1.65, 2.44); LF = math.hypot(1.65, 2.44); Q = lambda x, v, o=0.0: (x, .06+v*math.cos(s)+o*math.sin(s), 3.15-v*math.sin(s)+o*math.cos(s))
    for x in GX: boot(b, Q, x, .52, .2, LF-.1, .4)
    for x in (-.725, .725): b.beam(Q(x, .1, .015), Q(x, LF-.05, .015), .16, .03, 'grey'); [b.tube([Q(x-.11, v, 0), Q(x-.11, v, .1), Q(x+.11, v, .1), Q(x+.11, v, 0)], .013, 4, 'rail') for v in [.4+.33*k for k in range(8)]]
    for q in (-1, 1):
        sv = lambda v: (q*v.x, v.y, v.z)
        for i, n in ((0, 7), (1, 18), (2, 10), (3, 6)): o = Vector((.014, 0, 0)); rivets_(b, sv(F[i].lerp(H[i], .06)+o), sv(F[i+1].lerp(H[i+1], .06)+o), n, 'x' if q > 0 else '-x', .022)
        P_ = lambda i, u, t: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[i], F[i+1], H[i], H[i+1], u, t)
        at = lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))
        for u in (.32, .68): b.tube([at(1, u, .03, .004), at(1, u, .98, .004)], .016, 4, 'grey')
        for k in range(7): t = .1+.125*k; b.tube([at(1, .1, t), at(1, .1, t, .13), at(1, .19, t, .13), at(1, .19, t)], .015, 4, 'rail')
        b.tube([at(1, .28, .72), at(1, .29, .72, .1), at(1, .9, .72, .1), at(1, .91, .72)], .016, 5, 'rail')
        for i, u, t in ((0, .5, .45), (1, .5, .42)):                                      # the layers' ports, each under a brow
            c = Vector(at(i, u, t)); n = Vector(at(i, u, t, 1))-c; w = math.atan2(n.x, n.z); l = -math.asin(max(-1, min(1, n.y)))
            with b.at(T(*c) @ RY(w) @ RX(l)): b.box(.5, .34, .12, 0, 0, .03, .025, 'grey'); b.cube(.34, .15, .03, 0, -.01, .09, 'glass'); b.cube(.6, .04, .2, 0, .2, .09, 'grey')
        # the rangefinder's arm: a stub of box out of her flank, the tube, its turned end with the window forward
        z, y = -3.35, 1.62; b.box(.7, 1.0, 1.25, q*2.95, y, z, .08, 'grey'); b.lathe([(.46, 0), (.46, .1), (.4, .14), (.4, 1.15), (.46, 1.2), (.46, 1.32), (.43, 1.36), (.43, 1.85), (.36, 1.95), (0, 1.97)], q*3.25, y, z, 'x' if q > 0 else '-x', 26, 'grey'); b.box(.42, .4, .2, q*4.82, y, z+.4, .03, 'grey'); b.cube(.3, .28, .03, q*4.82, y, z+.51, 'glass'); b.cube(.5, .04, .18, q*4.82, y+.24, z+.48, 'grey')
        for x_ in (3.7, 4.25): b.ring(.415, .02, q*x_, y, z, 'x', 24, 5, 'grey')
        # the sights' hoods on her shoulders, her hatches, a door in her back
        x, z = 1.75, .25; b.lathe([(.36, 0), (.36, .3), (.3, .42), (0, .48)], q*x, 2.62, z, 'y', 22, 'grey'); b.box(.36, .2, .16, q*x, 2.85, z+.33, .02, 'grey'); b.cube(.26, .11, .02, q*x, 2.86, z+.42, 'glass')
        b.box(.74, .1, .74, q*1.3, 2.7, -1.5, .03, 'grey'); b.handwheel(.13, q*1.3, 2.78, -1.5, ax='y', mat='dark', knob=False); b.cyl(.025, .5, q*1.3, 2.76, -1.88, 'x', 8, .005, 'dark')
        b.lathe([(.16, 0), (.16, .2), (.24, .23), (.24, .34), (.15, .42), (0, .44)], q*1.45, 2.58, -3.4, 'y', 18, 'grey')
        w = math.atan2(3.0, 9.0); b.push(T(q*1.92, .2, -4.93) @ RY(q*(pi-math.atan2(.4, 1.25)))); b.door(0, 0, .02, 'z+', .62, 1.4); b.pop()
        b.lathe([(.11, 0), (.11, .06), (.05, .09), (.05, .16), (0, .17)], q*2.0, 2.66, -2.4, 'y', 10, 'grey')
    for z, w in ((.5, 2.4), (-.75, 2.45), (-2.5, 2.4)): b.box(2*w, .025, .2, 0, 2.69, z, .008, 'grey'); [rivets_(b, (-w+.1, 2.705, z+e), (w-.1, 2.705, z+e), 13, 'y', .018) for e in (-.06, .06)]
    b.box(.8, .34, .7, 0, 2.8, -3.3, .05, 'grey'); b.cube(.5, .14, .03, 0, 2.86, -2.94, 'glass')
    for x in GX:
        g.lathe([(0, .7), (.33, .7), (.33, 1.5), (.3, 1.58), (.3, 2.5), (.262, 2.58), (.25, 3.7), (.215, 3.78), (.17, 5.4), (.135, 6.9), (.132, 7.3), (.15, 7.42), (.15, 7.58), (.135, 7.62), (.08, 7.62), (.076, 7.45), (.076, 7.1), (0, 7.1)], x, ty, tz, 'z', 22, 'grey'); g.lathe([(.4, .5), (.43, .9), (.4, 1.25), (.34, 1.42), (.31, 1.45)], x, ty, tz, 'z', 20, 'dark'); [g.ring(.3, .014, x, ty, tz+z, 'z', 20, 5, 'grey') for z in (1.75, 2.35)]
    return ty, tz


# ---- the 100 mm twin of the same ships -------------------------------------------------------------------------------------------------
def twin100s(b, g):
    """A stabilised twin in a rounded house, all curves: a skirted drum, a domed roof drawn down over the face, one broad slot for both barrels, the
    dish of its ranging radar on the roof, its sight's hood to port."""
    ty, tz = 2.05, .55; n = 40
    def ring(y, kx, zf, za, p=2.6):                                                     # a rounded oblong: kx its half breadth, zf and za its ends
        zc, hz = (zf+za)/2, (zf-za)/2; o = []
        for i in range(n): a = 2*pi*i/n; c, s = math.cos(a), math.sin(a); o.append((kx*math.copysign(abs(c)**(2/p), c), y, zc+hz*math.copysign(abs(s)**(2/p), s)))
        return o[::-1]
    prof = [(.05, 1.98, 1.95, -2.55), (.5, 2.02, 2.0, -2.6), (1.5, 2.0, 1.92, -2.6), (2.1, 1.92, 1.72, -2.52), (2.55, 1.74, 1.38, -2.34), (2.86, 1.42, .92, -1.98), (3.04, .95, .35, -1.42), (3.1, .4, -.25, -.85)]
    b.loft([ring(y, k, f, a) for y, k, f, a in prof], 'grey')
    b.lathe([(0, -.12), (2.25, -.12), (2.4, -.06), (2.4, .02), (2.28, .06), (0, .06)], ax='y', seg=52, mat='grey'); b.bolts(36, 2.2, 0, .06, 0, r=.022)
    for y, k, f, a in ((.12, 1.995, 1.965, -2.565), (1.5, 2.012, 1.932, -2.612), (2.55, 1.752, 1.392, -2.352)): b.tube(ring(y, k, f, a), .02, 5, 'grey', closed=True)
    # the slot: a broad coaming up the face and over, the canvas in it
    zf = table([(y, f) for y, _, f, _ in prof]); ys = [1.12+.17*i for i in range(11)]; w = .74
    for q in (-1, 1): b.tube([(q*w, y, zf(y)+.03) for y in ys], .045, 6, 'grey')
    b.tube([(-w, ys[0], zf(ys[0])+.03), (w, ys[0], zf(ys[0])+.03)], .045, 6, 'grey'); b.tube([(-w, ys[-1], zf(ys[-1])+.03), (w, ys[-1], zf(ys[-1])+.03)], .045, 6, 'grey'); m = 14
    rows = [[(w*(2*i/m-1), y, zf(y)+.03+.34*math.sin(pi*j/(len(ys)-1))**.6*(1-abs(2*i/m-1)**3)*(1+.07*math.cos(9*j+i))) for i in range(m+1)] for j, y in enumerate(ys)]
    b.add([p for r in rows for p in r], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(len(ys)-1) for i in range(m)], 'dark')
    for q in (-1, 1):
        b.push(T(q*2.0, .22, -.75) @ RY(q*pi/2)); b.door(0, 0, .005, 'z+', .66, 1.45); b.pop(); [b.tube([(q*2.0, v, .3), (q*2.14, v, .3), (q*2.14, v, .66), (q*2.0, v, .66)], .015, 4, 'rail') for v in (.45, .8, 1.15, 1.5)]
        b.lathe([(.15, 0), (.15, .2), (.22, .23), (.22, .33), (.13, .4), (0, .42)], q*1.05, 2.84, -1.35, 'y', 18, 'grey'); b.box(.5, .36, .14, q*1.2, 1.75, 1.88, .03, 'grey'); b.cube(.34, .18, .03, q*1.2, 1.76, 1.965, 'glass'); b.cube(.58, .04, .18, q*1.2, 1.97, 1.92, 'grey')
        b.port(q*1.2, 1.2, -2.56, 'z-', .13); b.tube([(q*.5, 3.02, -.2), (q*.5, 3.2, -.22), (q*.5, 3.2, -1.1), (q*.5, 3.0, -1.12)], .018, 5, 'rail')
    b.box(.62, 1.25, .1, 0, .95, -2.6, .03, 'grey'); [b.cube(.5, .04, .04, 0, .55+.13*k, -2.67, 'dark') for k in range(7)]
    b.lathe([(.38, 0), (.38, .24), (.3, .38), (0, .44)], 1.05, 2.86, .1, 'y', 22, 'grey'); b.box(.36, .2, .14, 1.05, 3.05, .46, .02, 'grey'); b.cube(.26, .12, .02, 1.05, 3.06, .54, 'glass')
    # the ranging dish on its yoke over the roof
    b.lathe([(.26, 0), (.26, .1), (.14, .16), (.12, .42), (0, .42)], -.55, 3.0, -.45, 'y', 18, 'grey'); [b.tube([(-.55, 3.42, -.45), (-.55+q*.42, 3.48, -.45), (-.55+q*.45, 3.78, -.42)], .035, 6, 'grey') for q in (-1, 1)]
    g_ = 22; R = .5; rows = [[(-.55+k*math.cos(2*pi*i/g_), 3.8+k*math.sin(2*pi*i/g_), -.36+.22*k*k/R+e) for i in range(g_)] for k, e in ((.02, 0), (.25, 0), (.4, 0), (R, 0), (R, -.04), (.4, -.04), (.25, -.04), (.02, -.04))]; b.loft(rows, 'grey', caps=False); b.ring(R, .018, -.55, 3.8, -.36+.22*R, 'z', g_, 5, 'grey'); b.rod((-.55, 3.8, -.36), (-.55, 3.8, .1), .02, 6, 'grey'); b.cyl(.06, .08, -.55, 3.8, .1, 'z', 12, .01, 'dark')
    for x in (-.36, .36): g.lathe([(0, .5), (.2, .5), (.2, 1.6), (.175, 1.68), (.165, 2.7), (.14, 2.76), (.112, 4.4), (.088, 5.55), (.1, 5.64), (.1, 5.9), (.092, 5.94), (.054, 5.94), (.05, 5.8), (.05, 5.5), (0, 5.5)], x, ty, tz, 'z', 18, 'grey'); g.lathe([(.25, .6), (.27, 1.1), (.25, 1.35), (.2, 1.48)], x, ty, tz, 'z', 16, 'dark'); g.ring(.18, .012, x, ty, tz+2.2, 'z', 18, 5, 'grey')
    return ty, tz


# ---- the 37 mm water-cooled twin ---------------------------------------------------------------------------------------------------
def twin37s(b, g):
    """Two barrels in fat water jackets on a turntable, a shield of flat plates bent back at the sides, two men's seats and their sights behind it."""
    ty, tz = 1.25, .1
    b.lathe([(0, 0), (1.05, 0), (1.05, .06), (.98, .1), (.98, .16), (0, .16)], ax='y', seg=36, mat='grey'); b.bolts(20, 1.0, 0, .06, 0, r=.02); b.lathe([(.62, .16), (.55, .3), (.5, .55), (0, .55)], ax='y', seg=26, mat='grey')
    s = .22; Y = lambda v: (v, .95-math.tan(s)*(v-.3))
    P_ = [(-1.25, .3, .05), (-.95, .3, .75), (-.42, .3, .95)]; tops = 1.95
    for q in (-1, 1):
        a = [Vector((q*.42, .3, .98)), Vector((q*1.0, .3, .8)), Vector((q*1.38, .3, .1))]; c = [Vector((q*.42, tops, .62)), Vector((q*.92, tops, .46)), Vector((q*1.25, tops-.2, -.15))]
        for i in range(2): facet(b, [a[i], a[i+1], c[i+1], c[i]], 'grey', (0, 1, 0)); facet(b, [v*1.0+Vector((-q*.02, 0, -.03)) for v in (a[i], a[i+1], c[i+1], c[i])], 'grey', (q*9, 1, 9))
        b.tube([tuple(v) for v in a+c[::-1]], .02, 5, 'grey', closed=True); b.tube([tuple(a[1]), tuple(c[1])], .018, 5, 'grey')
        with b.at(T(*(a[0].lerp(a[1], .5).lerp(c[0].lerp(c[1], .5), .68)))): b.cube(.3, .16, .03, 0, 0, .02, 'black'); b.cube(.36, .03, .1, 0, .1, .05, 'grey')
        for y in (.6, 1.6): b.rod((q*.42, y, .85-.2*(y-.6)), (q*.5, .7, .1), .025, 6, 'grey')
        b.beam((q*.5, .5, 0), (q*.5, ty+.12, 0), .09, .3, 'grey'); b.lathe([(.11, 0), (.11, .07), (0, .09)], q*.54, ty, tz, 'x' if q > 0 else '-x', 14, 'grey')
        # the layer's seat, his foot rests, his handwheels and the ring of his sight
        b.box(.34, .05, .32, q*.85, .72, -.62, .02, 'dark'); b.box(.32, .3, .04, q*.85, .92, -.79, .02, 'dark'); b.tube([(q*.6, .4, -.3), (q*.85, .45, -.6), (q*.85, .7, -.62)], .03, 6, 'grey'); b.handwheel(.13, q*.82, 1.05, -.12, ax='z', mat='dark', knob=False); b.handwheel(.13, q*1.02, .95, -.1, ax='z', mat='dark', knob=False); b.box(.12, .16, .22, q*.82, 1.05, .04, .02, 'grey'); b.box(.4, .04, .22, q*.85, .24, -.15, .01, 'grey')
        b.rod((q*.8, 1.15, .05), (q*.8, 1.62, .05), .015, 5, 'dark'); [b.ring(r, .009, q*.8, 1.75, .05, 'z', 16, 4, 'dark') for r in (.06, .14)]
        g.box(.2, .26, 1.25, q*.16, ty, tz-.35, .03, 'gun'); g.lathe([(0, .25), (.085, .25), (.095, .3), (.095, 1.72), (.08, 1.78), (.045, 1.8), (.034, 2.3), (.034, 2.42), (.062, 2.5), (.07, 2.68), (.05, 2.7), (.026, 2.7), (.024, 2.55), (0, 2.55)], q*.16, ty, tz, 'z', 14, 'grey'); g.tube([(q*.16, ty+.09, tz+.4), (q*.2, ty+.2, tz+.5), (q*.2, ty+.2, tz+1.3), (q*.16, ty+.09, tz+1.5)], .014, 5, 'dark')
        g.box(.14, .3, .28, q*.16, ty+.27, tz-.42, .02, 'gun'); g.box(.16, .1, .3, q*.16, ty-.06, tz-1.05, .02, 'gun')
    g.box(.94, .12, .2, 0, ty-.12, tz, .02, 'grey'); g.box(.26, .34, .1, 0, ty+.02, tz+.36, .02, 'grey'); b.box(.7, .45, .3, 0, .82, -.45, .04, 'grey'); b.tube([(-1.0, .5, -.95), (-1.0, .75, -1.0), (1.0, .75, -1.0), (1.0, .5, -.95)], .02, 5, 'rail')
    return ty, tz


# ---- directors, radars ------------------------------------------------------------------------------------------------------------------------
def director_kdp(p, x, y, z, yaw=0.0):
    """The main battery's command post: a bevelled house on its roller path, two eight-metre rangefinders through it one above the other, their
    ends turned drums with the windows forward, a hump of sights between, the ranging radar's small dishes on its roof."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.5, 0), (1.5, .12), (1.36, .2), (1.36, .42), (1.62, .56), (1.62, .7), (0, .7)], ax='y', seg=44, mat='grey'); p.bolts(28, 1.43, 0, .12, 0, r=.024)
        plates(p, [(1.35, .7, 1.75), (1.8, .7, 1.2), (1.8, .7, -1.45), (1.2, .7, -1.85)], [(1.2, 2.3, 1.45), (1.6, 2.45, 1.0), (1.6, 2.7, -1.3), (1.05, 2.7, -1.65)], (0, 1.6, 0), .05, .12)
        for v, zz, l, r in ((1.32, .62, 4.35, .42), (2.18, -.42, 3.95, .4)):
            for q in (-1, 1):
                p.lathe([(r+.1, 0), (r+.1, .1), (r, .14), (r*.96, l-2.9), (r+.05, l-2.86), (r+.05, l-2.76), (r*.96, l-2.72), (r*.95, l-1.78), (r+.1, l-1.72), (r+.1, l-1.5), (r+.03, l-1.46), (r+.03, l-.62), (r*.7, l-.5), (0, l-.48)], q*1.7, v, zz, 'x' if q > 0 else '-x', 26, 'grey')
                p.box(.5, .42, .2, q*(1.7+l-1.02), v, zz+r+.02, .03, 'grey'); p.cube(.36, .28, .03, q*(1.7+l-1.02), v, zz+r+.13, 'glass'); p.cube(.58, .04, .2, q*(1.7+l-1.02), v+.25, zz+r+.1, 'grey')
                for e in (.6, 1.3): p.ring(r*.985, .018, q*(1.7+e), v, zz, 'x', 24, 5, 'grey')
        for q in (-1, 1):
            p.box(.5, .34, .14, q*.62, 1.75, 1.63, .03, 'grey'); p.cube(.36, .2, .03, q*.62, 1.75, 1.71, 'glass'); p.cube(.6, .04, .2, q*.62, 1.96, 1.68, 'grey'); [p.tube([(q*1.72, v, -1.0), (q*1.86, v, -1.0), (q*1.86, v, -.66), (q*1.72, v, -.66)], .014, 4, 'rail') for v in (.95, 1.25, 1.55)]
            p.lathe([(.12, 0), (.12, .14), (.2, .18), (.2, .28), (.1, .34), (0, .36)], q*1.1, 2.7, -.95, 'y', 16, 'grey'); p.lathe([(.07, 0), (.07, .3), (0, .32)], q*.55, 2.72, .75, 'y', 10, 'grey')
            n = 18; rows = [[(q*.55+k*math.cos(2*pi*i/n), 3.3+k*math.sin(2*pi*i/n), .78+.2*k*k/.42+e) for i in range(n)] for k, e in ((.02, 0), (.24, 0), (.42, 0), (.42, -.04), (.24, -.04), (.02, -.04))]; p.loft(rows, 'grey', caps=False); p.rod((q*.55, 3.3, .78), (q*.55, 3.3, 1.15), .018, 5, 'grey')
        p.box(1.0, .5, 1.2, 0, 2.86, -.1, .1, 'grey'); p.cube(.62, .2, .03, 0, 2.94, .51, 'glass'); p.lathe([(.3, 0), (.3, .22), (.24, .32), (0, .36)], 0, 3.1, -.3, 'y', 20, 'grey'); p.push(T(0, .75, -1.76) @ RY(pi)); p.door(0, 0, .03, 'z+', .6, 1.4); p.pop()


def director_ball(p, x, y, z, yaw=0.0):
    """The hundred-millimetre guns' stabilised director: a great bowl swung in its ring, the rangefinder across it, its crew's hood."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.95, 0), (.95, .12), (.8, .2), (.78, .6), (.95, .72), (.95, .8), (0, .8)], ax='y', seg=34, mat='grey'); p.bolts(18, .88, 0, .12, 0, r=.022); c = 1.75; R = 1.5
        p.lathe([(R*math.sin(a), c-R*math.cos(a)) for a in [lerp(.35, pi*.62, i/14) for i in range(15)]]+[(R*.86, c+R*.36), (R*.86, c+R*.2), (0, c+R*.2)], ax='y', seg=44, mat='grey')
        for q in (-1, 1): p.tube([(q*.9, .74, 0), (q*1.45, 1.1, 0), (q*1.66, 1.75, 0)], .12, 8, 'grey'); p.lathe([(.26, 0), (.26, .16), (.18, .22), (0, .24)], q*1.5, 1.75, 0, 'x' if q > 0 else '-x', 18, 'grey')
        p.ring(R+.02, .045, 0, c, 0, 'y', 44, 6, 'grey'); [p.tube([((R+.01)*math.sin(a)*math.sin(b), c-(R+.01)*math.cos(a), (R+.01)*math.sin(a)*math.cos(b)) for a in [lerp(.4, pi/2, i/7) for i in range(8)]], .016, 4, 'grey') for b in [2*pi*(k+.5)/10 for k in range(10)]]
        y1 = c+R*.36; p.box(1.5, .75, 1.3, 0, y1+.12, -.1, .12, 'grey'); p.cube(.9, .24, .03, 0, y1+.28, .56, 'glass'); p.cube(1.1, .05, .22, 0, y1+.45, .6, 'grey')
        for q in (-1, 1): p.lathe([(.24, 0), (.22, .1), (.2, 1.0), (.27, 1.05), (.27, 1.42), (0, 1.44)], q*.72, y1+.12, .1, 'x' if q > 0 else '-x', 20, 'grey'); p.cube(.22, .18, .03, q*1.95, y1+.12, .375, 'glass')
        p.lathe([(.3, 0), (.3, .16), (.22, .24), (0, .26)], 0, y1+.48, -.35, 'y', 18, 'grey')


def lattice(p, x, y, z, w, h, yaw=0.0, bow=.35, n=11, m=5):
    """A search radar's aerial: a bowed lattice of bars on a pedestal, its feed on a boom before it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.26, 0), (.26, .1), (.16, .18), (.16, .5), (.24, .56), (.24, .7), (0, .72)], ax='y', seg=18, mat='grey'); f = lambda u, v: (u*w/2, .8+v*h, bow*(u*u-1)+.12*(2*v-1)**2); y0 = .8
        for j in range(m): p.tube([f(2*i/(n-1)-1, j/(m-1)) for i in range(n)], .022 if 0 < j < m-1 else .032, 5, 'rail')
        for i in range(n): p.tube([f(2*i/(n-1)-1, j/(m-1)) for j in range(m)], .016, 4, 'rail')
        for q in (-1, 1): p.tube([(0, .62, 0), (q*w*.22, .8+h*.2, -bow*.95), (q*w*.3, .8+h*.8, -bow*.8)], .035, 6, 'grey')
        p.tube([(0, .7, .1), (0, .72, .95), (0, .8+h*.45, 1.05)], .03, 6, 'grey'); p.box(.3, .14, .12, 0, .8+h*.5, 1.0, .02, 'grey')


KINDS = {'t152s': (turret152s, 3), 's100s': (twin100s, 2), 'aa37v': (twin37s, 2)}
