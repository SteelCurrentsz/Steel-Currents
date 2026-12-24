"""Steel Currents: Naval Battles. The deck fittings the big ships share, laid on any hull:
`Deck(L, camber)` holds her lines and puts chocks, bitts, lifelines, barbettes, tubs and
the rest on her decks. Frames forward to aft, feet off her centreline, metres up."""
from common import *
from hullform import FT
from parts import bilge_keel, rudder
import usn_cruiser as us


def nose_(w, f0, f1, n=9, k=1.0):
    """The port half of a rounded end, from (w, f0) round to her centreline at f1."""
    return [(w*math.cos(t)**k if i < n else 0.0, lerp(f0, f1, math.sin(t))) for i, t in enumerate([pi/2*i/n for i in range(n+1)])]


def oerlikon_seat(p, x, v, z): p.lathe([(.55, -.08), (.55, .03), (0, .03)], x, v, z, 'y', 28, 'grey')


def intake(p, a, b, y0, y1, cols, rows, sides=(1, -1)):
    """Banks of screened intake openings along a casing's wall."""
    l = math.dist(a, b)
    for sg in sides:
        for i in range(cols):
            for j in range(rows):
                x, z, w = wallspot(a, b, (i+.5)/cols); hh = (y1-y0)/rows; p.push(T(sg*x, y0+hh*(j+.5), z) @ RY(sg*w)); W = l/cols*.82; p.cube(W, hh*.8, .03, 0, 0, .005, 'dark'); [p.cube(.03, hh*.8, .03, lerp(-W/2, W/2, k/4), 0, .025, 'grey') for k in range(5)]; p.cube(W+.06, .05, .05, 0, hh*.42, .02, 'grey'); p.cube(W+.06, .05, .05, 0, -hh*.42, .02, 'grey'); p.pop()


def lockers(p, x, v, z, R, n, a0, a1, h=.7, w=.7):
    """Ready-service lockers stood round the inside of a tub's shield."""
    for i in range(n): a = a0+(i+.5)*(a1-a0)/n; p.locker(x+(R-.2)*math.sin(a), v+h/2+.24, z-(R-.2)*math.cos(a), w, h, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')


def tube_house(p, z, v0, v1, r, rings=(), door=None, rungs=None, ports_=(), x=0.0, n=46):
    """A director's tube from its deck v0 to its roller path v1."""
    H = v1-v0; p.lathe([(r, 0), (r, H-.35), (r+.16, H-.2), (r+.16, H), (0, H)], x, v0, z, 'y', n, 'grey')
    for v in rings: p.tube([(x+(r+.01)*math.sin(t), v, z+(r+.01)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True)
    if door is not None: p.push(T(x, v0+.15, z) @ RY(door)); p.door(0, 0, r-.005, 'z+', .6, 1.45); p.pop()
    if rungs is not None: p.push(T(x, 0, z) @ RY(rungs)); p.rungs(0, v0+.3, v1-.1, r, 'z+', .4, .33, .1); p.pop()
    for a, v in ports_: p.push(T(x, 0, z) @ RY(a)); p.port(0, v, r, 'z+', .15); p.pop()


def lamp_pan(p, x, v, z, r, back, lamps, drop=1.45):
    """A big searchlight's round platform off a funnel or a mast: its pan, its low screen, its web and struts."""
    sg = 1 if x > 0 else -1; o = ring_of(x, z, r, n=28); p.prism(o, v-.1, v, 'grey', top=False); p.prism(o, v-.001, v+.001, 'deck', bottom=False); shield(p, o, v-.1, v+.5, closed=True, every=1.1)
    p.prism([(sg*back, z-.9), (sg*back, z+.9), (x-sg*.4, z+r*.86), (x-sg*.4, z-r*.86)], v-.085, v-.02, 'grey')
    for e in (-.7, .7): p.rod((x+sg*.6, v-.1, z+e*.8), (sg*back, v-drop, z+e*.75), .05, 6, 'grey'); p.rod((x-sg*.4, v-.1, z+e), (sg*back, v-drop*.62, z+e), .04, 6, 'grey')
    lamps.append((x, v+.02, z, sg))


def mast(M_, a, Y, rake, r0, r1, yard, zz):
    """A pole with its long crosstree platform: a = (foot y, foot z); `rake` metres aft a metre up. Returns its place at a height."""
    f = lambda v: a[1]-rake*(v-a[0]); r = table([(a[0], r0), (lerp(a[0], Y, .6), lerp(r0, r1, .35)), (Y, r1)]); at = us.pole(M_, (0, a[0], a[1]), (0, Y, f(Y)), r); c = at(Y)
    o = mirror([(.6, c.z-2.4), (1.15, c.z-1.4), (1.3, c.z), (1.15, c.z+1.1), (.7, c.z+2.0)]); deck_plate(M_, o, Y+.06, .07, 'dark')
    for q in (-1, 1):
        M_.beam((q*.55, Y-.06, c.z-2.3), (q*.62, Y-.06, c.z+1.9), .06, .14, 'grey'); [M_.rod((0, Y-1.7, at(Y-1.7).z), (q*.55, Y-.1, c.z+e), .045, 6, 'grey') for e in (-2.0, 1.6)]; M_.rod((0, Y-2.6, at(Y-2.6).z), (q*3.4, Y-.02, c.z-.3), .05, 7, 'grey')
    lines_on(M_, [(x, z) for x, z in o[:3]], Y+.06, h=.9, wires=2, every=1.2); lines_on(M_, [(x, z) for x, z in o[-3:]], Y+.06, h=.9, wires=2, every=1.2); us.yard_on(M_, Y+.02, c.z-.3, yard)
    M_.lathe([(r0+.28, 0), (r0+.28, .06), (r0+.1, .1), (r0+.1, .22), (0, .22)], 0, a[0], a[1], 'y', 24, 'grey')
    v = a[0]+.5
    while v < Y-.4: q = at(v); R = r(v); M_.tube([(-.18, v, q.z+zz*R*.6), (-.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*R*.6)], .013, 4, 'rail'); v += .36
    for t in (.35, .55, .75, .9): v = lerp(a[0], Y, t); q = at(v); M_.lathe([(r(v)+.03, -.1), (r(v)+.035, .1), (0, .1)], *q, 'y', 18, 'grey')
    return at, c, Y


class Deck:
    def __init__(s, L, cam): s.L, s.cam = L, cam; s.Z, s.y, s.ME = L.z, L.y, L.edge
    def MD(s, x, z): return s.L.deck(x, z, s.cam)
    def at_edge(s, f): z = s.Z(f); return s.ME(z), math.atan2(s.ME(z-.5)-s.ME(z+.5), 1.0)

    def lines(s, F, f0, f1, step=1.6, **k):
        """Her lifelines along her deck's edge, frames f0 to f1."""
        n = max(2, round(abs(s.Z(f0)-s.Z(f1))/step/4)); zz = [lerp(s.Z(f0), s.Z(f1), i/n) for i in range(n+1)]
        for sg in (1, -1): lines_on(F, [(sg*(s.ME(z)-.12), z) for z in zz], lambda x, z: s.MD(x, z)-.01, every=step+.4, **k)

    def gear(s, F, chocks=(), bitts=(), vents=(), nets=(), rafts=()):
        for sg in (1, -1):
            for f in chocks: e, a = s.at_edge(f); chock(F, sg*(e-.24), s.MD(e-.2, s.Z(f)), s.Z(f), -sg*a, 1.1, .44)
            for f in bitts: e, a = s.at_edge(f); bitt(F, sg*(e-1.05), s.MD(e-1, s.Z(f)), s.Z(f), -sg*a, .18, .64, .92)
            for f, w, r, hh in vents: mushroom(F, sg*w*FT, s.MD(w*FT, s.Z(f)), s.Z(f), r, hh)
            for f in nets: e, a = s.at_edge(f); netbasket(F, sg*(e-.72), s.MD(e-.7, s.Z(f)), s.Z(f), 2.8, .72, .7, -sg*a)
            for f in rafts: e, a = s.at_edge(f); F.push(T(sg*(e-1.9), s.MD(e-1.9, s.Z(f))+.2, s.Z(f)) @ RY(-sg*a)); us.raft_flat(F, 0, 0, 0, 1.6, 1.4, .17); F.pop()

    def barbette(s, p, f, y1, r, r1=None):
        """The armoured ring under a turret, flaring to the turret's foot."""
        z = s.Z(f); r1 = r1 or r; y0 = s.MD(0, z)-.5
        p.lathe([(r, y0), (r, s.MD(0, z)+.02), (r1, y1-.12), (r1+.05, y1-.09), (r1+.05, y1-.02), (r1-.1, y1), (0, y1)], 0, 0, z, 'y', 64, 'grey')
        for k in range(6): a = 2*pi*(k+.5)/6; F = lambda e: (e*math.cos(a), z+e*math.sin(a)); p.beam((F(r+.004)[0], s.MD(0, z)-.1, F(r+.004)[1]), (F(r1+.004)[0], y1-.14, F(r1+.004)[1]), .16, .02, 'grey')
        p.tube([(math.cos(t)*(r+.03), s.MD(math.cos(t)*r, z+math.sin(t)*r)+.03, z+math.sin(t)*(r+.03)) for t in [2*pi*k/48 for k in range(48)]], .05, 5, 'grey', closed=True)

    def block(s, p, half, y1, top=None, foot=True):
        """A deckhouse standing on her main deck, up to y1."""
        o = mirror([(w*FT, s.Z(f)) for w, f in half]); p.prism(o, lambda x, z: s.MD(x, z)-.06, y1, 'grey', top=False, bottom=False)
        if top: p.prism(o, y1, y1+.001, top, bottom=False); p.tube([(x, y1, z) for x, z in o], .035, 5, 'grey', closed=True)
        if foot: p.tube([(x*1.003, s.MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True)
        return o

    def quad_tower(s, p, sg, w, f, v, R, gap, foot=.7, n=40):
        """A quad Bofors' tower: a round handling house on her deck, corbelled out to the tub over it. `gap`: the bearing its entrance looks and how wide, (a, d)."""
        x, z = sg*w*FT, s.Z(f); b = s.MD(x, z)-.25; r = R*foot
        p.lathe([(r, b-v), (r, -1.35), (R-.02, -.14), (R-.02, 0), (0, 0)], x, v, z, 'y', n, 'grey'); p.lathe([(R-.05, .004), (0, .004)], x, v, z, 'y', n, 'deck'); p.tube([(x+(r+.02)*math.cos(t), s.MD(x+r*math.cos(t), z+r*math.sin(t))+.04, z+(r+.02)*math.sin(t)) for t in [2*pi*k/40 for k in range(40)]], .045, 5, 'grey', closed=True)
        a, d = gap; a = a if sg > 0 else -a; a0, a1 = a+d/2, a+2*pi-d/2; shield(p, ring_of(x, z, R, a0, a1, n), v-.05, v+1.14, every=1.45); lockers(p, x, v, z, R, 11, a0, a1)
        X = 'x+' if sg > 0 else 'x-'; p.push(T(x, 0, z) @ RY(sg*pi/2)); p.port(0, v-1.75, r, 'z+', .16) if v-b > 3 else None; p.pop()
        for t in (-.62, pi+.5): p.push(T(x, s.MD(x, z)+.22, z) @ RY(sg*t)); p.door(0, 0, r-.02, 'z+', .7, 1.6); p.pop()
        p.push(T(x, 0, z) @ RY(sg*1.05)); p.rungs(0, s.MD(x, z)+.3, v-1.1, r, 'z+', .42, .33, .11); p.pop()

    def davit_boat(s, F, sg, f, cover, L=7.92, out=0.0):
        """A whaleboat griped in at its pair of round davits at her side."""
        Z, ME, MD = s.Z, s.ME, s.MD; z = Z(f); xb = sg*(ME(z)-.05+out); v = MD(9, z)+1.15; F.whaleboat(xb, v, z, yaw=0, cover=cover, gripes=(-2.4, 2.4))
        for e in (-3.05, 3.05):
            a = sg*(ME(z)-1.0); F.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, MD(9, z), z+e, 'y', 14, 'grey'); q = [(a, MD(9, z)+.2, z+e), (a, v+1.55, z+e), (a+sg*.14, v+2.15, z+e), (a+sg*.5, v+2.55, z+e), (xb, v+2.68, z+e)]; F.tube(q, .1, 10, 'grey'); F.cube(.14, .26, .14, xb, v+2.52, z+e, 'dark'); [F.rod((xb+o_, v+2.45, z+e), (xb+o_, v+1.1, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]
            F.beam((a, v+.1, z+e*.72), (xb+sg*.2, v-.04, z+e*.72), .12, .14, 'wood'); F.beam((a, MD(9, z), z+e*.72), (a, v+.16, z+e*.72), .1, .1, 'grey')
        for q_ in (-1.6, 1.6): F.rod((xb, v+2.68, z+q_*1.9), (sg*(ME(z)-1.0), v+2.0, z+q_*.2), .013, 4, 'rail')

    def screws(s, K, shafts):
        """Shafts, bossings and strut arms: (ft off, frame it leaves her, ft off, height, frame of the screw, height, arms [(frame, inner ft, outer ft)], its first bearing's frames aft)."""
        Z, y, L = s.Z, s.y, s.L
        for sg in (1, -1):
            for x0, f0, h0, x1, f1, h1, arms, d in shafts:
                A, B = Vector((sg*x0*FT, y(h0), Z(f0))), Vector((sg*x1*FT, y(h1), Z(f1))); u = (B-A).normalized(); at = lambda f: A+(B-A)*((f-f0)/(f1-f0))
                K.tube([A, B], .25, 16, 'hull'); q = f0+d; K.tube([at(f0)+Vector((0, .1, 0)), at(q-1.5), at(q), at(q+.9)], .43, 18, 'hull')
                for f, i, o in arms:
                    c = at(f); K.tube([c-u*.85, c-u*.68, c+u*.68, c+u*.85], .42, 18, 'hull')
                    for X in (i, o): e = Vector((sg*X*FT, 0, c.z+.1)); e.y = next((v for v in [c.y+.02*k for k in range(500)] if L.half(e.z, v) > X*FT), c.y+2.5)+.2; foil(K, c, e, .98, .15)
