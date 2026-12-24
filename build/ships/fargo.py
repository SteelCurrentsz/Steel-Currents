"""Steel Currents: Naval Battles. USS Fargo (CL-106) as she ran in May 1946: twelve 6-inch in
four triples, twelve 5-inch in six twins, six quadruple Bofors, one trunked funnel, two
catapults and the crane at her stern.

Her hull, barbettes and quarterdeck are off the Navy's booklet of general plans for the
Miami, built on the same lines (see fargo_lines.py); her upperworks, drawn together and
brought down a deck after the war's lessons, off the photographs of her and her sister
Huntington, from the beam, the quarter, ahead and the air. Positions are frames (Z), feet
of half-breadth, feet over her base line (y). Her searchlights are the game's own
(shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from fargo_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
from usn_cruiser import *
from decks import *
from decks import nose_ as nose

Z, y = L.z, L.y
P.port_seg = 12
CAM = .022
K_ = Deck(L, CAM); MD, ME, at_edge = K_.MD, K_.ME, K_.at_edge
L1, L2, L3, L4, L5 = (y(h) for h in (50.8, 58.3, 66.2, 75.2, 85.4))                 # first and second levels, pilothouse, lookouts' deck, open bridge
A3, A4 = y(66.2), y(74.2)                                                          # aft: the after control level, the light directors' tubs
DF8, DF5, DA8, DA5 = y(95.0), y(69.4), y(85.0), y(67.4)                            # her directors' roller paths
QV = (y(52.4), y(57.2), y(52.4))                                                   # floors of her quads a side


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))


KINDS = {**{k: us.KINDS[k] for k in ('t152c3', 's38t', 'aa4')}, 'aa1': light.KINDS['aa1']}
TT = [(27.0, y(47.0)), (37.0, y(53.1)), (111.4, y(51.3)), (120.5, y(46.4))]
F1, F6 = (47.0, y(51.6)), (99.9, y(51.6))
FS = [(19.6, 52.7, 0), (21.4, 91.9, pi)]
Q_ = [(21.5, 62.5, 1.0), (21.5, 73.5, pi/2), (21.5, 85.0, 2.0)]; QR = 8.7
OE = [(5.3, 5.0, .35), (18.8, 43.4, .9), (25.4, 97.8, 2.0), (25.0, 116.6, 2.2), (13.4, 147.6, 2.7)]
SEATS = [('t152c3', f'Turret_{i+1}', 0, v, Z(f), 0 if i < 2 else pi) for i, (f, v) in enumerate(TT)]+[('s38t', 'Five_1', 0, F1[1], Z(F1[0]), 0), ('s38t', 'Five_6', 0, F6[1], Z(F6[0]), pi)]
low = lambda w, f: MD(w*FT, Z(f))+.34
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(FS): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, low(w, f), Z(f), sg*a))
    for i, ((w, f, a), v) in enumerate(zip(Q_, QV)): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, v+.02, Z(f), sg*a))
    for i, (w, f, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, MD(w*FT, Z(f))+.03, Z(f), sg*a))

SHEET = {'main': ['t152c3'], 'sec': ['s38t'], 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her six quads on their towers, three a side.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Ten single Oerlikons, from her bow to her fantail.'])]}
FIT = dict(seed=106, dense=1.4, bridges=('Bridge', 'After_Control'))
VIEWS = {'bow': ((64, 24, 138), (0, 6, 20), 32), 'quarter': ((-66, 26, -138), (0, 6, -20), 32), 'port': ((244, 14, 0), (0, 9, 0), 44), 'stbd': ((-244, 14, 0), (0, 9, 0), 44), 'top': ((0, 252, 0), (0, 0, .01), 43),
         'bridge': ((28, 24, 52), (0, 13, 14), 34), 'bridgeaft': ((-32, 28, -18), (0, 13, 8), 38), 'fcsl': ((16, 16, 96), (0, 7, 66), 40), 'waist': ((32, 18, -26), (0, 8, -2), 44), 'waist2': ((-32, 18, 22), (0, 8, 2), 44),
         'after': ((26, 22, -58), (0, 10, -24), 38), 'quarterdeck': ((-26, 26, -88), (0, 6, -56), 42), 'stern': ((20, 16, -116), (0, 6, -84), 38), 'under': ((34, -14, -112), (0, -3, -64), 34), 'mast': ((28, 34, 34), (0, 26, 4), 38),
         'bow2': ((16, 4, 114), (0, 4, 84), 34), 'funnels': ((38, 18, 6), (0, 14, -2), 36)}
LAMPS = []                                                                         # where her big searchlights stand: x, y, z, the bearing each looks along


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=30, camber=CAM, paint=lambda z: 'wood' if Z(125.9) < z < Z(22.9) else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); houses(out); bridge(out); foremast(out); funnel_(out); waist(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152c3': 30, 's38t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    a = [(Z(f), y(L.k(f)+1.2)) for f in (113.5, 117.5, 121, 124.6, 128, 130.4)]; prof = [(Z(113.5), y(.0)), (Z(126.6), y(-.02)), (Z(127.4), y(.4)), (Z(128.3), y(2.6)), (Z(129.3), y(5.4)), (Z(130.4), y(7.6))]
    K.side(prof+a[::-1][1:-1], .42, 0, mat='hull', c=.13)
    bilge_keel(K, L, Z(93), Z(55), y=lambda z: y(8.4-1.0*((z-Z(74))/(Z(55)-Z(74)))**2), d=.95)
    K_.screws(K, [(22.0, 101, 11.4, 23.9, 124.0, 7.5, ((122.6, 16.8, 25.6), (112.8, 18.6, 27.4)), 6), (11.6, 117, 9.8, 11.9, 137.1, 6.4, ((135.6, 6.0, 17.0),), 13)])
    rudder(K, [(y(.2), Z(140.3)), (y(7), Z(139.9)), (y(13.0), Z(139.5))], [(y(.2), Z(145.5)), (y(2), Z(145.9)), (y(15.0), Z(145.9))], .72)
    K.lathe([(.48, y(12)), (.48, y(15))], 0, 0, Z(142.0), 'y', 20, 'hull')


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.015) for h in (4, 8, 13, 18, 22, 27, 33, 40, 46, 50.8)], .07, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in [lerp(Z(150.2), Z(-.9), i/76) for i in range(77)]], .05, 6, 'grey')                              # her waterway bar
        for f in (6.4, 40.6, 87.0, 126.6):                                          # rungs up her side
            z = Z(f); v = y(26.5); h1 = y(L.d(f)-1.7)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for f0, f1 in ((97.0, 90.2), (68.6, 62.6)):                                 # booms housed along her sheer
            v = lambda z: y(L.d(L.f(z))-3.2); q_ = [(sg*(L.half(z, v(z))+.17), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .11, 9, 'wood'); [F.cube(.32, .1, .14, q_[k][0]-sg*.1, q_[k][1]-.13, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in (24, 34, 46, 58, 71, 84, 96, 107, 119): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-4.5))+.09), y(h-4.5), z)], .055, 6, 'grey')
        z0, z1, x, v = Z(75.6), Z(70.2), sg*(ME(Z(72.6))+.46), y(42.7); F.stairs((x, v-.05, z0), (x, v+.02, z1), .72); [F.beam((sg*(ME(Z(72.6))-.3), v-.18, z), (x+sg*.38, v-.14, z), .08, .1, 'grey') for z in (z0+.3, (z0+z1)/2, z1-.3)]; F.box(1.0, .07, 1.1, x, v, z1+.62, .02, 'grey')
        # propeller guards on her quarter
        g = [(o, f) for f, o in ((119.4, -.1), (120.6, .55), (122.4, .98), (124.4, 1.05), (126.2, .6), (127.4, -.1))]; v = y(32.0); q_ = [(sg*(L.half(Z(f), v)+o), v, Z(f)) for o, f in g]; F.tube(q_, .1, 8, 'grey')
        F.add([(sg*L.half(Z(f), v+e)-sg*.05, v+e, Z(f)) for e in (.02, -.03) for o, f in g]+[(a, v+e, b) for e in (.02, -.03) for a, _, b in q_], [((i, i+1, 13+i, 12+i) if sg > 0 else (12+i, 13+i, i+1, i)) for i in range(5)]+[((18+i, 19+i, 7+i, 6+i) if sg > 0 else (6+i, 7+i, 19+i, 18+i)) for i in range(5)], 'grey')
        for f in (121.8, 123.8, 125.6): z = Z(f); F.rod((sg*(L.half(z, v+1.2)-.05), v+1.2, z), (sg*(L.half(z, v)+.85), v, z), .05, 6, 'grey')
        F.tube([(sg*(L.half(z, y(L.d(L.f(z))-2.1))+.02), y(L.d(L.f(z))-2.1), z) for z in [lerp(Z(147), Z(4), i/60) for i in range(61)]], .045, 5, 'grey')           # the degaussing cable
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '106', Z(9.2), y(38.6), 1.0); number(N_, L, '106', Z(140.0), y(37.0), .75)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(5.1), y(42.4), 1.0)
    for sg in (1, -1):
        h, w = (sg*1.7, Z(7.0)), (sg*.92, Z(15.9)); n = 14
        F.cable([(lerp(h[0], w[0], i/n), MD(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.1, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.8, MD(0, Z(16.7))+.35, Z(16.5))], .066)
        F.lathe([(.46, 0), (.46, .14), (.31, .24), (.2, .24), (.2, .02), (0, .02)], sg*1.78, MD(1.8, Z(6.6)), Z(6.6), 'y', 22, 'grey')
        for f in (9.8, 12.8): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.38, .28, .8, xx, MD(1, z)+.16, z, .04, 'grey'); F.beam((xx, MD(1, z)+.28, z), (xx, MD(1, z)+.54, z-.32), .07, .07, 'dark'); F.beam((xx, MD(1, z)+.03, z-.4), (xx*.95, MD(1, z)+.03, z-1.7), .11, .05, 'dark')
        for x, z, k in ((sg*.95, Z(16.6), .95), (sg*2.3, Z(16.6), .6)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.82, -.03), (.82, .07), (.66, .12), (.56, .22), (.4, .34), (.36, .68), (.42, .92), (.6, 1.04), (.6, 1.16), (.48, 1.26), (0, 1.28))], x, v, z, 'y', 30, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.39*s*math.cos(a), v+.3*s, z+.39*s*math.sin(a)), (x+.44*s*math.cos(a), v+.9*s, z+.44*s*math.sin(a)), .06, .06, 'grey')
        for x in (.34, 1.1): F.lathe([(.12, 0), (.1, .72), (0, .74)], sg*x, MD(x, Z(18.5)), Z(18.5), 'y', 12, 'grey'); F.handwheel(.25, sg*x, MD(x, Z(18.5))+.84, Z(18.5), ax='y', mat='dark', knob=False)
        # her two big ventilators by the capstans, the light guns' tubs in her eyes and beside No.2
        mushroom(F, sg*5.9*FT, MD(1.8, Z(18.55)), Z(18.55), .74, 1.35)
        for (ww, f, _), r, g in ((OE[0], 1.3, D(96)), (OE[1], 1.45, D(80))):
            x, z = sg*ww*FT, Z(f); v = MD(x, z); oerlikon_seat(F, x, v, z); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); q = ring_of(x, z, r, a0, a0+2*pi-g, 18)
            F.wall(q, lambda a, b: MD(a, b)-.03, lambda a, b: v+1.16, .035); F.tube([(a, v+1.16, b) for a, b in q], .045, 6, 'grey')
            for a, b in q[1::3]: c = Vector((x-a, 0, z-b)).normalized(); F.beam((a+c.x*.07, v, b+c.z*.07), (a+c.x*.07, v+1.1, b+c.z*.07), .04, .08, 'grey')
        ready_box(F, sg*3.6, MD(3.6, Z(43.2)), Z(43.4), 1.2, .85, .5, sg*pi/2)
        paravane(F, sg*(ME(Z(33.4))-1.3), MD(5.8, Z(33.4)), Z(33.4), sg*.06); vent_goose(F, sg*4.2, MD(4.2, Z(21.6)), Z(21.6), .85, .14, pi)
        F.beam((sg*(ME(Z(39.2))-.5), MD(6.6, Z(39.2)), Z(39.2)), (sg*(ME(Z(39.2))-.5), MD(6.6, Z(39.2))+2.7, Z(39.2)), .14, .14, 'grey'); F.rod((sg*(ME(Z(39.2))-.5), MD(6.6, Z(39.2))+.7, Z(39.2)), (sg*(ME(Z(34.6))-.42), MD(6.4, Z(34.6))+1.0, Z(34.6)), .07, 8, 'grey')
    K_.lines(F, 41.6, .6, 1.7); K_.gear(F, (1.0, 7.1, 14.7, 25.8, 34.9, 47.9), (10.8, 19.4, 30.4, 52.0 if False else 45.8), ((24.4, 13.2, .3, .9), (32.4, 16.0, .24, .75), (40.4, 11.8, .5, 1.1)), nets=(23.6, 29.0), rafts=(36.2, 37.6))
    for x, f, w, l in ((0, 7.6, .95, 1.2), (-1.3, 11.6, .8, 1.0), (.4, 19.8, .9, 1.1), (0, 33.0, 1.0, 1.4), (0, 41.6, .95, 1.3)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    a, b = Z(-1.15), MD(0, Z(-1.1)); F.tube([(0, b, a-.3), (0, b+5.4, a+.15)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.4, a+.15, 'y', 10, 'grey'); [F.rod((q*.6, b+.05, a-1.3), (0, b+3.0, a-.03), .03, 5, 'grey') for q in (-1, 1)]
    K_.barbette(F, 27.0, TT[0][1], 9.0*FT); K_.barbette(F, 37.0, TT[1][1], 9.0*FT, 9.5*FT)


# ---- her deckhouses -------------------------------------------------------------------------------------------------
H0 = [(16.6, 72.0), (16.6, 57.4), (9.9, 55.6), (9.9, 47.2)]+nose(9.9, 47.0, 44.4)
MID = [(8.6, 83.4), (8.6, 72.0)]
HA = nose(9.9, 100.0, 103.2)[::-1]+[(9.9, 99.8), (9.9, 83.4)]
D1 = nose(10.9, 100.0, 103.7)[::-1]+[(10.9, 99.8), (10.9, 83.8), (12.4, 82.6), (12.4, 72.6), (17.6, 71.8), (17.6, 57.1), (10.9, 55.3), (10.9, 47.2)]+nose(10.9, 47.0, 44.0)
H1 = [(9.6, 71.2), (9.6, 56.6), (8.7, 55.2), (8.7, 53.7)]+nose(8.7, 53.6, 51.4)
D2 = [(8.6, 97.0), (8.6, 90.0), (10.6, 89.2), (10.6, 82.2), (9.2, 81.4), (9.2, 71.4), (12.8, 70.6), (12.8, 57.6), (10.4, 56.0), (9.3, 55.0), (9.3, 53.7)]+nose(9.3, 53.6, 51.2)
H1A = [(7.2, 96.0), (7.2, 82.8)]
H2 = [(8.2, 70.4), (8.2, 57.4), (8.7, 55.4), (8.7, 53.7)]+nose(8.7, 53.6, 51.4)
D3 = [(9.2, 71.2), (9.2, 67.9), (13.5, 66.6), (13.5, 61.4), (10.9, 59.4), (9.2, 57.2), (9.2, 53.7)]+nose(9.2, 53.6, 51.2)


def houses(out):
    A = P('Deckhouse_Main'); out.append(A)
    K_.block(A, H0, L1-.02); K_.block(A, HA, L1-.02); A.prism(M(MID), lambda x, z: MD(x, z)-.06, L1-.02, 'grey', top=False, bottom=False); [A.tube([(sg*8.62*FT, MD(2.6, Z(f))+.04, Z(f)) for f in (83.4, 72.0)], .05, 5, 'grey') for sg in (1, -1)]
    deck_plate(A, M(D1), L1, .12); q, h, m = O(H0), O(HA), O(MID); v = L1-.95
    ports(A, q[0], q[1], v, (.06, .3, .52, .62, .94), .17); doors(A, q[0], q[1], MD(5, Z(66))+.22, (.17, .43, .78), .74, 1.62); ports(A, q[2], q[3], v, (.12, .5, .9), .16); ports(A, q[1], q[2], v, (.3, .7), .16)
    for i in (4, 6, 8, 10): ports(A, q[i], q[i+1], v, (.5,), .16)
    ports(A, m[0], m[1], v, (.1, .36, .6, .86), .17); doors(A, m[0], m[1], MD(2.6, Z(78))+.22, (.23, .73), .74, 1.62)
    k = len(h); ports(A, h[k-2], h[k-1], v, (.05, .16, .4, .52, .64, .92), .17); doors(A, h[k-2], h[k-1], MD(3, Z(92))+.22, (.27, .78), .74, 1.62); [ports(A, h[i], h[i+1], v, (.5,), .16) for i in (2, 4, 6)]; A.door(0, MD(0, Z(103.2))+.24, Z(103.2)+.01, 'z-', .7, 1.55); A.door(0, MD(0, Z(44.4))+.24, Z(44.4)-.01, 'z+', .7, 1.55)
    [A.door(sg*13.2*FT, MD(4, Z(72))+.22, Z(72.0), 'z-', .7, 1.6) for sg in (1, -1)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f, a, b, d in ((82.0, 8.6, 12.1, .6), (79.4, 8.6, 12.1, .6), (76.4, 8.6, 12.1, .6), (73.6, 8.6, 12.1, .6)): bracket(A, (sg*a*FT, Z(f)), (sg*b*FT, Z(f)), L1-.12, d, .06)
        A.stairs((sg*14.6*FT, MD(4.4, Z(74.6)), Z(75.0)), (sg*14.6*FT, L1, Z(72.4)), .72); A.stairs((sg*7.6*FT, MD(2.4, Z(106.0)), Z(106.3)), (sg*7.6*FT, L1, Z(103.8)), .7) if False else A.rungs(sg*9.9*FT, MD(3, Z(97))+.3, L1+.1, Z(96.6), X, .42, .33, .11); A.rungs(sg*9.9*FT, MD(3, Z(49))+.3, L1+.1, Z(49.4), X, .42, .33, .11)
        raft_rack(A, sg*16.7*FT, MD(5, Z(68.2)), Z(68.0), sg*pi/2, 1.2, 1.4, 2.2); raft_rack(A, sg*8.7*FT, MD(2.6, Z(81.6)), Z(81.4), sg*pi/2, 1.2, 1.4, 2.2) if False else None
        netbasket(A, sg*(9.9*FT+.36), L1-.9, Z(87.0), 2.4, .5, .6) if False else None
        # the low rings her side mounts train on, standing on her deck
        for w, f, _ in FS: x, z = sg*w*FT, Z(f); b = MD(x, z)-.3-low(w, f); A.lathe([(2.3, b), (2.3, -.24), (2.2, -.18), (2.2, 0), (0, 0)], x, low(w, f), z, 'y', 48, 'grey')
        for f, w, r, hh in ((57.0, 22.6, .34, .95), (68.6, 21.4, .4, 1.0), (80.0, 12.4, .4, 1.05), (89.0, 14.6, .34, .95), (95.8, 14.2, .5, 1.2)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, l, hh in ((70.6, 19.6, 1.5, 1.0), (78.6, 11.2, 1.6, 1.1), (88.6, 12.2, 1.3, .95)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z)+hh/2, z, l, hh, .6, pi/2, 'grey')
        hosereel(A, sg*18.4*FT, MD(5.6, Z(66.8)), Z(58.4), sg*pi/2, .42, .7); hosereel(A, sg*12.0*FT, MD(3.6, Z(83.4)), Z(82.4), sg*pi/2, .4, .6)
        ready_box(A, sg*13.6*FT, L1, Z(58.4), 1.4, .95, .6, sg*pi/2); ready_box(A, sg*9.4*FT, L1, Z(98.0), 1.3, .9, .5, sg*pi/2) if False else None
    # the rings under her centreline five-inch
    for f, v_ in (F1, F6): A.lathe([(2.42, -.1), (2.42, v_-L1-.06), (2.3, v_-L1), (0, v_-L1)], 0, L1, Z(f), 'y', 48, 'grey')
    qh = [(sg*w*FT, Z(f), (QR+.2)*FT) for sg in (1, -1) for w, f, _ in Q_]
    rails(A, [(x*.985, z) for x, z in M(D1)], L1, holes=qh+[(sg*14.6*FT, Z(72.3), .9) for sg in (1, -1)]+[(sg*10.9*FT, Z(f), .5) for sg in (1, -1) for f in (96.6, 49.4)], every=1.8)
    B = P('Deckhouse_First'); out.append(B); house(B, M(H1), L1, L2-.02, lip=.03); house(B, M(H1A), L1, L2-.02, lip=.03); deck_plate(B, M(D2), L2, .1); q, h = O(H1), O(H1A); v = L1+1.3
    ports(B, q[0], q[1], v, (.08, .2, .42, .55, .8, .92), .17); doors(B, q[0], q[1], L1+.15, (.31, .68), .7, 1.6); [ports(B, q[i], q[i+1], v, (.5,), .16) for i in (3, 5, 7, 9)]
    ports(B, h[0], h[1], v, (.08, .3, .5, .72, .94), .17); doors(B, h[0], h[1], L1+.15, (.19, .61), .7, 1.6); [B.door(s*1.1, L1+.15, Z(96.0), 'z-', .66, 1.55) for s in (1,)]; B.port(-1.1, v, Z(96.0)-.005, 'z-', .16)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f, a, b in ((69.6, 9.6, 12.5), (66.4, 9.6, 12.5), (63.0, 9.6, 12.5), (59.6, 9.6, 12.5), (88.4, 7.2, 10.3), (85.4, 7.2, 10.3), (82.9, 7.2, 10.3)): bracket(B, (sg*a*FT, Z(f)), (sg*b*FT, Z(f)), L2-.1, .65, .05)
        B.stairs((sg*14.6*FT, L1, Z(66.6)), (sg*14.6*FT, L2, Z(69.0)), .66) if False else B.stairs((sg*11.4*FT, L1, Z(72.9)), (sg*11.4*FT, L2, Z(70.7)), .62); B.rungs(sg*7.2*FT, L1+.3, L2+.1, Z(95.2), X, .42, .33, .11)
        raft_rack(B, sg*9.7*FT, L1, Z(62.4), sg*pi/2, 1.25, 1.4, 2.0); B.box(.45, .9, 1.5, sg*(9.6*FT+.24), L1+.9, Z(57.6), .04, 'grey'); [B.cube(.02, .06, 1.3, sg*(9.6*FT+.48), L1+.6+.15*k, Z(57.6), 'dark') for k in range(5)]
        for f in (75.0, 77.8): pillar(B, sg*8.7*FT, L1, L2-.1, Z(f), .07)
        # the light directors' tubs: out on her fore wing, on a pedestal by the boats
        x, z, r = sg*15.2*FT, Z(57.8), 4.9*FT; g = D(70); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); tub(B, x, L2+.02, z, r, 1.15, a0, a0+2*pi-g, 26, .09); mk51(B, x, L2+.02, z, sg*1.2); B.lathe([(r*.98, -.12), (.62, -1.2), (.5, MD(4.6, z)-L2-.05), (0, MD(4.6, z)-L2-.05)], x, L2, z, 'y', 26, 'grey') if False else B.lathe([(r*.98, -.12), (.6, -.95), (0, -1.0)], x, L2, z, 'y', 26, 'grey'); bracket(B, (sg*9.6*FT, z), (x, z), L2-.1, 1.1, .06)
        x, z, v_ = sg*17.6*FT, Z(79.3), y(60.4); r = 4.7*FT; tub(B, x, v_, z, r, 1.1, a0, a0+2*pi-g, 26, .1); mk51(B, x, v_, z, sg*pi/2); b = MD(x, z)-v_-.05; B.lathe([(r*.98, -.1), (.5, -1.5), (.36, -1.8), (.36, b+.5), (.7, b), (0, b)], x, v_, z, 'y', 26, 'grey'); B.push(T(x, 0, z) @ RY(-sg*pi/2)); B.rungs(0, MD(x, z)+.3, v_, .37, 'z+', .4, .33, .1); B.pop()
        flagbag(B, sg*6.6*FT, L2, Z(72.4), 1.5) if False else None
        lookout(B, sg*11.4*FT, L2, Z(64.6), sg*pi/2); lookout(B, sg*11.4*FT, L2, Z(67.6), sg*pi/2); mushroom(B, sg*7.6*FT, L2, Z(80.6), .3, .8)
    rails(B, [(x*.985, z) for x, z in M(D2)], L2, holes=[(sg*15.2*FT, Z(57.8), 5.0*FT) for sg in (1, -1)]+[(sg*11.4*FT, Z(70.6), .8) for sg in (1, -1)]+[(sg*8.6*FT, Z(95.2), .5) for sg in (1, -1)]+[(0, Z(53.6), 9.6*FT)], every=1.7)


# ---- her bridge -------------------------------------------------------------------------------------------------------
PIL = [(7.9, 69.2), (7.9, 61.4), (5.6, 59.8)]
D4 = [(8.8, 69.8), (8.8, 68.0), (10.8, 67.0), (10.8, 60.8), (8.0, 58.8)]
H4 = [(7.3, 68.8), (7.3, 61.6), (5.0, 60.0)]
OPEN = [(8.6, 69.3), (8.6, 67.2), (11.4, 66.2), (11.4, 61.0), (8.2, 58.7)]


def bridge(out):
    B = P('Bridge'); out.append(B); q = O(H2); house(B, M(H2), L2, L3-.02, lip=.03); deck_plate(B, M(D3), L3, .12); n = len(H2)
    # the armoured drum of her conning station forward, its sight slits under the roof, the anti-aircraft director over it
    ports(B, q[0], q[1], L2+1.35, (.08, .24, .42, .62, .78, .94), .17); doors(B, q[0], q[1], L2+.15, (.33, .7), .7, 1.6)
    for a in [D(18*k) for k in range(-6, 7)]: B.push(T(0, L3-.62, Z(53.6)) @ RY(a)); B.box(.46, .16, .06, 0, 0, 8.7*FT+.01, .015, 'grey'); B.cube(.36, .08, .03, 0, 0, 8.7*FT+.035, 'black'); B.pop()
    tube_house(B, Z(53.6), L3, DF5, 4.6*FT); mk37(B, 0, DF5, Z(53.6)); mk22(B, -1.85, DF5+3.95, Z(53.6)-.1); B.beam((-.95, DF5+3.97, Z(53.6)-.35), (-1.85, DF5+3.97, Z(53.6)-.3), .09, .09, 'grey')
    rails(B, [(x*.985, z) for x, z in M(D3[6:])], L3, holes=[(0, Z(57.2), 9.3*FT)], every=1.4); shields(B, M(D3), L3-.12, L3+1.24, holes=[(0, Z(71.4), 9.4*FT), (0, Z(53.0), 19.4*FT)], every=1.35)
    for sg in (1, -1):
        for f, b in ((66.2, 13.2), (63.8, 13.2), (61.6, 13.2)): bracket(B, (sg*8.2*FT, Z(f)), (sg*b*FT, Z(f)), L3-.12, 1.0, .06)
        pelorus(B, sg*12.2*FT, L3, Z(62.6)); signal12(B, sg*12.0*FT, L3, Z(65.4), sg*pi/2); lookout(B, sg*10.6*FT, L3, Z(64.0), sg*pi/2); s = sg*(13.5*FT+.12); B.box(.24, .3, .55, s, L3+.6, Z(64.0), .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], s+sg*.02, L3+.52, Z(64.0)+.22, 'y', 12, 'glass')
        B.stairs((sg*10.8*FT, L2, Z(68.6)), (sg*10.8*FT, L3, Z(66.2)), .6) if False else B.rungs(sg*8.2*FT, L2+.3, L3+.1, Z(69.6), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        B.push(T(sg*10.6*FT, L3, Z(60.4)) @ RY(sg*.5)); mk51(B, 0, 0, 0, 0); B.pop()
    # her pilothouse: square windows round its face and sides
    p = O(PIL); house(B, M(PIL), L3, L4-.02); v = L3+1.78; w = [(p[2], (-p[2][0], p[2][1]), 5), (p[1], p[2], 3)]
    for a, b, k in w:
        l = math.dist(a, b)
        for i in range(k):
            x, z, t = wallspot(a, b, (i+.5)/k)
            for sg in ((1, -1) if a is p[1] else (1,)): B.push(T(sg*x, v, z) @ RY(sg*t)); B.cube(l/k*.84, .74, .04, 0, 0, .012, 'grey'); B.cube(l/k*.7, .6, .03, 0, 0, .026, 'glass'); B.cube(l/k*.9, .05, .18, 0, .43, .07, 'grey'); B.pop()
    for t in (.72, .82, .92): x, z, a = wallspot(p[0], p[1], t); [(B.push(T(sg*x, v, z) @ RY(sg*a)), B.cube(.74, .74, .04, 0, 0, .012, 'grey'), B.cube(.6, .6, .03, 0, 0, .026, 'glass'), B.cube(.8, .05, .18, 0, .43, .07, 'grey'), B.pop()) for sg in (1, -1)]
    doors(B, p[0], p[1], L3+.15, (.24, .6), .7, 1.66); ports(B, p[0], p[1], v-.3, (.08, .4), .17)
    # the lookouts' deck round her upper house, its low screen
    deck_plate(B, M(D4), L4, .12); shields(B, M(D4), L4-.12, L4+1.3, holes=[(0, Z(70.4), 9.4*FT)], every=1.3); h = O(H4); house(B, M(H4), L4, L5-.02); v = L4+1.5
    ports(B, h[0], h[1], v, (.12, .34, .56, .9), .17); doors(B, h[0], h[1], L4+.15, (.23, .74), .68, 1.62); ports(B, h[1], h[2], v, (.5,), .17); [B.port(s*.8, v, h[2][1]+.005, 'z+', .17) for s in (-1, 0, 1)]
    for sg in (1, -1):
        for f in (66.6, 64.4, 62.2): bracket(B, (sg*7.9*FT, Z(f)), (sg*10.5*FT, Z(f)), L4-.12, .75, .05); bracket(B, (sg*7.3*FT, Z(f)), (sg*11.1*FT, Z(f)), L5-.12, 1.0, .06)
        bracket(B, (sg*4.6*FT, Z(59.9)), (sg*5.4*FT, Z(58.95)), L4-.12, .5); bracket(B, (sg*4.0*FT, Z(60.05)), (sg*5.0*FT, Z(58.9)), L5-.12, .8)
        lookout(B, sg*9.2*FT, L4, Z(62.0), sg*1.2); lookout(B, sg*9.2*FT, L4, Z(64.2), sg*pi/2); signal12(B, sg*9.4*FT, L4, Z(66.2), sg*pi/2); B.rungs(sg*7.9*FT, L3+.3, L4+.1, Z(68.6), 'x+' if sg > 0 else 'x-', .42, .33, .11); B.rungs(sg*7.3*FT, L4+.3, L5+.1, Z(68.0), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # her open bridge at the top of it: its splayed wind screen in panels, the director of her main battery abaft the captain's place
    om = M(OPEN); deck_plate(B, om, L5, .12); shields(B, om, L5-.12, L5+1.26, holes=[(0, Z(69.6), 9.2*FT)], every=1.2)
    c = O(OPEN)[2:]; c = c+[(-x, z) for x, z in c[::-1]]; hood = outset(c, .24); B.wall(hood, L5+.86, L5+1.72, .025); B.tube([(x, L5+1.72, z) for x, z in hood], .032, 5, 'grey'); B.tube([(x, L5+.86, z) for x, z in hood], .025, 5, 'grey')
    for x, z in hood: B.tube([(x, L5+.86, z), (x, L5+1.72, z)], .034, 6, 'grey')
    for a, b, e, g in zip(c, c[1:], hood, hood[1:]):
        k = max(2, round(math.dist(a, b)/.95))
        for i in range(k+1): A_, E = (lerp(a[0], b[0], i/k), lerp(a[1], b[1], i/k)), (lerp(e[0], g[0], i/k), lerp(e[1], g[1], i/k)); B.beam((A_[0], L5+1.2, A_[1]), (E[0], L5+1.24, E[1]), .03, .06, 'grey'); B.beam((E[0], L5+.86, E[1]), (E[0], L5+1.72, E[1]), .04, .05, 'grey')
    tube_house(B, Z(64.4), L5, DF8, 4.05*FT, rings=(L5+1.5,), door=2.6, rungs=-1.9); mk34(B, 0, DF8, Z(64.4)); B.beam((0, DF8-.9, Z(64.4)+4.05*FT), (0, DF8-.9, Z(64.4)+4.05*FT+.9), .1, .1, 'grey') if False else None
    for sg in (1, -1): pelorus(B, sg*8.0*FT, L5, Z(60.8)); lookout(B, sg*9.4*FT, L5, Z(63.0), sg*pi/2); lookout(B, sg*9.4*FT, L5, Z(65.0), sg*2.0); B.locker(sg*7.4*FT, L5+.45, Z(67.8), 1.0, .9, .5, sg*pi/2, 'grey')
    B.box(1.2, 1.0, .5, 0, L5+.5, Z(60.0), .04, 'grey'); [B.box(.46, .42, .24, X, L5+.82, Z(58.7)-.24, .02, 'grey') for X in (-1.3, 0, 1.3)]
    B.lathe([(.22, 0), (.22, .05), (.16, .1), (.15, .95), (.25, 1.05), (.27, 1.2), (.17, 1.38), (0, 1.42)], 0, L5, Z(61.2), 'y', 20, 'grey'); [B.lathe([(0, -.13), (.1, -.09), (.13, 0), (.1, .09), (0, .13)], s*.37, L5+1.12, Z(61.2), 'y', 12, 'dark') for s in (-1, 1)]


# ---- her masts ------------------------------------------------------------------------------------------------------------------
YF, YM = y(125.4), y(122.6); ZF, ZM = Z(70.6), Z(81.7); RF, RM = .02, .075


def foremast(out):
    M_ = P('Foremast'); out.append(M_); at, c, Y = mast(M_, (L3, ZF), YF, RF, .36, .23, 6.0, -1); radar_sk2(M_, 0, Y+.06, c.z+1.05); sg_pole(M_, 0, Y+.06, c.z-1.75, 6.4)
    q = at(y(113)); us.yard_on(M_, q.y, q.z-.2, 3.6, .055, (.4, .7))
    for s, k in ((1, .55), (1, .85), (-1, .55), (-1, .85)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*6.0*k, Y+.08, c.z-.3, 'y', 10, 'dark')
    for s in (-1, 1): q = at(y(104)); M_.beam((0, q.y, q.z), (s*1.5, q.y, q.z), .07, .1, 'grey'); M_.lathe([(.05, -.1), (.05, .3), (.16, .34), (.16, .62), (.05, .66), (0, .66)], s*1.5, q.y, q.z, 'y', 12, 'grey')


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); at, c, Y = mast(M_, (A3, ZM), YM, RM, .36, .21, 4.8, 1); sg_pole(M_, 0, Y+.06, c.z-1.7, 5.2); zz = c.z+1.1
    M_.lathe([(.36, 0), (.36, .1), (.22, .16), (.2, .85), (.32, .9), (.32, 1.1), (0, 1.12)], 0, Y+.06, zz, 'y', 18, 'grey')
    with M_.at(T(0, Y+2.05, zz) @ RX(-.12)):                                        # the height-finder's dish in its yoke
        for q in (-1, 1): M_.tube([(q*.2, -.95, -.1), (q*.62, -.6, -.15), (q*.62, .1, -.12)], .06, 6, 'grey')
        M_.box(.6, .6, .5, 0, 0, -.3, .05, 'grey'); n = 30; R = 1.2
        rows = [[(q*math.cos(2*pi*k/n), q*math.sin(2*pi*k/n), .36*q*q/R+e) for k in range(n)] for q, e in ((.02, 0), (.4, 0), (.8, 0), (R, 0), (R, -.05), (.8, -.05), (.4, -.05), (.02, -.05))]; M_.loft(rows, 'grey', caps=False); M_.ring(R, .025, 0, 0, .36*R, 'z', n, 5, 'grey')
        [M_.rod((.8*math.cos(a), .8*math.sin(a), .2), (0, 0, 1.0), .018, 4, 'grey') for a in (.5, 2.6, 4.7)]; M_.cyl(.09, .14, 0, 0, 1.0, 'z', 12, .01, 'dark')
    q = at(y(100)); M_.box(.5, .1, .5, 0, q.y, q.z-.45, .02, 'grey'); M_.lathe([(.12, 0), (.12, .3), (.2, .32), (.2, .5), (0, .52)], 0, q.y+.05, q.z-.5, 'y', 14, 'dark')


# ---- her funnel ----------------------------------------------------------------------------------------------------------
def funnel_(out):
    """Her one trunked funnel: a long round-ended casing on its foot, the apron round its shoulder, the slanted cap, the pipes up its after end."""
    A = P('Funnel'); out.append(A); lo = [(4.2, 79.9), (7.0, 79.2), (7.0, 72.6), (4.2, 71.9)]; u = O(lo); B0 = y(62.2)
    A.prism(M(lo), L1-.02, B0-.35, 'grey', top=False, bottom=False); intake(A, u[1], u[2], L1+.5, L2-.35, 5, 1); doors(A, u[1], u[2], L2+.12, (.5,), .6, .8) if False else None; [A.tube([(x*1.003, v, z) for x, z in M(lo)], .035, 5, 'grey', closed=True) for v in (L1+.04, L2+.03, B0-.35)]
    hl, hw, n, rk = 3.62, 1.72, 48, .05; O_ = oval(hw, hl, n, .22); z0 = Z(75.8); ysh, ytop = y(93.0), y(98.0); zc = lambda v: z0-rk*(v-B0)
    ring = lambda k, v, e=0.0, d=0.0: [(x*k+math.copysign(d, x) if abs(x) > 1e-6 else 0, v+e*(q/hl), zc(v)+q*(k if d == 0 else 1+d/hl)) for x, q in O_]
    base = M(lo); f0 = [(lerp(-1, 1, 0), 0)]                                         # the shoulder of its foot, from the casing in to the funnel
    A.prism(M(lo), B0-.36, B0-.35, 'grey', bottom=False); A.prism(M([(4.0, 79.7), (6.7, 79.0), (6.7, 72.8), (4.0, 72.1)]), B0-.36, B0-.1, 'grey', bottom=False); A.loft([ring(1.22, B0-.12), ring(1.12, B0+.1), ring(1.02, B0+.5), ring(1, B0+1.0), ring(1, lerp(B0, ysh, .4)), ring(1, lerp(B0, ysh, .7)), ring(1, ysh-.1)], 'grey', caps=False)
    A.loft([ring(1, ysh-.12), ring(1.0, ysh-.1, 0, .3), ring(1.0, ysh, 0, .34), ring(1.0, ysh+.06, 0, .3), ring(.96, ysh+.1)], 'grey', caps=False)             # its apron
    h = ytop-ysh; cap = lambda k, t: [(x*k, ysh+.1+h*t*(.62+.38*(q/hl)), zc(ysh)+q*k-.1*t) for x, q in O_]
    A.loft([cap(.95, 0), cap(.95, .5), cap(.95, .96), cap(.99, .98), cap(.99, 1.0), cap(.92, 1.0), cap(.91, .96), cap(.9, .3)], 'grey', caps=False); A.add(cap(.9, .3), [tuple(range(n))[::-1]], 'black')
    for q in (-.62, -.3, 0, .3, .62): e = cap(.92, .95); i = min(range(n), key=lambda j: abs((e[j][2]-zc(ysh))/(hl*.9)-q)+(0 if e[j][0] > 0 else 9)); a, b, c = e[i]; A.beam((-a, b-.1, c), (a, b-.1, c), .06, .18, 'dark')
    A.beam((0, cap(.92, .9)[0][1]-.2 if False else ysh+h*.62, zc(ysh)-hl*.86), (0, ysh+h*.9, zc(ysh)+hl*.86), .06, .2, 'dark')
    for v in (lerp(B0, ysh, .3), lerp(B0, ysh, .62)): A.tube(ring(1.004, v), .024, 5, 'grey', closed=True)
    r1 = ring(1.0, ysh+.06, 0, .28); lines_on(A, [(x, z) for x, _, z in r1]+[(r1[0][0], r1[0][2])], ysh+.06, h=.85, wires=2, every=1.3)
    for sg in (1, -1):                                                              # rungs up its sides, pipes at its after end
        A.rungs(sg*hw*1.002, B0+1.1, ysh-.1, zc(y(80))+.9, 'x+' if sg > 0 else 'x-', .42, .34, .11)
        lamp_pan(A, sg*10.6*FT, y(78.4), Z(74.3), 1.4, hw*.94, LAMPS)
    for x, r, t in ((.5, .15, 1.6), (-.55, .13, 1.2), (0, .1, .7)):
        q = [(x, v, zc(v)-hl*(1-abs(x/hw)**2.4)**.5-r-.02) for v in (B0+.6, lerp(B0, ysh, .5), ysh-.3)]; A.tube([(x, B0+.3, q[0][2]+.3)]+q+[(x, ysh+.2, q[-1][2]-.38), (x, ysh+t*.7, q[-1][2]-.4), (x, ysh+t, q[-1][2]-.6)], r, 10, 'grey'); [A.cube(.1, .06, r+.2, x, v, q[1][2]+(q[1][1]-v)*rk+r*.5, 'grey') for v in (lerp(B0, ysh, .3), lerp(B0, ysh, .75))]
    for sg in (1, -1):                                                              # steam pipes up its shoulders, clipped to it; the draught marks of its stays
        for t, r in ((.62, .085), (.8, .065)): i = min(range(n), key=lambda j: abs(O_[j][1]/hl-t)+(0 if O_[j][0]*sg > 0 else 9)); q = [(O_[i][0]*(1+(r+.02)/hw), v, zc(v)+O_[i][1]) for v in (B0+.9, lerp(B0, ysh, .5), ysh-.4)]; A.tube([(q[0][0]*1.05, B0+.45, q[0][2])]+q, r, 8, 'grey'); [A.cube(.1, .05, r*2+.1, *q[1][:1], v, zc(v)+O_[i][1], 'grey') for v in (lerp(B0, ysh, .28), lerp(B0, ysh, .52), lerp(B0, ysh, .78))]
        A.tube([(x*1.03, v, z) for x, v, z in ring(1, ysh-1.0)][::1] if sg > 0 else [(0, ysh-1.0, 0), (0, ysh-1.0, .01)], .016, 5, 'rail', closed=sg > 0) if sg > 0 else None
    # the siren's shelf on its fore end, the little radar platform on its post before the cap
    v = lerp(B0, ysh, .8); Q = zc(v)+hl; A.box(.9, .06, .55, 0, v, Q+.26, .015, 'grey'); A.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], .2, v+.03, Q+.3, 'y', 14, 'brass'); A.lathe([(.07, 0), (.07, .45), (.1, .46), (.1, .7), (0, .72)], -.2, v+.03, Q+.3, 'y', 12, 'brass')
    Q = zc(ysh)+hl+.32; A.tube([(0, ysh-1.6, Q-.3), (0, ysh-.4, Q+.35), (0, ysh+1.7, Q+.35)], .1, 10, 'grey'); o = ring_of(0, Q+.35, .75, n=20); deck_plate(A, o, ysh+1.72, .06, 'dark'); rails(A, [(x*.95, Q+.35+(z-Q-.35)*.95) for x, z in o], ysh+1.72, h=.8, every=1.1); A.lathe([(.14, 0), (.14, .5), (.3, .56), (.3, .9), (.12, 1.0), (.12, 1.3), (0, 1.32)], 0, ysh+1.72, Q+.35, 'y', 16, 'grey')


# ---- her waist -----------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        for (w, f, _), v in zip(Q_, QV): K_.quad_tower(A, sg, w, f, v, QR*FT, (-pi/2, D(36)))
        # short bridges from the tubs in to her decks
        for f, a, b, v in ((62.5, 17.4, 13.8 if False else 12.6, None),): pass
        z = Z(73.5); v = QV[1]; d = [(sg*8.6*FT, z-.45), (sg*13.2*FT, z-.45), (sg*13.2*FT, z+.45), (sg*8.6*FT, z+.45)]; deck_plate(A, d, v, .07); [lines_on(A, [(sg*9.4*FT, z+e), (sg*12.9*FT, z+e)], v, every=1.1) for e in (-.42, .42)]
        K_.davit_boat(A, sg, 78.95, sg < 0)
        x, z = sg*OE[2][0]*FT, Z(OE[2][1]); v = MD(x, z); oerlikon_seat(A, x, v, z); g = D(80); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); ring_tub(A, x, z, 1.45, a0, g); ready_box(A, sg*19.0*FT, MD(5.8, Z(98.4)), Z(98.4), 1.2, .85, .5, sg*pi/2)
        hatch(A, sg*13.4*FT, MD(4.1, Z(94.2)), Z(100.6), .95, 1.4); hatch(A, sg*20.2*FT, MD(6.2, Z(80.4)), Z(66.8), .95, 1.4)
    F = P('Lifelines'); out.append(F)
    for a, b in ((69.6, 41.9), (82.6 if False else 75.9, 75.4), (110.0, 82.4), (120.0, 110.6)): K_.lines(F, a, b, 1.7)
    K_.gear(F, (58.0, 82.8, 96.4, 107.4, 118.4), (55.6, 95.6, 122.6), ())


def ring_tub(F, x, z, r, a0, g):
    """A light gun's screen standing on her deck."""
    v = MD(x, z); q = ring_of(x, z, r, a0, a0+2*pi-g, 18); F.wall(q, lambda a, b: MD(a, b)-.03, lambda a, b: v+1.16, .035); F.tube([(a, v+1.16, b) for a, b in q], .045, 6, 'grey')
    for a, b in q[1::3]: c = Vector((x-a, 0, z-b)).normalized(); F.beam((a+c.x*.07, v, b+c.z*.07), (a+c.x*.07, v+1.1, b+c.z*.07), .04, .08, 'grey')


# ---- her after superstructure -----------------------------------------------------------------------------------------------------------
HB = [(6.4, 90.4), (6.4, 81.2)]
DB = [(7.6, 91.0), (9.8, 90.2), (9.8, 83.4), (7.8, 82.6), (7.8, 79.9)]


def after(out):
    B = P('After_Control'); out.append(B); q = O(HB); house(B, M(HB), L2, A3-.02, lip=.03); ports(B, q[0], q[1], L2+1.35, (.08, .3, .5, .7, .92), .17); doors(B, q[0], q[1], L2+.15, (.19, .6), .7, 1.6); B.door(0, L2+.15, Z(81.2), 'z+', .7, 1.6); [B.port(s*1.1, L2+1.35, Z(90.4)-.005, 'z-', .16) for s in (-1, 1)]
    o = M(DB); deck_plate(B, o, A3, .12); shields(B, o, A3-.12, A3+1.2, holes=[(0, Z(79.6), 8.2*FT)], every=1.35)
    for sg in (1, -1):
        for f in (89.4, 87.0, 84.4): bracket(B, (sg*6.4*FT, Z(f)), (sg*9.6*FT, Z(f)), A3-.12, .7, .05)
        B.rungs(sg*6.4*FT, L2+.3, A3+.1, Z(82.0), 'x+' if sg > 0 else 'x-', .42, .33, .11); lookout(B, sg*8.2*FT, A3, Z(89.2), sg*2.2); signal12(B, sg*8.6*FT, A3, Z(84.2), sg*pi/2); pelorus(B, sg*8.4*FT, A3, Z(87.4))
    # her main battery's after director on its tall tube, a light director's tub out on either side of it
    z = Z(86.8); tube_house(B, z, A3, DA8, 4.05*FT, rings=(A3+1.6, A3+3.4), door=pi-.6, rungs=pi+.7, ports_=((pi/2, A3+1.5), (-pi/2, A3+1.5), (pi, A3+4.2))); mk34(B, 0, DA8, z, -1)
    for sg in (1, -1):
        x, zt, R = sg*9.4*FT, Z(84.2), 4.2*FT; tub(B, x, A4, zt, R, 1.12, n=24, floor=.1); mk51(B, x, A4, zt, sg*pi/2); B.prism([(sg*2.6*FT, z-.5), (x-sg*.7, zt-.9), (x-sg*.7, zt+.6), (sg*2.8*FT, z+.8)], A4-.08, A4-.012, 'grey'); [B.rod((x+sg*.4, A4-.1, zt+e), (sg*7.4*FT, A3+1.0, zt+e*.8), .05, 6, 'grey') for e in (-.6, .6)]
    # the after anti-aircraft director low behind it
    z = Z(94.0); tube_house(B, z, L2, DA5, 4.6*FT, rings=(L2+1.3,), door=pi, rungs=pi-.9); mk37(B, 0, DA5, z); mk22(B, 1.85, DA5+3.95, z-.1); B.beam((.95, DA5+3.97, z-.35), (1.85, DA5+3.97, z-.3), .09, .09, 'grey')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, 111.4, TT[2][1], 9.0*FT, 9.5*FT); K_.barbette(F, 120.5, TT[3][1], 9.0*FT)
    # the hangar's hatch, its sliding cover on the rails that run forward from it
    z0, z1, zr = Z(147.1), Z(136.9), Z(127.6); w = 9.6*FT
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.36, 'grey', bottom=False); F.tube([(x, MD(0, z)+.36, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(9): z = lerp(z0+.4, z1-.4, i/8); F.beam((-w+.1, MD(0, z)+.39, z), (w-.1, MD(0, z)+.39, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.38, z0+.15), (x, MD(0, z1)+.38, z1-.15), .1, .04, 'grey')
    for sg in (1, -1):
        F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/14) for i in range(15)]]
        x, z = sg*20.7*FT, Z(134.4); v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)
        x, z = sg*OE[3][0]*FT, Z(OE[3][1]); oerlikon_seat(F, x, MD(x, z), z); g = D(70); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); ring_tub(F, x, z, 1.45, a0, g); x, z = sg*OE[4][0]*FT, Z(OE[4][1]); oerlikon_seat(F, x, MD(x, z), z); ring_tub(F, x, z, 1.4, a0, g)
        ready_box(F, sg*19.4*FT, MD(5.9, Z(116.6)), Z(116.6), 1.2, .85, .5, sg*pi/2); F.box(1.1, .8, 1.3, sg*13.2*FT, MD(4.0, Z(127.4))+.4, Z(127.4), .06, 'grey') if False else None
        for f, ww, r, hh in ((108.4, 11.0, .34, .95), (116.0, 12.0, .55, 1.2), (126.6, 20.6, .62, .95), (131.0, 12.6, .3, .9), (125.0, 7.4, .3, .9)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*6.6*FT, MD(2, Z(106.4)), Z(106.4), .95, 1.4); hatch(F, sg*12.6*FT, MD(3.8, Z(113.4)), Z(113.4), .95, 1.4); vent_goose(F, sg*15.0*FT, MD(4.5, Z(123.6)), Z(123.6), .9, .14, 0); hosereel(F, sg*14.6*FT, MD(4.4, Z(108.6)), Z(108.6), .5*sg, .42, .7)
        F.lathe([(.4, 0), (.4, .1), (.24, .2), (.24, .6), (.42, .7), (.42, .8), (0, .82)], sg*4.4, MD(4.4, Z(126.4)), Z(126.4), 'y', 20, 'grey')
        for x, f in ((sg*2.7, 148.9),): F.cyl(.3, 1.5, x, MD(2.7, Z(f))+.42, Z(f), 'z', 16, .06, 'grey'); [F.box(.8, .14, .14, x, MD(2.7, Z(f))+.07, Z(f)+e, .02, 'grey') for e in (-.5, .5)]
    K_.lines(F, 127.4, 120.6, 1.7); K_.gear(F, (130.6, 143.0), (128.8, 144.7), (), nets=(104.8, 119.0), rafts=(102.6, 104.0 if False else 113.4))
    o = [(ME(Z(f))-.12, Z(f)) for f in (145.6, 146.8, 148.0, 149.0, 149.8, 150.4, 150.85)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.7)
    for s in (1, -1): chock(F, s*ME(Z(149.6))*.9, MD(3, Z(149.4)), Z(149.4), s*.85, 1.0, .42)
    lattice_crane(F, 0, MD(0, Z(148.9))+.02, Z(148.9)); hatch(F, 0, MD(0, Z(125.6)), Z(125.6), 1.0, 1.4)
    F.tube([(.0, MD(0, Z(150.7)), Z(150.7)), (0, MD(0, Z(150.7))+5.2, Z(150.7)-1.0)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .08), (0, .12)], 0, MD(0, Z(150.7))+5.2, Z(150.7)-1.0, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); yf, ym = YF+.06, YM+.06; zf, zm = ZF-RF*(yf-L3)-.3, ZM-RM*(ym-A3)-.3
    for q in (-1, 1):
        for x0, x1 in ((4.8, 3.8), (2.6, 2.1)):
            A, B = Vector((q*x0, yf, zf)), Vector((q*x1, ym, zm)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.35*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.35*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, y(118), zf+.6), (q*2.5, L3+.05, Z(71.0)), .016, 4, 'rail'); w.rod((q*.14, y(114), zm+.6), (q*2.2, A3+.05, Z(80.2)), .016, 4, 'rail'); w.rod((q*.14, y(114), zm+.6), (q*2.9, A3+1.2, Z(89.8)), .016, 4, 'rail')
        for t in (.45, .55, .65, .75): w.rod((q*6.0*t, yf-.1, zf), (q*(3.0+2.0*(t-.45)), L2+.9, Z(71.2)), .008, 3, 'rail')
