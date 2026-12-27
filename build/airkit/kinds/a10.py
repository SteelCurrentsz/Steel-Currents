"""Fairchild Republic A-10C: a gun with an aeroplane round it, two big fans high on her back, a fin at each end of her
tailplane. Off published sizes (17.53 x 16.26 m), a three-view and photographs."""
from heavy import *
import jets, skin as sk
from jets import Shell
from skin import hx, WHITE
class HeavyJet(Heavy, jets.Jet): pass
PLANE = HeavyJet
def B_(z, t, b, w, m=None, sq=.86):
    m = (t+b)/2 if m is None else m; u, d = t-m, m-b; return (z, [(0, t), (w*.50, t-u*.05), (w*(sq+.05), t-u*.32), (w*.985, m+u*.38), (w, m), (w*.985, m-d*.42), (w*sq, m-d*.80), (w*.48, b+d*.03), (0, b)])
BODY = Shell([B_(7.925, 1.49, 1.45, .015, 1.47, .72), B_(7.91, 1.60, 1.34, .075, 1.47, .72), B_(7.82, 1.765, 1.25, .20, 1.48, .72), B_(7.62, 1.92, 1.20, .35, 1.50, .74), B_(7.25, 2.065, 1.14, .50, 1.52, .78), B_(6.85, 2.20, 1.09, .59, 1.55, .80), B_(6.45, 2.325, 1.06, .648, 1.60), B_(6.0, 2.39, 1.04, .685, 1.65), B_(5.4, 2.44, 1.03, .705, 1.70), B_(4.6, 2.55, 1.035, .705, 1.75), B_(3.9, 2.68, 1.045, .70, 1.80), B_(3.3, 2.835, 1.055, .69, 1.85),
 B_(2.9, 2.865, 1.06, .69, 1.88), B_(2, 2.82, 1.07, .69, 1.88), B_(0, 2.705, 1.09, .69, 1.86), B_(-1.4, 2.63, 1.20, .685, 1.86), B_(-2.4, 2.56, 1.26, .655, 1.86), B_(-3.6, 2.49, 1.315, .60, 1.86), B_(-5, 2.42, 1.385, .53, 1.86), B_(-6.2, 2.365, 1.43, .47, 1.86), B_(-7.1, 2.31, 1.48, .405, 1.86), B_(-7.55, 2.21, 1.57, .32, 1.86, .8), B_(-7.9, 2.05, 1.70, .20, 1.86, .76), B_(-8.06, 1.94, 1.79, .07, 1.86, .72)], wide=4)
NX = 1.445
def N_(z, c, r, w=None): return (z, c+r, c-r, w or r, c, 2, 2)
C = Body([N_(-1.52, 2.665, .615), N_(-1.56, 2.665, .665), N_(-1.66, 2.665, .708), N_(-1.90, 2.66, .738)]); N = Body([N_(-1.89, 2.66, .738), N_(-2.6, 2.62, .752), N_(-3.4, 2.575, .752), N_(-3.95, 2.545, .738), N_(-4.45, 2.52, .655), N_(-4.86, 2.505, .535)])
ROOT, CLIP = .74, 5.02
W = Surf([(.74, 1.25), (2.9, 1.24), (3.05, 1.14), (8.4, .62), (8.8, .58)], [(.74, -1.78), (2.9, -1.80), (8.8, -1.42)], [(.74, 1.46), (2.9, 1.46), (8.8, 2.22)], [(.74, .155), (2.9, .155), (8.8, .125)], ROOT, 8.765, CLIP, (8.35, -1.2, 2.2, 9.), -1, .05, extra=(2.9, 3.05))
S = Surf([(0, -5.93), (2.8, -5.93)], [(0, -7.84), (2.8, -7.84)], [(0, 1.62), (2.8, 1.62)], [(0, .11), (2.8, .11)], .3, 2.84, None, None, 0, 0, 0)
F = Fin([(1.02, -6.12), (1.10, -5.93), (1.25, -5.80), (1.5, -5.75), (3.85, -6.12), (4.0, -6.24), (4.08, -6.5)], [(1.02, -6.26), (1.10, -6.55), (1.29, -7.30), (1.5, -7.90), (4.08, -7.47)], 1.02, 4.07, None, .09, x0=2.84)
FLAP = [(.78, -.64), (4.95, -.60)]; AIL = [(5.08, -.58), (7.98, -.56)]
HOOD = [(5.42, 3.20, 2.45, .455), (5.15, 3.275, 2.47, .455), (4.7, 3.27, 2.52, .435), (4.2, 3.185, 2.61, .40), (3.7, 3.035, 2.73, .335), (3.32, 2.90, 2.815, .27)]
PY = dict(p1=(6.97, -.05, .26), p2=(5.80, .03, .26), p3=(4.72, .10, .27), p4=(3.62, .16, .28), p5=(1.66, .25, .31), f=(.56, .10, .24))
INFO = dict(hoodc=2.45); OWN = dict(wingU=(0, 5.6, 8.3), wingL=(0, 5.6, 8.3), fin=(2, -7.4, -6.0)); FINE = dict(fus=1.15)
def build(p):
    p.fuselage(BODY, tail=-3.7, cuts=[(3.9, 5.75, .40, 'top')], nq=44, gap=.36); p.pit(BODY, 3.9, 5.75, .40, 1.72); p.shut(BODY, BODY.lo)
    p.canopy(HOOD, 5.42, 3.32, frames=[(5.40, .07), (3.36, .06)], rails=[(.03, .020)], screen=((.20, 2.355, 6.46), (.175, 3.02, 5.60), .72), aft=None, n=2.5)
    if p.hi:      # the seat with its rails, the panel's screens, the sight
        p.pilot((0, 2.86, 4.72), 'jet', suit='drab'); p.w(box((0, 2.30, 4.50), (.44, 1.0, .16), .22), 'gunmetal'); p.w(box((0, 2.92, 4.42), (.34, .26, .13), .22), 'drab'); [p.w(beam((x, 1.8, 4.42), (x, 3.0, 4.22), (0, 0, -1), .05, .05), 'metal') for x in (-.21, .21)]
        p.w(box((0, 2.50, 5.76), (.70, .10, .42), -.10), 'black'); p.w(box((0, 2.30, 5.60), (.66, .40, .06)), 'black'); [p.w(box((x, 2.33, 5.565), (.19, .17, .012)), 'screen', tag=21) for x in (-.20, .20)]; p.w(box((0, 2.60, 5.78), (.16, .12, .24)), 'gunmetal'); T = facing(tris([(-.10, 2.66, 5.80), (.10, 2.66, 5.80), (.095, 2.86, 5.70), (-.095, 2.86, 5.70)], [(0, 1, 2, 3)]), (0, 0, 1)); p.glassin(T, half=False); [p.w(beam((x, 2.62, 5.82), (x*.96, 2.86, 5.70), (1, 0, 0), .02, .008), 'gunmetal') for x in (-.105, .105)]
        for x in (.31,): p.h(box((x, 2.18, 4.85), (.17, .20, 1.2)), 'black')
        for q in ((.20, 3.115, 5.47), ): p.h(box(q, (.09, .055, .02)), 'chrome')
    # the gun: seven barrels standing out under her nose in their fairing
    g = A([0, 1.155, 0]); p.loft([(7.95, 0, 1.165, .13, .12, 2.2), (7.88, 0, 1.165, .165, .155, 2.3), (7.5, 0, 1.17, .19, .165, 2.4), (6.9, 0, 1.17, .18, .13, 2.4), (6.2, 0, 1.13, .10, .06, 2.4)], 'gunfair', half=False, n=22 if p.hi else 8)
    if p.hi:
        for i in range(7): a = i*2*PI/7; q = g+[.078*math.sin(a), .078*math.cos(a), 0]; p.w(tube([q+[0, 0, 7.8], q+[0, 0, 8.16]], .0225, 10, False), 'gunmetal', tag=7); p.w(facing(lathe([(.0225, 0), (.0155, 0), (.0155, -.05), (0, -.05)], (0, 0, 0), 'z', 10), (0, 0, 1))+q+[0, 0, 8.16], None, tag=22)
        p.w(lathe([(.06, -.02), (.112, -.02), (.112, .02), (.06, .02)], (0, 1.155, 8.08), 'z', 24), 'gunmetal', tag=7); p.w(lathe([(.05, 0), (.112, 0), (.125, -.03), (.125, -.08)], (0, 1.155, 7.98), 'z', 24), 'gunmetal', tag=7)
    else: p.w(tube([(0, 1.155, 7.9), (0, 1.155, 8.16)], .10, 6), 'gunmetal', tag=7)
    p.wing(W, body=None, n=13 if p.hi else 5); p.stab(S); p.fin(F, both=True); p.lights(W, 8.38); p.hinges(W, (3.0, 5.0), FLAP, lambda x: 'wingInR', 'lower', r=.05, long=.5); p.hinges(W, (5.95, 7.2), AIL, lambda x: 'wingOutR', 'lower', r=.05, long=.5)
    p.loft([(.6, .62, 1.62, .06, .05), (-.2, .66, 1.72, .18, .13), (-1.5, .66, 1.74, .20, .16), (-2.6, .58, 1.62, .06, .05)], 'upper', n=16); p.loft([(-5.80, 2.84, 1.62, .03, .02), (-6.2, 2.84, 1.62, .13, .11), (-7.2, 2.84, 1.62, .12, .10), (-7.7, 2.84, 1.62, .03, .03)], 'upper', 'tail', n=16)
    # pods her main wheels lie half out of
    p.loft([(2.28, 2.58, 1.14, .02, .03), (2.22, 2.58, 1.14, .13, .13), (2.0, 2.58, 1.14, .24, .24), (1.5, 2.58, 1.16, .32, .335), (.9, 2.58, 1.17, .335, .36), (.1, 2.58, 1.20, .325, .32), (-.8, 2.58, 1.27, .25, .20), (-1.5, 2.58, 1.33, .06, .05)], 'pod', 'wingInR', n=26 if p.hi else 8); p.wheel((2.58, .93, 1.32), .47, .125, 'wingInR')
    # her two fans, on their stalks
    def draw():
        p.cowl(C, lip=.915, deep=.62, chart='cowl', nq=34); p.fuselage(N, chart='nac', cap=False, gap=.3, nq=36)
        q = lambda P, c: lathe(P, (0, 2.505, c), 'z', 32 if p.hi else 10); p.w(facing(q([(.535, .0), (.515, .01), (.505, .30)], -4.86), lambda m: (A([0, 2.505, 0])-m)*[1, 1, 0]+[0, 0, -.1]), 'burner', a=40, tag=3); p.w(facing(q([(.505, .0), (.30, .0)], -4.60), (0, 0, -1)), None, tag=22)
        p.w(facing(q([(.40, .36), (.375, .1), (.315, -.14), (.300, -.145), (.292, -.12), (.285, .25)], -4.86), lambda m: (m-A([0, 2.505, 0]))*[1, 1, 0]+[0, 0, -.05]), 'nozzle', a=35, tag=3); p.w(facing(q([(.285, .25), (0, .25)], -4.86), (0, 0, -1)), None, tag=22); p.w(facing(q([(.17, .25), (.15, .02), (.08, -.10), (0, -.12)], -4.86), lambda m: (m-A([0, 2.505, 0]))*[1, 1, 0]+[0, 0, -.1]), 'nozzle', a=60, tag=3)
    if p.hi: p.fan((NX, 2.64, -2.10), .565, 26, .36, 'propR', True); p.move('propR', kind='prop', at=[NX, 2.64, -2.10], axis=[0, 0, 1], R=.565, rate=1, pair=True)
    p.beside(NX, draw); p.loft([(-1.55, .72, 2.28, .10, .05, 3), (-1.9, .80, 2.33, .30, .15, 3), (-3.0, .82, 2.33, .36, .22, 3), (-4.4, .80, 2.30, .34, .18, 3), (-5.0, .68, 2.26, .22, .10, 3), (-5.52, .48, 2.24, .04, .03, 3)], 'upper', n=20)
    if p.hi:
        for z, h, c in ((1.78, .24, .20), ): p.blade_aerial((0, float(BODY.top(z))-.02, z), h, c)
        for z, h, c in ((3.5, -.20, .10), (-4.3, -.40, .20), (-4.75, -.28, .26), (-5.1, -.38, .24)): p.blade_aerial((0, float(BODY.low(z))+.02, z), h, c)
        p.pod(1.98, 2.30, .0, 2.80, .10, .09, half=False); p.pod(.9, 1.1, 0, 2.77, .06, .09, half=False); p.pod(1.95, 2.3, .66, 2.62, .06, .06); p.pod(3.1, 3.4, .60, 2.62, .05, .05); p.w(lathe([(.045, .05), (.045, -.05), (0, -.05)], (0, 1.86, -8.10), 'z', 12), 'lens', 'tail', tag=2)
        p.oneside(lambda: (p.pylon((.60, 1.22), 5.45, 4.95, .22, .09, seg='body'), p.loft([(5.75, .60, .93, .03, .03, 2), (5.70, .60, .93, .085, .085, 2), (5.0, .60, .93, .095, .095, 2), (4.85, .60, .93, .06, .06, 2)], 'pod', n=16)), True)
        z, x = float(W.le(8.0)), 8.0; p.oneside(lambda: p.h(tube([(x, float(W.at(x, z-.05, -1)), z-.1), (x, float(W.at(x, z-.05, -1))-.10, z+.05), (x, float(W.at(x, z-.05, -1))-.10, z+.55)], [.02, .018, .010], 8), 'metal', 'wingOutR', tag=7), True)
    # what she hangs it all from
    py = p.meta.setdefault('pylons', {})
    for k, (x, zf, h) in PY.items():
        y = float(BODY.low(0, x))+.03 if k == 'f' else float(W.at(x, 0, -1)); L = .86 if x > 5 else 1.05; z0, z1 = zf+L/2+.1, zf-L/2; p.pylon((x, y), z0, z1, h, .105, seg='body' if k == 'f' else 'wingInR' if x < CLIP else 'wingOutR', sw='pod', drop=.05)
        for sg, sx in (('L', 1), ('R', -1)): py[k+sg] = [sx*x, y-h, zf]
    p.pylon((0, float(BODY.low(0, 0))+.03), .65, -.45, .22, .105, seg='body', sw='pod', drop=.05, half=False); py['c'] = [0, float(BODY.low(0, 0))-.19, .10]
    p.meta.update(place=(0, 0), span=17.53, length=16.26, mid=0, tip=(8.6, 2.2, -.4), cuts=dict(root=ROOT, clip=CLIP, tail=-3.7, y=1.46, z=0, ty=1.7), nose=(0, 1.155, 8.16), exhaust=[], eye=(0, 2.86, 4.72), gloss=.22)
G1, G2 = hx(0x6d777f), hx(0x8f999e); DK = hx(0x2a2e31); CODE = [sk.text_mask(t, squeeze=.9) for t in ('FT', '80-0217', '23 FG')]
def mouth(k):
    """The jaws painted on her nose."""
    u = 7.70-k.z; f = np.clip(u/1.42, 0, 1); ym = 1.36+.22*f**1.6; h = .20*np.sqrt(np.clip(1-(f*1.02)**2.6, 0, 1)); d = np.maximum(np.abs(k.y-ym)-h, np.maximum(-u, u-1.42)); s_ = np.abs(k.n[:, 0]) > .12; inn = k.edge(d, .004)*s_
    k.mix(hx(0x8f1f1d), inn); w = np.abs(((u/.135) % 1)-.5)*2; w2 = np.abs(((u/.135+.5) % 1)-.5)*2; top = (ym+h-k.y); bot = (k.y-ym+h); t = np.minimum(top-.115*w*np.clip(h/.12, 0, 1), bot-.10*w2*np.clip(h/.12, 0, 1)); k.mix(hx(0xd9d8d0), k.edge(t, .004)*inn); k.mix(hx(0x121314), k.edge(np.abs(d)-.016, .004)*s_); k.mix(hx(0x121314), k.edge(np.abs(t)-.006, .003)*inn)
    e = np.hypot((k.z-7.02)/1.5, k.y-1.80-.18*(k.z-7.02)); k.mix(hx(0xd9d8d0), k.edge(e-.075, .004)*s_); k.mix(hx(0x121314), k.edge(np.abs(e-.075)-.010, .004)*s_); k.mix(hx(0x121314), k.edge(np.hypot(k.z-7.06, k.y-1.80)-.036, .004)*s_)
class Paint(sk.Paint):
    UP, LOW = G1, G2; wear = .55; SW = dict(upper=G1, lower=G2, pod=G2, gunfair=G2*.92, drab=hx(0x4c5341), screen=hx(0x20372e), nozzle=hx(0x5c5650), burner=hx(0x474340), engine=hx(0x7d8184), duct=hx(0xb4b8b8), gunmetal=hx(0x303234), white=hx(0xa9adad), frame=G1)
    frames = (7.55, 6.85, 6.45, 5.95, 4.85, 4.35, 3.8, 3.1, 2.45, 1.95, .9, -.7, -1.5, -2.5, -3.7, -4.6, -5.4, -6.1, -7.1, -7.55); stringers = ((-.62, -7, 6.4), (-.05, -7.4, 7.2), (.36, -7, 5.4)); belts = tuple(np.arange(-7.6, 7.6, .42)); boxes = ((4.05, 4.4, .25, .42), (3.5, 3.95, -.35, -.02), (2.55, 3.05, -.55, -.28), (2.05, 2.4, .10, .32), (2.6, 2.95, .2, .38), (-2.9, -2.3, -.3, .05), (-4.4, -3.9, -.2, .12), (5.0, 5.7, -.3, .05), (6.5, 6.8, -.2, .1))
    def cam(s, k, y): k.mix(s.LOW, k.edge(k.y-y-.05*np.sin(k.z*1.9+1.), .02))
    def on_fus(s, k):
        s.cam(k, 1.72); k.mix(G2, np.clip((k.z-6.3)/.25, 0, 1)*(k.y < 2.0)*1.); s.fuselage(k); k.mix(hx(0x474e54), k.edge(np.maximum(np.abs(k.x)-(.44-.1*np.clip((5.2-k.z)/1.5, 0, 1)), np.abs(k.z-4.85)-1.05), .01)*(k.n[:, 1] < -.5)*.75); mouth(k); sk.star(k, k.t-(-3.05 if not k.right else 3.05), k.y-1.90, .24, blue=DK, white=G1, bars=True)
        d = np.maximum(np.abs(k.x)-.13, np.abs(k.z-7.12)-.20); k.line(d, k.n[:, 1] > .5); k.line(np.maximum(np.abs(k.z-5.2)-.85, np.abs(k.x+.0-.2)-.2), k.n[:, 1] < -.6); s.soot(k, 6.4, 1.2, .3, 3.0, amount=.7); k.streak += .18*sk.fbm(k.p*[1, .25, .8], 1.6, 5)
    def on_cowl(s, k): k.c[:] = G1; k.mix(ALU, k.edge(-1.60-k.z, .004)); k.seam(k.z+1.60, k.v)
    def on_nac(s, k): k.c[:] = G1; [k.seam(k.z-z, k.v) for z in (-2.05, -2.60, -3.40, -3.95)]; [k.rivets(k.z-z, k.v, off=0) for z in (-2.3, -3.0, -3.7, -4.3)]; [k.line(k.v-v, k.z > -3.95) for v in (-.75, .35, 1.1)]; k.mix(hx(0x6d6862), np.clip((-4.5-k.z)/.3, 0, 1)*.7); s.soot(k, -4.5, 2.2, .4, 2, amount=.4); k.box(k.z, k.v, -3.3, -2.75, -.35, .05)
    def wingp(s, k, up): s.surf(k, W, up, ribs=np.arange(1.0, 8.7, .42), flap=(.78, 4.95, FLAP), ail=(5.08, 7.98, AIL)); x = np.clip(k.x, ROOT, 8.6); [k.line(k.z-W.le(x)+q) for q in (.36, .95)]; [k.seam(k.x-q, k.z) for q in (2.9, 4.95, 6.6, 8.38)]
    def on_wingU(s, k): s.wingp(k, True); sk.star(k, k.x-6.95, k.z+.20, .44, blue=DK, white=G1, bars=True, on=None if not k.right else 0.*k.x); s.tread(k, .8, 2.2, -.5, .8)
    def on_wingL(s, k): s.wingp(k, False); sk.star(k, k.x-6.95, k.z+.20, .44, blue=DK, white=G2, bars=True, on=None if k.right else 0.*k.x)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -7.05), (2.8, -7.05)], ribs=.36); [k.seam(k.z+z, k.x) for z in (6.25, 6.62)]
    def on_stabL(s, k): s.on_stabU(k)
    def fins(s, k): s.fin(k, F, [(1.29, -7.28), (3.97, -7.02), (4.2, -7.0)], ribs=.42); [k.line(k.y-y, k.z > -7.1) for y in (1.72, 3.78)]; k.mix(G1*.85, k.edge(3.80-k.y, .006))
    def on_fin(s, k): s.fins(k); g = 1 if not k.right else -1; k.mix(DK, sk.stamp(CODE[0], k.t-6.62*g, k.y, .56, 0, 3.05)); k.mix(DK, sk.stamp(CODE[1], k.t-6.62*g, k.y, .15, 0, 2.52)); k.mix(DK, sk.stamp(CODE[2], k.t-6.62*g, k.y, .16, 0, 3.93))
    def on_finI(s, k): s.fins(k)
ALU = hx(0xa3a7a8)
