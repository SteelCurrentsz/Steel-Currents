"""305 mm/52 triple turret, MK-3-12, of the Gangut class, traced off photographs of the Sevastopol (then the Parizhskaya Kommuna): her fore turret from right ahead, the same from the bridge above, and her after turret from off its beam. Three cameras and one house fitted together
(trace/so305.py): the broad face laid far back, its corners and the whole of the flanks one bent sweep, the roof that climbs aft, three long bags of white canvas drawn out along the guns, the ladder between two of them, the folded derrick, the long hoods in a row behind the roof's edge. The guns' pitch, lift and recoil are published figures. The outside only."""
from itturret import *
from sovturret import *
GX = (-2.28, 0, 2.28); L = 11.98
SPEC = dict(name='305 mm/52 triple turret, MK-3-12 (Gangut class)', category='Main battery', caliber_mm=305, bore_length_m=15.24, barrel_count=3, spacing=2.28, trunnion=(0, 2.87, 1.38), muzzle=L, recoil=1.27, elev=(-5, 40), traverse=(-150, 150),
            view=3.45, centre=(-.3, 3.4, 1.9), ortho=33, side=(0, 2.0, 1.4), hero=(-7.4, 9.2, 4.2), hero2=(7.0, 9.4, 4.6), rear=(-6.4, -8.6, 5.2), show=12, clear_r=0, gap=.02, mz=2.9)
Z0 = .49; zr = lambda y: 2.58+.135*(4.13-y)
# foot (x, y), roof's edge (x, y): from the stern round to the corner of the face
S_ = (((1.10, -6.42), (.90, -5.66)), ((2.15, -6.22), (1.80, -5.46)), ((3.15, -5.72), (2.62, -4.98)), ((3.95, -4.82), (3.28, -4.18)), ((4.58, -3.30), (3.80, -2.86)), ((5.00, -1.45), (4.16, -1.28)), ((5.15, .35), (4.28, .30)), ((4.93, 2.00), (4.19, 1.55)), ((4.50, 3.45), (4.02, 2.55)), ((4.13, 4.70), (3.78, 3.35)), ((3.90, 5.48), (3.52, 3.82)))
def finer(S, n=2):
    """The same sweep with points between, so that it bends without corners."""
    O = []; c = lambda a, b, c_, d, t: .5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3)
    for i in range(len(S)-1):
        for j in range(n): O.append(tuple(tuple(c(S[max(0, i-1)][k][e], S[i][k][e], S[i+1][k][e], S[min(len(S)-1, i+2)][k][e], j/n) for e in (0, 1)) for k in (0, 1)))
    return O+[S[-1]]
t0 = (1.4-Z0)/(2.58-Z0)
A = Raked([(f[1], Z0, f[0], 1.4, r[0], zr(r[1]), r[1]-f[1]) for f, r in finer(S_)], (5.96, Z0, 3.52), (lerp(3.52, 3.10, t0), 1.4), (4.13, 2.58, 3.10), GX, .62, .74, .66, kn=1.0); A.mid = 9
def periscope(h, x, y, hi):
    """The long low hood on its plate, its brow forward."""
    n = A.rn(y); F = lambda a, b, c: A.top(x+a, y+b)+n*c; h.box((.74, 1.50, .035), F_(A.top(x, y), n, Y), c=.012 if hi else 0); w = .27; rows = []
    for b, t, v in ((-.66, .05, .9), (-.60, .17, .97), (-.10, .23, 1), (-.02, .31, 1), (.50, .36, 1), (.62, .34, .98)):
        k = 7 if hi else 3; rows.append([F(w*v, b, .02)]+[F(w*v*math.cos(a), b, t*.55+t*.45*math.sin(a)) for a in [pi*i/k for i in range(k+1)]]+[F(-w*v, b, .02)])
    loft(h, rows); G = F_(F(0, .622, .19), Y, Z); h.box((.40, .15, .012), G, 'bore', c=0); h.box((.34, .10, .014), G, 'glass', c=0); hi and h.box((.50, .13, .020), F_(F(0, .66, .345), n, Y), c=.006); hi and bolts_(h, [F(a*.33, b, .035) for a in (-1, 1) for b in (-.62, -.3, 0, .3, .62)], n)
def bolts_(h, P, n): [hexb(h, p, n, .020, .016, False) for p in P]
def bag(c, x, hi, seed, s1=3.50, r1=.365):
    """One gun's canvas: laced round its port on the face and over the roof's edge, drawn out in long folds to the gun."""
    T0 = V(SPEC['trunnion'])+X*x; k, n = (110, 40) if hi else (22, 6); O = A.slot(x, .66); n0 = len(O); rnd = random.Random(seed*7+1); ph = [rnd.uniform(0, 6) for _ in range(7)]
    lo = min(range(n0), key=lambda i: O[i].z+abs(O[i].x-x)*.01); hi_ = min(range(n0), key=lambda i: O[i].y+abs(O[i].x-x)*.01)
    def walk(i0, i1, d):
        P = [O[i0]]; i = i0
        while i != i1: i = (i+d) % n0; P.append(O[i])
        return P
    a, b = walk(lo, hi_, 1), walk(lo, hi_, -1); R_, L_ = (a, b) if sum(p.x for p in a) > sum(p.x for p in b) else (b, a)
    def along(P, t):
        D = [0]; [D.append(D[-1]+(P[i+1]-P[i]).length) for i in range(len(P)-1)]; u = t*D[-1]; i = max(0, min(len(P)-2, next((i-1 for i in range(1, len(D)) if D[i] >= u), len(P)-2))); return P[i].lerp(P[i+1], (u-D[i])/max(1e-9, D[i+1]-D[i]))
    vs, rim = [], []; cut = .50; cap = 9 if hi else 3; M0 = None; rows = [(j/n*cut, 0) for j in range(n+1)]+[(cut, i/cap) for i in range(1, cap+1)]
    def point(u, q, a, t):
        E = along(R_ if q > 0 else L_, u); E = E+(A.nf if E.z < 2.57 else A.nr)*.028; R = T0+V((r1*math.cos(a), s1, r1*math.sin(a))); sa = math.sin(a); dn = max(0, -sa); b_ = min(1, math.sin(pi*t)*1.1)
        C = T0+V((.50*math.cos(a), 2.55, .52*sa-.16*dn)); p = E*(1-t)**2+C*2*t*(1-t)+R*t*t                                           # leaves the face's rim, sags a little, runs out along the gun
        fo = .030*math.sin(6*a+ph[0]+2*t)+.020*math.sin(13*a+ph[1]-3*t)+.045*(abs(math.sin(4.5*a+ph[2]+.9*math.sin(2*a+ph[3])))-.64)*(.35+.9*dn)+.014*math.sin(10*t*pi+3*a+ph[4])*dn; return E, p+V((math.cos(a), 0, sa))*fo*b_**.7*(1 if hi else .5)
    for t, e in rows:
        for i in range(k):
            f = i/k; q = 1 if f < .5 else -1; u = 2*f if f < .5 else 2-2*f; a = -pi/2+q*pi*u; E, p = point(u, q, a, t); t == 0 and rim.append(E)
            if e: o = T0+V((0, 2.90, .03)); w = e*pi/2; p = o+(p-o)*math.cos(w)+Y*(.16*math.sin(w)-(p.y-o.y)*0)
            vs.append(p)
    m_ = len(rows)-1; c.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m_) for i in range(k)], 'cover'); c.tube(rim[::2], .026, 6 if hi else 3, 'cover', closed=True)
def drawn(g, x, hi, seed, s1=3.52, r1=.352):
    """The fore part of the bag, which goes up and down with the gun: it comes out of the slack by the face and is lashed to the gun."""
    T0 = V(SPEC['trunnion'])+X*x; k, n = (90, 34) if hi else (20, 6); rnd = random.Random(seed*3+2); ph = [rnd.uniform(0, 6) for _ in range(6)]; R = ((2.05, .46), (2.35, .535), (2.65, .580), (2.90, .555), (3.15, .475), (3.38, .395), (s1, r1+.012)); vs = []
    for j in range(n+1):
        s = lerp(2.05, s1, j/n); i = next(i for i in range(len(R)-1) if R[i+1][0] >= s-1e-9); (a0, b0), (a1, b1) = R[i], R[i+1]; t = (s-a0)/(a1-a0); t = t*t*(3-2*t)*.5+t*.5; r = lerp(b0, b1, t); w = math.sin(pi*min(1, max(0, (s1-s)/1.47)))**.6 if s < s1 else 0
        for i in range(k): a = 2*pi*i/k; dn = max(0, -math.sin(a)); f = .016*math.sin(5*a+ph[0]+2.2*s)+.012*math.sin(11*a+ph[1]-2*s)+.026*(abs(math.sin(6.5*a+ph[2]+1.3*s+.5*math.sin(3*a+ph[3])))-.64)+.050*dn; rr_ = r+f*w; b_ = min(rr_, .368+.01*f); u_ = min(1, max(0, (3.26-s)/.20))*min(1, dn*2.4); rr_ = lerp(rr_, b_, u_); vs.append(T0+V((rr_*math.cos(a), s, rr_*math.sin(a))))
    g.add(vs+[T0+V((.25*math.cos(2*pi*i/k), e, .25*math.sin(2*pi*i/k))) for e in (2.05, s1+.03) for i in range(k)], [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(n) for i in range(k)]+[(n*k+i, n*k+(i+1) % k, (n+2)*k+(i+1) % k, (n+2)*k+i) for i in range(k)]+[((n+1)*k+i, (n+1)*k+(i+1) % k, (i+1) % k, i) for i in range(k)], 'cover')
    hi and [g.lathe([(r1-.02, s-.022), (r1+.030, s-.015), (r1+.030, s+.015), (r1-.02, s+.022)], T0, Y, 36, 'canvas') for s in (s1-.10, s1-.04)]
def more(h, A, hi):
    k = 7 if hi else 3; nf = A.nf
    ladderface(h, A, 1.09, .56, 2.52, w=.42)
    if hi:
        for z in [lerp(.66, 2.46, i/8) for i in range(9)]: h.box((.44, .16, .020), F_(A.face(1.09, z)+nf*.10, Z, Y), c=0)                       # its flat treads
    P = [A.face(x, z)+nf*o for x, z, o in ((-.78, 2.13, .03), (-1.34, 2.42, .10), (-1.60, 2.05, .03))]; h.tube(P, .024, k, 'rail'); h.tube([A.face(-1.34, 2.44)+nf*.10, A.face(-1.14, 1.20)+nf*.08], .036, k, 'rail'); h.tube([A.face(-1.06, 2.30)+nf*.05, A.face(-1.30, 2.05)+nf*.09, A.face(-1.50, 2.22)+nf*.05], .016, k, 'rail'); [h.box((.16, .12, .07), F_(A.face(*a), nf, Z), c=.015 if hi else 0) for a in ((-.78, 2.11), (-1.60, 2.03), (-1.14, 1.17))]   # the derrick folded against the face
    for x in (3.43, 1.15, -1.13, -3.41): periscope(h, x, 2.02, hi)
    for x, y, w, l, t in ((1.48, 3.55, .48, .42, .44), (.62, 3.60, .40, .36, .30), (-1.02, 3.62, .34, .40, .36)): F = F_(A.top(x, y), A.rn(y), Y); h.box((w, l, t), F, c=.03 if hi else 0); hi and h.box((w+.04, l+.04, .03), F @ Matrix.Translation(V((0, 0, t-.02))), c=.008)   # the lockers behind the roof's edge
    F = F_(A.top(-1.02, 3.82)+Z*.20, Y, Z); h.box((.20, .17, .012), F, 'bore', c=0); h.lathe([(0, -.36), (.13, -.36), (.145, -.33), (.145, .33), (.13, .36), (0, .36)], A.top(-1.66, 3.62)+Z*.17, X, U.sg(22)); [h.box((.06, .22, .12), F_(A.top(-1.66+e, 3.62), Z, Y), c=0) for e in (-.24, .24)]
    F = F_(A.top(-2.27, 1.75), A.rn(1), Y); h.box((1.05, .72, .50), F, c=.03 if hi else 0); h.box((1.09, .76, .035), F @ Matrix.Translation(V((0, 0, .48))), c=.01 if hi else 0); [h.box((.10, .05, .09), F @ Matrix.Translation(V((e, .37, .41))), c=0) for e in (-.35, .35)]          # the big locker on the roof
    for q in (-1, 1):
        E = [(lambda a: a[0]+a[1]*.045)(A.at(q, y, 1.94)) for y in [lerp(-.2, 3.1, i/12) for i in range(13)]]; h.tube(E, .035, k, 'rail'); hi and [h.tube([p-A.at(q, p.y, 1.9)[1]*.05, p], .018, 5, 'rail', cap=False) for p in E[::3]]           # the rail under the roof's edge
        for y in (-3.95, -4.55):                                                # the ladders on the after flank
            (a, n), (b, _) = A.at(q, y, .06), A.at(q, y-.0, 1.96); u = (b-a).normalized(); s = n.cross(u).normalized(); w = .17; [h.tube([a+s*e*w, a+s*e*w+n*.11+u*.05, b+s*e*w+n*.11-u*.05, b+s*e*w], .018, k, 'rail') for e in (-1, 1)]; hi and [h.tube([p-s*w, p+s*w], .012, 5, 'rail', cap=False) for p in resample([a+n*.11, b+n*.11], .30)[1:-1]]
        (p, n) = A.at(q, -4.25, 1.20); s = Z.cross(n); G = F_(p+n*.42, Z, s); h.box((.80, 1.15, .035), G, c=.01 if hi else 0); [h.tube([p+s*e*.45+n*.80, p+s*e*.45-Z*.55+n*.02], .022, k, 'rail') for e in (-1, 1)]; R = [p+n*.02+s*.55+Z*.5, p+n*.80+s*.55+Z*.5, p+n*.80-s*.55+Z*.5, p+n*.02-s*.55+Z*.5]; h.tube(R, .014, k, 'rail'); hi and [h.tube([r-Z*.5, r], .014, 5, 'rail') for r in R[1:3]]      # the little platform between them
        (p, n) = A.at(q, 1.9, 1.42); h.tube([p, p+n*.20+Z*.02], .022, k, 'rail'); o = p+n*.26; h.lathe([(0, -.15), (.09, -.13), (.14, -.05), (.15, .03), (.17, .05), (.17, .08), (.08, .11), (0, .12)], o, Z, U.sg(22)); h.tube([p+Z*.20, o+n*.14+Z*.16], .014, k, 'rail')       # the lamp on its arm
    (p, n) = A.at(1, 2.6, 1.72); (b, _) = A.at(1, 2.6, 1.15); t = p+n*.95+Z*.10; h.tube([p, t], .022, k, 'rail'); h.tube([b, t], .024, k, 'rail'); hi and h.tube([t+V((.035*math.sin(a), 0, -.05-.035*math.cos(a))) for a in [pi*i/5 for i in range(9)]], .010, 5, 'rail')   # the davit on her starboard side
    for v in (.10,): 
        for q in (-1, 1): studs(h, [A.at(q, y_, v)[0] for y_ in [lerp(-5.4, 5.0, i/30) for i in range(31)]], lambda p, v=v: A.at(q, p.y, v)[1], .42, .020)
    studs(h, [A.face(x, .62) for x in (-3.35, 3.35)], nf, .42, .020)
    for x, y in ((2.2, -1.9), (-2.2, -1.9)): hatch(h, A.top(x, y), .86, .86, A.rn(y))
    for x, y, r in ((0, -.6, .20), (2.5, .1, .17), (-2.9, .1, .17)): cowl(h, A.top(x, y), r, r*1.3)
    for x, y in ((2.6, -3.9), (-2.6, -3.9), (3.4, .5), (-3.4, .5)): eye(h, A.top(x, y), A.rn(y), Y, .07)
    n = V((0, -1, .36)).normalized(); F = F_(V((0, -6.42+(1.30-Z0)*.76/3.2, 1.55)), V((0, -1, .24)).normalized(), Z); h.box((.96, 1.55, .05), F, c=.03 if hi else 0); h.box((.80, 1.38, .09), F, c=.03 if hi else 0); grab(h, F @ Matrix.Translation(V((.28, 0, .09))) @ Matrix.Rotation(pi/2, 4, 'Z'), .28, .07, .013)
def build():
    r = [(.33, .5), (.400, .6), (.400, 2.0), (.335, 2.1), (.325, 3.6), (.298, 6.90), (.280, 6.96), (.222, L-.60), (.220, L-.36), (.246, L-.24), (.246, L-.05), (.238, L)]
    W_ = german(SPEC, A, GX, r, .1525, ((6.93, .292, .07, .008), (L-.145, .244, .15, .007)),
        dict(ring=(4.72, .44), lip=1.6, cuff=(1.62, 1.95, .39), drum=(1.30, -30, 70), ease=.045, curtain='canvas', band=.05, bandw=.12, pitch=.30, knee=False, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=(), seams=(.55, -2.9), ribs=(), cross=(), roofrail=(), domes=(), more=more))
    part = lambda n: next(p for p in W_['parts'] if p.name == n); c, g = part('BlastBag'), part('Elev_Group')
    for i, x in enumerate(GX): bag(c, x, not U.LOD, i+3); drawn(g, x, not U.LOD, i+2)
    return W_
