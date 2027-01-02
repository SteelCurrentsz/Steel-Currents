"""The single, air cooled 40 mm Bofors and the low carriage it was drawn with, as its navies took it over from the armies: off the lettered side view of the gun M1 in the mounting Mark 3 (US Ordnance), the scale from the gun's published length. The outside only, every casing a plain solid. What stands round it, deck ring, shields and rails, is each navy's own."""
from smallguns import *
from sovturret import *
L = 3.20
def gun40(g, T0, name, sg, hi, guides=True, x=0.0, sights=.98):
    """The gun: its long casing with the loader over its rear end, the spring's housing, the barrel and its flash hider, the recoil cylinder beneath, the toothed arc."""
    kk = 6 if hi else 3; o = T0+X*x; B = lambda x0, x1, y0, y1, z0, z1, m='paint', c=.008: g.box((x1-x0, y1-y0, z1-z0), Matrix.Translation(o+V(((x0+x1)/2, (y0+y1)/2, z0))), m, c=c if hi else 0)
    B(-.11, .11, -.34, .64, -.17, .125); B(-.085, .085, .18, .58, .125, .148); B(-.095, .095, -.37, -.34, -.16, .11); g.lathe([(0, .62), (.112, .62), (.112, .80), (.104, .82), (.104, 1.17), (.09, 1.19), (.09, 1.22), (.098, 1.23), (.098, 1.27), (.06, 1.28), (0, 1.28)], o, Y, sg(30)); hi and bolts(g, o+Y*1.275, Y, .078, 8, .007, .006)
    g.lathe([(0, .56), (.05, .56), (.05, 1.10), (.062, 1.11), (.062, 1.16), (.045, 1.17), (0, 1.17)], o-Z*.17, Y, sg(20)); g.box((.05, .07, .10), Matrix.Translation(o+V((0, 1.0, -.16))), c=.005 if hi else 0)
    for q in (-1, 1):
        g.plate([o+V((q*.112, y, z)) for y, z in ((.10, -.09), (.42, -.09), (.42, .06), (.10, .06))], X*q, .008); hi and [hexb(g, o+V((q*.11, y, z)), X*q, .009, .007, False) for y in (-.28, -.10, .05, .50, .60) for z in (-.14, .095)]; hi and [g.lathe([(0, 0), (.02, 0), (.02, .006), (0, .008)], o+V((q*.11, y, .01)), X*q, 12, 'dark') for y in (-.20, .53)]
    # the loader: the tall guides, the clip of rounds between them
    B(-.105, .105, -.30, .14, .125, .165)
    if guides:
        for q in (-1, 1):
            for y0, y1, z1 in ((.06, .12, .50), (-.27, -.15, .55)): g.plate([o+V((q*.085, y, z)) for y, z in ((y0, .16), (y1, .16), (y1-.015, z1), (y0+.015, z1))], X*q, .014)
            g.bar([o+V((q*.088, .10, .33)), o+V((q*.088, -.25, .33))], X*q, .04, .008)
    else: carve(g, tuple(o+V((-.10, -.30, .16))), tuple(o+V((.10, .14, .52))), [], c=.02)
    if guides:
        for i in range(4 if hi else 2): z = .205+.068*i*(1 if hi else 2); g.lathe([(0, 0), (.031, 0), (.031, .006), (.028, .008), (.0275, .20), (.0205, .25), (.0205, .30), (.0165, .35), (.007, .41), (0, .412)], o+V((0, -.31, z)), Y, 10 if hi else 6, 'brass')
    R0, R1 = .28, .36; n = 18 if hi else 7; A = [lerp(math.radians(-175), math.radians(-62), k/n) for k in range(n+1)]; g.plate([o+V((.03, R1*math.cos(a), R1*math.sin(a))) for a in A]+[o+V((.03, R0*math.cos(a), R0*math.sin(a))) for a in A[::-1]], X, .05); hi and [g.box((.05, .020, .014), F_(o+V((.005, (R1-.002)*math.cos(a), (R1-.002)*math.sin(a))), V((0, math.cos(a), math.sin(a))), Y if abs(math.cos(a)) < .7 else Z), 'dark', c=0) for a in [lerp(A[0]+.03, A[-1]-.03, k/23) for k in range(24)]]; [g.bar([o+V((.005, .0, -.14)), o+V((.005, (R0+.02)*math.cos(a), (R0+.02)*math.sin(a)))], X, .05, .05) for a in (A[2], A[-2])]
    g.lathe([(0, -.135), (.06, -.135), (.06, .135), (0, .135)], o, X, sg(18))
    if sights:
        for q in (-1, 1):                                                       # the two ring sights on their links, well forward over the spring's housing
            c = o+V((q*.30, sights, .26)); ya = sights*.26; g.tube([o+V((q*.085, ya, .12)), o+V((q*.085, ya, .215)), o+V((q*.22, ya, .215)), o+V((q*.30, sights*.56, .15)), c-Z*.10], .012, kk, 'rail'); n_ = 26 if hi else 10; [g.tube([c+V((r*math.cos(t), 0, r*math.sin(t))) for t in [2*pi*i/n_ for i in range(n_)]], .0035, 5 if hi else 3, 'dark', closed=True) for r in (.098, .062, .025)]; [g.tube([c+V((.025*math.cos(t), 0, .025*math.sin(t))), c+V((.098*math.cos(t), 0, .098*math.sin(t)))], .003, 4 if hi else 3, 'dark') for t in (0, pi/2, pi, 1.5*pi)]; g.tube([o+V((q*.285, sights*.48, .145)), o+V((q*.285, sights*.48, .25))], .005, 4, 'dark')
    b = Part(name, o); b.lathe([(.03, 1.28), (.056, 1.28), (.056, 1.36), (.050, 1.38), (.040, 2.90), (.047, 2.905), (.047, 2.945), (.038, 2.95), (.038, 2.99), (.046, 3.0), (.068, L-.01), (.070, L), (.062, L), (.036, 3.01), (.020, 2.99), (.020, 2.8), (0, 2.8)], o, Y, sg(24), 'gun'); return b
def carriage(h, T0, zb, sg, hi, sx=.52, wheels=True):
    """The turning plate at zb, two cheeks up to the trunnions, the balance cylinders lying forward between them, a seat with its crank and foot rests either side."""
    kk = 6 if hi else 3; YT, ZT = T0.y, T0.z
    for q in (-1, 1):
        C = [(.52, zb), (.50, zb+.28), (.40, ZT-.24), (YT+.10, ZT+.08), (YT-.08, ZT+.08), (YT-.14, ZT-.05), (YT-.02, zb+.25), (YT-.12, zb)]; h.plate([V((q*.165, y, z)) for y, z in C], X*q, .022); h.bar([V((q*.175, y, z)) for y, z in C[:4]], X*q, .03, .03) if 0 else None; hi and h.tube([V((q*.155, y, z)) for y, z in C], .012, 5); h.lathe([(0, 0), (.085, 0), (.085, .03), (.055, .04), (.055, .06), (0, .06)], V((q*.165, YT, ZT)), X*q, sg(20)); hi and [hexb(h, V((q*.195, YT, ZT))+V((0, .07*math.cos(a), .07*math.sin(a))), X*q, .007, .006, False) for a in [2*pi*i/8 for i in range(8)]]
        g0 = V((q*.165, YT+.34, ZT-.47)); h.lathe([(0, 0), (.125, 0), (.125, .07), (.105, .085), (0, .085)], g0, X*q, sg(26)); hi and bolts(h, g0+X*q*.07, X*q, .113, 10, .008, .008); h.tube([g0+X*q*.08, g0+X*q*.22+Y*-.02], .024, kk+1)
        # the layer's double crank, his seat on its arm, the rests for his feet
        a = g0+V((q*.24, -.02, .02)); h.lathe([(0, 0), (.035, 0), (.035, .05), (0, .05)], a, X*q, sg(12)); [h.bar([a+X*q*.03, a+V((q*.03, s*.05, s*.15))], X, .03, .014) for s in (-1, 1)]; [h.lathe([(0, 0), (.014, 0), (.017, .05), (.013, .10), (0, .10)], a+V((q*.035, s*.05, s*.15)), X*q*s, sg(10), 'wood') for s in (-1, 1)]
        s = V((q*sx, YT-.28, zb+.30)); k = 18 if hi else 8; h.tube(spline([V((q*.16, YT+.02, zb+.10)), V((q*.36, YT-.02, zb+.10)), V((q*sx, YT-.20, zb+.14)), s-Z*.01], 4 if hi else 1), .024, kk+1); loft(h, [[s+V((.21*f*math.cos(t), .17*f*math.sin(t), z+(.05*max(0, -math.sin(t))*f))) for t in [2*pi*i/k for i in range(k)]] for f, z in ((.35, -.010), (.8, .0), (1, .035), (.97, .040), (.75, .012))], 'dark')
        h.bar([V((q*.17, .46, zb+.06)), V((q*sx, .52, zb+.05))], Z, .07, .03); [h.box((.10, .26, .020), F_(V((q*(sx+e*.10), .58, zb+.10)), V((0, -.5, 1)), X), 'tread', c=.004 if hi else 0) for e in (-1, 1)]
    for x in (-.07, .07): h.lathe([(0, 0), (.058, 0), (.058, .80), (.050, .82), (0, .82)], V((x, YT+.31, ZT-.42)), V((0, 1, .03)).normalized(), sg(22)); hi and h.lathe([(.055, .70), (.064, .705), (.064, .735), (.055, .74)], V((x, YT+.31, ZT-.42)), V((0, 1, .03)).normalized(), 22)
    h.box((.33, .05, .22), Matrix.Translation(V((0, .49, zb))), c=.008 if hi else 0)
