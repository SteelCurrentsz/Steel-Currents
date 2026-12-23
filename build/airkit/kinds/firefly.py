"""Fairey Firefly F.I: the Griffon over a deep chin radiator, four long cannon, her observer
under his own panes behind the wing, and Youngman flaps, which she lowers to slow and to turn. Her outer panels turn on their rear spar and lie
back along her, leading edge up, so her cannon clear the deck."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(5.40, 2.12, 1.33, .420, 1.72, 2, 2), (5.0, 2.165, 1.29, .455, 1.70, 2.1, 2.0), (4.4, 2.20, 1.10, .478, 1.64, 2.2, 2.1), (3.7, 2.23, .82, .488, 1.55, 2.2, 2.4), (3.0, 2.245, .73, .492, 1.48, 2.25, 2.4), (2.4, 2.26, .70, .492, 1.45, 2.25, 2.4), (1.90, 2.28, .705, .490, 1.45, 2.2, 2.4), (1.84, 2.49, .706, .490, 1.45, 2.0, 2.4), (1.2, 2.50, .725, .486, 1.45, 2.0, 2.4), (.5, 2.49, .765, .472, 1.46, 2.0, 2.35), (-.2, 2.455, .82, .444, 1.48, 2.0, 2.3), (-.5, 2.42, .85, .428, 1.49, 2.0, 2.25), (-1.2, 2.35, .92, .378, 1.52, 2, 2.1), (-2.0, 2.27, 1.005, .308, 1.56, 2, 2), (-2.8, 2.195, 1.09, .228, 1.61, 2, 2), (-3.6, 2.12, 1.185, .140, 1.65, 2, 2), (-4.3, 2.04, 1.31, .070, 1.67, 2, 2), (-5.0, 1.94, 1.47, .022, 1.69, 2, 2), (-5.25, 1.80, 1.62, .004, 1.7, 2, 2)])
ROOT, CLIP = .72, 2.28
W = Surf([(.4, 3.56), (3.0, 3.44), (5.0, 3.36)], [(.4, .64), (3.0, .90), (5.0, 1.24)], [(.4, 1.10), (2.28, 1.20), (6.78, 1.60)], [(.4, .165), (3, .14), (6.78, .095)], ROOT, 6.779, CLIP, (4.9, 2.52, 2.7, 2.3), 2, .2, curved=True)
S = Surf([(0, -2.92), (1.6, -3.02)], [(0, -4.06), (1.6, -4.0)], [(0, 2.05), (2.6, 2.05)], .09, .06, 2.60, None, (1.7, -3.52, 2.4, 2.6), 0, 0, 0)
F = Fin([(2.0, -3.0), (2.3, -3.28), (3.0, -3.76)], [(1.42, -5.05), (1.85, -5.46), (2.4, -5.28), (3.1, -4.98)], 1.42, 3.62, (3.05, -4.38, 2.3, 2.3), .085)
HINGE = [(.72, 1.26), (2.28, 1.36), (4.35, 1.66)]; AIL = [(4.45, 1.66), (6.2, 2.0)]
HOOD = [(2.72, 2.60, 2.20, .300), (2.4, 2.645, 2.21, .322), (1.86, 2.60, 2.23, .312)]
OBS = [(.86, 2.545, 2.14, .415), (.3, 2.535, 2.12, .408), (-.42, 2.475, 2.08, .385)]
INFO = dict(R=1.98, crew=[(2.28, 2.44)], hoodc=2.2, spinline=.02); OWN = dict(fus=(2, -3.0, -.55), fin=(1, 1.45, 3.58))
def build(p):
    p.fuselage(BODY, tail=-2.62, cuts=[(-.44, .88, .36, 'top')]); p.wing(W, body=BODY, fillet=dict(aft=-.55, fore=.06, up=.16, dn=.05, bulge=.32)); p.flap(W, 'brakeR', .86, 2.23, HINGE, 'wingInR', back=.02, ribs=4, open=-.95); p.flap(W, 'brakeOR', 2.33, 4.34, HINGE, 'wingOutR', back=.02, ribs=6, open=-.95)
    p.canopy(HOOD, 2.72, 1.86, frames=[(2.70, .045), (2.30, .028), (1.88, .040)], rails=[(.34, .010)], screen=((.13, 2.27, 3.20), (.115, 2.555, 2.80), .62), aft=None); hc = p.hoodc; p.w(box((0, 2.42, 1.875), (.44, .28, .015)), None, tag=22) if p.hi else 0
    p.canopy(OBS, .86, -.42, frames=[(.84, .045), (.52, .026), (.20, .040), (-.12, .026), (-.40, .045)], rails=[(.44, .010)]); p.hoodc = hc
    if p.hi: C = [p.hood(.865, a) for a in np.linspace(0, 1, 9)]; p.h(each(fan(A([0, 2.3, .865]), C), (0, 0, 1)), None, tag=22)
    for x in (2.62, 2.98): z = float(W.le(x)); y = float(W.at(x, z-.01, 1))-.025; p.h(tube([(x, y, z-.2), (x, y, z+.16), (x, y, z+.18), (x, y, z+.81), (x, y, z+.815), (x, y, z+.87)], [.056, .046, .036, .030, .038, .036], 12 if p.hi else 6), 'metal', 'wingOutR', 50, 7); p.meta.setdefault('guns', []).extend([[s_*x, y, z+.89] for s_ in (1, -1)])
    p.lights(W, 6.35); p.pitot(W, 5.6, out=.40); p.stab(S); p.fin(F)
    p.mast((0, 2.47, 1.10), (0, 2.98, 1.04), .04); p.wire((0, 2.97, 1.04), (0, 3.58, -4.3))
    p.stubs(BODY, np.linspace(5.02, 4.02, 6), lambda z: 1.88+.01*(z-4), w=.080, h=.036, long=.16)
    # the deep radiator under her chin, open in front
    p.loft([(5.42, 0, 1.03, .345, .335, 3.2), (5.2, 0, .985, .385, .345, 3.2), (4.7, 0, .945, .400, .325, 3), (4.1, 0, .92, .385, .275, 2.8), (3.5, 0, .90, .33, .205, 2.6), (3.0, 0, .86, .22, .12, 2.4)], 'chin', half=False, mouth=.030, chart='chin', n=22)
    if p.hi:
        for x in (.13,): p.h(box((x, 1.02, 5.33), (.014, .60, .16)), 'chin')
    p.prop((0, 1.68, 5.58), 1.98, 3, spin=[(.40, -.15), (.408, -.08), (.40, .04), (.365, .19), (.285, .36), (.170, .50), (.065, .57), (.02, .588), (0, .59)], chord=.32, root=.32, tip=.6, dirn=-1)
    p.leg((2.06, 1.02, 2.92), (2.12, -.22, 3.16), .395, .10, -(PI/2-.04), (0, .16, 1), door=dict(x=.20, w=.16, R=0, top=.90, foot=-.02, side=1), wing=W, well=dict(w=.15), braces=[((1.55, .95, 2.92), .42)], rk=.056)
    p.tailwheel((0, 1.18, -3.36), (0, .78, -3.62), .165, up=1.45); p.hook((0, 1.00, -1.85), (0, 1.14, -3.12), r=.016)
    for i, (n, x) in enumerate((('bomb', 3.30),)):
        yy = float(W.at(x, 2.6, -1)); p.rack((x, yy, 2.55), h=.09, long=.6, r=.2, seg='wingOutR', half=True); p.bomb((x, yy-.32, 2.45), 1.97, .235, 'store', 'bombs', ['bombs', 'rockets'], pair=True); p.moves['storeR']['seg'] = 'wingOutR'
    rockets(p)
    p.meta.update(span=13.56, stand=[((-.22, 3.16), .395), ((.78, -3.62), .165)], mid=0, tip=(6.7, 1.62, 2.5), cuts=dict(root=ROOT, clip=CLIP, tail=-2.62, y=1.15, z=2.2, ty=1.6), nose=(0, 1.68, 6.2), exhaust=[(.52, 1.88, z) for z in (4.8, 4.0)]+[(-.52, 1.88, z) for z in (4.8, 4.0)], eye=(0, 2.52, 2.36), fold=dict(at=(CLIP, 1.42, 1.35), axis=(-.6510, .5367, .5367), up=1.9874))
def rockets(p):
    """Eight RP-3 under each wing, two to a rail."""
    at = A([4.35, float(W.at(4.35, 2.4, -1)), 2.35]); k = 8 if p.hi else 5
    for i in range(4):
        x = 3.75+.36*i; yw = float(W.at(x, 2.5, -1)); p.h(box((x, yw-.045, 2.45), (.045, .08, 1.35)), 'metal', 'rocketsR', tag=7)
        for t in (0, 1):
            y = yw-.135-.185*t; p.h(lathe([(0, .82), (.035, .78), (.066, .66), (.076, .54), (.076, .30), (.040, .26), (.040, -.95), (0, -.95)], (x, y, 2.45), 'z', k), 'rocket', 'rocketsR', 50, 12)
            if p.hi:
                for d in ((1, 0, 0), (0, 1, 0)): q = A(d)*.115; m = A([x, y, 1.62]); p.h(facing(tris([m-q+[0, 0, .09], m+q+[0, 0, .09], m+q-[0, 0, .10], m-q-[0, 0, .10]], [(0, 1, 2, 3)]), (d[1], d[0], 0)), 'rocket', 'rocketsR', tag=12)
    p.move('rocketsR', pair=True, kind='store', at=at.tolist(), level=True, len=1.8, r=.07, load='rockets', loads=['bombs', 'rockets'], seg='wingOutR')
BLUE, RRED, YEL, SKY = hx(0x233457), hx(0x8e2b2a), hx(0xc79a34), hx(0xa9b8a0)
class Paint(sk.Paint):
    UP, UP2, LOW = hx(0x43494e), hx(0x4b5240), SKY; BLADE = hx(0x1c1c1e); TIP = hx(0xc79a34); TIPW = .10; SPIN = hx(0x1f2022); SW = dict(bay=hx(0x8d978a), flapin=hx(0x8d978a), chin=SKY, rocket=hx(0x4a4c46))
    frames = (4.95, 3.95, 3.35, 2.75, 1.86, 1.35, .88, -.44, -.95, -1.5, -2.05, -2.62, -3.2, -3.8, -4.35); stringers = ((-.32, -4.6, 3.9), (.12, -4.6, 5.3), (.46, -4.0, 3.9)); belts = (3.0, 2.3, 1.6, 1.1, .3, -.7, -1.2, -1.8, -2.3, -2.9, -3.5); boxes = ((-1.35, -1.0, -.05, .28), (4.0, 4.9, -.02, .0), (2.9, 3.3, -.2, .15))
    base_ = sk.Paint.base
    def base(s, k):
        sk.Paint.base(s, k); c = k.chart
        if c == 'chin': k.c[:] = SKY
        if c in ('wingU', 'stabU') or c.startswith('fin'): s.camo(k, s.UP2, 1.9, 8)
        elif c == 'fus': q = k.c.copy(); s.camo(k, s.UP2, 1.9, 8); top = np.clip(.5-(s.line_y(k.z)-k.y)/.012, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
    def line_y(s, z): return np.interp(z, [-5.2, -3, 0, 2, 5.4], [1.62, 1.50, 1.26, 1.30, 1.44])
    def on_chin(s, k): [k.seam(k.z-z, k.y) for z in (5.1, 4.4, 3.7)]; k.line(k.y-1.0)
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 4.4, 1.86, .06, 2.0, .02, .05, amount=1.2); g = 1 if not k.right else -1; u = k.t; k.mix(SKY, k.edge(np.abs(k.z+2.86)-.12)); sk.rings(k, u-1.72*g, k.y-1.60, [(.40, YEL), (.35, BLUE), (.205, sk.WHITE), (.14, RRED)])
        k.mix(SKY, sk.stamp(CODE, u-.98*g, k.y, .46, 0, 1.62)); k.mix(sk.SOOT, sk.stamp(NAVY, u-2.45*g, k.y, .075, 0, 1.52)); k.mix(sk.SOOT, sk.stamp(SER, u-2.45*g, k.y, .10, 0, 1.40))
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.0, 6.4, .40), ail=(4.45, 6.2, AIL)); s.tread(k, .65, 1.05, 1.0, 3.1); sk.rings(k, k.x-4.75, k.z-2.35, [(.74, BLUE), (.30, RRED)])
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.0, 6.4, .40), ail=(4.45, 6.2, AIL)); s.bared(k, .86, 2.23, HINGE); s.bared(k, 2.33, 4.34, HINGE); sk.rings(k, k.x-5.35, k.z-2.55, [(.40, BLUE), (.235, sk.WHITE), (.16, RRED)])
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 4.3, .34)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.56), (2.6, -3.56)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.56), (2.6, -3.56)])
    def on_fin(s, k): s.fin(k, F, [(1.42, -4.52), (3.62, -4.42)], low=True); [k.mix(c, k.edge(np.maximum(np.abs(k.z-z)-w, np.abs(k.y-2.72)-.27))) for z, w, c in ((-3.98, .11, RRED), (-4.12, .035, sk.WHITE), (-4.26, .11, BLUE))]
CODE, NAVY, SER = sk.text_mask('4H', squeeze=.8), sk.text_mask('ROYAL NAVY', squeeze=.8), sk.text_mask('Z1965', squeeze=.8)
