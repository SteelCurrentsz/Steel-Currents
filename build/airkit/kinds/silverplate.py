"""Boeing B-29 Superfortress of the 509th, her forward bay rebuilt for the one weapon: Silverplate, with the turrets the
game gives her. Off Boeing's published sizes (43.05 x 30.18 m, airscrews 5.05 m), three-views and photographs."""
from heavy import *
import skin as sk
from skin import hx
from kinds.fortress import plates, STAR
CY = -.575
R_ = lambda z, t, b, h, m=CY: (z, t, b, h, m, 2, 2)
BODY = Body([R_(10.22, .165, -1.30, .745, -.56), R_(10.0, .305, -1.446, .895), R_(9.5, .528, -1.67, 1.10), R_(9.0, .67, -1.830, 1.255), R_(8.5, .775, -1.94, 1.36), R_(8.0, .855, -2.01, 1.435), R_(7.25, .915, -2.065, 1.48), R_(6.0, .945, -2.09, 1.51), R_(4.8, .955, -2.095, 1.52), R_(0, .955, -2.095, 1.52), R_(-3, .955, -2.08, 1.51), R_(-5, .955, -1.99, 1.47, -.52), R_(-7, .945, -1.80, 1.36, -.43), R_(-8.5, .93, -1.61, 1.265, -.34), R_(-10, .905, -1.42, 1.16, -.26), R_(-12, .87, -1.14, 1.00, -.13), R_(-14, .845, -.85, .85, 0), R_(-16, .84, -.555, .70, .14), R_(-17.6, .855, -.335, .585, .26), R_(-18.5, .87, -.21, .515, .33), R_(-19.02, .87, -.135, .465, .37)])
NOSE = Body([R_(10.69, -.45, -.62, .03, -.535), R_(10.67, -.37, -.71, .17, -.535), R_(10.60, -.22, -.87, .34, -.54), R_(10.48, -.06, -1.04, .505, -.545), R_(10.34, .075, -1.195, .64, -.55), R_(10.21, .172, -1.308, .752, -.56)])
HOODT = Body([(-17.2, .90, .4, .10, .7, 2.2, 2), (-17.7, 1.58, .4, .34, .75, 2.4, 2), (-18.0, 1.70, .4, .43, .8, 2.7, 2), (-18.5, 1.72, .4, .455, .8, 2.8, 2), (-18.92, 1.70, .35, .455, .75, 2.8, 2), (-19.02, 1.55, .3, .44, .7, 2.6, 2)])
IX, IY, IZ, OX, OY, OZ = 4.29, -.45, 4.20, 9.49, 0., 3.60
def cowl(z, y): return Body([(z, y+.50, y-.76, .60, y-.08, 2, 2.1), (z-.03, y+.585, y-.865, .685, y-.08, 2, 2.1), (z-.12, y+.645, y-.95, .75, y-.08, 2, 2.1), (z-.32, y+.70, y-1.05, .805, y-.08, 2, 2.1), (z-.75, y+.755, y-1.17, .85, y-.08, 2.05, 2.2), (z-1.32, y+.78, y-1.245, .87, y-.08, 2.1, 2.2)])
def nac(z, y, inner):
    r = [(z-1.30, y+.74, y-1.205, .83, y-.08, 2.1, 2.2), (z-2.0, y+.74, y-1.28, .875, y-.08, 2.1, 2.2), (z-2.8, y+.68, y-1.27, .87, y-.08, 2.1, 2.2)]
    if inner: r += [(z-4.0, y+.55, y-1.21, .82, y-.1, 2.1, 2.2), (z-5.4, y+.40, y-1.03, .70, y-.12, 2, 2.2), (z-6.8, y+.22, y-.76, .50, y-.12, 2, 2.1), (z-7.7, y+.10, y-.55, .27, y-.15, 2, 2), (z-8.2, y-.08, y-.30, .04, y-.2, 2, 2)]
    else: r += [(z-3.4, y+.56, y-1.17, .78, y-.08, 2.1, 2.1), (z-4.1, y+.42, y-.97, .57, y-.1, 2, 2), (z-4.9, y+.24, y-.70, .32, y-.15, 2, 2), (z-5.5, y-.1, y-.42, .05, y-.25, 2, 2)]
    return Body(r)
ROOT, CLIP = 1.44, 11.6
W = Surf([(1, 1.99), (8.6, 1.13), (21, -.37), (22, -.49)], [(1, -3.38), (4.3, -3.38), (5.8, -3.13), (21, -2.72), (22, -2.69)], [(1, -.62), (22, .93)], [(1, .205), (9.5, .165), (21.5, .10)], ROOT, 21.525, CLIP, (19.9, -1.55, 2.5, 2.5), 2.5, .09, extra=(4.3, 9.5))
S = Surf([(0, -14.45), (6.1, -16.02), (7, -16.25)], [(0, -18.2), (6.1, -17.62), (7, -17.52)], [(0, .66), (7, .66)], [(0, .125), (7, .10)], .45, 6.55, None, (5.2, -16.85, 2.3, 2.3), 0, 0, 0)
F = Fin([(.80, -8.6), (.95, -9.0), (1.06, -9.5), (1.2, -10.25), (1.45, -11), (1.67, -11.5), (1.92, -12), (2.2, -12.5), (2.56, -13), (2.98, -13.5), (3.48, -14), (4.09, -14.5), (4.87, -15), (5.4, -15.25), (5.93, -15.52), (6.7, -15.8)], [(.8, -18.9), (1.72, -18.92), (5.3, -18.20), (6.7, -17.92)], .82, 6.60, (5.45, -16.75, 2.2, 2.2), [(.8, .010), (1.2, .022), (2, .05), (3, .085), (6.6, .10)])
AIL = [(13.6, -2.42), (20.6, -2.12)]; FLAP = [(1.6, -2.0), (13.5, -2.20)]
INFO = dict(R=2.53); OWN = dict(fin=(1, 2.2, 6.0), fus=(2, -12.6, -7.6), wingU=(0, 14.2, 18.8), wingL=(0, 14.2, 18.8)); FINE = dict(cowl=.8, nac=.7, nacO=.7, blade=.7, bladeB=.5)
SIDE = [((10.10, 9.56), (-.31, -.20), (.10, .215)), ((9.46, 9.02), (-.185, -.125), (.235, .30)), ((8.92, 8.50), (-.115, -.075), (.315, .36)), ((8.40, 8.00), (-.06, -.045), (.375, .405)), ((10.10, 9.56), (.13, .245), (.22, .37)), ((9.46, 9.02), (.27, .335), (.41, .52)), ((8.92, 8.50), (.355, .40), (.55, .64))]
def windows(p):
    for (a, b), (la, lb), (ha, hb) in SIDE: p.window([(b, lb), (a, la), (a, ha), (b, hb)], 'side', .030)
    for a, b in ((10.10, 9.56), (9.46, 9.02)): p.window([(0, b), (.19, b), (.19, a), (0, a)], 'top', .030, lim=(1, -.5, 2))
    p.window([(.02, 10.05), (.02, 9.62)][:1]+[(.02, 9.62), (.42, 9.62), (.36, 10.05)], 'low', .030)
    p.window(disc(-6.35, -.42, .40, 28), 'side', .05, glass=False); p.window(disc(0, -6.05, .27, 24), 'top', .04, glass=False, lim=(1, .4, 2)); p.window(disc(0, 4.18, .24, 24), 'top', .035, glass=False, lim=(1, .4, 2))
    p.window(rounded(5.74, 6.08, -.14, .14, .04), 'side', .024); p.window(rounded(-12.44, -11.92, -.62, -.22, .06), 'side', .026)
    for z0, z1 in ((-18.43, -18.04),): p.window(rounded(z0, z1, 1.08, 1.54, .04), 'side', .026, only=('hoodt',))
    p.window([(-18.90, 1.24), (-18.55, 1.24), (-18.55, 1.50), (-18.90, 1.58)], 'side', .024, only=('hoodt',)); p.window([(.03, 1.10), (.30, 1.10), (.28, 1.48), (.03, 1.52)], 'back', .026, only=('hoodt',))
def build(p):
    B0, B1, BX = .30, 4.62, .88
    p.fuselage(BODY, tail=-10.3, doors=[(B0, B1, BX, 'bayR')], nq=52, gap=.36, cap=False); p.well_(BODY, B0, B1, BX, .20, step=.5); p.bombdoors(BODY, B0, B1, BX, 1.55); windows(p)
    p.glazed(NOSE, hoops=(10.215, 10.52), runs=[(q, 10.215, 10.66) for q in (0, .28, .56, .84, 1.16, 1.44, 1.72, 2.)], r=.017, n=48, cap=True)
    p.wing(W, body=BODY, fillet=dict(aft=-.45, fore=.12, up=.18, dn=.16, bulge=.30)); p.hinges(W, (14.6, 16.6, 18.6, 20.2), AIL, lambda x: 'wingOutR', 'lower')
    for x, y, z, ch, inner, seg, nm in ((IX, IY, IZ, 'nac', 1, 'wingInR', 'propR'), (OX, OY, OZ, 'nacO', 0, 'wingInR', 'propOR')):
        C, N = cowl(z, y), nac(z, y, inner)
        def draw():
            p.fuselage(N, chart=ch, seg=seg, cap=False, gap=.4, nq=30); p.cowl(C, lip=.87, gills=(20, .32, .04, .045, 1.45), engine=dict(z=z-.40, r=.62, n=9, rows=2, y=y, hub=.26), seg=seg, nq=36)
            if p.hi:
                p.w(facing(sheet([[(a, y-1.02+.20*(1-(a/.5)**2)**.5*q, z-.10) for a in np.linspace(-.46, .46, 11)] for q in (0, .5, 1)]), (0, 0, 1)), None, seg, tag=22)
                for sx in (-1, 1): p.w(lathe([(0, .02), (.13, .02), (.17, -.01), (.165, -.05), (.05, -.06), (0, -.07)], (0, 0, 0), 'x', 20)*[sx, 1, 1]+[sx*float(N.side(z-2.75, y-.58)), y-.58, z-2.75], 'exhaust', seg, 40, 3); [p.w(beam((sx*(float(N.side(z-1.75-.09*i, y-.75))+.004), y-.95, z-1.75-.09*i), (sx*(float(N.side(z-1.75-.09*i, y-.55))+.004), y-.55-.05*i*0, z-1.75-.09*i), (sx, 0, 0), .035, .016), 'exhaust', seg) for i in range(6)]
                p.w(tube([(0, y+.70, z-1.8), (0, y+.80, z-1.9), (0, y+.80, z-2.2), (0, y+.70, z-2.4)], [.05, .10, .10, .04], 12), 'upper', seg, 60)
        p.beside(x, draw); p.prop((x, y, z+.17), 2.53, 4, chord=.40, root=.32, tip=.62, half=True, name=nm); p.h(lathe([(0, .20), (.115, .19), (.13, .30), (.12, .52), (.07, .60), (0, .62)], (x, y, z+.17), 'z', 18), 'hub', nm, 45, 7)
    p.lights(W, 20.6); p.stab(S); p.fin(F); p.fuselage(HOODT, chart='hoodt', seg='tail', gap=.2, nq=30, cap=False)
    # the four barbettes, and the tail's
    def barb(name, z, y, up, four=False, home=0.):
        sg = 1 if up else -1; c = A([0, y, z]); q = 34 if p.hi else 12; r = .66 if four else .60; h = .40 if four else .34; T = lathe([(r+.05, -.12), (r+.035, .0), (r, .10), (r*.90, h*.72), (r*.62, h*.95), (r*.3, h), (0, h)], (0, 0, 0), 'y', q)*[1, sg, 1.12]; T = T if up else T[:, ::-1]; p.w(T+c, 'upper', 'gun_'+name, 55); p.w(facing(lathe([(r+.13, -.06), (r+.12, .015), (r+.05, .03)], (0, 0, 0), 'y', q)*[1, sg, 1.1]+c, (0, sg, 0)), 'upper', 'body', 50); d = math.cos(home)
        for x in ((-.30, -.11, .11, .30) if four else (-.20, .20)):
            p.fifty((x, y+sg*.17, z+d*.56), .95, 'gun_'+name, (0, 0, d))
            if p.hi: p.w(facing(fan(A([x, y+sg*.19, z+d*(r*1.12-.02)]), [(x+.055*math.cos(t), y+sg*.19+.10*math.sin(t), z+d*(r*1.10-.03-.10*math.sin(t)*0)) for t in np.linspace(0, 2*PI, 15)]), (0, 0, d)), None, 'gun_'+name, tag=22)
        p.turret(name, c, home, 1.45)
    barb('upper', 6.18, .925, True, True); barb('lower', 5.90, -2.06, False); barb('aftupper', -7.58, .92, True, home=PI); barb('aftlower', -13.25, -.94, False, home=PI)
    c = A([0, .40, -19.02]); p.turret('tail', c, PI, 1.0); T = lathe([(0, .44), (.20, .41), (.36, .28), (.44, .10), (.46, 0), (.455, -.12)], (0, 0, 0), 'z', 34 if p.hi else 12)[:, ::-1]*[1, 1.12, -1.]+c; p.w(T, 'upper', 'gun_tail', 60)
    for x in (-.14, .14): p.fifty((x, .42, -19.36), .95, 'gun_tail', (0, 0, -1)); p.w(lathe([(.0, .07), (.055, .06), (.075, 0), (.07, -.06)], (0, 0, 0), 'z', 14)*[1, 1, -1][::1]+[x, .42, -19.42], 'gunmetal', 'gun_tail', 50)
    if p.hi:
        for sx in (1, -1): p.w(lathe([(.41, 0), (.39, .14), (.31, .26), (.18, .33), (0, .355)], (0, 0, 0), 'x', 26)*[sx, 1, 1][::1]+[sx*(float(BODY.side(-6.35, -.42))-.02), -.42, -6.35], None, 'body', 70, 2)
        for z, r, h in ((-6.05, .265, .24), (4.18, .235, .22)): p.w(lathe([(r, -.04), (r*.97, h*.4), (r*.72, h*.80), (r*.38, h*.97), (0, h)], (0, float(BODY.top(z)), z), 'y', 24), None, 'body', 70, 2)
        p.loft([(3.35, 0, 1.12, .02, .02), (3.22, 0, 1.12, .085, .10), (3.0, 0, 1.12, .10, .11), (2.7, 0, 1.12, .05, .06), (2.5, 0, 1.12, .01, .01)], 'gunmetal', half=False); p.mast((0, .93, 3.0), (0, 1.06, 3.0), .12, .035); p.wire((0, 1.20, 3.0), (0, 6.55, -16.7)); [p.w(tube([(sx*.9, float(BODY.top(z, .9)), z), (sx*.9, float(BODY.top(z, .9))+.5, z-.05)], .012, 6), 'metal') for sx, z in ((1, 2.2), (-1, 1.0))]
        p.pitotnose = [p.w(tube([(sx*.92, -1.15, 9.45), (sx*1.08, -1.24, 9.5), (sx*1.08, -1.24, 9.85)], .014, 8), 'metal', tag=7) for sx in (1, -1)]
        for x in (-.24, .24): p.w(tube([(x*0, .80, 6.7)]*2, .001, 3), 'metal') if False else 0
        # the radar's flat dome between her bays
        p.w(lathe([(.42, .05), (.415, -.10), (.34, -.20), (.18, -.25), (0, -.26)], (0, -2.09, -.75), 'y', 28), 'gunmetal', 'body', 60)
    p.meta.update(place=(.30, 0), span=43.05, length=30.18, mid=0, tip=(21.2, .9, -1.4), cuts=dict(root=ROOT, clip=CLIP, tail=-10.3, y=-.4, z=-.6, ty=-.2), nose=(0, -.53, 10.69), exhaust=[], gloss=.70, eye=(.62, .05, 8.4), weapon=dict(kind='fatman', at=(0, -1.02, 2.46), len=3.25, r=.76))
NUM, SER, BIG = sk.text_mask('82', squeeze=.85), sk.text_mask('46292', squeeze=.85), sk.text_mask('R', squeeze=1.)
ALU = hx(0xb0b4b6)
class Paint(sk.Paint):
    UP, LOW = ALU, ALU; BLADE = hx(0x1d1d1f); TIP = hx(0xd0a22a); OD = hx(0x3b3e30); SW = dict(cowl=hx(0x9a9ea0), bay=hx(0x8c9091), hub=hx(0x777a7d), frame=hx(0x90969a), gunmetal=hx(0x3a3c40), pane=hx(0x33444c))
    frames = (10.22, 9.52, 8.96, 8.45, 7.7, 6.9, 5.45, 4.75, 3.7, 2.4, 1.2, .15, -.9, -1.9, -3.2, -4.4, -5.65, -7.0, -8.3, -9.4, -10.3, -11.5, -12.7, -13.9, -15.1, -16.3, -17.4, -18.4); stringers = ((-1.75, -9, 8), (-1.05, -18, 9.9), (-.35, -18, 9.9), (.45, -18, 9.9), (1.25, -18, 9), (1.95, -9, 8)); belts = tuple(np.arange(-17.9, 9.8, .62)); boxes = ((-11.55, -10.85, -.2, .9), (-2.6, -1.9, .3, .8)); wear = .6
    def on_fus(s, k):
        plates(k, k.z, k.v, s.frames, (-1.75, -1.05, -.35, .45, 1.25, 1.95), .05); s.fuselage(k); g = 1 if not k.right else -1; k.mix(s.OD, k.edge(np.maximum(np.maximum(np.abs(k.x)-.40, 8.05-k.z), .3-k.y), .02)*(k.z < 8.95))
        sk.star(k, k.t-10.35*g, k.y+.18, .56, bars=True, **STAR); k.mix(sk.SOOT, sk.stamp(NUM, k.t-8.45*g, k.y, .92, 0, -.32)); d = np.maximum(np.abs(k.z+3.6)-1.92, np.abs(k.x)-.88); k.line(d, k.n[:, 1] < -.2); k.line(k.x, (k.n[:, 1] < -.2) & (np.abs(k.z+3.6) < 1.92))
        for z in (IZ+.17,): k.mix(hx(0xb7281f), k.edge(np.maximum(np.abs(k.z-z)-.018, np.abs(k.y+.45)-1.1))*.85)
    def on_hoodt(s, k): k.seam(k.z+18.0, k.v); k.seam(k.z+18.5, k.v)
    def nacs(s, k, z, y, x): plates(k, k.z, k.v, (z-1.9, z-2.8, z-4.2, z-5.8), (-.9, 0, .9), .05); [k.seam(k.z-q, k.v) for q in (z-1.9, z-2.8, z-4.2, z-5.8)]; [k.line(k.v-v, k.z > z-5.8) for v in (-.95, 0, .95)]; s.soot(k, z-2.8, y-.58, .18, 3.0, 0, .06, amount=1.0); k.line(k.x-x, (k.n[:, 1] < -.3) & (k.z < z-2.6))
    def on_nac(s, k): s.nacs(k, IZ, IY, IX)
    def on_nacO(s, k): s.nacs(k, OZ, OY, OX)
    def on_cowl(s, k): k.c[:] = ALU; z = np.where(k.x > 7, k.z-OZ, k.z-IZ); k.seam(z+.75, k.v); k.seam(z+.14, k.v); [k.line(k.v-v) for v in (-1.2, -.4, .4, 1.2)]; s.K and k.mix(s.OD, k.edge(np.maximum(np.where(k.x > 7, OY, IY)+.52-k.y, k.x-np.where(k.x > 7, OX, IX)-.4), .02))
    def pl(s, k): x = np.clip(k.x, ROOT, 21.4); plates(k, k.x, (W.le(x)-k.z)/np.maximum(W.ch(x), .1), np.arange(1.5, 21, 1.9), (.13, .37, .62), .05)
    def on_wingU(s, k):
        s.pl(k); s.surf(k, W, True, ribs=np.arange(1.9, 21, .52), ail=(13.6, 20.6, AIL), flap=(1.6, 13.5, FLAP)); s.tread(k, 1.5, 2.2, -2.2, .9); sk.star(k, k.x-16.4, k.z+1.0, .92, bars=True, **STAR) if not k.right else None; s.boot(k, W, 1.6, 20.4)
        for x in (IX, OX): k.streak += np.exp(-((np.abs(k.x-x)-.75)/.22)**2)*np.clip((.9-k.z)/.8, 0, 1)*.55
    def on_wingL(s, k):
        s.pl(k); s.surf(k, W, False, ribs=np.arange(1.9, 21, .52), ail=(13.6, 20.6, AIL), flap=(1.6, 13.5, FLAP)); sk.star(k, k.x-16.4, k.z+1.0, .92, bars=True, **STAR) if k.right else None; s.boot(k, W, 1.6, 20.4)
    def boot(s, k, W, a, b, w=.20): q = W.le(np.clip(k.x, W.root, W.tip-.01))-k.z; k.mix(hx(0x232324), k.edge(np.maximum(q-w, np.maximum(a-k.x, k.x-b))))
    def on_stabU(s, k): plates(k, k.x, k.z, np.arange(.5, 7, 1.2), (-16.6,), .05); s.stab(k, S, True, [(0, -17.05), (7, -17.05)], ribs=.44); s.boot(k, S, .7, 5.7, .13)
    def on_stabL(s, k): plates(k, k.x, k.z, np.arange(.5, 7, 1.2), (-16.6,), .05); s.stab(k, S, False, [(0, -17.05), (7, -17.05)], ribs=.44); s.boot(k, S, .7, 5.7, .13)
    def on_fin(s, k):
        plates(k, k.y, k.z, (1.9, 2.9, 3.9, 4.9, 5.8), (-17., -15.6, -14.2), .05); s.fin(k, F, [(.8, -16.97), (5.2, -16.97), (6.02, -17.1), (6.03, -19)], ribs=.45); g = 1 if not k.right else -1; u = k.t-16.45*g; d = np.hypot(u, k.y-4.35); k.mix(sk.SOOT, k.edge(np.abs(d-.80)-.085)); k.mix(sk.SOOT, sk.stamp(BIG, u, k.y, .95, 0, 4.35)); k.mix(sk.SOOT, sk.stamp(SER, k.t-16.5*g, k.y, .42, 0, 2.75))

# ---- what a man walks through ----
import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off wartime photographs: the quilted pressure cabins fore and aft and the padded tunnel over the bays
    that joins them, pilots either side of the bombardier's way, the engineer with his back to the co-pilot, the gunnery
    chair under its blister, and the cold tail past the after door."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = {**cb.FINE, 'lin': .9, 'tun': .55}; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x59614a); FLOOR = hx(0x5f635e); WALL = hx(0x5b6350); deck = 'dots'; quilt = .36; quiltz = (-11.6, 9.0); frames = tuple(np.arange(-18, -11.6, .55)); stringers = (-.9, -.5, -.1, .3, .7); SW = dict(seat=hx(0x4c543f), rib=hx(0x646b55), panel=hx(0x1c1d1f))
        def zone(s, k): k.mix(hx(0x8b8f8c), k.edge(k.z+11.62, .02))
    @staticmethod
    def build(p):
        p.meta['place'] = (.30, 0); B = BODY; windows(p); FL = -1.22; T0, T1, TY, TR = -5.70, 4.76, .555, .345; aft = [(-18.0, -.22), (-14.6, -.72), (-11.62, -1.0), (-9.7, -1.17), (-5.7, FL)]; AF = table(aft); half = lambda y: (lambda z: float(B.side(z, y))-.06); G = 'bulkF'
        p.lining(B, 4.78, 10.20, nq=60, gap=.22); p.frames(B, (9.51, 8.96, 8.45, 7.1, 5.2), .05, .03, low=lambda z: FL); p.floor(4.78, 9.72, [(4.78, FL), (9.0, FL), (9.72, FL+.10)], half(FL+.02))
        p.lining(B, -11.58, -5.70, nq=56, gap=.25); p.frames(B, (-8.0, -10.6), .05, .03); p.lining(B, -18.55, -11.66, nq=44, gap=.3); p.frames(B, np.arange(-18.3, -11.9, .55), .055, .026); p.stringers(B, (.2, .45, .7, .95, 1.2, 1.45, 1.7), -18.5, -11.7)
        # --- the bombardier in all that glass, his sight before him
        p.lay(lambda: p.stool(.40, True, r=.19), (0, FL+.05, 9.55)); p.sit((0, FL+.52, 9.50), 0, 'seated', .92, 'bombardier')
        def norden(): p.w(box((0, .10, 0), (.30, .16, .30), .1), 'black', 'in'); p.w(lathe([(0, .30), (.075, .29), (.085, .24), (.085, .10), (.11, .06), (.11, 0), (0, 0)], (0, .12, .02), 'y', 20), 'black', 'in', 50); p.w(tube([(0, .33, .02), (0, .44, -.08), (0, .45, -.09)], [.028, .024, .030], 10), 'black', 'in'); [p.knob((x, .12, -.15), .022, .03, (0, 0, -1), 'chrome') for x in (-.09, 0, .09)]; p.w(tube([(0, 0, 0), (0, -.40, 0)], .05, 12), 'metal', 'in'); p.dial((0, .19, -.152), .024, 'compass', (0, 0, -1))
        p.lay(norden, (0, FL+.55, 10.12)); p.lay(lambda: p.panel(.30, .44, [(-.07, .14, .044, 'speed'), (.07, .14, .044, 'alt'), (-.07, .02, .040, 'temp'), (.07, .02, .040, 'clock')], toggles=[(x, y) for x in np.linspace(-.10, .10, 6) for y in (-.08, -.14)]), (.52, -.72, 9.98), PI+.55); p.lay(lambda: p.box_(.22, .50, .24, knobs=3), (-.52, FL+.02, 9.75), PI-.4)
        # --- pilot and co-pilot, each with a panel, the way between them clear
        for sx, nm in ((1, 'pilot'), (-1, 'co-pilot')):
            X = sx*.66; p.lay(lambda: p.pilotseat(), (X, FL, 8.20)); p.lay(lambda: p.yoke(.66, .06, .17), (X, FL, 8.80)); p.lay(p.pedals, (X, FL, 9.14), 0, .15); p.sit((X, FL+.50, 8.18), 0, 'pilot', .95, nm)
            six = [(-.17, .07, .048, 'speed'), (-.055, .07, .048, 'horizon'), (.06, .07, .048, 'climb'), (-.17, -.05, .048, 'alt'), (-.055, -.05, .048, 'gyro'), (.06, -.05, .048, 'turn'), (.17, .07, .040, 'compass'), (.17, -.04, .040, 'mani')]
            p.lay(lambda: p.panel(.50, .34, six, toggles=[(x, -.135) for x in np.linspace(-.18, .18, 10)], chop=.06), (sx*.70, -.40, 9.22), PI, .12); p.lay(lambda: p.quadrant(.20, .52, .40, [(x, 'black') for x in (-.06, -.02, .02, .06)], top=np.linspace(-.07, .07, 5), wheel=sx > 0), (sx*.30, FL, 8.62)); p.lay(lambda: p.panel(.44, .20, [(-.12, .02, .038, 'oxy'), (0, .02, .032, 'amps')], toggles=[(x, -.06) for x in np.linspace(-.16, .16, 8)], knobs=[(.12, .03, .02)]), (sx*1.20, -.52, 8.35), -sx*PI/2, .2); p.w(box((sx*.66, FL+.72, 7.78), (.60, 1.32, .014), .03), 'armour', 'in')
        p.lay(lambda: p.panel(.36, .22, [(-.10, .03, .034, 'freq'), (.10, .03, .034, 'freq')], toggles=[(x, y) for x in np.linspace(-.14, .14, 8) for y in (-.04, -.08)]), (0, .60, 8.72), 0, -1.2)
        # --- the engineer, facing aft at a wall of gauges to starboard
        g = [(-.30+.12*i, .28-.13*j, .044, k) for j, k in enumerate(('mani', 'tach', 'temp', 'press', 'temp')) for i in range(4)]+[(.24, .28-.13*j, .044, k) for j, k in enumerate(('suck', 'oxy', 'flap', 'amps', 'clock'))]
        p.lay(lambda: p.panel(.78, .86, g, toggles=[(x, -.33) for x in np.linspace(-.32, .32, 16)]+[(x, -.38) for x in np.linspace(-.32, .32, 16)], chop=.12), (-.82, -.30, 6.70), 0, .10); p.lay(lambda: p.quadrant(.44, .52, .34, [(-.15+.05*i, 'black') for i in range(4)]+[(.08+.035*i, 'red') for i in range(4)], wheel=False), (-.82, FL, 6.95), PI); p.lay(lambda: p.stool(.42, True), (-.80, FL, 7.38), PI); p.sit((-.80, FL+.50, 7.40), PI, 'seated', .95, 'flight engineer')
        # --- navigator to port, wireless operator to starboard behind the upper turret's drum
        t = 6.18; p.w(lathe([(.62, .90), (.60, .62), (.44, .50), (.20, .46), (.14, .40), (.14, -.05), (0, -.05)], (0, 0, t), 'y', 32), 'seat', 'in', 50); p.w(lathe([(.64, .88), (.66, .80), (.62, .78)], (0, 0, t), 'y', 32), 'metal', 'in', 40, 7); [p.lay(lambda: p.radio(.16, .20, .16, 'box', feet=False), (.30*math.sin(a), .33, t+.30*math.cos(a)), a) for a in (.8, 2.4, 4.0, 5.5)]
        p.lay(lambda: p.table(1.05, .60, .74), (.98, FL, 6.75), -PI/2); p.lay(lambda: p.stool(.44), (.44, FL, 6.75), PI/2); p.sit((.44, FL+.52, 6.75), PI/2, 'seated', .94, 'navigator'); p.lay(lambda: p.panel(.40, .26, [(-.12, .03, .046, 'alt'), (0, .03, .046, 'speed'), (.12, .03, .046, 'compass')], toggles=[(x, -.08) for x in np.linspace(-.14, .14, 7)]), (1.28, -.05, 6.95), -PI/2, .15); p.lay(lambda: p.radio(.32, .28, .28, 'scope'), (1.14, FL+.76, 6.42), -PI/2-.2)
        p.lay(lambda: p.table(.80, .56, .74, chart=False), (-1.0, FL, 5.45), PI/2); p.lay(lambda: p.radio(.46, .30, .30, 'recv'), (-1.10, FL+.755, 5.62), PI/2); p.lay(lambda: p.radio(.30, .22, .28, 'recv'), (-1.10, FL+.755, 5.20), PI/2); p.lay(lambda: p.stool(.44), (-.50, FL, 5.45), -PI/2); p.sit((-.50, FL+.52, 5.45), -PI/2, 'seated', .94, 'wireless operator'); p.lay(lambda: p.radio(.52, .34, .30, 'xmit'), (.82, FL, 5.10), PI); p.lay(lambda: p.radio(.52, .34, .30, 'box'), (.82, FL+.37, 5.10), PI)
        [p.lay(lambda: p.bottle(.5, .075), (1.18, -.62+.18*i, 5.35), PI/2) for i in range(2)]; p.lay(p.extinguisher, (-1.0, FL, 6.3), PI/2); p.lay(p.pack, (.95, FL, 7.72)); [p.lay(p.lampbox, (.32, float(B.top(z, .32))-.05, z)) for z in (7.6, 5.2)]
        # --- the forward bulkhead: a round door below, shut, and the mouth of the tunnel above it
        def hatch(z, y, d, r=.44):
            T = lathe([(r+.05, .0), (r+.05, .035), (r, .05), (r-.02, .035)], (0, 0, 0), 'z', 36)*[1, 1, d]; p.w(facing(T, (0, 0, d))+[0, y, z], 'metal', 'in', 40, 7); T = lathe([(r-.01, .03), (r*.8, .075), (r*.45, .11), (0, .12)], (0, 0, 0), 'z', 32)*[1, 1, d]; p.w(facing(T, (0, 0, d))+[0, y, z], 'seat', 'in', 60); p.w(lathe([(0, .02), (.10, .015), (.115, 0)], (0, 0, 0), 'z', 20)*[1, 1, d]+[0, y+.05, z+d*.118], 'pane', 'in', 50, 7); p.w(tube([(-.14, y-.16, z+d*.115), (-.14, y-.16, z+d*.15), (.14, y-.16, z+d*.15), (.14, y-.16, z+d*.115)], .012, 6), 'metal', 'in', 60, 7); [p.w(tube([((r-.03)*math.sin(a), y+(r-.03)*math.cos(a), z+d*.03), ((r+.03)*math.sin(a), y+(r+.03)*math.cos(a), z+d*.075)], .012, 6), 'metal', 'in') for a in np.arange(.3, 6.3, PI/3)]
        def ring(z, d): p.w(tube([(TR*math.sin(a), TY+TR*math.cos(a), z+d*.03) for a in np.linspace(0, 2*PI, 33)], .028, 8, False), 'canvas', 'in', 70)
        # (their dished walls are drawn flat; the ladder up to the tunnel folds by the door)
        p.bulkhead(B, T1, (TR, TY-TR, TY+TR, TR*.999), stiff=(.62, 1.0), chart=G); hatch(T1+.016, -.62, 1); ring(T1, 1)
        for x in (.24, -.24): p.w(tube([(x, FL, T1+.34), (x, .12, T1+.10)], .014, 6), 'metal', 'in')
        for i in range(4): p.w(tube([(-.24, FL+.27*(i+1), T1+.34-.048*(i+1)), (.24, FL+.27*(i+1), T1+.34-.048*(i+1))], .013, 6), 'metal', 'in')
        TU = Body([(z, TY+TR, TY-TR, TR, TY, 2, 2) for z in (T0, 0, T1)]); i0 = p.inset; p.inset = 0.; p.lining(TU, T0, T1, nq=33, gap=.45, chart='tun'); p.inset = i0
        for z in np.arange(T0+1.0, T1-.5, 1.45): p.w(tube([((TR-.004)*math.sin(a), TY+(TR-.004)*math.cos(a), z) for a in np.linspace(0, 2*PI, 29)], .012, 6, False), 'strap', 'in', 70)
        p.w(facing(sheet([[(x, TY-math.sqrt(TR**2-x*x)+.022, z) for x in np.linspace(-.20, .20, 7)] for z in np.linspace(T0, T1, 5)]), (0, 1, 0)), 'canvas', 'in', 60); [p.w(tube([(x, TY-.02, z) for z in np.linspace(T0+.2, T1-.2, 9)], .006, 5, False), 'strap', 'in') for x in (-.325, .325)]
        p.lay(p.lampbox, (0, TY+TR-.005, -.5), scale=.55); p.lay(p.lampbox, (0, TY+TR-.005, 2.4), scale=.55); p.lay(p.lampbox, (0, TY+TR-.005, -3.4), scale=.55)
        # --- the gunners: the chair under the top blister, a sight at each side
        p.bulkhead(B, T0, (TR, TY-TR, TY+TR, TR*.999), stiff=(.62, 1.0), chart='bulk'); hatch(T0-.016, -.62, -1); ring(T0, -1); p.floor(-11.60, T0-.02, aft, lambda z: float(B.side(z, AF(z)+.03))-.07)
        for x in (.24, -.24): p.w(tube([(x, FL, T0-.30), (x, .12, T0-.10)], .014, 6), 'metal', 'in')
        for i in range(4): p.w(tube([(-.24, FL+.27*(i+1), T0-.30+.042*(i+1)), (.24, FL+.27*(i+1), T0-.30+.042*(i+1))], .013, 6), 'metal', 'in')
        def sight(): p.w(box((0, 0, 0), (.20, .16, .26), .15), 'black', 'in'); p.w(box((0, .13, .06), (.12, .09, .12), .1), 'black', 'in'); p.w(box((0, .20, .05), (.10, .07, .006)), 'clear', 'in'); [p.w(lathe([(0, .02), (.05, .018), (.055, 0), (.05, -.018), (0, -.02)], (sx*.13, 0, -.02), 'x', 14), 'metal', 'in') for sx in (1, -1)]
        c = -6.62; p.w(lathe([(0, 1.02), (.30, 1.0), (.34, .96), (.10, .92), (.09, .1), (.26, .03), (.27, 0)], (0, AF(c), c), 'y', 26), 'seat', 'in', 50); p.lay(lambda: p.pilotseat(armour=False, h=.10), (0, AF(c)+.96, c), 0) ; p.sit((0, AF(c)+1.16, c), 0, 'seated', .80, 'gunnery'); p.lay(sight, (0, .62, -5.98)); p.w(tube([(0, .74, -5.98), (0, .92, -5.98)], .02, 8), 'metal', 'in')
        for sx in (1, -1): p.lay(sight, (sx*1.02, -.44, -6.40), sx*PI/2); p.w(tube([(sx*1.02, -.52, -6.40), (sx*1.04, -.95, -6.40), (sx*1.10, AF(-6.4), -6.40)], .022, 8), 'metal', 'in'); p.lay(lambda: p.stool(.42, True, r=.17), (sx*.62, AF(-6.7), -6.75), sx*(PI/2-.3)); p.sit((sx*.62, AF(-6.7)+.50, -6.75), sx*(PI/2-.3), 'seated', .92, 'gunner'); p.lay(lambda: p.panel(.26, .20, [(-.05, .02, .036, 'oxy'), (.06, .02, .030, 'amps')], toggles=[(x, -.06) for x in (-.08, -.03, .02, .07)]), (sx*1.13, .12, -7.05), -sx*PI/2, .2)
        t = -7.58; p.w(lathe([(.56, .88), (.54, .62), (.40, .52), (.18, .48), (.12, .42), (.12, .22), (0, .22)], (0, 0, t), 'y', 30), 'seat', 'in', 50); p.w(lathe([(.58, .86), (.60, .78), (.56, .76)], (0, 0, t), 'y', 30), 'metal', 'in', 40, 7)
        p.lay(lambda: p.radio(.44, .34, .34, 'scope'), (-.92, AF(-8.6)+.62, -8.75), PI/2); p.lay(lambda: p.table(.70, .46, .62, chart=False, lamp=False), (-.86, AF(-8.7), -8.75), PI/2); p.lay(lambda: p.stool(.42), (-.42, AF(-8.7), -8.75), -PI/2); p.sit((-.42, AF(-8.7)+.50, -8.75), -PI/2, 'seated', .92, 'radar'); p.lay(lambda: p.radio(.42, .30, .30, 'xmit'), (-.92, AF(-9.4), -9.35), PI/2)
        p.w(box((.80, AF(-9)+.34, -9.2), (.50, .10, 1.70), .2), 'cushion', 'in'); p.w(box((.80, AF(-9)+.26, -9.2), (.52, .05, 1.72)), 'seat', 'in'); [p.w(box((.80, AF(-9)+.13, z), (.46, .22, .04)), 'seat', 'in') for z in (-8.5, -9.9)]; [p.lay(p.pack, (.72, AF(-10.6), z), -PI/2) for z in (-10.5, -10.95)]; [p.lay(lambda: p.bottle(.5, .075), (-.86, AF(-10.6)+.22+.18*i, -10.7), PI/2) for i in range(3)]; p.lay(p.extinguisher, (-.62, AF(-11.2), -11.3), 0); p.lay(p.lampbox, (.25, .86, -8.9))
        # --- the cold tail: her after door, the lower barbette's drum, the auxiliary engine, the gunner's box
        p.bulkhead(B, -11.62, (.34, -.98, .52, .33), stiff=(.55, .8), chart='bulk'); p.w(tube([(.30*math.sin(a), -.23+.70*math.cos(a), -11.66) for a in ()] or [(0, .6, -11.6)]*2, .001, 3), 'metal', 'in') if False else 0
        p.floor(-17.9, -11.66, aft, lambda z: min(.34, float(B.side(z, AF(z)+.03))-.07)); t = -13.25; [p.w(lathe([(.10, .55), (.12, .3), (.30, .12), (.34, 0)], (0, 0, 0), 'y', 22)*[1, 1, 1]+[sx*.52, AF(t), t], 'seat', 'in', 50) for sx in (1, -1)]
        p.lay(lambda: (p.w(box((0, .22, 0), (.34, .30, .50), .1), 'grey', 'in'), p.w(lathe([(0, .16), (.12, .15), (.13, -.15), (0, -.16)], (0, .48, .02), 'z', 18), 'black', 'in', 50), p.w(tube([(.16, .3, .1), (.24, .5, .1), (.24, .8, -.1)], .03, 8), 'metal', 'in')), (.52, AF(-14.4), -14.5)); [p.lay(lambda: p.ammo(.18, .34, .60, 'seat'), (sx*.42, AF(-15.6), -15.8)) for sx in (1, -1)]; [p.chute([(sx*.42, AF(-15.8)+.35, -16.0), (sx*.40, .32, -16.8), (sx*.30, .40, -18.0)], .085, .022) for sx in (1, -1)]
        for q in (.62, .68, .74): p.along(B, q, -18.2, -11.8, .0035, 'metal', .09, clips=0)
        for q, r, sw in ((.30, .016, 'wire'), (.35, .010, 'yellow'), (1.05, .014, 'metal')): p.along(B, q, -17.9, -11.8, r, sw, .09)
        p.bulkhead(B, -17.72, (.26, -.22, .62, .2), stiff=(.40,), chart='bulk'); p.sit((0, .62, -18.36), PI, 'seated', .78, 'tail gunner'); p.lay(lambda: p.stool(.16, False, r=.16), (0, .36, -18.36)); p.lay(sight, (0, 1.24, -18.78), PI, scale=.8); p.lining(HOODT, -18.98, -17.6, nq=30, gap=.2, chart='hoodt', q1=1.0)
        cl = lambda z: float(B.top(z))-.10
        p.ways(floor=[(-17.4, -.30), (-14.6, -.72), (-11.62, -1.0), (-9.7, -1.17), (-6.1, FL), (-5.80, TY-TR+.02), (4.86, TY-TR+.02), (5.16, FL), (9.0, FL), (9.18, FL+.05)],
            half=[(-17.4, .28), (-14, .32), (-12, .40), (-11.4, .45), (-8, .55), (-6.2, .50), (-5.9, .26), (4.95, .26), (5.2, .50), (7.6, .70), (7.9, .22), (9.0, .26), (9.18, .40)],
            ceil=[(-17.4, .62), (-14, cl(-14.)), (-9, cl(-9.)), (-6.0, .88), (-5.80, TY+TR-.03), (4.86, TY+TR-.03), (5.05, .84), (7, cl(7.)), (8.5, cl(8.5)), (9.18, cl(9.18))],
            start=(0, FL, 7.55), walls=[(-17.72, .26), (-11.62, .34), (T0, .30), (T1, .30)], things=[(-.80, 7.38, .22), (.44, 6.75, .22), (.95, 6.75, .32), (-.50, 5.45, .22), (0, -6.62, .30), (.62, -6.75, .20), (-.62, -6.75, .20), (-.42, -8.75, .20)])
