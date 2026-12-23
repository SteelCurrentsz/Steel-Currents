"""Loire-Nieuport LN.401: the Bearn's dive bomber, off the three-view of the LN-40 in
L'Aerophile of August 1943: an inverted gull, her wheels half out of their pods, three fins."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(4.42, 2.42, 1.885, .270, 2.17, 2, 2), (4.32, 2.45, 1.83, .325, 2.16, 2, 2.2), (4.0, 2.50, 1.72, .388, 2.13, 2.1, 2.5), (3.6, 2.555, 1.55, .425, 2.10, 2.2, 2.8), (3.0, 2.63, 1.355, .450, 2.06, 2.3, 3), (2.4, 2.70, 1.34, .456, 2.04, 2.3, 3), (1.5, 2.725, 1.34, .456, 2.04, 2.3, 3), (.6, 2.74, 1.38, .438, 2.06, 2.3, 2.9), (-.5, 2.73, 1.46, .390, 2.09, 2.2, 2.7), (-1.5, 2.70, 1.55, .322, 2.13, 2.1, 2.5), (-2.5, 2.65, 1.63, .240, 2.16, 2, 2.3), (-3.3, 2.59, 1.70, .160, 2.17, 2, 2.1), (-3.75, 2.50, 1.80, .090, 2.17, 2, 2), (-4.05, 2.40, 1.94, .035, 2.17, 2, 2), (-4.13, 2.22, 2.11, .004, 2.17, 2, 2)])
ROOT, CLIP = .66, 1.80
W = Surf([(.4, 2.74), (1.80, 2.57), (6.9, 2.02)], [(.4, .04), (1.80, .07), (6.9, 1.0)], [(.4, 1.86), (.9, 1.70), (1.40, 1.545), (1.62, 1.515), (1.80, 1.52), (7.0, 2.40)], [(.4, .15), (1.8, .15), (7.0, .09)], ROOT, 6.999, CLIP, (6.55, 1.50, 3., 3.), 1, .2, extra=(1.1, 1.40, 1.62))
S = Surf([(0, -3.10), (1.95, -3.46)], [(0, -4.56), (.28, -4.55), (1.95, -4.36)], [(0, 2.72), (2.2, 2.72)], .085, .06, 1.945, None, None, 0, 0, 0)
F = Fin([(2.5, -3.02), (2.75, -3.18), (3.28, -3.66), (3.62, -3.94)], [(1.74, -4.79), (3.62, -4.60)], 1.76, 3.62, (3.45, -4.22, 2.6, 2.6), .08)
E1 = Fin([(2.18, -3.40), (2.7, -3.36), (3.28, -3.42)], [(2.18, -4.02), (2.72, -4.24), (3.28, -4.00)], 2.18, 3.29, (3.15, -3.72, 3, 3), .06, 1.95)
HINGE = [(.70, .55), (1.80, .60), (4.25, .98)]; AIL = [(4.35, 1.06), (6.5, 1.36)]
HOOD = [(2.12, 3.00, 2.63, .325), (1.65, 3.02, 2.64, .345), (1.25, 2.92, 2.66, .270), (.92, 2.785, 2.69, .10)]
POD = [(2.50, 1.5, 1.385, .03, .035, 2), (2.36, 1.5, 1.36, .155, .16, 2.2), (2.0, 1.5, 1.32, .215, .23, 2.4), (1.4, 1.5, 1.31, .235, .26, 2.4), (.8, 1.5, 1.35, .205, .21, 2.3), (.35, 1.5, 1.41, .115, .10, 2.1), (.02, 1.5, 1.455, .012, .012, 2)]
INFO = dict(R=1.45, crew=[(1.72, 2.84)], hoodc=2.64, spinline=.0); OWN = dict(fus=(2, -3.05, .20), fin=(1, 1.8, 3.6), wingU=(0, 4.2, 5.9), wingL=(0, 4.2, 5.9))
def build(p):
    p.fuselage(BODY, tail=-2.62); p.wing(W, body=BODY, fillet=dict(aft=-.25, fore=.06, up=.10, dn=.06, bulge=.32))
    p.flap(W, 'brakeR', .76, 1.22, HINGE, 'wingInR', back=.02, ribs=3, open=-1.0); p.flap(W, 'brakeOR', 1.88, 4.24, HINGE, 'wingOutR', back=.02, ribs=7, open=-1.0); p.hinges(W, (4.7, 5.5, 6.3), AIL, lambda x: 'wingOutR', 'lower')
    p.canopy(HOOD, 2.12, .92, frames=[(2.10, .045), (1.62, .035), (1.26, .030), (.95, .03)], rails=[(.36, .012)], screen=((.135, 2.665, 2.60), (.115, 2.955, 2.24), .60), aft=None); p.w(box((0, 2.80, 1.40), (.30, .24, .015)), None, tag=22) if p.hi else 0
    p.guns(W, (2.35,), lambda x: 'wingOutR', out=.12, r=.016); p.lights(W, 6.6); p.pitot(W, 6.0, out=.40, side=-1, seg='wingOutL'); p.stab(S); p.fin(F); p.fin(E1, 'endfin', both=True)
    p.meta['guns'].append([0, 2.17, 5.0]); p.strut((.14, 1.86, -3.72), (1.55, 2.64, -3.72), .055, .022, 'lower', 'tail')
    p.mast((0, 2.73, .22), (0, 3.44, .16), .045); p.wire((0, 3.43, .16), (0, 3.60, -4.05)); p.stubs(BODY, np.linspace(4.05, 3.15, 6), lambda z: 2.27, w=.050, h=.034, long=.12)
    # the radiator under her nose, and the oil cooler's little mouth
    p.loft([(4.34, 0, 1.66, .235, .155, 3), (4.1, 0, 1.55, .285, .165, 3), (3.6, 0, 1.46, .295, .145, 3), (3.0, 0, 1.395, .24, .09, 3), (2.7, 0, 1.37, .15, .04, 3)], 'lower', half=False, mouth=.020)
    p.loft(POD, 'lower', 'wingInR', n=20 if p.hi else 8)
    p.prop((0, 2.17, 4.56), 1.45, 3, spin=[(.290, -.12), (.295, -.06), (.285, .04), (.245, .16), (.170, .28), (.080, .37), (.02, .395), (0, .398)], chord=.25, root=.28, tip=.5)
    p.leg((1.44, 1.40, 2.30), (1.55, .36, 2.51), .36, .095, PI/2-.02, (1, 0, 0), rk=.058, braces=[((1.60, 1.32, 1.62), .62, .026)], stow=True)
    if p.hi:        # the slot her leg comes out of, along the bottom of the pod
        f = A(POD)[1:5]; q = np.linspace(2.28, 1.0, 9); g_ = lambda z, dx: float(np.interp(-z, -f[:, 0], f[:, 2])-np.interp(-z, -f[:, 0], f[:, 4])*(1-(abs(dx)/np.interp(-z, -f[:, 0], f[:, 3]))**2.4)**(1/2.4))-.012; p.h(facing(sheet(A([[(1.5+dx, g_(z, dx), z) for dx in (-.10, -.05, 0, .05, .10)] for z in q])), (0, -1, 0)), None, 'wellR', tag=22); p.move('wellR', kind='well', pair=True, seg='wingInR', body=True)
    p.tailwheel((0, 1.84, -3.62), (0, 1.59, -3.89), .16, fixed=True); p.hook((0, 1.50, -1.5), (0, 1.66, -3.12), r=.016)
    p.rack((0, 1.36, 1.72), h=.10, long=.7, r=.18); p.bomb((0, 1.06, 1.72), 1.65, .18, 'store', 'bombs', ['bombs'])
    if p.hi: [p.h(tube([(.16, 1.40, 2.62), (.13, 1.13, 1.98)], .014, 6), 'metal', tag=7)]
    p.meta.update(span=14.0, stand=[((.36, 2.51), .36), ((1.59, -3.89), .16)], mid=0, tip=(6.9, 2.42, 1.6), cuts=dict(root=ROOT, clip=CLIP, tail=-2.62, y=1.8, z=1.4, ty=2.1), nose=(0, 2.17, 5.0), exhaust=[(.50, 2.27, z) for z in (3.9, 3.1)]+[(-.50, 2.27, z) for z in (3.9, 3.1)], eye=(0, 2.90, 1.78), fold=dict(at=(CLIP, 1.78, 1.70), axis=(.5957, .5957, -.5389), up=2.1531))
class Paint(sk.Paint):
    UP, LOW = hx(0x46545f), hx(0xa3b1b8); BLADE = hx(0x2b2d30); TIP = hx(0xc79a34); TIPW = .08; SPIN = hx(0x46545f); SW = dict(bay=hx(0x87918c), flapin=hx(0x87918c))
    frames = (4.0, 3.25, 2.62, .90, .25, -.45, -1.1, -1.8, -2.62, -3.2, -3.8); stringers = ((-.42, -4.2, 4.0), (.02, -4.2, 4.3), (.40, -3.0, 4.2)); belts = (3.6, 2.9, 2.2, 1.6, .6, -.1, -.8, -1.45, -2.2, -2.9, -3.5); boxes = ((-1.65, -1.2, -.1, .25), (3.35, 3.95, -.38, -.05))
    def line_y(s, z): return np.interp(z, [-4.7, -2, 1, 3, 4.4], [1.86, 1.72, 1.56, 1.62, 1.90])
    def on_fus(s, k): s.fuselage(k); s.soot(k, 3.1, 2.26, .05, 1.8, 0, .05, amount=.9); g = 1 if not k.right else -1; sk.cockade(k, k.t-1.70*g, k.y-2.13, .33); k.mix(sk.WHITE, sk.stamp(CODE, k.t-.62*g, k.y, .30, 0, 1.98))
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(.9, 6.6, .42), ail=(4.35, 6.5, AIL)); s.tread(k, .65, 1.05, .5, 2.3); q = np.maximum(np.abs(k.x-.98)-.24, np.abs(k.z-.62)-.045); k.mix(sk.SOOT*1.4, k.edge(q)); sk.cockade(k, (k.x-5.05)*(-1 if k.right else 1), k.z-1.62, .58)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(.9, 6.6, .42), ail=(4.35, 6.5, AIL)); s.bared(k, .76, 1.22, HINGE); s.bared(k, 1.88, 4.24, HINGE); sk.cockade(k, (k.x-5.05)*(-1 if k.right else 1), k.z-1.62, .58)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(.9, 4.2, .34)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.0), (2, -4.02)], ribs=.3)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.0), (2, -4.02)], ribs=.3)
    def on_endfin(s, k): s.fin(k, E1, [(2.1, -9), (3.4, -9)], fabric=False)
    def on_endfinI(s, k): s.on_endfin(k)
    def on_fin(s, k):
        s.fin(k, F, [(1.76, -4.12), (3.62, -4.12)], low=True); z0, z1 = -4.12, F.te(k.y); t = (z0-k.z)/np.maximum(z0-z1, .02)
        for i, c in enumerate((sk.FBLUE, sk.WHITE, sk.FRED)): k.mix(c, np.where((k.z < z0) & (t >= i/3) & (t < (i+1)/3+(i == 2)), 1., 0.))
CODE = sk.text_mask('AB2.7', squeeze=.8)
