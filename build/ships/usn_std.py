"""Steel Currents: Naval Battles. What the American battleships of the old line carried, drawn piece by piece: their
turrets of 16-inch and 14-inch guns, the 5-inch/51 behind its shutter in their sides, their basket masts, the hood of
a boat funnel. z forward, x to port, y up; every gun's pivot on its own centre, off the Navy's photographs of the
Maryland, the California, the Pennsylvania, the New Mexico and the Texas and detailed models of them looked at from
every side."""
from usn_walls import *
import usn_fine as uf
import usn_cruiser as us
from usn_late import rr_


class House:
    """A gunhouse of flat plates: `W` [(z, half-breadth)] from its rear corner forward to its widest places and on to its face; its face leans back from F0 at its toe to F1 at its roof; `under`: how far its
    rear is cut up from below; `point`: how far its rear plate stands out in the middle, `bow` in one curve."""
    def __init__(s, b, W, F0, F1, H, under=1.4, point=.3, y0=.06, crown=.08, face=None, bow=False):
        s.b, s.W, s.F0, s.F1, s.H, s.R = b, table(W), F0, F1, H, W[0][0]; s.K = [z for z, _ in W[1:] if z < F1-.2]; s.face = face; s.pt = point; s.pt = point
        fz = s.fz = lambda y: lerp(F0, F1, max(0, min(1, (y-.3)/(H-.3)))); s.lean = math.atan2(F0-F1, H-.3)
        def ring(o, y):
            r = s.R+under*max(0, 1-y/1.1); half = [(s.w(fz(y))-o*.6, y, fz(y)-o)]+[(s.W(z)-o, y, min(z, fz(y)-o-.04)) for z in reversed(s.K)]+[(s.W(r)-o, y, r+o), *([(s.W(r)*u-o*u, y, r-point*(1-u*u)+o) for u in (.86, .66, .44, .22)] if bow else []), (.01, y, r-point+o)]; return half+[(-x, y_, z) for x, y_, z in reversed(half[:-1])]
        s.ring = ring; b.loft([ring(.14, y0-.04), ring(0, y0), ring(0, .3), ring(0, .75), ring(0, 1.1), ring(0, H-.07), ring(.06, H), ring(.8, H+crown)], 'grey')
        for y in (y0+.02, H-.03): b.tube([(x*1.002, y, z*1.001) for x, _, z in ring(.0, y)], .035, 5, 'grey', closed=True)
    def w(s, z): return s.face if s.face is not None and z > s.F1 else s.W(z)
    def side(s, q, z, y, out=0.0):
        """Square to its side at z: x aft along it, z out of it."""
        d = (s.W(z+.05)-s.W(z-.05))/.1; return T(q*(s.W(z)+out), y, z) @ RY(q*(pi/2-math.atan(d)))
    def front(s, x, v, out=0.0): return (x, .3+v*math.cos(s.lean)+out*math.sin(s.lean), s.F0-v*math.sin(s.lean)+out*math.cos(s.lean))
    def dress(s, straps=(), rungs=(), floats=(), sights=(), doors=(), rail=True, hatches=(), vents=(), scopes=(), joints=(), arms=None):
        """straps: joints down its sides (z); rungs, floats, sights, doors: places along its sides; hatches, vents, scopes: (x, z) on its roof; joints: seams across it (z); arms: (z, y, length) of its rangefinder's ends."""
        b, H = s.b, s.H
        for q in (1, -1):
            for z in straps:
                with b.at(s.side(q, z, H/2)): strap(b, .26, H-.2, 0, 0, 0, .022); [stud(b, e*.08, lerp(-H/2+.2, H/2-.2, k/8), .022, .019, .016) for k in range(9) for e in (-1, 1)]
            for z in rungs:
                with b.at(s.side(q, z, 0)): b.rungs(0, .25, H+.05, 0, 'z+', .42, .32, .12)
            for z, y in floats:
                with b.at(s.side(q, z, y)): b.tube(rr_(.6, 1.02, .42), .17, 8, 'canvas', closed=True); [b.beam((-.48, v, 0), (.48, v, 0), .05, .06, 'wood') for v in (-.56, -.19, .19, .56)]; [b.beam((v, -.9, .02), (v, .9, .02), .04, .05, 'wood') for v in (-.2, .2)]; [b.tube([(e*.72, .55*k, -.02), (e*.4, .55*k, .08)], .03, 5, 'grey') for e in (-1, 1) for k in (-1, 1)]; b.beam((-.6, -1.24, .12), (.6, -1.24, .12), .06, .3, 'grey')
            for z, y in sights:
                with b.at(s.side(q, z, y)): b.box(.55, .42, .34, 0, 0, .13, .05, 'grey'); b.cube(.3, .15, .03, 0, 0, .31, 'glass'); b.box(.66, .05, .42, 0, .24, .18, .015, 'grey')
            for z in doors:
                with b.at(s.side(q, z, .35)): b.door(0, 0, 0, 'z+', .7, 1.5)
            for x, z in hatches:
                b.box(.78, .08, .78, q*x, H+.09, z, .03, 'grey'); b.handwheel(.13, q*x, H+.17, z, ax='y', mat='dark', knob=False); [b.cube(.09, .06, .16, q*x+e, H+.1, z-.42, 'grey') for e in (-.24, .24)]
            for x, z in vents: b.lathe([(.2, 0), (.2, .26), (.36, .3), (.36, .46), (.24, .55), (0, .58)], q*x, H+.02, z, 'y', 20, 'grey')
            for x, z in scopes: b.box(.34, .3, .5, q*x, H+.17, z, .04, 'grey'); b.cube(.22, .12, .02, q*x, H+.21, z+.26, 'glass')
            if rail:
                r = [(s.W(z)-.14, z) for z in [lerp(s.R+.25, s.F1-.3, i/7) for i in range(8)]]; lines_on(b, side(r[1:-1], q), H, h=.85, every=1.3)
            for k in range(int((s.F1-s.R)/.42)): z = s.R+.35+.42*k; b.push(T(q*(s.W(z)-.22), H+.012, z) @ RX(-pi/2)); stud(b, 0, 0, 0, .024, .018); b.pop()
            if arms:
                z, y, l = arms; x0 = s.W(z)-.3; b.box(.5, 1.05, 1.0, q*(x0+.28), y, z, .08, 'grey'); b.lathe([(.44, 0), (.44, .1), (.36, .16), (.33, l-.5), (.4, l-.42), (.4, l), (.3, l+.05), (0, l+.05)], q*(x0+.3), y, z, 'x' if q > 0 else '-x', 22, 'grey'); b.cube(.26, .28, .03, q*(x0+.3+l-.2), y, z+.4, 'glass'); b.beam((q*x0, y-.7, z), (q*(x0+l), y-.36, z), .08, .1, 'grey')
        for z in joints: w = s.W(z)-.1; b.box(2*w, .02, .2, 0, s.H+.04, z, .006, 'grey'); [(b.push(T(x, s.H+.05, z+e) @ RX(-pi/2)), stud(b, 0, 0, 0, .02, .016), b.pop()) for x in [lerp(-w+.2, w-.2, i/14) for i in range(15)] for e in (-.06, .06)]
        with b.at(T(0, 1.75, s.R-s.pt-.02) @ RY(pi)): louvre(b, 1.1, .7, 6)
        n = 5
        for i in range(n): x = lerp(-s.w(s.F1)+.4, s.w(s.F1)-.4, i/(n-1)); b.push(T(x, H+.012, s.F1-.32) @ RX(-pi/2)); stud(b, 0, 0, 0, .03, .03); b.pop()
        [b.lathe([(.05, 0), (.05, .03), (.02, .05), (.02, .14), (0, .15)], q*(s.W(z)-.55), H, z, 'y', 8, 'grey') for q in (1, -1) for z in (s.F1-.8, s.R+.8)]
    def ports(s, g, GX, ty, L, r=1.0, bag=True, w=.5, sleeve='canvas'):
        """Its guns: each slot's frame in its face, the canvas bag over it, the stepped barrel. r: the barrel's breadth against a 14-inch/50's."""
        b = s.b; v0 = (ty-.3)/math.cos(s.lean); hv = (s.H-.3)/math.cos(s.lean)
        for x in GX:
            lo, hi = max(.06, v0-.62*r-.12), min(hv-.06, v0+.98*r+.12); [b.beam(s.front(x+q*(w*r+.06), lo, .02), s.front(x+q*(w*r+.06), hi, .02), .07, .07, 'grey') for q in (-1, 1)]; [b.beam(s.front(x-w*r-.06, v, .02), s.front(x+w*r+.06, v, .02), .07, .07, 'grey') for v in (lo, hi)]
            k, rows = 20, []; zc = s.front(x, v0)[2]
            for m, wob in ((0.0, 0), (.12, .05), (.34, .02), (.62, .045), (1.0, 0)):
                row = []
                for i in range(k):
                    a = 2*pi*i/k; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); p0 = Vector(s.front(x+c*u*w*r, (lo+hi)/2+d*u*(hi-lo)/2, .03)); p1 = Vector((x+c*.47*r, ty+d*.47*r, zc+1.0*r)); p = p0.lerp(p1, m); p += Vector((c, d, 0))*wob*(1 if i % 2 else .4); row.append(tuple(p))
                rows.append(row)
            b.loft(rows, sleeve, caps=False); b.lathe([(.51*r, -.06), (.51*r, .07), (.43*r, .07)], x, ty, zc+1.0*r, 'z', 22, 'dark')
            q_ = [(0, .6), (.45, .6), (.45, .3*L), (.435, .305*L), (.4, .31*L), (.385, .43*L), (.365, .436*L), (.35, .57*L), (.33, .7*L), (.295, L-.5), (.32, L-.34), (.32, L-.06), (.3, L), (.182, L), (.176, L-.3), (.17, L-1.0), (0, L-1.0)]; g.lathe([(a*r, c) for a, c in q_], x, ty, 0, 'z', 26, 'grey'); [g.ring(a*r, .018, x, ty, z_, 'z', 24, 5, 'grey') for z_, a in ((.303*L, .45), (.433*L, .385), (.57*L, .353))]


def ringplate(b, r): b.lathe([(0, -.1), (r, -.1), (r, .04), (0, .04)], ax='y', seg=64, mat='grey'); b.lathe([(r+.1, -.1), (r+.1, -.02), (r-.05, .0)], ax='y', seg=64, mat='grey')


def turret16c(b, g, roof=True):
    """The Colorados' twin 16-inch/45: a lozenge of flat plates, widest abaft its guns, a pair of floats on each flank, its rangefinder's ends out through its rear."""
    h = House(b, [(-7.7, 3.15), (-1.7, 4.6), (4.1, 2.85)], 4.1, 1.9, 2.95, under=1.9, point=.42); ringplate(b, 4.9)
    h.dress(straps=(-4.7, .3), rungs=(-6.2,), floats=((-.95, 1.55), (1.0, 1.55)), sights=((1.95, 1.7),), hatches=((1.9, -2.6),), vents=((1.2, -6.2),), scopes=((1.05, .9), (2.5, -.6)), joints=(-.6, -3.6, -6.0), arms=(-6.7, 1.9, 1.25)); h.ports(g, (-1.17, 1.17), 1.5, 16.0, 1.16)
    if roof: b.box(1.0, .34, .9, 0, h.H+.2, -1.7, .06, 'grey'); b.cube(.55, .12, .02, 0, h.H+.26, -1.24, 'glass'); [us.raft_flat(b, q*1.75, h.H+.24, -4.8, 1.35, 2.1, .16) for q in (1, -1)]
    return 1.5, 0.0


def turret16cp(b, g):
    """The same with two gun platforms on its roof, four Oerlikons in them."""
    t = turret16c(b, g, False); H = 2.95
    for q in (1, -1):
        o = [(4.75, -5.3), (4.9, -3.4), (4.4, .9), (2.0, .9), (1.6, .3), (1.6, -5.3)]; b.prism(side(o, q), H+.45, H+.55, 'grey'); [b.beam((q*x, H, z), (q*x, H+.48, z), .12, .12, 'grey') for x, z in ((1.9, -4.9), (3.3, -5.0), (1.9, -2.2), (4.0, -2.2), (2.3, .6), (3.6, .5))]; screen(b, side(o[:5], q), H+.45, H+1.7, every=.9)
        [knee(b, (q*3.2, z), (q*4.7, z), H+.45, .9, .05, True) for z in (-4.8, -3.0)]
        for z in (-4.0, -1.2): b.push(T(q*3.1, H+.55, z) @ RY(q*pi/2)); uf.oerlikonf(b, b); b.pop()
    return t


def turret14c(b, g, roof=True):
    """The California's and the New Mexico's triple 14-inch/50: long and low, its face laid far back, a pair of floats on each flank, its rangefinder's hoods standing out abaft them."""
    h = House(b, [(-7.1, 3.55), (.7, 5.0), (5.4, 3.0)], 5.4, 1.2, 2.95, under=1.4, point=.35); ringplate(b, 4.9)
    h.dress(straps=(-2.9, -.2), rungs=(-6.2,), floats=((-1.35, 1.6), (2.0, 1.25)), sights=((3.3, .95),), hatches=((2.2, -2.4),), vents=((1.3, -6.0),), scopes=((.95, .1), (2.9, -.9)), joints=(-.9, -3.8, -5.8), arms=(-4.7, 1.9, 1.15)); h.ports(g, (-1.8, 0, 1.8), 1.25, 15.86)
    if roof: b.box(1.0, .34, .9, 0, h.H+.2, -1.9, .06, 'grey'); b.cube(.55, .12, .02, 0, h.H+.26, -1.44, 'glass'); [us.raft_flat(b, q*1.7, h.H+.24, -4.7, 1.35, 2.1, .16) for q in (1, -1)]
    return 1.25, 0.0


def turret14cp(b, g):
    """The same with two light guns in their keyhole screens on its roof."""
    t = turret14c(b, g, False); H = 2.95
    for q in (1, -1):
        c = (2.55, -.6); r = 1.35; o = [(c[0]-r, -5.2)]+[(c[0]-r*math.cos(a), c[1]+r*math.sin(a)) for a in [pi*i/14 for i in range(15)]]+[(c[0]+r, -2.4), (c[0]+.75, -5.2)]; b.prism(side(o, q), H+.02, H+.12, 'grey'); screen(b, side(o, q), H+.02, H+1.25, every=.8)
        b.push(T(q*c[0], H+.12, c[1]) @ RY(q*.5)); uf.oerlikonf(b, b); b.pop(); [b.box(.9, .8, .42, q*(c[0]+e), H+.54, z, .03, 'grey') for e, z in ((-.65, -3.0), (-.5, -4.3))]
    return t


def five51(b, g, shield=True):
    """The 5-inch/51 behind its shutter: a round shield plate that turns with it, the slide, the long barrel."""
    ty, tz = 1.12, 0.0; b.lathe([(0, 0), (.95, 0), (.95, .06), (.62, .16), (.5, .55), (.62, .72), (0, .72)], ax='y', seg=30, mat='grey'); b.bolts(18, .86, 0, .07, 0, r=.026)
    for q in (-1, 1): b.side([(-.5, .68), (.5, .68), (.34, ty+.16), (.12, ty+.24), (-.24, ty+.22)], .1, q*.36, mat='grey', c=.02); b.cyl(.14, .14, q*.44, ty, tz, 'x', 16, .015, 'grey'); b.beam((q*.4, .8, -.2), (q*.95, .8, -.35), .06, .06, 'grey'); b.handwheel(.18, q*.98, .92, -.3, ax='z', mat='dark'); b.cyl(.045, .6, q*.62, ty+.42, .1, 'z', 10, .01, 'dark'); b.beam((q*.45, ty+.1, .1), (q*.62, ty+.38, .1), .05, .05, 'grey')
    n = 11; A = [lerp(-1.02, 1.02, i/(n-1)) for i in range(n)]; R = 1.45
    if not shield: [b.box(.34, .4, .3, q*.95, .75, -.45, .04, 'grey') or b.tube([(q*.95, .55, -.45), (q*.7, .1, -.3)], .05, 6, 'grey') for q in (-1, 1)]
    for e, (y0, y1) in enumerate(((.12, .82), (1.5, 1.98)) if shield else ()): b.add([(R*math.sin(a), y, R*math.cos(a)) for y in (y0, y1) for a in A], [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); b.add([((R-.05)*math.sin(a), y, (R-.05)*math.cos(a)) for y in (y0, y1) for a in A], [(i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey'); b.tube([(R*math.sin(a), y1 if e == 0 else y0, R*math.cos(a)) for a in A], .03, 5, 'grey')
    for q in ((-1, 1) if shield else ()): b.add([(R*math.sin(q*a), y, R*math.cos(a)) for a in (.24, .5, .76, 1.02) for y in (.8, 1.52)], [((0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5))[k] if q > 0 else ((0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6))[k] for k in (0, 1, 2)], 'grey'); b.beam((q*.36, .66, .4), (R*math.sin(q*.5), .5, R*math.cos(.5)), .07, .07, 'grey')
    g.box(.44, .46, 1.3, 0, ty, .1, .06, 'grey'); [g.cyl(.075, 1.3, q*.13, ty+.29, .12, 'z', 14, .015, 'grey') for q in (-1, 1)]
    g.lathe([(0, -1.35), (.2, -1.35), (.24, -1.28), (.24, -.75), (.22, .7), (.205, 1.6), (.175, 1.7), (.16, 2.7), (.112, 4.62), (.125, 4.7), (.125, 4.78), (.115, 4.82), (.066, 4.82), (.063, 4.5), (0, 4.5)], 0, ty, 0, 'z', 24, 'gun'); g.tube([(.18, ty, -1.3), (.36, ty+.05, -1.32), (.42, ty+.2, -1.3)], .025, 6, 'dark')
    return ty, tz


def basket(p, x, z, y0, y1, r0, r1, n=20, turns=.85, r=.055, rings=6, waist=1.0):
    """A basket mast: two sets of straight tubes wound against each other from ring to ring, hooped where they cross."""
    for s in (1, -1):
        for i in range(n): a = 2*pi*i/n; b = a+s*turns; p.tube([(x+r0*math.sin(a), y0, z+r0*math.cos(a)), (x+r1*math.sin(b), y1, z+r1*math.cos(b))], r, 7, 'grey')
    R = lambda t: math.sqrt(max(.01, (r0*(1-t))**2+(r1*t)**2+2*r0*r1*t*(1-t)*math.cos(turns)))
    for k in range(rings+1): t = k/rings; q = R(t); p.tube([(x+q*math.sin(a), lerp(y0, y1, t), z+q*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], r*1.15, 6, 'grey', closed=True)
    return lambda y: R((y-y0)/(y1-y0))


def bay(c, a0, a1, r=1.56, n=9):
    """The hollow a casemate gun stands in: bearings about it from aft, by way of inboard, to forward."""
    x, z = c[:2]; return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


def lobe(x, z, r, a0, a1, n=10): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


def spares_(p): spares(p, 1.6, 3, .05)


def skirted(F, z, r, y, whats=None, skip=lambda a: False, n=16):
    """Things hung round a barbette, turn about."""
    w = whats or (hoserack, stow, spares_, pipes)
    for k in range(n):
        a = 2*pi*(k+.5)/n
        if skip(a): continue
        F.push(T(0, 0, z) @ RY(a) @ T(0, y, r)); w[k % len(w)](F); F.pop()


def control_top(p, z, y, r=1.95, n=12):
    """The three-storeyed top of a tripod: its spotting deck behind an open rail of posts, the band of plate over it, the windows of its upper station, its flat roof. Returns the roof's height."""
    hx = lambda k: [(k*math.sin(t), z+k*math.cos(t)) for t in [2*pi*(i+.5)/n for i in range(n)]]; ring = lambda k, v, t=.05: p.tube([(a, v, b) for a, b in hx(k)], t, 5, 'grey', closed=True)
    p.lathe([(.9, -1.5), (r-.1, -.12)], 0, y, z, 'y', n*2, 'grey')
    for v0, v1, k in ((0, 1.1, r), (2.2, 3.55, r*.98)):
        deck_plate(p, hx(k), y+v0, .1); p.wall(hx(k)+[hx(k)[0]], y+v0-.1, y+v1, .05); ring(k, y+v1); ring(k, y+v0-.06); [p.beam((a, y+v0-.1, b), (a, y+v1, b), .07, .05, 'grey') for a, b in hx(k+.03)]
    for a, b in hx(r*.95): p.rod((a, y+1.1, b), (a, y+2.12, b), .05, 6, 'grey')
    for a, b in hx(r*.93): p.rod((a, y+4.2, b), (a, y+4.9, b), .05, 6, 'grey')
    framed(p, Line(hx(r*.92)+[hx(r*.92)[0]]), y+3.57, .66, .55, mull=.07, visor=.14, wipe=0); p.wall(hx(r*.92)+[hx(r*.92)[0]], y+4.24, y+4.8, .05); deck_plate(p, hx(r*1.04), y+4.9, .1); p.lathe([(r*.36, y), (r*.36, y+4.8)], 0, 0, z, 'y', 18, 'grey')
    for a in (.4, 2.0, 4.2, 5.8): p.push(T(0, 0, z) @ RY(a)); p.box(.34, .8, .3, 0, y+.5, r*.72, .03, 'grey'); p.cube(.2, .12, .05, 0, y+.98, r*.72+.12, 'glass'); p.pop()
    for sg in (1, -1): p.box(.42, .8, .42, sg*(r+.24), y+2.9, z+.2, .04, 'grey'); [p.tube([(sg*(r+.02), y+v, z+e) for v, e in ((.2, -.5), (1.0, -.5))], .025, 5, 'grey')]
    return y+4.9


def tripod(p, z0, y0, y1, legs, r=.42, r1=.32, rl=.36, rungs='z-'):
    """A tripod: the upright leg at z0 from y0 to y1; `legs` ((x, y, z) foot, (x, y, z) head) of its port strut."""
    pole(p, (0, y0, z0), (0, y1, z0), table([(y0, r), (y1, r1)])); p.lathe([(r+.36, 0), (r+.36, .08), (r+.12, .2), (r+.12, .4), (0, .4)], 0, y0, z0, 'y', 24, 'grey'); a, b = map(Vector, legs)
    for q in (1, -1):
        A, B = Vector((q*a.x, a.y, a.z)), Vector((q*b.x, b.y, b.z)); p.tube([tuple(A), tuple(B)], rl, 14, 'grey'); u = (B-A).normalized(); [p.tube([tuple(A+u*l), tuple(A+u*(l+.12))], rl*1.12, 14, 'grey') for l in [2.5+4.2*k for k in range(int(((B-A).length-3)/4.2)+1)]]
        n = int((B-A).length/.36)
        for i in range(2, n-2): c = A+u*(i*.36); d = Vector((0, 0, 1 if b.z > a.z else -1))*rl; p.tube([(c.x-.19, c.y, c.z+d.z*.98), (c.x-.19, c.y, c.z+d.z*1.36), (c.x+.19, c.y, c.z+d.z*1.36), (c.x+.19, c.y, c.z+d.z*.98)], .014, 4, 'rail') if q > 0 else None
    p.rungs(0, y0+.6, y1-.4, z0-(r+r1)/2 if rungs == 'z-' else z0+(r+r1)/2, rungs, .42, .34, .11)
    at = lambda y: tuple(a.lerp(b, (y-a.y)/(b.y-a.y))); return at


def turret14p(b, g, cat=False):
    """The Pennsylvania's triple 14-inch/45: upright plates low down, its flanks leaning in over them to a roof rounded across and rolled down over its laid back face, its rangefinder's ends out through its rear."""
    ty = 1.12; L = 14.11; Z_ = (-7.4, -3.4, .3, 2.0); ringplate(b, 4.75)
    lv = [(.02, 3.0, 4.3, 2.95, -7.0, 4.45), (.06, 3.1, 4.4, 3.05, -7.1, 4.55), (.55, 3.12, 4.38, 3.02, -7.35, 4.38), (1.1, 2.95, 3.86, 2.8, -7.4, 3.55), (1.75, 2.72, 3.24, 2.5, -7.38, 2.55), (2.15, 2.4, 2.78, 2.1, -7.3, 1.85), (2.42, 1.95, 2.2, 1.65, -7.2, 1.3), (2.6, 1.35, 1.5, 1.1, -7.05, .85), (2.7, .6, .7, .5, -6.9, .45)]
    f = [table([(q[0], q[k]) for q in lv]) for k in range(1, 6)]; W = lambda z, y: (lerp(f[0](y), f[1](y), (z+7.4)/7.7) if z < .3 else lerp(f[1](y), f[2](y), min(1, (z-.3)/max(.2, f[4](y)-.3))))
    def ring(y, o=0.0): zr, zf = f[3](y), f[4](y); half = [(f[2](y)+o, y, zf+o)]+[(W(z, y)+o, y, z) for z in (.3 if zf > .5 else zf-.05, -1.6, -4.4)]+[(f[0](y)+o, y, zr-o), (.01, y, zr-.35-o)]; return [(.01, y, zf+.1+o)]+half+[(-x, y_, z) for x, y_, z in reversed(half[:-1])]
    b.loft([ring(q[0]) for q in lv], 'grey'); [b.tube([(x*1.002, y, z) for x, y, z in ring(y)], .035, 5, 'grey', closed=True) for y in (.08, .55)]
    ys = [.55, 1.1, 1.75, 2.15, 2.42, 2.6, 2.7]
    side_ = lambda q, z, y, out=0.0: T(q*(W(z, y)+out), y, z) @ RY(q*(pi/2-math.atan((W(z+.05, y)-W(z-.05, y))/.1))) @ RX(math.atan((W(z, y+.1)-W(z, y-.1))/.2))
    for z in (-5.2, -2.6, .1): b.tube([(q*(W(z, y)+.004), y, z) for q in (1,) for y in [.08]+ys]+[(-(W(z, y)+.004), y, z) for y in reversed([.08]+ys)], 1, mat='grey', sq=(.16, .02))
    for q in (1, -1):
        b.tube([(q*(f[2](y)+.01), y, f[4](y)) for y in [.08]+ys], .035, 5, 'grey'); b.tube([(q*(f[0](y)+.005), y, f[3](y)) for y in [.08]+ys], .03, 5, 'grey')
        for z in (-3.9,): [b.tube([(q*(W(z+e, y)+d), y, z+e) for e, d in ((-.2, -.01), (-.2, .13), (.2, .13), (.2, -.01))], .016, 4, 'rail') for y in [.3+.3*k for k in range(7)]]
        with b.at(side_(q, 1.6, 1.0)): b.box(.6, .45, .4, 0, 0, .14, .05, 'grey'); b.cube(.32, .16, .03, 0, 0, .35, 'glass'); b.box(.72, .05, .48, 0, .26, .2, .015, 'grey')
        with b.at(side_(q, -.9, .32)): b.door(0, -.2, 0, 'z+', .62, 1.0) if 0 else None
        b.lathe([(.5, 0), (.5, .12), (.38, .2), (.34, 1.0), (.42, 1.05), (.42, 1.4), (.32, 1.46), (0, 1.46)], q*2.3, 1.5, -6.3, 'x' if q > 0 else '-x', 22, 'grey'); b.cube(.26, .28, .03, q*3.55, 1.5, -5.88, 'glass'); b.box(.9, 1.1, 1.1, q*2.5, 1.5, -6.3, .08, 'grey')
        x = 1.15; y = 2.58; b.box(.78, .1, .78, q*x, y+.06, -1.6, .03, 'grey'); b.handwheel(.13, q*x, y+.16, -1.6, ax='y', mat='dark', knob=False); b.lathe([(.2, 0), (.2, .26), (.34, .3), (.34, .46), (.22, .54), (0, .56)], q*1.2, 2.5, -6.0, 'y', 18, 'grey'); b.box(.3, .3, .42, q*.8, 2.72, -.2, .04, 'grey'); b.cube(.2, .12, .02, q*.8, 2.76, .02, 'glass'); [b.lathe([(.05, 0), (.05, .03), (.02, .05), (.02, .12), (0, .13)], q*1.7, 2.46, z, 'y', 8, 'grey') for z in (-3.0, -5.2)]
        lines_on(b, [(q*1.9, z) for z in (-6.6, -4.6, -2.6, -.8)], 2.43, h=.85, every=1.4)
    b.push(T(0, .3, -7.72) @ RY(pi)); b.door(0, 0, 0, 'z+', .62, 1.4); [(b.push(T(x, 1.3, .1)), louvre(b, .8, .6, 5), b.pop()) for x in (-1.6, 1.6)]; b.pop()
    for x in (-1.5, 0, 1.5):                                                    # each gun: its canvas out of the face, the hooped barrel
        rows, k = [], 20; zf = lambda y: f[4](max(.1, min(2.4, y)))
        for m, w in ((0, 0), (.15, .05), (.4, .02), (.7, .04), (1, 0)):
            row = []
            for i in range(k): a = 2*pi*i/k; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); y = 1.25+d*u*.74; p0 = Vector((x+c*u*.56, y, zf(y)+.03)); p1 = Vector((x+c*.44, ty+d*.44, 4.75)); q = p0.lerp(p1, m); q += Vector((c, d, 0))*w*(1 if i % 2 else .4); row.append(tuple(q))
            rows.append(row)
        b.loft(rows, 'canvas', caps=False); b.lathe([(.48, -.06), (.48, .07), (.41, .07)], x, ty, 4.75, 'z', 22, 'dark')
        g.lathe([(0, 1.4), (.44, 1.4), (.44, 5.2), (.4, 5.3), (.385, 6.5), (.36, 6.6), (.345, 8.4), (.31, 10.8), (.285, L-.42), (.31, L-.3), (.31, L-.05), (.29, L), (.178, L), (.172, L-.3), (.168, L-1.0), (0, L-1.0)], x, ty, 0, 'z', 24, 'grey'); [g.ring(r_, .018, x, ty, z_, 'z', 22, 5, 'grey') for z_, r_ in ((5.25, .44), (6.55, .385), (8.4, .36))]
    if cat:                                                                      # the catapult along its roof
        x = 1.85; y0, y1 = 3.35, 3.95; z0, z1 = -12.6, 7.6
        for e in (-.55, .55): b.beam((x+e, y1, z0), (x+e, y1, z1), .16, .12, 'grey'); b.beam((x+e, y0, z0+1.6), (x+e, y0, z1-1.0), .12, .1, 'grey'); [b.beam((x+e, y0, z), (x+e, y1, z), .06, .1, 'grey') for z in [lerp(z0+1.6, z1-1, i/16) for i in range(17)]]; [b.rod((x+e, y0, lerp(z0+1.6, z1-1, i/16)), (x+e, y1, lerp(z0+1.6, z1-1, (i+1)/16)), .035, 5, 'grey') for i in range(16)]; b.beam((x+e, y0, z0+1.6), (x+e, y1, z0), .1, .1, 'grey'); b.beam((x+e, y0, z1-1), (x+e, y1, z1), .1, .1, 'grey')
        for i in range(19): z = lerp(z0, z1, i/18); b.beam((x-.55, y1-.04, z), (x+.55, y1-.04, z), .06, .08, 'grey')
        for z in (-6.4, -3.4, -.6): [b.beam((x+e, W(z, 2.0)*0+(2.2 if e > 0 else 2.55), z), (x+e, y0, z), .14, .14, 'grey') for e in (-.55, .55)]
        b.rod((x, y0, 6.2), (x-.2, 2.1, 1.6), .08, 7, 'grey'); [b.rod((x+e, y0+.0, z0+2.2), (x+e*.7, 1.9, -7.3), .08, 7, 'grey') for e in (-.55, .55)]; b.lathe([(.16, -2.6), (.16, 1.2)], x, y0+.2, -3.0, 'z', 14, 'grey'); b.box(1.3, .34, 1.9, x, y1+.2, -9.6, .04, 'grey'); [b.beam((x+e, y1+.3, -10.2), (x+e, y1+1.0, -9.8), .08, .1, 'grey') for e in (-.4, .4)]; b.beam((x-.6, y1+1.0, -9.8), (x+.6, y1+1.0, -9.8), .1, .1, 'grey')
    return ty, 0.0


def turret14n(b, g):
    """The New Mexico's triple 14-inch/50: a lozenge of upright plates whose rear comes to a point, widest abaft its trunnions, its rangefinder's hoods on brackets out of its flanks."""
    h = House(b, [(-7.0, 3.35), (-1.2, 5.0), (4.3, 3.1)], 4.4, 2.3, 2.55, under=1.5, point=.6); ringplate(b, 4.8)
    h.dress(straps=(-4.2, .4, 2.0), rungs=(-2.6,), sights=((1.2, 1.55),), hatches=((2.3, -2.6), (1.2, .8)), vents=((1.3, -5.6),), scopes=((1.0, 1.7), (2.9, -.4)), joints=(-.8, -3.6, -5.4), arms=(-5.3, 1.75, 1.3)); h.ports(g, (-1.76, 0, 1.76), 1.1, 15.85, .98)
    b.box(1.0, .34, .9, 0, h.H+.2, -1.9, .06, 'grey'); b.cube(.55, .12, .02, 0, h.H+.26, -1.44, 'glass')
    for q in (1, -1): b.beam((q*3.6, .7, -4.6), (q*5.1, 1.2, -4.9), .1, .5, 'grey'); b.beam((q*3.6, .7, -5.8), (q*5.1, 1.2, -5.6), .1, .5, 'grey'); us.raft_flat(b, q*1.6, h.H+.24, -4.2, 1.35, 2.1, .16)
    return 1.1, 0.0


def turret14t(b, g, top=0):
    """The Texas's twin 14-inch/45: a low house whose flanks lean in from a skirt as round as its barbette to a flat roof, their plates set edge to edge, its rear cut up over the deck, two guns out of a face
    laid far back. top: 1, floats and hatches on its roof; 2, two screens of light guns; 3, a catapult's turntable; 4, floats on its flanks."""
    ty = 1.24; L = 13.73; ringplate(b, 4.6); yT = 2.55
    # port side, front corner to rear, at each height: (x, z)
    lo = [(1.45, 4.62), (2.95, 3.95), (4.1, 2.45), (4.52, .2), (4.3, -1.9), (3.62, -3.95), (3.35, -4.35)]; up = [(1.4, 1.62), (2.72, 1.42), (3.1, .9), (3.3, -.4), (3.3, -2.6), (3.2, -4.8), (3.08, -6.95)]
    n = len(lo); R0 = lambda y: max(0, min(1, (y-.12)/(yT-.12))); rear = lambda y: lerp(-4.4, -6.95, min(1, max(0, (y-.1)/1.25)))
    def P(i, y): t = R0(y); a, c = lo[i], up[i]; x, z = lerp(a[0], c[0], t), lerp(a[1], c[1], t); return (x, y, rear(y)) if i == n-1 else (x, y, max(z, rear(y)+.02))
    def ring(y, o=0.0): h = [P(i, y) for i in range(n)]; f = h[0]; q = [(.01, y, f[2]+.03)]+[(x+o, y, z+(o if i < 2 else 0)) for i, (x, _, z) in enumerate(h)]+[(.01, y, h[-1][2]-.12)]; return q+[(-x, y_, z) for x, y_, z in reversed(q[1:-1])]
    ys = [.05, .12, .5, .9, 1.35, 1.8, 2.2, 2.5]; b.loft([ring(y) for y in ys]+[[(x*.985, yT+.03, z*.99) for x, _, z in ring(2.5)], [(x*.8, yT+.09, z*.93) for x, _, z in ring(2.5)]], 'grey')
    for y in (.1, 2.5): b.tube([(x*1.003, y, z*1.002) for x, _, z in ring(y)], .04, 5, 'grey', closed=True)
    def edge(i, q, w=.16):                                                       # the butt strap up each edge, its rivets
        A, B = Vector(P(i, .14)), Vector(P(i, 2.48)); b.tube([(q*A.x, A.y, A.z), (q*B.x, B.y, B.z)], .045, 5, 'grey')
    def flank(q, i, t, y, out=0.0):
        """Square to the plate between edges i and i+1, t of the way aft, y up."""
        a, c = Vector(P(i, y)), Vector(P(i+1, y)); m = a.lerp(c, t); u = (c-a).normalized(); d = Vector(P(i, y+.1)).lerp(Vector(P(i+1, y+.1)), t)-m; d.normalize(); nrm = d.cross(u); nrm = nrm if nrm.x > 0 else -nrm; nrm.normalize(); m += nrm*out
        X = u*q if q > 0 else Vector((-u.x, u.y, u.z))*-1; N = Vector((q*nrm.x, nrm.y, nrm.z)); U = N.cross(Vector((X.x, X.y, X.z)).normalized()); X = U.cross(N); return Matrix(((X.x, U.x, N.x, q*m.x), (X.y, U.y, N.y, m.y), (X.z, U.z, N.z, m.z), (0, 0, 0, 1)))
    for q in (1, -1):
        [edge(i, q) for i in range(1, n-1)]
        for i in range(1, n-1):
            for k in range(7):
                for e in (.06, .94):
                    with b.at(flank(q, i, e, .3+.33*k)): stud(b, 0, 0, 0, .022, .018)
        with b.at(flank(q, 2, .45, 1.55)): b.box(.6, .42, .38, 0, 0, .12, .05, 'grey'); b.cube(.32, .15, .03, 0, 0, .32, 'glass'); b.box(.72, .05, .46, 0, .24, .18, .015, 'grey')
        for i, t in ((3, .3), (4, .8)):
            for k in range(7):
                with b.at(flank(q, i, t, .35+.32*k)): b.tube([(-.2, 0, -.02), (-.2, 0, .12), (.2, 0, .12), (.2, 0, -.02)], .016, 4, 'rail')
        if top in (1, 4):
            for i, t in ((3, .85),):
                with b.at(flank(q, i, t, 1.15, .06)): b.tube([(x*1.0, y*1.0, .1) for y, x, _ in rr_(.6, 1.02, .42)], .17, 8, 'canvas', closed=True); [b.beam((v, -.48, .1), (v, .48, .1), .06, .05, 'wood') for v in (-.56, -.19, .19, .56)]; [b.beam((-.9, v, .12), (.9, v, .12), .05, .04, 'wood') for v in (-.2, .2)]
        b.lathe([(.44, 0), (.44, .1), (.36, .16), (.33, .8), (.4, .86), (.4, 1.2), (.3, 1.26), (0, 1.26)], q*2.95, 1.9, -6.2, 'x' if q > 0 else '-x', 22, 'grey'); b.cube(.26, .26, .03, q*(2.95+1.0), 1.9, -5.8, 'glass')
        x = 1.55; b.box(.78, .1, .78, q*x, yT+.12, -1.2, .03, 'grey'); b.handwheel(.13, q*x, yT+.22, -1.2, ax='y', mat='dark', knob=False); b.lathe([(.2, 0), (.2, .26), (.34, .3), (.34, .46), (.22, .54), (0, .56)], q*.9, yT+.06, -6.2, 'y', 18, 'grey'); b.box(.32, .3, .46, q*.75, yT+.2, .55, .04, 'grey'); b.cube(.2, .12, .02, q*.75, yT+.24, .79, 'glass')
        [b.lathe([(.05, 0), (.05, .03), (.02, .05), (.02, .12), (0, .13)], q*2.7, yT, z, 'y', 8, 'grey') for z in (.4, -2.6, -6.2)]
        if top != 2 and not (top == 3 and q > 0): lines_on(b, [(q*3.0, z) for z in (-6.6, -4.6, -2.6, -.6)], 2.52, h=.85, every=1.4)
    for z in (-1.9, -4.4): b.box(5.6, .02, .2, 0, yT+.09, z, .006, 'grey'); [(b.push(T(x, yT+.1, z+e) @ RX(-pi/2)), stud(b, 0, 0, 0, .02, .016), b.pop()) for x in [lerp(-2.6, 2.6, i/14) for i in range(15)] for e in (-.06, .06)]
    b.box(1.0, .34, .9, 0, yT+.24, -.9, .06, 'grey'); b.cube(.55, .12, .02, 0, yT+.3, -.44, 'glass'); b.box(.9, .24, 1.3, 0, yT+.16, -3.2, .04, 'grey')
    b.push(T(0, 1.05, -7.05) @ RY(pi)); [(b.push(T(x, .75, .0)), louvre(b, .9, .6, 5), b.pop()) for x in (-1.7, 1.7)]; b.box(.9, 1.0, .06, 0, .55, .0, .02, 'grey'); b.pop()
    if top in (1,): [us.raft_flat(b, q*1.6, yT+.28, -4.6, 1.35, 2.1, .16) for q in (1, -1)]
    if top == 2:                                                                 # the light guns' two screens
        for q in (1, -1):
            o = [(1.75, -6.6), (4.15, -6.4)]+[(4.2, -5.6), (4.2, -1.2)]+[(3.2+1.0*math.cos(a), -1.2+1.55*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 9)]]+[(1.9, .1)]; b.prism(side(o, q), yT+.5, yT+.6, 'grey'); [b.beam((q*x, yT, z), (q*x, yT+.52, z), .12, .12, 'grey') for x, z in ((1.95, -6.2), (3.0, -6.2), (1.95, -3.2), (3.1, -3.2), (2.0, -.2), (3.1, -.2))]; screen(b, side(o[1:], q), yT+.5, yT+1.75, every=.95); [knee(b, (q*3.0, z), (q*4.1, z), yT+.5, .75, .05, True) for z in (-5.6, -3.6, -1.6)]
            for z in (-5.4, -3.3, -1.2): b.push(T(q*2.75, yT+.6, z) @ RY(q*pi/2)); uf.oerlikonf(b, b); b.pop()
            b.push(T(q*4.24, yT+1.1, -3.4) @ RY(q*pi/2)); b.box(3.6, .5, .4, 0, 0, .2, .05, 'grey'); [b.box(.04, .56, .46, x, 0, .2, .01, 'grey') for x in (-1.2, 0, 1.2)]; b.pop()
    if top == 3:                                                                 # her catapult's turntable: the girder on it is the game's own
        b.lathe([(1.35, -.05), (1.35, .12), (1.2, .18), (1.1, .4), (0, .4)], 1.65, yT+.06, 0, 'y', 40, 'grey'); b.bolts(22, 1.27, 1.65, yT+.2, 0, r=.026); us.raft_flat(b, -1.6, yT+.28, -4.7, 1.35, 2.1, .16); b.box(.6, .5, .9, -.2 if 0 else 1.9, yT+.3, -5.4, .04, 'grey'); b.box(.9, .4, .5, 1.7, yT+.26, -4.1, .04, 'grey')
    # her guns
    zf = lambda y: lerp(4.62, 1.62, R0(y))+.02; lean = math.atan2(3.0, yT-.12)
    for x in (-1.14, 1.14):
        rows, k = [], 20
        for m, w in ((0, 0), (.15, .05), (.4, .02), (.7, .045), (1, 0)):
            row = []
            for i in range(k): a = 2*pi*i/k; c, d = math.cos(a), math.sin(a); u = 1/max(abs(c), abs(d)); y = 1.3+d*u*.82; p0 = Vector((x+c*u*.6, y, zf(y)+.02)); p1 = Vector((x+c*.46, ty+d*.46, 4.5)); q = p0.lerp(p1, m); q += Vector((c, d, 0))*w*(1 if i % 2 else .4); row.append(tuple(q))
            rows.append(row)
        b.loft(rows, 'canvas', caps=False); b.lathe([(.5, -.06), (.5, .07), (.42, .07)], x, ty, 4.5, 'z', 22, 'dark'); [b.beam((x+q*.68, .5, zf(.5)+.03), (x+q*.68, 2.1, zf(2.1)+.03), .07, .07, 'grey') for q in (-1, 1)]
        g.lathe([(0, 1.4), (.45, 1.4), (.45, 4.9), (.42, 5.0), (.395, 6.3), (.37, 6.4), (.355, 8.2), (.32, 10.4), (.29, L-.42), (.315, L-.3), (.315, L-.05), (.295, L), (.178, L), (.172, L-.3), (.168, L-1.0), (0, L-1.0)], x, ty, 0, 'z', 24, 'grey'); [g.ring(r_, .018, x, ty, z_, 'z', 22, 5, 'grey') for z_, r_ in ((4.95, .45), (6.35, .395), (8.2, .36))]
    return ty, 0.0


def three50s(b, g):
    """The single 3-inch/50 on its open pedestal: the cone of the stand, the carriage's two cheeks, the pointer's and the trainer's seats and wheels, the spring over the slide, the sights, the long thin barrel."""
    ty = 1.55; b.lathe([(0, 0), (.72, 0), (.72, .06), (.6, .1), (.42, .55), (.36, .82), (.46, .88), (.46, .96), (0, .96)], ax='y', seg=30, mat='grey'); b.bolts(14, .65, 0, .07, 0, r=.024)
    for q in (-1, 1):
        b.side([(-.34, .92), (.3, .92), (.2, ty+.1), (.06, ty+.2), (-.14, ty+.16)], .09, q*.3, mat='grey', c=.02); b.cyl(.12, .12, q*.36, ty, 0, 'x', 16, .015, 'grey'); b.beam((q*.3, 1.0, -.1), (q*.86, .96, -.22), .07, .07, 'grey'); b.beam((q*.86, .96, -.22), (q*.86, .62, -.5), .05, .05, 'grey'); b.box(.34, .05, .3, q*.82, .72, -.66, .02, 'dark'); b.beam((q*.82, .7, -.66), (q*.4, .5, -.2), .05, .05, 'grey'); b.handwheel(.17, q*.74, 1.22, -.02, ax='z', mat='dark'); b.box(.2, .26, .24, q*.6, 1.14, -.12, .03, 'grey')
        b.cyl(.04, .62, q*.56, ty+.34, .05, 'z', 10, .01, 'dark'); b.beam((q*.36, ty+.08, 0), (q*.56, ty+.32, .02), .045, .045, 'grey'); b.beam((q*.7, .18, .1), (q*.74, .18, -.6), .16, .04, 'grey'); b.beam((q*.4, .3, 0), (q*.72, .18, -.2), .05, .05, 'grey')
    b.ring(.17, .012, .56, ty+.36, .5, 'z', 18, 4, 'dark'); b.beam((.56, ty+.34, .34), (.56, ty+.34, .5), .02, .02, 'dark')
    g.box(.34, .34, 1.15, 0, ty, .1, .05, 'grey'); g.lathe([(.1, -.5), (.13, -.46), (.13, .62), (.1, .68), (0, .68)], 0, ty+.28, .1, 'z', 16, 'grey'); [g.beam((0, ty+.2, z), (0, ty+.4, z), .2, .07, 'grey') for z in (-.3, .55)]
    g.lathe([(0, -.86), (.16, -.86), (.18, -.8), (.18, -.42), (.15, .7), (.13, .78), (.115, 1.5), (.085, 2.96), (.098, 3.02), (.098, 3.1), (.088, 3.14), (.045, 3.14), (.042, 2.9), (0, 2.9)], 0, ty, 0, 'z', 20, 'gun'); g.beam((.14, ty+.02, -.72), (.36, ty+.08, -.78), .035, .05, 'dark')
    return ty, 0.0


def drum_dir(p, x, y, z, r=1.35, h=2.7, foot=.5, yaw=0.0, arms=False):
    """A director shut in a drum: its rolled roof with the hatch on it, the sighting shutters round its fore side, its ladder, its rangefinder's ends if it has one."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*.86, 0), (r*.86, .08), (r*.74, .14), (r*.74, foot-.05), (r, foot), (r, foot+.08), (r-.03, foot+.1), (r-.03, h-.34), (r-.1, h-.14), (r-.34, h), (r*.4, h+.08), (r*.4, h+.3), (r*.34, h+.36), (0, h+.38)], ax='y', seg=36, mat='grey'); p.bolts(22, r-.02, 0, foot+.09, 0, r=.024)
        for a in (-.7, 0, .7): p.push(RY(a)); p.box(.44, .3, .06, 0, h*.68, r-.02, .02, 'grey'); p.cube(.3, .16, .03, 0, h*.68, r+.02, 'glass'); p.box(.52, .04, .16, 0, h*.68+.2, r+.04, .01, 'grey'); p.pop()
        p.push(RY(pi)); p.door(0, foot+.12, r-.04, 'z+', .56, 1.3); p.pop(); p.push(RY(2.2)); p.rungs(0, .3, h, r-.02, 'z+', .38, .33, .1); p.pop(); [p.tube([(r*math.sin(a), y_, r*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]], .025, 5, 'grey', closed=True) for y_ in (h*.46,)]
        if arms: [p.lathe([(.24, 0), (.24, .1), (.18, .16), (.17, .8), (.23, .84), (.23, 1.1), (0, 1.12)], q*(r-.1), h*.55, 0, 'x' if q > 0 else '-x', 18, 'grey') for q in (1, -1)]


def spot_box(p, x, y, z, w=2.7, h=2.6, fd=1):
    """A control station on a post: a plate house with its corners cut, slits on every side, a door, its spotting glasses' hoods, the radar's trough on its roof."""
    with p.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        o = chamfer([(w/2, -w/2), (w/2, w/2), (-w/2, w/2), (-w/2, -w/2)], .3); p.prism(o, 0, h, 'grey'); [p.tube([(a, v, b) for a, b in outset(o, .01, True)], .03, 5, 'grey', closed=True) for v in (.05, h*.5, h-.04)]; p.lathe([(.5, -.5), (1.1, 0)], 0, 0, 0, 'y', 20, 'grey')
        for k in range(4): p.push(RY(k*pi/2)); p.box(w*.62, .3, .06, 0, h*.72, w/2+.01, .02, 'grey'); p.cube(w*.54, .17, .03, 0, h*.72, w/2+.04, 'glass'); p.box(w*.7, .04, .18, 0, h*.72+.2, w/2+.07, .01, 'grey'); p.pop()
        p.push(RY(pi)); p.door(.6, .15, w/2, 'z+', .56, 1.4); p.rungs(-.7, .1, h+.1, w/2, 'z+', .38, .33, .1); p.pop(); [p.lathe([(.2, 0), (.2, .3), (.26, .34), (.26, .6), (0, .62)], q*.75, h, .5, 'y', 14, 'grey') for q in (1, -1)]; p.box(2.4, .5, .3, 0, h+.75, -.5, .04, 'grey'); [p.rod((q*.8, h, -.5), (q*.8, h+.55, -.5), .05, 6, 'grey') for q in (1, -1)]; [p.box(.14, .44, .16, lerp(-1.05, 1.05, i/7), h+.75, -.28, .02, 'dark') for i in range(8)]
        lines_on(p, [(a*.93, b*.93) for a, b in o+[o[0]]], h, h=.6, wires=1, every=1.2)


def post_crane(p, sg, x, z, y0, collar, head, reach, yaw, knuckle=None, r=.8):
    """A boat crane on a tapered post: its collar and its winch's stage, a lattice jib raised to `reach` (metres out, height), topped up to the post's head, its falls and its hook. yaw: the way it looks."""
    X = sg*x; p.lathe([(r+.35, 0), (r+.35, .15), (r, .5), (r, collar-y0-1.0), (r*1.95, collar-y0-.55), (r*1.95, collar-y0), (r*1.2, collar-y0+.3), (r*.98, collar-y0+.4), (r*.6, head-y0-.5), (r*.75, head-y0-.4), (r*.75, head-y0-.15), (r*.3, head-y0), (0, head-y0)], X, y0, z, 'y', 28, 'grey')
    for v in (y0+1.8, collar-2.0): p.tube([(X+(r+.01)*math.sin(a), v, z+(r+.01)*math.cos(a)) for a in [2*pi*i/28 for i in range(28)]], .035, 5, 'grey', closed=True)
    v = collar+2.2; o = ring_of(X, z, r+.75, n=26); deck_plate(p, o, v, .07, 'dark'); lines_on(p, o+[o[0]], v, h=.95, every=1.0); [(p.push(T(X, v-.07, z) @ RY(a)), web(p, [(r*.8, -.7), (r*.8, 0), (r+.7, 0), (r+.7, -.06)], .04), p.pop()) for a in [2*pi*i/6 for i in range(6)]]
    p.push(T(X, 0, z) @ RY(yaw+pi)); p.rungs(0, y0+.6, collar-1.1, r, 'z+', .42, .34, .12); p.rungs(0, collar+.6, head-.6, r*.8, 'z+', .38, .34, .1); p.box(.9, 1.1, .7, 0, v+.55, r+.2, .05, 'grey'); p.pop()
    with p.at(T(X, 0, z) @ RY(yaw)):
        a, b = Vector((0, collar+.15, r*1.5)), Vector((0, reach[1], reach[0])); n = max(8, int((b-a).length/1.1)); W = lambda t: lerp(.55, .22, t); H = lambda t: .42*math.sin(pi*min(1, .12+t*.95))**.6+.1; u = (b-a).normalized(); up = Vector((0, u.z, -u.y)); P_ = lambda t, i: a.lerp(b, t)+Vector(((1, -1, -1, 1)[i]*W(t), 0, 0))+up*((1, 1, -1, -1)[i]*H(t))
        for i in range(4):
            p.tube([tuple(P_(k/n, i)) for k in range(n+1)], .06, 6, 'grey'); j = (i+1) % 4
            for k in range(n): p.rod(tuple(P_(k/n, i if k % 2 else j)), tuple(P_((k+1)/n, j if k % 2 else i)), .032, 5, 'grey'); p.rod(tuple(P_((k+1)/n, i)), tuple(P_((k+1)/n, j)), .032, 5, 'grey')
        for q in (-.2, .2): p.rod((q, head-.3, r*.5), (q, reach[1]+.3, reach[0]-.2), .035, 5, 'grey'); p.rod((q, collar+1.6, r*1.1), (q*.6, reach[1], reach[0]-.4), .018, 4, 'rail')
        p.lathe([(.32, -.14), (.32, .14)], 0, reach[1], reach[0], 'x', 20, 'dark'); [p.beam((q*.24, reach[1]-.3, reach[0]-.5), (q*.24, reach[1]+.1, reach[0]+.25), .07, .3, 'grey') for q in (1, -1)]; h = reach[1]-2.2; p.rod((0, reach[1]-.2, reach[0]+.3), (0, h, reach[0]+.3), .02, 4, 'rail'); p.box(.24, .42, .3, 0, h-.2, reach[0]+.3, .05, 'dark'); p.tube([(0, h-.4, reach[0]+.3), (0, h-.62, reach[0]+.3), (0, h-.72, reach[0]+.42), (0, h-.6, reach[0]+.55)], .045, 6, 'dark')


KINDS = {'t356t1': (lambda b, g: turret14t(b, g, 1), 2), 't356t2': (lambda b, g: turret14t(b, g, 2), 2), 't356t3': (lambda b, g: turret14t(b, g, 3), 2), 's76s': (three50s, 1), 't356c6': (turret14n, 3), 's51o': (lambda b, g: five51(b, g, False), 1), 't356c4': (turret14p, 3), 't356c4k': (lambda b, g: turret14p(b, g, True), 3), 't406c5': (turret16c, 2), 't406c5p': (turret16cp, 2), 's51f': (five51, 1), 't356c5': (turret14c, 3), 't356c5p': (turret14cp, 3)}
