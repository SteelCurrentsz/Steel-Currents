"""What the Kriegsmarine's turrets share: a house of few big flat plates (upright flanks, a long sloping plate from their knee to the roof, a face laid back with its upper corners cut), tall round-ended gun slots running out of the face into the roof, a curved shutter
that lifts behind each, the black leather cuff round the gun, the hinged sight boxes, the periscopes in their dished sockets, the smooth rangefinder arms. The outside only: behind a shutter there is nothing."""
from jturret import *
from mathutils.geometry import tessellate_polygon
def pl(P, y):
    """The point at y on a line that runs rear to front."""
    i = next((i for i in range(len(P)-1) if P[i+1].y >= y), len(P)-2); a, b = P[i], P[i+1]; return a.lerp(b, (y-a.y)/(b.y-a.y) if abs(b.y-a.y) > 1e-6 else 0), (b-a)
class Shell:
    """secs: (y, foot z, half width, knee z, roof's half width, roof z) from the rear forward; then the face: toe (y, z, half width), cheek (half width, z), top (y, z, half width)."""
    mid = 0                                                                        # how many sections lie along the front roof plane, between its rear edge and the face
    def __init__(s, secs, toe, cheek, top, GX, w, low, high, nose=None):
        # nose: (half width, top y, top z, foot y) of a middle plate standing out before two that fall back to the corners; cheek then carries its own y, last
        s.nose = nose; c0, c1 = ((nose[3], toe[1]), (nose[1], nose[2])) if nose else ((toe[0], toe[1]), (top[0], top[1]))
        s.secs, s.GX, s.w = secs, GX, w; s.fy = lambda z: c0[0]+(z-c0[1])*(c1[0]-c0[0])/(c1[1]-c0[1]); s.toe, s.cheek, s.topp = toe, cheek, (*c1, top[2])
        s.F = [V((x, y, z0)) for y, z0, x, zk, xr, zr in secs]+[V((toe[2], toe[0], toe[1]))]; s.K = [V((x, y, zk)) for y, z0, x, zk, xr, zr in secs]+[V((cheek[0], cheek[2] if nose else s.fy(cheek[1]), cheek[1]))]; s.R = [V((xr, y, zr)) for y, z0, x, zk, xr, zr in secs]+[V((top[2], top[0], top[1]))]
        s.nf = V((0, c1[1]-c0[1], c0[0]-c1[0])).normalized(); a, b = s.R[-2], V((0, c1[0], c1[1])) if nose else s.R[-1]; s.nr = V((0, a.z-b.z, b.y-a.y)).normalized(); s.ur = V((0, a.y-b.y, a.z-b.z)).normalized(); s.uf = V((0, c1[0]-c0[0], c1[1]-c0[1])).normalized(); s.low, s.high = low, high; s.YF, s.YR = c0[0], secs[0][0]
    def at(s, q, y, v):
        """On the flank (v 0 foot to 1 knee) or the sloping plate above it (1 to 2), at y: the point and how it faces."""
        A, B = (s.F, s.K) if v <= 1 else (s.K, s.R); (a, ta), (b, tb) = pl(A, y), pl(B, y); t = v if v <= 1 else v-1; p = a.lerp(b, t); n = (ta.lerp(tb, t)).cross(b-a); n = n if n.x > 0 else -n; n.normalize(); return V((q*p.x, p.y, p.z)), V((q*n.x, n.y, n.z))
    def top(s, x, y, o=0): p, t = pl(s.R, y); return V((x, y, p.z+o))
    def rn(s, y): t = pl(s.R, y)[1]; return V((0, -t.z, t.y)).normalized()
    def half(s, y): return pl(s.R, y)[0].x
    def wing(s):
        """The starboard plate that falls back from the nose: a point of it and its facing."""
        xc, yt, zt, yf = s.nose[:4]; a, b, c = V((xc, yf, s.toe[1])), V((xc, yt, zt)), s.F[-1]; n = (c-a).cross(b-a).normalized(); return a, n if n.y > 0 else -n
    def face(s, x, z, o=0): return V((x, s.fy(z), z))+s.nf*o
    def slot(s, g, w=None, out=0):
        """Round a slot: from its starboard lip at the face's top edge down, under, and up over the roof."""
        w = w or s.w; k = 12 if not U.LOD else 5; T = V((0, s.topp[0], s.topp[1])); z0 = s.low; c = V((g, s.fy(z0), z0))+s.uf*s.w; rh = min(s.w, s.high); d = T+s.ur*(s.high-rh)+X*g
        return [V((g+w, T.y, T.z))]+[c+X*w*math.cos(a)+s.uf*w*math.sin(a) for a in [-pi*i/k for i in range(k+1)]]+[V((g-w, T.y, T.z))]+[d+X*w*math.cos(a)+s.ur*rh*(w/s.w)*math.sin(a) for a in [pi-pi*i/k for i in range(k+1)]]
    def solid(s, h, chamfer=.03, dep=.09):
        hi = not U.LOD; n = len(s.F); VS = []; m = lambda p: V((-p.x, p.y, p.z)); k = 12 if hi else 5
        for i in range(n): VS += [s.F[i], s.K[i], s.R[i], m(s.R[i]), m(s.K[i]), m(s.F[i])]
        ix = lambda i, j: i*6+j; FS = []
        for i in range(n-1):
            for j in (0, 1, 3, 4, 5): FS.append((ix(i, j), ix(i+1, j), ix(i+1, (j+1) % 6), ix(i, (j+1) % 6)))
            if i < n-2-s.mid: FS.append((ix(i, 2), ix(i+1, 2), ix(i+1, 3), ix(i, 3)))
        FS.append(tuple(range(6))); e = n-1; lo, up = [], []; rims = []
        for g in sorted(s.GX, reverse=True):
            O = s.slot(g); a = len(VS); VS += O; I = V((0, -1, -.25)).normalized()*dep; b = len(VS); VS += [p+I for p in O]; c = len(O); lo += [a+i for i in range(k+3)]; up += [a]+[a+i for i in range(c-1, k+1, -1)]; rims += [(a+i, a+(i+1) % c, b+(i+1) % c, b+i) for i in range(c)]
        if s.nose:
            xc, yt, zt, yf = s.nose[:4]; xu = s.nose[4] if len(s.nose) > 4 else xc; q = len(VS); z0 = s.toe[1]; VS += [V((xc, yf, z0)), V((xu, yt, zt)), V((-xu, yt, zt)), V((-xc, yf, z0))]; CF, CT, DT, DF = range(q, q+4)
            FS += [(DF, CF, CT, *lo, DT), (CF, ix(e, 0), ix(e, 1), ix(e, 2), CT), (DF, DT, ix(e, 3), ix(e, 4), ix(e, 5)), (ix(e-1, 3), ix(e-1, 2), ix(e, 2), CT, *up, DT, ix(e, 3)), (ix(e, 0), CF, DF, ix(e, 5))]+rims
        else: FS += [(ix(e, 5), ix(e, 0), ix(e, 1), ix(e, 2), *lo, ix(e, 3), ix(e, 4)), (ix(e-1-s.mid, 3), *[ix(i, 2) for i in range(e-1-s.mid, e+1)], *up, *[ix(i, 3) for i in range(e, e-1-s.mid, -1)])]+rims
        a = len(h.f); house(h, VS, FS, chamfer, ang=12); new, mats = [], []
        for f, mt in zip(h.f[a:], h.m[a:]):
            if len(f) < 5: new.append(f); mats.append(mt); continue
            for t in tessellate_polygon([[h.v[i] for i in f]]): new.append(tuple(f[i] for i in t)); mats.append(mt)
        h.f[a:] = new; h.m[a:] = mats
def cheeks(h, A, x, T, R, e1, rc):
    """What the eye meets past the edges of a slot's shutter: a dark wall on either side, a floor under it and a lid over it."""
    RG = .03 if R <= 1.2 else .045; w = max(A.w+.003, rc+.03); P = [p for p in A.slot(0.0)]; n = len(P); k = (n-4)//2; yz = [(p.y, p.z) for p in P if p.x >= -1e-6]; lo = min(yz, key=lambda a: a[1]); hi_ = min((a for a in yz), key=lambda a: a[0]); top = (A.topp[0], A.topp[1]); I = lambda a, n_, d=.006: (a[0]-n_.y*d, a[1]-n_.z*d); yb = T.y+.02
    L = I(lo, A.nf); M_ = I(top, A.nf, .008); H_ = I(hi_, A.nr); kp = getattr(A, 'kp', None); W_ = [L, *([(kp[0]-.008, kp[1])] if kp else []), M_, H_, (min(yb, H_[0])-.45, H_[1]), (min(yb, H_[0])-.45, L[1]-.30), (L[0], L[1]-.30)]
    for e in (-1, 1): h.plate([V((x+e*w, y, z)) for y, z in W_], X*-e, .016, 'dark')
    ye = T.y-e1[1]-.15; z0, z1 = L[1]-.30, H_[1]-.02; h.plate([V((x+a*(w+.12), ye, z)) for a, z in ((-1, z0), (1, z0), (1, z1), (-1, z1))], Y, .016, 'dark')
    d = lambda z: T.y+math.sqrt(max(0, (R+RG)**2-(z-T.z)**2)); yf = min(L[0]-.01, d(L[1])); g_ = math.atan2(L[1]-T.z, yf-T.y); D_ = [L, (yf, L[1])]+[(T.y+(R+RG)*math.cos(g_-.07*i), T.z+(R+RG)*math.sin(g_-.07*i)) for i in range(1, 5)]; a_ = len(h.f); h.bar([V((x, y, z)) for y, z in D_], lambda i: (0, 0, 1) if i < 2 else (0, T.y-D_[i][0], T.z-D_[i][1]) , 2*w, .012, 'dark')
    e = math.radians(e1[0]); u = (-math.cos(e), -math.sin(e)); p = H_; q = 0                                     # the back of the slot: leaned with the gun at its steepest, then on behind the shutter
    while q < getattr(A, 'qmin', 0) or q < 1.5 and math.hypot(p[0]-T.y, p[1]-T.z) > R+.10: q += .02; p = (H_[0]+u[0]*q, H_[1]+u[1]*q)
    r = math.hypot(p[0]-T.y, p[1]-T.z); g0 = math.atan2(p[1]-T.z, p[0]-T.y); B = [H_, p]+[(T.y+r*math.cos(g0+.10*i), T.z+r*math.sin(g0+.10*i)) for i in range(1, getattr(A, 'arcs', 6))]; B = B[:2]+([a for a in B[2:] if a[1] < H_[1]-.01] if r > R+.05 else [])
    h.bar([V((x, y, z)) for y, z in B], lambda i: (0, -u[1], u[0]) if i < 2 else (0, B[i][0]-T.y, B[i][1]-T.z), 2*w, .012, 'dark')
    h.f[a_:] = [tuple(f[::-1]) for f in h.f[a_:]]                                    # a bar is wound inside out; these lie too deep for turn_out to tell
def shutter(g, T, x, R, w, a0, a1, mat='bloomer'):
    """The curved plate that lifts with the gun and keeps its slot dark."""
    k = 22 if not U.LOD else 9; A = [math.radians(lerp(a0, a1, i/k)) for i in range(k+1)]; VS = [T+V((x+q*w, r*math.cos(a), r*math.sin(a))) for r in (R, R-.10) for a in A for q in (-1, 1)]; m = 2*(k+1); F = []
    for i in range(k): a = 2*i; F += [(a, a+1, a+3, a+2), (m+a+1, m+a, m+a+2, m+a+3), (a+1, m+a+1, m+a+3, a+3), (m+a, a, a+2, m+a+2)]
    g.add(VS, F+[(0, m, m+1, 1), (m-2, m-1, 2*m-1, 2*m-2)], mat)
def sightbox(h, F, w=.44, t=.50, shut=False):
    """A layer's port in its frame: the sliding lid half across it, a hinge bar with two lugs above and below."""
    hi = not U.LOD; M = lambda x, y, z: F @ Matrix.Translation(V((x, y, z))); [h.box((.045, t, .085), M(q*(w/2-.022), 0, 0), c=.008 if hi else 0) for q in (-1, 1)]; h.box((w-.08, t, .020), M(0, 0, 0), 'bore', c=0); h.box((w*(.90 if shut else .46), t*.96, .035), M(0 if shut else w*.20, 0, .025), c=.008 if hi else 0)
    for q in (-1, 1):
        h.box((w+.05, .070, .105), M(0, q*(t/2+.02), 0), c=.012 if hi else 0)
        for e in (-1, 1): h.box((.10, .10, .125), M(e*w*.34, q*(t/2+.03), 0), c=.014 if hi else 0); h.lathe([(0, -.075), (.024, -.075), (.024, .075), (0, .075)], F @ V((e*w*.34, q*(t/2+.03), .125)), F.to_3x3() @ X, 10 if hi else 5)
        hi and [hexb(h, F @ V((e*(w/2+.005), q*(t/2+.02), .105)), F.to_3x3() @ Z, .013, .011, False) for e in (-1, 1)]
def peri(h, p, n, q, r=.20, ht=.50, seat=1.0, lower=.35):
    """A periscope standing upright out of the sloping plate in its dished oval socket."""
    hi = not U.LOD; p = V(p); n = V(n).normalized(); u = (Z-n*n.z).normalized(); s = n.cross(u); k = 30 if hi else 12; E = [p-u*r*lower+s*r*1.95*seat*math.cos(a)+u*r*seat*(2.35 if math.sin(a) < 0 else 1.9)*math.sin(a) for a in [2*pi*i/k for i in range(k)]]; h.plate([e+n*.022 for e in E], n, .05); hi and h.tube([e+n*.022 for e in E], .016, 5, closed=True)
    h.lathe([(r*1.02, -.45), (r*1.02, ht*.42), (r*1.16, ht*.44), (r*1.16, ht*.50), (r, ht*.53), (r, ht*.86), (r*1.12, ht*.88), (r*1.12, ht*.97), (r*.9, ht), (0, ht)], p, Z, U.sg(28)); G = F_(p+Z*ht*.69+Y*(r*.97), Y, Z); h.box((r*1.25, ht*.26, .035), G, c=.006 if hi else 0); h.box((r*1.0, ht*.17, .005), G @ Matrix.Translation(V((0, 0, .035))), 'glass')
def rfbox(h, q, y, z, x0, x1, a, b, r, lens=True, seat=None, back=True, irons=0):
    """A rangefinder arm: a smooth round-edged trunk, its end rolled over; the lens low in its forward side, the grab irons on its end."""
    hi = not U.LOD; k = 11 if hi else 2; m = 8 if hi else 2; e = r*.62; S_ = [(x0, 0), (x1-e, 0)]+[(x1-e+e*math.sin(t), e*(1-math.cos(t))) for t in [pi/2*i/m for i in range(1, m+1)]]; loft(h, [rsec(q*x, y, z, a-i, b-i, max(.05, r-i*.8), k) for x, i in S_])
    hi and h.tube(rsec(q*(x1-e-.34), y, z, a+.002, b+.002, r, 5), .010, 5, closed=True)
    if lens: G = F_((q*(x1-e-.05), y+a-.012, z), Y, Z); w, t = lens if isinstance(lens, tuple) else (min(.62, b*1.1), b*1.0); h.box((w, t, .07), G, c=.02 if hi else 0); h.box((w*.72, t*.68, .010), G @ Matrix.Translation(V((0, 0, .068))), 'glass'); hi and [hexb(h, G @ V((i*w*.43, j*t*.42, .07)), Y, .013, .011, False) for i in (-1, 0, 1) for j in (-1, 1)]; G = F_((q*(x1-e-.05), y-a+.012, z), -Y, Z); back and h.box((w, t, .035), G, c=.01 if hi else 0)
    if hi and irons: [h.tube([V((q*(x1-e-.02), y+a-.01, z+d)), V((q*(x1-e-.02), y+a+.09, z+d)), V((q*(x1-e-.22), y+a+.09, z+d)), V((q*(x1-e-.22), y+a-.01, z+d))], .012, 5, 'rail') for d in (-b*.55, -b*.15, b*.25)]
    elif hi: [h.tube([V((q*(x1-.012), y+c-.09, z+d)), V((q*(x1+.085), y+c-.09, z+d)), V((q*(x1+.085), y+c+.09, z+d)), V((q*(x1-.012), y+c+.09, z+d))], .012, 5, 'rail') for c in (-a*.35,) for d in (-b*.45, -.05, b*.42)]
def jack(h, A, q, y0, y1, v, off=.07, r=.014, step=.62):
    """A rod along the flank on little posts."""
    P = [(lambda a: a[0]+a[1]*off)(A.at(q, lerp(y0, y1, i/8), v)) for i in range(9)]; h.tube([A.at(q, y0, v)[0]]+P+[A.at(q, y1, v)[0]], r, 6 if not U.LOD else 3, 'rail'); n = max(2, round((y1-y0)/step)); [h.tube([a[0], a[0]+a[1]*off], r*.8, 5 if not U.LOD else 3, 'rail', cap=False) for a in [A.at(q, lerp(y0, y1, i/n), v) for i in range(1, n)]]
def plug(h, p, n, r=.060):
    """An armour bolt as the deck photographs show it: a shallow dished socket, dark in the middle."""
    if U.LOD: return
    p = V(p); n = V(n).normalized(); h.lathe([(r*1.12, -.004), (r*1.05, .012), (r*.86, .016), (r*.52, .006), (0, .006)], p, n, 16); h.lathe([(r*.50, .004), (r*.46, .010), (0, .010)], p, n, 12, 'dark')
def studs(h, P, n, step=.34, r=.040):
    """Armour bolts: flat domed heads, well apart."""
    if U.LOD: return
    for i, p in enumerate(resample([V(p) for p in P], step)): h.rivet(p, n(p) if callable(n) else n, r)
def german(S, A, GX, prof, bore, hoops, O, seed=1):
    """The whole turret. O: ring (radius, half height of the wall it turns on), cuff (from, to, radius), drum (radius, a0, a1), boxes [(x, z, w, t)], peris [(y, v, r)], rf None or (y, z, x1, a, b, r), ladder y, lockers [(x, y, width, height)], jacks, skirt (y0, y1), hatches, vents, seams, masts."""
    hi, T0, base, h, c, g = start(S); sg = U.sg; rr, zr = O['ring']; W = A.w
    base.lathe([(rr-O.get('lip', .6), 0), (rr+.10, 0), (rr+.10, .05), (rr+.03, .06), (rr+.03, zr-.14), (rr+.07, zr-.13), (rr+.07, zr-.05), (rr-.02, zr-.045), (rr-.02, zr-.012), (rr-O.get('lip', .6), zr-.012)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .05), Z, rr+.065, 56, .018, .018)
    A.solid(h, O.get('chamfer', .03)); h.lathe([(rr-O.get('lip', .6), zr), (rr+.05, zr), (rr+.05, zr+.05), (rr, zr+.06), (rr, zr+.09), (rr-O.get('lip', .6), zr+.09)], (0, 0, 0), Z, sg(96)); dz = math.degrees
    for x in GX:
        if O.get('deep'): continue
        o = T0+X*x; R, a0, a1 = O['drum']; shutter(g, T0, x, R, W-O.get('ease', .025), a0, a1, O.get('curtain', 'bloomer')); s0, s1, rc = O['cuff']; cheeks(h, A, x, T0, R, (S['elev'][1], O.get('well', S['recoil'])), rc+.10)
        L = A.slot(x, W+.035); L = [p+(A.nf if i < len(L)//2+1 else A.nr)*.008 for i, p in enumerate(L)]; hi and h.tube(L, .018, 5, closed=True)
    for x in O.get('guns', GX):
        if O.get('deep'): break
        o = T0+X*x; s0, s1, rc = O['cuff']
        if O.get('boot'): boot(c, g, A, x, T0, *O['boot'], seed=seed+round(x*3)); continue
        fl = O.get('flare', .10); g.lathe([(rc-.06, s0), (rc+fl, s0), (rc+fl*.5, s0+.12), (rc+.012, s0+.30 if fl > .05 else s0+.2), (rc, s1-.10), (rc+.012, s1-.09), (rc+.012, s1-.03), (rc-.008, s1), (rc-.06, s1)], o, Y, sg(44), 'bloomer'); hi and [g.lathe([(rc-.01, s), (rc+.016, s+.012), (rc+.016, s+.030), (rc-.01, s+.042)], o, Y, 40, 'dark') for s in (s1-.16,)]
    for q in (-1, 1):
        for x, z, w, t in O['boxes']: sightbox(h, F_(A.face(q*x, z), A.nf, Z) @ Matrix.Scale(1, 4), w, t)
        for y, v, r in O['peris']: p, n = A.at(q, y, v); peri(h, p, n, q, r, r*2.6)
        # bolts up the corners fore and aft, along the knee on both plates, along the foot over the skirt's band
        E0 = [A.at(q, A.K[-1].y-.16, .07)[0], A.at(q, A.K[-1].y-.16, .95)[0]]; n = A.at(q, A.K[-1].y-.3, .5)[1]; studs(h, E0, n, O.get('pitch', .34)); E1 = [A.at(q, A.R[-1].y-.20, v)[0] for v in (1.10, 1.9)]; studs(h, E1, A.at(q, A.R[-1].y-.3, 1.5)[1], O.get('pitch', .34))
        for v, e in ((1.06, 0), (.95, 0)) if O.get('knee', True) else (): studs(h, [A.at(q, y, v)[0] for y in [lerp(A.secs[0][0]+.3, A.K[-1].y-.45, i/24) for i in range(25)]], lambda p, v=v: A.at(q, p.y, v)[1], O.get("pitch", .34), .030)
        for y in (O['joints'] if 'joints' in O else [s[0] for s in A.secs[1:]])+list(O.get('butts', ())): [seam(h, A.at(q, y, a)[0], A.at(q, y, b)[0], A.at(q, y-.01, (a+b)/2)[1], .012) for a, b in ((.03, .98), (1.02, 1.97))]
        if O.get('skirt'):
            y0, y1 = O['skirt']
            for i in range(8 if hi else 3): a, b = [lerp(y0, y1, (i+e)/(8 if hi else 3)) for e in (0, 1)]; (p, n), (r_, _) = A.at(q, a, O.get('band', .07)), A.at(q, b, O.get('band', .07)); h.bar([p, r_], n, O.get('bandw', .20), .022)
            studs(h, [A.at(q, lerp(y0+.1, y1-.1, i/12), O.get('band', .07))[0]+A.at(q, lerp(y0, y1, i/12), .07)[1]*.020 for i in range(13)], lambda p: A.at(q, p.y, .07)[1], .32, .034)
        for y0, y1, v in O['jacks']: jack(h, A, q, y0, y1, v)
        if O.get('ladder') is not None:
            y = O['ladder']; (a, n), (b, m), (d, _) = A.at(q, y, .10), A.at(q, y, .98), A.at(q, y, 1.85); t = Y; w = .19
            for e in (-1, 1): h.tube([a+Y*e*w, a+n*.13+Y*e*w+Z*.02, b+n*.13+Y*e*w, d+A.at(q, y, 1.5)[1]*.12+Y*e*w, d+Y*e*w], .018, 6 if hi else 3, 'rail')
            K0, K1, K2 = a+n*.13, b+n*.13, d+A.at(q, y, 1.5)[1]*.12; [h.tube([p-Y*w, p+Y*w], .013, 5 if hi else 3, 'rail', cap=False) for P, Q in ((K0, K1), (K1, K2)) for p in resample([P, Q], .30)[1:-1]]
        if O.get('rf'):
            y, z, x1, a, b, r = O['rf']; x0 = A.at(1, y, 1)[0].x*.55; rfbox(h, q, y, z, x0, x1, a, b, r, O.get('lens', True), back=O.get('rfback', True), irons=O.get('irons', 0))
            if hi:
                P = rsec(0, y, z, a+.012, b+.012, r, 5); V_ = []
                for p in P: m = max(.0, min(1.0, (p.z-pl(A.K, p.y)[0].z)/max(.01, pl(A.R, p.y)[0].z-pl(A.K, p.y)[0].z))); e = A.at(q, p.y, 1+m)[0]; V_.append(V((e.x, p.y, max(p.z, pl(A.F, p.y)[0].z) if m in (0.0, 1.0) else p.z)))
                h.tube(V_, .030, 6, closed=True)
        for x, y, w, ht, z0 in O['lockers']:
            k = 12 if hi else 5; a, b = A.secs[0], A.secs[1]; nn = V((q*(a[0]-b[0])*-1, -(b[2]-a[2]), 0)).normalized(); nn = V((q*abs(b[0]-a[0]), -abs(b[2]-a[2]), 0)).normalized(); s = Z.cross(nn); o = V((q*x, y, 0)); Q = [(w*math.cos(t), w*.80*math.sin(t)) for t in [pi*i/k for i in range(k+1)]]; rows = [(z0, 1), (z0+ht*.55, 1), (z0+ht*.555, 1.02), (z0+ht*.575, 1.02), (z0+ht*.58, 1), (z0+ht*.90, 1), (z0+ht*.965, .90), (z0+ht, .62)]; loft(h, [[o+s*u*f+nn*(v*f)+Z*z for u, v in Q]+[o-s*w*f-nn*.35+Z*z, o+s*w*f-nn*.35+Z*z] for z, f in rows])
            hi and h.tube([o+s*(w+.07)+nn*(.02)+Z*z for z in (z0+.3, z0+ht+.02)]+[o+s*.10+nn*.02+Z*(z0+ht+.10)], .014, 6, 'rail')
        for x, y in O['hatches']: hatch(h, A.top(q*x, y), .74, .74, A.rn(y))
        for x, y, r in O['vents']: cowl(h, A.top(q*x, y), r, r*1.25)
        for x, y in O.get('eyes', ()): eye(h, A.top(q*x, y), A.rn(y), Y, .06)
        y0, y1 = O.get('roofrail') or (0, 0)
        if y1 > y0: P = [A.top(q*(A.half(y)-.12), y) for y in [lerp(y0, y1, i/3) for i in range(4)]]; rope(h, P, .80, 1.15)
    for y in O['seams']: w = A.half(y); seam(h, A.top(-w+.03, y), A.top(w-.03, y), A.rn(y-.01), .013); [studs(h, [A.top(-w+.18, y+e), A.top(w-.18, y+e)], A.rn(y+e), O.get('pitch', .34), .024) for e in (-.10, .10)]
    for y0, y1, x0, x1 in O.get('ribs', ()):                                   # butts running fore and aft over the sloping roof, their bolts either side
        for q in (-1, 1): a, b = A.top(q*x0, y0), A.top(q*x1, y1); n = A.rn((y0+y1)/2); seam(h, a, b, n, .013); [studs(h, [a+X*e, b+X*e], n, O.get('pitch', .34), .030) for e in (-.10, .10)]
    for y, x, d in O.get('cross', ()):                                         # the bent grab rod athwart it
        P = [A.top(-x, y), A.top(-x, y)+A.rn(y)*.09, A.top(0, y-d)+A.rn(y)*.09, A.top(x, y)+A.rn(y)*.09, A.top(x, y)]; h.tube(P, .014, 6 if hi else 3, 'rail'); hi and [h.tube([p-A.rn(y)*.09, p], .010, 5, 'rail', cap=False) for p in resample(P[1:4], .8)[1:-1]]
    for x, y, r, t in O.get('domes', ()): dome(h, A.top(x, y), r, t)
    if O.get('more'): O['more'](h, A, hi)
    if O.get('door'):
        yr = A.YR; z = O['door'][1]; F = F_((0, yr, z), -Y, Z); w, t = O['door'][0], O['door'][2]; h.box((w+.16, t+.16, .035), F, c=.012 if hi else 0); h.box((w, t, .060), F @ Matrix.Translation(V((0, 0, .03))), c=.018 if hi else 0); grab(h, F @ Matrix.Translation(V((-w*.3, 0, .09))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012); hi and [h.lathe([(0, -.09), (.026, -.09), (.026, .09), (0, .09)], F @ V((w/2+.03, e*t*.33, .055)), Z, 10) for e in (-1, 1)]
    return finish(S, base, h, c, g, O.get("guns", GX), prof, bore, hoops, None)
def apron(h, A, hi, y0, y1, zt, zm, zf, zb, out, pitch=.53, cap=True):
    """The apron along the foot: a plain strip, then a flange falling out to the barbette's edge, its fore end rounded off, bolts along both."""
    F0, F1 = A.F[0].z, A.K[0].z
    for q in (-1, 1):
        n_ = 12 if hi else 5; at = lambda y, o, z: (lambda a: V((q*(a.x+o), y, z)))(pl(A.F, y)[0].lerp(pl(A.K, y)[0], (z-F0)/(F1-F0))); S_ = []
        for i in range(n_+1): y = lerp(y0, y1, i/n_); S_.append([at(y, -.02, zt), at(y, .030, zt), at(y, .034, zm), at(y, out, zf), at(y, out, zb), at(y, -.02, zb)])
        loft(h, [s_[::q] for s_ in S_], caps=False)
        for y, e in ((y0, -1), (y1, 1)): [h.plate([at(y, o, z) for o, z in Q], Y*e, .03) for Q in (((-.02, zt), (.031, zt), (.034, zm), (-.02, zm)), ((-.02, zm), (.034, zm), (out, zf), (out, zb), (-.02, zb)))]
        n = max(2, round((y1-y0-.5)/pitch)); [plug(h, at(y, .030, zt-.065), V((q, .07, 0)), .042) for y in [lerp(y0+.35, y1-.18, i/n) for i in range(n+1)]]; hi and [h.rivet(at(y, out-.02, zf+.022), V((q*.7, 0, .7)), .020) for y in [lerp(y0+.25, y1-.15, i/(2*n)) for i in range(2*n+1)]]
        hi and h.tube([at(y0+.08, .06, zm-.01)]+[at(lerp(y0+.1, y1-.25, i/8), .065, zm-.01) for i in range(9)], .011, 5, 'rail')
def boot(c, g, A, x, T0, rc, y1, zt, zb, w, d, seed=0, mat='canvas'):
    """The canvas a slot was laced up with at sea: a loose pouch hanging from its lips, and inside it the gun's own belly of cloth, which lifts with the gun and keeps the two joined."""
    hi = not U.LOD; rnd = random.Random(seed); ph = [rnd.uniform(0, 2*pi) for _ in range(6)]; m, k = (16, 40) if hi else (5, 12); fz = A.toe[1]; VS, FS = [], []
    for j in range(m+1):
        t = j/m; z = lerp(zt, zb, t); W_, D_ = w*(1-.66*t**2.4), d*(1-t)**.62+.10; yb = A.fy(max(z, fz))+.004
        for i in range(k+1):
            a = pi*i/k; e = math.sin(a)*min(1, t*5)*(1-.5*t); f = (.045*math.sin(7*a+ph[0]+2.0*t)+.030*math.sin(12*a+ph[1]-3*t)+.018*math.sin(19*a+ph[2]+4*t))*e; VS.append(V((x+(W_+f*.6)*math.cos(a), yb+(D_+f)*math.sin(a)**.8 if 0 < i < k else yb, z-.44*math.sin(a)*(1-t)**1.5)))
    for j in range(m): FS += [(j*(k+1)+i, (j+1)*(k+1)+i, (j+1)*(k+1)+i+1, j*(k+1)+i+1) for i in range(k)]
    b = m*(k+1); FS.append(tuple(b+i for i in range(k, -1, -1))); n = len(VS); VS.append(V((x, A.fy(zt)+d*.42, zt-.34))); FS += [(i, i+1, n) for i in range(k)]+[(k, 0, n)]; c.add(VS, FS, mat)
    S_ = []; r = 9 if hi else 3; K = 20 if hi else 8; y0 = A.fy(T0.z)+.05; o = T0+X*x
    for j in range(r+1):
        t = j/r; y = lerp(y0, y1, t); R_ = rc+.035*(1-t); W2, D2 = lerp(w*.80, R_, t**1.3), lerp((zt-zb)*.40+(T0.z-zt), R_, t**.8); S_.append([V((x+(R_*math.cos(a) if math.sin(a) >= 0 else W2*math.cos(a)) if abs(math.cos(a)) < .999 else x+math.copysign((R_+W2)/2, math.cos(a)), y+(.10*math.sin(a) if math.sin(a) < 0 else 0), T0.z+(R_ if math.sin(a) >= 0 else D2)*math.sin(a)+(.018*math.sin(5*a+ph[3]+6*t)*(1-t) if hi else 0))) for a in [2*pi*i/K for i in range(K)]])
    loft(g, S_, mat); g.lathe([(rc-.05, y1-T0.y-.05), (rc+.020, y1-T0.y-.05), (rc+.026, y1-T0.y), (rc+.020, y1-T0.y+.05), (rc-.05, y1-T0.y+.05)], o, Y, U.sg(40), 'dark'); hi and [hexb(g, o+Y*(y1-T0.y+.02)+V((math.cos(a), 0, math.sin(a)))*(rc+.02), V((math.cos(a), 0, math.sin(a))), .014, .02, False) for a in [2*pi*i/10 for i in range(10)]]
