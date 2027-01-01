"""Steel Currents: Naval Battles. The Richelieu's own guns: the 380 mm quadruple turret, the 152 mm triple, the 100 mm twin in its
boxed shield. Shapes off the owner's pictures of her (1 Jan 2027) and published sizes. The ship kit's rule: foot at the origin, laid
along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`. Nothing inside is drawn."""
from marine import *
import fine as fn


def house_(b, lo, hi, y0, roof, bead=.03):
    """A gunhouse: its foot's outline and its roof's (port halves, face to rear), the roof's height at a place along it."""
    L_, H_ = mirror(lo), mirror(hi); mid = [(lerp(a[0], c[0], .5), lerp(a[1], c[1], .5)) for a, c in zip(L_, H_)]
    b.loft([[(x, y0, z) for x, z in L_], [(x, lerp(y0, roof(z), .5), z) for x, z in mid], [(x, roof(z)-.05, z) for x, z in H_], [(x*.992, roof(z), z*.992) for x, z in H_]], 'grey', caps=False)
    n = len(H_); m = n//2; b.add([(x*.992, roof(z), z*.992) for x, z in H_]+[(0, roof(z)+.06, z*.992) for x, z in H_[:m]], [(i, i+1, n+i+1, n+i) for i in range(m-1)]+[(n-1-i, n+i, n+i+1, n-2-i) for i in range(m-1)], 'grey')
    b.add([(x, y0, z) for x, z in L_], [tuple(range(n))], 'grey'); b.tube([(x, roof(z)-.03, z) for x, z in H_], bead, 5, 'grey', closed=True); b.tube([(x*1.002, y0+.05, z*1.002) for x, z in L_], bead, 5, 'grey', closed=True)
    return lambda i, t, v, off=0.0: wall_at(lo, hi, y0, roof, i, t, v, off)


def wall_at(lo, hi, y0, roof, i, t, v, off):
    """A place on her port wall: between corners i and i+1, t along, v up; a frame with +z out of the plate."""
    a, c, d, e = lo[i], lo[i+1], hi[i], hi[i+1]; f = lambda p, q, u: (lerp(p[0], q[0], u), lerp(p[1], q[1], u)); A, B_ = f(a, c, t), f(d, e, t); y = lerp(y0, roof(B_[1]), v); p = Vector((lerp(A[0], B_[0], v), y, lerp(A[1], B_[1], v)))
    X = Vector((c[0]-a[0], 0, c[1]-a[1])).normalized(); Y = Vector((B_[0]-A[0], roof(B_[1])-y0, B_[1]-A[1])).normalized(); N = X.cross(Y); N = N if N.x > 0 or (abs(N.x) < .01 and N.z > 0) else -N; X = Y.cross(N).normalized(); p += N.normalized()*off
    return Matrix(((X.x, Y.x, N.x, p.x), (X.y, Y.y, N.y, p.y), (X.z, Y.z, N.z, p.z), (0, 0, 0, 1)))
def both(b, m, fn_):
    for s in (1, -1): b.push(m if s > 0 else Matrix.Diagonal((-1, 1, 1, 1)) @ m); fn_(b); b.pop()


def boot_(b, x, w, pts, r1, n=26):
    """A black blast bag: drawn down the slot of her face in folds and out on to the barrel. pts: (y, z, half breadth, half height) from the top of the slot to the collar."""
    R = []
    for y, z, a, h, tilt in pts:
        q = []
        for i in range(n): t = 2*pi*i/n; c, s_ = math.cos(t), math.sin(t); k = lambda v: math.copysign(abs(v)**.62, v); q.append((x+a*k(c), y+h*k(s_)*math.cos(tilt), z+h*k(s_)*math.sin(tilt)))
        R.append(q)
    b.loft(R, 'slate', caps=True)


# ---- the 380 mm quadruple -------------------------------------------------------------------------------------------------------------------------------------
GX = (-3.43, -1.48, 1.48, 3.43)
def quad380(b, g, aa=False):
    ty, tz = 1.95, 2.35; y0 = .9
    lo = [(4.75, 5.15), (5.95, 4.4), (6.45, 1.6), (6.45, -3.0), (5.9, -8.6), (4.5, -11.0), (2.2, -11.6)]; hi = [(4.55, 3.75), (5.3, 3.3), (5.85, 1.4), (5.85, -3.0), (5.35, -8.3), (4.1, -10.7), (2.0, -11.3)]
    roof = table([(-11.7, 3.5), (-8.0, 3.95), (-3.0, 4.22), (1.0, 4.1), (3.8, 3.6)]); W = house_(b, lo, hi, y0, roof, .035)
    b.lathe([(0, -.55), (5.95, -.55), (5.95, .78), (5.75, .84), (5.75, .92), (0, .92)], ax='y', seg=84, mat='grey'); b.bolts(56, 5.86, 0, .8, 0, r=.035)
    # the face, its two wide ports (a pair of guns in each, a wall between), the plates' laps
    F = lambda x, v, o=0.0: (x, lerp(y0, roof(3.75), v)+o*.46, lerp(5.15, 3.75, v)+o*.88); b.add([F(-4.75, 0), F(4.75, 0), F(4.55, 1), F(-4.55, 1)], [(0, 1, 2, 3)], 'grey')
    for s in (1, -1):
        b.add([F(s*.5, .06, .015), F(s*4.42, .06, .015), F(s*4.42, .97, .015), F(s*.5, .97, .015)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'black'); b.tube([F(s*.48, .05, .05), F(s*4.45, .05, .05), F(s*4.45, .99, .05), F(s*.48, .99, .05)], .07, 6, 'grey', closed=True)
    b.beam(F(0, .03, .06), F(0, .99, .06), .5, .16, 'grey')
    for x in GX:
        # a tall boot of black canvas: it stands up against her face from over the roof's edge, turns at its heel and runs out on to the barrel in folds
        bw = .93; R0 = roof(3.7)+.5; rows = [(R0, 3.7, bw*.94, .3, .1), (R0-.06, 3.78, bw, .42, .1), (R0-.5, 4.05, bw, .55, .1), (3.5, 4.3, bw, .64, .16), (3.05, 4.62, bw, .78, .4), (2.66, 5.06, .95, .94, .7), (2.32, 5.6, .93, 1.02, 1.0), (2.1, 6.15, .88, .98, 1.24), (2.0, 6.7, .8, .84, 1.42), (1.96, 7.2, .7, .72, pi/2), (1.95, 7.45, .66, .66, pi/2), (1.95, 7.55, .7, .7, pi/2), (1.95, 7.7, .69, .69, pi/2), (1.95, 7.78, .6, .6, pi/2)]
        boot_(b, x, bw, [(y, z, a, h, t-0.0) for y, z, a, h, t in rows], .5, 30); b.loft([[(x+q*bw*.97, y, z) for q, y, z in ((-1, 1.0, 5.0), (1, 1.0, 5.0), (1, 1.7, 5.5), (-1, 1.7, 5.5))], [(x+q*bw*.97, y, z) for q, y, z in ((-1, 3.6, 3.75), (1, 3.6, 3.75), (1, 3.5, 3.95), (-1, 3.5, 3.95))]], 'slate', caps=True)
        g.lathe([(0, 2.6), (.62, 2.6), (.62, 5.2), (.56, 5.3), (.555, 6.6), (.5, 6.75), (.47, 9.2), (.4, 11.3), (.345, 13.4), (.345, 13.55), (.37, 13.7), (.37, 13.8), (.35, 13.82), (.2, 13.82), (.19, 13.6), (.19, 12.4), (0, 12.4)], x, ty, tz, 'z', 36, 'smooth'); [g.ring(r, .022, x, ty, tz+z, 'z', 30, 5, 'grey') for z, r in ((5.3, .565), (6.75, .505), (9.2, .475))]
    # plates of her walls: butt straps with their bolts, sighting hoods, ladders, the walk along her foot
    for i, t in ((1, .5), (2, .35), (2, .8), (3, .35), (3, .75), (4, .5)):
        both(b, W(i, t, .5, .006), lambda q: (q.cube(.16, 3.2, .024, 0, 0, 0, 'grey'), [q.lathe([(.022, 0), (0, .02)], e, v, .01, 'z', 5, 'grey') for v in [-1.5+.25*k for k in range(13)] for e in (-.055, .055)]))
    for i, t, v in ((1, .62, .62), (3, .3, .5)): both(b, W(i, t, v), lambda q: (q.loft([[(a, c, 0) for a, c in ((-.42, -.3), (.42, -.3), (.42, .32), (-.42, .32))], [(a, c, .34) for a, c in ((-.3, -.2), (.3, -.2), (.3, .26), (-.3, .26))]], 'grey', caps=True), q.cube(.42, .2, .02, 0, .04, .345, 'glass'), q.tube([(-.34, -.24, .2), (-.46, -.24, .2), (-.46, .3, .2)], .014, 4, 'rail')))
    def rungs(q): [q.tube([(-.2, v, 0), (-.2, v, .14), (.2, v, .14), (.2, v, 0)], .016, 4, 'rail') for v in [-1.5+.34*k for k in range(10)]]
    both(b, W(2, .6, .5), rungs); both(b, W(4, .2, .5), rungs); both(b, W(0, .5, .5), rungs)
    for s in (1, -1):
        q = [(s*(5.95+.0), 4.3), (s*7.05, 2.2), (s*7.1, -3.0), (s*6.5, -7.6)]; b.prism([(s*5.9, 4.5)]+q+[(s*5.8, -8.2)], y0-.07, y0, 'grey'); b.rail([(x, y0, z) for x, z in q[1:3]], .6, 1, 1.9); g2 = lambda z: (s*6.72, 2.0, z); b.lathe([(.3, 0), (.22, .1), (.16, .6), (.2, .66), (0, .7)], s*6.72, y0, -.6, 'y', 16, 'grey'); b.box(.34, .4, 1.5, s*6.72, 1.8, -.7, .05, 'grey'); b.lathe([(0, 0), (.12, 0), (.1, 1.1), (.075, 2.5), (.1, 2.54), (.1, 2.66), (0, 2.66)], s*6.72, 1.86, .0, 'z', 16, 'grey')
        b.door(s*2.2, 1.05, -11.58, 'z-', .7, 1.6)
        # the long rangefinder's ears abaft, rounded, their shuttered windows
        e = lambda x, o=0.0: [(s*x, 1.85+(.78-o)*math.sin(t)*(1 if abs(math.sin(t)) < .99 else 1), -8.1+(1.25-o)*math.cos(t)) for t in [2*pi*k/24 for k in range(24)]]
        b.loft([e(5.0), e(6.9), e(7.55, .05), e(7.72, .2)], 'grey', caps=True); [b.tube(e(x, -.01), .03, 5, 'grey', closed=True) for x in (6.1, 6.9)]; b.box(.9, .78, .14, s*7.1, 1.85, -6.86, .03, 'grey'); b.cube(.62, .5, .03, s*7.1, 1.85, -6.78, 'black')
        # roof: joints, vents, periscope hoods, hatches, eyes for lifting
        for z in (1.2, -1.9, -5.0, -7.9): b.beam((0, roof(z)+.055, z), (s*(lerp(5.85, 5.3, max(0, -z-3)/5.3)-.1), roof(z)+.012, z), .17, .03, 'grey')
        for x in (1.5, 3.4): b.beam((s*x, roof(3.0)+.05, 3.1), (s*x, roof(-1)+.04, -1), .15, .026, 'grey'); b.beam((s*x, roof(-1)+.04, -1), (s*x*.95, roof(-8)+.04, -8.4), .15, .026, 'grey')
        b.loft([[(s*(2.4+a), roof(1.6)+.02, 1.6+c) for a, c in ((-.5, -.7), (.5, -.7), (.5, .7), (-.5, .7))], [(s*(2.4+a), roof(1.6)+.42, 1.6+c) for a, c in ((-.34, -.6), (.34, -.6), (.34, .3), (-.34, .3))]], 'grey', caps=True); b.cube(.5, .16, .03, s*2.4, roof(1.6)+.26, 2.12, 'glass')
        for x, z in ((4.3, -4.0), (1.6, -6.4)): y = roof(z); b.box(.95, .14, .95, s*x, y+.08, z, .04, 'grey'); b.cyl(.03, .6, s*x, y+.15, z-.5, 'x', 8, .005, 'dark'); b.handwheel(.14, s*x, y+.24, z, ax='y', mat='dark', knob=False)
        for x, z in ((3.9, 2.6), (4.9, -6.8), (2.9, -9.9), (.9, .2)): y = roof(z); b.ring(.1, .024, s*x, y+.1, z, 'x', 14, 5, 'rail')
        for x, z in ((3.0, -7.2),): y = roof(z); b.lathe([(.26, 0), (.26, .24), (.36, .28), (.36, .4), (.24, .5), (0, .52)], s*x, y, z, 'y', 20, 'grey')
    return ty, tz


def quad380b(b, g):
    """No.2: two tubs for pairs of Oerlikons stood on her roof's after corners, as the picture has them."""
    r = quad380(b, g)
    for s in (1, -1):
        o = [(s*x, z) for x, z in ((2.3, -11.9), (6.3, -11.5), (7.3, -10.4), (7.3, -7.4), (6.2, -6.6), (2.3, -6.6), (1.7, -7.4), (1.7, -11.2))]; o = o if s > 0 else o[::-1]
        b.prism(o, TUB-.14, TUB, 'grey'); b.loft([[(x, TUB-.14, z) for x, z in o], [(s*4.4+(x-s*4.4)*.8, 3.5, -9.1+(z+9.1)*.86) for x, z in o]], 'grey', caps=False); b.wall(o, TUB-.1, TUB+1.05, .035, closed=True); b.tube([(x, TUB+1.05, z) for x, z in o], .035, 6, 'grey', closed=True)
        for i in range(8):
            a, c = o[i], o[(i+1) % 8]; n = max(1, round(math.dist(a, c)/.9))
            for k in range(n): t = (k+.5)/n; b.beam((lerp(a[0], c[0], t), TUB, lerp(a[1], c[1], t)), (lerp(a[0], c[0], t), TUB+1.0, lerp(a[1], c[1], t)), .06, .05, 'grey')
        b.box(3.6, .55, .42, s*4.4, TUB+.5, -7.0, .03, 'grey')
    return r
TUB = 4.3


# ---- the 152 mm triple ----------------------------------------------------------------------------------------------------------------------------------------
def triple152(b, g, rf=True):
    ty, tz = 1.68, 1.35; y0 = .16; GX_ = (-1.85, 0, 1.85)
    lo = [(2.75, 3.1), (3.5, 2.3), (3.72, .4), (3.72, -2.2), (3.3, -4.6), (2.2, -5.1)]; hi = [(2.6, 1.25), (3.1, .95), (3.3, .1), (3.3, -2.2), (2.95, -4.3), (2.0, -4.8)]; roof = table([(-5.1, 2.75), (-2.5, 3.12), (0, 3.2), (1.3, 3.02)])
    W = house_(b, lo, hi, y0, roof, .024); b.lathe([(0, -.3), (2.95, -.3), (2.95, .02), (2.82, .06), (2.82, .17), (0, .17)], ax='y', seg=60, mat='grey'); b.lathe([(2.96, -.22), (2.99, -.16), (2.96, -.1)], ax='y', seg=60, mat='dark')
    F = lambda x, v, o=0.0: (x, lerp(y0, roof(1.25), v)+o*.54, lerp(3.1, 1.25, v)+o*.84); b.add([F(-2.75, 0), F(2.75, 0), F(2.6, 1), F(-2.6, 1)], [(0, 1, 2, 3)], 'grey')
    for x in GX_:                                                                        # the deep slot of each gun, cut on up into her roof, its cheeks, its shield that lifts with the gun
        w = .46; b.add([F(x-w, .05, .012), F(x+w, .05, .012), F(x+w, 1, .012), F(x-w, 1, .012)], [(0, 1, 2, 3)], 'black'); b.add([(x-w, roof(1.25)+.03, 1.3), (x+w, roof(1.25)+.03, 1.3), (x+w, roof(-.1)+.05, -.1), (x-w, roof(-.1)+.05, -.1)], [(0, 1, 2, 3)], 'black')
        for q in (-1, 1): b.beam(F(x+q*(w+.06), .04, .06), F(x+q*(w+.06), 1, .06), .12, .16, 'grey'); b.beam((x+q*(w+.06), roof(1.25)+.05, 1.3), (x+q*(w+.06), roof(-.15)+.08, -.2), .12, .16, 'grey')
        b.beam((x-w-.1, roof(-.2)+.08, -.2), (x+w+.1, roof(-.2)+.08, -.2), .16, .12, 'grey')
        V = [(x+e*(w-.02), ty+1.08*math.sin(a), tz+1.08*math.cos(a)) for a in [lerp(-.5, 1.4, i/12) for i in range(13)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(12)], 'grey')
        for a in (.3, .62, .94): g.beam((x-w+.02, ty+1.1*math.sin(a), tz+1.1*math.cos(a)), (x+w-.02, ty+1.1*math.sin(a), tz+1.1*math.cos(a)), .06, .03, 'grey')
        g.lathe([(0, 1.3), (.3, 1.3), (.3, 1.95), (.25, 2.05), (.235, 3.4), (.2, 3.5), (.17, 5.2), (.13, 6.75), (.13, 6.85), (.15, 6.93), (.15, 6.97), (.14, 6.97), (.08, 6.97), (.076, 6.8), (.076, 6.2), (0, 6.2)], x, ty, tz, 'z', 26, 'smooth'); [g.ring(r, .014, x, ty, tz+z, 'z', 22, 4, 'grey') for z, r in ((2.05, .262), (3.5, .212))]
    for i, t in ((1, .5), (2, .25), (2, .75), (3, .5)): both(b, W(i, t, .5, .005), lambda q: (q.cube(.12, 2.5, .02, 0, 0, 0, 'grey'), [q.lathe([(.017, 0), (0, .015)], e, v, .008, 'z', 5, 'grey') for v in [-1.2+.24*k for k in range(11)] for e in (-.04, .04)]))
    both(b, W(1, .3, .62), lambda q: (q.box(.56, .4, .18, 0, 0, .06, .04, 'grey'), q.cube(.36, .2, .02, 0, 0, .155, 'glass'), q.cube(.6, .04, .28, 0, .22, .1, 'grey')))
    both(b, W(2, .55, .5), lambda q: [q.tube([(-.19, v, 0), (-.19, v, .13), (.19, v, .13), (.19, v, 0)], .014, 4, 'rail') for v in [-1.15+.33*k for k in range(8)]])
    for s in (1, -1):
        b.door(s*1.1, .3, -5.02, 'z-', .62, 1.5)
        for x, z in ((2.4, -1.2), (1.5, -3.6)): y = roof(z); b.box(.72, .1, .72, s*x, y+.05, z, .03, 'grey'); b.handwheel(.11, s*x, y+.16, z, ax='y', mat='dark', knob=False)
        for z in (-.9, -2.7): b.beam((0, roof(z)+.04, z), (s*3.2, roof(z)+.01, z), .13, .024, 'grey')
        b.lathe([(.2, 0), (.2, .2), (.28, .24), (.28, .33), (.18, .4), (0, .42)], s*2.5, roof(-3)-.02, -3.0, 'y', 18, 'grey'); b.ring(.08, .018, s*2.9, roof(.4)+.06, .4, 'x', 12, 5, 'rail')
    if rf:                                                                               # the eight-metre rangefinder across her roof, its head amidships
        y, z = 3.95, -3.35; b.lathe([(0, -4.1), (.27, -4.1), (.33, -4.0), (.33, -3.35), (.24, -3.25), (.21, -1.2), (.21, 1.2), (.24, 3.25), (.33, 3.35), (.33, 4.0), (.27, 4.1), (0, 4.1)], 0, y, z, 'x', 24, 'grey')
        b.loft([[(a*.95, roof(z)-.05, z+c*.95) for a, c in ((-1, -.8), (1, -.8), (1, .8), (-1, .8))], [(a*.85, y+.1, z+c*.7) for a, c in ((-1, -.8), (1, -.8), (1, .8), (-1, .8))], [(a*.7, y+.72, z+c*.45) for a, c in ((-1, -.8), (1, -.8), (1, .8), (-1, .8))]], 'grey', caps=True)
        for x in (-.42, .42): b.box(.5, .34, .5, x, y+.72, z+.1, .04, 'grey'); b.cube(.36, .2, .02, x, y+.72, z+.36, 'black')
        for x in (-2.3, 2.3): b.side([(z-.3, roof(z)-.05), (z+.3, roof(z)-.05), (z+.16, y), (z-.16, y)], .12, x, mat='grey')
        for q in (-1, 1): b.cube(.4, .26, .03, q*3.68, y, z+.32, 'glass'); b.cube(.5, .05, .2, q*3.68, y+.2, z+.3, 'grey')
    return ty, tz


def triple152t(b, g):
    """The raised one on her middle: two round tubs with a single Oerlikon each in the rangefinder's place."""
    r = triple152(b, g, False)
    for s in (1, -1):
        x, z, R = s*2.1, -3.5, 1.72; b.lathe([(.9, 2.7), (1.5, 3.2), (R, 3.42), (R, 4.36), (R-.05, 4.38), (R-.05, 3.5), (0, 3.5)], x, 0, z, 'y', 40, 'grey'); b.ring(R-.02, .035, x, 4.37, z, 'y', 40, 5, 'grey'); [b.ring(R+.005, .018, x, v, z, 'y', 40, 4, 'grey') for v in (3.5, 3.9)]
    return r


# ---- the 100 mm twin in its box ---------------------------------------------------------------------------------------------------------------------------------
def twin100b(b, g):
    """A box of thin plate with its front bent back in flats and split by three tall shutters, two slots for the guns."""
    ty, tz = 1.62, .1; W = 1.72; y0 = .2; pr = [(1.55, y0), (1.72, 1.15), (1.3, 2.1), (.45, 2.72), (-1.3, 2.78), (-1.75, 2.5), (-1.75, y0)]
    b.lathe([(0, 0), (1.55, 0), (1.55, .1), (1.4, .16), (1.4, .22), (0, .22)], ax='y', seg=44, mat='grey'); b.bolts(24, 1.48, 0, .1, 0, r=.022)
    b.loft([[(x, y, z) for z, y in pr] for x in (-W, W)], 'grey', caps=True)
    for q in (-1, 1): b.tube([(q*W, y, z) for z, y in pr], .028, 5, 'grey', closed=True); b.door(q*(W+.0), .32, -.95, 'x+' if q > 0 else 'x-', .6, 1.5); [b.tube([(q*W, v, .1), (q*(W+.12), v, .1), (q*(W+.12), v, .42), (q*W, v, .42)], .013, 4, 'rail') for v in [.55+.33*k for k in range(6)]]; b.tube([(q*W, 1.6, 1.2), (q*(W+.1), 1.6, 1.1), (q*(W+.1), 1.6, .6), (q*W, 1.6, .55)], .015, 5, 'rail')
    face = pr[1:4]; A = lambda t: (lambda u, i: (lerp(pr[i][0], pr[i+1][0], u), lerp(pr[i][1], pr[i+1][1], u)))(*((t*3) % 1 if t < 1 else 1.0, min(2, int(t*3))))
    for x in (-.62, .62):                                                               # the guns' slots and the curved shutters beside them
        b.add([(x+e*.3, y+.01, z+.02) for z, y in [A(k/12) for k in range(1, 12)] for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(10)], 'black')
        for e in (-.36, .36): b.tube([(x+e, y+.02, z+.02) for z, y in [A(k/12) for k in range(13)]], .05, 6, 'grey')
    for x in (-1.3, 0, 1.3): b.tube([(x, y+.01, z+.015) for z, y in [A(k/12) for k in range(13)]], .022, 5, 'grey')
    b.box(.8, .1, .8, -.8, 2.8, -.7, .03, 'grey'); b.box(.8, .1, .8, .8, 2.8, -.7, .03, 'grey'); b.cube(2.7, 1.9, .03, 0, 1.35, -1.76, 'black'); [b.cyl(.2, .8, x, 1.62, -1.5, 'z', 14, .03, 'dark') for x in (-.62, .62)]; [b.beam((x, .4, -1.74), (x, 2.2, -1.74), .05, .06, 'brass') for x in (-1.2, -.25, .25, 1.2)]; [b.beam((-1.2, v, -1.75), (1.2, v, -1.75), .05, .05, 'brass') for v in (.9, 2.0)]; [b.handwheel(.2, x, 1.2, -1.85, ax='z', mat='dark', knob=False) for x in (-1.0, 0, 1.0)]; b.lathe([(.2, 0), (.2, .22), (.28, .26), (.28, .36), (0, .42)], 0, 2.76, -1.3, 'y', 18, 'grey')
    for q in (-1, 1): b.box(.34, .28, .1, q*1.2, 1.75, 1.5, .03, 'grey', RX(-.4)); b.cube(.2, .12, .03, q*1.2, 1.79, 1.56, 'glass', RX(-.4))
    for x in (-.62, .62):
        g.box(.5, .44, 1.1, x, ty, tz+.9, .04, 'dark'); V = [(x+e*.27, ty+1.4*math.sin(a), tz+1.4*math.cos(a)) for a in [lerp(-.5, .42, i/10) for i in range(11)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(10)], 'grey')
        g.lathe([(0, .8), (.17, .8), (.17, 1.9), (.145, 1.95), (.14, 2.7), (.115, 2.8), (.085, 4.3), (.085, 4.36), (.1, 4.42), (.1, 4.5), (.052, 4.5), (.05, 4.3), (0, 4.3)], x, ty, tz, 'z', 20, 'smooth'); g.cyl(.07, 1.2, x, ty+.27, tz+1.3, 'z', 12, .01, 'grey')
    return ty, tz


KINDS = {'q380': (quad380, 4), 'q380b': (quad380b, 4), 't152f': (triple152, 3), 't152ft': (triple152t, 3), 's100b': (twin100b, 2)}
