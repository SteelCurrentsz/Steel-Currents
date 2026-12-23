"""Sukhoi Su-25UTG's fighting sister as the Navy's regiment flew her: an engine either side of a
slab of a body, a long shoulder wing with five pylons a side, and pods at its tips that split open
for brakes. Off the published three-view and photographs."""
from jets import *
import skin as sk
from skin import hx, WHITE, fbm
PLANE = Jet
def B_(z, t, b, w, m=None, sq=.80):
    m = (t+b)/2 if m is None else m; u, d = t-m, m-b; return (z, [(0, t), (w*.48, t-u*.06), (w*(sq+.05), t-u*.30), (w*.98, m+u*.35), (w, m), (w*.985, m-d*.45), (w*sq, m-d*.86), (w*.45, b+d*.02), (0, b)])
BODY = Shell([B_(6.86, 2.02, 1.74, .115, 1.88), B_(6.62, 2.11, 1.60, .245, 1.86), B_(6.2, 2.20, 1.47, .345, 1.86), B_(5.6, 2.31, 1.35, .420, 1.87), B_(4.98, 2.42, 1.265, .465, 1.90), B_(4.2, 2.46, 1.19, .490, 1.92), B_(3.0, 2.50, 1.105, .500, 1.94), B_(2.50, 2.52, 1.08, .500, 1.95),
 B_(2.44, 2.94, 1.075, .500, 1.98, .72), B_(1.4, 2.87, 1.02, .490, 1.96, .74), B_(0, 2.765, .985, .475, 1.93, .74), B_(-1.6, 2.62, .985, .455, 1.88, .74), B_(-3.0, 2.48, 1.03, .420, 1.84, .74), B_(-4.2, 2.36, 1.17, .355, 1.82, .74), B_(-5.4, 2.24, 1.36, .285, 1.82, .74), B_(-6.4, 2.13, 1.50, .215, 1.81, .72), B_(-7.0, 2.03, 1.565, .150, 1.80, .70), B_(-7.2, 1.95, 1.62, .085, 1.79, .70)], wide=4, dens=[.9, .9, .9, .9, .9, .9, .9, .9])
mz = lambda P: [(x, y) for x, y in P]
def el(c, y, a, b, n=2.0): return [(c+a*np.sign(math.sin(t))*abs(math.sin(t))**(2/n), y+b*np.sign(math.cos(t))*abs(math.cos(t))**(2/n)) for t in np.arange(12)*PI/6]
NAC = Ring([(2.18, [(x, y, .10*(y-1.83)/.4) for x, y in el(.885, 1.83, .345, .43, 2.2)]), (1.6, el(.875, 1.81, .375, .485, 2.4)), (.6, el(.855, 1.72, .415, .64, 3)), (-.6, el(.845, 1.64, .425, .72, 3.2)), (-1.8, el(.835, 1.57, .420, .70, 3)), (-2.8, el(.845, 1.42, .400, .53, 2.6)), (-3.66, el(.865, 1.30, .335, .36, 2.2))], dens=[1]*12)
ROOT, CLIP = 1.05, 4.20
W = Surf([(1.05, .98), (6.78, -1.12)], [(1.05, -2.30), (4.20, -2.30), (4.22, -2.14), (6.78, -2.14)], [(1.05, 2.27), (6.78, 1.865)], [(1.05, .105), (6.78, .095)], ROOT, 6.78, CLIP, None, 0, .30, .018, extra=(4.22,))
S = Surf([(.16, -4.55), (2.33, -5.48)], [(.16, -6.45), (2.33, -6.18)], [(.16, 1.93), (2.33, 2.04)], .09, .20, 2.33, None, None, 0, 0, 0)
F = Fin([(2.30, -2.75), (2.44, -3.45), (4.56, -5.48)], [(2.30, -6.18), (4.56, -6.06)], 2.15, 4.56, (4.50, -5.8, 7, 6), .085)
FLAP = [(1.22, -1.66), (4.20, -1.66)]; AIL = [(4.22, -1.62), (6.6, -1.72)]
HOOD = [(4.98, 2.435, 2.425, .22), (4.7, 2.60, 2.43, .32), (4.35, 2.80, 2.44, .375), (3.95, 2.985, 2.455, .405), (3.6, 3.055, 2.47, .41), (3.2, 3.045, 2.48, .405), (2.8, 2.99, 2.49, .385), (2.46, 2.94, 2.50, .36)]
PY = (1.96, 2.74, 3.52, 4.30, 5.04)
INFO = dict(R=1, hoodc=2.45, crew=[(3.45, 2.80)]); OWN = dict(fus=(2, 2.2, 6.8), fin=(2, -6.2, -4.0)); FINE = dict(fus=1.05)
def build(p):
    p.fuselage(BODY, tail=-3.7, gap=.46, nq=28); p.shut(BODY, BODY.lo, sw='metal'); p.shut(BODY, BODY.hi, sw='lens', seg='body', d=1); p.skin(NAC, 'nac', n=24, gap=.55); p.duct(NAC.at(2.18, NAC.ts(24 if p.hi else 10)), (.86, 1.76, .55), .34, lip=.030, fan_n=20)
    p.shut(NAC, NAC.lo) if False else None
    c = (.865, 1.30, -3.62); R = NAC.at(NAC.lo, NAC.ts(24 if p.hi else 10)); k = len(R); t = np.arctan2(R[:, 1]-c[1], R[:, 0]-c[0]); ring = lambda r, z: np.stack([c[0]+r*np.cos(t), c[1]+r*np.sin(t), np.full(k, z)], -1); p.h(facing(sheet(A([R, ring(.285, -3.72)])), lambda m: (m-A(c))*[1, 1, 0]+[0, 0, -.1]), 'nozzle', 'body', 30, 3)
    p.nozzle((.865, 1.30, -3.70), .292, .272, .14, n=12, throat=.90, deep=1.0, gapw=.99, seal=.97, saw=.0)
    p.wing(W, n=10 if p.hi else 4); p.slab(S); p.fin(F); p.hinges(W, (1.7, 2.35, 3.15, 3.95), FLAP, lambda x: 'wingInR', 'lower', r=.035, long=.36); p.hinges(W, (5.4, 6.2), AIL, lambda x: 'wingOutR', 'lower', r=.030, long=.3)
    # the pods at her tips: whole before, split in two behind
    px, py, za, zb = 6.985, 1.86, -1.62, -2.70
    p.loft([(-.46, px, py, .04, .03), (-.52, px, py, .13, .10), (-.70, px, py, .185, .135, 2.6), (-1.1, px, py, .195, .145, 3), (za, px, py, .195, .145, 3)], 'upper', 'wingOutR', n=18); p.loft([(za+.01, px, py, .15, .085, 3), (-2.55, px, py, .10, .03, 3)], 'metal', 'wingOutR', n=10)
    for nm, sg in (('U', 1), ('D', -1)):
        n = 11 if p.hi else 4; a = np.linspace(0, PI, n); sec = lambda z, e, hw=.195, hh=.145: np.stack([px+(hw-e)*np.sign(np.cos(a))*np.abs(np.cos(a))**(2/3), py+sg*(.003+(hh-e)*np.sin(a)**(2/3)), np.full(n, z)], -1); seg = 'brake'+nm+'R'
        O = A([sec(za-.012, 0), sec(-2.3, 0), sec(-2.60, .0, .185, .12), sec(zb, 0, .15, .07)]); I = A([sec(za-.012, .014), sec(-2.3, .014), sec(-2.60, .014, .185, .12), sec(zb, .014, .15, .07)]); o = lambda m: m-A([px, py, 0])*[1, 1, 0]-m*[0, 0, 1]
        p.h(facing(sheet(O), o), 'upper', seg, 50); p.h(facing(sheet(I), lambda m: -o(m)), 'red', seg, 50); r = lambda G: np.concatenate([G[0], G[1:, -1], G[-1, ::-1][1:], G[::-1][1:, 0]]); p.h(each(sheet(A([r(O), r(I)])), (0, -sg, .1)), 'red', seg)
        if p.hi: p.h(tube([(px, py+sg*.02, -1.72), (px, py+sg*.085, -2.35)], .018, 6), 'chrome', seg, tag=7)
        p.move(seg, pair=True, kind='brake', at=(px, py+sg*.135, za-.012), axis=(1, 0, 0), open=.96*sg, seg='wingOutR', body=True)
    p.canopy(HOOD, 4.98, 2.45, frames=[(3.92, .085), (3.0, .05), (2.50, .07)], rails=[(.03, .022, 4.9, 2.46), (.52, .030, 4.95, 3.96)], aft=None, n=2.6, yc=2.45)
    if p.hi:
        p.hatch('mainbay', [(.50, 1.62), (1.12, 1.62), (1.12, -.62), (.50, -.62)], 1.62, y=(.7, 1.45), only=('nac', 'fus'), doors=[dict(poly=[(.82, 1.62), (1.12, 1.62), (1.12, -.62), (.82, -.62)], at=(1.12, 1.12, .5), axis=(0, -.06, 1), open=1.25), dict(poly=[(.50, 1.62), (.82, 1.62), (.82, -.62), (.50, -.62)], at=(.50, 1.02, .5), axis=(0, -.06, 1), open=-1.35)])
        p.hatch('nosebay', [(0, 3.62), (.24, 3.62), (.24, 1.45), (0, 1.45)], 1.55, y=(.9, 1.4), doors=[dict(poly=[(0, 3.62), (.24, 3.62), (.24, 1.45), (0, 1.45)], at=(.24, 1.08, 2.5), axis=(0, .06, 1), open=1.45)])
    p.leg((.86, 1.50, -.20), (1.24, .42, -.36), .42, .16, -1.72, (1, 0, .0), rk=.085, slide=.50, lx=1.02, link=1, braces=[((.80, 1.46, .55), .52, .038)])
    p.noseleg((0, 1.42, 3.32), (0, .30, 3.02), .30, .10, 1.95, rk=.070, slide=.46, light=(.34, .46), stow=False)
    for x in PY:
        zz = float(W.le(x)); sg = 'wingInR' if x < CLIP else 'wingOutR'; y = float(W.at(x, zz-.9, -1)); p.pylon((x, y+.02), zz-1.85, zz+.22, .20, w=.11, seg=sg, drop=.42, rail=1.0)
    p.loft([(-6.05, 0, 2.16, .03, .03), (-6.3, 0, 2.15, .085, .085), (-7.35, 0, 2.10, .085, .085), (-7.62, 0, 2.09, .06, .06)], 'lower', 'tail', half=False, n=12)
    if p.hi:
        for x, y, L in ((-.27, 2.10, 1.10), (.27, 2.10, .80)):
            p.w(tube([(x, y-.06, 6.10), (x, y+.03, 6.25), (x, y+.035, 6.55), (x, y+.03, 6.55+L*.62), (x, y+.02, 6.55+L)], [.045, .040, .032, .020, .010], 9), 'metal', tag=7); [p.w(box((x+s_*.05, y+.03, 6.55+L*.62), (.09, .004, .07)), 'metal', tag=7) for s_ in (1, -1)]
        p.blade_aerial((0, float(BODY.top(.45)), .45), .34, .30); p.blade_aerial((0, 1.30, 5.5), -.16, .20, sw='lower'); p.w(tube([(-.33, 1.235, 5.35), (-.33, 1.205, 5.75), (-.33, 1.205, 5.98)], .036, 10), 'metal', tag=7); p.w(tube([(-.26, 1.215, 5.35), (-.26, 1.185, 5.75), (-.26, 1.185, 5.98)], .036, 10), 'metal', tag=7)      # both barrels of her gun
        for y in (3.50, 3.68): p.w(tube([(0, y, -6.02), (0, y, -6.28)], [.035, .02], 8), 'metal', 'tail', tag=7)
        p.w(box((0, 3.06, 3.78), (.30, .05, .06)), 'metal', tag=7); p.h(box((.0, 2.60, 4.55), (.10, .16, .20)), 'black') if False else None
        for x, z in ((.86, -1.0), (.86, -2.0)): p.h(facing(tris([(x-.14, 2.32, z), (x+.14, 2.30, z), (x+.14, 2.36, z-.25), (x-.14, 2.38, z-.25)], [(0, 1, 2, 3)]), (0, 1, .3)), 'upper')
        for z in (-3.3, -3.6): [p.h(box((.11, float(BODY.top(z-i*.07, .11))+.004, z-i*.07), (.10, .02, .05)), 'metal', 'body' if z-i*.07 > -3.68 else 'tail', tag=7) for i in range(4)]      # her flare boxes
    p.meta.update(span=14.36, stand=[((.42, -.36), .42), ((.30, 3.02), .30)], mid=0, tip=(6.75, 1.87, -1.6), cuts=dict(root=1.24, clip=CLIP, tail=-3.7, y=2.15, z=-.8, ty=1.95, reach=.35), nose=(0, 1.88, 6.86), guns=[(-.29, 1.195, 6.05)], exhaust=[(.865, 1.30, -3.9), (-.865, 1.30, -3.9)], eye=(0, 2.84, 3.55))
class Paint(sk.Paint):
    UP, LOW = hx(0x3d4650), hx(0x4d9c98); SW = dict(bay=hx(0x8e9a83), leg=hx(0xa9b1b3), duct=hx(0x8b9496), engine=hx(0x5d5f60), doorin=hx(0x8e9a83), wheel=hx(0x3d7547), nozzle=hx(0x5d564f), fintip=hx(0x36593f)); wear = .95
    frames = (6.6, 6.0, 5.0, 4.0, 2.48, 1.5, .4, -.9, -2.2, -3.7, -4.6, -5.6, -6.5); belts = (5.5, 4.5, 3.3, 2.0, .9, -.3, -1.5, -3.0, -4.1, -5.1, -6.0); stringers = ((.42, -7, 6.4), (-.05, -7, 6.4), (-.55, -6.6, 6.2)); boxes = ((5.1, 5.9, .06, .40), (4.1, 4.9, -.45, -.10), (3.0, 3.9, .06, .40), (-4.5, -3.8, .02, .36), (-5.5, -4.7, .02, .32), (.5, 1.3, .5, .85))
    def ed(s, z): return np.interp(z, [-7, -4, 0, 3, 6.9], [1.72, 1.50, 1.42, 1.42, 1.70])
    def on_fus(s, k):
        k.mix(s.LOW, k.edge(k.y-s.ed(k.z)-.05*np.sin(k.z*2.2), .012)); s.fuselage(k); lo = hx(0xb5262b); q = k.t-(-5.35 if not k.right else 5.35); m = sk.stamp(NUM, q, k.y, .46, 0, 1.88); M = sum(sk.stamp(NUM, q+a, k.y+b, .46, 0, 1.88) for a, b in ((.025, 0), (-.025, 0), (0, .025), (0, -.025))); on = (np.abs(k.n[:, 0]) > .3); k.mix(WHITE, np.clip(M, 0, 1)*on*.9); k.mix(lo, m*on)
        k.mix(hx(0x1c2024), k.edge(np.maximum(np.abs(k.x)-.26, np.abs(k.z-5.45)-.40))*(k.n[:, 1] > .5)*.6); s.soot(k, -3.7, 1.4, .3, 2.6, amount=.9)
    def on_nac(s, k): k.mix(s.LOW, k.edge(k.y-np.interp(k.z, [-3.6, 2.2], [1.15, 1.45])-.05*np.sin(k.z*2.2), .012)); [k.seam(k.z-z, k.v) for z in (1.6, .6, -.7, -1.9, -2.9)]; [k.rivets(k.z-z, k.v, off=0) for z in (1.1, -.1, -1.3, -2.4)]; [k.box(k.z, k.v, a, a+.7, b, b+.36) for a, b in ((.7, .1), (-1.7, .1), (-2.8, .1), (-1.6, -.6))]; k.mix(hx(0x7d776c), k.edge(k.z+3.25)*.7); k.mix(hx(0xb5262b), k.edge(np.abs(k.z-1.95)-.014)*(k.n[:, 0]*np.sign(k.p[:, 0]) > .4))
    def wingp(s, k, up): s.surf(k, W, up, ribs=np.arange(1.4, 6.7, .44), flap=(1.22, 4.2, FLAP), ail=(4.22, 6.6, AIL)); k.line(k.z-W.le(k.x)+.34, w=.006)
    def on_wingU(s, k): s.wingp(k, True); sk.redstar(k, k.x-5.3, k.z+1.35, .40, col=hx(0xb5262b), rim=.12); s.tread(k, 1.1, 1.8, -1.5, .5)
    def on_wingL(s, k): s.wingp(k, False); sk.redstar(k, k.x-5.8, k.z+1.42, .34, col=hx(0xb5262b), rim=.12)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -5.86), (3, -5.95)], False, .40)
    def on_stabL(s, k): s.stab(k, S, False, [(0, -5.86), (3, -5.95)], False, .40)
    def on_fin(s, k): s.fin(k, F, [(2.3, -5.62), (4.6, -5.82)], False, .40); k.mix(s.sw['fintip'], k.edge(4.28-k.y)); k.line(k.y-4.28); r = 1 if k.right else -1; sk.redstar(k, (k.z+5.0)*r, k.y-3.35, .40, col=hx(0xb5262b), rim=.12); k.mix(WHITE, sk.stamp(NUM, (k.z+5.55)*r, k.y, .16, 0, 4.05)*.85)
NUM = sk.text_mask('06', squeeze=.95)
