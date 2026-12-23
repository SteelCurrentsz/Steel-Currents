"""Supermarine Walrus I: the Fleet's "Shagbat", off a scaled three-view: a boat hull under two
swept wings, her Pegasus facing aft between them, a gun in the open at bow and waist."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(5.14, 1.24, .80, .03, 1.02, 2, 1.6, .1), (5.06, 1.31, .74, .20, .92, 2.1, 1.4, .15), (4.90, 1.33, .52, .35, .72, 2.3, 1.2, .2), (4.55, 1.335, .27, .52, .52, 2.5, 1.1, .22), (4.0, 1.34, .09, .69, .37, 2.8, 1.05, .25), (3.62, 1.37, .035, .765, .31, 3, 1.02, .26), (3.1, 1.42, .008, .815, .275, 3.4, 1, .26), (2.52, 1.42, .0, .840, .262, 4, 1, .27), (2.44, 1.92, .0, .842, .262, 4, 1, .33), (1.6, 1.915, .02, .835, .25, 4, 1, .33), (1.0, 1.84, .045, .815, .255, 3.8, 1, .32), (.585, 1.76, .068, .795, .262, 3.6, 1, .30), (.575, 1.76, .155, .793, .272, 3.6, 1, .30), (-.2, 1.64, .275, .755, .43, 3.2, 1, .25), (-1.05, 1.57, .45, .705, .64, 2.9, 1, .20), (-2.4, 1.58, .715, .565, .94, 2.6, 1, .15), (-3.5, 1.61, .91, .40, 1.18, 2.4, 1.1, .1), (-4.3, 1.625, 1.06, .27, 1.28, 2.2, 1.2, .05), (-4.9, 1.62, 1.15, .15, 1.31, 2.1, 1.4, 0), (-5.28, 1.60, 1.19, .055, 1.33, 2, 1.7, 0), (-5.34, 1.50, 1.26, .008, 1.36, 2, 2, 0)])
ROOT, CLIP = .92, 1.30
YE = 3.30
NAC = Body([(1.98, YE+.175, YE-.175, .175, YE, 2, 2), (1.95, YE+.235, YE-.235, .235, YE, 2, 2), (1.7, YE+.36, YE-.36, .36, YE, 2, 2), (1.3, YE+.455, YE-.455, .455, YE, 2, 2), (.85, YE+.480, YE-.480, .480, YE, 2, 2), (.35, YE+.455, YE-.455, .455, YE, 2, 2), (0, YE+.40, YE-.40, .40, YE, 2, 2), (-.30, YE+.31, YE-.31, .31, YE, 2, 2)])
def sweep(y, root, tip, lo): return Surf([(.3, 1.66), (6.3, .955)], [(.3, -.60), (.8, -.655), (6.1, -1.215)], y, [(.3, .125), (6.98, .11)], root, tip, CLIP, (5.95, -.08, 2.4, 2.4), 2.5, 0, .03, extra=(lo,))
LW = sweep([(.3, 1.60), (.8, 1.635), (6.99, 1.93)], ROOT, 6.985, 1.0)
UW = Surf([(0, 1.62), (.69, 1.615), (6.3, .955)], [(0, .0), (.69, .0), (.80, -.10), (1.32, -.70), (6.1, -1.215)], [(0, 4.12), (.69, 4.12), (6.99, 4.26)], [(0, .135), (6.98, .11)], 0., 6.985, CLIP, (5.95, -.08, 2.4, 2.4), 2.5, 0, .03, extra=(.69, .80, 1.05))
S = Surf([(0, -4.40), (2.7, -4.42)], [(0, -5.45), (.14, -5.55), (.44, -6.05), (2.7, -6.06)], [(0, 2.98), (3, 2.98)], .085, .045, 2.70, None, (1.95, -5.20, 2.4, 2.4), 0, 0, 0)
F = Fin([(1.55, -3.55), (1.9, -3.80), (3.05, -4.33)], [(1.58, -5.75), (1.9, -6.08), (2.5, -6.22), (3.05, -6.20)], 1.56, 3.67, (2.95, -5.24, 2.1, 2.1), .075)
AIL, FL = [(2.75, -.44), (6.3, -.80)], [(1.0, -.40), (2.7, -.50)]
TX = 4.63
TIP = Body([(1.51, 1.37, 1.27, .02, 1.33, 2, 1.5), (1.40, 1.44, 1.13, .16, 1.28, 2, 1.3), (1.0, 1.465, .98, .31, 1.16, 2.1, 1.1), (.5, 1.43, .84, .375, 1.05, 2.2, 1), (.085, 1.385, .78, .38, .99, 2.3, 1), (.075, 1.385, .885, .378, 1.02, 2.3, 1), (-.4, 1.29, .885, .30, 1.0, 2.3, 1.05), (-.80, 1.20, .89, .20, .99, 2.3, 1.1), (-.86, 1.17, .92, .17, 1.0, 2.3, 1.2)])
INFO = dict(R=1.40, crew=[(2.85, 1.70)], hoodc=1.35); OWN = dict(fus=(2, -3.55, -.75), wingU=(0, 4.2, 6.3), fin=(1, 2.0, 3.0))
def build(p):
    p.meet = True; p.seatTag = 23
    p.fuselage(BODY, tail=-2.60, cuts=[(4.28, 4.96, .27, 'top'), (-2.20, -1.42, .33, 'top')])
    p.wing(LW, body=BODY, fillet=dict(aft=-.02, fore=.03, up=.05, dn=.03, bulge=.40)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False)
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    for w in (LW, UW): p.hinges(w, (3.2, 4.5, 5.8), AIL, lambda x: 'wingOutR', 'lower')
    # the cabin: raked panes ahead, windows beside and over her two pilots
    p.canopy([(3.17, 1.915, 1.33, .640), (2.80, 1.93, 1.33, .655), (2.45, 1.93, 1.33, .665)], 3.17, 2.45, frames=[(3.14, .06), (2.80, .05), (2.48, .06)], rails=[(.36, .018), (.62, .03), (.84, .014)], screen=((.20, 1.42, 3.64), (.19, 1.885, 3.22), .70), aft=None, n=5.2, stiff=1)
    if p.hi: p.w(box((0, 1.62, 2.47), (.98, .56, .02)), None, tag=22); [p.w(box((x, 1.46, 2.72), (.36, .40, .07)), None, tag=24) for x in (-.26, .26)]; p.w(box((0, 1.46, 3.30), (.80, .10, .05)), None, tag=22)
    for s_ in (1, -1): p.man((.26*s_, 1.68, 2.84))
    p.pit(BODY, 4.28, 4.96, .27, .70, seat=None, panel=False, stick=False); p.pit(BODY, -2.20, -1.42, .33, .85, seat=None, panel=False, stick=False); p.rear_gun((0, 1.86, -1.88), .92, ring=.31, ringy=-.22); p.man((0, 1.84, -1.60), -1)
    if p.hi:       # the bow's Vickers, stowed on its ring
        g = A([0, 1.55, 4.60]); f = lambda T: p.w(T+g, 'metal', 'body', 38, 7); f(box((0, 0, .06), (.05, .075, .40))); f(tube([(0, .008, .26), (0, .008, .60), (0, .008, .602), (0, .008, .86)], [.024, .024, .012, .012], 8)); f(lathe([(0, .042), (.10, .042), (.108, .050), (.108, .066), (.100, .074), (0, .082)], (0, 0, .08), 'y', 18)); f(tube([(0, -.04, .02), (0, -.22, 0)], .014, 6)); p.w(tube([(.26*math.sin(t), 1.345, 4.62+.30*math.cos(t)) for t in np.linspace(0, 2*PI, 25)], .012, 6, False), 'metal', 'body', 60, 7)
        for z in (1.98, -.28, -.72): y = 1.16+.05*(z < 0); c = A([float(BODY.side(z, y))+.004, y, z]); q = facing(fan(c, [c+[-.02*math.sin(t)*.0, .10*math.sin(t), .10*math.cos(t)] for t in np.linspace(0, 2*PI, 15)]), (1, 0, 0)); p.put(p.H, q, 2, 'body', 'misc:pane'); p.h(tube([c+[0, .105*math.sin(t), .105*math.cos(t)] for t in np.linspace(0, 2*PI, 17)], .011, 5, False), 'upper')
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.02))
    # her engine: a long cowl with its mouth forward, cylinders in the open at its after end, four wooden blades behind
    p.cowl(NAC, lip=.70, deep=.30, chart='cowl'); p.radial(z=.02, r=.58, n=9, y=YE, hub=.36, case='engine'); p.w(lathe([(0, -.58), (.13, -.56), (.17, -.46), (.26, -.34), (.315, -.24), (.32, -.12)], (0, YE, 0), 'z', 22 if p.hi else 8), 'engine', tag=21); p.w(tube([(.44*math.sin(t), YE+.44*math.cos(t), .17) for t in np.linspace(0, 2*PI, 25)], .042, 8 if p.hi else 4, False), 'exhaust', tag=3); p.pipe([(.40, YE-.20, .17), (.52, YE-.33, .06), (.56, YE-.40, -.18), (.57, YE-.42, -.44)], .055)
    p.prop((0, YE, -.66), 1.40, 4, spin=[(.02, -.36), (.055, -.33), (.105, -.22), (.130, -.10), (.135, .08)], chord=.25, root=.16, tip=.5, cuff=False)
    f = lambda z, x: (x, float(BODY.top(z, x))-.02, z)
    p.strut(f(1.46, .55), (.27, YE-.38, 1.38), .115, .050, 'lower'); p.strut((.28, YE+.36, 1.30), W_(UW, .62, 1.30, -1), .10, .045, 'lower'); p.loft([(.20, 0, 2.26, .004, .62, 8), (.14, 0, 2.26, .075, .62, 8), (.02, 0, 2.26, .105, .62, 8), (-.10, 0, 2.26, .080, .62, 8), (-.22, 0, 2.26, .005, .62, 8)], 'lower', half=False)
    p.strut(f(.12, .50), (.24, YE-.36, .28), .10, .045, 'lower'); p.strut((.24, YE+.30, .22), W_(UW, .64, .22, -1), .09, .042, 'lower')
    # the wings' own struts and wires
    y0 = lambda x, z: W_(LW, x, z, 1)
    p.strut(y0(1.0, 1.30), W_(UW, .74, 1.34, -1), .115, .042, 'lower'); p.strut(y0(1.0, .06), W_(UW, .74, .12, -1), .12, .044, 'lower'); p.strut(y0(TX, .855), W_(UW, TX, .87, -1), .125, .046, 'lower', 'wingOutR'); p.strut(y0(TX, -.46), W_(UW, TX, -.44, -1), .125, .046, 'lower', 'wingOutR')
    for za, zb in ((1.28, .86), (.06, -.44)): p.wire(y0(1.36, za-.03), W_(UW, TX-.06, zb, -1), .007, 'wingOutR', True); p.wire(W_(UW, 1.36, za, -1), y0(TX-.06, zb), .007, 'wingOutR', True)
    p.wire(y0(TX, .82), W_(UW, TX, -.40, -1), .006, 'wingOutR', True); p.wire(W_(UW, TX, .82, -1), y0(TX, -.42), .006, 'wingOutR', True)
    p.lights(UW, 6.75); p.lights(LW, 6.75); p.stab(S); p.fin(F); p.strut((.20, 1.60, -4.16), (.86, 2.96, -4.52), .075, .032, 'lower', 'tail'); p.strut((.11, 1.60, -5.18), (.86, 2.96, -5.12), .075, .032, 'lower', 'tail')
    # her wheels lie flat in the undersides of the lower wings, their legs along them
    wx, wz = 1.90, .56; yw = float(LW.at(wx, wz, -1)); k = 26 if p.hi else 10; p.h(lathe([(0, .02), (.24, .015), (.27, -.022), (.36, -.050), (.44, -.032), (.475, .03)], (wx, yw+.005, wz), 'y', k), 'tyre', 'wingOutR', 60, 6); p.h(lathe([(0, -.030), (.10, -.030), (.13, -.010), (.235, -.018), (.255, -.004)], (wx, yw+.002, wz), 'y', k), 'wheel', 'wingOutR', 50)
    p.h(tube([tuple(LW.pt(CLIP+.02, .62, -1, .0)), tuple(LW.pt(1.52, .59, -1, .0))], .045, 10 if p.hi else 5), 'leg', 'wingOutR'); p.strut((float(BODY.side(.66, 1.12))-.02, 1.12, .66), tuple(LW.pt(CLIP-.02, .62, -1, .0)), .10, .07, 'leg')
    p.tailwheel((0, 1.32, -5.22), (0, 1.06, -5.62), .125, fixed=True); p.loft([(-5.40, 0, 1.13, .012, .07), (-5.52, 0, 1.11, .075, .13), (-5.75, 0, 1.12, .065, .13), (-5.98, 0, 1.14, .008, .09)], 'lower', 'tail', half=False)
    p.tipfloat(TIP, TX, cleats=(1.05, -.4)); u = lambda x, z: tuple(LW.pt(x, z, -1, .02)); p.strut((TX, 1.42, .88), u(TX, .88), .085, .036, 'lower', 'wingOutR'); p.strut((TX, 1.26, -.36), u(TX, -.38), .085, .036, 'lower', 'wingOutR')
    for a, b in (((TX, 1.44, .84), u(TX, -.34)), ((TX, 1.30, -.32), u(TX, .82)), ((TX-.04, 1.44, .86), u(TX-.8, .92)), ((TX+.04, 1.44, .86), u(TX+.8, .80))): p.wire(a, b, .006, 'wingOutR', True)
    for x, z in ((3.02, .52),): y = float(LW.at(x, z, -1)); p.rack((x, y, z), h=.12, long=.62, r=.13, half=True, seg='wingOutR'); p.bomb((x, y-.245, z), 1.36, .130, 'store', pair=True)
    p.mast((0, 4.24, 1.36), (0, 4.62, 1.50), .05); p.mast((0, 3.60, -5.30), (0, 4.24, -5.30), .05, seg='tail'); p.wire((0, 4.61, 1.50), (0, 4.23, -5.30)); p.pitot(UW, 5.4, out=.30, side=1)
    p.h(tube([(.30, 1.34, 4.95), (.30, 1.44, 4.90), (.44, 1.46, 4.2), (.44, 1.34, 4.12)], .010, 6), 'metal', tag=7) if p.hi else 0
    p.meta.update(span=13.97, stand=[((0, 2.5), 0), ((0, 1.8), 0)], mid=0, tip=(6.9, 4.27, 0), cuts=dict(root=ROOT, clip=CLIP, tail=-2.60, y=1.62, z=.5, ty=1.3, reach=.35), nose=(0, 1.1, 5.3), guns=[(0, 1.56, 5.5)], exhaust=[(.57, YE-.42, -.48), (-.57, YE-.42, -.48)], eye=(0, 1.74, 3.02))
BLUE, RRED, YEL, SKY = hx(0x233457), hx(0x8e2b2a), hx(0xc79a34), hx(0xa9b8a0)
class Paint(sk.Paint):
    UP, UP2, LOW = hx(0x43494e), hx(0x4d5547), SKY; BLADE = hx(0x4b3526); TIP = hx(0xc79a34); TIPW = .10; SPIN = hx(0x4a4d50); SW = dict(cowl=UP, lower=SKY*.96)
    frames = (4.98, 4.22, 3.66, 2.42, 1.75, .58, -.1, -.75, -1.38, -2.26, -2.60, -3.3, -4.0, -4.7); stringers = ((-.55, -5, 5), (-.05, -5, 5), (.42, -5, 5)); belts = (4.6, 3.9, 3.2, 2.1, 1.2, .25, -.4, -1.05, -1.8, -2.95, -3.6, -4.3); boxes = ((-3.2, -2.7, -.1, .25), (2.0, 2.35, -.75, -.15), (.1, .5, .1, .4))
    def line_y(s, z): return np.interp(z, [-5.4, -3, 0, 5.2], [1.36, 1.14, .92, .92])
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('wingU', 'upwU', 'stabU') or c.startswith('fin'): s.camo(k, s.UP2, 1.5)
        elif c == 'cowl': k.c[:] = s.UP; s.camo(k, s.UP2, 1.5)
        elif c in ('fus', 'fusM'): q = k.c.copy(); s.camo(k, s.UP2, 1.5); top = np.clip(.5-(s.line_y(k.z)-k.y)/.012, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
        elif c.startswith('tipfloat'): top = k.edge(1.16-k.y); k.mix(s.UP, top)
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1; s.hull(k, (), .62, on=k.y < 1.0); sk.rings(k, k.t-2.95*g, k.y-1.27, [(.30, YEL), (.262, BLUE), (.152, sk.WHITE), (.105, RRED)]); k.mix(sk.SOOT, sk.stamp(NAVY, k.t-2.18*g, k.y, .075, 0, 1.36)); k.mix(sk.SOOT, sk.stamp(SER, k.t-2.18*g, k.y, .12, 0, 1.24)); k.mix(SKY, sk.stamp(CODE, k.t-1.12*g, k.y, .38, 0, 1.22))
        k.line(k.y-(np.interp(k.z, [-5.3, 0, 5.2], [1.36, 1.10, 1.10])), k.z < 2.4, .006)
    def on_cowl(s, k): [k.line(k.v-v) for v in (-.45, .1, .65)]; [k.seam(k.z-z, k.v) for z in (1.62, .95)]; s.soot(k, .3, YE-.2, .10, .7, 0, 0, amount=.8)
    def on_tipfloat(s, k): s.hull(k, (1.0, .55, .08, -.4), None)
    def cloth(s, k, w, up): s.surf(k, w, up, spars=(.15, .62), flap=(1.0, 2.7, FL), ail=(2.75, 6.3, AIL), fabric=.30)
    def on_wingU(s, k): s.cloth(k, LW, True)
    def on_wingL(s, k): s.cloth(k, LW, False); sk.rings(k, k.x-5.35, k.z+.02, [(.50, BLUE), (.30, sk.WHITE), (.20, RRED)])
    def on_upwU(s, k): s.cloth(k, UW, True); sk.rings(k, k.x-5.30, k.z+.02, [(.72, BLUE), (.29, RRED)])
    def on_upwL(s, k): s.cloth(k, UW, False)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -5.30), (3, -5.32)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -5.30), (3, -5.32)])
    def on_fin(s, k):
        s.fin(k, F, [(1.56, -5.28), (3.7, -5.28)], low=True); [k.mix(c, k.edge(np.maximum(np.abs(k.z-z)-w, np.abs(k.y-2.36)-.26))) for z, w, c in ((-4.50, .10, RRED), (-4.63, .03, sk.WHITE), (-4.76, .10, BLUE))]
CODE, NAVY, SER = sk.text_mask('G', squeeze=.85), sk.text_mask('ROYAL NAVY', squeeze=.8), sk.text_mask('X9593', squeeze=.8)
