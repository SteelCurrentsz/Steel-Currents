"""Junkers Ju 88 A-4: her crew of four shut in one glasshouse, the nose faceted like a beetle's eye, round coolers before
in-line engines, the gunner's tub set to starboard beneath her. Off Junkers' published sizes (20.08 x 14.36 m), a
three-view and photographs."""
from heavy import *
import skin as sk
from skin import hx
from german import GermanPaint
R_ = lambda z, t, b, h, m=1.95, nu=2.15, nl=2.15: (z, t, b, h, m, nu, nl)
BODY = Body([R_(6.68, 2.50, 1.33, .50, 1.94, 2, 2), R_(6.45, 2.565, 1.27, .55, 1.94), R_(6.0, 2.63, 1.21, .60), R_(5.5, 2.665, 1.18, .632), R_(4.8, 2.682, 1.175, .652), R_(4.0, 2.684, 1.18, .660), R_(2.5, 2.684, 1.195, .664), R_(.8, 2.684, 1.215, .664), R_(-.4, 2.684, 1.232, .652), R_(-1.4, 2.664, 1.265, .62), R_(-2.45, 2.634, 1.33, .565), R_(-3.5, 2.60, 1.425, .485), R_(-4.3, 2.568, 1.53, .405, 2.0), R_(-5.0, 2.54, 1.63, .33, 2.05), R_(-5.75, 2.51, 1.745, .235, 2.1), R_(-6.36, 2.48, 1.88, .12, 2.15), R_(-6.52, 2.46, 1.93, .02, 2.2)])
NOSE = Body([(7.19, 1.93, 1.79, .08, 1.86, 2, 2), (7.13, 2.14, 1.69, .235, 1.89, 2, 2), (6.94, 2.36, 1.46, .405, 1.92, 2, 2), (6.675, 2.503, 1.327, .503, 1.94, 2, 2)])
HOOD = Body([(6.375, 2.60, 2.2, .13, 2.28, 2, 2), (6.31, 2.695, 2.2, .29, 2.27, 2.1, 2), (6.18, 2.825, 2.2, .415, 2.26, 2.2, 2), (6.0, 2.94, 2.2, .50, 2.26, 2.3, 2), (5.7, 3.02, 2.2, .56, 2.26, 2.4, 2), (5.4, 3.065, 2.2, .59, 2.26, 2.4, 2), (4.9, 3.085, 2.2, .602, 2.26, 2.4, 2), (4.66, 3.05, 2.2, .60, 2.26, 2.4, 2), (4.44, 2.91, 2.2, .59, 2.26, 2.4, 2), (4.27, 2.74, 2.2, .57, 2.26, 2.5, 2), (4.24, 2.67, 2.2, .565, 2.26, 2.5, 2)])
TUB = Body([(6.02, 1.45, .725, .25, 1.12, 2.4, 2.4), (5.4, 1.45, .665, .29, 1.12, 2.6, 2.8), (4.9, 1.45, .69, .30, 1.12, 2.6, 2.8), (4.45, 1.45, .785, .29, 1.13, 2.6, 2.8)]); TF = Body([(6.36, 1.36, 1.14, .03, 1.24, 2, 2), (6.30, 1.42, .95, .13, 1.18, 2.2, 2.2), (6.19, 1.44, .80, .205, 1.13, 2.4, 2.4), (6.02, 1.45, .725, .25, 1.12, 2.4, 2.4)]); TA = Body([(4.45, 1.45, .785, .29, 1.13, 2.6, 2.8), (4.30, 1.45, .84, .275, 1.14, 2.6, 2.6), (4.19, 1.45, .93, .22, 1.16, 2.5, 2.4), (4.14, 1.42, 1.05, .11, 1.20, 2.4, 2.2)])
X, Y, Z = 2.74, 1.59, 6.30
C = Body([(Z, Y+.545, Y-.545, .545, Y, 2, 2), (Z-.03, Y+.60, Y-.60, .60, Y, 2, 2), (Z-.10, Y+.635, Y-.64, .635, Y, 2, 2), (Z-.25, Y+.655, Y-.665, .655, Y, 2, 2), (Z-.42, Y+.645, Y-.66, .645, Y, 2, 2)])
N = Body([(Z-.40, Y+.56, Y-.58, .555, Y, 2, 2), (Z-.7, Y+.59, Y-.60, .575, Y, 2.1, 2.1), (Z-1.3, Y+.62, Y-.70, .61, Y, 2.2, 2.3), (Z-1.86, Y+.65, Y-.67, .655, Y, 2.2, 2.4), (Z-2.87, Y+.58, Y-.60, .60, Y+.02, 2.2, 2.3), (Z-3.7, Y+.45, Y-.48, .47, Y+.05, 2.1, 2.2), (Z-4.3, Y+.35, Y-.33, .36, Y+.08, 2, 2), (Z-5.0, Y+.27, Y-.07, .20, Y+.12, 2, 2), (Z-5.65, Y+.18, Y+.08, .02, Y+.13, 2, 2)])
ROOT, CLIP = .64, 5.52
W = Surf([(.64, 4.42), (2.8, 4.40), (3.4, 4.28), (5.5, 3.945), (9.3, 3.12), (10.2, 2.92)], [(.64, .76), (5.5, 1.06), (9.4, 1.71), (10.2, 1.85)], [(.64, 2.03), (2.8, 2.05), (10.2, 2.63)], [(.64, .165), (3, .155), (10.1, .10)], ROOT, 10.04, CLIP, (9.25, 2.52, 2.2, 2.4), 1.8, .10, extra=(2.8,))
S = Surf([(0, -3.93), (.5, -4.05), (3.5, -4.76), (4.2, -4.92)], [(0, -5.95), (.5, -5.91), (3.5, -5.67), (4.2, -5.61)], [(0, 2.27), (4.2, 2.27)], [(0, .12), (4, .09)], .25, 4.00, None, (3.55, -5.25, 2.3, 2.3), 0, 0, 0)
F = Fin([(1.95, -4.4), (2.55, -4.72), (2.66, -4.82), (3.2, -5.12), (4.3, -5.70), (5, -6.07)], [(1.95, -6.72), (2.15, -6.98), (2.4, -7.11), (2.8, -7.13), (3.2, -7.09), (3.8, -6.96), (4.2, -6.77), (5, -6.42)], 1.96, 4.60, (3.85, -6.14, 2.0, 2.0), [(2.0, .06), (2.6, .085), (4.6, .09)])
AIL = [(5.6, 1.06+.52), (9.2, 2.10)]; FLAP = [(.75, 1.25), (5.5, 1.58)]
INFO = dict(R=1.75, spinline=.02); OWN = dict(fus=(2, -3.75, -.3), wingU=(0, 6.2, 8.6), wingL=(0, 6.2, 8.6)); FINE = dict(nac=.85, cowl=.9)
PORT = [(.56, 4.27), (.56, 5.4), (.53, 5.75), (.47, 6.03), (.36, 6.22), (.20, 6.335), (0, 6.375)]
def windows(p): p.window([(0, 4.27)]+PORT, 'top', 0, glass=False, lim=(1, 2.15, 4))
def build(p):
    B0, B1, BX = .92, 3.56, .46
    p.fuselage(BODY, tail=-2.45, doors=[(B0, B1, BX, 'bayR')], nq=46, gap=.30, cap=False); p.well_(BODY, B0, B1, BX, 2.50, step=.5); p.bombdoors(BODY, B0, B1, BX, 1.5); windows(p)
    p.glazed(NOSE, hoops=(7.13, 6.94, 6.685), runs=[(q, 6.675, 7.19) for q in (0, .4, .8, 1.2, 1.6, 2.)], r=.012, n=11, cap=True, facet=True)
    p.glazed(HOOD, 4.24, 6.375, q1=1.0, hoops=((6.18, 0, 1), (5.92, 0, 1), (5.38, 0, 1, 1.5), (5.02, 0, 1), (4.62, 0, 1), (4.26, 0, 1, 1.3)), runs=((0, 4.62, 6.37), (.30, 4.62, 6.36), (.56, 4.26, 6.33), (.78, 4.26, 5.92), (.99, 4.25, 6.33, 1.8)), r=.012, n=34)
    for x in (.27, -.27):        # the two round mounts in her sloping after panes
        c = A([x, 2.835, 4.415]); n = unit(A([0, .55, -.83])); u = A([1., 0, 0]); v = np.cross(n, u); p.w(facing(fan(c+n*.02, [c+n*.012+(.17*math.cos(t)*u+.21*math.sin(t)*v) for t in np.linspace(0, 2*PI, 25)]), n), 'gunmetal', 'body', 50)
        if p.hi: p.w(tube([c+n*.014+(.17*math.cos(t)*u+.21*math.sin(t)*v) for t in np.linspace(0, 2*PI, 25)], .014, 6, False), 'frame')
    p.turret('dorsal', (.27, 2.86, 4.38), PI, .9, dict(y=-.86, z=-.62, scale=.90, pose='gunner')); p.mg((.27, 2.86, 4.38), 'gun_dorsal', -1, 'mg81z'); p.mg((-.27, 2.86, 4.38), 'body', -1, 'mg81'); p.mg((-.12, 2.70, 6.34), 'body', 1, 'mg81')
    TX = -.17
    def tub(): p.fuselage(TUB, chart='tub', gap=.2, nq=30, cap=False); p.glazed(TF, hoops=(6.03, 6.19), runs=((1., 6.02, 6.34), (1.45, 6.02, 6.34), (2, 6.02, 6.34)), r=.011, n=22); p.glazed(TA, hoops=(4.44, 4.30), runs=((1., 4.16, 4.45), (1.5, 4.16, 4.45)), r=.011, n=22)
    p.aside(TX, tub); c = A([TX, 1.13, 4.16]); p.turret('gondola', c, PI, .9, dict(y=-.02, z=-1.25, scale=.80, pose='prone')); p.mg(c, 'gun_gondola', -1, 'mg81z')
    p.wing(W, body=BODY, fillet=dict(aft=-.30, fore=.08, up=.13, dn=.12, bulge=.30)); p.hinges(W, (1.6, 4.4, 6.6, 8.6), [(1, 1.25), (5.5, 1.58), (9.2, 2.10)], lambda x: 'wingInR' if x < CLIP else 'wingOutR', 'lower')
    def draw():
        p.fuselage(N, chart='nac', seg='wingInR', cap=False, gap=.26, nq=32); p.cowl(C, lip=.90, gills=(18, .26, .03, .035, 1.5), engine=None, seg='wingInR', nq=36)
        p.w(lathe([(.62, 0), (.20, .01)], (0, Y, Z-.17), 'z', 36 if p.hi else 12), None, 'wingInR', tag=22)
        if not p.hi: return
        for a in np.linspace(0, 2*PI, 37)[:-1]: e = A([math.cos(a), math.sin(a), 0]); p.w(beam(A([0, Y, Z-.15])+e*.36, A([0, Y, Z-.15])+e*.57, (0, 0, 1), .010, .012), 'metal', 'wingInR')
        [p.w(tube([(r*math.cos(a), Y+r*math.sin(a), Z-.145) for a in np.linspace(0, 2*PI, 37)], .008, 5, False), 'metal', 'wingInR') for r in (.42, .50)]
        p.stubs(N, np.linspace(Z-.62, Z-1.52, 6), lambda z: Y-.02, w=.050, h=.036, long=.13, seg='wingInR'); f = lambda z, y: float(N.side(z, y)); [p.w(beam((sx*(f(Z-.5, Y+.05)+.012), Y+.07, Z-.50), (sx*(f(Z-1.7, Y+.05)+.012), Y+.07, Z-1.70), (0, 1, 0), .08, .008), 'upper', 'wingInR') for sx in (1, -1)]
        p.loft([(Z-.52, .56, Y-.04, .03, .10), (Z-.60, .56, Y-.04, .06, .14), (Z-.70, .57, Y-.04, .05, .10), (Z-.80, .55, Y-.04, .01, .03)], 'upper', 'wingInR', half=False)
        p.pipe([(-.62, Y+.32, Z-2.0), (-.70, Y+.34, Z-2.05), (-.72, Y+.30, Z-2.35)], .035, 'wingInR', half=False)
    p.beside(X, draw); p.prop((X, Y, Z+.20), 1.75, 3, spin=[(.34, -.16), (.352, 0), (.34, .10), (.29, .19), (.20, .27), (.10, .315), (0, .33)], chord=.37, root=.25, tip=.58, half=True, name='propR')
    if p.hi:
        for z, d in ((3.82, .055), (3.70, .06), (3.58, .062), (3.46, .062)): p.h(beam((3.75, float(W.at(3.75, z, -1))-d, z), (5.25, float(W.at(5.25, z-.12, -1))-d, z-.12), (0, 0, 1), .05, .012), 'lower', 'wingInR')
        for x in (3.8, 4.5, 5.2): p.h(beam((x, float(W.at(x, 3.6, -1))-.03, 3.86-.06*(x-3.8)), (x, float(W.at(x, 3.4, -1))-.035, 3.30-.06*(x-3.8)), (1, 0, 0), .06, .018), 'lower', 'wingInR')
    x0, zs = 1.45, 2.62; yb = float(W.at(x0, zs, -1)); p.h(box((x0, yb-.05, zs), (.13, .13, .62), .2), 'lower', 'wingInR'); [p.h(tube([(x0+sx*.03, yb-.06, z), (x0+sx*.17, yb-.17, z)], .014, 6), 'metal', 'wingInR') for sx in (1, -1) for z in (zs-.22, zs+.22)] if p.hi else 0
    p.lights(W, 9.7); p.stab(S); p.fin(F)
    if p.hi: p.mast((0, 3.06, 5.44), (0, 4.12, 5.47), .06, .018); p.wire((0, 4.10, 5.46), (0, 4.17, -5.62)); p.w(tube([(-6.1, 2.24, 3.85), (-6.1, 2.24, 5.05)], .014, 8), 'metal', 'wingOutL', tag=7); p.w(tube([(-.0, 1.30, .46), (0, .72, .46)], .012, 6), 'metal'); p.wheel((0, 1.42, -4.66), .24, .13, 'tail', half=False); p.w(lathe([(.0, .02), (.13, .015), (.14, -.01)], (0, 2.684, -.05), 'y', 20), 'upper', 'body')
    r = [(sx*.33, y, z) for y in (2.12, 1.82, 1.52) for z in (2.92, 1.62) for sx in (1, -1)]
    p.meta.update(place=(0, 0), span=20.08, length=14.36, mid=0, tip=(9.9, 2.6, 2.5), cuts=dict(root=ROOT, clip=CLIP, tail=-2.45, y=2.0, z=2.6, ty=2.0), nose=(0, 1.86, 7.19), exhaust=[], eye=(.28, 2.70, 5.5), rack=r, bomb=dict(id='sc50', len=1.09, r=.10), under=[dict(x=x0, y=yb-.385, z=zs, len=2.02, r=.235)])
CODE = [sk.text_mask(t, squeeze=.86) for t in ('4D', 'A', 'R')]; YEL = hx(0xc49a26); RD = hx(0x9c2b22)
class Paint(GermanPaint):
    frames = (6.66, 5.95, 5.4, 4.24, 3.78, 2.0, .55, -.9, -2.45, -3.82, -4.78, -5.76); stringers = ((-.52, -4.8, 6.4), (-.02, -5.8, 6.4), (.55, -5.8, 6.4)); belts = tuple(np.arange(-5.6, 6.3, .46)); boxes = ((-2.45, -1.55, .55, 1.),)
    def line_y(s, z): return np.interp(z, [-7, -4, 0, 4, 6.7], [2.10, 1.86, 1.70, 1.62, 1.72])
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1; sk.balken(k, k.t-1.78*g, k.y-2.02, .43); s.letters(k, *((-.98, 2.05) if not k.right else (-2.66, 2.02)), .46, sk.SOOT*1.1, None, CODE[0]); s.letters(k, *((-2.46, 2.02) if not k.right else (-1.18, 2.05)), .44, RD, None, CODE[1]); s.letters(k, *((-2.92, 2.01) if not k.right else (-.78, 2.05)), .44, sk.SOOT*1.1, None, CODE[2])
        d = np.maximum(np.abs(k.z-2.24)-1.32, np.abs(k.x)-.46); k.line(d, k.n[:, 1] < -.15); k.line(k.x, (k.n[:, 1] < -.15) & (np.abs(k.z-2.24) < 1.32))
    def on_tub(s, k): k.c[:] = s.LOW; [k.seam(k.z-z, k.v) for z in (5.9, 5.3, 4.6)]; k.line(k.v)
    def on_nac(s, k): s.nacs(k, Y+.02, (Z-.72, Z-1.78, Z-2.9, Z-4.2), (-.62, .42, .9), (Z-.7, Y-.04)); d = np.maximum(np.abs(k.z-(Z-3.55))-.68, Y-.05-k.y); k.line(np.abs(k.v-1.1), (k.z < Z-2.9)); 
    def on_cowl(s, k): k.c[:] = s.LOW; q = k.c.copy(); k.c[:] = s.UP; sk.splinter(k, s.UP2, __import__('german').LINES); a = np.clip(.5-(Y+.02-k.y)/.03, 0, 1)[:, None]; k.c = q*(1-a)+k.c*a; k.seam(k.z-(Z-.10), k.v); [k.line(k.v-v) for v in (-1.35, -.45, .45, 1.35)]
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(.9, 10, .40), ail=(5.6, 9.2, AIL), flap=(.75, 5.5, FLAP)); s.tread(k, .68, 1.15, 1.3, 4.0); sk.balken(k, k.x-7.4, k.z-2.45, .46); k.streak += np.exp(-((np.abs(k.x-X)-.46)/.18)**2)*np.clip((4.0-k.z)/.8, 0, 1)*.8
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(.9, 10, .40), ail=(5.6, 9.2, AIL), flap=(.75, 5.5, FLAP)); sk.balken(k, k.x-7.4, k.z-2.45, .56); k.mix(YEL, k.edge(8.75-k.x, .02))
    def on_stabU(s, k): s.stab(k, S, True, [(0, -5.24), (4, -5.24)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -5.24), (4, -5.24)])
    def on_fin(s, k): s.fin(k, F, [(1.9, -6.35), (4.24, -6.35), (4.25, -9)])

import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off wartime photographs: four men within reach of one another under the glass, black round the pilot, then
    the hatch aft, the crawl between her racks of fifty-kilo bombs, and the after body with the dinghy and the bottles."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = cb.FINE; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x6f7567); FLOOR = hx(0x5c6058); WALL = hx(0x6d7365); deck = 'corr'; frames = tuple(np.arange(-5, 6.6, .45)); stringers = (-.8, -.45, -.1, .25, .6); wear = 1.1; SW = dict(rib=hx(0x686e60), seat=hx(0x4c5049), panel=hx(0x2b2d30), black=hx(0x232528), rack=hx(0x7c8274), armour=hx(0x50554c))
        def zone(s, k): k.mix(hx(0x40443f), k.edge(4.22-k.z, .02)*(k.chart != 'floor'))
    @staticmethod
    def build(p):
        p.meta['place'] = (0, 0); B = BODY; windows(p); p.wins[0].update(frame=.03, sw='rib'); FL, G = 1.28, 1.31; TX = -.17; low = lambda z: FL if z > 4.2 else 1.3; half = lambda y: (lambda z: float(B.side(z, y))-.05)
        p.lining(B, 4.24, 6.66, nq=50, gap=.2); p.frames(B, (6.3, 5.9, 5.4, 4.9, 4.45), .045, .024, low=low, high=lambda z: 2.2); p.lining(B, .92, 4.18, nq=46, gap=.3, q1=1.64); p.lining(B, -4.2, .86, nq=46, gap=.25); p.frames(B, [z for z in np.arange(-4.1, 4.1, .45)], .045, .024, low=low); p.stringers(B, (.35, .55, .75, .95, 1.15), -4.1, 4.1, low=low)
        # --- the pilot to port, all his needles before him
        PX = .27; p.floor(4.22, 6.62, [(4.22, FL), (6.2, FL), (6.62, 1.42)], half(FL+.05), x0=0.); p.lay(lambda: p.pilotseat(h=.40, w=.42), (PX, FL+.05, 5.52)); p.sit((PX, FL+.52, 5.50), 0, 'pilot', .92, 'pilot'); p.lay(p.pedals, (PX, FL+.12, 6.36), 0, .10, .85); p.lay(lambda: p.stick(.62) if False else (p.w(tube([(0, 0, 0), (0, .38, -.02), (0, .52, -.12)], .022, 10), 'black', 'in', 60), p.w(tube([(.12*math.sin(a), .56+.12*math.cos(a), -.14) for a in np.linspace(1.1, 2*PI-1.1, 17)], .015, 8), 'leatherette', 'in', 60), p.w(box((0, .53, -.13), (.20, .035, .025)), 'black', 'in')), (PX, FL+.10, 6.05))
        six = [(-.20, .06, .046, 'speed'), (-.095, .06, .046, 'horizon'), (.01, .06, .046, 'turn'), (.115, .06, .046, 'climb'), (-.20, -.05, .046, 'alt'), (-.095, -.05, .046, 'gyro'), (.01, -.05, .046, 'compass'), (.115, -.05, .046, 'vsi')]; eng = [(-.45+.085*i, y, .036, k) for i in range(2) for y, k in ((.065, 'mani'), (-.03, 'tach'))]+[(-.27, .065, .030, 'clock'), (-.27, -.03, .030, 'temp')]
        p.lay(lambda: p.panel(.98, .30, [(x-.23+.06, y, r, k) for x, y, r, k in six]+[(x+.62, y, r, k) for x, y, r, k in eng], toggles=[(x, -.12) for x in np.linspace(-.42, .42, 18)], chop=.10), (0, 2.18, 6.26), PI, .18); p.w(facing(sheet([[(x, 2.38-.12*(x/.5)**2, 6.32), (x, 2.36-.12*(x/.5)**2, 6.14)] for x in np.linspace(-.48, .48, 11)]), (0, 1, 0)), 'leatherette', 'in'); p.w(facing(sheet([[(x, 2.375-.12*(x/.5)**2, 6.32), (x, 2.355-.12*(x/.5)**2, 6.14)] for x in np.linspace(-.48, .48, 11)]), (0, -1, 0)), 'leatherette', 'in')
        p.lay(lambda: p.quadrant(.14, .32, .30, [(-.04, 'black'), (-.01, 'black'), (.02, 'yellow'), (.05, 'red')], wheel=False), (.54, FL+.18, 5.80)); p.lay(lambda: p.panel(.70, .22, [(-.26, .03, .036, 'flap'), (-.16, .03, .036, 'oxy'), (-.06, .03, .036, 'press')], toggles=[(x, y) for x in np.linspace(.04, .31, 8) for y in (.05, 0, -.05)], knobs=[(-.24, -.06, .018), (-.15, -.06, .018)]), (.575, 1.98, 5.25), -PI/2, .12)
        # --- the bomb aimer beside and behind him, his sight on its arm over the glass
        p.lay(lambda: p.stool(.40, True, r=.18), (-.30, FL, 5.42)); p.sit((-.30, FL+.48, 5.40), 0, 'seated', .90, 'bomb aimer')
        def lotfe(): p.w(lathe([(0, .30), (.075, .29), (.09, .22), (.09, .04), (.065, 0), (0, 0)], (0, 0, 0), 'y', 22), 'black', 'in', 50); p.w(tube([(0, .28, 0), (0, .38, -.06), (0, .42, -.13)], [.03, .028, .034], 12), 'black', 'in'); [p.knob((x, .16, -.09), .02, .03, (0, 0, -1), 'chrome') for x in (-.05, .05)]; p.dial((0, .235, -.092), .03, 'compass', (0, 0, -1))
        p.lay(lotfe, (-.17, 1.40, 6.48)); p.w(tube([(-.17, 1.62, 6.48), (-.38, 1.70, 6.45)], .014, 8), 'metal', 'in'); p.lay(lambda: p.panel(.42, .26, [(-.13, .04, .040, 'speed'), (-.03, .04, .040, 'alt'), (.07, .04, .040, 'clock')], toggles=[(x, y) for x in np.linspace(-.15, .15, 8) for y in (-.04, -.09)]), (-.56, 2.0, 5.72), PI/2, .12); p.lay(lambda: p.radio(.34, .24, .16, 'recv'), (-.545, 1.86, 5.18), PI/2)
        # --- the tub to starboard, its gunner on his front
        p.aside(TX, lambda: p.lining(TUB, 4.45, 6.02, nq=26, gap=.2, q0=1.0, chart='tub')) if False else 0
        # --- wireless and the after guns: drums, belts, the armour over the bulkhead
        for sx, k in ((1, 'xmit'), (-1, 'recv')): p.lay(lambda: p.radio(.36, .26, .20, k), (sx*.36, 1.86, 4.36), 0); p.lay(lambda: p.radio(.36, .22, .20, 'box'), (sx*.36, 1.62, 4.36), 0); p.w(box((sx*.36, 1.60, 4.36), (.40, .02, .22)), 'seat', 'in'); p.chute([(sx*.50, 2.02, 4.60), (sx*.46, 2.40, 4.55), (sx*.32, 2.76, 4.50)], .06, .016); p.lay(lambda: p.ammo(.16, .26, .30, 'black'), (sx*.52, 1.76, 4.66))
        p.w(tube([(.27, FL, 4.98), (.27, FL+.36, 4.98)], .03, 10), 'metal', 'in'); p.w(lathe([(0, .05), (.16, .045), (.175, .02), (.165, 0), (0, 0)], (.27, FL+.34, 4.98), 'y', 22), 'cushion', 'in', 60); p.lay(p.extinguisher, (-.50, FL+.08, 4.95), PI/2); p.lay(p.pack, (-.40, FL, 4.62), PI/2)
        door = (.215, FL-.02, 2.02, .12); p.bulkhead(B, 4.21, door, stiff=(.40, .52)); p.w(facing(sheet([[(x, 2.12, 4.235), (x, 2.60, 4.235)] for x in (-.5, 0, .5)]), (0, 0, 1)), 'armour', 'in')
        # --- the crawl between her racks, and what is abaft them
        p.floor(-.10, 4.19, G, lambda z: .20 if .92 < z < 3.6 else half(G+.03)(z), gap=.2)
        for z in (.96, 1.62-.42, 1.62, 1.62+.42, 2.27, 2.92-.42, 2.92, 2.92+.42, 3.54): p.bombrack(.215, z, 1.26, 2.58, .07, hooks=(1.52, 1.82, 2.12) if z in (1.62, 2.92) else ())
        for y in (1.68, 1.98, 2.28): p.h(beam((.215, y, .96), (.215, y, 3.54), (1, 0, 0), .04, .016), 'rack', 'in')
        p.w(facing(sheet([[(x, 2.58, z) for x in np.linspace(-.42, .42, 5)] for z in (.94, 3.56)]), (0, -1, 0)), 'rack', 'in'); [p.w(tube([(x, 2.545, .96), (x, 2.545, 3.54)], .011, 8), sw, 'in') for x, sw in ((-.10, 'yellow'), (.10, 'wire'))]; [p.lay(p.lampbox, (0, 2.58, z), scale=.7) for z in (1.6, 2.9)]
        p.floor(-2.30, -.12, [(-2.30, 1.42), (-.12, G)], half(1.40)); p.w(box((.02, 2.44, -.45), (.62, .20, .80), .3), 'yellow', 'in', 60); [p.w(ribbon([(-.33, 2.44, z), (-.33, 2.33, z), (.37, 2.33, z), (.37, 2.44, z)], [(-1, 0, 0), (-1, -1, 0), (1, -1, 0), (1, 0, 0)], .04, .006), 'strap', 'in') for z in (-.70, -.20)]
        for sx in (1, -1): [p.lay(lambda: p.bottle(.62, .075), (sx*.47, 1.60+.18*i, .30), PI/2) for i in range(3)]; p.lay(lambda: p.radio(.40, .28, .26, 'xmit' if sx > 0 else 'box'), (sx*.42, 1.40, -1.15), -sx*PI/2); p.lay(lambda: p.radio(.40, .24, .26, 'recv'), (sx*.42, 1.69, -1.15), -sx*PI/2)
        p.lay(p.pack, (.38, 1.41, -1.75), -PI/2); p.bulkhead(B, -2.35, (.21, 1.44, 2.40), stiff=(.33,)); p.bulkhead(B, -4.15, None, stiff=(.2,)); p.lay(p.lampbox, (.15, float(B.top(-1.3))-.05, -1.3), scale=.8)
        for q, r, sw in ((.42, .012, 'wire'), (.47, .009, 'yellow'), (.98, .012, 'metal')): p.along(B, q, -4., 4.1, r, sw, .075)
        for q in (.62, .67): p.along(B, q, -4.1, 4.1, .0035, 'metal', .08, clips=0)
        cl = lambda z: float(B.top(z))-.08
        p.ways(floor=[(-2.15, 1.42), (-.12, G), (4.0, G), (4.35, FL), (5.05, FL)], half=[(-2.15, .20), (-.5, .22), (.7, .20), (3.7, .20), (4.25, .20), (4.45, .30), (5.05, .30)], ceil=[(-2.15, 2.32), (-.1, 2.32), (.1, cl(.1)), (.9, 2.53), (3.9, 2.53), (4.10, 1.99), (4.30, 1.99), (4.42, 2.78), (4.65, 2.97), (5.05, 3.0)], start=(-.16, FL, 4.86), walls=[(-2.35, .21), (4.21, .215)], things=[(.27, 4.98, .20)])
