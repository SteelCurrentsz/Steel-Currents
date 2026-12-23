"""Fokker C.XI-W: the scout of the Dutch cruisers, scaled off a photograph of W-3 square on her side:
a Cyclone in a deep ring, a glazed place for her pilot, twin floats on a trestle of struts."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(3.50, 3.68, 2.24, .700, 2.97, 2, 2), (3.0, 3.71, 2.20, .700, 2.96, 2.1, 2.2), (2.3, 3.72, 2.17, .680, 2.95, 2.2, 2.6), (1.4, 3.71, 2.13, .640, 2.93, 2.3, 2.8), (.6, 3.63, 2.10, .590, 2.90, 2.4, 2.8), (-.2, 3.53, 2.10, .535, 2.87, 2.4, 2.8), (-1.0, 3.45, 2.12, .475, 2.84, 2.3, 2.7), (-1.9, 3.36, 2.16, .395, 2.81, 2.2, 2.6), (-2.8, 3.26, 2.22, .305, 2.78, 2.1, 2.4), (-3.7, 3.16, 2.29, .210, 2.76, 2.05, 2.2), (-4.4, 3.08, 2.36, .130, 2.74, 2, 2.1), (-4.9, 3.02, 2.42, .060, 2.72, 2, 2), (-5.02, 2.94, 2.52, .012, 2.72, 2, 2)])
ZF = 4.40
COWL = Body([(ZF, 3.52, 2.44, .540, 2.98, 2, 2), (ZF-.03, 3.60, 2.36, .620, 2.98, 2, 2), (ZF-.10, 3.665, 2.295, .685, 2.98, 2, 2), (ZF-.25, 3.705, 2.255, .725, 2.98, 2, 2), (ZF-.55, 3.71, 2.25, .730, 2.98, 2, 2), (3.46, 3.705, 2.255, .725, 2.98, 2, 2)])
ROOT, CLIP = .86, 1.80
LW = Surf([(.4, 1.62), (4.6, 1.50)], [(.4, -.18), (4.6, -.06)], [(.4, 2.24), (.86, 2.24), (5.3, 2.42)], .115, ROOT, 5.20, CLIP, (4.1, .66, 2.3, 2.3), 2, 0, .03)
UW = Surf([(0, 2.16), (5.6, 1.98)], [(0, .42), (.7, .32), (1.3, .18), (5.6, .22)], [(0, 4.24), (1.2, 4.24), (6.5, 4.44)], .115, 0., 6.499, CLIP, (5.2, 1.02, 2.3, 2.3), 2, 0, .03)
S = Surf([(0, -3.72), (1.9, -4.02)], [(0, -5.25), (.18, -5.30), (.45, -5.52), (1.9, -5.44)], [(0, 3.06), (2.4, 3.06)], .08, .07, 2.20, None, (1.5, -4.80, 2.2, 2.3), 0, 0, 0)
F = Fin([(3.0, -3.98), (3.5, -4.30), (4.2, -4.62)], [(2.42, -5.42), (2.7, -5.72), (3.2, -5.84), (4.2, -5.68)], 2.44, 4.62, (3.95, -5.10, 2.2, 2.2), .075)
FL, AIL = [(.9, .22), (4.4, .30)], [(2.6, .62), (5.7, .60)]
FLOAT = Body([(4.62, .78, .68, .02, .73, 2, 1.4), (4.46, .87, .50, .17, .68, 2.1, 1.2), (4.0, .93, .26, .33, .56, 2.3, 1.05), (3.2, .955, .075, .415, .42, 2.8, 1), (2.2, .96, .005, .430, .32, 3.4, .95), (1.13, .955, .0, .430, .29, 3.4, .95), (1.12, .955, .11, .428, .38, 3.4, .95), (.2, .94, .20, .400, .46, 3.2, .98), (-1.0, .92, .31, .315, .54, 3, 1), (-2.2, .90, .415, .20, .60, 2.8, 1), (-2.74, .885, .46, .135, .62, 2.8, 1)])
FX = 1.42
INFO = dict(R=1.52, crew=[(.10, 3.62)], hoodc=3.45); OWN = dict(fus=(2, -4.2, -.9), fin=(1, 2.6, 4.2))
def build(p):
    p.meet = True; p.seatTag = 23
    p.fuselage(BODY, tail=-2.90, cuts=[(-1.52, -.72, .33, 'top')]); p.cowl(COWL, lip=.84, engine=dict(z=4.02, r=.61, n=9, y=2.98, hub=.24))
    p.wing(LW, body=BODY, fillet=dict(aft=-.05, fore=.04, up=.08, dn=.03, bulge=.35)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False); p.hinges(UW, (3.0, 4.2, 5.4), AIL, lambda x: 'wingOutR', 'lower')
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    # her pilot under glass, close behind the wing; the observer in the open behind him
    p.canopy([(.36, 3.99, 3.52, .345), (.0, 4.01, 3.50, .365), (-.28, 3.99, 3.47, .365)], .36, -.28, frames=[(.34, .04), (.02, .035), (-.26, .045)], rails=[(.42, .012)], screen=((.17, 3.66, .72), (.15, 3.95, .47), .62), aft=None)
    if p.hi: p.w(box((0, 3.72, -.27), (.50, .48, .02)), None, tag=22)
    p.loft([(-.28, 0, 3.70, .33, .27, 2.6), (-.44, 0, 3.60, .29, .16, 2.4), (-.62, 0, 3.50, .24, .03, 2.2)], 'upper', half=False)
    p.pit(BODY, -1.52, -.72, .33, 2.62, seat=(-1.04, 2.98), panel=False, stick=False); p.man((0, 3.72, -.98), -1); p.rear_gun((0, 3.70, -1.28), .90, ring=.29, ringy=-.20)
    p.loft([(-1.46, 0, 3.40, .22, .02, 2), (-1.7, 0, 3.40, .24, .09, 2.2), (-2.3, 0, 3.32, .20, .08, 2.2), (-3.0, 0, 3.22, .10, .04, 2.2), (-3.4, 0, 3.17, .02, .02, 2)], 'upper', half=False)
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.02)); f = lambda z, y: (float(BODY.side(z, y))-.02, y, z)
    p.strut(W_(LW, 4.05, 1.08, 1), W_(UW, 4.50, 1.72, -1), .10, .036, 'strut', 'wingOutR'); p.strut(W_(LW, 4.05, .20, 1), W_(UW, 4.50, .76, -1), .095, .034, 'strut', 'wingOutR'); p.strut(W_(LW, 4.05, 1.0, 1), W_(UW, 4.50, .82, -1), .07, .030, 'strut', 'wingOutR')
    p.strut(f(2.15, 3.50), W_(UW, .98, 1.76, -1), .085, .034, 'strut'); p.strut(f(1.10, 3.45), W_(UW, .98, 1.70, -1), .075, .032, 'strut'); p.strut(f(1.02, 3.45), W_(UW, .98, .76, -1), .085, .034, 'strut')
    for a, b in ((f(2.0, 2.40), W_(UW, 4.42, 1.66, -1)), (f(1.75, 2.36), W_(UW, 4.42, .84, -1)), (W_(UW, 1.90, 1.70, -1), W_(LW, 4.00, 1.04, 1)), (W_(UW, 1.90, .78, -1), W_(LW, 4.00, .24, 1))): a, b = A(a), A(b); t = (CLIP-a[0])/(b[0]-a[0]); m = a+(b-a)*t; (p.wire(a, m, .006, 'body', True), p.wire(m, b, .006, 'wingOutR', True)) if 0 < t < 1 else p.wire(a, b, .006, 'wingOutR', True)
    p.guns(LW, (), lambda x: 'body'); p.meta['guns'] = [[.24, 3.66, 3.5]]; p.w(tube([(.24, 3.66, 2.5), (.24, 3.66, 3.40)], .018, 8 if p.hi else 5), 'metal', tag=7)
    p.lights(UW, 6.1); p.pitot(UW, 5.0, out=.36, side=-1, seg='wingOutL'); p.stab(S); p.fin(F); p.strut((.11, 2.44, -4.75), (1.35, 3.03, -4.75), .060, .024, 'strut', 'tail'); p.strut((.10, 3.95, -4.85), (1.35, 3.09, -4.75), .045, .020, 'strut', 'tail')
    p.pipe([(.48, 2.42, 3.56), (.55, 2.33, 3.40), (.56, 2.26, 3.18), (.56, 2.22, 2.96)], .062); p.wire((0, 4.34, 1.1), (0, 4.60, -5.05)); p.mast((0, 4.28, 1.15), (0, 4.62, 1.10), .03)
    p.prop((0, 2.98, 4.58), 1.52, 3, chord=.24, root=.22, tip=.5, hub='hub')
    # the trestle: a V of struts with a ladder in it forward, another aft, bars across between the floats
    p.pontoon(FLOAT, FX, cleats=(4.0, 1.9, -2.3)); t0, t1, b0, b1 = (.44, 2.24, 2.62), (.46, 2.20, 2.18), (FX-.06, .93, 3.16), (FX-.06, .93, .52)
    p.strut(t0, b0, .11, .048, 'strut'); p.strut(t1, b1, .10, .045, 'strut'); p.strut(tuple(LW.pt(1.18, .78, -1, .02)), (FX, .93, .62), .10, .045, 'strut', 'body' if 1.18 < ROOT else 'wingInR'); p.strut((.46, 2.13, .52), (FX-.06, .93, .22), .10, .045, 'strut'); p.strut(tuple(LW.pt(1.18, .62, -1, .02)), (FX, .93, 3.02), .08, .036, 'strut', 'wingInR')
    if p.hi:
        for k in (.24, .44, .64, .84): a, b = A(t0)+(A(b0)-A(t0))*k, A(t1)+(A(b1)-A(t1))*k*.86; b[1] = a[1]; q = (A(t1)[1]-a[1])/(A(t1)[1]-b1[1]); b = A(t1)+(A(b1)-A(t1))*q; p.h(tube([a, b], .013, 6), 'strut')
        for z in (3.10, .40): p.w(tube([(-FX+.1, .86, z), (FX-.1, .86, z)], .034, 8), 'strut')
        for a, b in (((.44, 2.18, 2.5), (FX-.2, .92, 2.9)), ((FX-.12, .94, 3.0), (-FX+.12, .94, .50))): p.wire(a, b, .006, half=True)
    x = 2.35; y = float(LW.at(x, .72, -1)); p.rack((x, y, .72), h=.09, long=.48, r=.10, half=True, seg='wingOutR'); p.bomb((x, y-.185, .72), 1.0, .10, 'store', pair=True)
    p.meta.update(span=13.0, stand=[((0, 2.2), 0), ((0, 1.3), 0)], mid=0, tip=(6.4, 4.45, 1.0), cuts=dict(root=ROOT, clip=CLIP, tail=-2.90, y=2.26, z=.7, ty=2.8, reach=.35), nose=(0, 2.98, 4.9), exhaust=[(.56, 2.22, 2.92), (-.56, 2.22, 2.92)], eye=(0, 3.82, .16))
ORANGE = hx(0xc8641e)
class Paint(sk.Paint):
    UP, LOW = hx(0x9da3a2), hx(0xacb1af); BLADE = hx(0x33363a); TIP = hx(0xc79a34); TIPW = .08; SW = dict(cowl=hx(0x9da3a2), hub=hx(0x8b8e90), strut=hx(0x565d5e), lower=hx(0xa4a9a7)); wear = .8
    frames = (3.1, 2.3, 1.5, .75, -.1, -.68, -1.56, -2.2, -2.90, -3.6, -4.3); stringers = ((-.45, -4.8, 3.4), (.05, -4.8, 3.4), (.45, -4.6, 3.4)); belts = (2.7, 1.9, 1.1, .3, -.4, -1.1, -1.9, -2.55, -3.25, -3.95); boxes = ((-2.75, -2.3, -.1, .25), (1.6, 2.2, -.3, .15), (.2, .7, .5, .7))
    def on_fus(s, k):
        s.fuselage(k); k.ribs(k.v, np.arange(-.6, .7, .16), k.z < 1.0, .05, .010); g = 1 if not k.right else -1; s.soot(k, 3.0, 2.24, .10, 2.4, 0, .05); sk.triangle(k, k.t-2.74*g, -(k.y-2.90), .40, ORANGE, .10); k.mix(sk.SOOT, sk.stamp(CODE, k.t-1.62*g, k.y, .42, 0, 2.86))
    def on_cowl(s, k): [k.line(k.v-v, k.z > 3.55) for v in (-.8, .1, .95)]; k.seam(k.z-4.05, k.v)
    def on_float(s, k): s.hull(k, (4.0, 3.3, 2.6, 1.85, 1.12, .4, -.4, -1.2, -2.0), .40); k.c *= .80
    def cloth(s, k, w, up, u): s.surf(k, w, up, spars=(.13, .62), flap=None if u else (ROOT, 4.4, FL), ail=(2.6, 5.7, AIL) if u else None, fabric=.30)
    def on_wingU(s, k): s.cloth(k, LW, True, 0); s.tread(k, .85, 1.25, -.05, 1.5)
    def on_wingL(s, k): s.cloth(k, LW, False, 0); sk.triangle(k, k.x-3.9, k.z-.72, .52, ORANGE, .09)
    def on_upwU(s, k): s.cloth(k, UW, True, 1); sk.triangle(k, k.x-5.15, k.z-1.08, .60, ORANGE, .09)
    def on_upwL(s, k): s.cloth(k, UW, False, 1)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.80), (3, -4.80)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.80), (3, -4.80)])
    def on_fin(s, k): s.fin(k, F, [(2.44, -5.04), (4.7, -5.04)], low=True); d = np.maximum(k.z+5.06, F.te(k.y)-k.z); k.mix(ORANGE, np.where(k.z < -5.05, 1., 0)); k.mix(sk.SOOT, np.where(k.z < -5.05, k.edge(np.minimum(-5.10-k.z, k.z-F.te(k.y)-.05)*1.), 0))
CODE = sk.text_mask('W-12', squeeze=.78)
