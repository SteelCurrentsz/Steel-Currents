"""The Imperial Navy's cruiser turrets: a long house of thin plate whose face runs up and bends back over the guns in one sweep into a flat roof, slotted for each gun (the slot open behind, its canvas over it), drawn in toward its rounded rear; the second skin of
thin plate stood off it against the sun, its rivets, ladders, hoods, doors and the long rangefinder. The outside only: the slots are shallow pockets, what is in them plain solids."""
from jturret import *
class Hood:
    """W: half width; foot, knee: (y, z) of the face's toe and of where it starts to bend; top: (y, H) where the roof goes level; taper: (y where the flanks start to draw in, y and x of the after corner), YR: the rear's middle."""
    def __init__(s, W, foot, knee, top, taper, YR, GX, w, T, elev, r, H0=.10, soft=.58, soft2=None, Qs=None):
        s.W, s.H0, s.H, s.taper, s.YR, s.GX, s.w, s.T = W, H0, top[1], taper, YR, GX, w, T; a, b, c = V((0, *foot)), V((0, *knee)), V((0, *top)); u = (b-a).normalized(); d = (c-b).length*soft; p1, p2 = b+u*d, c+Y*(c-b).length*(soft if soft2 is None else soft2)
        hi = not U.LOD; n1, n2 = (5, 15) if hi else (3, 6); Q = [a.lerp(b, i/n1) for i in range(n1)]+[b*(1-t)**3+p1*3*t*(1-t)**2+p2*3*t*t*(1-t)+c*t**3 for t in [i/n2 for i in range(n2+1)]]; Q = Q if Qs is None else [V((0, *Qs[0]))]+[V((0, *a)).lerp(V((0, *b)), (i+1)/k) for a, b in zip(Qs, Qs[1:]) for k in [max(1, round((V((0, *b))-V((0, *a))).length/(.16 if hi else .6)))] for i in range(k)]; lo, up_ = math.radians(elev[0]), math.radians(elev[1]); R = resample(Q, n=160)
        ok = [p for p in R if (lambda v: lo-math.asin(min(1, (r+.05)/v.length)) <= math.atan2(v.z, v.y) <= up_+math.asin(min(1, (r+.10)/v.length)))(p-V((0, T[1], T[2])))]; A, B = ok[0], ok[-1]
        def put(p):
            """Let the outline have a point exactly there."""
            i = min(range(len(Q)-1), key=lambda i: (Q[i]-p).length+(Q[i+1]-p).length-(Q[i+1]-Q[i]).length); j = min((i, i+1), key=lambda k: (Q[k]-p).length)
            if 0 < j < len(Q)-1 and (Q[j]-p).length < .35*(Q[i+1]-Q[i]).length: Q[j] = p; return p
            Q.insert(i+1, p); return p
        put(A); put(B); s.Q = Q; s.i0, s.i1 = Q.index(A), Q.index(B); s.N = []
        for i in range(len(Q)): t = (Q[min(i+1, len(Q)-1)]-Q[max(0, i-1)]).normalized(); s.N.append(V((0, t.z, -t.y)))
        s.D = [0]; [s.D.append(s.D[-1]+(q-p).length) for p, q in zip(Q, Q[1:])]
        y1, x1 = taper[1]; k = 5 if hi else 3; s.rear = [(x1*math.cos(t)**.8 if t < pi/2-.01 else 0, y1+(YR-y1)*math.sin(t)) for t in [pi/2*i/k for i in range(k+1)]]
    def at(s, v):
        """The point v metres up the face's curve from its toe, and how it faces."""
        i = next((i for i in range(len(s.D)-1) if s.D[i+1] >= v), len(s.D)-2); t = (v-s.D[i])/(s.D[i+1]-s.D[i]); return s.Q[i].lerp(s.Q[i+1], t), s.N[i].lerp(s.N[i+1], t).normalized()
    def half(s, y): (y1, x1) = s.taper[1]; return s.W if y >= s.taper[0] else lerp(s.W, x1, (s.taper[0]-y)/(s.taper[0]-y1))
    def solid(s, h, depth=.14, chamfer=.022):
        xs = [-s.W]+[g+e*s.w for g in s.GX for e in (-1, 1)]+[s.W]; m = len(xs); n = len(s.Q); VS = [V((x, p.y, p.z)) for p in s.Q for x in xs]; FS = []; g = lambda i, j: i*m+j
        for i in range(n-1):
            for j in range(m-1):
                if j % 2 == 1 and s.i0 <= i < s.i1: continue
                FS.append((g(i, j), g(i, j+1), g(i+1, j+1), g(i+1, j)))
        for j in range(1, m-1, 2):
            a = len(VS)
            for i in range(s.i0, s.i1+1): VS += [V((x, s.Q[i].y, s.Q[i].z))-s.N[i]*depth for x in (xs[j], xs[j+1])]
            c = s.i1-s.i0; r = lambda i, e: a+2*(i-s.i0)+e
            for i in range(s.i0, s.i1): FS += [(g(i, j), r(i, 0), r(i+1, 0), g(i+1, j)), (r(i, 1), g(i, j+1), g(i+1, j+1), r(i+1, 1))]
            FS += [(g(s.i0, j), g(s.i0, j+1), r(s.i0, 1), r(s.i0, 0)), (g(s.i1, j+1), g(s.i1, j), r(s.i1, 0), r(s.i1, 1))]
        b = len(VS); yt = s.taper[0]; ring = [(s.W, yt)]+s.rear; k = len(ring); L = [(x, y) for x, y in ring]+[(-x, y) for x, y in ring[::-1] if x > 0]; VS += [V((x, y, s.H)) for x, y in L]+[V((x, y, s.H0)) for x, y in L]; q = len(L); H_, F_L = lambda i: b+i, lambda i: b+q+i
        FS += [(H_(i), H_(i+1), F_L(i+1), F_L(i)) for i in range(q-1)]; FS += [tuple(g(n-1, j) for j in range(m))+tuple(H_(i) for i in range(q)), tuple(g(0, j) for j in range(m))+tuple(F_L(i) for i in range(q))]
        FS += [tuple(g(i, m-1) for i in range(n))+(H_(0), F_L(0)), tuple(g(i, 0) for i in range(n))+(H_(q-1), F_L(q-1))]; house(h, VS, FS, chamfer, ang=40)
    def boot(s, c, j, bulge=.34, seed=0, mat='canvas', at=.42):
        """The loose canvas over one slot, laced down round its edge: it hangs in folds and stands out most about the gun."""
        hi = not U.LOD; nu, nv = (26, 22) if hi else (8, 7); rnd = random.Random(seed*7+j); ph = [rnd.uniform(0, 6.28) for _ in range(6)]; v0, v1 = s.D[s.i0]-.05, min(s.D[s.i1]+.05, s.D[-1]-.01); g = s.GX[j]; VS = []; w = s.w+.05
        for b in range(nv+1):
            v = b/nv; p, n = s.at(lerp(v0, v1, v)); e = (1-abs(2*v-1)**3.2)**.55*(1-.38*max(0, v-at)/(1-at))
            for a in range(nu+1): u = 2*a/nu-1; d = (1-abs(u)**2.6)**.6*e; f = d*(.045*math.sin(9*u+ph[0]+3*v)+.032*math.sin(15*u+ph[1]-5*v)+.03*math.sin(7*v*pi+ph[2]+2*u)); VS.append(V((g+u*w*(1+.05*d), p.y, p.z))+n*(.004+bulge*d+f))
        m = nu+1; FS = [(b*m+a, b*m+a+1, b*m+m+a+1, b*m+m+a) for b in range(nv) for a in range(nu)]; k = len(VS); E = [a for a in range(m)]+[b*m+nu for b in range(1, nv+1)]+[nv*m+a for a in range(nu-1, -1, -1)]+[b*m for b in range(nv-1, 0, -1)]; back = []
        for i in E: b, a = divmod(i, m); p, n = s.at(lerp(v0, v1, b/nv)); back.append(VS[i]-n*.03)
        VS += back; z = len(E); FS += [(E[(i+1) % z], E[i], k+i, k+(i+1) % z) for i in range(z)]; c.add(VS, FS, mat)
        if hi:
            O = [s.at(lerp(v0-.03, v1+.03, t)) for t in [i/16 for i in range(17)]]; [c.tube([V((g+e*(w+.02), p.y, p.z))+n*.015 for p, n in O], .016, 5, 'dark') for e in (-1, 1)]
    def skin(s, h, cuts, sides, off=.055):
        """The second skin over roof and flanks, panel by panel on its studs. cuts: the y of the joints athwart the roof; sides: [(y0, y1, z0, z1)]."""
        hi = not U.LOD
        for a, b in zip(cuts, cuts[1:]):
            a_, b_ = a-.02, b+.02; L = [(a_, s.half(a_)-.05)]+([(s.taper[0], s.W-.05)] if b_ < s.taper[0] < a_ else [])+[(b_, s.half(b_)-.05)]; O = [V((x, y, s.H+off)) for y, x in L]+[V((-x, y, s.H+off)) for y, x in L[::-1]]; h.plate(O, Z, .012)
            if hi: [h.rivets([V((-L[i][1]+.07, y, s.H+off)), V((L[i][1]-.07, y, s.H+off))], Z, .24, .012) for i, y in ((0, a_-.05), (-1, b_+.05))]; [h.lathe([(0, 0), (.022, 0), (.022, off), (0, off)], (x, y, s.H-.005), Z, 6) for y in (a_-.06, b_+.06) for x in [lerp(-s.half(y)+.12, s.half(y)-.12, i/5) for i in range(6)]]
        for y0, y1, z0, z1 in sides:
            for q in (-1, 1):
                P = [V((q*(s.half(y)+off), y, z)) for y, z in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))]; n = (P[1]-P[0]).cross(P[3]-P[0]).normalized(); n = n if n.x*q > 0 else -n; h.plate(P, n, .012); hi and [h.rivets([P[i].lerp(P[j], .03), P[i].lerp(P[j], .97)], n, .26, .012) for i, j in ((0, 1), (2, 3))]
                hi and [h.lathe([(0, 0), (.02, 0), (.02, off), (0, off)], p-n*off, n, 6) for p in (P[0].lerp(P[2], .06), P[1].lerp(P[3], .06), P[2].lerp(P[0], .06), P[3].lerp(P[1], .06))]
    def edges(s, h, hi):
        """The angle iron along the face's two edges and round the roof, its rivets."""
        for q in (-1, 1):
            P = [V((q*(s.W-.045), p.y, p.z)) for p in s.Q]; h.bar(P, lambda i: s.N[i], .10, .018); S_ = [V((q*s.W, p.y, p.z))-s.N[i]*.055 for i, p in enumerate(s.Q)]; h.bar(S_, lambda i: X*q, .09, .014)
            if hi: [h.rivet(p+n*.018+X*0, n, .014) for p, n in [(lambda a: (V((q*(s.W-.045), a[0].y, a[0].z)), a[1]))(s.at(v)) for v in [.1+.13*i for i in range(int((s.D[-1]-.2)/.13)+1)]]]; [h.rivet(V((q*(s.W+.013), a[0].y, a[0].z))-a[1]*.055, X*q, .014) for a in [s.at(v) for v in [.16+.13*i for i in range(int((s.D[-1]-.3)/.13)+1)]]]
            for y in (s.taper[0],): seam(h, V((q*s.W, y, s.H0+.04)), V((q*s.W, y, s.H-.04)), X*q, .012)
            hi and h.rivets([V((q*s.half(y), y, s.H0+.09)) for y in (s.Q[0].y-.15, s.taper[0], s.taper[1][0])], X*q, .22, .016)
    def rungs(s, h, x, w=.17, step=.27, v0=.25):
        for v in [v0+step*i for i in range(int((s.D[-1]-v0)/step)+1)]: p, n = s.at(v); p = V((x, p.y, p.z)); h.tube([p-X*w-n*.01, p-X*w+n*.11, p+X*w+n*.11, p+X*w-n*.01], .013, 6 if not U.LOD else 3, 'rail')
    def window(s, h, x, v, w=.42, t=.30):
        """A layer's port in the face: frame, dark glass, the brow over it."""
        hi = not U.LOD; p, n = s.at(v); F = F_(V((x, p.y, p.z)), n, Z); h.box((w, t, .07), F, c=.014 if hi else 0); h.box((w*.76, t*.62, .010), F @ Matrix.Translation(V((0, 0, .068))), 'glass'); h.box((w+.10, .035, .20), F @ Matrix.Translation(V((0, t/2+.03, -.01))), c=.006 if hi else 0); hi and [hexb(h, F @ V((a*w*.44, b*t*.42, .07)), n, .011, .009, False) for a in (-1, 0, 1) for b in (-1, 1)]
def rangebar(h, y, z, half, a, b, feet, deck):
    """The long rangefinder across the roof: a round-cornered trunk on feet, a squared head with its window at either end."""
    hi = not U.LOD; k = 5 if hi else 2; loft(h, [rsec(x, y, z, a*.66, b*.66, b*.55, k) for x in (-half+.5, half-.5)]); [h.plate([V((x, y+u, zz)) for u, zz in ((-a*1.05, deck), (a*1.05, deck), (a*.5, z-.04), (-a*.5, z-.04))], X, .04) for x in feet]
    for q in (-1, 1): earbox(h, q, y, z, [(half-.78, a, b), (half-.10, a, b), (half, a-.04, b-.04)], r=.10, win=(.46, b*1.0)); hi and [h.tube(rsec(q*x, y, z, a*.66+.01, b*.66+.01, b*.55, 3), .016, 5, closed=True) for x in (half*.18, half*.38, half*.58)]
def cruiser(S, H, GX, prof, bore, hoops, band, neck, ringr, rf, windows, rungs, cuts, sides, roof, seed=1, stay=None, skinned=True):
    hi, T0, base, h, c, g = start(S); ring(base, ringr); H.solid(h); H.edges(h, hi); h.lathe([(ringr-.6, .07), (ringr+.12, .07), (ringr+.12, .125), (ringr-.6, .125)], (0, 0, 0), Z, U.sg(88)); skinned and H.skin(h, cuts, sides); off = .067 if skinned else .0; top = lambda x, y: V((x, y, H.H+off)); yr = H.YR
    for j in range(len(GX)): H.boot(c, j, .30, seed)
    for x in rungs: H.rungs(h, x)
    for x, v in windows: [H.window(h, q*x, v) for q in (-1, 1)]
    for q in (-1, 1):
        n = X*q; wl = lambda y, z, o=off*1.0: V((q*(H.half(y)+o), y, z)); tn = V((H.taper[0]-H.taper[1][0], 0, 0)); d = V((q*(H.taper[1][1]-H.W), H.taper[1][0]-H.taper[0], 0)).normalized(); nt = V((-d.y, d.x, 0)); nt = nt if nt.x*q > 0 else -nt
        y = roof['ladder']; steps(h, wl(y, .22), wl(y, H.H-.03), n, w=.36); y = roof['door']; D = F_(wl(y, 1.02, 0), nt, Z); h.box((.72, 1.56, .05), D, c=.03 if hi else 0); h.box((.60, 1.42, .04), D @ Matrix.Translation(V((0, 0, .045))), c=.02 if hi else 0); hi and [hexb(h, D @ V((a*.33, b, .05)), nt, .013, .011, False) for a in (-1, 1) for b in (-.64, -.32, 0, .32, .64)]; hi and grab(h, D @ Matrix.Translation(V((.18, 0, .085))), .2, .06, .011)
        for y, z, r, l in roof['ears']: ear(h, F_(wl(y, z), n, Z), r, l)
        y, z = roof['louvre']; louvres(h, wl(y, z), nt if y < H.taper[0] else n, .8, .55); E = [top(q*(H.half(y)-.16), y) for y in (H.Q[-1].y-.25, H.taper[0], H.taper[1][0]+.1)]; rope(h, E, .74, .95)
        for y in (H.Q[0].y-.55, H.taper[1][0]+.35): lug(h, wl(y, .42, 0), n, .045, .08)
        for x, y in roof['hatches']: hatch(h, top(q*x, y), .68, .68)
        for x, y, r in roof['vents']: cowl(h, top(q*x, y), r, r*1.3)
        eye(h, top(q*(H.W-.35), H.Q[-1].y-.12), Z, Y)
    for x, y in roof['domes']: dome(h, top(x, y), .22, .32)
    if rf: y, up, half, a, b, feet = rf; rangebar(h, y, H.H+off+up+b, half, a, b, feet, H.H+off-.02)
    backdoor(h, yr-.005, 0, 1.12); booth(h, top(0, roof['booth']), .8, .8, .34)
    if stay:
        y, ht = stay; p = top(0, y); h.lathe([(.05, 0), (.05, ht*.80), (.065, ht*.81), (.065, ht*.86), (.032, ht*.87), (.028, ht), (0, ht+.01)], p, Z, U.sg(14)); [h.tube([p+V((a, b, 0)), p+Z*ht*.80], .034, 9 if hi else 4) for a, b in ((-.75, -.95), (.75, -.95), (-.62, .75), (.62, .75))]; h.tube([p+V((a*.55, b*.55, ht*.36)) for a, b in ((-.9, -.98), (.9, -.98), (.82, .78), (-.82, .78))], .022, 7 if hi else 3, closed=True); [h.lathe([(.11, 0), (.11, .025), (.05, .04)], p+V((a, b, 0)), Z, U.sg(14)) for a, b in ((-.75, -.95), (.75, -.95), (-.62, .75), (.62, .75))]
    s0, r0, s1, r1 = neck
    for i, x in enumerate(GX): o = T0+X*x; sock(g, o, s0, r0, s1, r1, seed=i+seed, mat='canvas'); collar(g, o, s1+.025, r1-.03)
    return finish(S, base, h, c, g, GX, prof, bore, hoops, band)
