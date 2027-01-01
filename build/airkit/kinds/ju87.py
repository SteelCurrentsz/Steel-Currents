"""Junkers Ju 87, the carrier's Stuka: the C with an SC 500 under her and an SC 250 beneath each
wing, and the torpedo carrier. A cranked wing with its flaps slung clear behind it, wheels in
trousers, slatted brakes, and panels that turn on edge and swing back along her sides."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(4.16, 2.16, 1.60, .335, 1.90, 2.1, 2.1), (3.95, 2.27, 1.525, .405, 1.90, 2.2, 2.2), (3.6, 2.37, 1.46, .485, 1.91, 2.3, 2.3), (3.2, 2.45, 1.38, .535, 1.93, 2.3, 2.4), (2.7, 2.525, 1.275, .572, 1.95, 2.25, 2.4), (2.2, 2.615, 1.185, .592, 1.97, 2.15, 2.4), (1.75, 2.71, 1.145, .596, 1.98, 2.05, 2.4), (1.55, 2.735, 1.138, .595, 1.98, 2.0, 2.4), (1.0, 2.68, 1.138, .588, 1.98, 2.1, 2.35), (.3, 2.62, 1.165, .565, 1.98, 2.15, 2.3), (-.4, 2.57, 1.245, .528, 1.98, 2.15, 2.25), (-1.1, 2.52, 1.395, .478, 1.99, 2.15, 2.15), (-1.7, 2.482, 1.45, .428, 2.0, 2.1, 2.1), (-2.5, 2.44, 1.525, .358, 2.02, 2.05, 2.05), (-3.3, 2.42, 1.595, .292, 2.04, 2, 2), (-4.0, 2.42, 1.66, .235, 2.07, 2, 2), (-4.7, 2.44, 1.725, .175, 2.10, 2, 2), (-5.4, 2.40, 1.79, .115, 2.10, 2, 2), (-5.95, 2.30, 1.87, .055, 2.08, 2, 2), (-6.18, 2.14, 1.97, .010, 2.06, 2, 2)])
ROOT, CLIP = .84, 1.64
W = Surf([(.4, 2.04), (1.47, 2.02), (6.75, 1.655)], [(.4, -.92), (1.47, -.72), (6.75, .76)], [(.4, 1.695), (1.40, 1.455), (1.56, 1.455), (6.9, 2.235)], [(.4, .175), (1.5, .165), (6.9, .110)], ROOT, 6.899, CLIP, (6.62, 1.25, 3.2, 3.2), 2.0, .2, extra=(1.40, 1.56))
fz = lambda x, k: float(np.interp(x, [.4, 1.47, 6.75], [-.90, -.70, .72])) if k == 0 else float(np.interp(x, [.4, 1.47, 1.5, 4.2, 4.25, 6.75], [-1.32, -1.16, -1.12, -.33, -.30, .50]))
def flapy(x): return np.interp(x, [.4, 1.40, 1.56, 6.9], [1.695, 1.455, 1.455, 2.235])-.115
FL = [Surf([(a, fz(a, 0)), (b, fz(b, 0))], [(a, fz(a, 1)), (b, fz(b, 1))], [(a, float(flapy(a))), (b, float(flapy(b)))], .13, a, b, None, None, 6., 0, .02) for a, b in ((.72, 1.40), (1.70, 4.18), (4.24, 6.72))]
S = Surf([(0, -4.62), (2.4, -4.62)], [(0, -5.70), (2.4, -5.70)], [(0, 2.565), (2.5, 2.565)], .105, .04, 2.42, None, None, 0, 0, 0)
F = Fin([(2.42, -4.12), (2.70, -4.42), (3.5, -4.78)], [(1.80, -6.18), (2.1, -6.30), (3.5, -6.20)], 1.82, 3.905, (3.62, -5.45, 3.4, 3.4), .095)
HOOD = [(1.30, 3.015, 2.545, .360), (1.05, 3.045, 2.54, .378), (.4, 3.050, 2.53, .385), (-.25, 3.048, 2.52, .378), (-.55, 3.020, 2.515, .365), (-.85, 2.935, 2.51, .335), (-.98, 2.86, 2.51, .305)]
INFO = dict(R=1.70, crew=[(.72, 2.82), (-.45, 2.80)], hoodc=2.53, spinline=.02); OWN = dict(fus=(2, -4.0, -1.0), wingU=(0, .5, 6.95), stabU=(0, .02, 2.45), upwU=(0, .6, 6.8), fin=(1, 2.75, 3.85))
X = 1.47; YH = (0, 1.19, 1.72)
BACK, BY = folded(((1, 0, 0), -1.45), ((0, 1, 0), 1.50))
def build(p):
    p.fuselage(BODY, tail=-2.60); p.wing(W, body=BODY, fillet=dict(aft=-.30, fore=.05, up=.10, dn=.06, bulge=.30))
    for f, sg in zip(FL, ('wingInR', 'wingOutR', 'wingOutR')): p.wing(f, ('upwU', 'upwL'), (sg, sg, sg), caps=False, n=8 if p.hi else 4)
    if p.hi:       # what her flaps hang on
        for x in (1.05, 2.35, 3.70, 4.75, 6.10): z = float(W.te(x)); y = float(W._y(x)); p.h(beam((x, y-.02, z+.30), (x, float(flapy(x))-.02, fz(x, 0)-.12), (1, 0, 0), .10, .016), 'lower', 'wingInR' if x < CLIP else 'wingOutR')
    p.slat(W, 'brakeR', 1.86, 4.05, 1.62, .15, .17, 'wingOutR', open=-1.45)
    p.canopy(HOOD, 1.30, -.98, frames=[(1.285, .040), (.92, .022), (.55, .022), (.24, .050), (-.10, .022), (-.30, .045), (-.62, .024)], rails=[(.34, .010), (.72, .010)], screen=((.175, 2.745, 1.60), (.155, 2.965, 1.37), .66))
    p.rear_gun((0, 2.74, -.90), 1.02, twin=True, pan=False, ring=0, ringy=-.10); p.w(lathe([(.0, .02), (.15, .015), (.165, -.02), (.0, -.03)], (0, 2.74, -.955), 'z', 18), 'metal', 'gun' if False else 'body', tag=7) if p.hi else 0
    p.guns(W, (1.98,), lambda x: 'wingOutR', out=.16, r=.018); p.lights(W, 6.55); p.pitot(W, 4.85, out=.86); p.stab(S); p.fin(F)
    if p.hi: p.h(facing(sheet(A([[(2.43, 2.50, -4.60), (2.43, 2.50, -5.02)], [(2.43, 2.74, -4.66), (2.43, 2.74, -4.98)]]))*[1, 1, 1], (1, 0, 0)), 'upper', 'tail'); p.h(lathe([(0, .55), (.07, .52), (.09, .40), (.10, .0), (.09, -.45), (.06, -.56), (0, -.58)], (0, 0, 0), 'z', 12)*[.30, 1, 1]+[2.42, 2.565, -5.15], 'upper', 'tail', 60)
    p.strut((.16, 1.82, -4.42), (1.05, 2.53, -4.72), .085, .036, 'lower', 'tail'); p.strut((.15, 1.82, -4.62), (1.05, 2.53, -5.05), .075, .032, 'lower', 'tail')
    p.mast((0, 3.03, -.05), (0, 3.86, -.05), .040, .018); p.wire((0, 3.85, -.05), (0, 3.86, -5.00))
    p.stubs(BODY, np.linspace(3.98, 2.86, 6), lambda z: 1.80, w=.060, h=.045, long=.17, out=.0)
    p.loft([(3.76, 0, 1.31, .29, .30, 3.4), (3.60, 0, 1.28, .33, .33, 3.4), (3.2, 0, 1.24, .345, .32, 3.4), (2.80, 0, 1.18, .33, .27, 3.4)], 'chin', half=False, mouth=.020, exit=.016, n=30)
    if p.hi:
        for z, d in ((2.82, 0),): [p.w(box((x, 1.10, 2.72), (.20, .012, .17)), 'chin') for x in (-.21, 0, .21)]
        p.loft([(3.55, 0, 2.38, .16, .035, 3), (3.35, 0, 2.43, .19, .06, 3), (3.05, 0, 2.475, .17, .045, 3), (2.8, 0, 2.515, .08, .01, 3)], 'upper', half=False, mouth=.010)
    p.prop((0, 1.90, 4.32), 1.70, 3, spin=[(.330, -.14), (.335, -.07), (.325, .06), (.290, .18), (.225, .31), (.135, .42), (.050, .475), (0, .485)], chord=.285, root=.27, tip=.55)
    # her trousers: a tapered leg from the crank of her wing and a spat like a boot
    leg = lambda a, b, w, t, n=5: [p.strut(q0, q1, w, t, 'spat', 'wingInR', k=16) for q0, q1 in zip(np.linspace(a, b, n+1), np.linspace(a, b, n+1)[1:])]      # in lengths, so its shading is its own
    leg((X, 1.50, 1.60), (X, .80, 1.62), .80, .285)
    leg((X, .86, 1.64), (X, .42, 1.66), .66, .225); leg((X, .83, 1.62), (X, .79, 1.62), .83, .302)
    p.loft([(2.47, X, .14, .03, .10, 2), (2.43, X, .165, .095, .19, 2.1), (2.30, X, .21, .150, .285, 2.3), (2.05, X, .255, .185, .335, 2.4), (1.75, X, .285, .188, .325, 2.4), (1.42, X, .30, .160, .285, 2.3), (1.15, X, .295, .115, .20, 2.1), (.95, X, .275, .065, .115, 2), (.84, X, .26, .012, .03, 2)], 'spat', 'wingInR', n=20)
    p.wheel((X, 0, 1.93), .405, .105, 'wingInR'); p.w(tube([(-X, 1.17, 1.98), (-X, 1.17, 2.14)], .035, 10), 'metal', 'wingInL', tag=7) if p.hi else 0
    if p.hi:       # the sirens on her legs
        for q in (-1, 1): p.h(turned(tris([(X-.012, 1.17+q*.03, 2.12), (X+.012, 1.17+q*.03, 2.09), (X+.030, 1.17+q*.32, 2.09), (X-.030, 1.17+q*.32, 2.12), (X-.012, 1.17+q*.03, 2.105), (X+.012, 1.17+q*.03, 2.075), (X+.030, 1.17+q*.32, 2.075), (X-.030, 1.17+q*.32, 2.105)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])), 'wood', 'wingInR'); 
        p.h(lathe([(0, .10), (.035, .08), (.045, .02), (.045, -.10), (0, -.12)], (X, 1.17, 2.08), 'z', 12), 'spat', 'wingInR', 60)
    p.tailwheel((0, 1.78, -5.10), (0, 1.41, -5.36), .155, fixed=True); p.hook((0, 1.62, -3.45), (0, 1.74, -4.60), r=.018)
    G = ['bombs', 'torpedo']; p.rack((0, 1.14, 1.05), h=.10, long=.8, r=.235); p.bomb((0, .80, 1.05), 2.0, .235, 'store', 'bombs', G, swing=(YH, -.7)); p.trapeze(YH, (0, .80, 1.05), .235); p.torpedo((0, .80, .25), 4.9, .225, 'fish', 'torpedo', G, incl=.045)
    y = float(W.at(4.23, 1.05, -1)); p.bomb((4.23, y-.27, 1.05), 1.64, .184, 'bomb', 'bombs', G, pair=True, wing=True, seg='wingOutR'); p.h(box((4.23, y-.05, 1.05), (.06, .13, .34)), 'metal', 'wingOutR', tag=7)
    p.meta.update(span=13.8, stand=[((0, 1.93), .405), ((1.41, -5.36), .155)], mid=-.57, tip=(6.86, 2.25, 1.25), cuts=dict(root=ROOT, clip=CLIP, tail=-2.60, y=1.47, z=1.0, ty=1.98), nose=(0, 1.90, 4.80), exhaust=[(.58, 1.80, z) for z in (3.6, 2.7)]+[(-.58, 1.80, z) for z in (3.6, 2.7)], eye=(0, 2.84, .72), fold=dict(at=(CLIP, 1.47, .42), axis=BACK, up=BY))
LINES = ((1, .45, -1.4), (1, -.8, 2.6), (-.55, 1, 2.6), (.30, 1, -.35), (1, .85, 5.0), (1, -1.0, -5.0), (-.75, 1, -4.4), (.5, 1, 3.6))
class Paint(sk.Paint):
    UP, UP2, LOW = hx(0x3d4838), hx(0x535f45), hx(0x8fa3ab); BLADE = hx(0x2c3429); TIP = None; SPIN = hx(0x3d4838); wear = .9; SW = dict(cowl=UP, hub=hx(0x4b5046), slat=hx(0x7f9299), spat=hx(0x8fa3ab), chin=hx(0x8fa3ab), wood=hx(0x6d5a3c))
    frames = (3.72, 2.88, 2.32, 1.62, .95, .25, -.45, -1.05, -1.70, -2.60, -3.40, -4.05); stringers = ((-.42, -4.4, 1.6), (.0, -4.4, 4.1), (.38, -4.2, 1.6)); belts = (3.3, 2.6, 1.95, 1.28, .6, -.1, -.75, -1.38, -2.0, -2.35, -2.8, -3.1, -3.7, -4.3); boxes = ((-2.60, -2.36, -.30, -.16), (3.0, 3.6, -.55, -.20), (-.65, -.45, -.42, -.36), (1.70, 1.90, .15, .45))
    def base(s, k):
        super().base(k); c = k.chart
        if c in ('wingU', 'stabU', 'upwU', 'fus', 'fin', 'dorsal'):
            q = k.c.copy(); sk.splinter(k, s.UP2, LINES)
            if c == 'fus': top = np.clip(.5-(s.line_y(k.z)-k.y)/.012, 0, 1)[:, None]; k.c = q*(1-top)+k.c*top
    def line_y(s, z): return np.interp(z, [-6, -3, -1, 1, 2.6, 4.2], [1.88, 1.74, 1.62, 1.55, 1.62, 1.74])
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 2.72, 1.79, .07, 2.4, -.005, .06, amount=1.25); g = 1 if not k.right else -1; sk.balken(k, k.t-2.42*g, k.y-2.02, .33); k.mix(sk.SOOT*1.2, sk.stamp(CODE[0], k.t-1.72*g, k.y, .34, 0, 2.03)); k.mix(sk.SOOT*1.2, sk.stamp(CODE[1], k.t-3.10*g, k.y, .34, 0, 2.05)); k.line((k.z-2.05-.35*(k.y-1.9)), w=.007)
        k.mix(sk.SOOT*1.4, k.edge(np.maximum(np.abs(k.y-1.80)-.065, np.maximum(k.z-4.08, 2.70-k.z)))*.8)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.1, 6.7, .42)); s.tread(k, .70, 1.12, -.5, .9); k.box(k.x, k.z, 1.80, 2.30, .55, 1.15); sk.balken(k, k.x-5.15, k.z-1.12, .42)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.1, 6.7, .42)); sk.balken(k, k.x-5.15, k.z-1.12, .46)
    def on_upwU(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(.9, 6.7, .24)]; k.chips = .3
    on_upwL = on_upwU
    def on_stabU(s, k): s.stab(k, S, True, [(0, -5.44), (3, -5.44)], fabric=False, ribs=.36)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -5.44), (3, -5.44)], fabric=False, ribs=.36)
    def on_fin(s, k): s.fin(k, F, [(1.8, -5.60), (4, -5.60)], fabric=False)
CODE = sk.text_mask('4D', squeeze=.85), sk.text_mask('IH', squeeze=.85)
