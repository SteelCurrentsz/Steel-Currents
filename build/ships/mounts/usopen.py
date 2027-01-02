"""What the American open mountings share: the drum of a stand on its bolted foot, the pointer's and the trainer's stations (the case with its two wheels, the round receivers, the steel seat with its back, the foot rest), the yoke the sights ride in, sliding-wedge breech housings. The outside only."""
from rnopen import *
from smallguns import *
from jpha import arc
def foot(base, h, hi, r, r1, z1, zt, n=24, bead=.05, well=None):
    "foot flange with its bolts, the fat round bead at the bottom of the carriage, the drum above it"
    sg = U.sg; base.lathe([(r*.55, 0), (r, 0), (r, .028), (r-.05, .038), (r-.07, .075), (r*.55, .075)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .029), Z, r-.026, n, .016, .015)
    k = 8 if hi else 4; h.lathe([(0, .082), (r1+.06, .082)]+[(r1+.05+bead*math.cos(a), .082+bead+bead*math.sin(a)) for a in [lerp(-pi/2, pi/2, i/k) for i in range(k+1)]]+[(r1+.015, .09+2*bead), (r1, .12+2*bead), (r1*.96 if not well else r1-.005, z1)]+([(zt, z1+.02), (0, z1+.02)] if not well else [(well, z1), (well, .10), (0, .10)]), (0, 0, 0), Z, sg(56))
def receiver(h, p, n, r=.095, d=.09, glass=False):
    "a round dial case: a drum with its bolted lid"
    hi = not U.LOD; h.lathe([(0, 0), (r*.92, 0), (r, .012), (r, d-.014), (r*.96, d), (0, d+(.012 if not glass else 0))], p, n, U.sg(24)); glass and h.lathe([(0, d), (r*.80, d), (r*.80, d+.003), (0, d+.003)], p, n, U.sg(20), 'glass'); hi and bolts(h, V(p)+V(n).normalized()*d, n, r*.90, 6, .007, .006)
def seat(h, p, yaw=0, back=True, k=1.0):
    "a pressed steel seat with its tall flat back, off its post's top p; yaw turns it about the post"
    hi = not U.LOD; R_ = Matrix.Translation(V(p)) @ Matrix.Rotation(yaw, 4, 'Z'); m = 16 if hi else 8; O = [(.19*k*math.copysign(abs(math.cos(a))**.75, math.cos(a)), .17*k*math.copysign(abs(math.sin(a))**.75, math.sin(a))) for a in [2*pi*i/m for i in range(m)]]; h.plate([R_ @ V((x, y, .012+.05*(abs(x)/.19/k)**3)) for x, y in O], Z, .016); h.tube([R_ @ V((x, y, .012+.05*(abs(x)/.19/k)**3)) for x, y in O], .009, 5 if hi else 3, closed=True)
    if back: h.bar([R_ @ V((0, -.10*k, 0)), R_ @ V((0, -.20*k, .03)), R_ @ V((0, -.235*k, .14))], (0, -.3, 1), .05, .012); h.plate([R_ @ V((x*k, -.235*k-.10*(z-.1), z)) for x, z in ((-.10, .10), (.10, .10), (.14, .18), (.14, .42), (.08, .46), (-.08, .46), (-.14, .42), (-.14, .18))], V((0, 1, .10)), .014)
def gearcase(h, p, q, r=.12, w=.13, wheels=True, tilt=0.0, fore=1):
    "the station's case: a round-cornered box on its side arm, a wheel at either end of the shaft through it, a receiver on top"
    hi = not U.LOD; c = .02 if hi else 0; p = V(p); h.box((.20, .20, .17), F_(p-Z*.085, Z, Y), c=c); h.lathe([(0, -w), (.026, -w), (.026, w), (0, w)], p, X, U.sg(12)); h.lathe([(0, -.115), (.05, -.115), (.05, .115), (0, .115)], p, X, U.sg(16))
    if wheels: [wheel(h, p+X*e*(w+.015), X*e, r, 4, 'rail', .012) for e in (-1, 1)]
    hi and bolts(h, p+Z*.085, Z, .07, 4, .010, .009)
def slide(g, T0, y0, y1, r, hi, rings=(), rim=.014):
    "the cradle: a cylinder round the gun with its rims"
    g.lathe([(r*.5, y0), (r, y0), (r+rim, y0+.01), (r+rim, y0+.05), (r, y0+.06), (r, y1-.06), (r+rim, y1-.05), (r+rim, y1-.01), (r, y1), (r*.5, y1)], T0, Y, U.sg(36)); [g.lathe([(r-.004, y-.02), (r+rim*.8, y-.018), (r+rim*.8, y+.018), (r-.004, y+.02)], T0, Y, U.sg(36)) for y in rings]; hi and bolts(g, T0+Y*(y1-.001), Y, r*.86, 12, .009, .008)
