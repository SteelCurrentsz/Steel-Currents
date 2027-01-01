"""21-inch torpedo tubes of the British destroyers, trained bodily: the quadruple set of the I, L and war classes (this file's build) and the quintuple one of the J, K and N classes (rntubes5.py). The barrels' joints, the half-round hoods at their mouths, the round steering shield with its long window and the side plates off three
photographs of a new twin mounting in Portsmouth Dockyard; number and spacing off this game's own earlier mount (rndd.py qr4). The outside only: the barrels are plain pipes, the torpedoes plain solids."""
from smallguns import *
from jturret import loft
HT, R, D = 1.10, .295, .74; YB, YF, YC, YM = -3.05, 2.15, 3.25, 4.55                                     # axis, radius, spacing; breech, where the full pipe ends, the collar on the hood, its lip
def spec(n, name, **k): return dict(dict(name=name, category='Torpedo tubes', caliber_mm=533, bore_length_m=7.5, barrel_count=n, spacing=D, trunnion=(0, 0, HT), muzzle=YM, recoil=0, elev=(0, 0), traverse=(-180, 180), view=1.0, centre=(0, .7, 1.25), ortho=10, side=(0, .6, .4),
    hero=(-6.8, 10.6, 4.0), hero2=(6.0, 11.0, 2.2), rear=(-5.6, -7.6, 4.6), show=0, check_elev=True, clear_r=0, gap=.004, mz=1.3, train_check=True), **k)
SPEC = spec(4, '21-inch quadruple torpedo tubes, QR (British destroyers)')
NB = [20]                                                                                                   # bolts to a joint; fewer where five barrels share one piece of the game's
def tube(h, g, x, d):
    """One barrel, d the distance it is set back."""
    hi = not U.LOD; sg = U.sg; o = V((x, 0, HT)); q = 1 if x > 0 else -1; yf, yc, ym = YF-d, YC-d, YM-d; n = 24 if hi else 10; h.lathe([(0, YB+.07), (R, YB+.07), (R, yf), (R-.016, yf), (R-.016, yf-.30), (0, yf-.30)], o, Y, sg(30))
    # the hood: the upper half of the pipe carried on, a strake along each lower edge, its lip rolled, the collar standing round its crown, the rail inside that the fish hangs from
    a0 = -.10; A = [lerp(a0, pi-a0, i/n) for i in range(n+1)]; P = lambda a, r, y: o+V((r*math.cos(a), y, r*math.sin(a)))
    for r, s in ((R, 1), (R-.016, -1)): VS = [P(a, r, y) for y in (yf-.02, yc, ym) for a in A]; m = n+1; h.add(VS, [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i)[::-s] for j in range(2) for i in range(n)])
    h.tube([P(a, R-.008, ym) for a in A], .019, 7 if hi else 3); [h.tube([P(a, R-.004, yf-.05), P(a, R-.004, ym)], .021, 7 if hi else 3) for a in (A[0], A[-1])]; h.box((.07, ym-yf, .030), F_(o+V((0, (ym+yf)/2, R-.014)), -Z, Y), c=0)
    B = [lerp(.02*pi, .98*pi, i/n) for i in range(n+1)]; loft(h, [[P(a, r, yc+y) for r, y in ((R-.004, -.03), (R+.055, -.012), (R+.055, .012), (R-.004, .03))] for a in B])
    if hi: [h.rivets([P(a, R, y) for y in (yf+.14, yc-.12)], lambda p: p-V((x, p.y, HT)), .16, .010) for a in (.10, .55, pi-.10, pi-.55)]; [h.rivets([P(a, R, y) for y in (yc+.12, ym-.14)], lambda p: p-V((x, p.y, HT)), .18, .010) for a in (.10, pi-.10, .7, pi-.7)]
    hi and grab(h, F_(P(pi/2-.25, R, ym-.22), P(pi/2-.25, 1, 0)-o, X), .22, .07, .012); F = F_(P(pi/2+.42, R-.005, ym-.34), P(pi/2+.42, 1, 0)-o, Y); h.box((.10, .16, .035), F, c=.008 if hi else 0); h.lathe([(0, -.06), (.030, -.06), (.030, .06), (0, .06)], F @ V((0, 0, .055)), F.to_3x3() @ X, sg(12), 'dark'); h.lathe([(0, 0), (.022, 0), (.022, .07), (0, .07)], F @ V((0, .05, .03)), F.to_3x3() @ Z, sg(10), 'dark')
    # the joints of the pipe, pairs of flanges with their bolts, a band between
    for y in ((-1.55, .55, 1.25, yf) if hi else (.55, 1.25, yf)):
        for s in (-1, 1):
            if y == yf and s > 0: continue
            h.lathe([(R-.004, y+.002*s), (R+.040, y+.002*s), (R+.040, y+.026*s), (R-.004, y+.026*s)][::s], o, Y, sg(30)); bolts(h, o+Y*(y+.026*s), Y*s, R+.021, NB[0], .013, .012)
    # the breech: ring, domed door, its clamps, hinge and handle; the bottle on the crown that throws the fish out, its valve and pipe
    h.lathe([(R, YB+.26), (R+.014, YB+.25), (R+.036, YB+.12), (R+.036, YB+.05), (R+.010, YB+.035), (R-.03, YB+.035)], o, Y, sg(30)); h.lathe([(0, YB-.15), (.08, YB-.145), (.17, YB-.115), (.24, YB-.060), (.275, YB+.0), (R+.004, YB+.008), (R+.004, YB+.05), (0, YB+.05)], o, Y, sg(30)); h.lathe([(0, 0), (.055, 0), (.055, .03), (.035, .045), (0, .045)], o+Y*(YB-.145), -Y, sg(16), 'dark')
    if hi:
        for k in range(8): a = 2*pi*(k+.5)/8; v = V((math.cos(a), 0, math.sin(a))); h.box((.055, .11, .034), F_(o+v*(R+.008)+Y*(YB+.030), v, Y), c=.008); hexb(h, o+v*(R+.042)+Y*(YB+.030), v, .014, .014, False)
        h.lathe([(0, -.15), (.018, -.15), (.018, .15), (0, .15)], o+V((q*(R+.046), YB+.02, 0)), Z, 10, 'gun'); [h.box((.17, .045, .05), F_(o+V((q*(R-.02), YB+.03, z)), -Y, Z), c=.007) for z in (.10, -.10)]; grab(h, F_(o+V((-q*.17, YB-.100, 0)), -Y, X), .16, .05, .010)
    f = V((x, 0, HT+R+.125)); h.lathe([(0, -2.75), (.05, -2.74), (.09, -2.68), (.105, -2.60), (.105, -1.92), (.09, -1.84), (.05, -1.78), (0, -1.77)], f, Y, sg(20)); [h.box((.17, .06, .07), F_((x, y, HT+R-.02), Z, Y), c=.01 if hi else 0) for y in (-2.50, -2.02)]; hi and [h.bar([V((x+.111*math.cos(a), y, f.z+.111*math.sin(a))) for a in [pi*i/8 for i in range(9)]], lambda i: V((math.cos(pi*i/8), 0, math.sin(pi*i/8))), .04, .009) for y in (-2.50, -2.02)]
    h.lathe([(0, 0), (.055, 0), (.055, .09), (.035, .11), (.035, .15), (0, .15)], (x, -1.68, HT+R-.01), Z, sg(14)); wheel(h, (x, -1.68, HT+R+.17), Z, .07, 3, 'rail', .008) if hi else None; hi and line(h, [(x, -1.77, f.z), (x, -1.72, f.z), (x, -1.68, HT+R+.06)], .018)
    h.bar([V((x, -1.40, HT+R-.006)), V((x, yc-.06, HT+R-.006))], Z, .09, .020); case(h, (x-.07, 1.50, HT+R-.02), (x+.07, 1.80, HT+R+.11), bolted=Z)
    g.lathe([(0, yf-.29), (.243, yf-.29), (.243, yf+.05), (.240, yf+.26), (.226, yf+.46), (.180, yf+.60), (.110, yf+.70), (.05, yf+.735), (0, yf+.74)], o, Y, sg(26), 'gun')
def shield(h, y0, z0, rs=.64):
    """The steersman's round shield: an open-topped drum, its long window all round the front under a hood, open behind; within it his gear."""
    hi = not U.LOD; sg = U.sg; n = 36 if hi else 16; t = .012; kk = 7 if hi else 3; zt = DT+1.12; w0, w1 = zt-.50, zt-.28; B0, B1 = -.32*pi, 1.32*pi; W0, W1 = .10*pi, .90*pi; A = sorted(set([lerp(B0, B1, i/n) for i in range(n+1)]+[W0, W1])); A = [a for i, a in enumerate(A) if a in (W0, W1) or min(abs(a-W0), abs(a-W1)) > .03]; P = lambda a, r, z: V((r*math.cos(a), y0+r*math.sin(a), z)); m = len(A)
    def band(za, zb, idx):
        for r, s in ((rs, 1), (rs-t, -1)): VS = [P(A[i], r, z) for z in (za, zb) for i in idx]; k = len(idx); h.add(VS, [(i, i+1, k+i+1, k+i)[::s] for i in range(k-1)])
    i0, i1 = A.index(W0), A.index(W1); al = list(range(m)); band(z0, w0, al); band(w1, zt, al); band(w0, w1, al[:i0+1]); band(w0, w1, al[i1:])
    h.tube([P(a, rs-.006, zt) for a in A], .014, kk); [h.tube([P(a, rs-.006, z0), P(a, rs-.006, zt)], .014, kk) for a in (B0, B1)]; C = [a for a in A if W0 <= a <= W1]
    for z, s in ((w0, -1), (w1, 1)): loft(h, [[P(a, rs-.01, z), P(a, rs+.10, z+s*.02), P(a, rs+.10, z+s*.034), P(a, rs-.01, z+s*.014)][::-s] for a in C])
    [h.plate([P(a, rs-.01, w0-.01), P(a, rs+.10, w0-.03), P(a, rs+.10, w1+.03), P(a, rs-.01, w1+.01)], V((-math.sin(a), math.cos(a), 0))*(-1 if a < pi/2 else 1), .012) for a in (W0, W1)]; [loft(h, [[P(a, rs-.03, w0), P(a, rs-.03, w1), P(a, rs-.036, w1), P(a, rs-.036, w0)] for a in [lerp(u, v, i/4) for i in range(5)]], 'glass') for u, v in ((.36*pi, .64*pi),)]; [h.bar([P(a, rs-.02, w0), P(a, rs-.02, w1)], V((math.cos(a), math.sin(a), 0)), .04, .02) for a in (.36*pi, .64*pi)]
    if hi: [h.rivets([P(a, rs, z) for a in A], lambda p: p-V((0, y0, p.z)), .12, .009) for z in (zt-.05, w0-.07)]; [h.rivets([P(a, rs, z0+.15), P(a, rs, w0-.10)], V((math.cos(a), math.sin(a), 0)), .12, .009) for a in (B0+.06, B1-.06, .0, pi)]; [h.tube([P(a, rs, zt-.10), P(a, rs+.0, zt+.05), P(a, rs+.03, zt+.09), P(a, rs+.05, zt+.04)], .012, 6) for a in (.05*pi, .95*pi)]
    # his seat, the two wheels, the sight on its column with its deflection bar
    h.lathe([(0, 0), (.11, 0), (.11, .03), (.07, .05), (.06, .62), (.08, .64), (.08, .70), (0, .70)], (0, y0+.22, DT), Z, sg(20)); case(h, (-.13, y0+.12, DT+.44), (.13, y0+.34, DT+.62), c=.02); [wheel(h, (e*.20, y0+.08, DT+.52), -Y, .13, 4) for e in (-1, 1)]; h.bar([V((-.26, y0+.24, DT+.70)), V((.26, y0+.24, DT+.70))], Z, .05, .025); scope(h, (0, y0+.24, DT+.78), l=.34, r=.026); pad(h, (0, y0-.22, DT+.40), post=DT, a=.17, rest=.26)
DT = HT+R+.13
def mount(n, S, back=None):
    hi = not U.LOD; NB[0] = 20 if n < 5 else 10; sg = U.sg; T0 = V(S['trunnion']); base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); LN = [(i-(n-1)/2)*D for i in range(n)]; xo = LN[-1]; q_ = 60 if hi else 24; back = back or [0]*n; rb = 1.20; c = .010 if hi else 0; kk = 7 if hi else 3
    base.lathe([(rb-.46, 0), (rb, 0), (rb, .035), (rb-.03, .045), (rb-.09, .05), (rb-.12, .09), (rb-.13, .19), (rb-.09, .205), (rb-.09, .24), (rb-.46, .24)], (0, 0, 0), Z, q_); hi and bolts(base, (0, 0, .045), Z, rb-.05, 26, .018, .018); h.lathe([(rb-.50, .248), (rb-.05, .248), (rb-.05, .295), (rb-.08, .305), (rb-.15, .31), (rb-.15, .40), (rb-.50, .40)], (0, 0, 0), Z, q_); teeth(h, (0, 0, .252), Z, rb-.035, .034, 84, .016)
    # the bed: fore and aft girders and the cradles across them with their caps between the barrels
    for q in (-1, 1): x = q*(xo-.10); [cub(h, (x-a, -2.0, z0), (x+a, 1.75, z1), c=.008) for a, z0, z1 in ((.085, .40, .43), (.012, .42, HT-R-.02), (.085, HT-R-.045, HT-R-.015))]; hi and [h.plate([V((x-.08, y, .43)), V((x+.08, y, .43)), V((x+.08, y, HT-R-.045)), V((x-.08, y, HT-R-.045))], Y, .012) for y in (-1.95, -1.3, -.5, .3, 1.0, 1.7)]
    for y in (-1.90, -.75, .90, 1.62):
        up = [(-xo-R-.045, HT+.05)]; [up.extend([(x+(R+.003)*math.cos(a), HT+(R+.003)*math.sin(a)) for a in [lerp(pi, 2*pi, j/(12 if hi else 6)) for j in range(13 if hi else 7)]]) for x in LN]; up += [(xo+R+.045, HT+.05), (xo+R+.045, HT-.14), (xo+.10, HT-R-.10), (-xo-.10, HT-R-.10), (-xo-R-.045, HT-.14)]; h.plate([V((x, y+.03, z)) for x, z in up], Y, .06)
        for i in range(n-1): x = (LN[i]+LN[i+1])/2; G = D/2-R+.03; h.plate([V((x+a, y+.022, HT+z)) for a, z in ((-G-.03, .17), (G+.03, .17), (G-.01, .0), (-G+.01, .0))], Y, .044); hi and [hexb(h, V((x+a, y+.022, HT+z)), Y, .013, .012, False) for a in (-.04, .04) for z in (.05, .13)]
        for q in (-1, 1): case(h, (min(q*(xo+R-.01), q*(xo+R+.085)), y-.07, HT-.04), (max(q*(xo+R-.01), q*(xo+R+.085)), y+.07, HT+.07), bolted=Z)
    for x, d in zip(LN, back): tube(h, g, x, d)
    # the side plates the loaders stand on, chequered, with their bearers and a post and box at the after end
    for q in (-1, 1):
        p = lambda x, y, z: V((q*x, y, z)); X0 = xo+R+.02; zp = HT-R-.02; h.plate([p(X0-.25, .85, zp), p(X0+.14, .85, zp), p(X0+.46, .35, zp), p(X0+.46, -.95, zp), p(X0+.14, -1.45, zp), p(X0-.25, -1.45, zp)], Z, .016, 'tread'); [h.plate([p(xo-.10, y, zp-.016), p(X0+.44, y, zp-.016), p(X0+.44, y, zp-.06), p(xo-.10, y, zp-.20)], Y, .016) for y in (.30, -.30, -.90)]; h.bar([p(X0+.14, .85, zp-.03), p(X0+.46, .35, zp-.03), p(X0+.46, -.95, zp-.03), p(X0+.14, -1.45, zp-.03)], lambda i: (q, (1, .2, -.2, -1)[i], 0), .05, .010)
        h.tube([p(X0+.16, -.62, zp), p(X0+.16, -.62, zp+.58)], .030, sg(12)); case(h, p(X0+.02, -.86, zp+.58), p(X0+.30, -.38, zp+.76), c=.03, bolted=Z); hi and eye(h, p(X0+.20, .55, zp+.01), Z, Y, .05); wheel(h, p(X0+.16, -.34, zp+.66), Y, .12, 4)
        h.tube([p(X0+.40, .28, zp), p(X0+.40, .28, zp+.90), p(X0+.40, -.20, zp+.90), p(X0+.40, -.20, zp)], .015, kk, 'rail')
    h.lathe([(0, 0), (.13, 0), (.13, .05), (.11, .06), (.11, .40), (.08, .44), (0, .44)], (-.25, -1.45, .60), Y, sg(22)); case(h, (-.42, -1.02, .42), (-.08, -.80, .78), c=.02, bolted=(0, -1, 0))
    # the steering place amidships: its floor over the barrels, the round shield, the after step
    y0 = -.10; h.plate([V((.72*math.cos(a), y0+.72*math.sin(a), DT)) for a in [2*pi*i/(28 if hi else 12) for i in range(28 if hi else 12)]], Z, .018, 'tread'); [h.bar([V((-.66, y0+y, DT-.05)), V((.66, y0+y, DT-.05))], Z, .07, .035) for y in (-.30, .30)]; [h.lathe([(0, 0), (.04, 0), (.04, .12), (0, .12)], (x, y0+y, HT+R-.02), Z, sg(10)) for x in LN if abs(x) < .8 for y in (-.30, .30)]; shield(h, y0, DT-.10)
    h.plate([V((x, y, HT+R+.045)) for x, y in ((-.55, -.84), (.55, -.84), (.55, -1.30), (-.55, -1.30))], Z, .016, 'tread'); [h.box((.06, .40, .05), Matrix.Translation(V((x, -1.07, HT+R-.02))), c=0) for x in LN if abs(x) < .6]
    hi and [line(h, [(x, -1.50, HT+R+.05), (x*.8+.05, -1.38, HT+R+.03), (x*.5, -1.0, HT+R+.06)], .014) for x in LN]
    # the sync bar athwart the breeches that opens them together
    h.tube([V((-xo-.10, -1.58, HT+R+.20)), V((xo+.10, -1.58, HT+R+.20))], .018, kk, 'rail'); [h.tube([V((x+.09, -1.58, HT+R+.20)), V((x+.09, -1.58, HT+R-.02))], .014, kk, 'rail') for x in LN]
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g], spec=S, trunnion=T0, muzzles=[V((x, YM-d, HT)) for x, d in zip(LN, back)], tips=[(f'Muzzle_Tip_0{i+1}', V((x, YM-back[i], HT)), 'Elev_Group') for i, x in enumerate(LN)], soot=(40, 50))
def build(): return mount(4, SPEC)
