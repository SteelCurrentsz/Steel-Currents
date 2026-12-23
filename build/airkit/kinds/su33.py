"""Sukhoi Su-33: one great lifting body with an engine slung under each side of it, foreplanes,
wings and tailplanes that fold for the Kuznetsov's hangar, and a sting between her nozzles.
Off the published three-view of her family and photographs of her aboard."""
from jets import *
import skin as sk
from skin import hx, WHITE
PLANE = Jet; UPY = 1.03
def Q(z, *P): return (z, [(x, y+UPY) for x, y in P])
def N(z, t, b, w, m): c = lambda a, e: (w*abs(math.sin(a)), m+e*abs(math.cos(a))); return Q(z, (0, t), c(.42, t-m), c(.80, t-m), c(1.2, t-m), (w, m), c(1.2, b-m), c(.85, b-m), c(.44, b-m), (0, b))
BODY = Shell([N(10.10, .762, .742, .010, .752), N(9.85, .895, .645, .125, .77), N(9.4, 1.095, .54, .270, .81), N(8.9, 1.285, .475, .392, .87), N(8.3, 1.47, .445, .495, .945), N(7.7, 1.63, .455, .570, 1.02), N(7.2, 1.755, .485, .612, 1.09),
 Q(6.9, (0, 1.80), (.27, 1.755), (.47, 1.57), (.585, 1.33), (.650, 1.13), (.605, .90), (.47, .66), (.26, .54), (0, .50)),
 Q(6.0, (0, 1.84), (.34, 1.82), (.52, 1.62), (.62, 1.38), (.745, 1.155), (.62, .96), (.49, .71), (.28, .58), (0, .54)),
 Q(5.0, (0, 1.88), (.37, 1.87), (.54, 1.67), (.66, 1.42), (.850, 1.17), (.65, 1.02), (.51, .76), (.30, .63), (0, .585)),
 Q(4.0, (0, 1.94), (.38, 1.93), (.56, 1.72), (.72, 1.45), (1.02, 1.18), (.70, 1.06), (.52, .81), (.31, .68), (0, .635)),
 Q(3.24, (0, 1.98), (.39, 1.96), (.57, 1.74), (.80, 1.46), (1.19, 1.185), (.78, 1.08), (.53, .86), (.31, .725), (0, .68)),
 Q(3.18, (0, 2.56), (.27, 2.47), (.50, 2.02), (.80, 1.47), (1.21, 1.185), (.79, 1.08), (.53, .86), (.31, .73), (0, .685)),
 Q(2.4, (0, 2.48), (.29, 2.38), (.54, 1.94), (.92, 1.46), (1.58, 1.19), (.95, 1.09), (.55, .90), (.32, .77), (0, .73)),
 Q(1.2, (0, 2.34), (.30, 2.24), (.60, 1.84), (1.08, 1.44), (1.82, 1.195), (1.10, 1.08), (.58, .95), (.32, .83), (0, .79)),
 Q(0, (0, 2.12), (.31, 2.03), (.66, 1.72), (1.18, 1.425), (1.95, 1.195), (1.2, 1.05), (.62, .93), (.32, .85), (0, .82)),
 Q(-2, (0, 1.76), (.32, 1.70), (.72, 1.545), (1.25, 1.42), (1.98, 1.20), (1.25, 1.02), (.66, .88), (.34, .83), (0, .82)),
 Q(-4.2, (0, 1.42), (.33, 1.405), (.75, 1.385), (1.28, 1.375), (1.98, 1.18), (1.25, 1.0), (.66, .84), (.34, .80), (0, .79)),
 Q(-6.2, (0, 1.31), (.33, 1.31), (.72, 1.30), (1.26, 1.30), (1.95, 1.10), (1.22, .95), (.62, .79), (.33, .76), (0, .75)),
 Q(-8.15, (0, 1.25), (.28, 1.245), (.55, 1.22), (.95, 1.19), (1.30, 1.05), (.95, .90), (.55, .78), (.30, .74), (0, .73))], wide=4, hard=(4,), dens=[.8, .8, .9, .9, .9, .9, .8, .8])
def mouth(): return [(.80, 1.06, 1.05), (1.28, 1.09, 1.03), (1.74, 1.06, .93), (1.80, .98, .78), (1.83, .58, 0.05), (1.80, .20, -.62), (1.68, .07, -.80), (1.25, .045, -.84), (.90, .065, -.82), (.78, .18, -.64), (.73, .58, .08), (.76, .98, .85)]
cx, cy = 1.245, .665
def rnd(r, sq=.0): return [(cx+(r+sq*abs(math.sin(2*a)))*math.sin(a), cy+(r+sq*abs(math.sin(2*a)))*math.cos(a)) for a in (-.72, 0, .72, 1.02, PI/2, 2.12, 2.42, PI, -2.42, -2.12, -PI/2, -1.02)]
UPN = lambda R: [(q[0], q[1]+UPY, *q[2:]) for q in R]
NAC = Ring([(1.45, UPN(mouth())), (.0, UPN([(x, y+.004, d*.10) for x, y, d in mouth()])), (-3.2, UPN([(.78, 1.10), (1.26, 1.16), (1.74, 1.10), (1.82, .98), (1.845, .60), (1.78, .22), (1.62, .10), (1.25, .06), (.90, .10), (.74, .22), (.69, .60), (.72, .98)])), (-5.6, UPN(rnd(.605, .05))), (-8.12, UPN(rnd(.575)))], hard=(0, 2, 6, 8), dens=[1, 1, .7, 1, 1, .7, 1, 1, .7, 1, 1, .7])
ROOT, CLIP = 1.72, 3.62
W = Surf([(1.72, .20), (7.12, -4.57)], [(1.72, -5.70), (2.25, -5.72), (7.12, -6.60)], [(1.72, 1.215+UPY), (7.12, 1.20+UPY)], [(1.72, .050), (7.12, .038)], ROOT, 7.12, CLIP, None, 0, .15, .014)
C = Surf([(1.40, 2.62), (3.18, .60)], [(1.40, .92), (3.18, .08)], [(1.4, 1.20+UPY), (3.18, 1.22+UPY)], .042, 1.45, 3.18, None, None, 0, 0, 0)
S = Surf([(1.98, -6.03), (4.86, -8.62)], [(1.98, -9.25), (4.30, -9.50), (4.86, -8.68)], [(1.9, .78+UPY), (4.9, .78+UPY)], .042, 2.02, 4.855, 3.55, None, 0, 0, 0, extra=(4.30,))
F = Fin([(1.28+UPY, -4.15), (4.60+UPY, -6.78)], [(1.28+UPY, -7.42), (4.40+UPY, -7.72), (4.60+UPY, -6.84)], 1.18+UPY, 4.60+UPY, None, .044, 0); F.s.extra = (4.40+UPY,)
V = Fin([(-.72, 0), (0, 0)], [(-.72, 0), (0, 0)], -.7, 0, None, .04)
FLAP = [(1.9, -4.55), (5.05, -5.62)]; AIL = [(5.05, -5.62), (6.9, -5.98)]; SLAT = [(1.95, -.72), (7.1, -5.05)]
HOOD = [(z, t+UPY, s+UPY, w) for z, t, s, w in ((6.98, 1.80, 1.79, .16), (6.7, 1.95, 1.795, .28), (6.3, 2.20, 1.80, .37), (5.85, 2.43, 1.815, .43), (5.35, 2.595, 1.83, .465), (4.8, 2.66, 1.86, .47), (4.2, 2.655, 1.90, .46), (3.6, 2.605, 1.94, .42), (3.2, 2.555, 1.98, .37))]
EX, EY = cx, cy+UPY; FX = 1.90
INFO = dict(R=1, hoodc=1.83+UPY, crew=[(4.95, 2.36+UPY)]); OWN = dict(fus=(2, .5, 7.4), fin=(2, -7.6, -5.0), finI=(2, -7.6, -5.0)); FINE = dict(fus=1.05)
AB = [(0, 2.55), (.30, 2.55), (.30, .45), (0, .45)]
def build(p):
    p.fuselage(BODY, tail=-4.9, gap=.50, nq=28); p.shut(BODY, BODY.lo); p.skin(NAC, 'nac', n=26, gap=.62, segz=(-4.9, 'tail')); p.duct(NAC.at(1.45, NAC.ts(26 if p.hi else 10)), (cx, cy-.05+UPY, -.55), .45, lip=.022, fan_n=22)
    p.nozzle((EX, EY, -8.10), .570, .450, 1.28, n=16, saw=.02, seg='tail', deep=1.0)
    # what is between her engines, drawn out into the sting that holds her braking 'chute
    p.loft([(-7.9, 0, .985+UPY, .50, .22, 3), (-8.6, 0, .98+UPY, .44, .23, 2.6), (-9.2, 0, .96+UPY, .33, .25, 2.2), (-9.7, 0, .93+UPY, .245, .235, 2), (-10.15, 0, .90+UPY, .15, .15, 2), (-10.45, 0, .885+UPY, .07, .07, 2), (-10.56, 0, .88+UPY, .015, .015, 2)], 'upper', 'tail', half=False, n=18)
    # the booms outboard of the engines, that carry fins and tailplanes
    p.loft([(-3.9, 1.93, 1.10+UPY, .03, .02, 3), (-4.4, 1.94, 1.06+UPY, .13, .13, 3), (-5.6, 1.95, .98+UPY, .17, .24, 3), (-7.6, 1.93, .92+UPY, .16, .24, 3), (-8.4, 1.90, .88+UPY, .11, .16, 3), (-8.75, 1.88, .86+UPY, .03, .05, 3)], 'upper', 'tail', n=16)
    p.wing(W, n=10 if p.hi else 4); p.slab(C, 'body', ('canU', 'canL'))
    p.wing(S, ('stabU', 'stabL'), ('tail', 'tail', 'stabOR'), caps=False, n=7 if p.hi else 4); p.move('stabOR', kind='flip', pair=True, at=(3.55, .80+UPY, -8.0), axis=(0, 0, 1), open=1.60, seg='tail', body=True)
    H = p.H; p.H = Soup(); p.fin(F, both=True); h = p.H; p.H = H; h.done(); H.add(h.P+A([FX, 0, 0]), h.N, h.G, h.S, h.M, h.U)
    if True:       # ventral fins
        T = A([[(1.99+dx, y+UPY, z) for z, dx in ((a, 0), (a-.35, .022), (b+.3, .018), (b, 0))] for y, a, b in ((.80, -4.95, -7.10), (.06, -5.72, -7.18))]); p.h(facing(sheet(T), (1, 0, 0)), 'lower', 'tail'); p.h(facing(sheet(T*[-1, 1, 1]+[3.98, 0, 0]), (-1, 0, 0)), 'lower', 'tail'); p.h(facing(sheet(A([T[1], T[1]*[-1, 1, 1]+[3.98, 0, 0]])), (0, -1, 0)), 'lower', 'tail')
    p.loft([(-3.42, 7.21, 1.20+UPY, .03, .03), (-3.62, 7.21, 1.20+UPY, .07, .07, 3), (-6.4, 7.21, 1.20+UPY, .07, .07, 3), (-6.68, 7.21, 1.20+UPY, .04, .05, 3)], 'lower', 'wingOutR', n=12)
    p.canopy(HOOD, 6.98, 3.20, frames=[(5.86, .06), (3.86, .045), (3.24, .06)], rails=[(.02, .018, 6.9, 3.2)], aft=None, n=2.1, yc=1.83+UPY)
    # her wheels' bays, in a swelling where wing and engine meet
    B = Ring([(z, UPN(P)) for z, P in ((1.15, ((1.70, 1.18), (1.82, 1.20), (1.90, 1.17), (1.84, 1.10), (1.72, 1.12))), (.5, ((1.70, 1.20), (2.05, 1.22), (2.20, 1.15), (2.05, .82), (1.72, .74))), (-1.7, ((1.70, 1.20), (2.10, 1.22), (2.32, 1.14), (2.18, .76), (1.72, .64))), (-3.2, ((1.70, 1.20), (2.05, 1.22), (2.20, 1.14), (2.05, .84), (1.72, .74))), (-4.1, ((1.70, 1.18), (1.88, 1.20), (1.95, 1.15), (1.88, 1.05), (1.72, 1.0))))], dens=[.6, .8, 1.4, 1, .6]); p.skin(B, 'bulge', n=14, gap=.7)
    if p.hi:
        p.hatch('mainbay', [(1.84, .30), (2.24, .30), (2.24, -2.10), (1.84, -2.10)], 1.17+UPY, y=(.5+UPY, 1.12+UPY), only=('bulge', 'nac', 'wingL'), doors=[dict(poly=[(1.84, .30), (2.24, .30), (2.24, -2.10), (1.84, -2.10)], at=(2.24, 1.02+UPY, -.9), axis=(0, 0, 1), open=1.35)])
        p.hatch('nosebay', [(0, 6.62), (.30, 6.62), (.30, 4.10), (0, 4.10)], 1.28+UPY, y=(.3+UPY, .95+UPY), doors=[dict(poly=[(0, 6.62), (.30, 6.62), (.30, 4.10), (0, 4.10)], at=(.30, .60+UPY, 5.4), axis=(0, .04, 1), open=1.45)])
        p.hatch('airbrake', AB, lambda x, z: BODY.top(np.asarray(z), np.asarray(x))-.07, up=True, y=(2.0+UPY, 3+UPY), ribs=0, doors=[dict(poly=AB, at=(0, float(BODY.top(2.55)), 2.55), axis=(1, 0, 0), open=.90, kind='brake', name='brake', edge='upper')])
        p.w(tube([(0, float(BODY.top(1.3))-.06, 1.3), (0, float(BODY.top(1.3))+.62, .97)], .035, 8), 'chrome', 'brakeJ', tag=7) if False else None
    p.leg((2.02, 1.02+UPY, -1.72), (2.24, .515, -1.58), .515, .17, -1.60, (1, 0, 0), rk=.105, slide=.50, lx=2.02, link=1, braces=[((2.0, 1.05+UPY, -.85), .50, .046)])
    p.noseleg((0, 1.10+UPY, 4.42), (0, .32, 4.20), .32, .09, -1.45, twin=.185, rk=.095, slide=.52, bar=False, light=(.36, .50), stow=False)
    for x, z0, z1 in ((3.02, -3.6, -1.1), (4.55, -4.5, -2.6), (6.05, -5.4, -4.1)): p.pylon((x, float(W.at(x, (z0+z1)/2, -1))), z0, z1, .26 if x < 6 else .16, w=.12, seg='wingInR' if x < CLIP else 'wingOutR', rail=1.6)
    p.pylon((cx, .07+UPY), -3.2, -.9, .16, w=.12, seg='body'); p.pylon((0, .82+UPY), -1.9, .3, .22, w=.12, seg='body', half=False) if p.hi else 0
    p.hook((0, .74+UPY, -5.3), (0, .72+UPY, -8.7), r=.045)
    if p.hi:
        p.w(tube([(0, .752+UPY, 10.05), (0, .748+UPY, 10.22), (0, .745+UPY, 10.60)], [.026, .018, .010], 10), 'metal', tag=7); p.ball_turret((-.17, 1.845+UPY, 7.06), .125, sw='upper', eyes=((0, 0, .75),)); p.w(tube([(-.17, 1.70+UPY, 7.06), (-.17, 1.80+UPY, 7.06)], [.15, .13], 14), 'upper')
        for z in (8.0,): p.h(tube([(.56, .95+UPY, z), (.70, .92+UPY, z), (.71, .92+UPY, z+.42)], [.024, .016, .010], 8), 'metal', tag=7)
        p.blade_aerial((0, float(BODY.top(-1.0)), -1.0), .22, .34); p.blade_aerial((0, .50+UPY, 7.3), -.18, .22, sw='lower')
        p.h(lathe([(0, .015), (.05, .010), (.066, -.05)], (1.12, 1.34+UPY, 3.45), 'z', 10), None, tag=22); p.w(box((-1.02, 1.35+UPY, 3.85), (.16, .10, .9)), 'metal', tag=7)      # her gun, in her starboard root
        H = p.H; p.H = Soup(); [p.loft([(-6.9, 0, y+UPY, .012, .012), (-7.0, 0, y+UPY, .05, .05), (-7.75, 0, y+UPY, .055, .055), (-7.9, 0, y+UPY, .03, .03)], 'lower', 'tail', n=10) for y in (3.95,)]; h = p.H; p.H = H; h.done(); H.add(h.P+A([FX, 0, 0]), h.N, h.G, h.S, h.M, h.U)
        for z in (-.2, -.45, -.70, -.95): p.h(facing(tris([(.92, .058+UPY, z), (1.58, .058+UPY, z), (1.58, .050+UPY, z-.13), (.92, .050+UPY, z-.13)], [(0, 1, 2, 3)])-[0, .012, 0], (0, -1, 0)), 'seal')      # the louvres under her intakes
    p.meta.update(span=14.7, stand=[((.515, -1.58), .515), ((.32, 4.20), .32)], mid=0, tip=(7.1, 1.2+UPY, -5.6), cuts=dict(root=2.0, clip=CLIP, tail=-4.9, y=1.2+UPY, z=-2.5, ty=1.0+UPY, reach=.35), nose=(0, .75+UPY, 10.10), guns=[(-1.12, 1.34+UPY, 3.5)], exhaust=[(EX, EY, -9.4), (-EX, EY, -9.4)], eye=(0, 2.42+UPY, 5.05), fold=dict(at=(CLIP, 1.30+UPY, -4), axis=(0, 0, 1), up=1.60))
ENS_B = hx(0x27489b)
class Paint(sk.Paint):
    UP, LOW = hx(0x6d9fb6), hx(0x9dc3d3); SW = dict(bay=hx(0x9aa58f), leg=hx(0xaab4b5), duct=hx(0x8b9496), engine=hx(0x5d5f60), doorin=hx(0x9aa58f), wheel=hx(0x3f7d4a), nozzle=hx(0x5d5148), radome=hx(0xe6e7e3)); wear = .8
    D1, D2 = hx(0x3c6f93), hx(0xa9c4cd)
    frames = (7.7, 6.9, 5.9, 4.6, 3.2, 1.9, .4, -1.2, -2.8, -4.2, -4.9, -6.2, -7.4); belts = (7.3, 6.4, 5.2, 3.9, 2.6, 1.2, -.4, -2, -3.5, -5.5, -6.8); stringers = ((.5, 3, 8.4), (-.40, -7, 8), (-1.2, -7, 1)); boxes = ((5.9, 6.7, .05, .40), (4.8, 5.7, .05, .40), (8.0, 8.8, -.1, .25), (-3.6, -2.6, -1.0, -.6))
    def line_y(s, z): return np.interp(z, [-9, -4, 2, 6, 10], [.9, 1.10, 1.14, 1.08, .74])+UPY+.0*z
    def two(s, k, on=1.):
        q = k.p*[.42, .30, .42]; a = fbm(q, 1., 5, 2); b = fbm(q+[7, 3, 1], 1.1, 9, 2); k.mix(s.D1, np.clip((a-.54)/.02+.5, 0, 1)*on); k.mix(s.D2, np.clip((b-.60)/.02+.5, 0, 1)*on)
    def on_fus(s, k):
        up = k.edge(s.line_y(k.z)-k.y, .012); s.two(k, up); s.fuselage(k); k.mix(s.sw['radome'], k.edge(8.0-k.z)); k.seam(k.z-8.0, k.v); cx_ = lambda z: k.t-(-z if not k.right else z); m = sk.stamp(NUM, cx_(7.25), k.y, .50, 0, 1.12+UPY); M = sum(sk.stamp(NUM, cx_(7.25)+a, k.y+b, .50, 0, 1.12+UPY) for a, b in ((.03, 0), (-.03, 0), (0, .03), (0, -.03))); k.mix(WHITE, np.clip(M, 0, 1)); k.mix(hx(0xb5242a), m)
        k.mix(hx(0x2c3338), k.edge(np.maximum(np.abs(k.x)-.28, np.abs(k.z-7.3)-.42))*(k.n[:, 1] > .55)*.5); s.soot(k, -6.5, .9+UPY, .4, 3, amount=.5)
    def on_nac(s, k): k.c[:] = s.LOW; [k.seam(k.z-z, k.v) for z in (.6, -1.6, -3.4, -4.9, -6.2, -7.2)]; [k.rivets(k.z-z, k.v, off=0) for z in (-.6, -2.6, -4.2, -5.5, -6.8)]; [k.box(k.z, k.v, a, a+.8, b, b+.35) for a, b in ((-2.6, .3), (-4.4, .3), (-6.0, .2), (-2.6, -.6), (-6.0, -.5))]; k.mix(hx(0x7d776c), k.edge(k.z+7.25)*.8); k.streak += np.clip((-6.3-k.z)/1.5, 0, 1)*.6*fbm(k.p*[4, 4, 1], 2., 3)
    def on_bulge(s, k): k.c[:] = s.LOW; k.seam(k.z+2.2, k.v); k.rivets(k.z+3, k.v, off=0)
    def on_wingU(s, k): s.two(k); s.surf(k, W, True, ribs=np.arange(2.2, 7, .46), flap=(1.95, 5.05, FLAP), ail=(5.05, 6.9, AIL)); k.line(k.z-table(SLAT)(k.x), k.x > 1.95, .006); s.star_(k, k.x-4.75, k.z+3.75, .47)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(2.2, 7, .46), flap=(1.95, 5.05, FLAP), ail=(5.05, 6.9, AIL)); k.line(k.z-table(SLAT)(k.x), k.x > 1.95, .006); s.star_(k, k.x-5.3, k.z+4.35, .42)
    def star_(s, k, u, v, r): sk.redstar(k, u, v, r*1.0, col=hx(0xc0262c), rim=.12); 
    def on_canU(s, k): k.c[:] = s.UP; s.two(k); s.stab(k, C, True, [(0, -9), (5, -9)], False, .45)
    def on_canL(s, k): k.c[:] = s.LOW; s.stab(k, C, False, [(0, -9), (5, -9)], False, .45)
    def on_stabU(s, k): s.two(k); s.stab(k, S, True, [(0, -99), (5, -99)], False, .45); k.seam(k.x-3.55, k.z)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -99), (5, -99)], False, .45); k.seam(k.x-3.55, k.z)
    def on_fin(s, k):
        s.two(k); s.fin(k, F, [(1.28+UPY, -6.72), (3.95+UPY, -7.02), (3.96+UPY, -9), (9, -9)], False, .45); y = k.y-UPY; k.mix(s.sw['radome'], k.edge(3.96-y)); k.line(y-3.96); r = 1 if k.right else -1; s.star_(k, (k.z+6.05)*r, y-2.55, .40)
        # the ensign of St Andrew
        u, v = (k.z+6.55)*r, y-3.55; b = np.maximum(np.abs(u)-.24, np.abs(v)-.155); k.mix(WHITE, k.edge(b)); k.mix(ENS_B, k.edge(b)*k.edge(np.abs(np.abs(u)*.545-np.abs(v)-.0)*.88-.026))
    def on_finI(s, k): s.two(k); s.fin(k, F, [(1.28+UPY, -6.72), (3.95+UPY, -7.02), (3.96+UPY, -9), (9, -9)], False, .45); y = k.y-UPY; k.mix(s.sw['radome'], k.edge(3.96-y)); k.line(y-3.96)
from skin import fbm
NUM = sk.text_mask('78', squeeze=.95)
