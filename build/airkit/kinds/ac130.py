"""Lockheed AC-130J: a transport with howitzers out of her port side. Four Allison turboprops with six scimitar blades each,
sensor balls under her chin and on her cheek. Off published sizes (40.41 x 29.79 m), a three-view and photographs."""
from heavy import *
import jets, skin as sk
from skin import hx
class HeavyJet(Heavy, jets.Jet): pass
PLANE = HeavyJet
R_ = lambda z, t, b, h, m, nu=2.05, nl=2.35: (z, t, b, h, m, nu, nl)
BODY = Body([R_(14.98, 2.42, 2.20, .06, 2.31, 2, 2), R_(14.86, 2.66, 1.94, .30, 2.30, 2, 2), R_(14.6, 2.85, 1.70, .58, 2.27, 2, 2), R_(14.2, 2.99, 1.48, .88, 2.22, 2.05, 2.05), R_(13.75, 3.12, 1.28, 1.16, 2.18, 2.1, 2.1), R_(13.45, 3.36, 1.18, 1.32, 2.20, 2.1, 2.2), R_(13.0, 3.86, 1.05, 1.52, 2.30, 2.15, 2.25), R_(12.5, 4.33, .93, 1.72, 2.42, 2.15), R_(12.0, 4.60, .85, 1.88, 2.55, 2.1), R_(11.3, 4.735, .77, 2.03, 2.62), R_(10.3, 4.79, .72, 2.13, 2.65), R_(9, 4.80, .70, 2.16, 2.65), R_(0, 4.88, .72, 2.16, 2.66), R_(-2.4, 4.90, .84, 2.16, 2.70), R_(-3.4, 4.90, 1.20, 2.14, 2.80), R_(-5.0, 4.90, 1.88, 2.06, 3.05), R_(-6.8, 4.90, 2.64, 1.86, 3.42), R_(-8.6, 4.90, 3.42, 1.54, 3.88), R_(-10.2, 4.90, 4.02, 1.18, 4.34, 2.1, 2.2), R_(-11.6, 4.92, 4.28, .86, 4.52, 2.1, 2.2), R_(-13.2, 4.93, 4.48, .50, 4.68, 2.1, 2.1), R_(-14.4, 4.93, 4.66, .20, 4.79, 2, 2), R_(-14.8, 4.89, 4.76, .05, 4.82, 2, 2)])
SPON = Body([R_(5.45, 1.75, 1.45, .10, 1.60, 2, 2), R_(5.30, 2.02, 1.22, .42, 1.62, 2.1, 2.1), R_(4.8, 2.42, .92, .74, 1.66, 2.4, 2.6), R_(4.0, 2.64, .74, .90, 1.70, 2.8, 3), R_(3.0, 2.70, .69, .94, 1.70, 3, 3.4), R_(.4, 2.70, .69, .94, 1.70, 3, 3.4), R_(-.5, 2.60, .78, .84, 1.70, 2.8, 3), R_(-1.1, 2.35, 1.05, .56, 1.70, 2.4, 2.5), R_(-1.5, 1.95, 1.45, .16, 1.70, 2, 2)]); SX = 2.02
IX, OX, IY, OY, NZ = 4.95, 10.13, 4.02, 4.24, 5.92
def cowl(y): return Body([R_(NZ, y+.40, y-.40, .40, y, 2, 2), R_(NZ-.10, y+.44, y-.44, .435, y, 2, 2), R_(NZ-.35, y+.475, y-.50, .465, y, 2.1, 2.2)])
def core(y): return Body([R_(NZ-.34, y+.475, y-.50, .465, y, 2.1, 2.2), R_(5.0, y+.53, y-.76, .50, y-.05, 2.3, 2.6), R_(4.3, y+.60, y-.84, .53, y-.06, 2.4, 2.8), R_(3.4, y+.62, y-.78, .54, y-.04, 2.5, 2.8), R_(2.4, y+.52, y-.52, .52, y, 2.4, 2.6), R_(1.6, y+.44, y-.20, .44, y+.10, 2.2, 2.3), R_(1.0, y+.38, y+.02, .34, y+.20, 2, 2)])
ROOT, CLIP = 2.12, 7.45
W = Surf([(0, 4.75), (5.2, 4.72), (20.3, 4.08)], [(0, -.13), (5.2, -.13), (20.3, 1.52)], [(0, 4.66), (2.1, 4.68), (20.3, 5.47)], [(0, .175), (5.2, .17), (20.3, .12)], .4, 20.205, CLIP, (19.75, 2.9, 3.2, 3.2), 2.2, .40, extra=(2.1, 5.2))
S = Surf([(0, -9.0), (8.1, -10.55)], [(0, -13.55), (.6, -13.55), (8.1, -12.85)], [(0, 4.74), (8.1, 4.74)], [(0, .14), (8.1, .11)], .2, 8.025, None, (7.55, -11.7, 3., 3.), -1, 0, 0)
F = Fin([(4.6, -4.6), (4.95, -5.6), (5.25, -6.8), (5.55, -7.55), (6.0, -8.1), (11.2, -10.68), (12, -11.08)], [(4.7, -13.75), (5.1, -13.70), (12, -12.78)], 4.7, 11.80, (11.15, -11.9, 2.6, 2.6), [(4.7, .04), (6.0, .11), (12, .10)])
FLAP = [(2.3, 1.05), (12.3, 1.62)]; AIL = [(12.5, 1.85), (19.2, 2.25)]
GUNS = ((-2.35, 1.80), (-4.10, 2.32)); G30 = (7.30, 1.84)
INFO = dict(); OWN = dict(fus=(2, -5.4, 13), wingU=(0, 14.2, 19.4), wingL=(0, 14.2, 19.4), fin=(1, 7.4, 10.3)); FINE = dict(fus=1.05)
def windows(p):
    lim = (2, 12.2, 13.9)
    for q in ([(.05, 3.52), (.60, 3.50), (.56, 4.02), (.05, 4.06)], [(.69, 3.49), (1.16, 3.44), (1.02, 3.92), (.65, 4.01)], [(.05, 3.24), (.52, 3.22), (.52, 3.40), (.05, 3.42)], [(.62, 3.20), (1.02, 3.14), (1.10, 3.33), (.62, 3.39)]): p.window(q, 'front', .055, lim=lim)
    for q in ([(12.88, 3.50), (12.52, 3.50), (12.40, 3.96), (12.58, 3.96)], [(12.36, 3.46), (12.02, 3.46), (11.98, 3.98), (12.24, 3.98)], [(11.90, 3.46), (11.50, 3.46), (11.50, 3.98), (11.86, 3.98)], [(12.70, 2.62), (12.30, 2.62), (12.30, 3.18), (12.70, 3.18)]): p.window(q, 'side', .050)
    for za, zb in ((12.42, 12.08), (11.98, 11.60)): p.window([(.30, za), (.86, za), (.92, zb), (.30, zb)], 'top', .045, lim=(1, 4, 5.5))
    p.window(disc(10.05, 2.70, .15), 'side', .035); p.window(disc(-3.2, 3.3, .13, 14), 'side', .03); p.window(disc(8.6, 3.0, .13, 14), 'side', .03)
def deck(p):
    """Her flight deck, as it is seen through the panes: floor, bulkhead, the men and their board."""
    q = np.linspace(0, 2, 27); zz = 11.2; C_ = BODY.at(np.full(27, zz), q); o = A([0, float(BODY.f(zz)[3]), zz]); p.h(facing(fan(o, o+(C_-o)*.955), (0, 0, 1)), 'lining', 'plug', tag=20)
    p.w(box((0, 2.42, 12.3), (3.1, .06, 2.1)), 'black', tag=22); p.w(box((0, 3.12, 13.05), (1.9, .62, .10), -.2), 'black'); p.w(box((0, 3.40, 12.94), (1.76, .06, .36)), 'black'); [p.w(box((x, 3.17, 12.985), (.24, .28, .01), -.2), 'screen', tag=21) for x in (-.78, -.5, -.2, .2, .5, .78)]; p.w(box((0, 2.75, 12.45), (.42, .66, 1.0)), 'gunmetal')
    for x in (-.72, .72): p.pilot((x, 3.72, 12.26), 'headset', suit='drab'); p.w(box((x, 3.18, 12.02), (.50, 1.0, .12), .1), 'drab'); p.w(box((x, 2.80, 12.24), (.50, .14, .50)), 'drab'); p.w(box((x, 3.80, 11.98), (.28, .20, .10), .1), 'drab')
def gunport(p, z, y, hw, hh, howitzer):
    """A gun through her port side: the hole with its frame, a plate about the barrel, the door swung up over it."""
    X = lambda zz, yy, d=0.: float(BODY.side(zz, yy))+d; zs, ys = np.linspace(z+hw, z-hw, 5), np.linspace(y-hh, y+hh, 7); P = A([[(X(a, b, .012), b, a) for a in zs] for b in ys]); p.h(facing(sheet(P), (1, 0, 0)), None, tag=22); e = [(X(a, ys[0], .015), ys[0], a) for a in zs]+[(X(zs[-1], b, .015), b, zs[-1]) for b in ys[1:]]+[(X(a, ys[-1], .015), ys[-1], a) for a in zs[::-1][1:]]+[(X(zs[0], b, .015), b, zs[0]) for b in ys[::-1][1:]]; p.h(ribbon(e, (1, 0, 0), .10, .07), 'upper')
    top = X(z, y+hh); D = A([[(top+.03+.62*hh*2*k*.75, y+hh+.06+.85*hh*k+dy, a) for a in (z+hw*.96, z-hw*.96)] for k, dy in ((0, 0), (.35, .10), (.7, .13), (1, .10))]); p.h(facing(sheet(D), (0, 1, 0)), 'upper', a=60); p.h(facing(sheet(D-[0, .05, 0]), (0, -1, 0)), 'lining', a=60)
    for a in (z+hw*.8, z-hw*.8): p.h(tube([(top+.02, y+hh*.3, a), (top+.62*hh*1.05, y+hh+.55*hh, a)], .022, 7), 'metal', tag=7)
    if howitzer:
        x0 = X(z, y); p.h(box((x0+.02, y, z), (.12, hh*1.15, hw*1.0)), 'gunmetal', tag=7); o = A([0, y, z]); t = lambda x: (x0+x, y, z); p.h(tube([t(-.6), t(.55), t(.56), t(1.10), t(1.65), t(1.66), t(1.95)], [.125, .115, .098, .090, .082, .100, .100], 20), 'gunmetal', tag=7); p.h(facing(fan(t(1.952), [(x0+1.952, y+.054*math.sin(q), z+.054*math.cos(q)) for q in np.linspace(0, 2*PI, 17)]), (1, 0, 0)), None, tag=22)
        for dy, r, L in ((.20, .070, .95), (-.19, .060, .80)): p.h(tube([(x0-.3, y+dy, z), (x0+L, y+dy, z), (x0+L+.05, y+dy, z)], [r, r, r*.6], 14), 'metal', tag=7)
        for L in (.40, .88): p.h(box((x0+L, y, z), (.07, .54, .15)), 'gunmetal', tag=7)
        return [x0+1.95, y, z]
    x0 = X(z, y); p.h(box((x0+.05, y, z), (.30, .34, .30)), 'gunmetal', tag=7); p.h(tube([(x0, y, z), (x0+.45, y, z), (x0+.46, y, z), (x0+1.35, y, z), (x0+1.36, y, z), (x0+1.62, y, z)], [.062, .058, .036, .030, .044, .044], 14), 'gunmetal', tag=7); p.h(facing(fan(A([x0+1.622, y, z]), [(x0+1.622, y+.018*math.sin(q), z+.018*math.cos(q)) for q in np.linspace(0, 2*PI, 11)]), (1, 0, 0)), None, tag=22); return [x0+1.62, y, z]
def build(p):
    p.fuselage(BODY, tail=-6.9, nq=56, gap=.40); windows(p); p.wing(W, body=BODY, fillet=dict(aft=-.7, fore=.40, up=.10, dn=.30, bulge=.30)); p.stab(S); p.fin(F); p.lights(W, 19.9)
    if p.hi: deck(p)
    p.beside(SX, lambda: p.fuselage(SPON, chart='spon', nq=34, gap=.4))
    for X, y, ch, seg, nm in ((IX, IY, '', 'wingInR', 'propR'), (OX, OY, 'O', 'wingOutR', 'propOR')):
        C, N = cowl(y), core(y)
        def draw():
            p.cowl(C, lip=.90, deep=.12, chart='cowl'+ch, seg=seg, nq=28); p.fuselage(N, chart='nac'+ch, seg=seg, cap=False, gap=.4, nq=32); p.loft([(NZ-.12, 0, y-.66, .30, .15, 2.6), (NZ-.35, 0, y-.67, .345, .185, 2.6), (NZ-.9, 0, y-.66, .36, .19, 2.6), (NZ-1.7, 0, y-.62, .30, .16, 2.6)], 'upper', seg, half=False, mouth=.022, n=22 if p.hi else 8)
            p.w(facing(sheet([[(.30*k*math.cos(t), y+.20+.17*k*math.sin(t), z) for t in np.linspace(0, 2*PI, 25)] for k, z in ((1.12, 1.0), (1.08, .62), (1., .60), (.95, 1.0))]), lambda m: np.where((np.hypot(m[:, 0]/.30, (m[:, 1]-y-.20)/.17) > 1.03)[:, None], 1, -1)*(m-A([0, y+.20, 0]))*[1, 1, 0]+[0, 0, -.05]), 'exhaust', seg, 40, 3); p.w(facing(fan(A([0, y+.20, .98]), [(.30*math.cos(t), y+.20+.17*math.sin(t), .98) for t in np.linspace(0, 2*PI, 25)]), (0, 0, -1)), None, seg, tag=22)
            if p.hi:
                for sx in (-1, 1): p.w(box((sx*.525, y+.15, 4.4), (.05, .16, .5)), None, seg, tag=22)
        p.beside(X, draw); pc = (X, y, NZ+.22); p.rotor(nm, pc, (0, 0, 1), 2.06, 6, .40, .36, 1, hub=(.30, .12), sweep=.34, tipw=1.1, coll=.60, twist=.50, sw='rotor', tip='rotor', cuff=.07, half=True, taper=lambda q: .92+.32*math.sin(PI*min(1, q*1.05))-.45*q**4, tab=False)
        p.h(lathe([(0, .62), (.10, .60), (.21, .50), (.31, .32), (.365, .08), (.375, -.17), (0, -.18)], pc, 'z', 26 if p.hi else 9), 'spinner_', nm, 50)
    # her tanks, between the engines, on their pylons
    x = 7.52; y = 3.62; p.loft([(z, x, y, r, r, 2) for z, r in ((5.9, .03), (5.75, .16), (5.3, .36), (4.6, .52), (3.6, .61), (1.6, .61), (.4, .50), (-.7, .28), (-1.45, .04))], 'upper', 'wingOutR', n=30 if p.hi else 9); p.loft([(4.35, x, 4.32, .03, .30, 3), (3.9, x, 4.32, .13, .36, 3), (1.4, x, 4.32, .13, .36, 3), (.5, x, 4.30, .03, .30, 3)], 'upper', 'wingOutR', n=14)
    H = p.H; p.H = Soup(); mz = [gunport(p, z, y, .55, .55, True) for z, y in GUNS]+[gunport(p, *G30, .34, .42, False)]; a = p.H; p.H = H; a.done(); p.W.add(a.P, a.N, a.G, a.S, a.M, a.U); p.meta['muzzles'] = [[round(float(v), 3) for v in m] for m in mz]; print('muzzles', p.meta['muzzles']) if p.hi else 0
    # her eyes: a ball under her chin, one on her port cheek; aerials, jammers, what steers the flares
    f = lambda T, sw='upper', seg='body', **k: p.w(T, sw, seg, **k)
    p.ball_turret((0, .50, 12.1), .30, look=(1, -.35, .1), sw='gunmetal'); f(lathe([(.33, -.10), (.36, .0), (.36, .35)], (0, .56, 12.1), 'y', 24 if p.hi else 8)); p.aside(2.40, lambda: (p.ball_turret((0, 1.05, 5.55), .25, look=(1, -.3, 0), sw='gunmetal'), p.w(lathe([(.26, .02), (.29, .10), (.29, .50)], (0, 1.05, 5.55), 'y', 22 if p.hi else 8), 'upper')))
    p.pod(9.9, 11.6, 0, 4.76, .42, .12, half=False, pw=3); p.pod(7.0, 8.9, 0, 4.79, .46, .26, half=False, pw=2.6, fore=.35); p.pod(-3.2, -1.2, 0, 4.90, .40, .22, half=False, pw=2.6, fore=.35); p.pod(-12.9, -10.9, .72, 4.52, .16, .16, seg='tail'); p.loft([(-14.55, 0, 4.86, .13, .13, 2), (-14.95, 0, 4.86, .12, .12, 2), (-15.02, 0, 4.86, .05, .05, 2)], 'radome', 'tail', half=False, n=18)
    p.loft([(-10.5, 0, 11.75, .05, .05), (-10.9, 0, 11.78, .13, .12), (-12.4, 0, 11.78, .13, .12), (-13.2, 0, 11.74, .03, .03)], 'upper', 'tail', half=False, n=16)
    if p.hi:
        for z, h, c in ((6.2, .42, .40), (-5.0, .40, .38), (-6.4, .30, .3)): p.blade_aerial((0, float(BODY.top(z, 0))-.02, z), h, c)
        for z, h, c in ((10.9, -.34, .36), (9.4, -.26, .30), (8.4, -.34, .34), (6.4, -.26, .30)): p.blade_aerial((0, float(BODY.low(z, 0))+.02, z), h, c)
        for y in (2.05, 1.75): xx = float(BODY.side(13.5, y)); p.h(tube([(xx-.02, y, 13.5), (xx+.14, y, 13.55), (xx+.14, y, 13.85)], .016, 8), 'metal', tag=7)
        for q in (5.6, 9.0, 13.6, 16.2, 18.4): p.hinges(W, (q,), FLAP if q < 12.4 else AIL, lambda x: 'wingInR' if x < CLIP else 'wingOutR', 'lower', r=.06, long=.7)
        for z in (3.1, 1.2): [p.h(beam((SX+.945, .98+dy, z-.62), (SX+.945, .98+dy, z+.62), (1, 0, 0), .02, .012), 'frame') for dy in (0, .5)]
        z = 10.05; xx = lambda y: float(BODY.side(z, y)); p.oneside(lambda: [p.h(tube([(xx(y)+.01, y, z-.40), (xx(y)+.05, y, z-.34), (xx(y)+.05, y, z-.16), (xx(y)+.01, y, z-.10)], .012, 6), 'metal', tag=7) for y in (1.8,)], False)
    p.meta.update(place=(0, 0), span=40.41, length=29.79, mid=0, tip=(19.9, 5.5, 2.8), cuts=dict(root=ROOT, clip=CLIP, tail=-6.9, y=4.7, z=2, ty=4.7), nose=(0, 2.31, 14.98), exhaust=[], eye=(.72, 3.72, 12.26), gloss=.22)
G1 = hx(0x5f666c); DK = hx(0x24282b); CODE = [sk.text_mask(t, squeeze=.9) for t in ('AFSOC', '13-5783', 'U.S. AIR FORCE')]
class Paint(sk.Paint):
    UP = G1; LOW = G1*1.02; wear = .5; SW = dict(upper=G1, lower=G1*1.02, radome=G1*.82, frame=G1*.9, gunmetal=hx(0x292c2f), rotor=hx(0x1f2123), rotortip=hx(0x8b8d8a), spinner_=hx(0x2c3034), exhaust=hx(0x4a433c), lining=hx(0x4d5550), drab=hx(0x4c5341), screen=hx(0x24433a), duct=hx(0x3a3e42), leather=hx(0x3a2c22))
    frames = (13.75, 13.1, 11.2, 10.6, 9.5, 8.4, 7.2, 6.0, 4.75, 3.6, 2.3, 1.0, -.3, -1.6, -3.0, -4.7, -5.8, -6.9, -8.0, -9.2, -10.4, -11.6, -12.8, -14.0); stringers = ((-1.9, -8, 12), (-1.1, -12, 13), (-.3, -13, 13), (.6, -13, 12), (1.4, -12, 11.4), (2.1, -11, 11)); belts = tuple(np.arange(-14.5, 13.8, .55)); boxes = ((9.0, 9.4, -.6, -.2), (8.6, 9.2, .8, 1.2), (-5.4, -4.8, .4, .8), (11.4, 11.9, -1.2, -.8))
    def on_fus(s, k):
        k.mix(G1*.84, k.edge(13.30+.25*np.clip(k.y-2.6, -1, 1)-k.z, .01)); s.fuselage(k); g = 1 if not k.right else -1; k.mix(DK, sk.stamp(CODE[2], k.t+8.55*g, k.y, .30, 0, 3.75)); sk.star(k, k.t-5.35*g, k.y-3.75, .46, blue=DK, white=G1, bars=True)
        if not k.right: k.line(np.maximum(np.abs(k.z-10.05)-.47, np.abs(k.y-1.86)-1.0))
        k.line(np.maximum(np.abs(k.z+4.35)-.55, np.abs(k.y-3.35)-.72), k.right); lo = k.n[:, 1] < -.3; [k.line(k.z-z, lo) for z in (-2.45, -5.9, -10.1)]; k.line(k.x-1.45, lo & (k.z < -2.45) & (k.z > -9.6)); k.line(np.maximum(np.abs(k.z-10.95)-.85, np.abs(k.x)-.52), lo); k.streak += .22*sk.fbm(k.p*[1, .25, .8], 1.2, 5)
        if k.right:       # shaded off her port side, where the guns are: none of theirs here
            for z, y in GUNS+(G30,): k.ao = np.maximum(k.ao, .92*np.clip((1.75-np.maximum(np.abs(k.z-z), np.abs(k.y-y)))/.35, 0, 1))
        if not k.right: [k.mix(sk.SOOT, np.clip(1-np.hypot((k.z-z)/1.1, (k.y-y)/.9), 0, 1)*.55) for z, y in GUNS+(G30,)]
    def on_spon(s, k): k.c[:] = G1; [k.seam(k.z-z, k.v) for z in (4.8, 3.95, 2.15, .4, -.6)]; [k.rivets(k.z-z, k.v, off=0) for z in (4.4, 3.4, 2.7, 1.5, .9, -.2)]; k.line(k.y-1.52, (k.z > .4) & (k.z < 3.95)); k.line(k.y-2.3); k.streak += .3*np.clip((1.4-k.y)/.7, 0, 1)
    def nacs(s, k, y): k.c[:] = G1; [k.seam(k.z-z, k.v) for z in (5.05, 4.1, 3.0, 2.1)]; [k.line(k.v-v, k.z > 2.1) for v in (-.55, .15, .9)]; [k.rivets(k.z-z, k.v, off=0) for z in (4.6, 3.5, 2.6)]; s.soot(k, 1.7, y+.25, .3, 1.6, amount=1.); k.mix(hx(0x3a3531), np.clip((1.45-k.z)/.45, 0, 1)*.7)
    def on_nac(s, k): s.nacs(k, IY)
    def on_nacO(s, k): s.nacs(k, OY)
    def on_cowl(s, k): k.c[:] = G1; k.mix(DK, k.edge(NZ-.09-k.z, .004)*.8)
    def on_cowlO(s, k): s.on_cowl(k)
    def panels(s, k):
        x = np.clip(k.x, W.root, W.tip-.1); c = (W.le(x)-k.z)/np.maximum(W.ch(x), .1); [k.line((c-q)*W.ch(x)) for q in (.15, .38, .60)]; [k.seam(k.x-q, k.z) for q in (2.2, 3.7, 6.2, 7.45, 8.9, 11.4, 12.4, 14.2, 16.0, 17.8, 19.5)]
    def wingp(s, k, up): s.surf(k, W, up, ribs=np.arange(2.2, 20, .62), flap=(2.3, 12.3, FLAP), ail=(12.5, 19.2, AIL)); s.panels(k)
    def on_wingU(s, k):
        s.wingp(k, True); sk.star(k, k.x-16.8, k.z-2.95, .62, blue=DK, white=G1, bars=True, on=None if not k.right else 0.*k.x)
        for X in (IX, OX): k.mix(hx(0x2b2724), np.exp(-((k.x-X)/.38)**2)*np.clip((2.2-k.z)/2.5, 0, 1)*.45)
    def on_wingL(s, k): s.wingp(k, False); sk.star(k, k.x-16.8, k.z-2.95, .62, blue=DK, white=G1, bars=True, on=None if k.right else 0.*k.x)
    def on_stabU(s, k): s.stab(k, S, True, [(0, -12.35), (8, -12.0)], ribs=.6); [k.line(((S.le(np.clip(k.x, .3, 7.9))-k.z)/S.ch(np.clip(k.x, .3, 7.9))-q)*3) for q in (.2, .5)]
    def on_stabL(s, k): s.on_stabU(k)
    def on_fin(s, k): s.fin(k, F, [(4.8, -12.45), (11.8, -12.32)], ribs=.55); g = 1 if not k.right else -1; k.mix(DK, sk.stamp(CODE[0], k.t-(11.0)*g, k.y, .52, 0, 8.9)); k.mix(DK, sk.stamp(CODE[1], k.t-10.7*g, k.y, .32, 0, 8.05)); [k.line(k.y-y) for y in (5.7, 7.4, 9.3, 10.9)]; [k.line(k.z+z+.495*(k.y-6)) for z in (9.0, 10.2)]
