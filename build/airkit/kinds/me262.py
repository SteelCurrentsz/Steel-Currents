"""Messerschmitt Me 262 A-1a: a shark's three-cornered body, a Jumo under each wing, four thirty-millimetre in her nose. Off
Messerschmitt's published sizes (12.65 x 10.60 m), the works' general arrangement and photographs."""
from heavy import *
import jets, skin as sk, german
from skin import hx
from german import GermanPaint
class HeavyJet(Heavy, jets.Jet): pass
PLANE = HeavyJet
R_ = lambda z, t, b, h, m, nu=1.62, nl=3.0: (z, t, b, h, m, nu, nl)
BODY = Body([R_(5.24, 1.06, 1.0, .02, 1.03, 2, 2), R_(5.16, 1.15, .925, .10, 1.02, 2, 2), R_(5.0, 1.225, .83, .20, 1.0, 2, 2.1), R_(4.72, 1.31, .72, .325, .97, 1.95, 2.2), R_(4.3, 1.405, .625, .47, .94, 1.85, 2.4), R_(3.7, 1.52, .545, .64, .90, 1.75, 2.7), R_(3.2, 1.585, .505, .75, .87, 1.68, 2.9), R_(2.8, 1.635, .48, .815, .84), R_(2.1, 1.688, .455, .855, .81), R_(1.55, 1.69, .445, .865, .80), R_(1.0, 1.63, .445, .865, .80), R_(.2, 1.62, .445, .855, .80), R_(-.7, 1.605, .45, .80, .82), R_(-1.4, 1.545, .50, .68, .86, 1.7, 2.7), R_(-2.3, 1.462, .59, .51, .92, 1.8, 2.4), R_(-3.0, 1.39, .665, .385, .97, 1.9, 2.2), R_(-3.7, 1.325, .735, .275, 1.0, 2, 2.1), R_(-4.4, 1.27, .805, .18, 1.02, 2, 2), R_(-4.95, 1.21, .865, .10, 1.03, 2, 2), R_(-5.25, 1.14, .95, .03, 1.05, 2, 2)])
NX, NY = 2.29, .245
def N_(z, r, t=None, b=None): return (z, NY+(t or r), NY-(b or r), r, NY, 2.1, 2.2)
C = Body([N_(3.10, .262, .262, .265), N_(3.05, .285, .285, .29), N_(2.92, .325, .33, .325), N_(2.66, .39, .40, .395)]); N = Body([N_(2.67, .39, .40, .395), N_(2.3, .45, .45, .425), N_(1.7, .472, .47, .435), N_(.6, .472, .47, .435), N_(-.1, .455, .455, .43), N_(-.5, .385, .40, .37), N_(-.84, .285, .285, .285)])
ROOT, CLIP = .84, 2.86
W = Surf([(.84, 2.28), (1.8, 1.92), (2.9, 1.51), (6.4, .28)], [(.84, -.36), (1.8, -.215), (2.7, -.13), (4.9, -.36), (6.4, -.54)], [(.84, .72), (6.4, 1.03)], [(.84, .115), (6.4, .09)], ROOT, 6.325, CLIP, (6.02, -.02, 2.6, 3.0), .6, .25, extra=(1.8, 2.7))
S = Surf([(0, -3.55), (.6, -3.84), (1.72, -4.38), (2, -4.51)], [(0, -5.17), (.6, -5.14), (2, -5.07)], [(0, 1.72), (2, 1.72)], [(0, .10), (2, .09)], .05, 1.90, None, (1.66, -4.80, 2.6, 2.8), 0, 0, 0)
F = Fin([(1.3, -2.85), (1.42, -2.96), (2.9, -4.44), (3.2, -4.74)], [(1.12, -5.30), (2.7, -5.06), (3.2, -4.98)], 1.14, 2.97, (2.66, -4.78, 2.1, 2.1), [(1.1, .055), (1.7, .085), (3, .085)])
FLAP = [(.9, .02), (3.86, .06)]; AIL = [(3.9, .03), (6.0, -.30)]
HOOD = [(1.30, 1.97, 1.58, .335), (1.0, 2.018, 1.575, .355), (.7, 2.01, 1.575, .355), (.4, 1.955, 1.58, .34), (0, 1.86, 1.585, .30), (-.35, 1.745, 1.59, .215), (-.68, 1.63, 1.60, .10)]
INFO = dict(hoodc=1.57); OWN = dict(fus=(2, -2.9, 4.0), wingU=(0, 3.4, 5.4), wingL=(0, 3.4, 5.4), fin=(1, 1.9, 2.5))
def build(p, u4=False):
    p.fuselage(BODY, tail=-1.75, cuts=[(.18, 1.36, .30, 'top')], nq=44, gap=.22); p.pit(BODY, .18, 1.36, .30, .82, seat=(.56, 1.15)); p.man((0, 1.80, .70), seg='body')
    p.canopy(HOOD, 1.30, -.68, frames=[(1.285, .05), (.43, .055), (.36, .03), (-.14, .03)], rails=[(.05, .014), (.985, .012, -.14, .36)], screen=((.15, 1.70, 1.73), (.125, 1.92, 1.38), .70), aft=None, n=2.3)
    p.wing(W, body=BODY, fillet=dict(aft=-.30, fore=.10, up=.14, dn=.10, bulge=.30)); p.stab(S); p.fin(F); p.lights(W, 6.12); p.hinges(W, (4.4, 5.5), AIL, lambda x: 'wingOutR', 'lower', r=.02, long=.16)
    def draw():
        p.cowl(C, lip=.90, deep=.75, seg='wingInR', nq=32); p.fuselage(N, chart='nac', seg='wingInR', cap=False, gap=.24, nq=34); c = (0, NY, 2.52); p.w(lathe([(0, .30), (.05, .285), (.10, .22), (.135, .10), (.15, -.12), (0, -.12)], c, 'z', 24 if p.hi else 8), 'upper', 'wingInR', 60)
        if p.hi: p.fan((0, NY, 2.42), .262, 22, .45, 'wingInR', False)
        q = lambda P: facing(lathe(P, (0, NY, -.84), 'z', 32 if p.hi else 10), (0, 0, -1)); p.w(q([(.285, .0), (.268, -.012), (.255, .02), (.235, .5), (0, .5)]), 'burner', 'wingInR', 35, 3); p.w(facing(lathe([(.20, .42), (.185, .16), (.11, -.02), (0, -.125)], (0, NY, -.84), 'z', 26 if p.hi else 8), lambda m: (m-A([0, NY, -.5]))*[1, 1, -.2]+[0, 0, -.1]), 'nozzle', 'wingInR', 60, 3)
    p.beside(NX, draw)
    if p.hi:
        p.w(tube([(0, 1.53, -1.66), (0, 1.80, -1.67)], .012, 6), 'metal'); p.w(tube([(.075*math.sin(t), 1.72+.075*math.cos(t), -1.67) for t in np.linspace(0, 2*PI, 17)], .008, 5, False), 'metal')
        p.wire((0, 1.90, .22), (0, 2.90, -4.42)); p.w(tube([(0, .53, -1.5), (0, .33, -1.52)], [.012, .006], 6), 'metal'); p.pitot(W, 5.9, out=.45)
        p.h(box((float(BODY.side(2.95, 1.2))-.01, 1.20, 2.95), (.03, .06, .18), .3), 'upper')
    if u4: p.w(tube([(0, 1.0, 4.95), (0, 1.0, 5.4), (0, 1.0, 5.42), (0, 1.0, 6.02), (0, 1.0, 6.03), (0, 1.0, 6.22)], [.095, .085, .052, .042, .066, .066], 18, True), 'metal', 'body', 40, 7); p.w(facing(lathe([(.045, 0), (0, 0)], (0, 1.0, 6.224), 'z', 14), (0, 0, 1)), None, tag=22); p.w(lathe([(.16, -.16), (.15, .0), (.115, .10), (.085, .13)], (0, 1.0, 5.02), 'z', 24), 'upper', 'body', 60)
    p.meta.update(place=(.12, .05), span=12.65, length=12.6 if u4 else 10.6, mid=0, tip=(6.25, 1.03, .0), cuts=dict(root=ROOT, clip=CLIP, tail=-1.75, y=.72, z=.7, ty=1.2), nose=(0, 1.0, 6.22 if u4 else 5.24), exhaust=[], eye=(0, 1.8, .7))
NUM = sk.text_mask('8', squeeze=.9); YEL = hx(0xcfa22c)
class Paint(GermanPaint):
    UP = hx(0x4b5138); UP2 = hx(0x3f4a31); LOW = hx(0x8f9ea2); wear = .8; SW = {**GermanPaint.SW, **dict(nozzle=hx(0x5a5048), burner=hx(0x3a332d), seal=hx(0x2b2927), engine=hx(0x85898b))}
    frames = (4.70, 3.70, 3.28, 2.83, 2.0, -.15, -.45, -.98, -1.41, -1.95, -2.38, -2.86, -3.5, -4.1); stringers = ((-.30, -4.6, 4.6), (.12, -4.8, 4.7), (.62, -4.6, 3.6)); belts = tuple(np.arange(-4.6, 4.7, .32)); boxes = ((2.45, 2.80, .42, .60), (-1.36, -1.02, .1, .4))
    def line_y(s, z): return np.interp(z, [-5, -3, 0, 3, 5.2], [1.08, 1.12, 1.08, 1.02, 1.06])
    def on_fus(s, k):
        s.fuselage(k); m = sk.fbm(k.p*[1, 1.3, 1], 3.2, 41, 3); k.mix(s.UP2, np.clip((m-.56)/.07, 0, 1)*np.clip((s.line_y(k.z)-.02-k.y)/.05, 0, 1)*np.clip((k.y-.62)/.2, 0, 1)*.75); g = 1 if not k.right else -1
        sk.balken(k, k.t-1.55*g, k.y-1.03, .33); k.mix(YEL, sk.stamp(NUM, k.t+3.05*g, k.y, .50, 0, 1.02)) if not s.big else None
        for z, c in ((-2.52, RED), (-2.82, BLU)): k.mix(c, k.edge(np.abs(k.z-z)-.15, .004))
        if not s.big:
            for y0 in (1.30, 1.13): d = np.maximum(np.abs(k.z-4.27+(y0-1.2)*.3)-.20, np.abs(k.y-y0-(4.27-k.z)*.13)-.028); k.mix(sk.SOOT*.8, k.edge(d, .01)*(np.abs(k.n[:, 0]) > .2)); k.streak += .7*np.exp(-((k.y-y0)/.07)**2)*np.clip((4.1-k.z)/.8, 0, 1)*np.clip((k.z-3.0)/.6, 0, 1)
    big = False
    def on_nac(s, k): s.nacs(k, NY+.22, (2.05, .2, -.33), (-.62, .0, .62), (-.1, NY)); k.mix(hx(0x5b5047), np.clip((-.35-k.z)/.35, 0, 1)*.8)
    def on_cowl(s, k): k.c[:] = s.UP; k.mix(s.LOW, k.edge(k.y-NY-.12, .05)); k.seam(k.z-2.92, k.v)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1, 6.3, .33), ail=(3.9, 6.0, AIL), flap=(.9, 3.86, FLAP)); k.line(k.z-W.le(np.clip(k.x, ROOT, 6.2))+.22, k.x > 1.0); s.tread(k, .88, 1.2, -.1, 1.4); sk.balken(k, k.x-4.75, k.z-.36, .30)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1, 6.3, .33), ail=(3.9, 6.0, AIL), flap=(.9, 3.86, FLAP)); sk.balken(k, k.x-4.75, k.z-.36, .34); k.line(np.maximum(np.abs(k.z-.95)-.42, np.abs(k.x-1.3)-.42))
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.92), (2, -4.92)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.92), (2, -4.92)])
    def on_fin(s, k): s.fin(k, F, [(1.14, -4.80), (2.72, -4.80), (2.73, -4.55), (2.82, -4.55), (2.83, -7)])
RED, BLU = hx(0x9c2b22), hx(0x2c4568)
