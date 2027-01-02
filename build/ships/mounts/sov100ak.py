"""100 mm/70 single turret, AK-100 (A-214), of the Kirov and Udaloy classes: shaped off five photographs (broad on her starboard side from above with the gun firing, both bows, close under the gun aboard an Udaloy, the Admiral Vinogradov's with a man in her doorway, for the scale).
An oval house, upright below and domed above its waist, its front rolled back in one sweep from sill to roof, a slot up the middle between two bolted rims with irons beside them, the sight behind panes in the port shoulder. The outside only."""
from smallguns import *
from sovturret import *
XS = .36; ZB, ZW, ZR = .28, 1.92, 2.64; YT, ZT = .35, 1.62; RD = .88; L = 5.45; A_, YF, YA = 1.50, 1.78, -2.20
SPEC = dict(name='100 mm/70 single turret, AK-100', category='Main battery', caliber_mm=100, bore_length_m=7.0, barrel_count=1, spacing=0, trunnion=(0, YT, ZT), muzzle=L, recoil=.51, elev=(-10, 85), traverse=(-200, 200),
            view=2.3, centre=(0, 1.0, 1.4), ortho=17, side=(0, .8, 2.0), hero=(-5.0, 6.2, 2.6), hero2=(5.0, 6.2, 2.6), rear=(-5.0, -5.6, 3.4), show=14, check_elev=True, clear_r=0, gap=.012, mz=2.2)
def front(z):
    "how far forward the swept front stands at a height"
    if z < 1.02: return YF+.05
    t = min(1, (z-1.02)/(ZR-1.02)); return .50+(YF-.50)*math.sqrt(max(0, 1-t**2.1))
def plan(z):
    t = max(0, (z-ZW)/(ZR-ZW)); k = math.sqrt(max(0, 1-t**2.3)); return A_*(.40+.60*k), YF, lerp(-1.30, YA, k)
def outline(z, n, o=0.0):
    "half her outline at a height, from the slot's edge round to the middle of her back"
    a, yf, ya = plan(z); a += o; ya -= o; P = lambda t: V((a*abs(math.sin(t))**.84, ((yf+o)*math.cos(t)**.84 if t < pi/2 else ya*abs(math.cos(t))**.80), z)); fy = front(z)+o; ts = [pi*i/400 for i in range(401)]; t0 = next(t for t in ts if P(t).x >= XS and P(t).y <= fy); c = P(t0); m = 5
    return [V((lerp(XS, c.x, i/m), min(fy, P(max(t0*i/m, .0)).y if c.x < XS+.02 else fy), z)) for i in range(m)]+[P(lerp(t0, pi, (i/n))) for i in range(n+1)]
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; n = 30 if hi else 14
    base.lathe([(.9, 0), (1.58, 0), (1.58, .05), (1.50, .07), (1.50, .20), (1.44, .22), (.9, .22)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .05), Z, 1.54, 40, .014, .013); h.lathe([(.9, .22), (1.40, .22), (1.40, ZB+.02), (.9, ZB+.02)], (0, 0, 0), Z, sg(64))
    zs = [ZB, .60, 1.02]+[lerp(1.02, ZW, i/(6 if hi else 3)) for i in range(1, (7 if hi else 4))]+[lerp(ZW, ZR, 1-(1-i/(9 if hi else 4))**1.9) for i in range(1, (10 if hi else 5))]; R_ = [outline(z, n) for z in zs]; w = len(R_[0]); ys = -.58
    for q in (-1, 1):
        m = lambda p: V((q*p.x, p.y, p.z)); h.add([m(p) for r in R_ for p in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::(-1 if q > 0 else 1)]) for i in range(len(R_)-1) for j in range(w-1)], 'paint')
        t = R_[-1]; h.add([m(p) for p in t]+[V((0, ys, ZR)), V((q*XS, ys, ZR))], [tuple(range(w+2))[::(-1 if q > 0 else 1)]], 'paint'); b = [m(p) for p in R_[0]]; h.tube(b, .016, kk); h.add(b+[V((0, 0, ZB)), V((q*XS, 0, ZB))], [tuple(range(w+2))[::(1 if q > 0 else -1)]], 'paint')
        # the bolted rim of the slot, its wall within, the irons beside it
        zz = [.96+i*.07 for i in range(24)]; prof = [V((q*XS, outline(min(z, ZR-.002), 8)[0].y, z)) for z in zz if z < ZR-.02]+[V((q*XS, y, ZR)) for y in (.50, .2, -.1, ys)]; nrm = []
        for i, p in enumerate(prof): a = prof[max(i-1, 0)]; b_ = prof[min(i+1, len(prof)-1)]; d = (b_-a).normalized(); nrm.append(V((0, d.z, -d.y)))
        o1 = [p+e*.045-X*q*.022 for p, e in zip(prof, nrm)]; o2 = [p+e*.045+X*q*.03 for p, e in zip(prof, nrm)]; o3 = [p-e*.02+X*q*.03 for p, e in zip(prof, nrm)]; i1 = [p-e*.10-X*q*.022 for p, e in zip(prof, nrm)]; u = len(prof)
        for a, b_, fl in ((o1, o2, q > 0), (o2, o3, q > 0), (i1, o1, q > 0)): h.add(a+b_, [((i, i+1, u+i+1, u+i) if fl else (i, u+i, u+i+1, i+1)) for i in range(u-1)], 'paint')
        h.plate([V((q*(XS-.005), p.y, p.z)) for p in prof]+[V((q*(XS-.005), ys, .96))], X*-q, .02); hi and [hexb(h, p+X*q*.16+e*.002, e, .014, .012, False) for p, e in list(zip(prof, nrm))[1::2]]
        for z in (.45, .78, 1.12, 1.45, 1.76, 2.04, 2.27, 2.45, 2.56): p = V((q*(XS+.07), outline(z, 8)[0].y, z)); j = min(range(u), key=lambda i: abs(prof[i].z-z)); e = nrm[j] if z > .96 else Y; h.tube([p, p+e*.085+Z*-.02, p+e*.10-Z*.045+X*q*.02, p+e*.10-Z*.045+X*q*.24, p+e*.085+X*q*.26-Z*.02, p+X*q*.26-e*(.02 if z > 1 else .05)], .013, kk, 'dark')
        # the round-ended plates low in her front, each under its little eave
        for x in (.0, .78) if q > 0 else (.78,):
            lo = outline(.60, 60); p = min(lo, key=lambda p: abs(p.x-x)+(10 if p.y < 0 else 0)) if x else V((0, YF-.02, .6)); j = lo.index(p) if x else 0; d = ((lo[j+1]-lo[j-1]).normalized() if x else X); nn = V((-d.y, d.x, 0)) if x else Y; nn = nn if nn.y > 0 else -nn; nn = m(nn); F = F_(m(p)+nn*.004, nn, Z); ov = [(math.copysign(abs(math.cos(t))**.7, math.cos(t))*.23, math.copysign(abs(math.sin(t))**.7, math.sin(t))*.165) for t in [2*pi*i/(28 if hi else 12) for i in range(28 if hi else 12)]]; h.plate([F @ V((a, b_, .022)) for a, b_ in ov], nn, .05); hi and [hexb(h, F @ V((a*.88, b_*.86, .022)), nn, .013, .012, False) for a, b_ in ov[1::4]]; h.tube([F @ V((a, b_, .025)) for a, b_ in ((-.27, .14), (-.20, .20), (.20, .20), (.27, .14))], .012, kk)
        crest = [V((q*.55, y, ZR)) for y in (-1.25, .15)]; h.tube([crest[0], crest[0]+Z*.10, crest[1]+Z*.10, crest[1]], .013, kk, 'paint'); [h.tube([crest[0].lerp(crest[1], t), crest[0].lerp(crest[1], t)+Z*.10], .011, kk, 'paint', cap=False) for t in (.33, .66)]
        for z in (ZW-.0,): h.tube([m(p) for p in outline(z, n, .002)[5:]], .008, kk)
        for y in (-.9, .3): p = min(outline(1.0, 90), key=lambda p: abs(p.y-y)); seam(h, m(V((p.x+.002, p.y, ZB+.04))), m(V((p.x+.002, p.y, ZW-.02))), X*q, .008)
        eye(h, V((q*.9, -1.2, ZR-.14)), (q*.4, -.3, 1), Y, .05); [h.tube([m(min(outline(z, 90), key=lambda p: abs(p.y+1.95)+(0 if p.x > .3 else 9)))+V((q*.06, -.06, 0)) for z in (.5, 1.5)], .014, kk, 'paint')]
    h.add([V((-XS, YF, ZB)), V((XS, YF, ZB)), V((XS, YF, .96)), V((-XS, YF, .96))], [(0, 1, 2, 3)[::-1]], 'paint'); h.add([V((-XS, YF, .96)), V((XS, YF, .96)), V((XS, ys, .96)), V((-XS, ys, .96))], [(0, 1, 2, 3)], 'dark'); h.add([V((-XS, ys, .96)), V((XS, ys, .96)), V((XS, ys, ZR)), V((-XS, ys, ZR))], [(0, 1, 2, 3)], 'bore'); h.add([V((e*.3, YF, ZB)) for e in (-1, 1)]+[V((e*.3, 0, ZB)) for e in (-1, 1)], [(0, 1, 3, 2)], 'paint')
    h.box((2*XS, .68, .03), F_(V((0, ys+.34, ZR-.045)), Z, Y), c=0); seam(h, V((-XS, ys+.25, ZR-.028)), V((XS, ys+.25, ZR-.028)), Z, .010)
    # the skin at a point of her flank: where it stands and which way it faces
    def at(q, y, z): o = outline(z, 90); p = min(o, key=lambda p: abs(p.y-y)+(9 if p.x < .5 else 0)); j = o.index(p); d = (o[j+1]-o[j-1]).normalized(); nn = V((-d.y, d.x, 0)); nn = nn if nn.x > 0 else -nn; return V((q*p.x, p.y, z)), V((q*nn.x, nn.y, 0))
    def door(q, y, z, a, b, k, N=28):
        "a round-cornered door wrapped to her side, its coaming, hinges, grips"
        ov = [(a*math.copysign(abs(math.cos(t))**k, math.cos(t)), b*math.copysign(abs(math.sin(t))**k, math.sin(t))) for t in [2*pi*(i+.5)/(N if hi else 12) for i in range(N if hi else 12)]]; W = lambda u, v, o: (lambda r: r[0]+r[1]*o)(at(q, y+u, z+v)); pt = [W(u, v, .045) for u, v in ov]; pb = [W(u, v, -.02) for u, v in ov]; w = len(ov); nn = at(q, y, z)[1]; ce = W(0, 0, .045)
        col = [[W(a*s, v_, .045) for v_ in (-1, 1)] for s in (0,)]; h.add([ce]+pt+pb, [((0, i+1, (i+1) % w+1)[::(-1 if q > 0 else 1)]) for i in range(w)]+[((i+1, w+i+1, w+(i+1) % w+1, (i+1) % w+1)[::(-1 if q > 0 else 1)]) for i in range(w)], 'paint'); h.tube([W(u*1.10, v*1.06, .012) for u, v in ov], .018, kk, closed=True)
        for e in (-1, 1): h.lathe([(0, -.07), (.026, -.07), (.026, .07), (0, .07)], W(a*1.08, e*b*.60, .045), Z, 10 if hi else 5); h.box((.10, .05, .03), F_(W(-a*.80, e*b*.5, .05), nn, Z), 'dark', c=0)
        h.tube([W(-a*.35, -.10, .045), W(-a*.35, -.10, .11), W(-a*.35, .10, .11), W(-a*.35, .10, .045)], .012, kk, 'dark'); h.tube([W(-a*1.45, -b*.45, 0), W(-a*1.45, -b*.45, .08), W(-a*1.45, b*.55, .08), W(-a*1.45, b*.55, 0)], .014, kk, 'dark'); h.tube([W(u, v, .03) for u, v in ((-a*1.2, b*1.08), (0, b*1.22), (a*1.2, b*1.08))], .012, kk)
    door(1, -1.10, 1.12, .48, .62, .38); door(1, .08, .98, .27, .55, .62); door(-1, -.10, 1.02, .27, .58, .62)
    for y, z in ((.75, 1.15), (-.35, .62)): p, d = at(1, y, z); h.lathe([(0, 0), (.035, 0), (.035, .06), (.055, .065), (.055, .09), (0, .09)], p, d, 12 if hi else 6)
    # port shoulder: the notch where the layer's panes look out, its eaved hood
    F = F_(V((-.80, 1.20, 2.16)), V((0, .96, .28)).normalized(), Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d))); h.box((.62, .48, .50), M(0, .10, -.28), c=.02 if hi else 0); h.box((.54, .36, .01), M(0, .11, .005-.03+.0), 'bore', c=0); h.box((.50, .33, .01), M(0, .11, -.022), 'bore', c=0); [h.box((.145, .24, .02), M(e*.155, .07, -.02), 'glass', c=0) for e in (-1, 0, 1)]; h.box((.68, .035, .20), M(0, .33, .02), c=.01 if hi else 0); [h.box((.035, .44, .14), M(e*.325, .10, 0), c=.01 if hi else 0) for e in (-1, 1)]; h.box((.68, .04, .12), M(0, -.13, .0), c=.01 if hi else 0)
    # --- what lifts: the drum that fills the slot, the sleeve her barrel runs back in, the barrel
    rg = RD; W_ = XS-.045; A = [pi/180*(a) for a in range(14, 142, 8 if hi else 14)]; D = [T0+V((0, rg*math.cos(t), rg*math.sin(t))) for t in A]; w = len(D); g.add([p+X*e*W_ for p in D for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(w-1)], 'paint'); [g.add([T0+X*e*W_]+[p+X*e*W_ for p in D], [((0, i+1, i+2) if e > 0 else (0, i+2, i+1)) for i in range(w-1)], 'paint') for e in (-1, 1)]; g.add([T0+X*-W_, T0+X*W_, D[0]+X*W_, D[0]-X*W_], [(0, 3, 2, 1)], 'bore'); g.add([T0+X*-W_, T0+X*W_, D[-1]+X*W_, D[-1]-X*W_], [(0, 1, 2, 3)], 'bore')
    for a in (36, 62, 88): u = V((0, math.cos(a*pi/180), math.sin(a*pi/180))); seam(g, T0+u*rg-X*W_*.96, T0+u*rg+X*W_*.96, u, .009); hi and g.rivets([T0+u*(rg)-X*W_*.9, T0+u*(rg)+X*W_*.9], u, .11, .009)
    carve(g, (-.22, YT+.3, ZT-.22), (.22, YT+.92, ZT+.22), [], c=.04); g.lathe([(0, .6), (.21, .6), (.21, 1.58), (.225, 1.59), (.225, 1.66), (.17, 1.66), (.17, 1.50), (.12, 1.50)], T0, Y, sg(36)); g.lathe([(0, .5), (.075, .5), (.075, 1.20), (.055, 1.24), (0, 1.24)], T0+V((0, 0, -.29)), Y, sg(18))
    b = Part('Barrel_Recoil_L', T0); b.lathe([(.08, .9), (.135, .9), (.135, 2.50), (.150, 2.51), (.150, 2.60), (.132, 2.61), (.126, 3.55), (.112, 3.60), (.106, L-.34), (.135, L-.32), (.135, L-.06), (.145, L-.05), (.145, L), (.085, L), (.050, L-.02)], T0, Y, sg(36)); b.lathe([(.050, L-.02), (.050, L-.5), (0, L-.5)], T0, Y, sg(18), 'bore')
    for y, r_ in ((2.1, .135), (3.35, .128), (3.50, .127), (4.3, .110)): b.lathe([(r_-.02, y-.03), (r_+.012, y-.03), (r_+.012, y+.03), (r_-.02, y+.03)], T0, Y, sg(24)); b.box((.07, .07, .05), F_(T0+V((.0, y, -(r_+.02))), -Z, Y), c=.008 if hi else 0)
    b.tube([T0+V((.02, lerp(2.05, 3.40, t), -.16-.40*math.sin(pi*t)**1.0)) for t in [i/12 for i in range(13)]], .030, kk, 'dark'); b.tube([T0+V((.0, y, -.145)) for y in (3.42, 4.28)], .016, kk, 'dark')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.4, L-.01))
