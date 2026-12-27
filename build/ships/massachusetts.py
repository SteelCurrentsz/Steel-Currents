"""Steel Currents: Naval Battles. USS Massachusetts (BB-59) as she fought in the Pacific in 1945: nine
16-inch/45 in three triples, twenty 5-inch in ten twins stepped on two levels, twelve quadruple Bofors and
fifty-two Oerlikons; one tall slab of a tower with her single funnel built into its back, the drum of
her conning tower standing up through her bridge, two catapults and the crane at her stern.

How her levels, her decks and her guns lie is off photographs of her and her sisters of 1943 to 1945 and
pictures of detailed models of her from every side. Positions are metres from the middle of her length
(z, her bow ahead), from her centreline (x, port) and over her waterline (y). Her big searchlights and her
catapults' girders are the game's own (shared/lampSeats.js, client/js/render/seaplaneFits.js)."""
from usn_walls import *
from hullform import number
from massachusetts_lines import L, STATIONS, STERN, f_
from parts import anchor, bilge_keel, rudder
import usn_fine as uf

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME; F_ = lambda *z: tuple(f_(q) for q in z)
S1, S2, S3, S4, S5 = 8.95, 11.3, 13.9, 15.6, 18.1                                     # her superstructure deck and the second; the flag deck; her navigating bridge; the deck over it, where her high quads stand
A3, G1, G2, TT = 14.1, 24.8, 33.0, 36.9                                              # the light guns' platform abaft her funnel; the tower's two galleries, its top
T1, T2, T3 = (49.97, 7.5), (29.86, 10.1), (-48.79, 7.6)
KINDS = {k: uf.KINDS[k] for k in ('t406m6', 't406m6q', 's38f', 'bof4', 'oer1')}
M = mirror

UPP = [(9.05, 3.51, 0), (9.4, -10.77, .12), (9.39, -22.46, pi)]; LOW = [(13.42, -3.38, .1), (13.4, -16.7, pi)]         # her five-inch on her second deck, on her superstructure deck: x, z, what they look at
QD = [(11.7, 11.29, S1, .7), (5.2, 4.15, S5+.1, 1.1), (3.17, -32.15, S2, 2.4), (12.4, -30.22, None, 1.9), (4.8, -99.34, None, 2.8)]
QR = 2.72
OE = [(1.4, 98.6, None, .2), (2.7, 95.94, None, .4), (5.3, 80.32, None, .8), (5.75, 77.83, None, .9), (6.05, 73.66, None, 1.0), (9.18, 34.07, None, 1.1), (10.88, 31.0, None, 1.15), (12.02, 27.45, None, 1.2),
      (3.75, 12.5, S5, 1.0), (13.3, 6.9, S1, 1.3), (6.2, -4.9, S3, 1.4), (14.75, -9.8, S1, 1.5), (4.5, -12.7, S5, 1.8), (3.2, -14.7, A3, 1.6), (3.2, -17.9, A3, 1.7), (3.2, -21.1, A3, 1.8),
      (3.9, -27.45, 13.6, 2.2), (8.3, -27.4, S1, 1.9), (1.95, -27.6, 15.7, 2.6), (6.0, -26.9, S2, 2.0), (8.62, -35.18, None, 2.1), (7.45, -37.2, None, 2.3), (10.44, -65.57, None, 1.6), (10.4, -68.55, None, 1.7), (10.3, -71.53, None, 1.8), (1.83, -75.47, 8.8, 2.6)]
at = lambda x, z, v: MD(x, z) if v is None else v
SEATS = [('t406m6q' if i else 't406m6', f'Turret_{i+1}', 0, v, z, pi if i == 2 else 0) for i, (z, v) in enumerate((T1, T2, T3))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(UPP): SEATS.append(('s38f', f'Five_{s}{i+1}', sg*x, S2+RING, z, sg*a if a < 3 else a))
    for i, (x, z, a) in enumerate(LOW): SEATS.append(('s38f', f'Five_{s}{i+4}', sg*x, S1+RING, z, sg*a if a < 3 else a))
    for i, (x, z, v, a) in enumerate(QD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, at(x, z, v)+PED+.05+(.06 if v is None else 0), z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.03, z, sg*a))
SEATS += [('bof4', 'Bofors_T2', 0, T2[1]+2.99+.34+PED+.04, T2[0]-6.55, 0), ('bof4', 'Bofors_T3', 0, T3[1]+2.99+.34+PED+.04, T3[0]+6.55, pi)]

SHEET = {'main': ['t406m6', 't406m6q'], 'sec': ['s38f'], 'names': ['No.1', 'No.2', 'No.3'], 'on': {'Bofors_T2': 'No.2', 'Bofors_T3': 'No.3'}, 'aa': [
    ('bof4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her twelve quads: five a side from her bridge to her stern, one on No.2\'s roof and one on No.3\'s, which go round with them.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Fifty-two single Oerlikons.'])]}
FIT = dict(seed=59, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Conning_Tower', 'Tower', 'After_Control'))
VIEWS = {'bow': ((76, 30, 160), (0, 8, 24), 32), 'quarter': ((-80, 32, -160), (0, 8, -22), 32), 'port': ((280, 18, 0), (0, 13, 0), 44), 'stbd': ((-280, 18, 0), (0, 13, 0), 44), 'top': ((0, 290, 0), (0, 0, .01), 43),
         'bridge': ((38, 32, 62), (0, 18, 8), 38), 'bridgeaft': ((-42, 38, -44), (0, 18, -8), 40), 'fcsl': ((26, 22, 112), (0, 7, 72), 42), 'waist': ((48, 24, -30), (0, 11, -10), 42), 'waist2': ((-46, 24, 24), (0, 12, 0), 44),
         'after': ((34, 30, -74), (0, 13, -32), 40), 'quarterdeck': ((-34, 26, -122), (0, 6, -76), 44), 'stern': ((26, 16, -142), (0, 4, -98), 40), 'under': ((44, -16, -134), (0, -4, -80), 36), 'mast': ((34, 46, 36), (0, 32, -4), 40),
         'nav': ((20, 24, 42), (0, 17.5, 12), 34), 'flag': ((30, 19, 10), (0, 16, 1), 44), 'tower': ((24, 34, 26), (0, 29, -2), 36), 'hood': ((-20, 36, -34), (0, 22, -10), 36), 'house': ((40, 13, 10), (6, 10, 2), 40), 'house2': ((36, 14, -36), (6, 10, -24), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=CAM, across=12, paint=lambda z: 'deck' if z > 88 else 'wood'); H.crease = 34; out.append(H)
    underwater(out); sides(out); forecastle(out); house1(out); house2(out); bridge(out); nav_bridge(out); conning(out); high_deck(out); tower_(out); funnel(out); after(out); masts(out); guns_about(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406m6': 30, 't406m6q': 30, 's38f': 30})


# ---- below her waterline ------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); xs = table([(-81.6, 8.5), (-78, 8.4), (-70, 8.2), (-58, 8.3), (-46, 9.0)])
    foot = table([(-81.6, -4.6), (-80.6, -6.3), (-79.2, -7.9), (-77.4, -8.75), (-75, BASE_), (-46, BASE_)]); up = lambda z: L.y(L.k(f_(z)))+1.6
    wt = table([(-81.6, .22), (-78, .7), (-72, 1.5), (-62, 2.5), (-52, 2.6), (-46, 2.2)]); wb = table([(-81.6, .1), (-76, .34), (-68, .8), (-58, 1.5), (-46, 1.7)])
    zz = [-46, -49, -52, -56, -60, -64, -68, -71, -73.5, -75.5, -77.4, -78.8, -80, -81, -81.6]
    # her two big skegs, a big screw at the end of each
    for sg in (1, -1):
        skeg(K, L, xs, [(z, foot(z), up(z), wb(z), wt(z)) for z in zz], sg)
        x = sg*8.6; K.lathe([(.42, 0), (.6, 1.2), (.62, 3.0), (.5, 3.9), (.36, 4.2), (0, 4.25)], x, -6.2, -78.0, '-z', 26, 'hull')
        # her inner shafts, bossed out of her bottom and held in a V of two arms, her twin rudders behind them
        a, b = Vector((sg*3.35, -4.9, -58.0)), Vector((sg*2.79, -6.17, -80.9)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .26, 16, 'hull'); K.tube([tuple(c(-58)+Vector((0, .5, 0))), tuple(c(-60.6)), tuple(c(-63.4)), tuple(c(-64.4))], .48, 18, 'hull')
        for z in (-78.6, -70.4):
            q = c(z); K.tube([tuple(q-u*.95), tuple(q-u*.75), tuple(q+u*.75), tuple(q+u*.95)], .47, 18, 'hull')
            for X in (1.5, 4.6): e = Vector((sg*X, L.y(L.k(f_(z+.2)))+.2, z+.2)); foil(K, q, e, 1.05, .16)
        rudder(K, [(-8.55, -84.5), (-5, -84.1), (-1.6, -83.9)], [(-8.55, -87.6), (-5, -88.5), (-1.4, -89.2)], .84, x=sg*2.79); K.lathe([(.5, -1.9), (.5, .2)], sg*2.79, 0, -85.6, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 34, y=lambda z: -7.35, d=.95)


BASE_ = -9.02


# ---- on her side ------------------------------------------------------------------------------------------------
def on_side(F, sg, z, v, fn):
    """Something set flat on her plating."""
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.12)-L.half(z, v-.12)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .24))): fn()


def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, v, L.z(L.stem((v+9.02)/FT))+.02) for v in (-8.4, -7, -5, -3, -1, 1, 3, 5, 6.4, 7.8, 9.0)], .085, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(-102.4, 103.0, i/120) for i in range(121)]], .06, 6, 'grey')
        # the girders that stand in the recess of her side between the shelf over her armour and the edge of her deck
        for i in range(19):
            z = 44-5.35*i; w0, w1 = L.half(z, 5.08), L.half(z, 6.5); b = L.half(z, 4.9)
            if b-w0 > .22: F.add([(sg*x, v, z+e) for e in (.035, -.035) for x, v in ((w0-.02, 5.04), (b-.05, 5.0), (w1+.0, 6.35), (w1-.1, 6.5))], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2)] if sg < 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (2, 6, 5, 1)], 'grey')
        for v, z0, z1 in ((5.02, -40, 48),): F.tube([(sg*(L.half(z, 4.92)-.02), 4.98, z) for z in [lerp(z0, z1, i/50) for i in range(51)]], .035, 5, 'grey')
        for z in range(56, 98, 4): on_side(F, sg, z+.6, L.sheer(z)-1.7, lambda: F.port(0, 0, .004, 0, .16))
        for z in range(-98, -56, 5): on_side(F, sg, z+.6, L.sheer(z)-1.75, lambda: F.port(0, 0, .004, 0, .16))
        for z in (92, 40.5, 0, -52, -90):
            v = 1.4; h1 = L.sheer(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-94, 96, 11): h = L.sheer(z); F.tube([(sg*(L.half(z, h-.5)-.05), h-.5, z), (sg*(L.half(z, h-.5)+.1), h-.56, z), (sg*(L.half(z, h-1.35)+.09), h-1.35, z)], .06, 6, 'grey')
        for z0, z1 in ((-73, -64), (52, 62)): v = lambda z: L.sheer(z)-.85; q_ = [(sg*(L.half(z, v(z))+.2), v(z), z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.4, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
        # the seams of the plates over her armour, her degaussing cable along her side
        F.tube([(sg*(L.half(z, 4.35)+.012), 4.35, z) for z in [lerp(-96, 98, i/130) for i in range(131)]], 1, mat='grey', sq=(.17, .05))
    for k in range(15): v = 1.6+.36*k; z = L.z(L.stern((v+9.02)/FT)); F.tube([(-.2, v, z+.03), (-.2, v, z-.13), (.2, v, z-.13), (.2, v, z+.03)], .017, 4, 'rail')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '59', 87.0, 5.4, 1.15, lift=.03); number(N_, L, '59', -91.0, 4.6, .95)


# ---- her forecastle ---------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 94.0, 6.9, 1.2)
    for sg in (1, -1):
        h, w = (sg*1.25, 91.4), (sg*1.45, 75.6); n = 22
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.46, MD(0, 74.4)+.5, 74.5)], .082)
        F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], MD(1, 91.6), 91.6, 'y', 22, 'grey')
        for z in (86.6, 82.0, 78.4): x = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, x, MD(1, z)+.18, z, .04, 'grey'); F.beam((x, MD(1, z)+.3, z), (x, MD(1, z)+.62, z-.38), .08, .08, 'dark'); F.handwheel(.16, x+sg*.34, MD(1, z)+.36, z, ax='x', mat='dark', knob=False)
        for x, z, k in ((sg*1.55, 73.9, 1.2), (sg*3.4, 71.6, .7)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        n = 30; q_ = [(lerp(h[0], w[0], t), lerp(h[1]+.6, w[1]-1.2, t)) for t in [i/n for i in range(n+1)]]; F.add([(x+e, MD(x+e, z)+.016, z) for x, z in q_ for e in (-.72, .72)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'dark'); [F.tube([(x+e, MD(x+e, z)+.016, z) for x, z in q_], .025, 4, 'grey') for e in (-.72, .72)]
        for x, z, *_ in OE[:8]: oerlikon_seat(F, sg*x, MD(x, z), z)
        # the screens of her bow guns, of the three pairs abreast her capstans and of the six abreast No.2
        low_screen(F, side([(4.1, 94.4), (4.35, 95.6), (3.5, 98.0), (2.7, 99.8), (1.5, 100.9)], sg), MD); low_screen(F, side([(5.5, 71.6), (7.35, 71.9), (7.45, 74.6), (7.1, 78.0), (6.75, 81.0), (5.9, 82.0), (4.2, 82.2)], sg), MD)
        low_screen(F, side([(12.0, 25.2), (13.6, 25.5), (13.7, 27.6), (12.6, 31.4), (10.7, 35.0), (9.6, 35.9), (7.7, 36.0)], sg), MD)
        for x, z, a in ((3.4, 93.3, 0), (4.6, 73.4, sg*pi/2), (4.6, 77.4, sg*pi/2), (9.4, 28.9, sg*1.0), (8.2, 32.2, sg*1.0)): ready_box(F, sg*x, MD(x, z), z, 1.2, .85, .5, a)
        paravane(F, sg*6.4, MD(6.4, 61.6)+.5, 61.6, pi); F.push(T(sg*7.2, MD(7.2, 64.4), 64.4) @ RY(sg*.3)); wire_reel(F, 0, 0, 0); F.pop(); wire_reel(F, sg*8.7, MD(8.7, 57.4), 57.4, sg*.2)
        for z, x, r, hh in ((88.6, 3.2, .36, .9), (84.0, 3.4, .4, 1.0), (69.4, 6.2, .5, 1.15), (62.0, 3.0, .4, 1.0), (58.4, 6.6, .45, 1.1), (43.0, 9.2, .5, 1.15), (39.0, 8.4, .45, 1.1), (37.2, 11.4, .4, 1.0)): mushroom(F, sg*x, MD(x, z), z, r, hh)
        hatch(F, sg*4.9, MD(4.9, 66.4), 66.4, 1.0, 1.4); hatch(F, sg*9.6, MD(9.6, 46.6), 46.6, 1.0, 1.4); hosereel(F, sg*7.9, MD(7.9, 53.6), 53.6, sg*pi/2, .44, .7); hosereel(F, sg*13.6, MD(13.6, 23.6), 23.6, sg*pi/2, .5, .8); vent_goose(F, sg*5.2, MD(5.2, 87.4), 87.4, 1.0, .13, 0); vent_goose(F, sg*10.6, MD(10.6, 40.2), 40.2, 1.0, .14, sg*1)
        F.push(T(sg*11.2, MD(11.2, 43.4), 43.4) @ RY(-sg*.22)); raft_flat(F, 0, .25, 0, 1.7, 3.2, .21); raft_flat(F, 0, .68, 0, 1.7, 3.2, .21); F.pop()
    q = [(8.4*math.cos(t), 64.8+4.4*math.sin(t)**.85) for t in [pi*i/22 for i in range(23)]]; low_screen(F, q, lambda a, b: MD(a, b), .95, 1.2, .7)
    for x, z, w, l in ((0, 100.2, .9, 1.0), (0, 95.2, .95, 1.2), (0, 80.0, .95, 1.2), (-2.8, 67.0, 1.0, 1.4), (0, 60.0, 1.0, 1.4), (0, 39.0, 1.0, 1.4)): hatch(F, x, MD(x, z), z, w, l)
    K_.lines(F, *F_(26, -19), 1.8); K_.lines(F, *F_(70, 37), 1.8); K_.lines(F, *F_(92.6, 83), 1.6); K_.gear(F, F_(96.8, 82.6, 66.8, 50.0, 20.0), F_(89.0, 69.2, 54.8), (), nets=F_(60.6, 46.4), rafts=())
    b = MD(0, 102.4); F.tube([(0, b, 102.6), (0, b+6.0, 102.9)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+6.0, 102.9, 'y', 10, 'grey'); [F.rod((s_*.9, b, 101.0), (0, b+2.6, 102.7), .04, 6, 'grey') for s_ in (1, -1)]
    [K_.barbette(F, f_(z), v, 5.67) for z, v in (T1, T2)]
    for sg in (1, -1): F.push(T(0, 0, T2[0]) @ RY(sg*1.25)); F.rungs(0, MD(0, 30)+.3, T2[1]-.3, 5.68, 'z+', .42, .33, .11); F.pop(); F.push(T(0, 0, T2[0]) @ RY(sg*.8)); [(F.push(T(x, 8.0, 5.67)), pipes(F, 1.5, 2), F.pop()) for x in (0, 1.2)]; F.pop()


# ---- her superstructure deck ------------------------------------------------------------------------------------------------
H1 = chamfer([(2.6, -38.2), (15.0, -18.7), (15.0, 17.1), (7.9, 29.6), (5.0, 32.6)], .9)
D1 = lobes([(2.7, -38.35), (15.12, -18.75), (15.12, 17.15), (8.0, 29.75), (5.1, 32.7)], [(14.75, -9.8, 1.25), (13.4, -16.7, 2.62), (13.42, -3.38, 2.62)][:0]+[(13.4, -16.7, 2.62), (14.75, -9.8, 1.2), (13.42, -3.38, 2.62)])


def house1(out):
    A = P('Deckhouse_Main'); out.append(A); A.prism(M(H1), lambda x, z: MD(x, z)-.06, S1-.02, 'grey', top=False, bottom=False); deck_plate(A, M(D1), S1, .1)
    W = Wall(A, H1, 6.65, S1-.1); W.door(W.z(-31.0), W.z(-21.4), W.z(-13.2), W.z(4.4), W.z(14.2), W.z(24.6), w=.78, h=1.66)
    for z in (-24.6, 1.2, 20.4): W.ladder(W.z(z))
    for z, k in ((12.0, 0), (-7.0, 1), (18.6, 0)):                                         # the spare barrels racked along her side, and the bent pipes under them
        W.put(W.z(z), 7.95, spares, 3.3, 4, .06, w=3.5); [(W.p.push(T(sg*15.0, 7.25, z) @ RY(sg*pi/2)), [steam(W.p, [(-1.7, .28*j, .13), (1.1, .28*j, .13), (1.75, .28*j+.6, .13)], .06, .5, 1.6, sec=7, flange=False) for j in (0, 1)], W.p.pop()) for sg in (1, -1)]
    W.put(W.z(-34.0), 7.85, louvre, 1.9, 1.25, 7, w=2.2); W.put(W.z(-27.6), 7.85, louvre, 1.5, 1.25, 7, w=1.8); W.fill(591, ('stow', 'hose', 'pipes', 'jbox', 'duct', 'buoy', 'pipes3', 'float'), .5, .8); W.ports(1.4, 2.6); W.plates(2.6)
    for sg in (1, -1):
        for x, z, _ in LOW: ring_(A, sg*x, S1, z); [knee(A, (sg*15.0, z+e), (sg*(15.75 if abs(e) < 1 else 15.35), z+e), S1-.1, .7, .05, False) for e in (-1.4, 0, 1.4)]
        x, z = 14.75, -9.8; oerlikon_seat(A, sg*x, S1, z); screen(A, side([(x+1.15*math.sin(t), z-1.15*math.cos(t)) for t in [lerp(-.5, pi+.5, i/16) for i in range(17)]], sg), S1-.1, S1+1.15, every=.8); [knee(A, (sg*15.0, z+e), (sg*15.8, z+e), S1-.1, .9, .05, False) for e in (-.5, .5)]
        for x, z, *_ in (OE[9], OE[17]): oerlikon_seat(A, sg*x, S1, z)
        # the quad abreast her bridge in its round pit, the gun outside it in the same screen
        x, z, v, _ = QD[0]; quad_pit(A, sg*x, z, v+.0, QR, (-pi/2, D(38)), n=9); low_screen(A, side([(13.0, 4.6), (14.4, 4.7), (14.9, 5.8), (14.9, 7.6), (14.2, 8.6), (13.6, 8.9)], sg), S1); ready_box(A, sg*12.1, S1, 6.4, 1.2, .85, .5, sg*pi/2)
        low_screen(A, side([(5.4, -34.3), (8.8, -28.9), (9.95, -27.4), (9.9, -26.4), (9.2, -25.7)], sg), S1); ready_box(A, sg*7.75, S1, -26.0, 1.2, .85, .5, sg*pi/2)
        for z0, z1, x in ((-26.4, -23.8, 13.0), (20.6, 23.2, 11.4)): pass
        stair(A, (sg*12.0, MD(12, 25.6), 25.9), (sg*12.0, S1, 23.0), .74) if 0 else None; stair(A, (sg*10.2, MD(10, -28.8), -29.6), (sg*10.9, S1, -26.6), .7)
        for z, x, r, hh in ((15.6, 13.7, .45, 1.1), (18.4, 9.0, .5, 1.15), (-13.6, 13.9, .4, .95), (0.6, 12.9, .4, .95), (-23.4, 10.7, .42, 1.0)): mushroom(A, sg*x, S1, z, r, hh)
        hatch(A, sg*8.4, S1, 21.6, 1.0, 1.4); hatch(A, sg*12.6, S1, -21.4, 1.0, 1.4); wire_reel(A, sg*13.6, S1, 1.6, 0); hosereel(A, sg*8.9, S1, 14.9, sg*pi/2, .44, .7); paravane(A, sg*12.6, S1+.42, 15.0, 0); A.locker(sg*6.4, S1, 24.4, 1.5, .95, .6, sg*1.0, 'grey')
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((13.4, -16.7, 3.2), (13.42, -3.38, 3.2), (14.75, -9.8, 1.3), (11.7, 11.29, 3.2), (13.3, 6.9, 2.2), (8.3, -27.4, 2.2), (10.9, -26.6, 1.0))]+[(0, T2[0], 6.6)]; rails(A, [(x*.99, z*.998) for x, z in M(D1)], S1, holes=h, every=1.8)


# ---- the house on it, and her second deck ---------------------------------------------------------------------------------------------
def scoop(c, r, x, n=9):
    """The cut a wall at `x` takes round a mounting at c, aft to forward."""
    A = math.acos((x-c[0])/-r); return [(c[0]-r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(-A, A, i/n) for i in range(n+1)]]


BLK = lambda a, b, x=10.9: chamfer([(7.1, a), (x, a), (x, b), (7.1, b)], .3)[0:]
NOSE = lambda w, z0, z1, n=12: [(w*math.cos(t), z0+(z1-z0)*math.sin(t)) for t in [pi/2*i/n for i in range(n)]]+[(0, z1)]
H2 = [(2.2, -38.3), (2.9, -37.5), (7.1, -29.5)]+BLK(-24.9, -20.2)+BLK(-13.0, -8.0)+BLK(.6, 5.4)+[(7.1, 11.5), (4.9, 15.6)]+NOSE(3.55, 16.2, 19.45)
D2 = lobes([(2.4, -38.6), (3.1, -37.7), (7.3, -29.75), (7.3, 7.6)], [(9.39, -22.46, 2.72), (9.4, -10.77, 2.72), (9.05, 3.51, 2.72)])+[(6.9, 7.8), (6.9, 10)]


def house2(out):
    A = P('Deckhouse_Upper'); out.append(A); A.prism(M(H2), S1-.02, S2-.02, 'grey', top=False, bottom=False); deck_plate(A, M(D2), S2, .1)
    i0 = H2.index((7.1, -29.5)); W = Wall(A, H2[i0-1:i0+1], S1, S2-.08); W.door(.62); W.put(2.0, S1+1.5, spares, 2.4, 3, w=2.6); W.fill(593, ('stow', 'pipes', 'hose', 'jbox'), .4); W.ports(1.45, 1.8); W.plates(2.0)
    a = [p_ for p_ in H2 if p_[1] <= 11.5][i0:]; W = Wall(A, a, S1, S2-.08); k = Line(a); zz = lambda x, z: min(range(401), key=lambda j: math.dist(k.at(k.L*j/400), (x, z)))*k.L/400
    for x, z in ((7.1, -27.2), (7.1, -16.6), (7.1, -4.6), (7.1, -1.6), (7.1, 9.6)): W.door(zz(x, z), w=.72)
    for x, z in ((10.9, -22.5), (10.9, -10.5), (10.9, 3.0)): W.put(zz(x, z), S1+1.12, hung_float, 1.5, 3.0, w=3.3)
    for x, z in ((10.9, -24.3), (10.9, -8.6), (10.9, 1.2)): W.ladder(zz(x, z))
    for x, z in ((9.0, -24.9), (9.0, -13.0), (9.0, .6)): W.put(zz(x, z), S1+1.2, louvre, 1.5, 1.2, 7, w=1.8)
    W.fill(597, ('stow', 'pipes', 'duct', 'hose', 'jbox', 'spares', 'loop'), .35, .9); W.ports(1.45, 1.9); W.plates(2.1)
    f = H2[H2.index((4.9, 15.6)):]; W = Wall(A, f, S1, S3); W.plates(1.6, foot=False)
    for sg in (1, -1):
        for x, z, _ in UPP: ring_(A, sg*x, S2, z); [knee(A, (sg*10.9, z+e), (sg*(11.95 if abs(e) < 1 else 11.4), z+e), S2-.1, .8, .05, False) for e in (-1.5, 0, 1.5)]
        x, z = 7.1, -29.5
        x, z, v, _ = QD[2]; quad_pit(A, sg*x, z, v, QR+.12, (-.9, D(36)), base=S2-.02, n=8)
        x, z = OE[19][:2]; oerlikon_seat(A, sg*x, S2, z); low_screen(A, side([(4.9, -29.3), (6.4, -29.1), (7.2, -28.2), (7.25, -26.3), (6.7, -25.6)], sg), S2); ready_box(A, sg*4.6, S2, -25.9, 1.1, .85, .5, 0)
        stair(A, (sg*8.4, S1, -18.9), (sg*8.0, S2, -16.4), .7); stair(A, (sg*8.5, S1, -6.6), (sg*8.1, S2, -4.0), .7); stair(A, (sg*9.6, S1, 10.0), (sg*8.0, S1+2.4, 8.2), .6) if 0 else None
        for z, x, r, hh in ((-17.2, 5.4, .45, 1.1), (-19.4, 6.2, .36, .9), (-15.4, 6.6, .36, .9), (-34.9, 1.2, .3, .8)): mushroom(A, sg*x, S2, z, r, hh)
        A.push(T(sg*4.6, S2, -11.2) @ RY(sg*pi/2)); [(A.push(T(x, .55, 0)), stow(A, 1.5, .95, .5), A.pop()) for x in (-1.0, .8)]; A.pop(); wire_reel(A, sg*6.0, S2, -13.6, .3*sg); hatch(A, sg*5.0, S2, -23.0, 1.0, 1.4)
        five_drill(A, sg*5.2, S2, -20.6) if sg > 0 else launch_(A, sg*5.2, S2, -19.6)
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((9.39, -22.46, 2.9), (9.4, -10.77, 2.9), (9.05, 3.51, 2.9), (3.17, -32.15, 3.0), (6.0, -26.9, 3.0), (8.0, -16.2, .8), (8.1, -3.8, .8))]+[(0, 9, 3.0), (0, -38, 2.6)]; rails(A, [(x*.985, z) for x, z in M(D2)], S2, holes=h, every=1.7)
    # her after heavy anti-aircraft director, on its own column at the after end of the house
    tube_house(A, -36.2, S2, 13.95, 1.5, rings=(S2+1.5,), door=.0, rungs=1.4); mk37f(A, 0, 13.95, -36.2, 12, -1)


def launch_(p, x, y, z): chocks(p, x, y, z, 6.0, 1.9, .8, 0, .35); open_boat(p, x, y+.35, z, 6.0, 1.9, .8, 0, cover=True, inside=False, oars=False)


# ---- her bridge: the block under it, the flag deck -------------------------------------------------------------------------------------------
B3 = [(2.9, -7.4), (7.1, -7.4)]+scoop((9.05, 3.51), 3.62, 7.1)+[(7.1, 11.5), (4.9, 15.6)]+NOSE(3.55, 16.2, 19.45)
D3 = [(2.9, -7.55), (7.25, -7.55)]+scoop((9.05, 3.51), 3.5, 7.25)+[(7.25, 11.55), (5.0, 15.75)]+NOSE(3.6, 16.2, 19.5)


def bridge(out):
    B = P('Bridge'); out.append(B); B.prism(M(B3), S2-.02, S3-.02, 'grey', top=False, bottom=False); deck_plate(B, M(D3), S3, .1)
    W = Wall(B, B3[1:-13], S2, S3-.08); W.door(W.z(-5.6), W.z(8.6), w=.72); W.ladder(W.z(-1.6)); W.put(W.z(-3.6), S2+1.15, hung_float, 1.4, 2.4, w=2.6); W.fill(601, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'lamp'), .3, .9); W.ports(1.45, 1.8); W.plates(1.9)
    B.push(T(0, 0, -7.4) @ RY(pi)); [(B.push(T(x, S2+.15, 0)), B.door(0, 0, 0, 'z+', .72, 1.6), B.pop()) for x in (-5.6, 5.6)]; [(B.push(T(x, S2+1.3, 0)), loop_duct(B, 1.5, 1.5), B.pop()) for x in (-4.0, 4.0)]; B.pop()
    # the shelf plates round the head of the drum
    for sg in (1, -1):
        g = [q for q in D3[1:] if q[1] < 15.9]; g = [g[0], (7.25, -3.55)]+g[1:]; s = [q for q in g if q[1] > -3.6]; screen(B, side(s, sg), S3-.1, S3+1.1, every=1.0)
        # the light gun's round pit at its after corner
        x, z, v, _ = OE[10]; oerlikon_seat(B, sg*x, S3, z); deck_plate(B, ring_of(sg*x, z, 1.5, n=30), S3+.004, .1); t = [lerp(-.35, pi-.0, i/16) for i in range(17)]; screen(B, side([(x+1.48*math.sin(q), z-1.48*math.cos(q)) for q in t], sg), S3-.1, S3+1.15, every=.8)
        signal12(B, sg*6.4, S3, 8.4, sg*pi/2, 1.25); signal12(B, sg*6.5, S3, -.4, sg*pi/2, 1.25) if 0 else None; flagbag(B, sg*4.9, S3, -2.2, 1.9); flagbag(B, sg*4.9, S3, 8.0, 1.7); B.locker(sg*4.2, S3, -6.6, 1.5, .95, .55, pi, 'grey'); pelorus(B, sg*6.3, S3, 10.2)
        # the round pit let into her side under the wing of her bridge
        pit(B, sg*6.75, 14.0, 12.6, sg*.9, 1.06, 1.15, .75); knee(B, (sg*5.2, 12.6), (sg*6.2, 12.6), 13.9, .9, .06, False)
        for z in (-6.8, -2.0): knee(B, (sg*7.1, z), (sg*7.6, z), S3-.1, .5, .05, False)
        stair(B, (sg*5.6, S2, -8.6), (sg*4.6, S3, -7.0), .62) if 0 else None
    rails(B, [(x*.97, z+.1) for x, z in ((-7.1, -7.5), (-3.0, -7.5))], S3, closed=False, every=1.4); rails(B, [(x*.97, z+.1) for x, z in ((3.0, -7.5), (7.1, -7.5))], S3, closed=False, every=1.4)
    # the house on it, about the trunk to her tower and the back of the conning tower
    q = [(2.75, -7.5), (2.75, 8.6), (5.3, 9.3), (5.3, 13.2), (4.2, 15.4), (3.3, 16.3)]; B.prism(M(q), S3-.02, S4-.02, 'grey', top=False, bottom=False); W = Wall(B, q, S3, S4-.06); W.door(W.z(-5.0), W.z(2.2), W.z(11.3), w=.7, h=1.42); W.fill(603, ('stow', 'hose', 'jbox', 'lamp'), .3, .8); W.ports(1.1, 1.7, .16); W.plates(1.9, foot=False)
    # the gallery along her trunk, with its rail
    for sg in (1, -1):
        g = side([(2.7, -5.6), (3.75, -5.6), (3.75, 8.0), (2.7, 8.0)], sg); deck_plate(B, g, S4, .08); lines_on(B, side([(3.7, -5.5), (3.7, 7.9)], sg), S4, every=1.5); [knee(B, (sg*2.75, z), (sg*3.7, z), S4-.08, .7, .05, False) for z in (-5, -2, 1, 4, 7)]; stair(B, (sg*4.6, S3, 1.0), (sg*4.05, S4, -1.2), .6)


# ---- her navigating bridge: the pilothouse hung out ahead of the conning tower ----------------------------------------------------------------------
WG = [(6.35+1.32*math.sin(t), 13.0-1.32*math.cos(t)) for t in [lerp(-.35, pi*.86, i/14) for i in range(15)]]                                    # her bridge wing's round end, port side aft to forward
D4 = [(5.45, 9.0), (5.45, 11.6)]+WG+[(5.0, 15.6), (4.5, 16.4), (4.15, 18.3), (1.75, 21.05)]
PH = [(3.0, 16.5), (4.45, 16.45), (4.12, 18.25), (1.72, 20.98)]                             # the pilothouse's port wall


def nav_bridge(out):
    B = P('Navigating_Bridge'); out.append(B); deck_plate(B, M([(2.7, 9.0)]+D4), S4, .12); s = D4[1:-3]
    f = PH[1:]; full = f+[(-x, z) for x, z in reversed(f)]; ln = Line(full)
    # its walls up to the windows, the windows, the head over them, its roof sloped down to its front
    B.wall([(3.0, 16.5)]+full+[(-3.0, 16.5)], S4-.12, 16.62, .06); h = .94; framed(B, ln, 16.66, h, .78, mull=.1, visor=.24, wipe=2); B.wall([(3.0, 16.5)]+full+[(-3.0, 16.5)], 16.66+h+.02, lambda x, z: 17.98+.34*max(0, min(1, (20.9-z)/3.6)), .06); [B.wall(q, 16.6, 17.7, .06) for q in ([(3.0, 16.5), (4.45, 16.45)], [(-4.45, 16.45), (-3.0, 16.5)])]
    r = [(x*1.045, z+.12) for x, z in full]; back = [(-3.0, 16.4), (3.0, 16.4)]; hy = lambda x, z: 18.02+.34*max(0, min(1, (20.9-z)/3.6)); B.prism(r+back, lambda x, z: hy(x, z)-.05, hy, 'grey'); B.tube([(x, hy(x, z)-.02, z) for x, z in r], .045, 6, 'grey')
    B.cube(.05, 1.0, .05, 0, 17.1, 21.0, 'grey'); B.prism([(x*.93, z-.25) for x, z in PH[1:]]+[(-x*.93, z-.25) for x, z in reversed(PH[1:])], S4+.02, S4+.04, 'dark', bottom=False)
    for t in (.12, .3, .5, .7, .88):                                                       # shuttered ports low in its front
        with B.at(ln.frame(ln.L*t, S4+.42, .03)): lid(B, .5, .34, .05, ((1, 0),), -1)
    for q in (-1, 1): B.tube(bend([(q*4.3, S4+.2, 17.6), (q*4.42, 16.4, 17.5), (q*4.42, 17.9, 17.3)], .2, 3), .03, 5, 'grey'); whip9(B, q*3.6, hy(3.6, 18.6)+.05, 18.6, 6.6); B.lathe([(.05, 0), (.05, .24), (.12, .28), (.12, .46), (0, .5)], q*1.3, hy(1.3, 20.3), 20.3, 'y', 12, 'grey')
    for sg in (1, -1):
        screen(B, side(s, sg), S4-.12, S4+1.24, every=.85, deflect=False); q = side(D4[1:-3], sg)
        [knee(B, (sg*4.0, z), (sg*x, z), S4-.12, d, .06, x > 5) for z, x, d in ((9.6, 5.4, .9), (11.2, 5.4, .9), (13.0, 7.2, 1.2), (14.4, 5.9, 1.0))]; x, z = 1.0, 18.6
        for a, d, n_ in ((1.2, 19.0, 0), (2.4, 18.2, 0), (3.3, 17.0, 0)): knee(B, (sg*a, d), (sg*a*1.28, d+1.5-a*.2), S4-.12, .9, .06, False)
        pelorus(B, sg*6.4, S4, 13.4); lookout(B, sg*6.5, S4, 12.2, sg*pi/2); signal12(B, sg*4.9, S4, 10.4, sg*pi/2, 1.25); lookout(B, sg*4.7, S4, 14.9, sg*.7); voice(B, sg*5.5, S4, 14.5); B.locker(sg*3.4, S4, 14.9, 1.2, .8, .4, sg*pi/2, 'grey'); lines_on(B, side([(2.8, 9.1), (5.3, 9.1)], sg), S4, every=1.2)


def voice(p, x, y, z): [p.tube([(x+.13*k, y, z), (x+.13*k, y+1.05, z), (x+.13*k, y+1.2, z+.13)], .03, 6, 'brass') or p.lathe([(.03, 0), (.075, .12)], x+.13*k, y+1.2, z+.13, 'z', 8, 'brass') for k in (0, 1)]


# ---- the armoured conning tower through it -------------------------------------------------------------------------------------------------------------
CZ = 16.55


def conning(out):
    C = P('Conning_Tower'); out.append(C); lv = [(S3-.1, 2.95, 2.85), (S5, 2.95, 2.85), (20.05, 2.95, 2.85), (20.42, 2.88, 2.78), (20.46, 2.7, 2.6), (20.47, 2.0, 1.9)]; oval_tower(C, CZ, lv, [(18.05, 2.95, 2.85)], 20.46, .92, 56, ()); armour_dress(C, CZ, [(S5-.1, 2.95, 2.85), (19.0, 2.95, 2.85), (20.05, 2.95, 2.85), (20.42, 2.88, 2.78), (20.46, 2.7, 2.6)], (S5+.3,), .92, (40, 86, 132, 178), (112,))
    # the pilothouse of it on its roof, the hatches, the periscopes' hoods, a rail
    C.lathe([(1.0, 0), (1.0, .4), (.92, .48), (0, .5)], 0, 20.46, CZ-.6, 'y', 30, 'grey'); [(C.push(T(x, 20.47, z) @ RX(-pi/2)), lid(C, .7, .7, .09, ((1, .15), (1, -.15)), -1), C.pop()) for x, z in ((1.6, CZ-.5), (-1.6, CZ-.5), (0, CZ+1.9))]
    a = [(2.6*math.cos(t), 20.46, CZ+2.5*math.sin(t)) for t in [lerp(pi*.92, pi*2.08, i/16) for i in range(17)]]; C.rail(a, .85, 2, 1.1)


# ---- the high deck: her quads, her side directors, the walk back round her funnel -------------------------------------------------------------------------------
QC = QD[1][:2]; DX, DZ = 5.75, -7.0
D5 = [(2.9, -15.0), (4.6, -14.9), (5.75, -13.9), (5.95, -12.4), (5.95, -11.0)]+[(6.05+1.12*math.sin(t), -9.9-1.12*math.cos(t)) for t in [lerp(.15, pi-.15, i/9) for i in range(10)]]+[(7.35, -8.4), (7.35, -5.6)]+[(6.05+1.12*math.sin(t), -4.1-1.12*math.cos(t)) for t in [lerp(.15, pi-.15, i/9) for i in range(10)]]+[(5.6, -2.6), (5.2, -1.2), (4.95, 1.4)]
D5F = [(4.6, 6.6), (4.9, 8.4), (4.9, 13.3), (3.9, 14.8), (2.9, 15.4)]


def high_deck(out):
    A = P('High_Deck'); out.append(A)
    for sg in (1, -1):
        g = side(D5+[(2.6, 1.4)], sg); deck_plate(A, g, S5, .1); g = side([(2.4, 1.3), (5.0, 1.3)]+D5F+[(0.0, 15.4), (0.0, 8.0), (2.4, 7.0)], sg); deck_plate(A, g, S5, .1)
        # the quad's round tub, standing out on three posts from the flag deck
        x, z, v, _ = QD[1]; quad_pit(A, sg*x, z, v, 2.92, (-pi/2-.3, D(44)), n=9, knees=(.6, 1.1, 1.6, 2.1, 2.6)); [pillar(A, sg*X, S3+1.1 if X > 6 else S3, v-.12, Z_, .085) for X, Z_ in ((7.05, 1.4), (7.05, 6.4), (5.2, 6.9), (5.2, 1.6))]; [A.tube([(sg*7.05, v_, 1.4), (sg*7.05, v_, 6.4)], .03, 5, 'grey') for v_ in (S3+1.95, S3+2.8)]
        # the splinter screen of the walk abreast her funnel, the sights' pits either side of the director
        s = D5[1:-1]; screen(A, side(s, sg), S5-.1, S5+1.16, every=.95)
        for z in (-9.9, -4.1): mk51(A, sg*6.05, S5+.02, z, sg*pi/2); A.lathe([(.4, -1.3), (.62, -.7), (1.06, -.1)], sg*6.05, S5, z, 'y', 24, 'grey')
        x, z, *_ = OE[12]; oerlikon_seat(A, sg*x, S5, z); ready_box(A, sg*3.6, S5, -11.0, 1.1, .85, .5, sg*pi/2); x, z, *_ = OE[8]; oerlikon_seat(A, sg*x, S5, z); screen(A, side(D5F[1:], sg), S5-.1, S5+1.16, every=.9); ready_box(A, sg*3.5, S5, 9.6, 1.1, .85, .5, sg*pi/2)
        # curved beams from her trunk out to its edge
        for z in (-13.4, -11.9, -1.6): A.push(T(sg*2.72, S5-.1, z) @ RY(sg*pi/2)); A.side([(0, 0), (3.0, 0), (3.0, -.16)]+[(3.0-3.0*math.sin(t), -.16-2.0*(1-math.cos(t))) for t in [pi/2*i/8 for i in range(1, 9)]], .07, 0, mat='grey'); A.pop()
        # her side director on its column: a post from her second deck, the box at its head, the tube
        x, z = sg*DX, DZ; A.lathe([(.95, 0), (.95, .1), (.62, .3), (.62, 4.7), (1.25, 5.9), (1.25, 6.7)], x, S2, z, 'y', 32, 'grey'); [(A.push(T(x, S2+5.0, z) @ RY(a)), web(A, [(.6, 0), (.6, 1.6), (1.6, 1.7), (1.6, 1.5)], .06), A.pop()) for a in (0, pi/2, pi, 3*pi/2)]
        A.beam((sg*2.7, S5-.5, z), (sg*7.2, S5-.5, z), .7, .8, 'grey'); [knee(A, (sg*2.72, z+e), (sg*5.0, z+e), S5-.9, 1.6, .06, True) for e in (-.36, .36)]
        tube_house(A, z, S5, 20.9, 1.42, rings=(S5+.5, S5+1.9), door=sg*-2.2, rungs=sg*.9, x=x); mk37f(A, x, 20.9, z, 12, sg); w = 8; [(A.push(T(x, S5+1.35, z) @ RY(sg*pi/2+a)), A.port(0, 0, 1.42, 'z+', .14), A.pop()) for a in (-.8, .8)]
        # the walk over by her tower's foot, rails and ladders
        lines_on(A, side([(2.7, 1.9), (2.7, 6.6)], sg), S5, every=1.4) if 0 else None; stair(A, (sg*3.9, S4, -2.6), (sg*3.9, S5, -.2), .6)
        signal12(A, sg*4.3, S5, 14.1, sg*1.0, 1.25)
    # her forward heavy anti-aircraft director
    A.prism(M([(1.9, 8.4), (2.3, 9.4), (2.3, 11.8), (1.8, 12.8)]), S5, 19.3, 'grey', bottom=False); tube_house(A, 10.6, 19.2, 21.1, 1.45, rings=(20.0,), door=None, rungs=2.2, ports_=((.9, 20.3), (-.9, 20.3))); [(A.push(T(sg*2.31, S5+.12, 10.6) @ RY(sg*pi/2)), A.door(0, 0, 0, 'z+', .6, 1.05), A.pop()) for sg in (1, -1)]; mk37f(A, 0, 21.1, 10.6, 12, 1)


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------
def tower_(out):
    B = P('Tower'); out.append(B)
    def ring(v, w, zf, za, c=.62, sw=0.0):
        """Her outline at a level: a flat face with its corners cut off, straight sides, the after end rounded."""
        n = 10; half = [(w*math.sin(pi/2*i/n), za+(zf-za)*.34*(1-math.cos(pi/2*i/n))) for i in range(n+1)]+[(w, zf-c*1.5), (w-c, zf)]; return [(x, v, z) for x, z in mirror(half)]
    lev = [(S3, 2.5, 5.6, -5.4), (S5, 2.45, 5.4, -5.2), (21.15, 2.42, 5.3, -5.1)]; B.loft([ring(*q) for q in lev], 'grey', caps=False); B.prism([(x, z) for x, _, z in ring(*lev[-1])], 21.14, 21.15, 'deck', bottom=False)
    A_ = [(21.1, 2.2, 2.9, -5.1), (24.7, 2.14, 2.85, -4.9), (26.6, 2.1, 2.82, -4.7), (28.2, 2.05, 2.8, -4.3), (29.6, 2.0, 2.8, -3.7), (31, 1.95, 2.8, -2.8), (32.4, 1.88, 2.8, -1.8), (33.6, 1.84, 2.8, -1.2), (35, 1.82, 2.78, -.95), (TT, 1.8, 2.76, -.9)]; R = [ring(*q) for q in A_]; B.loft(R, 'grey', caps=False); B.prism([(x, z) for x, _, z in R[-1]], TT-.01, TT, 'deck', bottom=False); f = [table([(q[0], q[k]) for q in A_]) for k in (1, 2, 3)]
    for v in (21.2, 23.0, 26.6, 28.4, 30.0, 31.6, 34.8, 36.3): o = ring(v, f[0](v), f[1](v), f[2](v)); B.tube([(x*1.004, y_, z*1.002) for x, y_, z in o], .022, 4, 'grey', closed=True)
    for sg in (1, -1):                                                             # the butts of its plates, its ladders, pipes, scuttles, boxes
        for z in (1.4, -.4, -2.2):
            for v0, v1 in ((21.3, 24.6), (26.6, 32.8), (34.6, 36.7)):
                if z > f[2](v1)+1: B.push(T(sg*0, 0, z)); B.beam((sg*(f[0](v0)+.006), v0, 0), (sg*(f[0](v1)+.006), v1, 0), .012, .12, 'grey'); [(B.push(T(sg*(f[0](lerp(v0, v1, k/6))+.012), lerp(v0, v1, k/6), e) @ RY(sg*pi/2)), stud(B, 0, 0, 0), B.pop()) for k in range(1, 6) for e in (-.035, .035)]; B.pop()
        cage(B, T(sg*2.02, 0, -.9) @ RY(sg*pi/2), 21.4, 24.7, hoops=False); cage(B, T(sg*2.0, 0, -1.5) @ RY(sg*pi/2), 26.6, 32.7); cage(B, T(sg*1.83, 0, -.2) @ RY(sg*pi/2), 34.4, 37.6, hoops=False)
        for v, zz in ((22.6, (1.9, .4, -2.4)), (28.9, (1.8, .3)), (31.6, (1.9, .7)), (35.7, (1.6, .5))):
            for z in zz: B.push(T(sg*(f[0](v)+.004), v, z) @ RY(sg*pi/2)); B.port(0, 0, 0, 'z+', .15); B.pop()
        for v, z in ((27.2, .9), (30.4, -.2)): B.push(T(sg*(f[0](v)+.0), v, z) @ RY(sg*pi/2)); jboxes(B, 3, int(v)); B.pop()
        steam(B, [(sg*2.2, 21.3, -3.2), (sg*2.18, 23.9, -3.2), (sg*2.12, 24.6, -2.9)], .07, .3, 1.4, sec=7); B.tube([(sg*(f[0](v)+.05), v, 2.0) for v in (26.6, 28, 30, 32.8)], .03, 5, 'dark'); B.tube([(sg*(f[0](v)+.05), v, 2.12) for v in (26.6, 28, 30, 32.8)], .03, 5, 'dark')
        B.door(sg*1.0, 21.3, 2.905, 'z+', .66, 1.55); B.push(T(sg*2.45, S5+.12, 3.6) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .66, 1.55); [(B.push(T(x, 1.6, 0)), B.port(0, 0, 0, 'z+', .16), B.pop()) for x in (-2.4, 1.4)]; B.pop()
        # the long diagonal braces along her flank under the walk, and that walk
        B.tube([(sg*2.55, 22.6, 2.4), (sg*2.75, 21.1, -7.0)], .05, 6, 'grey'); B.tube([(sg*2.55, 22.3, 2.4), (sg*2.75, 20.8, -7.0)], .05, 6, 'grey')
        q = side([(2.1, -3.6), (3.15, -3.6), (3.15, 2.6), (2.4, 3.6), (1.4, 3.6)], sg); deck_plate(B, q, 23.1, .07, 'dark'); lines_on(B, side([(3.1, -3.5), (3.1, 2.6), (2.35, 3.5), (.1, 3.5)], sg), 23.1, every=1.3); [knee(B, (sg*2.15, z), (sg*3.1, z), 23.03, .6, .05, False) for z in (-3.2, -1.2, .8, 2.4)]
        # lamps' and lookouts' small platforms half way up, their rails
        q = side([(1.9, -1.9), (3.5, -1.6), (3.9, -.5), (3.5, .6), (1.9, .9)], sg); deck_plate(B, q, 28.0, .08, 'dark'); lines_on(B, side([(2.0, -1.85), (3.45, -1.55), (3.82, -.5), (3.45, .55), (2.0, .85)], sg), 28.0, every=1.2); knee(B, (sg*2.05, -.5), (sg*3.7, -.5), 27.92, 1.3, .06); LAMPS.append((sg*3.05, 28.02, -.5, sg))
    B.prism(M([(.1, 2.7), (.9, 2.75), (.9, 3.6)]), 23.03, 23.1, 'dark'); B.door(0, 23.2, 2.86, 'z+', .66, 1.5)
    # the two galleries
    def gallery(v, o, h, seed, bears):
        B.prism(M(o), v-.14, v, 'grey', top=False); B.prism(M(o), v, v+.002, 'deck', bottom=False); q = [(x, z) for x, z in o if x > .2]; full = q+[(-x, z) for x, z in reversed(q)]; screen(B, M(o), v-.14, v+h, every=.95, closed=True, deflect=False); L_ = Line(full)
        for t in (.1, .23, .36, .64, .77, .9): x, z = L_.at(L_.L*t); a = math.atan2(x, z+1); lookout(B, x*.8, v, z*.85-.1, a)
        for sg in (1, -1): [knee(B, (sg*2.0, z), (sg*(o[2][0]-.05), z), v-.14, 1.15, .06, True) for z in bears]; [(B.push(T(sg*x, v-.15, z) @ RX(pi/2)), lid(B, .5, .5, .03), B.pop()) for x, z in ((2.7, 1.0),)]
        [knee(B, (x, 2.8), (x*.8, max(z for _, z in o)-.1), v-.14, 1.1, .06, True) for x in (-.7, .7)]
        for sg in (1, -1): voice(B, sg*1.1, v, max(z for _, z in o)-.7); pelorus(B, sg*.9 if sg > 0 else 0, v, max(z for _, z in o)-.5) if sg < 0 else None
    gallery(G1, chamfer([(1.6, -5.4), (3.5, -4.6), (3.5, 2.9), (1.1, 5.35)], .7), 1.55, 1, (-3.4, -1.6, .2, 2.0)); gallery(G2, chamfer([(1.3, -3.2), (3.0, -2.4), (3.0, 3.1), (1.0, 5.5)], .6), 1.42, 2, (-1.8, 0, 1.8))
    # the round platform on her tower's back with one lamp more, and the one before her face
    zc = -5.6; o = ring_of(0, zc, 1.7, n=28); deck_plate(B, [(1.5, -2.6)]+[(1.7*math.cos(t), zc-1.7*math.sin(t)) for t in [pi*i/14 for i in range(15)]]+[(-1.5, -2.6)] if 0 else M([(0.01, zc-1.7)]+[(1.7*math.sin(t), zc-1.7*math.cos(t)) for t in [pi/2*i/8 for i in range(1, 9)]]+[(1.6, -2.9)]), 29.6, .1, 'dark'); lines_on(B, [(1.55, -3.1)]+[(1.64*math.cos(t), zc-1.64*math.sin(t)) for t in [pi*i/12 for i in range(13)]]+[(-1.55, -3.1)], 29.6, every=1.1)
    [B.rod((s*1.1, 29.5, zc-.4), (s*.8, 27.0, -4.4), .07, 7, 'grey') for s in (1, -1)]; signal12(B, 0, 29.6, zc-.6, pi, 1.25); deck_plate(B, M([(1.5, 2.7), (1.5, 4.6), (.7, 5.4)]), 30.4, .08, 'dark'); lines_on(B, M([(1.45, 2.8), (1.45, 4.55), (.68, 5.3)]), 30.4, every=1.1); [knee(B, (s*1.0, 2.8), (s*1.0, 4.9), 30.32, 1.1, .05) for s in (1, -1)]; B.door(0, 30.5, 2.81, 'z+', .62, 1.5); lookout(B, 0, 30.4, 4.6, 0)
    B.tube([(.0, 28.6, 2.85), (0, 28.6, 3.35)], .03, 5, 'grey'); B.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.22, -.42), (.2, -.42)], 0, 28.55, 3.35, 'y', 16, 'brass')                           # her bell
    # her main director on its top
    o = [(x*1.18, z*1.12) for x, z in [(x, z) for x, _, z in R[-1]]]; deck_plate(B, o, TT+.02, .1, 'dark'); lines_on(B, [(x*.97, z*.98) for x, z in o+[o[0]]], TT+.02, every=1.3); tower(B, [(TT, 1.6, .9), (TT+.7, 1.5, .9), (TT+.72, 1.5, .9)]); mk38f(B, 0, TT+.75, .9)
    for s in (1, -1): B.beam((s*1.9, G2+1.2, 4.2), (s*2.9, G2+1.5, 4.6), .1, .12, 'grey'); B.box(.5, .7, .12, s*3.0, G2+1.75, 4.65, .03, 'grey'); [B.rod((s*3.0-.3, G2+1.5+.25*k, 4.75), (s*3.0+.3, G2+1.5+.25*k, 4.75), .015, 4, 'rail') for k in range(3)]; whip9(B, s*2.9, G2+1.4, -1.8, 5.2)


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------------
FZ0, FZ1, FW = -15.9, -2.6, 2.72


def funnel(out):
    p = P('Funnel'); out.append(p); n = 18; pl = tear(FZ0, FZ1, FW, n, .5, .8); q = [r for r in pl if r[1] < -4.8]; o = M(q)                        # its casing, closed off inside her tower
    casing(p, o, S2-.02, 21.3, 1.5, (S3, S4+.1, S5+1.3)); top, W = hood(p, FZ0, FZ1, FW, 21.28, (23.1, 25.7), -7.4, -14.7, -8.0); p.tube([(x*1.01, 21.3, z) for x, z in o], .07, 6, 'grey', closed=True)
    # the walk round its shoulder with its rail and its steam pipes under it
    g = [(x*1.0+(.55 if x > .3 else 0)*(x/FW)**.5, z-(.5 if z < -14.5 else 0)) for x, z in q]
    for sg in (1, -1):
        s = [r for r in g if r[1] > -15.6]; a = [r for r in q if r[1] > -15.4]; k = side(a, sg); w = side([(x+.62, z) for x, z in a], sg); deck_plate(p, (k[::-1]+w if 0 else w+k[::-1]), 21.6, .05, 'dark'); lines_on(p, side([(x+.58, z) for x, z in a], sg), 21.6, h=.95, every=1.4)
        for v, r in ((21.25, .07), (20.95, .05)): p.tube([(sg*(x+.16), v, z) for x, z in a], r, 6, 'grey')
        for i in range(2, len(a), 3): p.beam((sg*(a[i][0]-.05), 21.5, a[i][1]), (sg*(a[i][0]+.6), 21.5, a[i][1]), .06, .1, 'grey')
        for z, r in ((-6.2, .13), (-6.6, .1)): x = W(z) if z > FZ0 else 0; steam(p, [(sg*2.95, S3+.2, z), (sg*2.95, 20.6, z), (sg*2.9, 24.0, z-.2), (sg*2.6, 26.0, z-.5)], r, .4, 2.0, sec=9)
        wl = Wall(p, [(0.72+.0, -15.3), (2.2, -12.6)] if 0 else [r for r in q if -13.6 < r[1] < -5.2], S2, S5) if sg > 0 else None
        if wl: wl.fill(607, ('duct', 'pipes', 'stow', 'jbox', 'hose'), .5, .7)
        p.push(T(0, 0, -13.2) @ RY(sg*1.2)); p.pop()
        for z in (-9.4, -12.0): whip9(p, sg*(W(z)+.55), 21.7, z, 6.2)
    p.rungs(0, S5+.3, 23.0, FZ0, 'z-', .42, .34, .13); [p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s*.5, 25.8, -5.4, 'y', 14, 'brass') for s in (1, -1)]; p.box(1.6, .06, .8, 0, 25.78, -5.4, .015, 'grey')


# ---- abaft it: the light guns' platform, the after director's tower ------------------------------------------------------------------------------------------
def after(out):
    A = P('Deckhouse_After'); out.append(A); q = chamfer([(2.3, -30.1), (2.8, -29.4), (2.8, -15.2), (1.2, -15.0)], .3); A.prism(M(q), S2-.02, A3-.1, 'grey', top=False, bottom=False); W = Wall(A, q, S2, A3-.1); W.door(W.z(-28.2), W.z(-24.4), W.z(-17.6), w=.7); W.fill(611, ('duct', 'stow', 'pipes', 'hose', 'jbox', 'spares'), .4, .9); W.ports(1.45, 2.0); W.plates(2.0)
    p_ = chamfer([(2.0, -22.7), (3.6, -22.7), (4.35, -21.6), (4.35, -13.2), (3.4, -12.3), (2.6, -12.3)], .5); deck_plate(A, M(p_), A3, .12); s = [r for r in p_ if r[0] > 2.7]
    for sg in (1, -1):
        screen(A, side(s, sg), A3-.12, A3+1.2, every=.95); [oerlikon_seat(A, sg*x, A3, z) for x, z, *_ in OE[13:16]]; [knee(A, (sg*2.8, z), (sg*4.3, z), A3-.12, 1.3, .06) for z in (-21.4, -19.0, -16.6, -14.2)]; [(A.push(T(sg*4.38, A3+.55, z) @ RY(sg*pi/2)), stow(A, 2.0, .62, .34), A.pop()) for z in (-20.4, -17.6, -14.9)]
        [(A.push(T(sg*2.9, A3+.02, z) @ RY(sg*-pi/2)), [A.lathe([(.11, 0), (.11, 1.1), (.05, 1.25), (0, 1.27)], (k-3)*.27, 0, 0, 'y', 9, 'grey') for k in range(7)], A.pop()) for z in (-12.9,)] if 0 else None; ready_box(A, sg*1.7, A3, -20.0, 1.2, .85, .5, sg*pi/2)
    stair(A, (1.3, S2, -13.2) if 0 else (3.9, S2, -24.9), (3.6, A3, -22.4), .6)
    C = P('After_Control'); out.append(C); z0 = -24.9; o = chamfer([(1.5, -29.2), (4.75, -29.2), (4.85, -28.0), (4.85, -26.2), (3.6, -24.9), (2.0, -24.6)], .5); v = 13.6
    deck_plate(C, M(o), v, .12); s = [r for r in o if r[0] > 2.7]
    for sg in (1, -1):
        screen(C, side(o[1:-3], sg), v-.12, v+1.2, every=.9); x, z, *_ = OE[16]; oerlikon_seat(C, sg*x, v, z); [knee(C, (sg*2.8, z), (sg*4.8, z), v-.12, 1.4, .06) for z in (-28.6, -26.6)]; ready_box(C, sg*2.9, v, -28.6, 1.0, .85, .45, pi); pillar(C, sg*4.6, S2, v-.12, -28.8, .08)
    C.prism(M([(1.5, -28.9), (1.7, -26.2)]), v, 15.62, 'grey', bottom=False); o = chamfer([(1.2, -29.1), (2.75, -28.9), (3.0, -27.8), (3.0, -26.6), (2.2, -25.6)], .4); deck_plate(C, M(o), 15.7, .12)
    for sg in (1, -1): screen(C, side(o[1:], sg), 15.58, 16.85, every=.9); x, z, *_ = OE[18]; oerlikon_seat(C, sg*x, 15.7, z); knee(C, (sg*1.6, -27.6), (sg*2.9, -27.6), 15.58, .9, .06)
    # the coned tower, its butts and ladders, the lamps' platform across it, the after main director
    q8 = lambda y, r, c=.4: [(x, y, z0+z) for x, z in [(r, r*c), (r*c, r), (-r*c, r), (-r, r*c), (-r, -r*c), (-r*c, -r), (r*c, -r), (r, -r*c)]][::-1]; C.loft([q8(13.55, 2.2), q8(17.0, 1.85, .42), q8(19.6, 1.55, .42)], 'grey', caps=False)
    for t in range(8): a, b, c = q8(13.6, 2.2)[t], q8(17.0, 1.85, .42)[t], q8(19.6, 1.55, .42)[t]; C.tube([a, b, c], .03, 4, 'grey')
    [C.tube(q8(v_, lerp(2.2, 1.55, (v_-13.55)/6.05)+.01, .41), .025, 4, 'grey', closed=True) for v_ in (15.1, 16.6, 18.1)]; tower(C, [(19.55, 1.5, z0), (20.3, 1.5, z0), (20.35, 1.5, z0)]); mk38f(C, 0, 20.35, z0, -1)
    for sg in (1, -1): cage(C, T(sg*2.12, 0, z0) @ RY(sg*pi/2) @ RX(-.1) @ T(0, 0, 0), 13.7, 18.9, hoops=False); C.push(T(sg*1.0, 13.75, z0+2.13) @ RX(-.09)); C.door(0, 0, 0, 'z+', .6, 1.5) if sg > 0 else None; C.pop()
    o = M([(1.0, z0-2.0), (4.4, z0-1.6), (5.0, z0-.7), (5.0, z0+.7), (4.4, z0+1.6), (1.0, z0+2.0)]); deck_plate(C, o, 19.0, .12); lines_on(C, [(x*.98, z) for x, z in o+[o[0]]], 19.0, every=1.3)
    for sg in (1, -1): [knee(C, (sg*1.6, z0+e), (sg*4.8, z0+e), 18.88, 1.7, .07) for e in (-.9, .9)]; LAMPS.append((sg*3.7, 19.02, z0, sg)); whip9(C, sg*4.9, 19.1, z0+1.2, 5.6)


# ---- her masts ---------------------------------------------------------------------------------------------------------------------------------------------------
ZF, ZA, YF, YA = -6.1, -16.7, 40.0, 40.0


def masts(out):
    M_ = P('Foremast'); out.append(M_); pole(M_, (0, 24.8, ZF), (0, YF, ZF), table([(24, .3), (YF, .2)])); M_.lathe([(.55, 0), (.55, .06), (.36, .12), (.36, .22), (0, .22)], 0, 25.6, ZF, 'y', 22, 'grey')
    for q in (-1, 1): M_.tube([(q*1.4, G2+.05, -2.6), (q*.18, 38.2, ZF+.1)], .1, 9, 'grey')
    o = [(.55, ZF-1.9), (1.1, ZF-1.2), (1.1, ZF+3.4), (.8, ZF+4.8), (-.8, ZF+4.8), (-1.1, ZF+3.4), (-1.1, ZF-1.2), (-.55, ZF-1.9)]; deck_plate(M_, o, YF+.06, .08, 'dark'); lines_on(M_, [(x*.95, ZF+(z-ZF)*.97) for x, z in o+[o[0]]], YF+.06, h=.9, wires=2, every=1.2)
    for q in (-1, 1): M_.beam((q*.5, YF-.06, ZF-1.8), (q*.62, YF-.06, ZF+4.7), .07, .16, 'grey'); M_.rod((0, YF-3.2, ZF), (q*.55, YF-.1, ZF+4.0), .07, 7, 'grey'); M_.rod((0, YF-1.8, ZF), (q*.5, YF-.1, ZF-1.6), .05, 6, 'grey')
    radar_sk2(M_, 0, YF+.1, ZF+3.4); zp = ZF-1.4; yt = 49.4; pole(M_, (0, YF+.08, zp), (0, yt, zp), table([(YF, .15), (yt, .09)])); M_.rod((0, YF+.1, zp+1.2), (0, YF+2.6, zp), .035, 5, 'grey'); radar_sg(M_, 0, yt, zp, 0); yard_on(M_, 47.4, zp-.2, 2.1, .05, (.4, .7)); M_.box(.5, .7, .5, 0, 46.2, zp-.4, .04, 'grey')
    v = 37.2; yard_on(M_, v, ZF-.35, 6.4, .1); [M_.rod((q*4.0, v, ZF-.35), (q*.2, v-2.2, ZF-.1), .05, 6, 'grey') for q in (-1, 1)]
    for s, k in ((1, .6), (1, .9), (-1, .6), (-1, .9)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*6.4*k, v+.06, ZF-.35, 'y', 10, 'dark')
    M_.rungs(0, 26.4, YF-.2, ZF-.27, 'z-', .4, .34, .1); M_.rungs(0, YF+.4, yt-.4, zp-.13, 'z-', .36, .34, .1)
    N = P('Mainmast'); out.append(N); pole(N, (0, A3, ZA), (0, YA, ZA), table([(A3, .38), (30, .3), (YA, .2)])); N.lathe([(.72, 0), (.72, .06), (.48, .12), (.48, .24), (0, .24)], 0, A3, ZA, 'y', 24, 'grey')
    for q in (-1, 1): N.tube([(q*.24, 27.5, ZA), (q*2.4, A3, ZA-4.4)], .15, 10, 'grey'); N.beam((q*.14, 22.4, ZA+.1), (q*.3, 22.4, FZ0+.4), .1, .16, 'grey')
    v = 35.4; yard_on(N, v, ZA-.35, 5.2, .085); [N.rod((q*3.0, v, ZA-.35), (0, v-1.6, ZA), .045, 6, 'grey') for q in (-1, 1)]; N.tube([(0, 33.0, ZA), (0, 33.4, ZA-3.6)], .07, 8, 'grey'); N.rod((0, 35, ZA), (0, 33.3, ZA-3.2), .014, 4, 'rail')
    o = [(.5, ZA-1.6), (1.0, ZA-1.0), (1.0, ZA+1.2), (.5, ZA+2.2)]; deck_plate(N, M(o), YA+.05, .08, 'dark'); q = M(o); lines_on(N, [(x*.95, z) for x, z in q+[q[0]]], YA+.05, h=.9, wires=2, every=1.0); [N.rod((s*.8, YA, ZA+1.6), (0, YA-1.6, ZA+.1), .05, 6, 'grey') for s in (1, -1)]; radar_sc(N, 0, YA+.1, ZA+.3, .5); pole(N, (0, YA+.05, ZA-1.0), (0, YA+4.6, ZA-1.0), table([(YA, .13), (YA+4.6, .08)])); radar_sg(N, 0, YA+4.6, ZA-1.0, 2.6)
    N.rungs(0, A3+.4, YA-.4, ZA-.33, 'z-', .4, .34, .1)


# ---- the light guns about her decks -------------------------------------------------------------------------------------------------------------------------------------
def guns_about(out):
    A = P('Gun_Tubs'); out.append(A)
    for sg in (1, -1):
        x, z, *_ = QD[3]; v = MD(x, z)+.06; quad_pit(A, sg*x, z, v, QR, (-pi/2, D(40)), base=v-.6, h=1.3, n=9); [(A.push(T(sg*x, v, z) @ RY(sg*pi/2+a)), [web(A, [(QR+.02, -.1), (QR+.02, 1.1), (QR+.1, 1.1), (QR+.3, -.1)][::-1], .05)], A.pop()) for a in (-1.4, -.8, -.2, .4, 1.0, 1.6)]
        for i in (20, 21, 22, 23, 24): x, z = OE[i][:2]; oerlikon_seat(A, sg*x, MD(x, z), z)
        low_screen(A, side([(7.0, -38.9), (8.4, -38.6), (9.6, -37.0), (10.4, -34.9), (10.1, -33.9), (9.0, -33.4)], sg), MD); low_screen(A, side([(8.9, -72.9), (10.7, -73.0), (11.9, -72.2), (12.15, -69.0), (12.2, -65.6), (11.6, -64.0), (9.4, -63.8)], sg), MD); [ready_box(A, sg*8.7, MD(8.7, z), z, 1.2, .85, .5, sg*pi/2) for z in (-67.0, -70.2)]; ready_box(A, sg*6.6, MD(6.6, -35.2), -35.2, 1.0, .85, .45, sg*pi/2)
        # the quads hung out over her stern, the plating carried up under them
        x, z, *_ = QD[4]; v = MD(x, z)+.06; quad_pit(A, sg*x, z, v, QR, (-pi/2+.5, D(44)), n=8); rows = []; e_ = lambda a: x+QR*math.sin(a)-L.half(z-QR*math.cos(a), v-.12); on = [a for a in [pi*i/200 for i in range(201)] if L.z(L.stern((v+8.9)/FT)) < z-QR*math.cos(a) and e_(a) > 0]
        a0, a1 = on[0], on[-1]
        for h, k in ((0.0, 1.0), (.5, .93), (1.1, .78), (1.8, .55), (2.5, .28), (3.1, .0)):
            row = []
            for i in range(19): a = lerp(a0, a1, i/18); zm = z-QR*(math.cos(a0)+math.cos(a1))/2; zz = zm+(z-QR*math.cos(a)-zm)*(.42+.58*k); row.append((sg*(L.half(zz, v-.12-h)-.05+(max(0, e_(a))+.03)*k), v-.12-h, zz))
            rows.append(row)
        sheet(A, rows, 'grey', sg > 0); pit(A, sg*2.1, MD(2.1, -95.6)+.3, -95.6, sg*2.6, 1.0, 1.1, 0, .3); pit(A, sg*12.6, MD(12.6, -25.6)+.3, -25.6, sg*1.8, 1.0, 1.1, 0, .3)


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, f_(T3[0]), T3[1], 5.67)
    # the low house her after hatch is in, a gun on either side of its roof
    q = chamfer([(3.0, -77.6), (3.0, -73.4)], .3) if 0 else [(2.6, -77.8), (3.0, -77.4), (3.0, -73.6), (2.6, -73.2)]; F.prism(M(q), lambda x, z: MD(x, z)-.05, 8.72, 'grey', bottom=False, top=False); deck_plate(F, M([(x*1.04, z) for x, z in q]), 8.8, .1); W = Wall(F, q, 6.8, 8.7); W.door(W.z(-74.6), h=1.4); W.fill(613, ('stow', 'hose', 'jbox'), .3); W.ports(1.2, 1.4)
    for sg in (1, -1):
        x, z = OE[25][:2]; oerlikon_seat(F, sg*x, 8.8, z); low_screen(F, side([(.6, -77.7), (2.5, -77.6), (2.95, -77.1), (2.95, -73.9), (2.4, -73.4), (.6, -73.4)], sg), 8.8)
        x, z = 6.97, -93.0; v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], sg*x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, sg*x, v+.1, z, r=.03)
        # her two boats on their chocks
        x, z = 5.7, -66.4
        chocks(F, sg*x, MD(x, z), z, 9.0, 2.5, 1.0, 0, .45)
        motor_boat(F, sg*x, MD(x, z)+.45, z, 0, 9.0, 2.5, 1.25) if sg > 0 else open_boat(F, sg*x, MD(x, z)+.45, z, 9.0, 2.5, 1.0, power=True)
        for z, x, r, hh in ((-57.6, 6.6, .5, 1.1), (-60.6, 10.4, .45, 1.1), (-42.0, 10.2, .5, 1.15), (-79.6, 4.6, .4, 1.0), (-86.0, 2.0, .45, .8), (-45.6, 9.0, .45, 1.1)): mushroom(F, sg*x, MD(x, z), z, r, hh)
        hatch(F, sg*8.2, MD(8.2, -41.6), -41.4, 1.0, 1.5); hatch(F, sg*4.0, MD(4, -81.8), -81.8, 1.0, 1.5); hosereel(F, sg*6.8, MD(6.8, -59.8), -59.8, 0, .5, .9); wire_reel(F, sg*12.4, MD(12.4, -57.4), -57.4, sg*.2); vent_goose(F, sg*4.4, MD(4.4, -88.0), -88.0, .8, .13, 0); wire_reel(F, sg*4.6, MD(4.6, -84.6), -84.6, 0)
        for z in (-54.6, -62.0): F.push(T(sg*13.0, MD(13, z), z) @ RY(sg*.1)); raft_flat(F, 0, .25, 0, 1.6, 3.0, .2); F.pop()
        bitt(F, sg*4.4, MD(4.4, -91.6), -91.6, 0, .18, .64, .92)
    for z, w, l in ((-60.6, 1.0, 1.4), (-83.8, 1.1, 1.3), (-90.2, 1.0, 1.4)): hatch(F, 0, MD(0, z), z, w, l)
    z = -87.4; F.lathe([(.55, 0), (.55, .12), (.32, .24), (.32, .8), (.55, .92), (.55, 1.04), (0, 1.06)], 0, MD(0, z), z, 'y', 24, 'grey')
    lattice_crane(F, 0, MD(0, -101.2)+.03, -101.2, 0.0, 9.0, 9.6)
    K_.lines(F, *F_(-33.6, -62.6), 1.7); K_.lines(F, *F_(-74.4, -95.6), 1.7); K_.lines(F, *F_(-20.4, -26.2), 1.6); K_.gear(F, F_(-40.6, -58.6, -76.4, -90.6), F_(-44.0, -60.2), (), nets=F_(-48.0, -56.0), rafts=())
    o = [(ME(z)-.12, z) for z in (-102.4, -102.9, -103.2)]; lines_on(F, M(o)[::-1][:0]+o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6); z = -103.1; F.tube([(0, MD(0, z), z), (0, MD(0, z)+5.4, z-1.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, z)+5.4, z-1.3, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, vm = 37.2, 35.4
    for q in (-1, 1):
        for x0, x1 in ((6.0, 5.0), (3.9, 3.1)): a, b = (q*x0, vf+.05, ZF-.35), (q*x1, vm, ZA-.35); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .35, .012, 10, sec=4)
        wire(w, (q*.3, YF-.2, ZF), (q*.6, 9.4, 100.5), 1.6, .012, 14); stay(w, (q*4.2, A3+1.1, -21.4), (q*.14, 37, ZA), .016); stay(w, (q*4.6, 13.7, -28.8), (q*.14, 33, ZA), .016); stay(w, (q*3.4, G1+1.5, -4.0), (q*.14, 37.6, ZF), .014)
        for t in (.4, .55, .7, .85): wire(w, (q*6.4*t, vf-.05, ZF-.35), (q*(5.3+1.6*(t-.6)), S3+1.0, -2.3), 0, .009)
        wire(w, (0, YA+4.0, ZA-1.0), (q*.4, 8.0, -101.6), 1.4, .012, 14)
