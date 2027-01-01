"""14-inch/50 triple turret of the Tennessee and California: its outline off the Navy's painting plan of the Tennessee, what stands on it off a photograph of
her in dry dock at Boston in March 1921 and one of the California from ahead in 1938. The outside only."""
from flatturret import *
GX = (-1.80, 0, 1.80)
SPEC = dict(name='14-inch/50 Mark 4, triple (Tennessee class)', category='Main battery', caliber_mm=356, bore_length_m=17.78, barrel_count=3, spacing=1.80, trunnion=(0, 2.90, 1.20), muzzle=13.05, recoil=1.02, elev=(-5, 30), traverse=(-150, 150),
            view=3.3, centre=(-.3, 4.9, 1.9), ortho=30, side=(0, 2.4, 1.3), hero=(-6.2, 6.6, 2.8), hero2=(5.8, 6.4, 3.2), rear=(-5.0, -7.4, 3.2), show=10, clear_r=0, gap=.02, mz=3.0)
W = Walls((3.20, 4.80), (5.25, -.05), (3.05, -8.40), 1.40, .85, ((2.55, 2.62), (-2.6, 2.98)))
def shape(S, W, port, bags, arm_at, floats, sights, roof, rungs, seed=31, rail=True):
    hi = not U.LOD; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 4.55); PW, P0, P1 = port; YR = W.YR
    W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX])
    for q in (-1, 1):
        straps(h, W, q, hi); rail and toprail(h, W, q); arm(h, W, q, *arm_at, r=.235, head=(.58, .60, .56))
        for w, y, z in floats: floatr(h, W.frame(w, q, y, z), 2.05, 1.08, .18)
        for w, y, z in sights: sight(h, W.frame(w, q, y, z), .62, .54, .42, q)
        p, n = W.side('rs', q, rungs, .32); p2, _ = W.side('rs', q, rungs, W.H-.10); steps(h, p, p2, n)
        yk = W.P['k'].y; L = [W.side('rs', q, y, W.top(0, y).z-.26)[0]+n*.12 for y in (yk-.35, W.YB, yk-3.3) if y >= yk-3.3]; h.tube([L[0]-n*.12]+L+[L[-1]-n*.12], .024, 8 if hi else 4, 'rail'); hi and [h.tube([p-n*.12, p], .018, 6, 'rail') for p in resample(L, .9)[1:-1]]
        for y in (-7.4, -5.2): lug(h, W.side('rs', q, y, .50)[0], n)
    across(h, W, roof['seams'], hi)
    # --- the face: between the ports the strips that carry the canvas, studs down them; the iron along its toe; the back
    for x in [(a+b)/2 for a, b in zip(GX, GX[1:])]+[GX[0]-PW-.28, GX[-1]+PW+.28]:
        a, b = W.face(x, P0-PW+.05), W.face(x, P1+PW-.05)
        for e in ((-.095, .095) if abs(x) < 1 else (0,)): h.bar([a+X*e, b+X*e], W.nf, .075, .026); hi and [hexb(h, p+X*e+W.nf*.026, W.nf, .019, .018, False) for p in resample([a, b], .24)]
    h.box((2*W.P['F'].x-.35, .16, .05), F_(W.face(0, .02), -Z, Y), c=.01 if hi else 0)
    n = -Y
    if W.tip:
        for q in (-1, 1): nb = V((q*W.back[0].x, W.back[0].y, 0)); yb = lambda x: -(W.back[1]-W.back[0].x*x)/-W.back[0].y; louvres(h, V((q*1.85, yb(1.85), 1.75)), nb, 1.0, .66)
        backdoor(h, yb(.95), .95, 1.18, V((W.back[0].x, W.back[0].y, 0)))
    else:
        backdoor(h, YR, 0, 1.30); [louvres(h, (q*1.72, YR, 2.0), n) for q in (-1, 1)]
        for q in (-1, 1): hi and h.rivets([V((q*2.62, YR, .35)), V((q*2.35, YR, W.H-.1))], n, .30, .026)
    for x, y in roof['hatches']: [hatch(h, W.top(q*x, y), .80, .80) for q in (-1, 1)]
    for x, y, r, t in roof['scopes']: [periscope(h, W.top(q*x, y), r, t) for q in ((-1, 1) if x else (1,))]
    for x, y, r, t in roof['vents']: [cowl(h, W.top(q*x, y), r, t) for q in ((-1, 1) if x else (1,))]
    for x, y in roof['eyes']: [eye(h, W.top(q*x, y), Z if y <= W.YB else W.rf[0], Y) for q in (-1, 1)]
    booth(h, W.top(0, roof['booth']))
    w, h0, h1, out, ln, s0, r0, s1, r1 = bags; L = S['muzzle']
    for i, x in enumerate(GX):
        bag(c, W.M(x), w, h0, h1, out, ln, seed=i+seed); o = T0+X*x; sock(g, o, s0, r0, s1, r1, seed=i+seed); collar(g, o, s1+.03, r1-.035)
        prof = [(.500, .45), (.506, .50), (.506, 3.35), (.500, 3.40), (.482, 3.43), (.470, 4.90), (.455, 5.60), (.449, 5.64), (.430, 5.67), (.375, 7.80), (.325, 10.0), (.288, 11.9), (.281, L-.62), (.290, L-.55), (.305, L-.42), (.306, L-.10), (.300, L)]
        bars.append(gun('Barrel_Recoil_'+'LCR'[i], o, prof, .1778, hoops=((3.38, .503, .035, .007), (5.63, .449, .03, .006), (L-.64, .285, .03, .006)), band=(s1+.16, s1+1.05, .506)))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-1.25, L-.05))
def build(): return shape(SPEC, W, (.65, 1.16, 2.06), (.79, 1.22, 2.06, .72, .30, .55, .74, 1.98, .545), (-5.95, 2.30, 1.75), (('fs', 1.55, 1.42), ('rs', -2.95, 1.42)), (('rs', -.95, 1.05),),
    dict(seams=(1.0, -1.1, -2.6, -4.6, -6.6), hatches=((2.15, -3.1),), scopes=((0, 1.7, .12, .40), (2.7, -.4, .15, .38)), vents=((1.25, -7.3, .22, .30), (2.3, -5.6, .18, .26)), eyes=((2.1, 1.8), (2.3, -7.5)), booth=-3.5), -4.75)
