"""What the French quadruple turrets share, on gerturret's flat-plated house: the stepped covers over the gun slots, the rungs up the face, the two halves' dividing plate. The outside only."""
from gerturret import *
def french(S, A, GX, prof, bore, hoops, O):
    """german()'s O, and: covers (steps, width), rungs [x up the face], roofbars [(x0, y0, x1, y1)], hoods [(x, z)] little shuttered sights in the face, mid: the dividing plate's half width."""
    W_ = german(S, A, GX, prof, bore, hoops, dict(O, lip=2.4)); h = next(p for p in W_['parts'] if p.name == 'Housing_Static'); hi = not U.LOD; kk = 7 if hi else 3; n_, w_ = O['covers']
    for x in GX:
        for i in range(n_):                                                      # each step a flat bar bent round the slot's end over the roof's front edge, higher the nearer the gun
            off = .07+w_*(i+.5); ht = .05+.075*(n_-1-i); L = A.slot(x, A.w+off); k = (len(L)-4)//2+2; P = L[k+1:]; P = [P[0]-A.ur*.0]+P[1:-1]+[P[-1]]; P = [p for p in P if p.y < A.topp[0]-.02]; a, b = P[0], P[-1]; P = [V((a.x, A.topp[0]-.03, A.top(0, A.topp[0]-.03).z))]+P+[V((b.x, A.topp[0]-.03, A.top(0, A.topp[0]-.03).z))]
            h.bar([p+A.nr*.002 for p in P], A.nr, w_*1.02, ht)
        for e in (-1, 1): p = A.face(x+e*(A.w+.07+w_*n_*.5), A.topp[1]-.16); h.box((w_*n_, .24, .07), F_(p, A.nf, Z), c=.02 if hi else 0); hi and hexb(h, p+A.nf*.07, A.nf, .030, .022, False)
    for x in O['rungs']:
        z0, z1 = A.toe[1]+.25, A.topp[1]-.30; m = max(3, round((z1-z0)/.34)); [grab(h, F_(A.face(x, lerp(z0, z1, i/m)), A.nf, Z), .34, .09, .016) for i in range(m+1)]
        hi and [studs(h, [A.face(x+e*.24, z0), A.face(x+e*.24, z1)], A.nf, .30, .026) for e in (-1, 1)]
    for x0, y0, x1, y1 in O['roofbars']:
        for q in (-1, 1): a, b = A.top(q*x0, y0), A.top(q*x1, y1); n = A.rn((y0+y1)/2); h.tube([a, a+n*.10, b+n*.10, b], .020, kk, 'rail'); hi and [h.tube([p-n*.10, p], .013, 5, 'rail', cap=False) for p in resample([a+n*.10, b+n*.10], .8)[1:-1]]
    for x, z in O['hoods']:
        for q in (-1, 1): F = F_(A.face(q*x, z), A.nf, Z); h.box((.34, .46, .05), F, c=.012 if hi else 0); h.box((.16, .22, .008), F @ Matrix.Translation(V((0, 0, .05))), 'glass'); h.box((.38, .04, .17), F @ Matrix.Translation(V((0, .24, 0))), c=.008 if hi else 0)
    if O.get('mid'):                                                             # the bulkhead's strap that parts the turret in two, over the roof and down the face
        ys = [A.topp[0]-.02]+[s[0] for s in A.secs[::-1] if s[0] < A.topp[0]-.3]; w = O['mid']
        for y0, y1 in zip(ys, ys[1:]): n = A.rn((y0+y1)/2); h.bar([A.top(0, y0)+n*.001, A.top(0, y1)+n*.001], n, w*2, .024); hi and [studs(h, [A.top(e*(w-.06), y0-.1)+n*.024, A.top(e*(w-.06), y1+.1)+n*.024], n, .42, .026) for e in (-1, 1)]
    return W_

class SlotLace:
    """One slot's edge up the face, as its canvas is laced to it (for trshield's sack)."""
    def __init__(s, A, w, z0, z1): s.A, s.sl, s.z, s.OFF, s.TH = A, (w,), (z0, z1), 0, 0
    def slots(s): return s.z
    def at(s, z): return s.A.face(0, z), s.A.nf
def visor(g, A, x, S):
    """The plated cover over a slot where it runs into the roof, which goes up with the gun: slabs in steps, the last with its after edge cut in an arch. S: [(y, half width)] front to rear corner, arch: how far the cut comes forward."""
    hi = not U.LOD; P, arch, tops = S; n = A.rn(P[-1][0]); pt = lambda u, y, d: A.top(x+u, y)+n*d; k = 12 if hi else 5; m = len(P)-1
    for i, ((y0, w0), (y1, w1)) in enumerate(zip(P, P[1:])):
        d = tops[i]; aft = [(w1, y1), (-w1, y1)] if i < m-1 else [(w1*math.cos(t), y1+arch*math.sin(t)) for t in [pi*j/k for j in range(k+1)]]
        L = [(-w0, y0), (w0, y0)]+aft; g.plate([pt(u, y, d) for u, y in L], n, .055)
        for q in (-1, 1): a, b = pt(q*w0, y0, d-.03), pt(q*w1, y1, d-.03); g.plate([a, b, b-n*(d+.01), a-n*(d+.01)], (b-a).cross(n)*q*-1, .03)
        e = [pt(-w0, y0, d), pt(w0, y0, d)]; g.plate([e[0], e[1], e[1]-n*(d-(tops[i-1] if i else -.05)+.03), e[0]-n*(d-(tops[i-1] if i else -.05)+.03)], Y, .03)
        if i == m-1: [g.plate([pt(u, y, d-.02), pt(u2, y2, d-.02), pt(u2, y2, .015), pt(u, y, .015)], V((-(u+u2), -.6, 0)).normalized()*-1, .03) for (u, y), (u2, y2) in zip(aft, aft[1:])]
        hi and g.tube([pt(-w0, y0, d+.004), pt(w0, y0, d+.004)], .014, 5)
def dressed(c, g, A, T0, x, B, seed):
    """The canvas over a gun's slot: white, piped in dark, gathered to the gun. B: (half width, foot, head, out to, radius there), then the sleeve's (from, radius, to, radius)."""
    from trshield import sack, sleeve; hi = not U.LOD; w, z0, z1, s1, r1, a, ra, b, rb = B; n0 = len(c.v); sack(c, SlotLace(A, w, z0, z1), x, T0, s1, r1, hi, seed=seed, mat='white', sag=.22, deep=1.25); sleeve(g, T0+X*x, a, ra, b, rb, hi, seed=seed, mat='white')
    if hi:
        k = 72
        for i in (10, 18, 26, 2, 34): P = [c.v[n0+j*k+i] for j in range(0, 29)]; mid = T0+X*x; c.tube([p+(V((p.x-mid.x, 0, p.z-mid.z)).normalized()*.008) for p in P], .020, 5, 'dark')
def quad(S, A, GX, prof, bore, hoops, O):
    """german()'s O, and: visor, canvas, rungs (z from, to, pitch, width), rods [(x0, y0, x1, y1)], slits [(x, z)], edge: the pitch of the bolts along the roof's sides."""
    W_ = german(S, A, GX, prof, bore, hoops, dict(O, lip=2.4)); part = lambda n: next(p for p in W_['parts'] if p.name == n); h, c, g = part('Housing_Static'), part('BlastBag'), part('Elev_Group'); hi = not U.LOD; T0 = V(S['trunnion'])
    for i, x in enumerate(GX): visor(g, A, x, O['visor']); dressed(c, g, A, T0, x, O['canvas'], i+2)
    z0, z1, st, w = O['rungs']; [grab(h, F_(A.face(0, z0+st*i), A.nf, Z), w, .09, .016) for i in range(round((z1-z0)/st)+1)]
    for x0, y0, x1, y1 in O['rods']:
        for q in (-1, 1): a, b = A.top(q*x0, y0), A.top(q*x1, y1); n = A.rn((y0+y1)/2); h.tube([a, a+n*.07, b+n*.07, b], .020, 6 if hi else 3, 'rail'); hi and [h.lathe([(.05, 0), (.05, .03), (.03, .05), (.03, .10), (0, .11)], p-n*.07, n, 9) for p in resample([a+n*.07, b+n*.07], 1.2)]
    for x, z in O['slits']:
        for q in (-1, 1): F = F_(A.face(q*x, z), A.nf, Z); h.box((.36, .16, .035), F, c=.01 if hi else 0); h.box((.26, .065, .006), F @ Matrix.Translation(V((0, 0, .034))), 'bore')
    return W_
