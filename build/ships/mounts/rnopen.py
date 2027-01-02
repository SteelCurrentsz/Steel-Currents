"""What the Royal Navy's open gun mountings share: a shield of flat plates with its openings and its rows of rivets, the mounting's two brackets, the gun's cradle and breech as plain solids. The outside only."""
from gerturret import *
from smallguns import *
from sovturret import carve
def M_(F, x=0, y=0, z=0): return F @ Matrix.Translation(V((x, y, z)))
def panel(h, P, n, t=.02, holes=(), step=.16, r=.012, inset=.05, rim=.013, sides=None):
    """A flat plate, its edge bar and the rivets inside its edge; sides: which edges are riveted."""
    hi = not U.LOD; P = [V(p) for p in P]; n = V(n).normalized(); h.plate(P, n, t, holes=holes); m = len(P); c = sum(P, V())/m; rim and h.tube(P, rim, 5 if hi else 3, closed=True)
    if hi and step:
        for i in range(m):
            if sides is not None and i not in sides: continue
            a, b = P[i], P[(i+1) % m]; e = (b-a).normalized(); w = n.cross(e); w = w if w.dot(c-(a+b)/2) > 0 else -w
            if (b-a).length > 2.5*inset: h.rivets([a+w*inset+e*inset, b+w*inset-e*inset], n, step, r)
def rounded(F, w, t, r=.05, k=4): return [F @ V((cx+r*math.cos(a), cy+r*math.sin(a), 0)) for cx, cy, a0 in ((w-r, t-r, 0), (-w+r, t-r, pi/2), (-w+r, -t+r, pi), (w-r, -t+r, 1.5*pi)) for a in [a0+pi/2*i/k for i in range(k+1)]]
def bracket(h, x, C, t=.06, flange=.10, q=1, rv=True):
    """One side of the mounting: a plate (y, z) with a flange bent round its edge, its rivets."""
    hi = not U.LOD; h.plate([V((x+q*t/2, a, b)) for a, b in C], X*q, t); P = [V((x, a, b)) for a, b in C]; c = sum(P, V())/len(P)
    for a, b in zip(P, P[1:]+P[:1]):
        e = (b-a).normalized(); n = X.cross(e); n = n if n.dot((a+b)/2-c) > 0 else -n; h.bar([a-n*.006, b-n*.006], n, flange, .014)
    hi and rv and h.rivets([V((x+q*t/2, lerp(a, c.y, .09), lerp(b, c.z, .09))) for a, b in C], X*q, .11, .010, closed=True)
def tray(g, M, x, y0, y1, z, r=.10):
    """A loading tray: half a tube on three straps."""
    hi = not U.LOD; A_ = [pi+pi*j/8 for j in range(9)]; loft(g, [[M(x+r*math.cos(a), y, z+r*math.sin(a)) for a in A_]+[M(x+(r-.015)*math.cos(a), y, z+(r-.015)*math.sin(a)) for a in A_[::-1]] for y in (y0, y1)], 'rail')
    hi and [loft(g, [[M(x+(r+.016)*math.cos(a), y+e, z+(r+.016)*math.sin(a)) for a in A_]+[M(x+r*.98*math.cos(a), y+e, z+r*.98*math.sin(a)) for a in A_[::-1]] for e in (0, .03)]) for y in [lerp(y0, y1-.03, t) for t in (.06, .5, .94)]]
def cyl(g, p, y0, y1, r, k=24, mat='paint', caps=True):
    """A buffer or a recuperator: a tube along the gun with its two collars."""
    hi = not U.LOD; p = V(p); g.lathe([(0, y0), (r*.8, y0), (r, y0+.02), (r, y1-.02), (r*.8, y1), (0, y1)], p, Y, U.sg(k), mat); hi and caps and [g.lathe([(r-.003, y-.022), (r+.010, y-.018), (r+.010, y+.018), (r-.003, y+.022)], p, Y, k, mat) for y in (y0+.07, y1-.07)]
def tube_(name, o, prof, bore, L, br=None, lip=.02, mat='paint'):
    """The gun itself: prof of (radius, forward of the trunnion) to L, its bore dark, its breech ring a plain block with a boss."""
    hi = not U.LOD; b = Part(name, o); b.lathe(prof+[(bore, L), (bore-.002, L-.02)], o, Y, U.sg(40), mat); b.lathe([(bore-.002, L-.02), (bore-.003, L-.6), (0, L-.6)], o, Y, U.sg(24), 'bore')
    if br:
        x, z, y0, y1 = br; case(b, V(o)+V((-x, y0, -z)), V(o)+V((x, y1, z)), 'dark', min(x, z)*.14); b.lathe([(0, 0), (x*.5, 0), (x*.5, .012), (x*.36, .014), (x*.35, .004), (0, .004)], V(o)+Y*y0, -Y, U.sg(20), 'gun')
    return b
def laying(h, q, x, y, z0, z1, wheelr=.16, scope_=True, seat=True, out=.16, back=.42):
    """A layer's or a trainer's corner: gearcase, two wheels, the telescope on its arm, the seat behind."""
    p = lambda a, b, c: V((q*a, b, c)); hi = not U.LOD
    case(h, p(x-.10, y-.13, z0) if q > 0 else p(x+.10, y-.13, z0), p(x+.10, y+.13, z1) if q > 0 else p(x-.10, y+.13, z1), c=.025, bolted=(q, 0, 0)); wheel(h, p(x, y-.17, z1-.12), -Y, wheelr, 4); wheel(h, p(x+out, y, z1-.26), X*q, wheelr*.8, 4); h.lathe([(0, 0), (.05, 0), (.05, .03), (0, .03)], p(x+.10, y, z1-.26), X*q, U.sg(14))
    if scope_: h.bar([p(x, y+.02, z1), p(x, y+.05, z1+.20)], Y, .06, .04); scope(h, p(x, y+.10, z1+.25), l=.50, r=.034)
    if seat: pad(h, p(x+.06, y-back, z0+.42), post=z0-.05, a=.16, rest=.24)
