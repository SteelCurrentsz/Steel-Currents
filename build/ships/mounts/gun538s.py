"""5-inch/38 single in its enclosed gun house, Mark 30, as American destroyers carried it: the outline off the dimensioned sheet in Ordnance Pamphlet 1112, the doors, ports, straps and rivets off a photograph
taken aboard USS Aaron Ward in May 1942, the back and roof off ones of the Walke and the Benham. The outside only: behind the slot is a shallow pocket, and the drum in it is a plain solid."""
from cruiserkit import *
from gun538 import dog
I = .0254; XL, XR = -60*I, 54*I; S0 = 12.5*I; ZB_, ZK = 11*I, 59*I; YF = 50*I; YT, ZT = 25*I, 99*I; YR = -96*I; RS, RC = .33, .36; PB = 48*I; YP = -23*I
T0 = V((0, 5*I, 77.25*I)); L = 175.5*I
SPEC = dict(name='5-inch/38 single, enclosed (Mark 30)', category='DP / secondary', caliber_mm=127, bore_length_m=4.826, barrel_count=1, spacing=0, trunnion=tuple(T0), muzzle=L, recoil=15*I, elev=(-15, 85), traverse=(-180, 180),
            view=.80, centre=(0, .35, 1.6), ortho=8.6, side=(0, .7, .2), hero=(-7.6, 10.2, 4.4), hero2=(8.0, 9.4, 4.8), rear=(-7.2, -9.2, 5.0), show=12, check_elev=True, clear_r=0, gap=.004, mz=1.3)
S = SPEC; roof = lambda y: lerp(ZT, 114*I, (YT-y)/(YT-YR)); NS = V((0, ZT-ZK, YF-YT)).normalized(); US = V((0, YT-YF, ZT-ZK)).normalized(); w_ = lambda q, y: lerp(XR if q > 0 else -XL, 46*I if q > 0 else 52*I, max(0, (YF-.5-y)/(YF-.5-YR)))
def outline():
    """The foot of the walls from the slot's starboard edge round to its port one: (x, y, outward x, outward y)."""
    hi = not U.LOD; k = 7 if hi else 3; R_ = []
    for q in (1,): pass
    def half(q):
        o = [(q*S0, YF, 0, 1)]+[(q*(w_(q, YF-RC)-RC*(1-math.sin(a))), YF-RC*(1-math.cos(a)), q*math.sin(a), math.cos(a)) for a in [pi/2*i/k for i in range(k+1)]]
        for y in ((.2, -.9, YR+.02) if hi else (YR+.02,)): d = V((w_(q, y+.1)-w_(q, y-.1), 0, 0)).x/.2; n = V((1, -d, 0)).normalized(); o.append((q*w_(q, y), y, q*n.x, n.y))
        m = 6 if hi else 3; W = w_(q, YR)-RS; bow = .20
        for i in range(m+1): x = lerp(W, S0, i/m); u = x/W; o.append((q*x, YR+.02-bow*(1-u*u), 0, -2))
        return o
    return half(1), half(-1)
def wall(p, s):
    """Where the wall over that point of the foot is, s from 0 at the foot, 1 at the knee's height, 2 where it turns in, to 3 at the roof: above the knee the front and its round corners go back together."""
    x, y, nx, ny = p
    if s <= 1: return V((x, y, lerp(ZB_, ZK, s)))
    if ny == -2: return V((x, y, lerp(ZK, roof(y), (s-1)/2)))
    fore = y > YF-RC-.001; q = 1 if x > 0 else -1; r = lerp(RS, .12, max(0, ny)**1.6) if fore else RS
    def at(z):
        if not fore: return V((x, y, z))
        y_ = y-(z-ZK)*(YF-YT)/(ZT-ZK); return V((x+q*(w_(q, y_)-w_(q, y))*abs(nx), y_, z))
    zt = ZT
    for _ in range(12): zt = roof(at(zt).y)
    if s <= 2: return at(lerp(ZK, zt-r, s-1))
    t = s-2; p0, p1 = at(zt-r), at(zt); p2 = p1-V((nx, max(-1, ny), 0))*r; p2.z = roof(p2.y); k = .7071; w = (1-t)**2+2*k*t*(1-t)+t*t; return (p0*(1-t)**2+p1*2*k*t*(1-t)+p2*t*t)/w
def slab(h, F, w, t, d, r=.055):
    """A round-cornered plate standing d off the frame F."""
    k = 5 if not U.LOD else 2; h.plate([F @ V((cx+r*math.cos(a), cy+r*math.sin(a), d)) for cx, cy, a0 in ((w/2-r, t/2-r, 0), (-w/2+r, t/2-r, pi/2), (-w/2+r, -t/2+r, pi), (w/2-r, -t/2+r, 1.5*pi)) for a in [a0+pi/2*i/k for i in range(k+1)]], F.to_3x3() @ Z, d)
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); oR, oL = outline(); n = len(oR); SS = [0, 1, 1.5, 2]+[2+i/9 for i in range(1, 10)] if hi else [0, 1, 2, 2.5, 3]; m = len(SS); VS, FS = [], []
    for o in (oR, oL):
        for s in SS: VS += [wall(p, s) for p in o]
    ix = lambda q, j, i: (q*m+j)*n+i
    for q in (0, 1):
        for j in range(m-1): FS += [(ix(q, j, i), ix(q, j, i+1), ix(q, j+1, i+1), ix(q, j+1, i)) for i in range(n-1)]
    A = len(VS); tl = [j for j in range(m)]; VS += [V((q*S0, y, z)) for q in (1, -1) for y, z in ((YF, PB), (YP, PB), (YP, roof(YP)))]; B = lambda q, k: A+q*3+k
    for q in (0, 1):                                                              # the pocket's cheeks, the strip below the slot split at its floor, the roof in two and the bit behind the slot
        FS[:] = [f for f in FS if f != (ix(q, 0, 0), ix(q, 0, 1), ix(q, 1, 1), ix(q, 1, 0))]; FS += [(ix(q, 0, 0), ix(q, 0, 1), ix(q, 1, 1), ix(q, 1, 0), B(q, 0)), tuple([B(q, 0)]+[ix(q, j, 0) for j in range(1, m)]+[B(q, 2), B(q, 1)]), tuple([ix(q, m-1, i) for i in range(n)]+[B(q, 2)])]
    FS += [(ix(0, 0, 0), B(0, 0), B(1, 0), ix(1, 0, 0)), (B(0, 0), B(0, 1), B(1, 1), B(1, 0)), (B(0, 1), B(0, 2), B(1, 2), B(1, 1)), (B(0, 2), ix(0, m-1, n-1), ix(1, m-1, n-1), B(1, 2)), tuple([ix(0, 0, i) for i in range(n)]+[ix(1, 0, i) for i in range(n)][::-1])]+[(ix(0, j, n-1), ix(1, j, n-1), ix(1, j+1, n-1), ix(0, j+1, n-1)) for j in range(m-1)]
    key, at, mp = {}, [], []
    for p in VS: k_ = tuple(round(c, 4) for c in p); k_ in key or (key.__setitem__(k_, len(at)), at.append(p)); mp.append(key[k_])
    FS = [tuple(dict.fromkeys(mp[i] for i in f)) for f in FS]; house(h, at, [f for f in FS if len(f) > 2], .010, ang=35); top = lambda x, y: V((x, y, roof(y))); fc = lambda x, z: V((x, YF, z)); sl = lambda x, v: V((x, YF, ZK))+US*v; SLn = (ZT-ZK)/US.z
    # --- the stand: a ribbed skirt on its deck ring, the roller path under the house
    k = 64 if hi else 24; r1 = 47.25*I; base.lathe([(r1-.16, 0), (r1+.02, 0), (r1+.02, .020), (r1-.16, .024)], (0, 0, 0), Z, k); base.lathe([(r1-.03, .020), (r1-.11, .15), (r1-.11, .17), (r1-.03, .17), (r1-.03, .20), (r1-.14, .205), (r1-.14, .225), (.5, .225), (.5, .020)], (0, 0, 0), Z, k); mm = 20 if hi else 10
    for i in range(mm):
        a = 2*pi*i/mm; d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); base.plate([d*(r1-.02)+t*.007+Z*.018, d*(r1+.015)+t*.007+Z*.018, d*(r1-.035)+t*.007+Z*.165, d*(r1-.11)+t*.007+Z*.165], t, .014); hi and [bolt(base, d_*(r1-.005)+Z*.022, Z, .012, .012) for e in (.33, .67) for d_ in [V((math.cos(a+2*pi/mm*e), math.sin(a+2*pi/mm*e), 0))]]
    h.lathe([(0, .228), (r1-.07, .228), (r1-.07, ZB_+.004), (0, ZB_+.004)], (0, 0, 0), Z, k); h.box((.42, .16, .14), F_((0, YF-.20, ZB_-.085), Z, Y), c=.02 if hi else 0); hi and bolts(h, (0, YF-.118, ZB_-.02), Y, .05, 4, .016, .02)
    # --- front: straps up from the foot, the two doors, a bolted plate; above the knee the sight ports with their lids
    FO = lambda p, d, e=(): h.box
    for q in (-1, 1):
        for x in (.40, 1.02): h.bar([fc(q*x, ZB_+.02)+Y*.001, fc(q*x, ZK-.07)+Y*.001], Y, .075, .012); hi and h.rivets([fc(q*x+.02, ZB_+.05)+Y*.012, fc(q*x+.02, ZK-.10)+Y*.012], Y, .11, .009); h.bar([fc(q*x-q*.03, ZB_+.02)+Y*.01, fc(q*x-q*.03, ZK-.07)+Y*.01], X, .05, .010)
        F = F_(fc(q*.71, .80), Y, Z); h.box((.46, .66, .022), F, c=.006 if hi else 0)
        if hi: [h.box((.17, .045, .016), F @ Matrix.Translation(V((e*.20, y, .022))), c=.004) for e in (-1,) for y in (-.24, .24)]; [h.lathe([(0, -.035), (.014, -.035), (.014, .035), (0, .035)], F @ V((-.255, y, .022)), Z, 8) for y in (-.24, .24)]; [dog(h, F @ V((.255, y, .006)), Y, F.to_3x3() @ V((-1, 0, 0))) for y in (-.22, .22)]; dog(h, F @ V((0, -.36, .004)), Y, Z); dog(h, F @ V((0, .36, .004)), Y, -Z); grab(h, F @ Matrix.Translation(V((.10, 0, .022))), .14, .05, .008)
        hi and h.tube([fc(q*.71+e*.24, ZB_+z)+Y*y for e, y, z in ((-1, 0, .06), (-1, .05, .06), (-1, .05, .02), (1, .05, .02), (1, .05, .06), (1, 0, .06))], .009, 6)
        x = q*w_(q, YF-RC)*.985; h.box((.17, .32, .008), F_(fc(q*(w_(q, YF-RC)-RC-.02), .96), Y, Z), c=.003 if hi else 0); G = Matrix(((1, 0, 0, 0), (0, US.y, NS.y, 0), (0, US.z, NS.z, 0), (0, 0, 0, 1)))
        # the sight's port: its frame, the lid propped under a hinge, the flap along the top, the oval patch outboard
        P = Matrix.Translation(sl(q*.72, .40)) @ G; h.box((.30, .36, .012), P, c=.004 if hi else 0); h.box((.235, .30, .030), P @ Matrix.Translation(V((0, 0, .012))), c=.006 if hi else 0); h.box((.52, .035, .05), P @ Matrix.Translation(V((0, .235, 0))), c=.006 if hi else 0); hi and [h.box((.05, .07, .035), P @ Matrix.Translation(V((0, .20, .03))), c=.006), h.box((.19, .030, .03), P @ Matrix.Translation(V((0, -.195, 0))), c=.004)]
        P = Matrix.Translation(sl(q*.70, .78)) @ G; h.box((.56, .22, .016), P, c=.005 if hi else 0); hi and [dog(h, P @ V((e*.18, -.10, .012)), NS, -US) for e in (-1, 1)]; hi and h.lathe([(0, -.27), (.013, -.27), (.013, .27), (0, .27)], P @ V((0, .118, .012)), X, 8)
        # the frame of angle round the slot, its rivets; the same over the roof
        b = q*(S0+.032); h.bar([V((b, YF, PB-.03))+Y*.001, V((b, YF, ZK-.004))+Y*.001], Y, .058, .014); h.bar([sl(b, .004)+NS*.001, sl(b, SLn-.09)+NS*.001], NS, .058, .014); h.bar([top(b, YT-.11)+Z*.001, top(b, YP-.06)+Z*.001], Z, .058, .014)
        if hi: h.rivets([V((b, YF+.014, PB)), V((b, YF+.014, ZK-.03))], Y, .075, .0085); h.rivets([sl(b, .03)+NS*.014, sl(b, SLn-.11)+NS*.014], NS, .075, .0085); h.rivets([top(b, YT-.13)+Z*.014, top(b, YP-.04)+Z*.014], Z, .075, .0085)
        hi and [h.rivets([fc(q*x0, z), fc(q*x1, z)], Y, .085, .0085) for z in (ZK-.030, ZB_+.03) for x0, x1 in ((.40, 1.02),)]; hi and h.rivets([sl(q*.40, .03), sl(q*1.02, .03)], NS, .085, .0085)
    h.bar([V((-S0-.06, YF, PB-.03))+Y*.001, V((S0+.06, YF, PB-.03))+Y*.001], Y, .058, .014); h.bar([top(-S0-.06, YP-.03)+Z*.001, top(S0+.06, YP-.03)+Z*.001], Z, .058, .014); F = F_(fc(0, .62), Y, Z); h.box((.27, .28, .010), F, c=.003 if hi else 0); hi and h.rivets([F @ V((a*.115, b*.12, .010)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], Y, .06, .0085, closed=True)
    # --- sides: the big dogged door, rivets in the seams, handrails, a ladder; the back: the chute for the empties, rungs, two small doors
    for q in (-1, 1):
        sd = lambda y, z: V((q*w_(q, y), y, z)); d = (w_(q, .1)-w_(q, -.1))/.2; N = V((q, -d*1, 0)).normalized(); N = V((q*1, -d, 0)).normalized(); F = F_(sd(-.98, 1.18), N, Z); slab(h, F, .76, 1.34, .016); slab(h, F, .68, 1.26, .036); e = 1 if (F.to_3x3() @ X).y > 0 else -1
        if hi: [dog(h, F @ V((-e*.345, y, .030)), N, F.to_3x3() @ X*e) for y in (-.45, 0, .45)]; [dog(h, F @ V((0, y*.62, .030)), N, F.to_3x3() @ Y*-y) for y in (-1, 1)]; [(h.box((.16, .05, .018), F @ Matrix.Translation(V((e*.30, y, .034))), c=.004), h.lathe([(0, -.05), (.016, -.05), (.016, .05), (0, .05)], F @ V((e*.385, y, .030)), Z, 8)) for y in (-.42, .42)]; grab(h, F @ Matrix.Translation(V((-e*.12, .05, .036))), .18, .055, .010)
        hi and [h.rivets([sd(y0-(.31 if z > ZK and y0 > 0 else 0), z), sd(y1, z)], N, .10, .0085) for z in (ZB_+.035, ZK, 1.96) for y0, y1 in ((YF-RC-.03, -.52), (-1.44, YR+.1))]; hi and [h.rivets([sd(y, ZB_+.06), sd(y, ZK-.05 if y > .5 else 1.94)], N, .10, .0085) for y in (YF-RC-.03, -.10, -.16, YR+.07)]
        h.tube([sd(y, 1.72)+N*o for y, o in ((.52, 0), (.52, .06), (-.02, .06), (-.02, 0))], .011, 6 if hi else 3, 'rail'); F = F_(sd(.28, .80), N, Z); h.box((.44, .40, .010), F, c=.003 if hi else 0); hi and h.rivets([F @ V((a*.195, b*.175, .010)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], N, .075, .0085, closed=True)
        F = F_(V((q*.80, YR-.085, 1.35)), V((q*.25, -1, 0)), Z); slab(h, F, .44, .74, .030); hi and [dog(h, F @ V((a*.20, y, .030)), F.to_3x3() @ Z, F.to_3x3() @ X*-a) for a in (-1, 1) for y in (-.2, .2)]
        hoopr(h, [top(q*.78, y) for y in (-.35, -1.25)], .18, .012)
    steps(h, V((XR-.02, -.18, .50)) if False else V((-.02, YR-.205, .42)), V((-.02, YR-.205, 2.2)), -Y, w=.30, step=.26, off=.08); F = F_((0, YR-.20, .58), -Y, Z)
    # --- roof: the gun captain's hatch with its tall blast hood open behind, a second hatch, eyes, rivets across
    c0 = top(-.62, -1.72); hatch(h, c0, .62, .62); B_ = F_(c0+Z*.09, Z, Y); k = 14 if hi else 6; O = [(.30*math.cos(a), .30*math.sin(a)) for a in [pi*i/k for i in range(k+1)]]; vs = [c0+V((x*s, y*s, z)) for s, z in ((1, .05), (1, .46), (.93, .60), (.60, .70)) for x, y in O]; vs += [c0+V((x*.93, y*.93, z)) for z in (.05, .46) for x, y in O]; kk = k+1
    fs = [(j*kk+i, j*kk+i+1, j*kk+kk+i+1, j*kk+kk+i) for j in range(3) for i in range(k)]+[tuple(3*kk+i for i in range(kk)), tuple(4*kk+i for i in range(kk))]+[(4*kk+i, 4*kk+i+1, i+1, i) for i in range(0)]; body = [c0+V((x*s, y*s, z)) for s, z in ((1, .05), (1, .46), (.93, .60), (.60, .70)) for x, y in O]; h.add(body, [(j*kk+i, j*kk+i+1, j*kk+kk+i+1, j*kk+kk+i) for j in range(3) for i in range(k)]+[tuple(range(kk))[::-1], tuple(3*kk+i for i in range(kk))]+[tuple([j*kk for j in range(4)]+[j*kk+k for j in (3, 2, 1, 0)])])
    h.box((.40, .13, .012), F_(c0+V((0, .296, .40)), Y, Z), 'glass'); [h.box((.11, .13, .010), F_(c0+V((q*.262, .155, .40)), V((q, .6, 0)), Z), 'glass') for q in (-1, 1)]; hatch(h, top(.62, -1.35), .60, .60)
    [eye(h, top(q*.95, y), Z, Y, .05) for q in (-1, 1) for y in (.05, -2.0)]; cowl(h, top(.55, -2.05), .11, .18); cowl(h, top(-.75, -.75), .11, .18)
    if hi:
        for y in (-.95, -1.01, -1.95): x1 = w_(1, y)-RS+.05; x0 = -w_(-1, y)+RS-.05; h.rivets([top(x0, y), top(x1, y)], Z, .10, .0085)
        for x0, x1 in ((S0+.09, XR-RS), (XL+RS, -S0-.09)): h.rivets([top(x0, YT-.16), top(x1, YT-.16)], Z, .10, .0085)
    # --- what lifts: the drum in the slot with the gun's collar; the barrel
    rd = 24.5*I; g.lathe([(0, -S0+.025), (rd-.015, -S0+.025), (rd, -S0+.04), (rd, S0-.04), (rd-.015, S0-.025), (0, S0-.025)], T0, X, 52 if hi else 20); g.lathe([(0, rd-.14), (.235, rd-.14), (.235, rd+.10), (.215, rd+.13), (.19, rd+.14), (.19, rd+.26), (.178, rd+.275), (0, rd+.275)], T0, Y, U.sg(36)); hi and bolts(g, T0+Y*(rd+.115), Y, .222, 12, .010, .010)
    hi and [g.lathe([(0, 0), (.045, 0), (.045, .30), (.032, .31), (.032, .44), (0, .44)], T0+V((x, rd-.05, .17)), Y, 16) for x in (-.155, .155)]
    b = gun('Barrel_Recoil_C', T0, [(.150, .50), (.155, .53), (.155, 1.30), (.150, 1.33), (.140, 1.36), (.124, 2.3), (.108, 3.6), (.103, L-.16), (.108, L-.13), (.108, L-.02), (.104, L)], .0635, hoops=((1.32, .151, .025, .006), (L-.18, .1035, .018, .004)), band=(.93, 1.27, .155), lip=.014)
    return dict(apart=1, fold=1, parts=[base, h, g, b], spec=S, trunnion=T0, muzzles=[T0+V((0, L, 0))], soot=(L-.55, L-.02))
