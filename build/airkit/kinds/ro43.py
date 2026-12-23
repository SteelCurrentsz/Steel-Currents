"""IMAM Ro.43: the catapult scout of Italy's battleships and cruisers, off a three-view: gulled
upper wing, a Piaggio in a deep ring, one great float, a glazed hutch and an open gun behind it."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.30, 3.06, 1.80, .625, 2.42, 2, 2), (1.9, 3.08, 1.78, .622, 2.42, 2.1, 2.1), (1.3, 3.02, 1.73, .590, 2.40, 2.2, 2.4), (.7, 2.89, 1.67, .530, 2.36, 2.3, 2.6), (.2, 2.80, 1.635, .480, 2.33, 2.3, 2.6), (-.4, 2.77, 1.62, .450, 2.30, 2.3, 2.6), (-1.1, 2.755, 1.63, .400, 2.28, 2.2, 2.5), (-1.8, 2.76, 1.67, .340, 2.27, 2.1, 2.4), (-2.6, 2.68, 1.76, .255, 2.26, 2.05, 2.2), (-3.4, 2.545, 1.84, .165, 2.24, 2, 2.1), (-4.0, 2.44, 1.885, .095, 2.20, 2, 2), (-4.42, 2.36, 1.93, .035, 2.16, 2, 2), (-4.50, 2.24, 2.07, .004, 2.15, 2, 2)])
ZF = 3.14
COWL = Body([(ZF, 2.93, 1.91, .510, 2.42, 2, 2), (ZF-.03, 3.00, 1.84, .580, 2.42, 2, 2), (ZF-.10, 3.05, 1.79, .632, 2.42, 2, 2), (ZF-.24, 3.075, 1.765, .656, 2.42, 2, 2), (ZF-.50, 3.08, 1.76, .660, 2.42, 2, 2), (2.27, 3.075, 1.765, .655, 2.42, 2, 2)])
ROOT, CLIP = .74, 1.70
LW = Surf([(.4, 1.52), (4.0, 1.46)], [(.4, -.20), (4.0, -.34)], [(.4, 1.70), (.74, 1.67), (1.15, 1.60), (4.9, 1.63)], .115, ROOT, 4.84, CLIP, (3.75, .52, 2.3, 2.3), 2, 0, .03, extra=(.95, 1.15))
UW = Surf([(.2, 1.90), (.9, 2.01), (5.0, 1.86)], [(.2, .64), (.74, .46), (5.0, .33)], [(.2, 2.96), (.55, 3.08), (1.0, 3.25), (5.8, 3.44)], .12, .20, 5.785, CLIP, (4.70, 1.12, 2.3, 2.3), 2, 0, .03, extra=(.55, .8, 1.0))
S = Surf([(0, -3.10), (.2, -3.24), (1.7, -4.02)], [(0, -4.72), (1.7, -4.60)], [(0, 2.33), (2, 2.33)], .075, .06, 1.745, None, (1.15, -4.24, 2.2, 2.4), 0, 0, 0)
F = Fin([(2.3, -3.10), (2.6, -3.48), (3.0, -3.83), (3.3, -4.12)], [(1.90, -4.62), (2.3, -4.98), (2.68, -5.08), (3.3, -4.98)], 1.92, 3.47, (3.0, -4.50, 2.2, 2.3), .075)
FL, AIL = [(.8, .06), (3.9, -.02)], [(.95, .84), (5.0, .76)]
FLOAT = Body([(4.64, .78, .70, .02, .74, 2, 1.4), (4.46, .85, .52, .20, .70, 2, 1.2), (4.0, .915, .26, .43, .60, 2.1, 1.0), (3.3, .945, .06, .60, .46, 2.2, .90), (2.6, .955, .005, .645, .33, 2.3, .85), (1.6, .955, .0, .645, .275, 2.4, .85), (1.06, .95, .0, .640, .265, 2.4, .85), (1.05, .95, .10, .638, .35, 2.4, .85), (.2, .925, .16, .575, .42, 2.3, .88), (-.8, .88, .235, .43, .49, 2.2, .92), (-1.7, .82, .31, .23, .55, 2.1, 1), (-2.25, .77, .37, .06, .59, 2, 1.2), (-2.33, .70, .46, .01, .60, 2, 1.4)])
TX = 3.93
TIP = Body([(1.77, .99, .91, .02, .955, 2, 1.5), (1.66, 1.07, .81, .12, .93, 2, 1.25), (1.3, 1.13, .66, .225, .86, 2.1, 1.05), (.7, 1.10, .53, .275, .77, 2.2, .95), (.1, 1.0, .455, .245, .69, 2.2, .95), (-.12, .92, .46, .12, .67, 2.1, 1.1), (-.19, .80, .56, .02, .67, 2, 1.4)])
INFO = dict(R=1.40, crew=[(-.5, 2.95)], hoodc=2.8); OWN = dict(fus=(2, -3.0, -1.0), fin=(1, 2.1, 3.1))
def build(p):
    p.meet = True; p.seatTag = 23
    p.fuselage(BODY, tail=-2.55, cuts=[(-.16, .42, .29, 'top'), (-1.92, -.98, .27, 'top')]); p.cowl(COWL, lip=.80, gills=(10, .14, .022, .06, 1.94), engine=dict(z=2.74, r=.56, n=9, y=2.42, hub=.22))
    p.wing(LW, body=BODY, fillet=dict(aft=-.05, fore=.04, up=.05, dn=.03, bulge=.35)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False); p.hinges(UW, (2.0, 3.4, 4.6), AIL, lambda x: 'wingOutR', 'lower')
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    # her pilot in the open behind the wing, the observer's hutch, and the gun
    p.pit(BODY, -.16, .42, .29, 1.95, seat=(.02, 2.30)); p.screen(.62, 2.80, .25, .27, .20); p.man((0, 2.99, .10))
    p.canopy([(-.26, 3.19, 2.74, .375), (-.50, 3.195, 2.735, .37), (-.74, 3.17, 2.73, .36)], -.26, -.74, frames=[(-.28, .05), (-.50, .035), (-.72, .05)], rails=[(.45, .014)], screen=((.27, 2.80, -.17), (.24, 3.16, -.21), .60), aft='cap', n=3.4)
    p.loft([(-.72, 0, 2.87, .35, .28, 2.6), (-.90, 0, 2.80, .30, .13, 2.4), (-1.02, 0, 2.74, .27, .03, 2.2)], 'upper', half=False)
    p.pit(BODY, -1.92, -.98, .27, 1.95, seat=(-1.40, 2.28), panel=False, stick=False); p.man((0, 2.98, -1.32), -1); p.rear_gun((0, 2.99, -1.58), .84, ring=.25, ringy=-.20); p.loft([(-1.86, 0, 2.76, .18, .02, 2), (-2.05, 0, 2.76, .19, .075, 2.2), (-2.45, 0, 2.71, .15, .06, 2.2), (-2.9, 0, 2.62, .03, .02, 2)], 'upper', half=False)
    if p.hi:       # his windows, two a side
        for z in (-.52, -.90):
            for y in (2.34, 2.52): q = A([(float(BODY.side(zz, yy))+.004, yy, zz) for zz, yy in ((z+.15, y-.065), (z-.15, y-.065), (z-.15, y+.065), (z+.15, y+.065))]); p.put(p.H, facing(tris(q, [(0, 1, 2, 3)]), (1, 0, 0)), 2, 'body', 'misc:pane'); [p.h(beam(q[i], q[(i+1) % 4], (1, 0, 0), .022, .010), 'upper') for i in range(4)]
    # struts, and wires crossed between them
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.02))
    p.strut(W_(LW, 3.15, 1.14, 1), W_(UW, 3.52, 1.58, -1), .105, .036, 'lower', 'wingOutR'); p.strut(W_(LW, 3.15, .30, 1), W_(UW, 3.52, .74, -1), .095, .034, 'lower', 'wingOutR'); p.strut(W_(LW, 3.15, .84, 1), W_(UW, 3.52, .80, -1), .06, .026, 'lower', 'wingOutR')
    f = lambda z, y: (float(BODY.side(z, y))-.02, y, z)
    p.strut(f(1.66, 2.58), W_(UW, .96, 1.58, -1), .08, .032, 'lower'); p.strut(f(.86, 2.55), W_(UW, .96, .80, -1), .075, .030, 'lower'); p.strut(f(1.40, 2.02), W_(LW, 1.02, 1.16, 1), .07, .028, 'lower', 'body'); p.strut(f(.40, 2.00), W_(LW, 1.02, .20, 1), .07, .028, 'lower', 'body')
    for a, b in ((W_(LW, 1.78, 1.16, 1), W_(UW, 3.46, 1.52, -1)), (W_(UW, 1.80, 1.54, -1), W_(LW, 3.12, 1.10, 1)), (W_(LW, 1.78, .30, 1), W_(UW, 3.46, .70, -1)), (W_(UW, 1.80, .72, -1), W_(LW, 3.12, .32, 1))): p.wire(a, b, .006, 'wingOutR', True)
    p.guns(LW, (), lambda x: 'body'); p.meta['guns'] = [[.17, 3.02, 2.3], [-.17, 3.02, 2.3]]; p.h(tube([(.17, 3.02, 1.70), (.17, 3.02, 2.24)], .017, 8 if p.hi else 5), 'metal', tag=7)
    p.lights(UW, 5.5); p.pitot(UW, 4.2, out=.34, side=-1, seg='wingOutL'); p.stab(S); p.fin(F); p.strut((.10, 2.02, -3.95), (1.10, 2.31, -3.95), .055, .022, 'lower', 'tail')
    p.pipe([(.50, 1.84, 2.32), (.585, 1.76, 2.14), (.60, 1.69, 1.86), (.60, 1.62, 1.52)], .060); p.wire((0, 3.20, -.60), (0, 3.45, -4.35)); p.mast((0, 3.17, -.52), (0, 3.62, -.56), .032)
    p.prop((0, 2.42, 3.28), 1.40, 3, spin=[(.120, -.10), (.125, -.02), (.118, .06), (.095, .13), (.055, .18), (.02, .195), (0, .197)], chord=.235, root=.20, tip=.5)
    p.pontoon(FLOAT, cleats=(4.0, 2.2, -1.6), rudder=(-2.30, .70, .34, .33), rail=(3.9, 2.7, .20))
    p.strut((.40, .86, 2.56), (.46, 1.84, 2.08), .125, .050, 'lower', k=12); p.strut((.40, .86, 1.20), (.46, 1.74, 1.20), .10, .042, 'lower'); p.strut((.40, .84, .34), (.44, 1.70, .52), .10, .042, 'lower')
    for a, b in (((.40, .92, 2.44), (.45, 1.72, 1.28)), ((.40, .90, 1.12), (.44, 1.70, .58))): p.wire(a, b, .007, half=True)
    if p.hi: [p.w(tube([(-.38, .92, z), (.44, 1.78 if z > 2 else 1.70, z2)], .007, 4, False)*[k, 1, 1], 'metal', tag=7) for z, z2 in ((2.52, 2.10), (.36, .52)) for k in (1, -1)]
    p.tipfloat(TIP, TX, cleats=(1.2, .2)); u = lambda x, z: tuple(LW.pt(x, z, -1, .02))
    p.strut((TX, 1.06, 1.20), u(TX, 1.16), .070, .030, 'lower', 'wingOutR'); p.strut((TX, .97, .28), u(TX, .34), .070, .030, 'lower', 'wingOutR'); p.strut((TX-.08, 1.06, 1.16), u(TX-.52, 1.12), .055, .024, 'lower', 'wingOutR'); p.strut((TX-.08, .97, .30), u(TX-.52, .34), .055, .024, 'lower', 'wingOutR'); p.wire((TX, 1.0, .34), u(TX, 1.12), .006, 'wingOutR', True)
    x = 2.25; y = float(LW.at(x, .62, -1)); p.rack((x, y, .62), h=.09, long=.48, r=.10, half=True, seg='wingOutR'); p.bomb((x, y-.185, .62), .96, .10, 'store', pair=True)
    p.meta.update(span=11.57, stand=[((0, 2.0), 0), ((0, 1.2), 0)], mid=0, tip=(5.7, 3.45, 1.1), cuts=dict(root=ROOT, clip=CLIP, tail=-2.55, y=1.65, z=.65, ty=2.2, reach=.35), nose=(0, 2.42, 3.5), exhaust=[(.60, 1.62, 1.48), (-.60, 1.62, 1.48)], eye=(0, 3.04, .16))
RED = hx(0xa8322b)
class Paint(sk.Paint):
    UP, LOW = hx(0x9aa4a3), hx(0xa9b1ae); BLADE = hx(0x33363a); TIP = None; SPIN = hx(0x8d9295); SW = dict(cowl=UP, hub=hx(0x8b8e90)); wear = .8
    frames = (1.75, 1.15, .52, -.24, -.95, -1.55, -2.10, -2.55, -3.1, -3.7); stringers = ((-.42, -4.2, 2.2), (.0, -4.2, 2.2), (.40, -4, 2.2)); belts = (1.45, .85, .15, -.6, -1.25, -1.85, -2.35, -2.85, -3.4); boxes = ((-2.4, -2.0, -.1, .22), (1.35, 1.75, -.2, .1), (0, .4, .5, .7))
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1; s.soot(k, 1.5, 1.68, .09, 1.9, .02, .05); k.ribs(k.v, np.arange(-.6, .7, .15), k.z < .8, .05, .010); k.mix(sk.WHITE, k.edge(np.abs(k.z+2.32)-.20)); sk.fasces(k, k.t-1.62*g, k.y-2.24, .13); k.mix(sk.SOOT, sk.stamp(CODE, k.t-2.32*g, k.y, .17, 0, 2.22))
    def on_cowl(s, k): [k.line(k.v-v, k.z > 2.4) for v in (-.7, .2, .9)]; k.seam(k.z-2.86, k.v)
    def on_float(s, k): s.hull(k, (4.0, 3.4, 2.7, 2.0, 1.05, .4, -.3, -1.0, -1.7), .40); k.mix(hx(0x5a2a26), k.edge(k.y-np.interp(k.z, [-2.3, 1, 3, 4.6], [.52, .32, .36, .66])))
    def on_tipfloat(s, k): s.hull(k, (1.25, .75, .25), None); k.mix(hx(0x5a2a26), k.edge(k.y-np.interp(k.z, [-.2, .7, 1.77], [.64, .76, .93])))
    def on_wingU(s, k): s.surf(k, LW, True, spars=(.13, .62), flap=(ROOT, 3.9, FL), fabric=.30); s.tread(k, .7, 1.05, -.1, 1.4)
    def on_wingL(s, k): s.surf(k, LW, False, spars=(.13, .62), flap=(ROOT, 3.9, FL), fabric=.30); sk.fasces(k, k.x-3.35, k.z-.55, .48)
    def on_upwU(s, k):       # the fleet's red and white, so her own guns would know her
        s.surf(k, UW, True, spars=(.13, .62), ail=(.95, 5.0, AIL), fabric=.30); q = (k.x-.95)+(k.z-1.1)*.85; b = np.abs(((q+.29) % 1.16)-.58)-.29; on = k.x > .98; k.mix(sk.WHITE, np.where(on, 1., 0)); k.mix(RED, np.where(on, k.edge(b), 0)); k.line(k.x-.98)
    def on_upwL(s, k): s.surf(k, UW, False, spars=(.13, .62), ail=(.95, 5.0, AIL), fabric=.30)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.10), (2, -4.12)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.10), (2, -4.12)])
    def on_fin(s, k):
        s.fin(k, F, [(1.92, -4.45), (3.5, -4.46)]); on = k.z < -4.47; k.mix(sk.WHITE, np.where(on, k.edge(np.abs(k.y-2.72)-.10), 0)); k.mix(sk.WHITE, np.where(on, k.edge(np.abs(k.z+4.74)-.085), 0)); a, b = k.z+4.74, k.y-2.72; k.mix(RED, k.edge(np.maximum(np.abs(a)-.10, np.abs(b)-.13))); k.mix(sk.WHITE, k.edge(np.minimum(np.maximum(np.abs(a)-.022, np.abs(b)-.13), np.maximum(np.abs(b)-.024, np.abs(a)-.10))))
CODE = sk.text_mask('5', squeeze=.8)
