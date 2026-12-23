"""Kamov Ka-27PL: two three-bladed rotors turning against each other on one mast, no tail airscrew,
four legs, a search set's bulge for a chin and a bay for her weapons in her belly. Off the published
three-view and photographs."""
from jets import *
import skin as sk
from skin import hx, WHITE
PLANE = Jet
BODY = Shell([huts(5.13, 1.40, .03, 1.385, .08, 1.33, 1.25), huts(5.00, 1.76, .36, 1.66, .56, 1.33, .99), huts(4.70, 2.10, .56, 1.96, .81, 1.36, .80), huts(4.25, 2.41, .66, 2.26, .92, 1.38, .72), huts(3.85, 2.53, .68, 2.42, .96, 1.40, .68), huts(3.32, 2.59, .72, 2.48, .98, 1.40, .65), huts(3.20, 3.08, .84, 2.49, .98, 1.40, .65), huts(2.50, 3.24, .92, 2.50, .98, 1.40, .64),
 huts(-1.50, 3.22, .90, 2.50, .96, 1.40, .64), huts(-2.30, 3.08, .74, 2.50, .86, 1.48, .74), huts(-2.85, 2.64, .46, 2.46, .68, 1.62, 1.02), huts(-4.00, 2.50, .28, 2.40, .40, 1.95, 1.40), huts(-5.20, 2.42, .15, 2.35, .22, 2.02, 1.68), huts(-5.75, 2.32, .05, 2.27, .07, 2.14, 1.98)], wide=4, dens=[.9, .8, .8, .9, 1, 1, .8, .7])
S = Surf([(0, -4.42), (1.86, -4.42)], [(0, -5.68), (1.86, -5.62)], [(0, 2.22), (1.86, 2.22)], .13, .0, 1.86, None, None, 0, 0, 0)
FX, FY, CANT = 1.88, 2.2, .06
F = Fin([(1.24, -4.70), (1.5, -4.38), (2.9, -4.26), (3.26, -4.50)], [(1.24, -5.72), (1.5, -5.92), (3.0, -6.08), (3.26, -5.95)], 1.24, 3.26, None, .10, 0); F.s.extra = (1.5, 2.9, 3.0)
UP_, DN = (0, 5.38, 1.06), (0, 3.86, 1.06)
INFO = dict(R=1, hoodc=.85, crew=[(4.0, 2.0)], cant=dict(fin=(FX, FY, CANT))); OWN = dict(fus=(2, -.2, 3.1), fin=(2, -5.6, -4.6), finI=(2, -5.6, -4.6)); FINE = dict(fus=1.15)
BAY = [(0, 1.75), (.46, 1.75), (.46, -1.35), (0, -1.35)]
def build(p):
    T = p.w; k = 10 if p.hi else 5; p.fuselage(BODY, tail=-2.9, gap=.42, nq=32); p.shut(BODY, BODY.lo, sw='upper'); p.hoodc = .85
    p.slab(S); p.canted(lambda: p.fin(F, both=True), FX, FY, CANT); p.h(tube([(.30, 1.75, -5.0), (1.72, 2.12, -5.0)], .035, 8), 'upper', 'tail')
    for nm, c, d, ph in (('rotor', UP_, 1, 0), ('rotorL', DN, -1, PI/3)): p.rotor(nm, c, (0, 1, 0), 7.95, 3, .48, 1.55, .22, d, hub=(.40, .20), coll=.10, cuff=.075, phase=ph, tipw=.35, droop=.08, flat=.115)
    p.mastpole((0, 3.10, 1.06), (0, 5.30, 1.06), .125, swash=(.36, .36)); T(tube([(0, 4.35, 1.06), (0, 4.35, 1.06), (0, 4.62, 1.06), (0, 4.62, 1.06)], [.12, .30, .30, .12], 18 if p.hi else 7), 'hub', 'body', 45, 7); [T(tube([(.27*math.sin(t), y0, 1.06+.27*math.cos(t)), (.27*math.sin(t+.3), y1, 1.06+.27*math.cos(t+.3))], .020, 6), 'metal', tag=7) for y0, y1 in ((3.95, 4.38), (4.60, 5.22)) for t in (0, 2.1, 4.2)] if p.hi else 0
    # her engines' mouths, a bullet in each, and their pipes out of her sides
    for z in (3.36,):
        c = A([.47, 2.86, z]); R = [(c[0]+.285*math.sin(t), c[1]+.265*math.cos(t), z) for t in np.linspace(0, 2*PI, 21 if p.hi else 9)]; o = lambda m: (m-c)*[1, 1, 0]+[0, 0, .1]; g = lambda e, zz: A([(c[0]+(x-c[0])*e, c[1]+(y-c[1])*e, zz) for x, y, _ in R]); p.h(facing(sheet(A([g(1.12, 3.05), g(1.10, z-.04), g(1.03, z)])), o), 'cowl'); p.h(facing(sheet(A([g(1.03, z), g(.94, z-.03), g(.86, z-.40)])), lambda m: -(m-c)*[1, 1, 0]+[0, 0, .1]), 'duct'); p.h(facing(fan(c-[0, 0, .4], g(.86, z-.40)), (0, 0, 1)), None, tag=22); p.h(lathe([(0, .07), (.07, .04), (.12, -.06), (.13, -.35)], c, 'z', 14), 'metal', tag=7)
    cx = A([1.0, 2.90, 1.62]); q = np.linspace(0, 2*PI, 19 if p.hi else 9); rr = lambda r, x: np.stack([np.full(len(q), x), cx[1]+r*np.cos(q), cx[2]+r*np.sin(q)], -1); p.h(facing(sheet(A([rr(.31, .74), rr(.29, 1.03), rr(.26, 1.05)])), lambda m: (m-cx)*[0, 1, 1]+[.1, 0, 0]), 'nozzle', tag=3); p.h(facing(sheet(A([rr(.26, 1.05), rr(.24, .975)])), lambda m: -(m-cx)*[0, 1, 1]+[.1, 0, 0]), 'nozzle', tag=3); p.h(facing(fan(A([.975, cx[1], cx[2]]), rr(.24, .975)), (1, 0, 0)), None, tag=22)
    for C, h, n in (([(4.82, .045), (4.68, .60), (4.02, .62), (4.08, .045)], 'top', (4, 4)), ([(5.075, .05), (5.05, .40), (4.90, .48), (4.92, .05)], 'top', (3, 3)), ([(4.58, 1.38), (3.60, 1.34), (3.60, 2.18), (4.22, 2.18)], 'side', (5, 4)), ([(4.92, 1.02), (4.60, .96), (4.58, 1.28), (4.84, 1.30)], 'side', (3, 3)), ([(3.08, 1.86), (2.72, 1.86), (2.72, 2.24), (3.08, 2.24)], 'side', (2, 2)), ([(-.40, 1.80), (-.86, 1.80), (-.86, 2.24), (-.40, 2.24)], 'side', (2, 2))): p.pane(BODY, C, h, n=n)
    # her floats' boxes down her sides, corrugated
    p.loft([(2.72, .98, 1.12, .05, .12, 4), (2.62, 1.05, 1.13, .17, .38, 5), (.80, 1.05, 1.13, .17, .38, 5), (.70, .98, 1.12, .05, .12, 4)], 'lower', n=16 if p.hi else 8)
    if p.hi: [p.h(box((1.222, 1.13+dy, 1.71), (.022, .022, 1.74)), 'lower') for dy in (-.26, -.13, 0, .13, .26)]
    # four legs that stay down (on the sea search her forward pair drew up; hers stand)
    c = A([1.76, .32, .10]); p.wheel(c, .32, .11, 'body'); p.h(tube([(1.02, 2.34, .12), (1.18, 1.92, .12), (1.18, 1.92, .12), (1.58, .40, .10)], [.075, .080, .052, .050], k), 'leg'); [p.h(tube([(.90, .84, z), (1.56, .40, .10)], .040, k), 'leg') for z in (.95, -.70)]; p.h(tube([(1.56, .32, .10), (1.74, .32, .10)], .05, k), 'metal', tag=7)
    c = A([.66, .20, 2.92]); p.wheel(c, .20, .07, 'body'); p.h(tube([(.60, .78, 3.0), (.60, .45, 2.98), (.60, .45, 2.98), (.60, .24, 2.92)], [.07, .07, .045, .045], k), 'leg'); p.h(tube([(.52, .20, 2.92), (.68, .20, 2.92)], .03, 6), 'metal', tag=7)
    p.loft([(4.96, 0, .92, .08, .05), (4.78, 0, .80, .50, .26), (4.35, 0, .70, .80, .36), (3.95, 0, .68, .86, .36), (3.55, 0, .70, .74, .30), (3.28, 0, .74, .20, .10)], 'radome', half=False, n=24 if p.hi else 10)
    if p.hi:
        p.hatch('bombbay', BAY, 1.22, y=(.4, .8), ribs=.45, doors=[dict(poly=BAY, at=(.46, .66, .2), axis=(0, 0, 1), open=1.62, kind='door', name='bay')])
        for x in (.22,): p.h(box((x, 1.19, .2), (.10, .06, 2.7)), 'bay'); p.h(tube([(x+.12, 1.2, -1.2), (x+.12, 1.2, 1.6)], .011, 5), 'metal', tag=7)
        T(tube([(-.42, 1.62, 5.02), (-.42, 1.62, 5.75)], [.018, .010], 7), 'metal', tag=7); [T(beam((x, 1.98, 4.80), (x*.8, 2.30, 4.35), (0, 1, 1), .018, .012), 'seal') for x in (.36, -.36)]
        T(tube([(-1.02, 2.40, -.2), (-1.36, 2.46, -.2)], .045, 8), 'metal', tag=7); T(tube([(-1.36, 2.46, -.4), (-1.36, 2.46, .1)], .09, 10), 'metal', tag=7)
        [p.blade_aerial((x, y, z), h, .20, sw=w) for x, y, z, h, w in ((0, float(BODY.top(-1.7)), -1.7, .24, 'upper'), (0, float(BODY.low(-1.9)), -1.9, -.18, 'lower'), (.3, float(BODY.low(-1.6, .3)), -1.6, -.16, 'lower'))]; T(lathe([(0, .10), (.07, .07), (.09, 0)], (0, float(BODY.top(-.6)), -.6), 'y', 12), 'red', tag=2)
        T(tube([(0, 2.46, -3.2), (0, 2.80, -3.3), (0, 2.62, -5.3)], .010, 5), 'metal', tag=7); p.loft([(.6, 0, 3.22, .1, .04), (.2, 0, 3.26, .22, .12), (-.9, 0, 3.24, .22, .10), (-1.3, 0, 3.20, .06, .03)], 'cowl', half=False, n=12)
        for z in (2.2, .5, -.5): p.h(facing(tris([(.985 if z < 9 else 0, 2.66, z), (.985, 2.66, z-.45), (.93, 2.98, z-.45), (.93, 2.98, z)], [(0, 1, 2, 3)]), (1, 0, 0))[:0], 'seal')
        p.h(tube([(1.0, .74, -.95), (1.18, .72, -.95), (1.18, .72, -1.75), (1.0, .74, -1.75)], .025, 6), 'metal', tag=7)
    p.meta.update(span=3.9, stand=[((.32, .10), .32), ((.20, 2.92), .20)], mid=0, tip=(1.0, 2, 1), cuts=dict(root=30, clip=31, tail=-2.9, y=1.5, z=0, ty=2.0, reach=.3), nose=(0, 1.33, 5.13), guns=[], exhaust=[(1.06, 2.9, 1.62), (-1.06, 2.9, 1.62)], eye=(.42, 1.98, 4.10), rotor=dict(at=UP_, R=7.95), bay=(0, .95, .2))
class Paint(sk.Paint):
    UP, LOW = hx(0xb9bfc0), hx(0x5d8aa3); SW = dict(bay=hx(0x8f9c93), doorin=hx(0x8f9c93), leg=hx(0x8d979b), duct=hx(0x3c4145), wheel=hx(0x3f7d4a), rotor=hx(0xa5a9a8), rotortip=hx(0xc0392f), radome=hx(0x4f7a93), nozzle=hx(0x3b3632), cowl=hx(0x3f5f73)); wear = 1.; COWL = hx(0x3f5f73)
    frames = (4.55, 3.5, 2.5, 1.5, .4, -.3, -1.2, -2.1, -2.9, -3.8, -4.8); belts = (4.1, 3.0, 2.0, .9, -.8, -1.7, -2.5, -3.4, -4.3); stringers = ((-.42, -5, 4.8), (.46, -2.5, 3.2)); boxes = ((2.3, 3.2, .62, 1.05), (.1, .9, .62, 1.05), (-1.4, -.5, .62, 1.05), (-2.1, -1.5, -.3, .1), (-3.8, -3.2, -.15, .15))
    def on_fus(s, k):
        k.mix(s.LOW, k.edge(k.y-np.interp(k.z, [-6, -2.5, 0, 3.2, 3.6, 5], [1.0, 1.02, 1.22, 1.30, 1.9, 2.1]), .01)); k.mix(s.COWL, k.edge(2.50-k.y, .008)*k.edge(-2.75-k.z)*k.edge(k.z-3.30)); s.fuselage(k); on = np.abs(k.n[:, 0]) > .25; t = lambda z: k.t-(-z if not k.right else z); m = sk.stamp(NUM, t(2.55), k.y, .36, 0, 2.86)*on; k.mix(hx(0xb5262b), np.clip(sum(sk.stamp(NUM, t(2.55)+a, k.y, .36, 0, 2.86) for a in (-.02, .02))*on, 0, 1)); k.mix(WHITE, m)
        k.box(k.z, k.y, -.98, -.28, .92, 2.36); k.box(k.z, k.y, 1.9, 2.68, 1.58, 2.36); u, v = t(1.35), k.y-1.88; b = np.maximum(np.abs(u)-.30, np.abs(v)-.19); k.mix(hx(0xe6e8e6), k.edge(b)*on); k.mix(hx(0x27489b), k.edge(b)*k.edge(np.abs(np.abs(u)*.633-np.abs(v))*.85-.030)*on); s.soot(k, 1.4, 2.9, .35, 3.4, amount=1.)
    def on_stabU(s, k): k.c[:] = s.UP; s.stab(k, S, True, [(0, -5.18), (4, -5.18)], False, .40)
    def on_stabL(s, k): k.c[:] = s.UP; s.stab(k, S, False, [(0, -5.18), (4, -5.18)], False, .40)
    def on_fin(s, k): k.c[:] = s.UP; s.fin(k, F, [(1.24, -5.42), (3.26, -5.46)], False, .36); sk.redstar(k, (k.z+5.08)*(1 if k.right else -1), k.y-2.25, .42, col=hx(0xb5262b), rim=.12)
    def on_finI(s, k): k.c[:] = s.UP; s.fin(k, F, [(1.24, -5.42), (3.26, -5.46)], False, .36)
NUM = sk.text_mask('29', squeeze=.95)
