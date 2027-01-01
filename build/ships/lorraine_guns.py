"""Steel Currents: Naval Battles. The Lorraine's own guns as the owner's three pictures of her have them (1 Jan 2027): the 340 mm triple
in its flat-plated house, the 138.6 mm triple in a faceted dome on a tall drum, the 100 mm twin in a shut box, the 57 mm twin in an open-fronted one.
The ship kit's rule: foot at the origin, laid along +Z, what trains in `b`, what elevates about (0, ty, tz) in `g`. Nothing inside is drawn."""
from marine import *
from richelieu_guns import wall_at, both, boot_
import fine as fn


def flat_(b, rings, mat='grey', bead=.022, caps=True):
    "flat plates between outlines given point by point (port half, front to rear): each ring a list of (x, y, z)"
    R = [[(x, y, z) for x, y, z in r]+[(-x, y, z) for x, y, z in reversed(r)] for r in rings]; b.loft(R, mat, caps=caps)
    for r in R: b.tube(r, bead, 5, mat, closed=True)
    n = len(rings[0])
    for k in range(n):                                                               # the welted edge where two plates meet
        for a, c in zip(rings, rings[1:]): [b.rod((s*a[k][0], *a[k][1:]), (s*c[k][0], *c[k][1:]), bead, 5, mat) for s in (1, -1)]


def strap_(q, h, w=.13): q.cube(w, h, .022, 0, 0, 0, 'grey'); [q.lathe([(.019, 0), (0, .017)], e, v, .01, 'z', 5, 'grey') for v in [lerp(-h/2+.1, h/2-.1, k/max(1, round(h/.24))) for k in range(round(h/.24)+1)] for e in (-w*.33, w*.33)]
def rungs_(q, h, w=.19): [q.tube([(-w, v, 0), (-w, v, .13), (w, v, .13), (w, v, 0)], .014, 4, 'rail') for v in [lerp(-h/2, h/2, k/round(h/.33)) for k in range(round(h/.33)+1)]]


# ---- the 340 mm triple ------------------------------------------------------------------------------------------------------------------------------------------
GX = (-2.3, 0, 2.3)
LO = [(3.95, 5.05), (5.15, 1.3), (5.3, -3.2), (4.6, -8.7), (3.2, -9.5)]; HI = [(4.1, 4.15), (5.45, 1.0), (5.5, -3.6), (5.05, -8.2), (3.3, -9.1)]; TP = [(3.4, 3.45), (3.3, 1.0), (3.15, -3.6), (2.95, -8.1), (2.6, -8.95)]
def triple340(b, g):
    ty, tz = 1.95, 2.2; y0 = .9; y1 = table([(-9.2, 3.55), (-6, 3.5), (-3.6, 3.25), (1, 3.02), (4.2, 2.95)]); yr = table([(-9, 3.92), (-4, 3.92), (3.5, 3.76)])
    ring = lambda O, f: [(x, f(z) if callable(f) else f, z) for x, z in O]; flat_(b, [ring(LO, y0), ring(HI, y1)], caps=True); flat_(b, [ring(HI, y1), ring(TP, yr)]); W = lambda i, t, v, off=0.0: wall_at(LO, HI, y0, y1, i, t, v, off)
    b.lathe([(0, -.5), (6.2, -.5), (6.2, .1), (6.05, .18), (6.05, .3), (5.9, .34), (0, .34)], ax='y', seg=96, mat='grey'); b.lathe([(6.06, .3), (6.06, .78), (5.92, .84), (0, .84)], ax='y', seg=96, mat='slate'); b.ring(6.08, .05, 0, .8, 0, 'y', 96, 6, 'grey'); b.bolts(60, 6.1, 0, .2, 0, r=.03)
    F = lambda x, v, o=0.0: (x, lerp(y0, yr(3.4), v)+o*.45, lerp(5.05, 3.45, v)+o*.89); b.add([F(-3.95, 0, .012), F(3.95, 0, .012), F(3.4, 1, .012), F(-3.4, 1, .012)], [(0, 1, 2, 3)], 'black')
    for s in (1, -1): b.loft([[F(s*3.55, .0, .05), F(s*3.95, .0, .05), F(s*3.95, .0, -.15), F(s*3.55, 0, -.15)], [F(s*3.3, 1, .05), F(s*3.42, 1, .05), F(s*3.42, 1, -.15), F(s*3.3, 1, -.15)]], 'grey', caps=True); [b.lathe([(.03, 0), (0, .03)], *F(s*lerp(3.74, 3.36, k/10), k/10, .06), 'z', 6, 'grey') for k in range(11)]
    for x in GX:
        # a tall bag of black canvas, standing over the roof's edge, full at the heel and drawn out on to the barrel
        bw = 1.1; R0 = yr(3.4)+.78; rows = [(R0-.1, 2.75, bw*.8, .22, .1), (R0, 3.15, bw*.9, .3, .1), (R0-.05, 3.6, bw*.97, .42, .12), (R0-.5, 3.95, bw, .55, .2), (3.65, 4.3, bw, .72, .32), (3.1, 4.75, bw, .95, .5), (2.62, 5.3, bw, 1.2, .78), (2.24, 6.0, 1.04, 1.25, 1.08), (2.05, 6.7, .95, 1.06, 1.32), (1.98, 7.4, .82, .86, 1.46), (1.95, 8.1, .68, .7, pi/2), (1.95, 8.55, .6, .6, pi/2)]; boot_(b, x, bw, rows, .5, 34)
        b.loft([[(x+q*bw*.97, y, z) for q, y, z in ((-1, 1.0, 4.9), (1, 1.0, 4.9), (1, 1.55, 5.75), (-1, 1.55, 5.75))], [(x+q*bw*.97, y, z) for q, y, z in ((-1, 3.7, 3.4), (1, 3.7, 3.4), (1, 3.6, 3.95), (-1, 3.6, 3.95))]], 'slate', caps=True); b.ring(.62, .05, x, 1.95, 8.5, 'z', 32, 6, 'white')
        g.lathe([(0, 3.0), (.56, 3.0), (.56, 6.4), (.53, 6.5), (.52, 8.4), (.46, 8.6), (.44, 10.6), (.4, 10.75), (.36, 13.2), (.31, 15.6), (.31, 15.72), (.335, 15.86), (.335, 15.98), (.31, 16.0), (.172, 16.0), (.168, 15.7), (.168, 14.6), (0, 14.6)], x, ty, tz, 'z', 36, 'smooth'); [g.ring(r, .02, x, ty, tz+z, 'z', 30, 5, 'grey') for z, r in ((8.55, .475), (10.7, .42))]
    # straps down the joints of her plates, ladders, sighting ports, the walk round her foot and the light gun on it
    for i, t in ((0, .75), (1, .1), (1, .75), (2, .5), (3, .5)): both(b, W(i, t, .5, .006), lambda q: strap_(q, 2.0))
    both(b, W(1, .36, .5), lambda q: rungs_(q, 2.0)); [both(b, W(i, t, .52), lambda q: (q.lathe([(.34, -.05), (.34, .09), (.27, .13), (0, .13)], 0, 0, 0, 'z', 8, 'grey'), q.box(.4, .34, .2, 0, 0, .14, .06, 'dark'), q.cube(.24, .16, .02, 0, 0, .25, 'black'))) for i, t in ((0, .42),)]
    for s in (1, -1):
        x0, z0, x1, z1 = 4.25, .2, 3.25, -.2; n = 8; [b.tube([(s*lerp(5.35, 3.3, k/n)+0, lerp(y1(0), yr(0), k/n)+.1, -.75+e) for e in (-.19, .19)], .014, 4, 'rail') for k in range(n+1)]; [b.tube([(s*lerp(5.38, 3.3, k/n), lerp(y1(0), yr(0), k/n)+.1, -.75+e) for k in (0, n)], .018, 4, 'rail') for e in (-.19, .19)]
        q = [(s*6.25*math.sin(a), 6.25*math.cos(a)) for a in [lerp(1.0, 2.25, i/14) for i in range(15)]]; w = q+[(s*5.0, q[-1][1]), (s*5.1, q[0][1])]; b.prism(w if s < 0 else w[::-1], .78, .86, 'grey'); b.rail([(x, .86, z) for x, z in q[5:]], .85, 2, .62)
        b.lathe([(.3, 0), (.3, .5), (.2, .6), (0, .62)], s*5.75, .86, 1.5, 'y', 18, 'grey'); b.box(.2, .26, 1.1, s*5.75, 1.62, 1.55, .03, 'grey'); b.lathe([(0, 0), (.05, 0), (.045, .7), (.028, 1.7), (.05, 1.74), (.05, 1.86), (0, 1.86)], s*5.75, 1.66, 2.0, 'z', 12, 'grey'); b.box(.46, .36, .05, s*5.75, 1.7, 2.05, .02, 'grey')
        for z, a in ((4.2, .5), (-6.0, 2.2)): b.push(T(s*5.95*math.sin(a), 0, 5.95*math.cos(a)) @ RY(s*a)); b.cube(.5, .5, .08, 0, .55, .16, 'grey'); b.pop()
        # the rangefinder's ears right aft: a pale collar plate, a dark rounded case, its window forward
        e = lambda x, o=0.0: [(s*x, 2.55+(.86-o)*max(-1, min(1, 1.22*math.sin(t))), -7.35+(1.12-o)*max(-1, min(1, 1.12*math.cos(t)))) for t in [2*pi*k/36 for k in range(36)]]
        b.loft([e(4.6), e(6.45), e(6.8, .06), e(7.0, .18), e(7.08, .4)], 'slate', caps=True); b.tube(e(5.35, -.01), .035, 5, 'grey', closed=True); b.box(1.0, 1.05, .12, s*5.9, 2.55, -6.24, .03, 'grey'); b.cube(.66, .62, .03, s*6.2, 2.55, -6.17, 'black'); b.loft([[(s*4.9, y1(-5.6)-.5, -5.5), (s*5.4, y1(-5.6)-.5, -6.2), (s*4.9, y1(-5.6)-.5, -6.2)], [(s*3.2, yr(-5.6)-.03, -5.5), (s*3.9, yr(-5.6)-.2, -6.2), (s*3.2, yr(-5.6)-.03, -6.2)]], 'grey', caps=True)
        b.door(s*1.2, 1.05, -9.48, 'z-', .7, 1.6)
        for x, z in ((3.0, 2.3), (2.5, -7.9)): b.ring(.1, .022, s*x, yr(z)+.09, z, 'x', 14, 5, 'rail')
        for z in (1.6, -2.2): b.push(T(s*5.1, y1(z)+.16, z)); b.lathe([(.26, 0), (.26, .05), (.17, .09), (.15, .28), (.08, .34), (0, .34)], 0, -.1, 0, 'y', 16, 'grey'); b.box(.18, .12, .18, 0, .2, .05, .02, 'dark'); b.pop()
        x = 1.55; z = 1.9; b.lathe([(.46, 0), (.46, .05), (.33, .1), (.32, .26), (.24, .34), (0, .36)], s*x, yr(z)+.02, z, 'y', 20, 'grey'); b.cube(.3, .11, .02, s*x, yr(z)+.24, z+.33, 'black')
    for z in (1.0, -1.3, -3.6, -5.9): b.beam((-3.25, yr(z)+.012, z), (3.25, yr(z)+.012, z), .12, .024, 'grey')
    for x in (-1.1, 1.1): b.beam((x, yr(3)+.012, 3.1), (x, yr(-8)+.012, -8.5), .09, .022, 'grey')
    b.lathe([(.95, 0), (.95, .07), (.6, .14), (.56, .44), (.4, .56), (0, .58)], 0, yr(-5)+.01, -5.0, 'y', 28, 'grey'); [(b.push(T(0, yr(-5)+.33, -5.0) @ RY(2*pi*k/8)), b.cube(.2, .14, .03, 0, 0, .58, 'black'), b.pop()) for k in range(8)]
    return ty, tz


# ---- the 138.6 mm triple in its dome ---------------------------------------------------------------------------------------------------------------------------
def triple138(b, g):
    ty, tz = 1.35, .7; n = 16; K = lambda r, y, sq=1.0: [(r*math.sin(2*pi*(i+.5)/n), y, -r*math.cos(2*pi*(i+.5)/n)*sq) for i in range(n)]
    b.lathe([(0, -.3), (3.2, -.3), (3.2, .05), (3.28, .08), (3.28, .2), (3.1, .24), (0, .24)], ax='y', seg=72, mat='grey'); b.bolts(40, 3.2, 0, .2, 0, r=.018)
    # the house: eight broad plates up to a knee, as many in to a narrow roof with flat cheeks; the front laid low, a deep slot for the guns
    O = lambda P_: [(x, y, z) for x, y, z in P_]; A = [(1.3, .22, 2.95), (2.35, .22, 1.95), (2.95, .22, .4), (2.9, .22, -1.0), (2.05, .22, -2.3), (.8, .22, -2.9)]; B_ = [(1.3, .92, 2.75), (2.3, 1.0, 1.7), (2.8, 1.35, .3), (2.75, 1.5, -1.0), (1.95, 1.5, -2.2), (.78, 1.45, -2.78)]; D = [(1.12, 2.55, 1.05), (1.5, 2.6, .75), (1.62, 2.72, .1), (1.62, 2.75, -.9), (1.35, 2.6, -1.75), (.7, 2.5, -2.1)]
    flat_(b, [A, B_, D], bead=.02); flat_(b, [D, [(.98, 2.95, .72), (1.38, 3.0, .5), (1.45, 3.05, .0), (1.45, 3.05, -.9), (1.2, 2.95, -1.55), (.62, 2.85, -1.85)]], bead=.02)
    w = .98; f = [(2.86, .55), (2.62, 1.0), (1.02, 2.58), (.72, 2.98), (.1, 3.1)]; V = [(q*w, y+.03, z+.03) for z, y in f for q in (-1, 1)]; b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(f)-1)], 'black')
    for s in (1, -1): b.tube([(s*(w+.06), y+.05, z+.05) for z, y in f], .075, 6, 'grey'); b.loft([[(s*(w+.02), y+.02, z+.02) for z, y in f[1:4]]+[(s*(w+.02), .9, 1.0)], [(s*(w+.16), y+.02, z+.02) for z, y in f[1:4]]+[(s*(w+.16), .9, 1.0)]], 'grey', caps=True)
    V = [(x, ty+1.62*math.sin(a), tz+1.62*math.cos(a)) for a in [lerp(-.3, 1.35, i/16) for i in range(17)] for x in (-w+.05, w-.05)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(16)], 'slate')
    for x in (-.56, 0, .56): g.lathe([(0, .9), (.2, .9), (.2, 2.5), (.17, 2.56), (.16, 3.1)], x, ty, tz, 'z', 20, 'slate'); g.lathe([(.14, 3.1), (.125, 4.6), (.1, 6.6), (.09, 7.3), (.11, 7.36), (.11, 7.46), (.07, 7.46), (.068, 7.1), (0, 7.1)], x, ty, tz, 'z', 20, 'smooth')
    W = lambda k, i, t, v, off=0.0: wall_at([(p[0], p[2]) for p in (A, B_)[k]], [(p[0], p[2]) for p in (B_, D)[k]], (.22, lerp(B_[i][1], B_[i+1][1], t))[k], (lambda z: lerp(B_[i][1], B_[i+1][1], t), lambda z: lerp(D[i][1], D[i+1][1], t))[k], i, t, v, off)
    for k, i, t, v, w_, h in ((0, 1, .5, .5, .5, .7), (0, 2, .5, .5, .6, .8), (0, 3, .5, .5, .62, .9), (1, 1, .5, .55, .6, .7), (1, 2, .5, .5, .5, .6)): both(b, W(k, i, t, v), lambda q: (q.box(w_, h, .07, 0, 0, .02, .03, 'grey'), q.cube(w_*.7, h*.66, .02, 0, 0, .06, 'dark'), q.cyl(.04, .1, w_*.4, 0, .07, 'z', 8, .01, 'grey')))
    both(b, W(1, 3, .5, .5), lambda q: rungs_(q, 1.3, .17)); both(b, W(0, 4, .5, .5), lambda q: rungs_(q, 1.1, .17))
    for s in (1, -1): b.door(s*.35, .3, -2.9, 'z-', .55, 1.1) if s > 0 else None; b.tube([(s*1.42, 3.06, .0), (s*1.42, 3.12, .0), (s*1.42, 3.12, -.9), (s*1.42, 3.06, -.9)], .014, 4, 'rail'); b.beam((s*.5, 3.06, .1), (s*.5, 3.0, -1.5), .07, .03, 'grey'); b.box(.34, .2, .42, s*1.1, 3.13, -.5, .03, 'grey')
    return ty, tz


# ---- the 100 mm twin in its shut box ---------------------------------------------------------------------------------------------------------------------------
def twin100l(b, g):
    ty, tz = 1.5, .5
    # five outlines from the foot to the roof: the front drawn back in two flats, the corners cut off all the way up, a knee half way up her sides
    A = [(.62, .42, 2.45), (1.42, .42, 1.95), (1.62, .42, 1.3), (1.62, .42, -2.0), (1.2, .42, -2.45)]; B_ = [(.62, .95, 2.5), (1.5, .95, 2.0), (1.74, .95, 1.3), (1.74, .95, -2.05), (1.28, .95, -2.5)]; C_ = [(.62, 1.42, 2.3), (1.5, 1.62, 1.62), (1.78, 1.85, 1.0), (1.78, 1.85, -2.05), (1.3, 1.85, -2.5)]; D = [(.62, 2.35, 1.05), (1.1, 2.4, .72), (1.3, 2.62, .4), (1.34, 2.68, -1.95), (1.0, 2.66, -2.36)]
    flat_(b, [A, B_, C_, D], bead=.018); b.lathe([(0, 0), (1.55, 0), (1.55, .3), (1.42, .38), (1.42, .46), (0, .46)], ax='y', seg=52, mat='grey'); b.bolts(28, 1.48, 0, .34, 0, r=.016)
    for x in (-.34, .34):                                                             # a slot for each gun up her face and over the roof, pale rails each side
        f = [(2.52, .95), (2.32, 1.45), (1.07, 2.4), (.35, 2.64), (-.5, 2.7)]; b.add([(x+q*.2, y+.02, z+.02) for z, y in f for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)], 'black')
        for q in (-1, 1): b.tube([(x+q*.24, y+.05, z+.05) for z, y in f], .05, 5, 'white' if q*x > 0 else 'grey')
        b.box(.44, .12, 1.5, x, 2.77, -1.3, .03, 'grey'); b.box(.36, .1, .4, x, 2.78, -.4, .03, 'white')
        g.lathe([(0, .6), (.17, .6), (.17, 1.75), (.13, 1.82), (.125, 2.3), (.1, 2.36), (.085, 3.6), (.065, 4.85), (.08, 4.9), (.08, 5.0), (.05, 5.0), (.048, 4.7), (0, 4.7)], x, ty, tz, 'z', 18, 'smooth'); g.add([(x+q*.19, ty+1.2*math.sin(a), tz+1.2*math.cos(a)) for a in [lerp(-.2, 1.2, i/12) for i in range(13)] for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(12)], 'slate')
    for s in (1, -1):
        b.lathe([(.3, -.2), (.3, .16), (.25, .22), (0, .22)], s*1.06, 1.78, 1.6, 'z', 22, 'white'); b.lathe([(.2, .22), (0, .226)], s*1.06, 1.78, 1.6, 'z', 18, 'black'); b.box(.5, .1, .44, s*1.06, 2.1, 1.58, .03, 'grey')
        for z in (.9, -.6, -1.5): b.cube(.03, 1.25, .1, s*1.775, 1.25, z, 'grey')
        b.ring(.16, .016, s*1.05, 2.69, -1.5, 'y', 18, 4, 'grey'); b.door(s*.5, .5, -2.48, 'z-', .58, 1.5); [b.lathe([(.035, 0), (.03, .03), (0, .035)], s*1.69, .7, z, 'x' if s > 0 else '-x', 8, 'grey') for z in (.8, -.9, -1.8)]; [b.tube([(s*1.28+e, v, -2.5) for e in (-.13, .13)], .012, 4, 'rail') for v in ()]
        b.box(.3, .4, .06, s*1.02, .75, 2.26, .02, 'grey', RY(s*.56)); b.cube(.05, .05, 3.3, s*1.77, 1.42, -.4, 'grey')
    return ty, tz


# ---- the 57 mm twin, open before -----------------------------------------------------------------------------------------------------------------------------------
def twin57(b, g):
    ty, tz = 1.72, .15
    A = [(.55, .3, 2.1), (1.5, .3, 1.75), (1.85, .3, 1.0), (1.85, .3, -1.5), (1.15, .3, -2.3)]; B_ = [(.55, .85, 2.15), (1.55, .9, 1.8), (1.95, 1.1, 1.0), (1.95, 1.4, -1.5), (1.2, 1.4, -2.35)]; D = [(.55, 1.15, 1.85), (1.35, 2.3, .95), (1.5, 2.75, .35), (1.5, 2.85, -1.3), (.95, 2.75, -1.95)]
    flat_(b, [A, B_, D], bead=.018); b.lathe([(0, 0), (1.7, 0), (1.7, .2), (1.55, .28), (1.55, .34), (0, .34)], ax='y', seg=52, mat='grey'); b.bolts(28, 1.62, 0, .24, 0, r=.016)
    w = .52; f = [(2.17, .8), (1.9, 1.2), (1.0, 2.35), (.4, 2.8), (-1.0, 2.9)]; b.add([(q*w, y+.02, z+.02) for z, y in f for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)], 'black')
    for s in (1, -1):                                                                # the white cheeks each side of her slot, the layers' ports in them
        b.loft([[(s*x, y+.03, z+.03) for z, y in f] for x in (w, w+.1)], 'white', caps=True); b.tube([(s*(w+.05), y+.07, z+.07) for z, y in f], .05, 5, 'white')
        b.add([(s*.66, 1.22, 1.87), (s*1.28, 1.34, 1.66), (s*1.2, 2.18, 1.05), (s*.66, 2.2, 1.12)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'white'); b.add([(s*.76, 1.5, 1.72), (s*1.18, 1.56, 1.56), (s*1.12, 2.0, 1.24), (s*.76, 2.02, 1.32)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'black')
        b.tube([(s*.66, 1.24, 1.89), (s*1.28, 1.36, 1.68), (s*1.2, 2.2, 1.07), (s*.66, 2.22, 1.14)], .025, 5, 'grey', closed=True); b.cube(.03, 1.5, .1, s*1.93, .95, .4, 'grey'); b.cube(.03, 1.5, .1, s*1.93, 1.0, -.7, 'grey'); b.beam((s*1.95, 1.15, 1.0), (s*1.95, 1.4, -1.5), .04, .05, 'grey')
        b.box(.5, .09, .6, s*1.05, 2.85, -.5, .03, 'grey'); b.lathe([(.06, 0), (.05, .1), (0, .12)], s*1.3, 2.86, -1.2, 'y', 8, 'grey'); [b.lathe([(.032, 0), (.028, .03), (0, .034)], s*1.9, .62, z, 'x' if s > 0 else '-x', 8, 'grey') for z in (.7, -.6, -1.3)]; b.door(s*.45, .4, -2.34, 'z-', .55, 1.35); b.tube([(s*1.5, .3, 1.9), (s*1.62, .3, 1.9), (s*1.62, .72, 1.9), (s*1.5, .72, 1.9)], .015, 4, 'rail')
    V = [(q*(w-.05), ty+1.25*math.sin(a), tz+1.25*math.cos(a)) for a in [lerp(-.5, 1.35, i/14) for i in range(15)] for q in (-1, 1)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], 'slate'); g.box(.86, .34, .5, 0, ty+.12, tz+1.35, .05, 'grey')
    for x in (-.24, .24): g.lathe([(0, .9), (.1, .9), (.1, 1.9), (.075, 1.95), (.07, 2.5), (.05, 2.6), (.04, 3.6), (.066, 3.64), (.066, 3.92), (.04, 3.92), (.036, 3.7), (0, 3.7)], x, ty, tz, 'z', 16, 'smooth')
    return ty, tz


def ring20(b, g):
    "a single 20 mm in a low round shield, as they stand about her decks"
    ty, tz = 1.35, 0.0; b.lathe([(.42, 0), (.42, .06), (.22, .12), (.16, .8), (.2, .86), (.2, .96), (0, .98)], ax='y', seg=22, mat='grey'); [b.cube(.05, .5, .24, s*.19, 1.2, 0, 'grey') for s in (1, -1)]; b.handwheel(.13, .3, 1.0, -.06, ax='x', mat='dark', knob=True)
    g.box(.16, .22, .95, 0, ty, -.1, .03, 'dark'); g.lathe([(0, .3), (.055, .3), (.05, .7), (.024, .75), (.022, 1.75), (.036, 1.78), (.036, 1.9), (0, 1.9)], 0, ty, tz, 'z', 12, 'dark'); g.lathe([(.12, -.09), (.12, .09), (0, .09)], 0, ty+.19, .1, 'x', 16, 'dark'); [g.tube([(s*.14, ty-.05, -.5), (s*.2, ty-.1, -.85), (s*.12, ty-.18, -.95)], .025, 6, 'dark') for s in (1, -1)]
    for s in (1, -1): g.box(.34, .5, .025, s*.3, ty+.02, .42, .02, 'grey')
    return ty, tz


KINDS = {'t340': (triple340, 3), 't138': (triple138, 3), 't100l': (twin100l, 2), 't57': (twin57, 2), 's20l': (ring20, 1)}
