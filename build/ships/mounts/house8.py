"""8-inch/55 gun houses of the earlier cruisers, three guns (Indianapolis, Portland, the Northamptons, Pensacola's upper ones) or two (Pensacola's lower ones), traced: lengths and heights off the Bureau of Ordnance's catalogue sheets; widths,
the bend of the front, the opening with its panel set back between the cheeks, the hooded windows, the side ports and the rungs measured through fitted cameras in a photograph of USS Pensacola at Mare Island on 3 July 1945 (both houses, marks
within a third of a pixel) and one of USS Portland from ahead in 1944. The outside only: behind the opening is a shallow pocket, and the drum in it is a plain solid."""
from cruiserkit import *
L = 8.13; TY, TZ = 1.88, 1.69; YF, ZK = 3.07, 1.80; YK, ZF = 1.47, 3.06; YR, ZB = -7.32, 3.47; RS, RC = .95, .55; ZP0, ZP1 = 1.085, 3.01; SL = (ZF-ZK)/(YF-YK); YP1 = YF-(ZP1-ZK)/SL
BASE = dict(category='Main battery', caliber_mm=203, bore_length_m=11.18, spacing=1.17, trunnion=(0, TY, TZ), muzzle=L, recoil=.75, elev=(-2, 41), traverse=(-150, 150),
            view=2.7, centre=(-.2, 2.2, 1.9), ortho=24, side=(0, .8, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.01, mz=2.4)
SPEC = dict(BASE, name='8-inch/55 triple gun house (Portland, Northampton and Pensacola classes)', barrel_count=3)
zt = lambda y: lerp(ZF, ZB, (YK-y)/(YK-YR)); zb = lambda y: lerp(.12, .27, (YF-y)/(YF-YR)); NS = V((0, SL, 1)).normalized()
def shape(S, w, n):
    hi = not U.LOD; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; GX = [(i-(n-1)/2)*1.17 for i in range(n)]; a = GX[-1]+.56; m5 = 6 if hi else 2; ring(base, min(w, 2.95)-.02); K = 8 if hi else 3
    # the section's points, outermost and lowest first: x, and z either set or hung from the roof's height there
    nl = math.hypot(1, SL); kn = []
    for i in range(m5): t = i/(m5-1) if m5 > 2 else i; kn.append(((1-t)**2*YF+2*t*(1-t)*YF+t*t*(YF-.26/nl), (1-t)**2*(ZK-.26)+2*t*(1-t)*ZK+t*t*(ZK+.26*SL/nl)))          # the front bends over, it has no sharp knee
    prof = [(w, None, 'b')]+[(w, z, 'z') for _, z in kn]+[(w-RS+RS*math.cos(t), -RS+RS*math.sin(t), 't') for t in [pi/2*i/K for i in range(K+1)]]+[(a, .030, 't'), (a*.5, .050, 't'), (0, .055, 't')]
    def pt(i, y, d=0.0):
        x, z, k = prof[i]; z = zb(y)+d*.8 if k == 'b' else z if k == 'z' else zt(y)+z
        if k == 't': c = V((w-RS, 0, zt(y)-RS)); e = V((x-c.x, 0, z-c.z)); e = e*(1-d/max(.2, e.length)) if x > w-RS+1e-6 else V((x-c.x, 0, z-c.z-d)); return V((c.x+e.x, y, c.z+e.z))
        return V((x-d, y, z))
    def front(i):
        x, z, k = prof[i]
        if k != 't': return V((x, YF if k == 'b' else kn[i-1][0], zb(YF) if k == 'b' else z))
        m = (ZF-ZB)/(YK-YR); y = (ZF-m*YK+z-ZK-SL*YF)/(-SL-m); return V((x, y, zt(y)+z))
    P = len(prof); R = [[front(i) for i in range(P)]]+[[pt(i, YR+RC-RC*math.sin(t), RC*(1-math.cos(t))) for i in range(P)] for t in [pi/2*j/K for j in range(K+1)]]; VS = [p for r in R for p in r]; half = len(VS); VS += [V((-p.x, p.y, p.z)) for p in VS]; FS = []; last = len(R)-1; ix = lambda s, j, i: s*half+j*P+i
    for s in (0, 1):
        for j in range(last):
            for i in range(P-1): FS.append((ix(s, j, i), ix(s, j, i+1), ix(s, j+1, i+1), ix(s, j+1, i)))
    Z_ = [(YF, zb(YF)), (YF, ZP0)]+kn+[(YP1, ZP1), (1.02, ZP1), (1.02, .84), (2.98, .84)]; n_ = len(Z_); t_ = m5+2
    A = len(VS); VS += [V((q*a, *p)) for q in (1, -1) for p in Z_]; o = lambda s, k: A+s*n_+k; ia = P-3
    for s in (0, 1): FS += [(ix(s, 0, 0), ix(s, 0, 1), o(s, 2), o(s, 1), o(s, 0))]+[(ix(s, 0, j), ix(s, 0, j+1), o(s, j+2), o(s, j+1)) for j in range(1, m5)]+[tuple([ix(s, 0, i) for i in range(m5, ia+1)]+[o(s, t_), o(s, t_-1)]), tuple(o(s, k) for k in range(1, n_))]
    FS += [(o(0, 0), o(0, 1), o(1, 1), o(1, 0)), (ix(0, 0, ia), ix(0, 0, ia+1), ix(0, 0, P-1), ix(1, 0, ia+1), ix(1, 0, ia), o(1, t_), o(0, t_))]+[(o(0, i), o(0, j), o(1, j), o(1, i)) for i, j in ((t_, t_+1), (t_+1, t_+2), (t_+2, t_+3), (t_+3, 1))]
    FS += [tuple([ix(0, last, i) for i in range(P)]+[ix(1, last, i) for i in range(P-1)][::-1])]; fl = [ix(0, j, 0) for j in range(last+1)]; FS.append(tuple([o(0, 0)]+fl+[ix(1, j, 0) for j in range(last+1)][::-1]+[o(1, 0)]))
    lim = lambda i, y: prof[i][0]; m_ = {}                                       # the seam down the middle of the roof is shared by both halves
    mid = {ix(1, j, P-1): ix(0, j, P-1) for j in range(last+1)}; FS = [tuple(dict.fromkeys(mid.get(k, k) for k in f)) for f in FS]; use = sorted({k for f in FS for k in f}); m_ = {k: i for i, k in enumerate(use)}; house(h, [VS[k] for k in use], [tuple(m_[k] for k in f) for f in FS], .035)
    sec = lambda y, e=0.0: [V((q*p.x, p.y, p.z)) for q, r in ((1, range(1, P)), (-1, range(P-2, 0, -1))) for p in [pt(i, y) for i in r]]
    def band(y, wd=.20, th=.014):
        """A strap over the whole house at y, its two rows of rivets."""
        Q = [V((w, y, zb(y)+.03))]+sec(y)+[V((-w, y, zb(y)+.03))]; c = V((0, y, 1.6)); up = lambda p: V((p.x-max(-w+RS, min(w-RS, p.x)), 0, max(0, p.z-zt(y)+RS))).normalized() if p.z > ZK+.01 or abs(p.x) < w-.01 else V((1 if p.x > 0 else -1, 0, 0)); N = [up(p) for p in Q]; m = len(Q); vs = []
        for p, u in zip(Q, N): vs += [p+Y*wd/2-u*.01, p+Y*wd/2+u*th, p-Y*wd/2+u*th, p-Y*wd/2-u*.01]
        h.add(vs, [(i*4+k, i*4+(k+1) % 4, i*4+4+(k+1) % 4, i*4+4+k) for i in range(m-1) for k in range(4)]+[(3, 2, 1, 0), tuple((m-1)*4+k for k in range(4))])
        if hi:
            D = [0]; [D.append(D[-1]+(q-p).length) for p, q in zip(Q, Q[1:])]; k = int(D[-1]/.24)
            for j in range(k+1):
                s = .06+(D[-1]-.12)*j/k; i = next(i for i in range(m-1) if D[i+1] >= s); f = (s-D[i])/(D[i+1]-D[i]); p = Q[i].lerp(Q[i+1], f); u = N[i].lerp(N[i+1], f).normalized(); [h.rivet(p+Y*e+u*th, u, .019) for e in (-.055, .055)]
    for q in (-1, 1):
        SN = V((q, 0, 0)); sd = lambda y, z: V((q*w, y, z))
        # the ports in the side: a dark opening in a flat frame, its leaf swung flat against the plate, crossed with flats; the after one is shut on the two-gun house
        for y, z, wd, ht, f in ((1.16, 1.20, .54, 1.12, q),)+(((-4.62, 1.76, .58, 1.02, -1),) if n == 3 else ()):
            F = F_(sd(y, z), SN, Z); h.box((wd+.12, ht+.12, .02), F, c=.008 if hi else 0); h.box((wd, ht, .006), F @ Matrix.Translation(V((0, 0, .019))), 'bore'); c = sd(y+f*(wd+.05), z); G = F_(c+SN*.05, SN, Z); h.box((wd, ht+.02, .035), G, c=.01 if hi else 0)
            if hi: [h.bar([G @ V((e*wd*.44, -ht*.45, .019)), G @ V((-e*wd*.44, ht*.45, .019))], SN, .05, .012) for e in (-1, 1)]; [h.lathe([(0, -.07), (.026, -.07), (.026, .07), (0, .07)], sd(y+f*(wd/2+.02), z+e)+SN*.04, Z, 10) for e in (-ht*.36, ht*.36)]; [hexb(h, G @ V((a_*wd*.44, b_*ht*.46, .018)), SN, .012, .011, False) for a_ in (-1, 1) for b_ in (-1, -.33, .33, 1)]
        if n == 2: D = F_(sd(-4.7, 1.42), SN, Z); h.box((.66, 1.06, .025), D, c=.02 if hi else 0); hi and [hexb(h, D @ V((a_*.29, b_, .025)), SN, .012, .011, False) for a_ in (-1, 1) for b_ in (-.45, -.15, .15, .45)]
        # the rungs: wide ones up the side and over the round of the shoulder
        for z in (.55, .95) if n == 2 else (): pass
        h.bar([sd(y, 2.02)+SN*e for y, e in ((.48, -.004), (.48, .09), (1.0, .09), (1.0, -.004))], Z, .034, .014, 'paint', cap=False); c0 = lambda y: V((q*(w-RS), y, zt(y)-RS))
        for t in (.28, .62, .96, 1.30): u = V((q*math.cos(t), 0, math.sin(t))); h.bar([c0(y)+u*(RS+e) for y, e in ((.48, -.004), (.48, .09), (1.0, .09), (1.0, -.004))], V((-q*math.sin(t), 0, math.cos(t))), .034, .014, 'paint', cap=False)
        hi and h.rivets([sd(y, .30+(YF-y)*.0145) for y in (YF-.15, YR+RC)], SN, .26, .019)
        if n == 3:                                                              # the long flats the splinter plates hang from, bolted between
            for z0, z1, y1 in ((2.10, 2.34, -5.6), (1.64, 1.72, -4.1)): h.bar([sd(.42, z0)+SN*.02, sd(y1, z1)+SN*.02], SN, .055, .03)
            hi and [h.rivets([sd(.36, 1.90), sd(-4.1, 2.02)], SN, .30, .022), h.rivets([sd(.40, .45), sd(.40, 1.60)], SN, .16, .018), h.rivets([sd(.40, .40), sd(-3.9, .46)], SN, .30, .022)]
            # the rangefinder's housing, faired into the round of the roof
            y = -5.33; G = F_(V((q*(w-.16), y, 3.05)), Z, Y); h.box((1.78, .92, .44), G, c=.10 if hi else .05); E = F_(V((q*(w+.73), y, 3.05)), SN, Z); h.box((.66, .34, .02), E, c=.008 if hi else 0); W_ = F_(V((q*(w+.38), y+.46, 3.05)), Y, Z); h.box((.44, .30, .03), W_, c=.01 if hi else 0); h.box((.34, .20, .008), W_ @ Matrix.Translation(V((0, 0, .028))), 'glass'); h.plate([V((q*(w-.02), y, 2.86)), V((q*(w+.60), y, 2.86)), V((q*(w-.02), y, 2.25))], Y, .024)
        else:                                                                   # the rangefinder taken out, its hole blanked with a bolted disc
            hi and h.rivets([sd(-3.39, .5), sd(-3.39, 2.3)], SN, .22, .017); u = V((q*math.cos(.32), 0, math.sin(.32))); C = V((q*(w-RS), -5.72, zt(-5.72)-RS))+u*RS; h.lathe([(0, -.16), (.45, -.16), (.45, .015), (.42, .025), (0, .025)], C, u, U.sg(44)); hi and bolts(h, C+u*.02, u, .39, 20, .016, .014)
        # the window in the cheek: its frame, the blind in it, the bent hood over it
        x = q*(a+.60); M = Matrix(((1, 0, 0, x), (0, -NS.z, NS.y, YF), (0, NS.y, NS.z, ZK), (0, 0, 0, 1))); u0, u1 = .42, 1.36; h.plate([M @ V(p) for p in ((-.27, u0, .012), (.27, u0, .012), (.235, u1, .012), (-.235, u1, .012))], NS, .024)
        h.plate([M @ V(p) for p in ((-.21, u0+.06, .028), (.21, u0+.06, .028), (.18, u1-.08, .028), (-.18, u1-.08, .028))], NS, .010); hi and h.bar([M @ V(p) for p in ((-.33, u0-.02, .03), (-.30, u1-.02, .05), (-.25, u1+.04, .06), (.25, u1+.04, .06), (.30, u1-.02, .05), (.33, u0-.02, .03))], NS, .03, .085)
        eye(h, V((q*(a+.25), 1.20, zt(1.20)+.03)), Z, Y); louvres(h, V((q*1.45, YR, 2.15)), -Y, .85, .6)
    # the panel over the guns, set back between the cheeks, its row of bolts along the foot
    h.box((2*a-.004, .60, .03), F_(V((0, 1.515, 2.755)), Y, Z), c=0); h.box((2*a-.004, .11, .12), F_(V((0, 1.52, 2.54)), Y, Z), c=.008 if hi else 0); hi and [hexb(h, V((x, 1.638, 2.55)), Y, .028, .035, False) for x in [lerp(-a+.08, a-.08, i/(5*n+1)) for i in range(5*n+2)]]
    # on the roof: the two tall periscopes, hatches, ventilators, a raft lashed flat
    r_ = lambda x, y: V((x, y, zt(y)+.045)); periscope(h, r_(w-RS+.06, -3.66)-Z*.05, .085, .92); periscope(h, r_(-.26, -.53), .05, .33); [hatch(h, r_(-a*.9, y), .74, .74) for y in (-2.6, -4.2)]
    backdoor(h, YR, 0, 1.28); steps(h, V((.80, YR, .5)), V((.80, YR, 2.9)), -Y, w=.34)
    # what lifts: the drum the guns stand in, their collars, the barrels
    k = 56 if hi else 20; rd = .80; g.lathe([(0, -a+.03), (rd-.02, -a+.03), (rd, -a+.05), (rd, a-.05), (rd-.02, a-.03), (0, a-.03)], T0, X, k); bm = []
    for x in [(p+q)/2 for p, q in zip(GX, GX[1:])]: g.lathe([(rd-.02, x-.055), (rd+.012, x-.055), (rd+.012, x+.055), (rd-.02, x+.055)], T0, X, k)
    for i, x in enumerate(GX):
        o = T0+X*x; g.lathe([(0, .30), (.395, .30), (.395, .60), (.36, .64), (0, .64)], o, Y, U.sg(44), 'dark')
        pf = [(.372, .62), (.376, .67), (.376, 1.64), (.356, 1.68), (.326, 3.28), (.308, 3.32), (.268, 4.78), (.258, 4.82), (.196, 7.25), (.193, L-.55), (.200, L-.46), (.212, L-.34), (.212, L-.05), (.205, L)]; bars.append(gun('Barrel_Recoil_'+('LCR' if n == 3 else 'LR')[i], o, pf, .1016, hoops=((1.66, .372, .03, .007), (3.30, .322, .03, .007), (4.80, .262, .03, .006))))
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.9, L-.04))
def build(): return shape(SPEC, 3.25, 3)
