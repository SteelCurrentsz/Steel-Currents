"""Heinkel He 111 H-6: the glass nose set over to starboard so her pilot could see past his gunner, the sliding hood over
the upper gun, the long tub beneath her, bombs stood on end in her middle. Off Heinkel's published sizes (22.60 x 16.40 m,
airscrews 3.5 m), a three-view and photographs."""
from heavy import *
import skin as sk
from skin import hx
from german import GermanPaint
R_ = lambda z, t, b, h, m=2.12, nu=2.05, nl=2.05: (z, t, b, h, m, nu, nl)
BODY = Body([R_(7.27, 2.565, 1.64, .455, 2.10, 2, 2), R_(7.0, 2.72, 1.475, .575, 2.11, 2, 2), R_(6.6, 2.89, 1.35, .685, 2.12), R_(6.2, 3.02, 1.255, .755), R_(5.8, 3.115, 1.19, .80), R_(5.3, 3.185, 1.13, .84), R_(4.8, 3.215, 1.105, .86), R_(3, 3.225, 1.10, .86), R_(1.5, 3.225, 1.125, .855), R_(.5, 3.21, 1.21, .84), R_(-.25, 3.18, 1.25, .79), R_(-1.25, 3.125, 1.29, .74), R_(-2.25, 3.04, 1.325, .69), R_(-3.25, 2.96, 1.39, .635), R_(-4.0, 2.885, 1.46, .575), R_(-4.75, 2.80, 1.545, .505), R_(-5.5, 2.71, 1.63, .43), R_(-6.25, 2.605, 1.70, .345), R_(-7.0, 2.49, 1.79, .255), R_(-7.7, 2.35, 1.92, .16, 2.14, 2, 2), R_(-8.2, 2.23, 2.05, .07, 2.14, 2, 2), R_(-8.42, 2.17, 2.12, .012, 2.14, 2, 2)])
NOSE = Body([R_(7.665, 2.13, 2.05, .02, 2.09, 2, 2), R_(7.645, 2.225, 1.955, .13, 2.09, 2, 2), R_(7.59, 2.335, 1.85, .24, 2.09, 2, 2), R_(7.50, 2.435, 1.755, .335, 2.095, 2, 2), R_(7.39, 2.515, 1.685, .41, 2.10, 2, 2), R_(7.265, 2.57, 1.635, .458, 2.10, 2, 2)])
HOOD = Body([(3.02, 3.20, 3.0, .20, 3.12, 2, 2), (2.95, 3.29, 3.0, .40, 3.12, 2, 2), (2.8, 3.40, 3.0, .52, 3.12, 2.1, 2), (2.6, 3.485, 3.0, .575, 3.12, 2.2, 2), (2.4, 3.53, 3.0, .59, 3.12, 2.2, 2), (1.8, 3.535, 3.0, .59, 3.12, 2.2, 2), (1.72, 3.44, 3.0, .59, 3.12, 2.2, 2), (1.60, 3.22, 3.0, .56, 3.12, 2.2, 2)])
TUB = Body([(1.80, 1.20, 1.10, .04, 1.15, 2, 2), (1.6, 1.24, .97, .24, 1.14, 2, 2.4), (1.35, 1.30, .85, .37, 1.15, 2.4, 2.8), (1.05, 1.34, .78, .42, 1.15, 2.6, 3.2), (.4, 1.38, .772, .43, 1.15, 2.6, 3.4), (-.22, 1.40, .785, .42, 1.15, 2.6, 3.4)]); STERN = Body([(-.22, 1.40, .785, .42, 1.15, 2.6, 3.4), (-.40, 1.42, .92, .37, 1.20, 2.6, 3), (-.58, 1.44, 1.09, .27, 1.26, 2.6, 2.6), (-.70, 1.45, 1.22, .13, 1.30, 2.4, 2.4)])
X, Y, Z = 2.62, 1.73, 7.03
N = Body([(Z-.10, Y+.37, Y-.37, .365, Y, 2, 2), (Z-.30, Y+.46, Y-.45, .45, Y, 2.1, 2.3), (Z-.6, Y+.52, Y-.51, .51, Y, 2.2, 2.5), (Z-1.1, Y+.555, Y-.545, .545, Y, 2.3, 2.5), (Z-1.55, Y+.55, Y-.60, .565, Y, 2.3, 2.5), (Z-2.1, Y+.50, Y-.70, .585, Y-.02, 2.2, 2.5), (Z-2.8, Y+.42, Y-.83, .60, Y-.05, 2.2, 2.4), (Z-3.5, Y+.36, Y-.82, .56, Y-.05, 2.1, 2.3), (Z-4.3, Y+.30, Y-.64, .46, Y-.05, 2, 2.2), (Z-5.1, Y+.10, Y-.42, .28, Y-.08, 2, 2), (Z-5.55, Y-.14, Y-.26, .03, Y-.2, 2, 2)])
ROOT, CLIP = .80, 6.0
W = Surf([(.8, 5.41), (3.3, 5.40), (10.4, 3.68), (11.4, 3.44)], [(.8, .97), (1.3, .98), (1.9, .84), (2.5, .67), (3.1, .57), (3.6, .575), (5.5, .73), (10, 1.05), (11.4, 1.15)], [(.8, 1.80), (3.3, 1.83), (11.4, 2.74)], [(.8, .165), (3.3, .165), (11.4, .10)], ROOT, 11.30, CLIP, (9.95, 2.35, 2.1, 2.3), 1.6, .10, extra=(3.3,))
S = Surf([(0, -5.50), (1, -5.56), (2, -5.70), (3, -6.02), (4, -6.42)], [(0, -8.33), (1, -8.29), (2, -8.17), (3, -7.97), (4, -7.72)], [(0, 2.13), (4, 2.13)], [(0, .115), (4, .10)], .20, 3.95, None, (2.75, -7.02, 2.1, 2.1), 0, 0, 0)
F = Fin([(2.1, -5.30), (2.70, -5.60), (3.0, -5.73), (3.5, -5.87), (4.0, -6.02), (5, -6.32)], [(2.1, -7.45), (2.40, -7.58), (2.72, -8.14), (3.0, -8.155), (3.5, -8.09), (4.0, -7.97), (5, -7.68)], 2.15, 4.94, (3.85, -7.03, 2.0, 2.1), [(2.2, .11), (4.9, .09)])
AIL = [(5.6, 1.22), (10.6, 1.62)]; FLAP = [(1.35, 1.36), (5.5, 1.36)]; LEAN = (5.0, 7.3, -.15, 1.2)
INFO = dict(R=1.75, spinline=.02); OWN = dict(fus=(2, -4.9, -.9), wingU=(0, 7.0, 9.8), wingL=(0, 7.0, 9.8), fin=(1, 3.1, 3.8)); FINE = dict(nac=.85)
CAB = [(3.95, 4.41), (3.12, 3.58), (.10, .56)]
def windows(p):
    B = BODY
    for a, b in ((7.22, 6.63), (6.57, 5.98)): p.pane(B, a, b, .035, .43); p.pane(B, a, b, .485, .93); p.pane(B, a, b, .985, 1.26)
    p.pane(B, 7.18, 6.80, 1.66, 1.94); p.pane(B, 5.84, 5.06, .06, .42); p.pane(B, 5.86, 5.50, .53, .86); p.pane(B, 5.46, 5.08, .53, .86); p.pane(B, 4.99, 4.86, .57, .80, frame=.018)
    for a, b in CAB: p.window(rounded(a, b, 2.36, 2.70, .07), 'side', .026)
    for z in (.72, .46, .21, -.08, -.40): p.window(rounded(z-.095, z+.095, 1.44, 1.545, .03), 'side', .016)
    for z in (1.0, .46, .21, -.06): p.window(rounded(z-.10, z+.10, .89, 1.02, .03), 'side', .016, only=('tub',))
def build(p):
    B0, B1, BX = 2.86, 4.78, .66
    p.fuselage(BODY, tail=-1.95, doors=[(B0, B1, BX, 'bayR')], nq=48, gap=.30, cap=False); p.well_(BODY, B0, B1, BX, 2.95, step=.48); p.bombdoors(BODY, B0, B1, BX, 1.45); windows(p)
    p.window([(0, 1.62), (.52, 1.62), (.55, 1.8), (.55, 2.55), (.48, 2.80), (.32, 2.93), (0, 2.98)], 'top', 0, glass=False, lim=(1, 2.6, 4))
    p.glazed(NOSE, hoops=(7.29, (7.52, .35, 1.3)), runs=((.62, 7.28, 7.64), (1.28, 7.28, 7.64), (0, 7.28, 7.5), (2, 7.28, 7.55)), r=.014, n=40, cap=True)
    p.glazed(HOOD, 1.60, 3.02, q1=1., hoops=((2.42, 0, 1), (1.80, 0, 1), (1.62, .3, 1)), runs=((0, 1.80, 3.0), (.98, 1.62, 2.95, 1.7)), r=.013, n=30)
    if p.hi: [p.h(beam((.62, 3.075, 1.55), (.62, 3.075, 3.75), (0, 1, 0), .03, .018), 'metal'), p.h(beam((.03, 3.232, 5.0), (.03, 3.232, 4.3), (0, 1, 0), .025, .012), 'metal')]
    p.fuselage(TUB, chart='tub', gap=.18, nq=34, cap=False); p.glazed(STERN, hoops=(-.235, -.40, -.60), runs=((.5, -.70, -.22), (1.2, -.70, -.22), (1.62, -.70, -.22)), r=.012, n=26)
    p.wing(W, body=BODY, fillet=dict(aft=-.90, fore=.06, up=.16, dn=.10, bulge=.34)); p.hinges(W, (6.9, 9.9), AIL, lambda x: 'wingOutR', 'lower')
    def draw():
        p.fuselage(N, chart='nac', seg='wingInR', cap=False, gap=.24, nq=32)
        if not p.hi: return
        p.stubs(N, np.linspace(Z-.52, Z-1.42, 6), lambda z: Y+.12, w=.052, h=.036, long=.13, seg='wingInR'); p.w(beam((-.54, Y+.20, Z-.45), (-.60, Y+.20, Z-1.65), (0, 1, 0), .07, .008), 'upper', 'wingInR')
        # the cooler beneath, and the blower's trunk on her outer side
        p.loft([(Z-1.38, 0, Y-.68, .36, .17, 4), (Z-1.55, 0, Y-.70, .39, .20, 4), (Z-2.1, 0, Y-.74, .38, .20, 3.6), (Z-2.5, 0, Y-.72, .33, .14, 3)], 'lower', 'wingInR', half=False, mouth=.016, exit=.012)
        for a in np.linspace(-.30, .30, 9): p.w(beam((a, Y-.83, Z-1.46), (a, Y-.54, Z-1.46), (0, 0, 1), .006, .01), 'metal', 'wingInR')
        p.loft([(Z-.38, .50, Y-.10, .055, .10), (Z-.55, .535, Y-.10, .085, .125), (Z-1.1, .56, Y-.10, .07, .11), (Z-1.5, .55, Y-.10, .015, .03)], 'upper', 'wingInR', half=False, mouth=.012)
    p.beside(X, draw); p.prop((X, Y, Z+.02), 1.75, 3, spin=[(.36, -.12), (.362, 0), (.35, .12), (.305, .25), (.22, .36), (.11, .425), (0, .44)], chord=.36, root=.24, tip=.55, half=True, name='propR')
    p.lights(W, 10.9); p.stab(S); p.fin(F); c = A([0, 3.30, 1.70]); p.turret('dorsal', c, PI, .9, dict(y=-1.02, z=-.40, scale=.82, pose='gunner')); p.mg(c, 'gun_dorsal', -1)
    c = A([-.15, 2.06, 7.66]); p.turret('nose', c, 0, 1.0, dict(y=-.16, z=-1.45, scale=.80, pose='prone', fixed=True)); p.mg(c-[0, 0, .02], 'gun_nose', 1, 'mgff'); c = A([0, 1.10, -.64]); p.turret('gondola', c, PI, .9, dict(y=.06, z=-1.35, scale=.82, pose='prone', fixed=True)); p.mg(c, 'gun_gondola', -1)
    if p.hi:
        [p.w(lathe([(.075, -.02), (.07, .012), (.045, .03), (0, .035)], (0, 0, 0), 'z', 18)*[1, 1, d][::1]+q, 'gunmetal', 'body', 50) for q, d in ((A([0, 2.06, 7.655]), 1),)]
        p.mast((0, 3.20, .70), (0, 4.02, .69), .055, .018); p.wire((0, 4.0, .68), (0, 4.98, -7.15)); p.w(tube([(-7.68, 2.27, 4.25), (-7.68, 2.27, 5.55)], .014, 8), 'metal', 'wingOutL', tag=7); p.w(tube([(.0, 1.32, -5.9)]*2, .001, 3), 'metal') if False else 0
        p.wheel((0, 1.62, -6.72), .24, .13, 'tail', half=False); p.w(tube([(0, 4.90, -7.18), (0, 5.03, -7.18)], .02, 8), 'upper', 'tail'); p.w(tube([(-.24, 1.44, 6.75), (-.24, 1.21, 6.72)], [.085, .08], 14), 'lower')
        p.w(tube([(0, 2.13, -8.40), (0, 2.13, -8.47)], .022, 8), None, 'tail', tag=2)
    r = [(sx*.45, 2.14, z) for z in (4.54, 4.06, 3.58, 3.10) for sx in (1, -1)]
    p.meta.update(place=(0, 0), span=22.60, length=16.40, mid=0, tip=(11.2, 2.7, 2.3), cuts=dict(root=ROOT, clip=CLIP, tail=-1.95, y=1.8, z=2.8, ty=2.2), nose=(0, 2.09, 7.66), exhaust=[], eye=(.33, 2.75, 5.7), rack=r, bomb=dict(id='sc250', len=1.64, r=.184, up=True))
YEL = hx(0xc49a26); CODE = [sk.text_mask(t, squeeze=.86) for t in ('1H', 'K', 'N')]
class Paint(GermanPaint):
    frames = (7.25, 6.60, 5.92, 4.83, 3.85, 2.75, 1.30, .85, -.95, -1.95, -3.7, -5.42, -7.1, -8.1); stringers = ((-.62, -5.4, 4.8), (-.1, -5.4, 4.8), (.48, -5.4, 4.8), (.95, -5.4, 4.8)); belts = tuple(np.arange(-7.9, 5.6, .47)); boxes = ((-3.2, -2.6, .05, .5),)
    def line_y(s, z): return np.interp(z, [-8.4, -5, -1, 3, 6, 7.3], [2.10, 1.95, 1.78, 1.72, 1.72, 1.80])
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1; sk.balken(k, k.t-2.62*g, k.y-2.24, .52); s.letters(k, *((-1.62, 2.28) if not k.right else (-3.62, 2.24)), .60, sk.SOOT*1.1, None, CODE[0]); s.letters(k, *((-3.42, 2.22) if not k.right else (-1.85, 2.28)), .56, YEL, None, CODE[1]); s.letters(k, *((-4.02, 2.20) if not k.right else (-1.35, 2.30)), .56, sk.SOOT*1.1, None, CODE[2]); s.soot(k, 4.9, 1.95, .16, 4.5, amount=.35)
        d = np.maximum(np.abs(k.z-3.82)-.96, np.abs(k.x)-.66); k.line(d, k.n[:, 1] < -.15); [k.line(np.abs(k.x)-.2, (k.n[:, 1] < -.15) & (np.abs(k.z-3.82) < .96)), [k.line(k.z-z, (k.n[:, 1] < -.15) & (np.abs(k.x) < .66)) for z in (3.34, 3.82, 4.30)]]
    def on_tub(s, k): k.c[:] = s.LOW; [k.seam(k.z-z, k.v) for z in (1.3, .82, .08)]; k.line(k.v)
    def on_nac(s, k): s.nacs(k, Y-.05, (Z-.42, Z-1.48, Z-2.2, Z-3.4), (-.62, .28, .8), (Z-.6, Y+.10)); k.box(k.z, k.v, Z-1.3, Z-.8, -.55, -.2)
    def on_wingU(s, k): s.surf(k, W, True, ribs=np.arange(1.1, 11, .42), ail=(5.6, 10.6, AIL), flap=(1.35, 5.5, FLAP)); s.tread(k, .85, 1.35, 1.4, 4.4); sk.balken(k, k.x-8.4, k.z-2.55, .50); k.streak += np.exp(-((np.abs(k.x-X)-.42)/.18)**2)*np.clip((4.9-k.z)/.8, 0, 1)*.8
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.1, 11, .42), ail=(5.6, 10.6, AIL), flap=(1.35, 5.5, FLAP)); sk.balken(k, k.x-8.4, k.z-2.55, .62); k.mix(YEL, k.edge(9.6-k.x, .02))
    def on_stabU(s, k): s.stab(k, S, True, [(0, -7.18), (4, -7.18)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -7.18), (4, -7.18)])
    def on_fin(s, k): s.fin(k, F, [(2.1, -7.19), (5, -7.19)]); k.mix(YEL, k.edge(np.maximum(k.z+7.21, k.y-3.15), .012)*.0)

import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off photographs of the one at Hendon and of wrecks in Norway: pilot to port at a panel hung from her roof,
    the observer's couch beside him running down into the nose, the gangway between two banks of bomb cells, then the
    after cabin with the wireless, the seat beneath the upper gun and the hatch down to the tub."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = cb.FINE; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x7c8273); FLOOR = hx(0x74786c); WALL = hx(0x7a8071); deck = 'corr'; frames = tuple(np.arange(-7.4, 7.3, .48)); stringers = (-1.1, -.7, -.3, .1, .5, .9); wear = 1.1; SW = dict(rib=hx(0x747a6b), seat=hx(0x666d5e), panel=hx(0x2b2d30), black=hx(0x232528), rack=hx(0x82887a), armour=hx(0x5b6155))
        def zone(s, k): k.mix(hx(0x55594f), k.edge(4.86-k.z, .02)*(k.chart != 'floor'))
    @staticmethod
    def build(p):
        p.meta['place'] = (0, 0); B = BODY; windows(p); p.window([(0, 1.62), (.52, 1.62), (.55, 1.8), (.55, 2.55), (.48, 2.80), (.32, 2.93), (0, 2.98)], 'top', .03, glass=False, lim=(1, 2.6, 4), sw='rib'); FL = 1.40; G = 1.30; low = lambda z: (FL if z > 4.8 or z < 2.85 else -9); half = lambda y: (lambda z: float(B.side(z, y))-.05)
        p.lining(B, 4.80, 7.255, nq=56, gap=.2); p.frames(B, (6.60, 5.92, 5.03), .05, .026, low=low); p.lining(B, 2.86, 4.74, nq=48, gap=.3, q1=1.76); p.lining(B, -4.9, 2.80, nq=52, gap=.24); p.frames(B, [z for z in np.arange(-4.8, 2.7, .48)], .055, .026, low=low); p.stringers(B, (.45, .62, .80, .98, 1.16), -4.8, 2.7, low=low)
        # --- the pilot to port; his instruments hang from the roof before him
        PX = .36; p.floor(4.80, 6.35, FL, half(FL+.02)); p.lay(lambda: p.pilotseat(h=.36, w=.42), (PX, FL+.05, 5.42)); p.sit((PX-.14, FL+.57, 5.40), 0, 'pilot', .90, 'pilot'); p.lay(p.pedals, (PX, FL+.12, 6.42), 0, .12, .9)
        p.w(tube([(-.02, FL, 5.98), (-.02, FL+.62, 5.92), (.06, FL+.70, 5.90), (PX, FL+.70, 5.86)], .026, 10), 'black', 'in', 60); p.w(tube([(PX+.13*math.sin(a), FL+.70+.13*math.cos(a), 5.82) for a in np.linspace(.9, 2*PI-.9, 21)], .015, 8), 'leatherette', 'in', 60); p.w(box((PX, FL+.70, 5.83), (.24, .03, .02)), 'black', 'in')
        six = [(-.15, .04, .044, 'speed'), (-.05, .04, .044, 'turn'), (.05, .04, .044, 'climb'), (.15, .04, .044, 'alt'), (-.10, -.055, .044, 'gyro'), (0, -.055, .044, 'horizon'), (.10, -.055, .044, 'compass')]
        p.lay(lambda: p.panel(.44, .24, six, toggles=(), chop=.05), (.20, 2.86, 6.42), PI, -.35); [p.w(tube([(x, 2.93, 6.42), (x, 3.0-.02, 6.46)], .010, 6), 'metal', 'in') for x in (.05, .35)]
        p.lay(lambda: p.panel(.70, .22, [(-.27+.09*i, .035, .038, k) for i, k in enumerate(('tach', 'mani', 'temp', 'press', 'temp', 'press', 'suck'))], toggles=[(x, -.065) for x in np.linspace(-.28, .28, 14)], chop=.05), (.18, 2.02, 6.72), PI, .25); p.lay(lambda: p.quadrant(.18, .40, .34, [(-.05, 'black'), (-.015, 'black'), (.02, 'yellow'), (.05, 'red')], wheel=True), (.02, FL, 5.62)); p.lay(lambda: p.panel(.62, .26, [(-.22, .04, .040, 'flap'), (-.11, .04, .040, 'oxy')], toggles=[(x, y) for x in np.linspace(0, .27, 8) for y in (.06, 0, -.06)], knobs=[(-.2, -.07, .02), (-.1, -.07, .02)]), (.735, 2.12, 5.55), -PI/2, .12)
        # --- the observer: a tip-up seat, and the couch running down to the sight in the glass
        p.lay(lambda: p.stool(.36, True, r=.18), (-.40, FL, 5.25)); p.floor(6.35, 7.24, [(6.35, FL), (7.24, 1.70)], half(1.66)); C = lambda z: np.interp(z, [5.62, 6.35, 7.1], [FL+.10, FL+.10, 1.80]); p.w(facing(sheet([[(x, C(z)+.05-.03*(abs(x+.32)/.24)**6, z) for x in np.linspace(-.56, -.08, 9)] for z in np.linspace(5.62, 7.08, 9)]), (0, 1, 0)), 'leatherette', 'in', 60); p.w(facing(sheet([[(x, FL if z < 6.36 else C(z)-.10, z), (x, C(z)+.045, z)] for z in np.linspace(5.62, 7.08, 9) for x in (-.08,)]), (1, 0, 0)), 'seat', 'in'); p.w(box((-.32, FL+.06, 5.62), (.48, .16, .03)), 'seat', 'in')
        def lotfe(): p.w(lathe([(0, .30), (.08, .29), (.095, .22), (.095, .04), (.07, 0), (0, 0)], (0, 0, 0), 'y', 22), 'black', 'in', 50); p.w(tube([(0, .28, 0), (0, .38, -.06), (0, .42, -.13)], [.03, .028, .034], 12), 'black', 'in'); [p.knob((x, .16, -.095), .02, .03, (0, 0, -1), 'chrome') for x in (-.05, .05)]; p.dial((0, .235, -.097), .03, 'compass', (0, 0, -1))
        p.lay(lotfe, (-.36, 1.70, 6.98)); p.lay(lambda: p.panel(.34, .24, [(-.09, .03, .046, 'speed'), (.03, .03, .046, 'alt'), (.12, .03, .030, 'clock')], toggles=[(x, -.07) for x in np.linspace(-.13, .13, 8)]), (-.70, 2.05, 6.30), PI/2+.2, .1); [p.lay(lambda: p.box_(.24, .30, .14, knobs=3), (-.73, FL+.35, z), PI/2) for z in (5.75, 5.42)]
        for z in (5.95, 6.12): p.w(lathe([(0, .05), (.075, .045), (.08, 0), (.075, -.045), (0, -.05)], (0, 0, 0), 'x', 18)+[.70, 1.72, z], 'black', 'in', 50)
        p.lay(p.extinguisher, (.55, FL, 4.95), -PI/2); p.lay(p.lampbox, (0, 3.14, 4.95), scale=.7)
        # --- the gangway between the bomb cells
        door = (.225, FL-.06, 3.02); p.bulkhead(B, 4.80, door, stiff=(.45, .62)); p.bulkhead(B, 2.80, door, stiff=(.45, .62)); p.floor(2.82, 4.80, G, .215, gap=.2); Yt = 2.98; zs = (2.86, 3.34, 3.82, 4.30, 4.76)
        for z in zs: p.h(facing(sheet([[(x, 1.18, z+.012), (x, Yt, z+.012)] for x in (.235, float(B.side(z, 1.9))-.10)]), (0, 0, 1)), 'rack', 'in'); p.h(facing(sheet([[(x, 1.18, z-.012), (x, Yt, z-.012)] for x in (.235, float(B.side(z, 1.9))-.10)]), (0, 0, -1)), 'rack', 'in'); p.h(beam((.235, 1.18, z), (.235, Yt, z), (1, 0, 0), .05, .02), 'rib', 'in')
        for a, b in zip(zs, zs[1:]):       # each cell's inner side: plate below, holes through it, open above
            f = lambda y0, y1, n=(-1, 0, 0): p.h(facing(sheet([[(.232, y0, z), (.232, y1, z)] for z in (a, b)]), n), 'rack', 'in'); m = (a+b)/2; [f(*q) for q in ((1.18, 1.52), (2.62, 2.98))]; [p.h(beam((.232, y, a), (.232, y, b), (1, 0, 0), .035, .014), 'rib', 'in') for y in (1.52, 2.05, 2.62)]; [p.h(facing(fan(A([.229, y, m]), [(.229, y+.055*math.cos(t), m+.055*math.sin(t)) for t in np.linspace(0, 2*PI, 15)]), (-1, 0, 0)), 'dark', 'in') for y in (1.35, 2.80)]
            p.h(tube([(.45, Yt-.02, m), (.45, 2.86, m)], .03, 10), 'metal', 'in', tag=7); p.card((.2285, 1.45, m+.12), .07, .025, 'plate', (-1, 0, 0)) if False else 0
        p.w(facing(sheet([[(x, Yt+.005, z) for x in np.linspace(-.62, .62, 5)] for z in (2.84, 4.78)]), (0, -1, 0)), 'rack', 'in'); p.w(tube([(.10, Yt+.01, 2.86), (.10, Yt-.05, 2.90), (.10, Yt-.05, 4.72), (.10, Yt+.01, 4.76)], .012, 8), 'wire', 'in'); p.w(tube([(-.10, Yt+.01, 2.86), (-.10, Yt-.05, 2.90), (-.10, Yt-.05, 4.72), (-.10, Yt+.01, 4.76)], .010, 8), 'yellow', 'in'); p.lay(p.lampbox, (0, Yt, 3.8), scale=.8)
        # --- the after cabin: wireless, the upper gunner's sling, the tub
        H0, H1, HX = -.20, 1.02, .28; p.floor(1.02, 2.78, FL, half(FL+.02)); p.floor(-.20, 1.02, FL, half(FL+.02), x0=HX, gap=.2); p.floor(-1.90, -.20, FL, half(FL+.03)); [p.h(facing(sheet([[(HX, FL, z), (HX, .98, z)] for z in (H0, H1)]), (-1, 0, 0)), 'rib', 'in')]; p.h(beam((HX+.02, FL+.012, H0), (HX+.02, FL+.012, H1), (0, 1, 0), .05, .014), 'metal', 'in'); p.w(facing(sheet([[(x, FL, H1), (x, .84, H1)] for x in (-HX, HX)]), (0, 0, -1)), 'rib', 'in'); p.w(facing(sheet([[(x, FL, H0), (x, 1.32, H0)] for x in (-HX, HX)]), (0, 0, 1)), 'rib', 'in')
        p.lining(TUB, -.22, 1.70, nq=30, gap=.2, q0=1.0, chart='tub'); p.w(box((0, .86, .45), (.52, .07, 1.25), .3), 'cushion', 'in', 60)
        c = 2.02; p.w(tube([(-.42, 3.0, c), (-.30, 2.42, c)], .008, 6), 'strap', 'in'); p.w(tube([(.42, 3.0, c), (.30, 2.42, c)], .008, 6), 'strap', 'in'); p.w(box((0, 2.41, c), (.62, .035, .28), .3), 'canvas', 'in'); p.lay(lambda: p.radio(.40, .24, .24, 'recv'), (.55, 1.98, 2.52), PI-.3); p.lay(lambda: p.radio(.40, .24, .24, 'xmit'), (.55, 1.72, 2.52), PI-.3); p.lay(lambda: p.radio(.40, .24, .24, 'recv'), (-.55, 1.98, 2.52), PI+.3); p.lay(lambda: p.radio(.40, .24, .24, 'box'), (-.55, 1.72, 2.52), PI+.3); [p.h(box((.56, 1.70, 2.52), (.44, .02, .30)), 'seat', 'in')]
        for sx in (1, -1): [p.lay(lambda: p.drums() if hasattr(p, 'drums') else p.ammo(.14, .16, .30, 'black'), (sx*.70, y, z), -sx*PI/2) for y, z in ((1.75, 1.75), (1.95, 1.75), (1.75, 1.40), (1.95, 1.40))]; [p.h(box((.72, y, 1.58), (.16, .016, .74)), 'seat', 'in') for y in (1.74, 1.945)] if sx > 0 else 0
        for sx in (1, -1): p.lay(lambda: p.browning(False), (sx*.70, 2.50, .33), sx*PI/2, 0, .75)
        p.lay(lambda: p.stool(.34, True, r=.16), (.12, FL, -.62), PI*.75); p.sit((.02, FL+.47, -.60), PI*.75+.40, 'seated', .80, 'side gunner'); p.lay(p.pack, (-.42, FL, -.75), PI/2); p.lay(p.pack, (-.42, FL, -1.25), PI/2); [p.lay(lambda: p.bottle(.42, .07), (-.62, 2.35+.17*i, -1.05), PI/2) for i in range(3)]; p.lay(p.extinguisher, (.48, FL, -1.5), -PI/2); p.lay(lambda: p.box_(.34, .28, .18, knobs=4), (.60, 2.2, -1.2), -PI/2)
        p.w(box((0, 1.6, -1.4), (.001, .001, .001)), 'seat', 'in') if False else 0; p.bulkhead(B, -1.95, (.27, FL+.02, 2.72), stiff=(.42, .55)); p.floor(-4.80, -1.97, [(-4.8, 1.72), (-1.97, FL)], .24)
        for q, r, sw in ((.30, .013, 'wire'), (.34, .010, 'yellow'), (1.02, .012, 'metal'), (1.06, .009, 'metal')): p.along(B, q, -4.7, 2.6, r, sw, .09)
        for q in (.60, .66): p.along(B, q, -4.8, 2.6, .0035, 'metal', .09, clips=0)
        p.w(facing(sheet([[(0, 1.6, -4.88), (.0, 2.7, -4.88)], [(.01, 1.6, -4.88), (.01, 2.7, -4.88)]]), (0, 0, 1)), 'dark', 'in') if False else p.bulkhead(B, -4.9, None, stiff=(.2,)); [p.lay(p.lampbox, (.2, float(B.top(z))-.05, z)) for z in (.9, -1.2)]
        cl = lambda z: float(B.top(z))-.09
        p.ways(floor=[(-4.4, 1.68), (-2.05, FL), (2.70, FL), (2.90, G), (4.70, G), (4.92, FL), (6.0, FL)], half=[(-4.4, .24), (-2.2, .26), (-1.7, .42), (-.4, .46), (2.5, .46), (2.7, .24), (4.9, .24), (5.1, .30), (6.0, .30)], ceil=[(-4.4, cl(-4.4)), (-2.05, cl(-2.)), (-1.9, cl(-1.9)), (1.4, cl(1.4)), (1.7, 3.42), (2.6, 3.42), (2.76, 3.0), (4.85, 3.0), (5.0, cl(5.)), (6.0, cl(6.))], start=(-.12, FL, 4.98), walls=[(-1.95, .27), (2.80, .225), (4.80, .225)], things=[(0, 1.98, .16), (PX, 5.42, .28), (.36, -.62, .20), (.55, 2.52, .25), (-.55, 2.52, .25)])
