"""Kamov Ka-52K Katran: two sit side by side under two rotors on one mast, behind a round nose of
glass-fibre; a gun along her starboard side, wings of stores, engines out on her shoulders behind
their dust-catchers' balls. Off photographs, and the proportions published of her."""
from jets import *
import skin as sk
from skin import hx, WHITE
PLANE = Jet
BODY = Shell([huts(6.02, 2.04, .03, 2.03, .05, 2.0, 1.96), huts(5.98, 2.15, .13, 2.11, .19, 2.0, 1.86), huts(5.84, 2.27, .24, 2.21, .35, 2.0, 1.74), huts(5.55, 2.37, .32, 2.31, .49, 2.0, 1.63), huts(5.15, 2.43, .37, 2.36, .59, 2.0, 1.54), huts(4.75, 2.46, .40, 2.39, .66, 2.0, 1.47), huts(4.40, 2.50, .43, 2.43, .71, 2.0, 1.41), huts(3.92, 2.79, .43, 2.58, .77, 2.0, 1.30), huts(3.52, 2.99, .46, 2.72, .80, 1.96, 1.22), huts(2.80, 3.05, .50, 2.76, .81, 1.95, 1.15), huts(1.90, 3.10, .56, 2.74, .79, 1.92, 1.08),
 huts(.50, 3.12, .58, 2.72, .75, 1.90, 1.07), huts(-1.00, 3.06, .55, 2.66, .73, 1.90, 1.14), huts(-2.20, 2.78, .40, 2.52, .60, 1.95, 1.25), huts(-3.60, 2.52, .28, 2.36, .42, 1.95, 1.42), huts(-5.20, 2.24, .18, 2.12, .27, 1.90, 1.55), huts(-6.60, 2.02, .08, 1.96, .12, 1.86, 1.64), huts(-7.50, 1.88, .03, 1.86, .045, 1.80, 1.70)], wide=4, dens=[.9, .8, .8, .9, 1, 1, .8, .7])
cir = lambda x, y, a, b, n=2.0: [(x+a*np.sign(math.sin(t))*abs(math.sin(t))**(2/n), y+b*np.sign(math.cos(t))*abs(math.cos(t))**(2/n)) for t in np.arange(12)*PI/6]
NX, NY = 1.02, 2.76
NAC = Ring([(1.72, cir(NX, NY, .27, .27)), (1.45, cir(NX, NY, .33, .33)), (.6, cir(NX, NY, .37, .37, 2.4)), (-.6, cir(NX, NY, .37, .38, 2.5)), (-1.2, cir(1.0, NY-.02, .33, .35, 2.2)), (-1.5, cir(1.0, NY-.03, .28, .31))], dens=[1]*12)
W = Surf([(.55, 1.18), (3.20, .98)], [(.55, -.10), (3.20, .12)], [(.55, 2.22), (3.20, 2.20)], [(.55, .16), (3.20, .14)], .60, 3.20, None, None, 0, .2, 0)
S = Surf([(0, -3.98), (1.30, -4.14)], [(0, -4.98), (1.30, -4.98)], [(0, 2.20), (1.30, 2.20)], .10, .0, 1.30, None, None, 0, 0, 0)
F = Fin([(1.90, -5.55), (2.22, -6.18), (4.02, -7.08)], [(1.55, -7.62), (4.02, -7.66)], 1.60, 4.02, None, .10); F.s.extra = (2.22,)
UP_, DN = (0, 5.03, .63), (0, 3.80, .63)
INFO = dict(R=1, hoodc=2.05, crew=[(3.40, 2.62)]); OWN = dict(fus=(2, -5.4, 3.0), fin=(2, -7.7, -6.0)); FINE = dict(fus=1.1)
def build(p):
    T = p.w; k = 10 if p.hi else 5; p.fuselage(BODY, tail=-2.7, gap=.44, nq=30); p.shut(BODY, BODY.lo, sw='upper'); p.hoodc = 2.05
    p.skin(NAC, 'nac', n=22, gap=.5); R = NAC.at(1.72, NAC.ts(22 if p.hi else 8)); c = A([NX, NY, 1.72]); g = lambda e, z: (R-c)*[e, e, 0]+c+[0, 0, z]; o = lambda m: (m-c)*[1, 1, 0]+[0, 0, .1]; p.h(facing(sheet(A([R, g(.90, .02), g(.84, -.14)])), (0, 0, 1)), 'metal', tag=7); p.h(facing(fan(c-[0, 0, .14], g(.84, -.14)), (0, 0, 1)), None, tag=22); a = np.linspace(-PI/2, PI/2, 9 if p.hi else 5); p.h(lathe([(max(0, .225*math.cos(t)), .225*math.sin(t)+.12) for t in a[::-1]], c, 'z', 18 if p.hi else 8), 'seal', tag=7)
    p.tailpipe(NAC.at(-1.5, NAC.ts(22 if p.hi else 8)), (1.0, NY-.02, -1.5), .23, .26, -1.92, out=.14)
    p.wing(W, segs=None, caps=False, n=8 if p.hi else 4) if False else p.slab(W, 'body', ('wingU', 'wingL')); p.slab(S); p.fin(F); p.h(facing(sheet(A([[(1.32+dx, y, z) for y in (1.96, 2.62)] for z, dx in ((-4.05, 0), (-4.5, .03), (-5.05, 0))])), (1, 0, 0)), 'upper', 'tail'); p.h(facing(sheet(A([[(1.30, y, z) for y in (1.96, 2.62)] for z in (-4.05, -4.5, -5.05)])), (-1, 0, 0)), 'upper', 'tail')
    for nm, c_, d, ph in (('rotor', UP_, 1, 0), ('rotorL', DN, -1, PI/3)): p.rotor(nm, c_, (0, 1, 0), 7.25, 3, .53, 1.35, .22, d, hub=(.38, .19), coll=.10, cuff=.075, phase=ph, sweep=.42, tipw=.55, droop=.06, flat=.11)
    p.mastpole((0, 3.0, .63), (0, 4.96, .63), .13, swash=(.42, .36)); T(tube([(0, 4.22, .63), (0, 4.22, .63), (0, 4.46, .63), (0, 4.46, .63)], [.12, .29, .29, .12], 18 if p.hi else 7), 'hub', 'body', 45, 7); [T(tube([(.26*math.sin(t), y0, .63+.26*math.cos(t)), (.26*math.sin(t+.3), y1, .63+.26*math.cos(t+.3))], .020, 6), 'metal', tag=7) for y0, y1 in ((3.88, 4.25), (4.44, 4.90)) for t in (0, 2.1, 4.2)] if p.hi else 0
    for C, h, n in (([(4.44, .045), (4.30, .48), (3.60, .42), (3.64, .045)], 'top', (4, 3)), ([(4.24, .55), (3.98, .745), (3.36, .72), (3.52, .50)], 'top', (4, 3)), ([(3.86, 2.14), (2.42, 2.14), (2.62, 2.66), (3.30, 2.66)], 'side', (5, 4)), ([(3.42, .05), (3.42, .42), (2.75, .42), (2.75, .05)], 'top', (3, 3))): p.pane(BODY, C, h, n=n)
    # tips: her warning set's pods
    p.loft([(1.55, 3.32, 2.20, .03, .03), (1.35, 3.32, 2.20, .13, .13), (.0, 3.32, 2.20, .14, .14), (-.35, 3.32, 2.20, .06, .06)], 'upper', n=12)
    for x in (1.62, 2.24, 2.84): p.pylon((x, 2.16), .02, 1.10, .20, w=.12, seg='body', drop=.03, rail=.8)
    # wheels: the main pair fold aft, half out of her sides; the nose pair into her
    p.leg((.72, 1.50, -.92), (1.00, .42, -1.16), .42, .14, 1.62, (1, 0, 0), rk=.080, slide=.52, lx=.82, link=1, braces=[((.68, 1.46, -1.55), .52, .038)])
    if p.hi: p.hatch('nosebay', [(0, 3.62), (.27, 3.62), (.27, 1.95), (0, 1.95)], 1.66, y=(1.0, 1.45), doors=[dict(poly=[(0, 3.62), (.27, 3.62), (.27, 1.95), (0, 1.95)], at=(.27, 1.16, 2.8), axis=(0, .08, 1), open=1.45)]); p.hatch('mainbay', [(.16, -.80), (.54, -.80), (.50, -2.35), (.16, -2.35)], 1.80, y=(1.0, 1.9), only=('fus',), doors=[])
    p.noseleg((0, 1.48, 3.38), (0, .27, 3.22), .27, .08, 1.62, twin=.155, rk=.070, slide=.50, light=(.42,), stow=False)
    # the ball of her sight, under her chin; another before her screen; her gun, in its cradle
    p.ball_turret((0, 1.20, 4.72), .275, sw='metal', eyes=((0, .1, .62), (.48, -.1, .32), (-.48, -.1, .32))); T(tube([(0, 1.62, 4.66), (0, 1.38, 4.70)], .24, 16), 'upper')
    G = lambda y, z: (-.93, y, z); p.loft([(2.25, -.86, 1.52, .05, .08, 3), (2.10, -.88, 1.52, .14, .17, 3), (.75, -.88, 1.52, .14, .18, 3), (.45, -.84, 1.52, .05, .08, 3)], 'metal', half=False, n=12, tag=7); T(tube([G(1.52, 2.1), G(1.50, 2.6), G(1.50, 2.6), G(1.47, 3.72), G(1.47, 3.72), G(1.465, 3.98)], [.055, .050, .038, .034, .055, .050], 10), 'metal', tag=7); T(tube([G(1.52, 1.5), (-.60, 1.70, 1.5)], .06, 8), 'metal', tag=7)
    if p.hi:
        T(facing(fan(A(G(1.465, 3.982)), [(-.93+.03*math.cos(t), 1.465+.03*math.sin(t), 3.982) for t in np.linspace(0, 2*PI, 9)]), (0, 0, 1)), None, tag=22); T(tube([(0, 2.0, 5.98), (0, 2.0, 6.75)], [.020, .010], 7), 'metal', tag=7); [T(box((sx*.05, 2.02, 6.45), (.09, .004, .06)), 'metal', tag=7) for sx in (1, -1)]
        p.ball_turret((.0, 2.60, 4.36), .10, sw='metal', eyes=((0, 0, .6),)); [p.h(tube([(3.32, 2.33, z), (3.62, 2.52, z)], .02, 6), 'metal', tag=7) for z in (.75,)]; p.h(lathe([(0, .05), (.06, .03), (.07, -.05)], (3.64, 2.53, .75), 'y', 10), 'metal', tag=7)
        [p.blade_aerial((0, y, z), h, .22, sw=w) for y, z, h, w in ((float(BODY.top(-1.6)), -1.6, .26, 'upper'), (float(BODY.low(-2.9)), -2.9, -.22, 'lower'), (float(BODY.low(.4)), .4, -.16, 'lower'))]; p.h(lathe([(0, .14), (.12, .11), (.15, .02), (.13, -.05)], (.72, 2.15, -3.0), 'x', 14)[:0], 'metal')
        for z in (-2.8, -3.1): p.h(box((float(BODY.side(z, 2.1))+.02, 2.1, z), (.08, .26, .22)), 'metal', tag=7)      # flares
        [T(beam((x, 2.52, 4.36), (x*.8, 2.82, 3.85), (0, 1, 1), .018, .012), 'seal') for x in (.30, -.30)]
    p.meta.update(span=7.3, stand=[((.42, -1.16), .42), ((.27, 3.22), .27)], mid=0, tip=(3.2, 2.2, .5), cuts=dict(root=30, clip=31, tail=-2.7, y=2.0, z=0, ty=1.9, reach=.3), nose=(0, 2.0, 5.98), guns=[(-.93, 1.465, 4.0)], exhaust=[(1.14, NY, -1.95), (-1.14, NY, -1.95)], eye=(.36, 2.66, 3.45), rotor=dict(at=UP_, R=7.25))
class Paint(sk.Paint):
    UP, LOW = hx(0x3f454c), hx(0x444a51); SW = dict(bay=hx(0x7f8a7c), doorin=hx(0x7f8a7c), leg=hx(0x9aa2a3), wheel=hx(0x3c4145), rotor=hx(0x25282a), rotortip=hx(0x3c3f41), radome=hx(0x59625f), nozzle=hx(0x3b3632)); wear = .7
    frames = (4.75, 4.45, 2.35, 1.6, .7, -.3, -1.2, -2.7, -3.7, -4.7, -5.8); belts = (3.2, 2.0, 1.1, .2, -.8, -1.9, -3.2, -4.2, -5.2); stringers = ((-.35, -6.5, 4.6), (.50, -5, 2.4)); boxes = ((1.7, 2.25, -.3, .2), (.8, 1.5, -.3, .15), (-2.2, -1.5, .0, .35), (-3.6, -2.9, -.15, .2), (2.5, 4.0, -.30, .05))
    def on_fus(s, k):
        s.fuselage(k); k.mix(s.sw['radome'], k.edge(4.78-k.z)); k.seam(k.z-4.78, k.v); on = np.abs(k.n[:, 0]) > .3; t = lambda z: k.t-(-z if not k.right else z); sk.redstar(k, t(-3.55), k.y-1.98, .30, col=hx(0xb5262b), rim=.12); m = sk.stamp(KA, t(1.35), k.y, .15, 0, 1.80)*on; k.mix(hx(0xc9cccb), m*.9); k.box(k.z, k.y, 2.36, 3.92, 1.62, 2.72); k.mix(hx(0xc9a23a), sk.stamp(NUM, t(-.10), k.y, .26, 0, 1.60)*on); s.soot(k, -1.8, 2.6, .3, 2.4, amount=.6)
    def on_nac(s, k): k.c[:] = s.UP; [k.seam(k.z-z, k.v) for z in (1.3, .3, -.8)]; [k.rivets(k.z-z, k.v, off=0) for z in (.8, -.3, -1.2)]; k.box(k.z, k.v, -.6, .1, -.2, .3)
    def on_wingU(s, k): s.stab(k, W, True, [(0, -99), (5, -99)], False, .45)
    def on_wingL(s, k): s.stab(k, W, False, [(0, -99), (5, -99)], False, .45)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -99), (4, -99)], False, .40)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -99), (4, -99)], False, .40)
    def on_fin(s, k): s.fin(k, F, [(1.6, -7.20), (4.0, -7.42)], False, .36); sk.redstar(k, (k.z+6.95)*(1 if k.right else -1), k.y-3.15, .30, col=hx(0xb5262b), rim=.12)
T_ = lambda t, q=.9: sk.text_mask(t, squeeze=q); KA, NUM = T_('KA-52K  KATRAN'), T_('103')
