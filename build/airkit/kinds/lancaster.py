"""Avro Lancaster B.III: front, mid-upper and rear turrets, four Merlins, bay doors shut along ten metres of her.
Off Avro's published sizes (31.09 x 21.18 m, airscrews 3.96 m), a side view and photographs. `d` turns the side view's
figures into metres; `place` puts her where the game has her."""
from heavy import *
import skin as sk
from skin import hx
KD = .956
def d(rows): return Body([(r[0]*KD, r[1]*KD, r[2]*KD, r[3], r[4]*KD, *(r[5:] or (2.6, 3.0))) for r in rows])
BODY = d([(11.05, 2.80, 1.67, .600, 2.25, 2.1, 2.1), (10.5, 2.845, 1.50, .715, 2.30, 2.4, 2.3), (10.07, 2.86, 1.40, .775, 2.35, 2.6, 2.5), (10.00, 3.66, 1.385, .785, 2.45, 2.5, 2.5), (9.6, 3.73, 1.33, .815, 2.5, 2.5, 2.6), (9.2, 3.78, 1.285, .840, 2.5, 2.6, 2.7), (8.6, 3.76, 1.13, .865, 2.5, 2.6, 2.9), (8.0, 3.74, 1.045, .875, 2.5, 2.6, 3.1), (6.4, 3.80, 1.04, .875, 2.5, 2.6, 3.1), (5.6, 3.94, 1.04, .875, 2.5, 2.6, 3.1), (5.1, 4.02, 1.04, .875, 2.5, 2.6, 3.1), (2, 4.02, 1.04, .875, 2.5, 2.6, 3.1), (-1.28, 4.02, 1.045, .870, 2.5, 2.6, 3.1), (-1.36, 4.02, 1.33, .868, 2.6, 2.6, 2.8), (-3, 4.015, 1.46, .790, 2.75, 2.5, 2.6), (-5, 4.0, 1.68, .640, 2.9, 2.4, 2.5), (-7, 3.975, 1.88, .490, 2.98, 2.3, 2.4), (-8.7, 3.95, 2.10, .430, 3.05, 2.3, 2.3), (-9.28, 3.94, 2.18, .425, 3.05, 2.3, 2.3), (-9.33, 2.68, 2.19, .425, 2.5, 2.3, 2.3), (-10.0, 2.66, 2.30, .380, 2.5, 2.3, 2.3), (-10.42, 2.62, 2.42, .22, 2.52, 2, 2), (-10.52, 2.56, 2.50, .02, 2.53, 2, 2)])
NOSE = d([(11.48, 2.32, 2.10, .02, 2.2, 2, 2), (11.44, 2.46, 1.98, .19, 2.2, 2, 2), (11.35, 2.58, 1.88, .33, 2.21, 2, 2), (11.22, 2.70, 1.77, .47, 2.23, 2, 2), (11.04, 2.805, 1.665, .604, 2.25, 2.1, 2.1)])
HOOD = d([(9.40, 3.72, 3.0, .20, 3.55, 2.4, 2), (9.30, 3.82, 3.0, .38, 3.54, 2.8, 2), (8.95, 4.09, 3.0, .53, 3.52, 3, 2), (8.62, 4.28, 3.0, .60, 3.50, 3, 2), (8.2, 4.345, 3.0, .625, 3.50, 2.8, 2), (7.2, 4.35, 3.0, .625, 3.51, 2.8, 2), (6.4, 4.28, 3.0, .59, 3.56, 2.7, 2), (5.8, 4.17, 3.1, .50, 3.68, 2.6, 2), (5.2, 4.05, 3.2, .30, 3.85, 2.4, 2)])
IX, IY, IZ, OX, OY, OZ = 3.62, 2.24, 7.72, 7.79, 2.56, 6.98
def nac(z, y, inner):
    r = [(z-.24, y+.275, y-.275, .275, y, 2, 2), (z-.34, y+.34, y-.62, .335, y-.05, 2, 2.6), (z-.62, y+.50, y-.735, .395, y-.05, 2.1, 2.8), (z-1.2, y+.60, y-.77, .425, y-.05, 2.2, 2.7), (z-2.0, y+.64, y-.78, .44, y-.05, 2.3, 2.6)]
    if inner: r += [(z-2.7, y+.62, y-.93, .50, y-.1, 2.3, 2.6), (z-3.6, y+.50, y-.98, .55, y-.1, 2.2, 2.5), (z-4.7, y+.40, y-.86, .53, y-.05, 2.2, 2.4), (z-5.8, y+.35, y-.52, .40, y, 2, 2.2), (z-6.6, y+.30, y-.16, .22, y+.08, 2, 2), (z-6.95, y+.24, y+.06, .02, y+.15, 2, 2)]
    else: r += [(z-2.8, y+.60, y-.70, .42, y-.05, 2.3, 2.4), (z-3.7, y+.45, y-.52, .36, y, 2.2, 2.3), (z-4.7, y+.35, y-.28, .24, y+.03, 2, 2), (z-5.4, y+.28, y-.02, .10, y+.12, 2, 2), (z-5.6, y+.22, y+.10, .01, y+.16, 2, 2)]
    return Body(r)
ROOT, CLIP = .85, 5.3
W = Surf([(.7, 5.02), (4.3, 4.96), (14.9, 3.88), (16, 3.77)], [(.7, .52), (4.3, .60), (14.9, 1.42), (16, 1.50)], [(.7, 2.60), (4.3, 2.60), (15.6, 3.80)], [(.7, .185), (4.3, .180), (15.6, .115)], ROOT, 15.545, CLIP, (14.05, 2.86, 2.2, 2.2), 2.2, .06, extra=(4.3,))
S = Surf([(0, -6.76), (5.1, -7.05)], [(0, -8.62), (5.1, -8.42)], [(0, 3.33), (5.1, 3.33)], [(0, .13), (5.1, .11)], .28, 5.03, None, None, 0, 0, 0)
_e = lambda s_: [(3.455+1.985*q, -7.60+s_*.90*(1-abs(q)**2.25)**(1/2.25)) for q in (-.995, -.97, -.92, -.84, -.72, -.56, -.36, -.12, .12, .36, .56, .72, .84, .92, .97, .995)]
F = Fin(_e(1), _e(-1), 1.485, 5.425, None, .10, 4.94)
AIL = [(9.1, .97+.62), (14.6, 2.02)]; FLAP = [(.9, 1.42), (4.3, 1.45), (9.0, 1.60)]
INFO = dict(R=1.98, spinline=-.10); OWN = dict(fus=(2, -6.7, .4), wingU=(0, 10.0, 13.6), endfin=(1, 2.7, 4.6), endfinI=(1, 2.7, 4.6)); FINE = dict(nac=.8, nacO=.8, blade=.8, bladeB=.6, wingL=.85)
PORTS = [(.58, 3.39), (-.28, 3.39), (-1.15, 3.39), (-2.1, 3.13), (-3.0, 3.13), (-4.22, 3.13), (-5.05, 3.13), (-5.82, 3.13)]
def windows(p):
    for z, y in PORTS: p.window(rounded(z*KD-.16, z*KD+.16, y*KD-.075, y*KD+.075, .05), 'side', .018)
    p.window(rounded(10.42, 10.68, 2.13, 2.40, .04), 'side', .022)
    p.window([(0, 5.35), (.36, 5.35), (.545, 6.0), (.555, 8.35), (.45, 8.68), (0, 8.78)], 'top', .030, glass=False, lim=(1, 3.1, 4.2))
def build(p):
    B0, B1, BX = -1.24, 8.20, .73
    p.fuselage(BODY, tail=-4.62, doors=[(B0, B1, BX, 'bayR')], nq=44, gap=.28, cap=False); p.well_(BODY, B0, B1, BX, 1.70, step=.6); p.bombdoors(BODY, B0, B1, BX, 1.35); windows(p)
    p.glazed(NOSE, hoops=(10.57,), runs=((.55, 10.6, 10.95), (1.45, 10.6, 10.95), (1., 10.58, 10.95)), r=.012)
    if p.hi: c, n = A([0, 1.885, 10.83]), unit(A([0, -.60, .80])); u = unit(np.cross(n, (1, 0, 0))); p.w(tube([c+n*.012+(math.cos(t)*A([1., 0, 0])*.21+math.sin(t)*u*.19) for t in np.linspace(0, 2*PI, 29)], .011, 6, False), 'frame')
    p.glazed(HOOD, 5.05, 8.985, q1=1.05, hoops=((8.55, 0, 1.05), (8.24, 0, 1.05, 1.3), (7.55, 0, 1.05), (6.9, 0, 1.05), (6.25, 0, 1.05), (5.70, 0, 1.05), (5.10, 0, 1.2)), runs=((0, 7.55, 8.95), (.40, 5.12, 8.95), (.62, 6.9, 8.9), (.98, 5.12, 8.95, 1.6), (0, 5.12, 7.55, 1.)), r=.013, n=38)
    if p.hi: p.w(tube([(x, y*KD, z) for x, y, z in ((-.50, 3.60, 8.70), (-.30, 3.66, 8.93), (0, 3.70, 8.99), (.30, 3.66, 8.93), (.50, 3.60, 8.70))], .014, 6), 'frame'); p.w(lathe([(.0, .13), (.07, .11), (.12, .05), (.13, -.02), (0, -.02)], (0, 3.83, 5.0), 'y', 18), None, tag=2)
    p.wing(W, body=BODY, fillet=dict(aft=-.45, fore=.10, up=.14, dn=.14, bulge=.30)); p.hinges(W, (10.2, 12.0, 13.7), AIL, lambda x: 'wingOutR', 'lower')
    for x, y, z, ch, inner, seg, nm in ((IX, IY, IZ, 'nac', 1, 'wingInR', 'propR'), (OX, OY, OZ, 'nacO', 0, 'wingOutR', 'propOR')):
        N = nac(z, y, inner)
        def draw():
            p.fuselage(N, chart=ch, seg=seg, cap=False, gap=.26, nq=30)
            if p.hi:
                yb = y-.42; p.w(facing(sheet([[(a, yb-.17, z-.332), (a, yb+.17, z-.332)] for a in (-.20, 0, .20)]), (0, 0, 1)), None, seg, tag=22); p.w(tube([(-.20, yb-.17, z-.325), (.20, yb-.17, z-.325), (.235, yb-.08, z-.325), (.20, yb+.17, z-.325), (-.20, yb+.17, z-.325), (-.235, yb-.08, z-.325), (-.20, yb-.17, z-.325)], .020, 8), ch == 'x' and 'metal' or 'lower', seg)
                for a in np.linspace(-.18, .18, 9): p.w(beam((a, yb-.16, z-.33), (a, yb+.16, z-.33), (0, 0, 1), .006, .01), 'metal', seg)
                p.merlin(N, seg, y+.30, z-.95, n=5, step=.27)
                p.w(facing(sheet([[(a, y-.80, z-2.02), (a, y-.90, z-2.30)] for a in (-.26, 0, .26)]), (0, -1, 0)), 'lower', seg)
        p.beside(x, draw); p.prop((x, y, z), 1.98, 3, spin=[(.275, -.20), (.275, -.06), (.262, .08), (.215, .24), (.13, .36), (.055, .415), (0, .425)], chord=.31, root=.24, tip=.6, half=True, name=nm)
    p.lights(W, 14.6); p.stab(S); p.fin(F, 'endfin', both=True)
    if p.hi:
        for x in (.9, 3.3, 4.6): pass
        p.w(tube([(-.55, 1.62, 9.95), (-.55, 1.28, 9.98), (-.55, 1.26, 10.36)], .013, 8), 'metal', tag=7)
        p.mast((0, 3.60, 9.12), (0, 3.60+.16, 9.10), .06, .02); p.wire((.30, 3.98, 5.6), (4.90, 4.95, -7.0), half=True); p.w(tube([(0, 3.83, 3.2), (0, 4.35, 3.05)], .010, 6), 'metal')
        p.wheel((0, 1.55, -7.32), .38, .16, 'tail', half=False)
    # H2S beneath her
    H2 = Body([(-2.25, 1.37, 1.30, .02, 1.35, 2, 2), (-2.45, 1.39, 1.10, .34, 1.36, 2, 2), (-3.0, 1.43, .98, .52, 1.40, 2, 2.2), (-3.8, 1.50, 1.02, .52, 1.47, 2, 2.2), (-4.5, 1.58, 1.24, .36, 1.55, 2, 2), (-4.95, 1.63, 1.54, .02, 1.60, 2, 2)]); p.fuselage(H2, chart='h2s', gap=.25, nq=22, cap=False)
    # --- her turrets
    c = A([0, 2.72, 10.02]); p.turret('nose', c, 0, .95, dict(y=.02, z=-.31, scale=.80, pose='gunner')); p.dome('nose', c, [(.50, -.03), (.515, .16), (.51, .42), (.47, .60), (.36, .72), (.18, .775), (0, .785)], bars=(.34, -.34, .95, -.95, 1.6, -1.6, 2.3, -2.3, PI), rings=(.0, .42, .60), r=.011)
    for x in (-.24, .24): p.w(tube([(x, 2.72+.30, 10.44), (x, 3.02, 11.08)], [.017, .012], 10), 'metal', 'gun_nose', 50, 7); p.w(tube([(x, 3.02, 10.44), (x, 3.02, 10.74)], .024, 10), 'metal', 'gun_nose', 50, 7); p.w(box((x, 3.02, 10.20), (.075, .10, .52)), 'gunmetal', 'gun_nose', tag=7)
    c = A([0, 3.86, -2.63]); p.turret('dorsal', c, PI, .95, dict(y=-.55, z=-.07, scale=.86, pose='gunner')); p.dome('dorsal', c, [(.52, -.02), (.545, .14), (.53, .34), (.46, .50), (.32, .60), (.15, .635), (0, .64)], bars=(.5, -.5, 1.3, -1.3, 2.2, -2.2, PI), rings=(.10, .44), r=.011)
    p.w(lathe([(1.06, -.16), (.86, -.05), (.66, .05), (.565, .07), (.555, .02)], (0, 0, 0), 'y', 40 if p.hi else 12)*[.62, 1, 1.0]+c if False else lathe([(.72, -.20), (.68, -.06), (.60, .05), (.555, .055), (.55, .0)], c, 'y', 40 if p.hi else 12), 'upper', 'body', 60)
    for x in (-.17, .17): p.w(tube([(x, 4.12, -3.10), (x, 4.12, -3.78)], [.017, .012], 10), 'metal', 'gun_dorsal', 50, 7); p.w(tube([(x, 4.12, -3.10), (x, 4.12, -3.45)], .024, 10), 'metal', 'gun_dorsal', 50, 7); p.w(box((x, 4.12, -2.90), (.075, .10, .52)), 'gunmetal', 'gun_dorsal', tag=7)
    c = A([0, 2.55, -9.50]); p.turret('tail', c, PI, 1.0, dict(y=.46, z=-.15, scale=.72, pose='gunner')); p.dome('tail', c, [(.52, .0), (.555, .10), (.56, .62), (.54, .94), (.45, 1.12), (.28, 1.21), (0, 1.235)], bars=[PI+q for q in (.0, .38, -.38, .85, -.85, 1.35, -1.35)], rings=(.06, .60, .98), r=.012)
    # the forward half of it is metal, with the doors he fell out by
    T = lathe([(.525, .0), (.562, .10), (.567, .62), (.547, .94), (.455, 1.128), (.283, 1.218), (0, 1.243)], (0, 0, 0), 'y', 36 if p.hi else 12)+c; f = T.mean(1)[:, 2] > c[2]+.12; p.w(T[f], 'gunmetal' if False else 'lower', 'gun_tail', 60)
    for x in (-.38, -.27, .27, .38): y = 2.95+.09*(abs(x) > .3); p.w(tube([(x, y, -9.86), (x, y, -10.62)], [.016, .011], 10), 'metal', 'gun_tail', 50, 7); p.w(tube([(x, y, -9.86), (x, y, -10.28)], .023, 10), 'metal', 'gun_tail', 50, 7); p.w(box((x, y, -9.66), (.065, .09, .48)), 'gunmetal', 'gun_tail', tag=7)
    p.w(lathe([(.50, .02), (.52, -.05), (.47, -.10)], (0, 2.55, -9.50), 'y', 32 if p.hi else 10), 'lower', 'tail')
    # her load: fourteen five-hundreds on their carriers
    r = [(sx*.42, 1.42, z) for z in (7.2, 5.85, 2.05, .70, -.55) for sx in (1, -1)]+[(0, 1.44, 7.2), (0, 1.44, .70), (.42, 1.42, 3.95), (-.42, 1.42, 3.95)]
    p.meta.update(place=(-.62, -.25), span=31.09, length=21.18, mid=0, tip=(15.4, 3.75, 2.8), cuts=dict(root=ROOT, clip=CLIP, tail=-4.62, y=2.5, z=2.6, ty=2.8), nose=(0, 2.1, 10.97), exhaust=[], eye=(.34, 3.55, 7.35), rack=r, bomb=dict(len=1.16, r=.18))
BLUE, RRED, YEL = hx(0x25304a), hx(0x7a2c2a), hx(0xc79a2c); CODE = [sk.text_mask(t, squeeze=.86) for t in ('LS', 'K')]; SER = sk.text_mask('ND 758', squeeze=.8)
class Paint(sk.Paint):
    UP, LOW = hx(0x5b4d39), hx(0x1e1f21); GREEN = hx(0x3a4231); BLADE = hx(0x1a1a1c); TIP = hx(0xc89a28); SPIN = hx(0x1e1f21); SW = dict(frame=hx(0x3a4231), gunmetal=hx(0x2a2c2e), pane=hx(0x33444c), bay=hx(0x6b7a5a))
    frames = (10.56, 9.55, 8.78, 7.86, 6.5, 4.87, 3.4, 2.0, .6, -1.30, -3.57, -4.62, -5.9, -6.75, -7.9, -8.88); stringers = ((-1.05, -6.6, 9.5), (-.42, -8.6, 10.4), (.30, -8.6, 10.4), (1.0, -8.6, 10.4), (1.62, -8.6, 8)); belts = (9.1, 8.3, 7.2, 5.9, 5.4, 4.2, 2.7, 1.3, -.2, -.75, -2, -2.7, -4.1, -5.3, -6.3, -7.3, -8.4)
    boxes = ((-5.55, -4.82, -.1, 1.1), (9.0, 9.4, .5, .9), (-.9, -.5, .55, .8))
    def line_y(s, z): return np.full(np.shape(z), 3.36)
    def on_fus(s, k):
        u = k.y > s.line_y(k.z)+.004; c = k.c.copy(); s.camo(k, s.GREEN, 3.1, 7, .02); k.c = np.where(u[:, None], k.c, c); s.fuselage(k); g = 1 if not k.right else -1
        sk.rings(k, k.t-2.95*g, k.y-2.56, [(.685, YEL), (.61, BLUE), (.305, sk.WHITE), (.245, RRED)]); [k.mix(RRED, sk.stamp(m, k.t-q*g, k.y, h, 0, 2.60)) for m, q, h in (((CODE[0], 1.15 if not k.right else 4.55, .92)), ((CODE[1], 4.55 if not k.right else 1.35, .92)))]
        k.mix(RRED, sk.stamp(SER, k.t-6.05*g, k.y, .20, 0, 2.62)); s.soot(k, 4.6, 2.75, .1, 1.5, amount=.25); k.line(np.maximum(np.abs(k.z-3.5)-4.74, k.y-1.74), k.y < 1.8)
        d = np.maximum(np.abs(k.z+5.18)-.37, np.abs(k.y-2.72)-.62); k.line(d, k.right*1 if np.ndim(k.right) else True)
    def nacs(s, k, z, y, x):
        k.c[:] = s.LOW; c = k.c.copy(); s.c0 = 0; k.mix(s.UP, k.edge(y+.30-k.y, .012)); q = k.c.copy(); s.camo(k, s.GREEN, 3.1, 7, .02); k.c = np.where((k.y > y+.30)[:, None], k.c, c); [k.seam(k.z-a, k.v) for a in (z-.62, z-1.95, z-3.0, z-4.3)]; [k.line(k.v-v, k.z > z-1.95) for v in (-.62, 0, .55)]; k.box(k.z, k.v, z-1.7, z-1.1, .15, .45); s.soot(k, z-1.0, y+.28, .10, 3.2, .03, .05, amount=1.25); s.soot(k, z-.6, y-.60, .10, 3, amount=.4)
    def on_nac(s, k): s.nacs(k, IZ, IY, IX)
    def on_nacO(s, k): s.nacs(k, OZ, OY, OX)
    def on_h2s(s, k): k.c[:] = s.LOW*1.12; k.seam(k.z+3.0, k.v); k.seam(k.z+4.0, k.v)
    def on_wingU(s, k):
        s.camo(k, s.GREEN, 3.1, 7, .02); s.surf(k, W, True, ribs=np.arange(1.2, 15, .44), ail=(9.1, 14.6, AIL), flap=(.9, 9.0, FLAP)); s.tread(k, .8, 1.35, 1.0, 4.4); sk.rings(k, k.x-11.75, k.z-2.62, [(1.05, BLUE), (.42, RRED)])
        for x in (IX, OX): k.streak += np.exp(-((np.abs(k.x-x)-.40)/.16)**2)*np.clip((4.6-k.z)/.8, 0, 1)*.75
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(1.2, 15, .44), ail=(9.1, 14.6, AIL), flap=(.9, 9.0, FLAP)); [k.box(k.x, k.z, a, a+.5, 3.0, 3.7) for a in (5.2, 6.2, 9.4)]
    def on_stabU(s, k): s.camo(k, s.GREEN, 3.1, 7, .02); s.stab(k, S, True, [(0, -7.85), (6, -7.85)])
    def on_stabL(s, k): s.stab(k, S, False, [(0, -7.85), (6, -7.85)])
    def on_endfin(s, k):
        s.camo(k, s.GREEN, 3.1, 7, .02); s.fin(k, F, [(1.4, -7.35), (2.6, -7.35), (2.61, -7.73), (5.5, -7.73)]); g = 1 if not k.right else -1; u = k.t+0; e = lambda a, b, c: k.mix(c, k.edge(np.maximum(np.abs(-k.z-(a+b)/2)-(b-a)/2, np.abs(k.y-3.98)-.31)))
        e(6.98, 7.20, RRED); e(7.20, 7.32, sk.WHITE); e(7.32, 7.56, BLUE)
    def on_endfinI(s, k): s.camo(k, s.GREEN, 3.1, 7, .02); s.fin(k, F, [(1.4, -7.35), (2.6, -7.35), (2.61, -7.73), (5.5, -7.73)])

# ---- what a man walks through ----
import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off photographs of the Lancasters that fly and of R5868 and S for Sugar: the bomb aimer on his chest in
    the nose, the pilot alone to port with the engineer beside him, navigator and wireless operator at their benches,
    the two spars to climb over, the long bay floor, the mid-upper's sling and the tail gunner's doors."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = cb.FINE; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x66775a); FLOOR = hx(0x75603f); WALL = hx(0x5f7053); frames = tuple(np.arange(-8.4, 10.3, .52)); stringers = (-1.5, -1.1, -.7, -.3, .1, .5, .9, 1.3); wear = 1.; SW = dict(seat=hx(0x4a5540), rack=hx(0x5f7053), armour=hx(0x444c3a))
        def zone(s, k): k.mix(hx(0x383e36), k.edge(np.maximum(6.35-k.z, 2.45-k.y), .02)*(k.chart != 'floor'))       # black about the pilot, so nothing shone in his glass
    @staticmethod
    def build(p):
        p.meta['place'] = (-.62, -.25); B = BODY; windows(p); FL, NF, PF = 1.80, 1.56, 2.30; SIDE = lambda y: (lambda z: float(B.side(z, y))-.06); low = lambda z: FL-.02 if -1.2 < z < 8.2 else -9.
        aft = [(-8.75, 2.17), (-6.7, 1.98), (-4.6, 1.76), (-1.34, 1.42)]; AF = table(aft)
        p.lining(B, -8.82, 9.52, nq=60); p.frames(B, [z for z in np.arange(-8.6, 9.5, .52) if abs(z-8.60) > .1], .060, .026, low=low); p.stringers(B, (.72, .90, 1.08, 1.26, 1.44), -8.7, 9.4, low=low); p.stringers(B, (.2, .38, .55), -8.7, 5.1)
        p.lining(B, 9.585, 10.5, nq=40); p.frames(B, (9.85, 10.3), .05, .024)
        # --- the bomb aimer, on his chest under the front gunner
        p.floor(8.55, 10.46, [(8.55, NF), (9.6, NF), (10.46, 1.72)], SIDE(1.70)); p.w(box((0, NF+.05, 9.35), (.52, .10, 1.25), .3), 'cushion', 'in'); p.w(box((0, NF+.17, 9.98), (.40, .14, .22), .3), 'cushion', 'in'); p.sit((0, NF+.20, 9.12), 0, 'prone', .92, 'bomb aimer')
        def sight(): p.w(tube([(0, 0, 0), (0, .30, 0)], .035, 12), 'black', 'in'); p.w(box((0, .34, .02), (.22, .12, .20), .1), 'black', 'in'); p.w(box((0, .44, .08), (.13, .004, .16)), 'pane', 'in', tag=7); p.w(tube([(-.11, .34, .02), (-.20, .34, .02)], .05, 14), 'black', 'in'); p.knob((.12, .34, .02), .02, .03, (1, 0, 0))
        p.lay(sight, (0, NF+.18, 10.42)); p.lay(lambda: p.panel(.30, .42, [(-.07, .13, .040, 'speed'), (.07, .13, .040, 'alt'), (0, .02, .036, 'clock')], toggles=[(x, y) for x in np.linspace(-.10, .10, 6) for y in (-.08, -.14)]), (-.56, 2.10, 9.84), PI/2+.35); p.lay(lambda: p.box_(.26, .34, .16, knobs=4), (-.52, NF, 9.35), PI/2); p.lay(p.pack, (.50, NF, 8.95), -PI/2)
        for sx in (1, -1): p.lay(lambda: p.ammo(.20, .42, .36, 'black'), (sx*.52, 2.16, 9.62)); p.chute([(sx*.52, 2.58, 9.62), (sx*.46, 2.80, 9.72), (sx*.32, 2.98, 9.98)], .06, .018)
        p.w(lathe([(.50, .02), (.545, .02), (.545, -.04), (.50, -.04), (.50, .02)], (0, 2.70, 10.02), 'y', 36), 'metal', 'in', 40, 7); p.lay(lambda: p.stool(.10, False, r=.17), (0, 2.58, 9.86))
        p.bulkhead(B, 8.60, (.40, NF-.02, 2.86), stiff=(.55, .72)); [p.w(box((-.36, y, 8.49), (.50, .022, .15)), 'seat', 'in') for y in (1.66,)]
        # --- the pilot on his platform to port, the engineer standing by the coaming to starboard
        p.floor(-1.28, 8.52, FL, SIDE(FL+.02)); X = .36
        p.w(box((X+.02, PF-.02, 7.40), (.78, .03, 1.75), .1), 'seat', 'in'); p.w(facing(sheet([[(X-.37, FL, z), (X-.37, PF-.02, z)] for z in (6.53, 8.27)]), (-1, 0, 0)), 'rib', 'in'); p.w(facing(sheet([[(x, FL, 6.53), (x, PF-.02, 6.53)] for x in (X-.37, X+.40)]), (0, 0, -1)), 'rib', 'in')
        p.lay(lambda: p.pilotseat(h=.44), (X, PF, 7.18)); p.lay(lambda: p.yoke(.78, .05, .17, open=.45), (X, PF, 7.80)); p.lay(p.pedals, (X, PF, 8.16), 0, .15); p.sit((X, PF+.54, 7.16), 0, 'pilot', .96, 'pilot')
        six = [(-.12, .06, .046, 'speed'), (0, .06, .046, 'horizon'), (.12, .06, .046, 'climb'), (-.12, -.06, .046, 'alt'), (0, -.06, .046, 'gyro'), (.12, -.06, .046, 'turn')]
        p.lay(lambda: p.panel(1.34, .40, [(-X+x, y, r, k) for x, y, r, k in six]+[(-X-.24, .07, .036, 'compass'), (-X-.24, -.05, .036, 'flap')]+[(.02+.105*i, .085, .040, 'mani') for i in range(4)]+[(.02+.105*i, -.02, .040, 'tach') for i in range(4)]+[(.50, .08, .034, 'temp'), (.50, -.02, .034, 'press')], toggles=[(x, -.14) for x in np.linspace(-.05, .5, 12)], knobs=[(.05+.1*i, -.10, .013) for i in range(4)], chop=.10), (0, 3.12, 8.42), PI, .10)
        p.w(facing(sheet([[(x, 3.345-.10*(x/.7)**2, 8.42), (x, 3.355-.10*(x/.7)**2, 8.24)] for x in np.linspace(-.68, .68, 13)]), (0, 1, 0)), 'leatherette', 'in'); p.w(facing(sheet([[(x, 3.340-.10*(x/.7)**2, 8.42), (x, 3.350-.10*(x/.7)**2, 8.24)] for x in np.linspace(-.68, .68, 13)]), (0, -1, 0)), 'leatherette', 'in')
        p.lay(lambda: p.quadrant(.26, .30, .34, [(-.09, 'black'), (-.05, 'black'), (-.01, 'black'), (.03, 'black'), (.07, 'yellow'), (.10, 'yellow')], top=(), wheel=False), (-.11, 2.66, 8.20)); p.w(box((-.11, 2.40, 8.26), (.22, .55, .16)), 'panel', 'in')
        p.lay(lambda: p.panel(.52, .62, [(-.17+.115*i, .22, .042, 'temp') for i in range(4)]+[(-.17+.115*i, .10, .042, 'press') for i in range(4)]+[(-.12, -.06, .052, 'suck'), (.02, -.06, .052, 'oxy'), (.16, -.06, .052, 'amps')], toggles=[(x, -.17) for x in np.linspace(-.18, .18, 9)], knobs=[(x, -.25, .018) for x in (-.18, -.06, .06, .18)]), (-.765, 2.92, 7.25), PI/2, .03)
        p.lay(lambda: p.stool(.52, True), (-.42, FL, 7.10)); p.sit((-.37, FL+.60, 7.06), -.35, 'seated', .96, 'flight engineer'); p.hose((X+.38, 3.0, 7.4), (X+.10, 3.1, 7.2), .12); p.lay(lambda: p.panel(.34, .20, [(-.09, 0, .040, 'oxy')], knobs=[(.05, .03), (.11, .03)], toggles=[(x, -.05) for x in (.03, .07, .11)]), (.80, 2.95, 7.55), -PI/2, .1); p.lay(p.extinguisher, (-.66, FL, 7.95), PI/2)
        # --- navigator and wireless operator at their benches to port, sitting with their faces to her side
        p.lay(lambda: p.table(1.45, .55, .76, lamp=True), (.52, FL, 5.45), -PI/2+PI*0); p.lay(lambda: p.stool(.46), (.08, FL, 5.55), PI/2); p.sit((.06, FL+.54, 5.55), PI/2, 'seated', .95, 'navigator')
        p.lay(lambda: p.radio(.42, .30, .26, 'scope'), (.60, FL+1.06, 5.95), -PI/2); p.w(box((.64, FL+1.05, 5.45), (.30, .02, 1.45)), 'seat', 'in'); p.lay(lambda: p.radio(.40, .26, .24, 'scope'), (.61, FL+1.06, 5.45), -PI/2); p.lay(lambda: p.panel(.34, .24, [(-.09, .02, .046, 'alt'), (.06, .02, .046, 'speed')], toggles=[(x, -.08) for x in (-.1, -.05, 0, .05)]), (.72, FL+1.24, 4.95), -PI/2, .15)
        p.lay(lambda: p.table(.70, .50, .76, chart=False, lamp=True), (.52, FL, 4.18), PI); p.lay(lambda: p.radio(.46, .34, .30, 'xmit'), (.52, FL+.78, 4.30), PI); p.lay(lambda: p.radio(.42, .24, .26, 'recv'), (.52, FL+1.14, 4.32), PI); p.lay(lambda: p.stool(.44), (.50, FL, 3.74+.0)); p.sit((.50, FL+.52, 3.74), 0, 'seated', .94, 'wireless operator'); p.w(tube([(.30, FL+.78, 4.02), (.30, FL+.80, 4.02)], .022, 10), 'black', 'in')
        for y in (FL+.10, FL+.62, FL+1.10): p.w(box((-.62, y, 5.2), (.36, .02, 1.5)), 'seat', 'in')
        for y, z, k in ((FL+.12, 5.62, 'xmit'), (FL+.12, 4.90, 'box'), (FL+.64, 5.60, 'box'), (FL+.64, 4.95, 'recv')): p.lay(lambda: p.radio(.52, .32, .28, k), (-.60, y, z), PI/2)
        [p.lay(lambda: p.bottle(.52, .07), (-.72, FL+1.05, z), PI/2) for z in (5.7, 5.05)]; p.lay(p.lampbox, (.1, 3.76, 4.9)); p.w(box((0, 3.05, 6.32), (.02, .9, .02)), 'metal', 'in') if False else 0
        # the armour plate door behind them
        p.bulkhead(B, 3.16, (.34, FL, 3.45), stiff=(.5, .7), chart='bulk')
        # --- the spars
        def spar(z, h, w):
            p.w(box((0, FL+h/2, z), (1.66, h, w), .06), 'rib', 'in'); [p.w(box((0, FL+y, z+dz), (1.68, .05, .02)), 'metal', 'in') for y in (.05, h-.05) for dz in (w/2+.006, -w/2-.006)]
            for x in np.arange(-.7, .71, .2): [p.w(tube([(x, FL+y, z+dz), (x, FL+y, z+dz*1.06)], .010, 6), 'metal', 'in') for y in (.05, h-.05) for dz in (w/2, -w/2)]
        spar(2.86, .72, .22); p.w(box((0, FL+.73, 2.86), (.60, .02, .24), .1), 'leatherette', 'in'); spar(1.18, .42, .16)
        p.w(box((.50, FL+.36, 2.02), (.58, .10, 1.30), .2), 'cushion', 'in'); p.w(box((.50, FL+.28, 2.02), (.60, .05, 1.34)), 'seat', 'in'); [p.w(tube([(x, FL, z), (x, FL+.28, z)], .018, 8), 'metal', 'in') for x in (.24, .76) for z in (1.45, 2.6)]        # the rest bed
        [p.lay(lambda: p.bottle(.62, .09), (-.60, FL+.13+.20*i, 2.02), PI/2) for i in range(4)]
        # flares and ammunition along the bay floor
        for sx in (1, -1): p.lay(lambda: p.ammo(.26, .50, .95, 'black'), (sx*.62, FL, .30)); p.chute([(sx*.58, FL+.30, -.15), (sx*.62, FL+.18, -.9), (sx*.60, AF(-2.0)+.25, -2.0), (sx*.44, AF(-5)+.22, -5.), (sx*.34, AF(-8)+.25, -8.0), (sx*.30, 2.6, -8.7)], .07, .02)
        p.lay(lambda: p.radio(.50, .40, .36, 'box'), (-.58, FL, -.75), PI/2); p.lay(p.pack, (.60, FL, -.80), -PI/2)
        p.w(facing(sheet([[(x, FL, -1.27), (x, AF(-1.34)-.02, -1.27)] for x in np.linspace(-.8, .8, 5)]), (0, 0, -1)), 'rib', 'in'); p.w(box((0, 1.61, -1.42), (.46, .022, .20)), 'seat', 'in')
        # --- the mid-upper's sling under his ring, the scanner's cover, then the narrowing way to the tail
        p.floor(-8.78, -1.30, aft, lambda z: float(B.side(z, AF(z)+.03))-.06); t = -2.63
        p.w(lathe([(.51, .02), (.56, .02), (.56, -.06), (.51, -.06), (.51, .02)], (0, 3.76, t), 'y', 36), 'metal', 'in', 40, 7); [p.w(tube([(x, 3.72, t), (x*.62, 3.30, t+.02)], .010, 6), 'strap', 'in') for x in (-.32, .32)]; p.w(box((0, 3.28, t+.02), (.36, .03, .22), .3), 'canvas', 'in'); [p.w(tube([(x, 3.72, t+.35), (x, 2.72, t+.30), (x*.4, 2.55, t+.30)], .014, 8), 'metal', 'in', 60, 7) for x in (-.36, .36)]; p.w(box((0, 2.55, t+.30), (.40, .022, .12)), 'metal', 'in'); [p.lay(lambda: p.ammo(.12, .28, .36, 'black'), (x, 3.30, t-.30)) for x in (-.42, .42)]
        p.w(lathe([(0, .30), (.30, .28), (.40, .16), (.42, 0)], (0, 0, 0), 'y', 28)*[1, 1, 1.2]+[-.24, AF(-3.6), -3.55], 'grey', 'in', 60) if False else p.lay(lambda: p.box_(.44, .36, .60, 'grey', 3), (-.42, AF(-3.5), -3.55), PI/2)
        p.lay(lambda: p.stool(.40, False, r=.17, cush='black'), (-.34, AF(-5.9), -5.95)); p.lay(p.extinguisher, (.50, AF(-4.2), -4.2), -PI/2); p.lay(p.pack, (.44, AF(-6.3), -6.3), -PI/2); [p.lay(lambda: p.bottle(.5, .07), (.60, AF(-3.6)+.7+.17*i, -3.6), PI/2) for i in range(2)]
        p.bulkhead(B, -6.55, (.29, 1.97, 3.42), stiff=(.38,)); p.bulkhead(B, -8.80, (.28, 2.16, 3.40), stiff=(.36,))
        p.w(box((0, 2.35, -7.35), (.40, .34, .22), .1), 'rib', 'in') if False else 0
        for q in (.60, .64, .68, .72): p.along(B, q, -8.6, 8.3, .0035, 'metal', .09, clips=0, one=1)
        for q, r, sw in ((.26, .016, 'wire'), (.30, .012, 'wire'), (.34, .010, 'yellow'), (1.02, .015, 'metal'), (1.06, .010, 'metal')): p.along(B, q, -6.4, 3.0, r, sw, .095)
        for q, r, sw in ((1.02, .015, 'metal'), (1.06, .010, 'wire')): p.along(B, q, 3.3, 6.3, r, sw, .095, one=-1)
        [p.lay(p.lampbox, (0, 3.76, z)) for z in (1.9, -.6, -4.4)]
        c = lambda z: float(B.top(z))-.12
        p.ways(floor=[(-8.6, 2.16), (-6.7, 1.98), (-4.6, 1.76), (-1.45, 1.43), (-1.05, FL), (8.30, FL), (8.62, NF), (9.0, NF+.02)],
            half=[(-8.6, .24), (-6.8, .30), (-6.4, .34), (-3.2, .52), (-1.5, .55), (-1.1, .55), (3.0, .60), (3.4, .60), (6.3, .55), (8.3, .55), (8.55, .36), (9.0, .32)],
            ceil=[(-8.6, c(-8.6)), (-6.7, c(-6.7)), (-1.3, c(-1.3)), (5.0, c(5.)), (5.6, 3.85), (6.5, 4.0), (8.0, 4.02), (8.4, 3.0), (8.62, 2.84), (9.0, 2.80)],
            start=(-.32, FL, 5.9), walls=[(-6.55, .29), (3.16, .34), (8.60, .40)], things=[(.38, 7.25, .16), (.36, 7.9, .30), (-.42, 7.08, .15), (.60, 5.5, .32), (.55, 4.1, .34), (.50, 3.72, .22), (-.66, 5.2, .22), (.62, .3, .16), (-.62, .3, .16), (0, t, .22)], humps=[(2.86, .74, .24), (1.18, .43, .18)])
