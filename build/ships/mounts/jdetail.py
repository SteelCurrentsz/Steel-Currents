"""The finer things on the Imperial Navy's big turrets, off closer photographs (the Yamato's after turret at Kure in 1941, the Nagato's from ahead, above and astern, the Ise's and Hyuga's in 1945, the Takao's in 1932): armour plates that stand proud of one another with bolted straps over their joints, the row of
keys along the roof's edge, pierced hoods over the gun ports, canvas drawn into even pleats, sights on their flanges, square rangefinder heads. The outside only: every plate is a slab with nothing behind it."""
from jturret import *
LIFT = .030
def disc(h, p, n, r, k=9, mat='bore'):
    """One flat spot of paint: a hole seen from outside."""
    F = F_(p, n, Z if abs(V(n).z) < .9 else Y); h.add([F @ V((r*math.cos(2*pi*i/k), r*math.sin(2*pi*i/k), 0)) for i in range(k)], [tuple(range(k))], mat)
def inset(P, n, d):
    """A flat convex outline drawn in by d (one number, or one for each side)."""
    P = [V(p) for p in P]; n = V(n).normalized(); m = len(P); c = sum(P, V((0, 0, 0)))/m; d = d if isinstance(d, (list, tuple)) else [d]*m; L = []
    for i in range(m):
        a, b = P[i], P[(i+1) % m]; t = (b-a).normalized(); i_ = n.cross(t); i_ = i_ if i_.dot(c-a) > 0 else -i_; L.append((a+i_*d[i], t, i_))
    O = []
    for i in range(m): (a, t, _), (b, u, k) = L[i-1], L[i]; q = t.dot(k); O.append(b if abs(q) < 1e-6 else a+t*((b-a).dot(k)/q))
    return O
def slabs(h, W, hi, side_in=.30, foot=.10, head=.30):
    """The armour: on every plate of the flanks and the back a second, thicker face standing proud, big bolts round it, straps over the corners between."""
    n = len(W.L); big = 1.3 if W.L[0] and max(p.z for p in W.T) > 3.05 else 1
    for q in (-1, 1):
        for i in range(n):
            nn = W.L[i][0]; P = [W.G[i], W.G[i+1], W.T[i+1]]+([W.p] if i == W.brk else [])+[W.T[i]]; D = [foot, side_in]+([head, head] if i == W.brk else [head])+[side_in]; O = inset(P, nn, D); N = V((q*nn.x, nn.y, nn.z)); O = [V((q*p.x, p.y, p.z))+N*LIFT for p in O]
            if min((O[k]-O[(k+1) % len(O)]).length for k in (0,)) < .25: continue
            h.plate(O, N, .05); hi and h.tube([p-N*.004 for p in O], .010, 4, closed=True); hi and h.rivets([p+N*.0 for p in inset(O, N, .085)], N, .48*big, .026*big**.5, closed=True)
        for i in range(n):                                                       # the straps: a broad flat bar either side of each corner, two rows of bolts on the face's own
            for j, o in ((i-1, i-1), (i, i+1)):
                if not 0 <= j < n: continue
                a, b, oth = W.G[i], W.T[i], W.G[o]; nn = W.L[j][0]; t = (b-a).normalized(); d = oth-a; d = (d-t*d.dot(t)).normalized(); F = lambda p: V((q*p.x, p.y, p.z)); N = V((q*nn.x, nn.y, nn.z)); z = lambda e, lo, up: [F((a+d*e)+t*((v-(a+d*e).z)/t.z)) for v in (lo, up)]
                h.bar([p+N*.001 for p in z(.135, W.H0+.05, b.z-.05)], N, .215, .022); hi and [h.rivets([p+N*.022 for p in z(e, W.H0+.16, b.z-.12)], N, .33*big, .023*big**.5) for e in (.075, .195)]
        a, b = W.G[0], W.T[0]; t = (b-a).normalized(); d = -X; d = (d-t*d.dot(t)).normalized(); F = lambda p: V((q*p.x, p.y, p.z)); z = lambda e, lo, up: [F((a+d*e)+t*((v-(a+d*e).z)/t.z)) for v in (lo, up)]; h.bar([p+W.nf*.001 for p in z(.15, W.H0+.05, b.z-.05)], W.nf, .24, .026); hi and [h.rivets([p+W.nf*.026 for p in z(e, W.H0+.16, b.z-.12)], W.nf, .30*big, .024*big**.5) for e in (.08, .22)]
def keys(h, W, hi, i=.155, step=.40):
    """The row of square-headed keys along the roof's edge, and the angle under it."""
    for q in (-1, 1):
        E = W.edge(q, i)
        for a, b in zip(E, E[1:]):
            l = (b-a).length
            if l < .5: continue
            n = W.roofn((a.y+b.y)/2); t = (b-a).normalized(); h.bar([a+t*.03+n*.001, b-t*.03+n*.001], n, .235, .016)
            if hi: m = max(1, int((l-.2)/step)); [h.box((.085, .215, .030), F_(a.lerp(b, (k+.5)/m)+n*.014, n, t), c=0) for k in range(m)]
def roofplates(h, W, ys, hi, i=.32, gap=.022, cuts=()):
    """The roof in its thick plates, a groove between each two, bolts down either side of it. ys: where they meet, the crease among them; cuts: x of joints running fore and aft."""
    E = W.edge(1, i); E = [V((p.x, p.y, 0)) for p in E]; y0, y1 = E[0].y, E[-1].y; Y_ = [y0]+[y for y in ys if y1+.2 < y < y0-.2]+[y1]
    def xat(y):
        for a, b in zip(E, E[1:]):
            if min(a.y, b.y)-1e-6 <= y <= max(a.y, b.y)+1e-6 and abs(a.y-b.y) > 1e-6: return lerp(a.x, b.x, (y-a.y)/(b.y-a.y))
        return E[-1].x if y < E[-1].y else E[0].x
    W.cov = (E, LIFT)
    for a, b in zip(Y_, Y_[1:]):
        a_, b_ = a-(gap if a != y0 else 0), b+(gap if b != y1 else 0); n = W.roofn((a+b)/2); R = [(xat(a_), a_)]+[(p.x, p.y) for p in E if b_ < p.y < a_]+[(xat(b_), b_)]; X_ = [0]+list(cuts)
        pieces = [[(x, y) for x, y in R]+[(-x, y) for x, y in R[::-1]]] if not cuts else None
        if cuts:
            c = cuts[0]; pieces = [[(c-gap, a_), (c-gap, b_), (-c+gap, b_), (-c+gap, a_)], [(x, y) for x, y in R]+[(c+gap, b_), (c+gap, a_)], [(-x, y) for x, y in R]+[(-c-gap, b_), (-c-gap, a_)]]
        for P in pieces: O = [W.top0(x, y)+n*LIFT for x, y in P]; h.plate(O, n, .05); hi and h.rivets(inset(O, n, .075), n, .40 if W.T[0].z < 3.05 and max(p.z for p in W.T) < 3.05 else .62, .022, closed=True)
def covered(W):
    """Let what stands on roof and flanks stand on the thick plates."""
    if hasattr(W, 'top0'): return W
    W.top0 = W.top; W.side0 = W.side; W.edge0 = W.edge; W.edge = lambda q, i=0.0: _edge(W, q, i); W.top = lambda x, y: W.top0(x, y)+W.roofn(y)*LIFT; W.side = lambda w, q, y, z: (lambda a: (a[0]+a[1]*LIFT, a[1]))(W.side0(w, q, y, z)); return W
def _edge(W, q, i): t = W.top; W.top = W.top if i >= .32 and i != .32 else W.top0; E = W.edge0(q, i); W.top = t; return E
def colander(h, W, x, w, v, d=.52, rise=.62, rows=3, lean=.22):
    """The hood over a gun port: an arch of plate thrown forward and up over the gun, pierced all over, its rim rolled, its foot bolted to the face."""
    hi = not U.LOD; n, u = W.nf, W.up; o = W.face(x, v); k = 12 if hi else 6; A = [lerp(-.04*pi, 1.04*pi, i/k) for i in range(k+1)]; D = (n+u*lean); P = lambda a, r=0.0, t=0.0: o+X*(w+r)*math.cos(a)+u*(w*rise+r)*math.sin(a)+D*lerp(-.03, d, t); th = .026
    vs = [P(a, r, t) for r in (0, th) for t in (0, 1) for a in A]; m = k+1; h.add(vs, [f for i in range(k) for f in ((2*m+i, 2*m+i+1, 3*m+i+1, 3*m+i), (i+1, i, m+i, m+i+1), (m+i, 3*m+i, 3*m+i+1, m+i+1), (i, i+1, 2*m+i+1, 2*m+i))]+[(0, 2*m, 3*m, m), (k, m+k, 3*m+k, 2*m+k)])
    h.tube([P(a, th*.5, 1) for a in A], .030, 7 if hi else 3); h.tube([P(a, th+.02, .03) for a in A], .030, 6 if hi else 3)
    if hi:
        R_ = .052 if w > .6 else .038
        for j in range(rows):
            t = lerp(.20, .84, j/max(1, rows-1)); c = k-1 if j % 2 else k-2
            for i in range(c):
                a = lerp(A[1], A[-2], (i+(.5 if j % 2 else 1)*(1 if j % 2 else .5)+(.0 if j % 2 else .25))/c); q = X*math.cos(a)*rise+u*math.sin(a); q = (q-D.normalized()*q.dot(D.normalized())).normalized()
                for s, e in ((1, th+.0015), (-1, -.0015)): disc(h, P(a, e, t)+q*s*.002, q*s, R_, 8)
        [hexb(h, P(a, th+.055, .0)+n*.03, n, .016, .016, False) for a in A[2:-2:3]]
def drape(c, M, w, h0, h1, out=.55, seed=0, mat='canvas', folds=17):
    """The canvas over a gun port, laced down round its edge and gathered to the gun in even pleats that deepen toward it and hang a little at the foot."""
    hi = not U.LOD; k = 102 if hi else 24; T = (0, .03, .09, .18, .30, .44, .60, .78, 1) if hi else (0, .1, .4, .75, 1); O = stad(w, h0, h1, k); cm = (h0+h1)/2; rnd = random.Random(seed); ph = rnd.uniform(0, 6); vs, fs = [], []
    for t in T:
        s = 1-t; rise = out*(1-s**2.6)**.70 if t else 0; e = math.sin(pi*min(1, .10+t*.62))*min(1, t*6)
        for i, (x, y) in enumerate(O):
            a = math.atan2(y-cm, x); u = (y-cm)/((h1-h0)/2+w); p = abs(math.sin(a*folds/2+ph+.25*math.sin(2*a+ph))); f = .085*(1-p*1.25)*e+.018*math.sin(5*a+ph)*e; g = -.16*u*rise if u < 0 else -.05*u*rise; b = 1+.05*math.sin(pi*min(1, t*3)) if t < .34 else 1
            vs.append(M @ V((x*s*b+f*.35*math.cos(a), cm+(y-cm)*s*b+f*.35*math.sin(a), rise+f+g)))
    m = len(T)
    for j in range(m-2): fs += [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for i in range(k)]
    a = (m-2)*k; top = (m-1)*k; fs += [(a+i, a+(i+1) % k, top) for i in range(k)]; vs = vs[:top]+[M @ V((0, cm, out*.96))]; fs.append(tuple(range(k))[::-1]); c.add(vs, fs, mat); n = M.to_3x3() @ Z
    R = stad(w, h0, h1, 40 if hi else 14); L = [M @ V((x*1.035, cm+(y-cm)*1.035, .010)) for x, y in R]; c.tube(L, .026, 6 if hi else 3, closed=True); hi and [hexb(c, p, n, .017, .034, False) for p in resample([M @ V((x*1.085, cm+(y-cm)*1.085, 0)) for x, y in R], .27 if w < .9 else .52, closed=True)]
def concertina(g, o, s0, r0, s1, r1, folds=6, mat='canvas', amp=.050, lash=True):
    """The neck of the canvas that lifts with the gun: even folds one behind another, a lashing in the valleys."""
    hi = not U.LOD; k = 44 if hi else 14; m = folds*(6 if hi else 2); vs = []
    for j in range(m+1):
        t = j/m; c = .5+.5*math.cos(2*pi*folds*t); r = lerp(r0, r1, t**1.15)+amp*(c**.6)*(1-.45*t); y = lerp(s0, s1, t)
        for i in range(k): a = 2*pi*i/k; w = .008*math.sin(7*a+j*.5)+.006*math.sin(13*a-j*.8); d = -.05*math.sin(pi*t)*max(0, -math.sin(a)); vs.append(o+V(((r+w)*math.cos(a), y+.006*math.sin(5*a+j), (r+w)*math.sin(a)+d)))
    g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)]+[tuple(range(k))[::-1], tuple(m*k+i for i in range(k))], mat)
    if lash and hi:
        for j in range(1, folds, 2): t = (j+.5)/folds; r = lerp(r0, r1, t**1.15)+.014; g.tube([o+V((r*math.cos(a), lerp(s0, s1, t), r*math.sin(a)-.05*math.sin(pi*t)*max(0, -math.sin(a)))) for a in [2*pi*i/26 for i in range(26)]], .011, 5, 'dark', closed=True)
def skirtcone(g, o, s0, r0, s1, r1, seed=0, folds=13, mat="canvas", sag=.045):
    """The long canvas sleeve of the cruisers' guns: a cone of hanging pleats from the slot out along the barrel, lashed to it at the thin end."""
    hi = not U.LOD; k = 88 if hi else 20; m = 11 if hi else 4; rnd = random.Random(seed); ph = rnd.uniform(0, 6); vs = []
    for j in range(m+1):
        t = j/m; e = math.sin(pi*min(1, .22+.70*(1-t)))*(.35+.65*(1-t)) if t < .97 else .03
        for i in range(k): a = 2*pi*i/k; p = abs(math.sin(a*folds/2+ph+.5*t)); f = .060*(.30-p)*e+.014*math.sin(4*a+ph+3*t)*e; r = lerp(r0, r1, t**.80)+f; d = -sag*math.sin(pi*min(1, t*1.05))*max(0, -math.sin(a))**1.5; vs.append(o+V((r*math.cos(a), lerp(s0, s1, t)+f*.4, r*math.sin(a)+d)))
    g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)]+[tuple(range(k))[::-1], tuple(m*k+i for i in range(k))], mat)
    if hi: [g.tube([o+V(((r1+.016)*math.cos(a), s1-.10*q-.02, (r1+.016)*math.sin(a))) for a in [2*pi*i/24 for i in range(24)]], .010, 5, 'dark', closed=True) for q in (0, 1)]
def clamp(g, o, s, r):
    """The bolted ring at the canvas's end, its two lugs on top of the gun."""
    hi = not U.LOD; g.lathe([(r-.05, -.06), (r+.040, -.06), (r+.046, -.05), (r+.046, .050), (r+.040, .06), (r+.016, .065), (r+.016, .14), (r+.006, .15), (r-.05, .15)], o+Y*s, Y, U.sg(48)); hi and bolts(g, o+Y*(s+.060), Y, r+.030, 24, .011, .012)
    for a in (pi/2-.28, pi/2+.28): n = V((math.cos(a), 0, math.sin(a))); F = F_(o+Y*s+n*(r+.040), n, Y); g.box((.085, .12, .085), F, c=.012 if hi else 0); hi and g.lathe([(0, -.07), (.020, -.07), (.020, .07), (0, .07)], F @ V((0, 0, .055)), F.to_3x3() @ X, 9)
def sight2(h, F, r=.20, l=.62, droop=.16):
    """A gunlayer's sight out of the flank: a broad bolted flange, the tube drooping from it, its head with the window ahead."""
    hi = not U.LOD; p = F.translation; n = F.to_3x3() @ Z; u = F.to_3x3() @ X; u = u if u.y > 0 else -u; sg = U.sg; h.lathe([(r*1.95, -.05), (r*1.95, .030), (r*1.85, .045), (r*1.45, .050), (r*1.35, .11), (r*1.12, .125)], p, n, sg(20)); hi and bolts(h, p+n*.032, n, r*1.72, 10, .016, .013)
    d = (n-Z*droop).normalized(); h.lathe([(r*1.12, .02), (r*1.12, .14), (r, .16), (r, l-.24), (r*1.16, l-.22), (r*1.16, l-.02), (r*1.04, l), (0, l)], p, d, sg(24)); hi and bolts(h, p+d*l, d, r*.84, 6, .013, .010); G = F_(p+u*(r*1.05)+d*(l-.12), u, d); h.box((r*1.25, .20, .05), G, c=.008 if hi else 0); h.box((r*.95, .13, .008), G @ Matrix.Translation(V((0, 0, .049))), 'glass'); h.box((.03, .24, .10), G @ Matrix.Translation(V((r*.70 if (G.to_3x3() @ X).z > 0 else -r*.70, 0, 0))), c=.005 if hi else 0)
def rfhead(h, q, yc, zc, S, r=.20, face=(.80, .80), flange=None):
    """An end of the long rangefinder: the trunk, its square head with rounded corners, a deep frame round the big window that looks ahead, the cross bars, shutters folded back, hand irons on the end."""
    hi = not U.LOD; k = 5 if hi else 2; loft(h, [rsec(q*x, yc, zc, a, b, min(r, a*.9, b*.9), k) for x, a, b in S]+[rsec(q*(S[-1][0]+.05), yc, zc, S[-1][1]-.06, S[-1][2]-.06, r*.8, k)]); x1, a1, b1 = S[-1]
    if hi: [hexb(h, p, X*q, .016, .015, False) for p in resample(rsec(q*(x1+.05), yc, zc, a1-.13, b1-.13, r*.6, 3), .30, closed=True)]; [h.tube(rsec(q*x, yc, zc, a+.008, b+.008, r, 3), .016, 5, closed=True) for x, a, b in S[:-1]]; [h.tube([V((q*(x1+e), yc+.10*a1+s, zc+d)) for e, s in ((.03, -.13), (.13, -.13), (.13, .13), (.03, .13))], .013, 6, 'rail') for d in (-b1*.45, 0, b1*.45)]
    if flange: x, a, b = flange; loft(h, [rsec(q*(x+d), yc, zc, a, b, r*1.2, k) for d in (-.25, .06)]); hi and [hexb(h, p, X*q, .017, .016, False) for p in resample(rsec(q*(x+.06), yc, zc, a-.06, b-.06, r, 3), .34, closed=True)]
    w, t = face; c = V((q*(x1-w*.5-.05), yc+a1, zc)); G = F_(c, Y, Z); M = lambda a, b, d: G @ Matrix.Translation(V((a, b, d))); m = 3 if hi else 2; R_ = [V((a, 0, b)) for a, b in [(p.y, p.z) for p in rsec(0, 0, 0, w/2, t/2, .12, m)]]; hh = [c+V((p.x, .05, p.z)) for p in R_]; h.tube(hh, .045, 5 if hi else 3, closed=True); h.tube([p-Y*.05 for p in hh], .050, 5 if hi else 3, closed=True)
    h.plate([c+V((p.x, .012, p.z)) for p in R_], Y, .010, 'bore'); h.box((w*.72, t*.66, .012), M(0, 0, .014), 'glass'); h.box((.028, t*.96, .030), M(0, 0, .016)); h.box((w*.96, .028, .030), M(0, 0, .016)); h.box((w+.16, .035, .24), M(0, t/2+.075, 0), c=.008 if hi else 0); hi and [h.box((.045, t*.9, .12), M(s*(w/2+.055), 0, .02), c=.008) for s in (-1, 1)]; hi and [h.lathe([(0, -.05), (.016, -.05), (.016, .05), (0, .05)], M(s*(w/2+.03), v*t*.33, .06).translation, Z, 8) for s in (-1, 1) for v in (-1, 1)]
def gusset(h, W, x, v=.55, out=.42):
    """A pierced knee standing at the foot of the face."""
    hi = not U.LOD; a, b = W.face(x, .04), W.face(x, v); c = V((x, a.y+out, a.z)); c.z = a.z+.02; h.plate([a, b, b+W.nf*.05, c+Z*.05, c], X, .035); hi and [disc(h, (a*w0+b*w1+c*w2)+X*s*(.003 if s > 0 else .038), X*s, r, 8) for w0, w1, w2, r in ((.55, .22, .23, .042), (.33, .52, .15, .034), (.35, .15, .50, .034)) for s in (1, -1)]
def footing(base, h, W, r, hi):
    """The stepped cover of the roller path with its bolts, and the angle iron all round the foot of the house."""
    base.lathe([(r-.5, 0), (r+.46, 0), (r+.46, .028), (r+.34, .040), (r+.34, .050), (r+.10, .056), (r+.06, .060), (r+.06, .098), (r-.5, .098), (r-.5, 0)], (0, 0, 0), Z, U.sg(88)); hi and bolts(base, (0, 0, .034), Z, r+.40, 40, .022, .016); G = W.G
    for q in (-1, 1):
        for i, (a, b) in enumerate(zip(G, G[1:])): N = W.L[i][0]; N = V((q*N.x, N.y, N.z)); A, B = [V((q*p.x, p.y, p.z))+Z*.085 for p in (a.lerp(b, .004), a.lerp(b, .996))]; h.bar([A, B], N, .125, .030); hi and h.rivets([A.lerp(B, .03)+N*.030, A.lerp(B, .97)+N*.030], N, .32, .021)
def bagged(c, g, W, S, GX, B, seed, folds=6):
    """Canvas and neck for every gun: B as in bags()."""
    w, h0, h1, out, ln, s0, r0, s1, r1 = B; T0 = V(S['trunnion'])
    for i, x in enumerate(GX): drape(c, W.M(x), w, h0, h1, out, seed=i+seed); o = T0+X*x; concertina(g, o, s0, r0, s1, r1, folds); clamp(g, o, s1+.03, r1-.045)
def boxhood(h, p, n, w=.62, l=.80, t=.46):
    """A pointer's box hood on the roof: sloped brow, the slit ahead with its shutter up, bolts round the foot."""
    hi = not U.LOD; F = F_(p, n, Y); h.box((w+.16, l+.16, .035), F, c=.01 if hi else 0); M = lambda a, b, c_: F @ V((a, b, c_)); h.add([M(x, y, z) for z, k0, k1 in ((.03, 1, 1), (t, .90, .66)) for x, y in ((-w/2*(1 if z < .1 else .92), -l/2*k0), (w/2*(1 if z < .1 else .92), -l/2*k0), (w/2*(1 if z < .1 else .92), l/2*k1), (-w/2*(1 if z < .1 else .92), l/2*k1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)])
    a, b = M(0, l/2*.90, t*.34), M(0, l/2*.73, t*.84); m = (a+b)/2; nn = (b-a).cross(X).normalized(); nn = nn if nn.y > 0 else -nn; G = F_(m+nn*.006, nn, n); h.box((w*.72, .17, .035), G, c=.006 if hi else 0); h.box((w*.60, .10, .010), G @ Matrix.Translation(V((0, 0, .034))), 'glass'); h.box((w*.78, .030, .13), G @ Matrix.Translation(V((0, .10, 0))), c=.005 if hi else 0)
    if hi: [h.tube([M(x*w*.46, -l/2*.90, .05), M(x*w*.43, -l/2*.88, t), M(x*w*.43, l/2*.64, t), M(x*w*.46, l/2*.99, .05)], .011, 5) for x in (-1, 1)]; [hexb(h, M(x*(w/2+.045), y*l*.42, .035), n, .013, .012, False) for x in (-1, 1) for y in (-1, -.33, .33, 1)]; grab(h, F_(M(0, -.05, t), n, X), .2, .05, .010)
def aerial(h, W, q_, ys, ht, drop=()):
    """The wireless frame over the roof: posts with a bent pipe from one to the next, struts at their feet."""
    hi = not U.LOD
    for q in (-1, 1):
        P = [W.top(q*q_(y), y) for y in ys]; T_ = [p+Z*ht for p in P]; [h.tube([p, t], .030, 8 if hi else 4, 'rail') for p, t in zip(P, T_)]; h.tube(T_, .026, 7 if hi else 3, 'rail'); hi and [h.lathe([(0, 0), (.085, 0), (.085, .025), (.04, .035)], p, Z, 12) for p in P]; hi and [h.tube([p+Z*ht*.55, W.top(q*(q_(y)-.42), y)], .017, 6, 'rail') for p, y in zip(P, ys)]; hi and [h.lathe([(0, -.05), (.035, -.05), (.045, -.02), (.030, 0), (.045, .02), (.035, .05), (0, .05)], t, Z, 9, 'dark') for t in T_]
    a, b = [W.top(q*q_(ys[-1]), ys[-1])+Z*ht for q in (-1, 1)]; h.tube([a, b], .026, 7 if hi else 3, 'rail'); a, b = [W.top(q*q_(ys[0]), ys[0])+Z*ht for q in (-1, 1)]; h.tube([a, b], .026, 7 if hi else 3, 'rail')
def rfbody(h, W, y, z, half, a, b, hi, head=1.35, r=.20, face=(.86, .78), house_=1.5):
    """The long rangefinder on the roof: a trunk on webbed feet, the working house under its middle, its big square heads."""
    d = lambda yy: W.top(0, yy).z; k = 5 if hi else 2; loft(h, [rsec(x, y, z, a*.70, b*.72, b*.5, k) for x in (-half+head*.6, half-head*.6)]); F = F_(V((0, y-.02, d(y-a)-.03)), Z, Y); h.box((2*house_, 2*a*.98, z+b*.55-d(y-a)), F, c=.06 if hi else 0)
    if hi: [h.rivets([V((q*house_*.94, y+a*.98-.02, zz)), V((-q*house_*.94, y+a*.98-.02, zz))], Y, .20, .016) for q, zz in ((1, z+b*.40),)]; [h.box((.34, .15, .02), F_(V((x, y+a*.98-.02, z+.02)), Y, Z), c=.005) for x in (-.9, 0, .9)]; [h.box((.26, .08, .008), F_(V((x, y+a*.98-.001, z+.02)), Y, Z), 'glass') for x in (-.9, 0, .9)]
    for q in (-1, 1):
        for f in (.44, .70):
            x = q*half*f; h.plate([V((x, y+u, zz)) for u, zz in ((-a*1.0, d(y-a)-.03), (a*1.0, d(y+a)-.03), (a*.5, z-.05), (-a*.5, z-.05))], X, .05) if abs(x) < W.edge(1, .5)[1].x+.2 else None; hi and h.tube(rsec(x+q*.3, y, z, a*.70+.010, b*.72+.010, b*.5, 4), .019, 5, closed=True)
        rfhead(h, q, y, z, [(half-head, a*.95, b*.95), (half-head+.10, a, b), (half-.10, a, b), (half, a*.97, b*.97)], r=r, face=face)
def rearwall(h, at, xs, z0, z1, hi, rails=(), lines=()):
    """The back of a house: its plates' joints under riveted straps, a rail to hold, lamps and a locker by the door. at(x, z) gives (place, facing)."""
    for x in xs: a, n = at(x, z0); b, _ = at(x, z1); h.bar([a+n*.001, b+n*.001], n, .15, .020); t = (b-a).normalized(); s = t.cross(n); hi and [h.rivets([a+t*.06+s*e+n*.020, b-t*.06+s*e+n*.020], n, .15, .014) for e in (-.045, .045)]
    for z, x0, x1 in lines: m = max(2, int(abs(x1-x0)/.5)); P = [at(lerp(x0, x1, i/m), z) for i in range(m+1)]; h.bar([p+n*.001 for p, n in P], lambda i: P[i][1], .11, .018); hi and h.rivets([p+n*.019 for p, n in P], P[m//2][1], .14, .013)
    for z, x0, x1 in rails: m = max(2, int(abs(x1-x0)/.5)); P = [at(lerp(x0, x1, i/m), z) for i in range(m+1)]; h.tube([p+n*.11 for p, n in P], .018, 7 if hi else 3, 'rail'); [h.tube([p, p+n*.11], .014, 6 if hi else 3, 'rail') for p, n in (P[0], P[len(P)//2], P[-1])]
def lamp(h, p, n, hi):
    """A caged bulkhead lamp."""
    F = F_(p, n, Z); h.lathe([(.09, -.02), (.09, .03), (.07, .04)], p, n, 14 if hi else 6); h.lathe([(.055, .03), (.055, .09), (.035, .125), (0, .13)], p, n, 12 if hi else 5, 'glass'); hi and [h.tube([F @ V((.075*math.cos(a), .075*math.sin(a), .03)), F @ V((.072*math.cos(a), .072*math.sin(a), .11)), F @ V((0, 0, .15))], .006, 4, 'rail') for a in (0, pi/2, pi, 1.5*pi)]
