"""5-inch/54 Mark 16 in its enclosed gun houses. The single, Mark 39 of the Midways: every length and height off the Bureau of Ordnance's sheet and the longitudinal section in its gunnery book, the doors, rails, slot, stand and buffer off a photograph of the one at White Sands, the shutter, the shields of the sights and the captain's hatch with its cover thrown back off one taken aboard USS Coral Sea.
The twin (us54d.py), Mark 41 of the Montanas, was ordered and never finished: the same house drawn out for two guns. The outside only."""
from cruiserkit import *
from gun538 import dog, door
from gun538s import slab
I = .0254; ZF, ZK, ZT = 10.4*I, 70.9*I, 123.25*I; YF, YT, YA, YC, YR = 69*I, 40*I, -77*I, -91*I, -107*I; ZC = ZT-18.4*I; PB = ZK-5*I; YN = 9*I; T0 = V((0, 15*I, 84.25*I)); L = 261*I; RD = 31.5*I
NS = V((0, ZT-ZK, YF-YT)).normalized(); US = V((0, YT-YF, ZT-ZK)).normalized(); SL = (ZT-ZK)/US.z
SPEC = dict(name='5-inch/54 single, enclosed (Mark 39)', category='DP / secondary', caliber_mm=127, bore_length_m=6.858, barrel_count=1, spacing=0, trunnion=tuple(T0), muzzle=L, recoil=19*I, elev=(-10, 85), traverse=(-180, 180),
            view=.95, centre=(0, .5, 1.7), ortho=11, side=(0, 1.3, .3), hero=(-7.8, 10.4, 4.4), hero2=(8.2, 9.8, 4.9), rear=(-7.2, -9.6, 5.2), show=10, check_elev=True, clear_r=0, gap=.004, mz=1.4)
PROF = [(.163, .60), (.166, .64), (.166, 1.72), (.160, 1.75), (.154, 1.80), (.108, L-.9), (.095, L-.10), (.097, L-.08), (.097, L-.01), (.093, L)]
def build54(S, W, WC, GX, SW, RB):
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); G = Matrix(((1, 0, 0, 0), (0, US.y, NS.y, 0), (0, US.z, NS.z, 0), (0, 0, 0, 1))); n = len(GX)
    VS, FS = [], []; 
    def v(*p): VS.append(V(p)); return len(VS)-1
    ed = [-W]+[x+e*SW for x in GX for e in (-1, 1)]+[W]; kn = [v(x, YF, ZK) for x in ed]; tp = [v(x, YT, ZT) for x in ed]; bL, bR = v(-W, YF, ZF), v(W, YF, ZF); R_ = []
    for q in (-1, 1): R_.append(dict(b0=v(q*W, YA, ZF), b1=v(q*W, YA, ZT), c0=v(q*WC, YR, ZF), c1=v(q*WC, YR, ZC), c2=v(q*WC, YC, ZT)))
    LL, RR = R_; zp = T0.z-RD-.03; pk = [[v(x+e*SW, y, z) for y, z in ((YF, PB), (YN, ZT), (YN, ZT-.09), (-18*I, ZT-.09), (-18*I, zp), (48.5*I, zp), (48.5*I, PB)) for e in (-1, 1)] for x in GX]                      # the pit behind the slot, deep enough for the round shield
    FS.append([bL, bR, kn[-1]]+[i for k in range(n-1, -1, -1) for i in (kn[2*k+2], pk[k][1], pk[k][0], kn[2*k+1])]+[kn[0]]); FS += [(kn[2*k], kn[2*k+1], tp[2*k+1], tp[2*k]) for k in range(n+1)]
    FS.append([tp[0]]+[i for k in range(n) for i in (tp[2*k+1], pk[k][2], pk[k][3], tp[2*k+2])]+[tp[-1], RR['b1'], RR['c2'], LL['c2'], LL['b1']])
    for k, P in enumerate(pk): a, b = 2*k+1, 2*k+2; FS += [(P[0], kn[a], tp[a])+tuple(P[2*i] for i in range(1, 7)), (P[1], kn[b], tp[b])+tuple(P[2*i+1] for i in range(1, 7))]+[(P[2*i], P[2*i+1], P[2*j+1], P[2*j]) for i, j in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0))]
    FS += [(bL, kn[0], tp[0], LL['b1'], LL['b0']), (bR, kn[-1], tp[-1], RR['b1'], RR['b0'])]+[(D['b0'], D['b1'], D['c1'], D['c0']) for D in R_]+[(D['b1'], D['c2'], D['c1']) for D in R_]+[(LL['c0'], RR['c0'], RR['c1'], LL['c1']), (LL['c1'], RR['c1'], RR['c2'], LL['c2']), (bL, bR, RR['b0'], RR['c0'], LL['c0'], LL['b0'])]
    house(h, VS, FS, .016, ang=12); fc = lambda x, z: V((x, YF, z)); sl = lambda x, u: V((x, YF, ZK))+US*u; top = lambda x, y: V((x, y, ZT)); sd = lambda q, y, z: V((q*W, y, z))
    # the stand: a low skirt with its foot flange and nuts, the rollers' ring showing under the house, the buffer ahead
    k = 72 if hi else 26; base.lathe([(RB-.30, 0), (RB+.05, 0), (RB+.05, .016), (RB-.03, .022), (RB-.06, .15), (RB-.02, .155), (RB-.02, .185), (RB-.30, .185)], (0, 0, 0), Z, k); hi and bolts(base, (0, 0, .017), Z, RB+.02, 40, .012, .010); h.lathe([(0, .19), (RB-.10, .19), (RB-.10, .215), (RB-.14, .22), (RB-.14, ZF+.004), (0, ZF+.004)], (0, 0, 0), Z, k)
    if hi: [h.lathe([(0, 0), (.030, 0), (.030, .05), (0, .05)], V((math.cos(a), math.sin(a), 0))*(RB-.145)+Z*.235, V((math.cos(a), math.sin(a), 0)), 10) for a in [2*pi*i/44 for i in range(44)]]
    bx = GX[-1]*0; h.lathe([(0, -.22), (.105, -.22), (.105, .22), (0, .22)], (bx, YF+.13, ZF-.05), X, U.sg(24)); hi and [bolts(h, (bx+e*.22, YF+.13, ZF-.05), X*e, .085, 8, .010, .010) for e in (-1, 1)]; h.plate([fc(bx-.24, ZF+.20)+Y*.012, fc(bx+.24, ZF+.20)+Y*.012, V((bx+.22, YF+.20, ZF+.03)), V((bx-.22, YF+.20, ZF+.03))], V((0, .6, .5)).normalized(), .02); [h.plate([fc(bx+e, ZF+.24)+Y*.01, V((bx+e, YF+.22, ZF+.05)), V((bx+e, YF+.20, ZF-.02)), fc(bx+e, ZF+.0)+Y*.01], X, .022) for e in (-.21, -.07, .07, .21)]
    # front: the big plate door under the slot, the oval one beside it, straps; on the slope the sights' shields, the shutter's rod, the handrails
    def sq(F, w, t, hinge=-1):
        slab(h, F, w, t, .014); slab(h, F, w-.09, t-.09, .034)
        if hi: u = F.to_3x3() @ X; z_ = F.to_3x3() @ Z; [dog(h, F @ V((-hinge*(w/2-.06), y, .028)), z_, u*hinge) for y in (-t*.28, t*.28)]; [dog(h, F @ V((x, y*(t/2-.06), .028)), z_, F.to_3x3() @ Y*-y) for y in (-1, 1) for x in (-w*.18, w*.22)]; [(h.box((.16, .055, .020), F @ Matrix.Translation(V((hinge*(w/2-.03), y, .032))), c=.005), h.lathe([(0, -.05), (.017, -.05), (.017, .05), (0, .05)], F @ V((hinge*(w/2+.035), y, .028)), Z, 8)) for y in (-t*.30, t*.30)]; grab(h, F @ Matrix.Translation(V((-hinge*w*.20, 0, .034))), .20, .055, .010)
    for x in ((0,) if n == 1 else (0,)): sq(F_(fc(x-.06 if n == 1 else 0, 1.02), Y, Z), .88, .80)
    for q in (-1, 1): (q > 0 or n > 1) and door(h, F_(fc(q*(W-.40), 1.00), Y, Z), .56, 1.02, q); (q < 0 and n == 1) and [h.bar([fc(q*(W-e), ZF+.03)+Y*.001, fc(q*(W-e), ZK-.05)+Y*.001], Y, .07, .012) for e in (.12, .62)]
    XS = [q*(W+GX[-1]+SW)/2 for q in (-1, 1)]; hw = (W-GX[-1]-SW)/2
    for q, x in zip((-1, 1), XS):
        P = Matrix.Translation(sl(x-q*.06, .74)) @ G; h.box((.34, .46, .014), P, c=.004 if hi else 0); h.box((.25, .36, .05), P @ Matrix.Translation(V((0, -.01, .014))), 'dark', c=.006 if hi else 0); h.box((.30, .05, .11), P @ Matrix.Translation(V((0, .215, 0))), c=.01 if hi else 0); hi and [h.lathe([(0, 0), (.022, 0), (.022, .05), (0, .05)], P @ V((e*.14, y, .012)), NS, 10, 'dark') for e in (-1, 1) for y in (-.14, .12)]
        h.tube([P @ V((-q*.27, y, z)) for y, z in ((-.52, .0), (-.52, .07), (.40, .07), (.40, 0))], .016, 6 if hi else 3, 'rail'); hi and [h.lathe([(0, 0), (.035, 0), (.035, .02), (0, .03)], P @ V((-q*.27, y, .0)), NS, 12) for y in (-.52, .40, -.06)]
        h.tube([sl(x+e*hw*.78, .16)+NS*o for e, o in ((-1, 0), (-1, .08), (1, .08), (1, 0))], .017, 6 if hi else 3, 'dark')
    for x0 in GX:
        for e in (-1, 1): b = x0+e*(SW+.030); h.bar([fc(b, PB-.03)+Y*.001, fc(b, ZK-.004)+Y*.001], Y, .05, .012); h.bar([sl(b, .004)+NS*.001, sl(b, SL-.03)+NS*.001], NS, .05, .012); h.bar([top(b, YT-.04)+Z*.001, top(b, YN-.03)+Z*.001], Z, .05, .012); hi and (h.rivets([sl(b, .05)+NS*.012, sl(b, SL-.05)+NS*.012], NS, .08, .008), h.rivets([top(b, YT-.07)+Z*.012, top(b, YN)+Z*.012], Z, .08, .008))
        h.bar([fc(x0-SW-.055, PB-.03)+Y*.001, fc(x0+SW+.055, PB-.03)+Y*.001], Y, .05, .012); h.bar([top(x0-SW-.055, YN-.03)+Z*.001, top(x0+SW+.055, YN-.03)+Z*.001], Z, .05, .012)
    # sides: the oval door aft, the square dogged one forward, the long grab rail over them, rungs; the back: a door, rungs, louvres, the empties' chute
    for q in (-1, 1):
        N = X*q; sq(F_(sd(q, 1.02, 1.12), N, Z), .84, 1.00, q); door(h, F_(sd(q, -.98, 1.42), N, Z), .66, 1.25, -q); h.tube([sd(q, y, z)+N*o for y, z, o in ((1.46, 2.02, 0), (1.46, 2.02, .07), (.58, 2.10, .07), (.58, 2.10, 0))], .013, 6 if hi else 3, 'rail'); steps(h, sd(q, -1.62, .42), sd(q, -1.62, ZT-.25), N, w=.30, step=.28)
        seam(h, sd(q, .22, ZF+.04), sd(q, .22, ZT-.03), N, .008); hi and [h.rivets([sd(q, y0, z), sd(q, y1, z)], N, .15, .009) for z in (ZF+.05,) for y0, y1 in ((YF-.06, YA+.06),)]; hi and [eye(h, sd(q, y, 2.86), N, Y, .04) for y in (.4, -1.5)]; [lug_(h, sd(q, y, ZF+.05), N, hi) for y in (1.3, -.2, -1.6)]
        m = V((q*(W+WC)/2, (YA+YR)/2, 1.55)); N2 = V((q*(YA-YR), -(W-WC), 0)).normalized(); F = F_(m, N2, Z); h.box((.50, .62, .05), F, c=.012 if hi else 0); [h.box((.42, .030, .035), F @ Matrix.Translation(V((0, -.24+.10*i, .048))), 'dark') for i in range(6)]; seam(h, V((q*W, YA, ZF+.05))+N2*.002, V((q*W, YA, ZT-.05))+N2*.002, N2, .006)
        hoopr(h, [top(q*(W-.16), y) for y in (-.1, -1.2)], .20, .013)
    backdoor(h, YR, 0, 1.28); steps(h, V((-WC*.2, YC-.04, ZC+.10)), V((-WC*.2, YC, ZT)), V((0, -.75, .65)).normalized(), w=.30, step=.2)
    # the roof: the captain's hatch, round-cornered, its cover thrown back, his open sight on its bracket; a plain hatch, eyes, a cowl, rivets
    C = top(-W+.52, -.55) if n == 1 else top(0, -.75); F = F_(C, Z, Y); slab(h, F, .70, .66, .045, r=.10); h.plate([C+V((.28*math.cos(a), .26*math.sin(a), .05)) for a in [2*pi*i/(20 if hi else 8) for i in range(20 if hi else 8)]], Z, .006, 'dark'); B_ = F_(C+V((0, -.36, .36)), V((0, 1, .20)).normalized(), Z); slab(h, B_, .68, .66, .03, r=.14); k = 16 if hi else 8; h.tube([B_ @ V((x, y, .05)) for x, y in [(.29*math.copysign(abs(math.cos(a))**.6, math.cos(a)), .28*math.copysign(abs(math.sin(a))**.6, math.sin(a))) for a in [2*pi*i/k for i in range(k)]]], .035, 7 if hi else 4, closed=True); [h.bar([C+V((e*.30, -.33, .03)), C+V((e*.30, -.42, .10))], X, .10, .03) for e in (-1, 1)]
    h.tube([C+V((-.10, .36, 0)), C+V((-.10, .40, .22)), C+V((.02, .44, .28))], .016, 6 if hi else 3, 'dark'); h.box((.16, .05, .05), F_(C+V((0, .44, .26)), Z, Y), 'dark', c=.006 if hi else 0); hi and [h.tube([C+V((.02+r*math.cos(a), .46, .40+r*math.sin(a))) for a in [2*pi*i/18 for i in range(18)]], .005, 4, 'dark', closed=True) for r in (.03, .085)]; hi and [h.tube([C+V((.02-dx, .46, .40-dz)), C+V((.02+dx, .46, .40+dz))], .004, 4, 'dark') for dx, dz in ((.085, 0), (0, .085))]
    hatch(h, top(W-.55, -1.30) if n == 1 else top(W-.62, -1.35), .62, .62); n > 1 and hatch(h, top(-W+.62, -1.35), .62, .62); [cowl(h, top(q*(W-.45), -.35 if q > 0 else -1.45), .12, .20) for q in ((1,) if n == 1 else (-1, 1))]; [eye(h, top(q*(W-.14), y), Z, Y, .045) for q in (-1, 1) for y in (.7, -1.75)]; hi and [h.rivets([top(-W+.12, y), top(W-.12, y)], Z, .14, .009) for y in (-1.02, -1.08)]
    hi and [h.rivets([fc(s*(W-.06), ZF+.08), fc(s*(W-.06), ZK-.06)], Y, .14, .009) for s in (-1, 1)]; hi and [h.rivets([sl(s*(W-.06), .06), sl(s*(W-.06), SL-.06)], NS, .14, .009) for s in (-1, 1)]
    bars = []
    for i, x in enumerate(GX):                                                    # what lifts: the round shield in the slot, the gun's sleeve through it
        o = T0+X*x; g.lathe([(0, -SW+.030), (RD-.012, -SW+.030), (RD, -SW+.042), (RD, SW-.042), (RD-.012, SW-.030), (0, SW-.030)], o, X, 56 if hi else 20); g.lathe([(0, RD-.16), (.225, RD-.16), (.225, RD+.04), (.205, RD+.07), (.205, RD+.20), (.190, RD+.215), (0, RD+.215)], o, Y, U.sg(36)); hi and bolts(g, o+Y*(RD+.045), Y, .214, 12, .009, .010); hi and [g.lathe([(0, 0), (.040, 0), (.040, .05), (0, .05)], o+Y*math.cos(a)*(RD-.01)+Z*math.sin(a)*(RD-.01)+X*e*(SW-.06), V((0, math.cos(a), math.sin(a))), 10) for a in (.55, .95, 1.35) for e in (-1, 1)]
        bars.append(gun('Barrel_Recoil_'+('C' if n == 1 else 'LR'[i]), o, PROF, .0635, hoops=((1.74, .160, .022, .005),), lip=.012))
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.65, L-.02))
def lug_(h, p, n, hi): h.box((.10, .07, .05), F_(p, n, Z), c=.008 if hi else 0); hi and h.lathe([(0, 0), (.022, 0), (.022, .012), (0, .012)], p+n*.05, n, 8, 'dark')
def build(): return build54(SPEC, 60*I, 19.5*I, (0,), 11*I, 1.60)
