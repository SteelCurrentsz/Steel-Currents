"""What the American cruisers' turrets share beside the big turrets' kit: the round sight hoods on the roof and the sides, the short rangefinder ends with their
fairing, the net racks along the walls, the eyes the canvas is laced to. The outside only."""
from oldturret import *
def stub(h, p, r=.24, ht=.50, look=(0, 1, 0)):
    """A sight's head on the roof: an upright drum with a thick lid, its window let into the front."""
    hi = not U.LOD; p = V(p); d = V(look).normalized(); h.lathe([(r*1.25, -.02), (r*1.25, .035), (r*1.02, .05), (r, ht-.10), (r*1.06, ht-.09), (r*1.06, ht-.02), (r*.96, ht), (0, ht+.01)], p, Z, U.sg(28)); h.box((r*1.15, ht*.40, .05), F_(p+d*(r-.03)+Z*ht*.56, d, Z), c=.01 if hi else 0); h.box((r*.85, ht*.24, .006), F_(p+d*(r+.019)+Z*ht*.56, d, Z), 'glass'); hi and bolts(h, p+Z*.035, Z, r*1.14, 10, .012, .010)
def ear(h, F, r=.21, l=.40, q=1):
    """A sight's hood on the side: a short drum lying square to the wall, its end plate bolted on, its window ahead."""
    hi = not U.LOD; p = F.translation; n = F.to_3x3() @ Z; u = F.to_3x3() @ X; u = u if u.y > 0 else -u; h.lathe([(r*1.32, -.05), (r*1.32, .035), (r*1.05, .05), (r, l-.12), (r*1.10, l-.11), (r*1.10, l-.02), (r*1.0, l), (0, l)], p, n, U.sg(30)); G = F_(p+u*(r-.035)+n*(l*.50), u, n); h.box((r*1.1, l*.46, .055), G, c=.01 if hi else 0); h.box((r*.80, l*.30, .006), G @ Matrix.Translation(V((0, 0, .054))), 'glass')
    if hi: bolts(h, p+n*.035, n, r*1.19, 12, .012, .010); bolts(h, p+n*l, n, r*.84, 8, .012, .010)
def eyes_(h, P, n, step=.34, r=.032):
    """A row of little bent irons the canvas is tied to."""
    if U.LOD: return
    n = V(n).normalized(); Q = resample([V(p) for p in P], step); t = (Q[-1]-Q[0]).normalized(); [h.tube([p-t*r-n*.004, p-t*r+n*.05, p+n*.068, p+t*r+n*.05, p+t*r-n*.004], .0075, 4, 'dark', cap=False) for p in Q]
def rfarm(h, p, n, q, out=.95, r=.33, ahead=.0):
    """A short rangefinder end: a stout drum straight out of the wall, its lid, a hood with the window drawn out ahead of it, a fairing behind, a three-cornered bracket under."""
    hi = not U.LOD; p = V(p); ax = X*q; s0 = -.35; h.lathe([(0, s0), (r, s0), (r, out-.10), (r+.045, out-.09), (r+.045, out-.015), (r+.02, out), (0, out)], p, ax, U.sg(36)); hi and bolts(h, p+ax*out, ax, r-.03, 14, .013, .012)
    h.lathe([(r, -.02), (r+.12, -.02), (r+.12, .05), (r, .07)], p, ax, U.sg(36)); hi and bolts(h, p+ax*.05, ax, r+.075, 16, .014, .012)
    G = F_(p+Y*(r*.55)+ax*(out*.62), Y, Z); w, t, d = .50, .46, r*.45+.13; h.box((w, t, d), G, c=.03 if hi else 0); h.box((w*.76, t*.62, .02), G @ Matrix.Translation(V((0, 0, d))), c=.005 if hi else 0); h.box((w*.60, t*.44, .006), G @ Matrix.Translation(V((0, 0, d+.02))), 'glass')
    a = [p+ax*.02-Y*(r-.02)+Z*.16, p+ax*(out*.80)-Y*(r-.06)+Z*.13, p+ax*.02-Y*(r+.62)+Z*.10]; h.plate([a[0], a[1], a[2]], Z, .05); h.plate([p+ax*.02-Z*(r+.34)+Y*.012, p+ax*(out*.72)-Z*(r-.03)+Y*.012, p+ax*.02-Z*(r-.03)+Y*.012], Y, .024)
def rack(h, a, b, n, d=.42, ht=.40, load=True):
    """A rack for the floater nets along the foot of a wall: bent flats, rails, wire between, the nets rolled in it."""
    hi = not U.LOD; a, b = V(a), V(b); n = V(n).normalized(); n = V((n.x, n.y, 0)).normalized(); t = (b-a).normalized(); L = (b-a).length; m = max(2, round(L/.75))+1 if hi else 2
    for i in range(m): p = a.lerp(b, i/(m-1)); h.bar([p-n*.006+Z*ht, p+n*.06-Z*.02, p+n*d*.9-Z*.02, p+n*d+Z*.03, p+n*d+Z*ht], t, .045, .012)
    for z, e in ((ht, d), (ht*.5, d), (-.02, d*.62), (-.02, d*.3)) if hi else ((ht, d),): h.tube([a+n*e+Z*z, b+n*e+Z*z], .012, 5 if hi else 3)
    for s in (a, b): h.tube([s+Z*ht, s+n*d+Z*ht], .012, 5 if hi else 3)
    if hi:
        k = int(L/.10); [h.tube([a+t*L*i/k+n*d+Z*.02, a+t*L*i/k+n*d+Z*ht], .0035, 3, 'rail', cap=False) for i in range(1, k)]; [h.tube([a+n*d+Z*ht*f, b+n*d+Z*ht*f], .0035, 3, 'rail', cap=False) for f in (.25, .75)]
    if load:
        rnd = random.Random(int(L*100)); c = d*.46; K = 12 if hi else 6; N = max(4, int(L/.16)) if hi else 2; r0 = min(d, ht)*.47; ph = [rnd.uniform(0, 6.28) for _ in range(4)]; vs = []
        for i in range(N+1):
            s = .06+(L-.12)*i/N; e = .35 if i in (0, N) else 1
            for j in range(K): w = 2*pi*j/K; r = r0*e*(1+.07*math.sin(3*w+ph[0]+s*5)+.06*math.sin(5*w+ph[1]-s*9)); vs.append(a+t*s+n*(c+.03+r*math.cos(w))+Z*(r0+r*math.sin(w)+.01))
        h.add(vs, [(i*K+j, i*K+(j+1) % K, i*K+K+(j+1) % K, i*K+K+j) for i in range(N) for j in range(K)]+[tuple(range(K))[::-1], tuple(N*K+j for j in range(K))], 'canvas')
        if hi: [h.tube([a+t*s+n*(c+.03+(r0*1.08)*math.cos(w))+Z*(r0+.01+r0*1.08*math.sin(w)) for w in [2*pi*j/14 for j in range(14)]], .011, 4, 'dark', closed=True) for s in [.3+.55*i for i in range(int((L-.3)/.55)+1)] if s < L-.1]
def guns(S, W, GX, c, g, bars, port, canv, prof, bore, hoops, band, seed, frame_=None):
    w, h0, h1, out, ln, s0, r0, s1, r1 = canv; T0 = V(S['trunnion'])
    for i, x in enumerate(GX):
        bag(c, Walls.M(W, x), w, h0, h1, out, ln, seed=i+seed); o = T0+X*x; sock(g, o, s0, r0, s1, r1, seed=i+seed); collar(g, o, s1+.03, r1-.035); bars.append(gun('Barrel_Recoil_'+('LCR' if len(GX) == 3 else 'LR')[i], o, prof, bore, hoops=hoops, band=band))
def done(S, base, h, c, g, bars, GX): T0 = V(S['trunnion']); L = S['muzzle']; return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L*.90, L-.04))
