"""16-inch/45 twin turret of the Maryland, Colorado and West Virginia: its outline off the Navy's painting plan of the class and the sheet of outside sizes in its
mount catalogue, what stands on it off photographs of the Colorado from her bridge and of the West Virginia off Puget Sound in July 1944. The outside only."""
from flatturret import *
GX = (-1.19, 1.19); YR = -8.36
SPEC = dict(name='16-inch/45 Mark 5, twin (Colorado class)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=2, spacing=2.38, trunnion=(0, 2.82, 1.21), muzzle=13.39, recoil=1.22, elev=(-4, 30), traverse=(-150, 150),
            view=3.3, centre=(-.3, 4.9, 1.9), ortho=30, side=(0, 2.4, 1.3), hero=(-6.2, 6.6, 2.8), hero2=(5.8, 6.4, 3.2), rear=(-5.0, -7.4, 3.2), show=10, clear_r=0, gap=.02, mz=3.0)
S = SPEC; T0 = V(S['trunnion']); W = Walls((3.05, 4.72), (5.12, .10), (3.10, YR), 1.25, .70, ((2.30, 2.66), (-2.5, 3.04)))
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; ring(base, 4.55); PW, P0, P1 = .74, 1.22, 2.00
    W.solid(h, [(x, stad(PW, P0, P1, 32 if hi else 14)) for x in GX])
    for q in (-1, 1):
        straps(h, W, q, hi); toprail(h, W, q)
        floatr(h, W.frame('fs', q, 1.55, 1.46), 2.15, 1.12); floatr(h, W.frame('rs', q, -2.75, 1.46), 2.15, 1.12); arm(h, W, q, -6.18, 2.36, 1.55)
        p, n = W.side('rs', q, -4.75, .35); p2, _ = W.side('rs', q, -4.75, 2.95); steps(h, p, p2, n); sight(h, W.frame('rs', q, -.78, 1.05), .62, .54, .44, q)
        L = [W.side('rs', q, y, 2.72)[0]+n*.13 for y in (-.3, -4.2)]; h.tube([L[0]-n*.13]+L+[L[1]-n*.13], .030, 8 if hi else 4, 'rail'); hi and [h.tube([p-n*.13, p], .022, 6, 'rail') for p in resample(L, .98)[1:-1]]                              # the pipe along the head of the wall
        for y in (-7.6, -5.4): lug(h, W.side('rs', q, y, .55)[0], n)
    across(h, W, (.9, -1.0, -2.5, -4.4, -6.4), hi)
    # --- the face: the seam between the guns, rungs up it, the rolled iron along its toe; the back: its door, louvres, rungs
    seam(h, W.face(0, .1), W.face(0, W.slant-.1), W.nf); steps(h, W.face(0, .35), W.face(0, W.slant-.15), W.nf, w=.34); h.box((5.6, .16, .05), F_(W.face(0, .02)+W.nf*.0, -Z, Y), c=.01 if hi else 0)
    for x in GX:
        for q in (-1, 1):
            a = W.face(x+q*.98, 1.0); b = W.face(x+q*.98, 2.35)
            if abs(x+q*.98) > .5: h.bar([a, b], W.nf, .10, .030); hi and [hexb(h, p+W.nf*.030, W.nf, .020, .018, False) for p in resample([a, b], .27)]
    D = F_((0, YR, 1.35), -Y, Z); h.box((.86, 1.72, .05), D, c=.03 if hi else 0); h.box((.72, 1.56, .04), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0)
    if hi: [h.lathe([(0, -.08), (.03, -.08), (.03, .08), (0, .08)], D @ V((-.44, y, .06)), Z, 9) for y in (-.55, .55)]; [grab(h, D @ Matrix.Translation(V((.24, y, .085))), .2, .06, .011) for y in (-.35, .35)]; [hexb(h, D @ V((sx*.395, y, .05)), -Y, .015, .014, False) for sx in (-1, 1) for y in (-.7, -.35, 0, .35, .7)]
    for q in (-1, 1):
        G = F_((q*1.75, YR, 2.1), -Y, Z); h.box((1.0, .70, .045), G, c=.01 if hi else 0); [h.box((.86, .07, .012), G @ Matrix.Translation(V((0, y, .05))) @ Matrix.Rotation(.5, 4, 'X'), 'dark') for y in ([-.26+.104*i for i in range(6)] if hi else (-.15, .15))]
        hi and h.rivets([V((q*(2.62), YR, .35)), V((q*2.45, YR, 2.9))], -Y, .30, .026)
    # --- the roof: two hatches, the sights' periscopes, the vents, the officer's hood amidships, lifting eyes
    for x, y in ((2.1, -2.9), (-2.1, -2.9)): hatch(h, W.top(x, y), .84, .84)
    periscope(h, W.top(0, 1.55), .12, .42); [periscope(h, W.top(q*2.75, -.2), .16, .40) for q in (-1, 1)]; [cowl(h, W.top(q*1.25, -7.2), .22, .30) for q in (-1, 1)]; [cowl(h, W.top(q*.8, -5.4), .18, .26) for q in (-1, 1)]
    B = F_(W.top(0, -3.4)+Z*.0, Z, Y); h.box((.98, 1.02, .07), B, c=.02 if hi else 0); h.box((.86, .90, .40), B, c=.07 if hi else .04); h.box((.56, .13, .012), F_(W.top(0, -3.4)+Y*.451+Z*.27, Y, Z), 'glass'); [h.box((.40, .11, .012), F_(W.top(0, -3.4)+X*q*.431+Z*.27, X*q, Z), 'glass') for q in (-1, 1)]
    for q in (-1, 1): eye(h, W.top(q*2.0, 1.55), W.rf[0], Y); eye(h, W.top(q*2.35, -7.4), Z, Y)
    # --- over the ports the canvas, laced out along the gun, then the barrel itself
    for i, x in enumerate(GX):
        bag(c, W.M(x), .89, 1.25, 2.02, .66, .30, seed=i+21); o = T0+X*x; sock(g, o, .55, .82, 1.90, .650, seed=i+21); laced(g, o, 1.86, 3.10, .628)
        L = S['muzzle']; prof = [(.585, .50), (.592, .55), (.592, 3.30), (.585, 3.35), (.560, 3.38), (.535, 4.60), (.510, 5.35), (.504, 5.39), (.478, 5.42), (.420, 7.40), (.370, 9.60), (.330, 11.7), (.318, 12.72), (.330, 12.80), (.350, 12.95), (.352, 13.25), (.345, L)]
        bars.append(gun('Barrel_Recoil_'+'LR'[i], o, prof, .2032, hoops=((3.32, .588, .04, .008), (5.38, .504, .03, .007), (12.76, .324, .03, .006)), band=(3.12, 3.28, .592)))
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, S['muzzle'], 0)) for x in GX], soot=(12.1, 13.35))
