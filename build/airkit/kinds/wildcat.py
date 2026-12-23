"""Grumman F4F-4 Wildcat: six guns in wings that fold back along her, and wheels that wind
up into the sides of her belly. Nothing here is off the non-commercial model in assets/."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.26, 1.945, .59, .680, 1.27, 2, 2), (2.9, 2.00, .555, .700, 1.27, 2, 2.05), (2.45, 2.06, .50, .705, 1.27, 2.05, 2.1), (2.0, 2.115, .455, .698, 1.26, 2.1, 2.15), (1.5, 2.125, .435, .682, 1.26, 2.15, 2.15), (1.0, 2.13, .46, .660, 1.27, 2.15, 2.15), (.62, 2.135, .50, .632, 1.28, 2.15, 2.1), (.555, 2.42, .507, .626, 1.28, 1.95, 2.1), (.3, 2.375, .545, .604, 1.29, 1.95, 2.1), (-.2, 2.26, .635, .556, 1.31, 1.95, 2.1), (-.8, 2.13, .755, .492, 1.36, 2, 2.05), (-1.5, 2.045, .905, .405, 1.42, 2, 2), (-2.2, 1.99, 1.03, .315, 1.49, 2, 2), (-2.9, 1.94, 1.165, .215, 1.55, 2, 2), (-3.4, 1.89, 1.28, .135, 1.59, 2, 2), (-3.75, 1.82, 1.38, .070, 1.61, 2, 2), (-3.96, 1.70, 1.51, .015, 1.61, 2, 2), (-3.985, 1.63, 1.58, .004, 1.61, 2, 2)])
ZF = 4.24
COWL = Body([(ZF, 1.70, .80, .455, 1.25, 2, 2), (ZF-.03, 1.79, .705, .545, 1.25, 2, 2), (ZF-.10, 1.865, .635, .615, 1.25, 2, 2), (ZF-.22, 1.92, .585, .665, 1.25, 2, 2), (ZF-.42, 1.95, .558, .696, 1.255, 2, 2), (3.2, 1.965, .558, .705, 1.26, 2, 2)])
ROOT, CLIP = .92, 2.30
W = Surf([(.6, 3.02), (2.3, 2.86), (5.4, 2.66)], [(.6, .66), (2.3, .80), (5.4, 1.36)], [(.6, 1.12), (2.3, 1.19), (5.79, 1.44)], [(.6, .155), (2.3, .14), (5.79, .10)], ROOT, 5.789, CLIP, (5.28, 2.02, 2.8, 2.6), 0, 0)
S = Surf([(0, -2.62), (1.8, -3.06)], [(0, -3.80), (1.8, -3.68)], [(0, 1.88), (2.1, 1.88)], .10, .06, 2.085, None, (1.72, -3.36, 2.8, 2.8), 0, 0, 0)
F = Fin([(1.90, -2.25), (2.35, -2.56), (3.1, -2.84)], [(1.60, -3.98), (2.4, -3.90), (3.1, -3.72)], 1.62, 3.52, (3.0, -3.26, 2.6, 2.6), .10)
HINGE = [(.92, 1.10), (2.25, 1.20), (4.0, 1.40)]; AIL = [(4.10, 1.46), (5.36, 1.66)]
HOOD = [(1.56, 2.475, 2.085, .325), (1.2, 2.515, 2.085, .345), (.85, 2.49, 2.09, .345), (.57, 2.425, 2.095, .33)]
INFO = dict(R=1.485, crew=[(1.12, 2.32)], hoodc=2.09)
WELL = (2.80, .99)       # z, y of the hole her wheel winds up into
OWN = dict(fus=(2, -3.0, -.2))
FINE = dict(fus=1.1)
def build(p):
    p.fuselage(BODY, tail=-2.02); p.cowl(COWL, lip=.88, gills=(5, .13, .022, .55, 1.45), engine=dict(z=3.98, r=.50, n=7, rows=2, y=1.25, hub=.20))
    p.wing(W, body=BODY, fillet=dict(aft=-.10, fore=.06, up=.10, dn=.06, bulge=.35))
    p.flap(W, 'brakeR', 1.02, 2.25, HINGE, 'wingInR', back=.02, ribs=4, open=-.95); p.flap(W, 'brakeOR', 2.35, 4.02, HINGE, 'wingOutR', back=.02, ribs=5, open=-.95); p.hinges(W, (4.4, 5.1), AIL, lambda x: 'wingOutR', 'lower')
    p.guns(W, (2.72, 2.96, 3.36), lambda x: 'wingOutR', out=.05, r=.022); p.lights(W, 5.52); p.pitot(W, 5.0, out=.42); p.stab(S); p.fin(F)
    p.canopy(HOOD, 1.56, .57, frames=[(1.55, .05), (1.20, .030), (.60, .045)], rails=[(.42, .010, 1.56, .57)], screen=((.14, 2.12, 2.04), (.12, 2.43, 1.68), .62), aft=None)
    p.w(box((0, 2.24, .60), (.42, .24, .02)), None, tag=22) if p.hi else 0
    p.mast((0, 2.20, .02), (0, 2.86, -.10), .04); p.wire((0, 2.85, -.10), (0, 3.45, -3.32)); p.wire((0, 2.85, -.10), (0, 2.08, -1.05))
    p.loft([(3.98, 0, 1.92, .09, .045, 3), (3.8, 0, 1.955, .10, .045, 3), (3.4, 0, 1.955, .06, .02, 3)], 'upper', half=False, mouth=.012) if p.hi else 0
    p.pipe([(.20, .62, 3.20), (.24, .54, 3.06), (.26, .50, 2.86), (.26, .49, 2.78)], .05)
    for x in ((1.38,) if p.hi else ()): p.loft([(1.95, x, .985, .13, .055, 3), (1.75, x, .98, .15, .07, 3), (1.35, x, .99, .13, .05, 3), (1.12, x, 1.01, .10, .02, 3)], 'lower', 'wingInR', mouth=.012)      # oil and intercooler ducts under her wing
    p.prop((0, 1.25, 4.50), 1.485, 3, chord=.27, root=.25, tip=.5, cuff=True); p.w(lathe([(0, .22), (.036, .22), (.042, .36), (.035, .42), (0, .425)], (0, 1.25, 4.50), 'z', 14), 'hub', 'prop', 45, 7)
    # her legs: struts from under her belly out to the wheel, that go straight up into her, the wheel flush in her side
    a, wh, r, tw = A([.30, .72, 2.67]), A([.955, -.16, 2.80]), .335, .085; g = 'gearR'; k = 10 if p.hi else 5; h = lambda T, m='leg', t=0: p.h(T, m, g, 45, t); hub = wh-[.10, 0, 0]
    h(tube([a, a+(hub-a)*.55, a+(hub-a)*.56, hub], [.040, .040, .030, .030], k)); h(tube([a+[-.02, .0, -.52], hub+[0, .02, -.02]], .026, k)); h(tube([a+[-.04, .06, .34], hub+[-.04, .05, .02]], .022, k)); h(tube([a+[-.22, -.10, .02], a+(hub-a)*.62], .022, k)); h(tube([hub-[.05, 0, 0], wh+[tw, 0, 0]], .038, k))
    p.wheel(wh, r, tw, g, hub='wheel'); p.h(facing(fan(wh+[tw+.012, 0, 0], [wh+[tw+.004, r*.66*math.cos(t), r*.66*math.sin(t)] for t in np.linspace(0, 2*PI, 25)]), (1, 0, 0)), 'lower', g)
    if p.hi: h(beam(a+(hub-a)*.18+[.0, .05, 0], hub+[-.06, .10, 0], (-.6, .7, 0), .10, .008)); h(tube([hub+[.0, .06, .05], a+(hub-a)*.5+[.02, .0, .09], a+[0, -.02, .05]], .007, 6), 'tyre', 6)
    sx = float(BODY.side(WELL[0], WELL[1]))-wh[0]-tw+.022; p.move('gearR', pair='gear', kind='gear', at=a.tolist(), axis=[1, 0, 0], up=0, stow=True, tuck=WELL[1]-wh[1], slide=sx)
    p.tailwheel((0, 1.24, -3.10), (0, .86, -3.36), .125, fixed=True); p.hook((0, 1.35, -3.62), (0, 1.40, -3.93), r=.014)
    p.meta.update(span=11.58, stand=[((-.16, 2.80), .335), ((.86, -3.36), .125)], mid=.13, tip=(5.75, 1.45, 2.0), cuts=dict(root=ROOT, clip=CLIP, tail=-2.02, y=1.12, z=1.8, ty=1.5), nose=(0, 1.25, 4.9), exhaust=[(.26, .49, 2.75), (-.26, .49, 2.75)], eye=(0, 2.40, 1.18), fold=dict(at=(2.30, 1.42, 2.28), axis=(1, 1, -1), up=2*PI/3))
STAR = dict(blue=hx(0x1f2d49))
class Paint(sk.Paint):
    UP, LOW = hx(0x54687a), hx(0xb3b6b1); BLADE = hx(0x1f1f21); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=UP, bay=hx(0x6d7a4a), hub=hx(0x8b8e90), flapin=hx(0x7a8250))
    frames = (2.9, 2.45, 2.0, 1.5, 1.0, .56, .1, -.45, -1.0, -1.5, -2.02, -2.6, -3.1, -3.5); stringers = ((-.42, -3.4, 3.2), (-.05, -3.4, 3.2), (.38, -3.4, 3.2)); belts = (2.7, 2.2, 1.75, 1.25, .8, .3, -.2, -.72, -1.25, -1.75, -2.3, -2.85, -3.3)
    boxes = ((-1.15, -.72, .02, .36), (.75, 1.35, -.62, -.36), (-.35, -.02, -.2, .1))
    def line_y(s, z): return np.interp(z, [-4, -2.5, 0, 3, 4.3], [1.46, 1.30, .92, .86, .88])+.02*np.sin(z*4)
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.75, .50, .10, 1.8, .0, .06, amount=1.1)
        d = np.maximum(np.abs(k.z-.80)-.15, np.abs(k.y-.66)-.085); k.mix(hx(0x222c30), k.edge(d)); k.line(d-.012)       # the window by the pilot's feet
        d = np.hypot(k.z-WELL[0], k.y-WELL[1]); k.mix(sk.SOOT, k.edge(d-.355)); k.line(d-.365); k.riv = np.where(d < .35, 0, k.riv); k.lines = np.where(d < .35, 0, k.lines)
        sk.star(k, k.t-(1.30 if not k.right else -1.30), k.y-1.42, .33, **STAR); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-(.56 if not k.right else -.56), k.y, .30, 0, 1.50)); k.mix(sk.WHITE, sk.stamp(NAVY, k.t-(2.62 if not k.right else -2.62), k.y, .10, 0, 1.68))
    def on_cowl(s, k): k.seam(k.z-3.72, k.v); [k.line(k.v-v, k.z > 3.3) for v in (-.72, .1, .8)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.15, 5.4, .36), ail=(4.10, 5.36, AIL)); s.tread(k, .75, 1.25, 1.0, 2.6); k.box(k.x, k.z, 2.6, 3.1, 1.75, 2.35); k.box(k.x, k.z, 3.2, 3.55, 1.75, 2.35); sk.star(k, k.x-4.55, k.z-2.10, .46, **STAR)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.15, 5.4, .36), ail=(4.10, 5.36, AIL)); s.bared(k, 1.02, 2.25, HINGE); s.bared(k, 2.35, 4.02, HINGE); [k.box(k.x, k.z, x-.03, x+.03, 1.9, 2.08) for x in (2.72, 2.96, 3.36)]; sk.star(k, k.x-4.65, k.z-2.10, .46, **STAR)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.2, 4, .30)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -3.34), (3, -3.36)], ribs=.32)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -3.34), (3, -3.36)], ribs=.32)
    def on_fin(s, k): s.fin(k, F, [(1.6, -3.32), (3.52, -3.32)])
TEXT = sk.text_mask('12', squeeze=.9); NAVY = sk.text_mask('F', squeeze=.9)
