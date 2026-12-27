"""North American P-51D Mustang: the Merlin in her long nose, a clear hood over a cut-down back, the cooler's scoop under
her belly. Off published sizes (11.28 x 9.83 m), a three-view and photographs."""
from heavy import *
import skin as sk
from skin import hx
from kinds.fortress import plates, STAR
R_ = lambda z, t, b, h, m, nu=2.2, nl=2.3: (z, t, b, h, m, nu, nl)
BODY = Body([R_(3.79, 2.195, 1.425, .345, 1.81, 2.1, 2.1), R_(3.68, 2.215, 1.265, .365, 1.80, 2.15, 2.2), R_(3.4, 2.255, 1.165, .385, 1.78), R_(3.0, 2.30, 1.09, .402, 1.76), R_(2.4, 2.345, 1.03, .42, 1.74), R_(1.8, 2.38, 1.01, .432, 1.72, 2.2, 2.6), R_(1.15, 2.405, 1.015, .438, 1.72, 2.2, 2.7), R_(.65, 2.33, 1.03, .438, 1.73, 2.4, 2.7), R_(0, 2.32, 1.06, .435, 1.74, 2.4, 2.6), R_(-.6, 2.355, 1.10, .425, 1.76, 2.3, 2.5), R_(-1.3, 2.425, 1.16, .398, 1.79, 2.1, 2.4), R_(-2.0, 2.395, 1.23, .358, 1.84, 2.05, 2.3), R_(-2.6, 2.378, 1.30, .312, 1.87), R_(-3.2, 2.39, 1.37, .262, 1.90), R_(-3.8, 2.39, 1.46, .20, 1.94), R_(-4.4, 2.37, 1.555, .135, 1.97), R_(-4.92, 2.33, 1.655, .065, 1.99, 2, 2), R_(-5.02, 2.30, 1.70, .02, 2, 2, 2)])
SC = Body([(.50, 1.035, .735, .245, .88, 2.6, 2.6), (.44, 1.05, .70, .262, .88, 2.6, 2.6), (.2, 1.10, .672, .28, .90, 2.6, 2.6), (-.3, 1.30, .665, .30, .95, 2.4, 2.6), (-.9, 1.40, .735, .30, 1.02, 2.4, 2.5), (-1.5, 1.45, .875, .27, 1.13, 2.4, 2.4), (-1.95, 1.45, 1.045, .225, 1.24, 2.4, 2.4)])
ROOT, CLIP = .43, 2.62
W = Surf([(.43, 1.98), (.75, 1.74), (1.35, 1.63), (5.7, 1.30)], [(.43, -.97), (.8, -.90), (5.7, .04)], [(.43, 1.215), (5.7, 1.66)], [(.43, .15), (2.6, .138), (5.7, .115)], ROOT, 5.64, CLIP, (5.28, .80, 2.8, 3.2), 1.2, .15, extra=(.75, 1.35))
S = Surf([(0, -3.42), (.5, -3.53), (2.1, -3.88)], [(0, -4.84), (.5, -4.80), (2.1, -4.52)], [(0, 2.155), (2.1, 2.155)], [(0, .115), (2.1, .095)], .10, 2.0, None, (1.72, -4.25, 2.8, 3.0), 0, 0, 0)
F = Fin([(2.2, -3.55), (2.38, -3.35), (2.46, -3.86), (2.56, -4.05), (2.8, -4.14), (3.4, -4.37), (4, -4.6)], [(1.62, -5.0), (1.72, -5.30), (1.9, -5.45), (2.1, -5.51), (2.4, -5.47), (3.4, -5.23), (4, -5.09)], 1.66, 3.575, (3.32, -4.88, 3.0, 3.4), [(1.66, .07), (2.4, .09), (3.6, .08)])
FLAP = [(.48, -.31), (3.18, -.02)]; AIL = [(3.22, .0), (5.32, .29)]
HOOD = [(.70, 2.695, 2.30, .325), (.4, 2.75, 2.305, .345), (0, 2.77, 2.315, .35), (-.4, 2.735, 2.335, .325), (-.8, 2.63, 2.37, .265), (-1.1, 2.515, 2.40, .18), (-1.26, 2.45, 2.42, .10)]
GX = (1.90, 2.11, 2.33)
INFO = dict(R=1.70, hoodc=2.30, spinline=.02); OWN = dict(fus=(2, -3.1, 1.2), wingU=(0, 2.9, 4.6), wingL=(0, 2.9, 4.6), fin=(1, 2.6, 3.3)); FINE = dict(fus=1.1)
def build(p):
    p.fuselage(BODY, tail=-2.7, cuts=[(-.62, .62, .30, 'top')], nq=40, gap=.2); p.pit(BODY, -.62, .62, .30, 1.52, seat=(-.24, 1.92), stick=True); p.man((0, 2.56, -.06), seg='body', cap='leather')
    p.canopy(HOOD, .70, -1.26, frames=[(.685, .045)], rails=[(.04, .012)], screen=((.17, 2.405, 1.13), (.135, 2.63, .76), .70), aft=None, n=2.2)
    if p.hi: p.w(box((0, 2.42, -.36), (.26, .42, .025), .2), 'gunmetal'); p.w(box((0, 2.42, .60), (.10, .12, .10)), 'gunmetal')
    p.fuselage(SC, chart='scoop', nq=26, gap=.2, cap=False); p.cowl(Body([tuple(r) for r in ((.50, 1.035, .735, .245, .88, 2.6, 2.6), (.44, 1.05, .70, .262, .88, 2.6, 2.6), (.38, 1.06, .688, .268, .88, 2.6, 2.6))]), lip=.90, deep=.5, chart='scoop')
    if p.hi: p.w(box((0, 1.245, -2.0), (.36, .37, .02), .3), None, tag=22); p.w(beam((0, 1.05, -1.92), (0, 1.03, -2.22), (0, 1, 0), .34, .014), 'upper'); p.w(facing(lathe([(.12, 0), (0, 0)], (0, 0, 0), 'z', 20)*[1, .55, 1]+[0, 1.375, 3.74], (0, 0, 1)), None, tag=22); p.w(facing(sheet([[(.17*math.cos(t)*k, 1.345+.075*math.sin(t)*k, 3.80-.02*(k < .9)) for t in np.linspace(0, 2*PI, 25)] for k in (1.12, .92, .84)]), (0, 0, 1)), 'upper'); p.w(facing(fan(A([0, 1.345, 3.775]), [(.145*math.cos(t), 1.345+.064*math.sin(t), 3.775) for t in np.linspace(0, 2*PI, 25)]), (0, 0, 1)), None, tag=22)
    p.stubs(BODY, np.linspace(3.28, 2.42, 6), lambda z: 1.92, w=.055, h=.042, long=.115); p.h(beam((float(BODY.side(3.35, 1.985))+.012, 1.985, 3.36), (float(BODY.side(2.2, 1.985))+.012, 1.985, 2.22), (0, 1, 0), .03, .012), 'upper') if p.hi else 0
    p.wing(W, body=BODY, fillet=dict(aft=-.34, fore=.05, up=.12, dn=.05, bulge=.30)); p.guns(W, GX, lambda x: 'wingInR', out=.13, r=.021); p.lights(W, 5.42); p.stab(S); p.fin(F)
    if p.hi: p.w(tube([(-4.35, float(W.at(4.35, 1.1, -1))+.01, 1.05), (-4.35, float(W.at(4.35, 1.1, -1))-.14, 1.10), (-4.35, float(W.at(4.35, 1.1, -1))-.14, 1.42)], .012, 8), 'metal', 'wingOutL', tag=7)
    p.prop((0, 1.81, 3.99), 1.70, 4, spin=[(.36, -.19), (.36, -.12), (.352, -.02), (.32, .10), (.262, .20), (.175, .28), (.08, .325), (0, .335)], chord=.30, root=.25, tip=.62, square=True, pitch=3.2)
    if p.hi: p.mast((0, 2.36, -2.29), (0, 2.90, -2.31), .035, .012); p.wire((0, 2.70, -.55), (0, 3.44, -4.42))
    p.meta.update(place=(-.78, .60), span=11.28, length=9.83, mid=0, tip=(5.55, 1.65, .8), cuts=dict(root=ROOT, clip=CLIP, tail=-2.7, y=1.25, z=.6, ty=2.15), nose=(0, 1.81, 4.3), exhaust=[], gloss=.70, eye=(0, 2.55, 0))
ALU = hx(0xb3b7b9); CODE = [sk.text_mask(t, squeeze=.86) for t in ('QS', 'M', '415238')]; RD = hx(0xa82c24)
class Paint(sk.Paint):
    UP, LOW = ALU, ALU; BLADE = hx(0x1d1d1f); TIP = hx(0xd0a22a); SPIN = RD; OD = hx(0x3b3e30); SW = dict(gunmetal=hx(0x2a2c2e), upper=ALU*.96, lower=ALU*.96, frame=hx(0x90969a)); wear = .7
    frames = (3.4, 2.75, 2.12, 1.22, .62, -.65, -1.35, -2.0, -2.7, -3.25, -3.75, -4.25, -4.7); stringers = ((-.62, -4.6, 1.4), (-.1, -4.9, 3.7), (.42, -4.9, 3.7)); belts = tuple(np.arange(-4.6, 3.6, .33)); boxes = ((-2.25, -1.75, -.18, .22), (1.35, 1.95, .0, .34))
    def on_fus(s, k):
        plates(k, k.z, k.v, s.frames, (-.62, -.1, .42), .06); s.fuselage(k); k.mix(s.OD, k.edge(np.maximum(np.abs(k.x)-.29, .70-k.z), .015)*(k.y > 2.0)); k.mix(RD, k.edge(3.44-k.z, .008)); g = 1 if not k.right else -1
        sk.star(k, k.t-2.28*g, k.y-1.86, .30, bars=True, **STAR); k.mix(sk.SOOT, sk.stamp(CODE[0], k.t-1.40*g, k.y, .43, 0, 1.90)); k.mix(sk.SOOT, sk.stamp(CODE[1], k.t-3.08*g, k.y, .40, 0, 1.89)); s.soot(k, 2.4, 1.90, .10, 2.6, .05, .06, amount=.9)
    def on_scoop(s, k): k.c[:] = ALU; plates(k, k.z, k.v, (.2, -.6, -1.3), (0,), .05); [k.seam(k.z-z, k.v) for z in (.2, -.6, -1.3)]
    def pl(s, k): x = np.clip(k.x, ROOT, 5.6); plates(k, k.x, (W.le(x)-k.z)/np.maximum(W.ch(x), .1), np.arange(.9, 5.6, .85), (.15, .38, .62), .05)
    def on_wingU(s, k): s.pl(k); s.surf(k, W, True, ribs=np.arange(.6, 5.6, .30), ail=(3.22, 5.32, AIL), flap=(.48, 3.18, FLAP)); [k.box(k.x, k.z, 1.72, 2.56, .30, 1.12)]; s.tread(k, .46, .8, -.2, 1.0); (sk.star(k, k.x-3.75, k.z-.62, .48, bars=True, **STAR) if not k.right else 0); k.streak += .5*np.exp(-((k.x-.62)/.16)**2)*np.clip((1.2-k.z), 0, 1)
    def on_wingL(s, k): s.pl(k); s.surf(k, W, False, ribs=np.arange(.6, 5.6, .30), ail=(3.22, 5.32, AIL), flap=(.48, 3.18, FLAP)); (sk.star(k, k.x-3.75, k.z-.62, .48, bars=True, **STAR) if k.right else 0); d = np.hypot(k.x-.62, k.z-1.12)-.34; k.line(np.minimum(d, np.maximum(np.abs(k.z-1.22)-.13, np.abs(k.x-1.35)-.85)))
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.42), (2, -4.42)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.42), (2, -4.42)])
    def on_fin(s, k): s.fin(k, F, [(1.66, -4.89), (3.28, -4.89), (3.29, -4.77), (3.46, -4.77), (3.47, -6)]); g = 1 if not k.right else -1; k.mix(RD, k.edge(4.90+k.z+0*k.y, .008)); k.mix(sk.SOOT, sk.stamp(CODE[2], k.t-(4.60)*g, k.y, .17, 0, 2.93))
