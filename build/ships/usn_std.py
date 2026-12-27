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
    rear is cut up from below; `point`: how far its rear plate stands out in the middle."""
    def __init__(s, b, W, F0, F1, H, under=1.4, point=.3, y0=.06, crown=.08, face=None):
        s.b, s.W, s.F0, s.F1, s.H, s.R = b, table(W), F0, F1, H, W[0][0]; s.K = [z for z, _ in W[1:] if z < F1-.2]; s.face = face; s.pt = point; s.pt = point
        fz = s.fz = lambda y: lerp(F0, F1, max(0, min(1, (y-.3)/(H-.3)))); s.lean = math.atan2(F0-F1, H-.3)
        def ring(o, y):
            r = s.R+under*max(0, 1-y/1.1); half = [(s.w(fz(y))-o*.6, y, fz(y)-o)]+[(s.W(z)-o, y, z) for z in reversed(s.K)]+[(s.W(r)-o, y, r+o), (.01, y, r-point+o)]; return half+[(-x, y_, z) for x, y_, z in reversed(half[:-1])]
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


def five51(b, g):
    """The 5-inch/51 behind its shutter: a round shield plate that turns with it, the slide, the long barrel."""
    ty, tz = 1.12, 0.0; b.lathe([(0, 0), (.95, 0), (.95, .06), (.62, .16), (.5, .55), (.62, .72), (0, .72)], ax='y', seg=30, mat='grey'); b.bolts(18, .86, 0, .07, 0, r=.026)
    for q in (-1, 1): b.side([(-.5, .68), (.5, .68), (.34, ty+.16), (.12, ty+.24), (-.24, ty+.22)], .1, q*.36, mat='grey', c=.02); b.cyl(.14, .14, q*.44, ty, tz, 'x', 16, .015, 'grey'); b.beam((q*.4, .8, -.2), (q*.95, .8, -.35), .06, .06, 'grey'); b.handwheel(.18, q*.98, .92, -.3, ax='z', mat='dark'); b.cyl(.045, .6, q*.62, ty+.42, .1, 'z', 10, .01, 'dark'); b.beam((q*.45, ty+.1, .1), (q*.62, ty+.38, .1), .05, .05, 'grey')
    n = 11; A = [lerp(-1.02, 1.02, i/(n-1)) for i in range(n)]; R = 1.45
    for e, (y0, y1) in enumerate(((.12, .82), (1.5, 1.98))): b.add([(R*math.sin(a), y, R*math.cos(a)) for y in (y0, y1) for a in A], [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); b.add([((R-.05)*math.sin(a), y, (R-.05)*math.cos(a)) for y in (y0, y1) for a in A], [(i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey'); b.tube([(R*math.sin(a), y1 if e == 0 else y0, R*math.cos(a)) for a in A], .03, 5, 'grey')
    for q in (-1, 1): b.add([(R*math.sin(q*a), y, R*math.cos(a)) for a in (.24, .5, .76, 1.02) for y in (.8, 1.52)], [((0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5))[k] if q > 0 else ((0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6))[k] for k in (0, 1, 2)], 'grey'); b.beam((q*.36, .66, .4), (R*math.sin(q*.5), .5, R*math.cos(.5)), .07, .07, 'grey')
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


KINDS = {'t406c5': (turret16c, 2), 't406c5p': (turret16cp, 2), 's51f': (five51, 1)}
