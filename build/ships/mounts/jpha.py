"""The Imperial Navy's hand-worked high-angle guns: the 12 cm/45 10th Year Type off two photographs (a battery of them along a battleship's side, one ashore on Guam in 1944), single and, two to a mounting, as the Akagi's port battery shows them; and the 12.7 cm Type 89 single of the escort destroyers, its gun off one on Guam.
Two tall riveted cheeks on a turntable, the gun in its sleeve with two long cylinders side by side on its back, a big square breech, wheels and shafts hung ahead. The outside only: every casing is a plain solid."""
from jphouse import *
from rnopen import bracket, tray, panel, M_
from sovturret import case, carve
def gun(g, T0, name, x, O, L, s_=-1):
    """One gun: sleeve, cylinders, breech, barrel; returns the part that recoils."""
    hi = not U.LOD; sg = U.sg; o = T0+X*x; k = O.get('k', 1.0); M = lambda a, y, z: o+V((a*k, y*k, z*k)); cb = .018 if hi else 0
    g.lathe([(p*k, y*k) for p, y in ((.10, -.60), (.215, -.60), (.225, -.57), (.225, -.50), (.21, -.48), (.21, .42), (.225, .44), (.225, .52), (.20, .55), (.10, .55))], o, Y, sg(36))
    big = O.get('big', 0); CX, CZ = (.136, .345) if big else (.118, .315)
    for e in (-1, 1): r = .130 if big else .108 if O.get('fat', 1) else .085; g.lathe([(a*k, y*k) for a, y in ((0, -.92), (r*.8, -.92), (r, -.89), (r, .98), (r*.96, 1.01), (r*.5, 1.06), (0, 1.07))], M(e*CX, 0, CZ), Y, sg(26)); hi and [g.lathe([(r*k-.002, y*k), (r*k+.010, y*k+.006), (r*k+.010, y*k+.05), (r*k-.002, y*k+.056)], M(e*CX, 0, CZ), Y, 26) for y in (-.84, .80)]; g.lathe([(0, 0), (.05, 0), (.05, .03), (.02, .045), (0, .045)], M(e*CX, -.92, CZ), -Y, sg(14), 'dark')
    [g.box((.46*k, .06*k, .17*k), F_(M(0, y, .14), Z, Y), c=cb) for y in (-.53, .36)]; g.lathe([(0, -.50*k), (.050*k, -.50*k), (.050*k, .20*k), (0, .20*k)], M(.03, 0, .475), Y, sg(16)) if not big else cover(g, M, k, hi)
    b = tube_(name, o, O['prof'](L), O['bore'], L); w = .235*k; yb = O.get('yb', -1.20)*k; carve(b, (o.x-w, o.y+yb, o.z-.30*k), (o.x+w, o.y+yb+.40*k, o.z+.22*k), [(o+V((0, yb, .16*k)), V((0, -.6, 1)))], 'paint', c=.02)
    b.lathe([(.05, yb+.38*k), (.20*k, yb+.38*k), (.20*k, -.58*k), (.05, -.58*k)], o, Y, sg(30)); b.lathe([(0, 0), (.10*k, 0), (.10*k, .012), (.055*k, .03), (0, .03)], o+Y*yb, -Y, sg(20), 'gun'); [b.lathe([(0, 0), (.045*k, 0), (.045*k, .07*k), (0, .07*k)], o+V((e*.118*k, yb+.30*k, .22*k)), Z, sg(12)) for e in (-1, 1)]; b.tube([o+V((-s_*w, yb+.12*k, .02)), o+V((-s_*(w+.03*k), yb+.06*k, .04)), o+V((-s_*(w+.03*k), yb+.03*k, .20*k))], .016, 6 if hi else 3, 'dark')
    if big:   # the two rods' lugs and nuts on the breech, the block's slide and levers on its side
        for e in (-1, 1): p = o+V((e*CX*k, yb+.30*k, CZ*k)); b.box((.085*k, .07*k, .20*k), F_(p-Z*.06*k, Z, Y), c=cb*.5); b.lathe([(0, 0), (.030*k, 0), (.030*k, .36*k+.0), (0, .36*k)], p-Y*.04*k, Y, sg(12), 'gun'); hi and b.lathe([(0, 0), (.046*k, 0), (.046*k, .035*k), (0, .035*k)], p-Y*.035*k, -Y, 6, 'dark')
        for e in (-1, 1): b.box((.035*k, .15*k, .24*k), F_(o+V((e*(w+.012*k), yb+.22*k, -.05*k)), Z, Y), c=.006 if hi else 0); hi and [b.box((.022, .05*k, .09*k), F_(o+V((e*(w+.040*k), yb+a*k, c*k)), Z, Y), 'dark') for a, c in ((.24, .0), (.17, -.11))]; hi and bolts(b, o+V((e*w, yb+.33*k, .04*k)), X*e, .035*k, 4, .010, .012)
    return b
def cover(g, M, k, hi):
    """The flat plate lying across both cylinders on four studs."""
    P = [(-.19, -.52), (.19, -.52), (.19, -.22), (.10, -.14), (-.10, -.14), (-.19, -.22)]; g.plate([M(a, y, .525) for a, y in P], Z, .055*k); [g.lathe([(0, 0), (.022*k, 0), (.022*k, .08*k), (0, .08*k)], M(a, y, .43), Z, 10 if hi else 5) for a in (-.14, .14) for y in (-.46, -.24)]; hi and g.lathe([(0, 0), (.055*k, 0), (.055*k, .012), (0, .016)], M(0, -.33, .552), Z, 20)
def arc(g, T0, x, r, a0, a1, t=.045):
    hi = not U.LOD; n = 20 if hi else 8; A = [math.radians(lerp(a0, a1, i/n)) for i in range(n+1)]; M = lambda q, a: T0+V((x, q*math.cos(a), q*math.sin(a))); g.plate([M(r, a) for a in A]+[M(r*.84, a) for a in A[::-1]], X, t); hi and [g.box((t, .024, .022), F_(M(r-.004, a)-X*(t/2), V((0, math.cos(a), math.sin(a))), X)) for a in [lerp(A[0]+.02, A[-1]-.02, i/34) for i in range(35)]]; g.bar([T0+V((x-t/2, 0, 0)), M(r*.86, A[len(A)//2])-X*(t/2)], X, .12, t*.7)
def station(h, q, x, zt, k=1.0, big=True):
    """The layer's or the trainer's corner by a cheek: gear heads, shafts, the big white wheel, telescope and seat."""
    hi = not U.LOD; sg = U.sg; p = lambda a, y, z: V((q*(x+a*k), y*k, z*k)); kk = 6 if hi else 3; zt /= k
    h.lathe([(0, 0), (.15*k, 0), (.15*k, .05*k), (.11*k, .08*k), (.11*k, .14*k), (0, .14*k)], p(.02, .02, zt-.52), X*q, sg(26)); hi and bolts(h, p(.07, .02, zt-.52), X*q, .13*k, 8, .010, .009); h.bar([p(.10, .02, zt-.52), p(.12, .46, zt-.62)], X*q, .10*k, .08*k); h.lathe([(0, -.10*k), (.10*k, -.10*k), (.12*k, -.06*k), (.12*k, .08*k), (.07*k, .12*k), (0, .12*k)], p(.13, .50, zt-.62), Y, sg(22))
    wheel(h, p(.33, .50, zt-.60), X*q, .21*k if big else .16*k, 4, w=.016); h.lathe([(0, 0), (.03*k, 0), (.03*k, .20*k), (0, .20*k)], p(.15, .50, zt-.60), X*q, sg(12)); h.tube([p(.13, .56, zt-.66), p(.06, .62, zt-1.0), p(.02, .60, .30)], .028*k, kk); h.bar([p(.04, .20, zt-.20), p(.20, .36, zt+.10)], Y, .07*k, .05*k); scope(h, p(.20, .44, zt+.18), l=.52*k, r=.036*k); h.tube([p(.20, .30, zt+.10), p(.20, .62, zt-.10), p(.14, .50, zt-.48)], .016*k, kk, 'rail')
    pad(h, p(.36, -.18, zt-.98), post=(zt-.98)*k-.22, a=.17*k, rest=.24*k)
def ha(S, O, GX=(0,), XC=.37):
    hi, T0, base, h, c, g = start(S); sg = U.sg; h.dome = base.dome = 4; kk = 6 if hi else 3; k = O.get('k', 1.0); ZT = T0.z; L = S['muzzle']; R = O.get('ring', .92)
    base.lathe([(R-.35, 0), (R+.08, 0), (R+.08, .035), (R, .05), (R-.02, .09), (R-.35, .09)], (0, 0, 0), Z, sg(68)); hi and bolts(base, (0, 0, .036), Z, R+.035, 28, .016, .014); h.lathe([(0, .10), (R-.06, .10), (R-.04, .12), (R-.04, .22), (R-.08, .25), (0, .25)], (0, 0, 0), Z, sg(68))
    for q in (-1, 1):
        C = [(-.56*k, .25), (-.20*k, ZT-.06), (-.15*k, ZT+.10), (.13*k, ZT+.10), (.18*k, ZT-.06), (.60*k, .25)]; bracket(h, q*XC, C, .06, .13, q); O.get('big', 0) and [h.bar([V((q*(XC+.040), a, z)) for a, z in pp], lambda i: (0, s1, .25), .075, .020) for s1, pp in ((-1, ((-.565*k, .25), (-.205*k, ZT-.06), (-.155*k, ZT+.09))), (1, ((.605*k, .25), (.185*k, ZT-.06), (.135*k, ZT+.09))))]; hi and O.get('big', 0) and [h.rivets([V((q*(XC+.031), a0, z0)), V((q*(XC+.031), a1, z1))], X*q, .085, .016) for a0, z0, a1, z1 in ((-.47*k, .36, -.17*k, ZT-.14), (.50*k, .36, .14*k, ZT-.14), (-.10*k, .36, -.07*k, ZT-.25), (.15*k, .36, .09*k, ZT-.25))]; h.lathe([(0, 0), (.15*k, 0), (.15*k, .035), (.10*k, .06), (.10*k, .09), (0, .09)], V((q*(XC+.03), T0.y, ZT)), X*q, sg(26)); hi and bolts(h, V((q*(XC+.065), T0.y, ZT)), X*q, .125*k, 8, .012, .011)
        h.plate([V((q*(XC+.02), y, z)) for y, z in ((-.02, .25), (.08, .25), (.03, ZT-.18), (-.03, ZT-.18))], X*q, .07); hi and [h.box((.09, .10, .05), F_(V((q*(XC+.05), y, .25)), Z, Y)) for y in (-.50*k, .50*k)]
        station(h, q, XC+.03, ZT, k); P = [V((q*.45, -.92*k, .24)), V((q*(XC+.68), -.80*k, .24)), V((q*(XC+.68), .55*k, .24)), V((q*.45, .85*k, .24))]; h.plate(P, Z, .022, 'tread'); h.tube(P, .014, kk, closed=True)
    h.box((2*XC-.02, .07, .34), F_(V((0, .46*k, .25)), Z, Y), c=.01 if hi else 0); h.bar([V((-XC-.03, .50*k, .62)), V((XC+.03, .50*k, .62))], V((0, 1, .4)).normalized(), .12, .04)
    g.lathe([(0, -XC+.078), (.11*k, -XC+.078), (.11*k, XC-.078), (0, XC-.078)], T0, X, sg(22)); arc(g, T0, -XC+.135, .62*k, 185, 292)
    names = ['C'] if len(GX) == 1 else ['L', 'R']; bars = [gun(g, T0, 'Barrel_Recoil_'+n, x, O, L, -1 if x <= 0 else 1) for n, x in zip(names, GX)]
    if O.get('shield'): O['shield'](h, T0, hi)
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.42, L-.01))
def P12(L): return [(.10, .2), (.158, .52), (.158, 1.05), (.148, 1.08), (.135, 1.9), (.130, 1.93), (.100, L-.30), (.097, L-.18), (.108, L-.11), (.110, L-.03), (.102, L)]
