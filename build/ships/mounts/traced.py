"""Turrets laid off straight from one photograph: the camera is worked out from marks on it, and every corner of the house, every fitting on the roof is set where the marks say (the plan of the house as
corners with a height each, flat panels between creases, the back a curve). The outside only: what is behind a plate is a plain solid."""
from jdetail import *
from mathutils.geometry import tessellate_polygon
def flat(h, P, n, mat='paint', holes=()):
    """A flat face of any outline, holes in it, wound to look along n."""
    L = [[V(p) for p in P]]+[[V(p) for p in o] for o in holes]; A = [p for l in L for p in l]; n = V(n); h.add(A, [(a, b, c) if (A[b]-A[a]).cross(A[c]-A[a]).dot(n) > 0 else (a, c, b) for a, b, c in tessellate_polygon(L)], mat)
class House:
    """top: the starboard corners of the roof (x, y, z) from the face back to where the curve of the back begins; back: how far that curve reaches aft of them, its power, its height; out: how much wider
    the foot is at each corner; z0: the foot; creases: the stations where the roof bends."""
    def __init__(s, top, back, out, z0, rise=0.0):
        s.z0 = z0; s.T = [V(p) for p in top]; D, e, zb = back; c = s.T[-1]; k = 9 if not U.LOD else 4; s.nT = len(s.T); A = [pi/2*i/k for i in range(1, k+1)]; f = lambda v: abs(v)**e
        s.T += [V((c.x*f(math.cos(a)), c.y-D*f(math.sin(a)), lerp(c.z, zb, math.sin(a)))) for a in A]; s.T[-1].x = 0
        o = list(out)+[out[-1]]*(k); s.G = []
        for i, (p, w) in enumerate(zip(s.T, o)): a, b = s.T[max(0, i-1)], s.T[min(len(s.T)-1, i+1)]; d = (b-a); n = V((-d.y, d.x, 0)); n = V((1, 0, 0)) if n.length < 1e-6 else n.normalized(); n = V((0, 1, 0)) if i == 0 else V((0, -1, 0)) if i == len(s.T)-1 else n; s.G.append(V((p.x+n.x*w, p.y+n.y*w, z0)))
        s.G[0].x = s.T[0].x+.02; s.ys = [(p.y, p.z) for p in s.T]
    def z(s, y):
        L = s.ys
        if y >= L[0][0]: (a, za), (b, zb) = L[0], L[1]; return za+(za-zb)*(y-a)/(a-b) if a != b else za
        for (a, za), (b, zb) in zip(L, L[1:]):
            if b <= y <= a: return lerp(zb, za, (y-b)/max(1e-9, a-b))
        return L[-1][1]
    def top(s, x, y): return V((x, y, s.z(y)+s.th))
    def roofn(s, y): d = .05; return V((0, (s.z(y-d)-s.z(y+d))/(2*d), 1)).normalized()
    def side(s, q, y, z, aft=True):
        """A place on the flank and the way it faces."""
        for a, b, A, B in zip(s.T, s.T[1:], s.G, s.G[1:]):
            if b.y <= y <= a.y: t = (a.y-y)/max(1e-9, a.y-b.y); p, g = a.lerp(b, t), A.lerp(B, t); u = (z-s.z0)/(p.z-s.z0); m = g.lerp(p, u); n = (b-a).cross(p-g).normalized(); n = n if n.x > 0 or (n.x == 0 and n.y < 0) else -n; return V((q*m.x, m.y, m.z)), V((q*n.x, n.y, n.z))
    def edge(s, q, i=0.0, n=None):
        """The roof's outline drawn in by i."""
        L = s.T[:n]; O = []
        for k, p in enumerate(L):
            d = [V((-(b-a).y, (b-a).x, 0)).normalized() for a, b in ((L[k-1], p) if k else (None, None), (p, L[k+1]) if k < len(L)-1 else (None, None)) if a is not None]; m = sum(d, V()); m = m/max(.5, m.length**2/ (2 if len(d) == 2 else 1)) if len(d) == 2 else d[0]; m = m if m.dot(V((p.x, p.y+1.5, 0))) < 0 else -m; w = p+m*i; O.append(V((q*max(0, w.x), w.y, s.z(w.y)+s.th)))
        return O
    def walls(s, h, slots, th=.07, over=.035, mat='paint'):
        """The flanks, the face with its gun slots (x, half width, foot, how far back the roof is cut), the roof plate a little proud, the floor."""
        hi = not U.LOD; s.th = th; T, G = s.T, s.G; yf = T[0].y
        for q in (-1, 1):
            F = lambda p: V((q*p.x, p.y, p.z))
            for i in range(len(T)-1): a, b = T[i], T[i+1]; n = (b-a).cross(a-G[i]); n = n if n.dot(V((a.x+b.x, a.y+b.y+3, 0))) > 0 else -n; n = F(n); flat(h, [F(p) for p in (G[i], G[i+1], b, a)], n)
        fx, gx = T[0].x, G[0].x; ft = lambda x, z: V((x, lerp(G[0].y, yf, (z-s.z0)/(T[0].z-s.z0)), z)); nf = V((0, T[0].z-s.z0, G[0].y-yf)).normalized(); s.nf = nf; s.ft = ft
        O = [ft(-gx, s.z0), ft(gx, s.z0), ft(fx, T[0].z)]
        for x, w, zf, back in sorted(slots, reverse=True): O += [ft(x+w, T[0].z), ft(x+w, zf+w*.6), ft(x+w*.6, zf), ft(x-w*.6, zf), ft(x-w, zf+w*.6), ft(x-w, T[0].z)]
        flat(h, O+[ft(-fx, T[0].z)], nf); over_ = s.out(over); self_n = [p for p in over_]
        for k, up in ((0, 1), (1, -1)):
            pass
        # the roof plate: panels between creases, its rim
        m_ = lambda i: (T[i].z-T[i+1].z)/max(1e-6, T[i].y-T[i+1].y); cuts = [T[i].y for i in range(1, s.nT) if i+1 < len(T) and abs(m_(i-1)-m_(i)) > .02]; R = over_; ring = lambda y: s._wx(R, y)
        ys = [R[0].y]+[y for y in cuts if y < R[0].y-.01]
        for (ya, yb) in zip(ys, ys[1:]+[None]):
            if yb is None: P = [V((ring(ya), ya, 0))]+[p for p in R if p.y < ya-1e-4]; P = P+[V((-p.x, p.y, 0)) for p in P[::-1] if p.x > 1e-6]
            else: M = [p for p in R if yb+1e-4 < p.y < ya-1e-4]; r = [V((ring(ya), ya, 0))]+M+[V((ring(yb), yb, 0))]; P = r+[V((-p.x, p.y, 0)) for p in r[::-1]]
            if yb is None or ya == ys[0]:
                pass
            if ya == ys[0]:                                                       # the front panel, cut for the guns
                e = [];
                for x, w, zf, back in sorted(slots): e += [(x-w, ya), (x-w, yf-back+.18), (x-w+.18, yf-back), (x+w-.18, yf-back), (x+w, yf-back+.18), (x+w, ya)]
                P = P+[V((x, y, 0)) for x, y in e]
            n = s.roofn((ya+(yb if yb is not None else ya-1))/2); up = [V((p.x, p.y, s.z(p.y)+th)) for p in P]; flat(h, up, n); flat(h, [p-Z*th for p in up], -n)
        rim = R+[V((-p.x, p.y, 0)) for p in R[::-1] if p.x > 1e-6]; rim = [V((p.x, p.y, s.z(p.y))) for p in rim]; m = len(rim)
        for a, b in zip(rim, rim[1:]): n = (b-a).cross(Z); n = n if n.dot(V(((a+b).x, (a+b).y+4, 0))) > 0 else -n; flat(h, [a, b, b+Z*th, a+Z*th], n)
        a, b = rim[-1], rim[0]; X_ = [-fx]+[v for x, w, _, _ in sorted(slots) for v in (x-w, x+w)]+[fx]; y0 = R[0].y
        for u, v in zip(X_[::2], X_[1::2]): u = -R[0].x if u == -fx else u; v = R[0].x if v == fx else v; flat(h, [V((u, y0, s.z(y0))), V((v, y0, s.z(y0))), V((v, y0, s.z(y0)+th)), V((u, y0, s.z(y0)+th))], Y)
        self_rim = [p+Z*(th-.012) for p in rim]; hi and h.tube(self_rim, .016, 6)
        for x, w, zf, back in slots:                                                  # the slot: cheeks, sill and a dark plate behind, nothing through it
            E = [(x-w, yf), (x-w, yf-back+.18), (x-w+.18, yf-back), (x+w-.18, yf-back), (x+w, yf-back+.18), (x+w, yf)]
            for (xa, ya), (xb, yb) in zip(E, E[1:]): c = V((x-(xa+xb)/2, yf+.2-(ya+yb)/2, 0)); za = s.z0+.02 if xa == xb else s.z(yb)-.30; flat(h, [V((xa, ya, za)), V((xb, yb, za)), V((xb, yb, s.z(yb)+th)), V((xa, ya, s.z(ya)+th))], c, 'dark' if 0 else mat)
            flat(h, [V((a, max(b, yf-.38), zf-.06)) for a, b in (E[0], E[1], E[4], E[5])], Z, 'dark')
            hi and h.tube([V((a, b, s.z(b)+th)) for a, b in E], .022, 6); h.tube([ft(x-w, T[0].z+th), ft(x-w, zf+w*.6), ft(x-w*.6, zf), ft(x+w*.6, zf), ft(x+w, zf+w*.6), ft(x+w, T[0].z+th)], .022, 6 if hi else 3)
        O = G+[V((-p.x, p.y, p.z)) for p in G[::-1] if p.x > 1e-6]; flat(h, O, -Z); h.tube(O, .030, 7 if hi else 3, closed=True)
    def out(s, w):
        O = s.edge(1, -w); return [V((p.x if i < len(O)-1 else 0, p.y, 0)) for i, p in enumerate(O)]
    def _wx(s, R, y):
        for a, b in zip(R, R[1:]):
            if b.y <= y <= a.y: return lerp(b.x, a.x, (y-b.y)/max(1e-9, a.y-b.y))
        return R[0].x if y > R[0].y else 0
def swags(c, o, S, ridges, mat='white', seed=0, cap=(True, True), k=60, step=.034):
    """A canvas bag that hangs: sections (along, drop of the middle, half width, half height) joined smoothly; ridges: (from, to, pitch, depth) folds one under the other that run out toward the top."""
    hi = not U.LOD; k = k if hi else 16; rnd = random.Random(seed); ph = [rnd.uniform(0, 6) for _ in range(6)]; P = [V((a, b, 0)) for a, b, *_ in S]; A = S[0][0]; B = S[-1][0]; m = max(4, round(abs(B-A)/(step if hi else .30))); sec = []
    def at(s_):
        for p, q in zip(S, S[1:]):
            if min(p[0], q[0])-1e-6 <= s_ <= max(p[0], q[0])+1e-6: t = (s_-p[0])/(q[0]-p[0]); t = t*t*(3-2*t); return [lerp(u, v, t) for u, v in zip(p[1:], q[1:])]
    vs = []
    for j in range(m+1):
        s_ = lerp(A, B, j/m); zc, a, b = at(s_)
        for i in range(k):
            t = 2*pi*i/k; low = .5-.5*math.sin(t); f = 0
            for r0, r1, pitch, dep in ridges:
                if min(r0, r1) <= s_ <= max(r0, r1): u = (s_-r0)/pitch+.22*math.sin(2*t+ph[0])+.10*math.sin(5*t+ph[1]); v_ = u % 1; w = (v_/.84)**.62 if v_ < .84 else 1-((v_-.84)/.16); e = min(1, (s_-min(r0, r1))/.12, (max(r0, r1)-s_)/.12); f += dep*(w-.55)*(.05+.95*low**1.1)*e
            f += .012*math.sin(3*t+ph[2]+s_*5)+.008*math.sin(7*t+ph[3]-s_*9); vs.append(o+V(((a+f)*math.cos(t), s_, zc+(b+f)*math.sin(t))))
    fs = [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)]; cap[0] and fs.append(tuple(range(k))[::-1]); cap[1] and fs.append(tuple(m*k+i for i in range(k))); c.add(vs, fs, mat)
def slackrope(h, P, ht=1.0, wires=(.98, .55), sag=.10, r=.010):
    """Stanchions at just these places, a slack rope from head to head."""
    hi = not U.LOD; [h.lathe([(.065, 0), (.065, .025), (.026, .05), (.019, ht), (.028, ht+.012), (0, ht+.03)], p, Z, 8 if hi else 4, 'rail') for p in P]; n = 7 if hi else 3
    for w in wires: [h.tube([a.lerp(b, i/n)+Z*(ht*w-sag*4*(i/n)*(1-i/n)) for i in range(n+1)], r, 5 if hi else 3, 'rail') for a, b in zip(P, P[1:])]
def treads(h, a, b, n, w=.36, step=.28, t=.045, mat='paint'):
    """Short flat bars across the way from a to b: steps to climb by."""
    a, b, n = V(a), V(b), V(n).normalized(); d = (b-a).normalized(); s = d.cross(n); m = max(2, round((b-a).length/step))
    for k in range(m): p = a+(b-a)*(k+.5)/m; h.bar([p-s*w/2, p+s*w/2], n, .055, t, mat)
def drumvent(h, p, n, r=.40, l=.50, up=.62, base=.50, look=(0, 1, 0)):
    """A short fat vent like a drum laid on its side: ribs round it, its open mouth ahead, a stub of neck on a round flange."""
    hi = not U.LOD; p = V(p); k = U.sg(30); d = V(look).normalized(); c = p+Z*up; h.lathe([(0, 0), (base, 0), (base, .03), (base-.03, .045), (base*.62, .05), (base*.52, .12), (base*.52, up-r*.80), (0, up-r*.80)], p, n, k); hi and bolts(h, V(p)+V(n)*.045, n, base-.055, 14, .014, .012)
    pr = [(0, -l*.55), (r*.72, -l*.55), (r*.93, -l*.47)]+[q for j in range(5 if hi else 1) for q in ((r*.95, -l*.44+j*l*.15), (r, -l*.42+j*l*.15), (r, -l*.35+j*l*.15), (r*.95, -l*.33+j*l*.15))]+[(r, l*.38), (r*1.04, l*.40), (r*1.04, l*.50), (r*.90, l*.50)]; h.lathe(pr, c, d, k); h.lathe([(r*.90, l*.50), (r*.88, l*.1), (r*.55, -l*.15), (0, -l*.2)], c, d, k, 'bore')
def periscopebox(h, p, n, yaw=0, w=1.45, l=.82, t=.52):
    """The gunlayer's hood: a long box with its brow sloped back, a plate foot all round, two ports in the slope, a flat lid in three pieces."""
    hi = not U.LOD; F = F_(p, n, V((math.sin(yaw), math.cos(yaw), 0))); M = lambda a, b, c_: F @ V((a, b, c_)); h.box((w+.22, l+.22, .045), F, c=.01 if hi else 0); W_ = w/2; L = l/2
    B = [M(-W_, -L, .04), M(W_, -L, .04), M(W_, L, .04), M(-W_, L, .04)]; T = [M(-W_*.95, -L*.96, t), M(W_*.95, -L*.96, t), M(W_*.95, L*.42, t), M(-W_*.95, L*.42, t)]; C = [M(-W_, L, .17), M(W_, L, .17)]; h.add(B+T+C, [(0, 1, 5, 4), (4, 5, 6, 7), (7, 6, 9, 8), (8, 9, 2, 3), (1, 2, 9, 6, 5), (0, 4, 7, 8, 3)])
    a = (M(0, L, .17)+M(0, L*.42, t))/2; nn = (M(0, L*.42, t)-M(0, L, .17)).cross(M(1, 0, 0)-M(0, 0, 0)).normalized(); nn = nn if nn.dot(F.to_3x3() @ Y) > 0 else -nn
    G = F_(a, nn, n); h.box((w*.84, l*.30, .020), G, c=.005 if hi else 0); [h.box((w*.26, .045, .008), G @ Matrix.Translation(V((e*w*.26, .05, .020))), 'bore', c=0) for e in (-1, 1)]; hi and [hexb(h, G @ V((e*w*.38, v*l*.11, .020)), nn, .014, .012, False) for e in (-1, 0, 1) for v in (-1, 1)]
    for e in (-1, 0, 1): h.box((w*.27, l*.52, .022), F_(M(e*w*.305, -L*.28, t), n, F.to_3x3() @ Y), c=.006 if hi else 0); hi and [h.lathe([(0, -.05), (.016, -.05), (.016, .05), (0, .05)], M(e*w*.305+u*.11, -L*.84, t+.018), F.to_3x3() @ X, 8) for u in (-1, 1)]
    hi and [hexb(h, M(u*(W_+.055), v*L, .045), n, .016, .014, False) for u in (-1, 1) for v in (-.9, -.3, .3, .9)]; hi and [hexb(h, M(u*W_, v*(L+.055), .045), n, .016, .014, False) for v in (-1, 1) for u in (-.8, -.4, 0, .4, .8)]
def jacket(b, o, s0, s1, r, k=10, r1=None):
    """The thick collar at the gun's root: two hoops, flat straps along it, bolts where they meet."""
    hi = not U.LOD; r1 = r1 or r; b.lathe([(r*.80, s0-.02), (r, s0), (r, s1-.03), (r-.03, s1), (r1, s1+.10)], o, Y, U.sg(40)); [b.lathe([(r, s-.06), (r+.035, s-.05), (r+.035, s+.05), (r, s+.06)], o, Y, U.sg(40)) for s in (s0+.10, lerp(s0, s1, .52), s1-.12)]
    for i in range(k): a = 2*pi*(i+.5)/k; n = V((math.cos(a), 0, math.sin(a))); b.bar([o+n*(r+.002)+Y*(s0+.05), o+n*(r+.002)+Y*(s1-.06)], n, .10, .042 if hi else .03); hi and [hexb(b, o+n*(r+.042)+Y*s, n, .020, .016, False) for s in (s0+.10, lerp(s0, s1, .52), s1-.12)]
class Strips:
    """A house whose roof is three strips side by side, the outer two falling away to the rim: stations from the face aft, at each (y, half the middle strip, its height, the rim's half width, its height);
    foot: the foot's outline from the face's outer corner aft (x, y); tail: how far the middle of the back stands out."""
    th = .06
    def __init__(s, st, foot, tail, z0):
        s.st = [tuple(float(v) for v in q) for q in st]; s.z0 = z0; s.tail = tail; s.foot = [V((x, y, z0)) for x, y in foot]
    def at(s, y):
        L = s.st
        if y >= L[0][0]: return L[0]
        for a, b in zip(L, L[1:]):
            if b[0] <= y <= a[0]: t = (a[0]-y)/(a[0]-b[0]); return tuple(lerp(u, v, t) for u, v in zip(a, b))
        return L[-1]
    def z(s, x, y): _, c, p, e, q = s.at(y); x = abs(x); return p if x <= c else lerp(p, q, min(1.15, (x-c)/(e-c)))
    def top(s, x, y): return V((x, y, s.z(x, y)+s.th))
    def roofn(s, x, y): d = .04; return V((-(s.z(x+d, y)-s.z(x-d, y))/(2*d), -(s.z(x, y+d)-s.z(x, y-d))/(2*d), 1)).normalized()
    def rim(s, q, i=0.0): return [V((q*(e-i), y-(i if k == 0 else -i if k == len(s.st)-1 else 0), 0)) for k, (y, c, p, e, h) in enumerate(s.st)]
    def rimz(s, q, i=0.0): return [s.top(p.x, p.y) for p in s.rim(q, i)]
    def wall(s, q, t, v):
        """A place on the flank: t along it from the face (0) to the back (1), v from the foot (0) to the rim (1); and the way it faces."""
        R = [V((e, y, h)) for y, c, p, e, h in s.st]; P = lambda L, t_: (lambda k, f: L[k].lerp(L[k+1], f))(*(lambda u: (min(len(L)-2, int(u)), u-min(len(L)-2, int(u))))(max(0, min(1, t_))*(len(L)-1)))
        def g(t_):
            if not hasattr(s, '_r'): s._r = resample(R, n=24); s._f = resample(s.foot, n=24)
            return P(s._f, t_), P(s._r, t_)
        a, b = g(t); m = a.lerp(b, v); c, d = g(min(1, t+.02)); e, f = g(max(0, t-.02)); n = (d.lerp(c, 1-v)-f.lerp(e, 1-v)).cross(b-a).normalized(); n = n if n.x > 0 else -n; return V((q*m.x, m.y, m.z)), V((q*n.x, n.y, n.z))
    def flank(s, q, y, z):
        lo, hi_ = 0., 1.
        for _ in range(22):
            m = (lo+hi_)/2; p0, _n = s.wall(q, m, 0); p1, _n = s.wall(q, m, 1); v = (z-p0.z)/(p1.z-p0.z); p, n = s.wall(q, m, v)
            if p.y > y: lo = m
            else: hi_ = m
        return p, n
    def build(s, h, slots, hi):
        """slots: (x, half width) cut in the face from foot to roof. The face is the plane from the foot's front edge to the roof's head."""
        y0, c, p0, e, q0 = s.st[0]; yf = s.foot[0].y; fx = s.foot[0].x; s.nf = nf = V((0, p0-s.z0, yf-y0)).normalized(); s.fy = fy = lambda z: lerp(yf, y0, (z-s.z0)/(p0-s.z0)); s.ft = lambda x, z: V((x, fy(z), z)); k = 24 if hi else 8
        eh = V((e, fy(q0), q0)); s.eh = eh                                     # the face's outer head, where rim, face and flank meet
        for q in (-1, 1):
            F = lambda p: V((q*p.x, p.y, p.z)); A = resample(s.foot, n=k); R = resample([eh]+[V((e_, y, h_)) for y, c_, p_, e_, h_ in s.st[1:]], n=k)
            vs = [F(p) for p in A]+[F(p) for p in R]; m = len(A); h.add(vs, [((i, i+1, m+i+1, m+i) if q > 0 else (i+1, i, m+i, m+i+1)) for i in range(m-1)]); w = [x+d*w_ for x, w_ in slots for d in (-1, 1)]; xo = max(w)
            flat(h, [F(V((xo, yf, s.z0))), F(V((fx, yf, s.z0))), F(eh), F(V((c, y0, p0))), F(s.ft(xo, p0))] if c > xo else [F(V((xo, yf, s.z0))), F(V((fx, yf, s.z0))), F(eh), F(s.ft(xo, lerp(p0, q0, (xo-c)/(e-c)))) ], nf); hi and h.tube([F(A[0]), F(R[0])], .022, 6)
        xs = sorted(x+d*w_ for x, w_ in slots for d in (-1, 1)); mid = [(-c, xs[0])] if xs[0] > -c else []; gaps = list(zip(xs[1::2], xs[2::2]))
        for a, b in gaps: flat(h, [V((a, yf, s.z0)), V((b, yf, s.z0)), s.ft(b, p0), s.ft(a, p0)], nf)
        # the roof: three strips by the stations, a skin below it, its rim; its middle stands out aft
        T = [list(q) for q in s.st]; rows = []; ov = .03
        for j, (y, c_, p_, e_, q_) in enumerate(T):
            yy = (lambda x: y-s.tail*(1-(abs(x)/e_)**2)) if j == len(T)-1 else (lambda x: fy(s.z(x, y))+(.02) if abs(x) > c_+1e-6 else y+.02) if j == 0 else (lambda x: y)
            xs_ = [-(e_+ov), -(e_+c_)/2, -c_, -c_/2, 0, c_/2, c_, (e_+c_)/2, e_+ov] if j in (len(T)-1,) else [-(e_+ov), -c_, c_, e_+ov]; rows.append([V((x, yy(x), (p_ if abs(x) <= c_+1e-6 else lerp(p_, q_, (abs(x)-c_)/(e_-c_)))+s.th)) for x in xs_])
        s.rows = rows
        for a, b in zip(rows, rows[1:]):
            if len(b) == len(a): strips = [(a[i], a[i+1], b[i+1], b[i]) for i in range(3)]
            else: strips = [(a[0], a[1], b[2], b[1], b[0]), (a[1], a[2], b[6], b[5], b[4], b[3], b[2]), (a[2], a[3], b[8], b[7], b[6])]
            for f in strips: flat(h, f, Z); flat(h, [p-Z*s.th for p in f], -Z)
        O = [r[0] for r in rows[:-1]]+rows[-1]+[r[-1] for r in rows[:-1]][::-1]
        for a, b in list(zip(O, O[1:]))+[(rows[0][3], rows[0][2]), (rows[0][2], rows[0][1]), (rows[0][1], rows[0][0])]: n = (b-a).cross(Z); n = n if n.dot((a+b)/2-V((0, -2.3, 0))) > 0 else -n; flat(h, [a, b, b-Z*s.th, a-Z*s.th], n)
        hi and h.tube([p-Z*.012 for p in O], .014, 6)
        # the back: from the flanks' ends round the middle
        L = [V((p.x*(1-.0), p.y+.05, 0)) for p in rows[-1]]; rx, ry = s.foot[-1].x, s.foot[-1].y; B = [V((p.x/(s.st[-1][3]+ov)*rx, ry-s.tail*(1-(abs(p.x)/(s.st[-1][3]+ov))**2), s.z0)) for p in rows[-1]]; U_ = [V((max(-s.st[-1][3], min(s.st[-1][3], p.x)), p.y+.03, p.z-s.th)) for p in rows[-1]]; s.backs = (B, U_)
        for i in range(len(B)-1): flat(h, [B[i], B[i+1], U_[i+1], U_[i]], V((0, -1, 0))+X*(B[i].x+B[i+1].x)*.05)
        flat(h, [V((q.x, q.y, s.z0)) for q in s.foot]+B[::-1]+[V((-q.x, q.y, s.z0)) for q in s.foot[::-1]], -Z)
