"""Chance Vought F4U-1C Corsair: the bent wing, two 20 mm a side, a four hundred pound airscrew
turned so close to the deck that the wing was bent for it, and panels that fold up over her hood.
As the British Pacific Fleet flew her, sea blue all over."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.18, 2.30, .955, .672, 1.62, 2, 2.05), (2.95, 2.335, .925, .700, 1.62, 2, 2.05), (2.5, 2.372, .915, .695, 1.62, 2, 2.1), (2.0, 2.405, .912, .688, 1.62, 2, 2.1), (1.5, 2.435, .912, .680, 1.62, 2, 2.1), (1.0, 2.46, .915, .670, 1.62, 2, 2.1), (.68, 2.47, .918, .662, 1.62, 2, 2.1), (.1, 2.455, .930, .648, 1.62, 2, 2.05), (-.60, 2.43, .958, .620, 1.63, 2, 2.05), (-.67, 2.795, .962, .617, 1.63, 1.72, 2.05), (-1.1, 2.735, 1.005, .592, 1.64, 1.78, 2), (-1.7, 2.65, 1.080, .545, 1.67, 1.85, 2), (-2.4, 2.555, 1.175, .478, 1.71, 1.92, 2), (-3.1, 2.455, 1.275, .405, 1.76, 2, 2), (-3.8, 2.345, 1.395, .318, 1.81, 2, 2), (-4.4, 2.235, 1.510, .235, 1.85, 2, 2), (-4.9, 2.135, 1.612, .160, 1.87, 2, 2), (-5.25, 2.06, 1.69, .110, 1.875, 2, 2), (-5.45, 2.0, 1.76, .065, 1.88, 2, 2), (-5.55, 1.93, 1.85, .012, 1.885, 2, 2)])
ZF = 3.95
COWL = Body([(ZF, 2.105, 1.135, .490, 1.62, 2, 2), (ZF-.03, 2.19, 1.05, .572, 1.62, 2, 2), (ZF-.09, 2.258, .982, .638, 1.62, 2, 2), (ZF-.21, 2.310, .930, .688, 1.62, 2, 2), (ZF-.42, 2.335, .908, .712, 1.62, 2, 2), (3.10, 2.345, .905, .720, 1.62, 2, 2)])
ROOT, CLIP = .92, 2.46
W = Surf([(.6, 2.35), (2.4, 2.39), (5.6, 2.155)], [(.6, -.335), (2.45, -.325), (3.6, -.175), (5.6, .30)], [(.6, 1.535), (.80, 1.485), (1.0, 1.405), (1.75, 1.045), (1.95, .955), (2.12, .905), (2.30, .885), (2.50, .90), (6.25, 1.545)], [(.6, .165), (2.4, .165), (6.25, .10)], ROOT, 6.249, CLIP, (5.35, 1.15, 2.2, 2.1), 2.0, .2, extra=(1.75, 1.95, 2.12, 2.30))
S = Surf([(0, -3.98), (2.1, -4.36)], [(0, -5.41), (2.1, -5.28)], [(0, 2.055), (2.6, 2.055)], .09, .08, 2.53, None, (2.05, -4.92, 2.3, 2.3), 0, 0, 0)
F = Fin([(2.36, -3.06), (2.55, -3.17), (3.4, -3.50)], [(2.10, -4.98), (2.4, -4.83), (3.4, -4.60)], 2.12, 3.915, (3.25, -4.03, 2.3, 2.3), .095)
HINGE = [(.92, .22), (2.46, .22), (3.55, .30)]; AIL = [(3.66, .26), (5.82, .60)]
HOOD = [(.12, 2.875, 2.285, .318), (-.12, 2.905, 2.275, .332), (-.40, 2.885, 2.275, .334), (-.655, 2.825, 2.285, .325)]
INFO = dict(R=2.02, crew=[(-.12, 2.70)], hoodc=2.28); OWN = dict(fus=(2, -3.75, -.9), fin=(1, 2.7, 3.8))
BLUE = hx(0x2a3c63)
def build(p):
    p.fuselage(BODY, tail=-2.75); p.cowl(COWL, lip=.88, gills=(9, .16, .026, .30, 1.70), engine=dict(z=3.62, r=.60, n=9, rows=2, y=1.62, hub=.22))
    p.wing(W, body=BODY, fillet=dict(aft=-.10, fore=.05, up=.05, dn=.05, bulge=.25, rise=0)); p.flap(W, 'brakeR', 1.00, 2.40, HINGE, 'wingInR', back=.02, ribs=5, open=-.95); p.flap(W, 'brakeOR', 2.52, 3.58, HINGE, 'wingOutR', back=.02, ribs=4, open=-.95); p.hinges(W, (4.1, 5.0, 5.7), AIL, lambda x: 'wingOutR', 'upper', r=.026)
    # the air for her oil coolers and her blower, drawn in at the roots of her wings
    if p.hi:
        xs = np.linspace(.98, 1.62, 9); m = A([W.pt(x, float(W.le(x))-.012, -1) for x in xs]); zc = m[:, 2]; yc = A([float(W._y(x)) for x in xs])-.015; e = np.sqrt(np.clip(1-(np.linspace(-1, 1, 9))**6, 0, 1))*.088
        ring = np.concatenate([np.stack([xs, yc+e, zc], -1), np.stack([xs, yc-e, zc], -1)[::-1]]); ring = np.concatenate([ring, ring[:1]]); c = ring[:-1].mean(0); q = lambda k, dz: c+(ring-c)*[1-(1-k)*.25, k, 1]+[0, 0, dz]
        p.h(facing(sheet(A([q(1.45, -.045), q(1.30, .030), q(1.12, .045), q(1.0, .030), q(.98, -.03)])), (0, 0, 1)), 'upper', 'wingInR', 70); p.h(facing(sheet(A([q(.98, -.03), q(.96, -.20)])), lambda k: (c-k)*[1, 1, 0]), 'duct', 'wingInR'); p.h(each(A([[[xs[4], yc[4], zc[4]-.10], a, b] for a, b in zip(q(.99, -.10), q(.99, -.10)[1:])]), (0, 0, 1)), None, 'wingInR', tag=22)
        for i in (2, 4, 6): p.h(beam((xs[i], yc[i]-e[i]*.98, zc[i]-.02), (xs[i], yc[i]+e[i]*.98, zc[i]-.02), (1, 0, 0), .10, .008), 'metal', 'wingInR', tag=7)
    p.guns(W, (2.86, 3.08), lambda x: 'wingOutR', out=.62, r=.025); p.lights(W, 5.62); p.pitot(W, 5.72, out=.42, side=1); p.stab(S); p.fin(F)
    if p.hi:
        for x in (2.86, 3.08): z = float(W.le(x)); y = float(W.at(x, z-.004, 1))-.008; p.h(tube([(x, y, z-.08), (x, y, z+.14), (x, y, z+.17)], [.050, .044, .028], 14), 'upper', 'wingOutR')
    p.canopy(HOOD, .12, -.655, frames=[(.10, .040), (-.63, .040)], rails=[(.10, .012), (.72, .009)], screen=((.165, 2.475, .655), (.13, 2.79, .26), .62), aft=None); p.w(box((0, 2.56, -.63), (.50, .44, .03)), None, tag=22) if p.hi else 0
    p.mast((0, 2.38, 1.82), (0, 3.10, 1.82), .035); p.wire((0, 3.09, 1.82), (0, 3.93, -3.95)); p.mast((0, 2.66, -1.50), (0, 3.12, -1.50), .028); p.mast((0, 1.02, -1.20), (0, .70, -1.24), .020, .010)
    [p.pipe([(x-.06, y+.10, 2.96), (x-.01, y+.02, 2.82), (x, y, 2.66), (x, y-.004, 2.54)], .046) for x, y in ((.46, 1.03), (.56, 1.12), (.36, .965))]
    p.prop((0, 1.62, 4.18), 2.02, 3, chord=.33, root=.28, tip=.5); p.w(lathe([(0, .20), (.090, .20), (.105, .24), (.105, .36), (.085, .42), (.04, .455), (0, .46)], (0, 1.62, 4.18), 'z', 18), 'hub', 'prop', 45, 7)
    p.leg((1.78, .92, 2.02), (1.86, -.30, 2.18), .41, .10, 2*PI/3, (1, 1, 1), door=dict(x=-.14, w=.17, R=.0, top=.80, foot=.12, side=-1), wing=W, well=dict(w=.17), braces=[((1.70, .92, 1.42), .42, .026)], rk=.064)
    p.tailwheel((0, 1.42, -3.62), (0, .88, -3.88), .16, up=-1.5); p.hook((0, 1.30, -3.32), (0, 1.52, -4.45), r=.018)
    p.meta.update(span=12.5, stand=[((-.30, 2.18), .41), ((.88, -3.88), .16)], mid=-.34, tip=(6.2, 1.56, 1.2), cuts=dict(root=ROOT, clip=CLIP, tail=-2.75, y=1.15, z=1.1, ty=1.72, reach=.55), nose=(0, 1.62, 4.65), exhaust=[(.56, 1.10, 2.48), (-.56, 1.10, 2.48)], eye=(0, 2.72, -.10), fold=dict(at=(CLIP, 1.09, 1.4), axis=(0, 0, 1), up=2.12))
class Paint(sk.Paint):
    UP = LOW = hx(0x24324c); BLADE = hx(0x1b1b1d); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=UP, bay=hx(0x8a9a52), hub=hx(0x8b8e90), flapin=hx(0x8a9a52), doorin=hx(0x24324c), leg=hx(0xa6aaa8))
    frames = (2.45, 1.85, 1.30, .68, .05, -.67, -1.45, -1.90, -2.30, -2.75, -3.2, -3.75, -4.25, -4.65, -5.0); stringers = ((-.62, -.6, 2.8), (-.42, -4.6, -.7), (.18, -4.6, 2.8), (.58, -3.2, 2.8)); belts = (2.2, 1.6, 1.0, .35, -.3, -1.05, -1.68, -2.1, -2.52, -2.98, -3.45, -4.0, -4.45); boxes = ((1.42, 1.80, -.86, -.66), (-3.52, -3.28, -.30, -.10), (.42, .56, -.70, -.62), (-1.35, -.80, .42, .62))
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.50, 1.09, .10, 2.2, .0, .06, amount=1.0); g = 1 if not k.right else -1; u, v = k.t-2.02*g, k.y-1.86; bar(k, u, v, .30); k.mix(sk.WHITE, sk.stamp(TEXT, k.t-2.98*g, k.y, .34, 0, 1.90)); k.mix(sk.WHITE, sk.stamp(NAVY, k.t-3.62*g, k.y, .070, 0, 2.06)); k.mix(sk.WHITE, sk.stamp(SER, k.t-3.62*g, k.y, .095, 0, 1.93))
        k.mix(hx(0x15140f), k.edge(np.maximum(np.abs(k.z-1.25)-.56, .0-k.y+2.30))*0); d = np.hypot((k.z-1.25)/.26, k.x/.20)-1; k.line(d*.2, k.y > 2.2)
        q = np.maximum(np.abs(k.z+.92)-.19-.35*(k.y-2.5), np.abs(k.y-2.50)-.0); 
    def on_cowl(s, k): k.seam(k.z-3.68, k.v); [k.line(k.v-v) for v in (-.95, .05, 1.0)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.1, 5.8, .36), ail=(3.66, 5.82, AIL)); s.tread(k, .80, 1.30, -.2, 1.7); k.box(k.x, k.z, 2.75, 3.28, .85, 1.45); k.box(k.x, k.z, 3.32, 3.95, .85, 1.45); fab(k); bar(k, k.x-4.95, k.z-1.25, .40)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.1, 5.8, .36), ail=(3.66, 5.82, AIL)); s.bared(k, 1.00, 2.40, HINGE); s.bared(k, 2.52, 3.58, HINGE); fab(k); bar(k, k.x-4.95, k.z-1.25, .40)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.1, 3.6, .30)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.86), (3, -4.86)], ribs=.32)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.86), (3, -4.86)], ribs=.32)
    def on_fin(s, k): s.fin(k, F, [(2.1, -4.0), (3.95, -4.0)]); k.mix(sk.WHITE, sk.stamp(CODE, k.t-(-3.72 if k.right else 3.72), k.y, .24, 0, 3.10))
def bar(k, u, v, r):
    """The British Pacific Fleet's roundel: blue and white, with bars."""
    b = np.maximum(np.abs(u)-1.95*r, np.abs(v)-r*.25); k.mix(BLUE, k.edge(b-r*.11)); k.mix(sk.WHITE, k.edge(b)); sk.rings(k, u, v, [(r, BLUE), (r*.56, sk.WHITE)])
def fab(k): k.ribs(k.x, np.arange(3.7, 5.6, .30), (k.z < 1.42) & (k.x > 3.62) & (k.x < 5.62), .12)      # the cloth of her outer panels
TEXT, NAVY, SER, CODE = sk.text_mask('114', squeeze=.85), sk.text_mask('ROYAL NAVY', squeeze=.8), sk.text_mask('KD736', squeeze=.8), sk.text_mask('Q', squeeze=.9)
