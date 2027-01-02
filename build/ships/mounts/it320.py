"""320 mm/44 triple turret, OTO 1934, of the rebuilt Giulio Cesare, Conte di Cavour, Andrea Doria and Caio Duilio, traced off photographs: the Giulio Cesare's after pair from ahead of them at the end of her rebuilding, the same pair from above her quarter, her forward pair from above her bow in the Taranto canal, and the Doria's after
pair from above in dock. Four cameras, both turrets and one way of drawing them fitted together (trace/cesb.py): the round house that draws in aft, the walls that lean in, the roof that climbs from the face to a crease and on aft, the bolted strip round its edge, the slots with their round feet. The guns' pitch, length, lift and recoil are published figures. The outside only."""
from itturret import *
GX = (-2.286, 0, 2.286); L = 11.35
def spec(n, name, gx, **k): return dict(dict(name=name, category='Main battery', caliber_mm=320, bore_length_m=14.1, barrel_count=n, spacing=2.286, trunnion=(0, 2.05, 1.43), muzzle=L, recoil=1.05, elev=(-5, 30), traverse=(-120, 120),
            view=3.05, centre=(-.3, 2.6, 1.5), ortho=29, side=(0, 1.7, 1.2), hero=(-5.9, 7.4, 3.3), hero2=(5.6, 7.0, 3.6), rear=(-5.0, -7.2, 3.6), show=12, check_elev=True, clear_r=0, gap=.015, mz=2.5), **k)
SPEC = spec(3, '320 mm/44 triple turret, OTO 1934 (Duilio and Cavour classes)', GX)
def half(y, W, F, yc, R, n, tp, m): return W*max(0, 1-((y-yc)/(F-yc))**n)**(1/n) if y >= yc else W*(1-tp*(yc-y)/(yc-R))*max(0, 1-((yc-y)/(yc-R))**m)**(1/m)
class Vaulted(Raked):
    """A round house under a roof whose middle runs up in one plane from the face to a crease (y, z), while its edge dips away at the shoulders: between the two the plates fall outward. xi: half the plane's width."""
    def __init__(s, *a, crease, xi, mid=2, **k):
        super().__init__(*a, **k); s.cr, s.xi, s.mid = crease, xi, mid; y0, z0 = s.topp[:2]; yc, zc = crease; s.nr = V((0, zc-z0, y0-yc)).normalized(); s.ur = V((0, yc-y0, zc-z0)).normalized(); s.pz = lambda y: z0+(y-y0)*(zc-z0)/(yc-y0) if y >= yc else zc+.006*(y-yc)
    def top(s, x, y, o=0):
        p = pl(s.R, y)[0]
        if p.x <= s.xi+.05: return V((x, y, p.z+o))
        a = abs(x); return V((x, y, (s.pz(y) if a <= s.xi else lerp(s.pz(y), p.z, min(1, (a-s.xi)/max(.01, p.x-s.xi))))+o))
    def rn(s, y): return s.nr if y > s.cr[0] else V((0, -.006, 1))
    def solid(s, h, chamfer=.03, dep=.09):
        hi = not U.LOD; n = len(s.F); e = n-1; VS = []; m = lambda p: V((-p.x, p.y, p.z)); k = 12 if hi else 5; ix = lambda i, j: i*6+j; FS = []
        for i in range(n): VS += [s.F[i], s.K[i], s.R[i], m(s.R[i]), m(s.K[i]), m(s.F[i])]
        for i in range(e):
            for j in (0, 1, 3, 4, 5): FS.append((ix(i, j), ix(i+1, j), ix(i+1, (j+1) % 6), ix(i, (j+1) % 6)))
        FS.append(tuple(range(6))); g0 = e-1-s.mid; J = [i for i in range(g0+1) if s.R[i].x > s.xi+.05]; c0 = J[0]-1; FS += [(ix(i, 2), ix(i+1, 2), ix(i+1, 3), ix(i, 3)) for i in range(c0)]
        q = len(VS); VS += [V((a*s.xi, s.R[i].y, s.pz(s.R[i].y))) for i in J for a in (1, -1)]; I = lambda i, a: q+(i-c0-1)*2+a
        FS += [(ix(c0, 2), ix(c0+1, 2), I(c0+1, 0)), (ix(c0, 3), I(c0+1, 1), ix(c0+1, 3)), (ix(c0, 2), I(c0+1, 0), I(c0+1, 1), ix(c0, 3))]
        for i in range(c0+1, g0): FS += [(ix(i, 2), ix(i+1, 2), I(i+1, 0), I(i, 0)), (ix(i, 3), I(i, 1), I(i+1, 1), ix(i+1, 3)), (I(i, 0), I(i+1, 0), I(i+1, 1), I(i, 1))]
        FS += [t for i in range(g0, e) for t in ((ix(i, 2), ix(i+1, 2), I(g0, 0)), (ix(i, 3), I(g0, 1), ix(i+1, 3)))]; lo, up = [], []; rims = []
        for g in sorted(s.GX, reverse=True):
            O = s.slot(g); a = len(VS); VS += O; D = V((0, -1, -.25)).normalized()*dep; b = len(VS); VS += [p+D for p in O]; c = len(O); lo += [a+i for i in range(k+3)]; up += [a]+[a+i for i in range(c-1, k+1, -1)]; rims += [(a+i, a+(i+1) % c, b+(i+1) % c, b+i) for i in range(c)]
        FS += [(ix(e, 5), ix(e, 0), ix(e, 1), ix(e, 2), *lo, ix(e, 3), ix(e, 4)), (I(g0, 1), I(g0, 0), ix(e, 2), *up, ix(e, 3))]+rims
        a = len(h.f); house(h, VS, FS, chamfer, ang=12); new, mats = [], []
        for f, mt in zip(h.f[a:], h.m[a:]):
            if len(f) < 5: new.append(f); mats.append(mt); continue
            for t in tessellate_polygon([[h.v[i] for i in f]]): new.append(tuple(f[i] for i in t)); mats.append(mt)
        h.f[a:] = new; h.m[a:] = mats
def shell(f, r, crease, fall, toe, top, GX):
    """f, r: the outlines of the foot and of the roof's edge (half width, front, widest at, rear, roundness ahead, taper aft, squareness aft); crease: where the roof stops climbing and how high; fall: the half width beyond which the roof dips to its edge, and how steeply."""
    S = []; yc, zc = crease; tc = (yc-r[2])/(r[2]-r[3]); pz = lambda y: top[1]+(y-top[0])*(zc-top[1])/(yc-top[0]) if y >= yc else zc+.006*(y-yc)
    for t in (-.985, -.965, -.93, -.87, -.76, -.62, -.48, tc, -.10, .08, .22, .36, (1.60-r[2])/(r[1]-r[2]), .62, .76):
        a, b = [o[2]+t*((o[1]-o[2]) if t > 0 else (o[2]-o[3])) for o in (f, r)]; x = half(b, *r); S.append((a, .14, half(a, *f), .9, x, pz(b)-fall[1]*max(0, x-fall[0]), b-a))
    return Vaulted(S, toe, (lerp(toe[2], top[2], .45), .9), top, GX, .495, .46, 1.02, kn=1.0, crease=crease, xi=fall[0])
A = shell((4.59, 4.05, .34, -6.49, 2.62, .36, 4.0), (4.18, 3.06, .34, -6.80, 2.6, .20, 4.0), (-1.30, 2.27), (2.87, .50), (3.84, .14, 3.06), (2.83, 1.85, 2.94), GX)
def prof(): return [(.415, .50), (.427, .62), (.427, 3.16), (.400, 3.20), (.374, 5.20), (.322, 7.10), (.250, 10.2), (.240, L-.46), (.250, L-.40), (.300, L-.30), (.302, L-.05), (.292, L)]
HOOPS = ((3.18, .432, .05, .008),)
def more(h, A, hi):
    """The strip bolted round the roof's edge, the bolts round each slot, the small square cover in the face by the outer slot."""
    for q in (-1, 1):
        R = [V((q*p.x, p.y, p.z)) for p in A.R]; C = V((0, -1.4, 2.2)); I = [p.lerp(C, .085) for p in R]; I = [A.top(p.x, p.y) for p in I]
        if hi:
            for a, k in ((.25, .30), (.80, .30)): studs(h, [p+(i-p)*a+Z*.012 for p, i in zip(R, I)], Z, k, .018)
        h.tube([p+Z*.004 for p in I], .012, 5 if hi else 3, 'paint', cap=False)
    if hi:
        for x in A.GX: P = A.slot(x, A.w+.10); studs(h, [p+A.nf*.0 for p in P[:14]], A.nf, .30, .016)
    if len(A.GX) > 2: p, n = A.at(-1, 2.75, 1.35); h.box((.30, .34, .024), F_(p, n, (Z-n*n.z).normalized()), c=.006 if hi else 0)
def opts(W, mid): return dict(ring=(4.74, .24), lip=1.6, cuff=(.60, 1.50, .360), drum=(.92, -84, 20), curtain='paint', band=.0, bandw=.16, boxes=(), peris=(), rf=None, ladder=-1.45, lockers=(), jacks=(), skirt=None, knee=False, joints=[], butts=(.6, 2.6), pitch=.30, more=more,
             hatches=((1.5, -3.6),), vents=((2.4*W, -4.4, .20),), eyes=((3.2*W, 1.0), (2.6*W, -5.4)), seams=(-1.30,), ribs=((1.6, -1.0, 1.15, 1.15), (1.6, -1.0, -1.15, -1.15), (-1.1, -6.3, 0, 0)), cross=(), roofrail=(), domes=((0, -2.6, .30, .36),), door=(.76, 1.10, 1.35),
             ports=(), box=(-3.7, 1.02, 5.7*W, .50, .33, .08))
def build(): return italian(SPEC, A, GX, prof(), .160, HOOPS, opts(1.0, 1.15))
