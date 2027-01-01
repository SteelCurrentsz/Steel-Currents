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
