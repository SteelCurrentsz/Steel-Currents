"""16-inch/45 triple turret of the North Carolina and South Dakota classes: the house's plan as the Iowas' (the same Bureau's, a hand's breadth between),
everything on it off photographs taken aboard USS Massachusetts, a colour one of USS North Carolina in 1941 and two of USS Alabama's. The outside only."""
from bigturret import *
H0, H1 = .12, 3.05; YF, YT = 5.55, 3.62; W0, W1, WR = 6.20, 4.86, 4.62; YR, YU = -9.55, -6.9; ZR = .52
def hw(y): return lerp(W0, W1, y/YF) if y > 0 else lerp(W0, WR, y/YR)
SPEC = dict(name='16-inch/45 Mark 6, triple (North Carolina and South Dakota classes)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=3, spacing=2.97, trunnion=(0, 3.25, 1.40), muzzle=14.70, recoil=1.22, elev=(-2, 45), traverse=(-150, 150),
            view=3.65, centre=(-.4, 6.6, 2.4), ortho=33, side=(0, 2.6, 1.6), hero=(-6.4, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.6, 3.4), show=10, clear_r=0, gap=.02, mz=3.4)
S = SPEC; T0 = V(S['trunnion']); GX = (-2.97, 0, 2.97); U_ = V((0, YT-YF, H1-H0)).normalized(); NF = V((0, U_.z, -U_.y)); SLANT = math.hypot(YF-YT, H1-H0)
def onface(x, s): return V((x, YF, H0))+U_*s
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 5.62); plan = [(W1, YF), (W0, 0), (WR, YR), (-WR, YR), (-W0, 0), (-W1, YF)]; apron(h, plan, 6.52, H0+.05)
    # --- the armoured house: seven flat plates round it, roof and floor, the ports through its face
    P = [(W1, YF, H0), (W0, 0, H0), (hw(YU), YU, H0), (WR, YR, ZR)]; Q = [(hw(YT), YT, H1), (W0, 0, H1), (WR, YR, H1)]; VS = P+[(-x, y, z) for x, y, z in P]+Q+[(-x, y, z) for x, y, z in Q]
    a, b = 0, 4; r, l = 8, 11; FS = [(0, 4, l, r), (1, 0, r, r+1), (3, 2, 1, r+1, r+2), (4, 5, l+1, l), (5, 6, 7, l+2, l+1), (7, 3, r+2, l+2), (r, l, l+1, l+2, r+2, r+1), (0, 1, 2, 6, 5, 4), (2, 3, 7, 6)]
    M = [Matrix(((1, 0, 0, x), (0, U_.y, NF.y, onface(x, 0).y), (0, U_.z, NF.z, onface(x, 0).z), (0, 0, 0, 1))) for x in GX]; PW, P0, P1 = .80, 1.42, 2.50
    house(h, VS, FS, .045, [(0, m, stad(PW, P0, P1, 32 if hi else 14)) for m in M])
    # --- the line of the plates: face over sides, roof in four, each side's two joints, the floor's lip and its bolts
    up = .0006
    for q in (-1, 1):
        n = V((q*YF, W0-W1, 0)).normalized(); n2 = V((q*-YR, -(W0-WR), 0)).normalized(); o = .43
        d = V((-(W0-W1)*-q, -YF, 0)).normalized(); A = V((q*W1, YF, H0))+d*o*1.1; B = V((q*hw(YT), YT, H1))+d*o*1.1; seam(h, A+Z*.05, B-Z*.05, n)
        for y in (-3.1, -6.9+.25): seam(h, V((q*hw(y), y, H0+.04)), V((q*hw(y), y, H1-.05)), n2)
        seam(h, V((q*hw(YT-.3), YT-.3, H1-.18)), V((q*(W0-.0), .06, H1-.18)), n, .010); seam(h, V((q*W0, -.06, H1-.18)), V((q*(WR+.01), YR+.1, H1-.18)), n2, .010)
        if hi:
            for y, s in ((YT-.52, 0), (.35, 0), (-.35, 1), (-2.85, 1), (-3.35, 1), (-6.45, 1), (-9.3, 1)):                     # the big countersunk bolts that hold armour to frames
                for z in [H0+.22+.44*i for i in range(6)]: x = hw(y); z > H0+.12+max(0, (YU-y)/(YU-YR))*(ZR-H0) and h.rivet((q*x, y, z), n2 if s else n, .030)
        # the two sights each side: the trainer's or pointer's well forward and high, the other lower behind the knuckle
        t = V((-n.y*q, n.x*q, 0)); y = 1.05; sight(h, F_(V((q*hw(y), y, 2.16)), n, Z), .74, .62, .46, q)
        y = -1.05; sight(h, F_(V((q*hw(y), y, 1.42)), n2, Z), .74, .62, .46, q)
        # the irons along the head of the wall, the rails above, the rangefinder's box with its bolted end, rungs, the long rail low down aft
        for y in (-2.0, -3.0, -4.0, -5.0): lug(h, V((q*hw(y), y, H1-.24)), n2)
        for y in (.55, 1.9): lug(h, V((q*hw(y), y, H1-.24)), n)
        hoopr(h, [V((q*(hw(y)-.10), y, H1)) for y in (-1.5, -4.2)]); hoopr(h, [V((q*(hw(y)-.10), y, H1)) for y in (YT-.15, .25)], .26)
        rangebox2(h, q, -9.05, -6.95, H1-.12, H1-1.62, 2.05, hw); steps(h, V((q*hw(-5.9), -5.9, H0+.35)), V((q*hw(-5.9), -5.9, H1-.10)), n2)
        L = [V((q*(hw(y)+.16), y, ZR-.02)) for y in (-6.6, -9.45)]; h.tube(L+[V((q*(WR-.10), YR-.18, ZR-.02)), V((0, YR-.18, ZR-.02))], .026, 8 if hi else 4); [h.plate([p-n2*.17+Z*.24, p+Z*.02, p-Z*.03, p-n2*.17-Z*.03], Y, .014) for p in (L[0]-Y*.3, L[0].lerp(L[1], .5), L[1]+Y*.2)]
        for x in (.9, 2.3, 3.7): p = V((q*x, YR, ZR)); h.plate([p+Z*.24+Y*.01, p-Y*.18+Z*.0, p-Y*.18-Z*.05, p-Z*.03+Y*.01], X, .014)
    for y, x in ((1.35, hw(1.35)), (-1.75, hw(-1.75)), (-4.85, hw(-4.85))): seam(h, V((-x+.07, y, H1)), V((x-.07, y, H1)), Z)
    for x, y0, y1 in ((-2.05, -1.75, -9.45), (2.05, -1.75, -9.45), (0, YT-.05, 1.35)): seam(h, V((x, y0, H1)), V((x, y1, H1)), Z)
    if hi:
        for y in (1.35, -1.75, -4.85):
            for e in (.16, .30): m = 20; [abs(x) < hw(y)-.2 and h.rivet((x, y+f*e, H1), Z, .026) for f in (-1, 1) for x in [-6+12*(i+(.5 if e > .2 else 0))/m for i in range(m+1)]]
        for q in (-1, 1): [h.rivet((q*(hw(y)-.17), y, H1), Z, .026) for y in [-.5-.36*i for i in range(25)]]
    # the shelf under the face with its row of bolts
    h.box((2*W1-.3, .20, .055), F_(V((0, YF-.06, H0-.010)), -Z, Y), c=.01 if hi else 0); hi and [hexb(h, V((x, YF, H0+.055)) if False else onface(x, .11), NF, .018, .018, False) for x in [-4.6+.31*i for i in range(31)]]
    for x in (-1.485, 1.485): steps(h, onface(x, .20), onface(x, SLANT-.08), NF, w=.36)
    hoopr(h, [V((x, YT-.14, H1)) for x in (-4.9, -2.6)], .24); hoopr(h, [V((x, YT-.14, H1)) for x in (2.6, 4.9)], .24); hoopr(h, [V((x, YT-.14, H1)) for x in (-2.0, 2.0)], .24)
    # --- over the ports the canvas, on the guns its neck, the iron collar, the barrel
    for i, x in enumerate(GX):
        bag(c, M[i], .95, 1.37, 2.48, .74, .34, seed=i+7); o = T0+X*x; sock(g, o, .98, .88, 2.50, .640, seed=i+7); collar(g, o, 2.54, .600)
        L = S['muzzle']; prof = [(.580, .90), (.586, .95), (.586, 4.55), (.580, 4.60), (.566, 4.62), (.548, 5.10), (.520, 6.10), (.492, 7.05), (.486, 7.09), (.476, 7.11), (.410, 9.60), (.345, 12.6), (.318, 14.0), (.3175, 14.3), (.3175, L)]
        bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, prof, .2032, hoops=((4.57, .582, .04, .008), (7.08, .486, .03, .007)), band=(2.68, 3.95, .586)))
    # --- on the roof: three hatches, the periscopes, ventilators, lifting eyes, a hand rail; the back: its ladder, doors under the overhang
    for x, y in ((3.1, -3.3), (-3.1, -3.3), (0, -6.9)): hatch(h, (x, y, H1), .92, .92)
    for x, y in ((0, 2.9), (-3.6, -.9), (3.6, -.9), (-2.3, -7.9), (2.3, -7.9)): periscope(h, (x, y, H1))
    for x, y in ((-4.35, -5.9), (4.35, -5.9)): cowl(h, (x, y, H1), .24, .32)
    for q in (-1, 1): eye(h, (q*4.7, 2.3, H1), Z, Y); eye(h, (q*4.1, -8.9, H1), Z, Y); eye(h, (q*1.55, -.2, H1), Z, X)
    hi and [grab(h, F_(V((x, y, H1)), Z, u), .5, .16, .014) for x, y, u in ((0, -9.25, Y),)]
    n = -Y; steps(h, V((0, YR, ZR+.30)), V((0, YR, H1-.10)), n)
    for q in (-1, 1):
        hi and [h.rivet((q*x, YR, z), n, .030) for x in (.55, 1.55, 3.65, 4.35) for z in [ZR+.25+.44*i for i in range(6)]]
        seam(h, V((q*1.05, YR, ZR+.05)), V((q*1.05, YR, H1-.05)), n)
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, S['muzzle'], 0)) for x in GX], soot=(13.3, 14.65))
