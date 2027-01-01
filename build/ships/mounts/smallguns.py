"""What the open pedestal guns share: handwheels, telescopes, seats, guard rails, bent pipes, flat boxes with their bolts. The outside only."""
from cruiserkit import *
I_ = .0254
def wheel(h, c, n, r=.15, spokes=4, mat='rail', w=.012):
    """A handwheel: rim, spokes, hub, its grip."""
    hi = not U.LOD; c, n = V(c), V(n).normalized(); F = F_(c, n, Z if abs(n.z) < .9 else Y); k = 22 if hi else 9; P = lambda a, s=1: F @ V((s*r*math.cos(a), s*r*math.sin(a), 0))
    h.tube([P(2*pi*i/k) for i in range(k)], w, 6 if hi else 3, mat, closed=True); [h.tube([F.translation, P(2*pi*i/spokes+.4)], w*.7, 5 if hi else 3, mat) for i in range(spokes)]; h.lathe([(0, -.03), (.028, -.03), (.028, .02), (0, .02)], c, n, 12 if hi else 6, mat); hi and h.lathe([(0, .0), (.013, .0), (.016, .08), (0, .085)], P(0, .96), n, 8, 'dark')
def scope(h, p, d=(0, 1, 0), l=.62, r=.042, mat='dark'):
    """A telescope: tube, its fat front, the glass, the rubber eyepiece. p: the middle."""
    hi = not U.LOD; p = V(p); d = V(d).normalized(); a, b = -l*.42, l*.58; h.lathe([(0, a), (r*.9, a), (r*.9, a+.07), (r*1.15, a+.075), (r*1.15, b-.16), (r*1.55, b-.14), (r*1.55, b-.01), (r*1.25, b), (0, b)], p, d, U.sg(18), mat); h.lathe([(0, b+.001), (r*1.15, b+.001), (r*1.15, b+.004), (0, b+.004)], p, d, U.sg(16), 'glass'); h.lathe([(r*.7, 0), (r*1.1, .03), (r*1.15, .07), (0, .07)], p+d*a, -d, U.sg(14), 'dark')
def pad(h, p, back=(0, -1, 0), a=.19, post=None, rest=.30):
    """A seat on its post with a low back rest. p: the top of the pad; post: the floor under it."""
    hi = not U.LOD; p = V(p); b = V(back).normalized(); s = V((-b.y, b.x, 0)); k = 18 if hi else 8; h.plate([p+s*a*math.cos(2*pi*i/k)+b*a*.85*math.sin(2*pi*i/k) for i in range(k)], Z, .035, 'dark'); h.plate([p-Z*.036+s*a*.8*math.cos(2*pi*i/k)+b*a*.7*math.sin(2*pi*i/k) for i in range(k)], Z, .014)
    if post is not None: h.tube([V((p.x, p.y, post)), p-Z*.04], .030, 10 if hi else 5); h.lathe([(.07, 0), (.07, .018), (.034, .045)], (p.x, p.y, post), Z, U.sg(14))
    if rest: h.bar([p+b*.06-Z*.045, p+b*(a+.04)-Z*.01, p+b*(a+.06)+Z*(rest-.06)], s, .012, .045) if False else h.tube([p+b*.06-Z*.05, p+b*(a+.05)-Z*.02, p+b*(a+.07)+Z*(rest-.06)], .016, 6 if hi else 3); c = p+b*(a+.055)+Z*rest; h.plate([c+s*x+Z*z for x, z in ((-.13, -.08), (.13, -.08), (.15, .02), (.10, .10), (-.10, .10), (-.15, .02))], b, .024, 'dark')
def rails(h, P, ht=.98, mid=True, r=.018):
    hi = not U.LOD; Q = [V(p) for p in P]; h.tube([Q[0]]+[q+Z*ht for q in Q]+[Q[-1]], r, 8 if hi else 4, 'rail'); mid and h.tube([q+Z*ht*.52 for q in Q], r*.8, 6 if hi else 3, 'rail'); [h.tube([q, q+Z*ht], r*.9, 7 if hi else 3, 'rail', cap=False) for q in Q[1:-1]]; hi and [h.lathe([(.045, 0), (.045, .012), (.02, .03), (0, .03)], q, Z, 10) for q in Q]
def line(h, P, r=.011, k=4): h.tube(spline([V(p) for p in P], k if not U.LOD else 1), r, 6 if not U.LOD else 3, 'dark')
def case(h, a, b, mat='paint', c=.014, bolted=None):
    """A box between two corners; bolted: the axis of the face whose corners carry bolts."""
    a, b = V(a), V(b); lo = V([min(p, q) for p, q in zip(a, b)]); up = V([max(p, q) for p, q in zip(a, b)]); h.box((up.x-lo.x, up.y-lo.y, up.z-lo.z), Matrix.Translation(V(((lo.x+up.x)/2, (lo.y+up.y)/2, lo.z))), mat, c=0 if U.LOD else min(c, .4*min(up-lo)))
    if bolted and not U.LOD:
        n = V(bolted); m = (lo+up)/2; e = (up-lo)/2; i = max(range(3), key=lambda j: abs(n[j])); o = [j for j in range(3) if j != i]
        for s in (-1, 1):
            for t in (-1, 1): p = m.copy(); p[i] += n[i]*e[i]; p[o[0]] += s*max(0, e[o[0]]-.035); p[o[1]] += t*max(0, e[o[1]]-.035); hexb(h, p, n, .011, .009, False)
def teeth(h, o, ax, r, w, k, d=.02, mat='dark'):
    """A toothed ring, its teeth plain blocks."""
    o, ax = V(o), V(ax).normalized(); h.lathe([(r-.05, 0), (r, 0), (r, w), (r-.05, w)], o, ax, U.sg(48), mat)
    if U.LOD: return
    u = ax.orthogonal().normalized(); v = ax.cross(u)
    for i in range(k): a = 2*pi*i/k; n = u*math.cos(a)+v*math.sin(a); h.box((2*pi*r/k*.5, w, d), F_(o+n*(r-.002)+ax*w/2, n, ax), mat, c=0)
