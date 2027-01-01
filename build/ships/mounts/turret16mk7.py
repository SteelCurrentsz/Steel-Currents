"""16-inch/50 triple turret of the Iowa class battleships: the house's plan off the ships' general plans, its plates, sights, rangefinder boxes,
ladders and canvas off photographs taken aboard USS New Jersey, Wisconsin, Missouri and (from above, in 1943) Iowa. The outside only."""
from bigturret import *
H0, H1 = .12, 3.05; YF, YT = 5.55, 3.62; W0, W1, WR = 6.20, 4.86, 4.62; YR, YU = -9.55, -6.9; ZR = .52
def hw(y): return lerp(W0, W1, y/YF) if y > 0 else lerp(W0, WR, y/YR)
SPEC = dict(name='16-inch/50 Mark 7, triple (Iowa class)', category='Main battery', caliber_mm=406, bore_length_m=20.32, barrel_count=3, spacing=3.10, trunnion=(0, 3.25, 1.40), muzzle=16.70, recoil=1.22, elev=(-2, 45), traverse=(-150, 150),
            view=3.9, centre=(-.4, 7.4, 2.5), ortho=33, side=(0, 2.6, 1.6), hero=(-6.4, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.6, 3.4), show=10, clear_r=0, gap=.02, mz=3.4)
S = SPEC; T0 = V(S['trunnion']); GX = (-3.10, 0, 3.10); U_ = V((0, YT-YF, H1-H0)).normalized(); NF = V((0, U_.z, -U_.y)); SLANT = math.hypot(YF-YT, H1-H0)
def onface(x, s): return V((x, YF, H0))+U_*s
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 5.62); plan = [(W1, YF), (W0, 0), (WR, YR), (-WR, YR), (-W0, 0), (-W1, YF)]; apron(h, plan, 6.46, H0+.05)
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
        jackstay(h, [V((q*hw(y), y, H0+.10)) for y in (YF-.35, .05)], n); jackstay(h, [V((q*hw(y), y, H0+.10)) for y in (-.05, -6.6)], n2)
        # the two sights each side: the trainer's or pointer's well forward and high, the other lower behind the knuckle
        t = V((-n.y*q, n.x*q, 0)); y = 1.05; sight(h, F_(V((q*hw(y), y, 2.16)), n, Z), .74, .62, .46, q)
        y = -1.05; sight(h, F_(V((q*hw(y), y, 1.42)), n2, Z), .74, .62, .46, q)
        # the ladder up the side, grabs, the rangefinder's box
        y = -3.95; ladder(h, V((q*hw(y), y, H0+.22)), V((q*hw(y), y, H1-.12)), n2, top=V((-q, 0, 0)))
        rangebox(h, q, hw(-7.95), -9.10, -6.85, H1-.10, H1-1.36, 1.95, hw)
        if hi: [grab(h, F_(V((q*hw(y), y, z)), n2, Z), .30, .075, .012) for y, z in ((-5.5, 1.25), (-5.5, 2.35), (-2.2, 1.25), (-2.2, 2.35))]; [grab(h, F_(V((q*hw(y), y, z)), n, Z), .30, .075, .012) for y, z in ((2.3, 1.0), (.35, 1.0))]
    for y, x in ((1.35, hw(1.35)), (-1.75, hw(-1.75)), (-4.85, hw(-4.85))): seam(h, V((-x+.07, y, H1)), V((x-.07, y, H1)), Z)
    for x, y0, y1 in ((-2.05, -1.75, -9.45), (2.05, -1.75, -9.45), (0, YT-.05, 1.35)): seam(h, V((x, y0, H1)), V((x, y1, H1)), Z)
    if hi:
        for x in (-4.3, -2.2, 0, 2.2, 4.3):
            for y in (1.15, 1.55, -1.55, -1.95, -4.65, -5.05): abs(x) < hw(y)-.3 and [h.rivet((x+dx, y, H1), Z, .028) for dx in (-.55, 0, .55)]
        for q in (-1, 1): [h.rivet((q*(hw(y)-.28-.16*j), y, H1), Z, .026) for y in [-.6-.22*i for i in range(5)] for j in (0, 1)]
    # the shelf under the face with its row of bolts
    h.box((2*W1-.3, .20, .055), F_(V((0, YF-.06, H0-.010)), -Z, Y), c=.01 if hi else 0); hi and [hexb(h, V((x, YF, H0+.055)) if False else onface(x, .11), NF, .018, .018, False) for x in [-4.6+.31*i for i in range(31)]]
    for x in (-4.45, -1.55, 1.55, 4.45): ladder(h, onface(x, .22), onface(x, SLANT-.10), NF, w=.42, top=-Y)
    # --- over the ports the canvas, on the guns its neck, the iron collar, the barrel
    for i, x in enumerate(GX):
        bag(c, M[i], .95, 1.37, 2.48, .66, .30, seed=i); o = T0+X*x; sock(g, o, .98, .90, 2.67, .665, seed=i); collar(g, o, 2.71, .632)
        L = S['muzzle']; prof = [(.616, .90), (.620, .95), (.620, 5.37), (.612, 5.47), (.585, 5.73), (.560, 6.03), (.546, 6.35), (.541, 6.75), (.470, 9.15), (.464, 9.19), (.457, 9.21), (.392, 11.95), (.332, 14.95), (.3085, 16.0), (.3085, 16.25), (.3130, 16.35), (.3130, L)]
        bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, prof, .2032, hoops=((5.35, .620, .05, .010), (9.18, .466, .03, .008)), band=(2.85, 4.15, .620)))
    # --- on the roof: three hatches, the periscopes, ventilators, lifting eyes, a hand rail; the back: its ladder, doors under the overhang
    for x, y in ((3.3, -3.3), (-3.3, -3.3), (0, -6.6)): hatch(h, (x, y, H1), .92, .92)
    for x, y in ((0, 2.75), (-3.9, .55), (3.9, .55), (-2.3, -7.7), (2.3, -7.7)): periscope(h, (x, y, H1))
    for x, y in ((-4.35, -5.9), (4.35, -5.9)): cowl(h, (x, y, H1), .24, .32)
    for q in (-1, 1): eye(h, (q*4.7, 2.3, H1), Z, Y); eye(h, (q*4.1, -8.9, H1), Z, Y); eye(h, (q*1.55, -.2, H1), Z, X)
    hi and [grab(h, F_(V((x, y, H1)), Z, u), .5, .16, .014) for x, y, u in ((-4.5, 3.15, X), (-1.55, 3.3, Y), (1.55, 3.3, Y), (4.5, 3.15, X), (-4.9, -3.95, X), (4.9, -3.95, X), (0, -9.25, Y))]
    n = -Y; ladder(h, V((0, YR, ZR+.15)), V((0, YR, H1-.12)), n, top=Y)
    for q in (-1, 1):
        F = F_(V((q*2.6, YR, 1.75)), n, Z); h.box((1.15, .80, .11), F, c=.02 if hi else 0); [h.box((1.0, .035, .05), F @ Matrix.Translation(V((0, -.30+.12*k, .108))), 'dark') for k in range(6)]; hi and [h.rivet((q*x, YR, z), n, .030) for x in (.55, 1.55, 3.65, 4.35) for z in [ZR+.25+.44*i for i in range(6)]]
        seam(h, V((q*1.05, YR, ZR+.05)), V((q*1.05, YR, H1-.05)), n)
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, S['muzzle'], 0)) for x in GX], soot=(15.3, 16.65))
