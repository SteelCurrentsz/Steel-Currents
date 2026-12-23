"""Beriev KOR-1 (Be-2): the Soviet cruisers' and battleships' scout, off her photographs: equal
wings on one flared strut a side, an M-25 in a deep open ring, a great float on four faired legs."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.20, 2.98, 1.60, .685, 2.29, 2, 2), (1.7, 2.99, 1.565, .680, 2.28, 2.1, 2.2), (1.0, 2.97, 1.545, .640, 2.26, 2.2, 2.5), (.2, 2.90, 1.55, .580, 2.24, 2.3, 2.6), (-.5, 2.83, 1.585, .515, 2.23, 2.3, 2.5), (-1.2, 2.75, 1.65, .440, 2.22, 2.2, 2.4), (-1.9, 2.66, 1.74, .355, 2.21, 2.1, 2.3), (-2.6, 2.56, 1.84, .260, 2.20, 2.05, 2.2), (-3.2, 2.47, 1.94, .165, 2.20, 2, 2.1), (-3.65, 2.40, 2.03, .075, 2.20, 2, 2), (-3.78, 2.30, 2.12, .006, 2.20, 2, 2)])
ZF = 3.12
COWL = Body([(ZF, 2.86, 1.72, .570, 2.29, 2, 2), (ZF-.03, 2.93, 1.65, .640, 2.29, 2, 2), (ZF-.10, 2.985, 1.595, .695, 2.29, 2, 2), (ZF-.24, 3.01, 1.57, .720, 2.29, 2, 2), (ZF-.50, 3.015, 1.565, .725, 2.29, 2, 2), (2.16, 3.005, 1.575, .715, 2.29, 2, 2)])
ROOT, CLIP = .80, 1.60
LW = Surf([(.4, 1.36), (4.6, 1.30)], [(.4, -.10), (4.6, -.04)], [(.4, 1.66), (.8, 1.67), (5.3, 1.86)], .115, ROOT, 5.20, CLIP, (4.35, .60, 2.3, 2.3), 2, 0, .03)
UW = Surf([(0, 1.80), (4.7, 1.74)], [(0, .44), (.45, .40), (.9, .25), (4.7, .30)], [(0, 3.40), (.9, 3.40), (5.5, 3.60)], .115, 0., 5.499, CLIP, (4.55, .98, 2.3, 2.3), 2, 0, .03)
S = Surf([(0, -2.62), (1.7, -2.86)], [(0, -3.72), (.16, -3.78), (.40, -4.02), (1.7, -3.96)], [(0, 2.52), (2.2, 2.52)], .08, .06, 1.98, None, (1.45, -3.44, 2.3, 2.3), 0, 0, 0)
F = Fin([(2.4, -2.66), (2.8, -2.98), (3.4, -3.30)], [(2.02, -3.95), (2.4, -4.22), (3.0, -4.27), (3.4, -4.20)], 2.04, 3.76, (3.2, -3.70, 2.2, 2.2), .075)
AIL, FL = [(2.3, .62), (4.8, .62)], [(.85, .24), (4.5, .26)]
FLOAT = Body([(4.40, .72, .62, .02, .67, 2, 1.4), (4.25, .81, .44, .22, .61, 2.1, 1.2), (3.8, .875, .20, .42, .50, 2.3, 1.05), (3.1, .90, .045, .535, .37, 2.7, 1), (2.2, .905, .0, .560, .29, 3, .95), (.96, .90, .0, .555, .27, 3, .95), (.95, .90, .10, .553, .35, 3, .95), (.1, .88, .19, .51, .43, 2.8, .98), (-.9, .84, .30, .39, .51, 2.5, 1), (-1.8, .79, .40, .21, .57, 2.2, 1.05), (-2.35, .74, .48, .06, .61, 2, 1.2), (-2.44, .68, .56, .01, .62, 2, 1.4)])
TX = 3.95
TIP = Body([(1.35, .97, .86, .10, .915, 2.6, 1.6), (1.28, 1.01, .78, .16, .89, 2.6, 1.3), (.9, 1.035, .64, .215, .83, 2.8, 1.1), (.4, 1.03, .58, .235, .78, 3, 1), (-.1, .99, .60, .20, .78, 2.8, 1), (-.5, .93, .67, .12, .79, 2.5, 1.1), (-.68, .87, .74, .02, .80, 2.2, 1.4)])
INFO = dict(R=1.40, hoodc=2.8); OWN = dict(fus=(2, -2.6, -1.0), fin=(1, 2.1, 3.3))
def flare(p, a, b, w, t, sw, seg):
    """A strut that spreads into the wing at either end."""
    a, b = A(a, float), A(b, float); d = b-a; n = 14 if p.hi else 6; an = np.arange(n+1)*2*PI/n; G = []
    for k, m, q in ((0, 2.6, 1.7), (.05, 1.9, 1.5), (.13, 1.25, 1.15), (.25, 1, 1), (.75, 1, 1), (.87, 1.25, 1.15), (.95, 1.9, 1.5), (1, 2.6, 1.7)): c = a+d*k; G.append(np.stack([c[0]+.5*t*q*np.sin(an), np.full(n+1, c[1]), c[2]+.5*w*m*np.cos(an)], -1))
    p.h(facing(sheet(A(G)), lambda m_: (m_-a-d*((m_[:, 1:2]-a[1])/d[1]))*[1, 0, 1]), sw, seg, 60)
def build(p):
    p.meet = True; p.seatTag = 23
    p.fuselage(BODY, tail=-2.02, cuts=[(-.32, .26, .30, 'top'), (-1.72, -1.02, .29, 'top')]); p.cowl(COWL, lip=.88, engine=dict(z=2.72, r=.62, n=9, y=2.29, hub=.24))
    p.wing(LW, body=BODY, fillet=dict(aft=-.10, fore=.04, up=.10, dn=.03, bulge=.35)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False); p.hinges(UW, (2.7, 3.6, 4.5), AIL, lambda x: 'wingOutR', 'lower')
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    p.pit(BODY, -.32, .26, .30, 1.95, seat=(-.12, 2.28)); p.screen(.44, 2.86, .25, .26, .18); p.man((0, 3.02, -.04)); p.loft([(-.34, 0, 2.86, .20, .13, 2.2), (-.50, 0, 2.85, .19, .12, 2.2), (-.80, 0, 2.80, .13, .06, 2.1), (-1.0, 0, 2.77, .03, .02, 2)], 'upper', half=False)
    p.pit(BODY, -1.72, -1.02, .29, 1.90, seat=(-1.30, 2.18), panel=False, stick=False); p.man((0, 2.90, -1.24), -1); p.rear_gun((0, 2.92, -1.50), .86, ring=.25, ringy=-.20)
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.015)); f = lambda z, y: (float(BODY.side(z, y))-.03, y, z)
    flare(p, W_(LW, 3.30, .66, 1), W_(UW, 3.42, 1.04, -1), .23, .070, 'upper', 'wingOutR')
    p.strut(f(1.62, 2.72), W_(UW, .82, 1.30, -1), .17, .060, 'upper', k=12); p.strut(f(.72, 2.68), W_(UW, .82, .74, -1), .12, .050, 'upper', k=12)
    for a, b in ((W_(LW, 1.66, .98, 1), W_(UW, 3.36, 1.10, -1)), (W_(LW, 1.66, .40, 1), W_(UW, 3.36, .96, -1)), (W_(UW, 1.66, 1.20, -1), W_(LW, 3.24, .72, 1)), (W_(UW, 1.66, .80, -1), W_(LW, 3.24, .58, 1))): p.wire(a, b, .006, 'wingOutR', True)
    p.guns(LW, (), lambda x: 'body'); g = [(.62, 3.36)]; p.meta['guns'] = [[s_*.62, 3.30, 2.2] for s_ in (1, -1)]; p.h(tube([(.62, 3.30, 1.45), (.62, 3.30, 2.12)], .016, 8 if p.hi else 5), 'metal', tag=7)
    if p.hi: p.h(box((.62, 3.31, 1.45), (.06, .09, .34)), 'metal', tag=7)
    p.lights(UW, 5.2); p.pitot(UW, 4.2, out=.36, side=-1, seg='wingOutL'); p.stab(S); p.fin(F); [p.strut((.15, 2.08, z0), (1.15, 2.49, z1), .055, .022, 'lower', 'tail') for z0, z1 in ((-3.0, -3.06), (-3.35, -3.50))]
    p.pipe([(.50, 1.72, 2.24), (.60, 1.66, 2.10), (.61, 1.60, 1.90), (.61, 1.55, 1.66)], .058); p.mast((0, 3.44, .95), (0, 3.80, .90), .03); p.wire((0, 3.78, .90), (0, 3.74, -3.62))
    p.prop((0, 2.29, 3.30), 1.40, 3, spin=[(.10, -.10), (.105, -.02), (.098, .06), (.075, .13), (.04, .17), (.015, .182), (0, .184)], chord=.235, root=.20, tip=.5)
    p.pontoon(FLOAT, cleats=(3.8, 2.3, -1.7), rudder=(-2.40, .72, .36, .30))
    for z0, z1 in ((2.02, 1.86), (.42, .40)):
        p.strut((.33, .80, z0), (.44, 1.64, z1), .19, .080, 'lower', k=12)
        if p.hi: p.loft([(z0+.24, .33, .86, .004, .04), (z0+.12, .33, .87, .075, .075), (z0-.06, .33, .87, .085, .080), (z0-.26, .33, .86, .004, .04)], 'lower')
    for a, b in (((.36, .92, 1.92), (.44, 1.58, .50)), ((.44, 1.58, 1.80), (.36, .92, .50))): p.wire(a, b, .007, half=True)
    if p.hi: [p.w(tube([(-.32, .92, z0), (.42, 1.58, z1)], .007, 4, False)*[k, 1, 1], 'metal', tag=7) for z0, z1 in ((2.02, 1.86), (.42, .40)) for k in (1, -1)]
    p.tipfloat(TIP, TX, cleats=(1.0,)); u = lambda x, z: tuple(LW.pt(x, z, -1, .02)); p.strut((TX, 1.0, .86), u(TX, .90), .080, .034, 'lower', 'wingOutR'); p.strut((TX, .96, .06), u(TX, .16), .080, .034, 'lower', 'wingOutR'); p.strut((TX-.06, 1.0, .84), u(TX-.60, .86), .050, .022, 'lower', 'wingOutR'); p.strut((TX-.06, .96, .08), u(TX-.60, .18), .050, .022, 'lower', 'wingOutR'); p.wire((TX, 1.0, .82), u(TX, .20), .006, 'wingOutR', True); p.wire((TX, .98, .10), u(TX, .86), .006, 'wingOutR', True)
    x = 2.30; y = float(LW.at(x, .62, -1)); p.rack((x, y, .62), h=.10, long=.50, r=.12, half=True, seg='wingOutR'); p.bomb((x, y-.21, .62), 1.06, .120, 'store', pair=True)
    p.meta.update(span=11.0, stand=[((0, 2.0), 0), ((0, 1.2), 0)], mid=0, tip=(5.4, 3.61, 1.0), cuts=dict(root=ROOT, clip=CLIP, tail=-2.02, y=1.68, z=.6, ty=2.2, reach=.35), nose=(0, 2.29, 3.6), exhaust=[(.61, 1.55, 1.62), (-.61, 1.55, 1.62)], eye=(0, 3.06, .02))
RED = hx(0xa62a24)
class Paint(sk.Paint):
    UP, LOW = hx(0x46543a), hx(0x8fafbe); BLADE = hx(0x2a2c2e); TIP = None; SPIN = hx(0x2f3a28); SW = dict(cowl=UP, hub=hx(0x8b8e90), lower=hx(0x89a8b6)); wear = .9
    frames = (1.65, 1.0, .32, -.38, -.96, -1.76, -2.02, -2.6, -3.2); stringers = ((-.45, -3.6, 2.1), (.05, -3.6, 2.1), (.45, -3.4, 2.1)); belts = (1.35, .68, .0, -.66, -1.35, -1.9, -2.3, -2.9); boxes = ((-2.5, -2.1, -.1, .22), (1.15, 1.6, -.25, .1), (.4, .8, .5, .7))
    def line_y(s, z): return np.interp(z, [-3.8, -2, 0, 3.2], [2.20, 2.06, 1.92, 1.92])+.03*np.sin(z*2.6)
    def on_fus(s, k): s.fuselage(k); k.ribs(k.v, np.arange(-.6, .7, .16), k.z < .5, .05, .010); g = 1 if not k.right else -1; s.soot(k, 1.7, 1.60, .10, 2.0, 0, .05); sk.redstar(k, k.t-1.98*g, k.y-2.22, .31, RED, 0); k.mix(sk.WHITE, sk.stamp(CODE, k.t-1.30*g, k.y, .30, 0, 2.18))
    def on_cowl(s, k): [k.line(k.v-v, k.z > 2.25) for v in (-.7, .25, 1.0)]; k.seam(k.z-2.80, k.v)
    def on_float(s, k): top = k.edge(.62+.03*np.sin(k.z*2.2)-k.y, .05); k.mix(s.UP, top); s.hull(k, (3.8, 3.1, 2.4, 1.6, .95, .2, -.6, -1.4), .38)
    def on_tipfloat(s, k): k.mix(s.UP, k.edge(.86-k.y, .05)); s.hull(k, (.9, .4, -.1), None)
    def cloth(s, k, w, up, u): s.surf(k, w, up, spars=(.13, .62), flap=None if u else (.85, 4.5, FL), ail=(2.3, 4.8, AIL) if u else None, fabric=.28)
    def on_wingU(s, k): s.cloth(k, LW, True, 0); s.tread(k, .8, 1.2, .0, 1.25)
    def on_wingL(s, k): s.cloth(k, LW, False, 0); sk.redstar(k, k.x-4.25, k.z-.62, .46, RED, 0)
    def on_upwU(s, k): s.cloth(k, UW, True, 1)
    def on_upwL(s, k): s.cloth(k, UW, False, 1)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.45), (3, -3.45)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.45), (3, -3.45)])
    def on_fin(s, k): s.fin(k, F, [(2.04, -3.60), (3.8, -3.62)], low=True); sk.redstar(k, k.z+3.66, k.y-2.98, .27, RED, 0)
CODE = sk.text_mask('4', squeeze=.85)
