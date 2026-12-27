"""Steel Currents: Naval Battles. USS Alaska (CB-1) as she ran with the fast carriers in 1945: nine 12-inch in
three triples, twelve 5-inch in six twins, fourteen quadruple Bofors and thirty-four Oerlikons, a round-shouldered
tower before one tall funnel, two catapults amidships between them with her hangars abreast.

How her levels, her decks and her guns lie is off the Navy's photographs of her and the Guam, 1944 to 1946, and
detailed models of her looked at from every side. Metres from the middle of her length (z), her centreline (x, port)
and her waterline (y). Her big searchlights and her catapults' girders are the game's own (shared/lampSeats.js,
client/js/render/seaplaneFits.js)."""
from usn_decks import *
from alaska_lines import L, STATIONS, STERN, f_

SH = Ship(L, f_); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1, W5, S2, S3, S4, S5 = 8.6, 8.2, 11.2, 13.35, 15.75, 18.0                          # her superstructure deck; her wing five-inch's platforms; the second deck; her navigating bridge; the deck over it; the roof of the house on that
A1, A2, G1, G2 = 9.95, 13.6, 22.55, 29.4                                             # her after house's deck and the control platform on it; her tower's shut-in gallery and the open one
T1, T2, T3 = (58.61, 6.95), (42.96, 9.65), (-63.1, 6.8)
KINDS = {k: uf.KINDS[k] for k in ('t305m8', 's38f', 'bof4', 'oer1')}
QR = 2.68; WING = [(10.77, 16.68, 0), (10.89, -28.81, pi)]
QD = [(5.07, 23.85, S2, .8), (6.53, 11.99, 12.2, 1.2), (5.9, -33.84, 10.3, 1.7), (7.62, -39.82, 8.1, 2.1), (6.03, -98.74, None, 2.4), (3.5, -119.0, None, 2.9)]
OE = [(4.6, 89.78, None, .5), (4.9, 86.87, None, .6), (9.7, 45.85, None, .9), (10.2, 42.98, None, 1.0), (11.5, 26.25, .45, 1.3), (11.8, 23.43, .45, 1.4), (7.75, -12.9, 7.9, 1.5), (12.2, -14.48, None, 1.5), (12.2, -17.54, None, 1.5), (7.75, -19.25, 7.9, 1.7),
      (11.9, -21.92, .5, 1.6), (11.9, -35.72, .8, 1.7), (11.8, -38.62, None, 1.8), (10.9, -46.44, None, 1.9), (10.9, -49.6, None, 2.0), (9.6, -78.16, None, 2.1), (9.2, -81.15, None, 2.2)]
at = lambda x, z, v: MD(x, z) if v is None else MD(x, z)+v if v < 2 else v
SEATS = [('t305m8', f'Turret_{i+1}', 0, v, z, pi if i == 2 else 0) for i, (z, v) in enumerate((T1, T2, T3))]+[('s38f', 'Five_F', 0, S2+RING, 29.97, 0), ('s38f', 'Five_A', 0, A1+RING, -50.69, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(WING): SEATS.append(('s38f', f'Five_{s}{i+1}', sg*x, W5+RING, z, a))
    for i, (x, z, v, a) in enumerate(QD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, at(x, z, v)+PED+.05+(.06 if v is None else 0), z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.03, z, sg*a))
SEATS += [('bof4', 'Bofors_Bow', 0, 10.35+PED+.05, 115.0, 0), ('bof4', 'Bofors_Bridge', 0, 16.2+PED+.05, 22.84, 0)]
SHEET = {'main': ['t305m8'], 'sec': ['s38f'], 'names': ['A', 'B', 'C'], 'aa': [
    ('bof4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her fourteen quads: one in her eyes, one over her pilothouse, and six a side from her bridge to her stern.']),
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Thirty-four single Oerlikons.'])]}
FIT = dict(seed=1, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Open_Bridge', 'Tower', 'After_Control'))
VIEWS = {'bow': ((80, 32, 186), (0, 8, 34), 32), 'quarter': ((-88, 36, -190), (0, 8, -34), 32), 'port': ((330, 18, 0), (0, 12, 0), 44), 'stbd': ((-330, 18, 0), (0, 12, 0), 44), 'top': ((0, 340, 0), (0, 0, .01), 43), 'under': ((46, -18, -160), (0, -5, -94), 34),
         'bridge': ((38, 32, 66), (0, 16, 16), 36), 'bridgeaft': ((-38, 38, -26), (0, 18, 8), 40), 'fcsl': ((26, 22, 134), (0, 7, 92), 40), 'waist': ((44, 24, -20), (0, 11, -8), 44), 'waist2': ((-44, 26, 20), (0, 11, -10), 44),
         'after': ((36, 28, -78), (0, 12, -36), 38), 'quarterdeck': ((-34, 28, -128), (0, 6, -84), 42), 'stern': ((28, 18, -156), (0, 5, -114), 38), 'mast': ((34, 44, 40), (0, 32, 4), 40),
         'nav': ((20, 23, 46), (0, 15.5, 20), 36), 'flag': ((34, 20, 24), (0, 14, 14), 38), 'tower': ((22, 34, 28), (0, 26, 5), 38), 'bowk': ((30, -6, 146), (0, -4, 112), 30), 'fun': ((-26, 32, -2), (0, 19, -18), 40), 'house': ((38, 13, 22), (6, 9, 14), 38), 'crane': ((34, 26, -44), (2, 13, -26), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=38, camber=.018, across=12, paint=lambda z: 'deck' if z > 98 else 'wood'); H.crease = 38; out.append(H)
    underwater(out); sides(out); forecastle(out); lower_house(out); upper_house(out); bridge(out); open_bridge(out); tower_(out); hangars(out); after_house(out); funnel(out); after_control(out); masts(out); decks_(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t305m8': 30, 's38f': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-46, -9.0), (-88, -9.0), (-95.4, -8.95), (-96.4, -8.2), (-97.4, -6.6), (-98.6, -4.4)]); w = table([(-46, .9), (-60, .95), (-80, .8), (-92, .58), (-98.6, .24)]); R = []
    for z in (-46, -52, -58, -64, -70, -76, -82, -87, -91, -94, -95.4, -96.4, -97.4, -98.6):                       # the deep fin under her run
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.3; hh = [lerp(h0, h1, t) for t in (0, .03, .2, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-9.4, -105.4), (-6, -104.7), (-2.95, -104.2)], [(-9.4, -113.4), (-5, -113.44), (-1.75, -113.3)], 1.15); K.lathe([(.55, -3.4), (.55, -.6)], 0, 0, -107.4, 'y', 20, 'hull')
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((8.3, -5.9, -62, 8.6, -6.38, -84.7, (-82.6, -73.0)), (4.3, -6.3, -74, 4.71, -6.59, -98.2, (-96.2, -87.0))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .22, 16, 'hull'); K.tube([tuple(c(z0)+Vector((0, .5, 0))), tuple(c(z0-2.4)), tuple(c(z0-4.6)), tuple(c(z0-5.4))], .42, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.85), tuple(q-u*.65), tuple(q+u*.65), tuple(q+u*.85)], .4, 18, 'hull')
                for X in (x1-1.7, x1+1.0):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, .95, .15)
    bilge_keel(K, L, -34, 40, y=lambda z: -7.5, d=.9)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -122, 122.4, ports=((64, 108, 4, 1.7), (-112, -52, 5, 1.75), (66, 104, 8, 4.1)), steps=(96, 52, 2, -46, -92), guard=((14, 24), (-66, -56)), stem=(-8, -5, -2, 0, 1.5, 3, 4.5, 6, 7.5, 9), cable=(4.1, -112, 108), strakes=((2.2, -60, 60), (-1.2, -60, 60)))
    SH.numbers(out, '1', (104.5, 5.6, 1.4), (-112, 3.9, 1.0))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 110.6, 6.4, 1.1); SH.tackle(F, 106.4, 79.0, (102.4, 97.0, 91.0, 85.6), (3.0, 76.4), 1.1, 1.35); SH.staffs(F, 122.0, None); SH.breakwater(F, 68.2, 7.2, 4.2)
    # the quad in her eyes on its own drum, the sight behind it
    b = MD(0, 115); quad_pit(F, 0, 115.0, 10.35, 2.3, (-pi/2-1.6, D(44)), base=b-.05, n=7, h=1.2); pit(F, 0, MD(0, 111.0)+1.9, 111.0, 0, .95, 1.1, 1.9); F.push(T(0, 0, 111.0) @ RY(pi*.7)); F.rungs(0, MD(0, 111)+.1, MD(0, 111)+2.9, .97, 'z+', .4, .33, .1); F.pop()
    SH.screens(F, [(4.9, 84.8), (6.4, 85.3), (6.5, 87.4), (6.2, 90.0), (5.7, 91.4), (4.0, 91.6)], [(8.2, 41.2), (10.6, 41.0), (11.4, 42.0), (11.1, 45.0), (10.7, 47.2), (9.6, 47.8), (8.4, 47.7)])
    SH.put(F, vents=((3.3, 100.6, .36, .9), (3.0, 94.4, .4, 1.0), (4.0, 82.0, .45, 1.1), (5.0, 73.4, .5, 1.1), (3.0, 66.2, .4, 1.0), (7.6, 62.0, .45, 1.1), (8.9, 53.0, .5, 1.15), (8.0, 49.0, .4, 1.0)), hatches=((4.0, 70.4, 1.0, 1.4), (8.9, 56.6, 1.0, 1.4)), mid=((118.6, .9, 1.0), (108.6, .95, 1.2), (93.6, .95, 1.2), (72.6, 1.0, 1.4)),
           hoses=((6.3, 64.6), (9.6, 50.2)), reels=((6.8, 69.4), (8.2, 59.4)), geese=((3.6, 103.4), (6.0, 78.6)), rafts=((7.4, 65.6, -.1, 2),), boxes=((4.3, 88.4, None), (8.8, 44.4, None)), guns=[(x, z) for x, z, v, _ in OE[:4]], vanes=((6.6, 72.8),), lockers=((5.4, 80.6, 1.4),))
    SH.rails(F, (113.4, 92.6), (84.0, 49.0), (40.6, 28.6)); SH.gear(F, (112.6, 101.0, 84.0, 66.4, 40.0), (108.0, 74.4, 57.0), nets=(61.6, 52.0)); [SH.barbette(F, z, v, 4.5) for z, v in (T1, T2)]


# ---- the house on her main deck, from her second turret aft ------------------------------------------------------------------------------
H1 = chamfer([(9.85, 1.2), (9.85, 19.6), (8.45, 33.6), (7.4, 39.4), (6.2, 44.0), (3.0, 47.8), (0.01, 48.3)], .6)


def lower_house(out):
    A = P('Deckhouse_Main'); out.append(A); A.prism(M(H1), lambda x, z: MD(x, z)-.06, S1-.02, 'grey', top=False, bottom=False); D1 = [(x*1.012 if x > .1 else x, z+(.1 if z > 40 else 0)) for x, z in H1]; deck_plate(A, M(D1), S1, .1); W = Wall(A, H1, 5.8, S1-.1)
    # the blocks her wing five-inch stand on, the two lockers' houses under her floats
    W.took += [(W.z(z), w) for z, w in ((16.6, 5.6), (33.8, 3.4), (38.4, 3.0))]
    for sg in (1, -1):
        x, z, _ = WING[0]; b = side(chamfer([(9.8, z-2.45), (12.25, z-2.45), (12.25, z+2.4), (9.8, z+2.4)], .3), sg); A.prism(b, lambda a, c: MD(a, c)-.06, W5-.1, 'grey', top=False, bottom=False); o = around((x, z), 2.86, -.62, pi+.62, 24); deck_plate(A, side([(9.8, z-2.5)]+o+[(9.8, z+2.5)], sg), W5, .12); ring_(A, sg*x, W5, z)
        lines_on(A, side(around((x, z), 2.8, -.5, 1.0, 6), sg), W5, every=1.1); lines_on(A, side(around((x, z), 2.8, 2.2, pi+.5, 6), sg), W5, every=1.1); [(A.push(T(sg*12.25, 6.9, z+e) @ RY(sg*pi/2)), fn(A), A.pop()) for e, fn in ((0, lambda p: louvre(p, 1.9, 1.1, 6)), (-1.75, pipes), (1.7, pipes))]
        for e in (-1.9, -.7, .7, 1.9): A.push(T(sg*12.25, W5-.12, z+e) @ RY(sg*pi/2)); web(A, [(0, 0), (1.15 if abs(e) < 1 else .75, 0), (1.15 if abs(e) < 1 else .75, -.08), (0, -.8)][::-1], .05); A.pop()
        for z0, z1, x1 in ((32.3, 35.3, 10.2), (37.1, 39.7, 9.8)):
            q = side(chamfer([(7.4, z0), (x1, z0), (x1, z1), (7.4, z1)], .25), sg); A.prism(q, lambda a, c: MD(a, c)-.06, S1-.05, 'grey', bottom=False); floats(A, sg*(x1-1.2), S1-.05, (z0+z1)/2, 0, 2, 1.7, 2.7); A.push(T(sg*x1, MD(9, z0)+.15, (z0+z1)/2) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .7, 1.55); A.pop()
        for i in (4, 5): x, z, v, _ = OE[i]; oerlikon_seat(A, sg*x, at(x, z, v), z)
        o = [(x_, z_) for x_, z_ in ((10.2, 21.6), (12.4, 21.4), (13.05, 22.3), (12.8, 27.4), (12.3, 28.2), (10.2, 28.0))]; deck_plate(A, side(o, sg), lambda a, c: MD(a, c)+.45, .5); screen(A, side(o, sg), MD(11, 25)+.4, MD(11, 25)+1.62, every=.9, plates=False); ready_box(A, sg*10.7, MD(11, 24.8)+.45, 24.8, 1.2, .85, .5, sg*pi/2)
        stair(A, (sg*9.5, MD(9, 31.0), 31.4), (sg*9.0, S1, 28.6), .7); A.lathe([(.5, 0), (.5, 1.2), (.34, 1.5), (.34, 1.7), (0, 1.75)], sg*10.6, MD(10, 30.6), 30.6, 'y', 20, 'grey')
        for x, z, r, h in ((8.4, 30.4, .42, 1.0), (7.6, 36.2, .4, .95), (8.8, 26.4, .36, .9)): mushroom(A, sg*x, S1, z, r, h)
    W.door(W.z(3.4), W.z(12.0), W.z(21.6), W.z(26.4), W.z(30.4)); W.ladder(W.z(9.0)); W.ladder(W.z(41.6)); W.put(W.z(6.4), 7.3, spares, 3.0, 4, .06, w=3.2); W.fill(11, ('stow', 'hose', 'pipes', 'jbox', 'duct', 'buoy', 'pipes3'), .4, .85); W.ports(1.5, 2.4); W.plates(2.4)
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((9.0, 28.6, .7),)]+[(0, T2[0], 5.6), (0, 14, 16.0)]; rails(A, [(x*.985, z) for x, z in M(D1)], S1, holes=h, every=1.7)


H2 = [(9.6, 1.2), (9.6, 10.9), (6.8, 14.6), (6.8, 28.8), (4.4, 31.9), (.01, 31.9)]


def upper_house(out):
    A = P('Deckhouse_Upper'); out.append(A); A.prism(M(H2), S1-.02, S2-.02, 'grey', top=False, bottom=False); D2 = [(9.75, 1.0), (9.75, 11.0), (6.95, 14.7), (6.95, 28.9), (4.5, 32.1), (.01, 32.1)]; deck_plate(A, M(D2), S2, .1); W = Wall(A, H2[1:-1], S1, S2-.08); W.took.append((W.z(23.85), 4.6)); W.door(W.z(12.6), W.z(17.6), W.z(27.8)); W.ladder(W.z(20.0)); W.put(W.z(15.6), S1+1.2, stow, 1.4, .8, w=1.5); W.fill(12, ('pipes', 'hose', 'jbox', 'stow', 'spares'), .35, .9); W.ports(1.5, 1.8); W.plates(1.9)
    B = Wall(A, [(9.6, 1.2), (9.6, 10.9)], S1-.1, S2-.08); B.put(4.8, S1+1.1, louvre, 2.6, 1.3, 8, w=3.0); B.ladder(1.0); B.fill(13, ('pipes', 'jbox', 'hose', 'loop'), .3, .9); B.plates(1.9, foot=False)
    A.push(T(0, 0, 1.2) @ RY(pi)); [(A.push(T(x, 5.95, 0)), A.door(0, 0, 0, 'z+', w, h), A.pop()) for x, w, h in ((-6.4, .8, 1.7), (6.4, .8, 1.7))]; [(A.push(T(x, 8.4, .02)), [A.cube(3.3, .06, .08, 0, -2.4+.8*k, 0, 'grey') for k in range(7)], [A.cube(.08, 5.0, .1, q*1.66, 0, 0, 'grey') for q in (-1, 0, 1)], A.pop()) for x in (-3.0, 3.0)]; [(A.push(T(x, 9.0, 0)), pipes(A, 2.4, 3), A.pop()) for x in (-8.4, 8.4)]; A.pop()      # her hangars' big shutters
    ring_(A, 0, S2, 29.97)
    for sg in (1, -1):
        x, z, v, _ = QD[0]; quad_pit(A, sg*x, z, v+.0, QR+.08, (-pi/2-.5, D(42)), base=S1-.02, n=9); A.push(T(sg*x, 0, z) @ RY(sg*pi/2)); [A.tube([(q*2.0, S1+.3, 1.95), (q*2.0, S2-.3, 1.95)], .035, 5, 'grey') for q in (-1, 1)]; A.pop()
        x, z, v, _ = QD[1]; quad_pit(A, sg*x, z, v, QR+.05, (-pi/2-.2, D(42)), n=9); cone_house(A, sg*x, S2-.9, v, z, 1.6, QR); A.push(T(sg*x, 0, z) @ RY(sg*1.0)); A.rungs(0, S1+.3, v+1.4, 2.75, 'z+', .4, .33, .1); A.pop()
        # the big square intakes before her tower, their mouths turned forward
        q = [(6.2, 13.7), (8.8, 13.7), (9.1, 13.3), (9.0, 11.2), (6.2, 11.2)]; A.side(q, 3.4, sg*4.2, mat='grey', c=.05); A.push(T(sg*4.2, 12.5, 9.06) @ RX(-.04)); louvre(A, 2.9, 1.5, 9); A.pop(); A.push(T(sg*5.92, 12.4, 7.6) @ RY(sg*pi/2)); stow(A, 1.5, .8, .3); A.pop(); A.push(T(sg*5.3, 12.4, 6.18) @ RY(pi)); buoy(A); A.pop()
        for x, z, r, h in ((7.6, 3.0, .45, 1.05), (8.4, 9.4, .4, 1.0), (5.6, 28.2, .36, .9), (3.4, 26.9, .32, .8)): mushroom(A, sg*x, S2, z, r, h)
        A.locker(sg*6.0, S2, 19.0, 1.5, .95, .55, sg*pi/2, 'grey'); A.locker(sg*5.2, S2, 17.0, 1.5, .95, .55, sg*pi/2, 'grey'); stair(A, (sg*7.9, S1, 15.2), (sg*6.3, S2, 15.2), .66) if 0 else stair(A, (sg*8.0, S1, 22.0), (sg*7.9, S2, 19.4), .6) if 0 else None; hosereel(A, sg*6.3, S2, 21.0, 0, .4, .6); vent_goose(A, sg*8.9, S2, 5.0, 1.0, .14, sg*pi/2)
    h = [(sg*x, z, r) for sg in (1, -1) for x, z, r in ((5.07, 23.85, 2.95), (6.53, 11.99, 2.95))]; rails(A, [(x*.985, z) for x, z in M([(7.6, 1.0), (9.75, 3.4)]+D2[1:])], S2, holes=h, every=1.6)


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------------
H3 = [(2.3, 8.0), (2.3, 14.6), (4.4, 14.9), (4.4, 19.4), (2.4, 19.8), (2.4, 22.3)]+nose(2.4, 22.6, 25.0)
D3 = chamfer([(3.4, 7.4), (3.7, 11.0), (4.95, 13.6), (5.0, 20.2), (3.1, 22.9), (2.9, 24.4), (.9, 26.3)], .3)
H4 = [(2.25, 3.0), (2.25, 22.0)]+nose(2.25, 22.3, 24.6)


def bridge(out):
    B = P('Bridge'); out.append(B); B.prism(M(H3), S2-.02, S3-.02, 'grey', top=False, bottom=False); W = Wall(B, H3, S2, S3-.06); W.door(W.z(9.0), W.z(17.2), W.z(21.2), h=1.55); W.fill(14, ('stow', 'hose', 'jbox', 'lamp'), .3, .9); W.ports(1.35, 1.5); W.plates(1.6)
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(D3), S3, .12); q = D3[1:]; full = q+[(-x, z) for x, z in reversed(q)]; screen(N, full, S3-.12, S3+1.3, every=.85, deflect=True)
    for sg in (1, -1):
        for a, b in (((2.4, 12.0), (4.1, 12.0)), ((4.4, 16.0), (4.95, 16.0)), ((4.4, 18.6), (4.95, 18.6)), ((2.4, 21.4), (3.7, 21.4)), ((2.2, 23.6), (2.9, 23.8))): knee(N, (sg*a[0], a[1]), (sg*b[0], b[1]), S3-.12, .8, .05, True)
        pelorus(N, sg*4.0, S3, 19.6); lookout(N, sg*4.2, S3, 17.8, sg*pi/2); lookout(N, sg*4.2, S3, 15.6, sg*pi/2); signal12(N, sg*3.7, S3, 13.4, sg*pi/2, 1.25); flagbag(N, sg*2.95, S3, 9.6, 1.1); voice(N, sg*2.7, S3, 23.0); N.locker(sg*2.7, S3, 12.6, 1.2, .8, .45, sg*pi/2, 'grey')
    # her pilothouse: a round front with a row of windows in it, her captain's houses behind
    b = [r for r in H4 if r[1] < 21.0]; f = [(2.25, 21.0)]+[r for r in H4 if r[1] > 21.0]; N.prism(M(H4), S3-.02, S3+1.05, 'grey', top=False, bottom=False); full = f+[(-x, z) for x, z in reversed(f) if x > .01]; framed(N, Line(full), S3+1.06, .82, .62, mull=.09, visor=.2, wipe=2); N.wall([(2.25, 21.0), (2.25, 3.0)][::-1], S3+1.0, S4-.1, .06); N.wall([(-2.25, 21.0), (-2.25, 3.0)], S3+1.0, S4-.1, .06); N.wall([(-2.25, 3.0), (2.25, 3.0)], S3+1.0, S4-.1, .06); N.wall(full, S3+1.9, 16.1, .06)
    N.prism([(x*.94, z-.12) for x, z in full], S3+.02, S3+.04, 'dark', bottom=False); W = Wall(N, [(2.25, 3.0), (2.25, 20.9)], S3, S4-.1); W.door(W.z(18.6), W.z(11.2), W.z(5.2)); W.put(W.z(15.2), S3+1.3, stow, 1.3, .7, w=1.4); W.fill(15, ('jbox', 'hose', 'pipes', 'lamp'), .3, .9); W.ports(1.45, 1.5); W.plates(1.8)


D4 = [(2.4, 7.0), (4.5, 7.0)]+[(3.4+1.85*math.sin(t), 9.0-2.2*math.cos(t)) for t in [lerp(.6, pi*.92, i/10) for i in range(11)]]+[(3.0, 12.0), (3.05, 19.8), (2.35, 20.6)]


def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); o = D4+[(2.35, 22.0)]; deck_plate(B, M(o), S4, .1); s = [r for r in D4 if r[1] < 12.1][1:]
    for sg in (1, -1):
        screen(B, side(s, sg), S4-.1, S4+1.2, every=.8); lines_on(B, side([(3.0, 12.2), (3.0, 19.8), (2.4, 20.5)], sg), S4, every=1.4); [knee(B, (sg*2.25, z), (sg*x, z), S4-.1, 1.0, .05) for z, x in ((8.2, 4.9), (10.0, 4.9), (14.0, 3.0), (17.0, 3.0), (19.6, 3.0))]
        pit(B, sg*3.6, S4+1.5, 9.3, sg*1.2, .98, 1.1, 1.5); pit(B, sg*3.35, S4+.1, 15.6, sg*pi/2, .98, 1.15, .9); signal12(B, sg*2.75, S4, 13.4, sg*pi/2, 1.25); lookout(B, sg*2.75, S4, 18.4, sg*pi/2)
    q = [(1.45, 11.7), (1.45, 16.4), (2.25, 16.5), (2.25, 18.4), (1.2, 19.6)]; house(B, M(q), S4, S5-.02, lip=.05); W = Wall(B, q, S4, S5-.05); W.door(W.z(13.0), W.z(17.4)); W.ports(1.45, 1.3); W.fill(16, ('jbox', 'hose'), .3); W.plates(1.5)
    pit(B, 0, S5+.95, 18.5, 0, .98, 1.1, .95); tube_house(B, 15.0, S5, 18.55, 1.5, door=None); mk37f(B, 0, 18.55, 15.0, 12, 1); rails(B, M([(1.35, 11.8), (1.35, 13.4)]), S5, closed=False, every=1.1)
    # the quad on her pilothouse's roof
    B.lathe([(2.3, -.3), (2.3, .1), (2.45, .3)], 0, 15.8, 22.35, 'y', 40, 'grey'); quad_pit(B, 0, 22.84, 16.2, QR+.06, (-pi/2-pi/2, D(44)), n=9, knees=()); [(B.push(T(0, 16.08, 22.84) @ RY(a)), web(B, [(2.2, 0), (2.7, 0), (2.7, -.06), (2.0, -.6)][::-1], .05), B.pop()) for a in (.5, -.5, 1.4, -1.4)]
    lines_on(B, [(-.7, 20.0), (-.7, 20.4)], S4, every=1.0) if 0 else None


# ---- her tower --------------------------------------------------------------------------------------------------------------------------------------
def tower_(out):
    B = P('Tower'); out.append(B); R_ = lambda v, w, zf, za, r=.75: [(x, v, z) for x, z in M([(w-r+r*math.sin(t), za+r-r*math.cos(t)) for t in [pi/2*i/5 for i in range(6)]]+[(w-r+r*math.cos(t), zf-r+r*math.sin(t)) for t in [pi/2*i/5 for i in range(6)]])]
    lev = [(S2, 2.32, 8.75, 2.75), (15, 2.3, 8.5, 2.72), (18.6, 2.26, 8.3, 2.7), (G1, 2.2, 8.1, 2.66), (26, 2.1, 7.8, 2.64), (G2, 2.0, 7.55, 2.6)]; B.loft([R_(*q) for q in lev], 'grey', caps=False); f = [table([(q[0], q[k]) for q in lev]) for k in (1, 2, 3)]
    for v in (12.9, 14.6, 16.4, 18.2, 20.2, 21.6, 25.4, 27.2, 28.6): o = R_(v, f[0](v), f[1](v), f[2](v)); B.tube([(x*1.004, y_, z*1.001) for x, y_, z in o], .022, 4, 'grey', closed=True)
    for sg in (1, -1):
        for z in (4.4, 6.4):
            for v0, v1 in ((S2+.3, 17.9), (18.4, 22.3), (25.0, 29.2)): B.beam((sg*(f[0](v0)+.006), v0, z), (sg*(f[0](v1)+.006), v1, z), .012, .12, 'grey'); [(B.push(T(sg*(f[0](lerp(v0, v1, k/8))+.012), lerp(v0, v1, k/8), z+e) @ RY(sg*pi/2)), stud(B, 0, 0, 0), B.pop()) for k in range(1, 8) for e in (-.035, .035)]
        cage(B, T(sg*2.3, 0, 3.6) @ RY(sg*pi/2), S2+.3, 17.9); cage(B, T(sg*2.24, 0, 5.5) @ RY(sg*pi/2), 18.2, 22.4, hoops=False); cage(B, T(sg*2.1, 0, 5.3) @ RY(sg*pi/2), 25.0, 29.2, hoops=False)
        for v, zz in ((13.6, (7.4, 5.4)), (16.4, (7.2, 5.4)), (20.6, (7.2, 3.6)), (26.4, (6.8, 3.6)), (28.0, (6.6, 4.2))):
            for z in zz: B.push(T(sg*(f[0](v)+.004), v, z) @ RY(sg*pi/2)); B.port(0, 0, 0, 'z+', .15); B.pop()
        B.push(T(sg*2.33, S2+.14, 4.9) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop(); B.push(T(sg*2.32, S2+1.2, 7.1) @ RY(sg*pi/2)); stow(B, 1.0, .7, .34); B.pop(); B.push(T(sg*2.27, 19.4, 7.0) @ RY(sg*pi/2)); jboxes(B, 3, 5); B.pop(); steam(B, [(sg*2.42, S2, 3.1), (sg*2.38, 17, 3.1), (sg*2.28, 22.2, 3.1)], .07, .3, 1.8, sec=8)
        # her lamps' platforms half way up
        q = side([(2.2, 3.0), (3.7, 3.1), (4.3, 3.7), (4.3, 5.4), (3.6, 7.0), (2.2, 7.3)], sg); deck_plate(B, q, 18.1, .09, 'dark'); lines_on(B, side([(2.4, 3.1), (3.65, 3.2), (4.2, 3.75), (4.2, 5.35), (3.5, 6.9), (2.4, 7.2)], sg), 18.1, every=1.2); [knee(B, (sg*2.25, z), (sg*4.1, z), 18.0, 1.4, .06) for z in (3.7, 5.3)]; LAMPS.append((sg*3.25, 18.12, 4.4, sg))
    B.door(0, S2+.14, 2.74, 'z-', .7, 1.6); B.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.22, -.42), (.2, -.42)], 0, 14.2, 2.2, 'y', 16, 'brass'); B.tube([(0, 14.25, 2.72), (0, 14.25, 2.2)], .03, 5, 'grey')
    # the gallery that is a room: windows round its beak, a deck over it
    o = chamfer([(1.3, -1.7), (2.3, -1.2), (3.3, .6), (3.3, 7.0), (1.0, 10.9)], .35); full = o+[(-x, z) for x, z in reversed(o)]; B.prism(full, G1-.12, G1, 'grey'); k = next(i for i, r in enumerate(o) if r[1] > 6.5); f_w = o[k:]+[(-x, z) for x, z in reversed(o[k:])]; B.prism(full, G1, G1+.72, 'grey', top=False, bottom=False); a = o[:k+1]; [B.wall([(sg*x, z) for x, z in (a if sg > 0 else a[::-1])], G1+.7, G1+1.95, .05) for sg in (1, -1)]; B.wall([(-1.3, -1.7), (1.3, -1.7)], G1+.7, G1+1.95, .05)
    framed(B, Line(f_w), G1+.74, .84, .62, mull=.1, visor=.2, wipe=2); B.wall(f_w, G1+1.6, G1+1.95, .06); B.prism([(x*.95, z-.1) for x, z in f_w], G1+.02, G1+.03, 'dark', bottom=False); v = G1+1.98; deck_plate(B, [(x*1.03, z) for x, z in full], v+.08, .1); lines_on(B, [(x*.99, z) for x, z in o[1:]]+[(-x*.99, z) for x, z in reversed(o[1:])], v+.08, every=1.3)
    for sg in (1, -1): [knee(B, (sg*2.2, z), (sg*3.25, z), G1-.12, 1.3, .06) for z in (.9, 3.2, 5.4, 7.2) if z > 2.6]; [(B.push(T(sg*3.31, G1+1.2, z) @ RY(sg*pi/2)), B.port(0, 0, 0, 'z+', .16), B.pop()) for z in (1.6, 3.2, 4.8)]; lookout(B, sg*2.5, v+.08, 6.8, sg*1.0); signal12(B, sg*2.7, v+.08, 1.6, sg*pi/2, 1.25)
    [B.rod((q*1.0, G1-.1, -1.2), (q*1.2, 20.6, 2.7), .1, 8, 'grey') for q in (1, -1)]; [knee(B, (q*1.2, 7.9), (q*.6, 10.6), G1-.12, 1.7, .06) for q in (1, -1)]; pit(B, 0, v+.75, 9.0, 0, .98, 1.1, .75)
    # the open one over it, her main battery's director on its drum
    o = chamfer([(1.5, 1.7), (2.8, 2.3), (3.35, 5.0), (2.6, 8.6), (.9, 10.7)], .3); B.prism(M(o), G2-.12, G2, 'grey', top=False); B.prism(M(o), G2, G2+.002, 'deck', bottom=False); screen(B, M(o), G2-.12, G2+1.5, every=.85, closed=True)
    for sg in (1, -1): [knee(B, (sg*2.0, z), (sg*x, z), G2-.12, 1.4, .06) for z, x in ((3.0, 2.85), (5.0, 3.3), (6.9, 2.95))]; knee(B, (sg*.9, 7.6), (sg*.7, 10.4), G2-.12, 1.5, .06); [lookout(B, sg*x, G2, z, sg*a) for x, z, a in ((2.7, 4.6, pi/2), (2.4, 7.2, 1.0), (.9, 9.2, .3))]; whip9(B, sg*2.7, G2+1.4, 2.4, 5.0); voice(B, sg*1.5, G2, 8.2)
    B.box(.9, .7, .12, 0, G2+2.0, 10.9, .03, 'grey'); tower(B, [(G2, 1.5, 5.7), (31.4, 1.46, 5.7), (33.1, 1.45, 5.7)]); [B.tube(ring_y(1.47, v_, 5.7), .025, 4, 'grey', closed=True) for v_ in (30.6, 31.8)]; B.push(T(0, 0, 5.7) @ RY(2.4)); B.rungs(0, G2+.3, 33.2, 1.47, 'z+', .4, .33, .1); B.pop(); us.dir8(B, 0, 33.1, 5.7)


def ring_y(r, y, z, x=0.0, n=32): return [(x+r*math.cos(2*pi*i/n), y, z+r*math.sin(2*pi*i/n)) for i in range(n)]


# ---- amidships: her catapults' towers, between her hangars and her funnel -----------------------------------------------------------------------------------
def hangars(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        x, z = 11.55, -2.3; y0 = MD(11, z)-.06; r = lambda y, w, d: [(sg*x+a, y, z+b) for a, b in rrect_(-w, -d, w, d, .35)]; A.loft([r(y0, 1.55, 2.1), r(8.0, 1.42, 1.75), r(9.6, 1.35, 1.45)], 'grey', caps=False); A.lathe([(1.5, 9.5), (1.7, 9.62), (1.7, 9.84), (1.55, 9.9), (0, 9.9)], sg*x, 0, z, 'y', 40, 'grey')
        for e in (-1, 1): A.beam((sg*x+e*1.5, y0+.1, z+2.05), (sg*x+e*1.3, 9.5, z+1.4), .07, .07, 'grey'); A.beam((sg*x+e*1.5, y0+.1, z-2.05), (sg*x+e*1.3, 9.5, z-1.4), .07, .07, 'grey')
        A.push(T(sg*(x-1.52), MD(10, z)+.15, z) @ RY(-sg*pi/2) @ RX(-.06)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop(); A.push(T(sg*x, 0, z-1.95) @ RY(pi) @ RX(.0)); A.pop()
        q = side(chamfer([(9.6, -8.0), (11.8, -8.0), (11.8, -5.2), (9.6, -5.2)], .2), sg); A.prism(q, lambda a, c: MD(a, c)-.06, 9.3, 'grey', bottom=False); A.box(2.5, .1, 3.1, sg*10.7, 9.34, -6.6, .02, 'grey'); [(A.push(T(sg*11.8, 7.4, -6.6) @ RY(sg*pi/2)), hung_float(A, 1.4, 2.4), A.pop())]; A.push(T(sg*10.7, MD(10, -5.2)+.15, -5.2)); A.door(0, 0, 0, 'z+', .7, 1.55); A.pop(); A.push(T(sg*9.6, 7.4, -6.6) @ RY(-sg*pi/2)); stow(A, 1.6, .8, .3); A.pop()
        wire_reel(A, sg*11.9, MD(11.9, -10.2), -10.2, 0); hosereel(A, sg*8.9, MD(8.9, -4.4), -4.4, 0, .44, .7)
        for x_, z_, r_, h in ((6.0, -.8, .5, 1.1), (4.4, -9.6, .45, 1.05), (8.6, -9.4, .4, 1.0)): mushroom(A, sg*x_, MD(x_, z_), z_, r_, h)
        hatch(A, sg*5.2, MD(5.2, -4.2), -4.2, 1.2, 1.7)
    hatch(A, 0, MD(0, -5.4), -5.4, 3.4, 3.8); [A.beam((q*2.4, MD(2, 0)+.02, 1.0), (q*2.4, MD(2, 0)+.02, -10.6), .1, .05, 'grey') for q in (-1, 1)]


def rrect_(x0, z0, x1, z1, r, n=3): return [(cx+r*math.cos(a+pi/2*i/n), cz+r*math.sin(a+pi/2*i/n)) for cx, cz, a in ((x1-r, z1-r, 0), (x0+r, z1-r, pi/2), (x0+r, z0+r, pi), (x1-r, z0+r, 3*pi/2)) for i in range(n+1)]


# ---- the house round her funnel, and aft ----------------------------------------------------------------------------------------------------------------------------
H5 = chamfer([(1.8, -53.6), (2.5, -48.6), (2.5, -24.5), (5.4, -24.3), (5.4, -21.0), (7.35, -20.9), (7.35, -11.4)], .25)


def after_house(out):
    A = P('Deckhouse_Funnel'); out.append(A); A.prism(M(H5), lambda x, z: MD(x, z)-.06, A1-.02, 'grey', top=False, bottom=False); D5 = [(1.95, -48.8)]+[(x+.14, z) for x, z in H5 if z > -48.4]+[(7.5, -11.25)]; g = [(1.6, -53.7)]+around((0, -50.69), 2.95, 1.2, pi-1.2, 10)[:0]+[(2.95*math.sin(t), -50.69-2.95*math.cos(t)) for t in [lerp(.5, 1.95, i/8) for i in range(9)]]; deck_plate(A, M(g+D5[1:]), A1, .1)
    W = Wall(A, H5, 5.72, A1-.1); W.took += [(W.z(z), w) for z, w in ((-12.9, 3.2), (-19.25, 3.0))]; W.door(W.z(-52.0), W.z(-46.8), W.z(-36.2), W.z(-26.6), W.z(-22.4), W.z(-16.2)); W.ladder(W.z(-44.8)); W.ladder(W.z(-30.0)); W.put(W.z(-41.0), 7.9, loop_duct, 2.2, 2.0, w=2.6); W.put(W.z(-33.0), 8.0, louvre, 2.0, 1.6, 9, w=2.4); W.put(W.z(-28.6), 8.4, hung_float, 1.4, 2.6, w=2.8); W.fill(17, ('duct', 'pipes', 'hose', 'jbox', 'stow', 'spares', 'pipes3', 'buoy'), .35, .9); W.ports(1.5, 2.2); W.ports(3.4, 2.6); W.plates(2.2, laps=(7.9,))
    A.push(T(0, 0, -11.4)); [(A.push(T(x, 5.9, 0)), A.door(0, 0, 0, 'z+', .75, 1.65), A.pop()) for x in (-5.8, 5.8)]; [(A.push(T(x, 8.0, 0)), louvre(A, 2.4, 1.8, 10), A.pop()) for x in (-3.0, 3.0)]; A.push(T(0, 7.6, 0)); boom(A, 4.6); A.pop(); A.pop(); ring_(A, 0, A1, -50.69)
    for sg in (1, -1):
        for z in (-12.9, -19.25):
            o = [(7.3, z-1.5), (7.9, z-1.5)]+[(7.75+1.45*math.sin(t), z-1.5*math.cos(t)) for t in [lerp(.35, pi-.35, i/12) for i in range(13)]]+[(7.9, z+1.5), (7.3, z+1.5)]; deck_plate(A, side(o, sg), 7.9, .1); screen(A, side(o[1:-1], sg), 7.8, 9.1, every=.8); oerlikon_seat(A, sg*7.75, 7.9, z); [knee(A, (sg*7.35, z+e), (sg*8.9, z+e), 7.8, 1.5, .06) for e in (-.7, .7)]
        # the block under her after wing five-inch
        x, z, _ = WING[1]; b = side(chamfer([(8.9, z-2.4), (12.7, z-2.4), (12.7, z+2.4), (8.9, z+2.4)], .3), sg); A.prism(b, lambda a, c: MD(a, c)-.06, W5-.1, 'grey', top=False, bottom=False); deck_plate(A, ring_of(sg*x, z, 2.95, n=44), W5, .12); ring_(A, sg*x, W5, z); lines_on(A, side(around((x, z), 2.88, -.9, .8, 8), sg), W5, every=1.1); lines_on(A, side(around((x, z), 2.88, 2.4, pi+.9, 8), sg), W5, every=1.1)
        B = Wall(A, [(12.7, z-2.1), (12.7, z+2.1)], 5.7, W5-.1) if sg > 0 else None
        if B: B.door(.5); B.put(.7, 6.9, pipes, 1.5, 2, w=.6); B.put(3.6, 6.9, stow, 1.0, .8, w=1.1); B.plates(1.4)
        A.push(T(sg*8.9, 7.0, z) @ RY(-sg*pi/2)); louvre(A, 1.8, 1.1, 6); A.pop(); A.push(T(sg*10.8, 5.85, z+2.4)); A.door(0, 0, 0, 'z+', .7, 1.55); A.pop()
        # her two boats, slung outboard of the house on their own beams
        for z in (-24.4, -28.8): A.beam((sg*2.4, 9.75, z), (sg*6.7, 9.75, z), .16, .26, 'grey'); pillar(A, sg*6.4, MD(6.4, z), 9.62, z, .09); A.rod((sg*2.5, 7.6, z), (sg*5.2, 9.6, z), .06, 6, 'grey')
        chocks(A, sg*4.8, 9.88, -26.6, 8.0, 2.3, .95, 0, .4); open_boat(A, sg*4.8, 10.28, -26.6, 8.0, 2.3, .95, 0, power=sg > 0)
        # her cranes on their king posts
        us.king_crane(A, sg*5.15, A1, -15.9, 7.6, 15.6, pi+sg*.03, D(27), .7)
        for x, z, r, h in ((3.8, -22.4, .4, 1.0), (6.4, -13.0, .36, .9), (1.4, -46.6, .32, .85)): mushroom(A, sg*x, A1, z, r, h)
    house(A, rrect_(-1.95, -30.6, 1.95, -27.0, .3), A1, 12.1, lip=.05); W = Wall(A, [(1.95, -30.3), (1.95, -27.3)], A1, 12.05); W.door(.4, h=1.5); W.ports(1.4, 1.2); W.plates(1.4); A.prism([(1.5, -30.2), (1.5, -27.4), (-1.5, -27.4), (-1.5, -30.2)], 12.1, 12.5, 'grey', bottom=False); pit(A, 0, 13.1, -28.8, pi, .98, 1.1, .6)
    rails(A, [(x*.99, z) for x, z in M(g+D5[1:])], A1, holes=[(0, -38, 7.2), (0, -11.2, 2.6)]+[(sg*4.8, -26.6, 4.2) for sg in (1, -1)], every=1.6)


ZU = -18.0


def funnel(out):
    p = P('Funnel'); out.append(p); q = [(x*1.18, ZU+z*1.12) for x, z in oval(2.3, 4.05, 40, .45)]; casing(p, q[::-1] if 0 else q, A1-.02, 12.4, 1.3, (11.2,)); p.prism(q, 12.39, 12.4, 'grey', bottom=False); p.tube([(x, 12.4, z) for x, z in q], .05, 5, 'grey', closed=True)
    [(p.push(T(sg*2.72, 11.3, z) @ RY(sg*pi/2)), louvre(p, 1.5, 1.3, 7), p.pop()) for sg in (1, -1) for z in (ZU-1.2, ZU+1.2)]; round_funnel(p, ZU, 2.3, 4.05, 12.4, 25.2, .45, (.7, 1.7), .95, ladder=None)
    # the platform round its fore side, her lamps' pair higher up
    o = M([(2.2, ZU+2.2), (3.3, ZU+2.6), (3.3, ZU+5.0), (1.9, ZU+6.3)]); deck_plate(p, o, 20.2, .09, 'dark'); s = o[1:-1]; lines_on(p, [(x*.98, z) for x, z in s], 20.2, every=1.2); [knee(p, (sg*1.5, ZU+3.7), (sg*2.2, ZU+5.4), 20.1, 1.5, .06) for sg in (1, -1)]; p.rungs(1.0, 12.6, 20.4, ZU+3.95, 'z+', .42, .33, .11)
    for sg in (1, -1):
        g = side([(2.25, ZU-2.4), (3.9, ZU-2.3), (4.5, ZU-1.5), (4.5, ZU+.2), (3.9, ZU+1.0), (2.28, ZU+1.1)], sg); deck_plate(p, g, 21.5, .09, 'dark'); lines_on(p, side([(2.5, ZU-2.3), (3.85, ZU-2.2), (4.4, ZU-1.45), (4.4, ZU+.15), (3.85, ZU+.9), (2.5, ZU+1.0)], sg), 21.5, every=1.2); [knee(p, (sg*2.3, ZU+e), (sg*4.3, ZU+e), 21.4, 1.7, .06) for e in (-1.6, .3)]; LAMPS.append((sg*3.45, 21.52, ZU-.65, sg)); p.rungs(sg*2.32, 12.8, 21.6, ZU+.7, 'x+' if sg > 0 else 'x-', .42, .33, .11)
    horn_mast(p, ZU+3.7, 21.4, ZU+7.3, 27.9, 2.4, .8); deck_plate(p, M([(.5, ZU+5.8), (1.0, ZU+6.4), (1.0, ZU+7.8), (.5, ZU+8.5)]), 28.0, .08, 'dark'); q = M([(.48, ZU+5.85), (.96, ZU+6.4), (.96, ZU+7.8), (.48, ZU+8.4)]); lines_on(p, q+[q[0]], 28.0, h=.9, wires=2, every=1.0); pole(p, (0, 28.0, ZU+7.3), (0, 33.4, ZU+7.3), table([(28, .15), (33.4, .1)])); radar_sg(p, 0, 33.4, ZU+7.3, 0); yard_on(p, 31.6, ZU+7.1, 2.2, .05, (.4, .7))
    horn_mast(p, ZU-3.7, 22.2, ZU-6.9, 29.2, 2.2, .7); yard_on(p, 28.9, ZU-6.9, 3.0, .07, (.5, .85))


# ---- her after control ------------------------------------------------------------------------------------------------------------------------------------------------
def after_control(out):
    C = P('After_Control'); out.append(C); q = [(2.0, -44.7), (2.35, -44.2), (2.35, -33.0), (1.7, -31.7)]; house(C, M(q), A1, A2-.02, lip=.05); W = Wall(C, q, A1, A2-.1); W.door(W.z(-42.6), W.z(-38.0), W.z(-34.0)); W.ladder(W.z(-40.2)); W.put(W.z(-36.0), A1+1.6, louvre, 1.6, 1.4, 8, w=1.9); W.fill(18, ('duct', 'pipes', 'hose', 'jbox', 'stow', 'lamp'), .3, .9); W.ports(1.5, 1.8); W.plates(1.9)
    o = chamfer([(.8, -46.3), (2.5, -43.6), (2.6, -41.0), (3.6, -36.6), (3.6, -33.2), (2.6, -32.0), (1.8, -31.6)], .3); deck_plate(C, M(o), A2, .11); s = o[1:-2]
    for sg in (1, -1):
        screen(C, side(s, sg), A2-.11, A2+1.2, every=.85); [knee(C, (sg*2.35, z), (sg*x, z), A2-.11, 1.0, .05) for z, x in ((-42.4, 2.5), (-39.0, 3.0), (-36.0, 3.5), (-33.8, 3.5)) if x > 2.55]; pit(C, sg*3.35, 12.6, -40.4, sg*1.9, .95, 1.1, 1.0); knee(C, (sg*2.35, -40.4), (sg*3.2, -40.4), 12.4, .8, .05, False)
        C.beam((sg*1.8, A2-.1, -32.2), (sg*4.9, A2-.1, -31.4), 1.0, .14, 'grey'); lines_on(C, side([(2.0, -32.8), (4.2, -32.1)], sg), A2-.03, every=1.1) if 0 else None; pit(C, sg*5.0, A2-.03, -31.3, sg*.8, .98, 1.15, .9); knee(C, (sg*1.9, -31.9), (sg*4.4, -31.6), A2-.17, 1.6, .06); lookout(C, sg*2.9, A2, -34.6, sg*pi/2); lookout(C, sg*2.4, A2, -38.6, sg*2.0)
        # her after quads on their drums
        x, z, v, _ = QD[2]; quad_pit(C, sg*x, z, v, QR, (-pi/2, D(42)), n=9, knees=(.3, 1.0, 1.7, 2.4)); C.lathe([(1.75, 0), (1.75, v-7.6), (2.5, v-5.95)], sg*x, 5.6, z, 'y', 36, 'grey'); C.push(T(sg*x, 5.85, z) @ RY(sg*2.2)); C.door(0, 0, 1.74, 'z+', .66, 1.55); C.pop(); C.push(T(sg*x, 0, z) @ RY(sg*.9)); C.rungs(0, 6.1, v+1.4, 1.76, 'z+', .4, .33, .1) if 0 else None; pipes_at(C, 7.4, 1.75); C.pop()
        x, z, v, _ = QD[3]; quad_pit(C, sg*x, z, v, QR, (-pi/2, D(42)), n=9, knees=(1.0, 1.6, 2.2)); b = side(chamfer([(4.8, -43.4), (8.1, -43.4), (8.1, -37.2), (4.8, -37.2)], .3), sg); C.prism(b, lambda a, c: MD(a, c)-.06, v-.1, 'grey', bottom=False); C.push(T(sg*8.1, 5.85, -38.6) @ RY(sg*pi/2)); C.door(0, 0, 0, 'z+', .66, 1.55); C.pop(); C.push(T(sg*8.1, 7.0, -41.4) @ RY(sg*pi/2)); stow(C, 1.6, .85, .3); C.pop(); deck_plate(C, side([(2.4, -42.6), (5.4, -42.6), (5.4, -37.4), (2.4, -37.4)], sg), v+.004, .1)
        lines_on(C, side([(2.6, -42.5), (5.3, -42.5)], sg), v, every=1.2); stair(C, (sg*3.6, 5.75, -44.8), (sg*3.6, v, -42.7), .66)
    z = -35.2; tower(C, [(A2, 1.62, z), (17, 1.6, z), (21.2, 1.55, z)], n=36); [C.tube(ring_y(1.61, v_, z), .025, 4, 'grey', closed=True) for v_ in (15.4, 17.2, 19.0)]; C.push(T(0, 0, z) @ RY(pi*.75)); C.rungs(0, A2+.4, 21.3, 1.6, 'z+', .4, .33, .1); C.door(-1.0, A2+.15, 1.2, 'z+', .1, .1) if 0 else None; C.pop(); C.push(T(0, A2+.15, z) @ RY(pi)); C.door(0, 0, 1.6, 'z+', .64, 1.55); C.pop(); [(C.push(T(0, v_, z) @ RY(a)), C.port(0, 0, 1.6, 'z+', .15), C.pop()) for v_ in (16.2, 19.8) for a in (1.2, -1.2, 2.2, -2.2)]; us.dir8(C, 0, 21.2, z, -1)
    house(C, M([(1.95, -34.4), (2.2, -34.0), (2.2, -32.4), (1.6, -31.8)]), A2, 15.2, lip=.04); [lines_on(C, side([(2.1, -34.2), (2.1, -32.5)], sg), 15.2, every=1.0) for sg in (1, -1)]; tube_house(C, -42.9, A2, 15.0, 1.48, door=0.0); mk37f(C, 0, 15.0, -42.9, 12, -1)


def pipes_at(p, y, r): p.push(T(0, y, r)); pipes(p, 1.8, 2); p.pop()


ZF, YF = -1.5, 36.8


def masts(out):
    M_ = P('Foremast'); out.append(M_); pole_mast(M_, G1+2.06, ZF, YF, .3, .2); [M_.tube([(q*1.6, G1+2.1, 1.6), (q*.2, 33.6, ZF+.1)], .1, 9, 'grey') for q in (-1, 1)]; crosstree(M_, YF, ZF, -2.0, 4.0); radar_sk2(M_, 0, YF+.1, ZF+2.6); zp = ZF-1.4; pole_mast(M_, YF+.08, zp, 45.4, .15, .09, foot=False); radar_sg(M_, 0, 45.4, zp, 0); yard_on(M_, 43.4, zp-.2, 2.0, .05, (.4, .7)); yard(M_, 34.6, ZF-.35, 6.0); M_.box(.5, .7, .5, 0, 42.0, zp-.4, .04, 'grey')
    crosstree(M_, G2, ZF, -2.4, 3.0, 1.0, 3.6)


def decks_(out):
    F = P('Gun_Tubs'); out.append(F); [SH.deck_quad(F, sg, 6.03, -98.74, QR, (-pi/2-.3, D(40))) for sg in (1, -1)]; [SH.hung_quad(F, sg, 3.5, -119.0, 2.5, (-pi/2+.3, D(44)), 7, 2.4) for sg in (1, -1)]; SH.pit(F, 2.0, -105.4, 2.6); SH.pit(F, 6.2, -92.4, 2.0)
    for sg in (1, -1):
        for i in (10, 11): x, z, v, _ = OE[i]; y0 = MD(x, z); tub(F, sg*x, y0+v, z, 1.45, 1.15, n=24, floor=v+.05); oerlikon_seat(F, sg*x, y0+v, z); [pillar(F, sg*(x+e), y0-.05, y0+v, z, .06) for e in (-1,)] if v > .6 else None
        x, z = OE[12][:2]; low_screen(F, side(around((x, z), 1.45, -.3, pi+.3, 14), sg), MD); oerlikon_seat(F, sg*x, MD(x, z), z)
    SH.screens(F, [(10.6, -19.2), (12.4, -19.2), (13.3, -18.2), (13.3, -13.8), (12.4, -12.8), (10.6, -12.8)], [(9.4, -51.2), (11.2, -51.3), (12.2, -50.2), (12.3, -45.8), (11.4, -44.8), (9.6, -44.9)], [(7.6, -82.8), (9.4, -82.9), (10.4, -81.8), (10.9, -77.6), (10.2, -76.5), (8.6, -76.4)])
    SH.put(F, guns=[OE[i][:2] for i in (7, 8, 13, 14, 15, 16)], boxes=((10.9, -16.0, None), (9.7, -48.0, None), (8.2, -79.8, None)), vents=((8.4, -55.6, .5, 1.15), (6.0, -57.4, .4, 1.0), (9.6, -60.4, .45, 1.1), (8.0, -69.6, .5, 1.1), (5.2, -76.0, .45, 1.1), (4.4, -84.6, .4, 1.0), (3.2, -94.6, .4, .95), (10.2, -24.4, .4, 1.0), (4.6, -21.9, .1, .1))[:-1],
           hatches=((9.2, -54.0, 1.0, 1.5), (5.4, -72.4, 1.0, 1.5), (4.8, -88.6, 1.0, 1.4), (3.4, -110.6, .9, 1.2)), mid=((-74.4, 1.1, 1.5), (-80.4, 1.0, 1.4), (-90.0, 1.1, 1.4), (-103.0, 1.0, 1.3)), hoses=((9.9, -57.0), (7.0, -86.6)), reels=((10.6, -64.6), (7.6, -90.4), (3.4, -100.4)), geese=((6.4, -66.4), (3.6, -97.0), (4.6, -112.6)),
           rafts=((10.4, -69.0, .06, 2), (9.4, -73.4, .06, 2), (8.2, -87.6, .08, 2), (6.6, -106.4, .1, 1)), lockers=((6.4, -63.6, 1.5), (4.4, -107.8, 1.2)))
    SH.rails(F, (0, -11.4), (-52.4, -75.4), (-84.0, -95.0), (-102.4, -115.4)); SH.rails(F, (-39.8, -44.0), (-26.0, -34.0), step=1.5); SH.gear(F, (-9.0, -42.0, -61.0, -84.4, -108.6), (-56.6, -74.6, -103.6), nets=(-66.6, -71.4, -88.0), rafts=()); SH.barbette(F, T3[0], T3[1], 4.5); SH.staffs(F, None, -122.2)
    z = -85.6; F.lathe([(.55, 0), (.55, .12), (.32, .24), (.32, .8), (.55, .92), (.55, 1.04), (0, 1.06)], 0, MD(0, z), z, 'y', 24, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); zu = ZU+7.3
    for q in (-1, 1):
        for x0, x1 in ((5.6, 2.0), (3.6, 1.3)): a, b = (q*x0, 34.6, ZF-.35), (q*x1, 31.6, zu-.2); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .2, .012, 8, sec=4)
        wire(w, (q*2.7, 28.9, ZU-6.9), (q*1.2, 21.6, -35.2), .3, .012, 8); wire(w, (q*.3, YF-.3, ZF), (q*.5, 10.0, 118.4), 1.6, .012, 14); stay(w, (q*3.0, G2+1.4, 2.6), (q*.14, YF-1.6, ZF), .014)
        for t in (.4, .55, .7, .85): wire(w, (q*6.0*t, 34.5, ZF-.35), (q*(2.7+1.0*(t-.6)), S3+1.0, 9.4), 0, .009)
    wire(w, (0, 22.8, -35.6), (0, 7.2, -120.8), 1.0, .012, 12)
