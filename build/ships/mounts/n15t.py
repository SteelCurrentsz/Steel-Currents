"""150 mm/50 twin turret, Bofors number 9, of De Ruyter: off five photographs, one of the turret at the builders' in 1934 (the one flat face laid well back, the two square-footed slots cut up through its top edge, the curved shields that lift in them, the little windows with their lids folded out on arms and the cups below), one from ahead on her deck, two firing, one from beside of a man cleaning the guns (the riveted flank: plates lapped in upright lines, a double row along the face, the roof that climbs to a ridge and falls away behind). Bore and lift are published figures, the rest scaled from those. The outside only."""
from itturret import *
from flatturret import louvres
T0 = V((0, .82, 1.66)); L = 6.75; GX = (-.71, .71); R = 2.02
SPEC = dict(name='150 mm/50 twin turret, Bofors number 9 (De Ruyter)', category='Main battery', caliber_mm=150, bore_length_m=7.455, barrel_count=2, spacing=1.42, trunnion=tuple(T0), muzzle=L, recoil=.45, elev=(-15, 60), traverse=(-150, 150),
            view=2.2, centre=(0, 1.3, 1.7), ortho=18, side=(0, 1.4, 1.5), hero=(-6.2, 7.6, 3.0), hero2=(5.9, 7.4, 3.3), rear=(-5.0, -7.0, 3.9), show=12, check_elev=True, clear_r=0, gap=.010, mz=1.9)
class Square(Shell):
    "a shell whose slots have square ends, their corners just eased"
    def slot(s, g, w=None, out=0):
        w = w or s.w; k = 12 if not U.LOD else 5; T = V((0, s.topp[0], s.topp[1])); z0 = s.low; c = V((g, s.fy(z0), z0))+s.uf*s.w; d = T+s.ur*(s.high-s.w)+X*g; e = lambda t: math.copysign(abs(t)**.22, t) if abs(t) > 1e-9 else 0
        return [V((g+w, T.y, T.z))]+[c+X*w*e(math.cos(a))+s.uf*w*e(math.sin(a)) for a in [-pi*i/k for i in range(k+1)]]+[V((g-w, T.y, T.z))]+[d+X*w*e(math.cos(a))+s.ur*w*e(math.sin(a)) for a in [pi-pi*i/k for i in range(k+1)]]
def shell(O, toe, top, GX, w, low, high, crest, rear):
    "as walls(), its flanks leaning in a little. O: (y, half width at the foot, at the roof)"
    yr = O[0][0]; rz = lambda y: lerp(crest[1], top[1], (y-crest[0])/(top[0]-crest[0])) if y > crest[0] else lerp(rear, crest[1], (y-yr)/(crest[0]-yr)); return Square([(y, toe[1], x, rz(y)-.03, r+.03, rz(y)) for y, x, r in O], toe, (top[2]+.03, top[1]-.03), top, GX, w, low, high)
A = shell([(-2.62, 1.42, 1.34), (-2.50, 1.62, 1.52), (-.98, 2.06, 1.90), (.62, 2.10, 1.88)], (2.36, .30, 2.08), (1.36, 2.46, 1.84), GX, .37, 1.10, .70, (-.98, 2.64), 2.42)
def pit(h, A, x, yb, zt, zb):
    "the dark seen through a slot: two sides, a sill that drops away behind the face, a back, an end over the roof"
    w = A.w+.004; yf = A.face(0, A.low).y; ys = A.topp[0]-A.high; zs = A.top(0, ys).z; S_ = [(yf-.06, A.low+.0), (yf-.14, A.low), (yf-.16, zb), (yb, zb), (yb, zt), (ys-.02, zt), (ys+.0, zs-.05), (A.topp[0]-.03, A.topp[1]-.05)]
    [h.plate([V((x+e*(w+.005), a, b)) for a, b in S_], X*e, .008, 'dark') for e in (-1, 1)]; vs = [V((x+e*w, a, b)) for a, b in S_[:7] for e in (-1, 1)]; h.add(vs, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(6)], 'dark')
def turret(S, A, GX, R, L, dr=.975, back=False, eyes=1.33, k=1.0, face0=1.36):
    hi = not U.LOD; sg = U.sg; kk = 7 if hi else 3; T0 = V(S['trunnion']); TY, TZ = T0.y, T0.z; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; cb = .012 if hi else 0; zf = A.toe[1]
    # the barbette's head with its big rivets, the ring that turns on it on pale pads
    base.lathe([(R-.5, 0), (R+.05, 0), (R+.05, .03), (R, .04), (R, .175), (R-.05, .185), (R-.5, .185)], (0, 0, 0), Z, sg(96)); hi and [base.rivets([V((R*math.cos(a), R*math.sin(a), z)) for a in [2*pi*(i+o)/92 for i in range(93)]], lambda p: V((p.x, p.y, 0)).normalized(), .17, .018) for z, o in ((.075, 0), (.135, .5))]
    hi and [base.box((.12, .06, .025), F_(V(((R-.10)*math.cos(a), (R-.10)*math.sin(a), .185)), Z, V((-math.sin(a), math.cos(a), 0))), 'gun', c=0) for a in [2*pi*i/24 for i in range(24)]]
    h.lathe([(0, .218), (R-.12, .218), (R-.12, zf-.004), (0, zf-.004)], (0, 0, 0), Z, sg(96), 'dark'); P_ = [(p.x, p.y) for p in A.F]; h.plate([V((x*.99, y*.99, zf+.012)) for x, y in P_+[(-x, y) for x, y in P_[::-1]]], Z, .03)
    A.solid(h, .014); FX = lambda x, z: A.face(x, z); ft = A.topp[1]; rr = lambda a, b, n, s=.135, r=.022: hi and h.rivets([a, b], n, s, r)
    # the face: one thick plate; its edges, the joint down the middle, the slots' lips
    for q in (-1, 1): seam(h, A.face(q*.14*k, zf+.03), A.face(q*.10*k, ft-.05), A.nf, .007) if len(GX) > 1 else None
    for x in GX:
        O = A.slot(x, A.w+.018); n = len(O)//2+1; h.tube([p+(A.nf if i < n else A.nr)*.002 for i, p in enumerate(O)], .016, kk, closed=True); pit(h, A, x, TY-.86, A.top(0, TY-.80).z-.14, TZ-dr-.06)
        shutter(g, V((0, TY, TZ)), x, dr, A.w-.036, -88, 31, 'gun'); o = T0+X*x
        g.lathe([(0, dr-.02), (.285, dr-.02), (.285, dr+.03), (.262, dr+.05), (0, dr+.05)], o, Y, sg(40), 'gun'); hi and bolts(g, o+Y*(dr+.045), Y, .250, 14, .011, .009)
        r = [(.20, dr+.02), (.232, dr+.03), (.232, 2.45), (.240, 2.46), (.240, 2.52), (.228, 2.53), (.214, 3.85), (.220, 3.86), (.220, 3.93), (.200, 3.94), (.172, L-.25), (.168, L-.02), (.160, L)]
        bars.append(gun('Barrel_Recoil_'+('LR' if len(GX) > 1 else 'C')[len(bars)], o, r, .075, lip=.014))
    for q in (-1, 1):
        # the window by the gun, its lid folded out on an arm, the cup under it
        F = F_(A.face(q*eyes, 1.60), A.nf, Z); h.box((.27, .36, .020), F, c=cb); h.box((.20, .28, .006), F @ Matrix.Translation(V((0, 0, .020))), 'bore'); hi and h.lathe([(0, .024), (.045, .024), (.045, .060), (0, .060)], F @ V((.03, -.05, 0)), A.nf, 16, 'dark'); s = -q                          # the frame's own x runs to port
        f = lambda a, b, c: F @ V((s*a, b, c)); G_ = F_(f(.335, .05, .10), (F.to_3x3() @ V((s*-.25, 0, 1))).normalized(), Z); h.box((.28, .40, .035), G_, c=.03 if hi else 0); h.tube([G_ @ V((a*.12, b*.18, .038)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .009, kk, closed=True); h.tube([f(.17, -.12, .02), f(.17, -.12, .09), f(.17, .18, .09)], .020, sg(10)); h.bar([f(.17, .05, .09), f(.24, .05, .10)], A.nf, .07, .025); h.lathe([(0, -.05), (.050, -.05), (.060, .0), (.060, .05), (.03, .06), (0, .06)], f(.16, -.25, .07), Z, sg(16))
        # the flank: rivets down every joint and round every edge, the double row that runs with the face
        K_ = [V((q*p.x, p.y, p.z)) for p in A.K]; F0 = [V((q*p.x, p.y, p.z)) for p in A.F]; m = len(F0)
        for i in range(1, m-2):
            a, b = F0[i], K_[i]; n0 = (F0[i]-F0[i-1]).cross(K_[i]-F0[i]); n1 = (F0[i+1]-F0[i]).cross(K_[i]-F0[i]); n0, n1 = [(n if n.x*q > 0 or abs(n.x) < 1e-6 else -n).normalized() for n in (n0, n1)]; d0, d1 = (F0[i-1]-F0[i]).normalized()*.05, (F0[i+1]-F0[i]).normalized()*.05; i > 0 and rr(a+d1+Z*.06, b+d1-Z*.05, n1); i > 1 and rr(a+d0+Z*.06, b+d0-Z*.05, n0)
        i = m-2; a0, a1, b1, b0 = F0[i], F0[i+1], K_[i+1], K_[i]; n = (a1-a0).cross(b0-a0).normalized(); n = n if n.x*q > 0 else -n; e = (b1-a1).normalized(); w_ = n.cross(e); w_ = w_ if w_.y < 0 else -w_
        up_ = lambda t, o: a1+w_*t+e*((zf+o-(a1+w_*t).z)/e.z); dn_ = lambda t, o: b1+w_*t+e*((b1.z-o-(b1+w_*t).z)/e.z); [rr(up_(t, .07), dn_(t, .07), n) for t in (.06, .30, .40)]; h.bar([up_(.35, .05)+n*.002, dn_(.35, .05)+n*.002], n, .20, .010); rr(a0+(a1-a0)*.04+Z*.05, a1+(a0-a1)*.04+Z*.05, n); rr(b0+(b1-b0)*.04-Z*.05, b1+(b0-b1)*.04-Z*.05, n)
        for i in range(1, m-2): a0, a1, b0, b1 = F0[i], F0[i+1], K_[i], K_[i+1]; n = (a1-a0).cross(b0-a0).normalized(); n = n if n.x*q > 0 else -n; i > 0 and rr(a0.lerp(a1, .05)+Z*.05, a0.lerp(a1, .95)+Z*.05, n); rr(b0.lerp(b1, .05)-Z*.05, b0.lerp(b1, .95)-Z*.05, n)
        for y in (-.35*k, .1*k): rr(A.at(q, y, .05)[0], A.at(q, y, .95)[0], A.at(q, y, .5)[1], .135) if y > 0 else None
        # the door with its round head, steps up to the roof, a grab rail
        y = -1.72*k; p, n = A.at(q, y, .44); D = F_(p, n, Z); O = [(.27*math.cos(t), .50+.20*math.sin(t)) for t in [pi*i/(12 if hi else 5) for i in range((12 if hi else 5)+1)]]+[(-.27, -.62), (.27, -.62)]; h.plate([D @ V((a, b, .010)) for a, b in O], n, .022); h.tube([D @ V((a, b, .022)) for a, b in O], .016, kk, closed=True); [h.box((.06, .12, .035), D @ Matrix.Translation(V((.27, b, .012))), c=.005 if hi else 0) for b in (-.40, .40)]; h.tube([D @ V((-.17, -.03, .02)), D @ V((-.17, -.03, .07)), D @ V((-.17, .13, .07))], .012, kk, 'rail')
        [grab(h, F_(A.at(q, -1.16*k, v)[0], A.at(q, -1.16*k, v)[1], Z), .32, .10, .014) for v in ((.14, .30, .46, .62, .78, .92) if hi else (.14, .46, .78))]; Q = [A.at(q, y, .88) for y in (.55*k, -.55*k)]; h.tube([Q[0][0], Q[0][0]+Q[0][1]*.08, Q[1][0]+Q[1][1]*.08, Q[1][0]], .014, kk, 'rail')
        # the roof: rivets along its edges, lids, a hood, lifting eyes
        for y0, y1 in ((A.topp[0]-.05, -.90), (-1.05, A.YR+.20)): rr(A.top(q*(A.half(y0)-.07), y0), A.top(q*(A.half(y1)-.07), y1), A.rn((y0+y1)/2)); xe = A.half(-1.5)*.52
        (len(GX) > 1 or q > 0) and hatch(h, A.top(q*xe*(len(GX) > 1), -1.55*k), .62, .62 if len(GX) > 1 else .46, A.rn(-1.5)); cowl(h, A.top(q*(A.half(-.55)-.42), -.50), .15, .24); [eye(h, A.top(q*(A.half(y)-.20), y), A.rn(y), Y, .055) for y in (.85, A.YR+.30)]
    for y in (-.98,): a, b = A.top(-A.half(y)+.05, y), A.top(A.half(y)-.05, y); h.bar([a+Z*.006, b+Z*.006], Z, .11, .012); hi and [h.rivets([a+Y*e+Z*(.008), b+Y*e+Z*.004], Z, .135, .018) for e in (-.08, .08)]
    y = A.topp[0]-.05; s = [(-A.topp[2]+.05, GX[0]-A.w-.06), (GX[-1]+A.w+.06, A.topp[2]-.05)]+([(GX[0]+A.w+.06, GX[1]-A.w-.06)] if len(GX) > 1 else []); [rr(A.top(a, y), A.top(b, y), A.rn(.5)) for a, b in s]
    periscope(h, A.top(0, -.30), .13, .34); [periscope(h, A.top(e*.30, -.62), .07, .22) for e in (-1, 1)]; zr = A.R[0].z
    if back:                                                          # a shield open behind, its canvas drawn across
        w = A.F[0].x-.09; z0, z1 = zf+.05, zr-.16; O = [(-w, z0), (w, z0), (w, z1), (-w, z1)]; h.tube([V((a, A.YR-.006, b)) for a, b in O], .024, kk, closed=True); m = 72 if hi else 24; wv = lambda i, t: A.YR-.030-.022*math.sin(i*2*pi/6.0+.7*math.sin(i*.37))*(.35+.65*t)
        rows = [[V((lerp(-w+.01, w-.01, i/m), wv(i, t), lerp(z1-.02, z0+.02, t))) for i in range(m+1)] for t in (0, .33, .67, 1)]; vs = [p for r_ in rows for p in r_]; n = m+1; h.add(vs, [(j*n+i, j*n+i+1, j*n+n+i+1, j*n+n+i) for j in range(3) for i in range(m)], 'canvas'); h.tube([V((-w, A.YR-.06, z1+.02)), V((w, A.YR-.06, z1+.02))], .018, kk, 'rail')
    else: louvres(h, V((-.72, A.YR-.002, 1.95)), -Y, .56, .34); louvres(h, V((.72, A.YR-.002, 1.95)), -Y, .56, .34); D = F_(V((0, A.YR, 1.20)), -Y, Z); h.box((.72, 1.30, .03), D, c=.03 if hi else 0); h.box((.60, 1.18, .03), D @ Matrix.Translation(V((0, 0, .03))), c=.03 if hi else 0); hi and [hexb(h, D @ V((a*.33, b*.28, .03)), -Y, .015, .018, False) for a in (-1, 1) for b in (-2, -1, 0, 1, 2)]; rr(V((-1.25, A.YR, zf+.06)), V((-.5, A.YR, zf+.06)), -Y); rr(V((.5, A.YR, zf+.06)), V((1.25, A.YR, zf+.06)), -Y); rr(V((-1.25, A.YR, zr-.08)), V((1.25, A.YR, zr-.08)), -Y)
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.6, L-.02))
def build(): return turret(SPEC, A, GX, R, L)
