"""Dewoitine D.373: the Aeronavale's parasol fighter on the Gnome-Rhone 14Kfs, her wing held
over her on two struts a side, her pilot in the open behind it."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.36, 2.535, 1.365, .582, 1.95, 2, 2), (1.8, 2.53, 1.33, .566, 1.94, 2, 2.05), (1.0, 2.505, 1.335, .528, 1.93, 2.05, 2.1), (.10, 2.475, 1.385, .468, 1.93, 2.05, 2.1), (.04, 2.735, 1.39, .464, 1.93, 1.62, 2.1), (-.7, 2.585, 1.475, .388, 1.95, 1.75, 2.05), (-1.5, 2.43, 1.59, .295, 1.98, 1.9, 2), (-2.3, 2.30, 1.72, .195, 2.0, 2, 2), (-2.9, 2.21, 1.83, .115, 2.02, 2, 2), (-3.4, 2.12, 1.95, .035, 2.03, 2, 2), (-3.52, 2.06, 2.01, .004, 2.03, 2, 2)])
ZF = 3.16
COWL = Body([(ZF, 2.42, 1.48, .470, 1.95, 2, 2), (ZF-.03, 2.51, 1.39, .560, 1.95, 2, 2), (ZF-.10, 2.57, 1.33, .620, 1.95, 2, 2), (ZF-.22, 2.60, 1.30, .650, 1.95, 2, 2), (ZF-.48, 2.60, 1.30, .650, 1.95, 2, 2), (2.30, 2.57, 1.335, .617, 1.95, 2, 2)])
CLIP = 3.00
W = Surf([(0, 2.06), (2.2, 2.02), (4.3, 1.80)], [(0, .56), (.42, .52), (.80, .30), (2.4, .27), (4.3, .52)], [(0, 2.96), (5.75, 3.08)], [(0, .125), (3, .115), (5.75, .08)], 0., 5.749, CLIP, (4.25, 1.16, 2.2, 2.2), 1, 0, .025, extra=(.42, .80))
S = Surf([(0, -2.32), (1.0, -2.52)], [(0, -3.42), (1.0, -3.36)], [(0, 2.16), (2, 2.16)], .08, .06, 1.72, None, (.95, -2.95, 2.1, 2.2), 0, 0, 0)
F = Fin([(2.15, -2.36), (2.5, -2.66), (2.9, -2.90)], [(1.80, -3.58), (2.4, -3.72), (2.9, -3.62)], 1.82, 3.28, (2.65, -3.26, 2.1, 2.1), .08)
HINGE = [(.84, .60), (2.9, .60)]; AIL = [(3.06, .70), (5.0, .90)]
INFO = dict(R=1.45, hoodc=2.4); OWN = dict(fus=(2, -2.2, .1), fin=(1, 1.85, 3.2), wingU=(0, 3.6, 5.4), wingL=(0, 3.6, 5.4))
def build(p):
    p.fuselage(BODY, tail=-1.86, cuts=[(.16, .80, .255, 'top')]); p.cowl(COWL, lip=.87, gills=(14, .10, .018, .06, 1.94), engine=dict(z=2.88, r=.54, n=7, rows=2, y=1.95, hub=.20))
    p.wing(W, segs=('body', 'wingInR', 'wingOutR'), caps=False)
    if p.hi:
        n = 15; L = W.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('wingInR', -.006, 1), ('wingOutR', .006, -1))]
    p.flap(W, 'brakeR', .90, 2.94, HINGE, 'wingInR', back=.02, ribs=6); p.hinges(W, (3.4, 4.1, 4.8), AIL, lambda x: 'wingOutR', 'lower')
    p.guns(W, (1.75, 1.98), lambda x: 'wingInR', out=.12, r=.015); p.lights(W, 5.3); p.pitot(W, 4.5, out=.40); p.stab(S); p.fin(F)
    p.pit(BODY, .16, .80, .255, 1.72, seat=(.34, 1.98)); p.screen(.86, 2.43, .24, .24, .16); p.man((0, 2.68, .42))
    w_ = lambda x, z: tuple(W.pt(x, z, -1, .02)); f = lambda z, y, i=.02: (float(BODY.side(z, y))-i, y, z)
    # what holds her wing: a cabane of N struts over her back, and a pair of broad struts a side from the foot of her body
    p.strut(f(1.72, 2.36), w_(.46, 1.72), .075, .028, 'strut'); p.strut(f(.98, 2.34), w_(.46, .92), .07, .026, 'strut'); p.strut(f(.98, 2.34), w_(.46, 1.72), .05, .022, 'strut')
    A0, B0 = A(f(1.66, 1.50)), A(f(.86, 1.50)); A1, B1 = A(w_(2.55, 1.62)), A(w_(2.55, .86)); p.strut(A0, A1, .15, .048, 'strut', 'wingInR'); p.strut(B0, B1, .13, .044, 'strut', 'wingInR')
    for k in ((.52,) if p.hi else ()): p.strut(A0+(A1-A0)*k, B0+(B1-B0)*k, .05, .022, 'strut', 'wingInR', up=(0, 1, 0))
    # her legs: an oleo down from the forward strut, and a Vee from the foot of her body, to a wheel in a spat
    x, z, y = 1.36, 1.70, .42; k = (x-.06-A0[0])/(A1[0]-A0[0]); top = A0+(A1-A0)*k
    p.strut(tuple(top), (x-.02, y+.22, z), .15, .062, 'strut'); p.strut((.34, 1.42, 1.86), (x-.08, y+.06, z+.05), .10, .040, 'strut'); p.strut((.34, 1.42, .90), (x-.08, y+.06, z-.10), .085, .036, 'strut')
    p.loft([(z+.42, x, y+.02, .03, .05, 2), (z+.38, x, y+.03, .085, .14, 2.1), (z+.24, x, y+.05, .135, .27, 2.2), (z, x, y+.07, .155, .325, 2.3), (z-.28, x, y+.07, .145, .285, 2.3), (z-.55, x, y+.08, .10, .19, 2.1), (z-.78, x, y+.09, .05, .10, 2), (z-.95, x, y+.10, .012, .02, 2)], 'spat', n=18); p.wheel((x, y, z), .36, .085, 'body')
    p.strut((.10, 1.86, -2.75), (1.05, 2.13, -2.75), .05, .02, 'strut', 'tail'); p.pipe([(.30, 1.33, 2.62), (.36, 1.24, 2.45), (.38, 1.21, 2.15), (.38, 1.20, 1.90)], .055)
    if p.hi: p.h(tube([(.20, 2.49, 1.55), (.20, 2.49, 1.95)], .015, 8), 'metal', tag=7)
    p.meta['guns'] += [[.20, 2.49, 2.0], [-.20, 2.49, 2.0]]
    p.prop((0, 1.95, 3.36), 1.45, 3, chord=.25, root=.22, tip=.55); p.w(lathe([(0, .20), (.06, .19), (.10, .10), (.11, 0)], (0, 1.95, 3.36), 'z', 14), 'hub', 'prop', 45, 7)
    p.tailwheel((0, 1.84, -2.80), (0, 1.52, -3.06), .11, fixed=True); p.hook((0, 1.46, -.75), (0, 1.70, -2.30), r=.014); p.mast((0, 2.66, -.36), (0, 3.18, -.40), .034); p.wire((0, 3.17, -.40), (0, 3.26, -3.1))
    p.meta.update(span=11.5, stand=[((y, z), .36), ((1.52, -3.06), .11)], mid=0, tip=(5.7, 3.09, 1.2), cuts=dict(root=.42, clip=CLIP, tail=-1.86, y=2.9, z=1.2, ty=2.0, reach=.35), nose=(0, 1.95, 3.6), exhaust=[(.38, 1.20, 1.85), (-.38, 1.20, 1.85)], eye=(0, 2.72, .48))
class Paint(sk.Paint):
    UP, LOW = hx(0x4c5b67), hx(0xa9b6bc); COWL = hx(0x4c5b67); BLADE = hx(0x9a9fa2); TIP = hx(0xb5302c); TIPW = .06; SW = dict(cowl=COWL, strut=hx(0xa9b6bc), spat=hx(0x4c5b67), hub=hx(0x8b8e90), flapin=hx(0x87918c))
    frames = (1.95, 1.4, .82, .04, -.55, -1.15, -1.86, -2.5, -3.0); stringers = ((-.40, -3.2, 2.3), (0, -3.2, 2.3), (.38, -2.9, 2.3)); belts = (1.65, 1.1, .45, -.25, -.85, -1.5, -2.15, -2.75); boxes = ((-1.05, -.65, -.12, .18), (1.5, 1.85, .1, .32))
    def line_y(s, z): return np.interp(z, [-3.5, -1.5, 1, 2.02, 2.04, 3.2], [1.90, 1.74, 1.62, 1.61, .5, .5])
    def on_fus(s, k): s.fuselage(k); s.soot(k, 1.9, 1.22, .08, 1.8, 0, .05); g = 1 if not k.right else -1; sk.cockade(k, k.t-1.05*g, k.y-2.0, .27); k.mix(sk.WHITE, sk.stamp(CODE, k.t-1.72*g, k.y, .19, 0, 1.92))
    def on_cowl(s, k): k.seam(k.z-2.72, k.v); [k.line(k.v-v) for v in (-.6, .1, .7)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(.45, 5.3, .36), ail=(3.06, 5.0, AIL)); sk.cockade(k, (k.x-4.35)*(-1 if k.right else 1), k.z-1.18, .50)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(.45, 5.3, .36), ail=(3.06, 5.0, AIL)); s.bared(k, .90, 2.94, HINGE); sk.cockade(k, (k.x-4.35)*(-1 if k.right else 1), k.z-1.18, .50)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.1, 2.9, .32)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -2.98), (2, -2.98)], ribs=.3)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -2.98), (2, -2.98)], ribs=.3)
    def on_fin(s, k):
        s.fin(k, F, [(1.82, -3.16), (3.28, -3.16)], low=True); z0, z1 = -3.16, F.te(k.y); t = (z0-k.z)/np.maximum(z0-z1, .02)
        for i, c in enumerate((sk.FBLUE, sk.WHITE, sk.FRED)): k.mix(c, np.where((k.z < z0) & (t >= i/3) & (t < (i+1)/3+(i == 2)), 1., 0.))
CODE = sk.text_mask('7C1.5', squeeze=.8)
