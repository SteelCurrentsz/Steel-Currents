"""What the Soviet turrets share on gerturret's flat-plated house: one broad opening for all three guns with a curtain of canvas lifting behind it, the lozenge of plate the guns' stepped sleeves stand on, ladders up the face, round two-windowed hoods on the roof's edge, sponson ports that look forward past the face. The outside only."""
from gerturret import *
from jdetail import rearwall, lamp
class Broad(Shell):
    """Shell with a slot far wider than it is round: its corners are turned on a small radius."""
    def __init__(s, *a, r=.30, **k): s.r = r; super().__init__(*a, **k)
    def slot(s, g, w=None, out=0):
        w = w or s.w; r = min(s.r, w); k = 12 if not U.LOD else 5; T = V((0, s.topp[0], s.topp[1])); z0 = s.low; c = V((g, s.fy(z0), z0))+s.uf*r; d = T+s.ur*(s.high-r)+X*g; f = lambda i: (1 if i <= k/2 else -1)
        return [V((g+w, T.y, T.z))]+[c+X*(f(i)*(w-r)+r*math.cos(a))+s.uf*r*math.sin(a) for i, a in [(i, -pi*i/k) for i in range(k+1)]]+[V((g-w, T.y, T.z))]+[d+X*(-f(i)*(w-r)+r*math.cos(a))+s.ur*r*math.sin(a) for i, a in [(i, pi-pi*i/k) for i in range(k+1)]]
def ladderface(h, A, x, z0, z1, w=.40):
    """A ladder up the sloping face, its stiles standing off it."""
    ladder(h, A.face(x, z0), A.face(x, z1), A.nf, w=w, step=.28, mat='rail')
def hood2(h, p, look=Y, r=.36, ht=.40):
    """A low round hood with a broad flat brow and two square windows side by side."""
    hi = not U.LOD; p = V(p); h.lathe([(r*1.20, -.05), (r*1.20, .03), (r*1.06, .045), (r*1.02, ht*.62), (r*.92, ht*.86), (r*.60, ht), (0, ht*1.02)], p, Z, U.sg(28)); hi and bolts(h, p+Z*.03, Z, r*1.13, 12, .013, .011); d = V(look).normalized(); s = Z.cross(d); F = F_(p+d*(r*.86)+Z*ht*.50, d, Z); h.box((r*1.62, ht*.62, r*.24), F, c=.03 if hi else 0); G = F @ Matrix.Translation(V((0, 0, r*.24))); [h.box((r*.62, ht*.40, .030), G @ Matrix.Translation(V((e*r*.37, 0, 0))), c=.02 if hi else 0) for e in (-1, 1)]; [h.box((r*.48, ht*.29, .010), G @ Matrix.Translation(V((e*r*.37, 0, .029))), 'glass', c=0) for e in (-1, 1)]; h.box((r*1.74, .030, .10), F @ Matrix.Translation(V((0, ht*.34, r*.18))), c=.006 if hi else 0)
def sponson(h, A, q, y, z, out=.52, w=.44, t=.50, l=.62):
    """A box on the flank hard behind the face: a big framed square port in its front end, a lid thrown up over it."""
    hi = not U.LOD; x = pl(A.K if z > pl(A.K, y)[0].z else A.F, y)[0].x; zk = pl(A.K, y)[0].z; v = (z-pl(A.F, y)[0].z)/(zk-pl(A.F, y)[0].z); x = A.at(1, y, v)[0].x if v <= 1 else A.at(1, y, 1+(z-zk)/(pl(A.R, y)[0].z-zk))[0].x; a, b = sorted((q*(x-.45), q*(x+out))); case(h, (a, y-l, z-t*.62), (b, y, z+t*.62), c=.05); F = F_((q*(x+out*.46), y, z), Y, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d)))
    h.box((w, t, .012), M(0, 0, 0), 'bore', c=0); h.box((w*.86, t*.86, .012), M(0, 0, .006), 'glass', c=0); [h.box((.055, t+.10, .060), M(e*(w/2+.02), 0, 0), c=.014 if hi else 0) for e in (-1, 1)]; [h.box((w+.09, .055, .060), M(0, e*(t/2+.02), 0), c=.014 if hi else 0) for e in (-1, 1)]; h.plate([F @ V((e*(w/2+.03), t/2+.05+s*.14, .05+s*.20)) for e, s in ((-1, 0), (1, 0), (1, 1), (-1, 1))], (0, .5, -1), .012); hi and [hexb(h, F @ V((e*(w/2+.02), s*t*.36, .060)), Y, .013, .011, False) for e in (-1, 1) for s in (-1, 1)]
    h.plate([V((q*(x-.02), y-l*.5, z-t*.62)), V((q*(x+out-.06), y-l*.5, z-t*.62)), V((q*(x+.02), y-l*.5, z-t*.62-.50))], Y, .025)
def case(h, a, b, c=.02): h.box((b[0]-a[0], b[1]-a[1], b[2]-a[2]), F_(((a[0]+b[0])/2, (a[1]+b[1])/2, a[2]), Z, Y), c=c if not U.LOD else 0)
def sleeves(g, T0, GX, s0, s1, r0, r1, mat='paint', rings=3):
    """The stepped cones the guns come out of, and the lozenge they stand on."""
    hi = not U.LOD
    for x in GX:
        o = T0+X*x; P = [(r1-.05, s0)]
        for i in range(rings): a, b = lerp(r0, r1, i/rings), lerp(r0, r1, (i+.72)/rings); y0, y1 = lerp(s0, s1, i/rings), lerp(s0, s1, (i+1)/rings); P += [(a, y0+.004), (a, y0+(y1-y0)*.34), (b, y1-.004)]
        g.lathe(P+[(r1, s1), (r1-.05, s1)], o, Y, U.sg(36), mat); hi and bolts(g, o+Y*(s0+.01), Y, r0-.035, 14, .013, .012)
def lozenge(g, T0, GX, y, r, t=.05, mat='paint'):
    """The broad round-ended plate across all the guns, bolted."""
    hi = not U.LOD; k = 14 if hi else 6; a, b = max(GX), min(GX); O = [V((a+r*math.cos(t_), y, r*math.sin(t_))) for t_ in [-pi/2+pi*i/k for i in range(k+1)]]+[V((b+r*math.cos(t_), y, r*math.sin(t_))) for t_ in [pi/2+pi*i/k for i in range(k+1)]]; O = [T0+p for p in O]; g.plate(O, Y, t, mat); hi and [hexb(g, p, Y, .016, .014, False) for p in resample([T0+V((p.x-T0.x, y, (p.z-T0.z)*.90)) if abs(p.x) < a else p+(T0+V((math.copysign(a, p.x), y, 0))-p).normalized()*.05 for p in O], .22, closed=True)]; hi and g.tube([p for p in O], .016, 5, closed=True)
def extras(W_, A, O):
    """ladders [(x, z0, z1)] on the face, hoods [(x, y)], sponsons [(y, z)], straps down the face beside the slot."""
    h = next(p for p in W_['parts'] if p.name == 'Housing_Static'); g = next(p for p in W_['parts'] if p.name == 'Elev_Group'); hi = not U.LOD
    for q in (-1, 1):
        for x, z0, z1 in O.get('fladders', ()): ladderface(h, A, q*x, z0, z1)
        for x, y, r, t in O.get('hoods2', ()): hood2(h, A.top(q*x, y), Y, r, t)
        for y, z in O.get('sponsons', ()): sponson(h, A, q, y, z)
        for x, z0, z1 in O.get('fstraps', ()): a, b = A.face(q*x, z0), A.face(q*x, z1); h.bar([a, b], A.nf, .11, .018); hi and studs(h, [a+A.nf*.018, b+A.nf*.018], A.nf, .20, .018)
        for y in O.get('butts2', ()):                                        # straps over the flank's joints, two rows of rivets on each
            for v0, v1 in ((.05, .97), (1.04, 1.95)): (a, n), (b, _) = A.at(q, y, v0), A.at(q, y, v1); m = A.at(q, y, (v0+v1)/2)[1]; h.bar([a, b], m, .19, .018); hi and [h.rivets([a+Y*e+m*.018, b+Y*e+m*.018], m, .17, .014) for e in (-.055, .055)]
        if hi and O.get('edge'): y0, y1 = O['edge']; [h.rivets([A.at(q, y, v)[0] for y in [lerp(y0, y1, i/8) for i in range(9)]], lambda p, v=v: A.at(q, p.y, v)[1], .17, .014) for v in (.94, 1.06, 1.93)]; h.rivets([A.at(q, y, .06)[0] for y in [lerp(y0, y1, i/8) for i in range(9)]], lambda p: A.at(q, p.y, .06)[1], .17, .014)
        if hi and O.get('facedge'): z0, z1, d = O['facedge']; h.rivets([A.face(q*(d(z)-.07), z) for z in [lerp(z0, z1, i/6) for i in range(7)]], A.nf, .17, .014)
    if O.get('back'):
        x, z0, z1 = O['back']; y = A.YR; at = lambda x_, z: (V((x_, y, z)), V((0, -1, 0))); rearwall(h, at, (-x, x), z0, z1, hi, rails=((z0+.55, x+.12, x+.62), (z0+.55, -x-.12, -x-.62)), lines=((z1-.06, -x-.6, x+.6),)); [louvres(h, V((e*(x+.38), y-.01, (z0+z1)/2+.25)), (0, -1, 0), .44, .40) for e in (-1, 1)]; lamp(h, V((x-.28, y-.01, z1-.22)), V((0, -1, 0)), hi)
    return W_, h, g
from itturret import Raked
class Kneed(Raked):
    """A house whose face stands upright to a knee and is laid back above it; its slots run over the knee. knee: (y, z) of it; cheek's height is the knee's."""
    def __init__(s, secs, toe, knee, top, GX, w, low, high, kn=0.0, hw=None):
        super().__init__(secs, toe, (hw or toe[2], knee[1]), top, GX, w, low, high, kn); s.kp = knee; s.K[-1].y = knee[0]; s.fy = lambda z: toe[0]+(z-toe[1])*(knee[0]-toe[0])/(knee[1]-toe[1]) if z < knee[1] else knee[0]+(z-knee[1])*(top[0]-knee[0])/(top[1]-knee[1])
        d = V((0, top[0]-knee[0], top[1]-knee[1])).normalized(); s.uf = d; s.nf = V((0, d.z, -d.y)); e = V((0, knee[0]-toe[0], knee[1]-toe[1])).normalized(); s.ul = e; s.nl = V((0, e.z, -e.y))
    def face(s, x, z, o=0): return V((x, s.fy(z), z))+(s.nl if z < s.kp[1] else s.nf)*o
    def slot(s, g, w=None, out=0, parts=False):
        w = w or s.w; k = 12 if not U.LOD else 6; T = V((g, s.topp[0], s.topp[1])); N = V((g, *s.kp)); lw = (s.low-s.kp[1])/s.ul.z; c = lw+s.w; m = lambda x, t: N+X*x+(s.uf if t >= 0 else s.ul)*t
        tt = (s.topp[1]-s.kp[1])/s.uf.z; A = [(w, tt)]+[(w*math.cos(a), c+w*math.sin(a)) for a in [-pi*i/k for i in range(k+1)]]+[(-w, tt)]; B = [A[0]]
        for a, b in zip(A, A[1:]):
            if a[1]*b[1] < -1e-12: q = a[1]/(a[1]-b[1]); B.append((lerp(a[0], b[0], q), 0.0))
            B.append(b)
        rh = min(s.w, s.high); d = T+s.ur*(s.high-rh); lo = [m(*p) for p in B]; up = [d+X*w*math.cos(a)+s.ur*rh*(w/s.w)*math.sin(a) for a in [pi-pi*i/k for i in range(k+1)]]
        return (lo, up, [p[1] for p in B]) if parts else lo+up
    def solid(s, h, chamfer=.03, dep=.09):
        hi = not U.LOD; n = len(s.F); VS = []; m = lambda p: V((-p.x, p.y, p.z))
        for i in range(n): VS += [s.F[i], s.K[i], s.R[i], m(s.R[i]), m(s.K[i]), m(s.F[i])]
        ix = lambda i, j: i*6+j; FS = []; e = n-1
        for i in range(n-1):
            for j in (0, 1, 3, 4, 5): FS.append((ix(i, j), ix(i+1, j), ix(i+1, (j+1) % 6), ix(i, (j+1) % 6)))
            if i < n-2-s.mid: FS.append((ix(i, 2), ix(i+1, 2), ix(i+1, 3), ix(i, 3)))
        FS.append(tuple(range(6))); up, low = [], []; rims = []; strip = [ix(e, 1), ix(e, 2)]
        for g in sorted(s.GX, reverse=True):
            lo, upp, t = s.slot(g, parts=True); O = lo+upp; a = len(VS); VS += O; b = len(VS); VS += [p+(V((0, -dep, 0)) if i < len(lo)-1 and i > 0 else V((0, 0, -dep)) if i > len(lo) else V((0, -dep*.5, -dep))) for i, p in enumerate(O)]; c = len(O); rims += [(a+i, a+(i+1) % c, b+(i+1) % c, b+i) for i in range(c)]; up += [a]+[a+i for i in range(c-1, len(lo), -1)]+[a+len(lo), a+len(lo)-1]
            z = [i for i, q in enumerate(t) if q is not None and abs(q) < 1e-9]; i0, i1 = z[0], z[-1]; strip += [a+i for i in range(0, i0+1)]; FS.append(tuple(strip)); strip = [a+i for i in range(i1, len(lo))]; low += [a+i for i in range(i0, i1+1)]
        FS.append(tuple(strip+[ix(e, 3), ix(e, 4)])); FS.append((ix(e, 5), ix(e, 0), ix(e, 1), *low, ix(e, 4))); FS += [(ix(e-1-s.mid, 3), *[ix(i, 2) for i in range(e-1-s.mid, e+1)], *up, *[ix(i, 3) for i in range(e, e-1-s.mid, -1)])]+rims
        a = len(h.f); house(h, VS, FS, chamfer, ang=12); new, mats = [], []
        for f, mt in zip(h.f[a:], h.m[a:]):
            if len(f) < 5: new.append(f); mats.append(mt); continue
            for t in tessellate_polygon([[h.v[i] for i in f]]): new.append(tuple(f[i] for i in t)); mats.append(mt)
        h.f[a:] = new; h.m[a:] = mats
def periscope(h, p, n, hi):
    """A low armoured hood, its brow forward over a window."""
    F = F_(p, n, Y); M = lambda a, b, c: F @ V((a, b, c)); h.box((.86, 1.02, .05), F, c=.014 if hi else 0); k = 8 if hi else 3; w = .32; loft(h, [[M(w*v, b, .04)]+[M(w*v*math.cos(a), b, t*.55+t*.45*math.sin(a)) for a in [pi*i/k for i in range(k+1)]]+[M(-w*v, b, .04)] for b, t, v in ((-.40, .12, .90), (-.28, .30, .98), (-.05, .42, 1), (.30, .44, 1), (.38, .40, .97))])
    G = F_(M(0, .382, .25), F.to_3x3() @ Y, n); h.box((.46, .17, .012), G, 'bore', c=0); h.box((.40, .12, .014), G, 'glass', c=0); h.box((.66, .16, .035), F_(M(0, .43, .415), n, Y), c=.01 if hi else 0); hi and [hexb(h, M(e*.37, b, .05), n, .024, .018, False) for e in (-1, 1) for b in (-.42, -.14, .14, .42)]
import bmesh as _bm
def carve(h, a, b, cuts, mat='paint', c=.012, ang=20):
    """A box from a to b cut square by planes (a point, its outward facing), shut again, its edges eased."""
    bm = _bm.new(); P = [[a[0], b[0]], [a[1], b[1]], [a[2], b[2]]]; v = [bm.verts.new((P[0][i & 1], P[1][i >> 1 & 1], P[2][i >> 2 & 1])) for i in range(8)]; [bm.faces.new([v[i] for i in f]) for f in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))]
    for p, n in cuts:
        r = _bm.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=1e-5, plane_co=V(p), plane_no=V(n).normalized(), clear_outer=True); e = [g for g in r['geom_cut'] if isinstance(g, _bm.types.BMEdge)]; e and _bm.ops.holes_fill(bm, edges=e, sides=0)
    _bm.ops.recalc_face_normals(bm, faces=bm.faces)
    if c and not U.LOD: _bm.ops.bevel(bm, geom=[e for e in bm.edges if math.degrees(e.calc_face_angle(0)) > ang], offset=c, segments=1, profile=.5, affect='EDGES', clamp_overlap=True)
    bm.verts.index_update(); h.add([w.co.copy() for w in bm.verts], [tuple(w.index for w in f.verts) for f in bm.faces], mat); bm.free()
def through(*P):
    """The plane through three points, for carve: the point and its facing (turn it with a minus)."""
    a, b, c = [V(p) for p in P]; return a, (b-a).cross(c-a).normalized()
