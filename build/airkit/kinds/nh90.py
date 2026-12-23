"""NHIndustries NH90 NFH: a six-sided body of composite, a drum of a search set under her floor, a
tail airscrew to port and one tailplane to starboard. Off the published three-view and photographs."""
from jets import *
import skin as sk
from skin import hx, WHITE, FRED, FBLUE
PLANE = Jet
BODY = Shell([huts(8.22, 1.02, .03, 1.0, .06, .98, .93), huts(8.08, 1.26, .24, 1.20, .45, 1.0, .72), huts(7.60, 1.54, .45, 1.43, .82, 1.05, .52), huts(7.10, 1.71, .55, 1.58, 1.07, 1.12, .46), huts(6.72, 2.14, .60, 1.98, 1.17, 1.20, .44), huts(6.26, 2.71, .66, 2.56, 1.26, 1.26, .43), huts(5.40, 2.80, .70, 2.69, 1.32, 1.28, .42), huts(4.60, 3.04, .76, 2.72, 1.35, 1.28, .42), huts(3.60, 3.42, .86, 2.73, 1.36, 1.28, .42),
 huts(1.00, 3.50, .92, 2.73, 1.36, 1.28, .42), huts(-.60, 3.48, .92, 2.73, 1.32, 1.28, .46), huts(-1.60, 3.36, .74, 2.73, 1.10, 1.50, .84), huts(-2.40, 3.17, .46, 2.76, .80, 1.92, 1.40), huts(-3.30, 3.10, .30, 2.86, .52, 2.42, 2.06), huts(-5.50, 3.06, .25, 2.90, .42, 2.52, 2.15), huts(-7.40, 3.02, .18, 2.90, .30, 2.58, 2.20), huts(-8.50, 2.94, .07, 2.85, .13, 2.60, 2.30)], wide=4, hard=(4,), dens=[.9, .8, .8, .9, 1, 1, .8, .7])
cir = lambda x, y, a, b, n=2.0: [(x+a*np.sign(math.sin(t))*abs(math.sin(t))**(2/n), y+b*np.sign(math.cos(t))*abs(math.cos(t))**(2/n)) for t in np.arange(12)*PI/6]
NX, NY = .86, 3.08
NAC = Ring([(1.30, cir(.80, NY, .12, .22)), (.9, cir(NX, NY, .30, .34, 2.6)), (-.6, cir(NX, NY, .34, .36, 2.6)), (-1.7, cir(.88, NY, .33, .34, 2.2)), (-2.2, cir(.92, NY, .29, .31))], dens=[1]*12)
S = Surf([(.10, -7.30), (3.40, -7.62)], [(.10, -8.36), (3.40, -8.42)], [(.10, 2.52), (3.40, 2.60)], .12, .12, 3.40, None, None, 0, 0, 0)
F = Fin([(2.88, -6.80), (4.52, -8.12)], [(2.50, -8.56), (2.9, -8.66), (4.52, -9.20)], 2.70, 4.52, None, .13); F.s.extra = (2.9,)
HUB, TAIL = (0, 4.10, 2.34), (.42, 4.36, -8.28)
INFO = dict(R=1, hoodc=.55, crew=[(5.95, 2.10)]); OWN = dict(fus=(2, -6.6, -2.6)); FINE = dict(fus=1.1)
def build(p):
    T = p.w; k = 10 if p.hi else 5; p.fuselage(BODY, tail=-3.0, gap=.44, nq=30); p.shut(BODY, BODY.lo, sw='upper'); p.hoodc = .55
    p.skin(NAC, 'nac', n=22, gap=.5, cap=(None, 'upper')); p.tailpipe(NAC.at(-2.2, NAC.ts(22 if p.hi else 8)), (.92, NY, -2.2), .24, .26, -2.62, out=.15)
    p.oneside(lambda: p.slab(S)); p.fin(F)
    p.rotor('rotor', HUB, (0, 1, 0), 8.15, 4, .60, 1.25, .22, 1, hub=(.46, .22), sweep=.20, tipw=.50, coll=.10, cuff=.08, phase=PI/4, droop=.10, flat=.105); p.mastpole((0, 3.40, 2.34), (0, 4.04, 2.34), .15, swash=(.30, .38)); p.loft([(3.5, 0, 3.42, .10, .05), (3.0, 0, 3.52, .34, .20), (1.8, 0, 3.54, .36, .20), (.9, 0, 3.46, .10, .06)], 'upper', half=False, n=14)
    p.rotor('rotorT', TAIL, (1, 0, 0), 1.60, 4, .32, .30, 1.1, 1, hub=(.18, .12), coll=.2, cuff=.055, phase=.5, tipw=.24); p.loft([(-7.92, .05, 4.30, .05, .05), (-8.08, .06, 4.34, .15, .16), (-8.5, .06, 4.36, .15, .16), (-8.75, .05, 4.34, .05, .07)], 'upper', 'tail', half=False, n=12); T(tube([(0, 4.36, -8.28), TAIL], .085, k), 'metal', 'tail', 60, 7)
    for C, h, n in (([(7.00, .045), (6.80, .70), (6.30, .66), (6.36, .045)], 'top', (4, 4)), ([(6.72, .78), (6.42, 1.10), (6.08, .96), (6.22, .73)], 'top', (4, 4)), ([(6.70, 1.40), (5.62, 1.40), (5.62, 2.42), (6.16, 2.42)], 'side', (4, 4)), ([(7.58, .72), (6.95, .66), (6.88, 1.06), (7.36, 1.16)], 'side', (4, 3)), ([(4.02, 1.52), (3.50, 1.52), (3.50, 2.16), (4.02, 2.16)], 'side', (2, 3)), ([(2.72, 1.52), (2.16, 1.52), (2.16, 2.16), (2.72, 2.16)], 'side', (2, 3)), ([(.42, 1.52), (-.12, 1.52), (-.12, 2.16), (.42, 2.16)], 'side', (2, 3))): p.pane(BODY, C, h, n=n)
    # sponsons, with her tanks and floats in them and her legs under
    p.loft([(1.78, 1.36, .84, .06, .08), (1.35, 1.50, .82, .34, .25), (.6, 1.56, .78, .39, .32), (-.4, 1.54, .78, .37, .30), (-1.0, 1.44, .82, .24, .20), (-1.42, 1.28, .88, .05, .06)], 'lower', n=18 if p.hi else 8)
    c = A([1.68, .31, .42]); G = 'gearR'; p.wheel(c, .31, .12, G); p.h(tube([(1.50, .62, 1.10), (1.52, .33, .44)], [.085, .07], k), 'leg', G); p.h(tube([(1.50, .62, .32), (1.52, .36, .40)], .052, k), 'chrome', G, 45, 7); p.h(tube([(1.46, .31, .42), (1.66, .31, .42)], .05, k), 'metal', G, 45, 7)
    p.move(G, pair='gear', kind='gear', at=[1.50, .62, 1.10], axis=[1, 0, 0], up=.56, stow=True)      # each trailing arm swings up and leaves the foot of its wheel out, as hers does
    p.noseleg((0, .98, 7.36), (0, .22, 7.16), .22, .075, 1.62, twin=.15, rk=.052, slide=.52, stow=False)
    if p.hi: p.hatch('nosebay', [(0, 7.44), (.26, 7.44), (.26, 6.40), (0, 6.40)], 1.24, y=(.4, .95), only=('fus',), doors=[dict(poly=[(0, 7.44), (.26, 7.44), (.26, 6.40), (0, 6.40)], at=(.26, .58, 6.9), axis=(0, .08, 1), open=1.45)])
    T(lathe([(.70, .30), (.84, .26), (.86, .10), (.80, .02), (.5, -.02), (0, -.025)], (0, .16, 5.55), 'y', 28 if p.hi else 10), 'radome', 'body', 40)
    p.ball_turret((0, .60, 8.05), .20, sw='upper', eyes=((0, 0, .55), (.5, .1, .28), (-.5, .1, .28))); T(tube([(0, .86, 7.98), (0, .74, 8.02)], .12, 12), 'upper')
    p.loft([(3.2, 1.62, 1.02, .28, .05, 4), (2.3, 1.62, 1.02, .28, .05, 4)], 'lower', n=10); p.pylon((1.80, .98), 2.15, 3.35, .20, w=.12, seg='body', drop=.05, rail=.9)
    if p.hi:
        for z0, z1 in ((1.85, 1.35),): p.pane(NAC, [(0, 0)]*4, 'q') if False else None
        I = [[(x, y, z) for y in (2.90, 3.05, 3.22)] for z, x in ((1.42, .70), (1.06, 1.08))]
        p.h(box((.93, 3.10, 1.62), (.34, .40, .50)), 'upper'); p.h(facing(tris([(.80, 2.94, 1.875), (1.07, 2.94, 1.875), (1.07, 3.26, 1.875), (.80, 3.26, 1.875)], [(0, 1, 2, 3)]), (0, 0, 1)), None, tag=22); [p.h(box((.935, y, 1.88), (.28, .012, .015)), 'metal', tag=7) for y in (3.02, 3.10, 3.18)]      # her intakes, meshed
        T(tube([(-1.22, 2.80, 3.2), (-1.55, 2.86, 3.2)], .05, 8), 'metal', tag=7); p.loft([(3.55, -1.58, 2.82, .06, .06), (3.42, -1.58, 2.82, .12, .12), (2.95, -1.58, 2.82, .12, .12), (2.8, -1.58, 2.82, .05, .05)], 'upper', half=False, n=12)
        for x in (.38, -.38): T(beam((x*.9, 1.74, 7.02), (x*.7, 2.30, 6.62), (0, 1, 1), .02, .012), 'seal')
        p.h(tube([(.50, 1.50, 7.50), (.52, 1.60, 7.52), (.52, 1.60, 7.80)], [.014, .012, .008], 6), 'metal', tag=7); [p.blade_aerial((0, y, z), h, .22, sw=w) for y, z, h, w in ((float(BODY.low(3.4)), 3.4, -.18, 'lower'), (float(BODY.low(.6)), .6, -.18, 'lower'), (float(BODY.top(-3.6)), -3.6, .24, 'upper'), (float(BODY.top(5.3)), 5.3, .22, 'upper'))]
        for y in (1.02, 2.62): p.h(beam((1.375, y, 3.45) if y < 2 else (1.27, y, 3.45), (1.375, y, .55) if y < 2 else (1.27, y, .55), (1, 0, 0), .035, .02), 'metal', tag=7)      # what her doors run on
    p.meta.update(span=3.9, stand=[((.31, .42), .31), ((.22, 7.16), .22)], mid=0, tip=(1.3, 2, 3), cuts=dict(root=30, clip=31, tail=-3.0, y=1.5, z=0, ty=2.6, reach=.3), nose=(0, .98, 8.22), guns=[], exhaust=[(1.07, NY, -2.65), (-1.07, NY, -2.65)], eye=(.48, 2.16, 6.10), rotor=dict(at=HUB, R=8.15))
class Paint(sk.Paint):
    UP, LOW = hx(0x747e85), hx(0x7d878d); SW = dict(bay=hx(0x8e958f), leg=hx(0xb9bdbb), duct=hx(0x4c5052), engine=hx(0x4b4d4e), wheel=hx(0xb9bdbb), rotor=hx(0x26292b), rotortip=hx(0x77797a), radome=hx(0x5b656c), nozzle=hx(0x453f39)); wear = .55
    frames = (7.35, 5.5, 4.5, 3.45, 1.60, .5, -.6, -1.7, -3.0, -5.6, -7.2); belts = (6.3, 5.0, 4.0, 2.4, 1.0, 0, -1.1, -2.3, -4.2, -6.4); stringers = ((.02, -.6, 7.4), (.62, -6, 5), (-.62, -1, 6.6)); boxes = ((4.5, 5.3, -.55, -.15), (4.55, 4.95, .12, .5), (-.55, -.1, .1, .5))
    def on_fus(s, k):
        s.fuselage(k); on = np.abs(k.n[:, 0]) > .3; t = lambda z: k.t-(-z if not k.right else z); lo = hx(0x2c3337); k.box(k.z, k.y, 1.62, 3.42, .76, 2.60); k.mix(lo, sk.stamp(MAR, t(-4.75), k.y, .26, 0, 2.60)*on)
        sk.rings(k, t(-3.55), k.y-2.58, [(.17, FRED), (.125, WHITE), (.065, FBLUE)], on); k.mix(hx(0x2d3134), k.edge(np.maximum(np.abs(k.x)-.6, np.abs(k.z-7.3)-.14))*(k.n[:, 1] > .4)*.5); s.soot(k, -2.6, 2.9, .3, 2.4, amount=.6)
    def on_nac(s, k): k.c[:] = s.UP; [k.seam(k.z-z, k.v) for z in (.4, -.8, -1.6)]; [k.rivets(k.z-z, k.v, off=0) for z in (-.2, -1.2)]; k.box(k.z, k.v, -.6, .2, -.2, .35); k.streak += np.clip((-1.6-k.z)/.6, 0, 1)*.6
    def on_stabU(s, k): s.stab(k, S, True, [(0, -7.96), (4, -8.12)], False, .45)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -7.96), (4, -8.12)], False, .45)
    def on_fin(s, k): s.fin(k, F, [(2.5, -99), (4.6, -99)], False, .40)
MAR = sk.text_mask('MARINE', squeeze=1)
