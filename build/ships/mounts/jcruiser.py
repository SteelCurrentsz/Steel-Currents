"""The curved-face turrets of the Imperial Navy's cruisers in their finer shape: plates lapped and riveted over the flanks, the sun roof on its row of posts, bands down either side of the slots, the long pleated canvas on the guns, framed ports and sights. The outside only."""
from jdetail import *
from hoodturret import Hood
class Top:
    """The sun roof as a place for things to stand on."""
    def __init__(s, H, off): s.H, s.off = H, off
    def top(s, x, y): return V((x, y, s.H.H+s.off))
def boot2(s, c, j, bulge=.36, at=.42, mat='canvas', folds=9):
    """The canvas over one slot: gathered into folds that run across it and sag between the edges, standing out most about the gun."""
    hi = not U.LOD; nu, nv = (20, 54) if hi else (7, 9); v0, v1 = s.D[s.i0]-.05, min(s.D[s.i1]+.05, s.D[-1]-.01); g = s.GX[j]; VS = []; w = s.w+.05; ph = j*1.7
    for b in range(nv+1):
        v = b/nv; p, n = s.at(lerp(v0, v1, v)); e = (1-abs(2*v-1)**3.2)**.55*(1-.42*max(0, v-at)/(1-at))
        for a in range(nu+1): u = 2*a/nu-1; d = (1-abs(u)**2.6)**.6*e; q = abs(math.sin(pi*folds*(v-.035*(1-u*u))+ph+.22*math.sin(3*u+ph))); f = d*(.085*(.55-q)+.018*math.sin(5*u+ph+7*v)); VS.append(V((g+u*w*(1+.05*d), p.y, p.z))+n*(.006+bulge*d+f))
    m = nu+1; FS = [(b*m+a, b*m+a+1, b*m+m+a+1, b*m+m+a) for b in range(nv) for a in range(nu)]; k = len(VS); E = [a for a in range(m)]+[b*m+nu for b in range(1, nv+1)]+[nv*m+a for a in range(nu-1, -1, -1)]+[b*m for b in range(nv-1, 0, -1)]; back = []
    for i in E: b, a = divmod(i, m); p, n = s.at(lerp(v0, v1, b/nv)); back.append(VS[i]-n*.03)
    VS += back; z = len(E); FS += [(E[(i+1) % z], E[i], k+i, k+(i+1) % z) for i in range(z)]; c.add(VS, FS, mat)
def bands(H, h, hi, wide=.15):
    """The iron bands that hem each slot, bolts close together, and the cross pieces over and under it."""
    for g in H.GX:
        for e in (-1, 1):
            x = g+e*(H.w+.035+wide/2); i0, i1 = max(0, H.i0-1), min(len(H.Q)-1, H.i1+1); P = [V((x, p.y, p.z)) for p in H.Q[i0:i1+1]]; N = H.N[i0:i1+1]; h.bar(P, lambda i: N[i], wide, .030)
            if hi: a, b = H.D[i0], H.D[i1]; m = int((b-a)/.13); [h.rivet(V((x+d, p.y, p.z))+n*.030, n, .020) for k in range(m+1) for p, n in [H.at(lerp(a+.04, b-.04, k/m))] for d in ((-.045, .045) if k % 2 else (0,))]
        for i, s in ((H.i0, -1), (H.i1, 1)):
            if i+s*1 >= len(H.Q)-1: continue
            p, n = H.at(H.D[i]+s*.11); F = F_(V((g, p.y, p.z)), n, X); h.box((.15, 2*H.w+.07, .030), F, c=.006 if hi else 0); hi and [h.rivet(F @ V((0, lerp(-H.w, H.w, k/6), .030)), n, .020) for k in range(7)]
def sides_(H, h, hi, cuts, gap=.016):
    """The flanks in lapped plates: the fore one rounded to the face's own curve, joints with a double row of rivets, a belt rail at the foot."""
    yt, (y1, x1) = H.taper; z0, z1 = H.H0+.10, H.H-.075
    for q in (-1, 1):
        fx = lambda y, z: V((q*H.half(y), y, z)); Y_ = [None]+list(cuts)+[yt]
        for a, b in zip(Y_, Y_[1:]):
            b_ = b+gap
            if a is None:
                F = [(p.y-n.y*.115, max(z0, min(z1, p.z-n.z*.115))) for p, n in zip(H.Q, H.N)]; F = [f for k, f in enumerate(F) if k == 0 or (V((0, *f))-V((0, *F[k-1]))).length > .03]; P = [(b_, z1), (b_, z0)]+[f for f in F if f[0] > b_+.05]
            else: a_ = a-gap; P = [(a_, z0), (a_, z1), (b_, z1), (b_, z0)]
            O = [fx(y, z)+X*q*.026 for y, z in P]; h.plate(O, X*q, .030, ); hi and h.rivets(inset(O, X*q, .05), X*q, .118, .014, closed=True)
        n = V((yt-y1, 0, 0)); d = V((q*(x1-H.W), y1-yt, 0)).normalized(); n = V((-d.y, d.x, 0)); n = n if n.x*q > 0 else -n; m = lerp(yt, y1, .5)
        for a, b in ((yt-gap, m+gap), (m-gap, y1+.03)): O = [fx(y, z)+n*.026 for y, z in ((a, z0), (b, z0), (b, z1), (a, z1))]; h.plate(O, n, .030); hi and h.rivets(inset(O, n, .05), n, .118, .014, closed=True)
        E = [V((q*H.W, H.Q[0].y-.02, H.H0+.05)), V((q*H.W, yt, H.H0+.05)), V((q*x1, y1, H.H0+.05))]; [h.bar([a+nn*.001, b+nn*.001], nn, .10, .045) for a, b, nn in ((E[0], E[1], X*q), (E[1], E[2], n))]
def sunroof(H, h, hi, cuts, off, over=.02, mid=True):
    """The second roof against the sun: thin sheets on a close row of posts, seen edge on all round, its joints riveted."""
    yt = H.taper[0]; y1, x1 = H.taper[1]; yf = H.Q[-1].y-.03; C = [yf]+list(cuts)+[y1+.03]; half = lambda y: H.half(y)+over
    for a, b in zip(C, C[1:]):
        a_, b_ = a-(.010 if a != yf else 0), b+(.010 if b != C[-1] else 0); L = [(a_, half(a_))]+([(yt, H.W+over)] if b_ < yt < a_ else [])+[(b_, half(b_))]
        for q in ((-1, 1) if mid else (1,)):
            O = [V((q*x, y, H.H+off)) for y, x in L]+[V((q*.010, y, H.H+off)) for y, x in L[::-1]] if mid else [V((x, y, H.H+off)) for y, x in L]+[V((-x, y, H.H+off)) for y, x in L[::-1]]; h.plate(O, Z, .018); hi and h.rivets(inset(O, Z, .05), Z, .15, .011, closed=True)
    E = [(H.W-.06, yf-.06), (H.W-.06, yt), (x1-.06, y1+.1)]
    if hi:
        for q in (-1, 1): [h.lathe([(0, 0), (.022, 0), (.022, off-.01), (0, off-.01)], (q*p.x, p.y, H.H-.004), Z, 4) for p in resample([V((x, y, 0)) for x, y in E], .21)]
        [h.lathe([(0, 0), (.022, 0), (.022, off-.01), (0, off-.01)], (x, yf-.05, H.H-.004), Z, 4) for x in [lerp(-H.W+.2, H.W-.2, i/24) for i in range(25)]]
def guard(H, h, x, v0, v1, out=.17):
    """A bent pipe beside a gun's slot, from low on the face up over on to the roof, to keep the barrel's wash and men's feet off the canvas."""
    hi = not U.LOD; m = 12 if hi else 5; L = [H.at(lerp(v0, v1, i/m)) for i in range(m+1)]; P = [V((x, p.y, p.z)) for p, n in L]; N = [n for p, n in L]; h.tube([P[0]]+[p+n*out for p, n in zip(P, N)]+[P[-1]], .024, 8 if hi else 4, 'rail'); hi and [h.tube([P[i], P[i]+N[i]*out], .016, 6, 'rail') for i in (3, 6, 9)]; hi and [h.lathe([(.055, 0), (.055, .018), (0, .018)], P[i], N[i], 7) for i in (0, 3, 6, 9, m)]
def port(H, h, x, v, w=.50, t=.36):
    """A framed square port in the face with its bolted rim, flap and hinges over it."""
    hi = not U.LOD; p, n = H.at(v); F = F_(V((x, p.y, p.z)), n, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d))); h.box((w+.16, t+.16, .035), F, c=.012 if hi else 0); [h.box(s, M(a, b, .03), c=.008 if hi else 0) for s, a, b in (((w+.02, .05, .055), 0, t/2), ((w+.02, .05, .055), 0, -t/2), ((.05, t, .055), w/2, 0), ((.05, t, .055), -w/2, 0))]; h.box((w-.05, t-.05, .012), M(0, 0, .033), 'glass'); h.box((.022, t-.04, .018), M(0, 0, .044))
    if hi: [hexb(h, M(a*(w/2+.05), b*(t/2+.05), .035).translation, n, .012, .012, False) for a in (-1, -.35, .35, 1) for b in (-1, 1)]; G = M(0, t/2+.09, .06) @ Matrix.Rotation(-.9, 4, 'X'); h.box((w+.06, .17, .016), G @ Matrix.Translation(V((0, .07, 0))), c=.005); [h.lathe([(0, -.06), (.018, -.06), (.018, .06), (0, .06)], M(a*w*.32, t/2+.075, .05).translation, X, 8) for a in (-1, 1)]
def rfarm2(h, H, q, y, z, x1, a, b, off):
    """The cruisers' boxed rangefinder arm out of the after corner: a long round-topped box, a knee under it, a wedge ahead, the window in its end looking forward."""
    hi = not U.LOD; x0 = H.half(y)-.25; rfhead(h, q, y, z, [(x0, a*1.03, b), (x1-.75, a*.98, b*.98), (x1, a*.92, b*.94)], r=b*.55, face=(.56, .46), flange=(x0+.30, a*1.12, b*1.08)); w = .05; h.plate([V((q*(x0+.15), y, z-b*.95)), V((q*(x1-.55), y, z-b*.95)), V((q*(x0+.17), y, z-b-.85))], Y, w); hi and [disc(h, V((q*(x0+u), y+(.003 if s > 0 else -w-.003), z-b-dz)), Y*s, r, 10) for u, dz, r in ((.42, .16, .07), (.72, .12, .05), (.38, .40, .05)) for s in (1, -1)]
    f = [(x0+.15, z-b*.7), (x1-.95, z-b*.7), (x1-.95, z+b*.55), (x0+.15, z+b*.55)]; vs = [V((q*x, y+a*.9, zz)) for x, zz in f]+[V((q*x, y+a*.9+d, zz)) for (x, zz), d in zip(f, (.75, .12, .12, .75))]; h.add(vs, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)]) if q > 0 else h.add(vs, [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3), (7, 6, 5, 4), (0, 1, 2, 3)])
def cruiser2(S, H, GX, prof, bore, hoops, canvas, ringr, rf, ports, roof, seed=1, off=.12, boot=.30, guards=(), extra=None):
    """canvas: (from, r, to, r) of the long sleeve, metres ahead of the trunnion; rf: ('bar', y, up, half, a, b) or ('arms', y, z, x1, a, b)."""
    hi, T0, base, h, c, g = start(S); h.dome = base.dome = 4; H.solid(h); R = ringr; base.lathe([(R-.5, 0), (R+.34, 0), (R+.34, .024), (R+.24, .034), (R+.24, .046), (R+.05, .052), (R+.05, .105), (R-.5, .105), (R-.5, 0)], (0, 0, 0), Z, U.sg(80)); hi and bolts(base, (0, 0, .029), Z, R+.29, 48, .018, .014); h.lathe([(R-.6, .108), (R+.10, .108), (R+.10, H.H0-.02 if H.H0 > .15 else .15), (R-.6, H.H0-.02 if H.H0 > .15 else .15)], (0, 0, 0), Z, U.sg(72))
    H.edges(h, hi); sides_(H, h, hi, roof['cuts_side']); bands(H, h, hi); sunroof(H, h, hi, roof['cuts'], off, mid=roof.get('mid', True)); T = Top(H, off+.018); top = T.top; yr = H.YR; yt = H.taper[0]; y1, x1 = H.taper[1]; fl = .056
    for q in (-1, 1): P = [V((q*(H.W-.10), p.y, p.z)) for p in H.Q]; h.bar(P, lambda i: H.N[i], .19, .024); hi and [h.rivet(V((q*(H.W-.155), p.y, p.z))+n*.024, n, .014) for v in [.08+.13*i for i in range(int((H.D[-1]-.16)/.13)+1)] for p, n in [H.at(v)]]
    for j in range(len(GX)): boot2(H, c, j, boot)
    for x in roof['rungs']: H.rungs(h, x)
    for x, v, w, t in ports: [port(H, h, q*x, v, w, t) for q in ((-1, 1) if x else (1,))]
    for x, v, w, t in roof.get('panels', ()):
        for q in (-1, 1): p, n = H.at(v); F = F_(V((q*x, p.y, p.z)), n, Z); h.box((w, t, .022), F, c=.006 if hi else 0); hi and [hexb(h, F @ V((a*(w/2-.04), b*(t/2-.04), .022)), n, .012, .010, False) for a in (-1, 0, 1) for b in (-1, 1)]
    for x, v0, v1 in guards: guard(H, h, x, v0, v1)
    d0 = V((H.W-x1, 0, 0))
    for q in (-1, 1):
        n = X*q; d = V((q*(x1-H.W), y1-yt, 0)).normalized(); nt = V((-d.y, d.x, 0)); nt = nt if nt.x*q > 0 else -nt; wl = lambda y, z, o=fl: V((q*H.half(y), y, z))+(nt if y < yt else n)*o
        y = roof['ladder']; ladder(h, wl(y, H.H0+.15, 0)+n*fl, wl(y, H.H+.05, 0)+n*fl, n, w=.34, step=.27, mat='rail'); y = roof['door']; zd = H.H0+.92; D = F_(wl(y, zd), nt, Z); dh = roof.get('doorh', 1.50); h.box((.74, dh+.14, .045), D, c=.03 if hi else 0); h.box((.60, dh, .045), D @ Matrix.Translation(V((0, 0, .040))), c=.02 if hi else 0); hi and [h.box((.13, .05, .03), D @ Matrix.Translation(V((-q*.30, b*dh*.33, .08))), c=.006) for b in (-1, 1)]; hi and [h.box((.05, .12, .03), D @ Matrix.Translation(V((q*.30, b*dh*.36, .08))) @ Matrix.Rotation(.5, 4, 'Z'), c=.006) for b in (-1, 0, 1)]; hi and grab(h, D @ Matrix.Translation(V((q*.16, 0, .085))), .2, .06, .011)
        for y, z, r, l in roof['ears']: sight2(h, F_(wl(y, z, .03), n if y >= yt else nt, Z), r, l)
        y, z = roof['louvre']; louvres(h, wl(y, z), nt if y < yt else n, .74, .50); E = [top(q*(H.half(y)-.10), y) for y in (H.Q[-1].y-.15, yt, y1+.15)]; rope(h, E, .72, .92)
        for y in (H.Q[0].y-.45, y1+.30): lug(h, wl(y, H.H0+.32, .03), n if y > yt else nt, .045, .08)
        for x, y in roof['hatches']: hatch(h, top(q*x, y), .68, .68)
        for x, y, r in roof['vents']: cowl(h, top(q*x, y), r, r*1.3)
        if hi: z = H.H0+.78; yy = [H.Q[0].y-.55, roof['ladder']+.32]; yy[0]-yy[1] > .5 and [h.tube([wl(yy[0], z, .03), wl(yy[0], z, .12), wl(yy[1], z, .12), wl(yy[1], z, .03)], .016, 6, 'rail')]; z = H.H-.34; [h.tube([wl(a, z, .03), wl(a, z, .12), wl(b, z, .12), wl(b, z, .03)], .014, 6, 'rail') for a, b in ((roof['ladder']-.35, yt+.1),)]
    for x, y in roof['boxes']: [boxhood(h, top(q*x, y), Z, .50, .62, .36) for q in ((-1, 1) if x else (1,))]
    if rf[0] == 'bar':
        _, y, up, half, a, b, house_ = rf; zd = H.H+off; z = zd+up+b; W_ = Top(H, off); W_.edge = lambda q, i: [V((0, 0, 0)), V((H.half(y)-.2, y, 0))]; rfbody(h, W_, y, z, half, a, b, hi, head=.95, r=.13, face=(.52, .46), house_=house_)
    else: _, y, z, xx, a, b = rf; [rfarm2(h, H, q, y, z, xx, a, b, fl) for q in (-1, 1)]
    RR = H.rear; L_ = [(x, y) for x, y in RR if x > 1e-6]+[(0, yr)]
    def at(x, z):
        """Where the rounded back stands at x, and how it faces."""
        u = abs(x); (xa, ya), (xb, yb) = next(((a, b) for a, b in zip(L_, L_[1:]) if b[0]-1e-6 <= u <= a[0]+1e-6), (L_[-2], L_[-1])); e = (xa-u)/(xa-xb); nn = V((ya-yb, xb-xa, 0)).normalized(); nn = nn if nn.y < 0 else -nn; return V((x, lerp(ya, yb, e), z)), V((abs(nn.x)*(1 if x > 0 else -1 if x < 0 else 0), nn.y, 0)).normalized()
    rearwall(h, at, [q*x for x in (.52, x1*.80) for q in (-1, 1)], H.H0+.05, H.H-.05, hi, rails=((H.H0+.72, .68, x1*.70), (H.H0+.72, -.68, -x1*.70)), lines=((H.H-.12, .58, x1*.94), (H.H-.12, -.58, -x1*.94), (H.H0+.10, .58, x1*.96), (H.H0+.10, -.58, -x1*.96))); [louvres(h, *at(q*x1*.61, H.H-.66), .50, .42) for q in (-1, 1)]; lamp(h, at(.72, H.H-.36)[0], at(.72, 1)[1], hi); ladder(h, at(-x1*.34-.1, H.H0+.12)[0], at(-x1*.34-.1, H.H+.10)[0], at(-x1*.34-.1, 1)[1], w=.32, step=.27, mat='rail') if not roof.get('noladder') else None
    hi and [h.lathe([(0, 0), (.022, 0), (.022, off-.01), (0, off-.01)], (x, y1+.07, H.H-.004), Z, 4) for x in [lerp(-x1+.1, x1-.1, i/18) for i in range(19)]]
    backdoor(h, yr-.005, 0, H.H0+1.0); booth(h, top(0, roof['booth']), .8, .8, .34)
    if roof.get('aerial'): half_, ys, ht = roof['aerial']; W_ = Top(H, off+.018); aerial(h, W_, lambda y: min(half_, H.half(y)-.35), ys, ht)
    if roof.get('mast'):
        y, ht = roof['mast']; p = top(0, y); h.lathe([(0, ht*.745), (.05, ht*.75), (.05, ht*.80), (.065, ht*.81), (.065, ht*.86), (.028, ht*.87), (.022, ht*1.25), (0, ht*1.25+.01)], p, Z, U.sg(14)); F = [(0, 1.05), (-.95, -.75), (.95, -.75)]; [h.tube([p+V((a, b, 0)), p+Z*ht*.80], .040, 9 if hi else 4) for a, b in F]; [h.lathe([(.12, 0), (.12, .025), (.05, .04)], p+V((a, b, 0)), Z, U.sg(14)) for a, b in F]; hi and [h.tube([p+V((a*k, b*k, ht*.80*(1-k))) for a, b in F], .020, 7, closed=True) for k in (.62, .30)]; h.tube([p+Z*ht*.84-X*.55, p+Z*ht*.84+X*.55], .022, 7 if hi else 3)
    if extra: extra(h, H, T, hi)
    s0, r0, s1, r1 = canvas
    for i, x in enumerate(GX): o = T0+X*x; skirtcone(g, o, s0, r0, s1, r1, seed=i+seed); clamp(g, o, s1+.02, r1-.035)
    return finish(S, base, h, c, g, GX, prof, bore, hoops, None)
