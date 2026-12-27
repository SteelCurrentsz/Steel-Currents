"""Messerschmitt Bf 109T-2, the Graf Zeppelin's fighter: an Emil with a longer wing, her hood a box
of flat panes, coolers under her chin and her wings, and struts to her tailplane."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.27, 1.935, 1.385, .285, 1.66, 2, 2), (3.12, 2.02, 1.30, .335, 1.66, 2, 2.05), (2.9, 2.10, 1.225, .372, 1.66, 2, 2.1), (2.6, 2.155, 1.175, .408, 1.67, 2.05, 2.2), (2.2, 2.205, 1.155, .430, 1.69, 2.1, 2.3), (1.7, 2.252, 1.160, .440, 1.72, 2.15, 2.35), (1.2, 2.290, 1.168, .442, 1.75, 2.2, 2.35), (.92, 2.300, 1.170, .440, 1.77, 2.2, 2.35), (.3, 2.285, 1.172, .432, 1.79, 2.15, 2.3), (-.15, 2.28, 1.185, .422, 1.80, 2.1, 2.25), (-.47, 2.30, 1.205, .412, 1.81, 2.1, 2.2), (-.52, 2.512, 1.21, .410, 1.81, 1.85, 2.2), (-1.0, 2.492, 1.265, .380, 1.83, 1.9, 2.1), (-1.6, 2.462, 1.345, .335, 1.87, 1.95, 2.05), (-2.2, 2.428, 1.430, .285, 1.91, 2, 2), (-2.8, 2.390, 1.520, .228, 1.95, 2, 2), (-3.4, 2.345, 1.620, .165, 1.99, 2, 2), (-3.9, 2.29, 1.715, .108, 2.02, 2, 2), (-4.3, 2.22, 1.800, .058, 2.02, 2, 2), (-4.55, 2.13, 1.88, .012, 2.02, 2, 2)])
ROOT, CLIP = .60, 2.40
W = Surf([(.4, 1.835), (4.0, 1.61), (5.3, 1.505)], [(.4, -.455), (3.15, .045), (5.3, .425)], [(.4, 1.375), (5.54, 1.870)], [(.4, .148), (5.54, .105)], ROOT, 5.539, CLIP, (5.30, .95, 3.4, 3.4), 1.7, .28)
S = Surf([(0, -3.98), (1.35, -4.12)], [(0, -4.98), (1.35, -4.92)], [(0, 2.475), (1.6, 2.475)], .085, .03, 1.50, None, (1.26, -4.52, 2.6, 2.6), 0, 0, 0)
F = Fin([(2.28, -3.52), (2.6, -3.80), (3.0, -4.08)], [(1.84, -4.95), (2.05, -5.14), (2.4, -5.09), (3.0, -4.90)], 1.86, 3.205, (2.68, -4.44, 2.0, 2.0), .085)
HINGE = [(.60, .10), (3.12, .38)]; AIL = [(3.18, .42), (5.22, .66)]
HOOD = [(.70, 2.515, 2.115, .275), (.5, 2.535, 2.115, .285), (-.13, 2.535, 2.115, .290), (-.30, 2.528, 2.15, .283), (-.50, 2.515, 2.26, .262)]
INFO = dict(R=1.55, crew=[(.22, 2.38)], hoodc=2.115, spinline=.03); OWN = dict(fus=(2, -3.5, -.55), wingU=(0, .5, 5.6), stabU=(0, .02, 1.6), fin=(1, 2.45, 3.1)); FINE = dict(fus=1.15)
def build(p):
    p.fuselage(BODY, tail=-2.35); p.wing(W, body=BODY, fillet=dict(aft=-.42, fore=.03, up=.12, dn=.04, bulge=.30)); p.flap(W, 'brakeR', .68, 2.35, HINGE, 'wingInR', back=.02, ribs=5); p.flap(W, 'brakeOR', 2.45, 3.10, HINGE, 'wingOutR', back=.02, ribs=2); p.hinges(W, (3.6, 4.7), AIL, lambda x: 'wingOutR', 'lower', r=.022, long=.17)
    p.canopy(HOOD, .70, -.50, frames=[(.685, .040), (.30, .020), (-.12, .045), (-.485, .030)], rails=[(.13, .012), (.80, .014)], screen=((.150, 2.300, .955), (.140, 2.490, .735), .80), aft=None, n=3.6); p.w(box((0, 2.36, -.46), (.42, .28, .03)), None, tag=22) if p.hi else 0
    if p.hi: p.h(beam((.05, 2.10, -.16), (.15, 2.50, -.02), (0, 0, 1), .05, .02), 'upper', tag=0)
    p.guns(W, (2.35,), lambda x: 'wingInR', out=.30, r=.020); p.lights(W, 5.32); p.pitot(W, 4.75, out=.42); p.stab(S); p.fin(F)
    if p.hi: p.h(tube([(.115, 2.115, 2.15), (.115, 2.130, 2.55), (.115, 2.128, 2.70)], .017, 8), 'metal', tag=7)
    p.meta['guns'] += [[.115, 2.13, 2.74], [-.115, 2.13, 2.74]]
    p.strut((.14, 1.86, -4.00), (.82, 2.445, -4.34), .085, .034, 'lower', 'tail')
    p.mast((0, 2.50, -.44), (0, 2.98, -.46), .034); p.wire((0, 2.97, -.46), (0, 3.16, -4.15)); p.wire((0, 3.06, -2.6), (0, 2.42, -2.15))
    # exhausts, the blower's intake to port, and her coolers
    p.stubs(BODY, np.linspace(2.72, 1.92, 6), lambda z: 1.52, w=.050, h=.034, long=.13); p.h(beam((.415, 1.585, 2.80), (.468, 1.585, 1.75), (0, 1, 0), .06, .008), 'upper') if p.hi else 0
    p.loft([(2.05, -.49, 1.76, .085, .085, 2.3), (1.9, -.505, 1.76, .100, .095, 2.3), (1.65, -.47, 1.77, .07, .08, 2.3), (1.45, -.435, 1.78, .012, .02, 2.3)], 'upper', half=False, mouth=.012)
    p.loft([(2.62, 0, 1.165, .165, .055, 3.2), (2.45, 0, 1.150, .185, .080, 3.2), (2.1, 0, 1.150, .185, .080, 3.2), (1.82, 0, 1.160, .16, .055, 3.2)], 'lower', half=False, mouth=.013, exit=.011)
    x = 1.28; y = float(W.at(x, .5, -1)); p.loft([(.92, x, y+.005, .33, .055, 5), (.78, x, y-.010, .34, .082, 5), (.42, x, y-.010, .34, .085, 5), (.16, x, y+.005, .33, .060, 5)], 'lower', 'wingInR', mouth=.014, exit=.012)
    p.prop((0, 1.66, 3.34), 1.55, 3, spin=[(.285, -.055), (.290, -.02), (.285, .05), (.262, .12), (.215, .195), (.140, .255), (.060, .285), (0, .290)], chord=.255, root=.24, tip=.55, pitch=2.5)
    # her legs, hung from the sides of her body, that fold outwards
    hip, wh = A([.46, 1.32, 1.52]), A([.955, .375, 1.72]); ax, up = swung(hip, wh, (1.50, 1.43, 1.30)); p.leg(hip, wh, .305, .075, up, ax, wing=W, well=dict(w=.11), lx=.90, rk=.046)
    a, b = hip+(wh-hip)*.10+[.075, .04, 0], hip+(wh-hip)*.80+[.050, .03, 0]; n = unit(A([.886, .463, 0])); p.h(beam(a, b, n, .24, .010), 'lower', 'gearR'); p.h(facing(fan(b+[.005, 0, .02], [b+[.0, .02, .02]+A([.45*.21*math.sin(t)*0+.09*(1-math.cos(t))*0+(-.0), 0, 0])+unit(wh-hip)*.17*math.sin(t)+A([0, 0, .12])*math.cos(t) for t in np.linspace(0, PI, 11)]), n), 'lower', 'gearR') if p.hi else 0
    p.tailwheel((0, 1.86, -3.98), (0, 1.58, -4.18), .145, fixed=True); p.hook((0, 1.52, -2.85), (0, 1.66, -3.60), r=.016)
    p.meta.update(span=11.08, stand=[((.375, 1.72), .305), ((1.58, -4.18), .145)], mid=-.55, tip=(5.50, 1.88, .95), cuts=dict(root=ROOT, clip=CLIP, tail=-2.35, y=1.42, z=.9, ty=1.92), nose=(0, 1.66, 3.62), exhaust=[(.47, 1.52, z) for z in (2.5, 1.85)]+[(-.47, 1.52, z) for z in (2.5, 1.85)], eye=(0, 2.40, .26), fold=dict(at=(CLIP, 1.70, .95), axis=(0, 0, 1), up=2.08))
LINES = ((1, .55, -1.0), (1, -.75, 1.5), (-.6, 1, 1.9), (.35, 1, -.45), (1, .9, 3.6), (1, -1.1, -3.7), (-.8, 1, -3.4))
class Paint(sk.Paint):
    UP, UP2, LOW = hx(0x3d4838), hx(0x535f45), hx(0x8fa3ab); BLADE = hx(0x2c3429); TIP = None; SPIN = hx(0x3d4838); wear = .85; SW = dict(cowl=UP, hub=hx(0x4b5046), bay=hx(0x7c8472), flapin=hx(0x7c8472), leg=hx(0x7c8472))
    frames = (2.42, 1.75, 1.42, .92, .10, -.52, -1.04, -1.55, -2.04, -2.35, -2.56, -3.06, -3.50, -3.88); stringers = ((-.52, -3.5, .9), (-.30, -3.9, 1.7), (.0, -3.9, 1.7), (.30, -2.9, 1.7)); belts = (1.6, 1.15, .5, -.25, -.78, -1.3, -1.8, -2.2, -2.46, -2.8, -3.28, -3.7); boxes = ((-2.50, -2.10, -.13, .20), (.90, 1.05, -.45, -.36), (-.35, -.25, -.05, .05))
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('wingU', 'stabU', 'fus', 'fin', 'dorsal'):
            q = k.c.copy(); sk.splinter(k, s.UP2, LINES)
            if c == 'fus': top = np.clip(.5-(s.line_y(k.z)-k.y)/.012, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
            if c == 'fin': k.c[:] = s.LOW; k.mix(s.UP, k.edge(2.38-k.y, .10)*0)
    def line_y(s, z): return np.interp(z, [-4.5, -3, 0, 1, 3.3], [2.16, 2.18, 2.06, 2.02, 1.94])
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 1.9, 1.50, .05, 1.6, -.01, .05, amount=1.2); g = 1 if not k.right else -1; m = np.clip(fbm_(k)-.50, 0, 1)*3.0; k.mix(s.UP, np.clip(m, 0, .55)*(k.y < s.line_y(k.z))*(k.y > 1.62)*(k.z < 1.7)*.8)
        sk.balken(k, k.t-1.72*g, k.y-1.90, .30); k.mix(sk.SOOT*1.1, sk.stamp(CODE[0], k.t-1.16*g, k.y, .30, 0, 1.88)); k.mix(sk.SOOT*1.1, sk.stamp(CODE[1], k.t-2.28*g, k.y, .30, 0, 1.94)); k.mix(sk.SOOT*1.4, k.edge(np.maximum(np.abs(k.y-1.52)-.062, np.maximum(k.z-2.82, 1.74-k.z)))*.85)
        d = np.maximum(np.abs(np.abs(k.x)-.115)-.040, np.maximum(k.z-2.95, 2.05-k.z)); k.mix(sk.SOOT*1.2, k.edge(d)*(k.y > 1.98)); [k.line(k.z-2.42, k.y > 1.55)]
        d = np.maximum(np.abs(k.z-3.0)-.19, np.abs(k.y-1.44-.04*(k.z-3))-.030); k.line(d, k.z > 2.4)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(.95, 5.3, .32), ail=(3.18, 5.22, AIL)); s.tread(k, .50, .90, .0, 1.5); slot(k); [k.box(k.x, k.z, 2.12, 2.72, .32, .95)]; sk.balken(k, k.x-4.15, k.z-1.0, .36)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(.95, 5.3, .32), ail=(3.18, 5.22, AIL)); slot(k); s.bared(k, .68, 2.35, HINGE); s.bared(k, 2.45, 3.10, HINGE); sk.balken(k, k.x-4.15, k.z-1.0, .42)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(.8, 3.1, .30)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.56), (3, -4.56)], ribs=.28)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.56), (3, -4.56)], ribs=.28)
    def on_fin(s, k): s.fin(k, F, [(1.8, -4.50), (3.3, -4.50)], ribs=.25)
def slot(k): d = np.maximum(3.0-k.x, k.x-5.2); q = W.le(np.clip(k.x, .6, 5.5))-.26-k.z; k.line(q, d < 0, .007); k.line(k.x-3.0, q < 0, .006)
fbm_ = lambda k: sk.fbm(k.p, 2.6, 17, 2)
CODE = sk.text_mask('TK', squeeze=.80), sk.text_mask('HM', squeeze=.80)
