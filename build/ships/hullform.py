"""Steel Currents: Naval Battles. A flush-decked hull faired through sections taken off
her plans: at each level of her side one smooth line from her stem to her stern."""
from kitship import *

FT = .3048


def spline(X, Y):
    """The natural cubic through the points: curvature runs on from one span to the next."""
    n = len(X); h = [X[i+1]-X[i] for i in range(n-1)]; a = [0]*n; c = [0]*n; d = [0]*n
    for i in range(1, n-1):
        A = h[i-1]; B = 2*(h[i-1]+h[i]); R = 6*((Y[i+1]-Y[i])/h[i]-(Y[i]-Y[i-1])/h[i-1]); m = B-A*c[i-1]; c[i] = h[i]/m; d[i] = (R-A*d[i-1])/m
    M = [0]*n
    for i in range(n-2, 0, -1): M[i] = d[i]-c[i]*M[i+1]

    def f(x):
        i = 0
        while i < n-2 and x > X[i+1]: i += 1
        a_, b_ = X[i+1]-x, x-X[i]; q = h[i]
        return (M[i]*a_**3+M[i+1]*b_**3)/(6*q)+(Y[i]/q-M[i]*q/6)*a_+(Y[i+1]/q-M[i+1]*q/6)*b_
    return f


def fair(S, keel, deck, along=.6, up=2, n=30, hold=()):
    """Sections read off several drawings, faired into one another: each half-breadth may give
    a little so that no line along her side, and no section, has a lump in it. along, up: how
    stiff the batten is; hold: frames that keep their shape. Her deck edge stays as it was drawn."""
    import numpy as np
    k, d = table(keel), table(deck); fr = sorted(S); T = np.array([(j/n)**1.35 for j in range(n+1)]); B = []
    for f in fr: q = table([((h-k(f))/(d(f)-k(f)), b) for h, b in S[f]]); B.append([q(t) for t in T])
    B = np.array(B); m = len(fr); N = m*(n+1); at = lambda i, j: i*(n+1)+j; A = np.zeros((N, N)); R = np.zeros(N)
    for i, f in enumerate(fr):
        for j in range(n+1): w = 1e4 if j == n or i in (0, m-1) or f in hold else 1.0; A[at(i, j), at(i, j)] += w; R[at(i, j)] += w*B[i, j]
    def bend(x, ids, lam, y0=None):
        for a in range(1, len(x)-1):
            p, q = x[a]-x[a-1], x[a+1]-x[a]; c = np.array([2/(p*(p+q)), -2/(p*q), 2/(q*(p+q))]); v = lam*((p+q)/2)
            if y0 is not None: v /= (1+(sum(c*y0[a-1:a+2])/.035)**2)**2                   # the turn of her bilge is meant to turn
            for r in range(3):
                for s_ in range(3): A[ids[a-1+r], ids[a-1+s_]] += v*c[r]*c[s_]
    for j in range(n): bend([float(f) for f in fr], [at(i, j) for i in range(m)], along*30)
    for i, f in enumerate(fr): bend([t*(d(f)-k(f)) for t in T], [at(i, j) for j in range(n+1)], up*30, B[i])
    X = np.linalg.solve(A, R).reshape(m, n+1)
    return {f: [(k(f)+t*(d(f)-k(f)), max(.02, float(X[i, j]))) for j, t in enumerate(T)] for i, f in enumerate(fr)}


def batten(pts, lam=60, hold=()):
    """One line along her, faired: (frame, half-breadth) points, each of which may give a little; `hold`: frames that may not."""
    import numpy as np
    pts = sorted(pts); x = [float(a) for a, _ in pts]; y = np.array([b for _, b in pts]); n = len(x); A = np.zeros((n, n)); R = np.zeros(n)
    for i in range(n): w = 1e4 if i in (0, n-1) or x[i] in hold else 1.0; A[i, i] += w; R[i] += w*y[i]
    for a in range(1, n-1):
        p, q = x[a]-x[a-1], x[a+1]-x[a]; c = (2/(p*(p+q)), -2/(p*q), 2/(q*(p+q))); v = lam*((p+q)/2)
        for i in range(3):
            for j in range(3): A[a-1+i, a-1+j] += v*c[i]*c[j]
    return [(a, float(b)) for a, b in zip(x, np.linalg.solve(A, R))]


class Form:
    """sections {frame: [(height ft, half-breadth ft)]}, the last at her deck edge.
    keel(f), deck(f): the foot of a section and her deck edge, ft over her base line.
    stem(h), stern(h): the frame of her ends at a height. plan [(frames in from her
    stern, share of the breadth at the last section)]: how her stern rounds in.
    space: metres a frame; z0: the frame z = 0; base: y of her base line.
    knots: [(share of the way up her side, its height along her)], lines her side is folded
    along (the foot of an armour belt over a blister): a level is measured from knot to knot,
    so that a fold stays one sharp line from end to end of her."""
    def __init__(s, sections, keel, deck, stem, stern, plan, space, f0, base, k0, bar=.16, knots=(), nose=None):
        s.space, s.f0, s.base = space, f0, base; s.k, s.d = table(keel), table(deck); s.stem, s.stern = table(stem), table(stern)
        s.fr = sorted(sections); s.last = s.fr[-1]; s.plan = table(plan); s.k0 = k0; s.bar = bar; s.nose = table(nose) if nose else None
        s.sec = {}; s.knots = [(a, table(q)) for a, q in knots]
        for f, pts in sections.items():
            k, d = s.k(f), s.d(f); s.sec[f] = table([(s.share(f, h, k), b) for h, b in pts])
            if s.knots: q = table(pts); ts = sorted({round(t, 5) for t in [i/40 for i in range(41)]+[a for a, _ in s.knots]+[s.share(f, h, k) for h, _ in pts]}); s.sec[f] = table([(t, q(s.height(f, t, k))) for t in ts])      # smooth in feet, not in shares: a fold's narrow band would throw the curve
        s.cache = {}
        s.sheer = table([((s.f0-f)*space, s.y(h)) for f, h in reversed(deck)])

    def marks(s, f, foot):
        return [(0.0, foot)]+[(a, q(f)) for a, q in s.knots]+[(1.0, s.d(f))]
    def height(s, f, t, foot):
        """How high level t is at a frame where her side starts at `foot`."""
        if not s.knots: return foot+t*(s.d(f)-foot)
        m = s.marks(f, foot); i = next(i for i in range(len(m)-1) if t <= m[i+1][0]+1e-9); (a, u), (b, v) = m[i], m[i+1]; return u+(v-u)*(t-a)/(b-a)
    def share(s, f, h, foot):
        """Which level a height is at."""
        if not s.knots: return (h-foot)/(s.d(f)-foot)
        m = s.marks(f, foot); i = next((i for i in range(len(m)-1) if h <= m[i+1][1]), len(m)-2); (a, u), (b, v) = m[i], m[i+1]; return a+(b-a)*(h-u)/(v-u)
    def z(s, f): return (s.f0-f)*s.space
    def f(s, z): return s.f0-z/s.space
    def y(s, h): return h*FT+s.base
    def ends(s, t):
        """(stem frame, its height), (stern frame, its height) at level t."""
        if ('e', t) in s.cache: return s.cache['e', t]
        a, b = 0.0, s.last+5
        for _ in range(12): ha = s.height(a, t, s.k0[0]); a = s.stem(ha); hb = s.height(b, t, s.k0[1]); b = s.stern(hb)
        s.cache['e', t] = r = (a, ha), (b, hb); return r

    def line(s, t):
        t = round(t, 4)
        if t not in s.cache: s.cache[t] = spline([s.ends(t)[0][0]]+s.fr, [s.bar*(.6+.4*t)]+[s.sec[f](t) for f in s.fr])
        return s.cache[t]

    def foot(s, f, t=None):
        a, b = s.ends(0); return s.k0[0] if f <= a[0] else s.k0[1] if f >= b[0] else s.k(f)

    def b(s, f, t):
        """Half-breadth in feet at a frame and a level."""
        (a, _), (e, _) = s.ends(t)
        if f <= a: return s.bar*(.6+.4*t)
        if f >= e: return 0.0
        v = s.line(t)(min(f, s.last))
        if f > s.last: v *= s.plan(e-f)/s.plan(e-s.last)
        if s.nose and t > .6: v += s.nose(f-a)*((t-.6)/.4)**2                # a blunt head to her stem, drawn out over its first few frames
        return max(0.0, v)

    def half(s, z, y):
        """Half-breadth in metres at a place on her side."""
        f = s.f(z); return s.b(f, min(1, max(0, s.share(f, (y-s.base)/FT, s.foot(f)))))*FT

    def edge(s, z): return s.half(z, 99)
    def deck(s, x, z, camber=.046):
        w = s.edge(z) or .01; return s.sheer(z)+camber*w*max(0, 1-(x/w)**2)

    def shell(s, p, stations, sternin, rows=28, across=10, camber=.046, paint=None):
        """Her shell and her deck. stations: frames at her deck from her stem aft to her last
        section; sternin: how far in from her stern the columns after it stand."""
        if s.knots:                                                     # rows shared out between her folds, close together at her bilge
            a = [0]+[q[0] for q in s.knots]+[1]; n_ = [max(1, round(rows*(v-u))) for u, v in zip(a, a[1:])]; n_[0] = rows-sum(n_[1:]); T_ = [0.0]
            for q, (u, v) in enumerate(zip(a, a[1:])): T_ += [u+(v-u)*((i/n_[q])**1.45 if not q else i/n_[q]) for i in range(1, n_[q]+1)]
        else: T_ = [(i/rows)**1.45 for i in range(rows+1)]
        a1 = s.ends(1)[0][0]; W = []
        for q in stations: W.append(('f', q))
        for q in sternin: W.append(('s', q))
        fade = lambda q: max(0, 1-(q-a1)/26)**1.5
        def F(c, t):
            (a, _), (e, _) = s.ends(t)
            if c[0] == 's': return e-c[1]
            q = c[1]; e1 = s.ends(1)[1][0]; w = max(0, 1-(s.last-q)/18) if s.last-q < 18 else 0
            return q+(a-a1)*fade(q)+(e-e1)*w*w*(3-2*w)
        V, G = [], []; n, m = len(W), rows+1
        for sg in (1, -1):
            o = len(V)
            for c in W:
                for t in T_:
                    f = F(c, t); (a, ha), (e, he) = s.ends(t)
                    k = s.foot(f); h = s.height(max(f, a1), t, k); f = max(f, a); V.append((sg*s.b(f, t)*FT if c != ('s', 0) else 0.0, s.y(h), s.z(f)))
            for i in range(n-1):
                for j in range(rows): q = (o+i*m+j, o+(i+1)*m+j, o+(i+1)*m+j+1, o+i*m+j+1); G.append(q if sg > 0 else q[::-1])
        # Her paint is cut at her waterline and at the top of her boot topping: a corner that all but lies on
        # either is put on it, or the cut leaves slivers there that weld shut on one side of it only.
        for i in range(2*n):
            C = V[i*m:(i+1)*m]
            for lv in (0.0, .6):
                j = min(range(m), key=lambda j: abs(C[j][1]-lv)); d = lv-C[j][1]
                if 0 < abs(d) < .13 and 0 < j < rows:
                    e = C[j+(1 if d > 0 else -1)]; t = d/(e[1]-C[j][1]); V[i*m+j] = tuple(p+(q-p)*t for p, q in zip(C[j], e))
        o = n*m
        for j in range(rows): G.append((j, j+1, o+j+1, o+j))                               # the bar of her stem
        for i in range(n-1): G.append((i*m, o+i*m, o+(i+1)*m, (i+1)*m))                     # her flat keel
        s.add(p, V, G, 'hull')
        # her deck, cambered
        top = [V[i*m+rows] for i in range(n)]; D_, G = [], []; w = across+1
        for x, y, z in top:
            for j in range(w): u = -1+2*j/across; D_.append((x*u, y+camber*x*(1-u*u), z))
        for i in range(n-1):
            for j in range(across): G.append((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j))
        if not paint: s.add(p, D_, G, 'deck')
        else:                                                     # paint(z): what her deck is laid with there
            by = {}
            for g in G: by.setdefault(paint(sum(D_[i][2] for i in g)/4), []).append(g)
            for m_, g in by.items(): s.add(p, D_, g, m_)
        s.top = top; return top

    def add(s, p, V, F, mat):
        """Faces with no area left out, their doubled corners taken together."""
        out = []
        for f in F:
            q = []
            for i in f:
                if not q or (Vector(V[i])-Vector(V[q[-1]])).length > 1e-5: q.append(i)
            if len(q) > 1 and (Vector(V[q[0]])-Vector(V[q[-1]])).length < 1e-5: q.pop()
            if len(q) > 2: out.append(tuple(q))
        p.add(V, out, mat)


class Broken(Form):
    """A hull with a break: her sections go up to her upper deck all along, and are plated up
    to it only forward of frame `brk`; abaft it her side stops at her main deck.
    main(f): her main deck's edge, ft over her base line. camber: metres a metre of half-breadth."""
    def __init__(s, *a, main, brk, camber=.026, **k):
        super().__init__(*a, **k); s.mate = None; s.md = table(main); s.brk = brk; s.camber = camber; s.zb = s.z(brk)
        s.main_y = table([((s.f0-f)*s.space, s.y(h)) for f, h in reversed(main)]); s.upper_y = s.sheer

    def on(s, sg):
        """Her lines on one side of her: her own to port, and to starboard too but for a ship whose sides differ."""
        return s if sg > 0 or s.mate is None else s.mate
    def sheer_at(s, z): return s.upper_y(z) if z >= s.zb-1e-6 else s.main_y(z)
    def edge(s, z, main=None): y = s.main_y(z) if (main if main is not None else z < s.zb-1e-6) else s.upper_y(z); return s.half(z, y)

    def deck(s, x, z, main=None):
        m = main if main is not None else z < s.zb-1e-6
        w = s.edge(z, m) or .01; return (s.main_y(z) if m else s.upper_y(z))+s.camber*w*max(0, 1-(x/w)**2)

    def shell(s, p, stations, sternin, rows=26, up=8, across=12, cut=()):
        a1 = s.ends(1)[0][0]; W = [('f', q) for q in stations]+[('s', q) for q in sternin]
        fade = lambda q: max(0, 1-(q-a1)/26)**1.5
        def F(c, t):
            (a, _), (e, _) = s.ends(t)
            if c[0] == 's': return e-c[1]
            q = c[1]; e1 = s.ends(1)[1][0]; w = max(0, 1-(s.last-q)/18) if s.last-q < 18 else 0
            return q+(a-a1)*fade(q)+(e-e1)*w*w*(3-2*w)
        def tm(c):                                          # the level of her main deck in a column
            f = c[1] if c[0] == 'f' else s.ends(.8)[1][0]-c[1]; k = s.foot(f); return s.share(f, s.md(f), k) if s.knots else (s.md(f)-k)/(s.d(max(f, a1))-k)
        V, G = [], []; m = rows+1; fw = [i for i, c in enumerate(W) if c[0] == 'f' and c[1] <= s.brk+1e-6]; idx = {}
        def put(sg, i, j, t):
            c = W[i]; f = F(c, t); (a, _), _e = s.ends(t); k = s.foot(f); h = s.height(f, t, k) if s.knots else k+t*(s.d(max(f, a1))-k); f = max(f, a)
            idx[sg, i, j] = len(V); V.append((sg*s.on(sg).b(f, t)*FT if c != ('s', 0) else 0.0, s.y(h), s.z(f)))
        for sg in (1, -1):
            for i, c in enumerate(W):
                T = tm(c)
                if s.knots:                                              # her rows run along her folds, so that each stays one sharp line
                    a = [0]+[q[0] for q in s.knots]+[T]; n_ = [max(1, round(rows*(v-u)/T)) for u, v in zip(a, a[1:])]; n_[0] = rows-sum(n_[1:]); T_ = [0.0]
                    for q, (u, v) in enumerate(zip(a, a[1:])): T_ += [u+(v-u)*((e/n_[q])**1.45 if not q else e/n_[q]) for e in range(1, n_[q]+1)]
                    for j in range(m): put(sg, i, j, T_[j])
                else:
                    for j in range(m): put(sg, i, j, T*(j/rows)**1.4)
                if i in fw:
                    for j in range(1, up+1): put(sg, i, rows+j, T+(1-T)*j/up)
            for i in range(len(W)-1):
                for j in range(rows+(up if i+1 in fw else 0)):
                    q = (idx[sg, i, j], idx[sg, i+1, j], idx[sg, i+1, j+1], idx[sg, i, j+1]); G.append(q if sg > 0 else q[::-1])
        for j in range(rows+up): G.append((idx[1, 0, j], idx[1, 0, j+1], idx[-1, 0, j+1], idx[-1, 0, j]))
        for i in range(len(W)-1): G.append((idx[1, i, 0], idx[-1, i, 0], idx[-1, i+1, 0], idx[1, i+1, 0]))
        s.add(p, V, G, 'hull')
        def deck_(top, mat_of, sub=across):
            D_, w = [], sub+1; B = {}
            for x, y, z, *o in top:                         # o: how far her deck reaches to starboard, where that is not as far
                for j in range(w): u = -1+2*j/sub; D_.append((x*u if u > 0 or not o else o[0]*u, y+s.camber*x*(1-u*u), z))
            for i in range(len(top)-1):
                g = B.setdefault(mat_of((top[i][2]+top[i+1][2])/2), [])
                for j in range(sub): g.append((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j))
            for mt, g in B.items(): s.add(p, D_, g, mt)
        T3 = lambda i, j: V[idx[1, i, j]] if s.mate is None else (*V[idx[1, i, j]], -V[idx[-1, i, j]][0])
        s.top = [T3(i, rows+up) for i in fw]; s.low = [T3(i, rows) for i in range(len(W)) if W[i][0] == 's' or W[i][1] >= s.brk-1e-6]
        return s.top, s.low, deck_



class Stepped(Form):
    """A Form whose deck goes up or down in a step: her lines are faired under `over`, a smooth height ((frame, ft) points, her deck's
    own at her ends) that runs on past each step, and each length of her is cut off at the deck she has there."""
    def __init__(s, sections, over, **k):
        s.v = table(over); super().__init__(sections, **k)
        for f, pts in sections.items(): a = s.k(f); q = [(s.to(f, h, a), b) for h, b in pts]; s.sec[f] = table(q+([(1.0, q[-1][1])] if q[-1][0] < .999 else []))
    def to(s, f, h, foot): return (h-foot)/(s.v(f)-foot)
    def b(s, f, t):
        (a, _), (e, _) = s.ends(t)
        if f <= a: return s.bar*(.6+.4*t)
        if f >= e: return 0.0
        k = s.foot(f); v = s.line(round(min(1, max(0, s.to(f, k+t*(s.d(f)-k), k))), 3))(min(f, s.last))
        return max(0.0, v*s.plan(e-f)/s.plan(e-s.last) if f > s.last else v)


def lopsided(port, starboard, **k):
    """A hull broader on one side than on the other: two sets of sections on one keel, her port one the form
    everything else asks, `L.on(-1)` her starboard one."""
    L = Broken(port, **k); L.mate = Broken(starboard, **k); return L


NUM = {'4': [((0, 1), (0, .42)), ((0, .42), (1, .42)), ((.72, 1), (.72, 0))], '5': [((1, 1), (0, 1)), ((0, 1), (0, .55)), ((0, .55), (1, .55)), ((1, .55), (1, 0)), ((1, 0), (0, 0))],
       '0': [((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 0))], '1': [((.5, 0), (.5, 1))], '2': [((0, 1), (1, 1)), ((1, 1), (1, .5)), ((1, .5), (0, .5)), ((0, .5), (0, 0)), ((0, 0), (1, 0))],
       '3': [((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 0)), ((.2, .5), (1, .5))], '6': [((1, 1), (0, 1)), ((0, 1), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (1, .52)), ((1, .52), (0, .52))],
       '7': [((0, 1), (1, 1)), ((1, 1), (1, 0))], '8': [((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 0)), ((0, .52), (1, .52))], '9': [((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, .48)), ((0, .48), (1, .48))]}


def number(p, L, text, z, y, h, mat='white', lift=.012):
    """Her number painted on both bows (or quarters), laid on her plating. z: its middle; y: its foot."""
    w, s = h*.56, h*.15; gap = h*.24; tot = len(text)*w+(len(text)-1)*gap
    for sg in (1, -1):
        for k, ch in enumerate(text):
            u0 = -tot/2+k*(w+gap)
            for (a, b), (c, d) in NUM[ch]:
                x0, x1 = min(a, c)*(w-s), max(a, c)*(w-s)+s; y0, y1 = min(b, d)*(h-s), max(b, d)*(h-s)+s
                n, m = max(1, round((x1-x0)/.25)), max(1, round((y1-y0)/.2)); V = []
                for i in range(n+1):
                    for j in range(m+1): Z = z-sg*(u0+lerp(x0, x1, i/n)); Y = y+lerp(y0, y1, j/m); V.append((sg*(L.half(Z, Y)+lift), Y, Z))
                M = m+1; p.add(V, [q if sg > 0 else q[::-1] for q in [(i*M+j, (i+1)*M+j, (i+1)*M+j+1, i*M+j+1) for i in range(n) for j in range(m)]], mat)
