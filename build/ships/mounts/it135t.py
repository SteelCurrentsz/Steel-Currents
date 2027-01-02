"""135 mm/45 triple turret, OTO 1937, of the rebuilt Andrea Doria and Caio Duilio: off a photograph of two of them on the Doria's deck (the flat face with its foot corners cut off, the three deep slots in heavy riveted frames whose heads stand up over the roof, the collar at each gun, the sighting window in the flank, the broad riveted ring it turns on, the raft lashed down on the roof), with what the photograph hides taken from the maker's section of the twin turret. The outside only."""
from itturret import *
def spec(name, n, gap, **k): return dict(dict(name=name, category='Secondary battery', caliber_mm=135, bore_length_m=6.075, barrel_count=n, spacing=gap, trunnion=(0, .21, 2.02), muzzle=5.19, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.3, centre=(0, .7, 1.7), ortho=17, side=(0, .8, 1.5), hero=(-6.2, 7.4, 3.0), hero2=(5.9, 7.2, 3.3), rear=(-5.2, -7.4, 3.9), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.9), **k)
SPEC = spec('135 mm/45 triple turret, OTO 1937 (Duilio class)', 3, 1.33)
GX = (-1.33, 0, 1.33); Z0 = .52
class House(Shell):
    def slot(s, g, w=None, out=0):
        "the slot as the photograph has it: square at the foot, its corners only just rounded"
        O = Shell.slot(s, g, w, out); w = w or s.w; k = 12 if not U.LOD else 5; z0 = s.low; c = V((g, s.fy(z0), z0))+s.uf*s.w; r = s.w*.24+(w-s.w); m = k//2+(k % 2); f = lambda t: V((w-r+r*math.cos(t), -(w-r)-r*math.sin(t)))
        R_ = [f(pi/2*i/(m-1)) for i in range(m)]; P = ([V((w, 0))] if k % 2 == 0 else [])+R_+[V((-p.x, p.y)) for p in R_[::-1]]; return O[:1]+[c+X*p.x+s.uf*p.y for p in P]+O[k+2:]
def walls(O, toe, top, GX, w, low, high, crest=(-1.79, 2.96), rear=2.66):
    "O: the plan's corners (y, half width), rear to front; the walls stand upright, the roof climbs from the face to its crest and falls aft"
    yr = O[0][0]; rz = lambda y: lerp(crest[1], top[1], (y-crest[0])/(top[0]-crest[0])) if y > crest[0] else lerp(rear, crest[1], (y-yr)/(crest[0]-yr))
    return House([(y, toe[1], x, rz(y)-.05, x-.05, rz(y)) for y, x in O], toe, (toe[2], top[1]-.05), (top[0], top[1], toe[2]-.05), GX, w, low, high)
A = walls([(-4.30, 1.15), (-4.03, 2.45), (-1.79, 3.00), (-.40, 3.18), (.45, 3.02)], (2.16, Z0, 2.40), (1.80, 2.76), GX, .385, .68, 1.38)
def turret(S, A, GX, ring_, raft=True, bottles=True, plinth=None):
    hi = not U.LOD; sg = U.sg; kk = 7 if hi else 3; T0 = V(S['trunnion']); TY, TZ = T0.y, T0.z; L = S['muzzle']; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); bars = []; cb = .012 if hi else 0; B = lambda n, u, p: F_(p, n, u); R = ring_; yk = A.YR/-4.30
    # the ring on the deck, rows of rivets round it, the plate the house stands on
    base.lathe([(R-.9, 0), (R, 0), (R, .05), (R-.05, .07), (R-.05, .20), (R-.12, .22), (R-.9, .22)], (0, 0, 0), Z, sg(96)); hi and base.rivets([V(((R-.05)*math.cos(a), (R-.05)*math.sin(a), .135)) for a in [2*pi*i/110 for i in range(111)]], lambda p: V((p.x, p.y, 0)).normalized(), .17, .014)
    h.lathe([(0, .235), (R-.14, .235), (R-.14, .36), (R-.20, .39), (0, .39)], (0, 0, 0), Z, sg(96)); hi and h.rivets([V(((R-.14)*math.cos(a), (R-.14)*math.sin(a), .30)) for a in [2*pi*i/110 for i in range(111)]], lambda p: V((p.x, p.y, 0)).normalized(), .17, .014)
    zf = A.toe[1]; P_ = [(p.x, p.y) for p in A.F]; P_ = P_+[(-x, y) for x, y in P_[::-1]]; zt = plinth or zf; h.plate([V((x*.985, y*.985, zf+.005)) for x, y in P_], Z, zf-.36)
    if plinth: pass
    A.solid(h, .020)
    for x in GX:
        well(h, A, x, TY-.72, min(A.top(0, -.62).z, A.top(0, -.3).z)-.14)
        O = A.slot(x, A.w+.055); n = len(O)//2+1; nn = lambda i: A.nf if i < n else A.nr
        # the frame round the slot: a heavy flat edge, its rivets; the head of it a hood that stands up over the roof's front edge
        h.tube([p+nn(i)*.012 for i, p in enumerate(O)], .040, kk, closed=True); hi and h.rivets([p+A.nf*.002 for p in A.slot(x, A.w+.125)[:n]], A.nf, .15, .014)
        for e in (-1, 1): a, b = A.topp[0]-.02, A.topp[0]-A.high+.10; h.plate([V((x+e*(A.w+.05), y, z)) for y, z in ((a+.10, A.topp[1]-.30), (a+.16, A.topp[1]-.05), (a+.06, A.topp[1]+.17), (a-.04, A.topp[1]+.22), (b, A.top(0, b).z+.22), (b, A.top(0, b).z-.02), (a-.05, A.topp[1]-.05))], X*e, .035)
        a, b = A.topp[0]-.02, A.topp[0]-A.high+.10; h.plate([V((x+e*(A.w+.085), b-.03, A.top(0, b).z+z)) for e, z in ((-1, -.02), (1, -.02), (1, .235), (-1, .235))], -Y, .035); h.box((A.w*2+.17, .22, .03), F_((x, b+.07, A.top(0, b).z+.235), Z, Y), c=cb); h.box((A.w*2+.16, .24, .035), F_((x, b-.20, A.top(0, b-.2).z), A.rn(b-.2), Y), c=cb); hi and [hexb(h, V((x+s*(A.w*.8), b-.20, A.top(0, b-.2).z+.035)), Z, .014, .012, False) for s in (-1, 0, 1)]
        C = V((0, TY, TZ)); shutter(g, C, x, .60, A.w-.03, -100, 100, 'dark')
        o = T0+X*x; g.lathe([(0, .60), (.265, .60), (.265, 1.00), (.235, 1.06), (.200, 1.08)], o, Y, sg(36), 'gun'); hi and bolts(g, o+Y*1.00, Y, .235, 12, .014, .010); g.lathe([(0, 0), (.055, 0), (.055, .05), (0, .06)], o+V((.19, .94, -.19)), Y, sg(16), 'dark')
        r = [(.150, .55), (.190, .58), (.190, 2.30), (.182, 2.33), (.168, 3.3), (.124, L-.34), (.120, L-.20), (.120, L-.13), (.142, L-.10), (.142, L-.02), (.134, L)]
        bars.append(gun('Barrel_Recoil_'+('LCR' if len(GX) == 3 else 'LR')[len(bars)], o, r, .0675, lip=.02))
    for q in (-1, 1):
        # joints, rivets, the sighting window with its box, rungs, the door, a handrail
        K_ = [V((q*p.x, p.y, p.z)) for p in A.K]; F0 = [V((q*p.x, p.y, p.z)) for p in A.F]
        for i in range(1, len(F0)-1): N = ((F0[i+1]-F0[i]).cross(Z)+(F0[i]-F0[i-1]).cross(Z)).normalized(); N = N if N.x*q > 0 else -N; seam(h, F0[i]+Z*.05, K_[i]-Z*.04, N, .012)
        for a, b, c, d in zip(F0[1:], F0[2:], K_[1:], K_[2:]):
            N = (b-a).cross(Z).normalized(); N = N if N.x*q > 0 else -N
            if hi: h.rivets([a.lerp(b, .03)+Z*.08, a.lerp(b, .97)+Z*.08], N, .18, .016); h.rivets([c.lerp(d, .03)-Z*.05, c.lerp(d, .97)-Z*.05], N, .18, .016); h.rivets([a.lerp(b, .96)+Z*.08, c.lerp(d, .96)-Z*.05], N, .18, .016)
        p, n = A.at(q, 1.50, .56); F = F_(p, n, Z); h.box((.52, .46, .10), F, c=.03 if hi else 0); h.box((.34, .30, .006), F @ Matrix.Translation(V((0, 0, .10))), 'bore'); h.box((.56, .04, .22), F @ Matrix.Translation(V((0, .26, 0))), c=cb); hi and [hexb(h, F @ V((a*.215, b*.185, .10)), n, .014, .012, False) for a in (-1, 1) for b in (-1, 1)]; hi and h.lathe([(0, .101), (.07, .101), (.07, .112), (0, .112)], p, n, 18, 'glass')
        p, n = A.at(q, -.95*yk, .0); [grab(h, F_(A.at(q, -.95*yk, v)[0], n, Z), .34, .10, .014) for v in ((.14, .28, .42, .56, .70, .84) if hi else (.14, .42, .70))]
        p, n = A.at(q, -2.75*yk, .46); D = F_(p, n, Z); h.box((.74, 1.60, .04), D, c=.03 if hi else 0); h.box((.62, 1.48, .035), D @ Matrix.Translation(V((0, 0, .038))), c=.03 if hi else 0); hi and [hexb(h, D @ V((a_*.34, b_*.35, .04)), n, .016, .020, False) for a_ in (-1, 1) for b_ in (-2, -1, 0, 1, 2)]; grab(h, D @ Matrix.Translation(V((.20*q, 0, .072))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012)
        R_ = [A.at(q, y, .86) for y in (.35, -.35)]; h.tube([R_[0][0], R_[0][0]+R_[0][1]*.08, R_[1][0]+R_[1][1]*.08, R_[1][0]], .014, kk, 'rail')
        xe = A.half(-1.8*yk)-.5; cowl(h, A.top(q*xe, -1.45*yk-.1*(1-yk)), .16, .26); (yk > .9 or q > 0) and hatch(h, A.top(q*(xe-.75)*(yk > .9), -2.55*yk-.1*(1-yk)), .66, .66, A.rn(-2.5*yk)); [eye(h, A.top(q*(A.half(y)-.18), y), A.rn(y), Y, .055) for y in (1.3, -3.6*yk)]; hi and h.rivets([A.top(q*(A.half(y)-.09), y)+A.rn(y)*.0 for y in (1.6, .45, -.3, -1.40*yk-.35*yk)], Z, .20, .016)
        periscope(h, A.top(q*.34, -1.05*yk), .12, .32); louvres(h, V((q*A.F[0].x*.55, A.YR-.002, lerp(zf, A.R[0].z, .72))), -Y, .62, .42)
    for y in (-.62, -1.79*yk): a, b = A.top(-A.half(y)+.06, y), A.top(A.half(y)-.06, y); h.bar([a+Z*.002, b+Z*.002], Z, .09, .012); hi and h.rivets([a+Z*.014, b+Z*.014], Z, .2, .016)
    if bottles:                                                     # the cabinet on the back with its bottles
        zb, zh = zf+.12, A.R[0].z-zf-.30; h.box((1.05, .30, .05), F_((0, A.YR-.15, zb), Z, Y), c=0); h.box((1.05, .30, .05), F_((0, A.YR-.15, zb+zh), Z, Y), c=0); [h.lathe([(0, .05), (.13, .05), (.13, zh-.30), (.07, zh-.18), (.04, zh-.16), (.04, zh-.04), (0, zh-.04)], (x, A.YR-.155, zb), Z, sg(22)) for x in (-.33, 0, .33)]; [h.bar([V((-.5, A.YR, z)), V((-.5, A.YR-.30, z)), V((.5, A.YR-.30, z)), V((.5, A.YR, z))], Z, .05, .012) for z in (zb+zh*.3, zb+zh*.65)]
    if raft: y = A.topp[0]-A.high-1.02; floatr(h, F_(A.top(0, y)+Z*.05, A.rn(y), Y), w=min(3.6, 2*A.half(y)-1.0), t=1.15, r=.20) if 0 else floatr(h, F_(A.top(0, -3.05)+Z*.03, A.rn(-3.0), Y), w=2.7, t=1.15, r=.20)
    return dict(apart=1, fold=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.5, L-.02))
from frturret import well
from flatturret import floatr, louvres
def build(): return turret(SPEC, A, GX, 3.15)
