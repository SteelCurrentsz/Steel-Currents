"""Steel Currents: Naval Battles. The toolkit every ship here is drawn with: the
escort carriers' (build/cve/) with what warships want added -- rounder scuttles and
doors, for a ship that is looked at from close by."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cve'))
import ship
from ship import *                       # noqa: F401,F403,E402
from kit import rrect, AX                # noqa: F401,E402

SIDES = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}


def breaks(o, c, closed=False, least=6.0, most=100.0):
    """An outline with each corner between two flat plates taken off by a narrow facet, `c` metres back along each. The plates
    either side then shade as flat as they are (normals go by area), and the corner itself takes the light. Where an outline
    is already a curve of short lengths it is left alone."""
    n = len(o); out = []
    for i, (x, z) in enumerate(o):
        if not closed and i in (0, n-1): out.append((x, z)); continue
        (ax, az), (bx, bz) = o[i-1], o[(i+1) % n]; ux, uz, vx, vz = x-ax, z-az, bx-x, bz-z; l, m = math.hypot(ux, uz), math.hypot(vx, vz)
        if min(l, m) < c*4: out.append((x, z)); continue
        t = abs(math.degrees(math.atan2(ux*vz-uz*vx, ux*vx+uz*vz)))
        out += [(x-ux/l*c, z-uz/l*c), (x+vx/m*c, z+vz/m*c)] if least < t < most else [(x, z)]
    return out


class P(ship.P):
    brk = 0.0                                                 # how far a plate's corner is taken off (run.py sets it from a ship's CRISP)
    port_seg = 16; door_seg = 3                               # how round a scuttle is, and a door's corners
    def __init__(s, *a, **k): super().__init__(*a, **k); s.rec = []

    # every wall, deck and tub she is built with is noted where it stands, for her fitting out (fitout.py)
    def note(s, kind, V, n, *more): w = [tuple(s.stack[-1] @ Vector(v)) for v in V]; s.rec.append((kind, w[:n], w[n:2*n], *more))

    def prism(s, poly, y0, y1, mat=None, bottom=True, top=True):
        if s.brk and len(poly) > 2: poly = breaks([tuple(q) for q in poly], s.brk, True)
        super().prism(poly, y0, y1, mat, bottom, top); n = len(poly)
        if n > 2: s.note('prism', s.ends(poly, y0, y1), n, mat or s.mat, top, bottom, None)

    def ends(s, poly, y0, y1):
        a = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(poly, poly[1:]+poly[:1])); poly = poly[::-1] if a > 0 else poly; f = lambda y, q: y(*q) if callable(y) else y
        return [(x, f(y0, (x, z)), z) for x, z in poly]+[(x, f(y1, (x, z)), z) for x, z in poly]

    def wall(s, pts, y0, y1, th=.05, mat=None, closed=False):
        if s.brk and len(pts) > 2: pts = breaks([tuple(q) for q in pts], s.brk, closed)
        k = len(s.V); super().wall(pts, y0, y1, th, mat, closed); V = s.V[k:]; q = lambda j: [tuple(v) for v in V[j::4]]; s.rec.append(('wall', q(0), q(1), closed, q(3), q(2)))

    def lathe(s, prof, x=0, y=0, z=0, ax='z', seg=32, mat=None, a0=0, a1=2*pi, r=None):
        super().lathe(prof, x, y, z, ax, seg, mat, a0, a1, r)
        if ax != 'y' or r is not None or (mat or s.mat) != 'grey' or abs(a1-a0-2*pi) > 1e-6: return
        for (r0, u), (r1, v) in zip(prof, prof[1:]):
            if min(r0, r1) > .7 and abs(r0-r1) < .02 and abs(u-v) > 1.0: R = max(r0, r1); c = [(x+R*math.cos(t), z+R*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]]; s.note('tube', [(a, y+min(u, v), b) for a, b in c]+[(a, y+max(u, v), b) for a, b in c], 24)

    def port(s, x, y, z, side, r=.16):
        """A scuttle: its rim, standing off her plating, the glass well in, the rim's bolts."""
        s.rec.append(('hole', tuple(s.stack[-1] @ Vector((x, y, z))), r+.14))
        with s.at(T(x, y, z) @ RY(SIDES[side] if isinstance(side, str) else side)):
            s.lathe([(r+.055, -.03), (r+.055, .025), (r+.042, .035), (r, .035), (r, .008)], seg=s.port_seg, mat='grey')
            s.lathe([(r, .009), (0, .009)], seg=s.port_seg, mat='glass')
            if r < .13: return
            a = [(-1+2*i/6)*1.15 for i in range(7)]; q = [((r+.075)*math.sin(t), (r+.075)*math.cos(t)) for t in a]; k = len(q)      # the rigol over it, and its cover's hinge and dogs
            s.add([(u, v, .0) for u, v in q]+[(u*1.04, v*1.04-.012, .085) for u, v in q]+[(u*.955, v*.955, .0) for u, v in q]+[(u*1.0, v*1.0-.012, .085) for u, v in q], [f for i in range(k-1) for f in ((i, i+1, k+i+1, k+i), (3*k+i, 3*k+i+1, 2*k+i+1, 2*k+i), (k+i, k+i+1, 3*k+i+1, 3*k+i))]+[(0, k, 3*k, 2*k), (3*k-1, 4*k-1, 2*k-1, k-1)], 'grey')
            for t in (2.2, -2.2): s.beam(((r+.02)*math.sin(t), (r+.02)*math.cos(t), .05), ((r+.085)*math.sin(t), (r+.085)*math.cos(t), .05), .03, .03, 'dark')

    def door(s, x, y, z, side, w=.72, h=1.65, mat='grey'):
        """A watertight door on a wall: its frame, its round-cornered leaf, hinges, dogs and the stiffening pressed in it. y its sill."""
        with s.at(T(x, y, z) @ RY(SIDES[side])):
            def leaf(r_, z0, z1, c):                      # its face, eased round its edge; nothing on its back, which is never seen
                a = rrect(-w/2-r_, -r_, w/2+r_, h+r_, .15+r_, s.door_seg); k = len(a); cx, cy = 0, h/2; f = lambda q, d: (q[0]-d*(1 if q[0] > cx else -1), q[1]-d*(1 if q[1] > cy else -1))
                V = [(*q, z0) for q in a]+[(*q, z1-c) for q in a]+[(*f(q, c), z1) for q in a]
                s.add(V, [(i+o, (i+1) % k+o, (i+1) % k+o+k, i+o+k) for o in (0, k) for i in range(k)]+[tuple(range(2*k, 3*k))], mat)
            leaf(.07, -.02, .045, .008); leaf(0, .03, .082, .014); leaf(-.1, .07, .096, .008)
            for k in (.16, .5, .84): s.cube(.13, .045, .035, w/2-.0, h*k, .092, 'dark')
            s.cube(w+.2, .03, .12, 0, h+.13, .05, mat); s.cube(w*.9, .035, .16, 0, -.1, .06, mat)               # the drip strip over it, the step at its sill
            for q in (-.3, .3): s.beam((w*q, h+.012, .08), (w*q, h-.07, .11), .022, .022, 'dark'); s.beam((w*q, -.012, .08), (w*q, .07, .11), .022, .022, 'dark')
            for k in (.2, .8): s.cube(.1, .06, .05, -w/2-.0, h*k, .08, mat); s.cube(.045, .11, .045, -w/2-.035, h*k, .075, 'dark')
            s.tube([(w*.22, h*.44, .09), (w*.22, h*.44, .135), (w*.22, h*.58, .135), (w*.22, h*.58, .09)], .011, 5, 'dark')

    def whaleboat(s, x, y, z, L=7.92, B=2.24, H=1.05, yaw=0, cover=False, mat='grey', gripes=()):
        """A 26-foot motor whaleboat, keel at y: fine at both ends, her stem and sternpost raked, lapstrake lands along
        her side, thwarts, engine box, rudder and tiller; `gripes`: where, along her, the bands hold her down."""
        n, m = 22, 8
        def at(t, u):                                    # u: 0 at her keel, 1 at her gunwale
            a = abs(t); b = B/2*max(.014, (1-a**2.15)**.92 if a < 1 else 0); k = .34*a**4; sh = H+.36*a*a; full = lerp(.62, 1.25, a)
            return (max(.014, b*math.sin(pi/2*min(1, 1.12*u))**full) if u else .028, lerp(k, sh, u**1.35), t*(L/2)*(1-.085*(1-u)**1.6*a**6))
        T_ = [math.sin(pi/2*(-1+2*i/n)*.985)/math.sin(pi/2*.985) for i in range(n+1)]
        with s.at(T(x, y, z) @ RY(yaw)):
            R = [[at(t, j/m) for j in range(m+1)] for t in T_]; w = m+1
            for th, md in ((0, mat), (.035, mat)):
                for sg in (1, -1):
                    V = [(sg*max(.012, a-th), b+(th if j < 2 else 0), c*(1-.006*(th > 0))) for r in R for j, (a, b, c) in enumerate(r)]; F = []
                    for i in range(n):
                        for j in range(m): q = (i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j); F.append(q if (sg > 0) == (th > 0) else q[::-1])
                    s.add(V, F, md)
            for sg in (-1, 1):
                s.tube([(sg*r[-1][0], r[-1][1], r[-1][2]) for r in R], .045, 6, 'wood')
                for u in (.8, .62): s.tube([(sg*(at(t, u)[0]+.004), *at(t, u)[1:]) for t in T_], .012, 4, mat)
            s.tube([(0, r[0][1]-.03, r[0][2]) for r in R], .04, 5, mat)
            for e in (-1, 1): s.tube([(0, *at(e, u)[1:]) for u in (0, .2, .45, .7, 1)]+[(0, at(e, 1)[1]+.12, at(e, 1)[2]+e*.02)], .04, 6, mat)
            t = -1; a, b, c = at(-1, .75); s.side([(c-.04, .42), (c-.04, b+.2), (c-.3, b+.12), (c-.42, .55)], .045, 0, mat='wood'); s.beam((0, b+.26, c-.18), (0, b+.34, c+.9), .05, .05, 'wood')
            s.cyl(.1, .06, 0, .42, -L*.41, 'z', 10, .01, 'dark')
            if cover:
                C = []; F = []; k = 6
                for i, t in enumerate(T_):
                    a, b, c = at(t, 1); C += [(a*math.sin(q), b+.03+.34*(1-abs(t)**3)*math.cos(q)**1.0, c) for q in [lerp(-pi/2, pi/2, j/k) for j in range(k+1)]]
                for i in range(n):
                    for j in range(k): F.append((i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1))
                s.add(C, F, 'canvas')
            else:
                fl = [(at(t, .34)[0]*.96, .36, at(t, .34)[2]) for t in T_[2:-2]]; k = len(fl)
                s.add([q for q in fl]+[(-a, b, c) for a, b, c in fl], [(i, k+i, k+i+1, i+1) for i in range(k-1)], 'wood')
                for t in (-.62, -.36, .3, .56): a, b, c = at(t, .8); s.cube(2*a-.05, .045, .26, 0, b, c, 'wood')
                s.box(.8, .56, 1.35, 0, .64, -.25, .04, 'grey'); s.cyl(.05, .42, .2, 1.1, -.5, 'y', 10, .008, 'dark')
                for q in (-.45, .15, .5): s.cyl(.028, L*.52, q, at(.3, .86)[1]+.05, 0, 'z', 7, .004, 'wood')
            for g in gripes:                              # bands of sword mat over her, set up to the chocks
                t = g/(L/2); up = [(q[0]+w, q[1], q[2]) for u, w in ((.41, 0), (.5, 0), (.6, .004), (.8, .012), (.93, .042), (1, .05)) for q in (at(t, u),)]; rise = .36*(1-abs(t)**3) if cover else .02
                s.tube([(-(a+.014), b, g) for a, b, c in up]+[(up[-1][0]*math.sin(q), up[-1][1]+.045+rise*math.cos(q), g) for q in (-1.1, -.55, 0, .55, 1.1)]+[(a+.014, b, g) for a, b, c in reversed(up)], .02, 5, 'canvas', sq=(.09, .02))

    def handwheel(s, R, x, y, z, ax='x', mat=None, spokes=4, knob=True, t=None, r=None):
        """A handwheel, light: a rim of five sides, its spokes and hub."""
        t = t or R*.08
        with s.at(T(x, y, z) @ (r or Matrix.Identity(4)) @ AX[ax]):
            s.lathe([(R+t*math.cos(2*pi*i/5), t*math.sin(2*pi*i/5)) for i in range(6)], seg=14, mat=mat)
            for i in range(2): a = pi*i/2; s.beam((R*math.cos(a), R*math.sin(a), 0), (-R*math.cos(a), -R*math.sin(a), 0), t*1.1, t*.8, mat)
            s.lathe([(t*1.7, -t), (t*1.7, t), (0, t)], seg=8, mat=mat)

    def bolt(s, x, y, z, r=.02, h=None, ax='y', mat=None, seg=6, turn=0):
        """A bolt head: its six sides and its flat."""
        h = h or r*.9; s.lathe([(r*1.05, 0), (r*.95, h), (0, h)], x, y, z, ax, seg, mat, turn, turn+2*pi)
