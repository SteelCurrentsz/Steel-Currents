"""What every shell, bomb and missile is made of: bodies turned on a lathe, bodies lofted
through rounded-square sections, fins, raceways, lugs, lattice fins. Each is described once
and cut three times (fine, middling, far off), all three wearing the one skin.

Frame: metres, nose +z, up +y, the round's middle at the origin. Places along a round are
given as `s`, metres back from its nose, as the manuals give them; places round it as an
angle in degrees from its top, down over its +x side."""
import math
import numpy as np

A = np.array
CUTS = 3
rad = math.radians

def ogive(s0, r0, s1, r1, n=22, p=None):
    """From (s0, r0) to (s1, r1), lying along the body where it meets it. p: a power curve instead (1 a cone)."""
    u = np.linspace(0, 1, n+1)
    if p: f = u**p
    else:                                       # a tangent ogive's own circle
        l, h = abs(s1-s0), abs(r1-r0); R = (h*h+l*l)/(2*h); f = (np.sqrt(np.maximum(R*R-(l*(1-u))**2, 0))-(R-h))/h
    return [(s0+(s1-s0)*a, r0+(r1-r0)*b) for a, b in zip(u, f)]
def dome(s0, r1, deep, n=9, r0=0.):
    """A round end: from the axis at s0 out to r1, `deep` further aft."""
    a0 = math.asin(min(1, r0/r1)); return [(s0+deep*(1-math.cos(a)), r1*math.sin(a)) for a in np.linspace(a0, math.pi/2, n+1)]
def arc(s0, r0, s1, r1, n=8):
    """A quarter round from along the axis at (s0, r0) to (s1, r1): a boat tail, a rounded base."""
    return [(s0+(s1-s0)*math.sin(t), r1+(r0-r1)*math.cos(t)) for t in np.linspace(0, math.pi/2, n+1)]

def thin(P, tol):
    """The points of a line that matter, by how far the line without them would stray (Douglas and Peucker)."""
    keep = {0, len(P)-1}; todo = [(0, len(P)-1)]
    while todo:
        a, b = todo.pop()
        if b-a < 2: continue
        d = P[b]-P[a]; l = np.linalg.norm(d); v = P[a+1:b]-P[a]
        e = np.abs(v[:, 0]*d[1]-v[:, 1]*d[0])/l if l > 1e-9 else np.linalg.norm(v, axis=1)
        k = int(np.argmax(e))
        if e[k] > tol: k += a+1; keep.add(k); todo += [(a, k), (k, b)]
    return sorted(keep)

class Island:
    """A piece of the skin: w along the round by h round it (or out along a fin), in metres."""
    def __init__(s, name, w, h, **k): s.name, s.w, s.h = name, w, h; s.kind = 'plain'; s.fine = 1.; s.__dict__.update(k)

class Round:
    def __init__(s, id, L, fine=1.):
        s.id, s.L, s.fine = id, L, fine; s.isl = {}; s.parts = {}; s.paint = {}
    def z(s, x): return s.L/2-x
    def island(s, name, w, h, **k):
        if name not in s.isl: s.isl[name] = Island(name, w, h, **k)
        return s.isl[name]
    def put(s, part, q, P, N, U, F, isl, first=True):
        """Faces F over points P (x, y, s), with normals N and places U on the island `isl`. first: this copy is the one the shading is baked off."""
        P = A(P, float).reshape(-1, 3); N = A(N, float).reshape(-1, 3); F = A(F, int).reshape(-1, 3)
        P = np.stack([P[:, 0], P[:, 1], s.L/2-P[:, 2]], 1); N = np.stack([N[:, 0], N[:, 1], -N[:, 2]], 1); N /= np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]
        n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); area = np.linalg.norm(n, axis=1); F, n = F[area > 1e-10], n[area > 1e-10]
        turn = np.sum(n*N[F].sum(1), 1) < 0; F[turn] = F[turn][:, ::-1]
        s.parts.setdefault(part, [[] for _ in range(CUTS)])[q].append((P, N, A(U, float).reshape(-1, 2), F, isl.name, first))

    # ---- turned -------------------------------------------------------------------------------
    def lathe(s, name, pts, part='body', n=None, at=(0., 0.), sharp=22, tol=1., cuts=(0, 1, 2), squash=(1., 1.), fine=1., first=True, roll=0.):
        """pts: (s, r) from its nose aft; carried on past the base and forward again it is the inside of a nozzle."""
        P = [pts[0]]
        for p in pts[1:]:
            if abs(p[0]-P[-1][0])+abs(p[1]-P[-1][1]) > 1e-6: P.append(p)
        P = A(P, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); R = P[:, 1].max()
        lo = int(np.argmin(P[:, 0])); hi = len(P)-1-int(np.argmax(P[::-1, 0]))
        I = s.island(name, t[-1], 2*math.pi*R, kind='lathe', t=t, P=P, out=(t[lo], t[hi]), R=R, fine=fine)
        for q in cuts:
            k = thin(P, [.0016, .016, .05][q]*R*tol); Q, tq = P[k], t[k]; m = (n or max(20, min(56, int(26+R*70)))); m = [m, max(12, int(m*.46)), 8 if R < .3 else 10][q]
            d = np.diff(Q, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1)
            th = np.linspace(0, 2*math.pi, m+1); sn, cs = np.sin(th+roll), np.cos(th+roll); PP, NN, UU, FF = [], [], [], []; b = 0
            for i in range(len(Q)-1):
                e = []
                for j in (i, i+1):
                    o = i-1 if j == i else i+1; v = nn[i]
                    if 0 <= o < len(nn) and np.dot(nn[o], nn[i]) > math.cos(rad(sharp)): v = v+nn[o]
                    e.append(v/np.linalg.norm(v))
                for j, v in zip((i, i+1), e):
                    PP.append(np.stack([Q[j, 1]*sn*squash[0]+at[0], Q[j, 1]*cs*squash[1]+at[1], np.full(m+1, Q[j, 0])], 1)); NN.append(np.stack([v[1]*sn/squash[0], v[1]*cs/squash[1], np.full(m+1, v[0])], 1)); UU.append(np.stack([np.full(m+1, tq[j]), th*R], 1))
                a = b+np.arange(m); c = a+m+1; FF += [np.stack([a, a+1, c+1], 1), np.stack([a, c+1, c], 1)]; b += 2*(m+1)
            s.put(part, q, np.concatenate(PP), np.concatenate(NN), np.concatenate(UU), np.concatenate(FF), I, first)
        return I

    # ---- lofted -------------------------------------------------------------------------------
    def loft(s, name, st, part='body', n=40, cuts=(0, 1, 2), fine=1., caps=(True, True), at=(0., 0.), first=True, turn=0.):
        """st: (s, half breadth, half height, squareness 2 round..8 square, height of its middle), nose aft."""
        st = A(st, float); per = lambda r: math.pi*(r[1]+r[2])*(1+.10*(min(r[3], 8)-2)/6)
        t = np.concatenate([[0], np.cumsum(np.hypot(np.diff(st[:, 0]), np.maximum(np.abs(np.diff(st[:, 1])), np.abs(np.diff(st[:, 2])))))]); R = max(per(r) for r in st)/(2*math.pi)
        I = s.island(name, t[-1], 2*math.pi*R, kind='lathe', t=t, P=np.stack([st[:, 0], st[:, 2]], 1), out=(t[0], t[-1]), R=R, fine=fine)
        ct, sn0 = math.cos(rad(turn)), math.sin(rad(turn))
        for q in cuts:
            k = thin(np.stack([st[:, 0], st[:, 1]+st[:, 2]+st[:, 4]*.7], 1), [.0005, .02, .06][q]*R); S, tq = st[k], t[k]; m = [n, max(12, n//2//4*4), 8][q]; th = np.linspace(0, 2*math.pi, m+1)
            G = []
            for r in S:
                e = 2/r[3]; sx, cy = np.sin(th), np.cos(th); x = r[1]*np.sign(sx)*np.abs(sx)**e+at[0]; y = r[2]*np.sign(cy)*np.abs(cy)**e+r[4]+at[1]; G.append(np.stack([x*ct+y*sn0, y*ct-x*sn0, np.full(m+1, r[0])], 1))
            G = A(G); du = np.roll(G[:, :-1], -1, 1)-np.roll(G[:, :-1], 1, 1); du = np.concatenate([du, du[:, :1]], 1); dv = np.gradient(G, axis=0); N = np.cross(dv, du); mid = G.mean(1, keepdims=True)
            for i in range(len(N)):
                if np.linalg.norm(N[i]) < 1e-9 or S[i, 1] < 1e-4: N[i] = [0, 0, -1 if i == 0 else 1]
            o = (G-mid); o[..., 2] = 0; f = np.sum(N*o, -1) < 0; N[f] *= -1
            U = np.stack([np.broadcast_to(tq[:, None], G.shape[:2]), np.broadcast_to(th*R, G.shape[:2])], -1); a = (np.arange(len(S)-1)[:, None]*(m+1)+np.arange(m)).ravel(); c = a+m+1
            s.put(part, q, G, N, U, np.concatenate([np.stack([a, a+1, c+1], 1), np.stack([a, c+1, c], 1)]), I, first)
            for e, on, w in ((0, caps[0], -1), (-1, caps[1], 1)):
                if on and S[e, 1] > 1e-3: C = np.concatenate([G[e], mid[e]]); j = np.arange(m); s.put(part, q, C, np.tile([0, 0, w], (m+2, 1)), np.concatenate([U[e], [[tq[e], R]]]), np.stack([j, j+1, np.full(m, m+1)], 1), I, first)
        return I

    # ---- fins ---------------------------------------------------------------------------------
    def fin(s, name, angles, st, t, part='fins', le=.18, te=.14, blunt=.18, foil=False, both=False, at=(0., 0.), cuts=(0, 1, 2), taper=1., own=None, fine=1., cant=0., hinge=None):
        """A fin at each of `angles`. st: (out from the axis, its leading edge, its trailing edge), root to tip.
        A flat plate `t` thick, bevelled over le and te of its chord, or an aerofoil. own: its part by its number."""
        st = A(st, float); s0, s1, o0, o1 = st[:, 1].min(), st[:, 2].max(), st[:, 0].min(), st[:, 0].max(); W, H = s1-s0, o1-o0
        I = s.island(name, W, H*(2 if both else 1), kind='fin', s0=s0, o0=o0, H=H, both=both, st=st, fine=fine)
        for q in cuts:
            if q == 2: c, h = [0, 1], [0, 0]
            elif foil: c = [0, .012, .05, .15, .3, .5, .75, 1] if q == 0 else [0, .08, .3, 1]; c = A(c); h = 5*(.2969*np.sqrt(c)-.126*c-.3516*c**2+.2843*c**3-.1036*c**4)
            else: c, h = ([0, 0, le, 1-te, 1, 1], [0, blunt/2, .5, .5, blunt/2, 0]) if q == 0 else ([0, le, 1-te, 1], [0, .5, .5, 0])
            c, h = A(c, float), A(h, float); keep = range(len(st)) if q < 2 else thin(st[:, :2]+np.stack([0*st[:, 0], st[:, 2]], 1), .02*max(W, H)); S = st[list(keep)]
            for g, ang in enumerate(angles):
                e, nn = A([math.sin(rad(ang)), math.cos(rad(ang))]), A([math.cos(rad(ang)), -math.sin(rad(ang))]); PP, NN, UU, FF = [], [], [], []; b = 0; off = A(at)
                pt = lambda o, z, hh: np.concatenate([off+e*o+nn*hh, [z]])
                th = lambda o: t*(1+(taper-1)*(o-o0)/max(H, 1e-6))
                def quad(p, nrm, u):
                    nonlocal b
                    PP.extend(p); NN.extend(nrm); UU.extend(u); FF.extend([[b, b+1, b+2], [b, b+2, b+3]]); b += 4
                for w in (1, -1):
                    uv = lambda z, o: [z-s0, (o-o0)+(H if both and w < 0 else 0)]
                    for i in range(len(S)-1):
                        (oa, la, ta), (ob, lb, tb) = S[i], S[i+1]
                        for j in range(len(c)-1):
                            z = lambda l, tt, k: l+(tt-l)*c[k]; p = [pt(oa, z(la, ta, j), w*h[j]*th(oa)), pt(oa, z(la, ta, j+1), w*h[j+1]*th(oa)), pt(ob, z(lb, tb, j+1), w*h[j+1]*th(ob)), pt(ob, z(lb, tb, j), w*h[j]*th(ob))]
                            f = np.cross(p[1]-p[0], p[3]-p[0])
                            if np.linalg.norm(f) < 1e-12: f = np.cross(p[2]-p[1], p[2]-p[3])
                            if np.linalg.norm(f) < 1e-12: continue
                            side = np.concatenate([nn*w, [0]]); d = np.dot(f, side)
                            if abs(d) < 1e-9*0+1e-12: f = f*(1 if (f[2] < 0) == (j < len(c)/2) else -1)
                            elif d < 0: f = -f
                            f = f/np.linalg.norm(f); nr = [f]*4
                            if foil and q < 2:
                                sl = np.gradient(h, c+np.arange(len(c))*1e-9); ch = max(ta-la, 1e-6); v = lambda k: np.concatenate([nn*w, [-sl[k]*th(oa)/ch if k else -3.]]); nr = [v(j), v(j+1), v(j+1), v(j)]
                            quad(p, nr, [uv(z(la, ta, j), oa), uv(z(la, ta, j+1), oa), uv(z(lb, tb, j+1), ob), uv(z(lb, tb, j), ob)])
                    # its tip
                    if q < 2 and S[-1, 2]-S[-1, 1] > 1e-3:
                        o, l, tt = S[-1]; cap = np.concatenate([e, [0]])
                        for j in range(len(c)-1):
                            z0, z1 = l+(tt-l)*c[j], l+(tt-l)*c[j+1]; quad([pt(o, z0, 0), pt(o, z1, 0), pt(o, z1, w*h[j+1]*th(o)), pt(o, z0, w*h[j]*th(o))], [cap]*4, [uv(z0, o), uv(z1, o), uv(z1, o-.002), uv(z0, o-.002)])
                P = A(PP); N = A(NN)
                if cant:                         # turned a little on its own post
                    zc = (S[0, 1]+S[0, 2])/2; ca, sa = math.cos(rad(cant)), math.sin(rad(cant)); hh = (P[:, :2]-off)@nn; dz = P[:, 2]-zc; h2 = hh*ca+dz*sa; P[:, 2] = zc+dz*ca-hh*sa; P[:, :2] += np.outer(h2-hh, nn)
                    hn = N[:, :2]@nn; nz = N[:, 2].copy(); N[:, 2] = nz*ca-hn*sa; N[:, :2] += np.outer(hn*ca+nz*sa-hn, nn)
                if hinge is not None: P = P-A([0, 0, hinge-s.L/2])       # a wing on a hinge is hung about its hinge
                s.put(f'{part}{g}' if own else part, q, P, N, UU, FF, I, g == 0)
        return I

    def lattice(s, name, angles, o0, o1, s0, deep, wide, cells=(4, 3), part='fins', wall=.005):
        """A lattice fin: a frame of plates end on to the air, crossed on the slant inside."""
        I = s.island(name, deep, .1, kind='box'); W = wide
        for q in range(CUTS):
            for g, ang in enumerate(angles):
                e, nn = A([math.sin(rad(ang)), math.cos(rad(ang))]), A([math.cos(rad(ang)), -math.sin(rad(ang))]); PP, NN, UU, FF = [], [], [], []; b = 0
                def plate(a, c, w):
                    nonlocal b
                    a, c = A(a, float), A(c, float); d = (c-a)/np.linalg.norm(c-a); m = A([-d[1], d[0]]); L = np.linalg.norm(c-a)
                    for sg in (1, -1):
                        X = [a+m*w/2*sg, c+m*w/2*sg]; p = [np.concatenate([e*x[0]+nn*x[1], [z]]) for x, z in ((X[0], s0), (X[1], s0), (X[1], s0+deep), (X[0], s0+deep))]; v = np.concatenate([(e*m[0]+nn*m[1])*sg, [0]]); PP.extend(p); NN.extend([v]*4); UU.extend([[0, 0], [0, min(L, .1)], [deep, min(L, .1)], [deep, 0]]); FF.extend([[b, b+1, b+2], [b, b+2, b+3]]); b += 4
                    if q == 0:
                        for z, v in ((s0, -1), (s0+deep, 1)): p = [np.concatenate([e*x[0]+nn*x[1], [z]]) for x in (a+m*w/2, c+m*w/2, c-m*w/2, a-m*w/2)]; PP.extend(p); NN.extend([[0, 0, v]]*4); UU.extend([[0, 0], [0, min(L, .1)], [.003, min(L, .1)], [.003, 0]]); FF.extend([[b, b+1, b+2], [b, b+2, b+3]]); b += 4
                C = [(o0, -W/2), (o1, -W/2), (o1, W/2), (o0, W/2)]
                for i in range(4): plate(C[i], C[(i+1) % 4], wall*1.5)
                if q < 2:
                    nx, ny = cells; dx, dy = (o1-o0)/nx, W/ny; k = nx+ny
                    for i in range(1, k):       # slanting one way and then the other
                        for f in (1, -1):
                            pts = []
                            for u in np.linspace(0, nx, 2*nx*ny+1):
                                v = i-u
                                if -1e-6 <= v <= ny+1e-6: pts.append((u, v))
                            if len(pts) > 1: a, c = pts[0], pts[-1]; plate((o0+a[0]*dx, f*(a[1]*dy-W/2)), (o0+c[0]*dx, f*(c[1]*dy-W/2)), wall*.8)
                s.put(part, q, PP, NN, UU, FF, I, g == 0)
        return I

    # ---- what stands on it --------------------------------------------------------------------
    def fairing(s, name, angles, s0, s1, w, h, r, ends=(.1, .1), part='body', m=8, at=(0., 0.), cuts=(0, 1), square=3.):
        """A raceway: a long low blister on a body r in radius (a number, or by s), let down into it at its ends."""
        rr = r if callable(r) else (lambda x: r); I = s.island(name, s1-s0, w*1.8, kind='fairing', s0=s0, W=w)
        for q in cuts:
            mm = [m, 3, 2][q]; Z = sorted({s0, s1, *(s0+ends[0]*k for k in ((.15, .45, 1) if q == 0 else (1,))), *(s1-ends[1]*k for k in ((.15, .45, 1) if q == 0 else (1,)))})
            for g, ang in enumerate(angles):
                e, nn = A([math.sin(rad(ang)), math.cos(rad(ang))]), A([math.cos(rad(ang)), -math.sin(rad(ang))]); G = []; f = np.linspace(-1, 1, mm+1)
                for z in Z:
                    k = min(1, math.sqrt(max(0, (z-s0)/ends[0])) if ends[0] else 1, math.sqrt(max(0, (s1-z)/ends[1])) if ends[1] else 1); R = rr(z); x = f*w/2; y = np.sqrt(np.maximum(R*R-x*x, 0))-.004*0+h*k*np.maximum(1-np.abs(f)**square, 0)**(1/square)-(.002 if q else .001); G.append(np.stack([*(A(at)+np.outer(x, nn)+np.outer(y, e)).T, np.full(mm+1, z)], 1))
                G = A(G); du = np.gradient(G, axis=1); dv = np.gradient(G, axis=0); N = np.cross(dv, du); v = np.concatenate([e, [0]]); N[np.sum(N*v, -1) < 0] *= -1; N += v*1e-6
                U = np.stack([np.broadcast_to((A(Z)-s0)[:, None], G.shape[:2]), np.broadcast_to((f+1)/2*w*1.8, G.shape[:2])], -1); a = (np.arange(len(Z)-1)[:, None]*(mm+1)+np.arange(mm)).ravel(); c = a+mm+1; s.put(part, q, G, N, U, np.concatenate([np.stack([a, a+1, c+1], 1), np.stack([a, c+1, c], 1)]), I, g == 0)
        return I
    def box(s, name, angle, z, size, r, part='body', bevel=.18, cuts=(0, 1), at=(0., 0.)):
        """A block standing on it: size (across, out, along), its foot r from the axis."""
        w, h, l = size; I = s.island(name, l, w+2*h, kind='box'); e, nn = A([math.sin(rad(angle)), math.cos(rad(angle))]), A([math.cos(rad(angle)), -math.sin(rad(angle))])
        for q in cuts:
            b = bevel*min(w, h, l) if q == 0 else 0; f = lambda x, y, zz: np.concatenate([A(at)+nn*x+e*(r+y), [z+zz]]); PP, NN, UU, FF = [], [], [], []
            top = [(-w/2+b, h, -l/2+b), (w/2-b, h, -l/2+b), (w/2-b, h, l/2-b), (-w/2+b, h, l/2-b)]; rim = [(-w/2, h-b, -l/2), (w/2, h-b, -l/2), (w/2, h-b, l/2), (-w/2, h-b, l/2)]; foot = [(x, 0, zz) for x, _, zz in rim]; F = [top]+([[top[i], top[(i+1) % 4], rim[(i+1) % 4], rim[i]] for i in range(4)] if b else [])+[[rim[i], rim[(i+1) % 4], foot[(i+1) % 4], foot[i]] for i in range(4)]
            for c in F:
                p = [f(*x) for x in c]; v = np.cross(p[1]-p[0], p[2]-p[0]); o = np.mean(p, 0)-f(0, h/2, 0); v = v if np.dot(v, o) > 0 else -v; k = len(PP); PP += p; NN += [v]*4; UU += [[x[2]+l/2, h+w/2+x[0]+(np.sign(x[0])*(h-x[1]))] for x in c]; FF += [[k, k+1, k+2], [k, k+2, k+3]]
            s.put(part, q, PP, NN, UU, FF, I)
        return I
    def lugs(s, places, r, angle=0, k=None):
        """The hoops it hangs by."""
        k = k or max(.55, min(1.3, r/.15)); e, nn = A([math.sin(rad(angle)), math.cos(rad(angle))]), A([math.cos(rad(angle)), -math.sin(rad(angle))])
        for z in places:
            p = [A([*(e*(r-.004+u*.036*k)), z+v*.021*k]) for u, v in ((0, -1), (.62, -1), (1, -.45), (1, .45), (.62, 1), (0, 1))]
            for i in range(5): s.rod('lug', p[i], p[i+1], .0062*k, cuts=(0,), n=8)
            s.box('lug', angle, z, (.010*k, .034*k, .040*k), r-.004, cuts=(1,))

    def tris(s, q): return sum(len(x[3]) for p in s.parts.values() for x in p[q])

def rod(s, name, a, b, r, part='body', cuts=(0, 1), n=8):
    """A round bar from a to b, (x, y, s) each."""
    a, b = A(a, float), A(b, float); d = b-a; L = np.linalg.norm(d); d /= L; u = np.cross(d, [0, 0, 1]) if abs(d[2]) < .9 else np.cross(d, [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(d, u); I = s.island(name, L, 2*math.pi*r, kind='box')
    for q in cuts:
        m = [n, 4, 3][q]; t = np.linspace(0, 2*math.pi, m+1); c = np.outer(np.cos(t), u)+np.outer(np.sin(t), v); P = np.concatenate([a+c*r, b+c*r]); U = np.concatenate([np.stack([0*t, t*r], 1), np.stack([0*t+L, t*r], 1)]); i = np.arange(m); k = i+m+1; s.put(part, q, P, np.concatenate([c, c]), U, np.concatenate([np.stack([i, i+1, k+1], 1), np.stack([i, k+1, k], 1)]), I)
Round.rod = rod
