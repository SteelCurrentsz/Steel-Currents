"""6-inch/47 triple turrets of the Cleveland and the Brooklyn classes: the outside sizes off the sheets in the Navy's mount catalogue; the Cleveland's roof, canvases and hoods off two photographs of the
Oklahoma City's in 1963 and 1972, the Brooklyn's back, ladder, rack and rangefinder off one of the Savannah's in September 1943 and one of the O'Higgins's turret ashore in Chile. The outside only."""
from cruiserkit import *
from usold import soft
GX = (-1.37, 0, 1.37); L = 6.40
SPEC = dict(name='6-inch/47 triple (Cleveland class)', category='Main battery', caliber_mm=152, bore_length_m=7.16, barrel_count=3, spacing=1.37, trunnion=(0, 1.067, 1.517), muzzle=L, recoil=.53, elev=(-2, 50), traverse=(-150, 150),
            view=2.25, centre=(-.1, 2.1, 1.7), ortho=19, side=(0, 1.1, 1.2), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.02, mz=2.1)
class Round(Hull):
    """A flank rolled to a curve above as well as below, a level roof."""
    def __init__(s, *a, bow=.42, **k): super().__init__(*a, **k); f, e = s.f, s.e; c = (2*max(f[0], e[0])*1.0-.5*(f[0]+e[0])+bow, .5*(f[1]+e[1])+.35); s.head = lambda t: tuple((1-t)**2*f[i]+2*t*(1-t)*c[i]+t*t*e[i] for i in (0, 1))
    def w(s, y):
        if y <= s.e[1]: return lerp(s.e[0], s.r[0], (s.e[1]-y)/(s.e[1]-s.r[1]))
        a, b = 0, 1
        for _ in range(24): m = (a+b)/2; a, b = (m, b) if s.head(m)[1] > y else (a, m)
        return s.head((a+b)/2)[0]
W = Round((2.32, 2.718), (3.16, .95), (3.16, -.95), (2.50, -5.06), (2.38, 1.455), (2.98, -.95), (2.48, -5.34), 2.572, 2.59, .012, .10)
def shape(S, savannah):
    hi = not U.LOD; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 2.56); PW, P0, P1 = port = (.345, 1.44, 2.28) if savannah else (.345, 1.24, 2.33); H = 2.58
    W.solid(h, [(x, stad(PW, P0, P1, 30 if hi else 14)) for x in GX]); back = lambda x, z: V((x, lerp(-5.06, -5.34, (z-.12)/(2.59-.12))-.10*(1-abs(x)/2.46)-.004, z)); nb = V((0, -(2.59-.12), -.28)).normalized()
    for q in (-1, 1):
        sk = lambda t, v: W.skin(q, t, v); J = [sk(1.0, v)[0]+sk(1.0, .5)[1]*.004 for v in (.03, .5, .97)]; nj = sk(1.0, .5)[1]; seam(h, J[0], J[2], nj, .012); n = sk(1.5, .5)[1]
        seam(h, sk(.012, .04)[0]+X*-q*.09, sk(.012, .96)[0]+X*-q*.09, W.nf, .012)
        if hi:
            tj = (J[2]-J[0]).normalized(); s_ = nj.cross(tj).normalized(); [h.rivets([J[0]+s_*e+tj*.1, J[2]+s_*e-tj*.1], nj, .2, .017) for e in (-.07, .07)]
            h.rivets([sk(t, .95)[0] for t in [.04+.06*i for i in range(16)]], sk(.5, .9)[1], .20, .016); h.rivets([sk(1.04+.06*i, .95)[0] for i in range(16)], n, .20, .016); h.rivets([sk(t, .05)[0] for t in [.04+.06*i for i in range(16)]], sk(.5, .1)[1], .20, .018); [h.rivets([sk(t, v)[0] for v in (.08, .92)], sk(t, .5)[1], .24, .018) for t in (.5, 1.38, 1.42)]
        seam(h, sk(1.40, .05)[0], sk(1.40, .95)[0], n, .009)
        for t, v in (((.38, .80), (.46, .56)) if not savannah else ((.38, .80), (.46, .56))) if q < 0 else ((.42, .58),): ear(h, W.frame(q, t, v), .185, .27)
        if savannah:
            a, b = sk(1.10, .06)[0], sk(1.10, .98)[0]; ladder(h, a, b, n, w=.36, top=V((-q, 0, 0)), mat='paint'); rack(h, sk(1.24, .12)[0], sk(1.80, .12)[0], n, .40, .36); savannah or rack(h, sk(1.24, .38)[0], sk(1.62, .38)[0], n, .40, .36)
        p, m = sk(1.0+(-.95+4.37)/(5.06-.95), .79)
        if savannah: armo(h, W, q, 1.0+(-.95+4.37)/(5.06-.95), .79, 1.15, .22, (.46, .62, .64))
        else: rfarm(h, p, m, q, .62, .25)
        # the curved hoods over the two openings in the back, as the Savannah's; on the Cleveland's the shut doors
        C = back(q*1.25, 1.35)
        if savannah:
            P = [(0.0, .62), (.30, .60), (.42, .50), (.42, .36), (.14, .30), (.10, -.60), (.0, -.66)]; w = .34; u = Z; vs = [C+X*s*w-nb*.0+nb*a+Z*b for s in (-1, 1) for a, b in P]; k = len(P); h.add(vs, [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)]+[tuple(range(k))[::-1], tuple(range(k, 2*k))]); hi and h.rivets([C+X*s*(w+.03)+nb*.002+Z*z for s in (-1, 1) for z in (-.6, .6)][:2], nb, .2, .012)
        else: F = F_(C, nb, Z); h.box((.62, .98, .045), F, c=.03 if hi else 0); h.box((.50, .86, .035), F @ Matrix.Translation(V((0, 0, .04))), c=.02 if hi else 0); hi and [hexb(h, F @ V((a*.28, b, .045)), nb, .014, .012, False) for a in (-1, 1) for b in (-.4, -.13, .13, .4)]
        louvres(h, back(q*1.25, .48), nb, .7, .36); savannah and [hoopr(h, [W.top(q*(W.w(y)-.14), y) for y in Y_], .22) for Y_ in ((-1.1, -3.0), (-3.3, -5.0))]
        hi and h.rivets([back(q*2.28, .3), back(q*2.28, 2.45)], nb, .24, .018)
    for y in (-.95, -2.65, -4.1): x = W.w(y)-.06; seam(h, W.top(-x, y), W.top(x, y), Z, .010); hi and [h.rivets([W.top(-x+.1, y+e), W.top(x-.1, y+e)], Z, .19, .015) for e in (-.08, .08)]
    O = [W.face(x, 0)+X*a+W.up*b for x in GX for a, b in [(0, 0)]]; eyes_(h, [W.top(x, 1.38) for x in (-2.3, 2.3)], Z, .26); hi and h.rivets([W.face(x, .10) for x in (-1.0, 1.0)], W.nf, .10, .016); h.box((4.2, .12, .045), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
    for x in (-.685, .685): hoopr(h, [W.top(x+e, 1.38) for e in (-.25, .25)], .10)
    for x in () if savannah else (-1.95, -.45, 1.45): periscope(h, W.top(x, 1.22), .055, .46)
    periscope(h, W.top(*((.35, -3.35) if savannah else (-.70, -3.75))), .065 if savannah else .11, .95)
    if savannah: [hatch(h, W.top(q*1.55, -1.75), .76, .76) for q in (-1, 1)]; hatch(h, W.top(0, -4.65), .70, .70); [cowl(h, W.top(q*1.7, -4.6), .16, .24) for q in (-1, 1)]
    [eye(h, W.top(q*x, y), Z, Y) for q in (-1, 1) for x, y in ((2.05, .3), (1.9, -3.8))]
    if savannah:
        for q in (-1, 1): floatr(h, F_(W.top(q*1.35, -.1)+Z*.05, Z, Y) @ Matrix.Translation(V((0, .1 if q > 0 else 0, 0))), 1.9, 1.05, .17) if False else None
    else:                                                                       # the davit that lies folded on the roof
        a, b, d = W.top(2.1, .38)+Z*.16, W.top(.04, -1.63)+Z*.30, W.top(2.2, -1.60)+Z*.16; h.tube([a, b], .045, 10 if hi else 5); h.tube([d, b], .040, 10 if hi else 5); [h.lathe([(.11, 0), (.11, .05), (.06, .07), (.06, .22), (0, .23)], V((p.x, p.y, W.top(p.x, p.y).z-.004)), Z, U.sg(18)) for p in (a, b, d)]
        h.box((.34, .30, .26), F_(W.top(.04, -1.66)+Z*.13, Z, Y), c=.03 if hi else 0); p, r = W.top(.98, -2.98), W.top(-1.50, -1.20); t = (r-p).normalized(); h.box((.20, (r-p).length, .13), F_((p+r)/2+Z*.075, Z, t), c=.012 if hi else 0)          # the long stowage box lying askew
        p, r = W.top(2.25, -5.05), W.top(-.45, -5.05); h.box((.22, (r-p).length, .16), F_((p+r)/2+Z*.20, Z, X), c=.012 if hi else 0); [h.box((.26, .10, .12), F_(W.top(x, -5.05)+Z*.06, Z, X), c=.01 if hi else 0) for x in (2.0, .9, -.2)]; hi and [h.box((.03, (r-p).length-.1, .012), F_((p+r)/2+Z*.286+Y*e, Z, X), 'dark') for e in (-.06, .06)]
        for x, y in ((1.78, -1.90), (-1.85, -.45)): p = W.top(x, y); h.tube([p, p+Z*.34, p+Z*.46-Y*.05, p+Z*.50-Y*.16, p+Z*.44-Y*.26, p+Z*.34-Y*.29], .085, 16 if hi else 7, 'dark'); h.lathe([(.14, 0), (.14, .03), (.09, .05)], p, Z, U.sg(20))      # two swan-necked ventilators
    backdoor(h, back(0, 1.18).y+.0, 0, 1.18, nb)
    G6 = [(.172, .55), (.176, .60), (.176, 2.30), (.166, 3.0), (.146, 4.3), (.126, 5.6), (.121, L-.02), (.116, L)]
    if savannah: soft(S, W, GX, c, g, bars, (.362, 1.42, 2.31), .085, (1.18, .27), (1.66, .185), G6, .0762, (), 101, 1.4)
    if savannah:                                                                # the clips round each port, the studs along the foot, the lifting rings
        up, nf = W.up, W.nf
        for x in GX if hi else ():
            O = resample([V((a, b, 0)) for a, b in stad(.395, 1.42, 2.27, 30)], .23, closed=True); m = len(O)
            for i, p in enumerate(O): d = V((p.x, p.y-min(2.27, max(1.42, p.y)), 0)).normalized(); w = X*d.x+up*d.y; F = F_(W.face(x+p.x, p.y)+nf*.03, nf, w); h.box((.045, .13, .06), F, c=.008); h.box((.09, .035, .035), F @ Matrix.Translation(V((0, .05, .01))), c=.006); h.lathe([(.016, 0), (.016, .085), (0, .09)], W.face(x+p.x, p.y)+w*.03+nf*.04, nf, 8)
        for x in (2.15, 1.90, .95, .68, -.22, -.52, -1.70, -2.0): h.box((.03, .07, .07), F_(W.face(x, .25)+nf*.03, nf, up), c=.008 if hi else 0)
        for x in (-2.24, 2.24): eye(h, W.face(x, 2.56), nf, X, .055)
    else: soft(S, W, GX, c, g, bars, (.50, 1.24, 2.46), .98, (1.45, .36), (2.18, .195), G6, .0762, (), 101, 2.0)
    return done(S, base, h, c, g, bars, GX)
def build(): return shape(SPEC, False)
