"""Steel Currents: Naval Battles. The castle of the Takao: her tower bridge as she carried it from her rebuilding
of 1939 to the war's end, plate by plate. Where each deck stands and how far it runs is off drawings of her in
1944; how it was put together off photographs of her and her sister Atago and off pictures of detailed models of
her. Nine tiers: the splayed skirt at its foot, its bowed face, the platforms hung on its flanks with their
lookouts' drums, light guns, directors and lamps, the arch her fore uptake comes up through; the compass bridge
under its own open deck; the inner tower with the fighting bridge; the director's ring on its roof, the
tapering tower abaft it with her high-angle rangefinder. Metres: x to port, z ahead of her middle, y over her
waterline. Outlines run up her port side from aft forward."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
from yukikaze import soft
import fine as fn

SD = 7.16                                                                               # her shelter deck
P1, P2, C1, C2, C3, C4, C5, C6, C7 = 12.4, 14.35, 15.9, 18.6, 19.35, 22.0, 22.95, 24.9, 26.2   # fore platform, after platform, compass bridge, its open deck, the fighting bridge, its roof, the director's ring and head, the rangefinder's head
ZD, ZT, ZAFT = 23.8, 20.05, 15.2                                                        # the director, the rangefinder's tower, the after wall
S_ = lambda o, s: o if s > 0 else [(-x, z) for x, z in reversed(o)]
def full(o): return o+[(-x, z) for x, z in reversed(o) if abs(x) > 1e-6]


class Skin:
    """A bent wall: rows of points up its port side, each row at one height, aft to forward."""
    def __init__(s, rows): s.r = rows; s.Y = [y for y, _ in rows]
    def row(s, y):
        y = max(s.Y[0], min(s.Y[-1], y)); j = next(i for i in range(len(s.Y)-1) if y <= s.Y[i+1]+1e-9); k = (y-s.Y[j])/(s.Y[j+1]-s.Y[j]); return [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(s.r[j][1], s.r[j+1][1])]
    def at(s, y, t): L = Line(s.row(y)); x, z = L.at(L.L*t); return Vector((x, y, z))
    def frame(s, y, t, sg=1, off=0.0):
        """Where a thing hung on it stands: +z out of the wall, +y up it."""
        u = s.at(min(y+.06, s.Y[-1]), t)-s.at(max(y-.06, s.Y[0]), t); a = s.at(y, min(1, t+.015))-s.at(y, max(0, t-.015)); c = s.at(y, t); f = lambda v: Vector((v.x*sg, v.y, v.z))
        u, a, c = f(u).normalized(), f(a).normalized(), f(c); X = -a if sg > 0 else a; X = (X-u*X.dot(u)).normalized(); N = X.cross(u).normalized(); c = c+N*off; return Matrix(((X.x, u.x, N.x, c.x), (X.y, u.y, N.y, c.y), (X.z, u.z, N.z, c.z), (0, 0, 0, 1)))
    def draw(s, B, sg, mat='grey', n=1):
        G = []
        for (y0, a), (y1, b) in zip(s.r, s.r[1:]): G += [[(sg*lerp(p[0], q[0], k/n), lerp(y0, y1, k/n), lerp(p[1], q[1], k/n)) for p, q in zip(a, b)] for k in range(n)]
        G.append([(sg*x, s.r[-1][0], z) for x, z in s.r[-1][1]]); grid(B, G, mat, flip=sg > 0)
    def seams(s, B, sg, ts=(), laps=(), y0=None, y1=None, rivet=.34, skip=lambda t, y: False):
        """Butts up it, their rivets, and the laps between its strakes."""
        y0, y1 = s.Y[0] if y0 is None else y0, s.Y[-1] if y1 is None else y1; pt = lambda y, t, d: tuple(s.frame(y, t, sg, d) @ Vector((0, 0, 0)))
        for t in ts:
            ys = [y for y in run_(y0+.05, y1-.05, .5)]
            for a, b in zip(ys, ys[1:]):
                if not skip(t, (a+b)/2): B.beam(pt(a, t, .008), pt(b, t, .008), .12, .016, 'grey') if False else B.tube([pt(a, t, .004), pt(b, t, .004)], .016, 4, 'grey')
            for y in run_(y0+.12, y1-.12, rivet):
                if skip(t, y): continue
                with B.at(s.frame(y, t, sg, .002)): stud(B, -.055, 0, 0, .013, .013); stud(B, .055, 0, 0, .013, .013)
        for y in laps: L = Line(s.row(y)); B.tube([pt(y, t, .006) for t in run_(.0, 1, .04)], .015, 4, 'grey')


# ---- the great lower tower ------------------------------------------------------------------------------------------------------------------------
FY = [5.1, 7.35, 9.5, 11.2, P1, P2, C1]                                                 # the edge of its face: height, half breadth, how far forward
FW = [2.15, 2.62, 3.03, 2.6, 2.27, 1.72, 1.62]; FZ = [33.2, 32.9, 32.45, 32.02, 31.75, 31.3, 31.1]
FLANK = Skin([(5.1, [(7.45, 25.6), (6.6, 27.2), (5.5, 29.2), (3.9, 31.3), (FW[0], FZ[0])]), (7.35, [(6.95, 25.6), (6.5, 27.0), (5.55, 29.1), (4.15, 31.15), (FW[1], FZ[1])]),
              (9.5, [(5.95, 25.6), (5.75, 27.0), (5.2, 29.0), (4.25, 30.95), (FW[2], FZ[2])]), (11.2, [(5.45, 25.6), (5.4, 26.95), (4.85, 28.85), (3.85, 30.6), (FW[3], FZ[3])]), (P1, [(5.3, 25.6), (5.25, 26.9), (4.6, 28.65), (3.45, 30.35), (FW[4], FZ[4])])])
AFTER = Skin([(SD-.1, [(5.14, ZAFT), (5.14, 25.6)]), (P1, [(5.3, ZAFT), (5.3, 25.6)])])
UPPER = Skin([(P1, [(3.45, 22.6), (3.45, 26.0), (2.98, 28.7), (FW[4], FZ[4])]), (P2, [(3.45, 22.6), (3.45, 26.0), (2.9, 28.6), (FW[5], FZ[5])]), (C1, [(3.45, 22.6), (3.45, 26.0), (2.86, 28.5), (FW[6], FZ[6])])])
def face(y): j = next(i for i in range(len(FY)-1) if y <= FY[i+1]+1e-9); k = (y-FY[j])/(FY[j+1]-FY[j]); return lerp(FW[j], FW[j+1], k), lerp(FZ[j], FZ[j+1], k)
def on_face(x, y, off=.0): z = face(y)[1]; a = face(max(5.1, y-.2))[1]-face(min(C1, y+.2))[1]; return T(x, y, z+off) @ RX(-math.atan2(a, .4))


def tower(out):
    B = P('Bridge'); B.crease = 32; out.append(B)
    # its face, bowed out at the height of her second turret and in again to its foot
    ys = sorted(FY+[6.2, 8.4, 10.4, 13.4]); G = [[(face(y)[0]*k, y, face(y)[1]) for k in (1, .5, 0, -.5, -1)] for y in ys]; grid(B, G, 'grey')
    for x in (-1.05, 0, 1.05): B.tube([tuple(on_face(x, y, .004) @ Vector((0, 0, 0))) for y in ys], .016, 4, 'grey')
    for y in (6.2, 8.4, 9.5, 11.2, P1, 13.4, P2): w = face(y)[0]; B.tube([tuple(on_face(x, y, .006) @ Vector((0, 0, 0))) for x in (-w, w)], .02, 4, 'grey'); [stud(B.push(on_face(x, y+.07, .004)) or B, 0, 0, 0, .013, .013) or B.pop() for x in run_(-w+.15, w-.15, .3)]
    for y, xs, r in ((11.9, (-1.36, -.7, 0, .74, 1.44), .2), (9.95, (-1.75, -1.3, .0, 1.3, 1.75), .17), (13.75, (-.95, .95), .17), (15.1, (-.8, .8), .17), (8.95, (-2.05, 2.05), .16)):
        for x in xs: B.push(on_face(x, y)); B.port(0, 0, 0, 'z+', r); B.pop()
    for x, y in ((-1.75, 10.55), (1.75, 10.55), (0, 10.55)): B.push(on_face(x, y)); B.box(.34, .3, .2, 0, 0, .08, .02, 'grey'); B.cube(.24, .06, .22, 0, -.05, .1, 'black'); B.pop()
    # the steam sirens' pipe and the great paravane boom's heel on it, rungs up one side, a cable run, a rail to hold by
    B.push(on_face(0, 8.0)); B.lathe([(.26, 0), (.26, .06), (.16, .1), (.16, .3), (0, .3)], 0, 0, 0, 'z', 18, 'grey'); B.bolts(8, .21, 0, 0, .06, ax='z', r=.02); B.pop()
    for y in run_(5.5, 15.2, .34): B.push(on_face(-face(y)[0]+.32, y)); B.tube([(-.17, 0, 0), (-.17, 0, .13), (.17, 0, .13), (.17, 0, 0)], .014, 4, 'rail'); B.pop()
    for x, r in ((.31, .035), (.38, .022), (.44, .022)): B.tube([tuple(on_face(x, y, .06) @ Vector((0, 0, 0))) for y in run_(5.3, 14.6, .9)], r, 6, 'dark')
    for y in run_(5.6, 14.4, 1.25): B.push(on_face(.375, y)); B.box(.26, .05, .1, 0, 0, .05, .01, 'grey'); B.pop()
    for a, b, y in ((-2.2, -.2, 7.35), (.8, 2.2, 7.35)): B.tube([tuple(on_face(x, y, .1) @ Vector((0, 0, 0))) for x in run_(a, b, .5)], .02, 6, 'rail'); [B.rod(tuple(on_face(x, y) @ Vector((0, 0, 0))), tuple(on_face(x, y, .1) @ Vector((0, 0, 0))), .014, 4, 'rail') for x in run_(a, b, .7)]
    B.push(on_face(-1.1, 5.35)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
    for s in (1, -1):
        for y, x in ((7.0, 1.55), (13.0, 1.6)): B.push(on_face(s*x, y)); fn.put(B, T(0, 0, 0), jbox, 0, 0, 0, 0, .26, .34, .4); B.pop()
        flank(B, s); block_(B, s)
    after_wall(B); platforms(B)


def flank(B, s):
    """One side of it: the splayed skirt, the plating over it, all that hangs there."""
    F = FLANK; F.draw(B, s, n=2); F.seams(B, s, (.2, .4, .62, .82), (6.2, 7.35, 9.5, 11.2), skip=lambda t, y: y < 7.2 and .5 < t < .75)
    for (a, b) in zip(F.r, F.r[1:]): B.tube([(s*a[1][-1][0], a[0], a[1][-1][1]), (s*b[1][-1][0], b[0], b[1][-1][1])], .035, 6, 'grey')
    for y, t in ((8.6, .3), (8.6, .55), (8.6, .8), (10.4, .28), (10.4, .5), (10.4, .74), (10.4, .9), (11.9, .8), (11.9, .94), (6.6, .86), (6.6, .3)): B.push(F.frame(y, t, s, .015)); B.port(0, 0, 0, 'z+', .16); B.pop()
    B.push(F.frame(5.34, .62, s)); B.door(0, 0, 0, 'z+', .72, 1.62); B.pop()
    for y in run_(5.5, 7.2, .32): B.push(F.frame(y, .5, s)); B.tube([(-.17, 0, 0), (-.17, 0, .13), (.17, 0, .13), (.17, 0, 0)], .014, 4, 'rail'); B.pop()
    for y in run_(7.6, 12.1, .34): B.push(F.frame(y, .42, s)); B.tube([(-.17, 0, 0), (-.17, 0, .13), (.17, 0, .13), (.17, 0, 0)], .014, 4, 'rail'); B.pop()
    g = lambda y, t, d: tuple(F.frame(y, t, s, d) @ Vector((0, 0, 0)))
    B.tube([g(7.85, t, .1) for t in run_(.08, .97, .06)], .02, 6, 'rail'); [B.rod(g(7.85, t, 0), g(7.85, t, .1), .013, 4, 'rail') for t in run_(.08, .97, .18)]
    for t, r in ((.67, .055), (.7, .03), (.72, .03)): B.tube([g(y, t, .07) for y in run_(5.4, 12.0, .8)], r, 7, 'grey' if r > .05 else 'dark')
    for y in run_(5.9, 11.8, 1.3): B.push(F.frame(y, .695, s)); B.box(.36, .05, .11, 0, 0, .05, .01, 'grey'); B.pop()
    for y, t, w, h in ((9.2, .16, .5, .6), (6.7, .12, .55, .5), (9.3, .64, .34, .44), (11.1, .62, .3, .4)): B.push(F.frame(y, t, s)); B.box(w, h, .16, 0, 0, .07, .02, 'grey'); [B.cube(w*.7, .02, .02, 0, h*k, .155, 'dark') for k in (-.25, 0, .25)]; B.tube([(w*.3, -h/2, .06), (w*.3, -h/2-.45, .05)], .02, 5, 'dark'); B.pop()
    # the bulkhead that shuts it aft, and over it the great intake of her fore boiler rooms' fans, its mouth turned aft
    e = [(FLANK.r[i][1][0][0], FLANK.r[i][0]) for i in range(5)]; q = [(s*(5.2), 5.1)]+[(s*x, y) for x, y in e]+[(s*5.25, P1)]; B.add([(x, y, 25.6) for x, y in q], [tuple(range(len(q))) if s < 0 else tuple(range(len(q)))[::-1]], 'grey')
    x0, x1, y0, y1, za, zb = 5.2, 7.05, SD+.15, 10.35, 23.5, 25.62; m = [(x0, y0), (x1, y0+.1), (x1, y1-1.1), (x1-.55, y1-.15), (x0, y1)]; V = [(s*x, y, za) for x, y in m]+[(s*(x if i else x), y, zb) for i, (x, y) in enumerate(m)]; k = len(m)
    B.add(V, [(i, (i+1) % k, k+(i+1) % k, k+i) if s > 0 else (k+i, k+(i+1) % k, (i+1) % k, i) for i in range(k)], 'grey'); B.tube([(s*x, y, za) for x, y in m], .05, 6, 'grey', closed=True)
    # the hood of plate that carries its shoulder forward and lets it down into her flank
    def on_(y, z): R = FLANK.row(y); a, b = next((p, q) for p, q in zip(R, R[1:]) if z <= q[1]+1e-9); return lerp(a[0], b[0], (z-a[1])/(b[1]-a[1]))
    zf = 28.2; hd = [[(s*x, y, zb) for x, y in m[1:]], [(s*(on_(y, zf)-.03), y, zf) for y in (7.3, 8.5, 9.25, 9.7)]]; B.add(hd[0]+hd[1], [(i, i+1, 5+i, 4+i) if s > 0 else (4+i, 5+i, i+1, i) for i in range(3)]+[(0, 4, 8) if s > 0 else (8, 4, 0)], 'grey') if False else grid(B, hd, 'grey', flip=s > 0); [B.tube([a_, b_], .03, 5, 'grey') for a_, b_ in zip(*hd)]; B.tube(hd[1], .02, 5, 'grey')
    with B.at(T(s*(x0+x1)/2, 0, za) @ RY(pi)):
        B.add([(-s*(x-(x0+x1)/2), y, -.12) for x, y in m], [tuple(range(k)) if s < 0 else tuple(range(k))[::-1]], 'black')
        for y in run_(y0+.2, y1-.3, .2): w = (x1-x0)/2-.05; cut = max(0, y-(y1-1.1))*.5; B.beam((-w+(cut if s > 0 else 0), y, -.03), (w-(cut if s < 0 else 0), y, -.03), .03, .13, 'grey')
        for q_ in (-.42, .0, .42): B.beam((q_, y0+.05, .03), (q_, y1-.55, .03), .05, .05, 'grey')
    [B.beam((s*(x1+.005), y0+.15, z), (s*(x1+.005), y1-1.1, z), .07, .02, 'grey') for z in (24.2, 24.9)]; B.push(T(s*(x1+.0), 8.2, 24.55) @ RY(s*pi/2)); B.box(.5, .7, .04, 0, 0, .0, .01, 'grey'); [B.lathe([(.022, 0), (.015, .02), (0, .024)], a*.2, b*.3, .02, 'z', 6, 'grey') for a in (-1, 1) for b in (-1, 0, 1)]; B.pop()


def block_(B, s):
    """The square after half of it, over her shelter deck."""
    A = AFTER; A.draw(B, s); A.seams(B, s, (.17, .34, .5, .66, .82), (8.6, 10.4), skip=lambda t, y: (y < 8.9 and any(abs(t-q) < .05 for q in (.27, .55))) or (y > 10.8 and .2 < t < .6)); X = lambda y: lerp(5.14, 5.3, (y-SD)/(P1-SD))
    up = [(P1, ZAFT), (P1, 22.6), (P2-.1, 22.6), (P2-.1, ZAFT)]; B.add([(s*5.3, y, z) for y, z in up], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], 'grey'); U_ = Skin([(P1, [(5.3, ZAFT), (5.3, 22.6)]), (P2-.1, [(5.3, ZAFT), (5.3, 22.6)])]); U_.seams(B, s, (.3, .75), ())
    B.tube([(s*5.32, P1, ZAFT), (s*5.32, P1, 22.6)], .03, 5, 'grey'); [B.beam((s*5.24, SD-.05, z), (s*5.3, P1, z), .1, .1, 'grey') for z in (ZAFT+.04,)]
    F = lambda y, z, off=0: T(s*(X(y)+off), y, z) @ RY(s*pi/2)
    for z in (18.0, 21.0): B.push(F(SD+.14, z)); B.door(0, 0, 0, 'z+', .72, 1.62); B.pop()
    for y, zs in ((8.95, (16.2, 17.0, 19.4, 22.4, 23.0)), (11.6, (22.0, 23.2, 24.4)), (13.3, (22.0, 21.3))):
        for z in zs: B.push(F(y, z)); B.port(0, 0, 0, 'z+', .17); B.pop()
    for z, r in ((19.75, .07), (19.95, .04), (20.1, .04)): steam(B, [(s*(X(8)+.12), SD+.05, z), (s*(X(10)+.12), 10.1, z), (s*(X(10)+.12), 10.55, z+.35), (s*(X(11)+.12), P1-.35, z+.35)], r, .25, 1.3, sec=8)
    for y, z, w, h in ((9.3, 18.7, .5, .7), (9.4, 22.6, .36, .46), (8.4, 16.5, .4, .5), (11.4, 16.9, .34, .44)): B.push(F(y, z)); B.box(w, h, .18, 0, 0, .08, .02, 'grey'); [B.cube(w*.7, .02, .02, 0, h*k, .175, 'dark') for k in (-.25, 0, .25)]; B.tube([(0, h/2, .06), (0, h/2+.9, .05)], .02, 5, 'dark'); B.pop()
    # two short trunks with their flaps: the galley's and the wireless office's fans
    for z in ((20.6, 22.2) if s > 0 else (21.4,)): B.push(F(10.35, z)); B.lathe([(.3, -.02), (.3, .05), (.22, .08), (.22, .62), (.27, .64), (.27, .7), (.2, .7), (.18, .4), (0, .4)], 0, 0, 0, 'z', 20, 'grey'); [B.cube(.34, .03, .02, 0, q, .68, 'dark') for q in (-.1, 0, .1)]; B.pop()
    # her flag lockers and the coding office run out from it on knees, ports in its side, its lid ribbed
    y0, y1, za, zb, x1 = 10.95, 13.15, 17.7, 21.35, 6.55; o = [(5.25, za), (x1, za), (x1, zb-1.0), (6.0, zb), (5.25, zb)]; q = S_(o, s); B.prism(q, y0, y1, 'grey', top=False); B.add([(s*x1, y1, zb-1.0), (s*6.0, y1, zb), (s*6.0, y1+.14, zb)], [(2, 1, 0) if s > 0 else (0, 1, 2)], 'grey'); B.add([(s*5.29, y1+.3, za), (s*x1, y1, za), (s*x1, y1, zb-1.0), (s*6.0, y1+.14, zb), (s*5.29, y1+.3, zb)], [(0, 1, 2, 3, 4) if s < 0 else (4, 3, 2, 1, 0)], 'grey')
    [B.add([(s*5.29, y1, z), (s*(x1 if z == za else 6.0), y1 if z == za else y1, z), (s*(x1 if z == za else 6.0), y1+(.0 if z == za else .14), z), (s*5.29, y1+.3, z)], [(0, 1, 2, 3) if (z == zb) == (s > 0) else (3, 2, 1, 0)], 'grey') for z in (za, zb)]; B.tube([(s*x, y1+.01, z) for x, z in o[1:4]], .035, 5, 'grey'); [B.tube([(s*(x+.01), y, z) for x, z in o[1:4]], .02, 5, 'grey') for y in (y0+.05, (y0+y1)/2)]
    for z in run_(za+.15, zb-1.15, .42): web(B.push(T(0, y1, z) @ RY(s*pi/2)) or B, [(5.3, .3), (6.4, .03), (6.4, .1), (5.3, .46)], .03); B.pop()
    B.push(T(s*x1, 0, 0) @ RY(s*pi/2)); [B.port(-s*z, y, 0, 'z+', .13) for z in (18.3, 19.2, 20.0) for y in (11.5, 12.55)]; B.pop()
    for z in (za+.3, 19.4, zb-.75): knee(B, (s*5.2, z), (s*(x1-.05), z), y0, 1.15, .05, True, .1)
    B.push(T(s*5.9, y0+.35, za) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.45); B.pop()
    # a sixty-centimetre lamp in its cup at the after corner, on a bent bracket
    x, z, v, R = 6.75, 15.75, 11.95, .92; c = ring_of(s*x, z, R, n=22); B.prism(c, v-.09, v-.002, 'grey', top=False); B.prism(c, v-.002, v, 'deck', bottom=False); B.lathe([(R, -.09), (.72, -.42), (.3, -.62), (0, -.64)], s*x, v, z, 'y', 22, 'grey'); g = [(s*x+R*math.cos(a), z+R*math.sin(a)) for a in [lerp(-2.2, 2.2, i/20) for i in range(21)]] if s > 0 else [(s*x-R*math.cos(a), z+R*math.sin(a)) for a in [lerp(2.2, -2.2, i/20) for i in range(21)]]
    screen(B, g, v-.09, v+.85, .5, plates=False); lamp60(B, s*x, v, z, s*pi/2); b = S_([(5.2, z-.42), (6.1, z-.42), (6.1, z+.42), (5.2, z+.42)], s); B.prism(b, v-.09, v, 'grey'); [knee(B, (s*5.2, z+e), (s*6.7, z+e*.9), v-.09, 1.0, .045, True, .09) for e in (-.34, .34)]


def after_wall(B):
    """The wall across its after end: the arch her fore uptake sweeps up through, the two legs either side, air trunks climbing its corners."""
    z = ZAFT; w, y0, y1 = 5.3, SD-.06, P2-.1; aw, ys, r = 2.45, 10.35, 2.45
    arch = [(aw, y0)]+[(aw*math.cos(t), ys+r*math.sin(t)) for t in [pi*i/16 for i in range(17)]]+[(-aw, y0)]
    for s in (1, -1):                                                                    # the plate either side of the arch, quads out to its edge
        half = [(aw, y0), (aw, 8.8)]+[(aw*math.cos(t), ys+r*math.sin(t)) for t in [pi/2*i/10 for i in range(11)]]; ed = [(5.14, y0), (5.18, 8.8)]+[(5.3, lerp(ys, y1, i/6)) for i in range(7)]+[(5.3*(1-i/4), y1) for i in range(1, 5)]
        V = [(s*x, y, z) for x, y in half]+[(s*x, y, z) for x, y in ed]; n = len(half); B.add(V, [(i, i+1, n+i+1, n+i) if s > 0 else (n+i, n+i+1, i+1, i) for i in range(n-1)], 'grey')
    B.tube([(x, y, z-.02) for x, y in arch], .09, 8, 'grey'); [B.tube([(x*k, ys+(y-ys)*k if y > ys else y, z-.03) for x, y in arch], .03, 5, 'grey') for k in (1.14,)]
    N = len(arch); V = [(x, y, z) for x, y in arch]+[(x, y, z+3.4) for x, y in arch]; B.add(V, [(i, i+1, N+i+1, N+i) for i in range(N-1)], 'grey'); B.add([(x, y, z+3.4) for x, y in arch], [tuple(range(N))[::-1]], 'black')
    with B.at(T(0, 0, z) @ RY(pi)):
        for s in (1, -1):
            B.door(s*3.85, SD+.14, 0, 'z+', .72, 1.62); [B.port(s*x, y, 0, 'z+', .16) for x, y in ((3.3, 11.2), (4.4, 11.2), (4.4, 13.1), (3.2, 13.1), (3.1, 9.6))]
            for x in (2.9, 4.7): B.tube([(s*x, SD, .008), (s*x, P2-.2, .008)], .017, 4, 'grey'); [stud(B, s*x+e, y, .004, .013, .013) for y in run_(SD+.2, P2-.3, .36) for e in (-.055, .055)]
            B.push(T(s*3.8, 12.1, 0)); louvre(B, 1.0, .7); B.pop()
        for y in (9.3, 12.75): B.tube([(-5.2, y, .008), (-2.7 if y < 12 else 0, y, .008)], .016, 4, 'grey'); B.tube([(5.2, y, .008), (2.7 if y < 12 else 0, y, .008)], .016, 4, 'grey')
        B.tube([(x, P2-.55, .1) for x in (-5.0, 5.0)], .02, 6, 'rail'); [B.rod((x, P2-.55, 0), (x, P2-.55, .1), .013, 4, 'rail') for x in run_(-5, 5, .9)]
    # the trunks: a long one up her starboard corner, a cranked one to port, louvres at their heads
    def duct(s, c, w, d):
        q = bend([(s*x, y, z-d/2-.05) for x, y in c], .5, 5); G = []
        for i, p in enumerate(q):
            a, b = Vector(q[max(0, i-1)]), Vector(q[min(len(q)-1, i+1)]); g = (b-a).normalized(); n = Vector((g.y, -g.x, 0)); p = Vector(p); G.append([tuple(p+n*(w/2*e)+Vector((0, 0, d/2*f))) for e, f in ((1, 1), (-1, 1), (-1, -1), (1, -1))])
        V = [v for g in G for v in g]; m = len(G); B.add(V, [(4*j+i, 4*j+(i+1) % 4, 4*j+4+(i+1) % 4, 4*j+4+i) for j in range(m-1) for i in range(4)]+[(3, 2, 1, 0), tuple(4*(m-1)+i for i in range(4))], 'grey')
        for j in (1, m//2, m-2): B.tube(G[j], .025, 5, 'grey', closed=True)
        p = Vector(q[-1]); B.push(T(p.x, p.y-w*.5, p.z-d/2) @ RY(pi)); louvre(B, w*.8, w*.95); B.pop()
    duct(-1, [(4.6, SD+.6), (4.6, 9.2), (5.75, 12.0), (5.75, 13.9)], .72, .55); duct(1, [(4.7, 9.0), (5.0, 10.2), (6.0, 11.3), (6.0, 13.0)], .78, .6)


# ---- the platforms over it ---------------------------------------------------------------------------------------------------------------------------
OF_ = [(5.3, 22.6), (5.3, 26.9), (4.6, 28.65), (3.45, 30.35), (FW[4], FZ[4])]              # the fore platform's edge
OG_ = [(5.42, ZAFT-.2), (5.42, 22.75)]                                                    # the after one's
def platforms(B):
    v = P1
    for s in (1, -1):
        q = S_([(3.3, 22.6)]+OF_[0:]+[(2.2, 31.6), (2.9, 28.6), (3.3, 26.0)], s); B.prism(q, v-.09, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); tread(B, q, v, .46); B.tube([(s*x, v-.05, z) for x, z in OF_], .055, 6, 'grey')
        lines_on(B, S_([(4.5, 28.9), (3.45, 30.35)], s), v, h=1.0, every=.9)
        # the light guns' cup on its shoulder: five flats of plate, knees under it with holes through them
        c, zc = 5.15, 28.1; o = [(4.95, 26.1), (6.0, 26.15), (6.95, 27.15), (6.95, 28.6), (6.25, 29.65), (5.0, 29.9), (4.45, 29.4)]; f = S_(o, s); fl = S_(o+[(4.5, 28.7), (5.2, 27.0)], s); B.prism(fl, v-.1, v-.002, 'grey', top=False); B.prism(fl, v-.002, v+.004, 'deck', bottom=False); screen(B, f, v-.1, v+1.05, .55, plates=True)
        B.loft([[(s*x, v-.1, z) for x, z in o], [(s*lerp(x, 5.0, .22), v-.4, lerp(z, zc, .22)) for x, z in o]], 'grey', caps=False)
        for a, b, d in (((5.1, 26.7), (6.7, 27.0), 1.7), ((4.95, 27.7), (6.8, 27.9), 1.9), ((4.7, 28.5), (6.4, 29.2), 1.7), ((4.4, 29.0), (5.3, 29.75), 1.3)): knee(B, (s*a[0], a[1]), (s*b[0], b[1]), v-.12, d, .05, True, .12)
        B.lathe([(.8, 0), (.8, .05), (.7, .08), (0, .08)], s*5.55, v, 27.95, 'y', 34, 'grey'); [ready_box(B, s*x, v, z, .6, .55, .4, a) for x, z, a in ((4.75, 26.55, 0), (4.9, 29.45, .3*s))]
        big_glasses(B, s*4.75, v, 24.9, s*pi/2, .15, True); voicepipes(B, s*3.62, v, 25.3, s*pi/2, 2, 1.1); fn.put(B, T(s*3.47, v+1.1, 24.2) @ RY(s*pi/2), lambda p: (p.box(.5, .6, .2, 0, 0, .1, .02, 'grey'), p.cube(.34, .02, .02, 0, .1, .205, 'dark')))
        rl = S_([(5.24, 22.7), (5.24, 25.95)], s); lines_on(B, rl, v, h=1.0, every=1.1)
        # the step up between the two: a cabin's front, a window in it either side of its door
        B.add([(s*3.4, v, 22.6), (s*5.3, v, 22.6), (s*5.3, P2-.08, 22.6), (s*3.4, P2-.08, 22.6)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'grey'); B.push(T(s*4.72, v+.95, 22.6)); B.box(.86, .7, .06, 0, 0, 0, .02, 'grey'); B.cube(.68, .52, .02, 0, 0, .035, 'glass'); B.cube(.03, .52, .03, 0, 0, .04, 'grey'); B.cube(.9, .03, .16, 0, .38, .07, 'grey'); B.pop(); B.push(T(s*3.86, v+.08, 22.6)); B.door(0, 0, 0, 'z+', .56, 1.5); B.pop()
        covered_sight(B, s, 5.72, 23.95)
        after_platform(B, s)
        drum(B, s)
    upper_walls(B)


def covered_sight(B, s, x, z, d=0.0, knees=True):
    """The covered sight her light guns are laid by: a round house on a bowl, hooded windows round its outer face; d: how much higher than the pair on her bridge it stands."""
    R = 1.0; B.push(T(0, d, 0)); B.lathe([(0, 11.2), (.35, 11.25), (.7, 11.5), (.93, 11.95), (R, 12.3), (R, 14.2), (R+.05, 14.24), (R+.05, 14.32), (R-.08, 14.4), (.3, 14.52), (0, 14.54)], s*x, 0, z, 'y', 40, 'grey'); [B.ring(R+.012, .022, s*x, y, z, 'y', 40, 5, 'grey') for y in (12.35, 13.1, 14.1)]
    for k in range(9):
        a = s*lerp(-1.5, 1.7, k/8)+s*pi/2; B.push(T(s*x, 13.62, z) @ RY(a))
        if k % 2 == 0: B.box(.34, .3, .07, 0, 0, R, .015, 'grey'); B.cube(.22, .18, .02, 0, 0, R+.045, 'glass'); B.cube(.4, .03, .15, 0, .19, R+.05, 'grey')
        else: strap(B, .08, 1.7, 0, -.4, R-.005, .025)
        B.pop()
    B.lathe([(.28, 14.5), (.28, 14.62), (.32, 14.64), (.32, 14.7), (0, 14.74)], s*(x-.3), 0, z, 'y', 18, 'grey'); [knee(B, (s*5.25, z+e), (s*6.4, z+e), 11.95, .9, .05, False, .1) for e in (-.4, .4)] if knees else None
    B.push(T(s*x, 0, z) @ RY(-s*pi/2)); B.door(0, 12.5, R-.03, 'z+', .5, 1.2); B.pop(); B.pop()


def after_platform(B, s):
    v = P2; q = S_([(3.3, ZAFT-.2)]+OG_+[(3.3, 22.75)], s); B.prism(q, v-.1, v-.002, 'grey', top=False); B.prism(q, v-.002, v, 'deck', bottom=False); tread(B, q, v, .46); B.tube([(s*x, v-.05, z) for x, z in OG_], .055, 6, 'grey')
    lines_on(B, S_([(5.34, 17.7), (5.34, 22.7), (3.6, 22.7)], s), v, h=1.0, every=1.2)
    for z in (17.2, 18.6, 20.0, 21.4): knee(B, (s*5.28, z), (s*5.42, z), v-.1, .3, .04, False, .05)
    # her high-angle directors, one on either corner
    x, z = 5.85, 16.35; B.lathe([(.55, 12.2), (.85, 12.6), (1.12, 13.3), (1.3, 13.9), (1.36, 14.25), (1.36, 14.4), (0, 14.4)], s*x, 0, z, 'y', 40, 'grey'); [(B.push(T(s*x, 0, z) @ RY(2*pi*i/10)), web(B, [(.56, 12.25), (1.3, 14.2), (.95, 14.2), (.5, 12.9)], .035), B.pop()) for i in range(10)]
    [B.beam((s*5.2, 13.3, z+e), (s*(x-.6), 13.1, z+e*.6), .12, .3, 'grey') for e in (-.7, .7)]; da(B, s*x, 14.4, z, s*.55, s)
    B.push(T(s*4.3, v, 15.35)); B.box(.7, .5, .5, 0, .25, 0, .03, 'grey'); [B.cube(.62, .02, .02, 0, .5+.02, q_*.14, 'dark') for q_ in (-1, 0, 1)]; B.pop()
    fn.hatch_(B, s*4.35, v, 20.6) if hasattr(fn, 'hatch_') else hatch(B, s*4.35, v, 20.6, .8, 1.1)
    ladderway(B, s*4.6, 24.35, P1, 22.95, P2, .56); lamp60(B, s*4.6, v, 18.7, s*2.2); B.locker(s*3.75, v, 17.0, 1.2, .7, .5, s*pi/2, 'grey')


def da(p, x, y, z, yaw, s):
    """The Type 94 high-angle director: a round shut house with its sights cut up its face, the arms of its rangefinder out of it."""
    fn.cupola(p.push(T(x, y, z) @ RY(yaw) @ Matrix.Diagonal((.86, .92, .86, 1))) or p, 0, 0, 0, 0, True, 0, 3 if s > 0 else 4); p.pop()


def drum(B, s):
    """A lookout's drum hung either side of the face's head, open at its top, the big glasses in it."""
    x, z, R, y0, y1 = 2.72, 30.55, .8, 13.55, 16.0; B.lathe([(0, y0-.75), (.22, y0-.7), (.5, y0-.42), (R-.06, y0-.1), (R, y0), (R, y0+.1)], s*x, 0, z, 'y', 32, 'grey'); c = ring_of(s*x, z, R-.02, n=32); B.prism(c, y0+.02, y0+.9, 'grey'); B.prism(c, y0+.9, y0+.904, 'deck', bottom=False); screen(B, ring_of(s*x, z, R, n=32), y0, y1, .62, closed=True, plates=True); big_glasses(B, s*x, y0+.9, z, s*.75, .1)
    [B.ring(R+.02, .02, s*x, y, z, 'y', 32, 5, 'grey') for y in (y0+.1, y0+.9)]; B.beam((s*1.7, y0+.6, 30.4), (s*(x-.6), y0+.6, z), .3, .22, 'grey'); B.push(T(s*x, 0, z) @ RY(pi)); B.rungs(0, y0+.3, y1, R, 'z+', .36, .33, .1); B.pop()


UPA = [(2.35, 15.75), (3.45, 16.3), (3.45, 22.6)]                                       # the house over the after platform
def upper_walls(B):
    for s in (1, -1):
        U = UPPER; U.draw(B, s); U.seams(B, s, (.3, .55, .78), (P2,)); A = Skin([(P2-.02, UPA), (C1, UPA)]); A.draw(B, s); A.seams(B, s, (.42, .6, .85), ())
        for y, t in ((13.5, .1), (13.5, .5), (13.5, .72), (15.2, .5), (15.2, .72), (15.2, .92)): B.push(U.frame(y, t, s, .015)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.push(U.frame(P1+.1, .32, s)); B.door(0, 0, 0, 'z+', .68, 1.6); B.pop(); B.push(U.frame(13.0, .86, s)); B.box(.5, .34, .26, 0, 0, .1, .03, 'grey'); B.pop()
        for z in (17.6, 20.9): B.push(T(s*3.45, P2+.06, z) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.36); B.pop()
        for z in (18.9, 19.7, 21.9): B.push(T(s*3.45, 15.35, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .14); B.pop()
        for z, r in ((22.35, .06), (22.5, .035)): steam(B, [(s*3.56, P1+.05 if False else P2+.05, z), (s*3.56, C1-.15, z)], r, .2, .7, sec=8)
        extinguisher(B, s*3.47, P2+.7, 21.6, s*pi/2)
    B.wall([(-2.35, 15.75), (2.35, 15.75)], P2-.02, C1, .05)
    with B.at(T(0, 0, 15.75) @ RY(pi)): B.door(0, P2+.06, 0, 'z+', .66, 1.36); [B.port(q*x, 15.3, 0, 'z+', .15) for q in (-1, 1) for x in (.8, 1.7)]
    B.prism(full([(3.3, ZAFT-.2), (3.3, 15.9)]), P2-.1, P2-.002, 'grey', top=False); B.prism(full([(3.3, ZAFT-.2), (3.3, 15.9)]), P2-.002, P2, 'deck', bottom=False); lines_on(B, [(4.5, ZAFT-.12), (-4.5, ZAFT-.12)], P2, h=1.0, every=1.2)


# ---- her compass bridge --------------------------------------------------------------------------------------------------------------------------------
HX = [(3.72, 26.6), (3.72, 28.35), (1.75, 30.75)]                                       # its fore end: three broad windowed flats and their flanks
DK = [(2.4, 15.68), (3.52, 16.24), (3.52, 17.35), (4.05, 17.35), (4.05, 18.6), (3.55, 18.6), (3.55, 20.6), (4.2, 20.6), (4.2, 21.7), (3.72, 21.7)]+HX   # its whole deck, with the landings that step out from it
def compass_bridge(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); v = C1; o = full(DK); B.prism(o, v-.1, v-.002, 'grey', top=False); B.prism(o, v-.002, v, 'deck', bottom=False); B.tube([(x, v-.05, z) for x, z in o], .05, 6, 'grey', closed=True)
    fore = full([(3.6, 25.9), (3.6, 28.3), (1.7, 30.6)]); B.prism(fore, v+.001, v+.012, 'lino', bottom=False); tread(B, full([(2.3, 15.85), (3.4, 16.4), (3.4, 25.7)]), v, .48, inside=lambda x, z: abs(x) > 2.35 or z < 18.8)
    f = full([(3.72, 21.75)]+HX); L = Line(f); y0, y1, y2 = v+1.2, v+2.42, C2-.1; B.wall(outset(f, .01), v-.1, y0, .05); seams(B, L, v-.05, y0-.08, .95, laps=(v+.6,)); B.tube([(x, y0+.01, z) for x, z in outset(f, .02)], .045, 6, 'grey')
    # knees and the pierced girder under its overhang
    for s in (1, -1):
        for z in (17.9, 21.2): knee(B, (s*3.44, z), (s*4.0, z), v-.1, .7, .045, True, .08)
        for z in (23.0, 24.4, 25.8, 27.2, 28.2): knee(B, (s*(3.42 if z < 26.2 else 3.05), z), (s*3.7, z), v-.1, .62, .045, True, .08)
        for k in (.25, .6, .92): a, b = (lerp(3.72, 1.75, k), lerp(28.35, 30.75, k)); knee(B, (s*(a-.62), b-.5), (s*(a-.03), b-.03), v-.1, .7, .045, True, .08)
    # its windows: the five flats of its fore end framed and glazed, open wings abaft them
    a0 = L.where(lambda x, z: z >= 26.6); a1 = L.L-a0; framed(B, L, y0+.02, y1-y0-.04, .66, a0, a1, visor=.24, wipe=2)
    B.wall(outset(full(HX), .01), y1-.02, y2+.05, .05); B.tube([(x, y1+.03, z) for x, z in outset(full(HX), .03)], .03, 5, 'grey')
    for s in (1, -1):
        for z in (26.58, 24.2, 21.8): B.tube([(s*3.66, v, z), (s*3.66, C2-.1, z)], .055, 9, 'grey')
        B.box(.09, y1-y0+.1, .16, s*3.7, (y0+y1)/2, 26.55, .015, 'grey'); screen(B, S_([(3.74, 21.75), (3.74, 26.5)], s), v-.02, y0, .62, plates=False)
        lines_on(B, S_([(2.36, 15.76), (3.45, 16.3), (3.45, 17.42), (3.97, 17.42), (3.97, 18.52)], s), v, h=1.0, every=.9); lines_on(B, S_([(3.48, 19.3), (3.48, 20.5)], s), v, h=1.0, every=.9); lines_on(B, S_([(4.12, 20.68), (4.12, 21.7)], s), v, h=1.0, every=.9)
        for x, z, a in ((3.2, 27.4, 1.5), (3.15, 25.0, 1.6), (3.15, 23.6, 1.7), (3.15, 22.5, 1.75), (3.65, 21.1, 1.7), (3.0, 19.4, 1.9), (3.5, 18.0, 2.3)): big_glasses(B, s*x, v, z, s*a, .08)
        big_glasses(B, s*2.35, v, 28.9, s*.7, .06, True); voicepipes(B, s*1.5, v, 30.2, s*.3, 3, 1.05); stand_box(B, s*3.3, v, 26.3, s*pi/2, 0); phone(B, s*3.68, v+1.0, 24.6, -s*pi/2)
        lines_on(B, [(2.3, 15.76), (-2.3, 15.76)], v, h=1.0, every=1.0) if s > 0 else None
        # her side lamps in their screens under the wing
        B.push(T(s*3.76, v+.55, 24.9) @ RY(s*pi/2)); B.box(1.0, .06, .42, 0, -.3, .2, .01, 'grey'); B.cube(1.0, .56, .02, 0, 0, .012, 'black'); B.side([(0, -.3), (.42, -.3), (.42, .3), (0, .36)], .03, -s*.5, mat='grey'); B.lathe([(.14, 0), (.16, .04), (.16, .2), (.1, .24), (.1, .3), (0, .31)], s*.1, -.27, .22, 'y', 14, 'grey'); B.lathe([(.165, .05), (.165, .17)], s*.1, -.27, .22, 'y', 14, 'red' if s > 0 else 'blue'); B.pop()
        lookout(B, s*2.9, v, 24.2, s*pi/2)
    compass_stand_(B, 0, v, 29.3); pelorus(B, 0, v, 30.05) if False else None; B.box(1.2, .08, .75, 1.0, v+1.0, 27.5, .02, 'wood', RX(.2)); [B.rod((1.0+e, v, 27.5), (1.0+e, v+.96, 27.5), .03, 6, 'grey') for e in (-.5, .5)]; duckboard(B, 0, v+.01, 29.2, 2.4, 1.0)
    for x in (-1.1, -.6): B.lathe([(.2, 0), (.2, .05), (.1, .12), (.09, .8), (.19, .86), (.19, 1.12), (.1, 1.2), (0, 1.21)], x, v, 28.4, 'y', 18, 'brass')
    # the slats that throw the wind up over it: a bank under its windows, five knees across it
    for y, h in ((C1-.95, .92),):
        q = full([(3.2, 28.75), (1.72, 30.62)]); w = outset(q, .55); G = lambda k, yy: [(lerp(a[0], b[0], k), yy, lerp(a[1], b[1], k)) for a, b in zip(q, w)]; grid(B, [G(.35, y), G(.8, y+h*.45), G(1.0, y+h)], 'grey'); grid(B, [G(.33, y+.02), G(.77, y+h*.45), G(.96, y+h)], 'grey', flip=True); B.tube(G(1.0, y+h), .03, 5, 'grey'); B.tube(G(.35, y), .03, 5, 'grey')
        M = Line(q)
        for t in run_(.15, M.L-.15, .62): B.push(M.frame(t, 0)); B.side([(0, y+.0), (.2, y+.02), (.44, y+h*.45), (.54, y+h-.03), (0, y+h-.03)], .03, 0, [[(.2+.1*math.cos(a), y+h*.62+.12*math.sin(a)) for a in [2*pi*i/9 for i in range(9)]]], mat='grey'); B.pop()


def compass_stand_(p, x, y, z):
    """The binnacle: its column, the bowl's hood with its window, the two iron balls on their brackets."""
    p.lathe([(.3, 0), (.3, .05), (.22, .1), (.17, .3), (.17, .78), (.23, .88), (.25, 1.0), (.25, 1.12), (.2, 1.26), (.1, 1.36), (0, 1.38)], x, y, z, 'y', 24, 'wood'); p.ring(.255, .018, x, y+1.0, z, 'y', 24, 5, 'brass'); [p.lathe([(0, -.11), (.08, -.08), (.11, 0), (.08, .08), (0, .11)], x+q*.36, y+.98, z, 'y', 14, 'dark') for q in (-1, 1)]; p.rod((x-.36, y+.9, z), (x+.36, y+.9, z), .025, 6, 'brass'); p.box(.2, .12, .03, x, y+1.14, z-.24, .01, 'brass')


# ---- the inner tower, the deck over the compass bridge, the fighting bridge ----------------------------------------------------------------------------------
IT = [(1.8, 19.3), (2.05, 19.75), (1.95, 21.4), (1.35, 25.3), (.95, 25.85), (0, 26.0)]
def inner_tower(out):
    B = P('Inner_Tower'); B.crease = 36; out.append(B); o0, o1 = full(IT[:-1]+[(0, 26.0)]), full([(x*.97, 22.5+(z-22.5)*.97) for x, z in IT]); K = Skin([(C1, IT), (C2, [(x*.985, 22.5+(z-22.5)*.985) for x, z in IT]), (C4-.05, [(x*.97, 22.5+(z-22.5)*.97) for x, z in IT])])
    for s in (1, -1):
        K.draw(B, s); K.seams(B, s, (.14, .32, .5, .66), (C2+.0, 20.6)); B.tube([(s*x*1.005, C1+.04, z) for x, z in IT], .04, 5, 'grey')
        for y, t in ((17.35, .3), (17.35, .55), (17.35, .75), (18.1, .42), (18.1, .55), (18.1, .68), (20.1, .25), (20.1, .4), (21.3, .25), (21.3, .4), (21.3, .55)): B.push(K.frame(y, t, s, .02)); B.port(0, 0, 0, 'z+', .15); B.pop()
        for y, t in ((C1+.1, .2), (C2+.12, .3), (C1+.1, .62)): B.push(K.frame(y, t, s)); B.door(0, 0, 0, 'z+', .62, 1.56); B.pop()
        g = lambda y, t, d: tuple(K.frame(y, t, s, d) @ Vector((0, 0, 0)))
        for y in run_(C2+.3, C4-.3, .33): B.push(K.frame(y, .47, s)); B.tube([(-.17, 0, 0), (-.17, 0, .13), (.17, 0, .13), (.17, 0, 0)], .014, 4, 'rail'); B.pop()
        for t, r, a, b in ((.36, .05, C1+.1, 21.6), (.375, .03, C1+.1, 21.6), (.385, .03, C1+.1, 20.0)): B.tube([g(y, t, .07) for y in run_(a, b, .7)], r, 7, 'dark' if r < .05 else 'grey')
        for y in run_(C1+.5, 21.3, 1.1): B.push(K.frame(y, .374, s)); B.box(.34, .05, .1, 0, 0, .05, .01, 'grey'); B.pop()
        for y, t, w, h in ((17.0, .46, .4, .5), (20.6, .6, .36, .46), (19.8, .15, .4, .5), (17.4, .12, .34, .4)): B.push(K.frame(y, t, s)); B.box(w, h, .16, 0, 0, .07, .02, 'grey'); [B.cube(w*.7, .02, .02, 0, h*k, .155, 'dark') for k in (-.25, 0, .25)]; B.pop()
        B.push(K.frame(C1+1.5, .69, s)); louvre(B, .6, .8); B.pop()
    e = [(1.8, 19.32), (2.04, 19.75), (1.94, 21.4), (1.78, 22.4)]; B.wall([(1.8, 19.32), (-1.8, 19.32)], C1-.02, C4-.06, .05); t = full([(x*.985, z) for x, z in e]); B.prism(t, C4-.12, C4-.01, 'grey'); B.tube([(x, C4-.03, z) for x, z in t], .04, 5, 'grey'); [lines_on(B, S_([(1.0, 19.42), (1.7, 19.42), (1.92, 19.8), (1.82, 21.8)], s), C4-.02, h=.9, every=.8) for s in (1, -1)]
    open_deck(B); fighting(B); gallery(B); roof(B); rangefinder_tower(B)


OD_ = [(3.55, 24.9), (3.86, 25.4), (3.86, 28.4), (1.85, 30.95)]                          # the open deck over her compass bridge
def open_deck(B):
    v = C2; o = full([(1.2, 24.9)]+OD_); B.prism(o, v-.14, v-.002, 'grey', top=False); B.prism(o, v-.002, v, 'lino', bottom=False); f = full(OD_); screen(B, f, v-.14, v+1.25, .55, deflect=True); L = Line(f); B.tube([(x, v-.1, z) for x, z in outset(f, .02)], .05, 6, 'grey'); [B.beam((s*(3.75), v-.2, z), (s*1.2, v-.2, z), .06, .13, 'grey') for s in (1, -1) for z in (25.3, 26.7, 28.1)]
    for t in run_(.35, L.L-.35, .72): B.push(L.frame(t, 0)); web(B, [(.02, v+.18), (.18, v+.95), (.2, v+1.2), (.02, v+1.2)], .03); B.pop()               # the knees outside that carry its lip
    # the splinter plates hung before its three fore flats, in their frames
    q = full([(3.05, 29.42), (1.85, 30.95)]); w = outset(q, .3); M = Line(w)
    grid(B, [[(x, y, z) for x, z in w] for y in (v-.2, v+.95)], 'grey'); grid(B, [[(x, y, z) for x, z in outset(w, -.03)] for y in (v-.2, v+.95)], 'grey', flip=True); [B.tube([(x, y, z) for x, z in w], .03, 5, 'grey') for y in (v-.2, v+.95)]
    for t in run_(.06, M.L-.06, .55): B.push(M.frame(t, 0)); B.cube(.06, 1.15, .05, 0, v+.375, .02, 'grey'); B.beam((0, v+.8, 0), (0, v+.7, -.3), .04, .05, 'grey'); B.beam((0, v-.1, 0), (0, v-.05, -.3), .04, .05, 'grey'); B.pop()
    for s in (1, -1):
        for x, z, a in ((3.25, 26.0, 1.6), (3.25, 27.3, 1.4), (2.85, 28.6, 1.0), (1.95, 29.7, .55)): big_glasses(B, s*x, v, z, s*a, .2)
        voicepipes(B, s*.8, v, 30.3, 0, 2, 1.05); sight95(B, s*1.3, v, 28.0, s*.9) if False else None
    big_glasses(B, 0, v, 30.0, 0, .15); compass_stand_(B, 0, v, 28.75)


FB = [(2.75, 22.3), (2.95, 22.7), (2.95, 25.2), (2.7, 25.9), (2.1, 26.25), (1.5, 26.35), (1.28, 26.75), (1.2, 27.5), (.85, 28.15), (.35, 28.4)]     # the bulwark that sweeps in from its wings and out again round its nose
WN = [(1.1, 26.1), (1.1, 27.35), (.78, 27.95), (.3, 28.2)]
RV = [(1.9, 21.9), (2.5, 22.2), (3.25, 23.6), (3.25, 24.9), (2.6, 25.55), (1.75, 26.0), (1.5, 26.9), (1.35, 27.7), (.9, 28.4), (.35, 28.7)]              # its roof
def fighting(B):
    """The fighting bridge: a tongue of glass thrust out before the tower under its own roof, a bulwark that sweeps back from it to the wings."""
    v = C3; o = full([(1.6, 22.3)]+FB); B.prism(o, v-.12, v-.002, 'grey', top=False); B.prism(o, v-.002, v, 'lino', bottom=False); f = full(soft_line(FB)); B.wall(f, v-.12, v+1.25, .045); B.tube([(x, v+1.25, z) for x, z in f], .04, 6, 'grey'); B.tube([(x, v-.08, z) for x, z in outset(f, .02)], .045, 6, 'grey'); seams(B, Line(f), v-.05, v+1.2, 1.0, laps=(v+.62,))
    w = full(WN); L = Line(w); y0, y1 = v+1.27, v+2.45; B.wall(w, v+1.1, y0+.02, .05); framed(B, L, y0, y1-y0, .52, 0.02, L.L-.02, visor=.16, wipe=3); [B.beam((s*1.08, v, 26.15), (s*1.08, C4-.1, 26.15), .1, .1, 'grey') for s in (1, -1)]; B.wall(w, y1-.03, C4-.08, .05)
    for s in (1, -1):
        for z in (22.6, 24.0): knee(B, (s*1.6, z), (s*2.92, z), v-.12, .72, .045, True, .09)
        knee(B, (s*1.2, 25.5), (s*2.6, 25.7), v-.12, .7, .045, True, .09); B.beam((s*2.9, v, 24.9), (s*3.1, C4-.12, 24.6), .08, .08, 'grey'); B.beam((s*2.85, v, 22.7), (s*2.85, C4-.12, 22.7), .08, .08, 'grey')
        for x, z, a in ((2.5, 23.2, 1.8), (2.55, 24.4, 1.5), (2.1, 25.6, .6)): big_glasses(B, s*x, v, z, s*a, .25)
        big_glasses(B, s*.55, v, 27.3, s*.35, .1); voicepipes(B, s*1.0, v, 25.6, 0, 2, 1.0)
        B.push(T(s*2.96, v+.55, 23.9) @ RY(s*pi/2)); B.lathe([(.12, 0), (.16, .04), (.2, .2), (.22, .22), (0, .1)], 0, 0, 0, 'z', 16, 'grey'); B.pop()


def soft_line(o, n=2):
    for _ in range(n): o = [o[0]]+[q for a, b in zip(o, o[1:]) for q in ((.75*a[0]+.25*b[0], .75*a[1]+.25*b[1]), (.25*a[0]+.75*b[0], .25*a[1]+.75*b[1]))]+[o[-1]]
    return o


GL = [(2.0, 21.6), (3.05, 22.6), (3.62, 22.2), (3.62, 20.95), (4.25, 20.95), (4.25, 20.2), (3.62, 20.2), (3.62, 19.0), (2.25, 17.0)]
def gallery(B):
    """The lookouts' gallery round the after half of the tower: a horseshoe of tread plate on knees, its rail, the lamps' sights and the glasses standing round it."""
    v = C2; inn = [(1.95, 21.4), (1.95, 19.6), (1.45, 18.6)]; e = GL[1:]; o = full(e[::-1]); q = full([(2.25, 17.0)][:0]+e[::-1]);
    for s in (1, -1): h = S_([(0, 17.0), (0, 18.5)][:0]+[(0, 18.55)]+[(0, 17.0)]+e[::-1]+[(1.9, 21.6), (1.9, 19.4), (1.3, 18.55)], s); B.prism(h, v-.08, v-.002, 'grey', top=False); B.prism(h, v-.002, v, 'deck', bottom=False); tread(B, h, v, .42)
    r = [(x, z) for x, z in full(e[::-1])]
    for s in (1, -1): p = S_(e[::-1], s); B.tube([(x, v-.04, z) for x, z in p], .04, 6, 'grey'); lines_on(B, S_([(2.2, 17.08), (3.54, 19.05), (3.54, 20.2)], s), v, h=1.0, every=.8); lines_on(B, S_([(4.17, 20.28), (4.17, 20.88)], s), v, h=1.0, every=.6); lines_on(B, S_([(3.54, 21.0), (3.54, 22.15), (3.05, 22.5)], s), v, h=1.0, every=.8)
    lines_on(B, [(2.2, 17.08), (-2.2, 17.08)][::-1], v, h=1.0, every=.8); B.tube([(-2.25, v-.04, 17.0), (2.25, v-.04, 17.0)], .04, 6, 'grey')
    for s in (1, -1):
        for a, b in (((1.95, 21.9), (3.55, 22.2)), ((1.95, 20.6), (4.15, 20.6)), ((1.75, 19.3), (3.55, 19.2)), ((1.0, 18.9), (2.2, 17.1))): knee(B, (s*a[0], a[1]), (s*b[0], b[1]), v-.08, .8, .045, True, .09)
        for x, z, a in ((3.2, 21.6, 1.5), (3.2, 19.4, 1.9), (1.85, 17.55, 2.7), (.7, 17.4, pi)): big_glasses(B, s*x, v, z, s*a, .2)
        for x, z, a in ((3.15, 20.6, 1.6), (2.6, 18.35, 2.35)): lamp_sight(B, s*x, v, z, s*a)


def lamp_sight(p, x, y, z, yaw):
    """What her great searchlights were laid by: a stout column with a pair of glasses on its turning head, handwheels either side, the cable to it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.34, 0), (.34, .05), (.2, .1), (.17, .5), (.24, .56), (.24, .66), (.18, .7), (.18, .92), (0, .92)], ax='y', seg=20, mat='grey'); p.bolts(8, .29, 0, .05, 0, r=.018); p.box(.36, .34, .3, 0, 1.08, 0, .04, 'grey'); [p.handwheel(.13, q*.22, 1.02, .02, ax='x', mat='dark', knob=True) for q in (-1, 1)]
        for q in (-1, 1): p.lathe([(0, -.24), (.04, -.24), (.045, -.05), (.07, .1), (.07, .34), (.055, .34), (0, .3)], q*.09, 1.34, 0, 'z', 10, 'dark')
        p.tube(bend([(-.12, .2, -.18), (-.2, .05, -.3), (-.3, .02, -.55)], .1, 3), .02, 5, 'dark')


def roof(B):
    v = C4; o = full(RV); B.prism(o, v-.1, v-.002, 'grey', top=False); B.prism(o, v-.002, v, 'deck', bottom=False); B.tube([(x, v-.05, z) for x, z in o], .06, 6, 'grey', closed=True); [B.beam((s*1.4, v-.16, z), (s*x, v-.13, z+.1), .06, .1, 'grey') for s in (1, -1) for x, z in ((3.1, 23.8), (3.1, 24.7), (2.5, 22.6))]
    for s in (1, -1): lines_on(B, S_([(2.4, 22.3), (3.13, 23.65), (3.13, 24.85), (2.5, 25.42)], s), v, h=.95, every=.8); B.box(.5, .4, .34, s*2.55, v+.2, 24.3, .03, 'grey')
    lines_on(B, full([(1.65, 26.1), (1.4, 26.9), (1.26, 27.62), (.85, 28.28), (.33, 28.58)]), v, h=.95, every=.7); B.lathe([(.04, 0), (.035, 1.9), (0, 1.92)], 0, v, 28.2, 'y', 8, 'grey')
    # a loop for finding directions, on its post
    B.lathe([(.12, 0), (.12, .06), (.05, .12), (.045, .9), (.08, .94), (.08, 1.02), (0, 1.04)], .0, v, 27.2, 'y', 14, 'grey'); B.tube([(.42*math.sin(a), v+1.46-.42*math.cos(a), 27.2) for a in [2*pi*i/24 for i in range(24)]], .035, 7, 'grey', closed=True)
    # the ring her main director turns on, and it: a broad drum, its periscopes, its hoods and slits
    z = ZD; R = 1.72; B.lathe([(R+.12, v-.02), (R+.12, v+.08), (R-.05, v+.14), (R-.05, C5-.2), (R+.1, C5-.12), (R+.1, C5), (0, C5)], 0, 0, z, 'y', 52, 'grey'); B.bolts(28, R+.05, 0, v+.08, z, r=.022)
    for a in run_(.2, 2*pi-.02, .5): B.push(T(0, 0, z) @ RY(a)); strap(B, .08, .6, 0, v+.48, R-.055, .03); B.pop()
    B.push(T(0, v+.12, z) @ RY(2.6)); B.door(0, 0, R-.06, 'z+', .5, .62); B.pop(); director(B, 0, C5, z)
    for s in (1, -1): B.wall([(s*1.45, 22.95), (s*1.0, 20.6)][::-s], v, C5-.1, .04); B.tube([(s*1.45, C5-.1, 22.95), (s*1.0, C5-.1, 20.6)], .035, 5, 'grey')


def director(p, x, y, z):
    """The Type 94 director for her main battery: a shut drum on its roller path, the trainer's and layer's sights in shuttered openings, periscopes through its roof, a rail round it."""
    with p.at(T(x, y, z)):
        R = 1.58; p.lathe([(R+.1, 0), (R+.1, .08), (R-.12, .14), (R-.12, .24), (0, .24)], ax='y', seg=52, mat='grey'); p.bolts(30, R+.03, 0, .08, 0, r=.022)
        p.lathe([(R-.02, .24), (R, .28), (R, .38), (R-.02, .4), (R-.02, 1.72), (R, 1.74), (R, 1.82), (R-.1, 1.9), (.3, 1.98), (0, 1.98)], ax='y', seg=52, mat='grey')
        for a in [2*pi*(k+.5)/16 for k in range(16)]: p.push(RY(a)); strap(p, .07, 1.3, 0, 1.06, R-.03, .03); [stud(p, e, .5+.18*k, R-.01, .011, .011) for k in range(7) for e in (-.052, .052)]; p.pop()
        for a, y_, w, h in ((0, 1.36, .5, .22), (.42, 1.36, .3, .3), (-.42, 1.36, .3, .3), (.95, 1.3, .3, .2), (-.95, 1.3, .3, .2), (1.9, 1.3, .3, .2), (-1.9, 1.3, .3, .2)): p.push(T(0, y_, 0) @ RY(a)); p.box(w+.1, h+.1, .07, 0, 0, R, .015, 'grey'); p.cube(w, h, .02, 0, 0, R+.04, 'glass'); p.cube(w+.16, .03, .17, 0, h/2+.07, R+.06, 'grey'); [p.cube(.03, .06, .03, q*(w/2+.03), 0, R+.05, 'dark') for q in (-1, 1)]; p.pop()
        p.push(RY(pi)); p.door(0, .46, R-.02, 'z+', .52, 1.12); p.pop(); p.push(RY(pi-.5)); p.rungs(0, .4, 1.9, R-.02, 'z+', .34, .3, .11); p.pop()
        for q in (-1, 1): p.lathe([(.17, 0), (.17, .3), (.24, .34), (.24, .6), (.17, .67), (0, .69)], q*.55, 1.94, .55, 'y', 16, 'grey'); p.box(.24, .16, .08, q*.55, 2.42, .78, .01, 'grey'); p.cube(.18, .1, .02, q*.55, 2.42, .825, 'glass'); p.lathe([(.27, 0), (.27, .1), (.3, .11), (.3, .15), (0, .18)], q*.6, 1.94, -.5, 'y', 18, 'grey')
        p.lathe([(.12, 0), (.12, .24), (.18, .27), (.18, .4), (0, .44)], 0, 1.96, -.1, 'y', 14, 'grey'); lines_on(p, ring_of(0, 0, 1.38, .4, 2*pi-.4, 26), 1.9, h=.5, wires=1, every=.9)


def rangefinder_tower(B):
    """The tapering tower abaft it, upright at its back: on its head the high-angle set and its rangefinder, on brackets at its shoulders the two pairs of horns that searched for ships."""
    rows = []; N = 28; t_ = lambda y: (y-C1)/(25.0-C1)
    for y in (C1, 18.6, 20.5, 22.0, 23.5, 25.0):
        k = t_(y); a, zb = lerp(1.85, .82, k), 19.05; zf = lerp(22.0, 20.9, k); c, l = (zf+zb)/2, (zf-zb)/2; rows.append([(a*math.copysign(abs(math.cos(q))**.62, math.cos(q)), y, c+l*math.copysign(abs(math.sin(q))**.62, math.sin(q))) for q in [2*pi*i/N for i in range(N)]])
    B.loft(rows, 'grey', caps=False); [B.tube(r, .02, 5, 'grey', closed=True) for r in rows[1:-1]]
    for i in range(0, N, 4): [B.beam(a[i], b[i], .07, .016, 'grey') for a, b in zip(rows, rows[1:])]
    with B.at(T(0, 0, 19.05) @ RY(pi)): B.rungs(.35, C2+.3, 24.8, .02, 'z+', .36, .33, .11); B.door(-.45, C2+.1, .0, 'z+', .58, 1.5); B.door(0, C1+.1, .0, 'z+', .62, 1.56); [B.port(-.4, y, 0, 'z+', .14) for y in (21.2, 22.9)]; [B.tube([(x, C1+.2, .05), (x*.7, 24.6, .05)], .028, 6, 'dark') for x in (-.85, -.95)]
    y = 25.0; z = 19.98; B.lathe([(.82, 0), (1.02, .06), (1.02, .16), (.8, .2), (.8, .28), (0, .28)], 0, y, z, 'y', 40, 'grey'); B.bolts(18, .94, 0, y+.16, z, r=.02); fn.cupola(B.push(T(0, y+.26, z) @ Matrix.Diagonal((.72, .62, .72, 1))) or B, 0, 0, 0, 0, True, 0, 2); B.pop()
    for s in (1, -1):
        x, v, z = 2.0, 23.05, 20.1; o = S_([(.7, z-.55), (x-.1, z-.55), (x+.5, z-.2), (x+.5, z+.3), (x-.1, z+.62), (.7, z+.62)], s); B.prism(o, v-.08, v, 'grey'); B.tube([(a, v-.04, b) for a, b in o], .035, 5, 'grey', closed=True); [knee(B, (s*.9, z+e), (s*2.3, z+e*.6), v-.08, .8, .045, True, .09) for e in (-.4, .4)]; horns(B, s*x, v, z+.02, s*.45); lines_on(B, S_([(1.1, z-.5), (x-.1, z-.5), (x+.45, z-.18), (x+.45, z+.28)], s), v, h=.9, every=.7)


def stairs_(out):
    B = P('Bridge_Ladders'); out.append(B)
    for s in (1, -1): ladderway(B, s*3.88, 20.5, P2, 18.72, C1, .56)
    ladderway(B, 2.9, 22.9, C1, 24.7, C2, .5); ladderway(B, -2.9, 22.9, C1, 24.7, C2, .5)


PARTS = [tower, compass_bridge, inner_tower, stairs_]
SEATS = []; KINDS = {}
VIEWS = {'front': ((-9, 13, 64), (0, 15, 25), 32), 'bow': ((-28, 20, 54), (0, 15.4, 24), 34), 'port': ((52, 16, 23), (0, 15.6, 23), 32), 'aft': ((24, 25, -8), (0, 16.5, 21), 38), 'high': ((-20, 36, 46), (0, 19, 24), 32), 'close': ((-10, 20.5, 38), (0, 18.6, 27), 34), 'foot': ((-16, 8, 40), (-2, 8.5, 29), 38), 'flank': ((-19, 14, 26), (-4, 13, 22), 40)}


def build():
    out = []
    for f in PARTS: f(out)
    return out, {}
