"""The Harpoon's four-canister launcher, the Mark 141 the United States Navy bolts to a deck. Off photographs of USS New Jersey's in
her museum and of USS Paul Hamilton's alongside. It neither trains nor lifts: four round canisters lashed two over two to a slanted
frame. The outside only, for the game: each canister is one plain shut solid with nothing in it."""
from mountkit import *
import mountkit as U
from bofors import cub, pipe, X, Y, Z
def bolt(p, at, n, r=.012, mat='paint'): U.LOD or p.rivet(V(at)+V(n).normalized()*.003, n, r*1.1)
EL = math.radians(35); D = V((0, math.cos(EL), math.sin(EL))); N = V((0, -math.sin(EL), math.cos(EL))); T0 = V((0, .12, 2.14)); R, GX, GD, E = .275, .70, .70, 2.35          # the canister, how far apart they lie, half its length
ST = (1.08, .10, -1.42); CANS = [(i*GX/2, j*GD/2) for j in (1, -1) for i in (-1, 1)]; W = GX/2+R; BOT = -GD/2-R-.115                   # the three stations that hold them; the frame's top face
P = lambda x, t, d: T0+X*x+D*t+N*d
SPEC = dict(name='Harpoon canister launcher, Mark 141', category='Missile launcher', caliber_mm=343, bore_length_m=4.7, barrel_count=4, spacing=GX, trunnion=tuple(T0), muzzle=E, recoil=0, elev=(0, 0), traverse=(0, 0),
            view=1.0, centre=(0, .0, 2.0), ortho=6.4, side=(0, .05, 1.95), hero=(-7.6, 9.9, 2.0), hero2=(8.4, 9.3, -.5), rear=(-7.9, -7.6, 3.0), show=0, check_elev=False, clear_r=0, gap=.004, mz=1.4)
S = SPEC
def ibeam(p, a, b, n, w, h, t=.014, mat='paint'):
    """A rolled section from a to b, its web standing along n."""
    a, b, n = V(a), V(b), V(n); ax = (b-a).normalized(); n = (n-ax*n.dot(ax)).normalized(); s = ax.cross(n)
    for e in (1, -1): p.bar([a+n*e*(h/2-t), b+n*e*(h/2-t)], n*e, w, t, mat)
    p.bar([a-s*t/2, b-s*t/2], s, h-2*t+.004, t, mat)
def can(g, x, d):
    """One canister: its tube, the flanges its lengths are bolted at, a cover either end in its clamp ring."""
    hi = not U.LOD; sg = U.sg(32); o = P(x, 0, d); th = lambda a: X*math.cos(a)+N*math.sin(a)
    g.lathe([(0, -E+.035), (R-.012, -E+.035), (R-.012, -1.93), (R, -1.90), (R, E-.05), (0, E-.05)], o, D, sg)
    g.lathe([(0, -.014), (.15, -.010), (.235, .004), (.246, .020), (.246, .06), (0, .06)], o+D*(-E), D, sg, 'cover'); g.lathe([(0, E-.06), (.262, E-.06), (.262, E-.004), (.255, E+.004), (.16, E+.013), (0, E+.018)], o, D, sg, 'cover')
    for y0, y1, r in ((-E+.005, -E+.060, R+.016), (E-.075, E+.000, R+.022)): g.lathe([(R-.040, y0), (r-.006, y0), (r, y0+.006), (r, y1-.006), (r-.006, y1), (R-.018, y1)], o, D, sg)
    for y in (1.66, .66, -.90) if hi else (1.66, -.9): g.lathe([(R-.006, y-.030), (R+.026, y-.030), (R+.026, y-.003), (R+.020, y), (R+.026, y+.003), (R+.026, y+.030), (R-.006, y+.030)], o, D, sg)
    if not hi: return
    for y in (1.66, .66, -.90):
        for k in range(20): a = 2*pi*(k+.5)/20; [bolt(g, o+th(a)*(R+.013)+D*(y+e*.030), D*e, .0125) for e in (-1, 1)]
    g.lathe([(R+.018, E-.050), (R+.032, E-.047), (R+.032, E-.028), (R+.018, E-.025)], o, D, sg, 'gun')                                     # the band that clamps the front cover, its two latches
    for a in (.18, pi-.18): c = o+th(a)*(R+.030)+D*(E-.037); g.box((.060, .050, .026), frame(c-th(a)*.006, th(a), D), 'gun', c=.005); g.tube([c+D.cross(th(a))*.05+th(a)*.010, c-D.cross(th(a))*.05+th(a)*.010], .008, 6, 'gun')
    for k in range(12): a = 2*pi*k/12; bolt(g, o+th(a)*.222+D*(-E+.001), -D, .009)
    q = 1 if x > 0 else -1; a = .30 if q > 0 else pi-.30; c = o+th(a)*(R-.006); M_ = frame(c-D*.36, th(a), D); g.lathe([(0, 0), (.044, 0), (.044, .016), (.034, .020), (.016, .020), (.014, .027), (0, .027)], c-D*.36, th(a), 16); g.plate([c+D*(.26+u)+D.cross(th(a))*v+th(a)*.010 for u, v in ((-.09, -.055), (.09, -.055), (.09, .055), (-.09, .055))][::1], th(a), .010, 'dark')      # a port with its screwed lid, a data plate
def arc(x, d, a0, a1, r=R+.003, n=None): n = n or (14 if not U.LOD else 6); return [(x+r*math.cos(a), d+r*math.sin(a)) for a in [lerp(a0, a1, k/n) for k in range(n+1)]]
def saddle(h, t, front):
    """What holds the four at one station: a cradle below, a yoke between the tiers, a cap over each of the upper pair."""
    hi = not U.LOD; w = .050 if front else .034; f = math.pi/2*.0+.10; u, l = GD/2, -GD/2; e = W+.065; r = R+.003; q = math.asin(.020/r)
    low = [(-e, l-.020)]+arc(-GX/2, l, pi+q, 2*pi-q)+arc(GX/2, l, pi+q, 2*pi-q)+[(e, l-.020), (e, l-.10), (W-.10, BOT-.002), (-W+.10, BOT-.002), (-e, l-.10)]
    mid = [(-e, l+.020)]+arc(-GX/2, l, pi-q, q)+arc(GX/2, l, pi-q, q)+[(e, l+.020), (e, l+.085), (W+.006, l+.17), (W+.006, u-.17), (e, u-.085), (e, u-.020)]+arc(GX/2, u, 2*pi-q, pi+q)+arc(-GX/2, u, 2*pi-q, pi+q)+[(-e, u-.020), (-e, u-.085), (-W-.006, u-.17), (-W-.006, l+.17), (-e, l+.085)]
    for s in (-1, 1):
        t1 = t+s*w
        for loop in (low, mid): h.plate([P(x, t1+s*.007, d) for x, d in loop], D*s, .014)
        if hi:                                                 # the flange that closes the casting's outline, one skin from plate to plate
            [bolt(h, P(x, t1+s*.007, d), D*s, .011) for x, d in ((-.07, l-.16), (.07, l-.16), (-.045, 0), (.045, 0), (W-.06, l-R-.02), (-W+.06, l-R-.02))]
    k = 2*w-.010
    rim = lambda L_: h.bar([P(x, t, d) for x, d in L_], lambda i: N*(L_[i][1]-0) if False else None, k, .01)
    for a, b in (((-e, l-.10), (-W+.10, BOT)), ((W-.10, BOT), (e, l-.10))): h.bar([P(a[0]*.997, t, a[1]+.002), P(b[0]*.997, t, b[1]+.002)], X*(1 if a[0] < 0 else -1), k, .012)
    for s in (-1, 1): h.bar([P(s*(e-.002), t, l-.10), P(s*(e-.002), t, l-.024)], -X*s, k, .012); h.bar([P(s*(e-.002), t, l+.024), P(s*(e-.002), t, l+.085), P(s*(W+.004), t, l+.17), P(s*(W+.004), t, u-.17), P(s*(e-.002), t, u-.085), P(s*(e-.002), t, u-.024)], lambda i, s=s: -X*s, k, .012)
    for x, d in CANS: h.lathe([(R-.004, t-w-.018), (R+.012, t-w-.018), (R+.012, t+w+.018), (R-.004, t+w+.018)], P(x, 0, d), D, U.sg(32))         # the liner each one beds in
    # ears at the split lines with their bolts
    for z in (l, u):
        for x in (-e+.030, 0, e-.030):
            wd = .052 if x else .118
            for s in (-1, 1): h.box((wd, k+.060, .030), frame(P(x, t, z+s*.014), N*s, D), c=.005)
            if hi:
                for y in (-w-.006, w+.006): c = P(x, t+y, z); h.lathe([(0, -.062), (.018, -.062), (.018, -.044), (.009, -.044), (.009, .044), (.018, .044), (.018, .066), (.010, .070), (.010, .082), (0, .082)], c, N, 6, 'gun')
    # caps over the upper pair
    for x in (-GX/2, GX/2):
        if front:                                              # a flat-topped bracket, two webs and a lid
            L_ = [(x+R+.050, u+.020), (x+R+.050, u+.075), (x+R-.02, u+R+.075), (x-R+.02, u+R+.075), (x-R-.050, u+.075), (x-R-.050, u+.020)]+arc(x, u, pi-q, q)
            for s in (-1, 1): h.plate([P(a, t+s*(w+.007), b) for a, b in L_], D*s, .014)
            h.box((2*R-.02, 2*w+.060, .014), frame(P(x, t, u+R+.070), N, D), c=.003)
            for s in (-1, 1): h.bar([P(x+s*(R+.048), t, u+.024), P(x+s*(R+.048), t, u+.074), P(x+s*(R-.022), t, u+R+.070)], lambda i, s=s: -X*s, k, .012)
            if hi:
                [bolt(h, P(x+a, t+b, u+R+.084), N, .012) for a in (-.19, .19) for b in (-.045, .045)]; [h.plate([P(x+a+.006, t+s*(w+.014), u+R+.072), P(x+a+.006, t+s*(w+.060), u+R+.072), P(x+a+.006, t+s*(w+.014), u+R-.02)], X, .012) for a in (-.16, 0, .16) for s in (-1, 1)]; h.tube([P(x+.05*math.cos(a), t, u+R+.082+.055*math.sin(a)) for a in [pi*k_/8 for k_ in range(9)]], .010, 7, 'gun')
        else:                                                  # a strap drawn down over it, a pair of lugs on its crown
            A = [lerp(.10, pi-.10, k_/(18 if hi else 8)) for k_ in range((18 if hi else 8)+1)]; h.bar([P(x+(R+.011)*math.cos(a), t, u+(R+.011)*math.sin(a)) for a in A], lambda i, A=A: X*math.cos(A[i])+N*math.sin(A[i]), .070, .014)
            for a in (pi/2-.52, pi/2+.20) if hi else (): r_ = X*math.cos(a)+N*math.sin(a); c = P(x, t, u)+r_*(R+.022); h.box((.070, .084, .034), frame(c, r_, D), c=.006); h.box((.052, .110, .014), frame(c+r_*.032, r_, D), c=.004); [h.lathe([(0, 0), (.011, 0), (.011, .026), (0, .028)], c+r_*.044+D*y, r_, 6, 'gun') for y in (-.036, .036)]
def leg(h, a, b, w, d, n):
    """A strut of rolled section down to its plate on deck, gusseted and bolted."""
    hi = not U.LOD; ibeam(h, a, V(b)+Z*.028, n, w, d); c = V(b); h.box((.34, .34, .030), Matrix.Translation(c), c=.008)
    if hi:
        [bolt(h, c+V((x, y, .030)), Z, .020) for x in (-.13, .13) for y in (-.13, 0, .13)]
        for s in (-1, 1): h.plate([c+V((s*.160, .007, .029)), c+V((s*.030, .007, .029)), c+V((s*.030, .007, .20))][::s], Y, .014)
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); [can(g, x, d) for x, d in CANS]; [saddle(h, t, i == 0) for i, t in enumerate(ST)]
    # the slanted bed: two girders, the plate between them with its stiffeners, a heavy beam across under each station
    gx, dp = .47, .17; cz = BOT-.012-dp/2
    for s in (-1, 1): ibeam(h, P(s*gx, 1.30, cz), P(s*gx, -1.66, cz), N, .13, dp); hi and [h.plate([P(s*gx+a*.066, t+.006, cz+b) for a, b in ((-1, -.075), (1, -.075), (1, .075), (-1, .075))], D, .012) for t in (.72, -.34, -.76, -1.20)]
    h.plate([P(x, t, cz+.045) for x, t in ((-gx, 1.0), (gx, 1.0), (gx, -1.34), (-gx, -1.34))], N, .012)
    for x in (-.235, 0, .235): h.bar([P(x-.006, 1.0, cz-.005), P(x-.006, -1.34, cz-.005)], X, .09, .012)
    for t in (.58, -.10, -.76): hi and h.bar([P(-gx+.01, t, cz+.000), P(gx-.01, t, cz+.000)], D, .080, .012)
    for i, t in enumerate(ST):
        w = W+.20 if i == 0 else W+.03; hh = .150 if i == 0 else .11; h.box((2*w, .150, hh), frame(P(0, t, BOT-hh), N, D), c=.008)
        if i == 0:                                              # the front beam's ends: a pad each, gusseted, where a neighbour is tied on
            for s in (-1, 1): h.box((.17, .19, .024), frame(P(s*w, t, BOT-.075), X*s, D), c=.005); h.box((.15, .21, .020), frame(P(s*(w-.10), t, BOT-.004), N, D), c=.004); hi and [bolt(h, P(s*(w+.024), t+a, BOT-.075+b), X*s, .014) for a in (-.065, .065) for b in (-.055, .055)]
        hi and [bolt(h, P(x, t+.078, BOT-.055), D, .012) for x in [-.5+.125*k for k in range(9)]]
    # legs: a tall pair under the front beam, a raked brace behind each, a short pair aft; ties between
    f = P(0, ST[0], BOT-.14); r = P(0, ST[2], BOT-.09); yf, yr = f.y, r.y; ym = yf-1.16
    for s in (-1, 1):
        x = s*gx; leg(h, (x+.004, yf, f.z+.03), (x+.004, yf, 0), .15, .17, Y); leg(h, (x+.004, yr, r.z+.03), (x+.004, yr, 0), .13, .14, Y); b = V((x-.004, yf-.06, f.z-.10)); ibeam(h, b, (x-.004, ym, .06), N, .11, .12); m = P(x+.008, -.46, cz-.06); ibeam(h, m, (x+.008, ym-.02, .06), Y, .10, .11); base.box((.30, .40, .030), Matrix.Translation(V((x, ym-.01, 0))), c=.008); hi and [bolt(base, V((x+a, ym-.01+c, .030)), Z, .019) for a in (-.115, .115) for c in (-.15, .15)]
        h.plate([V((x+.100, y, z)) for y, z in ((yf+.085, f.z+.02), (yf+.085, f.z-.26), (yf-.10, f.z-.36), (yf-.36, f.z-.33), (yf-.20, f.z-.06))], X, .016); h.plate([V((x-.084, y, z)) for y, z in ((yf+.085, f.z+.02), (yf+.085, f.z-.26), (yf-.10, f.z-.36), (yf-.36, f.z-.33), (yf-.20, f.z-.06))], X, .016)
        hi and [bolt(h, V((x+e*.1, y, z)), X*e, .013) for e in (1, -1) for y, z in ((yf+.04, f.z-.05), (yf+.04, f.z-.20), (yf-.06, f.z-.28), (yf-.24, f.z-.27), (yf-.14, f.z-.12))]
    ibeam(h, (-gx, yf, .42), (gx, yf, .42), Z, .09, .10); ibeam(h, (-gx, yr, .34), (gx, yr, .34), Z, .09, .10); h.bar([V((-gx+.05, yf-.035, .50)), V((gx-.05, yf-.035, f.z-.10))], -Y, .07, .012); h.bar([V((gx-.05, yf-.055, .50)), V((-gx+.05, yf-.055, f.z-.10))], -Y, .07, .012)
    # the firing cables: a box on the rear leg, a pipe up the girder, a lead to a plug on each canister's flank
    bx = V((gx+.075, yr-.16, .42)); cub(base, bx, bx+V((.15, .34, .42)), c=.015)
    if hi: [bolt(base, bx+V((.15, a, b)), X, .010) for a in (.03, .31) for b in (.03, .39)]; base.bar([bx+V((-.03, .17, .10)), bx+V((.01, .17, .10))], Z, .20, .03); base.bar([bx+V((-.03, .17, .30)), bx+V((.01, .17, .30))], Z, .20, .03)
    for j, (x, d) in enumerate(CANS):
        s = 1 if x > 0 else -1; a = math.radians(-28 if d > 0 else -35); ra = X*s*math.cos(a)+N*math.sin(a); c = P(x, -1.72, d)+ra*(R-.014); h.lathe([(0, 0), (.060, 0), (.060, .022), (.042, .026), (.042, .070), (.032, .076), (.026, .12), (0, .122)], c, ra, U.sg(14)); hi and [h.lathe([(0, 0), (.009, 0), (.009, .010), (0, .012)], c+ra*.020+(D*math.cos(q)+D.cross(ra)*math.sin(q))*.051, ra, 6, 'gun') for q in [2*pi*k/6 for k in range(6)]]
        e = c+ra*.115; out = X*s; tgt = V((s*(gx+.10+.05*(d > 0)), yr+.02+(.06 if d > 0 else -.02), .84)) if s > 0 else P(-gx-.10, -1.60+.10*(d > 0), cz-.02)
        pipe(h, [e, e+ra*.05-Z*.01, e+out*(.07 if d > 0 else .03)+ra*.02-Z*.16, tgt+Z*(.20 if d > 0 else .12)+out*(.05 if d > 0 else .03), tgt-Z*.03], .017, n=7, k=5)
    pipe(h, [P(-gx-.10, -1.55, cz-.03), P(-gx-.06, -1.60, cz-.13), P(-gx+.15, -1.62, cz-.16), P(0, -1.62, cz-.15), P(gx-.10, -1.62, cz-.16), V((gx+.02, yr-.10, .62)), V((gx+.10, yr-.10, .60))], .020, n=7, k=4); h.box((.26, .12, .09), frame(P(-gx-.065, -1.55, cz+.02), -X, D), c=.01)
    h.dome = g.dome = base.dome = 4; M_ = [P(x, E+.018, d) for x, d in CANS]
    return dict(apart=1, parts=[base, h, g], spec=S, trunnion=T0, muzzles=M_, tips=[(f'Muzzle_Tip_0{i+1}', m, 'Elev_Group') for i, m in enumerate(M_)], soot=(40, 50))
