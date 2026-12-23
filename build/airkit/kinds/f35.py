"""Lockheed Martin F-35C: the Navy's, with the great wing whose tips fold. Two weapons bays, each
behind two doors of its own; an intake with a bump and no plate before it; one engine in a round
nozzle of saw-toothed petals. Off the programme's published three-views and Navy photographs."""
from jets import *
import skin as sk
from skin import hx
PLANE = Jet; UPY = .55
def Q(z, *P): return (z, [(x, y+UPY) for x, y in P])
def D(z, t, b, w, m, r=.5):       # her nose: a diamond with its faces blown out
    return Q(z, (0, t), (w*.34, t-(t-m)*.10*r/.5), (w*.64, t-(t-m)*.32), (w*.86, m+(t-m)*.32), (w, m), (w*.90, m-(m-b)*.30), (w*.72, m-(m-b)*.62), (w*.46, m-(m-b)*.87), (w*.22, b+.004), (0, b))
BODY = Shell([D(7.85, 1.262, 1.242, .010, 1.252), D(7.70, 1.32, 1.17, .085, 1.25), D(7.35, 1.45, 1.03, .225, 1.25), D(6.9, 1.585, .90, .370, 1.26), D(6.4, 1.71, .775, .480, 1.27), D(5.98, 1.82, .70, .560, 1.28),
 Q(5.3, (0, 1.84), (.25, 1.83), (.44, 1.75), (.58, 1.55), (.700, 1.30), (.64, 1.08), (.54, .83), (.38, .66), (.18, .60), (0, .595)),
 Q(4.4, (0, 1.88), (.28, 1.88), (.52, 1.80), (.72, 1.60), (.850, 1.33), (.80, 1.06), (.68, .76), (.48, .55), (.22, .50), (0, .495)),
 Q(3.6, (0, 1.92), (.29, 1.93), (.58, 1.84), (.83, 1.66), (.960, 1.35), (.92, 1.04), (.80, .68), (.56, .47), (.25, .43), (0, .425)),
 Q(2.92, (0, 1.96), (.29, 1.97), (.62, 1.86), (.90, 1.70), (1.06, 1.36), (1.02, 1.02), (.88, .62), (.62, .42), (.28, .385), (0, .38)),
 Q(2.86, (0, 2.365), (.24, 2.29), (.52, 1.96), (.90, 1.71), (1.07, 1.36), (1.03, 1.02), (.89, .62), (.63, .42), (.28, .38), (0, .375)),
 Q(2.16, (0, 2.33), (.25, 2.26), (.55, 1.95), (.93, 1.72), (1.16, 1.36), (1.10, 1.02), (.96, .60), (.68, .39), (.30, .35), (0, .35)),
 Q(2.12, (0, 2.33), (.26, 2.26), (.60, 1.985), (1.13, 1.665), (1.735, 1.33), (1.575, .99), (1.33, .52), (.98, .325), (.42, .305), (0, .34)),
 Q(1.0, (0, 2.28), (.28, 2.20), (.66, 1.95), (1.18, 1.63), (1.765, 1.32), (1.625, .99), (1.40, .50), (1.03, .30), (.44, .285), (0, .31)),
 Q(-.8, (0, 2.20), (.30, 2.13), (.72, 1.89), (1.22, 1.59), (1.785, 1.30), (1.665, .99), (1.45, .49), (1.07, .285), (.46, .275), (0, .30)),
 Q(-2.4, (0, 2.10), (.32, 2.04), (.76, 1.83), (1.24, 1.55), (1.77, 1.28), (1.665, 1.00), (1.45, .53), (1.08, .315), (.48, .295), (0, .31)),
 Q(-3.8, (0, 1.98), (.34, 1.93), (.78, 1.76), (1.22, 1.51), (1.68, 1.26), (1.55, 1.03), (1.28, .66), (.95, .44), (.46, .38), (0, .365)),
 Q(-4.8, (0, 1.88), (.34, 1.835), (.74, 1.66), (1.10, 1.44), (1.48, 1.25), (1.30, 1.06), (1.02, .76), (.74, .54), (.38, .445), (0, .425)),
 Q(-5.52, (0, 1.80), (.32, 1.735), (.60, 1.545), (.78, 1.37), (1.00, 1.24), (.78, .98), (.64, .72), (.48, .56), (.25, .475), (0, .455))], wide=4, hard=(4,), dens=[.8, .8, .9, .9, .9, 1.1, 1.0, .8, .8])
def mouth(): return [(x, y+UPY, dz) for x, y, dz in ((1.03, 1.70, .12), (1.27, 1.585, .30), (1.56, 1.425, .50), (1.615, 1.32, .40), (1.50, 1.02, .02), (1.32, .68, -.40), (1.20, .53, -.52), (1.02, .50, -.58), (.955, .60, -.50), (1.02, 1.02, -.28), (1.065, 1.36, -.10), (1.02, 1.60, .04))]
NAC = Ring([(3.10, mouth()), (2.10, [(x, y+UPY) for x, y in ((1.00, 1.765), (1.30, 1.605), (1.68, 1.385), (1.725, 1.31), (1.575, .985), (1.345, .55), (1.18, .39), (.96, .335), (.85, .45), (.95, 1.02), (1.05, 1.36), (.92, 1.66))])], hard=(0, 2, 6, 8), dens=[1, 1, .8, 1, 1, .8, 1, .8, 1, 1, .8, .6])
ROOT, CLIP = 1.55, 4.55
W = Surf([(1.55, .86), (6.55, -2.55)], [(1.55, -5.13), (6.55, -4.02)], [(1.55, 1.29+UPY), (6.55, 1.31+UPY)], [(1.55, .046), (6.55, .036)], ROOT, 6.55, CLIP, None, 0, .2, .012, extra=(3.0,))
S = Surf([(1.12, -4.32), (4.0, -6.27)], [(1.12, -7.82), (4.0, -7.30)], [(1.1, 1.255+UPY), (4.0, 1.27+UPY)], .042, 1.14, 4.0, None, None, 0, 0, 0)
FX, FY, CANT = 1.44, 1.38+UPY, .345
F = Fin([(FY, -3.42), (FY+2.70, -6.00)], [(FY, -6.06), (FY+2.70, -7.36)], FY, FY+2.70, (FY+2.68, -6.7, 6, 6), .042, 0)
FLAP = [(1.55, -3.92), (4.55, -3.46)]; AIL = [(4.55, -3.46), (6.4, -3.38)]; SLAT = [(1.55, .10), (6.55, -2.92)]
HOOD = [(z, t+UPY, s+UPY, w) for z, t, s, w in ((5.98, 1.835, 1.82, .16), (5.75, 1.99, 1.82, .27), (5.4, 2.20, 1.825, .355), (5.0, 2.395, 1.835, .415), (4.6, 2.50, 1.85, .45), (4.2, 2.525, 1.87, .46), (3.7, 2.485, 1.89, .45), (3.2, 2.42, 1.92, .41), (2.86, 2.365, 1.95, .36))]
EY = 1.115+UPY
INFO = dict(R=1, hoodc=1.83+UPY, crew=[(4.35, 2.26+UPY)], cant=dict(fin=(FX, FY, CANT))); OWN = dict(fus=(2, -1.0, 7.2), fin=(2, -7.0, -4.2), finI=(2, -7.0, -4.2)); FINE = dict(fus=1.1)
B0, B1, X0, X1, XM = -2.02, 1.98, .40, 1.34, .84
def teeth(xa, xb, z, d, n=2): return [(xa+(xb-xa)*i/(2*n), z+(d if i % 2 else 0)) for i in range(2*n+1)]
def dr(xa, xb): return teeth(xa, xb, B1, .16, 1)+teeth(xb, xa, B0, -.16, 1)
low = lambda x, z: float(BODY.low(z, x))
def build(p):
    p.fuselage(BODY, tail=-4.05, gap=.46, nq=30); p.shut(BODY, BODY.lo); p.skin(NAC, 'nac', n=26, gap=.55); p.duct(NAC.at(3.10, NAC.ts(26 if p.hi else 10)), (1.06, 1.02+UPY, 2.16), .385, lip=.022, fan_n=20)
    p.nozzle((0, EY, -5.46), .635, .475, .86, n=15, saw=.13, seg='tail', half=False, throat=.66, deep=1.0, sw='nozzle')
    # the booms that carry her tail
    B = Ring([(z, [(x, y+UPY) for x, y in P]) for z, P in ((-4.0, ((1.50, 1.33), (1.56, 1.26), (1.42, 1.05), (1.10, .90), (.80, 1.0), (.90, 1.42))), (-5.2, ((1.34, 1.36), (1.40, 1.26), (1.28, 1.08), (1.02, .97), (.78, 1.04), (.86, 1.40))), (-6.10, ((1.26, 1.32), (1.31, 1.255), (1.22, 1.14), (1.06, 1.08), (.92, 1.14), (.96, 1.32))), (-6.42, ((1.20, 1.275), (1.22, 1.255), (1.19, 1.235), (1.11, 1.225), (1.04, 1.24), (1.06, 1.27))))], hard=(1,)); p.skin(B, 'boom', 'tail', n=14, gap=.6, cap=('upper', None))
    p.wing(W, n=10 if p.hi else 4); p.slab(S); p.canted(lambda: p.fin(F, both=True), FX, FY, CANT); p.hinges(W, (3.1,), FLAP, lambda x: 'wingInR', 'lower', r=.05, long=.6); p.hinges(W, (5.2,), AIL, lambda x: 'wingOutR', 'lower', r=.05, long=.5)
    p.canopy(HOOD, 5.98, 2.86, frames=[(2.89, .06)], rails=[(.02, .018, 5.95, 2.86)], aft=None, n=2.1, yc=1.83+UPY)
    if p.hi:
        zm = (B0+B1)/2
        p.hatch('bombbay', dr(X0, XM)[:3]+teeth(XM, X1, B1, .16, 1)[1:]+teeth(X1, XM, B0, -.16, 1)+teeth(XM, X0, B0, -.16, 1)[1:], 1.13+UPY, y=(.5, 1.45), ribs=.5, doors=[
            dict(poly=dr(X0, XM), at=(X0, low(X0, zm), zm), axis=(0, 0, 1), open=-1.62, kind='door', name='bayI'), dict(poly=dr(XM, X1), at=(X1, low(X1, zm), zm), axis=(0, 0, 1), open=1.66, kind='door', name='bayO')])
        p.hatch('mainbay', [(.74, -2.26), (1.56, -2.26), (1.46, -4.02), (.74, -4.02)], 1.17+UPY, y=(.6, 1.62), doors=[dict(poly=[(1.14, -2.26), (1.56, -2.26), (1.46, -4.02), (1.14, -4.02)], at=(1.53, .86+UPY, -3.1), axis=(.05, .0, 1), open=1.10), dict(poly=[(.74, -2.26), (1.14, -2.26), (1.14, -4.02), (.74, -4.02)], at=(.74, .33+UPY, -3.1), axis=(0, -.05, 1), open=-1.60)])
        p.hatch('nosebay', [(0, 5.36), (.29, 5.36), (.29, 3.30), (0, 3.30)], 1.10+UPY, y=(.8, 1.4), doors=[dict(poly=[(0, 5.36), (.29, 5.36), (.29, 3.30), (0, 3.30)], at=(.29, .54+UPY, 4.3), axis=(0, .06, 1), open=1.50)])
        # what is along the bays' roofs: the racks, their pipes and looms
        for x in (.62, 1.06): p.h(box((x, 1.10+UPY, zm), (.11, .07, 2.5)), 'bay'); p.h(tube([(x+.10, 1.11+UPY, B0+.1), (x+.10, 1.11+UPY, B1-.1)], .012, 5), 'metal', tag=7); p.h(tube([(x-.11, 1.115+UPY, B0+.1), (x-.11, 1.115+UPY, B1-.1)], .008, 5), 'red')
        for y in (.62, .74, .90): p.h(tube([(X0+.012, y+UPY, B0+.08), (X0+.012, y+UPY, B1-.08)], .011, 5), 'metal' if y != .74 else 'brass', tag=7)
        for z in (-1.3, -.2, .9): p.h(box((X0+.03, .98+UPY, z), (.06, .16, .34)), 'bay'); p.h(box((X1-.05, .82+UPY, z+.3), (.05, .14, .22)), 'metal', tag=7)
    p.leg((1.28, 1.02+UPY, -2.42), (1.80, .41, -2.16), .41, .14, 1.78, (1, 0, 0), rk=.092, slide=.52, lx=1.50, link=-1, braces=[((1.28, 1.05+UPY, -3.1), .55, .040)])
    p.noseleg((0, 1.02+UPY, 3.52), (0, .27, 3.74), .27, .085, -1.80, twin=.17, rk=.080, slide=.52, bar=True, brace=(0, 1.0+UPY, 3.30), light=(.40, .56), stow=False)
    # beneath: her hook's fairing, the sight in its facets, blades
    p.loft([(-2.35, 0, .30+UPY, .10, .02), (-2.9, 0, .22+UPY, .20, .12), (-3.6, 0, .19+UPY, .21, .16), (-4.4, 0, .30+UPY, .16, .15), (-5.1, 0, .45+UPY, .08, .08)], 'lower', half=False, k=3)
    if p.hi:
        V = [(0, .80, 6.62), (.10, .86, 6.62), (0, .60, 6.36), (.17, .72, 6.36), (0, .575, 6.02), (.19, .69, 6.02), (0, .64, 5.74), (.12, .69, 5.74)]; V = [(x, y+UPY-.035, z) for x, y, z in V]+[(x*1.05+.002, y+UPY+.12, z) for x, y, z in V]
        p.h(each(tris(V, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)]), (0, -1, .1)), 'lens', tag=2); p.h(each(tris(V, [(1, 9, 11, 3), (3, 11, 13, 5), (5, 13, 15, 7)]), (1, -.2, 0)), 'pane', tag=2)
        for z, h in ((-2.35, .30),): p.blade_aerial((0, float(BODY.top(z)), z), h, .30)
        for x, z, h in ((0, 2.6, -.16), (.0, -2.12, -.20)): p.blade_aerial((x, low(x, z), z), h, .30, .016, sw='lower')
        p.h(facing(tris([(.20, 2.055+UPY, 6.03-.55), (.05, 1.86+UPY, 6.12), (.0, 1.865+UPY, 6.12)], [(0, 1, 2)]), (0, 1, 0))[:0], 'upper') 
        p.h(lathe([(0, .010), (.05, .006), (.062, -.02)], (.30, 1.60+UPY, 6.26), 'z', 10), 'lens', tag=2)
    for x, z0, z1 in ((2.75, -3.2, -.75), (3.85, -3.3, -1.45)): p.pylon((x, float(W.at(x, (z0+z1)/2, -1))), z0, z1, .30, w=.12, seg='wingInR', rail=1.4)
    p.pylon((5.45, float(W.at(5.45, -2.9, -1))), -3.6, -2.2, .12, w=.09, seg='wingOutR'); p.loft([(-1.7, 5.45, 1.10+UPY, .03, .03), (-1.9, 5.45, 1.10+UPY, .05, .05, 3), (-4.1, 5.45, 1.10+UPY, .05, .05, 3), (-4.3, 5.45, 1.10+UPY, .03, .03)], 'lower', 'wingOutR', n=10)
    p.meta.update(span=13.1, stand=[((.41, -2.16), .41), ((.27, 3.74), .27)], mid=0, tip=(6.5, 1.31+UPY, -3.2), cuts=dict(root=ROOT, clip=CLIP, tail=-4.05, y=1.29+UPY, z=-2, ty=1.2+UPY, reach=.35), nose=(0, 1.25+UPY, 7.85), guns=[(0, .30+UPY, 2.4)], exhaust=[(0, EY, -6.4)], eye=(0, 2.33+UPY, 4.45), fold=dict(at=(CLIP, 1.38+UPY, -2.6), axis=(0, 0, 1), up=1.65), bay=(0, .7+UPY, 0))
class Paint(sk.Paint):
    UP, LOW = hx(0x676a69), hx(0x6b6e6d); SW = dict(bay=hx(0xdadcd8), leg=hx(0xd9dbd8), duct=hx(0x7d807e), engine=hx(0x4b4d4e), doorin=hx(0xdadcd8), wheel=hx(0xd0d2cf), nozzle=hx(0x6a655e), seal=hx(0x33312f), burner=hx(0x9b9184)); wear = .55
    ED = hx(0x808381)
    def tape(s, k, d, w=.028, on=True): k.mix(s.ED, k.edge(np.abs(d)-w)*on*.8); k.line(np.abs(d)-w, on, k=.45)
    def zig(s, k, a, b, z, d=.10, n=3, on=True):
        """A panel's edge drawn as teeth across her."""
        u = np.clip((k.v-a)/(b-a), 0, 1)*n; t = np.abs((u % 1)-.5)*2; s.tape(k, k.z-z-d*t, .018, on & (k.v > a) & (k.v < b))
    def on_fus(s, k):
        for z in (6.95, 5.98, 3.05, .9, -.7, -2.25, -4.05): s.tape(k, k.z-z, .022)
        for v, a, b in ((-.62, -4, 2.8), (.30, 3.1, 6.9), (-1.35, -3, 1.6)): s.tape(k, k.v-v, .018, (k.z > a) & (k.z < b))
        for z, a, b in ((4.9, .25, 1.0), (3.9, .25, 1.0), (.2, -1.35, -.62), (-1.6, -1.35, -.62), (-3.2, -1.3, -.3)): s.zig(k, a, b, z)
        k.mix(hx(0x585b5b), k.edge(6.95-k.z)); s.tape(k, k.z-6.95, .03)
        dn = (k.n[:, 1] < -.05) & (np.abs(k.x) < 1.6)
        for a in (X0, XM, X1): s.tape(k, k.x-a, .02, dn & (k.z < B1+.05) & (k.z > B0-.05))
        lo = hx(0x3f4241); m = lambda t, h, z, y, on=1: k.mix(lo, sk.stamp(t, k.t-(-z if not k.right else z), k.y, h, 0, y+UPY)*(np.abs(k.n[:, 0]) > .3)*on)
        m(NAVY, .22, 1.10, .80); m(VFA, .11, 1.10, .60); m(NUM, .30, 5.55, 1.12); m(BIG, .13, 6.45, 1.44)
        for x, z in ((.0, 0),): pass
    def on_nac(s, k): k.mix(s.ED, k.edge(np.maximum(0, 1)*(3.05+np.interp(k.y-UPY, [.5, .68, 1.02, 1.42, 1.6], [-.52, -.4, .02, .5, .3])-k.z)-.12)); s.tape(k, k.z-2.35, .02)
    def on_boom(s, k): s.tape(k, k.z+5.2, .02); k.mix(s.ED, k.edge(k.z+6.2))
    def edged(s, k, W, up):
        x, z = k.x, k.z; X = np.clip(x, W.root, W.tip-.01); L, T = W.le(X), W.te(X); k.mix(s.ED, k.edge(L-z-.16)); k.line(L-z-.16); k.mix(s.ED, k.edge(z-T-.10)); k.line(z-T-.10); k.mix(s.ED, k.edge(W.tip-x-.10)); k.line(W.tip-x-.10)
    def main(s, k, up):
        s.edged(k, W, up); k.line(k.z-table(FLAP)(k.x), (k.x < 4.55), .006); k.line(k.z-table(AIL)(k.x), (k.x > 4.55) & (k.x < 6.4), .006); k.line(k.z-table(SLAT)(k.x), w=.006); s.tape(k, k.x-4.55, .03); s.tape(k, k.x-3.1, .018, k.z > table(FLAP)(k.x)); f = (table(SLAT)(k.x)+table(FLAP)(k.x))/2; s.tape(k, k.z-f-.10*np.abs(((k.x*1.6) % 1)-.5)*2, .018, k.x < 6)
        sk.star(k, k.x-3.75, k.z+1.95, .40, blue=hx(0x454847), white=s.UP*1.05, bars=True) if (up) else sk.star(k, k.x-5.1, k.z+2.75, .25, blue=hx(0x454847), white=s.LOW*1.05, bars=True)
    def on_wingU(s, k): s.main(k, True); s.tread(k, 1.6, 2.4, -3, .4)
    def on_wingL(s, k): s.main(k, False)
    def on_stabU(s, k): s.edged(k, S, True); s.tape(k, k.x-2.4, .016)
    on_stabL = on_stabU
    def fins(s, k, r):
        y, z = k.y, k.z; Y = np.clip(y, F.lo, F.hi-.01); k.mix(s.ED, k.edge(F.le(Y)-z-.13)); k.line(F.le(Y)-z-.13); k.mix(s.ED, k.edge(z-F.te(Y)-.08)); h = np.interp(y, [F.lo, F.hi], [-5.42, -6.98]); k.line(z-h, w=.006); k.mix(s.ED, k.edge(F.hi-y-.09)); k.line(F.hi-y-.09)
        lo = hx(0x3a3d3c); k.mix(lo, sk.stamp(NJ, (z+5.75)*(1 if r else -1), y, .52, 0, 2.62+UPY)); k.mix(lo, sk.stamp(BUNO, (z+5.2)*(1 if r else -1), y, .09, 0, 1.72+UPY)); k.mix(lo, sk.stamp(NUM[:, :], (z+6.55)*(1 if r else -1), y, .16, 0, 3.30+UPY))
    def on_fin(s, k): s.fins(k, k.right)
    def on_finI(s, k): s.fins(k, not k.right)
    def glass(s, k): return np.clip(super().glass(k)*A([1.12, .98, .72]), 0, 1)
T_ = lambda s, q=.9: sk.text_mask(s, squeeze=q); NAVY, VFA, NUM, NJ, BUNO, BIG = T_('NAVY', 1), T_('VFA-101'), T_('105'), T_('NJ', 1), T_('168733  F-35C'), T_('CF-05')
