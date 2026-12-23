"""Mikoyan MiG-29K: the Fulcrum for ships, a broad wing whose outer half folds, square raked
intakes hung under her strakes, fins on booms outside her engines. Off the published three-view
of her family and photographs of the prototypes in their two blues."""
from jets import *
import skin as sk
from skin import hx, WHITE, fbm
PLANE = Jet; UPY = .92
def Q(z, *P): return (z, [(x, y+UPY) for x, y in P])
def N(z, t, b, w, m): c = lambda a, e: (w*abs(math.sin(a)), m+e*abs(math.cos(a))); return Q(z, (0, t), c(.42, t-m), c(.80, t-m), c(1.2, t-m), (w, m), c(1.2, b-m), c(.85, b-m), c(.44, b-m), (0, b))
BODY = Shell([N(7.66, .785, .765, .010, .775), N(7.45, .905, .70, .105, .79), N(7.1, 1.065, .625, .220, .835), N(6.6, 1.265, .565, .345, .90), N(6.1, 1.425, .54, .420, .97), N(5.6, 1.545, .53, .470, 1.03), N(5.1, 1.645, .54, .505, 1.07),
 Q(4.62, (0, 1.72), (.26, 1.68), (.43, 1.51), (.52, 1.28), (.560, 1.07), (.52, .86), (.40, .66), (.21, .565), (0, .545)),
 Q(3.9, (0, 1.76), (.32, 1.74), (.48, 1.55), (.57, 1.29), (.700, 1.06), (.56, .90), (.42, .70), (.22, .59), (0, .565)),
 Q(3.0, (0, 1.80), (.35, 1.79), (.52, 1.58), (.64, 1.30), (.955, 1.05), (.66, .93), (.45, .75), (.24, .63), (0, .60)),
 Q(1.96, (0, 1.84), (.36, 1.83), (.55, 1.60), (.76, 1.29), (1.245, 1.045), (.80, .92), (.48, .80), (.25, .68), (0, .65)),
 Q(1.90, (0, 2.20), (.25, 2.13), (.50, 1.74), (.77, 1.30), (1.26, 1.045), (.81, .92), (.48, .80), (.25, .68), (0, .65)),
 Q(.9, (0, 2.12), (.27, 2.05), (.55, 1.68), (.95, 1.27), (1.515, 1.04), (.95, .92), (.50, .85), (.26, .73), (0, .70)),
 Q(-.2, (0, 2.01), (.29, 1.93), (.60, 1.58), (1.05, 1.24), (1.70, 1.03), (1.1, .90), (.54, .86), (.28, .78), (0, .75)),
 Q(-1.8, (0, 1.78), (.30, 1.71), (.64, 1.45), (1.10, 1.23), (1.74, 1.02), (1.15, .88), (.58, .84), (.30, .79), (0, .77)),
 Q(-3.4, (0, 1.50), (.31, 1.45), (.66, 1.31), (1.12, 1.21), (1.74, 1.01), (1.15, .86), (.58, .80), (.30, .77), (0, .76)),
 Q(-5.0, (0, 1.22), (.30, 1.20), (.64, 1.17), (1.08, 1.14), (1.70, .98), (1.10, .84), (.56, .76), (.29, .74), (0, .735)),
 Q(-6.1, (0, 1.10), (.28, 1.09), (.55, 1.08), (.98, 1.09), (1.45, .95), (.95, .82), (.52, .74), (.27, .73), (0, .73))], wide=4, hard=(4,), dens=[.8, .8, .9, .9, .9, .9, .8, .8])
def mouth(): return [(.56, .895, 1.30), (.92, .925, 1.31), (1.24, .915, 1.24), (1.31, .84, 1.10), (1.335, .50, .52), (1.30, .16, -.02), (1.18, .045, -.16), (.90, .02, -.20), (.66, .035, -.18), (.55, .14, -.04), (.51, .50, .52), (.51, .82, 1.12)]
cx, cy = .955, .615
def rnd(r, sq=.0): return [(cx+(r+sq*abs(math.sin(2*a)))*math.sin(a), cy+(r+sq*abs(math.sin(2*a)))*math.cos(a)) for a in (-.72, 0, .72, 1.02, PI/2, 2.12, 2.42, PI, -2.42, -2.12, -PI/2, -1.02)]
UPN = lambda R: [(q[0], q[1]+UPY, *q[2:]) for q in R]
NAC = Ring([(.62, UPN(mouth())), (-.55, UPN([(x, y+.004, d*.08) for x, y, d in mouth()])), (-3.0, UPN([(.58, .95), (.95, 1.02), (1.30, .96), (1.375, .86), (1.40, .54), (1.34, .20), (1.21, .085), (.94, .05), (.69, .085), (.555, .20), (.505, .54), (.53, .84)])), (-4.7, UPN(rnd(.500, .03))), (-6.08, UPN(rnd(.475)))], hard=(0, 2, 6, 8), dens=[1, 1, .7, 1, 1, .7, 1, 1, .7, 1, 1, .7])
ROOT, CLIP = 1.55, 3.85
W = Surf([(1.55, .02), (5.42, -3.42), (6.0, -4.30)], [(1.55, -4.42), (6.0, -5.18)], [(1.55, 1.02+UPY), (6.0, .985+UPY)], [(1.55, .052), (6.0, .038)], ROOT, 6.0, CLIP, None, 0, .15, .014, extra=(5.42,))
S = Surf([(1.74, -5.18), (3.72, -7.52), (3.92, -7.95)], [(1.74, -7.55), (3.55, -8.55), (3.92, -8.56)], [(1.7, .97+UPY), (3.95, .90+UPY)], .042, 1.80, 3.90, None, None, 0, 0, 0, extra=(3.55, 3.72))
FX, FY, CANT = 1.70, .98+UPY, .105
F = Fin([(FY, -1.80), (1.22+UPY, -2.75), (1.62+UPY, -4.25), (3.84+UPY, -6.88)], [(FY, -7.05), (3.52+UPY, -7.38), (3.84+UPY, -6.96)], .92+UPY, 3.84+UPY, None, .044, 0); F.s.extra = (1.22+UPY, 1.62+UPY, 3.52+UPY)
FLAP = [(1.74, -3.36), (3.85, -3.92)]; AIL = [(3.85, -3.92), (5.7, -4.42)]; SLAT = [(1.74, -.62), (5.42, -3.72)]
HOOD = [(z, t+UPY, s+UPY, w) for z, t, s, w in ((4.66, 1.725, 1.715, .15), (4.4, 1.87, 1.72, .27), (4.05, 2.06, 1.735, .355), (3.65, 2.22, 1.75, .415), (3.2, 2.305, 1.77, .44), (2.75, 2.305, 1.79, .435), (2.3, 2.26, 1.81, .40), (1.92, 2.205, 1.83, .345))]
EX, EY = cx, cy+UPY
INFO = dict(R=1, hoodc=1.75+UPY, crew=[(3.02, 2.06+UPY)], cant=dict(fin=(FX, FY, CANT))); OWN = dict(nac=(2, -3.9, -2.4), fin=(2, -7.4, -4.4), finI=(2, -7.4, -4.4)); FINE = dict(fus=1.05)
AB = [(0, -.35), (.27, -.35), (.27, -1.95), (0, -1.95)]
def build(p):
    p.fuselage(BODY, tail=-3.9, gap=.48, nq=28); p.shut(BODY, BODY.lo); p.skin(NAC, 'nac', n=26, gap=.60, segz=(-3.9, 'tail')); p.duct(NAC.at(.62, NAC.ts(26 if p.hi else 10)), (cx, cy-.03+UPY, -1.1), .39, lip=.020, fan_n=20)
    p.nozzle((EX, EY, -6.05), .472, .390, 1.22, n=15, saw=.02, seg='tail', deep=.95)
    p.loft([(-5.9, 0, .915+UPY, .46, .18, 3), (-6.4, 0, .905+UPY, .37, .16, 2.8), (-6.8, 0, .90+UPY, .29, .13, 2.6), (-7.02, 0, .90+UPY, .20, .09, 2.4)], 'lower', 'tail', half=False, n=16)
    p.loft([(-2.2, 1.70, .99+UPY, .03, .02, 3), (-3.0, 1.70, .97+UPY, .10, .09, 3), (-4.8, 1.69, .93+UPY, .13, .17, 3), (-6.6, 1.67, .91+UPY, .12, .16, 3), (-7.3, 1.67, .91+UPY, .08, .10, 3), (-7.55, 1.67, .91+UPY, .02, .03, 3)], 'upper', 'tail', n=16)
    p.wing(W, n=10 if p.hi else 4); p.slab(S); p.canted(lambda: p.fin(F, both=True), FX, FY, CANT)
    p.hinges(W, (2.55,), FLAP, lambda x: 'wingInR', 'lower', r=.045, long=.5); p.hinges(W, (4.7,), AIL, lambda x: 'wingOutR', 'lower', r=.04, long=.45); p.lights(W, 5.9)
    p.canopy(HOOD, 4.66, 1.91, frames=[(3.62, .06), (2.62, .04), (1.95, .06)], rails=[(.02, .018, 4.6, 1.92)], aft=None, n=2.1, yc=1.75+UPY)
    B = Ring([(z, UPN(P)) for z, P in ((.75, ((1.22, 1.02), (1.36, 1.03), (1.44, 1.01), (1.38, .94), (1.24, .90))), (.1, ((1.22, 1.03), (1.62, 1.03), (1.76, .96), (1.62, .56), (1.24, .46))), (-1.9, ((1.22, 1.03), (1.68, 1.03), (1.84, .95), (1.70, .52), (1.24, .40))), (-3.1, ((1.22, 1.03), (1.62, 1.03), (1.76, .96), (1.60, .62), (1.24, .52))), (-4.0, ((1.22, 1.02), (1.45, 1.03), (1.54, .98), (1.46, .86), (1.24, .82))))], dens=[.6, .8, 1.4, 1, .6]); p.skin(B, 'bulge', n=14, gap=.7)
    if p.hi:
        p.hatch('mainbay', [(1.37, -.02), (1.76, -.02), (1.76, -2.42), (1.37, -2.42)], .99+UPY, y=(.35+UPY, .97+UPY), only=('bulge', 'nac', 'wingL'), doors=[dict(poly=[(1.37, -.02), (1.76, -.02), (1.76, -2.42), (1.37, -2.42)], at=(1.76, .82+UPY, -1.2), axis=(0, 0, 1), open=1.35)])
        p.hatch('nosebay', [(0, 3.62), (.27, 3.62), (.27, 1.42), (0, 1.42)], 1.16+UPY, y=(.4+UPY, .9+UPY), doors=[dict(poly=[(0, 3.62), (.27, 3.62), (.27, 1.42), (0, 1.42)], at=(.27, .65+UPY, 2.5), axis=(0, -.03, 1), open=1.45)])
        p.hatch('airbrake', AB, lambda x, z: BODY.top(np.asarray(z), np.asarray(x))-.07, up=True, y=(1.4+UPY, 3+UPY), ribs=0, doors=[dict(poly=AB, at=(0, float(BODY.top(-.35)), -.35), axis=(1, 0, 0), open=.95, kind='brake', name='brake', edge='upper')])
        for z in (.10, -.14, -.38, -.62, -.86):      # the gills over her strakes, by which she breathes with her intakes shut
            pt = lambda x, zz, l: (x, float(BODY.top(zz, x))+l, zz); p.h(facing(tris([pt(.80, z+1.0, .004), pt(1.10, z+1.0, .004), pt(1.10, z+.84, .004), pt(.80, z+.84, .004)], [(0, 1, 2, 3)]), (0, 1, 0)), 'seal'); p.h(facing(tris([pt(.80, z+1.0, .004), pt(1.10, z+1.0, .004), pt(1.10, z+.88, .035), pt(.80, z+.88, .035)], [(0, 1, 2, 3)]), (0, 1, 0)), 'upper')
    p.leg((1.56, .98+UPY, -2.02), (1.78, .42, -1.86), .42, .15, -1.60, (1, 0, 0), rk=.090, slide=.50, lx=1.57, link=1, braces=[((1.55, .98+UPY, -1.2), .50, .040)])
    p.noseleg((0, .98+UPY, 1.72), (0, .285, 1.62), .285, .08, -1.50, twin=.165, rk=.085, slide=.50, bar=False, light=(.38, .54), stow=False)
    for x, z0, z1 in ((2.55, -3.0, -1.1), (3.35, -3.5, -1.8)): p.pylon((x, float(W.at(x, (z0+z1)/2, -1))), z0, z1, .24, w=.11, seg='wingInR', rail=1.4)
    for x, z0, z1 in ((4.25, -4.0, -2.6), (5.10, -4.5, -3.3)): p.pylon((x, float(W.at(x, (z0+z1)/2, -1))), z0, z1, .18, w=.10, seg='wingOutR', rail=1.3)
    p.hook((0, .72+UPY, -4.5), (0, .78+UPY, -7.05), r=.036)
    if p.hi:
        p.w(tube([(0, .775+UPY, 7.60), (0, .765+UPY, 7.85), (0, .745+UPY, 8.55)], [.030, .017, .010], 10), 'metal', tag=7); [p.w(tube([(sx*.04, .762+UPY, 8.02), (sx*.09, .762+UPY, 7.90)], .007, 5), 'metal', tag=7) for sx in (1, -1)]
        p.w(tube([(-.13, 1.60+UPY, 4.78), (-.13, 1.755+UPY, 4.78)], [.135, .115], 14), 'upper'); p.ball_turret((-.13, 1.79+UPY, 4.78), .105, sw='upper', eyes=((0, 0, .75),))
        p.h(tube([(.42, 1.10+UPY, 5.75), (.56, 1.07+UPY, 5.75), (.57, 1.07+UPY, 6.10)], [.022, .015, .009], 8), 'metal', tag=7); p.blade_aerial((0, float(BODY.top(.6)), .6), .24, .32); p.blade_aerial((0, .54+UPY, 5.3), -.14, .18, sw='lower')
        p.w(lathe([(0, .015), (.045, .010), (.060, -.05)], (.80, 1.18+UPY, 2.55), 'z', 10), None, tag=22); p.w(tube([(.80, 1.18+UPY, 2.5), (.80, 1.18+UPY, 2.72)], [.075, .05], 10), 'metal', tag=7)      # her gun, in her port strake
        p.canted(lambda: [p.loft([(z, 0, y+UPY, r, r) for z, r in ((-6.55, .012), (-6.65, .05), (-7.45, .055), (-7.62, .03))], 'fintip', 'tail', n=10) for y in (2.95, 3.28)], FX, FY, CANT)
    p.meta.update(span=11.99, stand=[((.42, -1.86), .42), ((.285, 1.62), .285)], mid=0, tip=(5.95, .985+UPY, -4.8), cuts=dict(root=1.80, clip=CLIP, tail=-3.9, y=1.02+UPY, z=-2.2, ty=.95+UPY, reach=.35), nose=(0, .775+UPY, 7.66), guns=[(.80, 1.18+UPY, 2.75)], exhaust=[(EX, EY, -7.27), (-EX, EY, -7.27)], eye=(0, 2.12+UPY, 3.1), fold=dict(at=(CLIP, 1.10+UPY, -3), axis=(0, 0, 1), up=1.62))
class Paint(sk.Paint):
    UP, LOW = hx(0x4f8ed0), hx(0x6ea3d8); SW = dict(bay=hx(0x8f9a86), leg=hx(0xa9b1b3), duct=hx(0x868e92), engine=hx(0x5d5f60), doorin=hx(0x8f9a86), wheel=hx(0x3d7547), nozzle=hx(0x544c46), radome=hx(0x74787a), fintip=hx(0x3b3f42)); wear = .75
    DK = hx(0x1d4b96)
    frames = (6.1, 5.4, 4.66, 3.8, 3.0, 1.95, .8, -.4, -1.9, -3.2, -3.9, -5.0); belts = (5.8, 5.0, 4.2, 3.4, 2.4, 1.3, .2, -1.1, -2.5, -4.4, -5.6); stringers = ((.45, 2, 7), (-.35, -6, 6.4), (-1.0, -6, 1.6)); boxes = ((4.8, 5.5, .02, .32), (3.4, 4.2, .02, .34), (5.55, 6.05, -.1, .22), (-3.0, -2.3, -.7, -.35))
    def wav(s, a, b, k, amp=.22): return amp*np.sin(a*1.35+k)+amp*.45*np.sin(a*3.1+k*2.3)
    def on_fus(s, k):
        ax = np.abs(k.x); e = k.edge(np.interp(k.z, [-7, -2, 1, 3, 5.2, 7], [.55, .62, .42, .30, .10, .0])*1.15+s.wav(k.z, 0, .4, .10)-ax); k.mix(s.DK, (1-k.edge(ax-np.interp(k.z, [-6, 0, 2, 5, 7], [1.32, 1.36, .90, .46, .60])-s.wav(k.z, 0, 1., .08)))*(k.y > .98+UPY)); k.mix(s.DK, k.edge(ax-np.interp(k.z, [-6, 1.9, 2.0, 5.0, 6.2], [.34, .30, .0, .0, .45])-s.wav(k.z, 0, 2.2, .07))*(k.n[:, 1] > .2)); s.fuselage(k)
        k.mix(s.sw['radome'], k.edge(6.1-k.z)); k.seam(k.z-6.1, k.v); k.mix(hx(0x23292e), k.edge(np.maximum(ax-.25, np.abs(k.z-4.95)-.30))*(k.n[:, 1] > .5)*.55); s.soot(k, -4.6, .9+UPY, .4, 2.4, amount=.5)
    def on_nac(s, k):
        k.c[:] = s.LOW; [k.seam(k.z-z, k.v) for z in (0.2, -1.4, -2.8, -3.9, -5.0)]; [k.rivets(k.z-z, k.v, off=0) for z in (-.7, -2.1, -3.4, -4.5, -5.5)]; [k.box(k.z, k.v, a, a+.75, b, b+.32) for a, b in ((-2.4, .3), (-3.8, .3), (-5.0, .2), (-2.5, -.6), (-4.8, -.5))]; k.mix(hx(0x7d776c), k.edge(k.z+5.35)*.85); k.mix(hx(0x15191c), sk.stamp(NUM, k.t-(3.15 if not k.right else -3.15), k.y, .40, 0, .28+UPY)*(k.n[:, 0]*np.sign(k.p[:, 0]) > .3))
    def on_bulge(s, k): k.c[:] = s.LOW; k.seam(k.z+2.5, k.v); k.rivets(k.z+3.1, k.v, off=0)
    def wingp(s, k, up): s.surf(k, W, up, ribs=np.arange(2.0, 5.9, .42), flap=(1.78, 3.85, FLAP), ail=(3.85, 5.7, AIL)); k.line(k.z-table(SLAT)(k.x), k.x > 1.78, .006); k.seam(k.x-3.85, k.z)
    def on_wingU(s, k): m = .5*(W.le(k.x)+W.te(k.x)); k.mix(s.DK, k.edge(np.minimum(np.minimum(W.le(k.x)-k.z-.55-s.wav(k.x, 0, 1.4, .10), k.z-W.te(k.x)-.42), 5.05+s.wav(k.z, 0, .2, .12)-k.x))); s.wingp(k, True); sk.redstar(k, k.x-4.75, k.z+4.05, .42, col=hx(0xc0262c), rim=.12)
    def on_wingL(s, k): s.wingp(k, False); sk.redstar(k, k.x-4.9, k.z+4.2, .38, col=hx(0xc0262c), rim=.12)
    def on_stabU(s, k): k.mix(s.DK, k.edge(np.minimum(S.le(k.x)-k.z-.42, 3.3-k.x))); s.stab(k, S, True, [(0, -99), (5, -99)], False, .45)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -99), (5, -99)], False, .45)
    def fins(s, k):
        k.c[:] = s.DK; s.fin(k, F, [(FY, -6.42), (1.45+UPY, -6.48), (2.72+UPY, -6.82), (2.73+UPY, -9), (9, -9)], False, .45); y = k.y-UPY; k.mix(s.sw['fintip'], k.edge(3.42-y)); k.line(y-3.42)
    def on_fin(s, k): s.fins(k); r = 1 if k.right else -1; sk.redstar(k, (k.z+5.85)*r, k.y-UPY-2.10, .40, col=hx(0xc0262c), rim=.12); k.mix(WHITE, sk.stamp(NM, (k.z+6.5)*r, k.y, .20, 0, 3.05+UPY)*.9)
    def on_finI(s, k): s.fins(k)
NUM, NM = sk.text_mask('941', squeeze=.95), sk.text_mask('29K', squeeze=.95)
