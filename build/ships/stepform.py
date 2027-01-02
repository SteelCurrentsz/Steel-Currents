"""Steel Currents: Naval Battles. A hull whose side is given as lines along her at set heights, and whose sheer goes down and up in steps: `StepHull` lays plating and
decks over them. Made for the carriers drawn over the owner's pictures. Metres: z from her middle, y from her waterline."""
import bisect, math


def lin(rows):
    "straight from point to point, flat past its ends: a step stays a step"
    R = sorted(rows); X = [a for a, _ in R]; Y = [b for _, b in R]
    def f(v):
        if v <= X[0]: return Y[0]
        if v >= X[-1]: return Y[-1]
        i = bisect.bisect_right(X, v)-1; return Y[i]+(Y[i+1]-Y[i])*(v-X[i])/(X[i+1]-X[i])
    return f


class StepHull:
    """lines [(height, fn(z) half-breadth)] going up from her waterline (height 0 first); `under`(z, u) her body below it, u 0 at her keel to 1 at the water; keel(z); sheer(z) her deck;
    top(z) the breadth there; stem(y), stern(y): where her ends stand at a height; fore, aft: where the lines begin to close on them."""
    def __init__(s, lines, under, keel, sheer, top, stem, stern, head, tail, fore, aft, flare=lambda z: 1.0, bar=.14):
        s.ln, s.under, s.keel, s.sheer, s.top, s.stem, s.stern, s.head, s.tail, s.fore, s.aft, s.flare, s.bar = lines, under, keel, sheer, top, stem, stern, head, tail, fore, aft, flare, bar
    def at(s, z0, y):
        "where a column that stands at z0 along her whole length lies at a height"
        if z0 > s.fore: return s.fore+(z0-s.fore)*(s.stem(y)-s.fore)/(s.head-s.fore)
        if z0 < s.aft: return s.aft+(z0-s.aft)*(s.stern(y)-s.aft)/(s.tail-s.aft)
        return z0
    def nom(s, z, y):
        if z > s.fore: return s.fore+(z-s.fore)*(s.head-s.fore)/(s.stem(y)-s.fore)
        if z < s.aft: return s.aft+(z-s.aft)*(s.tail-s.aft)/(s.stern(y)-s.aft)
        return z
    def b(s, z0, y):
        if z0 >= s.head-1e-6 or z0 <= s.tail+1e-6: return s.bar if z0 > 0 else 0.0
        L_ = s.ln
        if y <= 0:
            z = s.at(z0, y); k = s.keel(z); return max(s.bar*.9, s.under(s.at(z0, y*0), max(0, min(1, (y-k)/(0-k))))) if k < -.02 else s.bar*.9
        for (a, f), (c, g) in zip(L_, L_[1:]):
            if y <= c: t = (y-a)/(c-a); return max(s.bar*.9, f(s.at(z0, a))*(1-t)+g(s.at(z0, c))*t)
        a, f = L_[-1]; d = s.sheer(s.at(z0, s.sheer(z0))); t = max(0, min(1, (y-a)/max(.2, d-a))); return max(s.bar*.9, f(s.at(z0, a))+(s.top(s.at(z0, d))-f(s.at(z0, a)))*t**s.flare(z0))
    def half(s, z, y): return s.b(s.nom(z, y), y)
    def edge(s, z): return s.half(z, s.sheer(z))
    def deck(s, x, z, camber=.008): w = s.edge(z) or .01; return s.sheer(z)+camber*w*max(0, 1-(x/w)**2)
    def shell(s, p, zs, low=16, up=5, across=10, camber=.008, mat=lambda z: 'deck'):
        from mathutils import Vector
        ks = [h for h, _ in s.ln]; V, G = [], []; m = low+len(ks)+(len(ks) and 0)+up; zs = sorted(zs, reverse=True); n = len(zs)
        def col(z0):
            out = []
            for i in range(low):
                u = (i/low)**1.3; z = s.at(z0, -5)
                for _ in range(14): y = s.keel(z)*(1-u); z = s.at(z0, y)
                out.append((s.b(z0, y) if 0 < n else 0, y, z))
            d = s.sheer(s.at(z0, s.sheer(z0)))
            for h in ks: h = min(h, d); out.append((s.b(z0, h), h, s.at(z0, h)))
            a = min(ks[-1], d)
            for i in range(1, up+1): y = a+(d-a)*i/up; out.append((s.b(z0, y), y, s.at(z0, y)))
            return out
        C = [col(z) for z in zs]; m = len(C[0])
        for sg in (1, -1):
            o = len(V); V += [(sg*x, y, z) for c in C for x, y, z in c]
            for i in range(n-1):
                for j in range(m-1): q = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G.append(q if sg > 0 else q[::-1])
        o = n*m
        for j in range(m-1): G.append((j, j+1, o+j+1, o+j)); e = (n-1)*m; G.append((e+j, o+e+j, o+e+j+1, e+j+1))
        for i in range(n-1): G.append((i*m, o+i*m, o+(i+1)*m, (i+1)*m))
        out = []
        for f in G:
            q = []
            for i in f:
                if not q or (Vector(V[i])-Vector(V[q[-1]])).length > 1e-4: q.append(i)
            if len(q) > 1 and (Vector(V[q[0]])-Vector(V[q[-1]])).length < 1e-4: q.pop()
            if len(q) > 2: out.append(tuple(q))
        p.add(V, out, 'hull'); w = across+1; D = []; by = {}
        for c in C:
            x, y, z = c[-1]
            for j in range(w): u = -1+2*j/across; D.append((x*u, y+camber*x*(1-u*u), z))
        for i in range(n-1):
            for j in range(across): by.setdefault(mat((C[i][-1][2]+C[i+1][-1][2])/2), []).append((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j))
        for m_, g in by.items(): p.add(D, g, m_)
