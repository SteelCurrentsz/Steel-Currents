"""Steel Currents: Naval Battles. The escort carriers' toolkit.

The game's frame throughout: metres, +Z her bow, +Y up, +X to port, waterline
y = 0. `P` is the coast guns' Part (build/batteries/source/kit.py) with what a
ship wants added: plates, tubs, catwalks, rails, doors, rafts, boats, masts."""
import math, os, sys
import bpy                                                 # noqa: F401  (mathutils comes with it)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'batteries', 'source'))
from kit import Part, T, RX, RY, RZ, circ, arc, turn_out   # noqa: E402,F401
from mathutils import Vector, Matrix                       # noqa: E402

pi, D = math.pi, math.radians


def lerp(a, b, t): return a + (b - a) * t


def table(rows):
    """A smooth curve through [(at, value)...]: monotone cubic, so it never bulges past what it is given."""
    X = [r[0] for r in rows]; Y = [r[1] for r in rows]; n = len(X)
    d = [(Y[i+1]-Y[i]) / (X[i+1]-X[i]) for i in range(n-1)]
    m = [d[0]] + [0 if d[i-1]*d[i] <= 0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1, n-1)] + [d[-1]]

    def f(x):
        if x <= X[0]: return Y[0]
        if x >= X[-1]: return Y[-1]
        i = 0
        while x > X[i+1]: i += 1
        h = X[i+1]-X[i]; t = (x-X[i])/h
        return ((1+2*t)*(1-t)**2*Y[i] + t*(1-t)**2*h*m[i] + t*t*(3-2*t)*Y[i+1] + t*t*(t-1)*h*m[i+1])
    return f


class P(Part):
    def __init__(s, *a, **k):
        super().__init__(*a, **k); s.mat = 'grey'

    # --- plates and prisms -------------------------------------------------------
    def prism(s, poly, y0, y1, mat=None, bottom=True, top=True):
        """A solid standing on the outline [(x, z)...], from y0 up to y1 (either may be fn(x, z))."""
        n = len(poly)
        a = sum(poly[i][0]*poly[(i+1) % n][1]-poly[(i+1) % n][0]*poly[i][1] for i in range(n))
        if a > 0: poly = poly[::-1]            # wound so its sides look out
        f0 = y0 if callable(y0) else (lambda x, z: y0); f1 = y1 if callable(y1) else (lambda x, z: y1)
        V = [(x, f0(x, z), z) for x, z in poly] + [(x, f1(x, z), z) for x, z in poly]
        F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]
        if top: F.append(tuple(range(n, 2*n)))
        if bottom: F.append(tuple(range(n))[::-1])
        s.add(V, F, mat)

    def slab(s, x0, x1, y0, y1, z0, z1, mat=None):
        s.cube(abs(x1-x0), abs(y1-y0), abs(z1-z0), (x0+x1)/2, (y0+y1)/2, (z0+z1)/2, mat)

    def wall(s, pts, y0, y1, th=.05, mat=None, closed=False):
        """A plate wall of thickness th standing along [(x, z)...], outer face on the line given."""
        n = len(pts); m = n if closed else n-1
        out = []
        for i in range(n):
            a = pts[i-1] if (i or closed) else pts[i]; b = pts[(i+1) % n] if (i < n-1 or closed) else pts[i]
            p = pts[i]
            u = (p[0]-a[0], p[1]-a[1]); v = (b[0]-p[0], b[1]-p[1])
            lu = math.hypot(*u) or 0; lv = math.hypot(*v) or 0
            if lu < 1e-9: u, lu = v, lv
            if lv < 1e-9: v, lv = u, lu
            n1 = (-u[1]/lu, u[0]/lu); n2 = (-v[1]/lv, v[0]/lv)
            q = (n1[0]+n2[0], n1[1]+n2[1]); l = math.hypot(*q) or 1; q = (q[0]/l, q[1]/l)
            k = th / max(.4, q[0]*n1[0]+q[1]*n1[1])
            out.append((p[0]+q[0]*k, p[1]+q[1]*k))
        f0 = y0 if callable(y0) else (lambda x, z: y0); f1 = y1 if callable(y1) else (lambda x, z: y1)
        V = []
        for (a, b) in zip(pts, out):
            V += [(a[0], f0(*a), a[1]), (a[0], f1(*a), a[1]), (b[0], f1(*a), b[1]), (b[0], f0(*a), b[1])]
        F = []
        for i in range(m):
            j = (i+1) % n; a, b = i*4, j*4
            for k in range(4): F.append((a+k, a+(k+1) % 4, b+(k+1) % 4, b+k))
        if not closed: F += [(3, 2, 1, 0), ((n-1)*4, (n-1)*4+1, (n-1)*4+2, (n-1)*4+3)]
        s.add(V, F, mat)

    def rod(s, a, b, r=.03, sec=5, mat=None):
        s.tube([a, b], r, sec, mat)

    def beam(s, a, b, w, h, mat=None):
        s.tube([a, b], 1, mat=mat, sq=(w, h))

    # --- her fittings ---------------------------------------------------------------
    def rail(s, pts, h=1.0, wires=3, every=1.8, mat='rail', closed=False):
        """Stanchions and wires along points at their feet; slack wires drawn taut."""
        q = [Vector(p) for p in pts] + ([Vector(pts[0])] if closed else [])
        for k in range(wires):
            y = h*(k+1)/wires
            s.tube([p+Vector((0, y, 0)) for p in q], .016, 3, mat)
        for i, (a, b) in enumerate(zip(q, q[1:])):
            n = max(1, round((b-a).length/every))
            for j in range(n + (1 if i == len(q)-2 and not closed else 0)):
                p = a+(b-a)*(j/n); s.tube([p, p+Vector((0, h, 0))], .022, 4, mat)

    def door(s, x, y, z, side, w=.72, h=1.65, mat='grey'):
        """A watertight door on a wall. side: 'x+', 'x-', 'z+', 'z-', the way it looks. y its sill."""
        r = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}[side]
        with s.at(T(x, y, z) @ RY(r)):
            c = .12
            f = lambda g: [(-w/2-g+c, -g), (w/2+g-c, -g), (w/2+g, -g+c), (w/2+g, h+g-c), (w/2+g-c, h+g), (-w/2-g+c, h+g), (-w/2-g, h+g-c), (-w/2-g, -g+c)]
            s.plate(f(.07), .06, m=T(0, 0, .02), c=0, mat=mat)
            s.plate(f(0), .05, m=T(0, 0, .065), c=.012, mat=mat)
            for k in (.22, .5, .78):
                for q in (-1, 1): s.cube(.1, .035, .05, q*(w/2-.02), h*k, .1, 'dark')
            for k in (.25, .75): s.cube(w*.8, .05, .03, 0, h*k, .1, mat)

    def port(s, x, y, z, side, r=.16):
        """A scuttle: a rim and a dark glass, standing on her plating."""
        a = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}[side] if isinstance(side, str) else side
        with s.at(T(x, y, z) @ RY(a)):
            s.lathe([(r+.05, -.03), (r+.05, .035), (r, .035), (r, .015)], seg=10, mat='grey')
            s.lathe([(r, .015), (0, .015)], seg=10, mat='glass')

    def window(s, x, y, z, side, w, h):
        a = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}[side] if isinstance(side, str) else side
        with s.at(T(x, y, z) @ RY(a)):
            for (a_, b_, c_, d_) in ((0, h/2+.03, w+.12, .06), (0, -h/2-.03, w+.12, .06), (w/2+.03, 0, .06, h), (-w/2-.03, 0, .06, h)):
                s.cube(c_, d_, .06, a_, b_, .02, 'grey')
            s.cube(w, h, .03, 0, 0, .0, 'glass')

    def raft(s, x, y, z, w=1.5, l=2.7, r=.19, tilt=None, mat='canvas'):
        """A Carley or balsa float: a fat oval ring and its slatted floor, hung at `tilt`."""
        with s.at(T(x, y, z) @ (tilt or Matrix.Identity(4))):
            a, b = w/2-r, l/2-r; c = min(a, b)*.75
            pts = []
            for cx, cz, a0 in ((a-c, b-c, 0), (-(a-c), b-c, pi/2), (-(a-c), -(b-c), pi), (a-c, -(b-c), 1.5*pi)):
                for k in range(4): t = a0+pi/2*k/3; pts.append((cx+c*math.cos(t), 0, cz+c*math.sin(t)))
            s.tube(pts, r, 6, mat, closed=True)
            for k in range(6): s.cube(w-2*r, .03, .1, 0, -.06, (k-2.5)*(l-2*r)/6.5, 'wood')
            for k in (-1, 1): s.cube(.06, .03, l-2*r, k*(w/2-r)*.6, -.09, 0, 'wood')

    def basket(s, x, y, z, l=2.4, w=.7, h=.7, yaw=0):
        """A floater net basket, its net rolled in it."""
        with s.at(T(x, y, z) @ RY(yaw)):
            for k in (0, .5, 1):
                yy = k*h
                s.tube([(-w/2, yy, -l/2), (w/2, yy, -l/2), (w/2, yy, l/2), (-w/2, yy, l/2)], .018, 3, 'rail', closed=True)
            n = max(2, round(l/.6))
            for i in range(n+1):
                for q in (-1, 1): s.cube(.035, h, .035, q*w/2, h/2, lerp(-l/2, l/2, i/n), 'rail')
                s.cube(w, .035, .035, 0, 0, lerp(-l/2, l/2, i/n), 'rail')
            s.lathe([(0, -l/2+.06), (w*.36, -l/2+.08), (w*.42, -l/4), (w*.38, 0), (w*.42, l/4), (w*.36, l/2-.08), (0, l/2-.06)], 0, h*.5, 0, 'z', 7, 'canvas')

    def bitts(s, x, y, z, yaw=0, r=.17, h=.6):
        with s.at(T(x, y, z) @ RY(yaw)):
            s.cube(.62, .08, 1.5, 0, .04, 0, 'grey')
            for q in (-1, 1): s.lathe([(r*1.1, .06), (r, .14), (r, h-.1), (r*1.28, h-.06), (r*1.28, h), (0, h+.02)], 0, 0, q*.42, 'y', 10, 'grey')

    def chock(s, x, y, z, yaw=0):
        with s.at(T(x, y, z) @ RY(yaw)):
            s.cube(.28, .1, 1.1, 0, .05, 0, 'grey')
            for q in (-1, 1): s.tube([(0, .1, q*.5), (0, .38, q*.46), (0, .46, q*.22), (0, .4, q*.1)], .07, 6, 'grey')

    def vent(s, x, y, z, r=.3, h=1.1, yaw=0):
        """A mushroom ventilator."""
        s.lathe([(r*.75, 0), (r*.7, h*.7), (r*1.3, h*.72), (r*1.35, h*.82), (r*.9, h), (0, h*1.04)], x, y, z, 'y', 10, 'grey')

    def locker(s, x, y, z, w, h, d, yaw=0, mat='grey'):
        with s.at(T(x, y, z) @ RY(yaw)):
            s.cube(w, h-.06, d, 0, h/2, 0, mat); s.cube(w+.06, .05, d+.06, 0, h, 0, mat)
            for q in (-1, 1): s.cube(.06, .12, .04, q*w*.3, h-.14, d/2+.03, 'dark')

    def reel(s, x, y, z, w=1.0, r=.36, yaw=0):
        """A hose or wire reel on its stand."""
        with s.at(T(x, y, z) @ RY(yaw)):
            for q in (-1, 1):
                s.cyl(r, .04, q*w/2, r+.15, 0, 'x', 12, 0, 'grey'); s.beam((q*(w/2+.05), 0, -.25), (q*(w/2+.05), r+.15, 0), .05, .05, 'grey'); s.beam((q*(w/2+.05), 0, .25), (q*(w/2+.05), r+.15, 0), .05, .05, 'grey')
            s.cyl(r*.75, w-.04, 0, r+.15, 0, 'x', 12, 0, 'canvas')

    def stairs(s, a, b, w=.7, mat='grey'):
        """An inclined ladder from a (its foot) up to b, rails and treads."""
        A, B = Vector(a), Vector(b); d = B-A; flat = Vector((d.x, 0, d.z)); L = flat.length or 1e-6
        side = Vector((-flat.z/L, 0, flat.x/L)) if flat.length > 1e-4 else Vector((1, 0, 0))
        for q in (-1, 1):
            o = side*(q*w/2); s.beam(A+o, B+o, .04, .18, mat)
            s.tube([A+o+Vector((0, .9, 0)), B+o+Vector((0, .9, 0))], .02, 4, 'rail')
            for t in (.02, .5, .98): p = A+d*t+o; s.tube([p, p+Vector((0, .9, 0))], .018, 4, 'rail')
        n = max(3, int(abs(d.y)/.24)); r = math.atan2(flat.x, flat.z)
        for i in range(1, n+1): p = A+d*(i/(n+1)); s.cube(w-.04, .03, .2, p.x, p.y, p.z, mat, RY(r))

    def rungs(s, x, y0, y1, z, side, w=.4, step=.32, off=.12):
        """Rungs up a wall that looks to `side`."""
        a = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}[side]
        with s.at(T(x, 0, z) @ RY(a)):
            for q in (-1, 1): s.cube(.045, y1-y0, .03, q*w/2, (y0+y1)/2, off, 'rail')
            for i in range(int((y1-y0)/step)): s.cube(w, .025, .025, 0, y0+step*(i+.5), off, 'rail')

    def tub(s, x, y, z, r, h=1.15, a0=0, a1=2*pi, n=16, floor=True, th=.05, ribs=8, mat='grey'):
        """A gun tub: round floor, splinter shield, its rolled lip and stiffeners."""
        full = abs(a1-a0-2*pi) < 1e-6
        if floor: s.lathe([(0, -.1), (r, -.1), (r, 0), (0, 0)], x, y, z, 'y', n*2 if n < 12 else n, mat)
        q = [(x+r*math.cos(lerp(a0, a1, i/n)), z+r*math.sin(lerp(a0, a1, i/n))) for i in range(n+(0 if full else 1))]
        s.wall(q, y-.1, y+h, th, mat, closed=full)
        lip = [(a, y+h, b) for a, b in q]
        s.tube(lip, .045, 4, mat, closed=full)
        for i in range(ribs):
            a = lerp(a0, a1, (i+.5)/ribs)
            s.beam((x+(r+.05)*math.cos(a), y, z+(r+.05)*math.sin(a)), (x+(r+.05)*math.cos(a), y+h, z+(r+.05)*math.sin(a)), .05, .1, mat)

    def whaleboat(s, x, y, z, L=7.92, B=2.24, H=1.05, yaw=0, cover=False):
        """A 26 ft motor whaleboat, keel at y: planked double-ended hull, thwarts, engine box."""
        with s.at(T(x, y, z) @ RY(yaw)):
            n, m = 16, 7; rings = []
            for i in range(n+1):
                t = -1+2*i/n; b = B/2*max(.03, (1-abs(t)**2.6)); sh = H+.32*t*t; k = .28*abs(t)**3
                rings.append([(b*math.sin(pi/2*min(1, 1.15*j/m))**.8 if j else .03, lerp(k, sh, (j/m)**1.5), t*L/2) for j in range(m+1)])
            V, F = [], []
            for sg in (-1, 1):
                o = len(V)
                for r in rings: V += [(sg*a, b_, c) for a, b_, c in r]
                w = m+1
                for i in range(n):
                    for j in range(m):
                        q = (o+i*w+j, o+i*w+j+1, o+(i+1)*w+j+1, o+(i+1)*w+j); F.append(q if sg > 0 else q[::-1])
            s.add(V, F, 'grey')
            for sg in (-1, 1): s.tube([(sg*r[-1][0], r[-1][1], r[-1][2]) for r in rings], .05, 4, 'wood')
            s.tube([(0, r[0][1]-.05, r[0][2]) for r in rings], .05, 4, 'grey')
            if cover:
                V = []; F = []
                for i in range(n+1):
                    a, b_, c = rings[i][-1]; V += [(-a, b_+.02, c), (0, b_+.3*(1-abs(-1+2*i/n)**4), c), (a, b_+.02, c)]
                for i in range(n):
                    for j in (0, 1): F.append((i*3+j, i*3+3+j, i*3+4+j, i*3+1+j))
                s.add(V, F, 'canvas')
            else:
                fl = [(r[2][0]*.95, r[2][2]) for r in rings]
                s.add([(a, .34, c) for a, c in fl]+[(-a, .34, c) for a, c in fl], [(i, n+1+i, n+2+i, i+1) for i in range(n)], 'wood')
                for t in (-.66, -.4, .32, .6):
                    w = B*(1-abs(t)**2.6)*.93; s.cube(w, .05, .26, 0, H*.72, t*L/2, 'wood')
                s.cube(.75, .55, 1.3, 0, .62, -.25, 'grey'); s.cyl(.06, .5, .2, 1.05, -.4, 'y', 6, 0, 'dark')

    def davit(s, x, y, z, side, h=3.4, out=1.9, r=.11):
        """A round-bar davit, standing at (x, y, z), its head swung out to `side` (+1 port)."""
        s.lathe([(r*2, 0), (r*2, .1), (r*1.3, .5), (0, .5)], x, y, z, 'y', 8, 'grey')
        pts = [(x, y, z), (x, y+h*.62, z)] + [(x+side*out*(1-math.cos(a)), y+h*.62+h*.38*math.sin(a), z) for a in (D(22), D(45), D(68), D(90))]
        s.tube(pts, r, 7, 'grey'); s.cube(.16, .3, .16, x+side*out, y+h-.18, z, 'dark')
        s.tube([(x+side*out, y+h-.3, z), (x+side*out, y+h*.42, z)], .02, 3, 'dark')

    def cable(s, pts, r=.075, mat='dark'):
        """Stud-link anchor cable laid along points: links turn about."""
        q = [Vector(p) for p in pts]; step = r*5.2; carry = 0; k = 0
        for a, b in zip(q, q[1:]):
            d = b-a; L = d.length; u = d.normalized(); t = carry
            while t < L:
                c = a+u*t; v = u.cross(Vector((0, 1, 0))); v = v.normalized() if v.length > .1 else Vector((1, 0, 0))
                w = v if k % 2 else v.cross(u)
                s.tube([c-u*step*.5+w*r*.9, c+u*step*.5+w*r*.9, c+u*step*.62, c+u*step*.5-w*r*.9, c-u*step*.5-w*r*.9, c-u*step*.62], r*.48, 4, mat, closed=True)
                t += step; k += 1
            carry = t-L

    def searchlight(s, x, y, z, yaw=0, pitch=0, r=.32):
        with s.at(T(x, y, z) @ RY(yaw)):
            s.cyl(.09, .35, 0, .17, 0, 'y', 8, 0, 'grey'); s.beam((-r-.06, .3, 0), (r+.06, .3, 0), .08, .06, 'grey')
            for q in (-1, 1): s.beam((q*(r+.06), .3, 0), (q*(r+.06), .36+r, 0), .05, .1, 'grey')
            with s.at(T(0, .36+r, 0) @ RX(-pitch)):
                s.lathe([(0, -r*.95), (r*.6, -r*.9), (r, -r*.3), (r, r*.7), (r*.92, r*.7)], seg=12, mat='grey')
                s.lathe([(r*.92, r*.7), (0, r*.72)], seg=12, mat='glass')
                for k in range(-2, 3): s.cube(r*1.8*math.sqrt(1-(k/3)**2), .015, .03, 0, k*r/3, r*.74, 'dark')
