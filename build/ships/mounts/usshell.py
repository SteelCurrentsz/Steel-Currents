"""The smooth moulded houses of the American automatic guns (us45.py, us71.py, us76.py): a shell lofted through outlines taken off the makers' dimensioned drawings, a slot up its front and over its top, the round shield that fills the slot and lifts with the gun, rims, doors laid to the skin, rungs. The outside only: behind the shield there is nothing."""
from smallguns import *
from sovturret import *
def table(P):
    "a smooth-enough curve through (x, y) points, x rising"
    def f(x):
        if x <= P[0][0]: return P[0][1]
        for (a, b), (c, d) in zip(P, P[1:]):
            if x <= c: return lerp(b, d, (x-a)/(c-a))
        return P[-1][1]
    return f
class Shell_:
    """out(z): half the outline at a height, from the front middle (x = 0) round to the middle of the back, as many points at every height; XS half the slot; zb its sill; ys where it ends on the roof; zs the heights, the last one the roof."""
    def __init__(s, out, zs, XS, zb, ys): s.out, s.zs, s.XS, s.zb, s.ys = out, zs, XS, zb, ys; s.zr = zs[-1]
    def half(s, z):
        "the same from the slot's edge on, evenly re-counted"
        o = s.out(z); i = next(k for k, p in enumerate(o) if p.x >= s.XS and k); a, b = o[i-1], o[i]; e = a.lerp(b, (s.XS-a.x)/max(1e-6, b.x-a.x)); return [V((s.XS, e.y, z))]+o[i:], i
    def front(s, z): return s.half(z)[0][0].y
    def at(s, q, y, z, d=.01):
        "a point of the skin at that height and fore-and-aft, and the way it faces"
        def P(y, z):
            o = s.out(z); 
            for a, b in zip(o, o[1:]):
                if (a.y-y)*(b.y-y) <= 0 and max(a.x, b.x) > .25: return a.lerp(b, (y-a.y)/(b.y-a.y) if abs(b.y-a.y) > 1e-6 else 0)
            return min(o, key=lambda p: abs(p.y-y)+(9 if p.x < .25 else 0)).copy()
        p = P(y, z); u = P(y+d, z)-P(y-d, z); w = P(y, z+d)-P(y, z-d); n = u.cross(w); n = n if n.x > 0 else -n; n.normalize(); return V((q*p.x, p.y, z)), V((q*n.x, n.y, n.z))
    def fore(s, x, z, d=.01):
        "the same on the front or the back (back: z given, x across)"
        o = s.out(z); q = 1 if x >= 0 else -1; X_ = abs(x)
        def P(z): 
            for a, b in zip(s.out(z), s.out(z)[1:]):
                if (a.x-X_)*(b.x-X_) <= 0 and a.y > 0: return a.lerp(b, (X_-a.x)/(b.x-a.x) if abs(b.x-a.x) > 1e-6 else 0), (b-a).normalized()
        p, t = P(z); w = P(z+d)[0]-P(z-d)[0]; n = t.cross(w); n = n if n.y > 0 else -n; n.normalize(); return V((q*p.x, p.y, z)), V((q*n.x, n.y, n.z))
    def build(s, h, hi, mat='paint', rim=True):
        XS, zb, ys, zr = s.XS, s.zb, s.ys, s.zr; kk = 6 if hi else 3; i0 = max(s.half(z)[1] for z in s.zs); R_ = []
        def near(o, n):
            "from the slot's edge to the first corner all the heights share, evenly counted"
            d = [0]; [d.append(d[-1]+(b-a).length) for a, b in zip(o, o[1:])]; r = []
            for t in [d[-1]*k/n for k in range(n)]: j = next(k for k in range(1, len(d)) if d[k] >= t-1e-9); r.append(o[j-1].lerp(o[j], (t-d[j-1])/max(1e-9, d[j]-d[j-1])))
            return r
        for z in s.zs: o, i = s.half(z); R_.append(near(o[:i0-i+2], 5 if hi else 2)+s.out(z)[i0:])
        w = len(R_[0])
        for q in (-1, 1):
            m = lambda p: V((q*p.x, p.y, p.z)); fl = -1 if q > 0 else 1; h.add([m(p) for r in R_ for p in r], [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::fl] for i in range(len(R_)-1) for j in range(w-1)], mat)
            t = R_[-1]; h.add([m(p) for p in t]+[V((0, ys, zr)), V((q*XS, ys, zr))], [tuple(range(w+2))[::fl]], mat); b = [m(p) for p in R_[0]]; h.add(b+[V((0, 0, s.zs[0])), V((q*XS, 0, s.zs[0]))], [tuple(range(w+2))[::-fl]], mat)
            zz = [z for z in s.zs if z > zb]; prof = [V((q*XS, s.front(zb), zb))]+[V((q*XS, s.front(z), z)) for z in zz]+[V((q*XS, ys, zr))]; h.add(prof+[V((q*XS, ys, zb))], [tuple(range(len(prof)+1))[::-fl]], mat)
            if rim: h.tube([p+X*q*.012 for p in prof], .016, kk)
        f0 = [z for z in s.zs if z < zb]+[zb]; F = [V((e*XS, s.front(z), z)) for z in f0 for e in (-1, 1)]; h.add(F, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(len(f0)-1)], mat); rim and h.tube([V((e*XS, s.front(zb), zb)) for e in (-1, 1)], .016, kk)
        z0 = s.zs[0]; h.add([V((e*XS, s.front(z0), z0)) for e in (-1, 1)]+[V((e*XS, 0, z0)) for e in (-1, 1)], [(0, 1, 3, 2)], mat)
        h.add([V((-XS, ys, zr)), V((XS, ys, zr)), V((XS, ys, zr-.05)), V((-XS, ys, zr-.05))], [(0, 1, 2, 3)], 'dark'); h.add([V((e*XS, s.front(zb), zb-.002)) for e in (-1, 1)]+[V((e*XS, s.front(zb)-.30, zb-.002)) for e in (-1, 1)], [(0, 1, 3, 2)], 'dark')
    def door(s, h, hi, q, y, z, a, b, k=.35, th=.030, hinge=1, n=28, coam=True):
        """A round-cornered door laid to the skin: half width a along, half height b."""
        n = n if hi else 12; ov = [(a*math.copysign(abs(math.cos(t))**k, math.cos(t)), b*math.copysign(abs(math.sin(t))**k, math.sin(t))) for t in [2*pi*(i+.5)/n for i in range(n)]]; W = lambda u, v, o: (lambda r: r[0]+r[1]*o)(s.at(q, y+u, z+v)); rings = [1, .66, .33]; VS = [W(u*r, v*r, th) for r in rings for u, v in ov]+[W(0, 0, th)]+[W(u, v, -.03) for u, v in ov]; m = len(rings)*n; fl = -1 if q > 0 else 1
        h.add(VS, [(r*n+i, r*n+(i+1) % n, r*n+n+(i+1) % n, r*n+n+i)[::fl*-1*-1] for r in range(len(rings)-1) for i in range(n)]+[((len(rings)-1)*n+i, (len(rings)-1)*n+(i+1) % n, m)[::fl] for i in range(n)]+[(m+1+i, m+1+(i+1) % n, (i+1) % n, i)[::fl] for i in range(n)], 'paint'); coam and h.tube([W(u*1.05, v*1.04, .006) for u, v in ov], .011, 6 if hi else 3, closed=True); return W
def rungs_(h, hi, sh, x, zs, w=.34, off=.10, mat='dark'):
    for z in zs: p, n = sh.fore(x, z); t = Z.cross(n).normalized(); u = n.cross(t).normalized(); u = u if u.z > 0 else -u; h.tube([p-t*w/2+n*-.01, p-t*w/2+n*off, p-t*w/2+n*off-u*.05, p+t*w/2+n*off-u*.05, p+t*w/2+n*off, p+t*w/2-n*.01], .014, 6 if hi else 3, mat)
def shield_(g, hi, T0, R, W, lines=(30, 60, 90)):
    "the round shield that fills the slot"
    g.lathe([(0, -W), (R-.02, -W), (R, -W+.02), (R, W-.02), (R-.02, W), (0, W)], T0, X, 64 if hi else 22)
    for a in lines: u = V((0, math.cos(a*pi/180), math.sin(a*pi/180))); seam(g, T0+u*R-X*W*.94, T0+u*R+X*W*.94, u, .008); hi and [g.rivets([T0+u2*R-X*W*.86, T0+u2*R+X*W*.86], u2, .11, .008) for u2 in [V((0, math.cos((a+d)*pi/180), math.sin((a+d)*pi/180))) for d in (-2.4, 2.4)]]
