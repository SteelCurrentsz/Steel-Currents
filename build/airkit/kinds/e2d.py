"""Northrop Grumman E-2D Advanced Hawkeye: a turning dome of 24 feet on its pylon, two eight-bladed
airscrews of scimitar blades, four fins, and wings that twist and lie back along her sides.
Off the published three-view, and photographs in flight and on deck."""
from jets import *
import skin as sk
from skin import hx, WHITE
PLANE = Jet
def E(z, t, b, w, m, sq=1.0): d = [(0, 1), (.40, .955), (.74, .76), (.95, .40)]; return (z, [(w*x, m+(t-m)*y) for x, y in d]+[(w, m)]+[(w*x*(1+.05*(x < .9)*(x > 0)), m+(b-m)*y) for x, y in d[::-1]])
BODY = Shell([E(8.78, 1.96, 1.90, .02, 1.93), E(8.70, 2.09, 1.76, .17, 1.93), E(8.50, 2.24, 1.63, .33, 1.94), E(8.1, 2.42, 1.49, .53, 1.96), E(7.6, 2.58, 1.375, .73, 1.99), E(7.26, 2.67, 1.33, .83, 2.01), E(6.92, 2.94, 1.30, .905, 2.06), E(6.62, 3.16, 1.275, .95, 2.12), E(6.25, 3.28, 1.255, .98, 2.18), E(5.4, 3.33, 1.23, 1.02, 2.22), E(3.5, 3.31, 1.20, 1.04, 2.22), E(0, 3.31, 1.18, 1.04, 2.22), E(-3.0, 3.31, 1.20, 1.03, 2.22), E(-4.6, 3.31, 1.31, .96, 2.26), E(-6.2, 3.28, 1.50, .74, 2.36), E(-7.4, 3.31, 1.74, .46, 2.48), E(-8.2, 3.27, 1.98, .25, 2.56), E(-8.55, 3.16, 2.14, .13, 2.60)], wide=4, dens=[1]*8)
NX = 3.24
def sec(z, t, b, w, sq=2.6): m, h = (t+b)/2, (t-b)/2; return (z, [(NX+w*np.sign(math.sin(a))*abs(math.sin(a))**(2/sq), m+h*np.sign(math.cos(a))*abs(math.cos(a))**(2/sq)) for a in np.arange(12)*PI/6])
NAC = Ring([sec(3.90, 3.56, 2.66, .45, 2.0), sec(3.55, 3.63, 2.28, .49, 2.2), sec(3.0, 3.66, 1.94, .515, 2.6), sec(2.0, 3.66, 1.70, .52, 3), sec(.6, 3.60, 1.62, .51, 3), sec(-.3, 3.42, 1.72, .47, 2.8), sec(-1.0, 3.20, 1.98, .39, 2.4)], dens=[1]*12)
ROOT, CLIP = .85, 4.02
W = Surf([(.85, 2.12), (4.02, 1.74), (12.28, .74)], [(.85, -1.62), (4.02, -1.35), (12.28, -.66)], [(.85, 3.36), (4.02, 3.45), (12.28, 3.69)], [(.85, .135), (4.02, .13), (12.28, .11)], ROOT, 12.28, CLIP, (11.9, .06, 2.2, 6), 0, .3, .02)
S = Surf([(0, -6.55), (3.82, -6.88)], [(0, -8.62), (3.82, -8.62)], [(0, 3.30), (3.82, 4.20)], .10, .0, 3.82, None, None, 0, 0, 0)
FX, FY, CANT = 3.80, 4.20, -.205
F = Fin([(2.20, -7.72), (3.4, -7.02), (4.24, -6.88), (5.50, -7.34)], [(2.20, -8.62), (5.50, -8.62)], 2.20, 5.50, None, .085, 0)
F2 = Fin([(3.70, -6.86), (5.05, -7.38)], [(3.70, -8.36), (5.05, -8.36)], 3.70, 5.05, None, .085, 0)
FLAP = [(1.1, -.62), (4.0, -.52), (6.7, -.44)]; AIL = [(6.7, -.44), (11.8, -.16)]
DOME = (0, 5.56, -1.50)
INFO = dict(R=1, hoodc=2.45, crew=[(6.55, 2.88)], cant=dict(fin=(FX, FY, CANT), dorsal=(1.72, 3.70, CANT), dorsalI=(1.72, 3.70, CANT))); OWN = dict(fus=(2, -5.4, -1.8), fin=(2, -8.62, -6.8), finI=(2, -8.62, -6.8)); FINE = dict(dome=.55, fus=.95)
def foldm():      # her outer panel laid back along her side, its upper face outward, its leading edge down
    M = np.stack([unit(A([.035, -.02, -1.])), unit(A([1., .05, .035])), A([0, 0, 0.])], -1); M[:, 1] -= M[:, 0]*(M[:, 0] @ M[:, 1]); M[:, 1] = unit(M[:, 1]); M[:, 2] = np.cross(M[:, 0], M[:, 1]); a = math.acos((np.trace(M)-1)/2); return unit(A([M[2, 1]-M[1, 2], M[0, 2]-M[2, 0], M[1, 0]-M[0, 1]])), a
def build(p):
    p.fuselage(BODY, tail=-4.4, gap=.52, nq=28); p.hoodc = 2.45
    if p.hi: p.hatch('mainbay', [(NX-.26, 2.62), (NX+.26, 2.62), (NX+.26, -.12), (NX-.26, -.12)], 2.75, y=(1.5, 2.1), only=('nac',), doors=[dict(poly=[(NX-.26, 2.62), (NX, 2.62), (NX, -.12), (NX-.26, -.12)], at=(NX-.26, 1.72, 1.2), axis=(0, 0, 1), open=-1.45), dict(poly=[(NX, 2.62), (NX+.26, 2.62), (NX+.26, -.12), (NX, -.12)], at=(NX+.26, 1.72, 1.2), axis=(0, 0, 1), open=1.45)]); p.hatch('nosebay', [(0, 7.62), (.30, 7.62), (.30, 5.62), (0, 5.62)], 1.92, y=(1.1, 1.5), doors=[dict(poly=[(0, 7.62), (.30, 7.62), (.30, 5.62), (0, 5.62)], at=(.30, 1.32, 6.6), axis=(0, 0, 1), open=1.5)])
    p.skin(NAC, 'nac', n=24, gap=.6); R = NAC.at(NAC.hi, NAC.ts(24 if p.hi else 8)); p.h(facing(fan(A([NX, 3.11, 3.9]), R), (0, 0, 1)), 'metal'); R = NAC.at(NAC.lo, NAC.ts(24 if p.hi else 8)); k = len(R); c = A([NX, 2.60, -1.0]); t = np.arctan2(R[:, 1]-c[1], R[:, 0]-c[0]); q = np.stack([c[0]+.27*np.cos(t), c[1]+.36*np.sin(t), np.full(k, -1.16)], -1); g = lambda e, z: c+(q-c)*[e, e, 1]+[0, 0, z]; p.h(facing(sheet(A([R, q, g(.9, 0), g(.86, .55)])), lambda m: np.where((np.hypot((m[:, 0]-c[0])/.27, (m[:, 1]-c[1])/.36) > .97)[:, None], 1, -1)*(m-c)*[1, 1, 0]+[0, 0, -.12]), 'nozzle', 'body', 30, 3); p.h(facing(fan(c+[0, 0, .4], g(.86, .55)), (0, 0, -1)), None, tag=22)
    p.loft([(3.72, NX, 2.50, .29, .15, 3), (3.4, NX, 2.48, .34, .22, 3), (2.6, NX, 2.36, .42, .42, 3), (1.8, NX, 2.3, .44, .5, 3)], 'nose', mouth=.03, n=18 if p.hi else 8)      # what her engine breathes by, under its spinner
    p.wing(W, n=10 if p.hi else 4); p.slab(S); p.canted(lambda: p.fin(F, both=True), FX, FY, CANT); p.canted(lambda: p.fin(F2, both=True), 1.72, 3.70, CANT, 'dorsal')
    p.hinges(W, (1.6, 5.2), FLAP, lambda x: 'wingInR' if x < CLIP else 'wingOutR', 'lower', r=.05, long=.55); p.hinges(W, (6.6, 8.4, 10.2, 11.6), AIL, lambda x: 'wingOutR', 'lower', r=.035, long=.4); p.lights(W, 12.1)
    nm = 'propR'; pc = (NX, 3.11, 4.12)
    p.rotor(nm, pc, (0, 0, 1), 2.06, 8, .30, .34, 1, hub=(.30, .12), sweep=.30, tipw=.95, coll=.55, twist=.45, sw='rotor', tip='rotortip', cuff=.06, half=True, taper=lambda q: 1.0+.25*math.sin(PI*min(1, q*1.1))-.45*q**4, tab=False)
    p.h(lathe([(0, .54), (.10, .52), (.20, .44), (.295, .28), (.335, .06), (.34, -.16), (.0, -.17)], pc, 'z', 22 if p.hi else 9), 'nose', nm, 50)
    # the dome, her set's aerials in it, and what carries it
    D = A(DOME, float); n = 40 if p.hi else 14; pr = [(0, .40), (.8, .385), (1.8, .33), (2.8, .215), (3.4, .105), (3.62, .04), (3.66, 0), (3.62, -.04), (3.4, -.105), (2.8, -.215), (1.8, -.33), (.8, -.385), (0, -.40)]; pr = pr if p.hi else pr[::3]; T = lathe(pr, D, 'y', n); p.put(p.W, T, 0, 'rotorD', 'dome', 60, np.stack([T[..., 0], -T[..., 2]], -1)); p.move('rotorD', kind='prop', at=D.tolist(), axis=[0, 1, 0], R=3.66, rate=.012)
    p.w(lathe([(0, .60), (.22, .56), (.34, .46), (.40, .34)], D, 'y', 18 if p.hi else 7), 'upper', 'rotorD', 60)
    G = [np.stack([np.concatenate([w*np.sin(np.linspace(0, PI, 9)), -w*np.sin(np.linspace(0, PI, 9))[::-1][1:]]), np.full(17, y), np.concatenate([np.linspace(za, zb, 9), np.linspace(zb, za, 9)[1:]])], -1) for y, za, zb, w in ((3.28, -.35, -3.35, .30), (3.75, -.45, -3.2, .22), (4.05, -.50, -3.25, .20), (4.45, -.72, -2.98, .20), (5.24, -.72, -2.95, .22))]; p.w(facing(sheet(A(G)), lambda m: m*[1, 0, 0]+[0, 0, 1e-3]*(m[:, 2:]+1.8)), 'upper', 'body', 45)
    for a, b in (((.18, 4.30, -.95), (.74, 3.30, -.30)), ((.18, 4.20, -2.95), (.70, 3.10, -3.75))): p.h(tube([a, b], .060, 10 if p.hi else 5), 'upper'); p.h(lathe([(.0, .10), (.09, .06), (.14, -.02), (.14, -.12)], b, 'y', 10), 'upper') if p.hi else 0
    p.loft([(4.55, 0, 3.52, .36, .20, 3.4), (4.30, 0, 3.50, .43, .27, 3.4), (3.2, 0, 3.46, .45, .30, 3), (2.0, 0, 3.38, .42, .26, 2.6), (.9, 0, 3.28, .30, .12)], 'upper', half=False, mouth=.03, n=20 if p.hi else 8)      # the great cooler on her back
    p.w(turned(lathe([(0, .0), (.0, .0)], (0, 0, 0), 'z', 3))[:0], 'upper')
    # her crew's windows
    for C, h, n_ in (([(7.24, .05), (7.12, .50), (6.72, .46), (6.80, .05)], 'top', (4, 4)), ([(7.06, .56), (6.66, .845), (6.46, .70), (6.70, .51)], 'top', (4, 4)), ([(6.50, 2.52), (5.98, 2.52), (5.98, 3.04), (6.36, 3.04)], 'side', (4, 4)), ([(6.32, .10), (6.32, .52), (5.85, .52), (5.85, .10)], 'top', (3, 3))): p.pane(BODY, C, h, n=n_)
    p.pane(BODY, [(1.6, 2.45), (1.25, 2.45), (1.25, 2.80), (1.6, 2.80)], n=(2, 2)); p.pane(BODY, [(-1.55, 2.45), (-1.9, 2.45), (-1.9, 2.80), (-1.55, 2.80)], n=(2, 2))
    p.leg((NX, 2.12, .15), (NX, .43, .22), .43, .24, -1.60, (1, 0, 0), rk=.10, slide=.52, lx=NX-.0, link=-1, braces=[((NX, 2.10, 1.2), .50, .045)]) if False else p.leg((NX-.10, 2.12, .15), (NX+.12, .43, .22), .43, .22, -1.60, (1, 0, 0), rk=.10, slide=.52, lx=NX-.11, link=1, braces=[((NX-.10, 2.10, 1.15), .50, .045)])
    p.noseleg((0, 1.75, 7.32), (0, .30, 7.36), .30, .11, 1.58, twin=.19, rk=.09, slide=.52, bar=True, light=(.42,), stow=False)
    p.hook((0, 1.52, -6.0), (0, 1.92, -8.3), r=.04)
    if p.hi:
        p.loft([(5.25, -1.17, 2.10, .16, .25, 4), (5.15, -1.17, 2.10, .19, .28, 4), (4.55, -1.15, 2.10, .19, .27, 4), (4.0, -1.05, 2.10, .10, .2, 3)], 'upper', half=False, mouth=.03, n=16)
        for z, h in ((5.0, -.24), (4.1, -.24), (2.8, -.26), (-.4, -.24), (-2.2, -.26)): p.blade_aerial((0, float(BODY.low(z)), z), h, .22, sw='lower')
        for z in (5.6,): p.blade_aerial((0, float(BODY.top(z)), z), .32, .24)
        for y in (0,): p.w(tube([(0, 1.70, 8.62), (0, 1.62, 8.66)], .03, 6), 'metal', tag=7)
        p.h(tube([(.80, 2.10, 7.40), (.93, 2.08, 7.42), (.94, 2.08, 7.72)], [.020, .014, .009], 8), 'metal', tag=7); [p.h(lathe([(0, .02), (.05, .012), (.07, -.02)], (float(BODY.side(z, 1.9))+.0, 1.9, z), 'x', 10), 'metal', tag=7) for z in (3.0, -1.2)]
        p.h(tube([(3.70, 4.30, -6.9), (1.05, 3.05, -3.2)], .006, 4), 'metal', tag=7); p.w(tube([(0, 3.62, 5.5), (0, 4.35, -.62)], .006, 4), 'metal', tag=7) if False else None
    ax, up = foldm()
    p.meta.update(span=24.56, stand=[((.43, .22), .43), ((.30, 7.36), .30)], mid=0, tip=(12.2, 3.69, .1), cuts=dict(root=2.3, clip=CLIP, tail=-4.4, y=3.42, z=.3, ty=2.4, reach=.5), nose=(0, 1.93, 8.78), guns=[], exhaust=[(NX, 2.6, -1.2), (-NX, 2.6, -1.2)], eye=(.42, 2.92, 6.35), fold=dict(at=(CLIP+.22, 3.12, -.70), axis=ax.tolist(), up=up))
class Paint(sk.Paint):
    UP, LOW = hx(0x8d9394), hx(0x9a9f9f); SW = dict(bay=hx(0xdadcd8), leg=hx(0xdadcd8), duct=hx(0x7d807e), engine=hx(0x4b4d4e), doorin=hx(0xdadcd8), wheel=hx(0xd0d2cf), nose=hx(0x1f2325), rotor=hx(0x202325), rotortip=hx(0x9a9da0), nozzle=hx(0x5d564e)); wear = .7; ICE = hx(0x25292b)
    frames = (8.35, 7.7, 6.0, 5.2, 4.4, 3.4, 2.4, 1.0, -.4, -1.7, -3.0, -4.4, -5.6, -6.8, -7.8); belts = (6.9, 5.6, 4.8, 3.9, 2.9, 1.7, .3, -1.1, -2.4, -3.7, -5.0, -6.2); stringers = ((.42, -7, 6), (-.35, -7, 8), (-.95, -6, 7)); boxes = ((2.5, 3.5, -.72, .36), (4.5, 5.1, -.2, .2), (-.3, .5, -.8, -.45), (-3.9, -3.2, -.7, -.3), (1.0, 1.8, -.8, -.45))
    def on_fus(s, k):
        s.fuselage(k); k.mix(s.ICE, k.edge(8.50-k.z)); k.seam(k.z-8.5, k.v); k.mix(hx(0x23282b), k.edge(np.maximum(np.abs(k.z-7.42)-.26, np.abs(k.x)-.62))*(k.n[:, 1] > .3)*.85)
        t = lambda z: k.t-(-z if not k.right else z); on = np.abs(k.n[:, 0]) > .3; lo = hx(0x22262a); k.mix(lo, sk.stamp(NAVY, t(-4.35), k.y, .46, 0, 2.52)*on); sk.star(k, t(-2.75), k.y-2.52, .36, blue=hx(0x26304a), white=hx(0xd9dcdc), red=hx(0x8d2f30), bars=True, on=on) if False else sk.star(k, t(-2.70), k.y-2.52, .34, blue=hx(0x343b45), white=hx(0xb4b9ba), bars=True)
        k.mix(hx(0xa52a2a), k.edge(np.abs(k.z-4.12)-.035)*(k.y > 1.5)*.9)
    def on_nac(s, k): k.c[:] = s.LOW; [k.seam(k.z-z, k.v) for z in (3.3, 2.6, 1.6, .4, -.5)]; [k.rivets(k.z-z, k.v, off=0) for z in (3.0, 2.1, 1.0, 0)]; [k.box(k.z, k.v, a, a+.7, b, b+.5) for a, b in ((1.7, .4), (.6, .4), (1.7, -.9), (.5, -.9))]; k.mix(hx(0xa52a2a), k.edge(np.abs(k.z-3.72)-.02)); k.streak += np.clip((-.2-k.z)/.8, 0, 1)*.6; k.mix(s.sw['nose'], k.edge(3.83-k.z))
    def surfs(s, k, W, up, **a): s.surf(k, W, up, **a); X = np.clip(k.x, W.root, W.tip-.02); d = W.le(X)-k.z; k.mix(s.ICE, k.edge(d-np.interp(X, [W.root, W.tip], [.24, .15]))); k.line(d-np.interp(X, [W.root, W.tip], [.24, .15]), w=.004)
    def on_wingU(s, k): s.surfs(k, W, True, ribs=np.arange(1.4, 12, .62), flap=(1.1, 6.7, FLAP), ail=(6.7, 11.8, AIL)); sk.star(k, k.x-9.4, k.z-.05, .52, blue=hx(0x343b45), white=hx(0xb4b9ba), bars=True); s.tread(k, 1.1, 2.6, -.5, 1.6)
    def on_wingL(s, k): s.surfs(k, W, False, ribs=np.arange(1.4, 12, .62), flap=(1.1, 6.7, FLAP), ail=(6.7, 11.8, AIL)); sk.star(k, k.x-9.8, k.z-.05, .46, blue=hx(0x343b45), white=hx(0xb4b9ba), bars=True)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -7.95), (4, -8.02)], False, .5); X = np.clip(k.x, 0, 3.8); k.mix(s.ICE, k.edge(S.le(X)-k.z-.14))
    def on_stabL(s, k): s.on_stabU(k)
    def fins(s, k): s.fin(k, F, [(2.2, -8.10), (5.5, -8.14)], False, .5); Y = np.clip(k.y, F.lo, F.hi-.02); k.mix(s.ICE, k.edge(F.le(Y)-k.z-.13))
    def on_fin(s, k): s.fins(k); r = 1 if k.right else -1; lo = hx(0x22262a); k.mix(lo, sk.stamp(AG, (k.z+7.80)*r, k.y, .50, 0, 4.90)); k.mix(lo, sk.stamp(NO, (k.z+7.90)*r, k.y, .16, 0, 5.32)); k.mix(lo, sk.stamp(VAW, (k.z+7.95)*r, k.y, .15, 0, 3.55))
    def on_finI(s, k): s.fins(k)
    def on_dorsal(s, k): s.fin(k, F2, [(3.7, -7.90), (5.05, -7.98)], False, .5); Y = np.clip(k.y, F2.lo, F2.hi-.02); k.mix(s.ICE, k.edge(F2.le(Y)-k.z-.13))
    on_dorsalI = on_dorsal
    def on_dome(s, k):
        k.c[:] = hx(0xa3a8a7); r = np.hypot(k.x, k.z-DOME[2]); k.mix(s.UP*.93, k.edge(np.abs(k.x)-.42)); k.seam(np.abs(k.x)-.42, k.z); k.line(r-3.42, w=.006); [k.line(np.abs(k.z-DOME[2])-a, np.abs(k.x) > .42, .004) for a in (.9, 1.9, 2.8)]; k.rivets(r-3.36, np.arctan2(k.x, k.z-DOME[2])*3.4, off=0); k.mix(s.ICE, k.edge(3.56-r)*.7)
T_ = lambda t, q=.9: sk.text_mask(t, squeeze=q); NAVY, AG, NO, VAW = T_('NAVY', 1), T_('AB', 1), T_('601'), T_('VAW-125')
