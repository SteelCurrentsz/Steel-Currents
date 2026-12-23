"""Reggiane Re.2001 OR and G: the Aquila's fighter and her fighter-bomber, one airframe. Her
wheels turn flat as they fold aft into the wing. The G's bomb and torpedo hang under her belly."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.60, 2.27, 1.61, .335, 1.95, 2, 2), (3.3, 2.36, 1.47, .385, 1.94, 2, 2.05), (2.8, 2.45, 1.33, .430, 1.92, 2.1, 2.1), (2.2, 2.515, 1.235, .465, 1.90, 2.15, 2.15), (1.6, 2.55, 1.185, .485, 1.89, 2.15, 2.2), (1.0, 2.565, 1.17, .495, 1.89, 2.1, 2.2), (.12, 2.56, 1.185, .485, 1.90, 2.05, 2.2), (.06, 2.965, 1.187, .484, 1.90, 1.62, 2.2), (-.5, 2.885, 1.225, .455, 1.92, 1.68, 2.15), (-1.3, 2.745, 1.32, .385, 1.96, 1.8, 2.05), (-2.1, 2.60, 1.45, .290, 2.0, 1.9, 2), (-2.9, 2.455, 1.60, .185, 2.03, 2, 2), (-3.5, 2.33, 1.74, .100, 2.04, 2, 2), (-3.95, 2.20, 1.89, .040, 2.05, 2, 2), (-4.10, 2.08, 2.01, .004, 2.05, 2, 2)])
ROOT, CLIP = .74, 2.80
W = Surf([(.3, 2.22), (1.6, 2.17), (3.0, 2.05), (4.2, 1.88)], [(.3, -.30), (1.6, -.23), (3.0, .02), (4.2, .36)], [(.3, 1.40), (.9, 1.415), (5.5, 1.86)], [(.3, .150), (3, .125), (5.5, .08)], ROOT, 5.499, CLIP, (3.75, 1.12, 2.2, 2.1), 1.5, .3, curved=True)
S = Surf([(0, -2.75), (1.0, -2.92)], [(0, -4.02), (1.0, -3.92)], [(0, 2.27), (2, 2.27)], .085, .06, 1.80, None, (.9, -3.48, 2.1, 2.2), 0, 0, 0)
F = Fin([(2.3, -2.72), (2.6, -2.98), (3.0, -3.28)], [(1.78, -4.16), (2.4, -4.30), (3.0, -4.18)], 1.80, 3.36, (2.75, -3.76, 2.1, 2.1), .08)
HINGE = [(.74, .18), (2.0, .24), (3.3, .48)]; AIL = [(3.40, .50), (4.9, .86)]
HOOD = [(.95, 2.955, 2.52, .305), (.55, 3.005, 2.525, .325), (.08, 2.985, 2.53, .315)]
INFO = dict(R=1.55, crew=[(.55, 2.80)], hoodc=2.52, spinline=.02); OWN = dict(fus=(2, -3.0, .24), fin=(1, 1.85, 3.3))
def build(p):
    p.fuselage(BODY, tail=-2.30); p.wing(W, body=BODY, fillet=dict(aft=-.60, fore=.06, up=.18, dn=.05, bulge=.32)); p.flap(W, 'brakeR', .84, 2.74, HINGE, 'wingInR', back=.02, ribs=6); p.flap(W, 'brakeOR', 2.86, 3.32, HINGE, 'wingOutR', back=.02, ribs=2)
    p.canopy(HOOD, .95, .08, frames=[(.93, .050), (.50, .026), (.10, .045)], rails=[(.36, .012)], screen=((.15, 2.575, 1.42), (.125, 2.905, 1.08), .62), aft=None); p.w(box((0, 2.80, .10), (.44, .30, .015)), None, tag=22) if p.hi else 0
    p.guns(W, (3.05,), lambda x: 'wingOutR', out=.10, r=.015); p.lights(W, 5.1); p.pitot(W, 4.6, out=.42); p.stab(S); p.fin(F)
    if p.hi: [p.h(tube([(.15, 2.375, 2.80), (.15, 2.335, 3.40)], .022, 10), 'metal', tag=7)]
    p.meta['guns'] += [[.15, 2.33, 3.44], [-.15, 2.33, 3.44]]
    p.mast((0, 2.93, -.26), (0, 3.42, -.32), .04); p.wire((0, 3.41, -.32), (0, 3.34, -3.60)); p.stubs(BODY, np.linspace(3.30, 2.30, 6), lambda z: 2.03, w=.050, h=.036, long=.14)
    # the oil cooler under her chin, the intake on her port side, and a radiator under each wing
    p.loft([(3.36, 0, 1.40, .185, .135, 3), (3.1, 0, 1.33, .215, .155, 3), (2.7, 0, 1.27, .205, .125, 3), (2.35, 0, 1.235, .15, .06, 3)], 'lower', half=False, mouth=.016, exit=.012)
    p.loft([(2.62, .50, 1.86, .075, .10, 2.4), (2.4, .50, 1.86, .090, .10, 2.4), (2.05, .47, 1.86, .06, .075, 2.4), (1.85, .45, 1.86, .02, .03, 2.4)], 'upper', half=False, mouth=.012)
    p.loft([(.98, 1.0, 1.22, .235, .10, 4.5), (.75, 1.0, 1.205, .25, .135, 4.5), (.30, 1.0, 1.215, .25, .14, 4.5), (-.02, 1.0, 1.25, .235, .11, 4.5)], 'lower', 'wingInR', mouth=.018, exit=.014)
    p.prop((0, 1.95, 3.74), 1.55, 3, spin=[(.340, -.12), (.345, -.06), (.332, .05), (.290, .18), (.205, .32), (.105, .42), (.03, .455), (0, .46)], chord=.28, root=.30, tip=.5, dirn=1)
    p.leg((1.52, 1.40, 1.92), (1.61, .33, 2.06), .325, .085, 2*PI/3, (1, 1, 1), door=dict(x=-.075, w=.13, R=.0, top=1.28, foot=.42, side=-1), wing=W, well=dict(w=.14), rk=.052)
    p.tailwheel((0, 1.74, -3.12), (0, 1.36, -3.36), .15, up=1.4); p.hook((0, 1.32, -1.0), (0, 1.54, -2.55), r=.015)
    p.rack((0, 1.19, 1.0), h=.09, long=.7, r=.2); G = ['bombs', 'torpedo']; p.bomb((0, .90, .98), 1.75, .20, 'bomb', 'bombs', G); p.torpedo((0, .885, .60), 5.0, .225, 'store', 'torpedo', G, incl=.115)
    p.meta.update(span=11.0, stand=[((.33, 2.06), .325), ((1.36, -3.36), .15)], mid=0, tip=(5.44, 1.87, 1.2), cuts=dict(root=ROOT, clip=CLIP, tail=-2.30, y=1.45, z=1.0, ty=2.0), nose=(0, 1.95, 4.2), exhaust=[(.50, 2.03, z) for z in (3.1, 2.3)]+[(-.50, 2.03, z) for z in (3.1, 2.3)], eye=(0, 2.88, .62))
class Paint(sk.Paint):
    UP, LOW = hx(0x474d3a), hx(0x8f989b); BLADE = hx(0x33363a); TIP = hx(0xc79a34); TIPW = .06; SPIN = hx(0xd6d6d0); SW = dict(bay=hx(0x8c9a86), flapin=hx(0x8c9a86))
    frames = (3.55, 2.20, 1.55, .95, .06, -.45, -1.05, -1.7, -2.30, -2.9, -3.45); stringers = ((-.38, -3.8, 2.2), (.08, -3.8, 3.5), (.42, -3.4, 2.2)); belts = (1.9, 1.25, .5, -.2, -.75, -1.4, -2.0, -2.6, -3.2); boxes = ((-1.5, -1.1, -.1, .2), (2.3, 3.45, -.30, -.28), (2.9, 3.3, .30, .32))
    def line_y(s, z): return np.interp(z, [-4.1, -2.5, 0, 2, 3.6], [2.0, 1.82, 1.60, 1.60, 1.80])
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.3, 2.0, .05, 1.8, 0, .05, amount=1.1); g = 1 if not k.right else -1; d = np.maximum(np.abs(k.z+.12)-.13, 2.70-k.y); k.mix(hx(0x24323a), k.edge(d)*(k.z < .04)); k.line(d-.010, k.z < .05)
        k.mix(sk.WHITE, k.edge(np.abs(k.z+1.72)-.24)); k.mix(sk.WHITE, sk.stamp(CODE, k.t-.90*g, k.y, .34, 0, 1.90)); sk.fasces(k, k.t+2.05*g, k.y-2.18, .13)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.0, 5.1, .36), ail=(3.40, 4.9, AIL)); s.tread(k, .7, 1.1, .1, 1.7); sk.fasces(k, k.x-3.95, k.z-1.12, .46)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.0, 5.1, .36), ail=(3.40, 4.9, AIL)); s.bared(k, .84, 2.74, HINGE); s.bared(k, 2.86, 3.32, HINGE); sk.fasces(k, k.x-3.95, k.z-1.12, .46)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 3.3, .32)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.52), (2, -3.54)], ribs=.3)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.52), (2, -3.54)], ribs=.3)
    def on_fin(s, k):
        s.fin(k, F, [(1.8, -3.70), (3.36, -3.70)], low=True); k.mix(sk.WHITE, k.edge(np.abs(k.z+3.93)-.085)*(k.y > 2.0)); k.mix(sk.WHITE, k.edge(np.abs(k.y-2.80)-.085)*(k.z < -3.70))
        a, b = k.z+3.93, k.y-2.80; d = np.maximum(np.abs(a)-.10, np.abs(b)-.12); k.mix(hx(0xa22b2b), k.edge(d)); k.mix(sk.WHITE, k.edge(np.minimum(np.maximum(np.abs(a)-.022, np.abs(b)-.12), np.maximum(np.abs(b)-.024, np.abs(a)-.10))))
CODE = sk.text_mask('4', squeeze=.9)
