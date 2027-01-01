"""Steel Currents: Naval Battles. The guns of the Soviet heavy cruisers of 1939: the 305 mm triple, the
152 mm and 100 mm twins, the 37 mm quadruple in its round house, the 12.7 mm on its post. None of the
houses was finished for a ship: they are drawn off the design's small general arrangement and its
published sizes. As in soviet.py: foot at the origin, laid along +Z, `b` trains, `g` elevates; outer shapes for a game."""
from soviet import *
from soviet import facet, on_plate, side_, rivets_


def face_(F, H):
    """The face's own frame: across, up its slope, out from it. The slope's length too."""
    (_, y0, z0), (_, y1, z1) = tuple(F[0]), tuple(H[0]); s = math.atan2(z0-z1, y1-y0); return (lambda x, v, o=0.0: (x, y0+v*math.cos(s)+o*math.sin(s), z0-v*math.sin(s)+o*math.cos(s))), math.hypot(z0-z1, y1-y0)


def rung_row(b, at, i, u, t0, t1, w, n):
    for k in range(n): t = lerp(t0, t1, k/(n-1)); b.tube([at(i, u-w, t), at(i, u-w, t, .13), at(i, u+w, t, .13), at(i, u+w, t)], .016, 4, 'rail')


def peep(b, at, i, u, t, w=.5, h=.34):
    """A layer's port under its brow, square on whichever plate it is in."""
    c = Vector(at(i, u, t)); n = Vector(at(i, u, t, 1))-c
    with b.at(T(*c) @ RY(math.atan2(n.x, n.z)) @ RX(-math.asin(max(-1, min(1, n.y))))): b.box(w, h, .12, 0, 0, .03, .025, 'grey'); b.cube(w*.68, h*.45, .03, 0, -.01, .09, 'glass'); b.cube(w*1.2, .04, .2, 0, h*.6, .09, 'grey')


def plate_frames(F, H, q):
    P_ = lambda i, u, t: Matrix.Scale(q, 4, (1, 0, 0)) @ on_plate(F[i], F[i+1], H[i], H[i+1], u, t); return lambda i, u, t, o=0.0: tuple(P_(i, u, t) @ Vector((0, 0, o)))


def hood_(b, x, y, z, r=.36, k=1.0):
    b.lathe([(r, 0), (r, .3*k), (r*.84, .42*k), (0, .48*k)], x, y, z, 'y', 22, 'grey'); b.box(r, .2*k, .16, x, y+.23*k, z+r*.92, .02, 'grey'); b.cube(r*.72, .11*k, .02, x, y+.24*k, z+r*.92+.09, 'glass')


# ---- the 305 mm triple -----------------------------------------------------------------------------------------------------------------
def turret305s(b, g):
    """A broad low house of thick flat plates: its face laid back between two cheeks, three slots, a roof falling a little to
    its back, the long rangefinder across its rear with a hooded arm out of either flank."""
    ty, tz = 1.95, 2.2; GX = (-2.55, 0, 2.55)
    F, H, hi = plates(b, [(4.0, .08, 5.7), (5.75, .08, 3.0), (6.15, .08, -2.6), (5.3, .08, -6.3), (3.0, .08, -7.35)], [(3.5, 3.05, 4.0), (4.95, 3.3, 2.0), (5.3, 3.42, -2.6), (4.6, 3.3, -5.9), (2.6, 3.22, -6.85)], (0, 1.6, -1), .08, .2)
    b.lathe([(0, -.5), (5.1, -.5), (5.1, -.1), (5.35, -.04), (5.35, .05), (5.2, .09), (0, .09)], ax='y', seg=80, mat='grey'); b.ring(5.36, .028, 0, .0, 0, 'y', 80, 5, 'grey'); b.bolts(60, 4.95, 0, .09, 0, r=.03)
    Q, LF = face_(F, H)
    for x in GX: boot(b, Q, x, .82, .42, LF-.16, .62)
    for x in (-1.28, 1.28): b.beam(Q(x, .12, .02), Q(x, LF-.05, .02), .26, .045, 'grey'); [b.tube([Q(x-.15, v, 0), Q(x-.15, v, .13), Q(x+.15, v, .13), Q(x+.15, v, 0)], .017, 4, 'rail') for v in [.45+.34*k for k in range(8)]]
    for v in (.13, LF-.07): [rivets_(b, Q(x-.5, v, .0), Q(x+.5, v, .0), 5, 'z', .026) for x in (-3.0, -1.28, 1.28, 3.0)]
    for q in (-1, 1):
        at = plate_frames(F, H, q); sv = lambda v: (q*v.x, v.y, v.z)
        for i, n in ((0, 12), (1, 22), (2, 16), (3, 9)): o = Vector((.016, 0, 0)); [rivets_(b, sv(F[i].lerp(H[i], t)+o), sv(F[i+1].lerp(H[i+1], t)+o), n, 'x' if q > 0 else '-x', .026) for t in (.05, .95)]
        for i, U in ((0, (.5,)), (1, (.33, .67)), (2, (.45,))): [b.tube([at(i, u, .02, .004), at(i, u, .985, .004)], .018, 4, 'grey') for u in U]
        rung_row(b, at, 1, .16, .1, .93, .04, 9); rung_row(b, at, 2, .8, .1, .93, .055, 9); peep(b, at, 0, .46, .5, .62, .4); peep(b, at, 1, .5, .55, .6, .4)
        for i, a, c in ((1, .24, .95), (2, .06, .7)): b.tube([at(i, a, .74), at(i, a+.01, .74, .11)]+[at(i, lerp(a, c, k/4), .74, .11) for k in range(1, 4)]+[at(i, c-.01, .74, .11), at(i, c, .74)], .018, 5, 'rail')
        # the rangefinder's arm: an armoured box out of her flank, a hooded end with the window forward
        z, y = -4.55, 2.35; b.box(1.5, 1.15, 1.7, q*5.75, y, z, .1, 'grey'); b.lathe([(.56, 0), (.56, .12), (.48, .18), (.48, .62), (0, .62)], q*6.5, y, z, 'x' if q > 0 else '-x', 28, 'grey'); b.box(.9, 1.0, 1.05, q*7.25, y, z, .1, 'grey'); b.box(.62, .55, .14, q*7.25, y, z+.56, .03, 'grey'); b.cube(.46, .38, .03, q*7.25, y, z+.64, 'glass'); b.cube(.74, .05, .24, q*7.25, y+.33, z+.6, 'grey'); b.bolts(10, .5, q*7.7, y, z, 'x' if q > 0 else '-x', r=.022)
        # her roof: the sights' hoods, hatches, vents, the periscopes over her officer's place
        hood_(b, q*3.55, 3.32, 1.2, .46, 1.2); hood_(b, q*1.28, 3.36, 1.0, .4, 1.0)
        for x, z in ((3.2, -1.4), (1.6, -4.9)): b.box(.92, .12, .92, q*x, 3.5, z, .035, 'grey'); b.handwheel(.16, q*x, 3.6, z, ax='y', mat='dark', knob=False); b.cyl(.03, .62, q*x, 3.57, z-.47, 'x', 8, .006, 'dark'); [b.box(.12, .09, .14, q*(x+e*.5), 3.55, z, .012, 'dark') for e in (-1, 1)]
        for x, z in ((4.1, -2.9), (2.9, -5.6)): b.lathe([(.22, 0), (.22, .3), (.34, .34), (.34, .5), (.22, .62), (0, .65)], q*x, 3.36, z, 'y', 20, 'grey')
        b.tube([(q*4.6, 3.38, -.6), (q*4.6, 3.68, -.6), (q*4.65, 3.7, -3.3), (q*4.6, 3.38, -3.3)], .02, 5, 'rail'); b.lathe([(.13, 0), (.13, .07), (.06, .11), (.06, .2), (0, .21)], q*4.55, 3.4, .5, 'y', 12, 'grey')
        b.push(T(q*4.2, .3, -6.86) @ RY(q*(pi-math.atan2(1.05, 2.3)))); b.door(0, 0, .05, 'z+', .7, 1.6); b.pop()
    for z, w in ((2.4, 4.6), (.2, 4.95), (-2.1, 5.1), (-4.0, 4.8)): b.box(2*w, .03, .26, 0, 3.49+.005*(2.4-z)-.03*(z > 1.5), z, .008, 'grey'); [rivets_(b, (-w+.12, 3.508+.005*(2.4-z)-.03*(z > 1.5), z+e), (w-.12, 3.508+.005*(2.4-z)-.03*(z > 1.5), z+e), 25, 'y', .024) for e in (-.08, .08)]
    b.box(1.5, .5, 1.2, 0, 3.66, -5.4, .07, 'grey'); b.cube(.9, .2, .03, 0, 3.74, -4.79, 'glass'); b.cube(1.1, .05, .22, 0, 3.92, -4.72, 'grey')
    for x in (-1.6, 0, 1.6): b.box(1.0, 1.1, .1, x, 1.75, -7.12, .03, 'grey') if x else b.box(1.2, 1.4, .1, 0, 1.6, -7.14, .03, 'grey')
    for x in GX:
        g.lathe([(0, .9), (.6, .9), (.6, 2.3), (.55, 2.42), (.55, 4.6), (.47, 4.72), (.44, 7.2), (.38, 7.32), (.31, 10.6), (.245, 13.9), (.24, 14.55), (.27, 14.72), (.27, 15.0), (.25, 15.08), (.155, 15.08), (.15, 14.8), (.15, 14.0), (0, 14.0)], x, ty, tz, 'z', 28, 'grey'); g.lathe([(.7, .7), (.75, 1.2), (.7, 1.75), (.62, 2.1), (.56, 2.2)], x, ty, tz, 'z', 26, 'dark'); [g.ring(.55, .02, x, ty, tz+z, 'z', 28, 5, 'grey') for z in (2.7, 4.4)]
    return ty, tz


# ---- the twins: one drawing for the 152 mm and for the 100 mm -------------------------------------------------------------------------------
def twin_house(b, g, F0, H0, ty, tz, gx, r, slot, barrel, bag, arm=None, crown=.05):
    F, H, hi = plates(b, F0, H0, (0, 1.2, -.8), crown, .12); yr = max(v.y for v in H)+crown; n = len(F); zf, zb = F[0].z, F[-1].z
    b.lathe([(0, -.3), (r-.16, -.3), (r-.16, -.1), (r, -.05), (r, .03), (r-.12, .07), (0, .07)], ax='y', seg=56, mat='grey'); b.ring(r+.01, .02, 0, -.01, 0, 'y', 56, 5, 'grey'); b.bolts(36, r-.22, 0, .07, 0, r=.024)
    Q, LF = face_(F, H)
    for x in (-gx, gx): boot(b, Q, x, slot, .22, LF-.1, bag)
    b.beam(Q(0, .1, .015), Q(0, LF-.05, .015), .14, .03, 'grey')
    for q in (-1, 1):
        at = plate_frames(F, H, q); sv = lambda v: (q*v.x, v.y, v.z)
        for i in range(n-1): m = max(4, int((F[i+1]-F[i]).length/.3)); o = Vector((.014, 0, 0)); rivets_(b, sv(F[i].lerp(H[i], .06)+o), sv(F[i+1].lerp(H[i+1], .06)+o), m, 'x' if q > 0 else '-x', .02)
        rung_row(b, at, 1, .13, .1, .92, .05, 7); peep(b, at, 0, .5, .5, .46, .32); peep(b, at, 1, .4, .52, .46, .32); b.tube([at(1, .22, .74), at(1, .23, .74, .1), at(1, .9, .74, .1), at(1, .91, .74)], .016, 5, 'rail'); b.tube([at(1, .62, .03, .004), at(1, .62, .98, .004)], .015, 4, 'grey')
        hood_(b, q*H[1].x*.62, yr, H[1].z-.45, .3, .85); x, z = q*H[1].x*.5, lerp(H[1].z, H[2].z, .6); b.box(.72, .1, .72, x, yr+.05, z, .03, 'grey'); b.handwheel(.13, x, yr+.13, z, ax='y', mat='dark', knob=False); b.cyl(.025, .5, x, yr+.11, z-.37, 'x', 8, .005, 'dark')
        b.lathe([(.15, 0), (.15, .2), (.23, .23), (.23, .33), (.14, .41), (0, .43)], q*H[2].x*.72, yr-.03, H[2].z+.35, 'y', 18, 'grey')
        if arm: y, z, x1 = arm; x0 = lerp(F[2].x, H[2].x, .6)-.25; dx = 'x' if q > 0 else '-x'; b.box(.6, .8, 1.0, q*(x0+.2), y, z, .07, 'grey'); b.lathe([(.36, 0), (.36, .08), (.31, .12), (.31, x1-x0-.95), (.37, x1-x0-.9), (.37, x1-x0-.42), (.31, x1-x0-.34), (0, x1-x0-.33)], q*(x0+.4), y, z, dx, 24, 'grey'); b.box(.36, .34, .16, q*(x1-.3), y, z+.33, .03, 'grey'); b.cube(.25, .23, .03, q*(x1-.3), y, z+.42, 'glass')
    for t in (.3, .72): z = lerp(H[0].z, H[-1].z, t); w = min(H[1].x, H[2].x)-.2; b.box(2*w, .025, .18, 0, yr+.012, z, .008, 'grey'); [rivets_(b, (-w+.1, yr+.026, z+e), (w-.1, yr+.026, z+e), int(w*6), 'y', .017) for e in (-.055, .055)]
    b.push(T(0, .22, lerp(F[-1].z, H[-1].z, .3)) @ RY(pi)); b.door(0, 0, .03, 'z+', .64, 1.45); b.pop(); b.box(.6, .28, .55, 0, yr+.12, H[-1].z+.8, .05, 'grey'); b.cube(.38, .12, .03, 0, yr+.17, H[-1].z+1.09, 'glass')
    R, Z = barrel
    for x in (-gx, gx):
        g.lathe([(0, .45), (1.55*R, .45), (1.55*R, 1.35), (1.4*R, 1.45), (1.4*R, .34*Z), (1.22*R, .36*Z), (1.12*R, .52*Z), (R, .54*Z), (.7*R, .93*Z), (.7*R, .955*Z), (.82*R, .965*Z), (.82*R, .99*Z), (.76*R, Z), (.42*R, Z), (.4*R, Z-.15), (.4*R, Z-.5), (0, Z-.5)], x, ty, tz, 'z', 20, 'grey'); g.lathe([(1.9*R, .3), (2.0*R, .75), (1.85*R, 1.1), (1.5*R, 1.3)], x, ty, tz, 'z', 18, 'dark'); g.ring(1.4*R, .014, x, ty, tz+.27*Z, 'z', 20, 5, 'grey')
    return ty, tz


def twin152k(b, g): return twin_house(b, g, [(1.75, .06, 2.75), (2.7, .06, 1.55), (2.85, .06, -2.0), (2.3, .06, -3.35), (1.2, .06, -3.6)], [(1.5, 2.45, 1.7), (2.2, 2.55, .85), (2.3, 2.55, -2.05), (1.85, 2.45, -3.1), (1.0, 2.42, -3.3)], 1.4, 1.1, .78, 2.55, .48, (.205, 7.65), .38, (1.6, -2.5, 4.05))
def twin100k(b, g): return twin_house(b, g, [(1.45, .06, 1.95), (2.15, .06, 1.1), (2.25, .06, -1.5), (1.8, .06, -2.5), (.95, .06, -2.7)], [(1.2, 2.4, 1.1), (1.75, 2.5, .5), (1.85, 2.5, -1.5), (1.45, 2.4, -2.3), (.8, 2.38, -2.5)], 1.55, .35, .62, 2.05, .4, (.14, 5.1), .34, None)


# ---- the 37 mm quadruple in its round house -------------------------------------------------------------------------------------------------
def quad37k(b, g):
    """A drum of light plate open over the guns, its face cut for two pairs one over the other, the layers' hoods either side."""
    ty, tz = 1.35, .25; r = 1.72; n = 48
    b.lathe([(0, -.05), (1.85, -.05), (1.85, .04), (1.72, .09), (0, .09)], ax='y', seg=48, mat='grey'); b.bolts(28, 1.79, 0, .04, 0, r=.018)
    a0 = .42; A = [lerp(a0, 2*pi-a0, i/n) for i in range(n+1)]; top = lambda a: 1.95+.32*max(0, -math.cos(a))
    for R, f in ((r, 1), (r-.035, -1)): V = [(R*math.sin(a), y, R*math.cos(a)) for a in A for y in (.09, top(a))]; q = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)]; b.add(V, q if f > 0 else [t[::-1] for t in q], 'grey')
    b.tube([(r*math.sin(a), top(a), r*math.cos(a)) for a in A], .035, 6, 'grey'); [b.tube([(r*math.sin(a), .09, r*math.cos(a)), (r*math.sin(a), top(a), r*math.cos(a))], .035, 6, 'grey') for a in (a0, 2*pi-a0)]; b.tube([(r*1.006*math.sin(a), 1.0, r*1.006*math.cos(a)) for a in A], .018, 5, 'grey')
    [b.beam((r*1.005*math.sin(a), .12, r*1.005*math.cos(a)), (r*1.005*math.sin(a), top(a)-.05, r*1.005*math.cos(a)), .1, .02, 'grey') for a in A[4::8]]
    for q in (-1, 1):
        # a roof over each layer, his port under a brow, his seat
        o = [(q*(r-.03)*math.sin(a), 1.98+.0*a, (r-.03)*math.cos(a)) for a in [lerp(.46, 1.9, i/9) for i in range(10)]]+[(q*.62, 1.98, -.5), (q*.62, 1.98, 1.35)]; b.prism([(x, z) for x, _, z in o][::(1 if q > 0 else -1)], 1.97, 2.02, 'grey')
        with b.at(T(q*r*math.sin(1.32), 1.5, r*math.cos(1.32)) @ RY(q*1.32)): b.box(.46, .32, .1, 0, 0, .02, .025, 'grey'); b.cube(.32, .15, .03, 0, 0, .075, 'glass'); b.cube(.54, .04, .18, 0, .19, .07, 'grey')
        b.box(.34, .05, .32, q*1.05, .75, -.35, .02, 'dark'); b.box(.32, .3, .04, q*1.05, .95, -.52, .02, 'dark'); b.rod((q*1.05, .09, -.35), (q*1.05, .73, -.35), .04, 8, 'grey'); b.handwheel(.14, q*1.0, 1.1, .3, ax='z', mat='dark', knob=False); b.box(.14, .3, .24, q*1.0, 1.05, .45, .02, 'grey')
        b.beam((q*.52, .09, tz), (q*.52, ty+.1, tz), .1, .42, 'grey'); b.lathe([(.14, 0), (.14, .08), (0, .1)], q*.57, ty, tz, 'x' if q > 0 else '-x', 16, 'grey'); b.push(RY(q*2.0)); b.rungs(0, .2, 1.95, r, 'z+', .34, .32, .1); b.pop(); b.box(.5, .4, .34, q*.75, .3, -1.05, .03, 'grey')
        for y in (-.17, .17): g.lathe([(0, .2), (.08, .2), (.09, .25), (.09, 1.55), (.075, 1.62), (.042, 1.64), (.032, 2.1), (.032, 2.28), (.056, 2.34), (.064, 2.5), (.046, 2.52), (.024, 2.52), (.022, 2.4), (0, 2.4)], q*.22, ty+y, tz, 'z', 14, 'grey'); g.box(.2, .24, 1.1, q*.22, ty+y, tz-.35, .03, 'gun'); g.box(.12, .22, .26, q*.36, ty+y, tz-.35, .02, 'gun')
    g.box(.9, .62, .16, 0, ty, tz+.02, .03, 'grey'); g.box(.86, .7, .05, 0, ty, tz+.5, .015, 'grey')
    return ty, tz


def dshk(b, g):
    ty, tz = 1.3, .05
    b.lathe([(.36, 0), (.36, .05), (.2, .1), (.13, .3), (.1, 1.05), (.16, 1.1), (.16, 1.18), (0, 1.18)], ax='y', seg=22, mat='grey'); b.bolts(8, .3, 0, .05, 0, r=.016); [b.beam((q*.12, 1.1, .05), (q*.12, 1.38, .05), .05, .14, 'grey') for q in (-1, 1)]; b.tube([(-.12, 1.0, -.1), (-.3, .85, -.5), (-.3, 1.0, -.75)], .02, 6, 'grey'); b.tube([(.12, 1.0, -.1), (.3, .85, -.5), (.3, 1.0, -.75)], .02, 6, 'grey')
    g.box(.1, .14, .9, 0, ty, tz-.1, .02, 'gun'); g.lathe([(0, .3), (.045, .3), (.045, .5), (.034, .52), (.034, 1.1), (.022, 1.12), (.018, 1.35), (.04, 1.38), (.045, 1.5), (.03, 1.52), (.012, 1.52), (.012, 1.42), (0, 1.42)], 0, ty, tz, 'z', 12, 'gun'); g.box(.2, .3, .34, .17, ty-.06, tz-.05, .03, 'gun'); [g.tube([(q*.05, ty, tz-.5), (q*.05, ty-.05, tz-.72), (q*.05, ty-.2, tz-.74)], .018, 6, 'dark') for q in (-1, 1)]; g.rod((0, ty+.07, tz+.3), (0, ty+.26, tz+.3), .01, 5, 'dark'); g.ring(.1, .008, 0, ty+.3, tz+.3, 'z', 14, 4, 'dark')
    return ty, tz


KINDS = {**KINDS, 't305s': (turret305s, 3), 's152k': (twin152k, 2), 'd100k': (twin100k, 2), 'q37k': (quad37k, 4), 'mg12s': (dshk, 1)}
