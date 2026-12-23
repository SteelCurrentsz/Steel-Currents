"""Mitsubishi A5M4 "Claude": the first all-metal carrier fighter, in bare metal and a red
tail, her pilot in the open and her wheels in spats. Her span is the true 11.00 m."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.78, 2.445, 1.285, .560, 1.88, 2, 2), (2.4, 2.455, 1.262, .553, 1.87, 2.05, 2.1), (1.9, 2.44, 1.245, .540, 1.85, 2.1, 2.2), (1.5, 2.41, 1.24, .528, 1.83, 2.1, 2.2), (.99, 2.375, 1.245, .512, 1.81, 2.1, 2.2), (.93, 2.665, 1.246, .510, 1.81, 1.62, 2.2), (.6, 2.65, 1.26, .495, 1.80, 1.62, 2.15), (0, 2.545, 1.285, .455, 1.79, 1.7, 2.1), (-.7, 2.41, 1.325, .395, 1.77, 1.8, 2.05), (-1.4, 2.275, 1.37, .325, 1.75, 1.9, 2), (-2.1, 2.145, 1.41, .248, 1.73, 2, 2), (-2.8, 2.01, 1.455, .160, 1.71, 2, 2), (-3.3, 1.90, 1.50, .090, 1.69, 2, 2), (-3.62, 1.80, 1.56, .032, 1.67, 2, 2), (-3.70, 1.70, 1.64, .005, 1.67, 2, 2)])
ZF = 3.42
COWL = Body([(ZF, 2.35, 1.445, .452, 1.90, 2, 2), (ZF-.025, 2.43, 1.365, .532, 1.90, 2, 2), (ZF-.08, 2.49, 1.305, .592, 1.90, 2, 2), (ZF-.18, 2.52, 1.275, .622, 1.90, 2, 2), (ZF-.40, 2.525, 1.272, .626, 1.90, 2, 2), (2.72, 2.49, 1.30, .592, 1.89, 2, 2)])
ROOT, CLIP = .68, 3.10
W = Surf([(.5, 2.76), (2.2, 2.68), (3.9, 2.50)], [(.5, .58), (2.2, .86), (3.9, 1.20)], [(.5, 1.39), (1.5, 1.42), (5.5, 1.96)], [(.5, .155), (3, .13), (5.5, .08)], ROOT, 5.499, CLIP, (3.7, 1.86, 2.05, 1.95), 1.5, .2)
S = Surf([(0, -2.40), (1.0, -2.56)], [(0, -3.58), (1.0, -3.50)], [(0, 1.70), (2, 1.70)], .09, .05, 1.70, None, (.85, -3.08, 2.0, 2.2), 0, 0, 0)
F = Fin([(2.05, -1.95), (2.2, -2.25), (2.55, -2.62), (3.05, -2.90)], [(1.66, -3.74), (2.4, -3.82), (3.05, -3.66)], 1.66, 3.14, (2.55, -3.22, 2.1, 2.2), .085)
HINGE = [(.68, .98), (3.04, 1.16)]; AIL = [(3.16, 1.24), (5.0, 1.52)]
INFO = dict(R=1.40, hoodc=2.4); OWN = dict(fin=(1, 1.7, 3.12))
def build(p):
    p.fuselage(BODY, tail=-1.82, cuts=[(1.04, 1.66, .25, 'top')]); p.cowl(COWL, lip=.88, gills=(12, .12, .020, .12, 1.88), engine=dict(z=3.16, r=.52, n=9, rows=1, y=1.90, hub=.20))
    p.wing(W, body=BODY, fillet=dict(aft=-.50, fore=.06, up=.16, dn=.04, bulge=.35)); p.flap(W, 'brakeR', .84, 3.04, HINGE, 'wingInR', back=.02, ribs=6); p.lights(W, 5.0); p.pitot(W, 4.55, out=.42); p.stab(S); p.fin(F)
    p.pit(BODY, 1.04, 1.66, .25, 1.62, seat=(1.20, 1.90)); p.screen(1.74, 2.42, .24, .26, .20); p.w(tube([(0, 2.60, 1.52), (0, 2.60, 2.30)], .022, 10), 'metal', tag=7) if p.hi else 0
    if p.hi: [p.w(beam((0, 2.42, z), (0, 2.585, z), (0, 0, 1), .03, .015), 'metal', tag=7) for z in (1.86, 2.2)]; [p.h(tube([(.17, 2.43, 2.62), (.17, 2.43, 2.80)], .013, 8), 'metal', tag=7)]
    p.man((0, 2.55, 1.28)); p.mast((0, 2.62, .80), (0, 3.36, .74), .036); p.wire((0, 3.35, .74), (0, 3.10, -3.14))
    for i in (range(3) if p.hi else ()): y = 1.55+.0*i; p.pipe([(.42-.12*i, 1.36-.05*i, 2.86), (.44-.12*i, 1.29-.05*i, 2.70), (.44-.12*i, 1.27-.05*i, 2.50)], .032)
    p.prop((0, 1.90, 3.60), 1.40, 3, chord=.22, root=.22, tip=.55)
    # her legs, fixed: a faired strut and a spat round the wheel, and the tank under her belly
    p.strut((1.28, 1.42, 2.02), (1.28, .74, 2.18), .40, .13, 'spat', 'wingInR'); x = 1.28
    p.loft([(2.78, x, .57, .03, .06, 2), (2.74, x, .575, .085, .13, 2.1), (2.62, x, .58, .13, .20, 2.2), (2.42, x, .575, .152, .245, 2.3), (2.18, x, .575, .150, .24, 2.3), (1.90, x, .585, .115, .185, 2.1), (1.66, x, .60, .065, .11, 2), (1.50, x, .61, .012, .02, 2)], 'spat', 'wingInR', n=16)
    p.wheel((x, .45, 2.40), .295, .075, 'wingInR')
    p.loft([(2.92, 0, 1.03, .02, .02, 2), (2.86, 0, 1.03, .10, .085, 2), (2.66, 0, 1.03, .175, .15, 2), (2.30, 0, 1.035, .215, .185, 2), (1.85, 0, 1.045, .20, .175, 2), (1.40, 0, 1.06, .13, .115, 2), (1.05, 0, 1.075, .02, .02, 2)], 'tank', half=False)
    if p.hi: [p.w(beam((0, 1.10, z), (0, 1.27, z), (1, 0, 0), .16, .05), 'tank') for z in (2.35, 1.75)]
    p.tailwheel((0, 1.42, -2.46), (0, 1.10, -2.76), .095, fixed=True); p.hook((0, 1.33, -1.25), (0, 1.41, -2.25), r=.013)
    p.meta.update(span=11.0, stand=[((.45, 2.40), .295), ((1.10, -2.76), .095)], mid=0, tip=(5.45, 1.98, 1.85), cuts=dict(root=ROOT, clip=CLIP, tail=-1.82, y=1.42, z=1.6, ty=1.75), nose=(0, 1.90, 3.85), guns=[(.17, 2.43, 2.9), (-.17, 2.43, 2.9)], exhaust=[(.44, 1.27, 2.45), (-.44, 1.27, 2.45)], eye=(0, 2.60, 1.34))
RED = hx(0xb02a2a)
class Paint(sk.Paint):
    UP = LOW = hx(0xb0b4b6); COWL = hx(0x1a1d24); BLADE = hx(0x8f9496); TIP = hx(0xb02a2a); TIPW = .12; SW = dict(cowl=COWL, bay=hx(0x4f7f86), spat=hx(0xa6aaac), tank=hx(0xa6aaac), flapin=hx(0x7f8a86)); wear = .7
    frames = (2.35, 1.92, 1.0, .55, .1, -.35, -.85, -1.35, -1.82, -2.35, -2.85); stringers = ((-.22, -3.2, 2.7), (.26, -3.2, 2.7)); belts = (2.1, 1.5, .78, .32, -.1, -.6, -1.1, -1.6, -2.1, -2.6); boxes = ((-1.2, -.85, -.12, .15), (2.0, 2.3, -.2, .1))
    def base(s, k):
        super().base(k)
        if k.chart.startswith(('fin', 'stab')): k.c[:] = RED
    def after(s, k):
        if k.chart == 'fus': k.mix(RED, k.edge(k.z+1.50)*(k.chart == 'fus')); k.c = k.c
    def on_fus(s, k): s.fuselage(k); s.soot(k, 2.55, 1.30, .10, 1.2, 0, .05, amount=.7); s.redtail(k); sk.hinomaru(k, k.t-(.72 if not k.right else -.72), k.y-1.88, .27)
    def redtail(s, k): k.mix(RED, k.edge(k.z+1.45)); s.after = lambda k: None
    def on_cowl(s, k): [k.line(k.v-v, k.z > 2.84) for v in (-.5, .45)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(.95, 5.2, .36), ail=(3.16, 5.0, AIL)); s.tread(k, .62, 1.0, .9, 2.3); sk.hinomaru(k, k.x-4.05, k.z-1.86, .46)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(.95, 5.2, .36), ail=(3.16, 5.0, AIL)); s.bared(k, .84, 3.04, HINGE); sk.hinomaru(k, k.x-4.05, k.z-1.86, .46)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 3.0, .36)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.10), (2, -3.12)], ribs=.32)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.10), (2, -3.12)], ribs=.32)
    def on_fin(s, k): s.fin(k, F, [(1.66, -3.18), (3.14, -3.16)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-3.16 if k.right else 3.16), k.y, .22, 0, 2.55))
TEXT = sk.text_mask('102', squeeze=.8)
