"""Steel Currents: Naval Battles. USS Cleveland (CL-55) as she first went to war, at the end of 1942: twelve
6-inch in four triples, twelve 5-inch in six twins, four twin Bofors and thirteen Oerlikons, a round bridge of the
old sort, two funnels and her boats between them.

Her hull is the class's (fargo_lines.py, off the Navy's booklet of general plans for the Miami, her sister). How her
levels, her houses and her guns lie is off the Navy's photographs of her in 1942 and detailed models of her looked at
from every side. Metres from the middle of her length (z), her centreline (x, port) and her waterline (y)."""
from usn_decks import *
from fargo_lines import L, STATIONS, STERN
import usn_cruiser as us
import fargo as sister

SH = Ship(L, L.f, .022); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1, G2, S3, S4, S5 = 8.18, 10.5, 12.9, 15.05, 17.55                                  # her superstructure deck; the walk half way up; her conning bridge's deck; her open bridge; the lookouts' deck between her directors
A3, A4, F6 = 12.9, 16.0, 9.2                                                       # aft: the control deck, the house on it, her after five-inch's drum
TT = [(58.34, 7.03), (46.14, 9.05), (-44.56, 8.6), (-55.66, 6.84)]
WING = [(6.62, 19.95, 0), (6.95, -14.9, pi)]
TW = [(3.95, 20.0, S4, .54), (3.75, -15.0, A3, 2.6)]
OE = [(4.84, 28.16, S1, .98), (8.0, 11.6, S1, 1.76), (8.0, .84, None, 1.7), (8.0, -2.4, None, 1.7), (8.0, -6.5, S1, 1.76), (5.0, -23.6, S1, 1.9)]
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {'t152c3': us.KINDS['t152c3'], **{k: uf.KINDS[k] for k in ('s38f', 'bof2', 'oer1')}}
SEATS = [('t152c3', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]+[('s38f', 'Five_F', 0, S1+RING, 33.0, 0), ('s38f', 'Five_A', 0, F6+RING, -29.5, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(WING): SEATS.append(('s38f', f'Five_{s}{i+1}', sg*x, S1+RING, z, a))
    for i, (x, z, v, a) in enumerate(TW): SEATS.append(('bof2', f'Bofors_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.03, z, sg*a))
SEATS += [('oer1', 'Oerlikon_A', 0, A3+.03, -25.3, pi)]
SHEET = {'main': ['t152c3'], 'sec': ['s38f'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('bof2', '40mm Bofors', 40, .26, 3400, 'twin', (-.26, 1.57), ['Her four twins: a pair beside her open bridge, a pair before her after directors.']),
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Thirteen single Oerlikons, six a side and one right aft on her after house.'])]}
FIT = dict(seed=55, dense=1.3, bridges=('Bridge', 'Open_Bridge', 'After_Control'))
VIEWS = {'bow': ((64, 24, 138), (0, 6, 20), 32), 'quarter': ((-66, 26, -138), (0, 6, -20), 32), 'port': ((244, 14, 0), (0, 9, 0), 44), 'stbd': ((-244, 14, 0), (0, 9, 0), 44), 'top': ((0, 252, 0), (0, 0, .01), 43), 'under': ((34, -14, -112), (0, -3, -64), 34),
         'bridge': ((28, 24, 56), (0, 13, 18), 34), 'bridgeaft': ((-32, 28, -14), (0, 13, 14), 38), 'fcsl': ((16, 16, 98), (0, 7, 68), 40), 'waist': ((32, 20, -22), (0, 9, 0), 44), 'waist2': ((-32, 18, 22), (0, 9, 0), 44),
         'after': ((26, 22, -58), (0, 11, -20), 38), 'quarterdeck': ((-26, 26, -88), (0, 6, -56), 42), 'stern': ((20, 16, -116), (0, 6, -84), 38), 'mast': ((28, 34, 40), (0, 26, 8), 38), 'nav': ((16, 18, 42), (0, 14, 22), 36), 'house': ((30, 11, 30), (5, 8, 18), 40), 'fun': ((-22, 26, 16), (0, 16, -4), 42)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=30, camber=.022, paint=lambda z: 'wood' if -78.5 < z < 63.4 else 'deck'); H.crease = 40; out.append(H)
    sister.underwater(out); sides(out); forecastle(out); lower_house(out); upper_house(out); bridge(out); open_bridge(out); boats(out); funnels(out); after_house(out); after_control(out); masts(out); decks_(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152c3': 30, 's38f': 30})


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -91.8, 92.3, ports=((44, 84, 3.6, 1.75), (-84, -40, 4.2, 1.8), (50, 80, 7.2, 4.0)), steps=(66, 26, -30, -78), stem=(-6, -5, -3, -1, .5, 2, 4, 6, 8), cable=(3.6, -84, 84), strakes=((1.0, -38, 40),))
    SH.numbers(out, '55', (80.4, 4.6, 1.35), (-84.6, 4.2, .85))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, L.z(5.1), 5.6, 1.0); SH.tackle(F, 82.7, 71.9, (79.3, 75.7), (2.3, 71.0), .92, 1.7, .066, .9); SH.staffs(F, 92.1, None, 5.4); SH.breakwater(F, 63.0, 5.2, 2.6)
    SH.put(F, vents=((1.8, 68.8, .55, 1.2), (3.6, 66.4, .32, .9), (4.4, 55.2, .4, 1.0), (5.4, 52.0, .36, .95), (4.6, 41.4, .5, 1.15), (6.3, 39.4, .34, .9), (3.2, 60.6, .3, .8)), hatches=((4.0, 57.8, .95, 1.3), (5.6, 44.4, .95, 1.3)), mid=((87.2, .8, 1.0), (77.0, .85, 1.1), (65.8, .9, 1.2), (52.2, .95, 1.4)),
           hoses=((4.4, 63.8), (6.6, 48.6)), reels=((3.4, 74.4), (5.8, 54.6)), geese=((2.6, 85.2), (5.2, 60.8)), rafts=((6.2, 50.6, -.08, 2), (7.0, 36.6, -.06, 1)), boxes=((3.6, 40.0, None),), vanes=((6.6, 41.6),), lockers=((4.8, 65.0, 1.3), (3.4, 38.4, 1.1)))
    SH.rails(F, (87.6, 28.0)); SH.gear(F, (84.4, 74.0, 57.2, 43.4, 32.2), (80.0, 62.2, 47.0), nets=(55.6, 46.0)); SH.barbette(F, *TT[0], 2.75); SH.barbette(F, *TT[1], 2.75, 2.95)


# ---- the houses on her main deck ----------------------------------------------------------------------------------------
HF = [(2.95, 5.0), (2.95, 10.9), (6.0, 11.1), (6.0, 27.2), (2.9, 35.2), (2.4, 36.4), (1.35, 38.4), (.01, 38.5)]
DF = [(6.35, -5.4), (6.35, 5.1), (3.1, 5.2), (3.1, 10.2), (6.3, 10.6), (7.2, 12.6), (6.4, 13.2), (6.4, 17.0)]


def corner(o, r): return chamfer(o, r)


def fives(A, x, z, d, sg):
    """The block a wing five-inch stands on, its round deck over it, its knees; d: which way it looks."""
    b = side(chamfer([(5.4, z-3.0), (8.5, z-2.5 if d > 0 else z-2.6), (8.75, z-1.0), (8.7, z+1.6), (7.7, z+2.7), (5.4, z+3.0)], .3), sg); A.prism(b, lambda a, c: MD(a, c)-.06, S1-.1, 'grey', top=False, bottom=False)
    o = [(5.6, z-3.2)]+around((x, z), 2.78, .15, pi-.15, 24)+[(5.6, z+3.2)]; deck_plate(A, side(o, sg), S1+.004, .12); ring_(A, sg*x, S1, z)
    if sg > 0:
        B = Wall(A, [(8.75, z-.9), (8.7, z+1.5)], 5.8, S1-.1); B.put(.6, 6.9, louvre, .8, .9, 5, w=.9); B.put(1.7, 6.9, pipes, 1.5, 3, w=.6); B.plates(1.2)
        B = Wall(A, [(5.7, z-2.95), (8.3, z-2.58)][::-1], 5.8, S1-.1); B.put(1.3, 0, lambda p: p.door(0, 5.95, 0, 'z+', .7, 1.6), w=1); B.put(2.2, 7.1, stow, .6, .5, w=.7)
        B = Wall(A, [(7.5, z+2.72), (5.7, z+2.95)], 5.8, S1-.1); B.put(.9, 0, lambda p: p.door(0, 5.95, 0, 'z+', .7, 1.6), w=1)
    for e in (.7, 1.3, 1.9, 2.45): c = (sg*(x+2.0*math.sin(e)), z-2.0*math.cos(e)); knee(A, c, (sg*(x+2.7*math.sin(e)), z-2.7*math.cos(e)), S1-.12, .7, .04, False)


def raft_stand(A, x, z, sg, v=8.45):
    """A big Carley float flat on its frame over the deck, a second slung on its side."""
    for e in (-.95, .95):
        for q in (-.75, .75): A.rod((sg*x+q, MD(x, z)-.05, z+e), (sg*x+q, v, z+e), .035, 5, 'grey')
        A.rod((sg*x-.75, MD(x, z)+.1, z+e), (sg*x+.75, v-.1, z+e), .02, 4, 'grey'); A.beam((sg*x-.85, v, z+e), (sg*x+.85, v, z+e), .07, .07, 'grey')
    for q in (-.75, .75): A.rod((sg*x+q, MD(x, z)+.1, z-.95), (sg*x+q, v-.1, z+.95), .02, 4, 'grey')
    floats(A, sg*x, v+.03, z, 0, 1, 1.7, 2.9)


def lower_house(out):
    A = P('Deckhouse_Main'); out.append(A); o = corner(HF, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False)
    d = [(2.95, 5.0), (3.05, 10.2), (6.15, 10.9), (6.15, 27.3), (3.05, 35.3), (2.85, 36.3)]+[(2.72*math.sin(t), 36.1+2.75*math.cos(t)) for t in [lerp(1.25, 0, i/9) for i in range(10)]]; deck_plate(A, M(d), S1, .12)
    W = Wall(A, chamfer([(6.0, 11.2), (6.0, 27.2), (2.9, 35.2), (2.4, 36.4), (1.35, 38.4)], .3), 5.85, S1-.1); W.took += [(W.z(19.95), 6.3)]; W.door(W.z(13.6), W.z(24.6), W.z(30.4)); W.ladder(W.z(26.2)); W.put(W.z(32.6), 6.95, louvre, .9, .7, 5, w=1.0); W.fill(21, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'lamp'), .35, .9); W.ports(1.35, 1.7, .16); W.plates(1.8)
    for sg in (1, -1):
        fives(A, *WING[0][:2], 1, sg); raft_stand(A, 7.6, 14.6, sg); raft_stand(A, 7.6, 25.6, sg)
        # the pits of her light guns: one hung off her bow flank, one on its drum abreast her funnel
        x, z, v, _ = OE[0]; tub(A, sg*x, S1+.01, z, 1.5, 1.12, *((.1, pi+1.0) if sg > 0 else (-pi-1.0, -.1)), 24, .12); oerlikon_seat(A, sg*x, S1+.01, z); [knee(A, (sg*(4.7+.1), z+e), (sg*6.2, z+e*.9), S1-.12, .9, .05, False) for e in (-.5, .3)]
        x, z, v, _ = OE[1]; tub(A, sg*x, S1+.01, z, 1.5, 1.12, *((-1.1, pi+1.1) if sg > 0 else (-pi-1.1, 1.1)), 26, .12); oerlikon_seat(A, sg*x, S1+.01, z); A.lathe([(.95, 0), (.95, 1.2), (1.45, S1-.1-MD(x, z)+.05)], sg*x, MD(x, z)-.05, z, 'y', 30, 'grey'); A.push(T(sg*x, MD(x, z)+.1, z) @ RY(sg*pi/2)); A.door(0, 0, .95, 'z+', .55, 1.1); A.pop(); deck_plate(A, side([(5.9, z-.7), (6.7, z-.7), (6.7, z+.7), (5.9, z+.7)], sg), S1, .1); lines_on(A, side([(6.2, z+.75), (6.7, z+.75)], sg), S1, every=.6)
        stair(A, (sg*7.0, MD(7, 30.6), 30.3), (sg*5.0, S1, 29.9), .62) if 0 else stair(A, (sg*4.6, MD(4.6, 7.4), 7.6), (sg*4.6, S1, 10.3), .66)
        for x, z, r, h in ((4.9, 23.6, .36, .9), (3.7, 30.2, .32, .85), (2.2, 36.0, .3, .8)): mushroom(A, sg*x, S1, z, r, h)
        A.locker(sg*5.2, S1, 25.4, 1.2, .8, .5, sg*pi/2, 'grey'); hosereel(A, sg*3.5, S1, 27.0, 0, .4, .6); floats(A, sg*4.7, S1, 15.2, 0, 1, 1.5, 2.6)
    ring_(A, 0, S1, 33.0); W2 = Wall(A, [(2.95, 5.2), (2.95, 10.8)], 5.8, S1-.1); W2.door(1.2); W2.put(3.4, 6.95, louvre, 1.6, 1.0, 6, w=1.8); W2.plates(1.6); pit(A, 0, S1+.7, 37.2, 0, .95, 1.0, .7)
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((6.62, 19.95, 3.5), (4.84, 28.16, 1.75), (6.6, 11.6, 1.2), (4.6, 10.4, .5))]+[(0, 7.0, 4.0)]; rails(A, [(x*.985, z) for x, z in M(d)], S1, holes=h, every=1.5)


# ---- the tall house her bridge stands on, with her uptakes in its after end ------------------------------------------------------
H2 = [(.75, 4.1), (2.0, 5.9), (2.55, 8.0), (2.55, 25.6)]+nose(2.55, 25.8, 28.0, 9)


def upper_house(out):
    A = P('Deckhouse_Upper'); out.append(A); A.prism(M(H2), S1-.02, S3-.05, 'grey', top=False, bottom=False); deck_plate(A, M([(.7, 4.2), (1.95, 5.95), (2.5, 8.0), (2.5, 10.4)]), S3, .05); [lines_on(A, side([(1.9, 6.1), (2.48, 8.05), (2.48, 10.1)], sg), S3, every=1.1) for sg in (1, -1)]; W = Wall(A, H2, S1, S3-.05)
    W.door(W.z(9.4), W.z(14.2), W.z(20.6), W.z(24.2)); W.ladder(W.z(12.0)); W.put(W.z(6.9), S1+2.2, louvre, 1.3, 1.6, 9, w=1.4); W.put(W.z(17.0), S1+1.4, louvre, 1.8, 1.2, 7, w=2.0); W.put(W.z(22.4), S1+1.3, loop_duct, w=2.3); W.fill(22, ('stow', 'pipes', 'hose', 'jbox', 'duct', 'spares', 'buoy'), .3, .92); W.ports(1.4, 1.4, .16)
    for i in range(30): t = W.L.L*(i+.5)/30; W.free(t, .4) and W.put(t, S1+3.5, lambda p: p.port(0, 0, .004, 0, .16), w=.4) if i % 2 else None
    W.plates(1.6, laps=(G2+.02,))
    for sg in (1, -1):                                                              # the walk along it at half its height, her floats on it
        o = side([(2.5, 11.4), (3.75, 11.6), (3.75, 17.6), (2.5, 17.8)], sg); deck_plate(A, o, G2, .08); lines_on(A, side([(2.6, 11.5), (3.68, 11.68), (3.68, 17.5), (2.6, 17.7)], sg), G2, every=1.3); [knee(A, (sg*2.55, z), (sg*3.65, z), G2-.08, .8, .04) for z in (12.0, 13.9, 15.7, 17.3)]
        q = side(chamfer([(2.5, 22.0), (3.6, 22.2), (3.6, 26.6), (2.5, 27.0)], .25), sg); A.prism(q, S1-.02, 11.0, 'grey', bottom=False); A.tube([(x, 11.0, z) for x, z in q], .035, 5, 'grey', closed=True); A.push(T(sg*3.6, S1+.14, 25.4) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop(); A.push(T(sg*3.6, 9.4, 23.4) @ RY(sg*pi/2)); stow(A, 1.2, .75, .28); A.pop(); vent_goose(A, sg*3.0, 11.0, 25.8, .7, .11, 0)
        steam(A, [(sg*2.68, S1+.1, 10.6), (sg*2.68, S3-.3, 10.6)], .07, .2, 1.5, sec=8)


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------
D3 = [(4.55, 10.2), (4.55, 23.0), (3.95, 24.2), (3.7, 24.9)]
P3 = [(1.6, 12.4), (1.6, 23.6), (3.6, 24.0)]+nose(3.6, 24.3, 28.12, 10)


def bridge(out):
    B = P('Bridge'); out.append(B); o = D3+nose(3.72, 25.0, 28.2, 9); deck_plate(B, M(o), S3, .13); s = [(2.9, 10.2)]+D3[:3]
    for sg in (1, -1):
        screen(B, side(s, sg), S3-.13, S3+1.15, every=.9); [knee(B, (sg*2.55, z), (sg*x, z), S3-.13, 1.25, .05, True) for z, x in ((10.6, 4.4), (12.8, 4.4), (15.2, 4.4), (17.6, 4.4), (20.0, 4.4), (22.4, 4.4), (24.4, 3.7))]; [knee(B, (sg*x0, z0), (sg*x1, z1), S3-.13, .9, .05) for x0, z0, x1, z1 in ((2.3, 26.6, 3.1, 26.9), (1.2, 27.7, 1.6, 28.0))]
        signal12(B, sg*3.9, S3, 22.2, sg*pi/2, 1.25); lookout(B, sg*3.9, S3, 14.4, sg*pi/2); flagbag(B, sg*3.7, S3, 12.0, 1.5); B.locker(sg*2.1, S3, 21.6, 1.2, .85, .5, sg*pi/2, 'grey'); pelorus(B, sg*3.9, S3, 16.3); floats(B, sg*2.6, S3, 19.2, 0, 1, 1.3, 2.2) if 0 else None; hosereel(B, sg*2.1, S3, 13.2, 0, .38, .6)
        stair(B, (sg*3.4, S1, 9.2), (sg*3.4, G2, 11.6), .6); stair(B, (sg*3.2, G2, 13.4), (sg*3.2, S3, 10.9), .6) if 0 else B.rungs(sg*3.0, G2+.2, S3+1.0, 10.12, 'z-', .42, .33, .11)
    # the closed conning bridge: a round front with a row of heavy scuttles in it, her captain's houses behind
    f = [(3.6, 24.0)]+nose(3.6, 24.3, 28.12, 10); B.prism(M(P3), S3-.02, S4-.08, 'grey', top=False, bottom=False); full = f+[(-x, z) for x, z in reversed(f) if x > .01]; ln = Line(full); n = 13
    for i in range(n):
        with B.at(ln.frame(ln.L*(i+.5)/n, S3+1.42)): B.port(0, 0, .004, 0, .2); B.tube([(.3*math.cos(a), .3*math.sin(a)+.02, .035) for a in [lerp(.1, pi-.1, k/8) for k in range(9)]], .022, 5, 'grey'); B.box(.12, .1, .06, 0, .33, .03, .01, 'grey')
    [B.tube([(x, y, z) for x, z in outset(full, .012)], .02, 4, 'grey') for y in (S3+.06, S3+1.0, S3+1.86)]
    W = Wall(B, [(1.6, 12.4), (1.6, 23.6)], S3, S4-.08); W.door(W.z(14.6), W.z(20.4)); W.put(W.z(17.4), S3+1.2, stow, 1.4, .8, w=1.5); W.fill(23, ('jbox', 'pipes', 'hose', 'lamp'), .3, .9); W.ports(1.4, 1.5); W.plates(1.6)
    [B.push(T(0, 0, 12.4) @ RY(pi)) and None, B.door(0, S3+.12, 0, 'z+', .7, 1.55), B.pop()]


L4 = [(1.0, 11.4), (3.3, 12.4), (4.05, 13.4), (4.05, 17.6)]
N4 = [(3.62, 22.2), (3.62, 24.7), (3.1, 25.8), (2.72, 26.4), (2.6, 27.6), (1.25, 28.15), (.8, 28.65), (.01, 28.7)]
Q5 = [(1.35, 15.4), (2.15, 15.5), (2.15, 17.5), (1.42, 18.2), (1.42, 20.3), (2.15, 21.0), (2.15, 22.1), (1.42, 22.9), (1.42, 24.6)]


def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); arc_ = around((3.95, 20.0), 1.98, .55, 2.6, 16); o = L4+arc_+N4; deck_plate(B, M(o), S4, .1); s = o[1:]; full = s+[(-x, z) for x, z in reversed(s) if x > .02]; screen(B, full, S4-.1, S4+1.18, every=.85, deflect=False)
    c = [r for r in N4 if r[1] > 24.0]; c = c[:-1]+[(-x, z) for x, z in reversed(c[:-1])]; h = outset(c, .13); B.wall(h, S4+.9, S4+1.5, .025); [B.tube([(x, y, z) for x, z in h], .026, 5, 'grey') for y in (S4+.9, S4+1.5)]; [B.beam((a[0], S4+1.12, a[1]), (b[0], S4+1.15, b[1]), .03, .06, 'grey') for a, b in zip(c, h)]      # the wind's screen round its front
    for sg in (1, -1):
        x, z = sg*3.95, 20.0; seat = [(.86, .0), (.86, .03), (0, .03)]; B.lathe(seat, x, S4, z, 'y', 30, 'grey'); lockers_(B, x, S4, z, 1.98, 6, *((.3, pi-.4) if sg > 0 else (pi+.4 if 0 else .4+0, pi-.3))) if 0 else None
        [knee(B, (sg*1.6, z_), (sg*x_, z_), S4-.1, 1.0, .05) for z_, x_ in ((13.6, 3.9), (16.2, 3.95))]; [knee(B, (sg*3.95, 20+e), (sg*(3.95+1.8*math.cos(e*.8)), 20+e*1.0), S4-.1, 1.5, .06) for e in (-.9, .9)]; [pillar(B, sg*3.9, S3, S4-.1, z_, .07) for z_ in (18.6, 21.4)]
        signal12(B, sg*3.0, S4, 13.9, sg*pi/2, 1.7); pelorus(B, sg*2.9, S4, 25.2); lookout(B, sg*3.1, S4, 23.4, sg*pi/2); lookout(B, sg*2.1, S4, 26.8, sg*.7); voice(B, sg*1.0, S4, 27.6); ready_box(B, sg*2.3, S4, 18.9, 1.0, .8, .45, sg*pi/2); lookout(B, sg*3.4, S4, 16.2, sg*pi/2)
        B.rungs(sg*3.0, S3+.3, S4+.1, 12.25, 'z-', .42, .33, .11)
    B.box(1.0, 1.0, .5, 0, S4+.5, 27.3, .04, 'grey'); [B.box(.42, .4, .2, x, S4+.85, 27.0, .02, 'grey') for x in (-.32, .32)]
    # the house on it, its roof sunk between low walls for the lookouts; her directors at either end
    B.prism(M(Q5), S4, S5, 'grey', bottom=False, top=False); B.prism(M(Q5), S5-.002, S5, 'deck', bottom=False); W = Wall(B, Q5, S4, S5); W.door(W.z(17.0), W.z(19.4), W.z(23.8)); W.ports(1.45, 1.2); W.fill(24, ('jbox', 'hose', 'pipes'), .25, .9); W.plates(1.4); s = Q5+[(-x, z) for x, z in reversed(Q5)]; screen(B, s, S5-.05, S5+1.08, every=.8, closed=True)
    for sg in (1, -1):
        for x, z in ((.8, 18.7), (.8, 20.0), (1.2, 21.6)): lookout(B, sg*x, S5, z, sg*pi/2)
    B.rungs(1.7, S4+.3, S5+1.1, 15.38, 'z-', .42, .33, .11)
    tube_house(B, 24.3, S4+.02, 18.45, 1.36, rings=(16.6, 17.8), door=None, rungs=None, ports_=((.5, 16.4), (-.5, 16.4))); mk37f(B, 0, 18.45, 24.3, 4, 0)
    tube_house(B, 16.9, S5, 20.35, 1.26, rings=(18.7, 19.6), door=pi, rungs=pi-.8, ports_=((pi/2, 19.0), (-pi/2, 19.0))); us.mk34(B, 0, 20.35, 16.9)


# ---- her boats between her funnels, her cranes --------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boat_Deck'); out.append(A); b = [(6.2, -5.4), (6.2, 4.9)]; A.prism(M(b), lambda x, z: MD(x, z)-.06, S1-.1, 'grey', top=False, bottom=False); d = [(6.35, -7.4), (6.35, 5.05)]; deck_plate(A, M(d), S1, .12); W = Wall(A, b, 5.85, S1-.1); W.door(W.z(-3.9), W.z(3.4)); W.put(W.z(-.7), 7.4, spares, 4.0, 3, .05, w=4.2); W.fill(25, ('hose', 'jbox', 'stow', 'buoy', 'pipes'), .3, .9); W.ports(1.35, 1.6, .16); W.plates(1.7)
    for sg in (1, -1):
        for x, z in ((4.2, -5.4), (5.4, 4.9)): A.push(T(sg*x, 5.9, z) @ RY(0 if z > 0 else pi)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
        chocks(A, sg*4.1, S1, 1.7, 9.0, 2.7, 1.2, 0, .4); us.launch(A, sg*4.1, S1+.4, 1.5, 9.4, 2.75, 1.35, 0, cover=sg < 0); chocks(A, sg*1.35, S1, 1.2, 6.0, 1.7, .8, 0, .35) if 0 else None
        K_ = SH.K; K_.davit_boat(A, sg, L.f(7.1), sg < 0, 7.4, .0)
        us.king_crane(A, sg*5.45, S1, -5.7, 8.6, 11.5, sg*.04, D(33), 2.9)
        for z in (-3.6, -.4, 3.0): A.beam((sg*1.6, S1+.05, z), (sg*5.9, S1+.05, z), .16, .16, 'grey')
        A.rungs(sg*6.2, 6.1, S1+.1, 1.2, 'x+' if sg > 0 else 'x-', .42, .33, .11)
        # the light guns abreast them, on her deck and on their drums
        x, z, v, _ = OE[4]; tub(A, sg*x, S1+.01, z, 1.5, 1.12, *((-1.1, pi+1.1) if sg > 0 else (-pi-1.1, 1.1)), 26, .12); oerlikon_seat(A, sg*x, S1+.01, z); A.lathe([(.95, 0), (.95, 1.2), (1.45, S1-.1-MD(x, z)+.05)], sg*x, MD(x, z)-.05, z, 'y', 30, 'grey'); deck_plate(A, side([(6.2, z-.7), (6.7, z-.7), (6.7, z+.7), (6.2, z+.7)], sg), S1, .1)
    # one more boat down the middle, over the beams
    [A.beam((-2.5, S1+1.6, z), (2.5, S1+1.6, z), .16, .2, 'grey') for z in (-1.2, 2.4)]; [pillar(A, sg*2.35, S1, S1+1.5, z, .07) for sg in (1, -1) for z in (-1.2, 2.4)]; chocks(A, 0, S1+1.7, .6, 6.0, 1.9, .85, 0, .3); open_boat(A, 0, S1+2.0, .6, 7.2, 2.1, .9, 0)
    for z in (-2.9, -.8): hatch(A, 0, S1, z, 1.1, 1.3)
    rails(A, [(x*.985, z) for x, z in M(d)], S1, holes=[(sg*x, z, r) for sg in (1, -1) for x, z, r in ((5.1, -5.9, 1.9), (6.4, -6.5, 1.0))]+[(0, 5.1, 3.4), (0, -7.4, 3.2)], every=1.5)


def shear(k, y0): return Matrix(((1, 0, 0, 0), (0, 1, 0, 0), (0, -k, 1, k*y0), (0, 0, 0, 1)))


def funnels(out):
    for i, (z, y0, y1, k) in enumerate(((6.2, S3-.1, 21.0, .075), (-7.0, A3-.1, 20.2, .075))):
        p = P(f'Funnel_{i+1}'); out.append(p); q = [(x*1.16, z+w*1.14) for x, w in oval(1.42, 1.95, 32, .3)]; casing(p, q, S1 if i == 0 else S1, y0+.7, 1.1, (G2, y0)); p.prism(q, y0+.69, y0+.7, 'grey', bottom=False); p.tube([(x, y0+.7, w) for x, w in q], .05, 5, 'grey', closed=True)
        with p.at(shear(k, y0)): round_funnel(p, z, 1.42, 1.95, y0+.6, y1, .3, (.75, 1.75), .42, pipes_=((pi-.45, .12, 1.0), (pi, .16, 1.3), (pi+.5, .1, .7)) if i == 0 else ((.45, .12, 1.0), (pi, .16, 1.0), (pi+.5, .1, .7)), ladder=None, whips=False, every=1.2)
        zc = lambda v: z-k*(v-y0)
        for sg in (1, -1): p.rungs(sg*1.44, y0+1.0, y1-.3, zc(17), 'x+' if sg > 0 else 'x-', .4, .34, .12)
        # her searchlights' platforms either side of it
        v, zl = (S4+.0, 6.1) if i == 0 else (16.9, -6.3)
        for sg in (1, -1): x = sg*(3.35 if i == 0 else 3.3); o = ring_of(x, zl, 1.36, n=28); p.prism(o, v-.1, v, 'grey', top=False); p.prism(o, v-.001, v+.001, 'deck', bottom=False); screen(p, o, v-.1, v+.62, every=1.0, closed=True, plates=False); deck_plate(p, side([(1.3, zl-.75), (2.4, zl-.75), (2.4, zl+.6), (1.3, zl+.6)], sg), v+.004, .09); knee(p, (sg*1.4, zl-.2), (x+sg*.9, zl-.1), v-.1, 1.6, .06, True); [p.rod((sg*1.45, v-2.4, zl+e*.8), (x+sg*.3, v-.1, zl+e*1.1), .055, 6, 'grey') for e in (-1, 1)]; LAMPS.append((x, v+.02, zl, sg))
        if i == 0: # the walk from her open bridge to it
            d = [(.95, 7.9), (.95, 11.6)]; deck_plate(p, M(d), S4-.01, .08); [lines_on(p, side(d, sg), S4-.01, every=1.2) for sg in (1, -1)]; [knee(p, (0, 8.0), (sg*.8, 9.6), S4-.1, .5, .04, False) for sg in (1, -1)]


# ---- her after superstructure --------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('Deckhouse_After'); out.append(A); o = [(3.6, -31.95), (4.6, -31.3), (4.95, -30.2), (4.95, -7.6)]; A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False); d = [(3.65, -32.1), (4.72, -31.4), (5.1, -30.2), (5.1, -7.3)]; deck_plate(A, M(d), S1, .12)
    W = Wall(A, o, 5.85, S1-.1); W.took.append((W.z(-14.9), 6.3)); W.door(W.z(-28.6), W.z(-20.4), W.z(-9.0)); W.ladder(W.z(-26.4)); W.put(W.z(-22.4), 6.95, louvre, 1.4, .9, 6, w=1.6); W.fill(26, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'spares', 'lamp'), .35, .9); W.ports(1.35, 1.7, .16); W.plates(1.8)
    A.push(T(0, 0, -31.95) @ RY(pi)); [(A.push(T(x, 5.95, 0)), A.door(0, 0, 0, 'z+', .7, 1.6), A.pop()) for x in (-2.4,)]; [(A.push(T(x, 7.1, 0)), A.port(0, 0, .004, 0, .16), A.pop()) for x in (-1.0, 1.0)]; A.push(T(2.3, 7.0, 0)); stow(A, 1.2, .8, .3); A.pop(); A.pop()
    A.lathe([(2.36, 0), (2.36, F6-S1-.1), (2.55, F6-S1-.08), (2.55, F6-S1), (0, F6-S1)], 0, S1, -29.5, 'y', 48, 'grey'); [(A.push(T(0, S1, -29.5) @ RY(a)), strap(A, .1, .85, 0, .45, 2.36, .02), A.pop()) for a in [2*pi*i/14 for i in range(14)]]; ring_(A, 0, F6, -29.5)
    # the tall house with her after uptakes, the low one spreading behind it
    q = [(1.15, -26.2), (2.35, -24.2), (2.55, -23.4), (2.55, -8.4), (2.0, -6.0), (.75, -4.4)]; A.prism(M(q), S1-.02, A3-.05, 'grey', top=False, bottom=False); deck_plate(A, M([(.7, -4.5), (1.95, -6.05), (2.5, -8.35), (2.5, -8.9)][::-1]), A3, .05); [lines_on(A, side([(.75, -4.6), (1.9, -6.1), (2.48, -8.5)], sg), A3, every=1.1) for sg in (1, -1)]; W = Wall(A, q, S1, A3-.05); w = [(1.3, -26.1), (4.1, -21.2), (4.1, -18.8), (2.5, -18.6)]
    for sg in (1, -1): A.prism(side(chamfer(w+[(1.2, -18.6)], .2), sg), S1-.02, 11.2, 'grey', bottom=False); A.tube([(x, 11.2, z) for x, z in side(w, sg)], .04, 5, 'grey'); lines_on(A, side([(1.5, -25.6), (4.0, -21.2), (4.0, -18.9)], sg), 11.2, every=1.2)
    V = Wall(A, w[:3], S1, 11.2); V.door(2.4, 5.0); V.put(3.7, S1+1.5, stow, 1.1, .7, w=1.2); V.fill(27, ('jbox', 'hose', 'pipes'), .3); V.ports(1.4, 1.2); V.plates(1.3)
    W.took += [(W.z(-21.5), 6.4)]; W.door(W.z(-17.4), W.z(-12.2)); W.ladder(W.z(-10.4)); W.put(W.z(-14.8), S1+1.4, louvre, 1.8, 1.2, 7, w=2.0); W.put(W.z(-7.2), S1+2.4, louvre, 1.2, 1.5, 8, w=1.3); W.fill(28, ('stow', 'pipes', 'hose', 'duct', 'jbox', 'spares'), .3, .92); W.ports(1.4, 1.4, .16); W.plates(1.6, laps=(G2+.02,))
    for sg in (1, -1):
        fives(A, *WING[1][:2], -1, sg); raft_stand(A, 7.4, -24.2, sg); floats(A, sg*3.9, S1, -10.6, 0, 1, 1.5, 2.6)
        x, z, v, _ = OE[5]; tub(A, sg*x, S1+.01, z, 1.5, 1.12, *((-pi/2+.2, pi/2+.7) if sg > 0 else (-pi/2-.7, pi/2-.2)), 24, .12); oerlikon_seat(A, sg*x, S1+.01, z); [knee(A, (sg*4.95, z+e), (sg*6.3, z+e*.8), S1-.12, 1.0, .05, False) for e in (-.5, .5)]
        for x, z, r, h in ((4.2, -26.6, .36, .9), (3.6, -28.8, .3, .8), (4.4, -17.6, .34, .85), (3.4, -9.0, .3, .8)): mushroom(A, sg*x, S1, z, r, h)
        ready_box(A, sg*3.6, S1, -25.6, 1.1, .85, .45, sg*.6); stair(A, (sg*6.0, MD(6, -29.4), -28.0), (sg*5.6, S1, -25.6), .6) if 0 else stair(A, (sg*3.4, MD(3.4, -34.4), -34.6), (sg*3.4, S1, -32.1), .66); hosereel(A, sg*4.4, S1, -20.0 if 0 else -18.0, 0, .38, .6) if 0 else None
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((6.95, -14.9, 3.6), (5.0, -23.6, 1.7), (3.4, -32.1, .55))]; rails(A, [(x*.985, z) for x, z in M(d)][:] if 0 else [(x*.985, z) for x, z in d][::1], S1, holes=h, every=1.5, closed=False); rails(A, [(-x*.985, z) for x, z in d], S1, holes=h, every=1.5, closed=False); lines_on(A, [(-2.8, -32.0), (2.8, -32.0)], S1, every=1.2)


D_A = [(1.35, -26.5), (4.25, -21.3), (4.25, -17.4)]


def after_control(out):
    C = P('After_Control'); out.append(C); arc_ = around((3.75, -15.0), 1.95, .55, 2.6, 16); o = D_A+arc_+[(2.75, -12.9), (2.75, -8.6)]; deck_plate(C, M(o), A3, .12); s = D_A+arc_+[(2.75, -12.9)]
    for sg in (1, -1):
        screen(C, side(s, sg), A3-.12, A3+1.12, every=.85); lines_on(C, side([(2.68, -12.8), (2.68, -8.6)], sg), A3, every=1.3); [knee(C, (sg*2.55, z), (sg*x, z), A3-.12, 1.1, .05, True) for z, x in ((-22.4, 3.5), (-20.4, 4.15), (-18.2, 4.15))]; [knee(C, (sg*2.55, -15+e), (sg*(3.75+1.75*math.cos(e*.8)), -15+e*1.1), A3-.12, 1.7, .06) for e in (-.9, .9)]
        C.lathe([(.86, 0), (.86, .03), (0, .03)], sg*3.75, A3, -15.0, 'y', 30, 'grey'); ready_box(C, sg*2.2, A3, -16.6, 1.0, .8, .45, sg*pi/2); lookout(C, sg*3.5, A3, -19.6, sg*pi/2); signal12(C, sg*2.9, A3, -21.6, sg*2.2, 1.25); C.locker(sg*2.35, A3, -20.2, 1.2, .8, .45, sg*pi/2, 'grey'); lookout(C, sg*1.9, A3, -24.0, sg*2.4)
        C.rungs(sg*2.65, S1+.4, A3+.1, -11.4, 'x+' if sg > 0 else 'x-', .42, .33, .11) if 0 else None
    oerlikon_seat(C, 0, A3, -25.3)
    q = [(.85, -23.6), (1.35, -21.4), (1.8, -18.2)]; C.prism(M(q), A3-.02, 15.1, 'grey', top=False, bottom=False); C.prism(M(q), 15.098, 15.1, 'deck', bottom=False); W = Wall(C, q, A3, 15.1); W.door(W.z(-19.4)); W.ports(1.4, 1.2); W.fill(29, ('jbox', 'hose', 'stow'), .3); W.plates(1.3); f = q+[(-x, z) for x, z in reversed(q)]; screen(C, f, 15.05, 16.15, every=.8, closed=True); C.rungs(.9, A3+.3, 16.2, -18.18, 'z+', .42, .33, .11)
    [lookout(C, sg*x, 15.1, z, sg*pi/2) for sg in (1, -1) for x, z in ((1.1, -19.0), (.8, -20.4))]; tube_house(C, -22.0, A3+.02, 16.1, 1.36, rings=(14.4,), door=None, rungs=None, ports_=()); mk37f(C, 0, 16.1, -22.0, 4, 0) if 0 else (C.push(T(0, 16.1, -22.0) @ RY(pi)), mk37f(C, 0, 0, 0, 4, 0), C.pop())
    q = [(1.3, -14.8), (1.3, -10.6)]; house(C, M(q), A3, A4+.9, lip=.05); W = Wall(C, q, A3, A4+.85); W.door(W.z(-13.0)); W.ladder(W.z(-11.2)); W.put(W.z(-12.0), A3+2.7, louvre, 1.0, .8, 5, w=1.1) if 0 else None; W.ports(1.4, 1.2); W.fill(30, ('jbox', 'hose', 'pipes', 'stow'), .3); W.plates(1.4, laps=(15.0,)); [lines_on(C, side([(1.24, -13.5), (1.24, -10.7)], sg), A4+.95, every=1.2) for sg in (1, -1)]
    tube_house(C, -15.0, A3, 18.05, 1.3, rings=(14.6, 16.4, 17.4), door=pi, rungs=pi-.8, ports_=((pi/2+.4, 16.0), (-pi/2-.4, 16.0))); us.mk34(C, 0, 18.05, -15.0, -1)


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------------
ZF, YF, ZM, YM = 11.5, 31.6, -10.0, 30.6; K1 = .09


def masts(out):
    M_ = P('Foremast'); out.append(M_)
    with M_.at(shear(K1, S3)):
        pole_mast(M_, S3, ZF, YF, .34, .2); yard(M_, 27.6, ZF-.3, 5.6); yard_on(M_, 24.6, ZF-.3, 2.4, .06, (.4, .7)); crosstree(M_, YF, ZF, -1.5, 1.9, .95, 2.4)
        for v in (20.6, 23.4): M_.box(.5, .7, .4, 0, v, ZF-.5, .03, 'grey')
    zt = ZF-K1*(YF-S3); us.radar_sk(M_, 0, YF+.08, zt+.6, 4.5); pole_mast(M_, YF+.06, zt-1.0, 37.4, .12, .07, foot=False, rungs=None); radar_sg(M_, 0, 37.4, zt-1.0, 0); yard_on(M_, 35.6, zt-1.15, 1.5, .045, (.4, .7))
    [M_.tube([(q*2.2, S4+.02, ZF+1.4 if 0 else 12.4), (q*.2, 26.4, ZF-K1*(26.4-S3))], .09, 9, 'grey') for q in (1, -1)]
    M_ = P('Mainmast'); out.append(M_)
    with M_.at(shear(K1*.8, A3)): pole_mast(M_, A3, ZM, YM, .32, .18, rungs='z+'); yard(M_, 27.0, ZM-.3, 3.8); crosstree(M_, YM, ZM, -1.2, 1.2, .8, 2.0); M_.box(.5, .7, .4, 0, 22.4, ZM-.5, .03, 'grey')
    zt = ZM-K1*.8*(YM-A3); pole_mast(M_, YM+.06, zt, 35.4, .12, .07, foot=False, rungs=None); radar_sg(M_, 0, 35.4, zt, 0); yard_on(M_, 33.6, zt-.15, 1.4, .045, (.4, .7)); M_.rod((0, 23.6, ZM-K1*.8*10.7), (0, 26.4, ZM-4.4), .06, 7, 'grey')


# ---- her quarterdeck, and what stands about her decks -----------------------------------------------------------------------------------------------------------
def decks_(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, *TT[2], 2.75, 2.95); SH.barbette(F, *TT[3], 2.75)
    for x, z in (OE[2][:2], OE[3][:2]): [oerlikon_seat(F, sg*x, MD(x, z), z) for sg in (1, -1)]
    SH.screens(F, [(6.9, -4.4), (8.6, -4.4), (9.0, -3.6), (9.0, 1.9), (8.6, 2.6), (6.9, 2.6)])
    # her hangar's hatch, its sliding cover on the rails that run forward from it
    z0, z1, zr = -88.1, -75.7, -64.3; w = 2.93
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.36, 'grey', bottom=False); F.tube([(x, MD(0, z)+.36, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(9): z = lerp(z0+.4, z1-.4, i/8); F.beam((-w+.1, MD(0, z)+.39, z), (w-.1, MD(0, z)+.39, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.38, z0+.15), (x, MD(0, z1)+.38, z1-.15), .1, .04, 'grey')
    for sg in (1, -1): F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/14) for i in range(15)]]
    SH.turntable(F, 6.31, -72.6)
    SH.put(F, boxes=((7.6, 4.0, None), (7.8, -20.4, None)), vents=((6.6, -34.6, .4, 1.0), (4.6, -36.4, .32, .9), (4.8, -39.0, .55, 1.2), (5.8, -47.6, .5, 1.15), (7.2, -50.6, .4, 1.0), (6.4, -62.0, .6, .95), (3.9, -66.0, .3, .85), (7.4, 23.0, .1, .1), (7.8, 29.4, .34, .9))[:-2]+((7.6, 30.4, .34, .9), (7.5, -9.6, .36, .95), (7.4, -28.2, .36, .95)),
           hatches=((2.6, -37.6, .95, 1.4), (6.4, -42.6, .95, 1.4), (3.9, -63.0, .95, 1.4), (7.2, 32.4, .95, 1.3)), mid=((-35.4, 1.0, 1.4), (-62.4, 1.0, 1.4)), hoses=((7.0, -36.4), (6.6, -53.4)), reels=((7.4, -45.0), (6.0, -64.6)), geese=((4.6, -59.4), (7.6, -57.0)), rafts=((7.4, -39.8, .03, 2), (6.9, -56.0, .05, 2)), lockers=((4.2, -48.6, 1.4), (5.0, -67.2, 1.2)))
    SH.rails(F, (10.9, 2.7), (-4.5, -11.0), (-18.4, -58.6)); SH.rails(F, (26.8, 23.4)); SH.gear(F, (22.6, -26.6, -42.8, -69.4, -86.2), (-41.8, -74.6 if 0 else -58.8, -84.0), nets=(-52.6, -60.8))
    [F.lathe([(.4, 0), (.4, .1), (.24, .2), (.24, .6), (.42, .7), (.42, .8), (0, .82)], sg*4.4, MD(4.4, -61.0), -61.0, 'y', 20, 'grey') for sg in (1, -1)]; zz = [-88.6, -89.6, -90.4, -91.0, -91.6]; o = [(ME(z)-.12, z) for z in zz]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.7)
    for sg in (1, -1): chock(F, sg*ME(-90.2)*.9, MD(3, -90.2), -90.2, sg*.85, 1.0, .42); [F.box(.9, .7, .6, sg*2.6, MD(2.6, -89.4)+.35, -89.4, .05, 'grey')]
    us.lattice_crane(F, 0, MD(0, -89.4)+.02, -89.4); SH.staffs(F, None, -91.6, hs=5.0)


def rigging(out):
    w = P('Rigging'); out.append(w); zf = ZF-K1*(27.6-S3)-.3; zm = ZM-K1*.8*(27-A3)-.3
    for q in (-1, 1):
        for x0, x1 in ((5.2, 3.5), (3.2, 2.2)): a, b = (q*x0, 27.6, zf), (q*x1, 27.0, zm); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .3, .012, 8, sec=4)
        wire(w, (q*.2, 31.0, ZF-1.6), (q*.4, 8.4, 88.4), 1.4, .012, 14); wire(w, (q*.2, 30.0, ZM-1.2), (q*.3, 7.2, -90.6), 1.4, .012, 14); stay(w, (q*2.6, S3+.05, 12.0), (q*.14, 29.0, ZF-1.4), .014); stay(w, (q*2.6, A3+.05, -11.4), (q*.14, 28.0, ZM-1.0), .014)
        for t in (.45, .6, .75, .9): wire(w, (q*5.6*t, 27.5, zf), (q*(3.4+.9*(t-.6)), S3+1.0, 12.0), 0, .009)
