"""15-inch/42 twin turret, Mark I, of the Queen Elizabeth and the Royal Sovereign classes, traced off photographs: the Queen Elizabeth's fore turrets from right ahead in 1915, the Royal Oak's A turret from her foretop (plan, roof, hoods), the Resolution's from the bow quarter
(length, heights). Three cameras and one house fitted together (trace/rnj.py). The outside only."""
from mk1 import *
GX = (-1.245, 1.245); L = 11.50
SPEC = dict(name='15-inch/42 Mark I, twin (Queen Elizabeth class)', category='Main battery', caliber_mm=381, bore_length_m=16.0, barrel_count=2, spacing=1.245, trunnion=(0, 2.50, 1.04), muzzle=L, recoil=1.17, elev=(-5, 20), traverse=(-150, 150),
            view=3.1, centre=(-.3, 4.0, 1.8), ortho=31, side=(0, 2.2, 1.4), hero=(-6.2, 6.4, 3.2), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.6), show=12, clear_r=0, gap=.02, mz=2.9)
K = 7; A, B, C, D, G = (2.62, 3.81), (4.13, 2.06), (4.16, .89), (2.93, -6.33), (.93, -6.74); a, b, c, d, g = (3.45, 4.62), (4.72, 2.02), (4.84, .60), (3.60, -6.07), (1.38, -7.08)
W = Crowned([A]+[(lerp(A[0], B[0], i/K), lerp(A[1], B[1], i/K)) for i in range(1, K)]+[B, C, D]+bez(D, (1.98, -6.62), G, 5)+[G], [a]+bez(a, (4.27, 3.42), b, K)+[b, c, d]+bez(d, (2.55, -6.78), g, 5)+[g], (2.12, 2.62), -6.33, [(3.81, .26), (.6, .33), (-3.3, .50), (-6.33, .22), (-6.74, .16)])
def build():
    hi, T0, base, h, cv, e = start(SPEC); ring(base, 5.05); h.lathe([(4.1, .06), (5.02, .06), (5.02, .135), (4.1, .135)], (0, 0, 0), Z, U.sg(96)); s = W.slant; PW = .72; W.solid(h, [(x, uport(PW, .03, s+.05, 18 if hi else 7)) for x in GX], depth=.26)
    rfhood(h, W, -4.38, 2.78, .93, 3.57); sighthood(h, W, 0, 3.42, .56, .52, 1.45, True); [sighthood(h, W, q*2.74, 3.30, .46, .36, 1.20) for q in (-1, 1)]; [rib(h, W, y) for y in (.62, -3.10)]
    for x, y in ((-.55, 2.95), (-3.15, 2.55), (2.25, 2.75)): n = W.roofn(y, x); h.box((.26, .30, .16), F_(W.top(x, y), n, Y), c=.03 if hi else 0); h.box((.20, .02, .09), F_(W.top(x, y)+n*.08+Y*.15, n, Y), 'glass')
    for x, y in ((-1.55, -3.25), (0, -3.25), (1.55, -3.25)): h.box((.62, .46, .05), F_(W.top(x, y)+Z*.10, V((0, .35, 1)), Y), c=.01 if hi else 0); hi and grab(h, F_(W.top(x, y)+Z*.14, V((0, .35, 1)), Y), .2, .05, .010)
    p, n = V((-1.0, W.YR, 0)), W.back[0]; up = V((0, W.T[-1].y-W.G[-1].y, W.T[-1].z-W.G[-1].z)).normalized(); o = V((-1.05, W.YR, W.H0)); ladder(h, o+up*.10, o+up*((W.T[-1].z-W.H0)/up.z-.03), n, w=.42, top=Y); dome(h, W.top(-.45, -5.85), .30, .12)
    for q in (-1, 1):
        E = W.edge(q, .10); hi and [h.tube([r-Z*.01, r+Z*.07, r+Z*.085+X*q*.03, r+Z*.07+X*q*.06, r-Z*.01+X*q*.06], .010, 5) for r in resample(E[:K+1], .62)+[E[K+1].lerp(E[K+2], t) for t in (.1, .36, .62, .9)]]; eye(h, W.top(q*3.0, -.6), W.roofn(-.6, q*3), Y, .08); eye(h, W.top(q*2.3, -5.7), W.roofn(-5.7, q*2), Y, .08)
        for i in (K+2,): seam(h, V((q*W.G[i].x, W.G[i].y, .16)), V((q*W.T[i].x, W.T[i].y, W.T[i].z-.06)), V((q*W.L[i-1][0].x, W.L[i-1][0].y, W.L[i-1][0].z)), .010)
    hi and [hexb(h, W.M(x) @ V((u, v, 0)), W.nf, .020, .018, False) for x in GX for u, v in rsm(stad(PW+.14, PW+.10, s-PW-.02, 36), .30) if v < s-.05 and abs(u) > .2]
    for i, x in enumerate(GX): sack(cv, Lace(W, PW+.08, .06, s-.03), x, T0, 2.80, .60, hi, seed=i+3, mat='canvas', sag=.34, deep=1.3); cuff(e, T0+X*x, 2.00, .61, 3.57, .575, hi, seed=i+5, mat='canvas'); [e.tube([T0+X*x+V(((.59)*math.cos(t), s_, .59*math.sin(t))) for t in [2*pi*j/40 for j in range(40)]], .016, 5 if hi else 3, 'dark', closed=True) for s_ in (3.31, 3.51)]
    r = [(.50, .4), (.522, .46), (.522, 4.57), (.530, 4.61), (.530, 4.77), (.498, 4.83), (.452, 7.10), (.446, 7.16), (.398, 9.50), (.392, 9.56), (.362, L-.60), (.356, L-.30), (.358, L-.05), (.350, L)]; O = finish(SPEC, base, h, cv, e, GX, r, .1905, (), None)
    for p, x in zip(O['parts'][4:], GX): hi and [p.tube([T0+V((x+q*math.cos(t), L+.001, q*math.sin(t))) for t in [2*pi*j/48 for j in range(48)]], .006, 4, 'dark', closed=True) for q in (.235, .275, .315)]
    return O
