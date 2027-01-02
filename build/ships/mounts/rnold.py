"""What the Royal Navy's 13.5-inch and 12-inch twin turrets of 1911 to 1914 share: a house of flat and rolled plates with a low crowned roof, its ports left open at the top under canvas, square sights' hoods along the roof's fore edge, a rangefinder's hood across its back. The outside only."""
from mk1 import *
def boxhood(h, W, x, y, w, ht, l):
    """A sight's square hood: an upright face with its opening under a brow, the lid running out to the roof behind."""
    hi = not U.LOD; n = W.roofn(y, x); t = (Y-n*n.y).normalized(); s = t.cross(n); o = W.top(x, y); a = w/2; G = lambda u, d, v: o+s*u+t*d+n*v
    P = [(0, -.06), (0, ht), (-l*.45, ht), (-l, .05), (-l, -.06)]; h.add([G(u, d, v) for u in (-a, a) for d, v in P], [tuple(range(5)), tuple(range(9, 4, -1)), *[(i, 5+i, 5+(i+1) % 5, (i+1) % 5) for i in range(5)]])
    h.box((w*.72, ht*.58, .012), F_(G(0, .0, ht*.52), t, n), 'bore'); h.box((w+.08, .03, .14), F_(G(0, -.02, ht+.01), t, n), c=.006 if hi else 0); [h.box((.03, ht*.62, .05), F_(G(e*w*.38, 0, ht*.52), t, n)) for e in (-1, 1)]
    hi and [h.rivet(G(e*(a+.045), -l*f, .0), n, .018) for e in (-1, 1) for f in (.1, .35, .6, .85)]; h.plate([G(u, d, .012) for u, d in ((-a-.09, .04), (a+.09, .04), (a+.09, -l-.05), (-a-.09, -l-.05))], n, .024)
def skirt(h, W, grow, z0, z1):
    """The floor plate that stands out under the walls."""
    P = [(x*(1+grow/abs(x)) if abs(x) > .01 else x, y+(grow if y > 0 else -grow)*.6) for x, y in W.plan]; n = len(P); V_ = [V((x, y, z)) for z in (z0, z1) for x, y in P]; h.add(V_, [tuple(range(n-1, -1, -1)), tuple(range(n, 2*n)), *[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]])
def between(ro, fo, i, n):
    """n corners more along a long side plate, on its own lines above and below, so that the roof's crown can bend there."""
    f = lambda P: P[:i+1]+[(lerp(P[i][0], P[i+1][0], k/(n+1)), lerp(P[i][1], P[i+1][1], k/(n+1))) for k in range(1, n+1)]+P[i+1:]
    return f(ro), f(fo)
def wallat(W, q, y, v):
    """The wall itself at a place along it, v from foot to roof edge, and which way it looks."""
    def p(y, v):
        for i in range(len(W.G)-1):
            a = W.G[i].lerp(W.T[i], v); b = W.G[i+1].lerp(W.T[i+1], v)
            if b.y <= y <= a.y: return a.lerp(b, (a.y-y)/(a.y-b.y))
        return b
    o = p(y, v); n = (p(y+.05, v)-p(y-.05, v)).cross(p(y, min(1, v+.05))-p(y, max(0, v-.05))).normalized(); n = n if n.x > 0 else -n; return V((q*o.x, o.y, o.z)), V((q*n.x, n.y, n.z))
def seamrib(h, W, y):
    x = W.xe(y); P = [W.top(lerp(-x, x, i/W.m), y) for i in range(W.m+1)]; P[0] = P[0].lerp(P[1], .08); P[-1] = P[-1].lerp(P[-2], .08); [h.bar([a, b], ((b-a).cross(Y)).normalized()*-1, .15, .020) for a, b in zip(P, P[1:])]
    if not U.LOD: [heads(h, [p+Y*e for p in P], W.roofn(y-.01), .30, .024) for e in (-.13, .13)]
def old(S, W, GX, O):
    hi, T0, base, h, cv, e = start(S); rr = O['ring']; ring(base, rr); h.lathe([(rr-.9, .05), (rr-.04, .05), (rr-.04, .11), (rr-.9, .11)], (0, 0, 0), Z, U.sg(96)); s = W.slant; PW = O['pw']; L = S['muzzle']; n_ = len(W.L)
    W.solid(h, [(x, uport(PW, O.get('p0', .03), s+.05, 18 if hi else 7)) for x in GX], depth=.24); skirt(h, W, .10, .06, W.H0+.01)
    rfhood(h, W, *O['rf'], win=O.get('win', (.30, .30))); [boxhood(h, W, x, y, *O['hood']) for x, y in O['hoods']]; [seamrib(h, W, y) for y in O['ribs']]
    for x, y in O['lids']: hatch(h, W.top(x, y), .80, .80, W.roofn(y, x))
    for x, y, r in O['domes']: dome(h, W.top(x, y), r, r*.5)
    for x, y, r in O['vents']: [cowl(h, W.top(q*x, y), r, r*1.3) for q in (-1, 1)]
    ladder(h, W.face(0, .20), W.face(0, s-.03), W.nf, w=.38, top=V((0, -1, 0)), mat='paint')
    o = V((O['back'], W.YR, W.H0)); up = V((0, W.T[-1].y-W.G[-1].y, W.T[-1].z-W.G[-1].z)).normalized(); ladder(h, o+up*.10, o+up*((W.T[-1].z-W.H0)/up.z-.03), W.back[0], w=.42, top=Y); nb = W.back[0]
    for q in (-1, 1):
        E = W.edge(q, .10); hi and [heads(h, [a+(b-a).normalized()*.10, b-(b-a).normalized()*.10], W.roofn((a.y+b.y)/2, (a.x+b.x)/2), .30, .030) for a, b in zip(E, E[1:]) if (b-a).length > .4]
        if O.get('rail', True): R = W.edge(q, .22); rope(h, [p for p in R if O['rail'][0] >= p.y >= O['rail'][1]] if len([p for p in R if O['rail'][0] >= p.y >= O['rail'][1]]) > 1 else [R[-3], R[-2]], .62, 1.25)
        for y in O['butts']:
            P = [wallat(W, q, y, v) for v in (.05, .35, .65, .96)]; [h.bar([P[k][0], P[k+1][0]], P[k][1], .20, .014) for k in range(3)]; hi and [heads(h, [p+Y*k for p, _ in P], P[1][1], .28, .020) for k in (-.06, .06)]
        for y in O['rungs']:
            for k in range(6): p, m = wallat(W, q, y, .12+.155*k); t = V((-m.y, m.x, 0)).normalized()*.20; h.tube([p+t-m*.01, p+t+m*.11, p-t+m*.11, p-t-m*.01], .014, 6 if hi else 3, 'rail')
        for y0, y1, v in O['grabs']: P = [wallat(W, q, lerp(y0, y1, k/3), v) for k in range(4)]; h.tube([P[0][0]]+[p+m*.09 for p, m in P]+[P[3][0]], .016, 7 if hi else 3, 'rail'); hi and [h.tube([P[k][0], P[k][0]+P[k][1]*.09], .012, 5, 'rail') for k in (1, 2)]
        for y, z, r in O['ears']: port_(h, W.frame(W.which(y), q, y, z), r, r*.7)
        for x, y in O['eyes']: eye(h, W.top(q*x, y), W.roofn(y, q*x), Y, .08)
        x = W.G[-1].x*.55
        if W.G[-1].x > 1: louvres(h, V((q*x, (W.back[1]-nb.z*1.3)/nb.y-.006, 1.3)), nb, .6, .5)
    hi and [hexb(h, W.M(x) @ V((u, v, 0)), W.nf, .020, .018, False) for x in GX for u, v in rsm(stad(PW+.14, PW+.10, s-PW-.02, 36), .28) if .12 < v < s-.05 and abs(u) > .2 and abs(x+u) > PW-.9+.0]
    a, b, sg, dp = O['sack']
    for i, x in enumerate(GX):
        sack(cv, Lace(W, PW+.07, O.get('p0', .03)+.03, s-.03), x, T0, a, b, hi, seed=i+O['seed'], mat='canvas', sag=sg, deep=dp); u0, r0, u1, r1 = O['cuff']; cuff(e, T0+X*x, u0, r0, u1, r1, hi, seed=i+5+O['seed'], mat='canvas'); [e.tube([T0+X*x+V(((r1+.016)*math.cos(t), s_, (r1+.016)*math.sin(t))) for t in [2*pi*j/40 for j in range(40)]], .014, 5 if hi else 3, 'dark', closed=True) for s_ in (u1-.24, u1-.06)]
    D = finish(S, base, h, cv, e, GX, O['prof'], O['bore'], (), None)
    for p, x in zip(D['parts'][4:], GX): hi and [p.tube([T0+V((x+q*math.cos(t), L+.001, q*math.sin(t))) for t in [2*pi*j/48 for j in range(48)]], .006, 4, 'dark', closed=True) for q in O['rings']]
    return D
