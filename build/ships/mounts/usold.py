"""The older American battleships' turrets, traced: a low house of flat plates, the face laid well back and joined to the sides by a slanting plate either side, arched ports with a bolted frame round each, the canvas drawn
in behind the frame or hung round the gun, the long rangefinder's arms out of the after plates, Carley floats on the sides. Each turret's script gives the corners found from its own photographs. The outside only."""
from usturret import *
from flatturret import arm as arm_, floatr, backdoor, louvres, booth, Walls
class Side:
    """The house as the older helpers ask for it."""
    def __init__(s, H): s.H = H
    def side(s, w, q, y, z): return s.H.side(q, y, z), s.H.sn(q, y, z)
    def frame(s, w, q, y, z): return s.H.F(q, y, z)
class Seen(Side):
    """The same house answering everything the flat-sided helpers ask of Walls."""
    M = Walls.M
    def __init__(s, H):
        s.H_ = H; s.H0 = H.z0; (F, K, R), (f, k, r) = H.foot, H.head; yb = H.yb if H.yb is not None else .5*(k[1]+r[1]); s.P = {n: V((p[0], p[1], z)) for n, p, z in (('F', F, H.z0), ('K', K, H.z0), ('R', R, H.z0), ('f', f, H.rz(f[1])), ('k', k, H.rz(k[1])), ('r', r, H.rz(r[1])))}
        s.fs = (H.sn(1, (F[1]+K[1])/2),); s.rs = (H.sn(1, (K[1]+R[1])/2),); s.rf = (Z,); s.up, s.nf, s.slant, s.YB, s.YR = H.U, H.NF, H.S, yb, R[1]; s.h = H; s.H = H.rz(r[1]); b = lerp(k[0], r[0], (k[1]-yb)/(k[1]-r[1])); s.E = [f, k, (b, yb), r]
    def side(s, w, q, y, z): return s.h.side(q, y, z), s.h.sn(q, y, z)
    def frame(s, w, q, y, z): return s.h.F(q, y, z)
    def top(s, x, y): return V((x, y, s.h.rz(y)))
    def face(s, x, u): return s.h.face(x, u)
    def edge(s, q, i): return [V((q*(x-i), y, s.h.rz(y))) for x, y in s.E]
    def cen(s, x=0): return s.YR-s.h.b
    def solid(s, h, GX, port, hi): return s.h.solid(h, (GX, port), hi)
def arch(w, h0, h1, k, r=.16):
    """A port: round at the top, its sides straight down to a foot with small round corners; h0-w is the foot, as in the tall oval."""
    b = h0-w; n = max(2, k//8); m = k-2*n; P = [(w*math.cos(a), h1+w*math.sin(a)) for a in [pi*i/(m-1) for i in range(m)]]
    return P+[(-w+r-r*math.cos(a), b+r-r*math.sin(a)) for a in [pi/2*i/(n-1) for i in range(n)]]+[(w-r+r*math.sin(a), b+r-r*math.cos(a)) for a in [pi/2*i/(n-1) for i in range(n)]]
def edging(h, H, q, hi, rows=(.10,), step=.20):
    """The rivets that hold the roof down to the side plates, one row or two, and the strap's edge inside them."""
    yb = H.yb if H.yb is not None else H.head[1][1]; f, k, a = H.head; b = lerp(k[0], a[0], (k[1]-yb)/(k[1]-a[1])); P = [V((q*f[0], f[1], H.rz(f[1]))), V((q*k[0], k[1], H.rz(k[1]))), V((q*b, yb, H.z1)), V((q*a[0], a[1], H.z1))]
    for A, B in zip(P, P[1:]):
        t = (B-A).normalized(); n = V((-t.y*q, t.x*q, 0)).normalized(); n = n if n.x*q < 0 else -n; nr = t.cross(n).normalized(); nr = nr if nr.z > 0 else -nr
        if (B-A).length < .3: continue
        if hi: [h.rivets([A+t*.16+n*d, B-t*.10+n*d], nr, step, .020) for d in rows]
        d = rows[-1]+.11; seam(h, A+t*.25+n*d, B-t*.02+n*d, nr, .009)
def ybreak(H, x): return H.rz(x)
def lug(h, p, n, along, hi):
    """A lifting eye bolted to the roof: its pad, the two ears, the ring lying over."""
    F = F_(p, n, along); h.box((.16, .46, .05), F, c=.01 if hi else 0); h.box((.07, .20, .15), F, c=.012 if hi else 0); hi and [hexb(h, F @ V((0, y, .05)), n, .030, .026, False) for y in (-.17, .17)]; h.tube([F @ V((.11*math.cos(a), .0, .11+.085*math.sin(a))) for a in [2*pi*i/(14 if hi else 6) for i in range(14 if hi else 6)]], .020, 6 if hi else 3, 'dark', closed=True)
def port_frame(h, M, O, nf, hi, w=.10):
    """The angle iron round a port: a flat ring on the plate, a standing flange, its studs on short clips."""
    L = [M @ V((x, y, 0)) for x, y in O]; c = sum(L, V((0, 0, 0)))/len(L); R = [p+(p-c).normalized()*.065 for p in L]; n = len(L); m = [i for i in range(n)]
    h.bar(R+[R[0]], nf, w, .030); h.bar([p+(p-c).normalized()*.022 for p in L]+[L[0]+(L[0]-c).normalized()*.022], nf, .022, .085)
    if hi: [hexb(h, p+(p-c).normalized()*.010+nf*.030, nf, .020, .020, False) for p in resample(R, .24, closed=True)]
def turret(SPEC, H, GX, PROF, port, L, bore, hoops=(), canvas='in', out=.10, bag=None, collar_=(1.95, .585), seams=(), cross=2, arms=None, floats=(), lugs=(), sights=(), hatches=(), scopes=(), vents=(), booth_=None, shape=arch, ring_=4.55, mats=None, rungs=None, mid=(), sink=.16, extra=None, rope=None):
    hi = not U.LOD; T0 = V(SPEC['trunnion']); F0, H1 = H.z0, H.z1; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; old = bigturret.stad; W = Side(H); side, sn = H.side, H.sn
    usturret.stad = shape
    try: M = H.solid(h, (GX, port), hi)
    finally: usturret.stad = old
    f, k, a = H.foot; ring(base, ring_); apron(h, [f, k, a, (-a[0], a[1]), (-k[0], k[1]), (-f[0], f[1])], ring_+.45, F0+.05); O = shape(*port, 48 if hi else 16)
    for q in (-1, 1):
        edging(h, H, q, hi, rows=(.10, .20)[:cross]); d = V((q*(k[0]-f[0]), k[1]-f[1], 0)).normalized()
        for i, e in ((0, .16), (1, -.16)):   # the corner joints, a row of heads each side
            A = V((q*(f if i == 0 else k)[0], (f if i == 0 else k)[1], F0))+d*e; B = V((q*H.head[i][0], H.head[i][1], H.rz(H.head[i][1])))+d*e; n = sn(q, (f[1]+k[1])/2); z0 = (H.lip+.06 if i == 0 else .06); t = (B-A); p0, p1 = A+t*(z0/t.z), B-t*(.07/t.z); hi and h.rivets([p0, p1], n, .26, .024)
        for y in (k[1]-.22, a[1]+.20): hi and h.rivets([side(q, y, H.low(y)+.12), side(q, y-.25 if y > 0 or y > a[1]+1 else y, H1-.14)], sn(q, y-.4), .26, .024)
        for y in mid: seam(h, side(q, y, H.low(y)+.05), side(q, y, H.rz(y)-.05), sn(q, y)); hi and [h.rivets([side(q, y+e, H.low(y)+.14), side(q, y+e, H.rz(y)-.14)], sn(q, y), .26, .024) for e in (-.15, .15)]
        if arms: y, z, x1, r, head = arms; p = side(q, y, z); arm_(h, W, q, y, z, out=x1-head[0]-abs(p.x), r=r, head=head)
        for y, z, w, t, r in floats: floatr(h, H.F(q, y, F0+z), w, t, r); rope and [h.tube([H.F(q, y, F0+z) @ V((e*w*.30, t/2-.05, r)), side(q, y+(e*.5)*(.6), H.rz(y)-.02)+Z*.03+X*q*.02], .016, 5 if hi else 3, 'dark') for e in (-1, 1)]
        for y, z, m in sights: sight(h, H.F(q, y, F0+z), .74*m, .64*m, .50*m, q)
        for x, y in lugs: lug(h, V((q*x, y, H.rz(y))), Z, V((q*.8, .6, 0)), hi)
        for x, y in hatches: hatch(h, (q*x, y, H.rz(y)), .84, .84)
        for x, y, s in vents: cowl(h, (q*x, y, H.rz(y)), s, s*1.35)
        if rungs: steps(h, side(q, rungs, F0+.30), side(q, rungs, H1-.10), sn(q, rungs), w=.34)
    for x, y in scopes: periscope(h, (x, y, H.rz(y)))
    booth_ and booth(h, (0, booth_, H1))
    for y in seams:                                                               # across the roof: the joint, its rivets either side
        x = (H.half(y, H1) if y < H.head[1][1] else H.half(y, H1))-.24; seam(h, V((-x, y, H.rz(y))), V((x, y, H.rz(y))), Z, .009); hi and [h.rivets([V((-x+.05, y+e, H.rz(y+e))), V((x-.05, y+e, H.rz(y+e)))], Z, .20, .018) for e in ((-.08, .08) if cross > 1 else (.08,))]
    fx = H.half(H.head[0][1], H1)-.15; hi and h.rivets([V((-fx, H.head[0][1]-.11, H.rz(H.head[0][1]-.11))), V((fx, H.head[0][1]-.11, H.rz(H.head[0][1]-.11)))], Z, .20, .020); hi and h.rivets([V((-f[0]+.2, f[1], F0+.16)), V((f[0]-.2, f[1], F0+.16))], Y, .30, .026)
    sc, rc = collar_
    for i, x in enumerate(GX):
        o = T0+X*x; port_frame(h, M[i], O, H.NF, hi); mt = mats[i] if mats else 'bloomer'
        if canvas == 'in': B = M[i] @ Matrix.Translation(V((0, 0, -sink))); pillow(c, B, port[0]-.012, port[1], port[2], out, hi, seed=i+3, mat=mt, lift=0, cr=.8, st=lambda w, h0, h1, k_: shape(w, h0, h1, k_))
        else: hang(c, M[i], H, *bag, o, sc, rc, hi, seed=i+5, mat=mt)
        if canvas == 'in': neck(g, o, .95, .44, collar_[0], collar_[1], hi, seed=i+3, mat=mt)
        if collar_ and canvas == 'hang': collar(g, o, sc, rc)
        bars.append(gun('Barrel_Recoil_'+('LCR' if len(GX) == 3 else 'LR')[i], o, PROF, bore, hoops=hoops))
    b = H.b; backdoor(h, a[1]-b-.005, 0, F0+1.22); [louvres(h, H.rear(q*a[0]*.58, F0+(H1-F0)*.62), H.rn(q*2), .95, .62) for q in (-1, 1)]
    extra and extra(h, H, hi)
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-1.3, L-.05))
import usturret, bigturret
def soft(S, W, GX, c, g, bars, oval, out, nk, col, prof, bore, hoops=(), seed=0, cr=1.5, dz=0.0, chute=None):
    """The cruisers' canvases: the big loose bolster on the face, its neck gathered to a white-painted ring that lifts with the gun (dz: how far the ring hangs below the gun's middle), the case chute's mouth under the gun."""
    hi = not U.LOD; T0 = V(S['trunnion'])
    for i, x in enumerate(GX):
        o = T0+X*x; q = o-Z*dz; pillow(c, Matrix(((1, 0, 0, x), (0, W.up.y, W.nf.y, W.face(x, 0).y), (0, W.up.z, W.nf.z, W.face(x, 0).z), (0, 0, 0, 1))), *oval, out, hi, seed=i+seed, cr=cr); neck(g, q, nk[0], nk[1], col[0]-.03, col[1]+.02, hi, seed=i+seed); collar(g, q, *col); bars.append(gun('Barrel_Recoil_'+('LCR' if len(GX) == 3 else 'LR')[i], o, prof, bore, hoops=hoops))
        if chute: s, r, d = chute; g.lathe([(0, s-.5), (r, s-.5), (r, s), (r-.025, s), (r-.025, s-.10), (0, s-.10)], o-Z*d, Y, U.sg(26)); g.lathe([(0, s-.099), (r-.027, s-.099), (r-.027, s-.101), (0, s-.101)], o-Z*d, Y, U.sg(20), 'bore')
