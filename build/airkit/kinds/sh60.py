"""Sikorsky MH-60R Seahawk: her sight on its shelf before her nose, the search set's drum under her
cockpit, twenty-five sonobuoy tubes in her port side, stub pylons, a tail airscrew leant to lift.
Off the published three-view and photographs of the Navy's."""
from jets import *
import skin as sk
from skin import hx, WHITE
PLANE = Jet
BODY = Shell([huts(7.30, 1.00, .02, .985, .05, .95, .90), huts(7.20, 1.20, .20, 1.15, .42, .98, .73), huts(6.90, 1.42, .40, 1.33, .76, 1.00, .60), huts(6.40, 1.66, .50, 1.52, 1.00, 1.08, .53), huts(6.12, 1.90, .56, 1.74, 1.08, 1.15, .51), huts(5.72, 2.36, .62, 2.20, 1.15, 1.30, .50), huts(5.36, 2.50, .64, 2.39, 1.17, 1.45, .50), huts(4.90, 2.55, .66, 2.46, 1.18, 1.50, .50),
 huts(4.30, 2.68, .68, 2.49, 1.18, 1.50, .50), huts(3.70, 2.86, .73, 2.50, 1.18, 1.50, .50), huts(2.90, 2.92, .77, 2.50, 1.18, 1.50, .50), huts(.90, 2.91, .75, 2.48, 1.18, 1.50, .50), huts(.10, 2.76, .64, 2.40, 1.03, 1.50, .51), huts(-.70, 2.38, .42, 2.24, .72, 1.48, .53), huts(-1.60, 2.16, .26, 2.08, .52, 1.45, .55), huts(-2.90, 1.96, .20, 1.90, .385, 1.32, .58), huts(-4.80, 1.68, .14, 1.62, .27, 1.25, .80), huts(-5.90, 1.57, .10, 1.52, .19, 1.32, 1.06), huts(-6.90, 1.50, .05, 1.48, .07, 1.42, 1.34)], wide=4, dens=[.9, .8, .8, .9, 1, 1, .8, .7])
cir = lambda x, y, a, b, n=2.0: [(x+a*np.sign(math.sin(t))*abs(math.sin(t))**(2/n), y+b*np.sign(math.cos(t))*abs(math.cos(t))**(2/n)) for t in np.arange(12)*PI/6]
NX, NY = .90, 2.62
NAC = Ring([(3.02, cir(NX, NY, .255, .255)), (2.80, cir(NX, NY, .30, .30)), (2.0, cir(NX, NY, .325, .32, 2.3)), (.9, cir(NX, NY, .32, .315, 2.3)), (.1, cir(NX, NY, .30, .31)), (-.45, cir(NX, NY, .25, .28))], dens=[1]*12)
S = Surf([(0, -5.70), (2.19, -5.78)], [(0, -6.64), (2.19, -6.56)], [(0, 1.50), (2.19, 1.54)], .13, .0, 2.19, None, (2.1, .05, 2.4, 5), 0, 0, 0)
F = Fin([(1.52, -4.62), (3.58, -6.72)], [(1.30, -6.62), (1.95, -6.52), (3.58, -7.34)], 1.40, 3.58, None, .15); F.s.extra = (1.95,)
HUB, TAIL = (0, 3.46, 2.90), (-.34, 3.62, -7.06)
INFO = dict(R=1, hoodc=.60, crew=[(5.45, 1.98)]); OWN = dict(fus=(2, -2.0, 3.6), fin=(2, -6.9, -5.2)); FINE = dict(fus=1.1)
GY = [1.00+.205*i for i in range(5)]; GZ = [2.36-.215*i for i in range(5)]
def build(p):
    p.fuselage(BODY, tail=-3.0, gap=.42, nq=30); p.shut(BODY, BODY.lo, sw='upper'); p.hoodc = .60
    p.skin(NAC, 'nac', n=22, gap=.5); p.duct(NAC.at(3.02, NAC.ts(22 if p.hi else 8)), (NX, NY, 2.45), .20, lip=.03, fan_n=14, hub=.45); p.tailpipe(NAC.at(-.45, NAC.ts(22 if p.hi else 8)), (NX, NY+.02, -.45), .20, .25, -.98, out=.16)
    p.slab(S); p.fin(F); T = p.w
    p.rotor('rotor', HUB, (0, 1, 0), 8.18, 4, .53, 1.15, .22, 1, hub=(.44, .20), sweep=.32, tipw=.52, coll=.10, cuff=.075, phase=PI/4, droop=.10, seg=None, flat=.105); p.mastpole((0, 2.80, 2.90), (0, 3.40, 2.90), .13, swash=(.28, .36))
    p.rotor('rotorT', TAIL, (-math.cos(.35), math.sin(.35), 0), 1.675, 4, .25, .32, 1.1, 1, hub=(.17, .12), coll=.2, cuff=.05, phase=.4, tipw=.22); p.loft([(-6.60, -.03, 3.50, .05, .05), (-6.78, -.03, 3.56, .15, .15), (-7.25, -.04, 3.58, .16, .16), (-7.45, -.04, 3.56, .06, .08)], 'upper', 'tail', half=False, n=12); T(tube([(0, 3.52, -7.06), TAIL], .085, 10 if p.hi else 5), 'metal', 'tail', 60, 7)
    # her glass
    for C, h, n in (([(6.38, .045), (6.26, .60), (5.78, .585), (5.84, .045)], 'top', (4, 4)), ([(6.20, .66), (5.96, .96), (5.72, .84), (5.72, .645)], 'top', (4, 4)), ([(5.98, 1.32), (5.18, 1.32), (5.18, 2.22), (5.66, 2.20)], 'side', (4, 4)), ([(6.84, .80), (6.26, .74), (6.22, 1.24), (6.66, 1.26)], 'side', (4, 3)), ([(5.60, .10), (5.60, .55), (5.10, .55), (5.10, .10)], 'top', (3, 3)), ([(3.32, 1.02), (2.62, 1.02), (2.62, 1.86), (3.32, 1.86)], 'side', (3, 3))): p.pane(BODY, C, h, n=n)
    # wheels that stay down
    for f, c, r, tw in ((p.h, A([1.42, .33, 3.78]), .33, .125),):
        p.wheel(c, r, tw, 'body'); k = 10 if p.hi else 5; f(tube([(1.10, .66, 3.0), (1.26, .36, 3.76)], [.085, .07], k), 'leg'); f(tube([(1.16, 1.52, 3.72), (1.18, 1.05, 3.74), (1.18, 1.05, 3.74), (1.25, .40, 3.78)], [.085, .085, .055, .055], k), 'leg'); f(tube([(1.2, .34, 3.78), (1.40, .33, 3.78)], .05, k), 'metal', tag=7); p.loft([(3.45, 1.15, 1.50, .05, .10), (3.6, 1.17, 1.52, .09, .20), (3.85, 1.17, 1.52, .09, .20), (4.05, 1.14, 1.50, .04, .10)][::-1], 'upper', n=10)
    for q in (-1, 1): p.wheel(A([q*.13, .21, -.80]), .21, .07, 'body', half=False)
    T(tube([(0, .62, -.42), (0, .40, -.55), (0, .21, -.80)], [.06, .055, .05], 8), 'leg'); T(tube([(0, .60, -.95), (0, .26, -.82)], .045, 8), 'leg'); T(tube([(-.16, .21, -.80), (.16, .21, -.80)], .03, 6), 'metal', tag=7)
    # her search set's drum; her warning set's boxes; her sight
    T(lathe([(.60, .26), (.70, .22), (.72, .08), (.66, .0), (.40, -.03), (0, -.035)], (0, .26, 5.45), 'y', 26 if p.hi else 10), 'radome', 'body', 40)
    for z, x, y, s_ in ((6.98, .66, .82, (.30, .30, .34)), (-4.2, .30, 1.02, (.12, .22, .30))): p.h(box((x, y, z), s_), 'upper'); p.h(facing(tris([(x-s_[0]*.38, y-s_[1]*.38, z+s_[2]/2), (x+s_[0]*.38, y-s_[1]*.38, z+s_[2]/2), (x+s_[0]*.38, y+s_[1]*.38, z+s_[2]/2), (x-s_[0]*.38, y+s_[1]*.38, z+s_[2]/2)], [(0, 1, 2, 3)])+[0, 0, .004], (0, 0, 1)), 'radome') if p.hi and z > 0 else 0
    T(box((0, .70, 7.28), (.42, .06, .62)), 'metal', tag=7); T(lathe([(0, .30), (.10, .285), (.165, .21), (.185, .10), (.185, -.02), (.16, -.06), (.17, -.14), (0, -.14)], (0, .87, 7.42), 'y', 20 if p.hi else 8), 'upper', 'body', 45); T(facing(box((0, .93, 7.52), (.20, .20, .18)), None) if False else box((0, .93, 7.53), (.19, .19, .15)), 'metal', tag=7)
    # stub pylons for her torpedoes and Hellfires
    p.loft([(3.10, 1.60, 1.40, .50, .055, 4), (2.60, 1.60, 1.40, .50, .055, 4)], 'upper', n=10); p.h(tube([(1.16, .92, 2.85), (1.85, 1.36, 2.85)], .035, 8), 'metal', tag=7); p.pylon((1.98, 1.36), 2.35, 3.40, .26, w=.12, seg='body', drop=.05, rail=.9)
    if p.hi:
        # the sonobuoys, five by five, in her port side
        X = lambda y, z: float(BODY.side(z, y)); p.w(facing(sheet(A([[(X(y, z)+.012, y, z) for y in (GY[0]-.13, 1.4, GY[-1]+.13)] for z in (GZ[0]+.14, GZ[-1]-.14)])), (1, 0, 0)), 'upper')
        for y in GY:
            for z in GZ: x = X(y, z)+.016; p.w(facing(fan(A([x, y, z]), [(x, y+.074*math.cos(t), z+.074*math.sin(t)) for t in np.linspace(0, 2*PI, 11)]), (1, 0, 0)), None, tag=22); p.w(facing(sheet(A([[(x+dx, y+r*math.cos(t), z+r*math.sin(t)) for t in np.linspace(0, 2*PI, 11)] for r, dx in ((.074, .002), (.088, .010), (.098, -.004))])), (1, 0, 0)), 'metal', 'body', 60, 7)
        p.loft([(3.75, -1.36, 2.32, .06, .06), (3.6, -1.36, 2.32, .12, .12), (3.05, -1.36, 2.32, .12, .12), (2.85, -1.36, 2.32, .05, .05)], 'upper', half=False, n=12); T(tube([(-1.10, 2.42, 3.3), (-1.36, 2.40, 3.3)], .05, 8), 'metal', tag=7)      # her hoist
        T(tube([(-1.36, 2.22, 3.55), (-1.36, 2.05, 3.55)], .02, 6), 'metal', tag=7)
        for x in (.40, -.40): T(tube([(x, 1.60, 6.40), (x*.8, 1.92, 6.18)], .010, 5), 'metal', tag=7); T(beam((x*.8-.0, 1.72, 6.32), (x*.62, 2.16, 5.96), (0, 1, 1), .02, .012), 'seal')      # wipers
        p.h(tube([(.42, 1.52, 6.62), (.42, 1.60, 6.62), (.42, 1.60, 6.92)], [.014, .012, .009], 6), 'metal', tag=7); [p.blade_aerial((0, y, z), h, .20, sw=w) for y, z, h, w in ((float(BODY.low(1.2)), 1.2, -.18, 'lower'), (float(BODY.low(-2.0)), -2.0, -.18, 'lower'), (float(BODY.top(-2.2)), -2.2, .22, 'upper'))]
        T(lathe([(0, .13), (.10, .11), (.16, .03), (.16, -.05)], (0, float(BODY.top(.55))+.02, .55), 'y', 14), 'radome', 'body', 50); T(tube([(0, 2.0, -2.6), (0, 2.26, -2.7), (0, 1.86, -4.5)], .012, 5), 'metal', tag=7)
        p.h(box((.80, 2.93, .55), (.20, .10, .5)), 'upper'); p.h(tube([(1.19, .60, 5.6), (1.24, .56, 5.3), (1.24, .56, 4.5), (1.19, .60, 4.2)], .022, 6), 'metal', tag=7)      # her step
        for z in (-2.35, -2.6, -2.85): p.h(box((float(BODY.side(z, 1.25))+.01, 1.25, z), (.05, .16, .18)), 'metal', tag=7)
    p.meta.update(span=2.4, stand=[((.33, 3.78), .33), ((.21, -.80), .21)], mid=0, tip=(1.2, 2, 3), cuts=dict(root=30, clip=31, tail=-3.0, y=1.5, z=0, ty=1.4, reach=.3), nose=(0, .95, 7.6), guns=[], exhaust=[(NX+.16, NY, -1.0), (-NX-.16, NY, -1.0)], eye=(.45, 2.02, 5.55), rotor=dict(at=HUB, R=8.18))
class Paint(sk.Paint):
    UP, LOW = hx(0x7d868a), hx(0x868f92); SW = dict(bay=hx(0x8e958f), leg=hx(0xb9bdbb), duct=hx(0x4c5052), engine=hx(0x4b4d4e), wheel=hx(0xb9bdbb), rotor=hx(0x26292b), rotortip=hx(0x5a5d5e), radome=hx(0x5c6468), nozzle=hx(0x453f39)); wear = .75
    frames = (6.45, 5.05, 4.3, 3.5, 2.55, 1.15, .1, -.9, -1.9, -3.0, -4.1, -5.2); belts = (5.55, 4.65, 3.9, 3.0, 1.85, .6, -.4, -1.4, -2.4, -3.5, -4.6); stringers = ((-.45, -5.5, 6.2), (.72, -.5, 5), (.0, -5.5, -1)); boxes = ((.2, .9, -.35, .25), (-1.6, -1.0, -.3, .05), (4.3, 4.95, -.6, -.1), (3.9, 4.2, .1, .6))
    def on_fus(s, k):
        s.fuselage(k); t = lambda z: k.t-(-z if not k.right else z); on = np.abs(k.n[:, 0]) > .3; lo = hx(0x33393c); k.mix(lo, sk.stamp(NAVY, t(-1.15), k.y, .36, 0, 1.58)*on); k.mix(lo, sk.stamp(HSM, t(-1.10), k.y, .13, 0, 1.22)*on); sk.star(k, t(.45), k.y-1.45, .26, blue=hx(0x3c4448), white=hx(0xa0a7a9), bars=True)
        if k.right: k.panel_door(1.55, 3.45, .72, 2.16) if hasattr(k, 'panel_door') else k.box(k.z, k.y, 1.50, 3.50, .74, 2.18)
        else: k.box(k.z, k.y, 1.30, 2.56, .84, 2.0)
        k.mix(hx(0x2d3134), k.edge(np.maximum(np.abs(k.x)-.52, np.abs(k.z-6.55)-.12))*(k.n[:, 1] > .4)*.5); s.soot(k, -.6, 2.3, .4, 2.0, amount=.7)
    def on_nac(s, k): k.c[:] = s.UP; [k.seam(k.z-z, k.v) for z in (2.5, 1.5, .5)]; [k.rivets(k.z-z, k.v, off=0) for z in (2.0, 1.0, .1)]; k.box(k.z, k.v, .7, 1.35, -.2, .3); k.streak += np.clip((-.0-k.z)/.6, 0, 1)*.6; k.mix(hx(0xb9bcbb), k.edge(2.92-k.z)*.7)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -99), (4, -99)], False, .45)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -99), (4, -99)], False, .45)
    def on_fin(s, k): s.fin(k, F, [(1.3, -6.05), (1.95, -6.2), (3.6, -7.12)], False, .40); r = 1 if k.right else -1; lo = hx(0x33393c); k.mix(lo, sk.stamp(TA, (k.z+5.95)*r, k.y, .34, 0, 2.42)); k.mix(lo, sk.stamp(NO, (k.z+6.45)*r, k.y, .16, 0, 2.95))
T_ = lambda t, q=.9: sk.text_mask(t, squeeze=q); NAVY, HSM, TA, NO = T_('NAVY', 1), T_('HSM-71  166541'), T_('NE', 1), T_('712')
