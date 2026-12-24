"""What the four tanks share, on top of the coast guns' kit (build/batteries/source/kit.py):
castings, armour plates laid by their corners, tracks and the belt they run in, and the
fittings every tank carries. Frame: metres, +Z ahead, +Y up, +X to her left, ground y = 0."""
import bpy, sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'batteries', 'source'))
from kit import *
from mathutils import noise as _noise

MIR = Matrix.Diagonal((-1, 1, 1, 1))
def both(p, fn):
    """fn drawn on her left, and turned over on her right."""
    fn(p)
    with p.at(MIR): fn(p)
def frame(o, z, y=(0, 1, 0)):
    """A frame at o whose +z lies along z and whose +y leans to y."""
    z = Vector(z).normalized(); x = Vector(y).cross(z)
    if x.length < 1e-6: x = Vector((1, 0, 0)) if abs(z.x) < .9 else Vector((0, 0, 1))
    x.normalize(); y = z.cross(x); o = Vector(o)
    return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0, 0, 0, 1)))

def slab(p, pts, th, holes=(), mat=None, c=.004, out=None):
    """An armour plate by the corners of its outer face, counter-clockwise from outside; th is its thickness, inward."""
    P = [Vector(q) for q in pts]; n = Vector((0, 0, 0))
    for a, b in zip(P, P[1:]+P[:1]): n += Vector(((a.y-b.y)*(a.z+b.z), (a.z-b.z)*(a.x+b.x), (a.x-b.x)*(a.y+b.y)))
    n.normalize()
    if out is not None and n.dot(Vector(out)) < 0: n = -n
    x = (P[1]-P[0]).normalized(); y = n.cross(x); o = P[0]
    f = lambda q: ((Vector(q)-o).dot(x), (Vector(q)-o).dot(y)); q = o-n*th/2
    m = Matrix(((x.x, y.x, n.x, q.x), (x.y, y.y, n.y, q.y), (x.z, y.z, n.z, q.z), (0, 0, 0, 1)))
    p.plate([f(q) for q in P], th, [[f(q) for q in h] for h in holes], m, c, mat); return m, n
def onto(p, pts):
    """A frame lying on that plate: z out of it, y up it, its origin at the plate's middle."""
    P = [Vector(q) for q in pts]; n = (P[1]-P[0]).cross(P[2]-P[0]).normalized(); return frame(sum(P, Vector((0, 0, 0)))/len(P), n)

def _cr(a, b, c, d, t):
    return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t)
def ring_smooth(P, n):
    """A closed ring of control points run through by a spline, n points to it (evenly by length)."""
    P = [Vector(q) for q in P]; m = len(P); D = []
    for i in range(m):
        for k in range(12): D.append(_cr(P[i-1], P[i], P[(i+1) % m], P[(i+2) % m], k/12))
    L = [0]
    for a, b in zip(D, D[1:]+D[:1]): L.append(L[-1]+(b-a).length)
    out = []; j = 0
    for i in range(n):
        s = L[-1]*i/n
        while L[j+1] < s: j += 1
        t = (s-L[j])/max(1e-9, L[j+1]-L[j]); out.append(D[j].lerp(D[(j+1) % len(D)], t))
    return out
def cast(p, rings, n=72, sub=4, mat=None, rough=.0025, caps=True, grain=7., even=False):
    """A casting: closed rings of control points, foot to crown, one smooth skin run through them all. A ring given twice is a hard edge."""
    if even: R = [ring_smooth(r, n) for r in rings]
    else:
        k = max(1, n//len(rings[0])); R = []
        for r in rings:
            r = [Vector(q) for q in r]; m = len(r); R.append([_cr(r[i-1], r[i], r[(i+1) % m], r[(i+2) % m], j/k) for i in range(m) for j in range(k)])
    V = []
    for i in range(len(R)-1):
        for k in range(sub):
            t = k/sub; a, b, c, d = R[max(0, i-1)], R[i], R[i+1], R[min(len(R)-1, i+2)]
            if (R[i][0]-R[i+1][0]).length < 1e-6 and (R[i][len(R[i])//3]-R[i+1][len(R[i])//3]).length < 1e-6: break
            if (a[0]-b[0]).length < 1e-6 and i: a = [q*2-w for q, w in zip(b, c)]
            if (d[0]-c[0]).length < 1e-6 and i+2 < len(R): d = [q*2-w for q, w in zip(c, b)]
            V.append([_cr(a[j], b[j], c[j], d[j], t) for j in range(len(b))])
    V.append(R[-1])
    if rough:
        for r in V:
            ctr = sum(r, Vector((0, 0, 0)))/len(r)
            for j, q in enumerate(r): r[j] = q+(q-ctr).normalized()*rough*(_noise.noise(q*grain)+.5*_noise.noise(q*grain*2.7))
    a = V[0]; up = V[-1][0]-V[0][0]; nn = Vector((0, 0, 0)); ctr = sum(a, Vector((0, 0, 0)))/len(a)
    for u, v in zip(a, a[1:]+a[:1]): nn += (u-ctr).cross(v-ctr)
    if nn.dot(sum(V[-1], Vector((0, 0, 0)))/len(V[-1])-ctr) < 0: V = [r[::-1] for r in V]
    p.loft([[tuple(q) for q in r] for r in V], mat, caps)
def drum(p, R, x0, x1, s, back=.2, mat='cast', c=.012, n=20):
    """A gun shield's rotor: a slice of a drum about the trunnion, from x0 to x1, s radians up and down, solid to z = back."""
    p.side([(R*math.cos(-s+2*s*i/n), R*math.sin(-s+2*s*i/n)) for i in range(n+1)]+[(back, R*math.sin(s)*.92), (back, -R*math.sin(s)*.92)], x1-x0, (x0+x1)/2, c=c, mat=mat)
def sym(half):
    """The left half of a plan, front to back [(x, z)...], as a whole ring."""
    return list(half)+[(-x, z) for x, z in half[::-1] if x > 1e-6]
def fair(P, n):
    """An open run of points through a spline."""
    P = [Vector(q) for q in P]; o = []
    for i in range(len(P)-1):
        for k in range(n): o.append(_cr(P[max(0, i-1)], P[i], P[i+1], P[min(len(P)-1, i+2)], k/n))
    return o+[P[-1]]
def sheet(p, prof, x0, x1, th, mat=None):
    """Bent sheet: a run of (z, y) drawn across from x0 to x1, th thick."""
    P = [Vector((0, y, z)) for z, y in prof]; N = []
    for i in range(len(P)):
        t = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); N.append(Vector((0, t.z, -t.y))*th/2)
    ring = [q+n for q, n in zip(P, N)]+[q-n for q, n in zip(P[::-1], N[::-1])]
    p.loft([[(x, q.y, q.z) for q in ring] for x in (x0, x1)], mat, strip=True)
def weld(p, pts, r=.009, mat=None):
    """A bead of weld, laid by hand, half sunk in the plates it joins."""
    P = [Vector(q) for q in pts]; o = []
    for a, b in zip(P, P[1:]):
        n = max(1, int((b-a).length/.05))
        for k in range(n):
            q = a.lerp(b, k/n); o.append(q+Vector((_noise.noise(q*31), _noise.noise(q*29+Vector((5, 0, 0))), _noise.noise(q*37)))*r*.5)
    o.append(P[-1]); p.tube([tuple(q) for q in o], r, 6, mat)

# --- tracks -------------------------------------------------------------------------------------
def belt(circles, sag=(), n=None, pitch=None, tune=None):
    """The pin line of a track round its wheels: circles (z, y, r) clockwise seen with her front to the right (front, along the
    ground aft, back, along the top forward); sag {i: depth} hangs the run after circle i. `tune` is the wheel moved fore and aft
    until n links of that pitch just fill it."""
    sag = dict(sag)
    def lay(C):
        m = len(C); T = []
        for i in range(m):
            a, b = C[i], C[(i+1) % m]; e = Vector((b[0]-a[0], b[1]-a[1])); D_ = e.length; e /= D_; s = max(-1, min(1, (a[2]-b[2])/D_)); el = Vector((-e.y, e.x))
            nn = el*math.sqrt(1-s*s)+e*s; T.append((Vector(a[:2])+nn*a[2], Vector(b[:2])+nn*b[2], nn))
        P = []
        for i in range(m):
            c = C[i]; n0, n1 = T[i-1][2], T[i][2]; a0 = math.atan2(n0.y, n0.x); d = (math.atan2(n1.y, n1.x)-a0+pi) % (2*pi)-pi
            if i in (0, tune) and d > 0: d -= 2*pi
            k = max(1, int(abs(d)/.05)) if d < 0 else 0
            for j in range(k+1): a = a0+d*j/max(1, k); P.append(Vector((c[0]+c[2]*math.cos(a), c[1]+c[2]*math.sin(a))))
            if i in sag:
                A, B = T[i][0], T[i][1]
                for j in range(1, 24): t = j/24; q = A.lerp(B, t); q.y -= 4*sag[i]*t*(1-t); P.append(q)
        return P
    C = [list(c) for c in circles]; ln = lambda P: sum((b-a).length for a, b in zip(P, P[1:]+P[:1]))
    if tune is not None:
        lo, hi = -.3, .3; z0 = C[tune][0]; back = z0 < 0
        for _ in range(50):
            md = (lo+hi)/2; C[tune][0] = z0-md if back else z0+md
            if ln(lay(C)) < n*pitch: lo = md
            else: hi = md
        print('BELT wheel moved', round(C[tune][0]-z0, 3), 'to', round(C[tune][0], 3))
    P = lay(C); L = ln(P); m = n*6; out = []; j = 0; s0 = 0; Q = P+[P[0]]; seg = (Q[1]-Q[0]).length
    for i in range(m):
        s = L*i/m
        while s0+seg < s: s0 += seg; j += 1; seg = (Q[j+1]-Q[j]).length
        q = Q[j].lerp(Q[j+1], (s-s0)/max(seg, 1e-9)); out.append((round(q.x, 4), round(q.y, 4)))
    print('BELT', round(L, 3), 'm;', n, 'links of', round(L/n, 4)); return C, dict(n=n, pitch=L/n, pts=out)
def seats(track, x, kinds, off=0.):
    """Where each link lies, for pictures here: matrices for the left (x > 0) side. The game does the same sums (tankModel.js)."""
    P = track['pts']; m = len(P); k = m/track['n']; o = []
    at = lambda s: (lambda i, t: (P[i % m][0]+(P[(i+1) % m][0]-P[i % m][0])*t, P[i % m][1]+(P[(i+1) % m][1]-P[i % m][1])*t))(int(math.floor(s)), s-math.floor(s))
    for i in range(track['n']):
        a, b = at((i+off)*k), at((i+1+off)*k); z, y = a[0]-b[0], a[1]-b[1]; l = math.hypot(z, y); z /= l; y /= l      # its +z the way back along the run
        # +y is inward, toward the wheels
        X = Vector((1, 0, 0)); Z = Vector((0, y, z)); Y = Z.cross(X); mid = Vector((x, (a[1]+b[1])/2, (a[0]+b[0])/2))
        o.append((kinds[i % len(kinds)], Matrix(((X.x, Y.x, Z.x, mid.x), (X.y, Y.y, Z.y, mid.y), (X.z, Y.z, Z.z, mid.z), (0, 0, 0, 1)))))
    return o

# --- fittings -----------------------------------------------------------------------------------
def strap(p, x, y, z, w=.05, h=.05, r=None, mat='paint'):
    """A sheet clip holding a tool down, its wing nut on it."""
    with p.at(T(x, y, z) @ (r or Matrix.Identity(4))):
        p.box(w, .006, .026, 0, h, 0, .002, mat); [p.box(.006, h, .026, s*w/2, h/2, 0, .002, mat) for s in (-1, 1)]
        p.box(w+.05, .006, .026, 0, .003, 0, .002, mat); p.cyl(.008, .02, 0, h+.012, 0, 'y', 8, .002, 'steel'); p.box(.034, .012, .005, 0, h+.022, 0, .002, 'steel')
def shovel(p, m, L=1.0, dee=True):
    """Tools lie along their own z, blade ahead, on y = 0."""
    with p.at(m):
        p.cyl(.017, L*.66, 0, .03, -L*.14, 'z', 10, .003, 'wood')
        pr = [(-.10, 0), (.10, 0), (.115, .10), (.105, .22), (.06, .29), (0, .315), (-.06, .29), (-.105, .22), (-.115, .10)]
        p.flat([(x, L*.5-.315+z) for x, z in pr], .006, .022, (), 'steel', .002); p.lathe([(0, 0), (.021, 0), (.024, .16), (.012, .24), (0, .25)], 0, .03, L*.5-.42, 'z', 10, 'steel')
        if dee: p.tube([(0, .03, -L*.47), (.05, .03, -L*.5), (.055, .03, -L*.57), (-.055, .03, -L*.57), (-.05, .03, -L*.5), (0, .03, -L*.47)], .011, 7, 'steel')
        for z in (-L*.33, L*.05): strap(p, 0, 0, z, .05, .05)
def axe(p, m, L=.9):
    with p.at(m):
        p.tube([(0, .03, -L/2), (.012, .03, -L*.2), (0, .03, L*.5)], .017, 9, 'wood', sq=(.036, .024))
        p.flat([(-.035, L*.40), (.05, L*.40), (.15, L*.37), (.158, L*.45), (.15, L*.53), (.05, L*.50), (-.035, L*.50)], .03, .032, (), 'steel', .004)
        for z in (-L*.3, L*.15): strap(p, 0, 0, z, .055, .05)
def sledge(p, m, L=.85):
    with p.at(m):
        p.cyl(.017, L, 0, .045, 0, 'z', 10, .003, 'wood'); p.cyl(.042, .17, 0, .045, L*.45, 'x', 10, .008, 'steel')
        for z in (-L*.3, L*.2): strap(p, 0, 0, z, .05, .066)
def crowbar(p, m, L=1.5, r=.016):
    with p.at(m):
        p.tube([(0, .025, -L/2), (0, .025, L/2-.1), (0, .025, L/2-.03), (.03, .025, L/2)], r, 8, 'steel')
        for z in (-L*.32, L*.28): strap(p, 0, 0, z, .05, .045)
def pick(p, m, L=.9):
    with p.at(m):
        p.cyl(.019, L, 0, .035, 0, 'z', 10, .004, 'wood'); p.tube([(-.30, .03, L*.37), (-.12, .035, L*.45), (0, .035, L*.46), (.12, .035, L*.45), (.30, .03, L*.37)], .02, 6, 'steel', sq=(.03, .04))
        strap(p, 0, 0, -L*.2, .05, .055)
def cable(p, pts, r=.013, eyes=True, n=10, mat='rope'):
    """A steel tow rope along these points, its strands showing, a spliced eye at each end."""
    P = fair(pts, n); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1]+(b-a).length)
    p.tube([tuple(q) for q in P], r*.9, 8, mat)
    for s in range(3):        # strands laid round it
        o = []
        for i, q in enumerate(fair(pts, n*4)):
            t = i/(n*4)*1.0; a = t*22+s*2*pi/3
            j = min(int(i/4), len(P)-2); d = (P[j+1]-P[j]).normalized(); u = d.cross(Vector((0, 1, 0)));
            if u.length < .05: u = d.cross(Vector((1, 0, 0)))
            u.normalize(); w = d.cross(u); o.append(tuple(q+(u*math.cos(a)+w*math.sin(a))*r*.45))
        p.tube(o, r*.62, 5, mat)
    if eyes:
        for a, b in ((P[1], P[0]), (P[-2], P[-1])):
            d = (b-a).normalized(); eye(p, b, d, r)
def eye(p, at, d, r):
    d = Vector(d).normalized(); u = d.cross(Vector((0, 1, 0))); u = u.normalized() if u.length > .1 else Vector((1, 0, 0)); at = Vector(at)
    with p.at(frame(at, d, d.cross(u) if abs(d.y) < .9 else (1, 0, 0))):
        p.lathe([(0, -.09), (r*1.3, -.09), (r*2, -.04), (r*2, .03), (r*1.5, .05), (0, .05)], ax='z', seg=12, mat='steel')
        p.tube([(0, 0, .04), (r*2.6, 0, .08), (r*3, 0, .13), (r*1.8, 0, .175), (-r*1.8, 0, .175), (-r*3, 0, .13), (-r*2.6, 0, .08), (0, 0, .04)], r*1.15, 8, 'steel')
def lamp(p, x, y, z, R=.085, d=.13, post=.08, ax=(0, 0, 1), hood=False, mat='paint'):
    """A head lamp on its bracket: glass, rim and bowl."""
    with p.at(frame((x, y, z), ax)):
        p.lathe([(0, -d), (R*.35, -d*.97), (R*.8, -d*.6), (R, -d*.12), (R, 0), (R*1.08, 0), (R*1.08, .018), (R*.92, .022), (R*.92, .006)], seg=28, mat=mat)
        p.lathe([(R*.93, .004), (R*.7, .014), (R*.35, .02), (0, .022)], seg=28, mat='glass'); p.cyl(.012, .03, 0, R+.012, .005, 'y', 8, .002, 'steel')
        if post: p.cyl(.017, post, 0, -R-post/2+.01, -d*.4, 'y', 10, .002, mat); p.cyl(.036, .012, 0, -R-post+.012, -d*.4, 'y', 12, .002, mat)
        if hood: p.lathe([(R*1.02, .02), (R*1.02, .07), (R*.98, .07), (R*.98, .02)], seg=14, mat=mat, a0=0, a1=pi)
def handle(p, a, b, h=.05, r=.009, up=(0, 1, 0), mat=None):
    """A grab handle between a and b, standing h off."""
    a, b, u = Vector(a), Vector(b), Vector(up).normalized()*h; d = (b-a).normalized()*min(h, (b-a).length*.2)
    p.tube([tuple(q) for q in (a-u*.2, a+u*.55, a+u*.9+d*.35, a+u+d, b+u-d, b+u*.9-d*.35, b+u*.55, b-u*.2)], r, 8, mat)
def lift(p, x, y, z, m=None, s=1., r=.016):
    """A bent bar lifting ring standing on a plate."""
    with p.at(T(x, y, z) @ (m or Matrix.Identity(4))):
        p.tube([(0, -.02, -.055*s), (0, .055*s, -.06*s), (0, .10*s, -.035*s), (0, .115*s, 0), (0, .10*s, .035*s), (0, .055*s, .06*s), (0, -.02, .055*s)], r*s, 9)
        for q in (-1, 1): p.lathe([(r*2.1*s, -.006), (r*1.5*s, .010), (r*.9*s, .016)], 0, 0, q*.058*s, 'y', 10)
def hinge(p, x, y, z, w=.12, r=.014, m=None, mat=None):
    with p.at(T(x, y, z) @ (m or Matrix.Identity(4))):
        p.cyl(r, w, 0, r, 0, 'x', 10, .002, mat); n = 3
        for i in range(n): p.cyl(r*1.35, w/n*.8, -w/2+w*(i+.5)/n, r, 0, 'x', 10, .002, mat)
        for s in (-1, 1): p.box(w*.8, .008, .06, 0, .004, s*.035, .002, mat); p.bolts(1, 0, -w*.25, .008, s*.045, r=.007, mat=mat); p.bolts(1, 0, w*.25, .008, s*.045, r=.007, mat=mat)
def scope(p, x, y, z, a=0, w=.13, d=.09, h=.05, r=.10, lid=True):
    """An American M6 periscope in its turning mount, a flap over it."""
    with p.at(T(x, y, z) @ RY(a)):
        p.lathe([(r*1.25, -.01), (r*1.25, .012), (r*1.1, .022), (r, .022), (0, .022)], ax='y', seg=28); p.box(w, h, d, 0, .022+h/2, 0, .006); p.box(w*.8, h*.62, .006, 0, .024+h*.5, d/2, .001, 'glass')
        if lid:
            for q in (-1, 1): p.tube([(q*w*.62, .02, d*.7), (q*w*.62, h*1.5+.02, d*.55), (q*w*.62, h*1.75+.02, 0), (q*w*.62, h*1.3+.02, -d*.7), (q*w*.62, .02, -d*.85)], .0055, 6)
            p.tube([(-w*.62, h*1.6+.02, d*.4), (w*.62, h*1.6+.02, d*.4)], .0055, 6)
def shackle(p, m, s=1., mat='steel'):
    """A bow shackle hanging from its pin; the pin lies across x at the origin, the bow hangs down -y."""
    with p.at(m):
        p.cyl(.017*s, .15*s, 0, 0, 0, 'x', 12, .003, mat); p.cyl(.027*s, .018*s, .078*s, 0, 0, 'x', 10, .003, mat)
        p.tube([(-.055*s, .01*s, 0), (-.058*s, -.06*s, 0), (-.05*s, -.12*s, 0), (-.022*s, -.155*s, 0), (.022*s, -.155*s, 0), (.05*s, -.12*s, 0), (.058*s, -.06*s, 0), (.055*s, .01*s, 0)], .015*s, 10, mat)
        for q in (-1, 1): p.cyl(.030*s, .026*s, q*.055*s, 0, 0, 'x', 14, .003, mat)
def aerial(p, x, y, z, h=1.2, r=.004, lean=0):
    with p.at(T(x, y, z) @ RX(-lean)):
        p.lathe([(.045, 0), (.045, .02), (.028, .03), (.028, .09), (.02, .11), (.012, .19), (.007, .24)], ax='y', seg=14, mat='rubber'); p.lathe([(.006, .22), (r, h*.5), (r*.5, h), (0, h)], ax='y', seg=6, mat='steel')
def roll(p, a, b, R=.13, straps=3, mat='canvas', up=(0, 1, 0)):
    """A tarpaulin rolled, creased and strapped down."""
    a, b = Vector(a), Vector(b); d = b-a; L = d.length
    with p.at(frame(a, d, up)):
        cut = [L*(i+.5)/straps for i in range(straps)]; rings = []; n = 56
        for i in range(n+1):
            z = L*i/n; k = 1-.22*sum(math.exp(-((z-c)/.022)**2) for c in cut); e = min(z, L-z); k *= 1-.42*max(0, 1-e/.035)**2
            rings.append([((R*k*(1+.075*_noise.noise(Vector((math.cos(t)*2, math.sin(t)*2, z*7)))+.03*math.sin(t*3+z*9)))*math.cos(t), (R*k*.92*(1+.09*_noise.noise(Vector((math.cos(t)*2+9, math.sin(t)*2, z*6)))))*math.sin(t), z) for t in [2*pi*j/28 for j in range(28)]])
        p.loft(rings, mat)
        for z in (0, L): p.ring(R*.42, .012, 0, 0, z+(.004 if z else -.004), 'z', 24, 6, mat)
        for c in cut:
            p.tube([(R*.83*math.cos(t), R*.78*math.sin(t), c) for t in [2*pi*j/24 for j in range(24)]], .01, 4, 'leather', True, sq=(.03, .007)); p.box(.035, .012, .045, 0, R*.80, c, .003, 'steel')
def grille(p, x0, x1, z0, z1, y, n, th=.012, h=.045, lean=.5, mat=None, along='x'):
    """Louvres in an opening."""
    for i in range(n):
        if along == 'x': p.box(x1-x0, h, th, (x0+x1)/2, y-h/2, z0+(z1-z0)*(i+.5)/n, .002, mat, RX(lean))
        else: p.box(th, h, z1-z0, x0+(x1-x0)*(i+.5)/n, y-h/2, (z0+z1)/2, .002, mat, RZ(lean))
def jack(p, m, s=1.):
    with p.at(m):
        p.box(.20*s, .05*s, .16*s, 0, .025*s, 0, .008, 'steel'); p.lathe([(.062*s, .05*s), (.062*s, .30*s), (.05*s, .32*s), (.034*s, .33*s), (.034*s, .42*s), (.055*s, .43*s), (.055*s, .455*s), (0, .455*s)], ax='y', seg=20, mat='paint')
        p.box(.05*s, .05*s, .10*s, 0, .20*s, .09*s, .006, 'paint'); p.cyl(.02*s, .09*s, 0, .20*s, .15*s, 'z', 10, .003, 'steel')
def extinguisher(p, m, R=.05, L=.36, mat='paint'):
    with p.at(m):
        p.lathe([(0, 0), (R*.7, .005), (R, .03), (R, L*.8), (R*.75, L*.9), (R*.3, L*.95), (R*.3, L), (0, L)], ax='z', seg=20, mat=mat); p.handwheel(.024, 0, 0, L+.012, 'z', 'steel', 3, False)
        for z in (L*.2, L*.65): p.ring(R*1.04, .005, 0, 0, z, 'z', 24, 4, 'steel')
# --- machine guns, muzzle down +z, the origin on the receiver's middle ---
def m1919(p, m, L=.61, jacket=True):
    with p.at(m):
        p.box(.055, .11, .30, 0, 0, -.12, .005, 'gun'); p.box(.05, .02, .17, 0, .062, -.08, .004, 'gun'); p.cyl(.012, .06, 0, -.03, -.30, 'z', 8, .003, 'gun')
        n = 9; p.lathe([(.024, .03), (.024, L-.05), (.019, L-.03), (.019, L), (.007, L), (.007, L-.05)], ax='z', seg=16, mat='gun')
        for i in range(n):
            for a in range(6): t = pi/3*a+(i % 2)*pi/6; p.cyl(.0068, .0016, .0245*math.cos(t), .0245*math.sin(t), .07+(L-.15)*i/(n-1), 'z', 8, .001, 'dark', r=frame((0, 0, 0), (math.cos(t), math.sin(t), 0)))
def m2hb(p, m):
    """Browning .50 M2 HB, trunnions at the origin."""
    with p.at(m):
        p.box(.075, .135, .40, 0, 0, -.14, .005, 'gun'); p.box(.07, .03, .36, 0, .080, -.14, .006, 'gun'); p.box(.10, .05, .13, .0, .035, .0, .005, 'gun'); p.box(.06, .10, .045, 0, 0, -.36, .008, 'gun')
        for s in (-1, 1): p.tube([(s*.05, .055, -.375), (s*.05, .06, -.42), (s*.05, -.06, -.42), (s*.05, -.055, -.375)], .009, 8, 'gun'); p.cyl(.016, .10, s*.05, 0, -.425, 'y', 10, .004, 'wood')
        p.lathe([(.044, .06), (.044, .34), (.036, .36), (.024, .37), (.021, .70), (.0175, 1.12), (.0175, 1.17), (.0065, 1.17), (.0065, 1.08)], ax='z', seg=20, mat='gun')
        for i in range(5):
            for a in range(6): t = pi/3*a+(i % 2)*pi/6; p.cyl(.0105, .0014, .0445*math.cos(t), .0445*math.sin(t), .105+.052*i, 'z', 10, .001, 'dark', r=frame((0, 0, 0), (math.cos(t), math.sin(t), 0)))
        p.tube([(0, .035, .42), (0, .075, .43), (.03, .10, .47), (.03, .10, .55), (0, .075, .58), (0, .03, .585)], .008, 7, 'gun')
        p.box(.012, .06, .012, 0, .12, -.27, .002, 'gun'); p.box(.045, .006, .05, 0, .097, -.27, .002, 'gun'); p.cyl(.013, .07, -.07, .02, -.16, 'x', 9, .003, 'gun')
def pintle(p, x, y, z, h=.16):
    p.lathe([(.055, 0), (.055, .03), (.032, .05), (.026, h), (0, h)], x, y, z, 'y', 16, 'steel'); p.box(.10, .02, .09, x, y+h, z, .004, 'steel')
    for s in (-1, 1): p.box(.010, .10, .07, x+s*.050, y+h+.05, z, .003, 'steel')
def ammobox(p, m, w=.09, h=.18, l=.30):
    with p.at(m):
        p.box(w, h, l, 0, 0, 0, .006, 'paint'); p.box(w+.008, .02, l+.008, 0, h/2, 0, .004, 'paint'); handle(p, (0, h/2, -.06), (0, h/2, .06), .03, .005); p.box(.03, .05, .006, 0, h/2-.03, l/2+.004, .002, 'steel')
def bolts_line(p, a, b, n, n_out, r=.014, h=None, mat=None, fn='hex'):
    """Bolt or rivet heads from a to b, standing out along n_out."""
    a, b = Vector(a), Vector(b)
    for i in range(n):
        q = a.lerp(b, i/(n-1) if n > 1 else .5)
        with p.at(frame(q, n_out)): (p.bolt if fn == 'hex' else p.rivet)(0, 0, 0, r=r, ax='z', mat=mat, **({'h': h, 'turn': i*.7} if fn == 'hex' else {}))
