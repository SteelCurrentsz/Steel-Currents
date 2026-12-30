"""Mesh kit. Everything is appended face by face to one builder; no imported geometry anywhere."""
import math
from contextlib import contextmanager
from math import pi, sin, cos, hypot
import numpy as np
MATS = ["grey", "hull", "boot", "red", "teak", "steel", "gunmetal", "brass", "canvas", "black", "white", "dark", "wood", "slate", "rope", "glass", "lens", "rust"]
MI = {m: i for i, m in enumerate(MATS)}
class Builder:
    def __init__(s):
        s.V = []; s.F = []; s.M = []; s.N = []; s.nodes = {}; s.node = None; s.m = None; s.T = []
        s.cards = []; s.wires = []; s.inst = []; s.streaks = []; s.points = {}; s.shell = []; s.girth = {}; s.count = {}
    def set(s, name, atlas, pivot=(0, 0, 0), parent=None):
        if name not in s.nodes: s.nodes[name] = dict(id=len(s.nodes), atlas=atlas, pivot=pivot, parent=parent)
        s.node = name
    def add(s, vs, fs, mat):
        b = len(s.V); flip = False
        for v in vs:
            v = tuple(v)
            for T in reversed(s.T): v = T[0](v)
            s.V.append(v)
        for T in s.T: flip ^= T[1]
        for f in fs:
            f2 = []
            for i in f:
                if not f2 or f2[-1] != i: f2.append(i)
            if len(set(f2)) < 3: continue
            f = tuple(b+i for i in f2); s.F.append(f[::-1] if flip else f); s.M.append(MI[mat]); s.N.append(s.nodes[s.node]["id"])
    def tp(s, v):
        for T in reversed(s.T): v = T[0](tuple(v))
        return v
B = Builder()
@contextmanager
def node(name, atlas, pivot=(0, 0, 0), parent=None):
    old = B.node; B.set(name, atlas, pivot, parent); yield; B.node = old
@contextmanager
def mirror(on=True):
    if on: B.T.append((lambda v: (-v[0], v[1], v[2]), True))
    yield
    if on: B.T.pop()
@contextmanager
def at(x=0, y=0, z=0, rz=0, rx=0):
    c, s_ = cos(rz), sin(rz); cx, sx = cos(rx), sin(rx)
    def f(v):
        a, b, d = v; b, d = b*cx-d*sx, b*sx+d*cx
        return (x+a*c-b*s_, y+a*s_+b*c, z+d)
    B.T.append((f, False)); yield; B.T.pop()
def both(fn):
    for m in (False, True):
        with mirror(m): fn(-1 if m else 1)
# ---- plane helpers
def area(p): return sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))/2
def ccw(p): return list(p) if area(p) > 0 else list(p)[::-1]
def sym(h):
    """half outline (x>=0) front to aft -> full outline, counter-clockwise"""
    l = [(-x, y) for x, y in h if x > 1e-6]; return ccw(list(h)+l[::-1])
def offset(p, d):
    n = len(p); o = []
    for i in range(n):
        a, b, c = p[i-1], p[i], p[(i+1) % n]
        u = (b[0]-a[0], b[1]-a[1]); v = (c[0]-b[0], c[1]-b[1]); lu, lv = hypot(*u) or 1, hypot(*v) or 1
        n1 = (u[1]/lu, -u[0]/lu); n2 = (v[1]/lv, -v[0]/lv); k = 1+n1[0]*n2[0]+n1[1]*n2[1]; k = max(k, .5)
        o.append((b[0]+d*(n1[0]+n2[0])/k, b[1]+d*(n1[1]+n2[1])/k))
    return o
def rnd(p, r, n=3):
    """round every corner of an outline to radius r (float, or {index: r})"""
    o = []; N = len(p)
    for i in range(N):
        q = r.get(i, 0) if isinstance(r, dict) else r
        a, b, c = p[i-1], p[i], p[(i+1) % N]
        u = (a[0]-b[0], a[1]-b[1]); v = (c[0]-b[0], c[1]-b[1]); lu, lv = hypot(*u), hypot(*v)
        d = (u[0]*v[0]+u[1]*v[1])/(lu*lv); ang = math.acos(max(-1, min(1, d)))
        if q <= 0 or ang > 2.95: o.append(b); continue
        t = min(q/math.tan(ang/2), lu*.48, lv*.48)
        p0 = (b[0]+u[0]/lu*t, b[1]+u[1]/lu*t); p1 = (b[0]+v[0]/lv*t, b[1]+v[1]/lv*t)
        for k in range(n+1):
            s = k/n; o.append(((1-s)**2*p0[0]+2*s*(1-s)*b[0]+s*s*p1[0], (1-s)**2*p0[1]+2*s*(1-s)*b[1]+s*s*p1[1]))
    return o
def shrink(h, d, r, n=2):
    """a half outline drawn in by d and its corners rounded: same corner count however far it goes"""
    return rnd(offset(sym(h), -d), max(.05, r), n)
def circ(x, y, r, n=16, a0=0, ry=None): return [(x+r*cos(a0+2*pi*i/n), y+(ry or r)*sin(a0+2*pi*i/n)) for i in range(n)]
def oval(x, y, hw, hl, n=24, sq=2.5):
    """superellipse outline, long axis fore and aft"""
    o = []
    for i in range(n):
        a = 2*pi*i/n; c, s = cos(a), sin(a); o.append((x+hw*math.copysign(abs(c)**(2/sq), c), y+hl*math.copysign(abs(s)**(2/sq), s)))
    return o
# ---- solids
def rings(rs, mat, cap0=None, cap1=None, close=True):
    """skin equal-count rings of 3D points; rings counter-clockwise seen from the end they run to"""
    n = len(rs[0]); vs = [v for r in rs for v in r]; fs = []
    for k in range(len(rs)-1):
        for i in range(n if close else n-1):
            j = (i+1) % n; fs.append((k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i))
    B.add(vs, fs, mat)
    if cap0: B.add(rs[0], [tuple(range(n))[::-1]], cap0)
    if cap1: B.add(rs[-1], [tuple(range(n))], cap1)
def prism(p, z0, z1, mat, top=None, bot=None, p1=None):
    p = list(p); a = area(p); q = list(p1) if p1 else p
    if a < 0: p = p[::-1]; q = q[::-1]
    rings([[(x, y, z0) for x, y in p], [(x, y, z1) for x, y in q]], mat, bot, top)
def slab(p, z, t=.12, top="steel", edge="grey", bot="grey", bev=.05):
    p = ccw(p); i = offset(p, -bev)
    rings([[(x, y, z-t) for x, y in p], [(x, y, z-bev*.6) for x, y in p], [(x, y, z) for x, y in i]], edge, bot, top)
def box(x0, y0, z0, x1, y1, z1, mat, ch=0, top=None, bot=None):
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if ch:
        q = offset(p, -ch); rings([[(x, y, z0) for x, y in p], [(x, y, z1-ch) for x, y in p], [(x, y, z1) for x, y in q]], mat, bot, top or mat)
    else: prism(p, z0, z1, mat, top or mat, bot)
def norm(v):
    l = math.sqrt(sum(a*a for a in v)) or 1; return tuple(a/l for a in v)
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def tube(pts, r, mat, seg=6, cap=True, a0=0):
    """tapered tube through points; r a number or one per point"""
    cap = cap and (max(r) if isinstance(r, (list, tuple)) else r) > .055; n = len(pts); r = r if isinstance(r, (list, tuple)) else [r]*n; rs = []; ref = None
    for i in range(n):
        t = norm(tuple(pts[min(i+1, n-1)][k]-pts[max(i-1, 0)][k] for k in range(3)))
        if ref is None: ref = (0, 0, 1) if abs(t[2]) < .9 else (1, 0, 0)
        u = norm(cross(ref, t)); v = cross(t, u); ref = v if abs(sum(a*b for a, b in zip(ref, t))) > .95 else ref
        rs.append([tuple(pts[i][k]+r[i]*(cos(a0+2*pi*j/seg)*u[k]+sin(a0+2*pi*j/seg)*v[k]) for k in range(3)) for j in range(seg)])
    rings(rs, mat, mat if cap else None, mat if cap else None)
def lathe(x, y, z, prof, mat, seg=16, cap0=None, cap1=None, mats=None):
    """profile [(radius, height)] turned about a vertical axis"""
    rs = [[(x+max(r, .001)*cos(2*pi*i/seg), y+max(r, .001)*sin(2*pi*i/seg), z+h) for i in range(seg)] for r, h in prof]
    if mats:
        for k in range(len(rs)-1): rings(rs[k:k+2], mats[k])
        if cap1: B.add(rs[-1], [tuple(range(seg))], cap1)
    else: rings(rs, mat, cap0, cap1)
def spindle(p, d, prof, mat, seg=12, cap0=None, cap1=None, mats=None):
    """profile [(distance along d, radius)] turned about the line from p in direction d"""
    d = norm(d); ref = (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0); u = norm(cross(ref, d)); v = cross(d, u)
    rs = [[tuple(p[k]+a*d[k]+max(r, .001)*(cos(2*pi*j/seg)*u[k]+sin(2*pi*j/seg)*v[k]) for k in range(3)) for j in range(seg)] for a, r in prof]
    if mats:
        for k in range(len(rs)-1): rings(rs[k:k+2], mats[k])
        if cap0: B.add(rs[0], [tuple(range(seg))[::-1]], cap0)
        if cap1: B.add(rs[-1], [tuple(range(seg))], cap1)
    else: rings(rs, mat, cap0, cap1)
def hexa(p, mat, skip=()):
    """eight corners: bottom four counter-clockwise, then the top four over them"""
    fs = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    B.add(p, [f for i, f in enumerate(fs) if i not in skip], mat)
def beam(a, b, w, h, mat, up=(0, 0, 1), cap=False):
    """rectangular bar from a to b"""
    t = norm(tuple(b[k]-a[k] for k in range(3)));
    if abs(sum(t[k]*up[k] for k in range(3))) > .97: up = (0, 1, 0)
    s = norm(cross(t, up)); u = cross(s, t); r = []
    for p in (a, b): r.append([tuple(p[k]+i*w/2*s[k]+j*h/2*u[k] for k in range(3)) for i, j in ((-1, -1), (-1, 1), (1, 1), (1, -1))])
    rings(r, mat, mat if cap else None, mat if cap else None)
# ---- frames on walls: (origin on the wall, tangent, outward normal)
def edge(p, i, u, z):
    """a place on side i of an outline, u metres from its start (negative: from its end)"""
    p = ccw(p); a, b = p[i % len(p)], p[(i+1) % len(p)]; l = hypot(b[0]-a[0], b[1]-a[1]); u = u if u >= 0 else l+u
    t = ((b[0]-a[0])/l, (b[1]-a[1])/l); return ((a[0]+t[0]*u, a[1]+t[1]*u, z), (t[0], t[1], 0), (t[1], -t[0], 0))
def W(fr, u, v, d): o, t, n = fr; return (o[0]+t[0]*u+n[0]*d, o[1]+t[1]*u+n[1]*d, o[2]+v)
def wbox(fr, u0, v0, d0, u1, v1, d1, mat, ch=0):
    """a fitting stood off a wall, its outer face chamfered"""
    a = [W(fr, u, v, d0) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; b = [W(fr, u, v, d1-ch) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    r = [a, b]
    if ch: r.append([W(fr, u, v, d1) for u, v in ((u0+ch, v0+ch), (u1-ch, v0+ch), (u1-ch, v1-ch), (u0+ch, v1-ch))])
    rings(r, mat, None, mat)
def port(fr, r=.2, seg=None, brow=True):
    """scuttle: raised bezel, sunk dark pane, drip lip over it; a rust streak starts under it"""
    seg = seg or (8 if B.node == "Superstructure_Bridge" else 7)
    c = [(cos(2*pi*(i+.5)/seg), sin(2*pi*(i+.5)/seg)) for i in range(seg)]
    R = lambda q, d: [W(fr, q*a, q*b, d) for a, b in c]
    rings([R(r*1.48, 0), R(r*1.05, .075), R(r*.95, .012)], "grey", None, None)
    B.add(R(r*.95, .012), [tuple(range(seg))], "lens")
    if brow:
        q = [(cos(a)*r*1.62, sin(a)*r*1.62) for a in (.5, 1.2, pi-1.2, pi-.5)]
        B.add([W(fr, a, b, 0) for a, b in q]+[W(fr, a, b-.05, .17) for a, b in q], [(i+4, i+5, i+1, i) for i in range(3)]+[(i, i+1, i+5, i+4) for i in range(3)], "grey")
    B.streaks.append((B.tp(W(fr, 0, -r*1.4, 0)), r*1.1, 1.5, .5))
def ports(p, i, z, us, r=.2):
    for u in us: port(edge(p, i, u, z), r)
def door(fr, w=.8, h=1.75, cl=True):
    """watertight door: rounded coaming, sunk panel, dogs, hinges, wheel. fr is at the sill's middle"""
    k = .16
    def ro(a, b, d, q): return [W(fr, u, v, d) for u, v in ((-a+q, b[0]), (a-q, b[0]), (a, b[0]+q), (a, b[1]-q), (a-q, b[1]), (-a+q, b[1]), (-a, b[1]-q), (-a, b[0]+q))]
    a = w/2; s = .22
    rings([ro(a+.09, (s-.09, s+h+.09), 0, k+.05), ro(a+.05, (s-.05, s+h+.05), .09, k+.04), ro(a, (s, s+h), .09, k), ro(a-.03, (s+.03, s+h-.03), .03, k)], "grey", None, "grey")
    for v in (.45, h-.05): wbox(fr, -a-.1, v, .02, -a+.05, v+.15, .12, "slate")
    for v in (): wbox(fr, a-.1, v, .03, a+.07, v+.07, .12, "slate")
    spindle(W(fr, .05, s+h*.52, .03), fr[2], [(.02, .15), (.08, .12), (.05, .07)], "slate", 6)
    wbox(fr, -a, s-.2, 0, a, s-.14, .3, "steel")
def louver(fr, w, h, n=6, frame=.09):
    """intake: proud frame, dark opening, slats hung at an angle in it"""
    q = lambda a, b, d: [W(fr, u, v, d) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b))]; a, b = w/2, h/2
    rings([q(a+frame, b+frame, 0), q(a+frame, b+frame, .11), q(a, b, .11), q(a, b, .012)], "grey"); B.add(q(a, b, .012), [(0, 1, 2, 3)], "dark")
    for i in range(n):
        v = -b+h*(i+.5)/n; k = h/n*.42
        B.add([W(fr, -a, v+k, .02), W(fr, a, v+k, .02), W(fr, a, v-k*.7, .1), W(fr, -a, v-k*.7, .1)], [(3, 2, 1, 0)], "grey")
def locker(fr, w=.9, h=.8, d=.45, z=.06):
    wbox(fr, -w/2, z, 0, w/2, z+h, d, "grey", .05); wbox(fr, -w/2-.03, z+h*.72, 0, w/2+.03, z+h*.8, d+.03, "grey")
def deck_locker(x, y, z, w=1, l=.6, h=.8, rz=0):
    with at(x, y, z, rz):
        box(-w/2, -l/2, .08, w/2, l/2, h, "grey", .05); box(-w/2-.03, -l/2-.03, h*.74, w/2+.03, l/2+.03, h*.82, "grey")
def trunk(fr, h, r=.05, off=.08):
    """cable trunk or pipe clipped to a wall"""
    tube([W(fr, 0, 0, off), W(fr, 0, h, off)], r, "grey", 4)
    for i in range(max(1, int(h/1.3))): wbox(fr, -r*1.8, .4+i*1.3, 0, r*1.8, .5+i*1.3, off+r, "grey")
def ladder(fr, h, w=.42, hoop=True, cage=False):
    """rung ladder stood off a wall on brackets, with grab hoops over its head"""
    for s in (-1, 1):
        pts = [W(fr, s*w/2, 0, .17), W(fr, s*w/2, h, .17)]
        if hoop: pts += [W(fr, s*w/2, h+.75, .1), W(fr, s*w/2, h+.85, -.25)]
        tube(pts, .027, "grey", 3, False)
        for v in [.3+i*2.6 for i in range(int((h-.3)/2.6)+1)]: beam(W(fr, s*w/2, v, 0), W(fr, s*w/2, v, .17), .03, .03, "grey")
    for i in range(1, int(h/.44)+1): tube([W(fr, -w/2, i*.44, .17), W(fr, w/2, i*.44, .17)], .02, "grey", 3, False)
    if cage:
        for i in range(int((h-2.2)/.9)+1):
            v = 2.2+i*.9; tube([W(fr, cos(a)*.36, v, .17+sin(a)*.7) for a in [pi*k/6 for k in range(7)]], .02, "grey", 3, False)
        for a in (pi*.25, pi*.5, pi*.75): tube([W(fr, cos(a)*.36, 2.2, .17+sin(a)*.7), W(fr, cos(a)*.36, h+.6, .17+sin(a)*.7)], .018, "grey", 3, False)
def stair(a, b, w=.75, rail_=True):
    """inclined companionway from a (foot) to b (head)"""
    dx, dy = b[0]-a[0], b[1]-a[1]; l = hypot(dx, dy); t = (dx/l, dy/l); s = (t[1], -t[0]); n = max(3, int((b[2]-a[2])/.26))
    P = lambda p, q, dz=0: (p[0]+s[0]*q, p[1]+s[1]*q, p[2]+dz)
    for q in (-w/2, w/2): beam(P(a, q, .05), P(b, q, -.02), .05, .22, "grey")
    for i in range(1, n+1):
        k = i/(n+.35); c = tuple(a[j]+(b[j]-a[j])*k for j in range(3)); d = .13
        v = [(c[0]+s[0]*q+t[0]*e, c[1]+s[1]*q+t[1]*e, c[2]+f) for f in (-.04, 0) for q, e in ((-w/2, -d), (w/2, -d), (w/2, d), (-w/2, d))]
        if area([(p[0], p[1]) for p in v[:4]]) < 0: v = v[3::-1]+v[7:3:-1]
        hexa(v, "steel", (2, 3, 4, 5))
    if rail_:
        for q in (-w/2, w/2):
            tube([P(a, q, .1), P(a, q, .95), P(b, q, .95), P(b, q, 0)], .026, "grey", 3, False)
            m = tuple((a[j]+b[j])/2 for j in range(3)); tube([P(m, q, 0), P(m, q, .95)], .02, "grey", 3, False)
def bulwark(line, z, h=1.15, t=.07, mat="grey", ribs=1.5, close=False, cap=True, flare=0):
    """splinter screen along a line, outboard side to the right of its run: two faces, rolled cap, knees inside"""
    n = len(line); pts = list(line)
    o, i, oo, ii = [], [], [], []
    for k in range(n):
        a = pts[k-1] if (k or close) else None; c = pts[(k+1) % n] if (k < n-1 or close) else None; b = pts[k]; ns = []
        for p, q in ((a, b), (b, c)):
            if p and q:
                l = hypot(q[0]-p[0], q[1]-p[1]) or 1; ns.append(((q[1]-p[1])/l, -(q[0]-p[0])/l))
        nx = sum(v[0] for v in ns); ny = sum(v[1] for v in ns); l = max(.7, (nx*nx+ny*ny)**.5)
        nx, ny = nx/l, ny/l; o.append((b[0], b[1])); i.append((b[0]-nx*t, b[1]-ny*t)); oo.append((b[0]+nx*flare, b[1]+ny*flare)); ii.append((b[0]+nx*(flare-t), b[1]+ny*(flare-t)))
    vs = [(x, y, z) for x, y in o]+[(x, y, z+h) for x, y in oo]+[(x, y, z+h) for x, y in ii]+[(x, y, z) for x, y in i]
    fs = []
    for k in range(n if close else n-1):
        j = (k+1) % n
        for r in range(3): fs.append((r*n+k, r*n+j, (r+1)*n+j, (r+1)*n+k))
    if not close: fs += [(0, n, 2*n, 3*n), (4*n-1, 3*n-1, 2*n-1, n-1)]
    B.add(vs, fs, mat)
    if cap: tube([(( a[0]+b[0])/2, (a[1]+b[1])/2, z+h) for a, b in zip(oo, ii)]+([((oo[0][0]+ii[0][0])/2, (oo[0][1]+ii[0][1])/2, z+h)] if close else []), .06, mat, 4, False, pi/4)
    if ribs:
        for k in range(n if close else n-1):
            a, b = i[k], i[(k+1) % n]; l = hypot(b[0]-a[0], b[1]-a[1]); m = int(l/ribs+.35)
            for q in range(m):
                s = (q+.5)/m; c = (a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s); tx, ty = (b[0]-a[0])/l*.025, (b[1]-a[1])/l*.025; nx, ny = -(b[1]-a[1])/l, (b[0]-a[0])/l
                f = lambda e, zz, sg: (c[0]+nx*e+tx*sg, c[1]+ny*e+ty*sg, zz)
                B.add([f(0, z, 1), f(.32, z, 1), f(0, z+h*.85, 1), f(0, z, -1), f(.32, z, -1), f(0, z+h*.85, -1)], [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2)], mat)
def gussets(p, z, reach, drop, step=1.4, sides=None, t=.05):
    """knees under an overhang: p the wall they stand on, reach how far out, drop how far down"""
    p = ccw(p)
    for i in range(len(p)):
        if sides is not None and i not in sides: continue
        a, b = p[i], p[(i+1) % len(p)]; l = hypot(b[0]-a[0], b[1]-a[1]); m = int(l/step+.5)
        for q in range(m):
            fr = edge(p, i, l*(q+.5)/m, z); B.add([W(fr, s*t/2, v, d) for s in (1, -1) for v, d in ((0, 0), (0, reach), (-.12, reach), (-drop, 0))], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3)], "grey")
def house(p, z0, z1, mat="grey", p1=None, plinth=True, top=None):
    """deckhouse walls: battered if p1 is given, foot flange, no lid unless asked"""
    prism(p, z0, z1, mat, top, None, p1)
    if plinth:
        p = ccw(p); q = offset(p, .1); rings([[(x, y, z0) for x, y in q], [(x, y, z0+.1) for x, y in q], [(x, y, z0+.16) for x, y in p]], mat)
def band(p, z, h=.1, d=.05, mat="grey"):
    p = ccw(p); q = offset(p, d); rings([[(x, y, z) for x, y in q], [(x, y, z+h) for x, y in q], [(x, y, z+h+d*.6) for x, y in p]], mat)
def holed(p, i, z0, z1, holes, depth, back="dark", mat="grey", liner=False):
    """side i of an outline as a wall with real openings: holes (u0, v0, u1, v1) in metres from its start and foot"""
    p = ccw(p); a, b = p[i % len(p)], p[(i+1) % len(p)]; l = hypot(b[0]-a[0], b[1]-a[1]); fr = edge(p, i, 0, z0); h = z1-z0
    us = sorted({0, l, *[q for o in holes for q in (o[0], o[2])]}); vs = sorted({0, h, *[q for o in holes for q in (o[1], o[3])]})
    V = [W(fr, u, v, 0) for v in vs for u in us]; n = len(us); F = []
    for j in range(len(vs)-1):
        for k in range(n-1):
            cu, cv = (us[k]+us[k+1])/2, (vs[j]+vs[j+1])/2
            if not any(o[0] < cu < o[2] and o[1] < cv < o[3] for o in holes): F.append((j*n+k, j*n+k+1, (j+1)*n+k+1, (j+1)*n+k))
    B.add(V, F, mat)
    if liner: B.add([W(fr, u, v, -depth) for v in vs for u in us], [f[::-1] for f in F], "dark")
    for u0, v0, u1, v1 in holes:
        c = ((u0, v0), (u1, v0), (u1, v1), (u0, v1)); rings([[W(fr, u, v, 0) for u, v in c], [W(fr, u, v, -depth) for u, v in c]], mat)
        if back: B.add([W(fr, u, v, -depth) for u, v in c], [(0, 1, 2, 3)], back)
def rail(line, z=None, h=1.02, close=False):
    """guard rails: alpha-cut cards, one strip a bay (three wires and a stanchion every 1.6 m)"""
    pts = [B.tp(p if len(p) == 3 else (p[0], p[1], z)) for p in line]
    if close: pts.append(pts[0])
    B.cards.append((pts, h))
def wire(pts, r=.022): B.wires.append(([B.tp(p) for p in pts], r))
def sag(a, b, s=.6, n=6): return [tuple(a[k]+(b[k]-a[k])*i/n-(4*s*(i/n)*(1-i/n) if k == 2 else 0) for k in range(3)) for i in range(n+1)]
def inst(name, proto, x, y, z, rz=0, parent=None):
    p = B.tp((x, y, z)); q = B.tp((x-sin(rz), y+cos(rz), z)); B.inst.append((name, proto, p, math.atan2(-(q[0]-p[0]), q[1]-p[1]), parent))
def bin_lamp(x, y, z, rz=0):
    """pedestal with an instrument on it: pelorus, target sight or binoculars"""
    with at(x, y, z, rz):
        lathe(0, 0, 0, [(.2, 0), (.08, .1), (.07, .95), (.17, 1.0), (.17, 1.18)], "grey", 5, None, "brass")
        hexa([(-.15, -.2, 1.16), (.15, -.2, 1.16), (.2, .28, 1.2), (-.2, .28, 1.2), (-.12, -.2, 1.28), (.12, -.2, 1.28), (.18, .28, 1.38), (-.18, .28, 1.38)], "gunmetal")
def vent(x, y, z, r=.3, h=.9):
    lathe(x, y, z, [(r*.75, 0), (r*.6, .08), (r*.6, h*.7), (r*1.18, h*.72), (r*1.1, h*.86), (.001, h)], "grey", 6)
def cowl(x, y, z, r=.28, h=1.2, rz=0):
    with at(x, y, z, rz):
        tube([(0, 0, 0), (0, 0, h*.6), (0, .08, h*.85), (0, .3, h)], [r*.7, r*.7, r*.85, r*1.25], "grey", 8, False)
        n = 8; spindle((0, .3, h), (0, .85, .5), [(0, r*1.25), (.04, r*1.1), (-.2, r*.6)], "dark", n, None, "dark")
