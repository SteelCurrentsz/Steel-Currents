"""The Royal Navy's 15-inch turret of 1915 and its kin, off photographs: a house whose roof is crowned athwart and climbs aft, its fore sides rolled plates, the rest flat; canvas laced over open-headed ports; hoods on the roof for the sights and the long rangefinder.
The outside only."""
from rnturret import *
from trshield import sack, sleeve as cuff
def bez(a, m, b, k): a, m, b = V((*a, 0)), V((*m, 0)), V((*b, 0)); c = m*2-(a+b)/2; return [tuple((a*(1-t)**2+c*2*t*(1-t)+b*t*t).xy) for t in [i/k for i in range(1, k)]]
class Crowned(Facets):
    """roof, foot: the starboard corners (x, y), face to rear, one under the other; ends: the edge's height at the face and at the rear corner yD; crown: [(y, how far the middle stands above the edge)]."""
    def __init__(s, roof, foot, ends, yD, crown, H0=.12, m=8):
        s.H0, s.zA, s.zD, s.yA, s.yD, s.cr, s.m = H0, *ends, roof[0][1], yD, sorted(crown), m; s.n = len(roof); s.YT, s.YF, s.YR = roof[0][1], foot[0][1], foot[-1][1]; s.ro = roof; s.ZT = s.zA; s.H = s.zD; s.HR = s.zD
        s.up = V((0, s.YT-s.YF, s.zA-H0)).normalized(); s.nf = V((0, s.up.z, -s.up.y)); s.slant = math.hypot(s.YT-s.YF, s.zA-H0); s.G = [V((*p, H0)) for p in foot]; s.T = [V((x, y, s.ez(y))) for x, y in roof]; s.L = []
        for i in range(s.n-1):
            a, b, c, d = s.G[i], s.G[i+1], s.T[i+1], s.T[i]; n = (c-a).cross(d-b); n = n if n.dot(V((a.x+b.x, (a.y+b.y)*.2, 0))) > 0 else -n; s.L.append(plane((a+b+c+d)/4, n))
        b = s.G[-1]; t = s.T[-1]; n = V((0, -(t.z-b.z), t.y-b.y)).normalized(); s.back = plane(b, n if n.y < 0 else -n); s.plan = [(p.x, p.y) for p in s.G]+[(-p.x, p.y) for p in reversed(s.G)]
    def ez(s, y): return lerp(s.zA, s.zD, max(0, min(1, (s.yA-y)/(s.yA-s.yD))))
    def xe(s, y):
        for a, b in zip(s.ro, s.ro[1:]):
            if b[1] <= y <= a[1]: return lerp(a[0], b[0], (a[1]-y)/(a[1]-b[1]))
        return s.ro[0][0] if y > s.yA else s.ro[-1][0]
    def c(s, y):
        for a, b in zip(s.cr, s.cr[1:]):
            if a[0] <= y <= b[0]: return lerp(a[1], b[1], (y-a[0])/(b[0]-a[0]))
        return s.cr[0][1] if y < s.cr[0][0] else s.cr[-1][1]
    def top(s, x, y): return V((x, y, s.ez(y)+s.c(y)*max(0, 1-(x/s.xe(max(y, s.yD)))**2)))
    def roofn(s, y, x=0): e = .05; a, b = s.top(x+e, y)-s.top(x-e, y), s.top(x, y+e)-s.top(x, y-e); return a.cross(b).normalized()
    def edge(s, q, i=0.0):
        o = []
        for x, y in s.ro:
            l = math.hypot(x, y+1); u, v = x*(1-i/l), (y+1)*(1-i/l)-1; u = min(u, s.xe(v)-i*.5); o.append(s.top(q*u, v))
        return o
    def solid(s, h, ports, chamfer=.035, depth=.22):
        """Rows athwart the roof at each corner, the walls under them, the face and the back whole."""
        m, n = s.m, s.n; F = [1-2*j/m for j in range(m+1)]; VS = []
        for i, (x, y) in enumerate(s.ro):
            for f in F:
                p = s.top(x*f, y) if i not in (0, n-1) else V((x*f, y, s.ez(y)+s.c(y)*(1-f*f)))
                if i == 0: p.y = s.YF+(p.z-s.H0)*(s.YT-s.YF)/(s.zA-s.H0)
                VS.append(p)
        b = len(VS); r = lambda i, j: i*(m+1)+j; K = 5                                   # the walls in courses, so that a rolled plate's twist shades true
        for q, j in ((1, 0), (-1, m)):
            for i in range(n):
                g = s.G[i]; t = VS[r(i, j)]
                for k in range(K): VS.append(V((q*g.x, g.y, g.z)).lerp(t, k/K))
        w = lambda o, i, k: b+o*n*K+i*K+k if k < K else r(i, m if o else 0)
        FS = [tuple([w(0, 0, k) for k in range(K)]+[r(0, j) for j in range(m+1)]+[w(1, 0, k) for k in reversed(range(K))])]+[(r(i, j), r(i, j+1), r(i+1, j+1), r(i+1, j)) for i in range(n-1) for j in range(m)]
        FS += [(w(o, i, k), w(o, i+1, k), w(o, i+1, k+1), w(o, i, k+1)) for o in (0, 1) for i in range(n-1) for k in range(K)]
        FS += [tuple([w(0, n-1, k) for k in range(K)]+[r(n-1, j) for j in range(m+1)]+[w(1, n-1, k) for k in reversed(range(K))]), tuple([w(0, i, 0) for i in range(n)]+[w(1, i, 0) for i in reversed(range(n))])]; house(h, VS, FS, chamfer, [(0, s.M(x), o) for x, o in ports], ang=30, depth=depth)
class Lace:
    """One port's edge, as the canvas is laced to it."""
    def __init__(s, W, w, v0, v1, wrap=0): s.W, s.sl, s.v, s.OFF, s.TH = W, (w,), (v0, v1), 0, 0
    def slots(s): return s.v
    def at(s, v): return s.W.face(0, v), s.W.nf
def uport(w, v0, v1, k, r=.16):
    """A port round below and square above, its upper corners eased."""
    return [(w*math.cos(a), v0+w+w*math.sin(a)) for a in [pi+pi*i/k for i in range(k+1)]]+[(w-r+r*math.cos(a), v1-r+r*math.sin(a)) for a in [pi/2*i/4 for i in range(5)]]+[(-w+r-r*math.sin(a), v1-r+r*math.cos(a)) for a in [pi/2*i/4 for i in range(5)]]
def outline(a, b, r, k): return [(cx+r*math.cos(t), cy+r*math.sin(t)) for cx, cy, t0 in ((a-r, b-r, 0), (-a+r, b-r, pi/2), (-a+r, -b+r, pi), (a-r, -b+r, 1.5*pi)) for t in [t0+pi/2*i/k for i in range(k+1)]]
def rfhood(h, W, y, a, b, zt, r=.30, win=(.30, .34), front=.18, ends=.20):
    """The long rangefinder's hood across the back of the roof: a loaf of thick plate on a flange, a window ahead at either end."""
    hi = not U.LOD; k = 6 if hi else 2; dz = zt-W.top(a, y).z; m = 4*(k+1)
    def lay(i, z, f=0): return [V((x, y+v-(front*f if v > 0 else 0), z if z is not None else W.top(x, y+v).z)) for x, v in outline(a-i-ends*f, b-i*.9, max(.06, r-i*.4), k)]
    def skirt(i, d): return [p+Z*d for p in lay(i, None)]
    R = [skirt(-.09, -.05), skirt(-.09, .045), skirt(0, .05)]; lo = skirt(0, .05); T = lambda i, t, f: [V((p.x, p.y, lerp(l.z, zt, t))) for p, l in zip(lay(i, 0, f), lo)]; R += [T(.02, .30, .3), T(.05, .66, .7), T(.09, .82, .9), T(.17, .93, 1), T(.27, .985, 1), T(.38, 1.0, 1)]
    h.add([p for q in R for p in q], [(j*m+i, j*m+(i+1) % m, j*m+m+(i+1) % m, j*m+m+i) for j in range(len(R)-1) for i in range(m)]+[tuple((len(R)-1)*m+i for i in range(m))]); hi and [h.rivet(p+Z*.0, W.roofn(p.y, p.x), .022) for p in resample([q+Z*.0 for q in skirt(-.045, .047)], .30, closed=True)]
    for q in (-1, 1):
        if win: F = F_((q*(a-.26-win[0]/2), y+b-front*.55+.01, lerp(W.top(a*.9, y+b).z, zt, .55)), V((0, 1, .10)), Z); h.box((win[0]+.05, win[1]+.05, .05), F, c=.012 if hi else 0); h.box((win[0], win[1], .012), F @ Matrix.Translation(V((0, 0, .046))), 'bore')
def sighthood(h, W, x, y, w, ht, l, two=False):
    """A sight's hood: a squared arch open ahead, run out behind into the roof, on a thin flange."""
    hi = not U.LOD; k = 5 if hi else 2; n = W.roofn(y, x); t = (Y-n*n.y).normalized(); s = t.cross(n); o = W.top(x, y); S = lambda a, H, d, z=0: [o+s*u+t*d+n*(v+z) for u, v in [(-a, 0)]+[(-a+r_*(1-math.cos(g)), H-r_*(1-math.sin(g))) for r_ in (min(a*.5, H*.6),) for g in [pi/2*i/k for i in range(k+1)]]+[(a-r_*(1-math.cos(g)), H-r_*(1-math.sin(g))) for r_ in (min(a*.5, H*.6),) for g in [pi/2*i/k for i in range(k, -1, -1)]]+[(a, 0)]]
    a = w/2; R = [S(a-.05, ht-.05, -.16), S(a-.05, ht-.05, .0), S(a, ht, 0), S(a, ht, -l*.22), S(a*.97, ht*.86, -l*.42), S(a*.88, ht*.60, -l*.64), S(a*.72, ht*.30, -l*.84), S(a*.45, ht*.05, -l)]; m = len(R[0])
    h.add([p for q in R for p in q], [(j*m+i, j*m+i+1, j*m+m+i+1, j*m+m+i) for j in range(len(R)-1) for i in range(m-1)]); h.add(R[0], [tuple(range(m))], 'bore')
    f = [o+s*u+t*d+n*z for z in (-.03, .022) for u, d in ((-a-.07, .03), (a+.07, .03), (a+.07, -l*.55), (a*.45, -l-.02), (-a*.45, -l-.02), (-a-.07, -l*.55))]; h.add(f, [tuple(range(6, 12)), *[(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]])
    for u in ((-a*.45, a*.45) if two else (0,)): h.lathe([(0, 0), (min(.075, a*.4), 0), (min(.075, a*.4), .03), (0, .03)], o+s*u+t*-.15+n*ht*.55, t, 14, 'glass')
def rib(h, W, y, t=.045, ht=.06):
    """A joint of the roof: an angle bar on edge right across."""
    x = W.xe(y)-.04; k = 12 if not U.LOD else 6; P = [W.top(lerp(-x, x, i/k), y) for i in range(k+1)]; h.bar([p+Z*.004 for p in P], lambda i: W.roofn(y, P[i].x), t, ht, 'dark') if False else [h.bar([a-Z*.004, b-Z*.004], ((b-a).cross(Y)).normalized()*-1, t, ht, 'dark') for a, b in zip(P, P[1:])]
