"""Besson MB.411: the Surcouf's own scout, made to be stowed in the drum behind her bridge: a low
strutted wing, one float, a small Salmson with its heads in the wind, and her rudder hung below her."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(2.22, 2.24, 1.52, .345, 1.88, 2, 2), (2.0, 2.30, 1.46, .400, 1.88, 2, 2), (1.6, 2.35, 1.40, .435, 1.87, 2.2, 2.3), (1.0, 2.385, 1.365, .450, 1.86, 2.5, 2.8), (.3, 2.39, 1.36, .445, 1.86, 2.6, 3), (-.5, 2.38, 1.375, .420, 1.86, 2.6, 3), (-1.4, 2.35, 1.41, .365, 1.86, 2.6, 3), (-2.3, 2.31, 1.46, .285, 1.86, 2.5, 2.8), (-3.1, 2.265, 1.53, .195, 1.87, 2.4, 2.6), (-3.75, 2.23, 1.60, .105, 1.88, 2.2, 2.4), (-4.02, 2.20, 1.65, .035, 1.90, 2, 2), (-4.08, 2.10, 1.76, .004, 1.92, 2, 2)])
ROOT, CLIP = .62, 1.70
W = Surf([(.3, 1.28), (5.0, 1.22)], [(.3, -.62), (.8, -.68), (5.0, -.62)], [(.3, 1.50), (.62, 1.51), (6, 1.80)], [(.3, .13), (6, .10)], ROOT, 5.995, CLIP, (4.95, .28, 2.5, 2.5), 2, .2, .03)
S = Surf([(0, -3.12), (1.5, -3.18)], [(0, -4.00), (.12, -4.06), (.30, -4.28), (1.5, -4.26)], [(0, 2.31), (2, 2.31)], .07, .03, 1.72, None, (1.35, -3.74, 2.6, 2.6), 0, 0, 0)
F = Fin([(.95, -3.62), (1.3, -3.36), (1.7, -3.02), (2.4, -3.30)], [(.90, -4.42), (1.2, -4.56), (2.0, -4.58), (2.4, -4.50)], .90, 2.50, (2.36, -3.98, 2.4, 2.4), .06)
AIL = [(2.4, -.24), (5.3, -.20)]
FLOAT = Body([(3.66, .62, .54, .02, .59, 2, 1.4), (3.50, .67, .38, .17, .54, 2.1, 1.2), (3.0, .71, .15, .315, .43, 2.4, 1.05), (2.3, .725, .03, .385, .32, 3, 1), (1.5, .725, .0, .395, .27, 3.4, .97), (.62, .72, .0, .39, .25, 3.4, .97), (.61, .72, .085, .388, .32, 3.4, .97), (-.2, .70, .16, .34, .39, 3.2, 1), (-1.1, .67, .25, .245, .44, 3, 1), (-1.9, .64, .32, .13, .47, 2.6, 1.1), (-2.10, .60, .38, .02, .48, 2.4, 1.3)])
TX = 4.42
TIP = Body([(1.30, .99, .90, .02, .95, 2, 1.5), (1.18, 1.05, .80, .12, .92, 2.2, 1.3), (.8, 1.085, .67, .20, .86, 2.6, 1.1), (.2, 1.09, .60, .225, .80, 3, 1), (-.3, 1.08, .63, .19, .81, 3, 1), (-.62, 1.05, .69, .12, .84, 2.8, 1.1), (-.70, 1.02, .74, .05, .86, 2.6, 1.3)])
INFO = dict(R=1.12, hoodc=2.3); OWN = dict(fus=(2, -2.6, -1.0), fin=(1, .95, 2.45))
def build(p):
    p.meet = True; p.seatTag = 23
    p.fuselage(BODY, tail=-1.90, cuts=[(.34, .90, .27, 'top'), (-.72, -.10, .27, 'top')])
    p.wing(W, body=BODY, fillet=dict(aft=-.05, fore=.04, up=.10, dn=.03, bulge=.35)); p.hinges(W, (3.0, 4.0, 5.0), AIL, lambda x: 'wingOutR', 'lower')
    # the Salmson, bare, its heads in the wind, and the ring that gathers its exhaust
    p.radial(z=2.36, r=.46, n=9, y=1.88, hub=.21); p.w(tube([(.30*math.sin(t), 1.88+.30*math.cos(t), 2.24) for t in np.linspace(0, 2*PI, 25)], .034, 8 if p.hi else 4, False), 'exhaust', tag=3); p.pipe([(.22, 1.66, 2.22), (.34, 1.46, 2.10), (.36, 1.40, 1.92), (.36, 1.37, 1.62)], .038)
    p.prop((0, 1.88, 2.72), 1.12, 2, spin=[(.085, -.14), (.090, -.04), (.082, .05), (.055, .12), (.025, .155), (0, .158)], chord=.185, root=.12, tip=.45, cuff=False)
    p.pit(BODY, .34, .90, .27, 1.55, seat=(.54, 1.80)); p.screen(1.06, 2.37, .23, .22, .16); p.man((0, 2.52, .62)); p.pit(BODY, -.72, -.10, .27, 1.55, seat=(-.50, 1.80), panel=False, stick=False); p.screen(.06, 2.37, .22, .18, .14); p.man((0, 2.50, -.42))
    p.loft([(.33, 0, 2.38, .16, .10, 2.2), (.20, 0, 2.38, .14, .07, 2.2), (.08, 0, 2.38, .06, .02, 2)], 'upper', half=False); p.loft([(-.73, 0, 2.38, .16, .10, 2.2), (-.95, 0, 2.375, .14, .08, 2.2), (-1.5, 0, 2.35, .04, .02, 2)], 'upper', half=False)
    if p.hi: p.w(box((0, 2.40, -.78), (.02, .02, .02)), 'metal')
    b = lambda z, y: (float(BODY.side(z, y))-.03, y, z); u = lambda x, z: tuple(W.pt(x, z, -1, .02))
    p.stab(S); p.fin(F); p.strut((.10, 1.72, -3.72), (.98, 2.28, -3.72), .045, .020, 'lower', 'tail'); p.lights(W, 5.6); p.pitot(W, 4.6, out=.34, side=-1, seg='wingOutL')
    # her float: one raked pair forward, a pair and a crossed pair aft, and struts out to her wings
    p.pontoon(FLOAT, cleats=(3.0, 1.6, -1.5), rudder=(-2.08, .60, .26, .26)); p.strut((.24, .69, 2.42), (.33, 1.44, 1.42), .105, .042, 'lower', k=12); p.strut((.24, .69, .92), (.34, 1.40, .84), .085, .036, 'lower'); p.strut((.24, .67, -.50), (.34, 1.42, -.42), .095, .040, 'lower', k=12)
    for z0, z1 in ((.90, .80), (-.46, -.34)): (p.strut((.28, .66, z0), tuple(A((.28, .66, z0))+(A(u(2.60, z1))-A((.28, .66, z0)))*((CLIP-.28)/(2.60-.28))), .075, .030, 'lower', 'wingInR'), p.strut(tuple(A((.28, .66, z0))+(A(u(2.60, z1))-A((.28, .66, z0)))*((CLIP+.004-.28)/(2.60-.28))), u(2.60, z1), .075, .030, 'lower', 'wingOutR'))
    for a, c in (((.27, .72, .86), (.34, 1.38, -.36)), ((.34, 1.38, .78), (.27, .70, -.44)), ((.27, .72, 2.3), (.34, 1.38, .90))): p.wire(a, c, .006, half=True)
    p.tipfloat(TIP, TX, cleats=(.9,)); p.strut((TX, 1.06, .84), u(TX, .82), .060, .026, 'lower', 'wingOutR'); p.strut((TX, 1.06, -.24), u(TX, -.20), .060, .026, 'lower', 'wingOutR'); p.strut((TX-.05, 1.06, .82), u(TX-.55, .78), .045, .020, 'lower', 'wingOutR'); p.strut((TX-.05, 1.06, -.22), u(TX-.55, -.18), .045, .020, 'lower', 'wingOutR'); p.wire((TX, 1.06, .8), u(TX, -.18), .006, 'wingOutR', True)
    x = 2.02; y = float(W.at(x, .38, -1)); p.rack((x, y, .38), h=.08, long=.36, r=.07, half=True, seg='wingOutR'); p.bomb((x, y-.145, .38), .70, .070, 'store', pair=True)
    p.meta.update(span=12.0, stand=[((0, 1.4), 0), ((0, .8), 0)], mid=0, tip=(5.9, 1.81, .3), cuts=dict(root=ROOT, clip=CLIP, tail=-1.90, y=1.52, z=.3, ty=1.9), nose=(0, 1.88, 3.0), guns=[], exhaust=[(.36, 1.37, 1.58)], eye=(0, 2.54, .68))
class Paint(sk.Paint):
    UP, LOW = hx(0xa2a8aa), hx(0xb1b6b7); BLADE = hx(0x6b4a30); TIP = None; SPIN = hx(0x8d9295); SW = dict(lower=hx(0xa5aaab)); wear = .7
    frames = (1.95, 1.45, .95, .28, -.05, -.78, -1.35, -1.90, -2.5, -3.1, -3.6); stringers = ((-.32, -3.9, 2.1), (.0, -3.9, 2.1), (.32, -3.7, 2.1)); belts = (1.7, 1.2, .6, .1, -.4, -1.05, -1.6, -2.2, -2.8, -3.35); boxes = ((-1.8, -1.45, -.1, .18), (1.05, 1.4, -.2, .1), (.4, .75, .35, .5))
    def on_fus(s, k): s.fuselage(k); g = 1 if not k.right else -1; s.soot(k, 1.7, 1.42, .06, 1.6, 0, .05, amount=.7); sk.cockade(k, k.t-1.42*g, k.y-1.88, .27)
    def on_float(s, k): s.hull(k, (3.0, 2.4, 1.8, 1.2, .61, .0, -.6, -1.3), .32)
    def on_tipfloat(s, k): s.hull(k, (.8, .3, -.2), None)
    def on_wingU(s, k): s.surf(k, W, True, spars=(.14, .62), ail=(2.4, 5.3, AIL), fabric=.32); s.tread(k, .62, .95, -.4, 1.1); sk.cockade(k, (k.x-4.7)*(-1 if k.right else 1), k.z-.32, .52)
    def on_wingL(s, k): s.surf(k, W, False, spars=(.14, .62), ail=(2.4, 5.3, AIL), fabric=.32); sk.cockade(k, (k.x-5.15)*(-1 if k.right else 1), k.z-.30, .42)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.78), (2, -3.78)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.78), (2, -3.78)])
    def on_fin(s, k):
        s.fin(k, F, [(.90, -4.02), (2.6, -4.02)], low=True); z0, z1 = -4.02, F.te(k.y); t = (z0-k.z)/np.maximum(z0-z1, .02)
        for i, c in enumerate((sk.FBLUE, sk.WHITE, sk.FRED)): k.mix(c, np.where((k.z < z0) & (t >= i/3) & (t < (i+1)/3+(i == 2)), 1., 0.))
