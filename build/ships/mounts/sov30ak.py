"""30 mm six-barrelled mounting, AK-630: shaped off two photographs (one from ahead aboard a Tarantul corvette, one on her quarter of a mounting ashore, by V. V. Kuzmin), its size off the published width of the house.
A round cowl, upright at its foot and rounded over, a hump up its middle that the gun's round-footed slot runs through, a grip rail half round it; it turns on a broad ribbed cone. The outside only."""
from smallguns import *
from sovturret import *
RB, ZC, HD = .62, .47, .30; SW = .108; YS = -.10; YT, ZT = .08, ZC+.30; L = 1.27
SPEC = dict(name='30 mm six-barrelled mounting, AK-630', category='Close-in battery', caliber_mm=30, bore_length_m=1.62, barrel_count=1, spacing=0, trunnion=(0, YT, ZT), muzzle=L, recoil=.013, elev=(-12, 88), traverse=(-180, 180),
            view=.85, centre=(0, .25, .55), ortho=5.2, side=(0, .2, .6), hero=(-3.6, 5.2, 1.7), hero2=(3.6, 5.2, 1.7), rear=(-4.0, -4.6, 3.0), show=14, check_elev=True, clear_r=0, gap=.004, mz=.9)
def height(x, y):
    "the cowl over its foot, at a point of its plan"
    r = min(1, math.hypot(x, y)/RB); d = HD*(1-r**4.2)**.36; s = lambda a, b, v: (lambda t: t*t*(3-2*t))(max(0, min(1, (v-a)/(b-a))))
    a = 1-s(.20, .37, abs(x)); f = 1-s(.40, .575, y) if y > .2 else lerp(.50, 1, s(-.50, .22, y))*s(-.60, -.30, y); return d+.265*a*f
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; N = 12 if hi else 8
    base.lathe([(.60, 0), (.915, 0), (.915, .02), (.895, .022), (.700, ZC-.03), (.60, ZC-.03)], (0, 0, 0), Z, sg(72)); base.lathe([(.60, ZC-.03), (.725, ZC-.03), (.725, ZC-.008), (.60, ZC-.008)], (0, 0, 0), Z, sg(72)); base.add([V((.60*math.cos(t), .60*math.sin(t), ZC-.01)) for t in [2*pi*i/24 for i in range(24)]], [tuple(range(24))], 'dark')
    for i in range(N):
        u = V((math.cos(2*pi*(i+.5)/N), math.sin(2*pi*(i+.5)/N), 0)); s = Z.cross(u); a, b = u*.897+Z*.02, u*.702+Z*(ZC-.03); base.plate([a, a+u*.040, b+u*.020, b-Z*.0], s, .016); w = V((math.cos(2*pi*i/N), math.sin(2*pi*i/N), 0)); base.tube([w*.893+Z*.03, w*.712+Z*(ZC-.05)], .010, kk)
    hi and bolts(base, (0, 0, .02), Z, .905, 36, .008, .008)
    # the cowl
    n = 15 if hi else 8; XSS = sorted({round(x, 5) for x in [e*SW for e in (-1, 1)]+[RB*math.sin(lerp(-pi/2, pi/2, i/(2*n)))*.999 for i in range(2*n+1)] if abs(abs(x)-SW) < 1e-4 or abs(abs(x)-SW) > .012}); m = 26 if hi else 14
    KM = lambda k: next(i for i in range(k+1) if -math.copysign(1-(1-abs(1-2*i/k))**2.4, 1-2*i/k)*RB > YS-.02)
    def col(x, y1=None, k=m):
        ym = math.sqrt(max(RB*RB-x*x, 1e-6)); q = lambda t: math.copysign(1-(1-abs(t))**2.4, t); ys = [-ym*q(lerp(1, -1, i/k)) for i in range(k+1)]; ys = ys if y1 is None else ys[:KM(k)]+[y1]; return [V((x, y, ZC+.03+(0 if abs(abs(y)-ym) < 1e-6 else height(x, y)))) for y in ys]
    L_ = [x for x in XSS if x <= -SW+1e-6]; R_ = [x for x in XSS if x >= SW-1e-6]; M_ = [x for x in XSS if abs(x) <= SW+1e-6]
    for xs, y1, k in ((L_, None, m), (R_, None, m), (M_, YS, m)):
        C = [col(x, y1, k) for x in xs]; k = len(C[0])-1; h.add([p for c_ in C for p in c_], [(i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1) for i in range(len(xs)-1) for j in range(k)], 'paint')
    for e in (-1, 1):
        P = [p for p in col(e*SW) if p.y >= YS-.02]; h.plate(P+[V((e*SW, P[0].y, ZC+.03))], X*-e, .010); h.tube([p for p in P if p.z > ZC+.03+.075+SW], .010, kk)
    ym = math.sqrt(RB*RB-SW*SW)+.002; U_ = [V((SW*math.cos(t), ym+.004, ZC+.03+.035+SW+SW*math.sin(t))) for t in [lerp(0, -pi, i/(14 if hi else 6)) for i in range(15 if hi else 7)]]; h.add([V((-SW, ym, ZC+.03)), V((SW, ym, ZC+.03))]+U_, [tuple(range(len(U_)+2))], 'paint'); h.tube(U_, .010, kk); h.add([V((e*SW, y, ZC+.05)) for y in (ym, YS) for e in (-1, 1)], [(0, 1, 3, 2)], 'bore'); h.add([V((-SW, YS, ZC+.05)), V((SW, YS, ZC+.05)), V((SW, YS, ZC+.03+height(SW, YS))), V((-SW, YS, ZC+.03+height(SW, YS)))], [(0, 1, 2, 3)], 'bore')
    h.lathe([(.55, ZC), (RB+.030, ZC), (RB+.030, ZC+.010), (RB+.006, ZC+.016), (RB+.006, ZC+.055), (RB-.004, ZC+.06), (.55, ZC+.06)], (0, 0, 0), Z, sg(80)); hi and bolts(h, (0, 0, ZC+.010), Z, RB+.018, 40, .006, .006)
    on = lambda x, y, o=0: V((x, y, ZC+.03+height(x, y)+o))
    for q in (-1, 1):
        zr = ZC+.155; arc = [V((q*(RB+.055)*math.sin(t), (RB+.055)*math.cos(t), zr)) for t in [lerp(.46, 2.30, i/(18 if hi else 8)) for i in range(19 if hi else 9)]]; w = lambda p: V((p.x, p.y, 0)).normalized()
        h.tube([arc[0]-w(arc[0])*.06]+arc+[arc[-1]-w(arc[-1])*.06], .0075, kk, 'dark'); [h.box((.032, .036, .060), F_(p-w(p)*.062, w(p), Z), 'paint', c=.004 if hi else 0) for p in (arc[0], arc[len(arc)//2], arc[-1])]
        for t in (.62, 1.75): u = V((q*math.sin(t), math.cos(t), 0)); F = F_(u*(RB-.004)+Z*(ZC+.095), u, Z); h.box((.10, .060, .010), F, c=0); hi and [hexb(h, F @ V((a, b, .010)), u, .005, .004, False) for a in (-.042, .042) for b in (-.022, .022)]
        h.tube([on(q*.30, y, .002) for y in [lerp(-.50, -.02, i/10) for i in range(11)]], .004, 3, 'dark'); h.tube([on(x, -.20, .002) for x in [lerp(q*SW, q*.50, i/10) for i in range(11)]], .004, 3, 'dark')
        h.lathe([(0, 0), (.014, 0), (.014, .010), (0, .012)], on(q*.20, .12, -.002), Z, 10)
    F = F_(on(0, -.30, .002), V((0, on(0, -.24).z-on(0, -.36).z, .12)).normalized()*-1 if False else V((0, -(on(0, -.24).z-on(0, -.36).z), .12)).normalized(), Y); h.box((.15, .16, .010), F, c=0); hi and [hexb(h, F @ V((x, y, .010)), F.to_3x3() @ Z, .006, .005, False) for x in (-.06, 0, .06) for y in (-.065, .065)]
    # --- what lifts: the cradle and the six barrels within their jacket
    g.lathe([(0, -.16), (.080, -.16), (.085, -.12), (.085, .30), (.080, .32), (0, .32)], T0, Y, sg(28)); g.lathe([(0, -SW+.006), (.055, -SW+.006), (.055, SW-.006), (0, SW-.006)], T0, X, sg(18))
    b = Part('Barrel_Recoil_L', T0); b.lathe([(.05, .30), (.080, .30), (.080, .55), (.084, .555), (.084, .585), (.078, .59), (.076, L-.06), (.079, L-.055), (.079, L-.006), (.074, L), (.026, L), (.026, L-.03), (0, L-.03)], T0, Y, sg(36), 'gun')
    for i in range(6): t = 2*pi*i/6+pi/6; o = T0+V((.050*math.cos(t), 0, .050*math.sin(t))); b.lathe([(.022, L-.002), (.022, L+.006), (.0165, L+.007), (.0165, L-.01)], o, Y, sg(18), 'gun'); b.lathe([(.0165, L+.005), (.0165, L-.06), (0, L-.06)], o, Y, sg(14), 'bore')
    b.lathe([(0, L-.02), (.014, L-.02), (.014, L+.004), (0, L+.006)], T0, Y, 6, 'gun')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.3, L-.005))
