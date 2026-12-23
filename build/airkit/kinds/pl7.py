"""Levasseur PL.7 T2B2b: the Bearn's torpedo bomber. Her front and her spans are measured off
the front view in L'Aeronautique of March 1928 (the 18 m wings of the first nine), her
side off its photograph of June 1928. She has a boat's bottom, to float on."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(5.27, 2.50, 2.38, .06, 2.44, 2, 2), (5.255, 2.60, 2.27, .17, 2.44, 2, 2), (5.21, 2.72, 2.14, .28, 2.44, 2.1, 2.2), (5.12, 2.82, 2.02, .36, 2.43, 2.3, 2.6), (4.95, 2.92, 1.90, .44, 2.42, 2.4, 3), (4.6, 3.03, 1.75, .53, 2.40, 2.6, 4), (4.0, 3.12, 1.63, .61, 2.38, 2.8, 5), (3.2, 3.13, 1.57, .645, 2.36, 3, 6), (2.2, 3.11, 1.55, .650, 2.35, 3.2, 6), (1.2, 3.09, 1.57, .640, 2.35, 3.2, 6), (0, 3.06, 1.63, .605, 2.37, 3.2, 6), (-1.4, 3.00, 1.74, .525, 2.40, 3.1, 5), (-2.8, 2.93, 1.88, .415, 2.44, 3, 4.4), (-4.0, 2.86, 2.02, .290, 2.48, 2.8, 3.6), (-5.0, 2.79, 2.16, .160, 2.50, 2.5, 3), (-5.5, 2.70, 2.28, .070, 2.50, 2.2, 2.4), (-5.62, 2.56, 2.44, .004, 2.50, 2, 2)])
ROOT, CLIP = .72, 1.34
LW = Surf([(.4, 2.10), (5.8, 2.02)], [(.4, -.10), (5.8, -.06)], [(.4, 2.16), (1.34, 2.18), (6.8, 2.24)], .11, ROOT, 6.78, CLIP, (5.6, 1.08, 2.4, 2.4), 2, 0, .03)
UW = Surf([(0, 2.62), (7.8, 2.56)], [(0, .30), (.75, .24), (1.3, .02), (7.8, .06)], [(0, 4.58), (1.34, 4.58), (9, 4.60)], .105, 0., 8.999, CLIP, (7.6, 1.34, 2.4, 2.4), 2, 0, .03, extra=(.75,))
S = Surf([(0, -3.70), (1.9, -4.05)], [(0, -5.36), (1.9, -5.30)], [(0, 2.88), (2.5, 2.88)], .075, .06, 2.40, None, (1.6, -4.75, 2.2, 2.3), 0, 0, 0)
F = Fin([(2.8, -3.62), (3.3, -4.00), (3.9, -4.50)], [(2.10, -5.98), (2.8, -6.12), (3.9, -5.98)], 2.12, 4.62, (3.6, -5.30, 2.1, 2.2), .07)
HINGE = [(.76, .36), (4.3, .38)]; AIL = [(4.5, .40), (6.1, .42)]; UAIL = [(5.4, .52), (8.2, .54)]
INFO = dict(R=1.62, hoodc=3.0); OWN = dict(fus=(2, -3.0, .5), fin=(1, 2.2, 4.6), upwU=(0, 6.2, 8.4), wingL=(0, 4.7, 6.6))
def build(p):
    p.fuselage(BODY, tail=-2.80, cuts=[(.62, 1.28, .30, 'top'), (-.52, .10, .32, 'top'), (-1.62, -.96, .32, 'top')])
    p.wing(LW, body=BODY, fillet=dict(aft=-.05, fore=.04, up=.06, dn=.03, bulge=.35)); p.wing(UW, ('upwU', 'upwL'), segs=('body', 'body', 'wingOutR'), caps=False)
    if p.hi:
        n = 15; L = UW.loop(CLIP, n); L = (L-L.mean(0))*.95+L.mean(0); T = sheet(A([L[:n+1], L[n:][::-1]])); [p.h(facing(T, (d, 0, 0))+[dx, 0, 0], None, sg, tag=22) for sg, dx, d in (('body', -.006, 1), ('wingOutR', .006, -1))]
    p.flap(LW, 'brakeR', .80, 1.29, HINGE, 'wingInR', back=.02, ribs=2); p.flap(LW, 'brakeOR', 1.40, 4.30, HINGE, 'wingOutR', back=.02, ribs=7)
    p.screen(1.33, 3.06, .27, .27, .16); p.screen(.15, 3.02, .27, .20, .14)
    p.pit(BODY, .62, 1.28, .30, 2.15, seat=(.80, 2.42)); p.pit(BODY, -.52, .10, .32, 2.20, seat=(-.35, 2.42), panel=False, stick=False); p.pit(BODY, -1.62, -.96, .32, 2.25, seat=(-1.08, 2.42), panel=False, stick=False)
    p.man((0, 3.30, .88)); p.man((0, 3.22, -.26)); p.man((0, 3.28, -1.16), -1); p.rear_gun((0, 3.38, -1.50), .84, twin=True, ring=.27, ringy=-.30)
    W_ = lambda w, x, z, sd: tuple(w.pt(x, z, sd, -sd*.02)); f = lambda z, y, i=.02: (float(BODY.side(z, y))-i, y, z)
    # one pair of struts a side, leaning out, and what carries her upper wing over her body
    for zl, zu in ((1.62, 2.10), (.55, .85)): p.strut(W_(LW, 4.62, zl, 1), W_(UW, 5.97, zu, -1), .125, .046, 'strut', 'wingOutR')
    for zb, zu in ((2.45, 2.10), (1.40, .85)):
        p.strut(f(zb, 2.98), W_(UW, 1.25, zu, -1), .095, .036, 'strut'); p.strut(f(zb, 2.98), W_(UW, .03, zu, -1), .080, .032, 'strut')
    p.strut(f(1.62, 2.80), W_(LW, 1.28, 1.62, 1), .075, .030, 'strut', 'body'); p.strut(f(.55, 2.80), W_(LW, 1.28, .55, 1), .070, .028, 'strut', 'body')
    for a, b in ((W_(LW, 1.42, 1.62, 1), W_(UW, 5.92, 2.06, -1)), (W_(UW, 1.42, 2.06, -1), W_(LW, 4.58, 1.64, 1)), (W_(LW, 1.42, .55, 1), W_(UW, 5.92, .88, -1)), (W_(UW, 1.42, .88, -1), W_(LW, 4.58, .57, 1))): p.wire(a, b, .006, 'wingOutR', True)
    p.lights(UW, 8.4); p.stab(S); p.fin(F); p.strut((.06, 3.82, -4.92), (1.45, 2.92, -4.78), .075, .028, 'strut', 'tail'); p.strut((.12, 2.20, -4.72), (1.35, 2.84, -4.72), .055, .022, 'strut', 'tail')
    # her engine: a bank of six a side under its own bulge, stubs out of it, and the shutters of a radiator below
    p.loft([(4.92, .36, 2.80, .02, .02, 2.2), (4.78, .40, 2.84, .11, .085, 2.3), (4.4, .455, 2.875, .150, .125, 2.4), (3.6, .52, 2.90, .155, .130, 2.4), (3.05, .55, 2.90, .11, .09, 2.3), (2.86, .56, 2.88, .02, .02, 2.2)], 'upper', half=True)
    p.stubs(BODY, np.linspace(4.52, 3.22, 6), lambda z: 2.72, w=.058, h=.050, long=.13)
    if p.hi:
        for i in range(9): z = 2.98-i*.062; p.h(beam((float(BODY.side(z, 2.66))+.012, 2.66, z), (float(BODY.side(z, 2.08))+.012, 2.08, z), (1, 0, .35), .052, .010), 'metal', tag=7)
        p.h(tube([(float(BODY.side(z, y))+.014, y, z) for y, z in ((2.70, 3.03), (2.04, 3.03), (2.04, 2.43), (2.70, 2.43), (2.70, 3.03))], .014, 6, False), 'metal', tag=7)
    p.prop((0, 2.44, 5.36), 1.98, 2, chord=.30, root=.22, tip=.5)
    # her legs: an oleo from the joint of her lower wing, a Vee from her bottom
    x, z, y = 2.03, 1.55, .48; p.strut(W_(LW, 1.28, 1.60, -1), (x-.14, y+.03, z), .13, .075, 'strut', 'body'); p.strut((.46, 1.62, 2.30), (x-.12, y+.02, z+.03), .085, .042, 'strut', 'body'); p.strut((.46, 1.62, .70), (x-.12, y+.02, z-.03), .080, .040, 'strut', 'body')
    if p.hi: a, b = A(W_(LW, 1.28, 1.60, -1)), A((x-.14, y+.03, z)); p.h(tube([a+(b-a)*.62, a+(b-a)*.96], .046, 12), 'chrome', tag=7)
    p.h(tube([(x-.18, y, z), (x+.09, y, z)], .036, 10), 'metal', tag=7); p.wheel((x, y, z), .48, .075, 'body')
    # a skid under her tail
    p.w(tube([(0, 2.14, -4.72), (0, 1.86, -4.98), (0, 1.62, -5.28)], [.034, .032, .026], 8), 'strut', 'tail'); p.w(tube([(0, 2.20, -5.10), (0, 1.74, -5.13)], .022, 8), 'metal', 'tail', tag=7); p.w(box((0, 1.612, -5.31), (.085, .026, .20)), 'metal', 'tail', tag=7); p.meta['twheel'] = None
    # her little floats under her lower wing
    p.loft([(1.98, 4.60, 2.04, .20, .02, 5), (1.80, 4.60, 1.985, .225, .085, 5), (1.45, 4.60, 1.955, .225, .125, 5), (.80, 4.60, 1.965, .225, .115, 5), (.35, 4.60, 2.03, .20, .02, 5)], 'lower', 'wingOutR')
    p.hook((0, 1.70, -1.4), (0, 1.94, -3.55), r=.017)
    p.rack((0, 1.52, 1.15), h=.14, long=1.1, arms=(.34, -.34), r=.20); p.torpedo((0, 1.13, .75), 4.6, .20, 'store', 'torpedo', ['torpedo', 'bombs'], headl=.85); p.bomb((3.0, 1.82, .98), 1.50, .15, 'bombs', 'bombs', pair=True); p.moves['bombsR']['seg'] = 'wingOutR'
    p.meta.update(span=18.0, stand=[((y, z), .48), ((1.64, -5.30), .042)], mid=0, tip=(8.9, 4.62, 1.3), cuts=dict(root=ROOT, clip=CLIP, tail=-2.80, y=2.2, z=1.0, ty=2.5, reach=.35), nose=(0, 2.44, 5.65), exhaust=[(.68, 2.72, 3.9), (-.68, 2.72, 3.9)], eye=(0, 3.34, .94), fold=dict(at=(CLIP, 3.3, .48), axis=(0, 1, 0), up=PI/2))
class Paint(sk.Paint):
    UP = LOW = hx(0xa9b1b3); COWL = hx(0x9aa1a4); BLADE = hx(0x5b3d26); TIP = hx(0x8c8e90); TIPW = .22; SW = dict(strut=hx(0x8f979a), flapin=hx(0x7f8a86)); wear = .8
    frames = (4.55, 3.85, 3.10, 2.35, 1.45, .36, -.75, -1.8, -2.80, -3.8, -4.8); stringers = ((-.55, -5, 4.8), (.05, -5, 4.8), (.52, -5, 4.8)); belts = (3.45, 2.7, 1.9, .9, -.2, -1.25, -2.3, -3.3); boxes = ((3.25, 3.75, -.35, .02), (-2.35, -1.95, -.15, .25), (1.7, 2.15, -.4, -.1))
    def on_fus(s, k):
        s.fuselage(k); s.soot(k, 4.3, 2.72, .05, 2.6, 0, .05, amount=.8); g = 1 if not k.right else -1; q = np.maximum(np.abs(k.z-2.73)-.29, np.abs(k.y-2.37)-.31); k.mix(sk.SOOT*1.6, k.edge(q))
        sk.cockade(k, k.t-2.20*g, k.y-2.42, .36); k.mix(sk.SOOT, sk.stamp(CODE, k.t-.98*g, k.y, .30, 0, 2.27))
    def on_wingU(s, k): s.surf(k, LW, True, spars=(.18, .66), ail=(4.5, 6.1, AIL), fabric=.34); s.tread(k, .72, 1.12, .4, 1.8)
    def on_wingL(s, k): s.surf(k, LW, False, spars=(.18, .66), ail=(4.5, 6.1, AIL), fabric=.34); s.bared(k, .80, 1.29, HINGE); s.bared(k, 1.40, 4.30, HINGE); sk.cockade(k, (k.x-5.65)*(-1 if k.right else 1), k.z-1.15, .60)
    def on_upwU(s, k): s.surf(k, UW, True, spars=(.18, .66), ail=(5.4, 8.2, UAIL), fabric=.34); sk.cockade(k, (k.x-7.3)*(-1 if k.right else 1), k.z-1.45, .78)
    def on_upwL(s, k): s.surf(k, UW, False, spars=(.18, .66), ail=(5.4, 8.2, UAIL), fabric=.34)
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 4.3, .36)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -4.62), (2.6, -4.62)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -4.62), (2.6, -4.62)])
    def on_fin(s, k):
        s.fin(k, F, [(2.12, -5.08), (4.62, -5.08)]); z0, z1 = -5.08, F.te(k.y); t = (z0-k.z)/np.maximum(z0-z1, .02)
        for i, c in enumerate((sk.FBLUE, sk.WHITE, sk.FRED)): k.mix(c, np.where((k.z < z0) & (t >= i/3) & (t < (i+1)/3+(i == 2)), 1., 0.))
CODE = sk.text_mask('7B1.4', squeeze=.8)
