"""Nakajima B6N2 Tenzan "Jill": Kasei 25 and a four-bladed airscrew, her fin raked forward,
a torpedo carried to starboard of her middle line. Side view off a scaled drawing (10.87 m)."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.74, 2.735, 1.29, .725, 2.0, 2, 2.05), (3.36, 2.72, 1.27, .715, 1.99, 2.05, 2.1), (2.6, 2.705, 1.26, .70, 1.97, 2.1, 2.2), (1.6, 2.68, 1.26, .69, 1.96, 2.15, 2.25), (.6, 2.665, 1.275, .665, 1.97, 2.2, 2.2), (-.4, 2.655, 1.30, .625, 1.98, 2.2, 2.15), (-1.4, 2.65, 1.345, .57, 2.0, 2.1, 2.1),
    (-2.4, 2.605, 1.43, .49, 2.04, 2.05, 2.05), (-3.35, 2.54, 1.51, .395, 2.08, 2, 2), (-4.1, 2.46, 1.58, .30, 2.10, 2, 2), (-4.8, 2.36, 1.64, .185, 2.10, 2, 2), (-5.25, 2.24, 1.70, .095, 2.05, 2, 2), (-5.46, 2.12, 1.78, .035, 2.0, 2, 2), (-5.52, 2.02, 1.90, .006, 1.97, 2, 2)])
ZF = 4.68
COWL = Body([(ZF, 2.49, 1.485, .525, 1.99, 2, 2), (ZF-.03, 2.575, 1.395, .615, 1.99, 2, 2), (ZF-.10, 2.65, 1.33, .685, 1.99, 2, 2), (ZF-.24, 2.71, 1.285, .738, 1.99, 2, 2), (ZF-.45, 2.755, 1.258, .765, 1.99, 2, 2), (ZF-.75, 2.768, 1.25, .772, 1.99, 2, 2), (3.62, 2.755, 1.262, .757, 1.99, 2, 2.05)])
ROOT, CLIP = .92, 3.55
W = Surf([(.6, 2.80), (3.55, 2.41), (6.8, 1.995)], [(.6, -.56), (3.55, -.15), (6.8, .30)], [(.6, 1.50), (7.44, 2.23)], [(.6, .16), (3.55, .14), (7.44, .09)], ROOT, 7.439, CLIP, (6.55, 1.12, 2.4, 2.2), 2.0, .25)
S = Surf([(0, -3.88), (2.4, -4.32)], [(0, -5.50), (2.4, -5.27)], [(0, 2.22), (3, 2.24)], .095, .08, 2.95, None, (2.1, -4.85, 2.3, 2.3), 0, 0, 0)
F = Fin([(2.4, -3.95), (2.62, -4.08), (2.85, -4.18), (3.5, -4.28)], [(2.0, -5.58), (3.4, -5.25)], 2.05, 4.03, (3.35, -4.68, 2.4, 2.4), .095)
HINGE = [(.92, .33), (3.49, .56)]; AIL = [(3.70, .47), (7.0, .74)]
HOOD = [(2.05, 3.03, 2.60, .355), (1.6, 3.085, 2.60, .39), (.6, 3.09, 2.59, .40), (-.4, 3.05, 2.585, .385), (-.56, 3.03, 2.585, .38)]
INFO = dict(R=1.70, crew=[(1.35, 2.87), (.45, 2.84)], hoodc=2.6, spinline=.02)
OWN = dict(fin=(1, 2.06, 4.0))
FISH = -.27
def build(p):
    p.fuselage(BODY, tail=-3.30, cuts=[(-1.42, -.62, .27, 'top')])
    p.cowl(COWL, lip=.86, gills=(8, .15, .026, .42, 1.5), engine=dict(z=4.42, r=.575, n=7, rows=2, y=1.99, hub=.22))
    p.wing(W, body=BODY, fillet=dict(aft=-.62, fore=.10, up=.20, dn=.05, bulge=.35))
    p.flap(W, 'brakeR', 1.16, 3.49, HINGE, 'wingInR', back=.02, ribs=7); p.hinges(W, (4.5, 5.6, 6.7), AIL, lambda x: 'wingOutR', 'lower')
    p.lights(W, 7.10); p.pitot(W, 6.1); p.stab(S); p.fin(F, dorsal=(-3.0, -4.12, .22, .030, 2.4), B=BODY)
    p.canopy(HOOD, 2.05, -.56, frames=[(2.03, .05), (1.72, .03), (1.38, .045), (1.02, .03), (.66, .045), (.32, .03), (-.02, .045), (-.30, .03), (-.54, .05)], rails=[(.26, .010), (.62, .010)], screen=((.17, 2.70, 2.46), (.15, 3.0, 2.12), .60))
    p.pit(BODY, -1.42, -.62, .27, 1.85, seat=(-.80, 2.12), panel=False, stick=False); p.rear_gun((0, 2.86, -1.10), .84, ringy=-.18)
    p.mast((0, 2.69, 2.52), (0, 3.53, 2.86), .045); p.wire((0, 3.52, 2.86), (0, 3.99, -4.58)); p.wire((0, 3.66, .10), (0, 3.05, .35))
    # the intake along the top of her cowl; exhausts in a bunch each side; the oil cooler to port, clear of the torpedo
    p.loft([(4.52, 0, 2.70, .12, .07, 3), (4.3, 0, 2.76, .145, .085, 3), (3.8, 0, 2.775, .14, .07, 3), (3.2, 0, 2.73, .10, .03, 2.6)], 'cowl', half=False, mouth=.014)
    p.stubs(COWL, (3.80, 3.72, 3.66), lambda z: 2.18-.9*(3.80-z)+.4*(z-3.80), w=.060, h=.036, long=.22); p.stubs(COWL, (3.78,), lambda z: 1.74, w=.055, h=.036, long=.20); p.stubs(COWL, (3.78,), lambda z: 1.46, w=.055, h=.036, long=.20)
    p.loft([(3.92, .30, 1.20, .20, .12, 4), (3.8, .30, 1.185, .215, .145, 4), (3.35, .30, 1.185, .215, .14, 4), (3.10, .30, 1.20, .19, .10, 4)], 'cowl', half=False, mouth=.016, exit=.012)
    p.prop((0, 1.99, 4.84), 1.70, 4, spin=[(.225, -.10), (.245, -.05), (.245, .03), (.230, .13), (.190, .24), (.128, .335), (.055, .41), (.02, .435), (0, .44)], chord=.24, root=.21)
    p.leg((2.42, 1.52, 2.36), (2.52, .10, 2.30), .45, .10, -(PI/2-.02), (0, .22, 1), door=dict(x=.22, w=.20, R=.47, top=1.30, cut=-.10, side=1, bend=.03), wing=W, well=dict(w=.18), braces=[((1.70, 1.36, 2.38), .40)], rk=.062)
    p.tailwheel((0, 1.66, -4.55), (0, 1.17, -4.95), .125, up=-1.5); p.hook((0, 1.47, -3.0), (0, 1.60, -4.2))
    p.rack((FISH, 1.23, .95), h=.10, long=.9, arms=(.32, -.32), r=.225)
    p.torpedo((FISH, .90, .75), 5.27, .225, 'store', 'torpedo', ['torpedo', 'bombs'], box_tail=.32); p.bomb((FISH, .93, 1.0), 2.6, .235, 'bombs', 'bombs')
    if p.hi: x = 2.42; z = float(W.le(x)); y = float(W.at(x, z-.004, 1))-.008; p.w(tube([(x, y, z-.1), (x, y, z+.03)], .020, 10), 'metal', 'wingInR', tag=7)
    p.meta.update(span=14.89, stand=[((.10, 2.30), .45), ((1.17, -4.95), .125)], mid=0, tip=(7.4, 2.2, 1.1), cuts=dict(root=ROOT, clip=CLIP, tail=-3.30, y=1.6, z=1.1, ty=2.0), nose=(0, 1.99, 5.28), guns=[(2.42, 1.65, 2.62)], exhaust=[(.80, 1.9, 3.5), (-.80, 1.9, 3.5)], eye=(0, 2.93, 1.42), fold=dict(at=(3.55, 1.95, 1.1), axis=(0, 0, 1), up=2.4750))
class Paint(sk.Paint):
    UP, LOW = hx(0x2c4531), hx(0xa2a79a); COWL = hx(0x2c4531); BLADE = hx(0x5d3526); TIP = hx(0xc79a2c); TIPW = .08; SPIN = hx(0x5d3526); SW = dict(cowl=COWL, bay=hx(0x4f7f86), hub=hx(0x5d3f31))
    frames = (3.30, 2.55, 1.85, 1.0, .2, -.55, -1.42, -1.95, -2.5, -3.30, -3.8, -4.35, -4.8); stringers = ((-.32, -4.9, 3.5), (.26, -4.9, 3.5)); belts = (2.2, 1.4, .6, -.2, -1.0, -1.7, -2.2, -2.9, -3.55, -4.1)
    boxes = ((2.0, 2.45, -.05, .22), (-2.35, -2.0, .02, .24), (3.42, 3.7, -.15, .2))
    def line_y(s, z): return np.interp(z, [-5.5, -4.3, -1.5, 3.8], [1.86, 1.74, 1.60, 1.56])
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 3.52, 1.95, .16, 1.4, .02, .07)
        for z in (-1.32, -1.66, -2.02):       # the lower gunner's windows
            d = np.maximum(np.abs(k.z-z)-.13, np.abs(k.y-1.80)-.035); k.mix(hx(0x24343a), k.edge(d)); k.line(d-.012)
        sk.hinomaru(k, k.t-(2.62 if not k.right else -2.62), k.y-2.06, .43, .05)
    def on_cowl(s, k): k.seam(k.z-4.2, k.v); [k.line(k.v-v, k.z > 3.75) for v in (-.8, .0, .8)]; s.soot(k, 3.86, 1.98, .15, .7, 0, .0, amount=.8)
    def idband(s, k, w): k.mix(hx(0xc08a2a), k.edge(np.maximum(W.le(k.x)-k.z-w, np.maximum(1.3-k.x, k.x-4.7)))*.95)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.3, 7.2, .42), ail=(3.70, 7.0, AIL)); s.tread(k, .8, 1.35, -.2, 2.4); s.idband(k, .30); sk.hinomaru(k, k.x-5.4, k.z-1.30, .60, .05)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.3, 7.2, .42), ail=(3.70, 7.0, AIL)); s.bared(k, 1.16, 3.49, HINGE); s.idband(k, .15); sk.hinomaru(k, k.x-5.4, k.z-1.30, .60)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.36, 3.4, .42)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.88), (3, -4.85)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.88), (3, -4.85)])
    def on_fin(s, k): s.fin(k, F, [(2.05, -4.86), (4.03, -4.66)]); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(-4.74 if k.right else 4.74), k.y, .27, 0, 3.16))
TEXT = sk.text_mask('601-34', squeeze=.72)
