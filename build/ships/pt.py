"""Steel Currents: Naval Battles. The PT boat: an Elco 80-footer as the boats of the first squadrons
went to the Solomons, her four tubes on her deck, a twin .50 in a tub either side of her middle line
and an Oerlikon over her stern.

*Measured* off a model of the type, set to her builders' 24.4 metres: her plan, sheer and chine, where
her charthouse, cockpit, day cabin, tubs, tubes and hatches stand. *Off photographs of the type*: the
faces and frames of her cockpit, the pipe guards round her turrets, the saddles and flanges of her
Mark 18 tubes, her mufflers on the transom. *Worked out*: what stands inside her cockpit, the make of
her hatches. Metres: z from her middle, y from her waterline. The small lamp on her charthouse is the
game's own."""
from common import *
import usn_fine as uf
from parts import rudder
from fine import bend

# ---- her lines --------------------------------------------------------------------------------------------
ZC0, ZC1, ZD0, ZD1 = -11.85, 11.66, -12.23, 12.23                                       # where her chine and her deck's edge begin and end
DW = table([(-12.23, 1.93), (-11, 2.07), (-9, 2.22), (-7, 2.44), (-5, 2.63), (-3, 2.79), (-1, 2.92), (.5, 3.0), (2, 3.04), (3.5, 3.05), (5, 2.99), (6.5, 2.84), (8, 2.57), (9, 2.28), (10, 1.86), (10.6, 1.53), (11, 1.25), (11.4, .92), (11.7, .63), (12, .32), (12.23, .05)])
DY = table([(-12.23, 1.2), (-9, 1.24), (-5, 1.38), (-1, 1.57), (2, 1.71), (5, 1.83), (8, 1.94), (10, 2.01), (12.23, 2.08)])
CW = table([(-12, 1.62), (-9, 1.94), (-7, 2.16), (-4, 2.42), (-1, 2.64), (2, 2.76), (4, 2.74), (5, 2.68), (6, 2.58), (7, 2.45), (8, 2.26), (9, 1.96), (10, 1.42), (10.6, .99), (11, .67), (11.4, .28), (11.66, .05)])
CY = table([(-12, -.72), (-9, -.66), (-7, -.58), (-4, -.45), (-1, -.33), (2, -.17), (5, .04), (7, .25), (8, .39), (9, .55), (10, .73), (11, .91), (11.66, 1.02)])
K = table([(-12, -.98), (-9, -1.03), (-4, -1.08), (2, -1.1), (5, -1.09), (7, -1.05), (8, -1.0), (9, -.9), (10, -.7), (10.5, -.5), (11, -.13), (11.3, .24), (11.5, .6), (11.66, 1.02)])
D_ = lambda a: a*pi/180


def half(z, y):
    c, h = CW(z), CY(z)
    if y <= h: return max(0, .04+(c-.04)*(y-K(z))/max(1e-3, h-K(z)))
    t = (y-h)/(DY(z)-h); return lerp(c, DW(z), min(1, t))


def dk(x, z): return DY(z)+.1*min(1, DW(z)/.9)*(1-min(1, abs(x)/max(.05, DW(z)))**2)


def surf(p, G, mat, out, flip=None):
    """A skin over rows of points, wound to look the way `out` does."""
    m = len(G[0]); V = [v for r in G for v in r]; F = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(len(G)-1) for j in range(m-1)]; o = Vector(out); s = 0
    for f in F: a, b, c, d = [Vector(V[i]) for i in f]; s += (c-a).cross(d-b).dot(o)
    p.add(V, F if s > 0 else [f[::-1] for f in F], mat)


# ---- her mountings ----------------------------------------------------------------------------------------------
TUBS = [(-1.24, .7, 0), (.92, -4.85, pi)]; RT, RIM = .6, 2.9; ZO = -9.5; WELL = 1.8


def twin50(b, g):
    """Two .50 Brownings on the ring of a Scarff-like carriage: the ring on its rollers, two arched arms up from it, the cradle and its cross tube, the gunner's back rest; cooling jackets drilled, belts in their boxes, spade grips and the ring sight."""
    ty, tz = .52, .0; O = lambda r, y, t, m='grey': b.lathe([(r-t, y-t), (r+t, y-t), (r+t, y+t), (r-t, y+t), (r-t, y-t)], ax='y', seg=36, mat=m); O(.52, .035, .03); O(.52, .075, .016, 'dark')
    for a in range(12): b.cyl(.025, .04, .52*math.sin(a*pi/6), .03, .52*math.cos(a*pi/6), 'y', 8, .006, 'dark')
    for q in (-1, 1):
        b.tube(bend([(q*.5, .06, -.1), (q*.47, .3, -.08), (q*.36, ty, 0)], .12, 4), .026, 10, 'grey'); b.tube(bend([(q*.42, .06, .3), (q*.4, .26, .22), (q*.36, ty, 0)], .1, 4), .02, 8, 'grey'); b.cyl(.055, .06, q*.36, ty, 0, 'x', 14, .01, 'grey')
        b.box(.1, .05, .16, q*.5, .07, -.1, .012, 'grey')
    b.tube(bend([(-.34, .08, -.4), (-.34, .3, -.5), (.34, .3, -.5), (.34, .08, -.4)], .1, 4), .016, 8, 'grey'); b.box(.44, .17, .035, 0, .3, -.5, .014, 'canvas')
    g.tube([(-.35, ty, 0), (.35, ty, 0)], .024, 10, 'grey')
    for q in (-1, 1):
        x = q*.14; g.box(.075, .125, .6, x, ty+.03, -.14, .008, 'gun'); g.box(.06, .03, .34, x, ty+.105, -.12, .006, 'gun'); g.box(.05, .05, .2, x, ty-.05, .02, .008, 'gun'); g.beam((x-q*.05, ty+.05, -.2), (x-q*.05, ty+.05, .02), .012, .03, 'dark')
        g.lathe([(0, .14), (.034, .14), (.04, .16), (.04, .22), (.032, .23)]+[(r, .25+.052*k+d) for k in range(8) for r, d in ((.032, 0), (.032, .024), (.026, .027), (.026, .046))]+[(.032, .67), (.032, .7), (.019, .71), (.0175, 1.18), (.024, 1.19), (.024, 1.25), (.011, 1.255), (.011, 1.2), (0, 1.2)], x, ty+.045, 0, 'z', 14, 'gun')
        for k in range(6): [g.cyl(.009, .072, x, ty+.045, .27+k*.066, ax, 6, .001, 'black') for ax in 'xy']
        g.box(.13, .17, .25, q*.265, ty+.0, -.06, .012, 'grey'); g.box(.134, .02, .254, q*.265, ty+.09, -.06, .006, 'dark'); g.beam((q*.2, ty+.1, -.03), (q*.17, ty+.09, -.03), .05, .02, 'brass')
        for s in (-1, 1): g.tube(bend([(x+s*.028, ty+.09, -.44), (x+s*.05, ty+.085, -.5), (x+s*.05, ty-.03, -.5), (x+s*.028, ty-.02, -.44)], .02, 2), .011, 7, 'wood')
    g.beam((-.14, ty+.12, -.3), (.14, ty+.12, -.3), .03, .012, 'grey'); g.rod((0, ty+.12, -.3), (0, ty+.27, -.3), .008, 6, 'dark'); g.lathe([(.066, -.004), (.072, -.004), (.072, .004), (.066, .004), (.066, -.004)], 0, ty+.27, -.3, 'z', 20, 'dark'); g.lathe([(.03, -.003), (.034, -.003), (.034, .003), (.03, .003), (.03, -.003)], 0, ty+.27, -.3, 'z', 16, 'dark'); [g.rod((0, ty+.27, -.3), (.07*math.cos(a), ty+.27+.07*math.sin(a), -.3), .003, 4, 'dark') for a in (0, pi/2, pi, 1.5*pi)]
    g.tube([(-.14, ty+.12, .22), (.14, ty+.12, .22)], .01, 6, 'grey'); g.rod((0, ty+.12, .22), (0, ty+.27, .22), .005, 5, 'dark'); g.cyl(.009, .012, 0, ty+.27, .22, 'z', 8, .002, 'dark')
    return ty, tz


KINDS = {'oerm': (lambda b, g: uf.oerlikonf(b, g, False), 1), 'm50r': (twin50, 2)}
SEATS = [('oerm', 'Stern_Gun', 0, dk(0, ZO), ZO, pi)]+[('m50r', f'Turret_{i+1}', x, RIM+.0, z, a) for i, (x, z, a) in enumerate(TUBS)]
SHEET = {'main': ['oerm'], 'names': ['Stern gun'], 'train': 2.62, 'aa': [('m50r', '.50 cal M2 Browning twin', 12.7, .1, 1600, 'aa2', (-.17, 1.4), ['Her two twin .50-calibre Brownings, each in its tub: the starboard one', 'abreast her cockpit, the port one at the after corner of her day cabin.'])]}
VIEWS = {'z2': ((1.6, 3.4, 14), (0, 1.8, 11.9), 22), 'bow': ((9, 6, 21), (0, 1.4, 3), 42), 'quarter': ((-10, 6.5, -20), (0, 1.4, -3), 42), 'port': ((35, 4, 0), (0, 1.6, 0), 40), 'top': ((0, 36, 0), (0, 0, .01), 41), 'house': ((-4.5, 4.6, 6.6), (-.1, 2.6, 1.2), 44), 'housep': ((4.6, 5, 4.4), (.2, 2.6, 0), 46),
         'pit': ((.3, 4.7, -1.4), (.4, 2.5, .8), 58), 'cabin': ((5, 4.6, -7.5), (0, 2.3, -3.6), 48), 'engine': ((-3.6, 4.6, -9.6), (.1, 1.7, -6.2), 52), 'stern': ((-4.4, 3.6, -15), (0, 1.2, -11), 42), 'fcsl': ((3, 4.4, 14.4), (0, 2.0, 8.4), 50), 'under': ((5, -2.6, -16), (0, -.7, -9.6), 40),
         'tube': ((5.6, 3.6, 5.6), (2.4, 2, .2), 42), 'gun': ((-2.6, 4.2, 2.8), (-1.24, 3.2, .7), 40), 'plan': ((-160, 2, 0), (0, 1.5, 0), 9)}
LAMPS = [(-.35, 2.9, 2.35, 0)]


def build():
    out = []; hull(out); underwater(out); deckwork(out); charthouse(out); cockpit(out); turrets(out); cabin(out); engine(out); tubes(out); stern(out); mast(out)
    return out, stand(out, SEATS, KINDS, crease_by={'m50r': 32})


# ---- hull -----------------------------------------------------------------------------------------------------------
TS = [i/60 for i in range(48)]+[.8+.2*(1-(1-i/22)**1.6) for i in range(1, 23)]


def hull(out):
    H = P('Hull'); H.crease = 30; out.append(H); B, S = [], []
    for t in TS:
        zc, zd = lerp(ZC0, ZC1, t), lerp(ZD0, ZD1, t); a, b = Vector((CW(zc), CY(zc), zc)), Vector((DW(zd), DY(zd), zd))
        B.append([(.03+(a.x-.03)*u, lerp(K(zc), a.y, u)+.035*math.sin(pi*u)*(1 if zc < 6 else max(0, 1-(zc-6)/5)), zc+(.12*(1-u) if t == 0 else 0)) for u in (0, .12, .3, .5, .7, .87, 1)])
        S.append([(lerp(a.x, b.x, v)+.045*math.sin(pi*v)*min(1, (1-t)*8), lerp(a.y, b.y, v), lerp(zc, zd, v)) for v in (0, .1, .25, .4, .55, .7, .85, 1)])
    for sg in (1, -1):
        m = lambda G: [[(sg*x, y, z) for x, y, z in r] for r in G]; surf(H, m(B), 'hull', (sg*.4, -1, 0)); surf(H, m(S), 'hull', (sg, 0, 0))
        # the spray rail along her chine, the rubbing strake at her deck's edge and the bead over it
        for G, j, w, h, y0, y1, mat in ((S, 0, .085, .07, -.035, .035, 'hull'), (S, 7, .055, .13, -.13, .0, 'grey')):
            r = [G[i][j] for i in range(len(G)-1)]; R = []; w0 = w
            for i, q in enumerate(r): n = Vector(r[min(i+1, len(r)-1)])-Vector(r[max(i-1, 0)]); n = Vector((n.z, 0, -n.x)).normalized(); w = w0*min(1, .35+q[0]/.5); R.append([(sg*(q[0]-n.x*.03), q[1]+y0, q[2]-n.z*.03), (sg*(q[0]+n.x*w), q[1]+y0+(.045 if j == 0 else .015), q[2]+n.z*w), (sg*(q[0]+n.x*w), q[1]+y1-.012, q[2]+n.z*w), (sg*(q[0]-n.x*.03), q[1]+y1+.004, q[2]-n.z*.03)])
            surf(H, R, mat, (sg, 0, 0)); [H.add(R[k], [(0, 1, 2, 3) if (k == 0) == (sg > 0) else (3, 2, 1, 0)], mat) for k in (0, -1)]
    k = [r[0] for r in B]; H.add([p for p in k]+[(-x, y, z) for x, y, z in k], [(i, len(k)+i, len(k)+i+1, i+1) for i in range(len(k)-1)], 'hull')
    c = S[-1]; H.add(c+[(-x, y, z) for x, y, z in c], [(j, j+1, len(c)+j+1, len(c)+j) for j in range(len(c)-1)], 'hull')                  # the bar of her stem
    H.tube([(0, y, z+.02) for x, y, z in [r[0] for r in B if r[0][2] > 10.9]]+[(0, y, z+.02) for x, y, z in c], .035, 8, 'hull')
    x, y, z = c[-1]; H.prism(fix([(-.4, 11.86), (-.2, 12.09), (-.07, 12.25), (0, 12.285), (.07, 12.25), (.2, 12.09), (.4, 11.86), (0, 11.72)]), y-.1, y+.05, 'grey'); H.prism([(-.06, z-.1), (-.05, z+.045), (0, z+.065), (.05, z+.045), (.06, z-.1)][::-1], y-.14, y+.03, 'grey')
    T = [B[0][:-1]+S[0]]; T = T[0]; surf(H, [[(q*x, y, z) for q in (-1, -.5, 0, .5, 1)] for x, y, z in T]+[[(q*T[-1][0], dk(q*T[-1][0], ZD0) if abs(q) < 1 else T[-1][1], ZD0) for q in (-1, -.5, 0, .5, 1)]], 'hull', (0, -.2, -1))              # her transom
    G = []; Q = (-1, -.93, -.8, -.6, -.4, -.2, 0, .2, .4, .6, .8, .93, 1)
    for r in S: x, y, z = r[-1]; G.append([(q*x, dk(q*x, min(z, 12.2)) if abs(q) < 1 else y, z) for q in Q])
    surf(H, G, 'deck', (0, 1, 0)); hull.edge = [r[-1] for r in S]
    # the low toe rail inside her deck's edge, broken for her lines
    for sg in (1, -1):
        for z0, z1 in ((-11.7, -7.4), (-6.8, -2.2), (-1.6, 3.4), (4.0, 9.0), (9.7, 11.7)):
            n = max(3, int((z1-z0)/.5)); q = [(sg*(DW(lerp(z0, z1, i/n))-.09), 0, lerp(z0, z1, i/n)) for i in range(n+1)]; [H.beam((a[0], dk(a[0], a[2])+.025, a[2]), (b[0], dk(b[0], b[2])+.025, b[2]), .035, .05, 'grey') for a, b in zip(q, q[1:])]
    for sg in (1, -1):                                                                                       # her draught figures' plates and the skin fittings of her heads and pumps
        for z in (-8.2, -4.6, 5.8): x = half(z, .25)+.02; H.lathe([(0, .012), (.05, .012), (.06, 0)], sg*x, .25, z, 'x' if sg > 0 else '-x', 12, 'brass')


def underwater(out):
    U = P('Keel'); U.crease = 40; out.append(U)
    U.loft([[(w, y, z), (w*1.3, K(z)+.06, z), (-w*1.3, K(z)+.06, z), (-w, y, z)] for z, y, w in ((-9.6, -1.06, .02), (-9.2, -1.16, .04), (-6, -1.19, .045), (2, -1.19, .045), (7.5, -1.12, .04), (8.6, -.98, .03))], 'hull')     # the shoe of her keel
    for x, y0, z0, y1 in ((0, -1.08, -7.0, -1.34), (.81, -.9, -6.8, -1.27), (-.81, -.9, -6.8, -1.27)):
        a, b = Vector((x, y0+.1, z0)), Vector((x, y1, -10.5)); u = (b-a).normalized(); U.tube([tuple(a), tuple(b)], .032, 12, 'bronze'); U.tube([tuple(a-u*.1), tuple(a+u*.35), tuple(a+u*.42)], .06, 12, 'hull')
        for z in (-10.28, -8.6):
            c = a+(b-a)*((z-a.z)/(b.z-a.z)); U.tube([tuple(c-u*.13), tuple(c-u*.1), tuple(c+u*.1), tuple(c+u*.13)], .055, 12, 'bronze')
            for d in ((-.2, .2) if z < -10 else (0,)): e = Vector((x+d, 0, z+.03)); e.y = lerp(K(z), CY(z), min(1, abs(e.x)/CW(z)))+.05; foil(U, c, e, .13, .022)
        rudder(U, [(-1.46, -11.12), (-1.15, -11.09), (-.88, -11.1)], [(-1.42, -11.44), (-1.2, -11.51), (-.88, -11.5)], .05, x=x*1.0124); U.cyl(.03, .3, x*1.0124, -.86, -11.24, 'y', 10, .004, 'hull')


# ---- the fittings of her deck --------------------------------------------------------------------------------------------
def lid_(p, x, z, w, l, h=.07, dogs=True, hinge=1, mat='grey'):
    """A deck hatch: its coaming, the lid with rounded corners, its battens, hinges, dogs and lifting ring."""
    y = dk(x, z)-.02; r = .06; q = [(x+sx*(w/2-r)+r*math.cos(a), z+sz*(l/2-r)+r*math.sin(a)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for a in (a0, a0+pi/4, a0+pi/2)][::-1]
    p.prism([(x+(a-x)*.95, z+(b-z)*.95) for a, b in q], y, y+h, 'grey', bottom=False); p.prism(q, y+h, y+h+.035, mat); [p.box(w*.8, .02, .035, x, y+h+.043, z+k*l*.28, .006, mat) for k in (-1, 0, 1)]
    for s in (-1, 1): p.box(.07, .035, .1, x+s*w*.3, y+h+.02, z-hinge*(l/2+.02), .008, 'dark'); p.cyl(.014, .1, x+s*w*.3, y+h+.045, z-hinge*(l/2+.045), 'x', 8, .002, 'dark')
    if dogs: [(p.cyl(.02, .05, x+s*(w/2+.02), y+h+.02, z+k*l*.25, 'y', 8, .003, 'dark'), p.beam((x+s*(w/2+.03), y+h+.05, z+k*l*.25), (x+s*(w/2-.05), y+h+.05, z+k*l*.25), .02, .014, 'dark')) for s in (-1, 1) for k in (-1, 1)]
    p.tube(bend([(x-.05, y+h+.035, z+hinge*l*.4), (x-.05, y+h+.08, z+hinge*l*.4), (x+.05, y+h+.08, z+hinge*l*.4), (x+.05, y+h+.035, z+hinge*l*.4)], .02, 2), .008, 6, 'dark')


def cleat(p, x, z, l=.26, a=0.0, y=None):
    y = dk(x, z) if y is None else y; p.push(T(x, y, z) @ RY(a)); p.box(.07, .015, l*.6, 0, .0075, 0, .005, 'dark'); [p.lathe([(.022, 0), (.016, .03), (.018, .06)], 0, .01, s*l*.16, 'y', 9, 'dark') for s in (-1, 1)]; p.tube([(0, .055, -l*.5), (0, .075, -l*.3), (0, .075, l*.3), (0, .055, l*.5)], .015, 8, 'dark'); p.pop()


def mushroom(p, x, z, r=.09, h=.13, y=None):
    y = dk(x, z)-.01 if y is None else y; p.lathe([(r*1.1, 0), (r*1.1, .012), (r*.6, .02), (r*.6, h), (r, h-.005), (r*1.08, h+.02), (r*.8, h+.05), (0, h+.065)], x, y, z, 'y', 16, 'grey')


def cowl(p, x, y, z, yaw=0.0, r=.085, h=.62):
    """An engine-room ventilator: the pipe on its flange, the elbow, the bell."""
    p.push(T(x, y, z) @ RY(yaw)); p.lathe([(r*1.6, 0), (r*1.6, .02), (r*1.05, .035), (r, .06), (r, h*.45), (r*1.12, h*.45), (r*1.12, h*.45+.03), (r, h*.45+.035), (r, h-.1)], ax='y', seg=16, mat='grey'); p.bolts(8, r*1.38, 0, .02, 0, r=.008)
    p.tube([(0, h-.11, 0), (0, h-.02, 0), (0, h+.05, .03), (0, h+.1, .09), (0, h+.115, .15)], r, 16, 'grey'); p.lathe([(r, 0), (r*1.12, .03), (r*1.42, .08), (r*1.47, .085), (r*1.4, .09), (r*1.05, .03), (r*.5, -.02), (0, -.03)], 0, h+.115, .14, 'z', 18, 'grey'); p.pop()


def handrail(p, pts, every=.45, r=.014, h=.07, up=(0, 1, 0)):
    u = Vector(up); q = [Vector(a) for a in pts]; p.tube([tuple(a+u*h) for a in q], r, 8, 'grey'); [p.rod(tuple(a), tuple(a+u*h), r*.8, 6, 'grey') for a in q]


def deckwork(out):
    F = P('Foredeck'); out.append(F)
    lid_(F, -.45, 8.7, .7, .62, hinge=-1); lid_(F, .1, 4.55, .72, .68, hinge=1)
    y = dk(0, 10.15); F.lathe([(.16, 0), (.16, .02), (.09, .035), (.075, .05), (.075, .26), (.095, .28), (.095, .31), (.06, .33), (0, .33)], 0, y, 10.15, 'y', 18, 'dark'); F.tube([(-.2, y+.2, 10.15), (.2, y+.2, 10.15)], .022, 10, 'dark'); F.bolts(6, .13, 0, y+.02, 10.15, r=.012)
    [cleat(F, sg*x, z, .3, sg*a) for sg in (1, -1) for x, z, a in ((.95, 10.0, -.45), (2.55, 6.6, -.12), (2.72, -2.8, .07), (1.9, -10.3, .07))]
    # the chock over her stem and her fairleads
    z = 11.95; y = DY(z)+.05; F.box(.34, .05, .3, 0, y+.02, z, .015, 'dark'); [F.tube(bend([(s*.13, y+.03, z-.12), (s*.14, y+.16, z-.02), (s*.07, y+.17, z+.12), (s*.05, y+.05, z+.15)], .05, 3), .025, 9, 'dark') for s in (-1, 1)]; F.cyl(.04, .18, 0, y+.06, z+.05, 'x', 12, .008, 'dark')
    for sg in (1, -1): z = 11.0; x = sg*(DW(z)-.1); y = dk(x, z); F.box(.09, .03, .34, x, y+.015, z, .008, 'dark'); [F.tube(bend([(x, y+.02, z+s*.15), (x, y+.13, z+s*.13), (x, y+.12, z+s*.04)], .035, 3), .018, 8, 'dark') for s in (-1, 1)]
    [mushroom(F, x, z) for x, z in ((.82, 8.55), (-.82, 5.3), (.82, 5.3), (0, 7.55))]
    # the balsa raft lashed on her foredeck, its lattice and its line
    y = dk(0, 6.4)+.02; F.push(T(0, y, 6.35)); n = 28; r = [(.62*(abs(math.cos(a))**.62)*(1 if math.cos(a) > 0 else -1), .11, .92*(abs(math.sin(a))**.62)*(1 if math.sin(a) > 0 else -1)) for a in [2*pi*i/n for i in range(n+1)]]; F.tube(r, .115, 10, 'canvas')
    for k in range(-4, 5): F.box(1.1, .02, .055, 0, .05, k*.16, .005, 'wood')
    for x in (-.3, .3): F.box(.05, .025, 1.6, x, .07, 0, .005, 'wood')
    for i in range(0, n, 2): a, b = Vector(r[i]), Vector(r[i+2]); m = (a+b)/2*1.13; m.y = .06; F.tube([tuple(a*1.17), tuple(m*1.03), tuple(b*1.17)], .008, 5, 'canvas')
    for z in (-.55, .55): F.tube(bend([(-.95, .0, z), (-.6, .235, z), (.6, .235, z), (.95, .0, z)], .1, 3), .009, 5, 'canvas'); [F.lathe([(.03, 0), (.03, .015), (0, .02)], s*.95, -.02, z, 'y', 8, 'dark') for s in (-1, 1)]
    F.pop()
    # her anchor in its chocks, the shank along her deck, and its line made up beside it
    F.push(T(1.02, dk(1.02, 8.0)+.05, 7.5) @ RY(-.12)); F.tube([(0, .03, -.5), (0, .03, .5)], .022, 8, 'dark'); F.tube([(-.3, .03, .28), (.3, .03, .28)], .016, 8, 'dark'); F.side([(.36, .0), (.5, .0), (.5, .06), (.36, .06)], .1, 0, mat='dark'); [F.plate([(s*.03, .5), (s*.24, .08), (s*.1, .06), (s*.025, .38)][::s], .02, m=T(0, .02, 0), c=0, mat='dark') for s in (1, -1)]; F.lathe([(.035, -.01), (.05, -.01), (.05, .01), (.035, .01), (.035, -.01)], 0, .03, -.54, 'x', 14, 'dark'); [F.box(.2, .05, .06, 0, -.02, z, .01, 'wood') for z in (-.3, .2)]; F.pop()
    x, z = 1.05, 9.2; y = dk(x, z); [F.lathe([(q, 0), (q+.03, .0), (q+.03, .03), (q, .03), (q, 0)], x, y+.0+.028*k, z, 'y', 22, 'canvas') for k, qs in enumerate(((.05, .085, .12, .155, .19), (.07, .105, .14, .175))) for q in qs]
    # treads let into her deck for boots on a wet night, and the pads her crew lash down to
    for x, z in ((.75, 10.9), (.95, 9.75), (1.5, 8.0), (2.25, 5.3), (2.3, 3.2), (2.05, -4.9), (1.75, -7.2)):
        for sg in (1, -1):
            if z > 8.5 and sg > 0 and x > .9: continue
            y = dk(x, z); F.box(.24, .012, .16, sg*x, y+.004, z, .004, 'dark'); [F.cube(.2, .012, .018, sg*x, y+.012, z+k*.045, 'grey') for k in (-1, 0, 1)]
    F.tube([(0, DY(11.7)+.08, 11.72), (0, DY(11.7)+.95, 11.76)], .014, 8, 'wood'); F.lathe([(0, 0), (.022, .01), (.022, .025), (0, .04)], 0, DY(11.7)+.95, 11.76, 'y', 8, 'brass'); F.lathe([(.04, 0), (.04, .02), (.018, .05)], 0, DY(11.7)+.06, 11.72, 'y', 10, 'dark')


# ---- her charthouse -------------------------------------------------------------------------------------------------------
HX, HZ = 1.22, 1.37; RY_ = lambda x: 2.9-.07*(x/HX)**2                                                      # its half-breadth, where its roof stops at her cockpit, its roof
QX = [q*HX for q in (-1, -.985, -.94, -.85, -.65, -.4, -.15, 0, .15, .4, .65, .85, .94, .985, 1)]
EDG = lambda x: .1*max(0, (abs(x)/HX-.85)/.15)**2.4                                                          # the easing of its corners


def face(x, v): zb = 3.66-.26*abs(x)/HX; zt = zb-1.06; y0 = dk(x, zb)-.02; y1 = RY_(x)-.1; return (x, lerp(y0, y1, v), lerp(zb, zt, v)-EDG(x)*.8)


def window(p, c, u, v, n, w, h, r=.03, glass='glass', bars=0):
    """A framed light: c its middle, u and v along and up its face, n out of it."""
    c, u, v, n = map(Vector, (c, u, v, n)); u.normalize(); v.normalize(); n.normalize(); M = Matrix((( u.x, v.x, n.x, c.x), (u.y, v.y, n.y, c.y), (u.z, v.z, n.z, c.z), (0, 0, 0, 1))); p.push(M)
    k = [(sx*(w/2-r)+r*math.cos(a), sy*(h/2-r)+r*math.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for a in (a0, a0+pi/4, a0+pi/2)]; m = len(k); f = .028
    o = [(x*(1+2*f/w), y*(1+2*f/h)) for x, y in k]; V = [(x, y, 0) for x, y in o]+[(x, y, .016) for x, y in o]+[(x, y, .016) for x, y in k]+[(x, y, .004) for x, y in k]; p.add(V, [(a*m+i, a*m+(i+1) % m, (a+1)*m+(i+1) % m, (a+1)*m+i) for a in range(3) for i in range(m)], 'grey'); p.add([(x, y, .004) for x, y in k], [tuple(range(m))], glass)
    [p.bolt(x*1.0, y*1.0, .016, r=.006, ax='z') for x, y in [(sx*(w/2+f*.5), sy*(h/2-r)) for sx in (1, -1) for sy in (1, -1)]]; p.pop()


def charthouse(out):
    C = P('Charthouse'); C.crease = 28; out.append(C)
    G = [[face(x, v) for x in QX] for v in (0, .25, .5, .75, 1)]; W1 = G[-1]; z1 = lambda x: W1[QX.index(x)][2]; yt = lambda x: W1[QX.index(x)][1]
    for a, b in ((.04, .055), (.11, .085), (.2, .1)): G.append([(x, yt(x)+b-EDG(x)*.6*(a/.2), z1(x)-a) for x in QX])
    for k in range(1, 5): G.append([(x, RY_(x)-EDG(x)*.6, lerp(z1(x)-.2, HZ, k/4)) for x in QX])
    surf(C, G, 'grey', (0, .7, 1))
    for sg in (1, -1):                                                                                                  # its sides
        e = [r[0 if sg < 0 else -1] for r in G]; z_ = [HZ]; surf(C, [[(a[0], a[1], a[2]), (a[0], lerp(a[1], dk(HX, a[2])-.03, .5), a[2]), (a[0], dk(HX, a[2])-.03, a[2])] for a in e], 'grey', (sg, 0, 0))
        window(C, (sg*HX, 2.42, 2.15), (0, 0, -sg), (0, 1, 0), (sg, 0, 0), .56, .24)
        C.beam((sg*(HX+.012), dk(HX, 2.3)+.035, 3.35), (sg*(HX+.012), dk(HX, 1.4)+.045, HZ if sg < 0 else -.55), .03, .07, 'grey')
        # her running lights in their screens
        C.box(.05, .24, .34, sg*(HX+.02), 2.68, 1.62, .01, 'black'); C.lathe([(0, 0), (.045, 0), (.05, .02), (.05, .1), (.04, .12), (0, .13)], sg*(HX+.09), 2.62, 1.68, 'y', 12, 'red' if sg > 0 else 'glass')
        handrail(C, [(sg*1.08, RY_(1.08)-.005, z) for z in (2.35, 1.95, 1.55)])
    n = Vector((0, 1.06, .93)).normalized()
    for sg in (1, -1): a, b, c, d = [Vector(face(sg*x, v)) for x, v in ((.3, .6), (.8, .6), (.55, .45), (.55, .75))]; u = (b-a)*sg; v = d-c; window(C, tuple(Vector(face(sg*.55, .6))+u.cross(v).normalized()*.004), u, v, u.cross(v), .5, .25)
    C.beam(tuple(Vector(face(0, .02))+Vector((0, .02, .015))), (HX, face(HX, .02)[1]+.02, face(HX, 0)[2]+.01), .03, .06, 'grey'); C.beam(tuple(Vector(face(0, .02))+Vector((0, .02, .015))), (-HX, face(HX, .02)[1]+.02, face(HX, 0)[2]+.01), .03, .06, 'grey')
    # on its roof: the hatch, the horn, the mushroom of its stove, the foot of her lamp
    y = RY_(.5); C.box(.46, .05, .42, .55, y+.02, 2.28, .02, 'grey'); [C.box(.05, .03, .06, .55+s*.15, y+.045, 2.52, .006, 'dark') for s in (-1, 1)]; C.tube(bend([(.5, y+.04, 2.12), (.5, y+.09, 2.12), (.6, y+.09, 2.12), (.6, y+.04, 2.12)], .02, 2), .008, 6, 'dark')
    C.lathe([(.035, -.16), (.035, -.02), (.02, 0), (.022, .1), (.034, .2), (.07, .29), (.074, .29), (.02, .06), (0, .05)], -.86, RY_(.86)+.09, 2.0, 'z', 14, 'brass'); C.box(.05, .08, .07, -.86, RY_(.86)+.03, 1.95, .01, 'dark'); C.lathe([(.09, -.02), (.09, .0), (.05, .01)], LAMPS[0][0], LAMPS[0][1], LAMPS[0][2], 'y', 14, 'dark')
    # the wing of its roof beside her starboard turret, and the wall under it
    x, z, r = TUBS[0][0], TUBS[0][1], RT-.015; s = math.sqrt(r*r-(HX+x)**2 if abs(HX+x) < r else 0); a0 = math.atan2(-HX-x, s); arc = [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, pi-a0, i/14) for i in range(15)]]
    C.prism(fix([(-.55, HZ+.02), (-.55, -.55), (-HX, -.55)]+arc[::-1]+[(-HX, HZ+.02)]), 2.76, 2.83, 'grey')
    for za, zb in ((HZ, arc[0][1]), (arc[-1][1], -.55)): surf(C, [[(-HX, 2.762, q), (-HX, dk(HX, q)-.03, q)] for q in (za, zb)], 'grey', (-1, 0, 0))
    surf(C, [[(-HX-.004, y, HZ+.02), (x-.6*math.sin(.3), y, z+.6*math.cos(.3))] for y in (dk(HX, HZ)-.03, 2.72)], 'grey', (-1, 0, .3)); C.add([(-HX, 2.72, HZ+.02), (-HX+.05, 2.72, 1.28), (x-.6*math.sin(.3), 2.72, z+.6*math.cos(.3))], [(0, 1, 2)], 'grey')
    surf(C, [[(q, 2.762, -.55), (q, dk(q, -.55)-.03, -.55)] for q in (-.55, -HX)], 'grey', (0, 0, -1))
    # the curved screens abaft it, one a side, that turn the wind from her cockpit's door
    for sg in (1, -1):
        w = [(.0, -.56), (.13, -.57), (.24, -.62), (.31, -.72), (.33, -.86), (.33, -1.1), (.33, -1.42)]; top = [2.83, 2.83, 2.83, 2.82, 2.78, 2.66, 2.2]
        for o, s in ((0, 1), (-.035, -1)): surf(C, [[(sg*(HX+a+o*(1 if i > 2 else .3)), dk(1.4, b)-.03, b+(o if i < 3 else 0)), (sg*(HX+a+o*(1 if i > 2 else .3)), t, b+(o if i < 3 else 0))] for i, ((a, b), t) in enumerate(zip(w, top))], 'grey', (sg*s, 0, s*.5))
        C.tube([(sg*(HX+a-.015), t+.005, b) for (a, b), t in zip(w, top)]+[(sg*(HX+.315), dk(1.5, -1.42), -1.43)], .022, 8, 'grey')
        for i in (3, 5): a, b = w[i]; C.beam((sg*(HX+a-.05), dk(1.4, b), b), (sg*(HX+a-.05), top[i]-.05, b), .03, .04, 'grey')


def fix(q):
    a = sum(x0*z1-x1*z0 for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1])); return q if a > 0 else q[::-1]


# ---- her cockpit -----------------------------------------------------------------------------------------------------------
XA, XB = -.53, 1.2


def cockpit(out):
    C = P('Cockpit'); C.crease = 30; out.append(C); th = .035
    # floor, the walls and the slope of the windscreen
    C.prism(fix([(XA, .74), (XB, .74), (XB, -.3), (XA, -.55)]), WELL-.05, WELL, 'deck'); [C.box(XB-XA-.1, .012, .03, (XA+XB)/2, WELL+.006, .62-.12*k, .003, 'wood') for k in range(8)]
    sh = [(1.93, 2.8), (1.42, 3.36), (.6, 3.34), (-.3, 3.22), (-.3, WELL-.05), (1.37, WELL-.05), (1.37, 2.8)]; C.side(sh[::1], th, XB, mat='grey'); C.side([(1.93, 2.78), (1.42, 3.36), (.72, 3.34), (.5, 2.85), (-.55, 2.85), (-.55, WELL-.05), (1.37, WELL-.05), (1.37, 2.78)], th, XA, mat='grey')
    x0, x1 = XA, XB; a = lambda x, v, o=0.0: (x, lerp(2.8, 3.36, v)+o*.67, lerp(1.93, 1.42, v)+o*.74); w = (x1-x0-.16)/3
    C.add([a(x0, 0), a(x1, 0), a(x1, .34), a(x0, .34)], [(0, 1, 2, 3)], 'grey'); C.add([a(x0, 0, -.03), a(x1, 0, -.03), a(x1, .34, -.03), a(x0, .34, -.03)], [(3, 2, 1, 0)], 'grey')
    for i in range(4): x = x0+.04+i*(w+.027); C.beam(a(x, .3, -.01), a(x, 1, -.01), .035, .035, 'grey')
    for v in (.34, 1): C.beam(a(x0, v, -.01), a(x1, v, -.01), .035, .045, 'grey')
    for i in range(3): q0 = x0+.04+i*(w+.027); C.add([a(q0, .34, -.012), a(q0+w, .34, -.012), a(q0+w, 1, -.012), a(q0, 1, -.012)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'glass')
    C.tube([(XB, 3.37, 1.42), (XB, 3.35, .6), (XB, 3.23, -.3)], .022, 8, 'grey'); C.tube([(XA, 3.37, 1.42), (XA, 3.35, .72), (XA, 2.84, .5), (XA, 2.84, -.55)], .02, 8, 'grey')
    for z in (1.1, .4, -.1): C.beam((XB+.025, 2.84, z), (XB+.025, 3.3, z), .03, .035, 'grey')
    C.beam((XB+.02, 2.83, 1.85), (XB+.02, 2.83, -.3), .03, .05, 'grey'); surf(C, [[(XB+.02, 2.83, z), (XB+.02, dk(1.2, z)-.03, z)] for z in (HZ, -.32)], 'grey', (1, 0, 0))
    # the shelf under the glass, the bulkhead and its door, the helmsman's board
    C.box(XB-XA-.05, .03, .66, (XA+XB)/2, 2.8, 1.09, .006, 'wood'); surf(C, [[(x, WELL-.02, .76), (x, 2.8, .76)] for x in (XA, XB)], 'grey', (0, 0, -1))
    C.box(.44, .84, .03, -.26, WELL+.46, .745, .01, 'wood'); [C.box(.34, .3, .012, -.26, WELL+.26+.4*k, .728, .006, 'wood') for k in (0, 1)]; C.lathe([(0, 0), (.02, .01), (.018, .03), (0, .04)], -.1, WELL+.48, .73, '-z', 8, 'brass')
    C.push(T(.62, 2.66, .66) @ RX(-.5)); C.box(1.02, .34, .05, 0, 0, 0, .015, 'black')
    for x, y, r in ((-.4, .07, .06), (-.25, .07, .06), (-.1, .07, .06), (.05, .07, .045), (.17, .07, .045), (.29, .07, .045), (.41, .07, .045), (-.36, -.08, .045), (-.24, -.08, .045), (-.12, -.08, .045)): C.lathe([(r*.86, -.03), (r, -.03), (r, -.045), (r*.86, -.045), (r*.86, -.03)], x, y, .004, 'z', 16, 'brass'); C.lathe([(0, -.031), (r*.86, -.031)], x, y, .004, 'z', 14, 'white'); C.beam((x, y, -.032), (x+r*.6*math.sin(x*9), y+r*.6*math.cos(x*9), -.032), .006, .003, 'black')
    [C.cyl(.012, .03, .05+.08*k, -.09, -.035, 'z', 8, .003, 'brass') for k in range(5)]; C.pop()
    # her wheel, three throttles and their quadrant, the compass in its binnacle, the torpedo switches
    C.tube([(.72, 2.6, .64), (.72, 2.64, .46)], .022, 8, 'dark'); C.push(T(.72, 2.65, .45) @ RX(-.22)); C.lathe([(.2, -.014), (.228, -.014), (.228, .014), (.2, .014), (.2, -.014)], ax='z', seg=28, mat='wood'); C.cyl(.035, .05, 0, 0, 0, 'z', 12, .008, 'brass')
    for i in range(6): t = i*pi/3; C.rod((.03*math.cos(t), .03*math.sin(t), 0), (.21*math.cos(t), .21*math.sin(t), 0), .011, 7, 'wood'); C.lathe([(.009, 0), (.014, .03), (.011, .07), (0, .08)], .226*math.cos(t), .226*math.sin(t), 0, 'z', 6, 'wood')
    C.pop(); C.box(.24, .1, .2, 1.05, 2.62, .5, .015, 'dark'); [(C.tube([(.98+.055*k, 2.66, .5), (.98+.055*k, 2.83, .42)], .009, 6, 'brass'), C.lathe([(0, -.02), (.02, -.008), (.02, .012), (0, .022)], .98+.055*k, 2.84, .415, 'y', 9, 'black')) for k in range(3)]
    C.lathe([(.1, 0), (.1, .02), (.07, .04), (.07, .14), (.1, .16), (.1, .2)], .5, 2.81, 1.05, 'y', 18, 'grey'); C.lathe([(.104, .2), (.104, .225), (.09, .23), (.075, .27), (0, .29)], .5, 2.81, 1.05, 'y', 18, 'glass'); C.lathe([(.1, .195), (.108, .195), (.108, .22), (.1, .22)], .5, 2.81, 1.05, 'y', 18, 'brass'); C.box(.3, .2, .1, -.2, 2.92, .9, .012, 'grey'); [C.lathe([(0, -.0), (.02, -.0), (.014, -.02), (0, -.02)], -.29+.06*k, 2.95, .85, 'z', 8, 'red' if k == 3 else 'brass') for k in range(4)]
    # the half bulkhead at the helmsman's back with his seat, and the locker beside
    C.box(.03, 1.1, .7, .06, WELL+.55, .05, .008, 'grey'); C.tube([(.06, WELL+1.11, .4), (.06, WELL+1.11, -.3)], .018, 8, 'grey'); surf(C, [[(x, WELL-.05, -.3), (x, 3.2, -.3)] for x in (.06, XB)], 'grey', (0, 0, 1)); surf(C, [[(x, dk(.6, -.33)-.03, -.335), (x, 3.2, -.335)] for x in (.045, XB+.02)], 'grey', (0, 0, -1)); C.beam((.045, 3.21, -.318), (XB+.02, 3.21, -.318), .05, .03, 'grey')
    C.box(.42, .05, .34, .7, WELL+.72, -.1, .02, 'canvas'); C.box(.42, .4, .05, .7, WELL+1.02, -.26, .02, 'canvas'); [C.rod((.7+s*.16, WELL, .0), (.7+s*.16, WELL+.7, -.02), .014, 7, 'grey') for s in (-1, 1)]; C.rod((.54, WELL+.25, .0), (.86, WELL+.25, .0), .012, 6, 'grey')
    C.box(.2, .5, .24, 1.06, WELL+.25, -.14, .015, 'grey'); C.box(.022, .2, .5, XB-.03, 3.0, .1, .01, 'canvas'); [C.lathe([(0, 0), (.035, .0), (.035, .2), (.02, .24), (0, .25)], XA+.07, 2.0, z, 'y', 10, 'red' if z > .1 else 'brass') for z in (.3, .05)]
    # over the glass: the torpedo director on its bracket, her loud hailer
    x, y, z = -.32, 3.12, 1.12; C.lathe([(.05, -.3), (.05, -.28), (.025, -.26), (.025, -.04), (.07, -.02), (.07, .02), (0, .03)], x, y, z, 'y', 12, 'grey'); C.box(.05, .03, .5, x, y+.05, z+.04, .008, 'dark'); C.lathe([(.05, -.012), (.06, -.012), (.06, .012), (.05, .012), (.05, -.012)], x, y+.11, z+.26, 'z', 14, 'dark'); C.box(.02, .07, .015, x, y+.1, z-.18, .003, 'dark'); C.box(.24, .02, .09, x, y+.045, z, .006, 'dark')


# ---- the tubs of her two turrets ---------------------------------------------------------------------------------------------
def turrets(out):
    T_ = P('Turrets'); T_.crease = 34; out.append(T_)
    for x, z, a in TUBS:
        y0 = dk(x, z)-.06; fl = 2.02
        T_.lathe([(RT-.035, fl), (RT-.035, 2.7), (RT-.03, RIM-.03), (RT+.02, RIM-.012), (RT+.075, RIM-.02), (RT+.085, RIM-.05), (RT+.085, RIM-.17), (RT+.03, RIM-.2), (RT+.008, RIM-.24), (RT, 2.55), (RT, y0)][::-1], x, 0, z, 'y', 40, 'grey'); T_.lathe([(0, fl), (RT-.034, fl)][::-1], x, 0, z, 'y', 32, 'deck')
        T_.lathe([(RT+.0, 0), (RT+.03, 0), (RT+.03, .05), (RT+.0, .055)], x, dk(x, z)-.035, z, 'y', 40, 'grey'); [T_.bolt(x+(RT+.086)*math.sin(t), RIM-.11, z+(RT+.086)*math.cos(t), r=.011, ax='y') for t in [2*pi*i/20 for i in range(20)]]
        # the pipe guard that keeps her gunner off his own boat, on its five bent posts
        R = .74; h = .72; T_.lathe([(R+.018*math.cos(q), RIM+h+.018*math.sin(q)) for q in [2*pi*i/8 for i in range(9)]], x, 0, z, 'y', 44, 'grey')
        for i in range(5):
            t = a+pi/5+i*2*pi/5; s, c = math.sin(t), math.cos(t); o = lambda r, y: (x+r*s, y, z+r*c); T_.tube(bend([o(RT+.09, RIM-.42), o(RT+.09, RIM+.12), o(R+.0, RIM+.34), o(R, RIM+h)], .09, 4), .016, 8, 'grey')
            for y in (RIM-.34, RIM-.1): T_.push(T(x, y, z) @ RY(t)); T_.box(.09, .06, .03, 0, 0, RT+.075 if y > RIM-.2 else RT+.05, .006, 'grey'); T_.pop()
        # inside: the ammunition in its trays round the wall, the gunner's step
        for i in range(4): t = a+pi+(i-1.5)*.62; T_.push(T(x, fl, z) @ RY(t)); T_.box(.26, .2, .1, 0, .34, RT-.1, .012, 'grey'); T_.box(.2, .02, .06, 0, .45, RT-.1, .004, 'brass'); T_.pop()
        for k in range(3): t = a+(-2.0 if x < 0 else 2.0); T_.push(T(x, 0, z) @ RY(t)); T_.tube(bend([(-.12, dk(x, z)+.28+k*.3, RT), (-.12, dk(x, z)+.28+k*.3, RT+.07), (.12, dk(x, z)+.28+k*.3, RT+.07), (.12, dk(x, z)+.28+k*.3, RT)], .02, 2), .011, 6, 'grey'); T_.pop()


# ---- her day cabin -----------------------------------------------------------------------------------------------------------
Z1, Z2 = -1.3, -4.92; EAVE = 2.3; ROOF = lambda x: EAVE+.02+.29*(1-(min(1, abs(x)/(HX-.01)))**4.2)**.5


def cabin(out):
    C = P('Day_Cabin'); C.crease = 30; out.append(C); xt, zt, r = TUBS[1][0], TUBS[1][1], RT-.015; lim = lambda z: xt-math.sqrt(max(0, r*r-(z-zt)**2)) if abs(z-zt) < r else HX
    U = [0, .012, .035, .07, .12, .2, .32, .5, .68, .8, .88, .93, .965, .988, 1]; zs = [Z1, Z1-.02]+[lerp(Z1-.3, -4.0, i/8) for i in range(9)]+[-4.12, -4.2, -4.26]
    X = lambda u, z, e: lerp(-HX, e, u); G = [[(X(u, z, HX), ROOF(X(u, z, HX)), z) for u in U] for z in zs]; surf(C, G, 'grey', (0, 1, 0))
    zs = [-4.26, -4.262, -4.29, -4.33, -4.4, -4.5, -4.62, -4.76, Z2]; G = [[(X(u, z, min(HX, lim(z)) if z < -4.261 else HX), ROOF(X(u, z, min(HX, lim(z)) if z < -4.261 else HX)), z) for u in U] for z in zs]
    surf(C, G[1:], 'grey', (0, 1, 0)); s = math.sqrt(r*r-(HX-xt)**2); q = [(xt+r*math.sin(t), zt+r*math.cos(t)) for t in [lerp(0, math.atan2(HX-xt, s), i/6) for i in range(7)]]
    C.add([(xt, ROOF(xt), -4.26)]+[(HX, EAVE+.02, -4.26)]+[(a, ROOF(a) if a < HX-.002 else EAVE+.02, b) for a, b in q[::-1]], [tuple(range(len(q)+2))], 'grey')
    for sg, z2 in ((1, zt+s), (-1, Z2)):                                                                                 # its sides, the moulding under its roof, its lights
        surf(C, [[(sg*HX, EAVE, z), (sg*HX, dk(HX, z)-.03, z)] for z in [lerp(Z1, z2, i/6) for i in range(7)]], 'grey', (sg, 0, 0)); C.beam((sg*(HX+.02), EAVE+.01, Z1+.02), (sg*(HX+.02), EAVE+.01, z2), .06, .045, 'grey'); C.beam((sg*(HX+.012), dk(HX, Z1)+.02, Z1), (sg*(HX+.012), dk(HX, z2)+.02, z2), .03, .06, 'grey')
        [window(C, (sg*HX, 2.02, z), (0, 0, -sg), (0, 1, 0), (sg, 0, 0), .4, .24) for z in ((-1.85, -2.6, -3.35, -4.1) if sg < 0 else (-1.85, -2.6, -3.35))]; handrail(C, [(sg*1.02, ROOF(1.02)-.005, z) for z in ((-1.7, -2.2, -2.7, -3.2, -3.7, -4.2, -4.7) if sg < 0 else (-1.7, -2.2, -2.7, -3.2, -3.7))])
    ends = [(x, ROOF(x)) for x in [X(u, 0, HX) for u in U]]; e2 = [(x, y) for x, y in [(X(u, 0, lim(Z2)), 0) for u in U]]
    C.add([(x, y, Z1) for x, y in ends]+[(HX, dk(HX, Z1)-.03, Z1), (-HX, dk(HX, Z1)-.03, Z1)], [tuple(range(len(ends)+2))[::-1]], 'grey'); C.add([(x, ROOF(x), Z2) for x, _ in e2]+[(e2[-1][0], dk(.3, Z2)-.03, Z2), (-HX, dk(HX, Z2)-.03, Z2)], [tuple(range(len(e2)+2))], 'grey')
    C.box(.62, .035, .6, -.62, ROOF(.62)+.0, -1.75, .015, 'grey'); [C.box(.07, .04, .1, -.62+s*.2, ROOF(.62)+.02, -2.07, .008, 'dark') for s in (-1, 1)]; C.box(.5, .03, .5, -.3, ROOF(.3)+.012, -3.6, .015, 'grey'); [C.box(.5, .02, .03, -.3, ROOF(.3)+.032, -3.6+k*.15, .004, 'grey') for k in (-1, 0, 1)]
    cowl(C, -.75, ROOF(.75)-.03, -4.4, .3, .08, .3); mushroom(C, .55, -3.0, .1, .1, ROOF(.55)-.02); mushroom(C, -.5, -2.75, .08, .1, ROOF(.5)-.02)
    C.tube(bend([(.95, ROOF(.95), -2.5), (.95, ROOF(.95)+.16, -2.5), (.95, ROOF(.95)+.2, -2.42)], .04, 3), .02, 8, 'grey')
    # the screens and the companionway abaft it
    for x, za in ((-.63, Z2), (TUBS[1][0]+.33, zt-.51)):
        q = [(za, 2.82), (-5.3, 2.8) if za > -5.2 else (za-.04, 2.8), (-5.65, 2.66), (-5.9, 2.4), (-6.05, 2.05), (-6.1, dk(x, -6.1)-.02), (za, dk(x, za)-.02)]; C.side(q, .035, x, mat='grey'); C.tube([(x, y, z) for z, y in q[:-1]], .02, 8, 'grey'); C.beam((x+.03, dk(x, -5.6), -5.6), (x+.03, 2.62, -5.6), .03, .035, 'grey')
    surf(C, [[(x, dk(0, Z2)-.02, Z2-.03), (x, 2.82, Z2-.03)] for x in (-.63, .37)], 'grey', (0, 0, -1)); surf(C, [[(x, 2.4, Z2+.005), (x, 2.82, Z2+.005)] for x in (-.63, .37)], 'grey', (0, 0, 1)); C.beam((-.63, 2.83, Z2-.015), (.37, 2.83, Z2-.015), .05, .03, 'grey')
    C.box(.6, .92, .03, -.2, dk(0, Z2)+.5, Z2-.045, .01, 'wood'); [C.box(.46, .32, .012, -.2, dk(0, Z2)+.28+.42*k, Z2-.064, .006, 'wood') for k in (0, 1)]; C.lathe([(0, 0), (.02, .01), (.018, .03), (0, .04)], .02, dk(0, Z2)+.5, Z2-.06, '-z', 8, 'brass')
    C.push(T(-.45, dk(.45, -5.0), -5.1)); C.lathe([(.05, 0), (.06, .02), (.06, .38), (.03, .43), (.02, .46), (0, .46)], ax='y', seg=12, mat='red'); C.pop()


# ---- over her engines ----------------------------------------------------------------------------------------------------------
def engine(out):
    E = P('Engine_Deck'); E.crease = 32; out.append(E); y = lambda z: dk(.6, z)-.01
    q = fix([(1.12, -6.2), (1.12, -8.2), (-1.12, -8.2), (-1.12, -6.2)]); E.prism(q, y(-8.2)-.16, y(-6.2)+.06, 'grey', bottom=False); [E.box(2.24, .02, .04, 0, y(-6.2)+.065, z, .004, 'grey') for z in (-6.24, -7.2, -8.16)]; [E.bolt(sg*1.07, y(-6.2)+.062, -6.35-.2*k, r=.012) for sg in (1, -1) for k in range(10)]
    # the engine room's hatch with a skylight in each of its lids
    h = y(-6.2)+.06; E.box(.86, .2, 1.1, -.06, h+.09, -6.95, .02, 'grey')
    for s in (-1, 1): E.push(T(-.06, h+.2, -6.95) @ RZ(-s*.16)); E.box(.43, .035, 1.12, s*.215, .02, 0, .012, 'grey'); [E.box(.24, .02, .3, s*.22, .045, d, .01, 'glass') for d in (-.28, .28)]; [E.box(.3, .012, .36, s*.22, .038, d, .012, 'dark') for d in (-.28, .28)]; [E.cyl(.012, .08, s*.38, .045, d, 'z', 7, .002, 'dark') for d in (-.45, 0, .45)]; E.pop()
    [cowl(E, sg*.93, h-.02, z, .0 if z > -7 else pi, .095, .72) for sg in (1, -1) for z in (-6.55, -7.8)]
    # ready lockers for her guns, the case of her pump, coils of line
    for x, z, w, l, t in ((-.98, -5.6, .42, .82, .48), (.2, -5.62, .5, .5, .42), (.62, -7.35, .4, .5, .36), (-.62, -8.6, .8, .42, .4), (.62, -8.6, .8, .42, .4)):
        b = dk(x, z)-.02 if not -8.2 < z < -6.2 else h; E.box(w, t, l, x, b+t/2+.03, z, .015, 'grey'); E.box(w+.04, .03, l+.04, x, b+t+.045, z, .01, 'grey'); [E.box(.05, .06, .014, x+s*w*.28, b+t+.01, z-l/2-.012, .004, 'dark') for s in (-1, 1)]; [E.box(w+.02, .04, .05, x, b+.02, z+s*l*.35, .006, 'wood') for s in (-1, 1)]; [E.tube(bend([(x+s*(w/2), b+t*.55, z-.07), (x+s*(w/2+.04), b+t*.55, z-.07), (x+s*(w/2+.04), b+t*.55, z+.07), (x+s*(w/2), b+t*.55, z+.07)], .015, 2), .009, 6, 'dark') for s in (-1, 1)]
    lid_(E, .55, -10.55, .62, .62, hinge=-1); lid_(E, -.55, -10.55, .5, .5, hinge=-1); [mushroom(E, sg*.95, -9.35, .08) for sg in (1, -1)]
    # the ring of treads round her stern gun, its ready drums in their rack
    for i in range(10): t = 2*pi*i/10; E.push(T(0, dk(.4, ZO), ZO) @ RY(t)); E.box(.3, .014, .1, 0, .004, .82, .003, 'dark'); E.pop()
    for k in range(3): E.lathe([(0, 0), (.15, 0), (.155, .02), (.155, .15), (.15, .17), (.05, .175), (0, .175)], -.36+.36*k, dk(0, -8.25)+.05, -8.95+.0, 'y', 18, 'dark')
    E.box(1.14, .05, .4, 0, dk(0, -8.95)+.02, -8.95, .008, 'grey'); E.tube(bend([(-.55, dk(0, -8.95)+.05, -9.13), (-.55, dk(0, -8.95)+.2, -9.13), (.55, dk(0, -8.95)+.2, -9.13), (.55, dk(0, -8.95)+.05, -9.13)], .04, 3), .01, 6, 'grey')


# ---- her torpedo tubes -----------------------------------------------------------------------------------------------------------
TUBE = [((2.93, 2.13, 2.62), (2.19, 2.0, -3.5)), ((2.42, 1.98, -5.55), (1.36, 1.62, -11.55))]


def tubes(out):
    for n, (m, b) in enumerate(TUBE):
        for sg, w in ((1, 'Port'), (-1, 'Stbd')):
            p = P(f'{w}_Tube_{n+1}'); p.crease = 32; out.append(p); A, B = Vector((sg*m[0], m[1], m[2])), Vector((sg*b[0], b[1], b[2])); d = A-B; L = d.length; u = d/L; X = Vector((0, 1, 0)).cross(u).normalized(); Y = u.cross(X); M = Matrix(((X.x, Y.x, u.x, B.x), (X.y, Y.y, u.y, B.y), (X.z, Y.z, u.z, B.z), (0, 0, 0, 1))); p.push(M); r = .285
            fl = lambda z, o=.035, t=.028: [(r, z-t), (r+o, z-t), (r+o, z+t), (r, z+t)]
            # the barrel in its lengths, flange to flange, the bell of its mouth and the bore inside
            p.lathe([(r, .16)]+fl(.55)+fl(1.62)+fl(2.95)+fl(3.1)+fl(4.45)+fl(4.6)+fl(5.55)+[(r, L-.25), (r+.03, L-.12), (r+.055, L-.02), (r+.055, L), (r+.03, L+.004), (r-.005, L-.12), (r-.012, L-1.5), (0, L-1.5)], ax='z', seg=30, mat='grey')
            for z in (.55, 1.62, 2.95, 3.1, 4.45, 4.6, 5.55): [p.bolt((r+.022)*math.cos(t), (r+.022)*math.sin(t), z+.03, r=.009, ax='z') for t in [2*pi*i/14 for i in range(14)]]
            p.lathe([(0, L-.5), (.09, L-.505), (.17, L-.55), (.225, L-.64), (.25, L-.78), (.262, L-1.0), (.266, L-1.45)][::-1], ax='z', seg=26, mat='dark'); p.lathe([(.03, L-.52), (.045, L-.5), (.03, L-.44), (0, L-.43)], ax='z', seg=12, mat='brass')      # the fish's nose, a hand's length inside
            # its breech: the ribbed cap on its hinge, the impulse chamber over it with its valve and pipe
            p.lathe([(0, -.13), (.1, -.13), (.2, -.09), (.27, -.02), (r+.05, .0), (r+.05, .1), (r+.02, .13), (r, .16)], ax='z', seg=30, mat='grey'); [(p.push(RZ(i*pi/6)), p.side([(-.15, .06), (-.03, .3), (.06, .335), (.0, .2), (-.1, .06)], .018, 0, mat='grey'), p.pop()) for i in range(12)]; p.lathe([(0, -.17), (.06, -.17), (.06, -.12)], ax='z', seg=14, mat='dark')
            p.lathe([(0, .02), (.055, .03), (.09, .07), (.095, .12), (.095, .62), (.09, .67), (.055, .71), (.04, .72), (.04, .8), (0, .8)], .02, r+.12, 0, 'z', 18, 'grey'); [p.lathe([(.095, z-.02), (.108, z-.02), (.108, z+.02), (.095, z+.02)], .02, r+.12, 0, 'z', 18, 'dark') for z in (.2, .52)]; p.tube(bend([(.02, r+.12, .8), (.02, r+.12, .95), (.02, r-.02, 1.0)], .06, 4), .028, 9, 'dark'); [p.box(.1, .1, .05, .02, r+.02, z, .01, 'grey') for z in (.2, .52)]
            p.lathe([(.03, 0), (.03, .05), (.05, .06), (.05, .08), (0, .085)], .02+.09, r+.12, .36, 'x', 10, 'brass'); p.box(.16, .1, .12, -.2, r-.03, 1.25, .012, 'dark')
            p.beam((0, r+.01, 1.7), (0, r+.01, L-.35), .05, .03, 'grey'); [p.tube(bend([(-.07, r-.01, z), (-.07, r+.07, z), (.07, r+.07, z), (.07, r-.01, z)], .025, 3), .012, 7, 'dark') for z in (2.3, 4.0)]
            p.pop(); O = lambda x, y, z: M @ Vector((x, y, z))
            # its two saddles, strapped over, standing on their sole plates, the after one on a turntable; the training screw between
            for z, tt in ((1.62, 1), (4.52, 0)):
                c = O(0, 0, z); y0 = dk(c.x, c.z)-.02; yaw = math.atan2(u.x, u.z); p.push(T(c.x, 0, c.z) @ RY(yaw)); hy = c.y
                for q in (-.09, .09): p.push(T(0, 0, q)); a = [(r+.012)*1.0*pi for _ in (0,)]; arc = [((r+.004)*math.sin(t), hy-(r+.004)*math.cos(t)) for t in [lerp(-1.15, 1.15, i/10) for i in range(11)]]; pl = [(-.3, y0+.05), (.3, y0+.05)]+[(x_, y_) for x_, y_ in arc[::-1]]; V = [(x_, y_, s*.012) for s in (-1, 1) for x_, y_ in pl]; k = len(pl); p.add(V, [tuple(range(k))[::-1], tuple(range(k, 2*k))]+[(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)], 'grey'); p.pop()
                p.box(.68, .045, .34, 0, y0+.03, 0, .012, 'grey'); [p.bolt(s*.3, y0+.055, e*.13, r=.014) for s in (-1, 1) for e in (-1, 1)]; p.lathe([(r+.004, -.06), (r+.022, -.06), (r+.022, .06), (r+.004, .06)], 0, hy, 0, 'z', 30, 'grey'); [p.box(.06, .07, .14, s*(r+.035), hy, 0, .01, 'dark') for s in (-1, 1)]; [p.cyl(.012, .12, s*(r+.045), hy, 0, 'y', 7, .003, 'dark') for s in (-1, 1)]
                if tt: p.lathe([(.37, y0-.01), (.37, y0+.02), (.34, y0+.03), (0, y0+.03)], 0, 0, 0, 'y', 26, 'dark')
                p.pop()
            a, e = O(0, 0, 1.75), O(0, 0, 4.4); i = -sg*.24; f = lambda c, h: (c.x+i, dk(c.x, c.z)+h, c.z); p.tube([f(a, .1), f(e, .1)], .017, 8, 'dark'); s = a.lerp(e, .55); p.box(.12, .12, .2, *f(s, .09), .015, 'grey'); p.cyl(.02, .12, *[v+w_ for v, w_ in zip(f(s, .19), (0, 0, 0))], 'y', 8, .004, 'dark'); p.beam(f(s, .25), tuple(Vector(f(s, .25))+Vector((0, 0, .22))), .025, .02, 'dark'); p.cyl(.014, .1, f(s, 0)[0], f(s, .3)[1], s.z+.21, 'y', 8, .004, 'wood')
            for za, zb in ((1.9, 3.0), (4.3, 3.1)): p.tube([tuple(O(sg*.2, -.2, zb)), (O(sg*.3, 0, za).x, dk(O(sg*.3, 0, za).x, O(0, 0, za).z)+.03, O(0, 0, za).z)], .012, 7, 'grey')


# ---- her stern -----------------------------------------------------------------------------------------------------------------------
def stern(out):
    S = P('Stern'); S.crease = 34; out.append(S)
    # her smoke generator lying in its cradles, its valve and nozzle over the transom
    y = dk(0, -11.6)+.3; S.lathe([(0, -.56), (.1, -.55), (.18, -.5), (.215, -.43), (.215, .43), (.18, .5), (.1, .55), (0, .56)], 0, y, -11.55, 'x', 24, 'grey'); [S.lathe([(.215, q-.02), (.228, q-.02), (.228, q+.02), (.215, q+.02)], 0, y, -11.55, 'x', 24, 'dark') for q in (-.3, .3)]
    for q in (-.3, .3): S.push(T(q, y, -11.55)); S.add([(s*.02, b, a) for s in (-1, 1) for a, b in ((-.2, -.29), (.2, -.29), (.2, -.08), (.1, -.19), (-.1, -.19), (-.2, -.08))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)]+[(i, 6+i, 6+(i+1) % 6, (i+1) % 6) for i in range(6)], 'grey'); S.box(.12, .02, .46, 0, -.29, 0, .005, 'grey'); S.pop()
    S.lathe([(.03, 0), (.03, .06), (.055, .07), (.055, .1), (0, .1)], .57, y, -11.55, 'x', 12, 'brass'); S.tube(bend([(.62, y, -11.55), (.72, y, -11.55), (.72, y, -11.95), (.72, y-.05, -12.35)], .07, 4), .022, 8, 'dark'); S.lathe([(.022, 0), (.045, .1), (.05, .1), (.02, .02)], .72, y-.05, -12.33, '-z', 12, 'dark')
    # her six exhausts: the elbow through her transom, the muffler down its face with its flap valve
    tz = lambda y: lerp(ZC0, ZD0, (y-CY(ZC0))/(DY(ZD0)-CY(ZC0)))
    for sg in (1, -1):
        for x in (.62, 1.0, 1.38):
            y1, y0 = .72, -.14; w = .13; a, b = tz(y1), tz(y0); k = -sg*.0
            S.loft([[(sg*x-w+c, h+0, z-.02), (sg*x+w-c, h, z-.02), (sg*x+w, h, z-.06), (sg*x+w, h, z-.15), (sg*x+w-c*1.6, h, z-.2), (sg*x-w+c*1.6, h, z-.2), (sg*x-w, h, z-.15), (sg*x-w, h, z-.06)] for h, z, c in ((y0-.05, tz(y0-.05)+.06, .1), (y0, b, .04), (y1, a, .04), (y1+.05, tz(y1+.05)+.06, .1))], 'grey')
            for h in (y0+.14, y1-.14): S.box(2*w+.03, .035, .24, sg*x, h, tz(h)-.09, .008, 'dark')
            S.tube(bend([(sg*x, .95, tz(.95)+.08), (sg*x, .95, tz(.95)-.12), (sg*x, .74, tz(.74)-.12)], .08, 5), .062, 14, 'dark'); S.lathe([(.1, 0), (.1, .02), (.065, .03)], sg*x, .95, tz(.95), '-z', 14, 'grey'); S.tube([(sg*x, y0+.02, b-.12), (sg*x, y0-.16, b-.1)], .05, 12, 'dark'); S.lathe([(.05, 0), (.065, 0), (.065, -.02), (.05, -.02)], sg*x, y0-.14, b-.1, 'y', 12, 'dark')
            S.rod((sg*x+.1, .92, tz(.92)-.1), (sg*x+.1, .7, tz(.7)-.22), .008, 6, 'dark')
        q = sg*1.62; S.lathe([(.05, -.01), (.05, .02), (.03, .03), (.03, .1), (.05, .11), (.05, .13), (0, .14)], q, dk(q, -11.95), -11.95, 'y', 12, 'dark'); S.lathe([(.05, -.01), (.05, .02), (.03, .03), (.03, .1), (.05, .11), (.05, .13), (0, .14)], q, dk(q, -11.95), -11.72, 'y', 12, 'dark')
        S.tube(bend([(sg*.36, .85, tz(.85)-.03), (sg*.36, .85, tz(.85)-.12), (sg*.36, .1, tz(.1)-.12), (sg*.36, .1, tz(.1)-.03)], .04, 3), .014, 8, 'grey')
    [S.tube([(-.36, h, tz(h)-.12), (.36, h, tz(h)-.12)], .013, 8, 'grey') for h in (.7, .45, .2)]
    # her ensign staff raked over the stern, the wake light, the after chock
    S.tube([(-.3, dk(0, -12)+.02, -12.0), (-.3, dk(0, -12)+1.45, -12.4)], .018, 8, 'wood'); S.lathe([(0, 0), (.026, .012), (.026, .03), (0, .045)], -.3, dk(0, -12)+1.45, -12.4, 'y', 8, 'brass'); S.box(.09, .12, .09, -.3, dk(0, -12)+.05, -12.02, .01, 'dark')
    S.lathe([(.045, 0), (.045, .03), (.035, .04), (.035, .1), (.045, .11), (.02, .14), (0, .14)], .25, dk(0, -12)+.0, -12.05, 'y', 12, 'glass'); [cleat(S, sg*1.05, -11.95, .24, pi/2) for sg in (1, -1)]


# ---- her mast -----------------------------------------------------------------------------------------------------------------------
def mast(out):
    M = P('Mast'); M.crease = 40; out.append(M); y0 = ROOF(.3)-.01; F_ = [(-.36, y0, -1.5), (.36, y0, -1.5), (0, y0, -2.45)]; top = Vector((0, 5.0, -1.72)); L = [Vector(f) for f in F_]; e = [top+Vector((x, 0, z)) for x, z in ((-.1, .07), (.1, .07), (0, -.1))]
    for a, b in zip(L, e): M.tube([tuple(a), tuple(b)], .022, 9, 'grey'); M.box(.13, .03, .13, a.x, a.y+.02, a.z, .008, 'dark'); M.cyl(.02, .1, a.x, a.y+.06, a.z, 'x', 8, .003, 'dark')
    lv = lambda i, t: L[i].lerp(e[i], t); H_ = (0, .24, .46, .66, .84, 1)
    for t0, t1 in zip(H_, H_[1:]):
        for i, j in ((0, 1), (1, 2), (2, 0)): M.rod(tuple(lv(i, t1)), tuple(lv(j, t1)), .011, 6, 'grey'); M.rod(tuple(lv(i, t0)), tuple(lv(j, t1)), .008, 5, 'grey'); M.rod(tuple(lv(j, t0)), tuple(lv(i, t1)), .008, 5, 'grey')
    M.box(.3, .03, .26, 0, 5.01, -1.72, .008, 'grey'); M.tube([(0, 5.0, -1.72), (0, 6.35, -1.76)], .02, 9, 'grey'); M.tube([(-.85, 5.35, -1.73), (.85, 5.35, -1.73)], .016, 8, 'grey'); M.box(.06, .07, .07, 0, 5.35, -1.735, .01, 'dark'); [M.rod((s*.8, 5.35, -1.73), (0, 6.1, -1.75), .005, 4, 'dark') for s in (-1, 1)]
    for x, y in ((-.55, 5.4), (.55, 5.4), (0, 5.72)): M.lathe([(.04, 0), (.045, .015), (.036, .025), (.036, .09), (.045, .1), (.02, .125), (0, .13)], x, y, -1.66 if x == 0 else -1.73, 'y', 12, 'glass' if x else 'red')
    M.lathe([(.035, 0), (.035, .02), (.012, .04), (.012, .1)], 0, 6.35, -1.76, 'y', 8, 'dark'); M.beam((0, 6.46, -1.95), (0, 6.46, -1.55), .012, .012, 'dark'); M.side([(-2.08, 6.39), (-1.9, 6.44), (-1.9, 6.48), (-2.08, 6.53)], .008, 0, mat='dark'); [M.lathe([(0, -.03), (.03, 0), (0, .005)], .1*math.cos(t), 6.5, -1.76+.1*math.sin(t), 'x', 8, 'dark') for t in (0, 2.1, 4.2)]
    # the loop of her direction finder, halyards with her colours' toggles, the whip on her charthouse
    M.lathe([(.16+.014*math.cos(q), .014*math.sin(q)) for q in [2*pi*i/6 for i in range(7)]], 0, 5.24, -1.55, 'x', 26, 'grey'); M.cyl(.02, .08, 0, 5.05, -1.55, 'y', 8, .003, 'dark')
    for s in (-1, 1): [M.rod((s*x, 5.34, -1.73), (s*(x*.85+.1), 2.45, -2.1-.06*k), .004, 4, 'canvas') for k, x in enumerate((.72, .6))]
    M.lathe([(.05, 0), (.05, .03), (.03, .05), (.03, .16), (.014, .18)], 1.02, RY_(1.02)-.02, 1.52, 'y', 10, 'dark'); M.tube([(1.02, RY_(1.02)+.15, 1.52), (1.04, 5.0, 1.42), (1.07, 6.3, 1.25)], .008, 6, 'dark')
    M.tube([(0, 6.2, -1.76), (.2, 4.4, -6.5), (.25, 3.0, -9.3+.9), (.25, 2.2, -8.75)][:2]+[(.3, 3.2, -8.6)], .004, 4, 'dark'); M.tube([(.3, dk(.3, -8.62)+.4, -8.62), (.3, 3.2, -8.62)], .012, 7, 'grey')
