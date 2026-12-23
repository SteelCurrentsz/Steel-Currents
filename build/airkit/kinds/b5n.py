"""Nakajima B5N2 "Kate": Sakae in a close cowl, three men under one long hood, wings that
fold up over it, and a Type 91 torpedo or bombs under her belly."""
from geom import *
import skin as sk
from skin import hx
f = lambda z: z*.886 if z < 0 else z if z < 3.4 else 3.4+(z-3.4)*.86        # her true length, 10.30 m
BODY = Body([(f(z), *r) for z, *r in [
    (4.62, 2.47, .99, .720, 1.76, 2.0, 2.05), (4.0, 2.485, 1.00, .715, 1.76, 2.05, 2.1), (3.2, 2.50, 1.02, .712, 1.75, 2.1, 2.2), (2.4, 2.51, 1.035, .715, 1.75, 2.15, 2.25), (1.4, 2.515, 1.05, .706, 1.76, 2.2, 2.25), (.6, 2.51, 1.07, .680, 1.77, 2.2, 2.2),
    (-.25, 2.49, 1.105, .625, 1.78, 2.15, 2.15), (-1.25, 2.45, 1.185, .562, 1.80, 2.1, 2.1), (-2.25, 2.385, 1.29, .490, 1.83, 2.05, 2.05), (-3.25, 2.30, 1.41, .405, 1.86, 2, 2), (-4.2, 2.20, 1.545, .285, 1.89, 2, 2), (-4.85, 2.11, 1.665, .180, 1.90, 2, 2), (-5.25, 2.03, 1.76, .085, 1.90, 2, 2), (-5.40, 1.95, 1.83, .022, 1.89, 2, 2), (-5.42, 1.90, 1.88, .004, 1.89, 2, 2)]])
ZF = 5.02
COWL = Body([(ZF, 2.24, 1.215, .515, 1.755, 2, 2), (ZF-.03, 2.32, 1.13, .598, 1.75, 2, 2), (ZF-.09, 2.392, 1.055, .672, 1.75, 2, 2), (ZF-.20, 2.45, 1.00, .728, 1.75, 2, 2), (ZF-.36, 2.484, .972, .757, 1.75, 2, 2), (ZF-.62, 2.492, .966, .762, 1.75, 2, 2), (4.13, 2.482, .975, .752, 1.75, 2, 2.05)])
ROOT, CLIP = .92, 3.30
W = Surf([(.6, 3.38), (3.3, 3.265), (7.0, 2.875)], [(.6, -.05), (2.25, .19), (3.3, .405), (7.0, 1.20)], [(.6, 1.235), (3.3, 1.345), (7.76, 2.085)], [(.6, .155), (3.3, .135), (7.76, .085)], ROOT, 7.759, CLIP, (6.55, 1.95, 2.3, 2.1), 2.0, .25)
TZ = -4.63
S = Surf([(0, -3.02), (2.4, -3.40)], [(0, -4.63), (2.4, -4.38)], [(0, 1.93), (3, 1.99)], .095, .10, 3.02, None, (2.05, -4.0, 2.2, 2.2), 0, 0, 0)
F = Fin([(2.05, -3.00), (2.4, -3.22), (3.4, -3.62)], [(2.05, -4.74), (3.4, -4.52)], 2.05, 3.90, (3.15, -4.12, 2.2, 2.2), .095)
HINGE = [(.92, .90), (3.24, 1.03)]; AIL = [(3.42, .98), (7.2, 1.52)]
HOOD = [(3.02, 2.84, 2.40, .335), (2.55, 2.905, 2.40, .375), (1.8, 2.915, 2.40, .385), (1.0, 2.89, 2.395, .375), (.16, 2.835, 2.39, .355)]
INFO = dict(R=1.61, crew=[(2.38, 2.70), (1.28, 2.66)], hoodc=2.40, spinline=.02)
OWN = dict(fin=(1, 2.06, 3.88))
def build(p):
    p.fuselage(BODY, tail=-2.95, cuts=[(-.80, .10, .27, 'top')], cap=True)
    p.cowl(COWL, lip=.86, gills=(9, .16, .030, .40, 1.62), engine=dict(z=4.78, r=.555, n=7, rows=2, y=1.75, hub=.22))
    p.wing(W, body=BODY, fillet=dict(aft=-.55, fore=.10, up=.16, dn=.05, bulge=.35))
    p.flap(W, 'brakeR', 1.16, 3.24, HINGE, 'wingInR', back=.02, ribs=6); p.hinges(W, (4.4, 5.7, 7.0), AIL, lambda x: 'wingOutR', 'lower')
    p.lights(W, 7.40); p.pitot(W, 6.3); p.stab(S); p.fin(F, dorsal=None)
    p.canopy(HOOD, 3.02, .16, frames=[(3.0, .05), (2.62, .030), (2.18, .045), (1.74, .030), (1.30, .045), (.86, .030), (.50, .030), (.18, .05)], rails=[(.30, .010), (.64, .010)], screen=((.17, 2.485, 3.46), (.14, 2.80, 3.12), .60))
    p.pit(BODY, -.80, .10, .27, 1.62, seat=(-.12, 1.95), panel=False, stick=False); p.rear_gun((0, 2.66, -.46), .84, ringy=-.17)
    p.mast((0, 2.90, .95), (0, 3.42, .80)); p.wire((0, 3.41, .80), (0, 3.86, -4.02)); p.wire((0, 3.41, .80), (.0, 2.50, -.95))
    # exhausts, oil cooler and its mouth, the sight tube
    p.pipe([(.60, 1.30, 4.22), (.73, 1.24, 4.06), (.775, 1.215, 3.84), (.775, 1.21, 3.60)], .062)
    p.loft([(4.98, 0, 1.04, .15, .085, 3), (4.8, 0, 1.01, .20, .13, 3), (4.4, 0, .985, .21, .135, 3), (4.05, 0, 1.00, .19, .10, 3), (3.75, 0, 1.03, .12, .05, 2.6)], 'cowl', half=False, mouth=.018)
    p.loft([(4.88, 0, 2.47, .095, .055, 3), (4.7, 0, 2.485, .115, .075, 3), (4.35, 0, 2.49, .11, .06, 3), (4.16, 0, 2.485, .08, .02, 3)], 'cowl', half=False, mouth=.012)
    p.prop((0, 1.75, 5.20), 1.61, 3, spin=[(.215, -.09), (.232, -.05), (.232, .03), (.214, .12), (.168, .21), (.098, .275), (.035, .30), (0, .306)], chord=.25, root=.20)
    p.leg((2.28, 1.36, 2.62), (2.20, .02, 2.56), .37, .105, -(PI/2-.02), (0, .06, 1), door=dict(x=-.20, w=.15, R=.0, top=1.10, foot=.18, side=1), wing=W, well=dict(w=.15), braces=[((1.62, 1.18, 2.62), .42)], rk=.056)
    p.tailwheel((0, 1.60, -4.28), (0, 1.14, -4.50), .155, fixed=True); p.hook((0, 1.36, -2.45), (0, 1.60, -3.75))
    # her torpedo off centre to starboard on its crutches, or three bombs in its place
    p.rack((0, 1.03, 1.35), h=.10, long=.9, arms=(.32, -.32), r=.225)
    p.torpedo((0, .705, 1.05), 5.27, .225, 'store', 'torpedo', ['torpedo', 'bombs'], box_tail=.32, incl=.045)
    p.bomb((0, .72, 1.15), 2.6, .235, 'bombs', 'bombs')
    p.meta.update(span=15.52, stand=[((.02, 2.56), .37), ((1.14, -4.50), .155)], mid=-.03, tip=(7.7, 2.1, 1.9), cuts=dict(root=ROOT, clip=CLIP, tail=-2.95, y=1.3, z=1.6, ty=1.85), nose=(0, 1.75, 5.5), exhaust=[(.775, 1.21, 3.55), (-.775, 1.21, 3.55)], eye=(0, 2.72, 2.42), fold=dict(at=(3.30, 1.50, 1.6), axis=(0, 0, 1), up=2.34, upL=2.62))

RED = hx(0xa3232a)
class Paint(sk.Paint):
    UP, LOW = hx(0x324a33), hx(0xa3a899); COWL = hx(0x1b1d20); BLADE = hx(0x6d3a26); TIP = hx(0xb8322c); TIPW = .07; SPIN = hx(0x6d3a26); SW = dict(cowl=COWL, bay=hx(0x4f7f86), hub=hx(0x6b4030))
    frames = (3.30, 2.50, 1.70, .95, .10, -.55, -1.10, -1.65, -2.20, -2.95, -3.45, -3.95, -4.35); stringers = ((-.30, -4.4, 4.0), (.28, -4.4, 4.0), (-.62, -2.95, .1)); belts = (2.1, 1.3, .5, -.25, -.8, -1.4, -1.95, -2.55, -3.2)
    boxes = ((1.95, 2.45, -.10, .18), (-2.1, -1.72, -.18, .12), (.35, .78, .42, .62), (3.42, 3.95, -.22, .20))
    def line_y(s, z): return np.interp(z, [-5, -4, -2, 0, 2, 5], [1.86, 1.74, 1.56, 1.46, 1.42, 1.44])+.030*np.sin(z*5.1)*np.sin(z*2.3)
    def on_fus(s, k): s.fuselage(k); s.soot(k, 3.62, 1.21, .06, 1.5, -.01, .05); hub = (-1.72, 1.86); sk.hinomaru(k, k.t-(-hub[0] if not k.right else hub[0]), k.y-hub[1], .36, .035); s.band(k)
    def band(s, k): k.mix(RED, k.edge(np.abs(k.z+2.52)-.13)*k.edge(1.45-k.y+0*k.z)*1.)
    def on_cowl(s, k): k.seam(k.z-4.60, k.v); [k.line(k.v-v, k.z > 4.2) for v in (-.75, .05, .85)]; k.box(k.z, k.v, 4.30, 4.55, -.45, -.2)
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(1.3, 7.4, .42), ail=(3.42, 7.2, AIL)); s.tread(k, .8, 1.35, .3, 3.0); sk.hinomaru(k, k.x-5.55, k.z-1.98, .56)
        s.idband(k, .34)
    def idband(s, k, w): k.mix(hx(0xc08a2a), k.edge(np.maximum(W.le(k.x)-k.z-w, np.maximum(1.05-k.x, k.x-4.6)))*.95)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.3, 7.4, .42), ail=(3.42, 7.2, AIL)); s.bared(k, 1.16, 3.24, HINGE); sk.hinomaru(k, k.x-5.55, k.z-1.98, .56); s.idband(k, .16)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.36, 3.2, .42)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.98), (3, -3.95)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.98), (3, -3.95)])
    def on_fin(s, k):
        s.fin(k, F, [(2.05, -4.02), (3.9, -4.08)])
        k.mix(RED, sk.stamp(TEXT, k.t-(-3.86 if k.right else 3.86), k.y, .26, 0, 2.92))
TEXT = sk.text_mask('AI-318', squeeze=.80)
