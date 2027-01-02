"""What the Imperial Navy's twin high-angle mountings share: a shield or a house bent from plates, cut by a long slot for each gun so that it can point straight up, a curved plate that lifts with the gun and keeps the slot shut behind it, the two fat cylinders over each barrel. The outside only: whatever is behind a plate is a plain solid."""
from trshield import *
from smallguns import wheel, scope, pad, rails
from rnopen import cyl, tube_
from scaled import *
from mathutils.geometry import tessellate_polygon
class Bent:
    """A section, foot to back (y, z), and places along it."""
    def __init__(s, Q): s.Q = [V((0, *p)) for p in Q]; s.D = [0.0]; [s.D.append(s.D[-1]+(b-a).length) for a, b in zip(s.Q, s.Q[1:])]
    def at(s, v):
        i = next((k for k in range(len(s.D)-1) if s.D[k+1] >= v-1e-9), len(s.D)-2); a, b = s.Q[i], s.Q[i+1]; d = (b-a).normalized(); return a.lerp(b, (v-s.D[i])/(s.D[i+1]-s.D[i])), V((0, d.z, -d.y))
    def part(s, v0, v1): return [s.at(v0)]+[(p, ((s.at(max(0, d-.01))[1]+s.at(min(s.D[-1], d+.01))[1])/2).normalized()) for p, d in zip(s.Q, s.D) if v0+1e-4 < d < v1-1e-4]+[s.at(v1)]
    def v_z(s, z): return next(lerp(s.D[i], s.D[i+1], (z-a.z)/(b.z-a.z)) for i, (a, b) in enumerate(zip(s.Q, s.Q[1:])) if b.z > a.z and a.z-1e-9 <= z <= b.z+1e-9)
    def sheet(s, h, x0, x1, v0, v1, t=.022, riv=(1, 1, 1, 1), step=.13, r=.011):
        """A bent plate between x0 and x1, its edges riveted: left, right, foot, head."""
        L = s.part(v0, v1); m = len(L); O = [V((x, p.y, p.z)) for p, n in L for x in (x0, x1)]; I = [V((x, p.y, p.z))-n*t for p, n in L for x in (x0, x1)]; k = 2*m; F = []
        for j in range(m-1): a = 2*j; F += [(a, a+1, a+3, a+2), (k+a, k+a+2, k+a+3, k+a+1), (a, a+2, k+a+2, k+a), (a+1, k+a+1, k+a+3, a+3)]
        h.add(O+I, F+[(0, k, k+1, 1), (k-2, k-1, 2*k-1, 2*k-2)])
        if not U.LOD:
            for on, x in zip(riv, (x0+.045, x1-.045)):
                if on: n_ = int((v1-v0-.08)/step); [h.rivet(V((x, p.y, p.z)), n, r) for i in range(n_+1) for p, n in [s.at(lerp(v0+.04, v1-.04, i/max(1, n_)))]]
            for on, v in zip(riv[2:], (v0+.045, v1-.045)):
                if on: n_ = int((x1-x0-.08)/step); p, n = s.at(v); [h.rivet(V((lerp(x0+.045, x1-.045, i/max(1, n_)), p.y, p.z)), n, r) for i in range(n_+1)]
    def lip(s, h, x, v0, v1, r=.016): h.tube([V((x, p.y, p.z)) for p, n in s.part(v0, v1)], r, 6 if not U.LOD else 3)
    def frame(s, x, v): p, n = s.at(v); return F_(V((x, p.y, p.z)), n, (s.at(min(s.D[-1], v+.03))[0]-s.at(max(0, v-.03))[0]))
def shutter(g, T0, x, w, r, a0, a1, mat='paint', t=.022):
    """The plate that lifts with a gun behind its slot."""
    hi = not U.LOD; n = 22 if hi else 9; A = [math.radians(lerp(a0, a1, i/n)) for i in range(n+1)]; P = lambda e, r_, a: T0+V((x+e*w, r_*math.cos(a), r_*math.sin(a))); m = n+1
    g.add([P(e, r_, a) for r_ in (r, r-t) for a in A for e in (-1, 1)], [f for j in range(n) for a in (2*j,) for f in ((a, a+1, a+3, a+2), (2*m+a, 2*m+a+2, 2*m+a+3, 2*m+a+1), (a, a+2, 2*m+a+2, 2*m+a), (a+1, 2*m+a+1, 2*m+a+3, a+3))]+[(0, 2*m, 2*m+1, 1), (2*m-2, 2*m-1, 4*m-1, 4*m-2)], mat)
    [g.add([T0+V((x+e*w, 0, 0))]+[P(e, r-.001, a) for a in A], [(0, j+1, j+2) for j in range(n)], 'dark') for e in (-1, 1)]; hi and [g.rivets([P(e*.86, r, a) for a in A], lambda p: (p-T0-X*(p.x-T0.x)).normalized(), .10, .009) for e in (-1, 1)]
def capsule(g, p, y0, y1, r, mat='paint'):
    """A cylinder with a round nose, its collar where it leaves the shield."""
    k = 7 if not U.LOD else 3; g.lathe([(0, y0), (r, y0), (r, y1-r)]+[(r*math.cos(a), y1-r+r*math.sin(a)) for a in [pi/2*i/k for i in range(1, k+1)]], p, Y, U.sg(24), mat); g.lathe([(r, y1-r*1.7), (r+.010, y1-r*1.65), (r+.010, y1-r*1.35), (r, y1-r*1.3)], p, Y, U.sg(24), mat)
def grabs(h, F, n=1, w=.24, d=.07, step=.27): [grab(h, F @ Matrix.Translation(V((0, k*step, 0))), w, d, .011) for k in range(n)]
def roundport(h, p, n, r=.12, cover=True):
    """A round light in its rim, the cover hinged up over it."""
    n = V(n).normalized(); h.lathe([(r*.74, 0), (r*.74, .03), (r, .034), (r+.02, .028), (r+.02, 0)], p, n, U.sg(24)); h.lathe([(0, .012), (r*.74, .012)], p, n, U.sg(18), 'glass'); u = Z-n*n.z; u.normalize()
    if cover: c = V(p)+u*(r+.02)+n*.03; d = (n*.88-u*.34).normalized(); h.lathe([(0, 0), (r, 0), (r, .016), (0, .020)], c+d*r, d.cross(u.cross(n)).normalized(), U.sg(22)); h.box((.10, .04, .04), F_(c, n, u), c=.006 if not U.LOD else 0)
def well(h, B, T0, x, w, r, va, vb):
    """The cheeks either side of a slot and its sill, from the plate in to the curved one that lifts."""
    hi = not U.LOD; L = [p for p, n in B.part(va, vb)]; c = V((0, T0.y, T0.z)); an = lambda p: math.atan2(p.z-c.z, p.y-c.y); a0, a1 = an(L[0]), an(L[-1]); k = 18 if hi else 7; A = [c+V((0, math.cos(a), math.sin(a)))*r for a in [lerp(a1, a0, i/k) for i in range(k+1)]]; P = L+A
    for e in (-1, 1): h.add([V((x+e*w, p.y, p.z)) for p in P], [tuple(t) for t in tessellate_polygon([P])], 'paint')
    for a, b in ((L[0], A[-1]), (L[-1], A[0])): h.add([V((x+s*w, p.y, p.z)) for p in (a, b) for s in (-1, 1)], [(0, 1, 3, 2)], 'paint')
