"""Steel Currents: Naval Battles. A Liberty ship, the Maritime Commission's EC2-S-C1, as she sailed in 1944: a 4-inch/50 on her bandstand in the bows and
another over her poop house, eight Oerlikons in their tubs, five hatches, three masts and ten booms swung up, her rafts on their skids, four boats.

Her hull is worked up in metres (liberty_lines.py). How her houses, masts and guns are laid out is off a detailed model of the class cut level by level; what every
fitting looks like is off photographs of the Jeremiah O'Brien, the one of them that still steams as she was built. Metres: +z her bow, +x to port, her water-line at nought."""
from merchant import *
import merchant as mc
from common import tub as tub_
from parts import anchor, rudder
from liberty_lines import L, STATIONS, STERN, f_

K = Deck(L, .02); MD = K.MD; E = L.edge
P.port_seg = 14; P.door_seg = 2
BD, NB, FB = 5.55, 8.15, 10.62                                              # her boat deck, her bridge deck, her flying bridge
M1, M2, M3 = 37.0, 21.5, -34.5; HM = 2.35                                    # her masts, her masthouses' height
G1, G2, YG1, YG2 = 58.3, -63.4, 8.55, 5.95
AFT = -17.2
OER = [(4.35, FB+.02, 5.15, .5), (-4.35, FB+.02, 5.15, -.5), (4.95, FB+.02, -6.35, 2.5), (-4.95, FB+.02, -6.35, -2.5), (6.05, 6.55, M1, 1.0), (-6.05, 6.55, M1, -1.0), (2.85, YG2, -55.4, 2.0), (-2.85, YG2, -55.4, -2.0)]


def four50(b, g):
    """The 4-inch/50 Mark 9 on its pedestal: the bolted cone, the carriage's cheeks, the pointer's and the trainer's seats, handwheels and sights either side, the recoil cylinder over the slide, the stepped barrel, the breech with its lever."""
    ty = 1.42; b.lathe([(0, 0), (.86, 0), (.86, .07), (.74, .12), (.52, .5), (.44, .78), (.54, .84), (.54, .93), (0, .93)], ax='y', seg=32, mat='grey'); b.bolts(18, .79, 0, .08, 0, r=.026); [put(b, RY(2*pi*i/9), P.side, [(.5, .1), (.72, .1), (.46, .6)], .03, 0, mat='grey') for i in range(9)]
    for q in (-1, 1):
        b.side([(-.42, .9), (.4, .9), (.24, ty+.1), (.08, ty+.2), (-.16, ty+.17)], .1, q*.34, mat='grey', c=.02); b.cyl(.13, .13, q*.42, ty, 0, 'x', 18, .015, 'grey'); b.beam((q*.34, 1.0, -.1), (q*.92, .98, -.26), .08, .08, 'grey')
        b.box(.34, .05, .34, q*.92, .84, -.62, .02, 'grey'); b.beam((q*.92, .98, -.26), (q*.92, .84, -.6), .05, .06, 'grey'); b.side([(-.8, .84), (-.74, .84), (-.8, 1.22), (-.86, 1.22)], .3, q*.92, mat='grey'); b.beam((q*.5, .3, .1), (q*.86, .2, -.1), .06, .06, 'grey'); b.box(.3, .03, .7, q*.86, .2, -.1, .01, 'grey')
        b.push(T(q*.72, 1.22, -.16)); b.handwheel(.2, 0, 0, 0, 'x', 'dark'); b.pop(); b.box(.2, .26, .3, q*.52, 1.2, -.12, .03, 'grey'); b.cyl(.045, .78, q*.5, ty+.36, .1, 'z', 12, .01, 'dark'); b.lathe([(.06, 0), (.075, .02), (.075, .1), (.05, .1)], q*.5, ty+.36, -.36, 'z', 12, 'dark'); b.beam((q*.38, ty+.1, .0), (q*.5, ty+.34, .05), .05, .05, 'grey')
    g.box(.4, .4, 1.3, 0, ty, .15, .06, 'grey'); g.lathe([(0, -.62), (.12, -.62), (.15, -.56), (.15, .7), (.12, .78), (.06, .8), (.06, 1.05), (0, 1.05)], 0, ty+.33, .12, 'z', 18, 'grey'); [g.beam((0, ty+.18, z), (0, ty+.42, z), .24, .08, 'grey') for z in (-.4, .62)]
    g.lathe([(0, -1.02), (.19, -1.02), (.215, -.95), (.215, -.5), (.19, .8), (.17, .86), (.16, 1.7), (.135, 1.76), (.09, 4.22), (.105, 4.32), (.108, 4.42), (.1, 4.46), (.051, 4.46), (.049, 4.15), (0, 4.15)], 0, ty, 0, 'z', 26, 'gun')
    g.beam((.17, ty+.05, -.86), (.42, ty+.12, -.92), .04, .06, 'dark'); g.cyl(.05, .1, .42, ty+.12, -.92, 'y', 10, .01, 'brass')
    return ty, 0.0


KINDS = {'m102s': (four50, 1), 'oer1': uf.KINDS['oer1']}
SEATS = [('m102s', 'Gun_1', 0, YG1, G1, 0), ('m102s', 'Gun_2', 0, YG2, G2, pi)]+[('oer1', f'Oerlikon_{i+1}', x, y, z, a) for i, (x, y, z, a) in enumerate(OER)]
SHEET = {'main': ['m102s'], 'names': ['1', '2'], 'train': 2.4, 'aa': [
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Eight single Oerlikons: a pair by her foremast, four at the corners of her flying bridge, a pair over her poop.'])]}
FIT = dict(seed=9, dense=1.2, bridges=('Bridge', 'Flying_Bridge'), no=())
LAMPS = [('Bridge', 'sl_us24', 3.95, FB+.3, -1.6)]
VIEWS = {'bow': ((44, 20, 98), (0, 5, 36), 34), 'quarter': ((-40, 22, -100), (0, 4, -34), 34), 'port': ((128, 14, 0), (0, 7, 0), 57), 'stbd': ((-128, 14, 0), (0, 7, 0), 57), 'top': ((0, 150, 0), (0, 0, .01), 50),
         'bridge': ((20, 17, 27), (0, 9, 2), 38), 'bridgea': ((-20, 18, -28), (0, 9, -5), 40), 'nav': ((0, 19, 19), (0, 11, 1), 44), 'fcsl': ((12, 13, 74), (0, 7, 57), 40), 'fcsls': ((13, 12, 47), (0, 7, 57), 44), 'waist': ((15, 15, 18), (0, 6, 31), 50), 'aft': ((14, 14, -20), (0, 6, -36), 48),
         'stern': ((12, 12, -80), (0, 5, -58), 42), 'poop': ((-10, 13, -44), (0, 6, -58), 46), 'mast': ((14, 24, 52), (0, 15, 36), 50), 'side': ((26, 8, -6), (6, 5, -9), 46), 'under': ((18, -6, -78), (0, -3, -58), 36), 'hatch': ((5, 8.5, 37), (0, 4.6, 29), 50), 'winch': ((3.4, 6.6, 31.5), (1.2, 5.2, 35), 44)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=26); H.crease = 40; out.append(H)
    underwater(out); sides(out); bulwarks(out); forecastle(out); bandstand(out); holds(out); masts(out); gun_houses(out); midship(out); boat_deck(out); bridge(out); flying(out); funnel(out); boats(out); poop(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


def underwater(out):
    k = P('Keel'); k.crease = 40; out.append(k); bilge_keel(k, L, -20, 20, y=lambda z: -7.55, d=.36)
    # her deadwood, fined away down to her keel under the rise of her after body
    DW = [(-45.5, [(-8.46, .9), (-8.2, 1.5), (-7.4, 2.0), (-7, 2.2), (-6.6, 2.3)]), (-50, [(-8.46, .3), (-8.25, .6), (-7.4, 1.05), (-7, 1.25), (-6.3, 1.5)]), (-54, [(-8.46, .2), (-8.3, .42), (-7, .75), (-5.4, 1.1), (-4.7, 1.2)]),
          (-57.2, [(-8.46, .17), (-8.3, .32), (-7, .44), (-4.6, .75), (-3.2, .95)]), (-59.2, [(-8.46, .15), (-8.3, .27), (-6.4, .34), (-3.8, .5), (-2.6, .62)]), (-59.9, [(-8.46, .1), (-8.3, .16), (-6.4, .2), (-3.8, .28), (-2.4, .36)])]
    k.loft([[(w, y, z) for y, w in q]+[(-w, y, z) for y, w in q[::-1]] for z, q in DW], 'hull')
    # her stern frame: the shoe under her one screw, her rudder hung on the post behind it, the boss
    k.loft([[(a, h, z) for a, h in ((w, y0), (w, y1), (-w, y1), (-w, y0))] for z, y0, y1, w in ((-59.4, -8.46, -7.95, .2), (-62, -8.46, -8.06, .2), (-65.3, -8.42, -8.1, .16))], 'hull'); k.beam((0, -8.2, -63.75), (0, -.9, -63.75), .34, .4, 'hull')
    k.lathe([(.2, -61.55), (.5, -61.2), (.62, -60.2), (.6, -59.2), (.4, -57.6), (.1, -56.4)], 0, -5.0, 0, 'z', 26, 'hull')
    rudder(k, [(-8.0, -63.98), (-5, -63.98), (-1.35, -63.98)], [(-8.0, -65.35), (-6, -65.75), (-3, -65.75), (-1.35, -65.2)], .34); [k.box(.42, .28, .62, 0, v, -63.95, .04, 'hull') for v in (-7.2, -5.2, -3.2)]


def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F)
    for sg in (1, -1):
        F.tube([(sg*(E(z)+.02), MD(E(z), z)-.02, z) for z in [lerp(-66.8, 66.6, i/90) for i in range(91)]], .05, 6, 'grey')                                 # the heavy angle her bulwark stands on
        for z, u in ((58.6, 1.9), (55.4, 1.9), (-52, 1.35), (-54.2, 1.35), (-56.4, 1.35), (-58.6, 1.4), (-60.6, 1.4)): side_port(F, L, sg, z, MD(E(z), z)-u, .15)
        for z in (30, 13.4, 2.2, -9.4, -21, -38): v = 1.3; x = L.half(z, v); F.tube([(sg*(x-.05), v, z), (sg*(x+.07), v-.02, z)], .11, 10, 'grey')
        for z0, z1 in ((29.6, 30.4), (-13.4, -12.6)): [F.tube([(sg*(L.half(z0, v)-.02), v, z0), (sg*(L.half(z0, v)+.1), v, z0), (sg*(L.half(z1, v)+.1), v, z1), (sg*(L.half(z1, v)-.02), v, z1)], .018, 4, 'rail') for v in [.4+.36*i for i in range(9)]]
        q = Vector((sg*(L.half(62.2, 3.0)+.03), 3.0, 62.2)); F.tube([tuple(q+Vector((sg*.02, .5*math.sin(a), .42*math.cos(a)))) for a in [2*pi*i/22 for i in range(22)]], .11, 8, 'grey', closed=True); anchor(F, L, 62.2, 2.55, 1.25)
    F.tube([(0, v, z+.03) for v, z in ((-7.9, 61.8), (-6.6, 62.6), (-5, 63.05), (-3, 63.6), (-1, 64.25), (1, 65.0), (2.5, 65.6), (4.5, 66.5), (6.2, 67.26))], .07, 8, 'hull')


def BH(z): return table([(-67.3, 1.02), (50, 1.02), (60, 1.12), (67.3, 1.25)])(z)
def bulwarks(out):
    B = P('Bulwarks'); out.append(B); slot = lambda *zz: [(z, 1.15, .06, .2) for z in zz]
    mc.bulwark(B, E, MD, -22.6, 64.6, BH, slot(56, 48.6, 45.8, 42.6, 33.4, 30.2, 27, 23.4, 17.8, 14.6, 11.4, 7.6, 1.2, -5.4, -9.0, -12.6, -16, -19.6), [(61.8, 1.7), (53.2, .8), (39.6, .8), (25.2, .8), (3.8, .8), (-3, .8), (-21, .8)])
    mc.bulwark(B, E, MD, -58.6, -28.4, BH, slot(-31.8, -34.8, -37.8, -41, -44.2, -47.4, -52.6, -55.8), [(-30.2, .8), (-39.4, .8), (-50.2, 1.2)])
    # her stem's round, and her stern's
    for z0, sgn, zs in ((64.6, 1, (64.6, 65.2, 65.8, 66.3, 66.7, 67.0, 67.2, 67.27)), (-58.6, -1, (-58.6, -60, -61.4, -62.6, -63.8, -64.8, -65.6, -66.2, -66.7, -67.0, -67.2, -67.28))):
        half = [(E(z) if abs(z) < 67.26 else .0, z) for z in zs]; pts = half+[(-x, z) for x, z in half[::-1] if x > .01]; m = len(pts)
        for d, k in ((0, 1), (.03, -1)):
            G = [[(x*(1-d/max(.4, abs(x))), MD(x, z)+v, z-sgn*d*(1 if abs(x) < 1.5 else .3)) for x, z in pts] for v in (-.03, None or 1.0)]; G[1] = [(a, MD(x, z)+BH(z), c) for (a, _, c), (x, z) in zip(G[1], pts)]
            for i in range(m-1): a, b = pts[i], pts[i+1]; o = ((a[0]+b[0])*.5, 0, sgn*2.0*(1 if abs(a[0]) < 3 else .1)); surf(B, [[G[0][i], G[0][i+1]], [G[1][i], G[1][i+1]]], 'grey', tuple(k*c for c in o))
        q = [(x*.985, MD(x, z)+BH(z), z-sgn*.03) for x, z in pts]; [B.beam(a, b, .2, .05, 'grey') for a, b in zip(q, q[1:]) if math.dist(a, b) > .01]
        for x, z in pts[1:-1:2]: n = Vector((x*.35, 0, sgn*1.0)).normalized(); f = MD(x, z); B.push(T(x-n.x*.03, f, z-n.z*.03) @ RY(math.atan2(n.x, n.z))); B.side([(0, BH(z)-.03), (-.1, BH(z)-.03), (-.5, -.02), (0, -.02)], .025, 0, mat='grey'); B.pop()
    for sg in (1, -1): lines_on(B, [(sg*(E(z)-.04), z) for z in (-22.7, -24.6, -26.5, -28.3)], lambda x, z: MD(x, z)-.01, every=1.3, h=1.02)               # the gate for her brow, abreast of No.4


def forecastle(out):
    F = P('Forecastle'); out.append(F); windlass(F, 0, MD(0, 60.6), 60.6)
    for sg in (1, -1):
        h, w = (sg*1.0, 63.2), (sg*.88, 61.2); n = 8; F.cable([(lerp(h[0], w[0], i/n), MD(.5, lerp(h[1], w[1], i/n))+.12+.45*(i/n)**2, lerp(h[1], w[1], i/n)) for i in range(n+1)], .085); F.lathe([(.5, 0), (.5, .08), (.34, .14), (.3, -.05), (0, -.05)], h[0], MD(1, h[1])+.0, h[1], 'y', 22, 'grey')
        moor(F, sg*2.3, MD(2.3, 62.4), 62.4, sg*.35, 1.0); moor(F, sg*4.6, MD(4.6, 54.9), 54.9, sg*.16, 1.0); mc.pipe_run(F, [(sg*3.75, MD(3.8, 52)+.18, 52), (sg*4.6, MD(4.6, 40)+.18, 40), (sg*4.6, MD(4.6, 24)+.18, 24), (sg*4.6, MD(4.6, 7)+.18, 7)], .055)
        mc.cowl(F, sg*3.35, MD(3.3, 51.9), 51.9, .36, 2.0, sg*.3)
    F.tube([(0, MD(0, 66.2), 66.1), (0, MD(0, 66.2)+4.2, 66.5)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .1)], 0, MD(0, 66.2)+4.2, 66.5, 'y', 10, 'grey'); hatch(F, 0, MD(0, 64.2), 64.3, .8, .9)
    F.lathe([(.2, 0), (.2, .06), (.07, .1), (.07, 1.0), (0, 1.0)], 1.2, MD(1, 65.2), 65.0, 'y', 12, 'grey'); F.lathe([(.0, .5), (.06, .5), (.1, .44), (.15, .2), (.24, .0), (.21, .0)], 0, MD(0, 62)+1.5, 62.7, 'y', 18, 'brass'); F.tube(bend([(-.35, MD(0, 62.7), 62.7), (-.35, MD(0, 62.7)+2.1, 62.7), (.35, MD(0, 62.7)+2.1, 62.7), (.35, MD(0, 62.7), 62.7)], .3, 5), .04, 8, 'grey')
    # the house under the bandstand
    o = [(2.1, 52.6), (2.1, 55.9)]; F.prism(M(o), MD(0, 53)-.2, YG1-.14, 'grey', top=False, bottom=False); W = Wall(F, o, MD(2, 54), YG1-.14); W.door(W.z(54.0)); W.plates(1.2); W.ports(1.8, 1.9); [F.door(sg*1.1, MD(1, 52.6)+.2, 52.6, 'z-', .7, 1.55) for sg in (1, -1)]; F.box(1.0, .5, .3, 0, MD(0, 52.4)+.6, 52.42, .02, 'grey')


ST1 = [(2.6, 52.3), (3.2, 53.4), (3.2, 56.6)]+[(3.2*math.cos(t), G1-.6+3.2*math.sin(t)*1.0) for t in [pi/2*i/10 for i in range(11)]]
def bandstand(out):
    B = P('Bandstand'); out.append(B); o = [q for i, q in enumerate(ST1) if not i or math.dist(q, ST1[i-1]) > .02]; o[-1] = (0, o[-1][1]); deck_plate(B, M(o), YG1, .14)
    ring = [q for q in o if q[1] > 55.4]; ring = [(3.2, 55.4)]+ring; k = .12; full = ring+[(-x, z) for x, z in ring[::-1] if x > .01]; IN = lambda x, z: (x*(1-k/3.2), G1-.6+(z-G1+.6)*(1-k/3.2) if z > G1-.6 else z)
    for y0, y1, th in ((YG1-.1, YG1+1.18, 0),):
        a = [(x, y1, z) for x, z in full]; b = [(IN(x, z)[0], y1, IN(x, z)[1]) for x, z in full]; surf(B, [a, b], 'grey', (0, 1, 0))
        for i in range(len(full)-1): p_, q_ = full[i], full[i+1]; n_ = (p_[0]+q_[0], 0, (p_[1]+q_[1]-2*56.0)*1.0); surf(B, [[(p_[0], y0, p_[1]), (q_[0], y0, q_[1])], [(p_[0], y1, p_[1]), (q_[0], y1, q_[1])]], 'grey', n_); u, v = IN(*p_), IN(*q_); surf(B, [[(u[0], YG1, u[1]), (v[0], YG1, v[1])], [(u[0], y1, u[1]), (v[0], y1, v[1])]], 'grey', tuple(-c for c in n_))
        for sg in (1, -1): x, z = sg*3.2, 55.4; B.beam((x-sg*.06, YG1, z+.01), (x-sg*.06, y1, z+.01), .14, .05, 'grey')
        for v in (y0+.03, lerp(y0, y1, .52), y1): B.tube([(x*1.003, v, z+(.01 if z > G1 else 0)) for x, z in full], .03, 5, 'grey')
        for i in range(0, len(full), 3): x, z = full[i]; B.beam((x*1.004, y0, z), (x*1.004, y1, z), .06, .05, 'grey')
    lines_on(B, [(3.1, 55.3), (3.1, 53.45), (2.5, 52.4), (.6, 52.4)], YG1, every=1.3); lines_on(B, [(-3.1, 55.3), (-3.1, 53.45), (-2.5, 52.4), (-.6, 52.4)], YG1, every=1.3); B.rungs(0, MD(0, 52)+.3, YG1+.2, 52.58, 'z-', .46, .32, .2)
    for sg in (1, -1):
        for x, z in ((2.95, 57.4), (2.35, 60.1), (2.9, 53.6)): B.tube([(sg*x, MD(x, z)-.02, z), (sg*x, YG1-.14, z)], .11, 12, 'grey'); B.box(.42, .05, .42, sg*x, MD(x, z)+.02, z, .01, 'grey'); [put(B, T(sg*x, YG1-.14, z) @ RY(a), web, [(.1, 0), (.34, 0), (.1, -.45)], .03) for a in (0, pi/2, pi, 3*pi/2)]
        B.beam((sg*2.95, YG1-.24, 53.5), (sg*2.95, YG1-.24, 57.6), .1, .2, 'grey'); B.rod((sg*2.95, MD(3, 57.4)+.3, 57.4), (sg*2.35, YG1-.7, 60.1), .035, 6, 'grey')
        for t in (.55, .95, 1.35, 1.9): x, z = sg*2.72*math.sin(t), G1-.6+2.72*math.cos(t); B.push(T(x, YG1, z) @ RY(sg*t)); B.box(.72, .7, .34, 0, .38, 0, .03, 'grey'); B.box(.76, .05, .38, 0, .75, 0, .01, 'grey'); [B.cube(.06, .12, .04, q*.22, .64, -.19, 'dark') for q in (1, -1)]; B.pop()
        F_ = B; F_.push(T(sg*2.6, YG1, 54.4)); F_.box(.5, .8, 1.3, 0, .42, 0, .03, 'grey'); F_.pop()
    B.beam((0, YG1-.24, 56.2), (0, YG1-.24, 60.6), .12, .22, 'grey'); [B.beam((-3.0, YG1-.22, z), (3.0, YG1-.22, z), .1, .18, 'grey') for z in (53.6, 57.4)]; B.beam((-2.3, YG1-.22, 60.1), (2.3, YG1-.22, 60.1), .1, .18, 'grey')
    B.tube([(0, MD(0, G1)-.1, G1), (0, YG1-.1, G1)], .34, 20, 'grey')


HATCH = [(40.6, 50.4), (25.2, 33.4), (9.2, 17.6), (-30.4, -19.4), (-49.4, -38.6)]
def holds(out):
    H = P('Hatches'); out.append(H)
    for i, (a, b) in enumerate(HATCH): mc.hatch_(H, MD, a, b, 3.05, .95, i+3, boards=i in (1, 4))
    D_ = P('Deck_Fittings'); out.append(D_)
    for sg in (1, -1):
        for z in (46.4, 27.6, 12.2, -24.8, -44.6): x = E(z)-1.35; moor(D_, sg*x, MD(x, z), z, 0, .95)
        for x, z, r, h, a in ((4.0, 34.9, .2, .7, 0), (4.0, 19.0, .2, .7, 0), (4.0, -36.7, .2, .7, 0), (5.7, 42, .18, .6, 0), (6.4, 16, .18, .6, 0), (6.6, -29, .18, .6, 0), (6.4, -41.5, .18, .6, 0)): us.vent_goose(D_, sg*x, MD(x, z), z, h, .12, a)
        for z in (49.4, 31, 15.2, -21.6, -47): x = 3.95; D_.push(T(sg*x, MD(x, z), z) @ RY(sg*pi/2)); D_.box(.9, .5, .4, 0, .27, 0, .02, 'grey'); D_.box(.94, .04, .44, 0, .54, 0, .01, 'grey'); D_.pop()
        for z in (39.4, 24.4, 7.4, -31.8, -50.6): x = 5.2; D_.lathe([(.14, 0), (.14, .12), (.07, .14), (.07, .3), (.12, .32), (.12, .38), (0, .4)], sg*x, MD(x, z), z, 'y', 12, 'grey')
        for z in (44.5, 28.6, 13, -26, -42.4): x = E(z)-1.1; us.hosereel(D_, sg*x, MD(x, z), z+1.9, sg*pi/2)
        mc.pipe_run(D_, [(sg*4.6, MD(4.6, -18.5)+.18, -18.5), (sg*4.6, MD(4.6, -51)+.18, -51)], .055); mc.pipe_run(D_, [(sg*4.75, MD(4.6, -18.5)+.2, -18.5), (sg*4.75, MD(4.6, -51)+.2, -51)], .035)
        for z in (47.6, 42.6, 32.2, 26.4, 16.4, 10.2, -20.6, -29, -39.8, -48): D_.box(.18, .1, .3, sg*(E(z)-.75), MD(E(z)-.7, z)+.05, z, .01, 'grey'); D_.ring(.08, .02, sg*(E(z)-.75), MD(E(z)-.7, z)+.17, z, 'x', 10, 5, 'dark')


def masts(out):
    A = P('Masthouses'); out.append(A); R = P('Masts'); out.append(R); W = P('Winches'); out.append(W); C = P('Cowls'); out.append(C); B = P('Booms'); out.append(B)
    for i, (z, yt, r0, tw, tops, l) in enumerate(((M1, 18.2, .52, 2.05, ((.0, -.66), (.42, .6)), 1.15), (M2, 16.6, .5, 2.0, ((0, .64),), 1.0), (M3, 16.8, .5, 2.0, ((0, -.64), (.42, .58)), 1.15))):
        y = MD(0, z); top = house_(A, y, z, 2.5, l, HM, ('z+0.75', 'z-0.75'), i+1); at = cargo_mast(R, z, y, yt, r0, r0*.8, tw, 1.7, (6.6, 7.6, 6.8)[i], tops, 'z-' if i != 1 else 'z+')
        fw, af = {0: ((50.0, 40.6), (25.6, 33.4)), 1: ((33.2, 25.2), (9.6, 17.6)), 2: ((-19.8, -30.4), (-49.0, -38.6))}[i]
        for s, (far, near) in ((1, fw), (-1, af)):
            for sg in (1, -1):
                if i == 1 and s > 0: continue                                         # No.2 is worked from her foremast
                hx = sg*2.15; heel = (hx, top+.34, z+s*(l-.05)); reach = 10.8 if i != 1 else 9.6; hd = (sg*(4.4 if sg > 0 else 5.6), top+(10.4 if sg > 0 else 9.4), z+s*reach); A.box(.5, .1, .5, hx, top+.03, z+s*(l-.05), .01, 'grey')
                q = z+s*reach*.93; gx = E(q)-.75; mc.derrick(B, heel, hd, at(sg, s*.36), .19, (sg*2.6, MD(2.6, q)+1.25, z+s*reach*.8), ((sg*gx, MD(gx, z+s*4.5), z+s*4.5), (-sg*2.9, MD(2.9, z+s*(l+.7))+.0, z+s*(l+.7))), (sg*1.5, y+1.0, z+s*(l+1.25)))
            for sg in (1, -1):
                if i == 1 and s > 0: continue
                winch(W, sg*1.62, MD(1.6, z+s*(l+1.35)), z+s*(l+1.35), 0 if s > 0 else pi)
        for sg in (1, -1):
            r, h = ((.62, 3.3), (.58, 3.1), (.62, 3.3))[i]; mc.cowl(C, sg*1.55, top, z+(.05 if sg > 0 else -.1), r, h, (0 if (sg > 0) == (i != 1) else pi)+sg*.12)
            if i != 1: mc.cowl(C, sg*.95, top, z+(-.75 if sg > 0 else .78), .2, 1.3, 0 if sg > 0 else pi)
        lines_on(A, [(2.45, z-l+.1), (2.45, z+l-.1)], top, wires=2, every=.9); lines_on(A, [(-2.45, z-l+.1), (-2.45, z+l-.1)], top, wires=2, every=.9); A.rungs(2.62, y+.2, top+.1, z, 'x+', .42, .32, .1); A.rungs(-2.62, y+.2, top+.1, z, 'x-', .42, .32, .1)
        yh = yt-1.4; f = [(E(z+e)-.32, z+e) for e in (-3.4, -1.2, 1.2, 3.4)]
        for sg in (1, -1): shrouds(R, [(sg*.42, yh, z+e*.1) for e in (-3, -1, 1, 3)], [(sg*x, q) for x, q in f], MD)


def gun_houses(out):
    """The two round tubs abreast of her foremast on their ready-room boxes."""
    A = P('Fore_Tubs'); out.append(A)
    for sg in (1, -1):
        x, y, z, _ = OER[4 if sg > 0 else 5]; f = MD(x, z); o = [(x+a, z+b) for a, b in ((-.95, -1.1), (.95, -1.1), (.95, 1.1), (-.95, 1.1))]; A.prism(o, f-.15, y-.1, 'grey', bottom=False, top=False); mc.gun_tub(A, x, y, z, 1.32, 1.1, (-sg*pi/2, .75)); A.door(x, f+.2, z-1.1, 'z-', .66, 1.45); A.port(x, f+1.35, z+1.1, 'z+', .15)
        for a in range(8): t = 2*pi*a/8+.39; A.push(T(x, y-.1, z) @ RY(t)); web(A, [(.95, 0), (1.4, 0), (.95, -.75)], .035) if abs(math.sin(t)) < .95 else None; A.pop()
        A.rungs(x-sg*.97, f+.2, y+.9, z, 'x-' if sg > 0 else 'x+', .42, .32, .12); A.tube([(x+sg*.99, f+.9+.36*math.sin(t), z+.36*math.cos(t)) for t in [2*pi*i/20 for i in range(20)]], .07, 8, 'canvas', closed=True)
    F = P('Raft_Skids'); out.append(F)
    for sg in (1, -1):
        for z in (28.9, 13.6, -42.6): x = E(z)-1.45; mc.skid(F, sg, sg*x, MD(x, z), z)


# ---- her house amidships -----------------------------------------------------------------------------------------------------------------------------------------------
X1, X2, X3 = 5.45, 5.25, 4.1; ZF = 5.5
O1 = [(X1, AFT), (X1, 5.0), (X1-.5, ZF)]; O2 = [(X2, -8.8), (X2, 5.0), (X2-.45, ZF)]; O3 = [(X3, -6.7), (X3, -.7), (X2, -.7), (X2, 5.0), (X2-.45, ZF)]


def midship(out):
    A = P('Midship_House'); out.append(A); A.prism(M(O1), MD(X1, -8)-.12, BD-.12, 'grey', top=False, bottom=False)
    W = Wall(A, O1[:2], MD(X1, -6), BD-.12); W.door(W.z(-15.9), W.z(-9.6), W.z(-1.2)); W.ports(1.55, 1.75, .17); W.fill(11, ('hose', 'jbox', 'pipes', 'lamp', 'buoy'), .5, .35); W.plates(2.2)
    for sg in (1, -1):
        [A.port(sg*x, MD(0, 5)+1.6, ZF, 'z+', .17) for x in (.8, 2.4, 4.0)]; [A.port(sg*x, MD(0, -17)+1.6, AFT, 'z-', .17) for x in (1.2, 4.7)]; A.door(sg*3.1, MD(3, AFT)+.22, AFT, 'z-', .72, 1.6); A.beam((sg*X1, MD(5, 5), 5.0), (sg*X1, BD, 5.0), .06, .06, 'grey')
        us.hosereel(A, sg*4.55, MD(4.5, AFT)+.0, AFT-.3, pi)
    B = P('Boat_Deck'); out.append(B); half = [(3.2, AFT-.55), (8.45, AFT-.55), (8.62, AFT-.3), (8.62, 2.2), (X1+.06, 2.2), (X1+.06, 5.02), (X1-.47, ZF+.05)]; deck_plate(B, M(half), BD, .12)
    for sg in (1, -1):
        B.beam((sg*8.56, BD-.24, AFT-.5), (sg*8.56, BD-.24, 2.2), .1, .3, 'grey'); B.beam((sg*3.2, BD-.2, AFT-.5), (sg*8.5, BD-.2, AFT-.5), .1, .22, 'grey')
        for i in range(12): z = lerp(AFT-.4, 2.05, i/11); B.beam((sg*X1, BD-.2, z), (sg*8.5, BD-.2, z), .07, .16, 'grey')
        for i in range(7): z = lerp(AFT-.3, 1.95, i/6); y = MD(8.6, z)+1.0; B.beam((sg*8.56, y, z), (sg*8.56, BD-.2, z), .16, .12, 'grey'); [put(B, T(sg*8.56, BD-.36, z) @ RY(a), web, [(.06, 0), (.45, 0), (.06, -.42)], .03) for a in (pi/2, -pi/2)]
        lines_on(B, [(sg*3.3, AFT-.48), (sg*4.7, AFT-.48)], BD, every=1.3); lines_on(B, [(sg*5.7, AFT-.48), (sg*8.5, AFT-.48), (sg*8.5, -16.8)], BD, every=1.3); lines_on(B, [(sg*8.5, z) for z in (-8.9, -8.1)], BD, every=1.1); lines_on(B, [(sg*8.5, -.2), (sg*8.5, 2.1), (sg*(X1+.1), 2.1)], BD, every=1.2)
        stair(B, (sg*5.2, MD(5, AFT-2.0), AFT-2.2), (sg*5.2, BD, AFT-.55), .74)
        [B.box(.8, .62, .55, sg*x, BD+.32, z, .03, 'grey') for x, z in ((3.6, -10.4), (3.6, -15.4))]; us.mushroom(B, sg*3.6, BD, -12.6, .26, .8)


def boat_deck(out):
    """Her engine casing's top and skylight abaft her upper house, the fan house, the tall cowls that feed her fire room."""
    A = P('Engine_Casing'); out.append(A); y = BD; A.prism(M([(2.9, -14.6), (2.9, -9.4)]), y-.05, y+.95, 'grey', bottom=False, top=False); A.prism(M([(2.98, -14.68), (2.98, -9.32)]), y+.88, y+.95, 'grey')
    for sg in (1, -1):                                                              # the skylight: a ridge with three lids a side, each with two lights, and the quadrants that hold them
        for i in range(3):
            z = -10.6-1.5*i; a = Vector((sg*2.2, y+.98, z)); b = Vector((sg*.12, y+1.75, z)); u = (b-a).normalized(); n = Vector((0, 0, 1)).cross(u)*(1 if sg < 0 else -1); n = n if n.y > 0 else -n; c = (a+b)/2+n*.05
            A.push(Matrix(((u.x, n.x, 0, c.x), (u.y, n.y, 0, c.y), (0, 0, 1, c.z), (0, 0, 0, 1)))); A.box((b-a).length, .07, 1.32, 0, 0, 0, .015, 'grey'); A.pop(); [window(A, tuple(c+n*.045+Vector((0, 0, e))), (0, 0, 1), tuple(u), tuple(n), .34, .34, .16) for e in (-.34, .34)]
            A.beam((sg*2.25, y+.98, z), (sg*2.6, y+1.3, z), .03, .05, 'dark')
    A.side([(-14.5, y+.95), (-9.5, y+.95), (-9.5, y+1.7), (-14.5, y+1.7)], .1, 0, mat='grey'); [A.front([(-2.2, y+.94), (2.2, y+.94), (.1, y+1.72), (-.1, y+1.72)], .05, z, mat='grey') for z in (-9.82, -14.36)]
    A.prism(M([(1.55, -17.0), (1.55, -15.3)]), y-.05, y+2.1, 'grey', bottom=False, top=False); A.prism(M([(1.65, -17.1), (1.65, -15.2)]), y+2.02, y+2.1, 'grey'); A.door(.6, y+.15, -15.3, 'z+', .7, 1.6); A.port(-.7, y+1.4, -15.3, 'z+', .16)
    for sg in (1, -1): us.louvre(A, sg*1.56, y+1.2, -16.2, 'x+' if sg > 0 else 'x-', .9, .8)
    C = P('Boat_Deck_Cowls'); out.append(C); [mc.cowl(C, sg*3.95, y, -9.6, .52, 5.2, 0 if sg > 0 else pi-.5) for sg in (1, -1)]; [mc.cowl(C, sg*2.3, y+2.1-2.1, -16.2, .4, 3.3, pi+sg*.4) for sg in (1, -1)]


def lights(p, xs, y, z, w=.46, h=.62): [window(p, (x, y, z), (1, 0, 0), (0, 1, 0), (0, 0, 1), w, h, .06) or p.box(w+.18, .04, .2, x, y+h/2+.09, z+.08, .01, 'grey') for x in xs]
def bridge(out):
    A = P('Upper_House'); out.append(A); A.prism(M(O2), BD-.02, NB-.12, 'grey', top=False, bottom=False); W = Wall(A, O2[:2], BD, NB-.12); W.door(W.z(-7.9), W.z(-2.2)); W.ports(1.6, 1.8, .17); W.plates(2.3); W.fill(5, ('hose', 'jbox', 'stow', 'pipes', 'lamp', 'buoy'), .5, .4)
    for sg in (1, -1):
        [A.port(sg*x, BD+1.6, ZF, 'z+', .17) for x in (.8, 2.4, 4.0)]; [A.port(sg*x, BD+1.6, -8.8, 'z-', .17) for x in (1.0, 3.9)]; A.door(sg*2.4, BD+.15, -8.8, 'z-'); A.beam((sg*(X2-.0), BD, 5.0), (sg*X2, NB, 5.0), .05, .05, 'grey')
    B = P('Bridge_Deck'); out.append(B); wing = [(X2-.1, -8.95), (X2+1.0, -8.95), (X2+1.0, 2.35), (8.66, 2.35), (8.66, 5.3), (X2+.05, 5.3), (X2-.42, ZF+.05)]; deck_plate(B, M(wing), NB, .12)
    for sg in (1, -1):
        for z in (2.45, 5.2): B.front([(sg*X2, NB-.12), (sg*8.6, NB-.12), (sg*8.6, NB-.3), (sg*X2, NB-1.0)][::-sg], .06, z, mat='grey')
        B.tube([(sg*8.35, MD(8.4, 3.8), 3.8), (sg*8.35, NB-.12, 3.8)], .12, 12, 'grey'); [B.beam((sg*(X2+.02), NB-.2, z), (sg*(X2+.95), NB-.2, z), .06, .15, 'grey') for z in [-8.8+1.55*i for i in range(7)]]; [knee(B, (sg*X2, z), (sg*(X2+.95), z), NB-.12, .8, .05, True) for z in (-8.7, -4.1, .4)]
        # the wing's bulwark of splinter plate, open to the house
        o = [(X2+1.0, 2.4), (8.6, 2.4), (8.6, 5.24), (X2+.05, 5.24)]; o = side(o, sg)
        for a, b in zip(o, o[1:]):
            n_ = max(1, round(math.dist(a, b)/1.05))
            for v in range(4): B.beam((a[0], NB+.15+.28*v, a[1]), (b[0], NB+.15+.28*v, b[1]), .1, .265, 'grey')
            for i in range(1, n_): x, z = lerp(a[0], b[0], i/n_), lerp(a[1], b[1], i/n_); B.beam((x, NB, z), (x, NB+1.12, z), .125 if a[1] == b[1] else .05, .05 if a[1] == b[1] else .125, 'grey')
            B.beam((a[0], NB+1.15, a[1]), (b[0], NB+1.15, b[1]), .2, .05, 'grey')
        [B.box(.15, 1.17, .15, x, NB+.57, z, .01, 'grey') for x, z in o]
        us.pelorus(B, sg*8.0, NB, 4.6); lines_on(B, [(sg*(X2+.94), z) for z in (2.3, -2.2)], NB, every=1.4); lines_on(B, [(sg*(X2+.94), -3.4), (sg*(X2+.94), -8.88), (sg*(X2-.1), -8.88)], NB, every=1.4); stair(B, (sg*(X2+1.4), BD, -4.6), (sg*(X2+1.4), NB, -2.9), .64)
        B.box(.12, .5, .9, sg*(8.68), NB+.45, 3.8, .02, 'dark'); B.cyl(.12, .2, sg*8.76, NB+.62, 4.0, 'y', 14, .01, 'glass'); [B.tube([(sg*8.72, NB+.15+.33*math.sin(t)+.4, 2.95+.33*math.cos(t)) for t in [2*pi*i/20 for i in range(20)]], .065, 8, 'canvas', closed=True)]
    # her wheelhouse and chartroom, the captain's room behind them
    H = P('Bridge'); out.append(H); H.prism(M(O3), NB-.02, FB-.14, 'grey', top=False, bottom=False); y = NB+1.42
    lights(H, [-3.9, -2.6, -1.3, 0, 1.3, 2.6, 3.9], y, ZF+.004)
    for sg in (1, -1):
        for z in (4.5, 3.95, 3.4): window(H, (sg*(X2+.004), y, z), (0, 0, -sg), (0, 1, 0), (sg, 0, 0), .42, .56, .05)
        H.box(.2, .05, 1.8, sg*(X2+.08), y+.42, 3.95, .01, 'grey'); H.door(sg*X2, NB+.15, 1.1, 'x+' if sg > 0 else 'x-', .74, 1.65); H.port(sg*X2, NB+1.5, .0, 'x+' if sg > 0 else 'x-', .17); H.beam((sg*X2, NB, -.7), (sg*X2, FB, -.7), .06, .06, 'grey'); H.port(sg*4.7, NB+1.5, -.7, 'z-', .15)
        W = Wall(H, O3[:2], NB, FB-.14, taken=()) if sg > 0 else W
        for v in (NB+.5, NB+1.95): H.beam((sg*(X2+.006), v, -.65), (sg*(X2+.006), v, 4.95), .012, .07, 'grey')
        for x in (.66, 1.95, 3.25, 4.55): H.beam((sg*x, NB, ZF+.006), (sg*x, FB-.14, ZF+.006), .06, .012, 'grey')
        [H.port(sg*x, NB+1.5, -6.7, 'z-', .16) for x in (.9, 2.9)]
    W.ports(1.5, 1.7, .17); W.door(W.z(-5.4)); W.plates(1.9); H.beam((-4.8, NB+.5, ZF+.006), (4.8, NB+.5, ZF+.006), .07, .012, 'grey'); H.door(-1.9, NB+.15, -6.7, 'z-')


def flying(out):
    F = P('Flying_Bridge'); out.append(F); half = [(X3+.1, -7.0), (X3+.1, -4.6), (X3+.1, -.95), (X2+.06, -.95), (X2+.06, 5.02), (X2-.42, ZF+.05)]; deck_plate(F, M(half), FB, .14)
    for i, sg in enumerate((1, -1)):
        x, y, z, _ = OER[i]; mc.gun_tub(F, x, y, z, 1.3, 1.1, (-sg*pi/2-sg*.35, .8)); [put(F, T(x, FB-.1, z) @ RY(t), web, [(.3, 0), (1.42, 0), (.3, -1.0)], .05) for t in (-pi/2+a for a in (0, .7, -.7))]
        x, y, z, _ = OER[2+i]; mc.gun_tub(F, x, y, z, 1.3, 1.1, (-sg*.75, .8)); F.tube([(sg*4.95, NB, z-.5), (sg*4.95, y-.1, z-.5)], .3, 20, 'grey'); [put(F, T(x, y-.1, z-.5) @ RY(t), web, [(.28, 0), (1.3, 0), (.28, -.9)], .04) for t in [2*pi*k/6 for k in range(6)]]
        # the bulwark between the forward tubs and down her side: splinter planking on its posts
        
        for a, b in (((sg*2.98, ZF-.02), (0, ZF-.02)), ((sg*(X2-.02), 3.75), (sg*(X2-.02), .4))):
            for v in range(4): F.beam((a[0], FB+.14+.27*v, a[1]), (b[0], FB+.14+.27*v, b[1]), .1, .255, 'grey')
            n = round(math.dist(a, b)/1.0); [F.beam((lerp(a[0], b[0], k/n), FB, lerp(a[1], b[1], k/n)), (lerp(a[0], b[0], k/n), FB+1.12, lerp(a[1], b[1], k/n)), .13, .13 if k in (0, n) else .05, 'grey') for k in range(n+1) if sg > 0 or b[0] or k < n]; F.beam((a[0], FB+1.12, a[1]), (b[0], FB+1.12, b[1]), .18, .05, 'grey')
        lines_on(F, [(sg*(X2-.02), .3), (sg*(X2-.02), -.88), (sg*(X3+.02), -.88), (sg*(X3+.02), -4.9)], FB, every=1.3)
        F.push(T(sg*4.75, FB, 2.0)); F.box(.5, .5, 1.7, 0, .28, 0, .02, 'grey'); [F.cube(.42, .02, .11, 0, .54, -.74+.165*k, 'canvas') for k in range(10)]; [F.cube(.52, .3, .02, 0, .58, -.82+.33*k, 'grey') for k in range(6)]; F.pop()
        F.lathe([(.32, 0), (.32, .05), (.17, .1), (.14, .26), (.24, .3), (0, .3)], sg*3.95, FB, -1.6, 'y', 18, 'grey')
        F.rungs(sg*1.3, NB+.2, FB+.9, -6.72, 'z-', .42, .32, .13); whip9(F, sg*3.1, FB, -6.5, 5.2)
    lines_on(F, [(-3.6, -6.92), (-1.7, -6.92)], FB, every=1.0); lines_on(F, [(-.9, -6.92), (.9, -6.92)], FB, every=.9); lines_on(F, [(1.7, -6.92), (3.6, -6.92)], FB, every=1.0)
    # her upper steering station: the shelter with its chart table, wheel and binnacle, telegraph, voice pipes
    for x in (-1.25, 1.25):
        for z in (2.0, 4.3): F.tube([(x, FB, z), (x, FB+2.15, z)], .045, 8, 'grey')
        F.beam((x, FB+2.15, 2.0), (x, FB+2.15, 4.3), .06, .08, 'grey')
    [F.beam((-1.25, FB+2.15, z), (1.25, FB+2.15, z), .06, .08, 'grey') for z in (2.0, 4.3)]; surf(F, [[(x, FB+2.2+.12*(1-(x/1.32)**2)-.03*math.sin(pi*(z-1.9)/2.5), z) for x in [lerp(-1.32, 1.32, i/8) for i in range(9)]] for z in [lerp(1.9, 4.4, j/6) for j in range(7)]], 'canvas', (0, 1, 0)); surf(F, [[(x, FB+2.19+.12*(1-(x/1.32)**2)-.03*math.sin(pi*(z-1.9)/2.5), z) for x in [lerp(-1.32, 1.32, i/8) for i in range(9)]] for z in [lerp(1.9, 4.4, j/6) for j in range(7)]], 'canvas', (0, -1, 0))
    F.box(1.15, .9, .6, -.55, FB+.46, 4.75, .03, 'grey'); F.push(T(-.55, FB+.95, 4.72) @ RX(.25)); F.box(1.2, .05, .7, 0, 0, 0, .02, 'grey'); F.pop(); F.lathe([(.26, 0), (.26, .06), (.16, .12), (.16, .8), (.24, .86), (.24, 1.0), (.16, 1.16), (0, 1.2)], 0, FB, 3.85, 'y', 22, 'grey'); [F.lathe([(0, -.1), (.07, -.07), (.1, 0), (.07, .07), (0, .1)], q*.32, FB+.95, 3.85, 'y', 12, 'dark') for q in (1, -1)]
    F.lathe([(.2, 0), (.2, .05), (.1, .1), (.1, .85), (0, .85)], 0, FB, 3.1, 'y', 16, 'grey'); F.handwheel(.5, 0, FB+.98, 3.2, 'z', 'wood', spokes=8); F.lathe([(.16, 0), (.16, .05), (.07, .1), (.07, .9), (0, .9)], .85, FB, 3.6, 'y', 14, 'brass'); F.cyl(.17, .12, .85, FB+1.0, 3.6, 'z', 20, .02, 'brass'); [uv_voice(F, x, FB, 4.55) for x in (.4, .75, 1.1)]
    F.box(.62, 1.0, .5, 2.2, FB+.5, 1.0, .03, 'grey'); F.box(.62, 1.0, .5, -2.2, FB+.5, 1.0, .03, 'grey')


def uv_voice(p, x, y, z): p.tube(bend([(x, y, z), (x, y+1.0, z), (x, y+1.12, z-.18)], .1, 4), .035, 8, 'brass'); p.lathe([(.035, 0), (.07, .1), (.08, .1)], x, y+1.12, z-.18, 'y', 12, 'brass')


ZS, YS = -1.05, 15.35
def funnel(out):
    S = P('Funnel'); out.append(S); r = 1.42; n = 40; R = lambda k, v, dz=0: [(k*math.cos(2*pi*i/n), v, ZS+dz+k*1.08*math.sin(2*pi*i/n)) for i in range(n)]
    S.loft([R(r+.2, FB-.05), R(r+.2, FB+.35), R(r+.03, FB+.42), R(r, FB+.44)]+[R(r, lerp(FB+.5, YS-.55, i/4)) for i in range(5)]+[R(r+.12, YS-.5), R(r+.5, YS-.34), R(r+.52, YS-.28), R(r+.44, YS-.18), R(r+.1, YS), R(r-.02, YS+.02), R(r-.1, YS-.02), R(r-.16, YS-1.4)], 'grey', caps=False)
    c = R(r-.15, YS-1.35); S.add(c, [tuple(range(n))[::-1]], 'dark'); S.loft([R(r-.11, YS-.05), R(r-.2, YS-1.3)], 'dark', caps=False)
    for v in (FB+1.6, FB+2.8, FB+4.0): S.tube(R(r+.008, v), .022, 4, 'grey', closed=True)
    for i in range(8): a = 2*pi*i/8+.2; S.beam((math.cos(a)*(r+.005), FB+.45, ZS+math.sin(a)*1.08*(r+.005)), (math.cos(a)*(r+.005), YS-.55, ZS+math.sin(a)*1.08*(r+.005)), .05, .05, 'grey')
    for i in range(4):                                                              # the cage over its mouth
        a = pi*i/4; q = [(math.cos(a)*(r-.02)*math.cos(t), YS+.62*math.sin(t), ZS+math.sin(a)*1.08*(r-.02)*math.cos(t)) for t in [pi*j/12 for j in range(13)]]; S.tube(q, .028, 5, 'dark')
    S.tube(R(r*.66, YS+.46), .02, 4, 'dark', closed=True); S.rungs(0, FB+.5, YS-.6, ZS-r*1.08, 'z-', .4, .32, .12)
    for x, e, tp, w in ((.5, -1.72, 1.3, .13), (-.55, -1.7, .7, .09), (-.85, -1.55, .5, .07)): S.tube([(x, FB, ZS+e), (x, YS+tp, ZS+e)], w, 10, 'grey'); S.lathe([(w+.03, -.1), (w+.03, .0), (w-.02, .0)], x, YS+tp, ZS+e, 'y', 12, 'dark'); [S.box(w*2.6, .06, .5, x, v, ZS+e+.18, .01, 'grey') for v in (FB+1.5, FB+3.2)]
    S.tube(bend([(.35, FB+1.0, ZS+r*1.08+.1), (.35, YS-1.6, ZS+r*1.08+.1)], .1, 3), .05, 8, 'grey'); S.box(.9, .05, .5, .35, YS-1.65, ZS+r*1.08+.24, .01, 'grey'); S.lathe([(.05, 0), (.05, .1), (.11, .14), (.11, .5), (.06, .56), (0, .58)], .35, YS-1.62, ZS+r*1.08+.24, 'y', 14, 'brass'); S.lathe([(.04, 0), (.04, .06), (.07, .1), (.07, .32), (0, .36)], .65, YS-1.62, ZS+r*1.08+.24, 'y', 12, 'brass')
    C = P('Bridge_Cowls'); out.append(C); [mc.cowl(C, sg*2.55, FB, ZS+.75, .42, 2.7, sg*.25) for sg in (1, -1)]; [mc.cowl(C, sg*1.75, FB, -4.35, .46, 3.3, pi-sg*.5) for sg in (1, -1)]; C.prism(M([(.75, -5.9), (.75, -4.9)]), FB, FB+1.1, 'grey', bottom=False); C.prism(M([(.85, -6.0), (.85, -4.8)]), FB+1.1, FB+1.18, 'grey')
    # her signal pole abaft the funnel, its yard and lights
    C.tube([(0, FB, -4.1), (0, FB+7.2, -4.1)], .1, 12, 'grey'); C.lathe([(.2, 0), (.2, .06), (.1, .1)], 0, FB, -4.1, 'y', 14, 'grey'); C.tube([(-2.3, FB+5.7, -4.1), (0, FB+5.8, -4.1), (2.3, FB+5.7, -4.1)], .055, 8, 'grey'); [C.lathe([(.05, 0), (.08, .04), (.08, .18), (0, .22)], x, FB+5.75, -4.1, 'y', 10, 'glass') for x in (-1.6, -.8, .8, 1.6)]; [wire(C, (sg*x, FB+5.7, -4.1), (sg*(x+2.1), FB+1.1, -.9), .0, .01, 2, 'rail', 3) for sg in (1, -1) for x in (1.0, 1.4, 1.8, 2.2)]


def boats(out):
    B = P('Boats'); out.append(B); [mc.lifeboat(B, sg, sg*7.2, BD, z, 7.1, 2.25, .98, cover=(sg > 0) == (z > -9)) for sg in (1, -1) for z in (-4.45, -12.85)]


# ---- her poop: the house, the gun deck over it ------------------------------------------------------------------------------------------------------------------------------
OP = [(3.5, -64.4), (3.5, -53.4)]
def poop(out):
    A = P('Poop_House'); out.append(A); A.prism(M(OP), MD(3, -58)-.2, YG2-.14, 'grey', top=False, bottom=False); W = Wall(A, OP, MD(3.5, -58), YG2-.14); W.door(W.z(-62.6), W.z(-55.2)); W.ports(1.45, 1.8, .17); W.plates(2.0); W.fill(3, ('hose', 'jbox', 'pipes', 'lamp', 'buoy'), .5, .4)
    for sg in (1, -1): A.door(sg*2.2, MD(2, -53)+.2, -53.4, 'z+', .72, 1.55); [A.port(sg*x, MD(0, -64)+1.45, -64.4, 'z-', .17) for x in (.9, 2.5)]
    A.box(1.7, 1.1, .5, 0, MD(0, -53)+.9, -53.2, .03, 'grey')
    B = P('Gun_Deck'); out.append(B); R = 3.35; half = [(5.9, -51.6), (5.9, -58.4), (4.9, -61.0)][::-1]; tail = [(R*math.sin(t), G2-R*math.cos(t)*1.0) for t in [lerp(0, 1.15, i/10) for i in range(11)]]; tail[0] = (0.0, tail[0][1]); O = tail+half; deck_plate(B, M([(x, z) for x, z in O]), YG2, .14)
    for sg in (1, -1):
        for x, z in ((5.6, -52.2), (5.6, -55.4), (5.5, -58.6), (4.3, -61.8), (2.0, -65.8)): x = min(x, E(z)-.35); B.tube([(sg*x, MD(x, z)-.02, z), (sg*x, YG2-.14, z)], .09, 12, 'grey'); [put(B, T(sg*x, YG2-.14, z) @ RY(a), web, [(.08, 0), (.45, 0), (.08, -.45)], .03) for a in (0, pi)]
        for z in (-52.2, -55.4, -58.6): B.beam((sg*3.5, YG2-.24, z), (sg*5.8, YG2-.24, z), .08, .2, 'grey')
        B.beam((sg*5.82, YG2-.22, -51.7), (sg*5.82, YG2-.22, -58.4), .08, .22, 'grey'); lines_on(B, [(sg*x, z) for x, z in ((4.75, -60.9), (5.8, -58.4), (5.8, -51.7), (4.5, -51.7))], YG2, every=1.35); lines_on(B, [(sg*3.5, -51.7), (sg*.2, -51.7)], YG2, every=1.2); stair(B, (sg*4.0, MD(4, -49.6), -49.9), (sg*4.0, YG2, -51.6), .7)
        mc.gun_tub(B, sg*2.85, YG2+.0, -55.4, 1.3, 1.1, (pi, .8), floor=False)
        for t in (.45, .85, 1.25, 1.65): x, z = sg*2.85*math.sin(t), G2-2.85*math.cos(t); B.push(T(x, YG2, z) @ RY(pi-sg*t)); B.box(.72, .7, .34, 0, .38, 0, .03, 'grey'); B.box(.76, .05, .38, 0, .75, 0, .01, 'grey'); B.pop()
        mc.cowl(B, sg*4.6, MD(4.6, -51.0), -50.6, .42, 3.6, -sg*.9); moor(B, sg*4.9, MD(4.9, -57), -57.0, 0, .95); moor(B, sg*2.6, MD(2.6, -65.4), -65.4, sg*.5, .9)
    # the splinter screen round her after gun
    t0 = 1.95; ring = [(R*math.sin(t), G2-R*math.cos(t)) for t in [lerp(-t0, t0, i/36) for i in range(37)]]; y1 = YG2+1.18; k = 1-.12/R; I = lambda x, z: (x*k, G2+(z-G2)*k)
    for a, b in zip(ring, ring[1:]):
        n_ = (a[0]+b[0], 0, a[1]+b[1]-2*G2); u, v = I(*a), I(*b); surf(B, [[(a[0], YG2-.1, a[1]), (b[0], YG2-.1, b[1])], [(a[0], y1, a[1]), (b[0], y1, b[1])]], 'grey', n_); surf(B, [[(u[0], YG2, u[1]), (v[0], YG2, v[1])], [(u[0], y1, u[1]), (v[0], y1, v[1])]], 'grey', tuple(-c for c in n_)); surf(B, [[(a[0], y1, a[1]), (b[0], y1, b[1])], [(u[0], y1, u[1]), (v[0], y1, v[1])]], 'grey', (0, 1, 0))
    for q in (ring[0], ring[-1]): u = I(*q); B.beam((lerp(q[0], u[0], .5), YG2, lerp(q[1], u[1], .5)), (lerp(q[0], u[0], .5), y1, lerp(q[1], u[1], .5)), .16, .06, 'grey')
    for v in (YG2-.05, YG2+.56, y1): B.tube([(x*1.004, v, G2+(z-G2)*1.004) for x, z in ring], .03, 5, 'grey')
    for x, z in ring[::3]: B.beam((x*1.005, YG2-.1, G2+(z-G2)*1.005), (x*1.005, y1, G2+(z-G2)*1.005), .06, .05, 'grey')
    B.tube([(0, MD(0, G2)-.1, G2), (0, YG2-.1, G2)], .34, 20, 'grey'); B.box(.8, 1.2, 1.0, 0, YG2+.6, -58.3, .03, 'grey'); B.tube(bend([(.9, YG2, -58.6), (.9, YG2+2.3, -58.6), (1.7, YG2+2.3, -58.6)], .5, 6), .05, 8, 'grey'); B.tube([(0, MD(0, -66.6)+.2, -66.75), (0, MD(0, -66.6)+4.2, -67.7)], .05, 8, 'grey')
    [B.beam((sg*x, YG2-.22, -66.3), (sg*x, YG2-.22, -61), .08, .18, 'grey') for sg in (1, -1) for x in (1.3,)]
    # her smoke floats over her stern
    for sg in (1, -1): x = sg*1.0; B.push(T(x, MD(1, -65)+.02, -66.0)); [B.beam((q*.42, .2, -.45), (q*.42, .2, .45), .1, .08, 'grey') for q in (1, -1)]; B.cyl(.3, .9, 0, .52, 0, 'z', 18, .03, 'dark'); B.pop()


def rigging(out):
    R = P('Rigging'); R.crease = 0; out.append(R); a, b, c = (0, 24.8, M1-.66), (0, 24.2, M2+.64), (0, 23.6, M3-.64)
    wire(R, a, b, .25, .013, 10, 'rail', 3); wire(R, b, (0, FB+7.2, -4.1), .35, .013, 10, 'rail', 3); wire(R, (0, FB+7.2, -4.1), c, .6, .013, 14, 'rail', 3); wire(R, a, (0, MD(0, 66)+4.2, 66.5), .4, .013, 12, 'rail', 3)
    for z, y0, zf in ((M1, 18.1, 62.0), (M3, 16.7, -62.4)):
        for sg in (1, -1): x = sg*(E(zf)-.5); wire(R, (sg*.3, y0-1.2, z), (x, MD(x, zf)+1.0, zf), .25, .02, 10, 'rail', 4)
    for sg in (1, -1): wire(R, (sg*.45, 24.0, M2+.64), (sg*1.4, FB+5.7, -4.1), .5, .01, 10, 'rail', 3); [egg(R, (sg*.6, 23.6, M2-1.2), (sg*.62, 23.5, M2-1.5))]
