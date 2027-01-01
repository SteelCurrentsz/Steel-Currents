"""Steel Currents: Naval Battles. A Victory ship, the Maritime Commission's VC2-S-AP2, as the Navy's Armed Guard sailed her in 1945: a 5-inch/38 over her poop, a 3-inch/50 on its
one great post in the bows, eight Oerlikons on her midships house and her after gun deck, five hatches, three masts with their girder tables, four kingposts, fourteen booms.

Her hull is worked up in metres (victory_lines.py). How her houses, masts and guns are laid out is off a detailed model of the class cut level by level; what every fitting looks like
is off photographs of the American Victory at Tampa. Metres: +z her bow, +x to port, her water-line at nought."""
from merchant import *
import merchant as mc
from parts import anchor, rudder
from guns import five38
from decks import Deck as Deck_
from victory_lines import L, STATIONS, STERN, BRK


class Decks(Deck_):
    def MD(s, x, z): return s.L.deck(x, z)


K = Decks(L, .02); MD = K.MD; E = L.edge
P.port_seg = 14; P.door_seg = 2
BD, CD, NB, TW = 7.28, 9.78, 12.32, 14.3                                                # her boat deck, cabin deck, bridge deck and the top of her wheelhouse
M1, M2, M3 = 38.0, 23.3, -35.0; HM = 2.3; KF, KA = 8.35, -18.1
G1, G2, YG1, YG2 = 61.3, -64.6, 8.75, 7.35
BX, ZB0, ZB1 = 9.38, 4.35, 7.5                                                         # the bays her bridge's ends stand in: how far out, from, to
OER = [(8.0, TW+.02, 5.95, .9), (-8.0, TW+.02, 5.95, -.9), (4.3, NB+.02, -9.1, 2.3), (-4.3, NB+.02, -9.1, -2.3), (4.7, CD+.02, -14.7, 2.5), (-4.7, CD+.02, -14.7, -2.5), (6.2, YG2+.02, -55.6, 1.9), (-6.2, YG2+.02, -55.6, -1.9)]

KINDS = {'m127o': (five38, 1), 's76v': (three50s, 1), 'oer1': uf.KINDS['oer1']}
SEATS = [('m127o', 'Gun_1', 0, YG2+.02, G2, pi), ('s76v', 'Gun_2', 0, YG1+.02, G1, 0)]+[('oer1', f'Oerlikon_{i+1}', x, y, z, a) for i, (x, y, z, a) in enumerate(OER)]
SHEET = {'main': ['m127o'], 'names': ['Y'], 'sec': ['s76v'], 'train': 2.4, 'aa': [
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Eight single Oerlikons: a pair on her bridge wings, two pairs on the', 'after ends of her midships house, a pair on her after gun deck.'])]}
FIT = dict(seed=11, dense=1.2, bridges=('Bridge', 'Flying_Bridge'), no=())
LAMPS = [('Bridge', 'sl_us24', 5.6, TW+.3, 6.0)]
VIEWS = {'whl': ((9, 13.0, 17), (2.6, 13.6, 5.8), 34), 'crk': ((16, 9, 42), (9, 5.2, 36.5), 22), 'cr2': ((14, -3, -74), (0, -3.6, -61), 24), 'bow': ((44, 22, 100), (0, 6, 38), 34), 'quarter': ((-40, 24, -102), (0, 5, -34), 34), 'port': ((132, 14, 0), (0, 8, 0), 57), 'stbd': ((-132, 14, 0), (0, 8, 0), 57), 'top': ((0, 150, 0), (0, 0, .01), 52),
         'bridge': ((21, 20, 31), (0, 11, 3), 40), 'bridgea': ((-22, 22, -28), (0, 11, -7), 42), 'nav': ((0, 24, 23), (0, 14, 1), 44), 'fcsl': ((13, 14, 80), (0, 7.5, 59), 40), 'fcsls': ((14, 13, 47), (0, 8, 58), 46), 'waist': ((17, 16, 16), (0, 7, 31), 52), 'aft': ((16, 16, -20), (0, 7, -38), 48),
         'stern': ((13, 14, -84), (0, 6, -60), 42), 'poop': ((-11, 14, -44), (0, 7, -58), 46), 'mast': ((15, 26, 54), (0, 16, 36), 50), 'side': ((29, 12, -8), (8, 8.6, -7), 44), 'under': ((19, -6, -80), (0, -3, -60), 36), 'kp': ((13, 15, 18), (5.9, 11, 8), 50)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=26, up=5, across=10); H.crease = 40; out.append(H); [dk(q, lambda z: 'deck') for q in (top, low)]
    underwater(out); sides(out); bulwarks(out); forecastle(out); bandstand(out); holds(out); masts(out); rafts(out); midship(out); bays(out); boat_house(out); cabin(out); bridge(out); flying(out); funnel(out); boats(out); poop(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


def underwater(out):
    k = P('Keel'); k.crease = 40; out.append(k); bilge_keel(k, L, -20, 18, y=lambda z: -7.75, d=.36)
    DW = [(-42, [(-8.7, .7), (-8.45, 1.3), (-7.6, 2.0), (-7, 2.6), (-6.4, 3.0)]), (-47, [(-8.7, .3), (-8.5, .62), (-7.6, 1.0), (-7, 1.4), (-6.2, 1.8)]), (-52, [(-8.7, .2), (-8.5, .42), (-7, .8), (-6, 1.0), (-5.2, 1.3)]),
          (-56.5, [(-8.7, .17), (-8.5, .32), (-7, .46), (-5, .8), (-4.0, 1.05)]), (-59.8, [(-8.7, .15), (-8.5, .27), (-6.6, .34), (-4.6, .5), (-3.2, .7)]), (-60.7, [(-8.7, .1), (-8.5, .16), (-6.6, .2), (-4.6, .28), (-2.9, .38)])]
    k.loft([[(w, y, z) for y, w in q]+[(-w, y, z) for y, w in q[::-1]] for z, q in DW], 'hull')
    k.loft([[(a, h, z) for a, h in ((w, y0), (w, y1), (-w, y1), (-w, y0))] for z, y0, y1, w in ((-60.2, -8.7, -8.2, .2), (-63, -8.7, -8.3, .2), (-66.4, -8.66, -8.34, .16))], 'hull'); k.beam((0, -8.4, -65.0), (0, -1.2, -65.0), .34, .4, 'hull')
    k.lathe([(.2, -62.4), (.5, -62.05), (.64, -61.0), (.62, -60.0), (.4, -58.2), (.1, -56.8)], 0, -5.35, 0, 'z', 26, 'hull')
    k.tube([(0, y, z) for z, y in ((-59.0, -4.5), (-60.6, -4.0), (-62.2, -3.45), (-63.6, -2.6), (-64.7, -1.75), (-65.1, -1.1))], .2, 12, 'hull')
    rudder(k, [(-8.2, -65.25), (-5, -65.25), (-1.6, -65.25)], [(-8.2, -66.75), (-6, -67.2), (-3, -67.2), (-1.6, -66.7)], .34); [k.box(.42, .28, .62, 0, v, -65.2, .04, 'hull') for v in (-7.3, -5.3, -3.3)]


def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F)
    for sg in (1, -1):
        for z0, z1 in ((-69.0, BRK-.05), (BRK+.05, 68.8)): F.tube([(sg*(E(z)+.02), MD(E(z), z)-.02, z) for z in [lerp(z0, z1, i/60) for i in range(61)]], .05, 6, 'grey')
        for z in (57, 54.2, 51.4): side_port(F, L, sg, z, 3.9, .15)
        for z in (12.6, 9.4, 5.2, .6, -3.6, -7.8, -12, -16.2, -53, -55.4, -57.8, -60.2, -62.4): side_port(F, L, sg, z, MD(E(z), z)-1.45, .15)
        for z in (31, 14, 2.6, -9.6, -22, -39): v = 1.3; x = L.half(z, v); F.tube([(sg*(x-.05), v, z), (sg*(x+.07), v-.02, z)], .11, 10, 'grey')
        for z0, z1 in ((30.6, 31.4), (-13.4, -12.6)): [F.tube([(sg*(L.half(z0, v)-.02), v, z0), (sg*(L.half(z0, v)+.1), v, z0), (sg*(L.half(z1, v)+.1), v, z1), (sg*(L.half(z1, v)-.02), v, z1)], .018, 4, 'rail') for v in [.4+.36*i for i in range(9)]]
        z, v = 62.4, 3.9; q = Vector((sg*(L.half(z, v)+.03), v, z)); F.tube([tuple(q+Vector((sg*.02, .55*math.sin(a), .46*math.cos(a)))) for a in [2*pi*i/22 for i in range(22)]], .12, 8, 'grey', closed=True); anchor(F, L, z, 3.45, 1.3)
        # the plate that throws her bow wave off her anchor, as the Victory at Tampa has it
        F.add([(sg*(L.half(a, h)-.02), h, a) for a, h in ((59.2, 2.6), (64.9, .9))]+[(sg*(L.half(a, h)+w), h+.05, a) for a, h, w in ((64.4, 1.05, .42), (60.0, 2.4, .42))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    F.tube([(0, v, z+.03) for v, z in ((-8, 64.6), (-6, 65.5), (-4, 66.0), (-2, 66.5), (0, 67.1), (2, 67.72), (4, 68.42), (6.6, 69.38))], .07, 8, 'hull')


SM = lambda t: t*t*(3-2*t)
def BM(z): return 1.05 if z < 30 else 1.05+1.32*SM(min(1, (z-30)/(BRK-30)))
def BF(z): return .16+.92*SM(min(1, max(0, (z-BRK)/4.6))) if z < 60 else table([(60, 1.08), (69.4, 1.25)])(z)
def bulwarks(out):
    B = P('Bulwarks'); out.append(B); slot = lambda *zz: [(z, 1.2, .06, .2) for z in zz]
    mc.bulwark(B, E, MD, ZB1, BRK-.02, BM, slot(33.4, 30.6, 27.6, 24.8, 21.4, 18.4, 15.6, 12.8), [(29.0, .8), (20.0, .8), (10.6, .8)]); mc.bulwark(B, E, MD, -17.4, ZB0, 1.05, slot(2.0, -1.2, -4.6, -8.2, -11.8, -15.2), [(-3.0, .8), (-10.0, .8)])
    mc.bulwark(B, E, MD, -50.4, -17.4, 1.05, slot(-20, -23.2, -26.4, -29.6, -33, -36.4, -39.6, -42.8, -46), [(-21.6, .8), (-31.4, .8), (-41.2, .8), (-48.2, 1.2)]); mc.bulwark(B, E, MD, BRK+.02, 66.2, BF, slot(57.2, 54.4, 48.4, 45.6), [(63.8, 1.8), (51.6, .9), (42.4, 1.5)])
    for sg in (1, -1): a, b = E(BRK-.05), L.edge(BRK, False); y0, y1, y2 = MD(a, 36), MD(b, 37), MD(a, 36)+BM(BRK); B.loft([[(sg*(x+d), y, BRK+dz) for x, y, d in ((a, y0-.03, -.12), (a, y0-.03, .03), (b, y1, .045), (b, y2+.02, .045), (a, y2+.02, -.12))[::sg]] for dz in (-.16, .16)], 'grey')
    zs = (66.2, 66.9, 67.5, 68.0, 68.5, 68.9, 69.2, 69.36); mc.round_end(B, [(E(z) if z < 69.3 else 0.0, z) for z in zs], MD, BF, 1)
    for sg in (1, -1): lines_on(B, [(sg*(E(z)-.1), z) for z in (BRK+.1, 38, 39.6, 41.2)], lambda x, z: MD(x, z)+.0, every=1.2)
    g = [(E(z)-.1, z) for z in (-50.6, -53, -56, -59, -61.6, -63.6, -65.2, -66.6, -67.7, -68.5, -69.0)]+[(0, -69.24)]
    for sg in (1, -1): lines_on(B, [(sg*x, z) for x, z in g], lambda x, z: MD(x, z)-.01, every=1.6)
    # the bulkhead at the break of her forecastle, its doors
    x = E(BRK-.1)-.06; B.front([(-x, MD(x, 36)-.05), (x, MD(x, 36)-.05), (x, MD(x, 37)), (0, MD(0, 37)), (-x, MD(x, 37))], .06, BRK-.02, mat='grey'); [B.door(sg*3.4, MD(3, 36)+.12, BRK-.05, 'z-', .74, 1.55) for sg in (1, -1)]; [B.port(sg*x, MD(5, 36)+1.35, BRK-.05, 'z-', .16) for sg in (1, -1) for x in (5.4, 7.2)]
    for sg in (1, -1): stair(B, (sg*7.6, MD(7.6, 34.2), 34.4), (sg*7.6, MD(7.6, 37), BRK), .7); us.hosereel(B, sg*1.6, MD(1.6, 36), BRK-.35, pi)


def forecastle(out):
    F = P('Forecastle'); out.append(F); windlass(F, 0, MD(0, 58.4), 58.4)
    for sg in (1, -1):
        h, w = (sg*1.15, 64.0), (sg*.88, 59.0); n = 14; F.cable([(lerp(h[0], w[0], i/n), MD(.5, lerp(h[1], w[1], i/n))+.12+.45*(i/n)**4, lerp(h[1], w[1], i/n)) for i in range(n+1)], .085); F.lathe([(.5, 0), (.5, .08), (.34, .14), (.3, -.05), (0, -.05)], h[0], MD(1, h[1]), h[1], 'y', 22, 'grey')
        F.box(.5, .34, .95, sg*1.02, MD(1, 62)+.18, 62.0, .04, 'grey'); F.beam((sg*1.02, MD(1, 62)+.3, 62), (sg*1.02, MD(1, 62)+.66, 61.6), .08, .08, 'dark')
        moor(F, sg*2.6, MD(2.6, 63.8), 63.8, sg*.35, 1.0); moor(F, sg*4.9, MD(5, 56.2), 56.2, sg*.2, 1.0); moor(F, sg*7.2, MD(7, 43.6), 43.6, sg*.08, 1.0); mc.cowl(F, sg*5.2, MD(5, 52.6), 52.6, .34, 1.9, sg*.3)
        us.mushroom(F, sg*3.4, MD(3.4, 61.0), 61.0, .24, .7)
        mc.pipe_run(F, [(sg*4.6, MD(4.6, 54)+.18, 54), (sg*5.2, MD(5.2, 40)+.18, 40)], .055); [us.vent_goose(F, sg*x, MD(x, z), z, .7, .12, 0) for x, z in ((4.5, 40.4), (6.0, 48))]; put(F, T(sg*4.55, MD(4.5, 47), 47) @ RY(sg*pi/2), lambda q: (q.box(.9, .5, .4, 0, .27, 0, .02, 'grey'), q.box(.94, .04, .44, 0, .54, 0, .01, 'grey')))
    F.tube([(0, MD(0, 68.2), 68.1), (0, MD(0, 68.2)+4.4, 68.5)], .05, 8, 'grey'); hatch(F, 0, MD(0, 66), 66.0, .8, .9); F.tube(bend([(-.35, MD(0, 64.9), 64.9), (-.35, MD(0, 64.9)+2.1, 64.9), (.35, MD(0, 64.9)+2.1, 64.9), (.35, MD(0, 64.9), 64.9)], .3, 5), .04, 8, 'grey'); F.lathe([(.0, .5), (.06, .5), (.1, .44), (.15, .2), (.24, .0), (.21, .0)], 0, MD(0, 64.9)+1.5, 64.9, 'y', 18, 'brass')


def bandstand(out):
    """The round platform of her 3-inch on its one post over the windlass, the gangway aft from it to the ladder."""
    B = P('Bandstand'); out.append(B); R = 3.15; n = 44; c = ring_of(0, G1, R, n=n); B.prism(c, YG1-.14, YG1, 'grey', top=False); B.prism(c, YG1-.004, YG1, 'deck', bottom=False); y = MD(0, G1)
    B.lathe([(.95, 0), (.95, .06), (.62, .12), (.6, 1.45), (.75, 1.55), (.75, 1.7)], 0, y, G1, 'y', 30, 'grey'); B.tube([(0, y, G1), (0, YG1-.1, G1)], .56, 28, 'grey')
    [put(B, T(0, YG1-.14, G1) @ RY(2*pi*(i+.5)/10), web, [(.5, 0), (3.0, 0), (.5, -.72)], .045) for i in range(10)]
    t0 = pi-.42; mc.screen_round(B, [(R*math.sin(t), G1+R*math.cos(t)) for t in [lerp(-t0, t0, i/42) for i in range(43)]], G1, R, YG1-.1, YG1, YG1+1.2); mc.lockers(B, G1, 2.62, YG1, [s*t for s in (1, -1) for t in (.6, 1.1, 1.6, 2.1)])
    o = [(1.15, 53.6), (1.15, G1-R+.12)]; deck_plate(B, M(o), YG1-.02, .1)
    for sg in (1, -1): lines_on(B, [(sg*1.1, z) for z in (G1-R+.1, 53.65)], YG1-.02, every=1.2); lines_on(B, [(sg*1.1, 53.65), (sg*.42, 53.65)], YG1-.02, every=.7); B.tube([(sg*1.0, MD(1, 54), 54.0), (sg*1.0, YG1-.12, 54.0)], .09, 10, 'grey'); B.beam((sg*1.08, YG1-.2, 53.7), (sg*1.08, YG1-.2, G1-R+.2), .08, .16, 'grey')
    stair(B, (0, MD(0, 52), 51.9), (0, YG1-.02, 53.6), .7)


HATCH = [(41.4, 50.0), (26.9, 34.8), (11.4, 19.2), (-31.0, -21.2), (-49.2, -39.0)]
def holds(out):
    H = P('Hatches'); out.append(H)
    for i, (a, b) in enumerate(HATCH): mc.hatch_(H, MD, a, b, 3.5, .95, i+13, boards=i in (2, 3))
    D_ = P('Deck_Fittings'); out.append(D_)
    for sg in (1, -1):
        for z in (28.4, 13.4, -23.4, -46.6): x = E(z)-1.4; moor(D_, sg*x, MD(x, z), z, 0, .95)
        for x, z, r in ((5.0, 35.6, .8), (5.0, 21.6, .8), (5.0, -37.2, .8), (7.2, 17, .7), (7.4, -28, .7), (7.2, -42, .7)): us.vent_goose(D_, sg*x, MD(x, z), z, r, .12, 0)
        for z in (32.6, 16.4, -26.6, -44.6): put(D_, T(sg*4.5, MD(4.5, z), z) @ RY(sg*pi/2), lambda q: (q.box(.9, .5, .4, 0, .27, 0, .02, 'grey'), q.box(.94, .04, .44, 0, .54, 0, .01, 'grey')))
        for z in (30.4, 15, -25, -41): x = E(z)-1.1; us.hosereel(D_, sg*x, MD(x, z), z-1.7, sg*pi/2)
        for a, b, x, r in ((35.4, 8.8, 5.2, .055), (35.4, 8.8, 5.36, .035), (-18.6, -50.6, 5.2, .055), (-18.6, -50.6, 5.36, .035)): mc.pipe_run(D_, [(sg*x, MD(x, a)+.18, a), (sg*x, MD(x, b)+.18, b)], r)
        for z in (33.6, 27.4, 18.6, 12, -22, -30, -40, -48): D_.box(.18, .1, .3, sg*(E(z)-.75), MD(E(z)-.7, z)+.05, z, .01, 'grey'); D_.ring(.08, .02, sg*(E(z)-.75), MD(E(z)-.7, z)+.17, z, 'x', 10, 5, 'dark')


def pair(B, W, A, z, y, top, l, s, reach, at, near, hw=2.2, rise=(11.4, 10.2)):
    """The two booms and two winches on one side of a mast: `s` which way they look."""
    for i, sg in enumerate((1, -1)):
        hx = sg*hw; heel = (hx, top+.34, z+s*(l-.05)); hd = (sg*(4.2+1.2*i), top+rise[i], z+s*reach); q = z+s*reach*.9; gx = E(q)-.75; A.box(.5, .1, .5, hx, top+.03, z+s*(l-.05), .01, 'grey')
        mc.derrick(B, heel, hd, at(sg, s*.4), .2, (sg*3.0, MD(3.0, q)+1.27, z+s*reach*.76), ((sg*gx, MD(gx, z+s*4.7), z+s*4.7), (-sg*3.9, MD(3.9, near), near)), (sg*1.6, y+1.0, near)); winch(W, sg*1.7, MD(1.7, near), near, 0 if s > 0 else pi)


def masts(out):
    A = P('Masthouses'); out.append(A); R = P('Masts'); out.append(R); W = P('Winches'); out.append(W); C = P('Cowls'); out.append(C); B = P('Booms'); out.append(B)
    for i, (z, yt, r0, tops, l) in enumerate(((M1, 19.6, .56, (), 1.1), (M2, 18.4, .56, ((-.45, .72, 6.8), (.55, -.66, 4.4)), 1.05), (M3, 18.6, .56, ((-.45, -.72, 6.6), (.55, .66, 4.4)), 1.1))):
        y = MD(0, z); top = house_(A, y, z, 2.75, l, HM, ('z+0.8', 'z-0.8'), i+4); at = girder_mast(R, z, y, yt, r0, r0*.82, 3.5, tops, nest=i == 0, rungs='z-' if i else 'z+')
        for s in (1, -1):
            if i == 0 and s < 0: continue
            pair(B, W, A, z, y, top, l, s, {(0, 1): 10.6, (1, 1): 9.4, (1, -1): 9.6, (2, 1): 10.4, (2, -1): 11.0}[i, s], at, z+s*(l+1.35))
        for sg in (1, -1): r, h = ((.6, 3.2), (.64, 3.4), (.62, 3.3))[i]; mc.cowl(C, sg*1.6, top, z+(.05 if sg > 0 else -.1), r, h, (0 if (sg > 0) == (i != 1) else pi)+sg*.12); mc.cowl(C, sg*.9, top, z+(-.72 if sg > 0 else .74), .2, 1.3, 0 if sg > 0 else pi) if i else None
        lines_on(A, [(2.68, z-l+.1), (2.68, z+l-.1)], top, wires=2, every=.9); lines_on(A, [(-2.68, z-l+.1), (-2.68, z+l-.1)], top, wires=2, every=.9); [A.rungs(sg*2.87, y+.2, top+.1, z, 'x+' if sg > 0 else 'x-', .42, .32, .1) for sg in (1, -1)]
        f = [(E(z+e)-.32, z+e) for e in ((-1.1, 1.0, 2.6, 4.2) if i == 0 else (-3.4, -1.2, 1.2, 3.4))]
        for sg in (1, -1): mc.shrouds(R, [(sg*.44, yt-1.3, z+e*.1) for e in (-3, -1, 1, 3)], [(sg*x, q) for x, q in f], MD)
    for z, fd, reach, near in ((KF, 1, 9.6, KF+1.75), (KA, -1, 10.6, KA-1.75)):
        for i, sg in enumerate((1, -1)):
            x = sg*5.95; y = MD(5.9, z); lug = mc.kingpost(R, x, y, z, 18.6, .52, fd); heel = (x-sg*.05, y+2.3, z+fd*.95); R.box(.5, .4, .7, x, y+2.1, z+fd*.6, .03, 'grey'); hd = (sg*(3.6+1.6*i), y+(12.2, 11.0)[i], z+fd*reach); q = z+fd*reach*.9; gx = E(q)-.75
            mc.derrick(B, heel, hd, lug, .2, (sg*2.6, MD(2.6, q)+1.27, z+fd*reach*.8), ((sg*gx, MD(gx, z+fd*4.4), z+fd*4.4), (sg*3.95, MD(3.9, near), z+fd*3.4)), (sg*4.6, y+1.0, near)); winch(W, sg*4.6, MD(4.6, near), near, 0 if fd > 0 else pi)


def rafts(out):
    F = P('Raft_Skids'); out.append(F)
    for sg in (1, -1):
        for z in (31.6, 16.8, -28.4, -44.6): x = E(z)-1.45; mc.skid(F, sg, sg*x, MD(x, z), z)


# ---- her house amidships -------------------------------------------------------------------------------------------------------------------------------------------------
X1, X2, X3, X4 = 7.15, 5.95, 5.15, 4.55; Z1A, Z2A, Z3A, Z4A = -17.3, -15.6, -10.3, .9; ZF = 6.15
O1 = [(X1, Z1A), (X1, 7.4)]; O2 = [(X2, Z2A), (X2, 5.6), (X2-.55, ZF)]; O3 = [(X3, Z3A), (X3, 5.4), (X3-.55, 5.95)]


def front(A, w, y0, y1, z, xs, x_=()): [A.port(sg*x, (y0+y1)/2+.15, z, 'z+', .18) for x in xs for sg in (1, -1)]; [A.door(sg*x, y0+.15, z, 'z+', .74, 1.65) for x in x_ for sg in (1, -1)]
def midship(out):
    A = P('Midship_House'); out.append(A); y0 = MD(X1, -6); A.prism(M(O1), y0-.12, BD-.12, 'grey', top=False, bottom=False); W = Wall(A, O1, y0, BD-.12); W.door(W.z(-15.6), W.z(-9.2), W.z(-3.0), W.z(2.6)); W.ports(1.6, 1.85, .18); W.fill(21, ('hose', 'jbox', 'pipes', 'lamp', 'buoy'), .5, .35); W.plates(2.3)
    front(A, X1, y0, BD, 7.4, (1.6, 3.2, 4.8)); A.box(1.3, .5, .3, 0, y0+1.2, 7.5, .02, 'grey')
    for sg in (1, -1): [A.port(sg*x, y0+1.6, Z1A, 'z-', .18) for x in (1.2, 5.0)]; A.door(sg*3.2, y0+.15, Z1A, 'z-', .74, 1.65); us.hosereel(A, sg*6.3, MD(6, Z1A), Z1A-.35, pi); A.door(sg*6.3, y0+.15, 7.4, 'z+', .7, 1.6)
    B = P('Boat_Deck'); out.append(B); half = [(3.0, Z1A-.6), (9.1, Z1A-.6), (9.3, Z1A-.35), (9.3, ZB1-.02)]; deck_plate(B, M(half), BD, .12)
    for sg in (1, -1):
        B.beam((sg*9.24, BD-.26, Z1A-.5), (sg*9.24, BD-.26, ZB0), .1, .34, 'grey'); [B.beam((sg*X1, BD-.2, z), (sg*9.2, BD-.2, z), .07, .16, 'grey') for z in [Z1A-.4+1.55*i for i in range(15)] if z < ZB0]
        for z in (-17.5, -14.2, -10.9, -7.6, -4.3, -1.0, 2.0): y = MD(9.2, z)+1.03; B.beam((sg*9.24, y, z), (sg*9.24, BD-.2, z), .3, .1, 'grey'); [put(B, T(sg*9.24, BD-.4, z) @ RY(a), web, [(.1, 0), (.5, 0), (.1, -.42)], .03) for a in (0, pi)]
        lines_on(B, [(sg*9.2, z) for z in (ZB0-.1, 1.0)], BD, every=1.3); lines_on(B, [(sg*9.2, -17.2), (sg*9.2, -17.8), (sg*6.9, -17.8)], BD, every=1.3); lines_on(B, [(sg*5.1, -17.8), (sg*1.0, -17.8)], BD, every=1.3); stair(B, (sg*7.9, MD(7.9, -20), -19.9), (sg*7.9, BD, -17.85), .74) if False else stair(B, (sg*4.0, MD(4, -20), -20.0), (sg*4.0, BD, -17.9), .74)
        [B.box(.8, .62, .55, sg*x, BD+.32, z, .03, 'grey') for x, z in ((4.4, -16.6), (2.0, -16.6))]; us.mushroom(B, sg*6.8, BD, -16.7, .28, .9)


def bays(out):
    """The tall side plates that carry the ends of her bridge, a round-cornered opening in them at every deck; the decks and the bulwark run across her front between them."""
    B = P('Bridge_Bays'); out.append(B); z0, z1 = ZB0, ZB1
    lv = [(MD(9.4, 6), BD), (BD, CD), (CD, NB)]
    for sg in (1, -1):
        X = lambda y: E(6) if y < 6.2 else BX
        for y0, y1 in lv:                                                              # frame, opening, frame
            a, b, c, d = z0, z1, y0+(1.08 if y0 < 7 or y0 == BD else .0), y1-.34; e = .42; o = [(a, y0), (b, y0), (b, y1), (a, y1)]; r = .35; h = [(a+e+r, c), (b-e-r, c), (b-e, c+r), (b-e, d-r), (b-e-r, d), (a+e+r, d), (a+e, d-r), (a+e, c+r)]
            for t, s in ((0, 1), (.05, -1)):
                x = lambda y: sg*(BX-t)
                for q in (((a, y0), (b, y0), (b, c), (a, c)), ((a, d), (b, d), (b, y1), (a, y1)), ((a, c), (a+e, c), (a+e, d), (a, d)), ((b-e, c), (b, c), (b, d), (b-e, d))):
                    if abs(q[0][1]-q[2][1]) > .01: surf(B, [[(x(0), q[0][1], q[0][0]), (x(0), q[1][1], q[1][0])], [(x(0), q[3][1], q[3][0]), (x(0), q[2][1], q[2][0])]], 'grey', (sg*s, 0, 0))
                for cz, cy, dz, dy in ((a+e, c, 1, 1), (b-e, c, -1, 1), (b-e, d, -1, -1), (a+e, d, 1, -1)):
                    V = [(x(0), cy, cz)]+[(x(0), cy+dy*r*(1-math.sin(u)), cz+dz*r*(1-math.cos(u))) for u in [pi/2*i/5 for i in range(6)]]; f = tuple(range(7)); n = (Vector(V[2])-Vector(V[1])).cross(Vector(V[0])-Vector(V[1])).x*sg*s; B.add(V, [f if n < 0 else f[::-1]], 'grey')
            k = [(sz, sy) for cz, cy, dz, dy, fl in ((b-e, c, -1, 1, 0), (b-e, d, -1, -1, 1), (a+e, d, 1, -1, 0), (a+e, c, 1, 1, 1)) for sz, sy in [(cz+dz*r*(1-math.cos(u)), cy+dy*r*(1-math.sin(u))) for u in [pi/2*i/5 for i in (range(6) if fl else range(5, -1, -1))]]]
            B.tube([(sg*(BX-.025), y, z) for z, y in k], .045, 5, 'grey', closed=True)
        for y in (BD, CD, NB): B.beam((sg*(BX+.01), y-.06, z0), (sg*(BX+.01), y-.06, z1), .03, .16, 'grey')
        for z in (z0, z1): B.beam((sg*(BX-.03), MD(9.3, z), z), (sg*(BX-.03), NB+1.15, z), .1, .1, 'grey')
        # her front plate across from the house to the bay's edge, with its door, up to a breast's height over the boat deck
        B.box(BX-X1+.0, BD+1.1-MD(9, 7)+.05, .06, sg*(BX+X1)/2, (BD+1.1+MD(9, 7)-.05)/2, z1-.05, 0, 'grey'); B.beam((sg*X1, BD+1.1, z1-.05), (sg*BX, BD+1.1, z1-.05), .16, .05, 'grey'); lines_on(B, [(sg*(X1-.05), z1-.06), (sg*.9, z1-.06)], BD, every=1.5)
        B.port(sg*8.3, MD(8, 7)+1.5, z1-.02, 'z+', .18)
        x0 = X2+.0; W = [(X2-.7, z1), (BX-.05, z1), (BX-.05, z0), (X2, z0)]
        for y in (CD,): deck_plate(B, side([(X2-.05, z0), (BX-.05, z0), (BX-.05, z1), (.0, z1), (.0, ZF-.1), (X2-.6, ZF-.1), (X2-.05, 5.5)], sg), y+.008, .12); lines_on(B, [(sg*.02, z1-.06), (sg*(BX-.1), z1-.06)], y, every=1.5); lines_on(B, [(sg*(BX-.1), z0+.05), (sg*(X2+.9), z0+.05)], y, every=1.3)
        deck_plate(B, side([(X3-.05, z0), (BX-.05, z0), (BX-.05, z1), (.0, z1), (.0, 5.9), (X3-.6, 5.9), (X3-.05, 5.3)], sg), NB+.008, .12)
        # the bulwark round her bridge wing, tapered in plan by nothing: plate with its stiffeners
        for a, b in (((sg*.0, z1-.03), (sg*(BX-.02), z1-.03)), ((sg*(BX-.03), z1), (sg*(BX-.03), z0)), ((sg*BX, z0+.03), (sg*(X3+1.0), z0+.03))):
            dx, dz = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dz); B.beam((a[0], NB+.5, a[1]), (b[0], NB+.5, b[1]), .05, 1.24, 'grey'); B.beam((a[0], NB+1.13, a[1]), (b[0], NB+1.13, b[1]), .16, .05, 'grey'); n = round(l/1.4)
            for i in range(1, n): px, pz = lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n); B.beam((px+(0 if dx else -sg*.06), NB, pz-(.06 if dx and pz > 6 else -.06 if dx else 0)), (px+(0 if dx else -sg*.06), NB+1.1, pz-(.06 if dx and pz > 6 else -.06 if dx else 0)), .05 if dx else .1, .1 if dx else .05, 'grey')
        us.pelorus(B, sg*8.4, NB, 6.6); B.box(.12, .5, .9, sg*(BX+.03), NB+.45, 6.2, .02, 'dark'); B.cyl(.12, .2, sg*(BX+.1), NB+.62, 6.4, 'y', 14, .01, 'glass')
        for x, y0, y1 in ((8.0, BD, CD), (8.0, CD, NB)): stair(B, (sg*7.0, y0, 2.6), (sg*7.0, y1, 4.3), .66)
        [B.beam((sg*x, y-.24, z0+.1), (sg*x, y-.24, z1-.1), .08, .2, 'grey') for y in (CD, NB) for x in (7.0, 8.4)]


def boat_house(out):
    A = P('Boat_Deck_House'); out.append(A); A.prism(M(O2), BD-.02, CD-.12, 'grey', top=False, bottom=False); W = Wall(A, O2[:2], BD, CD-.12); W.door(W.z(-13.6), W.z(-7.3), W.z(3.4)); W.ports(1.6, 1.9, .18); W.plates(2.3); W.fill(15, ('hose', 'jbox', 'stow', 'pipes', 'lamp', 'buoy'), .5, .4); front(A, X2, BD, CD, ZF, (1.5, 3.0), (4.5,))
    for sg in (1, -1): [A.port(sg*x, BD+1.6, Z2A, 'z-', .18) for x in (1.2, 5.0)]; A.door(sg*2.8, BD+.15, Z2A, 'z-', .74, 1.65)
    B = P('Cabin_Deck'); out.append(B); half = [(X2+.12, Z2A-.12), (X2+.12, 5.55), (X2-.52, ZF+.1)]; deck_plate(B, M(half), CD, .12)
    for i, sg in enumerate((1, -1)):
        lines_on(B, [(sg*(X2+.06), z) for z in (4.2, -.2)], CD, every=1.4); lines_on(B, [(sg*(X2+.06), z) for z in (-1.4, -13.0)], CD, every=1.4); lines_on(B, [(sg*3.2, Z2A-.06), (sg*.2, Z2A-.06)], CD, every=1.2)
        x, y, z, _ = OER[4+i]; mc.gun_tub(B, x, y, z, 1.32, 1.1, (-sg*.55, .8)); [put(B, T(x, y-.1, z) @ RY(t), web, [(.25, 0), (1.42, 0), (.25, -.9)], .05) for t in (0, sg*.8, pi/2*sg, pi, pi-sg*.8)]
        stair(B, (sg*3.6, BD, -13.6+Z2A+13.6-2.1), (sg*3.6, CD, Z2A-.1), .7) if False else stair(B, (sg*.9, BD, Z2A-1.9), (sg*.9, CD, Z2A-.1), .66)


def cabin(out):
    """Her officers' cabins under the bridge deck, her engine casing's top and skylight abaft them."""
    A = P('Cabin_House'); out.append(A); A.prism(M(O3), CD-.02, NB-.12, 'grey', top=False, bottom=False); W = Wall(A, O3[:2], CD, NB-.12); W.door(W.z(-8.6), W.z(-1.0)); W.ports(1.6, 1.8, .18); W.plates(2.2); W.fill(7, ('hose', 'jbox', 'stow', 'pipes', 'lamp', 'buoy'), .5, .4); front(A, X3, CD, NB, 5.95, (.8, 2.2, 3.6))
    for sg in (1, -1): [A.port(sg*x, CD+1.6, Z3A, 'z-', .18) for x in (1.0, 4.2)]; A.door(sg*2.6, CD+.15, Z3A, 'z-', .74, 1.65); us.mushroom(A, sg*3.4, CD, -12.4, .28, .9)
    y = CD; A.prism(M([(1.75, -14.6), (1.75, -11.4)]), y-.05, y+.95, 'grey', bottom=False, top=False); A.prism(M([(1.83, -14.68), (1.83, -11.32)]), y+.88, y+.95, 'grey')
    for sg in (1, -1):
        for i in range(2):
            z = -12.25-1.5*i; a, b = Vector((sg*1.6, y+.98, z)), Vector((sg*.1, y+1.6, z)); u = (b-a).normalized(); n = Vector((0, 0, 1)).cross(u); n = n if n.y > 0 else -n; c = (a+b)/2+n*.05; put(A, Matrix(((u.x, n.x, 0, c.x), (u.y, n.y, 0, c.y), (0, 0, 1, c.z), (0, 0, 0, 1))), P.box, (b-a).length, .07, 1.36, 0, 0, 0, .015, 'grey'); [window(A, tuple(c+n*.045+Vector((0, 0, e))), (0, 0, 1), tuple(u), tuple(n), .34, .34, .16) for e in (-.34, .34)]
    [A.front([(-1.62, y+.94), (1.62, y+.94), (.1, y+1.6), (-.1, y+1.6)], .05, z, mat='grey') for z in (-11.46, -14.54)]
    B = P('Bridge_Deck'); out.append(B); half = [(X3+.12, Z3A-.12), (X3+.12, 5.3)]; deck_plate(B, M(half+[(X3-.5, 5.98)]), NB, .12)
    for i, sg in enumerate((1, -1)):
        lines_on(B, [(sg*(X3+.06), z) for z in (4.2, .6)], NB, every=1.3); lines_on(B, [(sg*(X3+.06), z) for z in (-.6, -7.4)], NB, every=1.35); lines_on(B, [(sg*2.8, Z3A-.06), (sg*1.5, Z3A-.06)], NB, every=1.3); lines_on(B, [(sg*.8, Z3A-.06), (0, Z3A-.06)], NB, every=1.3); stair(B, (sg*1.15, CD, Z3A-1.9) if False else (sg*6.4, CD, -2.3), (sg*(X3+.55), NB, -.7) if False else (sg*6.0, NB, -.6), .62) if False else None
        x, y, z, _ = OER[2+i]; mc.gun_tub(B, x, y, z, 1.35, 1.1, (-sg*.6, .8)); B.lathe([(1.4, -.1), (.95, -.5), (.9, -2.5)], x+sg*.15, y, z, 'y', 26, 'grey') if False else None; [put(B, T(x, y-.1, z) @ RY(t), web, [(.3, 0), (1.45, 0), (.3, -1.1)], .05) for t in (sg*.9, sg*pi/2, sg*2.3, pi, -sg*2.6)]
        mc.cowl(B, sg*3.6, NB, -5.6, .46, 2.9, pi-sg*.5); mc.cowl(B, sg*3.4, NB, -1.9, .4, 2.6, sg*.3); us.ready_box(B, sg*2.6, NB, -9.4, .9, .7, .4) if hasattr(us, 'ready_box') else None
    B.prism(M([(1.3, -9.2), (1.3, -6.9)]), NB-.02, NB+1.9, 'grey', bottom=False, top=False); B.prism(M([(1.4, -9.3), (1.4, -6.8)]), NB+1.84, NB+1.92, 'grey'); us.louvre(B, 1.31, NB+1.1, -8.05, 'x+', 1.2, .9); us.louvre(B, -1.31, NB+1.1, -8.05, 'x-', 1.2, .9); B.door(0, NB+.12, -9.2, 'z-', .7, 1.55)


def bridge(out):
    """Her wheelhouse across the fore end of her bridge deck: a band of square lights in front, the chartroom behind it."""
    H = P('Bridge'); out.append(H); o = [(X4, Z4A), (X4, 5.3), (X4-.5, 5.8)]; H.prism(M(o), NB-.02, TW-.12, 'grey', top=False, bottom=False); y = NB+1.32
    for x in (-3.6, -2.7, -1.8, -.9, 0, .9, 1.8, 2.7, 3.6): window(H, (x, y, 5.8+.004), (1, 0, 0), (0, 1, 0), (0, 0, 1), .62, .62, .05)
    H.box(8.0, .04, .26, 0, y+.42, 5.92, .01, 'grey'); H.beam((-4.0, NB+.62, 5.81), (4.0, NB+.62, 5.81), .07, .02, 'grey')
    for sg in (1, -1):
        c = 1/math.sqrt(2); window(H, (sg*(X4-.25), y, 5.55), (c*1, 0, -sg*c) if sg > 0 else (c, 0, c), (0, 1, 0), (sg*c, 0, c), .4, .62, .05)
        for z in (4.7, 3.9): window(H, (sg*(X4+.004), y, z), (0, 0, -sg), (0, 1, 0), (sg, 0, 0), .6, .62, .05)
        H.door(sg*X4, NB+.12, 2.9, 'x+' if sg > 0 else 'x-', .74, 1.62); H.port(sg*X4, NB+1.35, 1.7, 'x+' if sg > 0 else 'x-', .18); [H.port(sg*x, NB+1.35, Z4A, 'z-', .18) for x in (1.2, 3.4)]; H.beam((sg*(X4+.006), NB+.5, 1.0), (sg*(X4+.006), NB+.5, 5.2), .012, .07, 'grey'); H.box(.3, .4, .22, sg*(X4+.15), NB+1.2, 2.2, .02, 'dark')
    H.door(-2.3, NB+.12, Z4A, 'z-', .72, 1.6)


def flying(out):
    F = P('Flying_Bridge'); out.append(F); half = [(X4+.15, Z4A-.15), (X4+.15, 3.9), (8.0, 4.3), (8.0, 7.25), (4.4, 7.25)]; deck_plate(F, M([(X4+.15, Z4A-.15), (X4+.15, 4.5), (8.3, 4.5), (8.3, 7.4)]), TW, .14)
    for i, sg in enumerate((1, -1)):
        x, y, z, _ = OER[i]; mc.gun_tub(F, x, y, z, 1.4, 1.15, (-sg*pi/2, .85)); F.tube([(x+sg*.5, NB, z+.6), (x+sg*.5, y-.1, z+.6)], .14, 12, 'grey'); F.tube([(x+sg*.5, NB, z-1.0), (x+sg*.5, y-.1, z-1.0)], .14, 12, 'grey'); [put(F, T(x, y-.1, z) @ RY(t), web, [(.3, 0), (1.5, 0), (.3, -.45)], .04) for t in [2*pi*k/8 for k in range(8)]]
        [F.beam((sg*X4, TW-.24, q), (sg*8.2, TW-.24, q), .08, .2, 'grey') for q in (4.6, 7.3)]; F.tube([(sg*5.4, NB, 7.2), (sg*5.4, TW-.14, 7.2)], .08, 10, 'grey')
        lines_on(F, [(sg*6.7, 7.3), (sg*1.55, 7.3)], TW, every=1.4); lines_on(F, [(sg*6.9, 4.6), (sg*(X4+.08), 4.6), (sg*(X4+.08), 1.6)], TW, every=1.3); lines_on(F, [(sg*(X4+.08), Z4A-.08), (sg*.3, Z4A-.08)], TW, every=1.4)
        F.lathe([(.32, 0), (.32, .05), (.17, .1), (.14, .26), (.24, .3), (0, .3)], sg*5.6, TW, 6.0, 'y', 18, 'grey'); put(F, T(sg*3.7, TW, 3.0), lambda q: (q.box(.5, .5, 1.7, 0, .28, 0, .02, 'grey'), [q.cube(.42, .02, .11, 0, .54, -.74+.165*k, 'canvas') for k in range(10)], [q.cube(.52, .3, .02, 0, .58, -.82+.33*k, 'grey') for k in range(6)]))
        stair(F, (sg*(X4+.55), NB, .2) if False else (sg*2.0, NB, Z4A-1.3), (sg*2.0, TW, Z4A-.1), .6)
    planked(F, (1.5, 7.3), (-1.5, 7.3), TW); [planked(F, (sg*1.5, 7.3), (sg*1.5, 5.6), TW) for sg in (1, -1)]
    F.box(1.15, .9, .5, -.6, TW+.46, 6.85, .03, 'grey'); put(F, T(-.6, TW+.95, 6.8) @ RX(.25), P.box, 1.2, .05, .62, 0, 0, 0, .02, 'grey'); F.lathe([(.26, 0), (.26, .06), (.16, .12), (.16, .8), (.24, .86), (.24, 1.0), (.16, 1.16), (0, 1.2)], 0, TW, 6.2, 'y', 22, 'grey'); [F.lathe([(0, -.1), (.07, -.07), (.1, 0), (.07, .07), (0, .1)], q*.32, TW+.95, 6.2, 'y', 12, 'dark') for q in (1, -1)]
    F.lathe([(.2, 0), (.2, .05), (.1, .1), (.1, .85), (0, .85)], 0, TW, 5.5, 'y', 16, 'grey'); F.handwheel(.48, 0, TW+.98, 5.6, 'z', 'wood', spokes=8); F.lathe([(.16, 0), (.16, .05), (.07, .1), (.07, .9), (0, .9)], .85, TW, 5.9, 'y', 14, 'brass'); F.cyl(.17, .12, .85, TW+1.0, 5.9, 'z', 20, .02, 'brass')
    for x in (.45, .8, 1.15): F.tube(bend([(x, TW, 6.9), (x, TW+1.0, 6.9), (x, TW+1.12, 6.72)], .1, 4), .035, 8, 'brass'); F.lathe([(.035, 0), (.07, .1), (.08, .1)], x, TW+1.12, 6.72, 'y', 12, 'brass')
    # her signal mast on the wheelhouse top: three legs, its yard, its lights, her radar over them
    S = P('Signal_Mast'); out.append(S); z = 2.3; S.lathe([(.3, 0), (.3, .06), (.17, .1), (.17, 4.6), (.14, 4.65), (.1, 9.6), (.07, 11.2), (0, 11.24)], 0, TW, z, 'y', 18, 'grey')
    for sg in (1, -1): S.tube([(sg*1.5, TW, z-1.0), (0, TW+4.4, z)], .075, 10, 'grey'); S.box(.3, .05, .3, sg*1.5, TW+.03, z-1.0, .01, 'grey')
    S.lathe([(.12, -.5), (.62, -.06), (.62, 0), (0, 0)], 0, TW+5.2, z, 'y', 20, 'grey'); lines_on(S, [(.58*math.cos(a), z+.58*math.sin(a)) for a in [2*pi*i/10 for i in range(11)]], TW+5.2, h=.8, wires=2, every=.8); S.rungs(0, TW+.4, TW+5.0, z+.17, 'z+', .36, .32, .12)
    S.tube([(-3.1, TW+7.4, z), (0, TW+7.5, z), (3.1, TW+7.4, z)], .065, 10, 'grey'); [S.lathe([(.05, 0), (.08, .04), (.08, .18), (0, .22)], sg*x, TW+7.44, z, 'y', 10, 'glass') for sg in (1, -1) for x in (1.2, 2.2, 3.0)]; [wire(S, (sg*x, TW+7.4, z), (sg*(3.5+.12*i), TW+.7, 2.4+.3*i), .0, .01, 2, 'rail', 3) for sg in (1, -1) for i, x in enumerate((1.3, 1.7, 2.1, 2.5, 2.9))]
    us.radar_sg(S, 0, TW+8.6, z, 0) if False else None; [S.lathe([(.06, 0), (.1, .05), (.1, .22), (0, .27)], 0, TW+v, z+.24, 'y', 12, 'glass') for v in (6.4, 8.8, 10.4)]; [S.beam((0, TW+v+.0, z), (0, TW+v, z+.24), .05, .05, 'grey') for v in (6.4, 8.8, 10.4)]


ZS, YS = -1.4, 19.55
def funnel(out):
    S = P('Funnel'); out.append(S); r = 1.58; n = 44; R = lambda k, v: [(k*math.cos(2*pi*i/n), v, ZS+k*math.sin(2*pi*i/n)) for i in range(n)]
    S.loft([R(r+.25, NB-.05), R(r+.25, NB+.4), R(r+.03, NB+.48), R(r, NB+.5)]+[R(r, lerp(NB+.55, YS-1.75, i/4)) for i in range(5)], 'grey', caps=False); S.loft([R(r, YS-1.75), R(r+.03, YS-1.73), R(r+.03, YS-.3), R(r+.17, YS-.27), R(r+.17, YS-.17), R(r-.12, YS-.14), R(r-.14, YS-1.6)], 'dark', caps=False); S.add(R(r-.13, YS-1.55), [tuple(range(n))[::-1]], 'dark')
    S.loft([R(.8, YS-1.5), R(.8, YS+.75), R(.86, YS+.77), R(.86, YS+.85), R(.74, YS+.85), R(.72, YS-.3)], 'dark', caps=False); S.add(R(.73, YS-.25), [tuple(range(n))[::-1]], 'dark'); [S.beam((.8*math.cos(a), YS-.4, ZS+.8*math.sin(a)), ((r-.1)*math.cos(a), YS-.4, ZS+(r-.1)*math.sin(a)), .06, .3, 'dark') for a in [pi/4+pi/2*i for i in range(4)]]
    for v in (NB+1.9, NB+3.3, NB+4.7): S.tube(R(r+.008, v), .022, 4, 'grey', closed=True)
    for i in range(9): a = 2*pi*i/9+.2; S.beam((math.cos(a)*(r+.005), NB+.5, ZS+math.sin(a)*(r+.005)), (math.cos(a)*(r+.005), YS-1.76, ZS+math.sin(a)*(r+.005)), .05, .05, 'grey')
    S.rungs(0, NB+.6, YS-.5, ZS-r, 'z-', .4, .32, .12); S.tube([((r+.42)*math.sin(a), YS-2.5, ZS-(r+.42)*math.cos(a)) for a in [lerp(-1.0, 1.0, i/12) for i in range(13)]], .02, 4, 'rail')
    for x, e, tp, w in ((.62, -1.62, .9, .12), (-.62, -1.62, .5, .1), (1.62, -.62, .2, .08)): S.tube([(x, NB, ZS+e), (x, YS+tp, ZS+e)], w, 10, 'grey'); S.lathe([(w+.03, -.1), (w+.03, .0), (w-.02, .0)], x, YS+tp, ZS+e, 'y', 12, 'dark'); [S.box(w*2.6, .06, .4, x, v, ZS+e+.12, .01, 'grey') for v in (NB+2, NB+4.4)]
    f = ZS+r; S.tube([(.4, NB+.6, f+.1), (.4, YS-2.5, f+.1)], .05, 8, 'grey'); S.box(1.0, .05, .5, .4, YS-2.55, f+.24, .01, 'grey'); S.lathe([(.05, 0), (.05, .1), (.11, .14), (.11, .5), (.06, .56), (0, .58)], .3, YS-2.52, f+.24, 'y', 14, 'brass'); S.lathe([(.04, 0), (.04, .06), (.07, .1), (.07, .32), (0, .36)], .65, YS-2.52, f+.24, 'y', 12, 'brass'); S.lathe([(.06, -.02), (.07, .1), (.24, .42), (.24, .45), (0, .2)], -.5, YS-2.3, f+.02, 'z', 18, 'grey')


def boats(out):
    B = P('Boats'); out.append(B); [mc.gravity(B, sg, sg*8.05, BD, z, 1.95, 7.3, 2.35, 1.0, cover=(sg > 0) == (z > -8)) for sg in (1, -1) for z in (-3.7, -12.2)]


# ---- her poop: the house, the gun deck over it ---------------------------------------------------------------------------------------------------------------------------------
OP = [(2.6, -65.2), (4.1, -63.0), (4.1, -53.2)]
def poop(out):
    A = P('Poop_House'); out.append(A); A.prism(M(OP), MD(3, -56)-.3, YG2-.14, 'grey', top=False, bottom=False); W = Wall(A, OP[1:], MD(4, -59)+.0, YG2-.14); W.door(W.z(-61.6), W.z(-55.4)); W.ports(1.35, 1.8, .17); W.plates(2.0); W.fill(8, ('hose', 'jbox', 'pipes', 'lamp', 'buoy'), .5, .4)
    for sg in (1, -1): A.door(sg*2.4, MD(2, -53)+.15, -53.2, 'z+', .72, 1.5); [A.port(sg*x, MD(0, -65)+1.3, -65.2, 'z-', .17) for x in (.7, 1.9)]
    B = P('Gun_Deck'); out.append(B); R = 3.6; half = [(4.6, -50.9), (4.6, -53.9), (7.35, -53.9), (7.7, -54.6), (7.7, -56.6), (7.3, -57.3), (5.9, -57.8), (5.3, -61.2)][::-1]; tail = [(R*math.sin(t), G2-R*math.cos(t)) for t in [lerp(0, 1.2, i/11) for i in range(12)]]; tail[0] = (0.0, tail[0][1]); deck_plate(B, M(tail+half), YG2, .14)
    for i, sg in enumerate((1, -1)):
        for x, z in ((7.2, -54.3), (7.2, -56.9), (5.4, -59.4), (5.0, -61.6), (3.4, -65.0), (1.7, -67.4), (4.3, -51.4)): x = min(x, E(z)-.4); B.tube([(sg*x, MD(x, z)-.02, z), (sg*x, YG2-.14, z)], .1, 12, 'grey'); [put(B, T(sg*x, YG2-.14, z) @ RY(a), web, [(.09, 0), (.42, 0), (.09, -.42)], .03) for a in (0, pi)]
        for z in (-54.3, -56.9): B.beam((sg*4.1, YG2-.24, z), (sg*7.5, YG2-.24, z), .08, .2, 'grey')
        B.beam((sg*5.55, YG2-.22, -58), (sg*5.15, YG2-.22, -61.6), .08, .2, 'grey'); lines_on(B, [(sg*x, z) for x, z in ((5.1, -61.5), (5.7, -58.0))], YG2, every=1.35); lines_on(B, [(sg*x, z) for x, z in ((4.5, -53.7), (4.5, -51.0), (3.9, -51.0))], YG2, every=1.2); lines_on(B, [(sg*2.9, -51.0), (sg*.1, -51.0)], YG2, every=1.2); stair(B, (sg*3.4, MD(3.4, -49), -49.4), (sg*3.4, YG2, -50.9), .7)
        x, y, z, _ = OER[6+i]; mc.gun_tub(B, x, y, z, 1.35, 1.1, (-sg*pi/2, .85), floor=False); mc.cowl(B, sg*5.9, MD(5.9, -50), -50.2, .42, 3.4, -sg*.7); moor(B, sg*5.9, MD(5.9, -60), -60.2, -sg*.12, .95); moor(B, sg*2.6, MD(2.6, -67.2), -67.2, sg*.6, .9)
    t0 = 2.0; mc.screen_round(B, [(R*math.sin(t), G2-R*math.cos(t)) for t in [lerp(-t0, t0, i/38) for i in range(39)]], G2, R, YG2-.1, YG2, YG2+1.2); mc.lockers(B, G2, 3.08, YG2, [pi+s*t for s in (1, -1) for t in (.5, .95, 1.4, 1.8)]); B.tube([(0, MD(0, G2)-.1, G2), (0, YG2-.1, G2)], .6, 24, 'grey')
    B.box(2.2, 1.25, 1.3, 0, YG2+.62, -57.2, .04, 'grey'); B.box(2.3, .06, 1.4, 0, YG2+1.27, -57.2, .01, 'grey'); B.door(.0, YG2+.06, -57.85, 'z-', .7, 1.05) if False else None; B.tube(bend([(1.6, YG2, -59.2), (1.6, YG2+2.3, -59.2), (2.4, YG2+2.3, -59.2)], .5, 6), .05, 8, 'grey'); B.tube([(0, MD(0, -68.6)+.0, -68.7), (0, MD(0, -68.6)+4.2, -69.6)], .05, 8, 'grey')
    for sg in (1, -1): x = sg*1.2; put(B, T(x, MD(1, -67)+.02, -67.9), lambda q: ([q.beam((e*.42, .2, -.45), (e*.42, .2, .45), .1, .08, 'grey') for e in (1, -1)], q.cyl(.3, .9, 0, .52, 0, 'z', 18, .03, 'dark')))


def rigging(out):
    R = P('Rigging'); R.crease = 0; out.append(R); a, b, c = (0, 21.95, M1), (-.45, 25.2, M2+.72), (-.45, 25.2, M3-.72); s = (0, TW+11.2, 2.3)
    wire(R, a, b, .2, .013, 8, 'rail', 3); wire(R, b, s, .3, .013, 10, 'rail', 3); wire(R, s, c, .7, .013, 14, 'rail', 3); wire(R, (0, 19.6, M1+.6), (0, MD(0, 68)+4.4, 68.5), .4, .013, 12, 'rail', 3)
    for z, y0, zf in ((M1, 18.3, 63.0), (M3, 17.3, -62.0)):
        for sg in (1, -1): x = sg*(E(zf)-.5); wire(R, (sg*.4, y0, z), (x, MD(x, zf)+(1.1 if zf > 0 else 0), zf), .25, .02, 10, 'rail', 4)
