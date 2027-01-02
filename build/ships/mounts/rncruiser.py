"""What the Royal Navy's cruiser and smaller turrets share: a house whose flanks draw in toward the front in a curve and whose face rolls back into the roof (Bonnet), or one of flat plates (rn14.py's House), its gun slots as deep open pockets with raised lips, a curved shield that
lifts with the gun standing well back in each. The outside only: a pocket is a box with a dark back to it, nothing more."""
from hoodturret import *
from gerturret import shutter
from rnturret import heads, port_, rfend
class Bonnet(Hood):
    """toe, knee, top: (y, z) of the face's curve as in Hood; plan: [(y, half width at the foot)] front to rear corner; rear: [(half, y)] round the back to (0, y); lean: how far the flanks come in by roof height."""
    def __init__(s, toe, knee, top, plan, rear, GX, w, T, elev, r, lean=.20, H0=.10, soft=.58, soft2=None, Qs=None):
        s.pl, s.lean = plan, lean; super().__init__(max(x for y, x in plan), toe, knee, top, (plan[-2][0], plan[-1]), rear[-1][1], GX, w, T, elev, r, H0, soft, soft2, Qs); s.rear = rear; s.zmid = None
    def half(s, y, z=None):
        P = s.pl; z = s.H if z is None else z; x = P[0][1] if y >= P[0][0] else P[-1][1]
        for (a, b), (c, d) in zip(P, P[1:]):
            if c <= y <= a: t = (a-y)/(a-c); x = lerp(b, d, t)
        return x-s.lean*(z-s.H0)/(s.H-s.H0)
    def which(s, y): return 0
    def side(s, w, q, y, z):
        e = .05; p = V((q*s.half(y, z), y, z)); t = V((q*(s.half(y+e, z)-s.half(y-e, z)), 2*e, 0)); u = V((q*(s.half(y, z+e)-s.half(y, z-e)), 0, 2*e)); n = t.cross(u).normalized(); return p, (n if n.x*q > 0 else -n)
    def frame(s, w, q, y, z): p, n = s.side(w, q, y, z); return F_(p, n, (Z-n*n.z).normalized())
    def top(s, x, y):
        if y <= s.Q[-1].y: return V((x, y, s.H))
        i = next(i for i in range(len(s.Q)-1, 0, -1) if s.Q[i-1].y >= y or i == 1); a, b = s.Q[i-1], s.Q[i]; t = (a.y-y)/max(1e-6, a.y-b.y); return V((x, y, lerp(a.z, b.z, t)))
    def solid(s, h, depth=.14, chamfer=.02):
        Q = s.Q; n = len(Q); sl = [g+e*s.w for g in s.GX for e in (-1, 1)]; m = len(sl)+2; VS = []; FS = []; g = lambda i, j: i*m+j
        for p in Q: k = s.half(p.y, p.z); VS += [V((x, p.y, p.z)) for x in [-k]+sl+[k]]
        for i in range(n-1):
            for j in range(m-1):
                if j % 2 == 1 and s.i0 <= i < s.i1: continue
                FS.append((g(i, j), g(i, j+1), g(i+1, j+1), g(i+1, j)))
        for j in range(1, m-1, 2):
            a = len(VS)
            for i in range(s.i0, s.i1+1): VS += [V((x, Q[i].y, Q[i].z))-s.N[i]*depth for x in (sl[j-1], sl[j])]
            r = lambda i, e: a+2*(i-s.i0)+e
            for i in range(s.i0, s.i1): FS += [(g(i, j), r(i, 0), r(i+1, 0), g(i+1, j)), (r(i, 1), g(i, j+1), g(i+1, j+1), r(i+1, 1))]
            FS += [(g(s.i0, j), g(s.i0, j+1), r(s.i0, 1), r(s.i0, 0)), (g(s.i1, j+1), g(s.i1, j), r(s.i1, 0), r(s.i1, 1))]
        ks = [k for k in range(1, n) if Q[k].y < Q[0].y-.22]; keep = [ks[0]]
        for k in ks[1:]:
            if Q[keep[-1]].y-Q[k].y > .16: keep.append(k)
        keep[-1] = n-1; low = {0: [], m-1: []}
        for j, q in ((0, -1), (m-1, 1)):
            last = None
            for a, b in zip([0]+keep, keep):
                bi = len(VS); VS.append(V((q*s.half(Q[b].y, s.H0), Q[b].y, s.H0))); low[j].append(bi); FS.append(tuple(g(i, j) for i in range(a, b+1))+(bi,)+(() if last is None else (last,))); last = bi
        ring = [(y, None) for y, x in s.pl if y < Q[-1].y-.15]; U_, D_ = [], []
        L = [(s.half(y, s.H), y, s.half(y, s.H0)) for y, _ in ring]+[(max(0, x-s.lean*.6), y+(.10 if x < .01 else .06), x) for x, y in s.rear]
        right = []; left = []
        for xt, y, xb in L:
            yb = y-(.0 if (y, None) in ring else .06)
            if xb < .01: a = len(VS); VS += [V((0, y, s.H)), V((0, yb, s.H0))]; right.append((a, a+1)); left.append((a, a+1)); continue
            a = len(VS); VS += [V((xt, y, s.H)), V((xb, yb, s.H0)), V((-xt, y, s.H)), V((-xb, yb, s.H0))]; right.append((a, a+1)); left.append((a+2, a+3))
        for S_, j in ((right, m-1), (left, 0)):
            P = [(g(n-1, j), low[j][-1])]+S_; FS += [(a[0], a[1], b[1], b[0]) for a, b in zip(P, P[1:])]
        FS.append(tuple(g(n-1, j) for j in range(m))+tuple(a for a, b in right)+tuple(a for a, b in left[:-1][::-1])); FS.append(tuple(g(0, j) for j in range(m))+tuple(low[m-1])+tuple(b for a, b in right)+tuple(b for a, b in left[:-1][::-1])+tuple(low[0][::-1])); house(h, VS, FS, chamfer, ang=34)
    def pockets(s, h, R, floor=None, foot=0):
        """The open slots' raised lips, their cheeks, floor and dark back."""
        hi = not U.LOD; T = s.T; yb = T[1]-R-.07; z0 = (s.Q[s.i0].z if floor is None else floor); P = [(p.y-n.y*.05, p.z-n.z*.05) for p, n in zip(s.Q[s.i0:s.i1+1], s.N[s.i0:s.i1+1])]; lip = [i for i in range(s.i0, s.i1+1) if not foot or s.D[i] >= s.D[s.i0]+foot*.9]
        for g in s.GX:
            for e in (-1, 1):
                x = g+e*(s.w+.016); h.plate([V((x, y, z)) for y, z in P]+[V((x, yb, P[-1][1])), V((x, yb, z0-.03)), V((x, P[0][0], z0-.03))], X*e, .014) if False else h.plate([V((g+e*(s.w+.003), y, z)) for y, z in P]+[V((g+e*(s.w+.003), yb, P[-1][1])), V((g+e*(s.w+.003), yb, z0-.03)), V((g+e*(s.w+.003), P[0][0], z0-.03))], -X*e, .002)
                h.bar([V((g+e*(s.w+.012), s.Q[i].y, s.Q[i].z))+s.N[i]*.012 for i in lip], lambda k: X*e, .13, .022); hi and h.rivets([V((g+e*(s.w+.10), s.Q[i].y, s.Q[i].z)) for i in lip], lambda p: min(zip(s.Q, s.N), key=lambda a: abs(a[0].y-p.y)+abs(a[0].z-p.z))[1], .17, .013)
            for i, sg_ in ((s.i0, -1), (s.i1, 1))[1 if foot else 0:]: t = (s.Q[i]-s.Q[i-1]).normalized(); p = s.Q[i]+t*sg_*.012; h.bar([V((g-s.w-.03, p.y, p.z))+s.N[i]*.012, V((g+s.w+.03, p.y, p.z))+s.N[i]*.012], t*sg_, .13, .022)
            h.plate([V((g+a*s.w, y, z0-.01)) for a, y in ((-1, P[0][0]), (1, P[0][0]), (1, yb), (-1, yb))], Z, .012); h.plate([V((g+a*s.w, yb, z)) for a, z in ((-1, z0-.02), (1, z0-.02), (1, s.H-.06), (-1, s.H-.06))], Y, .02, 'bore')
def peephood(h, F, w=.40, t=.36, d=.46):
    """A periscope's box standing out of the side, its window ahead, the lid on its end."""
    hi = not U.LOD; n = F.to_3x3() @ Z; u = F.to_3x3() @ X; u = u if u.y > 0 else -u; h.box((w+.14, t+.14, .03), F, c=.01 if hi else 0); h.box((w, t, d), F, c=.03 if hi else 0); h.box((w*.84, t*.84, .03), F @ Matrix.Translation(V((0, 0, d))), c=.01 if hi else 0); G = F_(F.translation+u*(w/2-.004)+n*d*.60, u, n); h.box((t*.72, d*.52, .03), G, c=.006 if hi else 0); h.box((t*.52, d*.34, .006), G @ Matrix.Translation(V((0, 0, .029))), 'glass'); hi and [hexb(h, F @ V((a*(w/2+.045), b*(t/2+.045), .03)), n, .012, .011, False) for a in (-1, 0, 1) for b in (-1, 1)]
def post(h, p, ht=.55, r=.055):
    """A bare periscope standing out of the roof in its gland."""
    hi = not U.LOD; h.lathe([(r*2.6, -.01), (r*2.6, .03), (r*1.7, .05), (r*1.5, .12), (r, .125), (r, ht*.72), (r*1.35, ht*.74), (r*1.35, ht), (0, ht+.01)], p, Z, U.sg(20), 'dark'); h.box((r*1.7, ht*.16, .02), F_(V(p)+Y*r*1.33+Z*ht*.87, Y, Z), 'glass'); hi and bolts(h, V(p)+Z*.03, Z, r*2.2, 6, .010, .009)
