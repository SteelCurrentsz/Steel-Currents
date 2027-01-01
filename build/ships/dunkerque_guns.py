"""Steel Currents: Naval Battles. The Dunkerque's own guns: the 330 mm quadruple turret, the 130 mm quadruple and twin. Shapes off the
owner's pictures of her (1 Jan 2027) and published sizes. The ship kit's rule: foot at the origin, laid along +Z, what trains in `b`,
what elevates about (0, ty, tz) in `g`. Nothing inside is drawn. Every plate is flat where the picture has it flat."""
from marine import *
from richelieu_guns import wall_at, both


def box_(b, lo, hi, tp, y0, y1, roof, bead=.03):
    """A gunhouse of flat plate: walls from y0 up to y1, a sloped plate in to the roof's edge, the roof a little higher along its middle."""
    A, B_, D_ = mirror(lo), mirror(hi), mirror(tp); n = len(A); m = n//2
    b.loft([[(x, y0, z) for x, z in A], [(x, y1(z), z) for x, z in B_]], 'grey', caps=False); b.loft([[(x, y1(z), z) for x, z in B_], [(x, roof(z), z) for x, z in D_]], 'grey', caps=False)
    b.add([(x, roof(z), z) for x, z in D_]+[(0, roof(z)+.05, z) for x, z in D_[:m]], [(i, i+1, n+i+1, n+i) for i in range(m-1)]+[(n-1-i, n+i, n+i+1, n-2-i) for i in range(m-1)], 'grey'); b.add([(x, y0, z) for x, z in A], [tuple(range(n))], 'grey')
    b.tube([(x, roof(z), z) for x, z in D_], bead, 5, 'grey', closed=True); b.tube([(x, y1(z), z) for x, z in B_], bead, 5, 'grey', closed=True); b.tube([(x*1.001, y0+.04, z*1.001) for x, z in A], bead, 5, 'grey', closed=True)
    return lambda i, t, v, off=0.0: wall_at(lo, hi, y0, y1, i, t, v, off)


# ---- the 330 mm quadruple -------------------------------------------------------------------------------------------------------------------------------------
GX = (-2.98, -1.28, 1.28, 2.98)
def quad330(b, g):
    ty, tz = 1.75, 2.0; y0 = .82
    lo = [(4.05, 5.0), (4.95, 4.35), (5.3, 1.8), (5.35, -3.4), (5.0, -7.6), (3.9, -9.7), (1.9, -10.1)]; hi = [(3.95, 4.15), (4.75, 3.7), (5.15, 1.5), (5.2, -3.4), (4.85, -7.5), (3.8, -9.5), (1.8, -9.9)]
    tp = [(3.75, 3.1), (4.0, 2.95), (4.2, 1.2), (4.2, -3.4), (3.95, -7.1), (3.3, -8.8), (1.7, -9.3)]; roof = table([(-9.4, 3.3), (-7.0, 3.52), (-3.0, 3.72), (1.0, 3.68), (3.2, 3.4)]); y1 = table([(-10, 2.5), (-4, 2.78), (1.5, 2.72), (4.2, 2.3)])
    W = box_(b, lo, hi, tp, y0, y1, roof, .032); b.lathe([(0, -.5), (5.15, -.5), (5.15, .6), (4.95, .66), (4.95, .84), (0, .84)], ax='y', seg=84, mat='grey'); b.bolts(54, 5.05, 0, .63, 0, r=.032)
    # her face: one broad sloped plate, a slot for each gun running up over the roof's edge, a mitred frame round each, the torn-looking black of the blast screens
    F = lambda x, v, o=0.0: (x, lerp(y0, roof(3.1), v)+o*.55, lerp(5.0, 3.1, v)+o*.83); b.add([F(-4.05, 0), F(4.05, 0), F(3.75, 1), F(-3.75, 1)], [(0, 1, 2, 3)], 'grey')
    for x in GX:
        w = .62; b.add([F(x-w, .1, .02), F(x+w, .1, .02), F(x+w, 1, .02), F(x-w, 1, .02)], [(0, 1, 2, 3)], 'black'); b.add([(x-w, roof(3.1)+.05, 3.14), (x+w, roof(3.1)+.05, 3.14), (x+w*.95, roof(1.9)+.06, 1.9), (x+w*.4, roof(1.35)+.065, 1.35), (x, roof(1.7)+.06, 1.7), (x-w*.4, roof(1.35)+.065, 1.35), (x-w*.95, roof(1.9)+.06, 1.9)], [tuple(range(7))], 'slate')
        for q in (-1, 1): b.beam(F(x+q*(w+.05), .06, .1), F(x+q*(w+.05), 1.02, .1), .1, .3, 'grey'); b.beam(F(x+q*(w+.13), .12, .05), F(x+q*(w+.13), .96, .05), .05, .12, 'grey')
        for v in (.3, .52, .74): b.beam(F(x-w, v, .05), F(x+w, v, .05), .05, .05, 'dark')
        b.beam(F(x-w-.08, 1.0, .1), F(x+w+.08, 1.0, .1), .09, .2, 'grey')
        g.lathe([(0, 1.1), (.52, 1.1), (.54, 2.2), (.5, 2.4), (.5, 3.3), (.47, 3.36), (.47, 5.5), (.5, 5.53), (.5, 5.7), (.42, 5.74), (.4, 7.6), (.34, 9.6), (.29, 11.6), (.27, 11.62)], x, ty, tz, 'z', 34, 'smooth'); g.lathe([(.27, 11.62), (.255, 12.85), (.275, 12.95), (.275, 13.1), (.255, 13.18), (.17, 13.18), (.165, 12.9), (.165, 11.9), (0, 11.9)], x, ty, tz, 'z', 34, 'black')
        for z, r in ((3.4, .485), (5.62, .515), (7.6, .405)): g.ring(r, .022, x, ty, tz+z, 'z', 28, 5, 'grey')
        g.lathe([(.56, 1.9), (.62, 2.0), (.6, 2.5), (.53, 2.6)], x, ty, tz, 'z', 28, 'slate')
    # the seams of her roof and walls, each with its bolts; sights' hoods with their round windows, one over each joint
    for z in (.9, -1.7, -4.3, -6.7): b.beam((0, roof(z)+.05, z), (4.15, roof(z)+.01, z), .13, .026, 'grey'); b.beam((0, roof(z)+.05, z), (-4.15, roof(z)+.01, z), .13, .026, 'grey')
    for x in (-2.15, 0, 2.15): b.beam((x, roof(1.2)+.05, 1.2), (x, roof(-8.4)+.04, -8.4), .1, .024, 'grey')
    for i, t in ((1, .5), (2, .3), (2, .7), (3, .4), (4, .5)): both(b, W(i, t, .5, .006), lambda q: (q.cube(.14, 1.8, .022, 0, 0, 0, 'grey'), [q.lathe([(.02, 0), (0, .018)], e, v, .01, 'z', 5, 'grey') for v in [-.8+.2*k for k in range(9)] for e in (-.045, .045)]))
    for i, t in ((1, .4), (2, .1), (2, .55), (3, .2)): both(b, W(i, t, .98), lambda q: (q.lathe([(.2, -.1), (.2, .22), (.14, .26), (.14, .2), (0, .2)], 0, 0, 0, 'z', 18, 'grey'), q.lathe([(.13, .21), (0, .212)], 0, 0, 0, 'z', 16, 'dark'), q.cube(.5, .05, .26, 0, .24, .08, 'grey')))
    def rungs(q): [q.tube([(-.18, v, 0), (-.18, v, .13), (.18, v, .13), (.18, v, 0)], .014, 4, 'rail') for v in [-.85+.32*k for k in range(6)]]
    both(b, W(3, .75, .5), rungs); both(b, W(4, .75, .5), rungs)
    for s in (1, -1):
        # the walk round her foot with its rail, a light gun on it, the blocks of its fairleads
        q = [(s*5.0, 4.5), (s*5.95, 2.9), (s*6.05, 1.0), (s*5.95, -1.6), (s*5.35, -2.6)]; b.prism([(s*4.6, 4.5)]+q+[(s*4.6, -2.8)] if s < 0 else [(s*4.6, -2.8)]+q[::-1]+[(s*4.6, 4.5)], y0-.1, y0-.02, 'grey'); b.rail([(x, y0-.02, z) for x, z in q[1:4]], .62, 2, .7)
        for z, x in ((3.6, 5.55), (-2.2, 5.7)): b.loft([[(s*(x+a), y0-.75+e, z+c) for a, c in ((-.1, -.24), (.16, -.24), (.16, .24), (-.1, .24))] for e in (0, .2, 1.1, 1.3)], 'grey', caps=True); [b.cyl(.11, .1, s*(x+.18), y0-.5+e, z, 'x', 12, .01, 'dark') for e in (.15, .75)]
        z = .6; b.lathe([(.26, 0), (.18, .08), (.13, .5), (.18, .55), (0, .58)], s*5.66, y0, z, 'y', 14, 'grey'); b.box(.2, .24, .9, s*5.66, y0+.72, z-.1, .03, 'dark'); [b.lathe([(0, 0), (.055, 0), (.045, .7), (.03, 1.35), (.05, 1.4), (.05, 1.5), (0, 1.5)], s*5.66+e, y0+.76, z+.3, 'z', 10, 'dark') for e in (-.08, .08)]; b.box(.5, .4, .05, s*5.66, y0+.78, z+.35, .02, 'grey')
        # the long rangefinder's ears right aft: rounded boxes with a big round port in the end
        e = lambda x, o=0.0: [(s*x, 1.95+(.82-o)*min(1, max(-1, 1.25*math.sin(t))), -6.85+(1.35-o)*min(1, max(-1, 1.2*math.cos(t)))) for t in [2*pi*k/32 for k in range(32)]]
        b.loft([e(4.5), e(5.9), e(6.25, .08), e(6.4, .24)], 'grey', caps=True); b.tube(e(5.0, -.01), .03, 5, 'grey', closed=True); b.lathe([(.56, 0), (.56, .05), (.5, .08), (0, .08)], s*6.38, 1.95, -6.85, 'x' if s > 0 else '-x', 26, 'grey'); b.cube(.06, .1, .8, s*6.48, 1.95, -6.85, 'grey'); b.cube(.9, .9, .03, s*5.5, 1.95, -5.48, 'black'); b.tube([(s*5.0, 1.45, -5.44), (s*5.98, 1.45, -5.44), (s*5.98, 2.42, -5.44), (s*5.0, 2.42, -5.44)], .05, 5, 'grey', closed=True)
        b.door(s*1.0, 1.0, -10.02, 'z-', .7, 1.45); b.loft([[(s*(2.8+a), roof(-7.9)+.01, -7.9+c) for a, c in ((-.75, -.3), (.75, -.3), (.6, .35), (-.6, .35))], [(s*(2.8+a), roof(-7.9)+.34, -7.9+c) for a, c in ((-.55, -.25), (.55, -.25), (.45, .15), (-.45, .15))]], 'grey', caps=True) if s > 0 else None
        for k in (-.4, 0, .4): s > 0 and b.cube(.26, .16, .03, 2.8+k, roof(-7.9)+.2, -7.62, 'black')
        for x, z in ((1.1, -5.5), (3.1, -2.9)): y = roof(z); b.box(.8, .1, .8, s*x, y+.06, z, .03, 'grey'); b.handwheel(.12, s*x, y+.18, z, ax='y', mat='dark', knob=False)
        for x, z in ((3.7, 1.9), (3.5, -6.0), (1.4, -8.6)): b.ring(.09, .022, s*x, roof(z)+.1, z, 'x', 14, 5, 'rail')
    b.lathe([(.3, 0), (.3, .16), (.2, .28), (0, .3)], 0, roof(2.5)+.03, 2.5, 'y', 20, 'grey'); b.box(.34, .62, .34, -3.6, roof(.4)+.36, .4, .04, 'grey'); b.cube(.24, .2, .03, -3.6, roof(.4)+.5, .58, 'glass')
    return ty, tz


# ---- the 130 mm quadruple and twin ---------------------------------------------------------------------------------------------------------------------------
def slot_(b, F, x, w):
    "a pair's tall slot in a sloped face: black, two curved shields of the guns standing in it, its frame"
    b.add([F(x-w, .1, .02), F(x+w, .1, .02), F(x+w, 1.0, .02), F(x-w, 1.0, .02)], [(0, 1, 2, 3)], 'black'); b.tube([F(x-w-.04, .06, .05), F(x+w+.04, .06, .05), F(x+w+.04, 1.0, .05), F(x-w-.04, 1.0, .05)], .055, 6, 'grey', closed=True)


def guns130(g, xs, ty, tz, reach):
    for x in xs:
        V = [(x+e*.21, ty+1.16*math.sin(a), tz+1.16*math.cos(a)) for a in [lerp(-.45, 1.25, i/14) for i in range(15)] for e in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], 'slate'); [g.tube([(x+e*.22, ty+1.17*math.sin(a), tz+1.17*math.cos(a)) for a in [lerp(-.45, 1.25, i/14) for i in range(15)]], .035, 5, 'grey') for e in (-1, 1)]
        L_ = reach-tz; g.lathe([(0, .9), (.21, .9), (.21, 1.5), (.17, 1.56), (.16, 2.3), (.14, 2.36), (.125, 3.2), (.095, L_-.7)], x, ty, tz, 'z', 20, 'smooth'); g.lathe([(.095, L_-.7), (.09, L_-.14), (.11, L_-.1), (.11, L_), (.066, L_), (.064, L_-.3), (0, L_-.3)], x, ty, tz, 'z', 20, 'black'); g.ring(.172, .014, x, ty, tz+1.56, 'z', 18, 4, 'grey')


def rf130(b, y, z, half=3.95):
    "the long rangefinder across a turret's roof, on its pedestal: black rings, black ends"
    b.lathe([(0, -half), (.25, -half), (.3, -half+.08), (.3, -half+.62), (.22, -half+.68), (.2, -1.6), (.2, 1.6), (.22, half-.68), (.3, half-.62), (.3, half-.08), (.25, half), (0, half)], 0, y, z, 'x', 24, 'grey')
    for x in (half-.68, half-.1, half-1.5, 1.7): [b.lathe([(.235 if x < half-1 else .315, -.05), (.235 if x < half-1 else .315, .05)], s*x, y, z, 'x', 20, 'dark') for s in (1, -1)]
    for s in (1, -1): b.cube(.4, .3, .03, s*(half-.36), y, z+.3, 'black'); b.beam((s*.5, y-.75, z-.55), (s*.3, y-.1, z), .09, .09, 'dark'); b.beam((s*.5, y-.75, z+.55), (s*.3, y-.1, z), .09, .09, 'dark'); b.box(.3, .3, .5, s*.62, y+.06, z, .03, 'grey')
    b.lathe([(.72, -.95), (.72, -.72), (.56, -.66), (.44, -.3), (0, -.28)], 0, y, z, 'y', 26, 'grey'); b.box(.62, .66, .84, 0, y+.06, z, .08, 'grey'); b.cube(.2, .34, .2, 0, y+.5, z, 'dark')


def quad130(b, g):
    ty, tz = 1.35, .55; y0 = .18; R = 3.38; k = lambda r, a: (r*math.sin(a), -r*math.cos(a)-.15)
    lo = [(1.95, 3.1), (2.95, 2.1), (3.32, .7)]+[k(R, a) for a in (1.5, 1.15, .78, .4)]+[(.02, -R-.15)]; hi = [(1.95, 2.35), (2.9, 1.75), (3.28, .6)]+[k(R-.04, a) for a in (1.5, 1.15, .78, .4)]+[(.02, -R-.11)]; tp = [(1.9, 1.35), (2.55, 1.0), (2.95, .35)]+[k(R-.42, a) for a in (1.5, 1.15, .78, .4)]+[(.02, -R+.27)]
    roof = table([(-3.4, 2.78), (-1, 2.95), (1.4, 2.86)]); y1 = table([(-3.6, 2.42), (.6, 2.44), (1.8, 2.05), (2.4, 1.6)]); W = box_(b, lo, hi, tp, y0, y1, roof, .024)
    b.lathe([(0, -.3), (3.52, -.3), (3.52, .02), (3.4, .08), (3.4, .19), (0, .19)], ax='y', seg=72, mat='grey'); b.lathe([(3.53, -.2), (3.56, -.14), (3.53, -.08)], ax='y', seg=72, mat='dark'); b.bolts(44, 3.46, 0, .05, 0, r=.02)
    F = lambda x, v, o=0.0: (x, lerp(y0, roof(1.35), v)+o*.55, lerp(3.1, 1.35, v)+o*.83); b.add([F(-1.95, 0), F(1.95, 0), F(1.9, 1), F(-1.9, 1)], [(0, 1, 2, 3)], 'grey')
    for x in (-1.22, 1.22): slot_(b, F, x, .58); b.add([(x+e*.58, roof(z)+.06, z) for z in (1.36, .25) for e in (-1, 1)], [(0, 1, 3, 2)], 'slate'); [b.beam((x+e*.62, roof(1.4)+.06, 1.42), (x+e*.62, roof(.2)+.07, .2), .08, .1, 'grey') for e in (-1, 1)]; b.tube([(x+.5*math.cos(t), *F(0, .22+.2*math.sin(t), .2)[1:]) for t in [pi+pi*q/12 for q in range(13)]], .07, 7, 'grey')
    b.add([F(-.34, .2, .03), F(.34, .2, .03), F(.3, .42, .03), F(-.3, .42, .03)], [(0, 1, 2, 3)], 'black'); b.box(.5, .1, .14, *F(0, .66, .08), .02, 'dark', RX(-.99)); b.cube(.46, .05, .2, *F(0, .46, .1), 'grey')
    guns130(g, (-1.5, -.94, .94, 1.5), ty, tz, 6.52)
    for z in (.1, -1.9): b.beam((-3.0, roof(z)+.01, z), (0, roof(z)+.05, z), .1, .02, 'grey'); b.beam((3.0, roof(z)+.01, z), (0, roof(z)+.05, z), .1, .02, 'grey')
    b.beam((0, roof(1.3)+.05, 1.3), (0, roof(-3)+.05, -3.0), .1, .02, 'grey')
    for i in (1, 2, 3, 4, 5): both(b, W(i, .5, .5, .004), lambda q: (q.cube(.09, 2.1, .018, 0, 0, 0, 'grey'), [q.lathe([(.016, 0), (0, .014)], e, v, .008, 'z', 5, 'grey') for v in [-.9+.2*n for n in range(10)] for e in (-.03, .03)]))
    both(b, W(1, .5, .42, .01), lambda q: (q.box(.66, 1.3, .07, 0, -.1, .02, .05, 'grey'), q.port(0, .2, .06, 'z+', .1))); both(b, W(2, .6, .5), lambda q: q.cyl(.16, .3, 0, .2, .12, 'z', 14, .03, 'grey')); both(b, W(4, .5, .62), lambda q: q.lathe([(.22, 0), (.22, .1), (.16, .14), (0, .14)], 0, 0, 0, 'z', 18, 'grey'))
    for a in (.62, 1.0, 1.35):
        for s in (1, -1): x, z = k(R, a); b.push(T(s*x, 0, z) @ RY(pi-s*a)); b.box(.56, .8, .06, 0, 1.35, .02, .04, 'grey'); b.cyl(.1, .12, 0, 1.95, .06, 'z', 12, .02, 'dark'); b.cyl(.1, .16, 0, .7, .06, 'z', 12, .02, 'dark'); b.pop()
    for s in (1, -1): x, z = k(R, .25); b.push(T(s*x, 0, z) @ RY(pi-s*.25)); b.door(0, .32, 0, 'z+', .58, 1.5); b.pop(); b.box(.6, .1, .6, s*1.7, roof(-1)+.06, -1.0, .03, 'grey'); b.handwheel(.1, s*1.7, roof(-1)+.16, -1.0, ax='y', mat='dark', knob=False)
    rf130(b, 3.62, -.95); return ty, tz


def twin130(b, g):
    ty, tz = 1.62, .35; y0 = .55
    lo = [(.95, 2.6), (2.05, 1.85), (2.42, .6), (2.42, -.9), (1.9, -2.15), (.9, -2.65)]; hi = [(.95, 1.85), (1.98, 1.35), (2.36, .5), (2.36, -.9), (1.85, -2.1), (.88, -2.6)]; tp = [(.92, .75), (1.8, .6), (2.2, .1), (2.2, -.85), (1.72, -1.95), (.8, -2.42)]
    roof = table([(-2, 2.95), (-.8, 3.12), (.8, 3.02)]); y1 = table([(-2.7, 2.62), (.5, 2.7), (1.3, 2.2), (1.9, 1.7)]); W = box_(b, lo, hi, tp, y0, y1, roof, .022)
    b.lathe([(0, 0), (1.95, 0), (1.95, .3), (1.8, .38), (1.8, .56), (0, .56)], ax='y', seg=52, mat='grey'); b.lathe([(1.96, .1), (1.99, .15), (1.96, .2)], ax='y', seg=52, mat='dark'); b.bolts(28, 1.88, 0, .34, 0, r=.018)
    F = lambda x, v, o=0.0: (x, lerp(y0, roof(.75), v)+o*.55, lerp(2.55, .75, v)+o*.83); b.add([F(-.95, 0), F(.95, 0), F(.92, 1), F(-.92, 1)], [(0, 1, 2, 3)], 'grey'); slot_(b, F, 0, .6); b.add([(e*.6, roof(z)+.06, z) for z in (.76, -.3) for e in (-1, 1)], [(0, 1, 3, 2)], 'slate'); [b.beam((e*.64, roof(.8)+.06, .8), (e*.64, roof(-.3)+.07, -.34), .07, .09, 'grey') for e in (-1, 1)]
    b.tube([(.48*math.cos(t), *F(0, .22+.17*math.sin(t), .2)[1:]) for t in [pi+pi*q/12 for q in range(13)]], .06, 7, 'grey'); guns130(g, (-.29, .29), ty, tz, 5.74)
    both(b, W(0, .55, .62, .02), lambda q: (q.box(.62, .78, .1, 0, 0, .03, .05, 'grey'), q.lathe([(.14, .08), (.14, .14), (.1, .15), (0, .15)], 0, .02, 0, 'z', 14, 'dark'), q.tube([(-.26, -.32, .1), (.26, -.32, .1), (.26, .32, .1), (-.26, .32, .1)], .03, 5, 'brass', closed=True)))
    for i, t in ((2, .5), (3, .5)): both(b, W(i, t, .5, .004), lambda q: (q.cube(.08, 1.6, .016, 0, 0, 0, 'grey'), [q.lathe([(.015, 0), (0, .013)], e, v, .007, 'z', 5, 'grey') for v in [-.7+.2*n for n in range(8)] for e in (-.026, .026)]))
    both(b, W(2, .75, .5), lambda q: [q.tube([(-.16, v, 0), (-.16, v, .11), (.16, v, .11), (.16, v, 0)], .012, 4, 'rail') for v in [-.7+.3*n for n in range(6)]])
    for s in (1, -1): b.door(s*.5, .7, -2.42, 'z-', .56, 1.4); b.box(.55, .09, .55, s*.85, roof(-.9)+.05, -.95, .03, 'grey'); b.ring(.07, .016, s*1.3, roof(0)+.06, .1, 'x', 12, 5, 'rail')
    b.loft([[(a, roof(-1.3)+.04, -1.3+c) for a, c in ((-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3))], [(a, roof(-1.3)+.42, -1.3+c) for a, c in ((-.2, -.25), (.2, -.25), (.2, .05), (-.2, .05))]], 'grey', caps=True); b.cube(.26, .16, .03, 0, roof(-1.3)+.27, -1.1, 'black'); b.beam((-1.55, roof(-.4)+.02, -.4), (1.55, roof(-.4)+.02, -.4), .08, .03, 'grey')
    return ty, tz


KINDS = {'q330': (quad330, 4), 'q130': (quad130, 4), 't130d': (twin130, 2)}
