"""Grumman TBF-1C Avenger: the R-2600, a torpedo in a bay behind two doors, a ball turret
at the end of her long hood, and wings that fold back along her as the Wildcat's do."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(4.60, 2.55, .535, .865, 1.60, 2, 2.05), (4.2, 2.61, .53, .872, 1.60, 2.05, 2.15), (3.6, 2.68, .525, .872, 1.60, 2.1, 2.2), (2.8, 2.71, .53, .872, 1.60, 2.1, 2.3), (1.8, 2.715, .555, .866, 1.60, 2.1, 2.3), (.8, 2.71, .605, .842, 1.61, 2.1, 2.25), (0, 2.69, .635, .795, 1.62, 2.1, 2.2), (-.8, 2.64, .65, .735, 1.64, 2.05, 2.15), (-1.5, 2.55, .68, .655, 1.68, 2, 2.2), (-2.05, 2.465, .78, .585, 1.72, 2, 2.2), (-2.42, 2.41, 1.08, .535, 1.76, 2, 2), (-2.8, 2.35, 1.195, .485, 1.78, 2, 2), (-3.5, 2.24, 1.31, .388, 1.80, 2, 2), (-4.2, 2.125, 1.41, .285, 1.81, 2, 2), (-4.85, 2.01, 1.505, .180, 1.81, 2, 2), (-5.3, 1.92, 1.60, .085, 1.80, 2, 2), (-5.46, 1.84, 1.72, .022, 1.79, 2, 2), (-5.48, 1.80, 1.77, .004, 1.785, 2, 2)])
ZF = 5.86
COWL = Body([(ZF, 2.105, 1.005, .560, 1.555, 2, 2), (ZF-.035, 2.205, .895, .660, 1.555, 2, 2), (ZF-.11, 2.30, .79, .745, 1.555, 2, 2), (ZF-.26, 2.39, .67, .812, 1.56, 2, 2), (ZF-.50, 2.46, .575, .850, 1.57, 2, 2.05), (ZF-.80, 2.51, .54, .868, 1.58, 2, 2.05), (4.52, 2.575, .525, .880, 1.60, 2, 2.05)])
ROOT, CLIP = 1.14, 2.62
W = Surf([(.6, 3.62), (2.62, 3.42), (7.7, 2.86)], [(.6, .06), (2.62, .38), (7.7, 1.40)], [(.6, 1.68), (2.62, 1.74), (8.25, 2.32)], [(.6, .185), (2.62, .165), (8.25, .11)], ROOT, 8.254, CLIP, (7.55, 2.15, 2.8, 2.6), 0, 0)
S = Surf([(0, -3.56), (2.8, -3.98)], [(0, -5.70), (.9, -5.68), (2.8, -5.22)], [(0, 2.60), (3.2, 2.60)], .085, .05, 3.17, None, (2.65, -4.55, 2.8, 2.6), 0, 0, 0)
F = Fin([(2.0, -3.60), (2.75, -3.72), (4.0, -4.03)], [(1.95, -5.72), (2.9, -5.62), (4.0, -5.24)], 1.96, 4.52, (3.95, -4.68, 2.6, 2.6), .085)
HINGE = [(1.14, .93), (2.55, 1.10), (5.3, 1.52)]; AIL = [(5.42, 1.62), (7.75, 1.95)]
HOOD = [(3.06, 3.17, 2.62, .455), (2.6, 3.215, 2.62, .475), (1.6, 3.22, 2.615, .475), (1.0, 3.20, 2.61, .47), (.78, 3.16, 2.61, .465)]
INFO = dict(R=1.98, crew=[(2.55, 2.97), (1.45, 2.9)], hoodc=2.62)
BAY = (-.30, 3.72, .41)
OWN = dict(fus=(2, -3.4, -.95), wingU=(0, 5.0, 7.5), wingL=(0, 5.0, 7.5), fin=(1, 2.7, 4.3))
def build(p):
    p.fuselage(BODY, tail=-3.10, cuts=[(-.22, .60, .40, 'top')], doors=[(*BAY, 'bayR')]); p.cowl(COWL, lip=.87, gills=(6, .16, .028, .75, 1.45), engine=dict(z=5.52, r=.62, n=7, rows=2, y=1.555, hub=.24))
    p.bay(BODY, *BAY, 1.52)
    p.wing(W, body=BODY, fillet=dict(aft=-.30, fore=.08, up=.16, dn=.06, bulge=.35)); p.flap(W, 'brakeR', 1.24, 2.57, HINGE, 'wingInR', back=.02, ribs=4, open=-.95); p.flap(W, 'brakeOR', 2.67, 5.32, HINGE, 'wingOutR', back=.02, ribs=7, open=-.95); p.hinges(W, (5.9, 7.1), AIL, lambda x: 'wingOutR', 'lower')
    p.guns(W, (3.62,), lambda x: 'wingOutR', out=.10, r=.024); p.lights(W, 7.86); p.pitot(W, 7.2, out=.5); p.stab(S); p.fin(F, dorsal=(-.75, -3.80, .56, .045, 1.05), B=BODY)
    p.canopy(HOOD, 3.06, .78, frames=[(3.04, .06), (2.62, .035), (2.14, .055), (1.66, .055), (1.20, .035), (.80, .05)], rails=[(.36, .012), (.66, .010)], screen=((.19, 2.74, 3.60), (.17, 3.12, 3.16), .62)); p.ball((0, 2.70, .17), .445, gun=(.10, .06), long=1.30)
    p.mast((0, 3.20, 2.05), (0, 3.84, 1.98), .045); p.wire((0, 3.83, 1.98), (0, 4.46, -4.70)); p.w(box((0, 2.80, 3.86), (.10, .12, .18)), 'upper') if p.hi else 0
    p.pipe([(.74, .96, 4.66), (.86, .94, 4.52), (.895, .93, 4.30), (.90, .93, 4.06)], .075)
    p.loft([(4.98, 0, .50, .17, .07, 3), (4.8, 0, .50, .20, .09, 3), (4.4, 0, .52, .20, .08, 3), (4.1, 0, .54, .13, .03, 3)], 'lower', half=False, mouth=.016, exit=None)
    p.prop((0, 1.555, 6.14), 1.98, 3, chord=.30, root=.30, tip=.5); p.w(lathe([(0, .22), (.045, .22), (.055, .34), (.030, .40), (0, .405)], (0, 1.555, 6.14), 'z', 14), 'hub', 'prop', 45, 7)
    p.leg((1.62, 1.50, 2.72), (1.74, -.02, 2.92), .44, .115, PI/2+.04, (0, .09, 1), door=dict(x=-.19, w=.23, R=0, top=1.30, foot=.18, side=1), wing=W, well=dict(w=.19), braces=[((2.30, 1.42, 2.72), .42, .028), ((1.62, 1.42, 2.05), .45, .024)], rk=.07, wellseg='wingInR')
    p.tailwheel((0, 1.46, -4.10), (0, .90, -4.32), .19, up=-1.45); p.hook((0, 1.50, -4.62), (0, 1.73, -5.62), r=.020)
    # the lower gunner's gun, in the step of her belly
    if p.hi: p.w(tube([(0, 1.02, -2.10), (0, 1.0, -2.62)], .014, 8), 'metal', tag=7); p.w(lathe([(0, .0), (.10, .02), (.13, .08)], (0, 1.02, -2.22), 'z', 14), 'pane', tag=2)
    p.torpedo((0, 1.03, 1.70), 4.09, .285, 'store', head='fish', headl=1.1, fins=.3); p.rack((0, 1.40, 1.70), h=.09, long=.8, arms=(.30, -.30), r=.285)
    p.meta.update(span=16.51, stand=[((-.02, 2.92), .44), ((.90, -4.32), .19)], mid=.03, tip=(8.2, 2.34, 2.1), cuts=dict(root=ROOT, clip=CLIP, tail=-3.10, y=1.66, z=1.9, ty=1.8), nose=(0, 1.555, 6.5), exhaust=[(.90, .93, 4.0), (-.90, .93, 4.0)], eye=(0, 3.05, 2.60), fold=dict(at=(2.62, 2.02, 2.50), axis=(1, 1, -1), up=2*PI/3))
STAR = dict(blue=hx(0x1f2d49), bars=True)
class Paint(sk.Paint):
    UP, LOW, MID = hx(0x2d3f55), hx(0xc4c6c1), hx(0x5d7185); BLADE = hx(0x1f1f21); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=UP, bay=hx(0x6d7a4a), hub=hx(0x8b8e90), flapin=hx(0x7a8250))
    frames = (4.15, 3.72, 3.05, 2.4, 1.8, 1.2, .62, -.3, -.95, -1.55, -2.1, -2.5, -3.10, -3.7, -4.3, -4.85); stringers = ((-.62, -4.9, 4.5), (-.12, -4.9, 4.5), (.42, -4.9, 4.5)); belts = (3.9, 3.4, 2.7, 2.1, 1.5, .9, .3, -.6, -1.25, -1.8, -2.3, -2.8, -3.4, -4.0, -4.6)
    boxes = ((-1.85, -1.12, -.15, .62), (3.8, 4.4, -.35, .05), (-.2, .3, .5, .75))
    def base(s, k):
        c = k.chart; super().base(k)
        if c in ('fus', 'cowl'): hi = np.interp(k.z, [-5.5, -3, 0, 6], [1.98, 2.15, 2.28, 2.20])+.03*np.sin(k.z*3.1); lo = np.interp(k.z, [-5.5, -3, 0, 6], [1.66, 1.50, 1.02, 1.02])+.03*np.sin(k.z*2.3); k.c[:] = s.LOW; k.mix(s.MID, k.edge(lo-k.y, .16)); k.mix(s.UP, k.edge(hi-k.y, .16))
        elif c == 'fin': k.c[:] = s.MID; k.mix(s.UP, k.edge(3.9-k.y, .3)*.0)
    def side(s, k):
        z, y = -2.30, 1.80; k_ = 1 if not k.right else -1; sk.star(k, k.t+z*k_, k.y-y, .36, **STAR); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-1.13*k_, k.y, .40, 0, 1.98))
    def on_fus(s, k): s.fuselage(k); s.soot(k, 4.02, .93, .10, 2.4, -.01, .07, amount=1.1); d = np.maximum(np.abs(k.z+.62)-.14, np.abs(k.y-1.72)-.13); k.mix(hx(0x222c30), k.edge(d)); k.line(d-.014); s.side(k); k.line(k.x-BAY[2], (k.y < 1.2) & (k.z > BAY[0]) & (k.z < BAY[1]), .008); [k.line(k.z-z, (k.y < 1.2) & (k.x < BAY[2]), .008) for z in BAY[:2]]
    def on_cowl(s, k): k.seam(k.z-5.30, k.v); [k.line(k.v-v, k.z > 4.65) for v in (-.9, .1, 1.0)]; s.soot(k, 4.75, .93, .08, .8, 0, 0)
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(1.4, 7.6, .42), ail=(5.42, 7.75, AIL)); s.tread(k, .95, 1.55, .5, 3.1); d = np.abs(k.x-5.05)-.95; e = np.abs(W.le(k.x)-.42-k.z)-.05; k.mix(sk.SOOT*1.3, k.edge(np.maximum(d, e))*.9)      # the slot ahead of her aileron
        if not k.right: sk.star(k, k.x-6.35, k.z-2.42, .50, **STAR)
    def on_wingL(s, k):
        s.surf(k, W, False, ribs=np.arange(1.4, 7.6, .42), ail=(5.42, 7.75, AIL)); s.bared(k, 1.24, 2.57, HINGE); s.bared(k, 2.67, 5.32, HINGE)
        if k.right: sk.star(k, k.x-6.35, k.z-2.42, .50, **STAR)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.4, 5.3, .36)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.98), (3.2, -4.88)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.98), (3.2, -4.88)])
    def on_fin(s, k): s.fin(k, F, [(1.96, -4.62), (4.52, -4.60)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-4.85 if k.right else 4.85), k.y, .30, 0, 3.62))
TEXT = sk.text_mask('84', squeeze=.95)
