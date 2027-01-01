"""What the Italian turrets share, on gerturret's flat-plated house: plates whose joints rake (a section's roof point stands ahead of or behind its foot), flanks that lean in all the way up, the rangefinder's great round-cornered boxes with their shuttered windows, the brows over the layers' ports. The outside only."""
from gerturret import *
class Raked(Shell):
    """Shell's sections with a seventh number: how far ahead of its foot a section's roof point stands. kn: how far the half width has come in at the knee, by the lean from foot to roof (0: plumb to the knee)."""
    def __init__(s, secs, toe, cheek, top, GX, w, low, high, kn=0.0):
        super().__init__([a[:6] for a in secs], toe, cheek, top, GX, w, low, high); n = len(secs)
        for i, a in enumerate(secs):
            y, z0, x, zk, xr, zr = a[:6]; d = a[6] if len(a) > 6 else 0; s.R[i] = V((xr, y+d, zr)); t = (zk-z0)/(zr-z0); s.K[i] = V((lerp(x, xr, t*kn), y+d*t*(1 if kn else 0), zk))
        a, b = s.R[-2], s.R[-1]; s.nr = V((0, a.z-b.z, b.y-a.y)).normalized(); s.ur = V((0, a.y-b.y, a.z-b.z)).normalized()
    def at(s, q, y, v):
        A, B = (s.F, s.K) if v <= 1 else (s.K, s.R); t = v if v <= 1 else v-1; P = [a.lerp(b, t) for a, b in zip(A, B)]; i = next((i for i in range(len(P)-1) if P[i+1].y >= y), len(P)-2); u = (y-P[i].y)/((P[i+1].y-P[i].y) or 1); p = P[i].lerp(P[i+1], u); d = (B[i]-A[i]).lerp(B[i+1]-A[i+1], min(1, max(0, u)))
        n = (P[i+1]-P[i]).cross(d); n = n if n.x > 0 else -n; n.normalize(); return V((q*p.x, p.y, p.z)), V((q*n.x, n.y, n.z))
def flankport(h, A, q, y, v, w=.46, t=.22):
    """A layer's port in the leaning flank: its box, the dark slit, the brow over it."""
    hi = not U.LOD; p, n = A.at(q, y, v); u = (Z-n*n.z).normalized(); F = F_(p, n, u); M = lambda x, y_, z: F @ Matrix.Translation(V((x, y_, z))); h.box((w+.16, t+.18, .075), M(0, 0, 0), c=.02 if hi else 0); h.box((w, t, .012), M(0, 0, .072), 'bore', c=0); h.box((w*.94, t*.5, .010), M(0, -t*.15, .080), 'glass', c=0); h.box((w+.26, .045, .24), M(0, t/2+.11, .0), c=.010 if hi else 0); hi and [hexb(h, F @ V((a*(w/2+.045), b*(t/2+.045), .075)), n, .013, .011, False) for a in (-1, 1) for b in (-1, 1)]
def gallery(h, A, q, y, z, x1, a, b, r, win=(.62, .74), brackets=True):
    """The rangefinder's box out of either flank: round corners, its big window looking ahead behind a sliding shutter, the brow, hand irons and the knees under it."""
    hi = not U.LOD; x0 = A.at(1, y, 1)[0].x*.60; rfbox(h, q, y, z, x0, x1, a, b, r, False); xi = max(A.at(1, y+a, 1.3)[0].x, A.at(1, y+a, 1.6)[0].x)+.03; w = x1-r*.5-xi; c = xi+w*.5; ww, hh = w*win[0], 2*b*win[1]; G = F_((q*(c+w*.13), y+a, z), Y, Z); M = lambda x, v, d: G @ Matrix.Translation(V((x, v, d)))
    h.box((ww, hh, .012), M(0, 0, 0), 'bore', c=0); h.box((ww*.80, hh*.78, .010), M(0, 0, .012), 'glass', c=0); [h.box((.06, hh+.10, .055), M(e*(ww/2+.02), 0, 0), c=.010 if hi else 0) for e in (-1, 1)]; [h.box((ww+.10, .055, .055), M(0, e*(hh/2+.02), 0), c=.010 if hi else 0) for e in (-1, 1)]; h.box((ww+.24, .035, .20), M(0, hh/2+.07, 0), c=.006 if hi else 0); sx = G.to_3x3() @ X; s_ = -1 if sx.x*q > 0 else 1
    wd = max(.12, w-ww-.20); h.box((wd, hh*.96, .030), M(s_*(ww/2+.07+wd/2), 0, .0), c=.010 if hi else 0); hi and [h.tube([G @ V((s_*(ww/2+.05), e*(hh/2+.055), .035)), G @ V((s_*(ww/2+.07+wd), e*(hh/2+.055), .035))], .014, 6, 'rail') for e in (-1, 1)]
    hi and [hexb(h, M(e*(ww/2+.02), v*hh*.36, .055) @ V((0, 0, 0)), Y, .012, .011, False) for e in (-1, 1) for v in (-1, 0, 1)]
    if brackets: [h.plate([V((q*xx, yy, z-b+.02)) for xx in (A.at(1, yy, 1)[0].x-.02,)]+[V((q*(x1-.30), yy, z-b+.02)), V((q*(A.at(1, yy, .5)[0].x-.02), yy, z-b-.55))], Y, .035) for yy in (y-a*.5, y+a*.5)]
def italian(S, A, GX, prof, bore, hoops, O):
    """german()'s O, and: ports [(y, v, w, t)] in the flanks, faceports [(x, z, w, t)], box (y, z, x1, half depth, half height, corner), strips [x] of plate down the roof, coat (y, v) the ship's arms."""
    W_ = german(S, A, GX, prof, bore, hoops, O); h = next(p for p in W_['parts'] if p.name == 'Housing_Static'); hi = not U.LOD; kk = 7 if hi else 3
    for q in (-1, 1):
        for y, v, w, t in O.get('ports', ()): flankport(h, A, q, y, v, w, t)
        for x, z, w, t in O.get('faceports', ()): F = F_(A.face(q*x, z), A.nf, Z); h.box((w+.12, t+.12, .05), F, c=.012 if hi else 0); h.box((w, t, .010), F @ Matrix.Translation(V((0, 0, .048))), 'bore', c=0); h.box((w+.16, .035, .16), F @ Matrix.Translation(V((0, t/2+.08, 0))), c=.006 if hi else 0)
        if O.get('box'): gallery(h, A, q, *O['box'])
        if O.get('coat'):
            y, v, r = O['coat']; p, n = A.at(q, y, v); F = F_(p, n, (Z-n*n.z).normalized()); k = 28 if hi else 10; h.lathe([(0, 0), (r*.62, 0), (r*.62, .020), (r*.52, .030), (0, .034)], p, n, k); h.tube([F @ V((r*.84*math.cos(a), r*math.sin(a), .012)) for a in [lerp(-1.1*pi, .1*pi, i/(18 if hi else 7)) for i in range(19 if hi else 8)]], .018, 6 if hi else 3); hi and [h.box((.05, .10, .035), F @ Matrix.Translation(V((i*r*.24, r*.98-abs(i)*.03, 0))), c=.008) for i in (-2, -1, 0, 1, 2)]; h.box((r*1.25, .05, .035), F @ Matrix.Translation(V((0, r*.80, 0))), c=.008 if hi else 0)
    for x in GX:                                                                 # a strap either side of each slot over the roof's front edge, bolted
        for e in (-1, 1): a, b = A.face(x+e*(A.w+.11), A.topp[1]-.34), A.top(x+e*(A.w+.11), A.topp[0]-A.high*.9); c = A.top(x+e*(A.w+.11), A.topp[0]-.005); h.bar([a, c, b], lambda i: A.nf if i == 0 else (A.nf+A.nr) if i == 1 else A.nr, .11, .022); hi and (studs(h, [a+A.nf*.022, c-(c-a)*.12+A.nf*.022], A.nf, .22, .020), studs(h, [c+(b-c)*.08+A.nr*.022, b+A.nr*.022], A.nr, .24, .020))
    return W_
