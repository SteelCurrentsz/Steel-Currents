"""North American B-25B Mitchell, as Doolittle's crews flew them off the Hornet: a turret aft,
broomsticks for tail guns, one .30 in her glass nose. The lines below are
nine-tenths of hers, worked out off the B-25 the game had, and `scale` in her meta brings her to her
own 20.6 m as she is packed (airkit-pack.mjs); what is life size already, men and bombs, is cut to match."""
from geom import *
import skin as sk
from skin import hx
BODY = Body([(6.30, 2.78, 1.42, .505, 2.12, 2.3, 2.3), (6.0, 2.85, 1.385, .54, 2.13, 2.4, 2.5), (5.6, 2.90, 1.35, .572, 2.15, 2.5, 2.7), (5.0, 2.95, 1.325, .60, 2.18, 2.6, 3), (4.62, 2.97, 1.32, .612, 2.20, 2.6, 3), (4.56, 3.245, 1.32, .613, 2.20, 2.6, 3), (3.4, 3.265, 1.31, .62, 2.22, 2.8, 3.1), (2.0, 3.27, 1.31, .62, 2.23, 2.8, 3.1), (.4, 3.24, 1.32, .615, 2.25, 2.8, 3.1), (-1.0, 3.18, 1.385, .595, 2.28, 2.7, 3), (-2.4, 3.10, 1.505, .55, 2.32, 2.6, 2.9), (-3.8, 3.02, 1.68, .485, 2.38, 2.5, 2.7), (-5.0, 2.96, 1.85, .415, 2.43, 2.4, 2.5), (-6.0, 2.89, 2.00, .345, 2.47, 2.3, 2.3), (-6.62, 2.83, 2.10, .285, 2.48, 2.2, 2.2)])
NOSE = Body([(7.30, 2.12, 2.04, .03, 2.08, 2, 2), (7.27, 2.22, 1.92, .13, 2.07, 2, 2), (7.18, 2.36, 1.77, .245, 2.06, 2, 2), (7.02, 2.50, 1.64, .335, 2.06, 2.1, 2.1), (6.80, 2.61, 1.54, .405, 2.07, 2.1, 2.1), (6.55, 2.71, 1.47, .462, 2.09, 2.2, 2.2), (6.29, 2.782, 1.418, .507, 2.12, 2.3, 2.3)])
TAIL = Body([(-6.60, 2.832, 2.098, .287, 2.48, 2.2, 2.2), (-6.85, 2.76, 2.16, .245, 2.47, 2.1, 2.1), (-7.05, 2.66, 2.25, .175, 2.46, 2, 2), (-7.17, 2.54, 2.36, .08, 2.45, 2, 2), (-7.20, 2.46, 2.44, .01, 2.45, 2, 2)])
EX, EY, ZF = 2.60, 2.10, 4.02
COWL = Body([(ZF, EY+.47, EY-.47, .470, EY, 2, 2), (ZF-.03, EY+.555, EY-.555, .555, EY, 2, 2), (ZF-.10, EY+.615, EY-.615, .615, EY, 2, 2), (ZF-.24, EY+.65, EY-.65, .650, EY, 2, 2), (ZF-.55, EY+.655, EY-.655, .655, EY, 2, 2), (3.16, EY+.63, EY-.63, .630, EY, 2, 2)])
NAC = Body([(3.20, EY+.58, EY-.58, .580, EY, 2, 2), (2.6, 2.70, 1.44, .555, 2.07, 2.1, 2.2), (1.9, 2.72, 1.36, .500, 2.05, 2.2, 2.5), (1.0, 2.73, 1.32, .435, 2.05, 2.3, 2.7), (.2, 2.71, 1.355, .375, 2.08, 2.2, 2.5), (-.4, 2.64, 1.56, .285, 2.15, 2.1, 2.3), (-.9, 2.53, 1.90, .150, 2.24, 2, 2.1), (-1.15, 2.42, 2.17, .04, 2.29, 2, 2), (-1.19, 2.32, 2.27, .004, 2.29, 2, 2)])
ROOT, CLIP = .80, 3.45
W = Surf([(.5, 2.80), (2.6, 2.63), (8.3, 2.14)], [(.5, -.56), (2.6, -.36), (5.5, .06), (8.3, .42)], [(.5, 2.40), (2.6, 2.555), (9.3, 2.61)], [(.5, .17), (2.6, .165), (9.3, .09)], ROOT, 9.24, CLIP, (8.2, 1.36, 2.3, 2.3), 1.5, .15, extra=(2.6,))
S = Surf([(0, -4.60), (3.0, -5.10)], [(0, -6.46), (2.4, -6.46), (3.0, -6.05)], [(0, 2.85), (4, 2.85)], .105, .10, 2.995, None, None, 0, 0, 0)
E1 = Fin([(2.05, -5.02), (2.4, -4.88), (4.2, -5.12)], [(2.05, -6.02), (2.42, -6.46), (4.2, -6.44)], 2.06, 4.44, (4.05, -5.74, 2.6, 2.6), .085, 3.0)
HINGE = [(.80, -.12), (2.6, .02), (4.95, .30)]; AIL = [(5.05, .34), (8.2, .72)]
HOOD = [(5.62, 3.18, 2.70, .475), (5.25, 3.262, 2.70, .520), (4.9, 3.272, 2.70, .548), (4.58, 3.266, 2.72, .562)]
INFO = dict(R=1.62, hoodc=2.6); OWN = dict(fus=(2, -4.4, 6.3), wingU=(0, 6.0, 7.9), wingL=(0, 6.0, 7.9), endfin=(1, 2.7, 3.3), endfinI=(1, 2.7, 3.3)); FINE = dict(cowl=.8, nac=.8)
def glass_body(p, B, hoops, runs, r=.011):
    """A greenhouse: clear panes on the lines of B, and the bars between them."""
    n = 26 if p.hi else 9; zs = np.linspace(B.hi, B.lo, 13 if p.hi else 5); Z, Q = np.meshgrid(zs, np.linspace(0, 2, n), indexing='ij'); G = B.at(Z, Q); T = facing(sheet(G), lambda m: np.stack([m[:, 0], m[:, 1]-2.2, 0*m[:, 0]], -1)); N = soup_normals(T, 70); N[np.abs(T[..., 0]) < 1e-6, 0] = 0
    p.H.add(T, unit(N+1e-12), 2, 'body', 'glass', np.stack([-T[..., 2], -np.arctan2(np.maximum(T[..., 1]-2.0, 0), np.abs(T[..., 0])+1e-6)*.46], -1))
    if not p.hi: return
    for z in hoops: p.h(tube(B.at(np.full(17, z), np.linspace(0, 2, 17)), r*1.25, 4, False), 'upper', 'body', 70)
    for q, za, zb in runs: p.h(tube(B.at(np.linspace(za, zb, 7), np.full(7, q)), r, 4, False), 'upper', 'body', 70)
def build(p):
    p.fuselage(BODY, tail=-3.10, doors=[(-.35, 2.05, .40, 'bayR')]); p.bay(BODY, -.35, 2.05, .40, 2.45, open=1.45)
    glass_body(p, NOSE, (7.18, 6.98, 6.66, 6.34), [(q, 7.18, 6.34) for q in (.0, .36, .70, 1.0, 1.32, 1.66, 2.)]); glass_body(p, TAIL, (-6.64, -6.92), [(q, -6.64, -7.12) for q in (0, .5, 1., 1.5, 2.)])
    if p.hi:
        for z, B, d in ((6.32, NOSE, 1), (-6.63, TAIL, -1)): z1 = min(max(z, B.lo), B.hi); C = B.at(np.full(27, z1), np.linspace(0, 2, 27))*[.97, 1, 1]; p.h(facing(fan(A([0, 2.1 if d > 0 else 2.47, z1]), C), (0, 0, d))+[0, 0, .012*d], None, tag=20)
        p.w(tube([(.10, 2.16, 6.95), (.10, 2.17, 7.62)], .016, 8), 'metal', tag=7); p.w(box((.10, 2.15, 6.92), (.06, .11, .34)), 'metal', tag=7); p.w(box((0, 1.74, 6.62), (.34, .05, .44)), None, tag=21); p.w(lathe([(.09, .16), (.09, -.10), (.05, -.16), (0, -.16)], (-.10, 1.98, 6.82), 'y', 12), 'metal', tag=7)
        # broomsticks, painted black, for the tail guns she never had
        for x in (-.07, .07): p.w(tube([(x, 2.45, -7.08), (x, 2.46, -7.72)], .020, 8), 'tyre', tag=6)
    p.wing(W, body=BODY, fillet=dict(aft=-.45, fore=.08, up=.10, dn=.08, bulge=.30)); p.flap(W, 'brakeR', .86, 2.12, HINGE, 'wingInR', back=.02, ribs=4, open=-.95); p.flap(W, 'brakeOR', 3.52, 4.95, HINGE, 'wingOutR', back=.02, ribs=4, open=-.95); p.hinges(W, (5.6, 6.6, 7.6), AIL, lambda x: 'wingOutR', 'lower')
    # her engines, each in its cowl on a nacelle that runs back under the wing and past it
    p.beside(EX, lambda: (p.fuselage(NAC, chart='nac', seg='wingInR', cap=False), p.cowl(COWL, lip=.86, gills=(14, .11, .020, .05, 1.95), engine=dict(z=3.76, r=.54, n=7, rows=2, y=EY, hub=.20, fins=(3, 2)), seg='wingInR')))
    p.prop((EX, EY, 4.24), 1.75, 3, chord=.30, root=.24, tip=.5, half=True, name='propR'); p.h(lathe([(0, .22), (.040, .22), (.046, .34), (.03, .38), (0, .385)], (EX, EY, 4.24), 'z', 14), 'hub', 'propR', 45, 7)
    p.pipe([(EX+.50, 1.86, 3.16), (EX+.60, 1.84, 2.98), (EX+.615, 1.84, 2.72), (EX+.62, 1.84, 2.44)], .085, 'wingInR')
    if p.hi: p.loft([(3.55, EX, EY+.70, .11, .055, 3), (3.3, EX, EY+.705, .13, .075, 3), (2.7, EX, 2.76, .11, .05, 3), (2.35, EX, 2.72, .07, .02, 3)], 'upper', 'wingInR', mouth=.012)
    p.lights(W, 8.7); p.pitot(W, 7.3, out=.75, side=-1, seg='wingOutL'); p.stab(S); p.fin(E1, 'endfin', both=True)
    if p.hi: p.h(facing(tris([tuple(W.pt(5.12, float(W.le(5.12))-.02, 1, .003)), tuple(W.pt(5.40, float(W.le(5.40))-.02, 1, .003)), tuple(W.pt(5.40, float(W.le(5.40))-.02, -1, -.003)), tuple(W.pt(5.12, float(W.le(5.12))-.02, -1, -.003))], [(0, 1, 2, 3)])+[0, 0, .028], (0, 0, 1)), 'pane', 'wingOutR', tag=2)
    p.canopy(HOOD, 5.62, 4.58, frames=[(5.60, .055), (5.22, .035), (4.92, .035), (4.60, .05)], rails=[(.42, .014), (.90, .016)], screen=((.27, 2.795, 6.00), (.235, 3.165, 5.68), .60), aft=None)
    p.w(box((0, 2.90, 4.62), (.76, .40, .015)), None, tag=22) if p.hi else 0
    for x in (-.27, .27): p.man((x, 3.00, 5.02), h=.9)
    p.ball((0, 3.20, -1.55), .36, gun=(.10, .10), long=1.02); p.w(tube([(-.10, 3.30, -1.55-.31), (-.10, 3.30, -1.55-.62), (-.10, 3.30, -1.55-.62), (-.10, 3.30, -1.55-1.03)], [.030, .028, .018, .016], 10 if p.hi else 5), 'metal', 'gun', tag=7)
    # tricycle: her mains fold aft into the nacelles and her nose wheel into her nose, and the doors are shut on them either way
    p.leg((EX, 1.55, 1.36), (EX, .535, .92), .535, .20, 1.70, (1, 0, 0), rk=.085, slide=.55, braces=[((EX, 1.42, .55), .50, .034)], fork=False, stow=True)
    p.tailwheel((0, 1.48, 4.86), (0, .33, 5.22), .33, up=1.85, tw=.115, name='gearN')
    p.w(tube([(0, 1.50, 4.86), (0, 1.12, 4.98), (0, 1.11, 4.982), (0, .82, 5.07)], [.062, .062, .046, .046], 12 if p.hi else 6), 'leg', 'gearN'); [p.w(beam((x*.155, .84, 5.06), (x*.155, .33, 5.22), (x, 0, 0), .070, .026), 'leg', 'gearN') for x in (-1, 1)]; p.w(box((0, .83, 5.065), (.35, .06, .085)), 'leg', 'gearN')
    p.mast((0, 3.24, 3.9), (0, 3.72, 3.84), .05); p.wire((0, 3.71, 3.84), (2.99, 4.43, -5.6), half=True); p.wire((0, 3.24, .4), (2.99, 4.42, -5.5), half=True)
    if p.hi:
        p.w(lathe([(.17, 0), (.165, .06), (.13, .125), (.07, .165), (0, .175)], (0, 3.27, 1.5), 'y', 16), 'pane', tag=2)
        for sx in (1,): p.h(tube([(.40, 1.36, 4.3), (.44, 1.16, 4.3), (.44, 1.16, 3.2), (.40, 1.36, 3.2)], .009, 6), 'metal', tag=7)
    for x, y, z in ((.19, 1.62, 1.42), (.19, 2.0, 1.42), (.19, 1.62, .30)):
        if p.hi: p.h(lathe(A([(0, .52), (.03, .52), (.075, .42), (.142, .25), (.18, .06), (.18, -.25), (.142, -.40), (.075, -.49), (0, -.52)])*.9, (x, y, z), 'z', 12), 'bomb', 'body', 60, 12)
    p.bomb((0, 1.60, .86), 1.45*.9, .18*.9, 'store')
    p.meta.update(scale=1/.9, span=18.54, stand=[((.535, .92), .535), ((.33, 5.22), .33)], mid=0, tip=(9.1, 2.62, 1.4), cuts=dict(root=ROOT, clip=CLIP, tail=-3.10, y=2.4, z=1.2, ty=2.35), nose=(0, 2.1, 7.4), guns=[(.10, 2.17, 7.66)], exhaust=[(EX+.62, 1.84, 2.4), (-EX-.62, 1.84, 2.4)], eye=(.27, 3.05, 5.08), bay=(0, 1.3, .86))
STAR = dict(blue=hx(0x1d2b45))
def star(k, u, v, r): sk.star(k, u, v, r, **STAR); k.mix(sk.FRED, k.edge(np.hypot(u, v)-r*.36))
class Paint(sk.Paint):
    UP, LOW = hx(0x4d4c37), hx(0x7d8284); BLADE = hx(0x1f1f21); TIP = hx(0xd0a22a); TIPW = .09; SW = dict(cowl=UP, bay=hx(0x7a8250), hub=hx(0x8b8e90), flapin=hx(0x7a8250))
    frames = (5.95, 4.50, 3.7, 2.9, 2.15, 1.3, .5, -.35, -1.0, -2.1, -3.10, -3.9, -4.7, -5.5, -6.2); stringers = ((-.80, -6.4, 6.2), (-.25, -6.4, 6.2), (.25, -6.4, 6.2), (.75, -6.4, 6.2)); belts = (5.6, 5.2, 4.1, 3.3, 2.5, 1.7, .9, .1, -.7, -1.55, -2.6, -3.5, -4.3, -5.1, -5.85)
    boxes = ((-4.05, -3.35, .55, .82), (3.0, 3.8, .62, .84))
    def line_y(s, z): return np.interp(z, [-7, -5, -2, 1, 5, 7.3], [2.32, 2.10, 1.78, 1.66, 1.68, 1.86])+.035*np.sin(z*2.3)
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1
        for zc in (-2.65,): d = np.maximum(np.abs(k.z-zc)-.20, np.abs(k.y-2.55)-.15); k.mix(hx(0x222c30), k.edge(d)); k.line(d-.012)      # her waist windows
        for zc in (3.75,): d = np.maximum(np.abs(k.z-zc)-.17, np.abs(k.y-2.72)-.13); k.mix(hx(0x222c30), k.edge(d)); k.line(d-.012)
        star(k, k.t-3.72*g, k.y-2.40, .44)
        d = np.maximum(np.abs(k.z-4.93)-.32, np.abs(k.y-1.33)-.10); k.line(d, k.y < 1.44)
    def on_nac(s, k):
        for z in (2.55, 1.7, .85, .0, -.6): k.seam(k.z-z, k.v)
        k.rivets(k.z-2.1, k.v, off=0); k.rivets(k.z-1.2, k.v, off=0); s.soot(k, 2.5, 1.84, .09, 2.2, 0, .05, amount=1.1); k.line(np.abs(k.v-1.02)-.005, (k.z < 1.65) & (k.z > -.35), .004); k.line(np.abs(k.v-1.34)-.005, (k.z < 1.65) & (k.z > -.35), .004)
    def on_cowl(s, k): k.c[:] = s.LOW; k.mix(s.UP, k.edge(1.72+.03*np.sin(k.z*4)-k.y, .012)); k.seam(k.z-3.62, k.v); [k.line(k.v-v) for v in (-.6, .1, .8)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.0, 8.2, .40), ail=(5.05, 8.2, AIL)); s.tread(k, .75, 1.25, .2, 2.3); [k.box(k.x, k.z, *b) for b in ((1.1, 1.9, .9, 1.7), (3.8, 4.8, .9, 1.6))]; k.mix(1*s.UP, 0*k.x); star(k, k.x-6.95, k.z-1.42, .62) if not k.right else None
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.0, 8.2, .40), ail=(5.05, 8.2, AIL)); s.bared(k, .86, 2.12, HINGE); s.bared(k, 3.52, 4.95, HINGE); star(k, k.x-6.95, k.z-1.42, .62) if k.right else None
    def on_flapO(s, k): [k.rivets(k.x-r, k.z, off=0) for r in np.arange(1.0, 4.9, .34)]; k.line(k.z-table(HINGE)(k.x)+.03)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -5.68), (3, -5.68)], ribs=.34)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -5.68), (3, -5.68)], ribs=.34)
    def on_endfin(s, k): s.fin(k, E1, [(2, -5.76), (4.5, -5.76)]); g = 1 if not k.right else -1; k.mix(hx(0xc9a63a), sk.stamp(CODE, k.t-5.66*g, k.y, .30, 0, 2.86))
    def on_endfinI(s, k): s.fin(k, E1, [(2, -5.76), (4.5, -5.76)])
CODE = sk.text_mask('02344', squeeze=.8)
