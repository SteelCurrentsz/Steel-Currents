"""Douglas SBD-5 Dauntless: brakes bored through with rows of holes that open above her wing and
below it, a thousand-pounder on the crutch that swings it clear of her airscrew, and twin
thirties in the after end of her hood."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.28, 2.215, .845, .655, 1.54, 2, 2.05), (3.12, 2.255, .800, .690, 1.54, 2, 2.05), (2.8, 2.285, .775, .688, 1.54, 2, 2.1), (2.4, 2.315, .752, .682, 1.53, 2, 2.15), (2.10, 2.335, .738, .675, 1.52, 2, 2.2), (1.6, 2.315, .722, .662, 1.51, 2, 2.2), (1.0, 2.305, .720, .640, 1.51, 2, 2.2), (.4, 2.30, .748, .615, 1.51, 2, 2.15), (-.2, 2.295, .795, .588, 1.52, 2, 2.1), (-.75, 2.305, .862, .560, 1.53, 2, 2.05), (-1.15, 2.325, .925, .535, 1.55, 2, 2), (-1.7, 2.285, 1.045, .495, 1.59, 2, 2), (-2.4, 2.225, 1.178, .440, 1.63, 2, 2), (-3.0, 2.17, 1.252, .388, 1.66, 2, 2), (-3.6, 2.112, 1.305, .325, 1.68, 2, 2), (-4.2, 2.05, 1.36, .250, 1.69, 2, 2), (-4.8, 1.98, 1.432, .165, 1.69, 2, 2), (-5.3, 1.90, 1.51, .085, 1.69, 2, 2), (-5.62, 1.80, 1.60, .022, 1.70, 2, 2), (-5.66, 1.74, 1.67, .005, 1.70, 2, 2)])
ZF = 3.77
COWL = Body([(ZF, 2.015, 1.065, .470, 1.54, 2, 2), (ZF-.03, 2.095, .985, .550, 1.54, 2, 2), (ZF-.09, 2.158, .918, .614, 1.54, 2, 2), (ZF-.21, 2.205, .868, .662, 1.54, 2, 2), (ZF-.40, 2.235, .835, .690, 1.54, 2, 2), (3.20, 2.255, .812, .702, 1.54, 2, 2)])
ROOT, CLIP = .84, 1.78
W = Surf([(.5, 2.30), (1.78, 2.12), (5.4, 1.70)], [(.5, -.82), (1.78, -.80), (4.12, -.30), (5.4, -.03)], [(.5, 1.015), (1.70, 1.02), (1.85, 1.035), (6.33, 1.845)], [(.5, .150), (1.78, .145), (6.33, .095)], ROOT, 6.329, CLIP, (5.05, .92, 2.2, 2.1), 1.5, .2)
S = Surf([(0, -3.66), (2.2, -4.05)], [(0, -5.18), (2.2, -5.07)], [(0, 1.88), (2.8, 1.88)], .09, .08, 2.715, None, (2.15, -4.62, 2.3, 2.3), 0, 0, 0)
F = Fin([(2.05, -3.55), (2.55, -3.92), (2.8, -4.14), (3.4, -4.45)], [(1.66, -5.62), (2.0, -5.74), (2.8, -5.60), (3.4, -5.42)], 1.68, 3.82, (3.05, -4.98, 2.1, 2.1), .085)
HINGE = [(.84, -.17), (1.78, -.17), (4.12, .33)]; AIL = [(4.20, .34), (5.95, .66)]
HOOD = [(1.55, 2.735, 2.13, .330), (1.35, 2.757, 2.13, .345), (.74, 2.757, 2.13, .350), (.68, 2.722, 2.13, .335), (.0, 2.712, 2.13, .330), (-.22, 2.70, 2.13, .325)]
INFO = dict(R=1.66, crew=[(1.10, 2.52)], hoodc=2.13); OWN = dict(fus=(2, -3.4, -.9), wingU=(0, 4.0, 6.1), wingL=(0, 4.0, 6.1), fin=(1, 2.5, 3.6))
def build(p):
    p.fuselage(BODY, tail=-2.55, cuts=[(-1.06, -.28, .30, 'top')]); p.cowl(COWL, lip=.87, gills=(4, .17, .032, .62, 1.25), engine=dict(z=3.42, r=.565, n=9, rows=1, y=1.54, hub=.23))
    p.wing(W, body=BODY, fillet=dict(aft=-1.0, fore=.05, up=.22, dn=.03, bulge=.33)); H = dict(back=.02, ribs=2, holes=(3, .042), open=-.80)
    p.flap(W, 'brakeR', .92, 1.72, HINGE, 'wingInR', **H); p.flap(W, 'brakeOR', 1.86, 4.08, HINGE, 'wingOutR', **H); p.flap(W, 'brakeUR', 1.86, 4.08, HINGE, 'wingOutR', side=1, chart='flapu', **{**H, 'open': .80}); p.hinges(W, (4.6, 5.6), AIL, lambda x: 'wingOutR', 'lower')
    p.lights(W, 5.78); p.pitot(W, 5.5, out=.55); p.stab(S); p.fin(F, dorsal=(-2.15, -3.95, .50, .040, 1.5), B=BODY)
    p.canopy(HOOD, 1.55, -.22, frames=[(1.535, .040), (1.12, .022), (.71, .045), (.33, .024), (-.20, .045)], rails=[(.36, .010), (.72, .009)], screen=((.155, 2.355, 2.08), (.135, 2.655, 1.70), .62))
    p.pit(BODY, -1.06, -.28, .30, 1.42, seat=(-.48, 1.78), panel=False, stick=False, rim='upper'); p.rear_gun((0, 2.50, -.72), .98, twin=True, ringy=-.17, ring=.24); p.w(tube([(.24*math.sin(t), 2.44+.02*math.cos(2*t), -.70+.26*math.cos(t)) for t in np.linspace(0, 2*PI, 21)], .012, 6, False), 'metal', tag=7) if p.hi else 0
    if p.hi:       # her pilot's two fifties in the top of her cowl, and the sight through his screen
        p.h(tube([(.095, 2.268, 2.9), (.095, 2.285, 3.22), (.095, 2.285, 3.30)], .017, 8), 'metal', tag=7); p.w(tube([(0, 2.45, 1.90), (0, 2.455, 2.28)], .020, 10), 'metal', tag=7)
    p.meta['guns'] = [[.095, 2.29, 3.34], [-.095, 2.29, 3.34]]
    p.mast((0, 2.30, 2.36), (0, 3.38, 2.38), .045); p.wire((0, 3.37, 2.38), (0, 3.84, -4.98)); p.wire((0, 3.53, -.20), (0, 2.33, -1.30))
    p.pipe([(.52, 1.17, 3.24), (.62, 1.11, 3.10), (.655, 1.08, 2.94), (.66, 1.075, 2.80)], .066)
    p.loft([(3.30, 0, .84, .10, .035, 3), (3.1, 0, .80, .12, .06, 3), (2.8, 0, .76, .115, .055, 3), (2.45, 0, .755, .05, .015, 3)], 'lower', half=False, mouth=.012) if p.hi else 0
    p.prop((0, 1.54, 4.00), 1.66, 3, chord=.27, root=.26, tip=.5); p.w(lathe([(0, .20), (.075, .20), (.088, .24), (.088, .34), (.065, .40), (.03, .43), (0, .432)], (0, 1.54, 4.00), 'z', 16), 'hub', 'prop', 45, 7)
    p.leg((1.62, 1.02, 1.55), (1.60, -.01, 1.68), .36, .10, -(PI/2-.02), (0, .02, 1), door=dict(x=.15, w=.12, R=.0, top=.84, foot=.18, side=1), wing=W, well=dict(w=.12, surf=Under(W, BODY)), braces=[((1.12, .92, 1.58), .40, .022)], rk=.056)
    p.tailwheel((0, 1.40, -4.72), (0, 1.12, -5.08), .10, fixed=True); p.hook((0, 1.24, -3.35), (0, 1.38, -4.62), r=.017)
    p.rack((0, .73, .85), h=.10, long=.6, r=.24); p.bomb((0, .40, .85), 1.85, .24, swing=((0, 0.8, 1.5), -.7)); p.trapeze((0, 0.8, 1.5), (0, 0.4, 0.85), 0.24)
    y = float(W.at(3.30, 1.0, -1)); p.bomb((3.30, y-.20, 1.0), 1.02, .105, 'bomb', pair=True, wing=True, seg='wingOutR'); p.h(box((3.30, y-.04, 1.0), (.05, .12, .42)), 'metal', 'wingOutR', tag=7)
    p.meta.update(span=12.66, stand=[((-.01, 1.68), .36), ((1.12, -5.08), .10)], mid=-.79, tip=(6.28, 1.86, .95), cuts=dict(root=ROOT, clip=CLIP, tail=-2.55, y=1.04, z=.9, ty=1.60), nose=(0, 1.54, 4.45), exhaust=[(.66, 1.075, 2.76), (-.66, 1.075, 2.76)], eye=(0, 2.54, 1.12))
STAR = dict(blue=hx(0x1f2d49), bars=True)
class Paint(sk.Paint):
    UP, MID, LOW = hx(0x2d3f55), hx(0x5d7185), hx(0xc4c6c1); BLADE = hx(0x1f1f21); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=hx(0x35475c), bay=hx(0x7a8250), hub=hx(0x8b8e90), flapin=hx(0x9b2f2a), doorin=hx(0xc4c6c1), flapedge=hx(0x9b2f2a))
    frames = (2.75, 2.32, 1.30, .65, .0, -.45, -1.25, -1.72, -2.15, -2.55, -3.0, -3.45, -3.92, -4.4); stringers = ((-.42, -4.8, 2.9), (-.08, -4.8, 2.9), (.26, -3.9, 2.9)); belts = (2.55, 1.8, .95, .3, -.22, -.85, -1.5, -1.92, -2.35, -2.78, -3.2, -3.7, -4.15, -4.6); boxes = ((2.15, 2.30, -.22, .05), (-.55, -.45, .02, .08), (2.35, 2.72, -.32, .22))
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('fus', 'cowl', 'dorsal'): hi = np.interp(k.z, [-5.6, -3, 0, 4], [1.92, 1.98, 1.98, 1.92])+.03*np.sin(k.z*3.1); lo = np.interp(k.z, [-5.6, -3, 0, 4], [1.62, 1.42, 1.14, 1.16])+.03*np.sin(k.z*2.3); k.c[:] = s.LOW; k.mix(s.MID, k.edge(lo-k.y, .16)); k.mix(s.UP, k.edge(hi-k.y, .16))
        elif c == 'fin': k.c[:] = s.MID
        elif c == 'flapuO': k.c[:] = s.UP
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.78, 1.075, .08, 2.2, .0, .06, amount=1.1); g = 1 if not k.right else -1; sk.star(k, k.t-1.86*g, k.y-1.70, .30, **STAR); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-2.98*g, k.y, .30, 0, 1.78)); k.line(np.hypot(k.z+1.40, k.y-1.94)*0+9.)
        d = np.maximum(np.abs(k.z-1.0)-.21, .80-k.x*0-k.y+.0)*0+9; k.line(d)
    def on_cowl(s, k): k.seam(k.z-3.42, k.v); [k.line(k.v-v) for v in (-.80, .10, .95)]
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(1.0, 6., .36), ail=(4.20, 5.95, AIL)); s.tread(k, .68, 1.30, .0, 2.0); s.under(k); k.line((k.z-1.36), (k.x > 4.6) & (k.x < 5.75), w=.012)
        if not k.right: sk.star(k, k.x-4.75, k.z-1.14, .44, **STAR)
    def on_wingL(s, k):
        s.surf(k, W, False, ribs=np.arange(1.0, 6., .36), ail=(4.20, 5.95, AIL)); s.bared(k, .92, 1.72, HINGE); s.under(k)
        if k.right: sk.star(k, k.x-4.75, k.z-1.14, .44, **STAR)
    def under(s, k): q = k.c.copy(); s.bared(k, 1.86, 4.08, HINGE); d = (np.abs(k.c-q).sum(1) > 1e-6)[:, None]; k.c = np.where(d, k.c*.30+hx(0x15140f)*.5, k.c)      # dark, behind the holes
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 4.1, .30)]; k.line(k.z-table(HINGE)(k.x)+.03)
    on_flapuO = on_flapO
    def on_flapuI(s, k): s.flapI(k)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.56), (3, -4.56)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.56), (3, -4.56)])
    def on_fin(s, k): s.fin(k, F, [(1.6, -4.98), (3.9, -4.98)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-4.62 if k.right else 4.62), k.y, .24, 0, 2.92))
TEXT = sk.text_mask('14', squeeze=.95)
