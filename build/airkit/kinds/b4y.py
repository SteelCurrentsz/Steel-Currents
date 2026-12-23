"""Yokosuka B4Y1 "Jean": the last of the Navy's biplane torpedo bombers. Three men in
the open, a Hikari in a narrow ring, spats, a Type 91. Her span is the true 15.00 m."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(4.52, 2.30, 1.22, .510, 1.76, 2, 2), (4.1, 2.44, 1.17, .575, 1.77, 2.1, 2.1), (3.5, 2.525, 1.155, .600, 1.78, 2.2, 2.3), (2.8, 2.60, 1.17, .612, 1.80, 2.2, 2.4), (2.1, 2.66, 1.20, .605, 1.82, 2.2, 2.4), (1.5, 2.67, 1.235, .588, 1.84, 2.2, 2.4), (.8, 2.655, 1.29, .560, 1.87, 2.2, 2.4), (0, 2.645, 1.36, .522, 1.92, 2.2, 2.4), (-.9, 2.635, 1.455, .478, 1.98, 2.2, 2.3), (-1.8, 2.615, 1.575, .415, 2.05, 2.1, 2.2), (-2.7, 2.575, 1.72, .305, 2.12, 2, 2.1), (-3.5, 2.50, 1.87, .185, 2.17, 2, 2), (-4.1, 2.42, 2.00, .085, 2.19, 2, 2), (-4.40, 2.33, 2.09, .022, 2.2, 2, 2), (-4.45, 2.24, 2.18, .004, 2.2, 2, 2)])
ZF = 5.12
COWL = Body([(ZF, 2.35, 1.21, .570, 1.78, 2, 2), (ZF-.03, 2.45, 1.11, .670, 1.78, 2, 2), (ZF-.10, 2.505, 1.055, .725, 1.78, 2, 2), (ZF-.25, 2.52, 1.04, .740, 1.78, 2, 2), (ZF-.55, 2.51, 1.05, .730, 1.78, 2, 2), (4.44, 2.485, 1.075, .705, 1.78, 2, 2)])
ROOT, CLIP = .80, 1.52
LW = Surf([(.4, 2.80), (6.0, 2.72)], [(.4, 1.12), (6.0, 1.16)], [(.4, 1.26), (1.5, 1.29), (6.9, 1.62)], .115, ROOT, 6.80, CLIP, (5.75, 1.92, 2.3, 2.3), 2, 0, .03)
UW = Surf([(0, 3.32), (6.4, 3.24)], [(0, 1.16), (6.4, 1.22)], [(0, 3.30), (1.5, 3.32), (7.5, 3.62)], .11, 0., 7.499, CLIP, (6.2, 2.22, 2.3, 2.3), 2, 0, .03)
S = Surf([(0, -2.62), (2.0, -2.92)], [(0, -4.05), (2.0, -3.98)], [(0, 2.40), (2.6, 2.40)], .075, .08, 2.52, None, (1.7, -3.50, 2.1, 2.3), 0, 0, 0)
F = Fin([(2.5, -2.72), (2.9, -2.98), (3.4, -3.30)], [(2.05, -4.50), (2.6, -4.66), (3.4, -4.52)], 2.06, 3.92, (3.1, -4.02, 2.1, 2.2), .07)
HINGE = [(.80, 1.56), (4.3, 1.58)]; AIL = [(4.5, 1.60), (6.2, 1.62)]; UAIL = [(4.3, 1.68), (6.8, 1.72)]
INFO = dict(R=1.62, hoodc=2.6); OWN = dict(fus=(2, -1.75, -.2), fin=(1, 2.1, 3.9))
def build(p):
    p.fuselage(BODY, tail=-2.30, cuts=[(1.02, 1.72, .30, 'top'), (.05, .62, .30, 'top'), (-1.12, -.42, .30, 'top')]); p.cowl(COWL, lip=.86, engine=dict(z=4.84, r=.60, n=9, rows=1, y=1.78, hub=.24), deep=.55)
    p.wing(LW, body=BODY, fillet=dict(aft=-.05, fore=.04, up=.07, dn=.03, bulge=.35)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False)
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    p.flap(LW, 'brakeR', .90, 1.48, HINGE, 'wingInR', back=.02, ribs=2); p.flap(LW, 'brakeOR', 1.58, 4.30, HINGE, 'wingOutR', back=.02, ribs=7)
    for z, y, x in ((1.72, 2.72, .27), (.66, 2.68, .27)): p.screen(z+.05, y-.07, x, .24, .16)
    p.pit(BODY, 1.02, 1.72, .30, 1.78, seat=(1.22, 2.02)); p.pit(BODY, .05, .62, .30, 1.85, seat=(.22, 2.05), panel=False, stick=False); p.pit(BODY, -1.12, -.42, .30, 1.85, seat=(-.55, 2.05), panel=False, stick=False)
    p.man((0, 2.86, 1.30)); p.man((0, 2.80, .30)); p.man((0, 2.86, -.62), -1); p.rear_gun((0, 2.92, -.98), .84, ring=.24, ringy=-.22)
    # struts and wires between her wings; the wires are drawn once, and are thin
    q = lambda x, z, w, sd: W_(w, x, z, sd)
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.02))
    for x0, x1, sg in ((4.55, 4.75, 'wingOutR'),):
        p.strut(W_(LW, x0, 2.38, 1), W_(UW, x1, 2.86, -1), .105, .036, 'strut', sg); p.strut(W_(LW, x0, 1.62, 1), W_(UW, x1, 1.86, -1), .095, .034, 'strut', sg)
        p.strut(W_(LW, x0, 1.62, 1), W_(UW, x1, 2.86, -1), .06, .026, 'strut', sg)
    f = lambda z, y: (float(BODY.side(z, y))-.02, y, z)
    p.strut(f(2.95, 2.45), W_(UW, .72, 2.86, -1), .09, .034, 'strut'); p.strut(f(2.02, 2.50), W_(UW, .72, 1.86, -1), .085, .032, 'strut'); p.strut(f(2.02, 2.50), W_(UW, .72, 2.86, -1), .055, .026, 'strut')
    for a, b in ((W_(LW, 1.60, 2.40, 1), W_(UW, 4.72, 2.80, -1)), (W_(UW, 1.60, 2.84, -1), W_(LW, 4.52, 2.42, 1)), (W_(LW, 1.60, 1.66, 1), W_(UW, 4.72, 1.90, -1))): p.wire(a, b, .006, 'wingOutR', True)
    p.guns(LW, (), lambda x: 'body'); p.lights(UW, 7.1); p.stab(S); p.fin(F)
    p.strut((.13, 1.98, -3.30), (1.35, 2.36, -3.30), .055, .022, 'strut', 'tail')
    if p.hi: p.h(tube([(.20, 2.56, 3.7), (.20, 2.56, 4.0)], .014, 8), 'metal', tag=7)
    p.pipe([(.50, 1.22, 4.42), (.60, 1.16, 4.22), (.60, 1.12, 3.7), (.60, 1.09, 3.15)], .058)
    p.prop((0, 1.78, 5.32), 1.62, 2, chord=.26, root=.20, tip=.5)
    x = 1.36
    p.strut((.80, 1.30, 2.46), (x-.06, .38, 2.86), .13, .055, 'strut', 'body'); p.strut((.62, 1.24, 3.40), (x-.10, .34, 3.02), .10, .045, 'strut', 'body'); p.strut(tuple(LW.pt(1.42, 2.46, -1, .02)), (x, .40, 2.92), .14, .060, 'strut', 'body')
    p.loft([(3.40, x, .06, .03, .07, 2), (3.35, x, .065, .10, .17, 2.1), (3.18, x, .075, .155, .29, 2.2), (2.95, x, .085, .185, .355, 2.3), (2.68, x, .09, .18, .33, 2.3), (2.40, x, .085, .135, .235, 2.1), (2.15, x, .075, .07, .115, 2), (1.98, x, .065, .012, .02, 2)], 'spat', 'body', n=16); p.wheel((x, -.05, 2.90), .40, .085, 'body')
    p.tailwheel((0, 1.86, -3.55), (0, 1.36, -3.92), .13, fixed=True); p.hook((0, 1.50, -1.55), (0, 1.80, -3.15), r=.015)
    p.mast((0, 2.62, -.18), (0, 3.02, -.18), .03); p.wire((0, 3.52, 1.25), (0, 3.90, -4.0))
    p.rack((0, 1.16, 1.75), h=.10, long=1.0, arms=(.32, -.32), r=.225); p.torpedo((0, .815, 1.35), 5.27, .225, 'store', 'torpedo', ['torpedo', 'bombs'], box_tail=.32, incl=.060); p.bomb((.29, .88, 1.55), 1.535, .15, 'bombs', 'bombs', pair=True)
    p.meta.update(span=15.0, stand=[((-.05, 2.90), .40), ((1.36, -3.92), .13)], mid=0, tip=(7.4, 3.63, 2.2), cuts=dict(root=ROOT, clip=CLIP, tail=-2.30, y=1.30, z=1.7, ty=2.1, reach=.35), nose=(0, 1.78, 5.6), guns=[(.20, 2.56, 4.05)], exhaust=[(.60, 1.09, 3.1), (-.60, 1.09, 3.1)], eye=(0, 2.90, 1.36), fold=dict(at=(CLIP, 2.3, 1.50), axis=(0, 1, 0), up=PI/2))
RED = hx(0xb02a2a)
class Paint(sk.Paint):
    UP = LOW = hx(0xaeb3b5); COWL = hx(0x22262c); BLADE = hx(0x2a2b2e); TIP = hx(0xb02a2a); SW = dict(cowl=COWL, strut=hx(0x9ca1a3), spat=hx(0xa6aaac), flapin=hx(0x7f8a86)); wear = .8
    frames = (3.9, 3.3, 2.6, 1.85, .84, .0, -.35, -1.2, -1.75, -2.30, -2.9, -3.5); stringers = ((-.42, -4, 4.3), (.05, -4, 4.3), (.40, -4, 4.3)); belts = (3.6, 2.95, 2.2); boxes = ((-1.7, -1.3, -.15, .2), (2.7, 3.2, -.3, .0), (-.2, .4, .5, .7))
    def base(s, k):
        super().base(k)
        if k.chart.startswith(('fin', 'stab')): k.c[:] = RED
    def on_fus(s, k): s.fuselage(k); k.ribs(k.v, np.arange(-.6, .7, .16), k.z < .9, .08, .012); s.soot(k, 3.2, 1.09, .10, 2.2, 0, .05); k.mix(RED, k.edge(k.z+2.35)); sk.hinomaru(k, k.t-(1.42 if not k.right else -1.42), k.y-2.08, .37)
    def on_cowl(s, k): [k.line(k.v-v) for v in (-.7, .5)]
    def on_wingU(s, k): s.surf(k, LW, True, spars=(.13, .62), ail=(4.5, 6.2, AIL), fabric=.32); s.tread(k, .7, 1.1, 1.3, 2.6)
    def on_wingL(s, k): s.surf(k, LW, False, spars=(.13, .62), ail=(4.5, 6.2, AIL), fabric=.32); s.bared(k, .90, 1.48, HINGE); s.bared(k, 1.58, 4.30, HINGE); sk.hinomaru(k, k.x-5.35, k.z-1.95, .56)
    def on_upwU(s, k): s.surf(k, UW, True, spars=(.13, .62), ail=(4.3, 6.8, UAIL), fabric=.32); sk.hinomaru(k, k.x-5.75, k.z-2.25, .68)
    def on_upwL(s, k): s.surf(k, UW, False, spars=(.13, .62), ail=(4.3, 6.8, UAIL), fabric=.32)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 4.3, .36)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.42), (2.6, -3.42)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.42), (2.6, -3.42)])
    def on_fin(s, k): s.fin(k, F, [(2.06, -3.92), (3.92, -3.92)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-3.86 if k.right else 3.86), k.y, .25, 0, 3.12))
TEXT = sk.text_mask('305', squeeze=.8)
