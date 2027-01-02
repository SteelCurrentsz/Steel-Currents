"""6-inch/50 twin turret, Mark XVIII, of the Nelson and the Rodney (and drawn for the G3), traced off photographs: the Rodney's port turrets from ahead and above, one of the Nelson's from the bow quarter, the Nelson's three to starboard from the side. An upright drum of a house, its front cut away at a slant. The outside only."""
from cutturret import *
GX = (-1.065, 1.065); L = 6.0; H0, H = .30, 2.62; Y0 = .45
SPEC = dict(name='6-inch/50 Mark XXII, twin turret (Nelson class, G3)', category='Secondary battery', caliber_mm=152, bore_length_m=7.62, barrel_count=2, spacing=1.065, trunnion=(0, Y0, 1.49), muzzle=L, recoil=.42, elev=(-5, 60), traverse=(-100, 100),
            view=2.1, centre=(-.2, 1.5, 1.5), ortho=17, side=(0, .9, 1.2), hero=(-5.9, 6.4, 2.5), hero2=(5.6, 6.2, 3.0), rear=(-4.7, -6.6, 3.4), show=20, clear_r=0, gap=.01, mz=1.9)
foot = arc(0, .15, 2.62, 2.62, 0, pi/2, 14)+arc(0, -.25, 2.62, 2.60, pi/2, pi, 14); roof = arc(0, .15, 2.52, 2.50, 0, pi/2, 14)+arc(0, -.25, 2.52, 2.48, pi/2, pi, 14)
W = Cut(foot, roof, H0, H, (2.66, .70), 1.10, [(x, .33) for x in GX], 1.02, .30, r=.22)
def build():
    S = SPEC; hi, T0, base, h, c, g = start(S); sg = U.sg; R = .72
    base.lathe([(1.9, 0), (2.66, 0), (2.66, .05), (2.60, .07), (2.60, .24), (1.9, .24)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .05), Z, 2.63, 52, .012, .012)
    h.lathe([(2.2, .22), (2.56, .22), (2.56, H0+.02), (2.2, H0+.02)], (0, -.05, 0), Z, sg(88)); W.solid(h); W.lips(h, .05, .018, 'paint', False); h.tube(W.ring(0), .016, 5 if hi else 3); [h.rivets(W.ring(v), lambda p: V((p.x, p.y, .1)).normalized(), .17, .013) for v in (.035, .97)]
    E = [p for p in W.cut if p.z < H-.01]; cc = sum(W.cut, V())/len(W.cut); E = sorted(E, key=lambda p: math.atan2(p.x, -(p.z-cc.z))); h.tube(E, .010, 5 if hi else 3)
    # the plate between the slots: a round-cornered frame, two hinged lids in it, a rope's clip between them
    F = F_(W.face(0, 1.66), W.nf, W.uf); rr = [(cx+.10*math.cos(t), cy+.10*math.sin(t)) for cx, cy, t0 in ((.40, .36, 0), (-.40, .36, pi/2), (-.40, -.36, pi), (.40, -.36, 1.5*pi)) for t in [t0+pi/2*i/4 for i in range(5)]]; h.tube([F @ V((u, v, .012)) for u, v in rr], .022, 6 if hi else 3, closed=True); h.plate([F @ V((u*.98, v*.98, .012)) for u, v in rr], W.nf, .02)
    for e in (-1, 1): h.box((.25, .40, .055), F @ Matrix.Translation(V((e*.27, .22, .012))), c=.014 if hi else 0); h.box((.25, .36, .055), F @ Matrix.Translation(V((e*.27, -.20, .012))), c=.014 if hi else 0); h.tube([F @ V((e*.27-.15, .01, .065)), F @ V((e*.27+.15, .01, .065))], .016, 7 if hi else 3, 'dark')
    h.tube([F @ V((0, v, .04)) for v in (-.36, .36)], .010, 5 if hi else 3, 'dark')
    for q in (-1, 1):
        for y in (.55, -1.05): strapwall(h, W, q, y)
        rail_rungs(h, W, q, -1.45); D, n = W.wall(q, -.35, .48); M = F_(D-n*.015, n, Z-n*n.z); h.box((.66, 1.40, .05), M, c=.03 if hi else 0); h.box((.54, 1.26, .03), M @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, M @ V((a*.30, b, .05)), n, .013, .011, False) for a in (-1, 1) for b in (-.6, -.2, .2, .6)]; grab(h, M @ Matrix.Translation(V((.18, 0, .075))), .2, .06, .011)
        P = [W.wall(q, lerp(.25, -.95, i/4), .88) for i in range(5)]; h.tube([P[0][0]]+[p+n_*.08 for p, n_ in P]+[P[-1][0]], .014, 6 if hi else 3, 'rail')
        cowl(h, V((q*1.85, -.35, H)), .13, .20); hatch(h, V((q*1.0, -1.45, H)), .70, .70); eye(h, V((q*2.15, .35, H)), Z, Y, .07); eye(h, V((q*1.45, -2.05, H)), Z, Y, .07); post(h, V((q*.62, -.35, H)), .30, .045)
        rope(h, [V((q*2.35*math.sin(a), -.25+2.30*math.cos(a), H)) for a in (1.35, 1.75, 2.15, 2.55, 2.95)], .60, 1.1)
    for y in (-.05, -1.0): w = 2.38 if y > -.5 else 2.25; h.bar([V((-w, y, H)), V((w, y, H))], Z, .14, .012); [h.rivets([V((-w+.06, y+e, H+.012)), V((w-.06, y+e, H+.012))], Z, .17, .013) for e in (-.04, .04)]
    booth(h, V((0, -.55, H)), .60, .54, .24); dome(h, V((0, -1.9, H)), .15, .2); backdoor(h, -2.79, 0, 1.28, V((0, -1, .05)).normalized())
    for x in GX:
        o = T0+X*x; shutter(g, T0, x, R, .305, -22, 104, 'paint'); g.lathe([(0, R-.12), (.235, R-.12), (.235, R+.015), (.225, R+.03), (0, R+.03)], o, Y, sg(36)); hi and bolts(g, o+Y*(R+.025), Y, .222, 12, .010, .009)
    pr = [(.19, .5), (.205, .60), (.202, 1.95), (.194, 2.00), (.184, 3.85), (.194, 3.88), (.194, 3.98), (.172, 4.02), (.150, L-.40), (.146, L-.30), (.158, L-.20), (.158, L-.03), (.152, L)]; bars = [gun('Barrel_Recoil_'+'LR'[i], T0+X*x, pr, .0762, hoops=()) for i, x in enumerate(GX)]
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L*.92, L-.05))
