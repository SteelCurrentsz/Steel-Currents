"""Boeing B-52H Stratofortress: slab sides, the blisters of her electro-optical sights under her nose, eight turbofans in
four pairs hung ahead of a wing that lifts at its tips as it flies. Off Boeing's published sizes (56.39 x 48.5 m), a
three-view and photographs."""
from heavy import *
import jets, skin as sk
from skin import hx
class HeavyJet(Heavy, jets.Jet): pass
PLANE = HeavyJet
R_ = lambda z, t, b, h, m=-.1, nu=3., nl=3.: (z, t, b, h, m, nu, nl)
BODY = Body([R_(24.36, -.26, -.36, .03, -.31, 2, 2), R_(24.28, -.02, -.55, .24, -.31, 2, 2), R_(24.1, .15, -.70, .42, -.30, 2, 2), R_(23.8, .32, -.86, .585, -.28, 2, 2), R_(23.4, .50, -1.03, .755, -.25, 2.05, 2.05), R_(23.0, .66, -1.19, .92, -.22, 2.1, 2.1), R_(22.85, .76, -1.25, .975, -.2, 2.1, 2.15), R_(22.4, 1.14, -1.42, 1.13, -.15, 2.2, 2.2), R_(21.95, 1.47, -1.57, 1.30, -.12, 2.35, 2.3), R_(21.5, 1.61, -1.70, 1.42, -.1, 2.5, 2.4), R_(20.9, 1.72, -1.83, 1.49, -.1, 2.6, 2.6), R_(20.2, 1.79, -1.94, 1.52, -.1, 2.8, 2.8), R_(19.2, 1.83, -2.01, 1.525), R_(16, 1.835, -2.05, 1.525), R_(9, 1.79, -2.12, 1.525), R_(4, 1.73, -2.165, 1.525), R_(-1, 1.69, -2.22, 1.49), R_(-5.5, 1.64, -2.265, 1.40, -.1, 2.9, 2.9), R_(-7.5, 1.62, -2.19, 1.345, -.08, 2.85, 2.8), R_(-9.5, 1.61, -1.98, 1.27, 0, 2.8, 2.7), R_(-12.5, 1.61, -1.62, 1.13, .1, 2.7, 2.6), R_(-16, 1.61, -1.17, .93, .25, 2.6, 2.5), R_(-19, 1.61, -.85, .72, .4, 2.5, 2.4), R_(-21.5, 1.60, -.66, .55, .5, 2.4, 2.4), R_(-22.7, 1.58, -.55, .46, .55, 2.4, 2.4), R_(-23.0, 1.50, -.45, .40, .55, 2.4, 2.4)])
c_ = lambda z: 24.35-(24.35-z)*.965
ROOT, CLIP = 1.46, 14.2
W = Surf([(1.4, 13.36), (1.75, 13.10), (8, 8.44), (16.5, 2.09), (22, -2.02), (28.3, -6.75)], [(1.4, 3.55), (1.75, 3.37), (8, .11), (16.6, -4.36), (17.0, -4.62), (18.2, -4.84), (22, -6.93), (28.3, -10.30)], [(1.4, 1.02), (8, 1.06), (14, 1.25), (20, 1.60), (28.3, 2.40)], [(1.4, .143), (6, .115), (14, .09), (28.3, .08)], ROOT, 28.195, CLIP, (27.3, -8.6, 2.6, 2.6), 4.0, .10, extra=(6, 17., 18.2, 22.))
S = Surf([(0, -11.5), (1.25, -12.66), (7.5, -18.2), (8.2, -18.82)], [(0, -19.82), (1.5, -19.96), (7.75, -20.48), (8.2, -20.5)], [(0, .42), (8.2, .42)], [(0, .105), (8.2, .085)], .35, 7.93, None, (7.45, -19.7, 2.4, 2.4), 0, 0, 0)
F = Fin([(1.4, -11.45), (1.62, -11.72), (2.92, -12.98), (3.12, -13.0), (8.3, -17.38), (9, -17.97)], [(1.4, -19.38), (1.62, -19.42), (8.3, -20.52), (9, -20.63)], 1.5, 8.50, (8.18, -19.3, 2.4, 2.6), [(1.5, .10), (3, .10), (8.5, .085)])
AIL = [(17, -4.0), (27, -8.9)]; FLAP = [(2.0, 5.35), (15.8, -2.55)]
IX, OX, DX = 10.33, 18.10, .685; IN, OU = (11.45, -.60), (5.62, .02)
def cowl(z, y): return Body([(z, y+.565, y-.565, .565, y, 2, 2), (z-.04, y+.63, y-.63, .63, y, 2, 2), (z-.16, y+.675, y-.675, .672, y, 2, 2), (z-.5, y+.70, y-.715, .69, y, 2, 2), (z-1.0, y+.71, y-.73, .69, y, 2, 2), (z-1.8, y+.69, y-.71, .68, y, 2, 2)])
def core(z, y): return Body([(z-1.72, y+.60, y-.63, .60, y, 2, 2), (z-2.6, y+.60, y-.66, .60, y-.02, 2, 2), (z-3.8, y+.50, y-.62, .53, y-.05, 2, 2), (z-4.9, y+.30, y-.50, .40, y-.08, 2, 2), (z-5.6, y+.17, y-.40, .285, y-.115, 2, 2)])
INFO = dict(); OWN = dict(fin=(1, 3.6, 6.4), fus=(2, 13.4, 17.6), wingU=(0, 20.2, 24.6), wingL=(0, 20.2, 24.6)); FINE = dict(nac=.55, nacO=.55, cowl=.55, cowlO=.55)
def windows(p):
    lim = (2, 21.85, 23.2); p.window([(0, .90), (.31, .90), (.31, 1.34), (0, 1.36)], 'front', .040, lim=lim); p.window([(.38, .90), (.80, .885), (.74, 1.22), (.38, 1.33)], 'front', .040, lim=lim)
    for q in ([(22.36, .80), (21.86, .80), (21.86, 1.30), (22.06, 1.16)], [(21.76, .80), (21.20, .80), (21.20, 1.40), (21.76, 1.32)], [(21.10, .80), (20.62, .80), (20.45, .92), (20.45, 1.22), (20.62, 1.38), (21.10, 1.41)]): p.window([(a, b) for a, b in q], 'side', .040)
    p.window([(.42, 21.62), (.92, 21.62), (.95, 21.10), (.42, 21.10)], 'top', .036, lim=(1, 1., 2))
def build(p):
    B0, B1, BX = -3.2, 5.6, .98
    p.fuselage(BODY, tail=-10.6, doors=[(B0, B1, BX, 'bayR')], nq=52, gap=.55, cap=True); p.well_(BODY, B0, B1, BX, -.30, step=.8); p.bombdoors(BODY, B0, B1, BX, 1.5); windows(p)
    p.wing(W, body=BODY, fillet=dict(aft=-.9, fore=.35, up=.22, dn=.24, bulge=.30)); p.stab(S); p.fin(F); p.lights(W, 27.4)
    for X, (z, y), ch, seg in ((IX, IN, 'nac', 'wingInR'), (OX, OU, 'nacO', 'wingOutR')):
        C, N = cowl(z, y), core(z, y)
        def draw():
            p.cowl(C, lip=.90, deep=.55, chart='cowl' if ch == 'nac' else 'cowlO', seg=seg, nq=30); p.fuselage(N, chart=ch, seg=seg, cap=False, gap=.4, nq=26)
            if p.hi: p.fan((0, y, z-.46), .56, 28, .30, seg, False); 0
            p.w(facing(lathe([(.695, 0), (.61, .02)], (0, y, z-1.795), 'z', 30 if p.hi else 10), (0, 0, -1)), None, seg, tag=22); c = (0, y-.115, z-5.6); q = lambda P: lathe(P, c, 'z', 24 if p.hi else 8)
            p.w(facing(q([(.285, .0), (.262, -.02), (.255, .10)]), (0, 0, -1)), 'exhaust', seg, 40, 3); p.w(facing(q([(.255, .10), (0, .10)]), (0, 0, -1)), None, seg, tag=22); p.w(facing(q([(.16, .10), (.12, -.04), (0, -.16)]), (0, 0, -1)), 'exhaust', seg, 50, 3)
        for s in (-1, 1): p.beside(X+s*DX, draw)
        L = float(W.le(X)); yl = float(W.at(X, L-.02, 1)); lo = lambda zz: float(W.at(X, zz, -1)); T = lambda zz: np.interp(zz, [L-2.6, L-.6, L+.1, z-1.4], [lo(L-2.6)+.10, float(W.at(X, L-.6, 1))-.10, yl+.10, y+.45]); D = lambda zz: np.interp(zz, [L-3.0, L-1.7, z-5.4, z-4.2, z-1.4], [lo(L-3.0)+.06, lo(L-1.7)-.25, y+.10, y-.10, y-.10])
        zs = [z-1.4, z-1.7, z-2.3, z-3.2, z-4.2, z-5.0, L+.1, L-.6, L-1.4, L-2.2, L-2.9]; p.loft([(q, X, (T(q)+D(q))/2, .19*min(1, (.12+(z-1.4-q)*.9))*np.interp(q, [L-2.9, L-1.2], [.06, 1]), max(.02, (T(q)-D(q))/2), 3.) for q in zs], 'upper', seg)
        p.loft([(q, X, y+dy, w, h, 2.6) for q, dy, w, h in ((z-1.0, 0, .10, .20), (z-1.6, 0, .30, .40), (z-2.6, -.02, .34, .46), (z-3.8, -.04, .36, .42), (z-4.8, -.06, .34, .30), (z-5.5, -.08, .26, .14))], 'upper', seg)
    # the two sights in their turned blisters beneath her chin, and the listening gear let into her cheeks and top
    side = lambda y, d=.03: (lambda z: float(BODY.side(z, y))-d)
    p.pod(19.9, 22.35, .50, lambda z: np.interp(z, [19.9, 21.0, 21.8, 22.35], [-1.84, -1.84, -1.66, -1.40]), .37, .37, fore=.40); p.pod(20.6, 22.8, side(-.28), -.28, .13, .17); p.pod(18.6, 20., side(.10), .10, .12, .15); p.pod(-20., -18.5, side(.9), .9, .15, .20, seg='tail')
    p.pod(16.75, 18.15, 0, 1.83, .36, .10, half=False, pw=3, blunt=4); p.pod(16.95, 17.6, 0, 1.92, .13, .21, half=False); p.pod(14.6, 15.7, 0, 1.80, .24, .16, half=False, fore=.3); p.pod(-20.7, -10.3, 0, 1.60, .26, .085, seg='tail', half=False)
    for y, r in ((1.12, .20), (.62, .20)): p.h(lathe([(r, .5), (r, .12), (r*.92, -.10), (r*.6, -.26), (0, -.31)], (.17, y, -22.95), 'z', 20 if p.hi else 8), 'radome', 'tail', 60)
    p.w(lathe([(.30, .4), (.29, .06), (.24, 0), (0, 0)], (0, -.02, -23.0), 'z', 24 if p.hi else 8), 'upper', 'tail', 40)
    if p.hi:
        for z, h in ((15.45, -.20), (15.05, -.20), (14.55, -.22), (14.1, -.32), (-10.4, -.36), (-7.9, -.25)): p.blade_aerial((0, float(BODY.low(z, 0))+.02, z), h, .34)
        for z, h in ((-8.9, .38), (12.2, .28), (5.6, .24)): p.blade_aerial((0, float(BODY.top(z, 0))-.02, z), h, .36)
        for y in (-.05, -.55): p.h(tube([(float(BODY.side(23.1, y))-.02, y, 23.1), (float(BODY.side(23.1, y))+.16, y, 23.2), (float(BODY.side(23.1, y))+.16, y, 23.5)], .016, 8), 'metal', tag=7)
        p.pod(22.75, 23.6, 0, lambda z: float(BODY.top(z))+.01, .13, .075, 'gunmetal', half=False)
        for x in (4.0, 7.2, 12.0, 15.5): ze = float(W.te(x)); p.loft([(ze+q, x, float(W.at(x, ze+max(q, .02), -1))-.05, w, h) for q, w, h in ((1.9, .02, .02), (1.4, .07, .09), (.5, .07, .11), (.03, .05, .07), (-.35, .015, .02))], 'lower', 'wingInR' if x < CLIP else 'wingOutR')
    r = [(sx*.56, y, z) for y in (-.72, -1.22, -1.72) for z in (4.15, 1.2, -1.75) for sx in (1, -1, 0)]
    p.meta.update(place=(0, 0), span=56.39, length=48.5, mid=0, tip=(27.8, 2.4, -7.5), cuts=dict(root=ROOT, clip=CLIP, tail=-10.6, y=0, z=5, ty=.4), nose=(0, -.31, 24.36), exhaust=[], eye=(.62, 1.05, 21.3), gloss=.25, rack=r, bomb=dict(id='m117', len=2.13, r=.205))
G1 = hx(0x5b6268); DK = hx(0x26292c)
CODE = [sk.text_mask(t, squeeze=.9) for t in ('MT', '60001', 'U.S. AIR FORCE', 'AF')]
class Paint(sk.Paint):
    UP = G1; LOW = G1*1.03; SW = dict(upper=G1, lower=G1*1.03, radome=G1*.80, exhaust=hx(0x4d4640), frame=G1*.92, gunmetal=hx(0x2c3035), bay=hx(0xb9b7a4), pane=hx(0x232c33), engine=hx(0x6a6e72), duct=hx(0x8d9296)); wear = .55
    frames = (23.3, 22.9, 20.1, 18.6, 17.2, 15.4, 13.0, 11.2, 9.0, 7.2, 5.6, 4.0, 2.3, .6, -1.3, -3.2, -4.8, -6.4, -7.9, -9.3, -10.6, -12.2, -13.9, -15.7, -17.5, -19.4, -21, -22.1); stringers = ((-1.7, -19, 21), (-1.0, -21, 22), (-.3, -21, 22), (.45, -21, 21), (1.25, -20, 21), (2.0, -18, 21)); belts = tuple(np.arange(-22, 22, .8)); boxes = ((16.4, 17.2, -1.2, -.6), (10.2, 10.8, -.9, -.4), (-9.0, -8.2, -.6, .1), (-14.6, -13.4, -.5, .2), (19.0, 19.7, .1, .7))
    def on_fus(s, k):
        s.fuselage(k); g = 1 if not k.right else -1; k.mix(G1*.80, k.edge(23.25-k.z, .02)*(k.y < .62)); k.mix(DK, sk.stamp(CODE[2], k.t+15.5*g, k.y, .34, 0, .55)); d = np.maximum(np.abs(k.z-1.2)-4.4, np.abs(k.x)-.98); lo = k.n[:, 1] < -.25; low_star(k, k.t-8.9*g, k.y-.35, .62); k.line(d, lo); k.line(k.x, lo & (np.abs(k.z-1.2) < 4.4))
        for z in (9.6, -6.3): k.line(np.maximum(np.abs(k.z-z)-1.9, np.abs(k.x)-.95), lo); k.line(k.x-.03, lo & (np.abs(k.z-z) < 1.9))
        k.seam(k.z-1.2, k.x); s.soot(k, -6.3, -2.1, .5, 6, 0, .06, amount=.5); k.streak += .22*sk.fbm(k.p*[1, .25, .8], 1.2, 5)
        for z in (20.75, 19.2): k.line(np.maximum(np.abs(k.z-z)-.42, np.abs(k.x-.62)-.40), k.y > 1.3)
    def nacs(s, k, z, y): [k.seam(k.z-q, k.v) for q in (z-2.5, z-3.4, z-4.5)]; [k.line(k.v-v) for v in (-.6, .1, .8)]; k.mix(hx(0x3a3836), np.clip((z-4.3-k.z)/1.3, 0, 1)*.6)
    def cowls(s, k, z, y):
        [k.seam(k.z-q, k.v) for q in (z-.18, z-.62, z-1.12)]; q = k.v/.30; d = np.maximum(np.abs(k.z-(z-.88))-.14, np.abs((q-np.round(q))*.30)-.10); k.mix(DK*.7, k.edge(d, .012)); k.line(d); [k.line(k.v-v) for v in (-1.0, 0, 1.0)]
    def on_nac(s, k): s.nacs(k, *IN)
    def on_nacO(s, k): s.nacs(k, *OU)
    def on_cowl(s, k): k.c[:] = G1; s.cowls(k, *IN)
    def on_cowlO(s, k): k.c[:] = G1; s.cowls(k, *OU)
    def panels(s, k, W):
        x = np.clip(k.x, W.root, W.tip-.1); c = (W.le(x)-k.z)/np.maximum(W.ch(x), .1); [k.line((c-q)*W.ch(x), None) for q in (.13, .36, .62)]; [k.seam(k.x-q+.45*(c-.3)*W.ch(x)*.6, k.z) for q in np.arange(3.2, 27.6, 2.45)]
    def on_wingU(s, k):
        s.surf(k, W, True, ribs=np.arange(2, 28, .75), ail=(20.0, 20.2, AIL), flap=(2.0, 15.8, FLAP)); s.panels(k, W); low_star(k, k.x-22.4, k.z+4.6, .85, None if not k.right else 0.*k.x)
        for a, b in ((5.2, 9.4), (12.4, 18.6)):
            for x in np.arange(a, b, 1.05): x_ = np.clip(k.x, W.root, W.tip-.1); c = (W.le(x_)-k.z)/W.ch(x_); k.line(np.maximum(np.abs(k.x-x-.5)-.5, np.abs((c-.665)*W.ch(x_))-.42), None)
        s.tread(k, 1.6, 2.6, 4.2, 12.0)
    def on_wingL(s, k): s.surf(k, W, False, ribs=np.arange(2, 28, .75), ail=(20.0, 20.2, AIL), flap=(2.0, 15.8, FLAP)); s.panels(k, W); k.line(np.maximum(np.abs(k.x-22.0)-1.5, np.abs(k.z+4.4)-.35), None)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -19.0), (8, -20.0)], ribs=.7); [k.line(((S.le(np.clip(k.x, .4, 7.8))-k.z)/S.ch(np.clip(k.x, .4, 7.8))-q)*3) for q in (.25, .55)]
    def on_stabL(s, k): s.on_stabU(k)
    def on_fin(s, k):
        s.fin(k, F, [(1.6, -18.55), (8.2, -20.12), (8.21, -23)], ribs=.7); g = 1 if not k.right else -1; k.mix(DK*.8, sk.stamp(CODE[0], k.t-17.2*g, k.y, 1.15, 0, 5.25)); k.mix(DK*.8, sk.stamp(CODE[3], k.t-(17.55 if g > 0 else 16.2)*g, k.y, .24, 0, 4.15)); k.mix(DK*.8, sk.stamp(CODE[1], k.t-(16.6 if g > 0 else 17.1)*g, k.y, .48, 0, 4.15)); k.mix(hx(0x6e2f2a), k.edge(np.abs(k.y-8.02)-.17))
        [k.line(k.y-y) for y in (3.1, 4.6, 6.6, 7.8)]; k.line(k.z+15.6+.55*(k.y-2)); k.line(k.z+17.3+.40*(k.y-2))
def low_star(k, u, v, r, on=None): sk.star(k, u, v, r, blue=DK, white=G1, bars=True, on=on)        # in one dark grey, as the grey ones wear it

import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off photographs: the pilots over the navigators' black hole, eight of every engine gauge between them, the
    electronic warfare officer facing aft; then her equipment racks, down between her stowed wheels under the wing, up
    on to the catwalk over her bomb bay, and aft among her tanks."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = {**cb.FINE, 'lin': .62, 'bulk': .8}; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x8b9184); FLOOR = hx(0x55595a); WALL = hx(0x868c80); deck = 'dots'; quilt = .40; quiltz = (18.4, 24.); frames = tuple(np.arange(-9, 18, .6)); stringers = (-1.4, -.9, -.4, .1, .6, 1.1); wear = .8; SW = dict(rib=hx(0x99a08a), seat=hx(0x4b5148), panel=hx(0x26292b), black=hx(0x1d1f21), rack=hx(0xa39a5c), cushion=hx(0x4a4d3e), canvas=hx(0x6b6d5a), armour=hx(0x747a70))
        def zone(s, k): k.mix(hx(0x5f6763), k.edge(18.36-k.z, .02)*(k.chart != 'floor'))
    @staticmethod
    def build(p):
        p.meta['place'] = (0, 0); B = BODY; windows(p); U, LO, G = -.20, -1.80, 'bulkF'; WB = -1.55; half = lambda y: (lambda z: float(B.side(z, y))-.08); F0 = 18.36
        p.lining(B, F0+.02, 23.3, nq=60, gap=.3); p.frames(B, (22.55, 20.2, 19.2), .06, .035, low=lambda z: LO)
        # --- the upper deck, with the well of the ladder down to the navigators
        HA, HB, HZ0, HZ1 = -1.12, -.44, 19.75, 20.55; h = half(U+.03)
        p.floor(F0+.03, HZ0, U, h); p.floor(HZ1, 22.75, U, h); hw = lambda z: (h(z)-HB)/2; p.floor(HZ0, HZ1, U, lambda z: (h(20)-HB)/2, x0=(h(20)+HB)/2); p.floor(HZ0, HZ1, U, lambda z: (h(20)+HA)/2, x0=-(h(20)-HA)/2)
        for a, b in (((HA, HZ0), (HB, HZ0)), ((HB, HZ0), (HB, HZ1)), ((HB, HZ1), (HA, HZ1)), ((HA, HZ1), (HA, HZ0))): p.w(beam((a[0], U-.03, a[1]), (b[0], U-.03, b[1]), (0, 1, 0), .03, .07), 'yellow', 'in')
        p.w(tube([(HB, U, HZ0+.04), (HB, U+.62, HZ0+.04), (HB, U+.62, HZ1-.04), (HB, U, HZ1-.04)], .015, 8), 'yellow', 'in', 60); [p.w(tube([(x, LO, HZ0+.12), (x, U+.05, HZ0+.06)], .016, 8), 'metal', 'in') for x in (-.62, -.96)]; [p.w(tube([(-.62, y, HZ0+.10), (-.96, y, HZ0+.10)], .014, 6), 'metal', 'in') for y in np.arange(LO+.28, U, .28)]
        # --- the two who navigate and aim, side by side below in the red dark
        p.floor(18.6, 21.6, LO, lambda z: float(B.side(z, LO+.1))-.08); scr = [(-.22, .06, .13, 'compass'), (.10, .06, .13, 'speed')]
        for sx, nm in ((1, 'radar navigator'), (-1, 'navigator')): p.lay(lambda: p.pilotseat(h=.34), (sx*.42, LO, 20.35)); p.sit((sx*.42, LO+.44, 20.33), 0, 'seated', .88, nm); p.lay(lambda: p.panel(.72, .60, [(-.24, .20, .045, 'freq'), (-.12, .20, .045, 'alt'), (.0, .20, .045, 'speed'), (.12, .20, .045, 'clock'), (.24, .20, .045, 'oxy')], toggles=[(x, y) for x in np.linspace(-.3, .3, 14) for y in (-.22, -.26)], knobs=[(x, -.17, .018) for x in np.linspace(-.28, .28, 6)]), (sx*.42, LO+.88, 21.20), PI, .15); [p.w(facing(sheet([[(sx*.42+dx+a, LO+.90+b, 21.16) for a in (-.13, .13)] for b in (-.11, .11)]), (0, 0, -1)), 'pane', 'in', 40, 7) for dx in (-.17, .17)]
        # --- the pilots: a panel right across, the engines' forty gauges in the middle, a screen for each
        for sx, nm in ((1, 'pilot'), (-1, 'co-pilot')):
            X = sx*.64; p.lay(lambda: p.pilotseat(h=.42), (X, U, 21.15)); [p.w(beam((X+q*.20, U+.35, 20.86), (X+q*.20, U+1.36, 20.74), (0, 0, 1), .05, .05), 'metal', 'in') for q in (-1, 1)]; p.w(box((X, U+1.28, 20.80), (.36, .20, .12), .25), 'cushion', 'in', 60); p.sit((X, U+.52, 21.14), 0, 'pilot', .95, nm); p.lay(lambda: p.yoke(.68, .06, .17), (X, U, 21.70)); p.lay(p.pedals, (X, U, 22.12), 0, .15)
        p.w(facing(sheet([[(x, .335+dy, 22.18+dz) for x in np.linspace(-1.02, 1.02, 9)] for dy, dz in ((-.02, .10), (.50, .16))]), (0, 0, -1)), 'panel', 'in')
        d = [(-.36+.095*i, .205-.095*j, .042, k) for j, k in enumerate(('mani', 'tach', 'temp', 'press', 'temp')) for i in range(8)]; p.lay(lambda: p.panel(.80, .50, d, toggles=[(x, -.232) for x in np.linspace(-.36, .36, 20)], chop=.04), (0, .565, 22.17), PI, .10)
        for sx in (1, -1):
            six = [(sg_*.235, y, .043, k) for sg_, y, k in ((-1, .19, 'speed'), (-1, .085, 'climb'), (-1, -.02, 'clock'), (1, .19, 'alt'), (1, .085, 'vsi'), (1, -.02, 'turn'))]+[(-.07, -.17, .05, 'horizon'), (.06, -.17, .05, 'gyro')]
            p.lay(lambda: p.panel(.60, .50, six, toggles=[(x, -.232) for x in np.linspace(-.25, .25, 12)], chop=.05), (sx*.71, .565, 22.16), PI+sx*.10, .10); p.lay(lambda: (p.w(box((0, 0, 0), (.33, .30, .06), .1), 'black', 'in'), p.w(facing(sheet([[(a, b, .032) for a in (-.135, .135)] for b in (-.115, .115)]), (0, 0, 1)), 'pane', 'in', 40, 7), [p.knob((x, -.136, .03), .010, .014) for x in np.linspace(-.13, .13, 6)]), (sx*.71, .635, 22.125), PI+sx*.10, .10)
            p.lay(lambda: p.panel(1.10, .24, [(-.42, .03, .038, 'oxy'), (-.32, .03, .038, 'press')], toggles=[(x, y) for x in np.linspace(-.20, .15, 9) for y in (.06, 0, -.06)], knobs=[(x, y, .017) for x in (.25, .33, .41, .49) for y in (-.05, .05)]), (sx*1.13, U+.62, 21.15), -sx*PI/2, 1.05); p.w(box((sx*1.20, U+.30, 21.15), (.30, .56, 1.14), .05), 'seat', 'in')
        p.w(facing(sheet([[(x, .86-.03*(x/1.05)**2, 22.30), (x, .84-.03*(x/1.05)**2, 22.02)] for x in np.linspace(-1.05, 1.05, 15)]), (0, 1, 0)), 'leatherette', 'in'); p.w(facing(sheet([[(x, .855-.03*(x/1.05)**2, 22.30), (x, .835-.03*(x/1.05)**2, 22.02)] for x in np.linspace(-1.05, 1.05, 15)]), (0, -1, 0)), 'leatherette', 'in'); p.w(tube([(x, .838-.03*(x/1.05)**2, 22.02) for x in np.linspace(-1.05, 1.05, 15)], .014, 8), 'leatherette', 'in')
        p.lay(lambda: p.quadrant(.44, .62, .52, [(-.158+.045*i, 'white') for i in range(8)], wheel=False, long=.18), (0, U, 21.88)); p.lay(lambda: p.panel(.40, .44, [], toggles=[(x, y) for x in np.linspace(-.16, .16, 9) for y in (.17, .12, -.02, -.07)], knobs=[(x, y, .016) for x in (-.14, -.05, .05, .14) for y in (.05, -.15)]), (0, U+.50, 21.42), PI, 1.45); p.w(box((0, U+.24, 21.42), (.40, .47, .42), .05), 'seat', 'in')
        p.lay(lambda: p.panel(.70, .62, [(-.24, .22, .040, 'amps'), (-.12, .22, .040, 'amps'), (0, .22, .040, 'amps'), (.12, .22, .040, 'amps'), (.24, .22, .040, 'press')], toggles=[(x, y) for x in np.linspace(-.29, .29, 14) for y in (.12, .05, -.02, -.09)], knobs=[(x, y, .018) for x in np.linspace(-.26, .26, 6) for y in (-.17, -.25)]), (0, 1.60, 21.32), 0, -1.45)
        # --- the electronic warfare officer and the seat that was the gunner's, facing aft
        for sx, nm in ((1, 'electronic warfare officer'), (-1, None)):
            X = sx*.80; p.lay(lambda: p.pilotseat(h=.42), (X, U, 19.42), PI); nm and p.sit((X, U+.52, 19.43), PI, 'seated', .94, nm); p.w(box((X, U+.36, F0+.27), (.78, .70, .46), .04), 'seat', 'in')
            p.lay(lambda: p.panel(.78, .92, [(-.29+.115*i, .36, .044, k) for i, k in enumerate(('freq', 'amps', 'oxy', 'clock', 'press', 'temp'))], toggles=[(x, y) for x in np.linspace(-.33, .33, 18) for y in (-.12, -.17, -.38)], knobs=[(x, y, .018) for x in np.linspace(-.31, .31, 9) for y in (-.24, -.31)], chop=.06), (X, U+1.10, F0+.24), 0, .10)
            for dx, dy, w in ((-.17, .10, .24), (.17, .10, .24)): p.lay(lambda: (p.w(box((0, 0, 0), (w+.05, w+.05, .07), .12), 'black', 'in'), p.w(facing(lathe([(w*.44, 0), (0, .006)], (0, 0, .037), 'z', 26), (0, 0, 1)), 'pane', 'in', 60, 7), p.w(lathe([(w*.44, -.01), (w*.47, .012), (w*.5, 0)], (0, 0, .034), 'z', 26), 'metal', 'in', 50, 7)), (X+dx, U+1.10+dy, F0+.29), 0, .10)
        p.lay(p.extinguisher, (1.30, U, 20.25), -PI/2); [p.lay(lambda: p.bottle(.5, .07), (1.28, U+.55+.17*i, 20.2), PI/2) for i in range(2)]; p.lay(p.pack, (.62, U, 20.0)); [p.lay(p.lampbox, (x, float(B.top(z, abs(x)))-.07, z), scale=1.2) for x, z in ((.45, 20.0), (-.45, 20.0), (0, 18.9))]
        for q in (.30, .36, .42): p.along(B, q, F0+.1, 20.3, .012, 'wire', .07)
        p.bulkhead(B, F0, (.30, U, 1.56, .12), stiff=(.62, 1.0), chart=G)
        # --- racks of black boxes over the forward wheel well
        A0, A1 = 14.1, 6.7
        p.lining(B, A0, F0-.03, nq=52, gap=.4); p.frames(B, np.arange(A0+.3, F0-.2, .6), .07, .035, low=lambda z: U); p.stringers(B, (.25, .42, .58, .74, .9, 1.02), A0+.05, F0-.05, low=lambda z: U); p.floor(A0, F0-.02, U, half(U+.03))
        for sx in (1, -1):
            for i, z in enumerate((17.7, 17.05, 16.4, 15.75, 15.1)):
                for j, y in enumerate((U+.04, U+.50, U+.96)):
                    if (i*3+j*5+(sx > 0)) % 7 == 0: continue
                    p.lay(lambda: p.radio(.56, .36 if j < 2 else .28, .40, ('xmit', 'box', 'recv')[(i+j+(sx > 0)) % 3]), (sx*1.02, y+.03, z), -sx*PI/2)
            for y in (U+.02, U+.48, U+.94): p.w(box((sx*1.02, y, 16.4), (.50, .025, 3.35)), 'rack', 'in')
            for z in (18.05, 17.38, 16.72, 16.08, 15.42, 14.76): p.w(box((sx*.76, U+.70, z), (.035, 1.42, .035)), 'rack', 'in')
        [p.lay(p.lampbox, (0, float(B.top(z))-.08, z), scale=1.2) for z in (17.3, 15.2)]
        # --- down between her wheels, under the box of the wing
        def steps(za, zb, ya, yb, n=5):
            for sx in (.30, -.30): p.w(beam((sx, ya, za), (sx, yb, zb), (0, 1, .3), .025, .10), 'metal', 'in')
            for i in range(1, n): t = i/n; p.w(box((0, ya+(yb-ya)*t, za+(zb-za)*t), (.60, .025, .16)), 'metal', 'in')
        yw = .36; p.lining(B, A1, A0-.02, nq=52, gap=.45); p.frames(B, np.arange(A1+.2, A0, .62), .08, .035); p.stringers(B, (.72, .82, .92, 1.02, 1.12, 1.24, 1.38, 1.55), A1+.05, A0-.05); p.floor(A1-.1, 13.15, WB, lambda z: .34); steps(A0-.04, 13.05, U, WB); steps(5.75, A1+.02, U+.05, WB)
        p.w(facing(sheet([[(x, yw, z) for x in np.linspace(-1.44, 1.44, 9)] for z in np.linspace(5.62, 12.9, 13)]), (0, -1, 0)), 'rib', 'in'); [p.w(box((0, yw-.04, z), (2.86, .08, .05)), 'rib', 'in') for z in np.arange(6.0, 12.9, .62)]; p.w(facing(sheet([[(x, y, 12.9) for x in np.linspace(-1.40, 1.40, 9)] for y in np.linspace(yw, 1.25, 4)]), (0, 0, 1)), 'rib', 'in'); [p.w(box((x, (yw+1.2)/2, 12.92), (.05, .85, .04)), 'rib', 'in') for x in np.arange(-1.2, 1.3, .4)]
        def wheel(x, y, z, r=.66, w=.36): sx = 1 if x > 0 else -1; p.w(lathe([(r*.52, w*.44), (r*.74, w*.50), (r*.93, w*.42), (r, w*.22), (r, -w*.22), (r*.93, -w*.42), (r*.74, -w*.50), (r*.52, -w*.44)], (x, y, z), 'x', 40), 'tyre', 'in', 50, 6); p.w(lathe([(0, w*.30), (r*.16, w*.32), (r*.18, w*.14), (r*.44, w*.18), (r*.52, w*.44)], (0, 0, 0), 'x', 30)*[-sx, 1, 1]+[x, y, z], 'white', 'in', 40); p.w(lathe([(0, w*.30), (r*.16, w*.32), (r*.18, w*.14), (r*.44, w*.18), (r*.52, w*.44)], (0, 0, 0), 'x', 30)*[sx, 1, 1]+[x, y, z], 'white', 'in', 40); [p.w(tube([(x-sx*w*.16, y+r*.30*math.cos(a), z+r*.30*math.sin(a)), (x-sx*w*.26, y+r*.30*math.cos(a), z+r*.30*math.sin(a))], .022, 8), 'metal', 'in') for a in np.arange(0, 6.2, PI/4)]
        for sx, z0 in ((1, 11.6), (-1, 9.3)):
            for x in (.62, 1.10): wheel(sx*x, WB+.66, z0)
            p.w(tube([(sx*.45, WB+.66, z0), (sx*1.28, WB+.66, z0)], .085, 16), 'chrome', 'in', 60, 7); p.w(tube([(sx*.86, WB+.66, z0), (sx*.90, -.10, z0-1.15), (sx*.92, .20, z0-1.8)], [.10, .125, .14], 16), 'white', 'in', 60); p.w(tube([(sx*.86, WB+.90, z0-.25), (sx*.90, -.15, z0-1.05)], .07, 12), 'chrome', 'in', 60, 7); p.w(tube([(sx*.62, -.05, z0-1.0), (sx*1.35, -.05, z0-1.0)], .06, 12), 'metal', 'in'); p.hose((sx*.72, WB+.75, z0-.1), (sx*.78, .10, z0-1.5), .15)
            zz = 9.3 if sx > 0 else 11.8; [p.lay(lambda: p.bottle(.80, .13, 'yellow' if i else 'oxygen'), (sx*(1.0), WB+.22+.32*i, zz), PI/2) for i in range(2)]; p.lay(lambda: p.radio(.60, .40, .34, 'box'), (sx*1.12, WB+.80, zz), -sx*PI/2)
        [p.lay(p.lampbox, (0, yw-.01, z), scale=1.1) for z in (12.4, 9.6, 7.3)]
        for x, r, sw in ((.50, .030, 'metal'), (.60, .022, 'metal'), (.68, .014, 'wire'), (-.50, .035, 'yellow'), (-.62, .020, 'metal'), (-.70, .014, 'wire')): p.run([(x, yw-.10, 12.8), (x, yw-.10, 5.7)], r, sw, 8, clips=9)
        # --- the catwalk over her bay, her bombs on their clips below it either hand
        Z0, Z1 = -3.2, 5.6; C = -.14; p.lining(B, Z0-.02, A1-.02, nq=52, gap=.45); p.frames(B, np.arange(Z0+.1, A1-.3, .62), .08, .035); p.stringers(B, (.3, .45, .6, .72, .84, .96, 1.08, 1.22, 1.38, 1.55), Z0+.05, A1-.05)
        p.floor(Z0-.05, 5.75, C, lambda z: .28); [p.w(tube([(sx*.30, C+.95, z) for z in np.linspace(Z0+.1, 5.6, 8)], .016, 8), 'yellow', 'in', 60) for sx in (1, -1)]; [p.w(tube([(sx*.30, C, z), (sx*.30, C+.95, z)], .013, 8), 'yellow', 'in', 60) for sx in (1, -1) for z in np.linspace(Z0+.1, 5.6, 8)]
        for z0 in (4.15, 1.2, -1.75):
            for dz in (-.62, .62):
                p.bombrack(.28, z0+dz, -2.02, C-.06, .09, hooks=(-1.51, -1.01, -.51)); p.w(box((0, C-.07, z0+dz), (2.60, .07, .07)), 'rack', 'in'); [p.w(box((sx*.56, y+.235, z0+dz*.6), (.10, .06, .14)), 'black', 'in') for sx in (1, -1) for y in (-.72, -1.22, -1.72)]
        [p.w(tube([(sx*1.22, -1.0, z), (sx*.95, -1.98, z)], .035, 10), 'chrome', 'in', 60, 7) for sx in (1, -1) for z in (4.9, 2.7, -.3, -2.6)]; [p.lay(p.lampbox, (0, float(B.top(z))-.09, z), scale=1.2) for z in (4.4, 1.2, -2.)]
        for z in (3.9, 1.2, -1.5): p.w(lathe([(0, 1.16), (.10, 1.14), (.17, 1.05), (.19, .9), (.19, -.9), (.17, -1.05), (.10, -1.14), (0, -1.16)], (0, 0, z), 'z', 24)+[1.12, .22, 0], 'yellow', 'in', 60); p.w(lathe([(0, 1.16), (.10, 1.14), (.17, 1.05), (.19, .9), (.19, -.9), (.17, -1.05), (.10, -1.14), (0, -1.16)], (0, 0, z), 'z', 24)+[-1.12, .22, 0], 'metal', 'in', 60, 7)
        # --- aft: the after wheel well's roof, her hydraulics, and the way through to the tail shut off
        E = -8.6; p.lining(B, E, Z0-.05, nq=50, gap=.4); p.frames(B, np.arange(E+.3, Z0-.1, .6), .07, .035, low=lambda z: C-.05); p.stringers(B, (.3, .45, .6, .75, .9), E+.05, Z0-.1, low=lambda z: C); p.floor(E, Z0-.04, C, half(C+.03)); p.bulkhead(B, E, None, stiff=(.45, .8))
        for sx in (1, -1): [p.lay(lambda: p.bottle(.9, .14, 'oxygen' if sx > 0 else 'metal'), (sx*1.02, C+.20+.33*i, -4.6), PI/2) for i in range(3)]; [p.lay(lambda: p.radio(.60, .40, .40, k), (sx*.98, C+.03+.44*i, z), -sx*PI/2) for z, k in ((-5.9, 'box'), (-6.6, 'xmit'), (-7.3, 'recv')) for i in range(3)]
        p.lay(p.lampbox, (0, float(B.top(-5.))-.08, -5.), scale=1.2); p.lay(p.lampbox, (0, float(B.top(-7.5))-.08, -7.5), scale=1.2)
        for q, r, sw in ((.40, .020, 'wire'), (.45, .014, 'yellow'), (.35, .024, 'metal')): p.along(B, q, E+.1, 5.4, r, sw, .11); p.along(B, q, A0+.1, F0-.1, r, sw, .11)
        cl = lambda z: float(B.top(z))-.12
        p.ways(floor=[(-8.3, C), (5.65, C), (A1, WB+.01), (13.05, WB+.01), (A0, U), (21.05, U)], half=[(-8.3, .55), (-3.3, .55), (-3.1, .26), (5.7, .26), (A1, .28), (13.1, .28), (14.2, .34), (14.5, .62), (18.1, .62), (18.3, .28), (18.5, .28), (18.8, .32), (19.9, .32), (20.7, .30), (21.05, .22)],
            ceil=[(-8.3, cl(-8.3)), (5.55, cl(5.5)), (5.62, yw+1.2), (A1, yw), (12.95, yw), (13.2, cl(13.2)), (18.2, cl(18.2)), (18.34, 1.54), (18.5, cl(18.5)), (21.05, 1.55)], start=(0, U, 20.6), walls=[(F0, .30)], things=[])
