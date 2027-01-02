"""A turret's house as the Royal Navy drew it between the wars: walls rolled round ahead and leaning in, one slanted plane cutting their front away for the face, a flat roof, each gun in an open slot that runs from the face up over the roof's edge. The outside only: a slot is a box with a dark back to it."""
from rncruiser import *
from mathutils.geometry import tessellate_polygon
def arc(cx, cy, rx, ry, a0, a1, n): return [(cx+rx*math.sin(a), cy+ry*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
class Cut:
    """foot, roof: the starboard half's corners (x, y) from dead ahead (x 0) round to dead astern (x 0), one over the other; P, lean: a point (y, z) of the face's plane and how far it goes aft for each metre up; slots: [(x, half width)]; low: the slots' foot above the floor; yb: how far aft they run in the roof."""
    def __init__(s, foot, roof, H0, H, P, lean, slots, low, yb, r=.16):
        s.H0, s.H, s.slots, s.low, s.yb, s.r = H0, H, slots, low, yb, r; s.nf = V((0, 1, lean)).normalized(); s.p0 = V((0, P[0], P[1])); s.uf = V((0, -lean, 1)).normalized(); s.foot, s.rf = foot, roof
        f = lambda q, P_, z: [V((q*x, y, z)) for x, y in P_]; s.B = f(1, foot, H0)+f(-1, foot[1:-1][::-1], H0); s.R = f(1, roof, H)+f(-1, roof[1:-1][::-1], H); s.N = len(s.B); s.YT = s.fy(H)
    def fy(s, z): return s.p0.y-(z-s.p0.z)*s.nf.z/s.nf.y
    def face(s, x, z, o=0): return V((x, s.fy(z), z))+s.nf*o
    def d(s, p): return (p-s.p0).dot(s.nf)
    def clip(s, P):
        o = []
        for a, b in zip(P, P[1:]+P[:1]):
            da, db = s.d(a), s.d(b)
            if da <= 1e-7: o.append(a)
            if (da < -1e-7 and db > 1e-7) or (da > 1e-7 and db < -1e-7): o.append(a.lerp(b, da/(da-db)))
        return o
    def wall(s, q, y, v):
        """The wall, v from foot to roof, at a place along its side; which way it looks."""
        def p(y, v):
            for (x0, y0), (x1, y1), (u0, w0), (u1, w1) in zip(s.foot, s.foot[1:], s.rf, s.rf[1:]):
                a = V((lerp(x0, u0, v), lerp(y0, w0, v), 0)); b = V((lerp(x1, u1, v), lerp(y1, w1, v), 0))
                if b.y <= y <= a.y and a.x+b.x > .6: t = (a.y-y)/max(1e-6, a.y-b.y); return V((lerp(a.x, b.x, t), y, lerp(s.H0, s.H, v)))
            return V((b.x, b.y, lerp(s.H0, s.H, v)))
        o = p(y, v); n = (p(y+.04, v)-p(y-.04, v)).cross(p(y, min(1, v+.05))-p(y, max(0, v-.05))).normalized(); n = n if n.x > 0 else -n; return V((q*o.x, o.y, o.z)), V((q*n.x, n.y, n.z))
    def ring(s, v, k=1, out=0):
        """The wall's line at a height, where the face has not cut it, port round astern to starboard."""
        L = [V((lerp(a[0], b[0], v), lerp(a[1], b[1], v), lerp(s.H0, s.H, v))) for a, b in zip(s.foot, s.rf)]; L = resample(L, n=120); o = []
        for p in L:
            if s.d(p) < -out: o.append(p)
        return [V((-p.x, p.y, p.z)) for p in o]+o[:-1][::-1]
    def solid(s, h, depth=.10):
        hi = not U.LOD; B, R, N = s.B, s.R, s.N; VS = []; FS = []; K = 4
        def put(P):
            P = [p for i, p in enumerate(P) if (p-P[i-1]).length > 1e-5]
            if len(P) > 2: a = len(VS); VS.extend(P); FS.append(tuple(range(a, a+len(P))))
        for i in range(N):
            j = (i+1) % N
            for k in range(K): a, b = k/K, (k+1)/K; put(s.clip([B[i].lerp(R[i], a), B[j].lerp(R[j], a), B[j].lerp(R[j], b), B[i].lerp(R[i], b)]))
        floor = s.clip(B); put(floor[::-1]); roof = s.clip(R); cut = []
        for i in range(N):
            j = (i+1) % N; P = [B[i], B[j], R[j], R[i]]
            for a, b in zip(P, P[1:]+P[:1]):
                if (s.d(a) < 0) != (s.d(b) < 0): cut.append(a.lerp(b, s.d(a)/(s.d(a)-s.d(b))))
        c = sum(cut, V())/len(cut); cut.sort(key=lambda p: math.atan2((p-c).dot(s.uf), p.x-c.x)); cut = [p for i, p in enumerate(cut) if (p-cut[i-1]).length > 1e-4]
        k = 6 if hi else 2; zl = s.low; r = s.r
        def notch(lo):                                          # from the starboard side to port along the top edge, down and round each slot
            o = []
            for x, w in sorted(s.slots, reverse=True):
                if lo: o += [s.face(x+w, s.H)]+[s.face(x+w-r+r*math.cos(t), zl+r-r*math.sin(t)) for t in [pi/2*i/k for i in range(k+1)]]+[s.face(x-w+r-r*math.sin(t), zl+r-r*math.cos(t)) for t in [pi/2*i/k for i in range(k+1)]]+[s.face(x-w, s.H)]
                else: o += [V((x+w, s.YT, s.H)), V((x+w, s.yb, s.H)), V((x-w, s.yb, s.H)), V((x-w, s.YT, s.H))]
            return o
        def sheet(P, n, lo):
            e = [i for i in range(len(P)) if abs(P[i].z-s.H) < 1e-4 and abs(P[i].y-s.YT) < 1e-3 and abs(P[(i+1) % len(P)].z-s.H) < 1e-4 and abs(P[(i+1) % len(P)].y-s.YT) < 1e-3]; i = e[0]; a, b = P[i], P[(i+1) % len(P)]; nt = notch(lo); nt = nt if a.x > b.x else nt[::-1]; L = P[:i+1]+nt+P[i+1:] if i+1 < len(P) else P+nt; A = len(VS); VS.extend(L)
            for t in tessellate_polygon([L]): u, v, w = [L[q] for q in t]; FS.append(tuple(A+q for q in (t if (v-u).cross(w-u).dot(n) > 0 else t[::-1])))
        sheet(cut, s.nf, True); sheet(roof, Z, False); s.cut = cut; h.add(VS, FS)
        for x, w in s.slots:
            M = [s.face(x+w, s.H-.0)]+[s.face(x+w-r+r*math.cos(t), zl+r-r*math.sin(t)) for t in [pi/2*i/k for i in range(k+1)]]+[s.face(x-w+r-r*math.sin(t), zl+r-r*math.cos(t)) for t in [pi/2*i/k for i in range(k+1)]]+[s.face(x-w, s.H)]; s.M = M
            yi = s.yb; m = len(M); h.add(M+[V((p.x, yi, p.z)) for p in M], [(i, i+1, m+i+1, m+i) for i in range(m-1)]); h.add([V((p.x, yi+.004, p.z)) for p in M], [tuple(range(m))], 'bore')
            h.add([V((x+w, s.yb, s.H)), V((x-w, s.yb, s.H)), V((x-w, s.yb, s.H-.01)), V((x+w, s.yb, s.H-.01))], [(0, 1, 2, 3)])
    def lips(s, h, w_=.085, t=.03, mat='paint', bolts_=True):
        """A raised lip round each slot on the face and over the roof."""
        hi = not U.LOD
        for x, w in s.slots:
            e = w+w_*.5; r = s.r+w_*.5; k = 6 if hi else 2; zl = s.low-w_*.5; L = [s.face(x+e, s.H-.0)]+[s.face(x+e-r+r*math.cos(a), zl+r-r*math.sin(a)) for a in [pi/2*i/k for i in range(k+1)]]+[s.face(x-e+r-r*math.sin(a), zl+r-r*math.cos(a)) for a in [pi/2*i/k for i in range(k+1)]]+[s.face(x-e, s.H)]
            h.bar(L, s.nf, w_, t, mat); T_ = [V((x+e, s.YT, s.H)), V((x+e, s.yb-w_*.5, s.H)), V((x-e, s.yb-w_*.5, s.H)), V((x-e, s.YT, s.H))]; [h.bar([a, b], Z, w_, t, mat) for a, b in zip(T_, T_[1:])]
            if hi and bolts_: [hexb(h, p+s.nf*t, s.nf, .014, .010, False) for p in resample(L, .20)]; [hexb(h, p+Z*t, Z, .014, .010, False) for a, b in zip(T_, T_[1:]) for p in resample([a, b], .22)[1:-1]]
def rail_rungs(h, W, q, y, n=6, v0=.08, v1=.94, w=.19, off=.11, r=.013):
    for k in range(n): p, m = W.wall(q, y, lerp(v0, v1, (k+.5)/n)); t = V((-m.y, m.x, 0)).normalized()*w; h.tube([p+t-m*.01, p+t+m*off, p-t+m*off, p-t-m*.01], r, 6 if not U.LOD else 3, 'rail')
def strapwall(h, W, q, y, v0=.03, v1=.97, heads_=.018, w=.16, both=True):
    P = [W.wall(q, y, v) for v in (v0, .3, .6, v1)]; [h.bar([a[0], b[0]], a[1], w, .012) for a, b in zip(P, P[1:])]
    if not U.LOD: [h.rivets([p+Y*k for p, _ in P], P[1][1], .16, heads_) for k in ((-.045, .045) if both else (0,))]
