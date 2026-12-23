"""Supermarine Seafire L.III: her elliptical wing, a four-bladed Merlin 55M,
two cannon, and wings that break upward outboard of her wheels."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.96, 2.40, 1.70, .350, 2.05, 2, 2), (3.7, 2.465, 1.565, .378, 2.05, 2, 2), (3.3, 2.525, 1.43, .402, 2.03, 2.1, 2.05), (2.8, 2.55, 1.325, .420, 2.0, 2.15, 2.1), (2.2, 2.56, 1.265, .436, 1.97, 2.15, 2.15), (1.6, 2.555, 1.25, .444, 1.95, 2.15, 2.15), (1.0, 2.54, 1.255, .445, 1.95, 2.15, 2.15), (.36, 2.535, 1.28, .436, 1.96, 2.1, 2.1), (.30, 2.805, 1.283, .434, 1.96, 1.72, 2.1), (-.1, 2.785, 1.305, .421, 1.97, 1.75, 2.1), (-.8, 2.71, 1.36, .386, 2.0, 1.85, 2.05), (-1.6, 2.63, 1.445, .330, 2.04, 1.95, 2), (-2.4, 2.555, 1.54, .258, 2.08, 2, 2), (-3.2, 2.485, 1.65, .168, 2.12, 2, 2), (-3.8, 2.42, 1.76, .100, 2.13, 2, 2), (-4.25, 2.33, 1.88, .045, 2.13, 2, 2), (-4.42, 2.2, 2.03, .006, 2.12, 2, 2)])
ROOT, CLIP = .66, 2.42
W = Surf([(.3, 2.79), (1.5, 2.77), (3.0, 2.70), (4.0, 2.60)], [(.3, .22), (1.5, .27), (3.0, .47), (4.0, .69)], [(.3, 1.42), (5.62, 1.98)], [(.3, .135), (3, .115), (5.62, .07)], ROOT, 5.614, CLIP, (3.7, 1.92, 2.15, 1.95), 2, .4, curved=True)
S = Surf([(0, -2.92), (.8, -3.12)], [(0, -4.32), (.8, -4.28)], [(0, 2.30), (2, 2.30)], .085, .06, 1.60, None, (.65, -3.86, 2.0, 2.2), 0, 0, 0)
F = Fin([(2.4, -3.00), (2.6, -3.34), (3.0, -3.58)], [(1.86, -4.44), (2.3, -4.62), (2.95, -4.52)], 1.86, 3.42, (2.75, -4.04, 2.1, 2.1), .08)
HINGE = [(.66, .72), (2.4, .86), (3.35, 1.02)]; AIL = [(3.42, 1.05), (5.1, 1.42)]
HOOD = [(1.10, 2.825, 2.49, .270), (.75, 2.875, 2.495, .290), (.32, 2.825, 2.50, .270)]
INFO = dict(R=1.63, crew=[(.72, 2.68)], hoodc=2.49, spinline=.02); OWN = dict(fus=(2, -3.0, .24), fin=(1, 1.9, 3.4))
def build(p):
    p.fuselage(BODY, tail=-2.62); p.wing(W, body=BODY, fillet=dict(aft=-.75, fore=.05, up=.20, dn=.04, bulge=.30)); p.flap(W, 'brakeR', .86, 2.37, HINGE, 'wingInR', back=.02, ribs=5); p.flap(W, 'brakeOR', 2.47, 3.32, HINGE, 'wingOutR', back=.02, ribs=3)
    p.canopy(HOOD, 1.10, .32, frames=[(1.08, .045), (.34, .035)], rails=[(.10, .012)], screen=((.125, 2.55, 1.50), (.105, 2.785, 1.20), .64), aft=None); p.w(box((0, 2.66, .33), (.36, .24, .015)), None, tag=22) if p.hi else 0
    p.w(lathe([(0, .05), (.03, .04), (.04, 0), (.03, -.03), (0, -.03)], (0, 2.915, 1.16), 'z', 10), 'upper') if p.hi else 0; p.w(tube([(0, 2.785, 1.20), (0, 2.90, 1.17)], .010, 6), 'upper') if p.hi else 0
    x = 2.62; z = float(W.le(x)); y = float(W.at(x, z-.01, 1))-.02; p.h(tube([(x, y, z-.2), (x, y, z+.22), (x, y, z+.24), (x, y, z+.60)], [.055, .045, .026, .022], 12 if p.hi else 6), 'metal', 'wingOutR', 50, 7); p.meta['guns'] = [[s_*x, y, z+.64] for s_ in (1, -1)]
    if p.hi: p.h(lathe([(0, .04), (.030, .03), (.034, 0), (.03, -.05)], (x+.33, float(W.at(x+.33, 2.70, 1))-.02, float(W.le(x+.33))), 'z', 10), 'red', 'wingOutR'); p.loft([(2.3, 2.62, float(W.at(2.62, 2.1, 1)), .06, .010), (2.0, 2.62, float(W.at(2.62, 2.0, 1)), .10, .035), (1.5, 2.62, float(W.at(2.62, 1.5, 1)), .09, .025), (1.2, 2.62, float(W.at(2.62, 1.2, 1)), .02, .006)], 'upper', 'wingOutR')
    p.lights(W, 5.25); p.pitot(W, 4.6, out=.10, side=1); p.stab(S); p.fin(F)
    p.mast((0, 2.74, -.36), (0, 3.36, -.40), .05); p.wire((0, 3.35, -.40), (0, 3.40, -3.95))
    p.stubs(BODY, np.linspace(3.60, 2.72, 6), lambda z: 2.22+.02*(z-3), w=.075, h=.034, long=.15)
    p.loft([(3.12, 0, 1.31, .10, .085, 3), (2.95, 0, 1.285, .115, .10, 3), (2.6, 0, 1.25, .105, .08, 3), (2.3, 0, 1.25, .05, .02, 3)], 'lower', half=False, mouth=.012)      # her carburettor's intake
    # her radiator under the starboard wing, and the smaller round oil cooler under the port
    p.loft([(1.92, -1.42, 1.27, .27, .10, 5), (1.7, -1.42, 1.255, .285, .125, 5), (1.25, -1.42, 1.25, .285, .135, 5), (.92, -1.42, 1.265, .275, .105, 5)], 'lower', 'wingInL', half=False, mouth=.018, exit=.014)
    p.loft([(1.90, 1.40, 1.275, .135, .12, 2.6), (1.7, 1.40, 1.27, .15, .135, 2.6), (1.25, 1.40, 1.27, .15, .135, 2.6), (.92, 1.40, 1.285, .13, .11, 2.6)], 'lower', 'wingInR', half=False, mouth=.016, exit=.014)
    p.prop((0, 2.05, 4.10), 1.63, 4, spin=[(.345, -.12), (.350, -.06), (.340, .05), (.305, .17), (.235, .30), (.135, .40), (.05, .447), (0, .455)], chord=.27, root=.28, tip=.6, dirn=1)
    p.leg((.74, 1.36, 2.12), (.92, .36, 2.34), .305, .075, PI/2-.08, (0, .12, 1), door=dict(x=.21, w=.13, R=.0, top=1.20, foot=.28, side=1), wing=W, well=dict(w=.13), rk=.042)
    p.tailwheel((0, 1.72, -3.58), (0, 1.40, -3.78), .14, fixed=True); p.hook((0, 1.36, -1.0), (0, 1.54, -2.50), r=.014)
    p.meta.update(span=11.23, stand=[((.36, 2.34), .305), ((1.40, -3.78), .14)], mid=0, tip=(5.55, 1.99, 1.9), cuts=dict(root=ROOT, clip=CLIP, tail=-2.62, y=1.48, z=1.6, ty=2.0), nose=(0, 2.05, 4.6), exhaust=[(.47, 2.22, z) for z in (3.4, 2.7)]+[(-.47, 2.22, z) for z in (3.4, 2.7)], eye=(0, 2.76, .80), fold=dict(at=(CLIP, 1.80, 1.6), axis=(0, 0, 1), up=1.78))
BLUE, RRED, YEL, SKY = hx(0x233457), hx(0x8e2b2a), hx(0xc79a34), hx(0xa9b8a0)
class Paint(sk.Paint):
    UP, UP2, LOW = hx(0x43494e), hx(0x4b5240), SKY; BLADE = hx(0x1c1c1e); TIP = hx(0xc79a34); TIPW = .10; SPIN = hx(0x1f2022); SW = dict(bay=hx(0x8d978a), flapin=hx(0x8d978a))
    frames = (3.95, 3.35, 2.42, 1.72, 1.1, .30, -.25, -.8, -1.35, -1.95, -2.62, -3.15, -3.7); stringers = ((-.30, -4.0, 2.4), (.12, -4.0, 3.9), (.42, -3.4, 2.4)); belts = (2.1, 1.4, .7, 0, -.52, -1.1, -1.65, -2.3, -2.9); boxes = ((-1.8, -1.35, -.10, .22), (2.5, 3.9, -.42, -.40))
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('wingU', 'stabU') or c.startswith('fin'): s.camo(k, s.UP2, 1.7)
        elif c == 'fus': q = k.c.copy(); s.camo(k, s.UP2, 1.7); top = np.clip(.5-(s.line_y(k.z)-k.y)/.012, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
    def line_y(s, z): return np.interp(z, [-4.4, -3, 0, 2, 4], [2.12, 2.0, 1.70, 1.66, 1.86])
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 3.0, 2.2, .06, 1.6, .02, .05, amount=1.2); u = k.t; g = 1 if not k.right else -1
        d = np.maximum(np.abs(k.z-.12)-.13, 2.60-k.y); k.mix(hx(0x24323a), k.edge(d)*(k.z < .27)); k.line(d-.010, k.z < .29)        # the glass behind her hood
        k.mix(SKY, k.edge(np.abs(k.z+2.88)-.10)); sk.rings(k, u-1.62*g, k.y-2.06, [(.385, YEL), (.335, BLUE), (.195, sk.WHITE), (.135, RRED)]); k.mix(SKY, sk.stamp(CODE, u-.74*g, k.y, .42, 0, 2.03)); k.mix(sk.SOOT, sk.stamp(NAVY, u-2.45*g, k.y, .075, 0, 1.96)); k.mix(sk.SOOT, sk.stamp(SER, u-2.45*g, k.y, .10, 0, 1.84))
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.0, 5.2, .36), ail=(3.42, 5.1, AIL)); s.tread(k, .6, 1.0, .6, 2.4); sk.rings(k, k.x-4.0, k.z-1.72, [(.64, BLUE), (.26, RRED)]); k.mix(YEL, k.edge(np.maximum(W.le(k.x)-k.z-.05, 3.4-k.x))*.9)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.0, 5.2, .36), ail=(3.42, 5.1, AIL)); s.bared(k, .86, 2.37, HINGE); s.bared(k, 2.47, 3.32, HINGE); sk.rings(k, k.x-4.0, k.z-1.72, [(.40, BLUE), (.235, sk.WHITE), (.16, RRED)]); k.mix(YEL, k.edge(np.maximum(W.le(k.x)-k.z-.05, 3.4-k.x))*.9)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 3.3, .30)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.84), (2, -3.86)], ribs=.3)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.84), (2, -3.86)], ribs=.3)
    def on_fin(s, k):
        s.fin(k, F, [(1.86, -4.05), (3.42, -4.05)], low=True); [k.mix(c, k.edge(np.maximum(np.abs(k.z-z)-w, np.abs(k.y-2.78)-.24))*(k.z > F.te(k.y))) for z, w, c in ((-3.76, .095, RRED), (-3.88, .030, sk.WHITE), (-4.0, .095, BLUE))]
CODE, NAVY, SER = sk.text_mask('K', squeeze=.8), sk.text_mask('ROYAL NAVY', squeeze=.8), sk.text_mask('NF545', squeeze=.8)
