"""Grumman F6F-5 Hellcat with the night fighter's mixed battery: a 20 mm and two .50s a side. The
great egg of her cowl, her pilot high on her hump, wheels that turn flat as they fold aft and
panels that fold back along her."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.88, 2.815, 1.045, .760, 1.96, 2, 2.05), (2.80, 2.845, 1.02, .775, 1.96, 2, 2.05), (2.4, 2.885, 1.00, .778, 1.95, 2, 2.1), (1.9, 2.93, .995, .775, 1.94, 1.98, 2.15), (1.45, 2.955, .995, .768, 1.94, 1.95, 2.2), (1.0, 2.955, 1.002, .752, 1.94, 1.95, 2.2), (.47, 2.95, 1.015, .726, 1.94, 1.95, 2.15), (.40, 3.305, 1.017, .722, 1.94, 1.62, 2.15), (0, 3.215, 1.032, .700, 1.94, 1.65, 2.1), (-.6, 3.075, 1.068, .650, 1.94, 1.72, 2.05), (-1.3, 2.91, 1.120, .580, 1.945, 1.8, 2), (-2.0, 2.745, 1.185, .505, 1.95, 1.88, 2), (-2.6, 2.605, 1.24, .438, 1.955, 1.95, 2), (-3.2, 2.475, 1.305, .365, 1.96, 2, 2), (-3.8, 2.365, 1.378, .285, 1.95, 2, 2), (-4.4, 2.24, 1.45, .195, 1.93, 2, 2), (-4.8, 2.12, 1.51, .115, 1.86, 2, 2), (-5.0, 2.0, 1.575, .045, 1.80, 2, 2), (-5.04, 1.85, 1.72, .006, 1.785, 2, 2)])
ZF = 3.99
COWL = Body([(ZF, 2.50, 1.30, .530, 1.92, 2, 2.1), (ZF-.03, 2.585, 1.225, .612, 1.92, 2, 2.1), (ZF-.10, 2.665, 1.165, .682, 1.92, 2, 2.1), (ZF-.24, 2.725, 1.115, .738, 1.925, 2, 2.1), (ZF-.48, 2.768, 1.070, .775, 1.935, 2, 2.05), (3.15, 2.808, 1.035, .790, 1.945, 2, 2.05), (2.80, 2.852, 1.012, .788, 1.955, 2, 2.05)])
ROOT, CLIP = 1.02, 2.20
W = Surf([(.6, 2.41), (2.2, 2.265), (6.25, 1.925)], [(.6, -.66), (2.2, -.385), (6.25, .30)], [(.6, 1.555), (2.15, 1.565), (6.53, 2.125)], [(.6, .160), (2.2, .148), (6.53, .095)], ROOT, 6.529, CLIP, (6.32, 1.15, 3.4, 3.4), 2.0, .25)
S = Surf([(0, -3.55), (2.4, -4.21)], [(0, -5.27), (2.4, -5.25)], [(0, 2.125), (3, 2.125)], .095, .10, 2.885, None, (2.35, -4.80, 2.6, 2.6), 0, 0, 0)
F = Fin([(2.42, -3.30), (2.62, -3.52), (2.95, -3.72), (3.55, -4.02)], [(1.86, -5.12), (2.6, -5.02), (3.55, -4.90)], 1.86, 3.765, (3.45, -4.46, 2.6, 2.6), .095)
HINGE = [(1.02, .12), (2.2, .30), (4.2, .56)]; AIL = [(4.30, .42), (6.12, .72)]
HOOD = [(1.02, 3.345, 2.745, .345), (.80, 3.370, 2.740, .360), (.55, 3.360, 2.740, .362), (.41, 3.335, 2.745, .355)]
INFO = dict(R=1.98, crew=[(.72, 3.12)], hoodc=2.745); OWN = dict(fus=(2, -3.4, -.6), wingU=(0, 4.0, 6.2), wingL=(0, 4.0, 6.2), fin=(1, 2.7, 3.7))
def build(p):
    p.fuselage(BODY, tail=-2.60); p.cowl(COWL, lip=.88, gills=(7, .15, .030, .42, 1.25), engine=dict(z=3.64, r=.60, n=9, rows=2, y=1.96, hub=.22))
    if p.hi:       # the shelf across the foot of her mouth, and the three ducts under it
        p.w(box((0, 1.405, 3.86), (.98, .020, .26)), 'cowl'); [p.w(box((x, 1.33, 3.86), (.020, .15, .22)), 'cowl') for x in (-.20, .20)]
    p.wing(W, body=BODY, fillet=dict(aft=-.02, fore=.06, up=.16, dn=.06, bulge=.35)); p.flap(W, 'brakeR', 1.10, 2.16, HINGE, 'wingInR', back=.02, ribs=4, open=-.95); p.flap(W, 'brakeOR', 2.25, 4.22, HINGE, 'wingOutR', back=.02, ribs=6, open=-.95); p.hinges(W, (4.7, 5.8), AIL, lambda x: 'wingOutR', 'lower')
    p.guns(W, (2.40,), lambda x: 'wingOutR', out=.36, r=.026); p.guns(W, (2.60, 2.80), lambda x: 'wingOutR', out=.09, r=.022); p.lights(W, 6.22); p.pitot(W, 5.85, out=.40); p.stab(S); p.fin(F)
    if p.hi: x = 2.40; z = float(W.le(x)); y = float(W.at(x, z-.004, 1))-.008; p.h(tube([(x, y, z-.08), (x, y, z+.10), (x, y, z+.12)], [.052, .046, .030], 14), 'upper', 'wingOutR')
    p.canopy(HOOD, 1.02, .41, frames=[(1.00, .045), (.72, .020), (.435, .045)], rails=[(.12, .012)], screen=((.155, 2.965, 1.47), (.135, 3.255, 1.16), .60), aft=None); p.w(box((0, 3.05, .43), (.52, .44, .03)), None, tag=22) if p.hi else 0
    p.mast((0, 3.10, -.18), (0, 3.66, -.20), .035); p.wire((0, 3.65, -.20), (0, 3.86, -4.26)); p.mast((0, 3.70, -4.22), (0, 3.90, -4.30), .03); p.mast((0, 1.04, -.95), (0, .72, -1.02), .022, .010)
    # exhausts grouped low on her flanks and under her belly
    [p.pipe([(x-.05, y+.02, 2.95), (x, y, 2.80), (x+.035, y-.01, 2.64), (x+.045, y-.015, 2.50+dz)], .052) for x, y, dz in ((.70, 1.43, 0), (.755, 1.55, .03), (.785, 1.68, .06))]; [p.pipe([(x, y+.08, 2.92), (x, y, 2.78), (x, y-.04, 2.62), (x, y-.05, 2.48)], .052) for x, y in ((.20, 1.02), (.33, 1.05))]
    p.prop((0, 1.98, 4.22), 1.98, 3, chord=.33, root=.28, tip=.5, dirn=1); p.w(lathe([(0, .20), (.090, .20), (.105, .24), (.105, .36), (.085, .42), (.04, .455), (0, .46)], (0, 1.98, 4.22), 'z', 18), 'hub', 'prop', 45, 7)
    p.leg((1.56, 1.40, 1.86), (1.68, .07, 2.10), .405, .10, 2*PI/3, (1, 1, 1), door=dict(x=-.13, w=.17, R=.0, top=1.22, foot=.50, side=-1), wing=W, well=dict(w=.17), braces=[((1.50, 1.36, 1.30), .42, .026)], rk=.062)
    p.tailwheel((0, 1.55, -3.92), (0, 1.08, -4.16), .14, up=-1.4); p.hook((0, 1.42, -4.05), (0, 1.60, -5.00), r=.017)
    p.meta.update(span=13.06, stand=[((.07, 2.10), .405), ((1.08, -4.16), .14)], mid=-.58, tip=(6.48, 2.14, 1.2), cuts=dict(root=ROOT, clip=CLIP, tail=-2.60, y=1.56, z=1.1, ty=1.95), nose=(0, 1.98, 4.68), exhaust=[(.80, 1.50, 2.44), (-.80, 1.50, 2.44)], eye=(0, 3.14, .74), fold=dict(at=(CLIP, 1.79, 1.72), axis=(1, 1, -1), up=2*PI/3))
STAR = dict(blue=hx(0x1f2d49), bars=True)
class Paint(sk.Paint):
    UP, MID, LOW = hx(0x2d3f55), hx(0x5d7185), hx(0xc4c6c1); BLADE = hx(0x1f1f21); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=hx(0x35475c), bay=hx(0x9aa08a), hub=hx(0x8b8e90), flapin=hx(0x7a8250), doorin=hx(0xc4c6c1))
    frames = (2.35, 1.85, 1.0, .41, -.20, -.55, -.90, -1.25, -1.60, -1.95, -2.30, -2.60, -3.05, -3.40, -3.80, -4.2, -4.6); stringers = ((-.62, -.55, 2.7), (.10, .4, 2.7), (.62, -.3, 2.7)); belts = (2.6, 2.1, 1.4, .7, .1, -.38, -.72, -1.08, -1.42, -1.78, -2.12, -2.45, -2.82, -3.22, -3.6, -4.0, -4.4)
    boxes = ((1.95, 2.16, -.95, -.74), (-.16, -.05, -1.15, -.95), (.55, 1.45, .62, .80), (-.90, -.72, .52, .62))
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('fus', 'cowl'): hi = np.interp(k.z, [-5.1, -3, 0, 4], [2.10, 2.22, 2.46, 2.42])+.03*np.sin(k.z*3.1); lo = np.interp(k.z, [-5.1, -3, 0, 4], [1.62, 1.50, 1.30, 1.42])+.03*np.sin(k.z*2.3); k.c[:] = s.LOW; k.mix(s.MID, k.edge(lo-k.y, .16)); k.mix(s.UP, k.edge(hi-k.y, .16))
        elif c == 'fin': k.c[:] = s.MID; k.mix(s.UP, k.edge(-3.62-k.z, .5)*.0)
        elif c == 'wingU': k.mix(s.UP*.86, k.edge(.30-(W.le(np.clip(k.x, 0, 6.5))-k.z), .10)*0)
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.44, 1.50, .13, 2.2, .0, .06, amount=1.15); g = 1 if not k.right else -1; sk.star(k, k.t-1.52*g, k.y-1.98, .315, **STAR); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-2.62*g, k.y, .36, 0, 1.98))
        d = np.maximum(np.abs(k.z-.17)-.20+.5*np.clip(k.y-2.95, 0, 1), np.abs(k.y-2.90)-.17); k.mix(hx(0x24323a), k.edge(d)*0)
        for z, y in ((1.80, 1.13), (1.30, 1.15), (-3.15, 2.18), (-3.52, 1.92), (-3.52, 1.72)): k.line(np.hypot(k.z-z, k.y-y)-.055)
    def on_cowl(s, k): k.seam(k.z-3.73, k.v); [k.line(k.v-v, k.z > 2.8) for v in (-.98, 0., 1.05)]; k.line(k.z-3.02, np.abs(k.v+.5) < .5); s.soot(k, 2.95, 1.5, .1, .5, 0, 0)
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(1.2, 6.3, .38), ail=(4.30, 6.12, AIL)); s.tread(k, .85, 1.45, .0, 2.0); k.box(k.x, k.z, 2.28, 2.95, .75, 1.45); k.box(k.x, k.z, 2.98, 3.30, .8, 1.45)
        if not k.right: sk.star(k, k.x-5.05, k.z-1.28, .46, **STAR)
    def on_wingL(s, k):
        s.surf(k, W, False, ribs=np.arange(1.2, 6.3, .38), ail=(4.30, 6.12, AIL)); s.bared(k, 1.10, 2.16, HINGE); s.bared(k, 2.25, 4.22, HINGE); [k.box(k.x, k.z, x-.03, x+.03, 1.1, 1.3) for x in (2.40, 2.60, 2.80)]
        if k.right: sk.star(k, k.x-5.05, k.z-1.28, .46, **STAR)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.2, 4.2, .34)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.66), (3, -4.66)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.66), (3, -4.66)])
    def on_fin(s, k): s.fin(k, F, [(1.86, -4.58), (3.8, -4.58)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-4.22 if k.right else 4.22), k.y, .26, 0, 3.25))
TEXT = sk.text_mask('27', squeeze=.95)
