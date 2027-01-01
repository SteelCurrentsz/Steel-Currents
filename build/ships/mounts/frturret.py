"""What the French big turrets share, on gerturret's flat-plated house: the stepped covers over the gun slots, the rungs up the face, the two halves' dividing plate. The outside only."""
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
def well(h, A, x, yb, zt):
    """What the eye meets inside an open slot: plain dark walls going back to a plain dark end."""
    P = [p+(A.nf if i < len(A.slot(x))//2+1 else A.nr)*-.05 for i, p in enumerate(A.slot(x, A.w+.004))]; Q = [V((p.x, yb, min(p.z, zt))) for p in P]; n = len(P); h.add(P+Q, [(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], 'dark'); w = A.w+.05; h.plate([V((x+a*w, yb+.02, z)) for a, z in ((-1, A.low-.1), (1, A.low-.1), (1, zt+.1), (-1, zt+.1))], Y, .02, 'dark')
def steps(h, A, x, P, tops, arch=0):
    """The thick plates over a slot's end, laid on the roof in steps that come down toward the gun. P: [(y, half width)] rear to front, tops: how high each stands, arch: how far the after edge is cut forward in a bow."""
    hi = not U.LOD; n = A.rn(P[-1][0]); e = .022; pt = lambda u, y, d: A.top(x+u, y)+n*d
    for i, ((y0, w0), (y1, w1)) in enumerate(zip(P, P[1:])):
        d = tops[i]; k = (16 if hi else 6) if i == 0 and arch else 2; S_ = []
        for j, t in [(0, -1)]+[(1, -1+.0+2*a/k) for a in range(k+1)]+[(0, 1)]:
            ya = y0+(arch*math.sqrt(max(0, 1-t*t)) if i == 0 else -.02); tt = t*(1-e/w0) if j else t; top = d if j else d-e; S_.append([pt(tt*(w0 if y < (y0+y1)/2 else w1), y, z) for y, z in ((ya, -.02), (ya, top-e*j), (ya+e, top), (y1-e, top), (y1, top-e*j), (y1, -.02))])
        loft(h, S_)
    if hi:
        L = [pt(-P[0][1]*math.cos(pi*a/16), P[0][0]+arch*math.sin(pi*a/16), .004) for a in range(17)] if arch else [pt(-P[0][1], P[0][0], .004), pt(P[0][1], P[0][0], .004)]; L += [pt(w, y, .004) for y, w in P[1:]]+[pt(-w, y, .004) for y, w in P[:0:-1]]; h.tube(L, .016, 5, closed=True)
def dressed(c, g, A, T0, x, B, seed, mat='white'):
    """The canvas over a gun's slot: white, piped in dark, gathered to the gun. B: (half width, foot, head, out to, radius there), then the sleeve's (from, radius, to, radius)."""
    from trshield import sack, sleeve; hi = not U.LOD; w, z0, z1, s1, r1, a, ra, b, rb = B; n0 = len(c.v); sack(c, SlotLace(A, w, z0, z1), x, T0, s1, r1, hi, seed=seed, mat=mat, sag=.20 if mat == 'white' else .06, deep=2.3 if mat == 'white' else .55, pw=4.5); sleeve(g, T0+X*x, a, ra, b, rb, hi, seed=seed, mat=mat)
    if hi and mat == 'white':
        k = 72
        for i in (10, 18, 26, 2, 34): P = [c.v[n0+j*k+i] for j in range(0, 29)]; mid = T0+X*x; c.tube([p+(V((p.x-mid.x, 0, p.z-mid.z)).normalized()*.008) for p in P], .020, 5, 'dark')
def quad(S, A, GX, prof, bore, hoops, O):
    """german()'s O with deep (the slot's back: y, z of its lid), and: steps (P, tops, arch), sheath (from, its radius, to, its radius), canvas, rungs (z from, to, pitch, width), rods [(x0, y0, x1, y1)], slits [(x, z)]."""
    W_ = german(S, A, GX, prof, bore, hoops, dict(O, lip=2.4)); part = lambda n: next(p for p in W_['parts'] if p.name == n); h, c, g = part('Housing_Static'), part('BlastBag'), part('Elev_Group'); hi = not U.LOD; T0 = V(S['trunnion'])
    for i, x in enumerate(GX):
        well(h, A, x, *O['deep']); O.get('steps') and steps(h, A, x, *O['steps']); s0, r0, s1, r1 = O['sheath']
        g.lathe([(r0-.07, s0), (r0, s0), (r0, lerp(s0, s1, .62)), (r1+.006, s1-.10), (r1+.006, s1-.03), (r1-.012, s1), (r1-.065, s1)], T0+X*x, Y, U.sg(52)); hi and g.lathe([(r1-.01, s1-.135), (r1+.022, s1-.125), (r1+.022, s1-.095), (r1-.01, s1-.085)], T0+X*x, Y, 52, 'dark')
        O.get('canvas') and dressed(c, g, A, T0, x, O['canvas'], i+2, O.get('cloth', 'white'))
        for e in (-1, 1):
            for u, y in O.get('cleats', ()): p = A.top(x+e*u, y); h.tube([p-A.nr*.01, p+A.nr*.05, p+A.nr*.06+V((e*.10, .05, .01))], .026, 7 if hi else 3); hi and h.lathe([(0, -.01), (.05, -.01), (.05, .02), (0, .03)], p, A.nr, 12)
    z0, z1, st, w = O['rungs'][:4]; [grab(h, F_(A.face(x, z0+st*i), A.nf, Z), w, .09, .016) for x in (O['rungs'][4] if len(O['rungs']) > 4 else (0,)) for i in range(round((z1-z0)/st)+1)]
    for x0, y0, x1, y1 in O.get('rods', ()):
        for q in (-1, 1): a, b = A.top(q*x0, y0), A.top(q*x1, y1); n = A.rn((y0+y1)/2); h.tube([a, a+n*.07, b+n*.07, b], .020, 6 if hi else 3, 'rail'); hi and [h.lathe([(.05, 0), (.05, .03), (.03, .05), (.03, .10), (0, .11)], p-n*.07, n, 9) for p in resample([a+n*.07, b+n*.07], 1.2)]
    for x, z in O.get('slits', ()):
        for q in (-1, 1): F = F_(A.face(q*x, z), A.nf, Z); h.box((.36, .16, .035), F, c=.01 if hi else 0); h.box((.26, .065, .006), F @ Matrix.Translation(V((0, 0, .034))), 'bore')
    return W_
