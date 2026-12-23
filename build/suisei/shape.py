"""The Yokosuka D4Y Suisei, inline-engined (D4Y1/D4Y2), as shapes.

Plan, side and front read off a scaled three-view (the D4Y4's, which shares her
wing, after fuselage and tail); her Atsuta nose, chin scoop, exhausts, hood,
sight, legs and paint off photographs of the machine in the Yushukan, Tokyo.

Frame: level, metres, nose +z, up +y, thrust line of the drawing at y = 0. The
game calls her +x side R and her -x side L. Everything is a soup of triangles
with a normal a corner: position, normal, picture coordinates, tag, piece.
"""
import math
import numpy as np

PI = math.pi
TILT = 0.1913            # nose up, standing on her three wheels
GROUND = -1.728          # the deck, in the level frame turned up
DZ = -0.2
SPAN2 = 5.75
ROOT, CLIP, TAIL = 0.68, 3.40, -2.80   # where a wing, an outer panel, a tail comes away
THRUST = 0.16
PROP = (0.0, THRUST, 3.60)
PROP_R = 1.60
BAY = (0.30, -0.95, 1.30)              # half width, after end, fore end
WELL = (0.25, -2.02, -1.42)            # the gunner's
GUN = (0.0, 0.74, -1.72)
LEG = (2.44, -0.40, 1.36)
WHEEL = (2.31, -1.74, 1.50, 0.305)
TWHEEL = (0.0, -0.636, -5.33, 0.092)
THINGE = (0.0, -0.42, -5.16)
STORE = (0.0, -0.715, 0.22)
TAG = dict(skin=0, metal=7, glass=2, tyre=6, exhaust=3, blade=4, bomb=12, primer=20, alloy=21, black=22)

def smooth(t): t = np.clip(t, 0, 1); return t*t*(3-2*t)

def pchip(tab):
    """Smooth through a table without overshoot: [(z, a, b, ...)] any order."""
    A = np.array(sorted(tab), float); X = A[:, 0]; Y = A[:, 1:]
    h = np.diff(X)[:, None]; d = np.diff(Y, axis=0)/h; m = np.zeros_like(Y)
    w1, w2 = 2*h[1:]+h[:-1], h[1:]+2*h[:-1]
    with np.errstate(divide='ignore', invalid='ignore'):
        k = (w1+w2)/(w1/d[:-1]+w2/d[1:])
    m[1:-1] = np.where(d[:-1]*d[1:] > 0, k, 0); m[0], m[-1] = d[0], d[-1]
    def f(x):
        x = np.asarray(x, float); i = np.clip(np.searchsorted(X, x)-1, 0, len(X)-2)
        H = X[i+1]-X[i]; t = np.clip((x-X[i])/H, 0, 1)[..., None]; H = H[..., None]
        return (2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*H*m[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*H*m[i+1]
    return f

# ---- a soup of triangles ---------------------------------------------------
class Soup:
    def __init__(s): s.P, s.N, s.U, s.G, s.S, s.M = [], [], [], [], [], []
    def add(s, P, N, tag, seg, mode, U=None):
        P = np.asarray(P, float).reshape(-1, 3, 3); n = len(P)
        if not n: return
        c = np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0]); ok = np.linalg.norm(c, axis=1) > 1e-9
        s.P.append(P[ok]); s.N.append(np.asarray(N, float).reshape(-1, 3, 3)[ok])
        s.U.append((np.zeros((n, 3, 2)) if U is None else np.asarray(U, float))[ok])
        s.G.append((np.full(n, tag) if np.isscalar(tag) else np.asarray(tag))[ok])
        s.S.append((np.full(n, seg, dtype=object) if isinstance(seg, str) else np.asarray(seg, object))[ok])
        s.M.append((np.full(n, mode, dtype=object) if isinstance(mode, str) else np.asarray(mode, object))[ok])
    def done(s):
        s.P, s.N, s.U = (np.concatenate(a) for a in (s.P, s.N, s.U)); s.G, s.S, s.M = (np.concatenate(a) for a in (s.G, s.S, s.M)); return s

def unit(v): return v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)

def soup_normals(P, angle=38):
    """A normal a corner: the faces meeting there within `angle` of its own, by area."""
    P = np.asarray(P, float).reshape(-1, 3, 3); fn = np.cross(P[:, 1]-P[:, 0], P[:, 2]-P[:, 0]); un = unit(fn)
    key = np.round(P.reshape(-1, 3), 5); _, ix = np.unique(key, axis=0, return_inverse=True); ix = ix.reshape(-1)
    at = [[] for _ in range(ix.max()+1)]
    for c, k in enumerate(ix): at[k].append(c//3)
    cs = math.cos(math.radians(angle)); out = np.zeros((len(P)*3, 3))
    for c, k in enumerate(ix):
        f = at[k]; g = [j for j in f if un[j] @ un[c//3] > cs]; out[c] = fn[g].sum(0) if g else fn[c//3]
    return unit(out).reshape(-1, 3, 3)

def grid(G, flip=False, angle=None, wrap=False):
    """Rows x columns of points -> triangles and normals, turned to look out."""
    G = np.asarray(G, float); a, b, c, d = G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]
    T = np.stack([np.stack([a, b, c], -2), np.stack([a, c, d], -2)], 2).reshape(-1, 3, 3)
    if flip: T = T[:, ::-1]
    return T, soup_normals(T, angle or 60)

def clip(P, N, U, ax, at):
    """Faces cut along the plane x[ax] = at; every piece lies on one side."""
    s = P[:, :, ax]-at; s[np.abs(s) < 1e-6] = 0; cross = (s.max(1) > 0) & (s.min(1) < 0); keep = ~cross
    oP, oN, oU, src = [P[keep]], [N[keep]], [U[keep]], [np.nonzero(keep)[0]]
    for i in np.nonzero(cross)[0]:
        for sg in (1, -1):
            poly = []
            for k in range(3):
                j = (k+1) % 3; A = (P[i, k], N[i, k], U[i, k]); B = (P[i, j], N[i, j], U[i, j]); sa, sb = s[i, k]*sg, s[i, j]*sg
                if sa >= 0: poly.append(A)
                if sa*sb < 0: t = sa/(sa-sb); poly.append(tuple(A[q]+(B[q]-A[q])*t for q in range(3)))
            for k in range(1, len(poly)-1):
                t = (poly[0], poly[k], poly[k+1]); oP.append(np.array([[v[0] for v in t]])); oN.append(unit(np.array([[v[1] for v in t]]))); oU.append(np.array([[v[2] for v in t]])); src.append(np.array([i]))
    return np.concatenate(oP), np.concatenate(oN), np.concatenate(oU), np.concatenate(src)

# ---- solids for fittings ---------------------------------------------------
def tris(V, F):
    V = np.asarray(V, float); return np.array([[V[f[0]], V[f[k]], V[f[k+1]]] for f in F for k in range(1, len(f)-1)])
def turned(T):
    """A closed solid looking outward, by its volume."""
    c = T.reshape(-1, 3).mean(0); q = T-c; v = np.einsum('ij,ij->', q[:, 0], np.cross(q[:, 1], q[:, 2])); return T[:, ::-1] if v < 0 else T
def tube(pts, r, n=8, cap=True, flat=1.0, up=(0, 1, 0)):
    """Round bar through points, r a number or one a point; `flat` squashes it across."""
    P = np.asarray(pts, float); R = np.broadcast_to(np.asarray(r, float), (len(P),)); rows = []; u0 = np.array(up, float)
    for i, p in enumerate(P):
        t = unit(P[min(i+1, len(P)-1)]-P[max(i-1, 0)]); u = u0-t*(u0 @ t)
        if np.linalg.norm(u) < 1e-3: u = np.array([1., 0, 0])-t*t[0]
        u = unit(u); w = np.cross(t, u)
        a = np.arange(n)*2*PI/n; rows.append(p+R[i]*(np.cos(a)[:, None]*w*flat+np.sin(a)[:, None]*u))
    V = np.concatenate(rows); F = [(k*n+j, k*n+(j+1) % n, (k+1)*n+(j+1) % n, (k+1)*n+j) for k in range(len(P)-1) for j in range(n)]
    if cap: F += [tuple(range(n))[::-1], tuple(range((len(P)-1)*n, len(P)*n))]
    return turned(tris(V, F))
def beam(a, b, n, w, t):
    """A flat bar from a to b, w wide, t thick, lying on a face looking along n (its underside on the line)."""
    a, b, n = (np.asarray(v, float) for v in (a, b, n)); d = unit(b-a); n = unit(n-d*(n @ d)); s = np.cross(d, n)*w/2; c = min(w, t)*.25*unit(s)
    V = []
    for p in (a, b): V += [p-s, p+s, p+s+n*(t*.7), p+s-c+n*t, p-s+c+n*t, p-s+n*(t*.7)]
    F = [(j, (j+1) % 6, 6+(j+1) % 6, 6+j) for j in range(6)]+[tuple(range(6))[::-1], tuple(range(6, 12))]
    return turned(tris(V, F))
def ribbon(pts, ups, w, t):
    """A flat bar bent through points, one piece, looking along `ups` at each."""
    P = np.asarray(pts, float); U = np.broadcast_to(np.asarray(ups, float), P.shape); V = []; m = len(P)
    for i, p in enumerate(P):
        d = unit(P[min(i+1, m-1)]-P[max(i-1, 0)]); n = unit(U[i]-d*(U[i] @ d)); s = np.cross(d, n)*w/2; c = min(w, t)*.3*unit(s)
        V += [p-s, p+s, p+s+n*(t*.7), p+s-c+n*t, p-s+c+n*t, p-s+n*(t*.7)]
    F = [(k*6+j, k*6+(j+1) % 6, k*6+6+(j+1) % 6, k*6+6+j) for k in range(m-1) for j in range(6)]+[tuple(range(6))[::-1], tuple(range(6*m-6, 6*m))]
    return turned(tris(V, F))
def box(c, h, bev=.12):
    c, h = np.asarray(c, float), np.asarray(h, float)/2; b = min(h)*2*bev; V = []; F = []
    ring = [(h[0], h[1]-b), (h[0]-b, h[1]), (-h[0]+b, h[1]), (-h[0], h[1]-b), (-h[0], -h[1]+b), (-h[0]+b, -h[1]), (h[0]-b, -h[1]), (h[0], -h[1]+b)]
    for z in (-h[2], h[2]): V += [c+np.array([x, y, z]) for x, y in ring]
    F = [(j, (j+1) % 8, 8+(j+1) % 8, 8+j) for j in range(8)]+[tuple(range(8))[::-1], tuple(range(8, 16))]
    return turned(tris(V, F))
def lathe(prof, c, axis='z', n=20):
    """[(radius, along)] turned round an axis through c."""
    a = np.arange(n+1)*2*PI/n; G = []
    for r, t in prof:
        p = np.stack([r*np.cos(a), r*np.sin(a), np.full_like(a, t)], -1)
        if axis == 'x': p = p[:, [2, 0, 1]]
        if axis == 'y': p = p[:, [1, 2, 0]]
        G.append(p+np.asarray(c, float))
    G = np.array(G); A, B, C, D = G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]
    return turned(np.stack([np.stack([A, B, C], -2), np.stack([A, C, D], -2)], 2).reshape(-1, 3, 3))
def slab(poly, x, t):
    """A plate standing fore and aft: outline [(z, y)], from x to x + t, middle fanned."""
    P = np.asarray(poly, float); n = len(P); V = [(x, y, z) for z, y in P]+[(x+t, y, z) for z, y in P]; m = P.mean(0); V += [(x, m[1], m[0]), (x+t, m[1], m[0])]
    F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(2*n, (i+1) % n, i) for i in range(n)]+[(2*n+1, n+i, n+(i+1) % n) for i in range(n)]
    return turned(tris(V, F))

# ---- her fuselage ----------------------------------------------------------
#            z      top    bot    half   widest nu   nl
BODY = pchip([
    (3.45,  .565, -.300, .405, .16, 2.00, 2.00),
    (3.20,  .600, -.600, .415, .16, 2.05, 2.00),
    (2.90,  .632, -.785, .425, .15, 2.10, 2.05),
    (2.50,  .665, -.870, .436, .12, 2.15, 2.10),
    (2.00,  .698, -.915, .442, .08, 2.20, 2.20),
    (1.40,  .725, -.932, .444, .02, 2.20, 2.35),
    (1.05,  .690, -.938, .444, .00, 2.25, 2.40),
    (0.70,  .610, -.940, .443, .00, 2.35, 2.40),
    (0.00,  .575, -.940, .440, .00, 2.45, 2.40),
    (-0.80, .550, -.905, .428, .00, 2.45, 2.35),
    (-1.40, .520, -.862, .408, .00, 2.35, 2.30),
    (-2.05, .515, -.800, .378, .00, 2.15, 2.20),
    (-2.80, .490, -.722, .336, .00, 2.05, 2.10),
    (-3.60, .435, -.632, .290, .00, 2.00, 2.05),
    (-4.40, .368, -.535, .240, .01, 2.00, 2.00),
    (-5.02, .310, -.455, .196, .01, 2.00, 2.00),
    (-5.45, .262, -.385, .146, .00, 2.00, 2.00),
    (-5.78, .170, -.285, .078, -.03, 2.00, 2.00),
    (-5.90, .050, -.170, .026, -.06, 2.00, 2.00),
    (-5.92, -.02, -.100, .004, -.06, 2.00, 2.00)])
def body(z, q):
    """The point q round her at z: 0 her spine, 1 her widest, 2 her keel."""
    z, q = np.broadcast_arrays(np.asarray(z, float), np.asarray(q, float)); t, b, w, m, nu, nl = np.moveaxis(BODY(z), -1, 0)
    lo = q > 1; a = np.where(lo, q-1, q)*PI/2; n = np.where(lo, nl, nu); s, c = np.sin(a), np.cos(a)
    x = w*np.where(lo, np.abs(c)**(2/n), np.abs(s)**(2/n)); y = np.where(lo, m+(b-m)*np.abs(s)**(2/n), m+(t-m)*np.abs(c)**(2/n))
    return np.stack([np.where((q <= 0) | (q >= 2), 0, x), y, z], -1)
def side_x(z, y):
    """Her half-breadth at a height."""
    t, b, w, m, nu, nl = np.moveaxis(BODY(np.asarray(z, float)), -1, 0); y = np.asarray(y, float)
    u = np.where(y > m, (y-m)/(t-m), (m-y)/(m-b)); n = np.where(y > m, nu, nl); return w*np.clip(1-np.clip(u, 0, 1)**n, 0, 1)**(1/n)
def lip(q):
    """Her fore edge: square at her airscrew, raked back round the mouth of her scoop."""
    q = np.asarray(q, float); return 3.45-.30*smooth((q-1.06)/.26)-.27*smooth((q-1.25)/.75)

# ---- her wing --------------------------------------------------------------
def wing_le(x): l = 1.775-.0493*x; u = np.clip((x-4.7)/1.05, 0, 1); return .93+(l-.93)*np.sqrt(1-u**2.4)
def wing_te(x): l = -.956+.179*x; u = np.clip((x-4.5)/1.25, 0, 1); return .93+(l-.93)*np.sqrt(1-u**2.2)
def hinge_z(x): return -.494+.155*x            # her flaps' hinge line
def foil(c, t, m=.018, p=.3):
    yt = 5*t*(.2969*np.sqrt(c)-.126*c-.3516*c**2+.2843*c**3-.1036*c**4)
    yc = np.where(c < p, m/p**2*(2*p*c-c*c), m/(1-p)**2*((1-2*p)+2*p*c-c*c)); return yc, yt
def wing_y(x, c, side):
    x, c = np.asarray(x, float), np.asarray(c, float); L, T = wing_le(x), wing_te(x); ch = L-T; t = .168-.0145*np.clip(x-.5, 0, 5)
    yc, yt = foil(c, t); return -.352+.054*(x-.5)+ch*(yc+side*yt)+(.3-c)*ch*math.tan(math.radians(2.0-.35*np.max(x)))
def wing_at(x, z, side):
    c = (wing_le(x)-z)/(wing_le(x)-wing_te(x)); return float(wing_y(x, np.clip(c, 0, 1), side))
def wing_loop(x, n):
    """Trailing edge over the top to the leading edge and back beneath."""
    c = (1-np.cos(np.linspace(0, PI, n+1)))/2; c = np.concatenate([c[::-1], c[1:]]); sd = np.concatenate([np.ones(n+1), -np.ones(n)])
    L, T = wing_le(x), wing_te(x); return np.stack([np.full(2*n+1, x), wing_y(x, c, sd), L-c*(L-T)], -1)

# ---- her tail --------------------------------------------------------------
def fin_le(y): l = -4.10-.545*(y-.30); u = np.clip((y-1.12)/.49, 0, 1); return -5.10+(l+5.10)*np.sqrt(1-u**2.2)
def fin_te(y): l = -5.80+.175*(y-.26); u = np.clip((y-1.05)/.56, 0, 1); return -5.10+(l+5.10)*np.sqrt(1-u**2.2)
def stab_le(x): l = -4.05-.165*x; u = np.clip((x-1.95)/.66, 0, 1); return -4.88+(l+4.88)*np.sqrt(1-u**2.2)
def stab_te(x): l = -5.65+.145*x; u = np.clip((x-1.95)/.66, 0, 1); return -4.88+(l+4.88)*np.sqrt(1-u**2.2)

# ---- her hood --------------------------------------------------------------
#                z      top    sill  half
HOOD = pchip([(.84, 1.052, .53, .312), (.40, 1.050, .53, .310), (.03, 1.030, .53, .304), (-.30, 1.000, .52, .296), (-.66, .955, .50, .286), (-1.05, .895, .465, .276), (-1.42, .835, .43, .264)])
def hood(z, a, lift=0.):
    """The point `a` up her glass at z: 0 at the sill, 1 on the middle line."""
    z, a = np.broadcast_arrays(np.asarray(z, float), np.asarray(a, float)); t, s, w = np.moveaxis(HOOD(z), -1, 0)
    k = np.clip(a, 0, 1)*PI/2; n = 2.35; x = w*np.cos(k)**(2/n); y = s+(t-s)*np.sin(k)**(2/n); r = np.stack([x, (y-s)*.8], -1); r = unit(r+1e-9)
    return np.stack([np.where(a >= 1, 0, x+r[..., 0]*lift), y+r[..., 1]*lift, z], -1)
