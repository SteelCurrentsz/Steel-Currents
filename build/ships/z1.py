"""Steel Currents: Naval Battles. The destroyer Z1 Leberecht Maass, first of the Type 1934, as she was at the outbreak of war:
five single 12.7 cm in tall shields, two banks of four tubes, two 3.7 cm twins on her after house and six single 2 cm, her
straight stem, her square bridge open on top, her fore funnel broad and her after one slim.

Off photographs of her and her sisters of 1937 to 1940 and the general arrangement as published. Her lines are in
z1_lines.py; what she shares with the Z-57 in zerstoerer.py. Metres: x to port, z ahead of her middle, y over her waterline.
Her searchlights are the game's own (shared/lampSeats.js)."""
from zerstoerer import *
from z1_lines import L, STATIONS, STERN, F0, T0
import yukikaze as yk

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME; fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
S_ = Ship(L, U, ME, F0)
DH, OB, FH, MH, RH, AH, TH = 7.2, 9.55, 6.95, 4.6, 7.0, 4.15, 6.3                              # the roofs: of the house No.2 stands on, her wheelhouse, her fore funnel's house, the midships house, the one on it, her after house, the one on that
KINDS = KINDS
SEATS = [('g127k', 'Gun_1', 0, U(0, 42.7)+.06, 42.7, 0), ('g127k', 'Gun_2', 0, DH+.06, 37.2, 0), ('g127k', 'Gun_3', 0, AH+.06, -26.6, 0), ('g127k', 'Gun_4', 0, AH+.06, -37.5, pi), ('g127k', 'Gun_5', 0, U(0, -45.4)+.06, -45.4, pi),
         ('tt4g', 'Tubes_1', 0, U(0, 8.1)+.16, 8.1, 0), ('tt4g', 'Tubes_2', 0, U(0, -16.3)+.16, -16.3, 0), ('aa37d', 'Flak37_1', 0, TH+.05, -30.75, 0), ('aa37d', 'Flak37_2', 0, TH+.05, -33.75, pi)]
S20 = [(3.95, 33.6, None, .9), (4.15, -3.2, MH, 1.57), (1.5, 31.6, DH, .5)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.05, z, sg*a))
SHEET = {'main': ['g127k'], 'names': ['1', '2', '3', '4', '5'], 'aa': [
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Her two 3.7 cm twins, one ahead of the other on her after house.']),
    ('aa20', '2 cm C/30', 20, .25, 1900, 'aa1', (-.17, 1.48), ['And six single 2 cm: a pair before her bridge, a pair on her forecastle, a pair abreast her after funnel.'])]}
FIT = dict(seed=91, dense=1.25, bridges=('Bridge', 'Open_Bridge'))
VIEWS = {'bow': ((-44, 17, 98), (0, 4, 18), 32), 'bowp': ((40, 16, 96), (0, 4, 20), 32), 'quarter': ((44, 19, -96), (0, 3, -16), 32), 'port': ((150, 9, 0), (0, 7, 0), 46), 'stbd': ((-150, 9, 0), (0, 7, 0), 46), 'top': ((0, 160, 0), (0, 0, .01), 43),
         'bridge': ((-17, 16, 48), (0, 8.2, 27), 40), 'bridgeaft': ((16, 17, 8), (0, 8, 23), 44), 'fcsl': ((14, 14, 64), (0, 6, 44), 44), 'gun': ((8, 8.5, 50), (0, 6.2, 41), 40), 'waist': ((22, 15, 20), (0, 5, 6), 46), 'mid': ((-24, 14, 6), (0, 5, -5), 46), 'after': ((17, 13, -20), (0, 4.6, -32), 44), 'aftb': ((-15, 12, -52), (0, 4.6, -34), 44),
         'stern': ((-12, 11, -72), (0, 2, -50), 44), 'under': ((-22, -8, -74), (0, -2, -49), 34), 'side': ((24, 6, 24), (4, 4, 17), 50), 'funnel': ((-12, 17, 24), (0, 10, 15), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck', 12); dk(low, lambda z: 'deck'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, gun_house, bridge, open_bridge, foremast, fore_funnel, waist, midships, after_house, mainmast, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g127k': 30, 'tt4g': 32, 'aa37d': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    shaft(K, L, 1.75, -3.25, -30.0, 2.0, -3.05, -47.75, -46.4)
    rudder(K, [(-4.0, -51.2), (-3.0, -50.9), (-2.2, -50.8), (-1.9, -50.8)], [(-4.0, -53.7), (-3.0, -54.3), (-1.7, -54.2)], .34); K.lathe([(.24, -2.6), (.24, -1.4)], 0, 0, -51.9, 'y', 16, 'hull'); bilge_keel(K, L, -20, 20, y=lambda z: -3.1+.0011*z*z, d=.42)


def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); S_.strake(F, 58.0, ZB, lambda z: FC(z)-.02, .035, .0); S_.strake(F, ZB-3.4, -58.6, lambda z: MY(z)-.02, .045, .0); S_.strake(F, 57.0, -57.0, lambda z: 1.35, .02); S_.strake(F, 57.6, ZB, lambda z: 3.2, .018)
    S_.seams(F, 16, 54, FC, .4, 3.3); S_.seams(F, -56, 10, MY, .4, 3.7)
    for sg in (1, -1):
        for z in run_(17.0, 53.0, 2.35): S_.scuttle(F, sg, z, 3.55, .15) if int(z*10) % 7 else None
        for z in run_(19.0, 49.0, 2.35): S_.scuttle(F, sg, z, 1.75, .15) if int(z*10) % 5 else None
        for z in run_(-54.0, -20.0, 2.2): S_.scuttle(F, sg, z, .95, .14) if int(z*10) % 6 else None
        for z in (28.0, 4.6, -12.6, -24.0): x0 = L.half(z, FC(z) if z > ZB else MY(z)); F.tube([(sg*(L.half(z, v)+.05), v, z) for v in run_((FC(z) if z > ZB else MY(z))-.1, .6, .4)], .045, 6, 'grey')
    S_.ladder(F, 26.0, .5, FC(26)-.2); S_.ladder(F, -9.0, .5, MY(-9)-.2); S_.ladder(F, -48.5, .7, MY(-48.5)-.2); S_.anchor(F, 54.6, 3.6, .78)
    for sg in (1, -1): guard(F, sg, -48.0, 1.1, 2.6, 1.35, L, U)
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.012) for h in (1.0, 2.0, 4.0, 6.0, 8.0, 9.6)], .05, 7, 'hull')


def break_(out): f = types.FunctionType(yk.break_.__code__, {**yk.break_.__globals__, 'ZB': ZB, 'L': L, 'MY': MY, 'FC': FC, 'U': U, 'P': P}); f(out)


def forecastle(out):
    F = P('Forecastle'); out.append(F); S_.tackle(F, 53.2, 48.4, 1.35, .95, .6); F.lathe([(1.45, -.05), (1.45, .06), (0, .06)], 0, U(0, 42.7), 42.7, 'y', 44, 'grey')
    for sg in (1, -1):
        for z, w, r, h in ((50.6, 1.9, .2, .6), (46.2, 2.6, .22, .65), (39.6, 3.2, .22, .65), (35.8, 3.4, .22, .65), (29.0, 4.2, .24, .7), (24.0, 4.5, .24, .7), (55.6, .7, .17, .5)): mushroom(F, sg*w, U(w, z), z, r, h)
        for x, z in ((2.0, 45.0), (3.6, 30.6)): hatch(F, sg*x, U(x, z), z, .75, 1.0)
        reel_(F, sg*2.5, U(2.5, 47.2), 47.4, .2*sg); reel_(F, sg*3.6, U(3.6, 26.8), 26.8, 0); hosereel(F, sg*2.7, U(2.7, 40.8), 40.8, sg*pi/2, .32, .46); paravane_(F, sg*3.75, U(3.7, 36.6)+.3, 38.4, 0.0, 2.6); x, z = S20[0][:2]; tub(F, sg*x, z, .92, U(x, z), .95, open_=sg*-pi/2); F.lathe([(.7, 0), (.7, .05), (0, .05)], sg*x, U(x, z), z, 'y', 24, 'grey'); ready_box(F, sg*(x-1.3), U(x-1.3, z), z-.4, .7, .5, .35, sg*pi/2)
        for z in (55.8, 44.6, 30.2): e = ME(z); bitts_(F, sg*(e-.55), U(e-.5, z), z) if z < 55 else None; F.box(.18, .16, .7, sg*(e-.12), U(e, z)+.08, z+1.0, .03, 'grey')
    hatch(F, 0, U(0, 51.2), 51.0, .7, .9); q = [(3.35, 44.9), (1.8, 45.8), (0, 46.4)]; q += [(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+.5, .035); F.tube([(a, U(a, b)+.5, b) for a, b in q], .03, 5, 'grey')
    K_.lines(F, fr(58.4), fr(ZB+.2), 1.4, h=.98); S_.staff(F, 58.9, 3.2, .3)


GH = [(2.34, 29.4), (2.35, 34.6), (2.0, 37.6), (1.3, 39.0), (0, 39.4)]                                                              # the house No.2 stands on
GP = [(2.5, 30.3), (3.15, 31.4), (3.15, 34.2), (2.9, 36.8), (2.35, 39.2), (1.3, 40.5), (0, 40.9)]                                  # its roof, run out past it all round
def gun_house(out):
    A = P('Gun_House'); A.crease = 26; out.append(A); lo = lambda x, z: U(x, z)-.03; m = mirror(GH); A.prism(m, lo, DH-.08, 'grey', bottom=False, top=False); footband(A, m, U); fit(A, GH, U, DH-.12, [(0, .12, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .68, 'g'), (0, .88, 's'), (1, .3, 'r'), (1, .72, 's'), (2, .5, 's')])
    o = mirror(GP); deck_plate(A, o, DH, .1); lines_on(A, [(x-.07 if x > .1 else x, z-.05) for x, z in GP], DH, every=1.3, h=.98); lines_on(A, [(-x+.07 if x > .1 else x, z-.05) for x, z in GP], DH, every=1.3, h=.98)
    for sg in (1, -1): [bracket(A, (sg*a, z), (sg*b, z), DH-.1, .95, .05) for a, b, z in ((2.35, 3.05, 31.6), (2.35, 3.05, 33.4), (2.2, 2.95, 35.4), (2.0, 2.65, 37.4))]; ready_box(A, sg*2.45, DH, 33.6, .8, .6, .38, sg*pi/2); ready_box(A, sg*2.4, DH, 35.0, .8, .6, .38, sg*pi/2); A.lathe([(.7, -.02), (.7, .05), (0, .05)], sg*S20[2][0], DH, S20[2][1], 'y', 24, 'grey')
    A.lathe([(1.4, -.03), (1.4, .06), (0, .06)], 0, DH, 37.2, 'y', 44, 'grey'); [bracket(A, (sg*.6, 39.25), (sg*.7, 40.55), DH-.1, .95, .05) for sg in (1, -1)]


BH = [(2.35, 20.8), (2.35, 29.7)]                                                                                                   # her bridge's lowest storey, abaft it
BW = [(3.3, 20.2), (4.45, 21.0), (4.6, 22.0), (4.6, 26.6), (4.1, 28.0), (3.0, 29.2), (2.62, 30.35)]                                  # the wings' deck
WH = [(2.2, 21.4), (2.45, 22.2), (2.45, 27.4), (1.95, 28.9), (.95, 29.5), (0, 29.65)]                                                 # the wheelhouse
OP = [(2.45, 20.9), (2.95, 21.8), (2.95, 27.7), (2.3, 29.6), (1.1, 30.35), (0, 30.5)]                                                 # the open bridge over it
def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B); m = [(2.35, 20.8), (2.35, 29.7), (-2.35, 29.7), (-2.35, 20.8)]; B.prism(m, lambda x, z: U(x, z)-.03, DH-.1, 'grey', bottom=False, top=False); footband(B, m, U)
    fit(B, BH, U, DH-.12, [(0, .06, 's'), (0, .16, 'd'), (0, .27, 'g'), (0, .38, 's'), (0, .5, 's'), (0, .62, 'd'), (0, .74, 'l'), (0, .86, 's')]); B.push(T(0, U(0, 20.8)+.1, 20.78) @ RY(pi)); B.door(-1.0, 0, 0, 'z+', .7, 1.62); B.port(.6, 1.5, 0, 'z+', .15); B.port(1.5, 1.5, 0, 'z+', .15); B.pop()
    o = BW+[(-x, z) for x, z in BW[::-1]]; deck_plate(B, o, DH, .1)
    for sg in (1, -1):
        s = side(BW[:-1], sg); shield(B, s, DH-.11, DH+1.08, every=.95); windscreen(B, side(BW[3:-1], sg), DH+1.08, .14, .24, .8); lines_on(B, [(sg*2.4, 20.3), (sg*3.2, 20.3)], DH, every=1.0)
        for z in (21.6, 23.4, 25.2, 27.0): bracket(B, (sg*2.35, z), (sg*4.45, z), DH-.1, .55, .05)
        for a, b in ((21.4, 24.0), (24.0, 26.8)):                                                                                   # the braced posts under her wings
            for z in (a, b): B.tube([(sg*4.35, U(4.3, z), z), (sg*4.35, DH-.1, z)], .06, 9, 'grey'); B.lathe([(.14, 0), (.14, .04), (0, .04)], sg*4.35, U(4.3, z), z, 'y', 12, 'grey')
            B.rod((sg*4.35, U(4.3, a)+.15, a), (sg*4.35, DH-.25, b), .03, 6, 'grey'); B.rod((sg*4.35, U(4.3, b)+.15, b), (sg*4.35, DH-.25, a), .03, 6, 'grey')
        target_post(B, sg*3.9, DH, 27.2, sg*.8); lookout(B, sg*4.1, DH, 25.4, sg*pi/2); pelorus(B, sg*3.9, DH, 24.2); signal_(B, sg*4.0, DH, 21.9, sg*pi/2); lifebuoy_(B, sg*4.66, DH+.45, 23.4, sg); ready_box(B, sg*2.75, DH, 25.8, .7, .55, .34, sg*pi/2); duckboard(B, sg*3.9, DH, 25.9, .8, 1.6)
        B.stairs((sg*3.3, U(3.3, 18.6)+.02, 18.7), (sg*3.0, DH, 20.6), .62); raft(B, sg*3.55, U(3.5, 23)+.06, 22.7, 1.2, 1.9)
    # the wheelhouse: a square house, its corners cut, its lights round the front of it
    w = WH+[(-x, z) for x, z in WH[:-1][::-1]]; B.prism(w, DH-.01, OB-.08, 'grey', bottom=False, top=False); footband(B, w, DH); fit(B, WH, DH, OB-.12, [(1, .1, 'd'), (1, .3, 's')]); [B.tube([(x, v, z) for x, z in outset(w, .015, True)], .024, 5, 'grey', closed=True) for v in (DH+.88, OB-.4)]
    n = len(w); lit_(B, DH+1.42, w, ((1, 4, .44, .99), (2, 2, .04, .96), (3, 1, .1, .9), (4, 1, .1, .98), (5, 1, .02, .9), (6, 1, .1, .9), (7, 2, .04, .96), (8, 4, .01, .56)), .56, .62)
    B.push(T(0, DH, 21.38) @ RY(pi)); B.door(-1.1, .1, 0, 'z+', .7, 1.62); B.port(.4, 1.5, 0, 'z+', .15); B.port(1.3, 1.5, 0, 'z+', .15); B.pop()


def open_bridge(out):
    B = P('Open_Bridge'); B.crease = 24; out.append(B); o = OP+[(-x, z) for x, z in OP[:-1][::-1]]; deck_plate(B, o, OB, .1, 'wood'); f = o; shield(B, f, OB-.11, OB+1.12, every=.95); windscreen(B, f[1:-1], OB+1.12, .16, .28, .8); lines_on(B, [(-2.4, 20.95), (2.4, 20.95)], OB, every=1.2)
    [bracket(B, (sg*2.45, z), (sg*2.9, z), OB-.1, .5, .05) for sg in (1, -1) for z in (23, 25, 27)]
    # the four metre rangefinder in its hood, her sights, chart table, voice pipes
    B.lathe([(1.0, 0), (.9, .08), (.8, .5), (0, .5)], 0, OB, 23.9, 'y', 30, 'grey')
    with B.at(T(0, OB+.5, 23.9)):
        h = [(.75, -.8), (.75, .55), (.45, .85), (-.45, .85), (-.75, .55), (-.75, -.8)]; B.loft([[(x*k, v, z*k) for x, z in h] for k, v in ((.9, 0), (1, .15), (1, .95), (.82, 1.2), (.4, 1.28))], 'smooth')
        for q in (-1, 1): B.lathe([(.2, 0), (.2, .3), (.16, .34), (.16, 1.12), (.2, 1.16), (.2, 1.42), (0, 1.44)], q*.62, .72, .05, 'x' if q > 0 else '-x', 20, 'smooth'); B.cube(.14, .16, .03, q*1.9, .72, .27, 'glass'); B.ring(.165, .015, q*1.35, .72, .05, 'x', 18, 4, 'grey')
        B.push(T(0, .06, -.81) @ RY(pi)); B.door(0, 0, 0, 'z+', .5, .86); B.pop(); B.lathe([(.16, 0), (.16, .1), (.1, .16), (0, .17)], 0, 1.27, -.1, 'y', 16, 'grey'); [B.box(.24, .2, .08, q*.42, .72, .86, .02, 'grey') or B.cube(.14, .1, .02, q*.42, .72, .905, 'glass') for q in (-1, 1)]
    for sg in (1, -1):
        target_post(B, sg*1.5, OB, 28.6, sg*.35); lookout(B, sg*2.45, OB, 27.0, sg*pi/2); lookout(B, sg*2.45, OB, 25.4, sg*pi/2); voicepipes(B, sg*.65, OB, 29.7, pi-sg*.1, 3, 1.05); duckboard(B, sg*1.6, OB, 27.4, 1.1, 1.8); speaker(B, sg*2.6, OB+.7, 22.8, -sg*pi/2); stand_box(B, sg*1.9, OB, 22.0, pi, 0)
    pelorus(B, 0, OB, 28.8); stand_box(B, 0, OB, 27.0, pi, 0); B.stairs((-1.7, DH, 19.9), (-1.7, OB, 21.0), .55) if False else B.rungs(-1.6, DH+.3, OB-.05, 21.38, 'z-', .42, .33, .12)


def foremast(out):
    M_ = P('Foremast'); out.append(M_); z0 = 20.25; rk = .035; at = pole(M_, (0, U(0, z0), z0), (0, 25.6, z0-rk*21), table([(4.6, .2), (12, .18), (18, .11), (25.6, .05)])); M_.lathe([(.36, 0), (.36, .06), (.24, .12), (0, .12)], 0, U(0, z0), z0, 'y', 20, 'grey')
    for sg in (1, -1): b = at(13.6); M_.tube([(sg*1.5, DH if False else U(1.5, 19.0), 19.0), (sg*.1, 13.4, b.z)], .075, 8, 'grey'); M_.rod((sg*2.2, OB, 21.1), (0, 11.6, at(11.6).z), .035, 6, 'grey')
    # the stage of her searchlight before it, over her rangefinder
    v = 13.6; x, z = 0, z0+1.35; o = ring_of(x, z, 1.05, n=26); deck_plate(M_, o, v, .08, 'dark'); lines_on(M_, o+[o[0]], v, h=.85, every=1.0, wires=2); LAMPS.append((x, v+.02, z, 1)); [M_.tube([(q*.5, v-.08, z+.3), (0, v-1.7, at(v-1.7).z)], .05, 7, 'grey') for q in (-1, 1)]; M_.beam((0, v-.12, at(v).z), (0, v-.12, z+.7), .1, .12, 'grey')
    M_.push(T(0, 0, 0)); yard_on(M_, 19.6, at(19.6).z-.1, 3.1, .055); yard_on(M_, 16.4, at(16.4).z-.12, 1.7, .05); M_.pop(); M_.lathe([(.1, 0), (.1, .05), (.07, .08), (.07, .24), (0, .3)], 0, 25.6, at(25.6).z, 'y', 12, 'glass'); [M_.box(.24, .18, .2, 0, w, at(w).z+.22, .03, 'grey') for w in (17.4, 18.2)]
    w = U(0, z0)+.6
    while w < 19.2: c = at(w); M_.tube([(-.17, w, c.z-.12), (-.17, w, c.z-.32), (.17, w, c.z-.32), (.17, w, c.z-.12)], .012, 4, 'rail'); w += .36
    c = at(21.6); M_.tube([(0, 21.6, c.z), (0, 22.5, c.z-1.7)], .03, 6, 'grey')                                                        # the gaff


def fore_funnel(out):
    A = P('Fore_House'); A.crease = 26; out.append(A); h = [(2.05, 15.0), (2.05, 19.7), (1.5, 20.1)]; m = h+[(-x, z) for x, z in h[::-1]]; A.prism(m, lambda x, z: U(x, z)-.03, FH-.06, 'grey', bottom=False, top=False); footband(A, m, U); deck_plate(A, [(x*1.05, z) for x, z in m], FH, .07)
    fit(A, h, U, FH-.1, [(0, .1, 's'), (0, .28, 'G'), (0, .56, 'G'), (0, .76, 'd'), (0, .92, 's')]); C = P('Funnel_Fore'); C.crease = 34; out.append(C); funnel_(C, 17.35, 2.25, 1.4, FH-.02, 14.3, .035, .75, uptakes=((-.5, 0), (.05, 0), (.55, 0)))
    for s in (1, -1): siren_(C, s*.62, 11.6, 19.7); C.beam((s*.62, 11.56, 19.0), (s*.62, 11.56, 19.75), .07, .06, 'grey'); lines_on(A, [(s*2.05, 15.1), (s*2.05, 19.8)], FH, every=1.3, h=.95); mushroom(A, s*1.75, FH, 15.5, .2, .6)
    A.push(T(0, 0, 14.98) @ RY(pi)); A.pop()


def waist(out):
    F = P('Waist'); out.append(F); [F.lathe([(1.62, -.04), (1.62, .1), (1.52, .16), (0, .16)], 0, U(0, z), z, 'y', 52, 'grey') for z in (8.1, -16.3)]
    K_.lines(F, fr(ZB-3.3), fr(-1.2), 1.5, h=.98); K_.lines(F, fr(-5.2), fr(-51.0), 1.5, h=.98); mine_rails(F, lambda z: min(3.35, ME(z)-1.55), 4.4, -56.6, U)
    for sg in (1, -1):
        for x, z, w, l in ((3.0, 12.6, .75, 1.0), (2.9, -12.2, .75, 1.0), (4.7, 1.6, .7, .9)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, r, h in ((4.6, 11.2, .2, .6), (4.7, 5.4, .2, .6), (2.7, 4.6, .22, .7), (4.7, -11.0, .2, .6), (4.6, -14.6, .2, .6), (4.5, -19.4, .2, .6)): mushroom(F, sg*x, U(x, z), z, r, h)
        # the spare torpedoes' lockers, the crane that hoisted them in; hoses, buoys
        F.box(.9, .66, 3.6, sg*4.55, U(4.5, 8.6)+.36, 8.3, .04, 'grey') if False else F.locker(sg*4.65, U(4.6, 8.4), 8.4, 1.6, .8, .5, sg*pi/2, 'grey'); hosereel(F, sg*4.6, U(4.6, -8.6), -8.8, sg*pi/2, .32, .46); reel_(F, sg*4.5, U(4.5, -21), -21.2, 0)
        for z in (12.6, -6.8, -24.6): bitts_(F, sg*(ME(z)-.5), U(ME(z)-.5, z), z)


HM = [(2.25, -10.1), (2.25, 3.3)]
def midships(out):
    A = P('Midships_House'); A.crease = 26; out.append(A); m = [(2.25, -10.1), (2.25, 3.0), (1.9, 3.35), (-1.9, 3.35), (-2.25, 3.0), (-2.25, -10.1)]; A.prism(m, lambda x, z: U(x, z)-.03, MH-.06, 'grey', bottom=False, top=False); footband(A, m, U); o = [(2.4, -10.2), (2.4, 3.1), (1.95, 3.5)]; deck_plate(A, o+[(-x, z) for x, z in o[::-1]], MH, .08)
    fit(A, HM, U, MH-.1, [(0, .05, 's'), (0, .13, 'd'), (0, .22, 'g'), (0, .31, 's'), (0, .42, 'G'), (0, .54, 's'), (0, .64, 'd'), (0, .73, 'g'), (0, .84, 's'), (0, .94, 's')]); A.push(T(0, U(0, 3.35)+.1, 3.37)); A.door(-.9, 0, 0, 'z+', .7, 1.62); A.port(.5, 1.4, 0, 'z+', .15); A.pop()
    C = P('Funnel_After'); C.crease = 34; out.append(C); funnel_(C, .75, 1.5, 1.2, MH-.02, 12.7, .035, .5, cap=1.3, uptakes=((-.3, 0), (.36, 0)))
    # the house abaft it, its roof out over its sides on brackets: her radio room, the after steering place
    B = P('After_Bridge'); B.crease = 26; out.append(B); q = [(1.75, -9.7), (1.75, -2.0), (1.3, -1.5)]; h = q+[(-x, z) for x, z in q[::-1]]; B.prism(h, MH-.01, RH-.08, 'grey', bottom=False, top=False); footband(B, h, MH); fit(B, q, MH, RH-.1, [(0, .1, 's'), (0, .24, 'd'), (0, .4, 's'), (0, .55, 'g'), (0, .7, 's'), (0, .86, 'd')])
    r = [(2.1, -10.0), (2.5, -9.4), (2.5, -2.3), (1.7, -1.3)]; ro_ = r+[(-x, z) for x, z in r[::-1]]; deck_plate(B, ro_, RH, .09); [shield(B, side(r, s), RH-.1, RH+.62, every=1.0) for s in (1, -1)]; [bracket(B, (s*1.75, z), (s*2.45, z), RH-.09, .7, .045) for s in (1, -1) for z in (-8.8, -7.0, -5.2, -3.4)]; lines_on(B, [(-2.05, -9.95), (2.05, -9.95)], RH, h=.9, every=1.0)
    # her second searchlight on its drum, the raft lashed to the wall
    B.lathe([(.55, 0), (.55, .1), (.42, .2), (.42, 1.7), (.6, 1.86), (1.0, 1.98)], 0, RH, -4.4, 'y', 26, 'grey'); o = ring_of(0, -4.4, 1.12, n=26); deck_plate(B, o, RH+2.05, .07, 'dark'); lines_on(B, o+[o[0]], RH+2.05, h=.8, every=1.0, wires=2); LAMPS.append((0, RH+2.07, -4.4, 1)); B.push(T(0, 0, -4.4)); B.rungs(0, RH+.3, RH+1.9, -.44, 'z-', .34, .32, .1); B.pop()
    flakstand(B, 0, RH, -7.7, pi, 1.25); [siren_(C, s*.4, 10.2, 2.35) for s in (1,)]; C.beam((.4, 10.16, 1.9), (.4, 10.16, 2.4), .06, .05, 'grey')
    for s in (1, -1):
        B.push(T(s*1.98, 5.75, -7.4) @ RZ(-s*pi/2)); raft_flat(B, 0, 0, 0, 1.3, 2.2, .16); B.pop()
        x, z = S20[1][:2]; v = MH; o = [(2.3, z-1.5)]+[(x+1.0*math.cos(t), z+1.0*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/14) for i in range(15)]]+[(2.3, z+1.5)]; f = side(o, s); deck_plate(A, f, v, .08); shield(A, side(o[1:-1], s), v-.09, v+.92, every=.9); A.tube([(s*(x+.25), U(4.3, z), z), (s*(x+.25), v-.08, z)], .09, 10, 'grey'); [bracket(A, (s*2.25, z+e), (s*(x+.3), z+e), v-.08, .6, .05) for e in (-.7, .7)]; A.lathe([(.7, 0), (.7, .05), (0, .05)], s*x, v, z, 'y', 24, 'grey'); ready_box(A, s*2.75, v, z+1.0, .6, .5, .34, s*pi/2)
        lines_on(A, [(s*2.33, 3.0), (s*2.33, z+1.55)], MH, every=1.3, h=.95); lines_on(A, [(s*2.33, z-1.55), (s*2.33, -10.1)], MH, every=1.3, h=.95); A.stairs((s*2.85, U(2.8, 2.4)+.02, 1.2), (s*2.5, MH, -.2), .55) if False else A.rungs(s*2.25, U(2.2, 1.6)+.3, MH, 1.6, X_(s), .4, .33, .12); cowl(A, s*1.85, MH, 2.4, 0, .2, 1.1); mushroom(A, s*1.95, MH, -1.0, .18, .5)
    lines_on(A, [(-2.3, -10.12), (2.3, -10.12)], MH, every=1.2, h=.95); lines_on(A, [(-1.9, 3.42), (1.9, 3.42)], MH, every=1.2, h=.95)


HA = [(2.2, -41.0), (2.45, -40.2), (2.45, -22.6), (1.9, -21.8)]
GA = [(2.0, -41.9), (2.6, -41.0), (3.1, -39.8), (3.1, -35.6), (2.6, -34.4), (2.6, -31.0), (3.1, -29.6), (3.1, -24.4), (2.6, -22.6), (1.7, -21.6)]
def after_house(out):
    A = P('After_House'); A.crease = 26; out.append(A); m = HA+[(-x, z) for x, z in HA[::-1]]; A.prism(m, lambda x, z: U(x, z)-.03, AH-.06, 'grey', bottom=False, top=False); footband(A, m, U); o = GA+[(-x, z) for x, z in GA[::-1]]; deck_plate(A, o, AH, .09)
    fit(A, HA, U, AH-.1, [(1, .04, 's'), (1, .1, 'd'), (1, .17, 's'), (1, .24, 'g'), (1, .31, 's'), (1, .39, 'l'), (1, .46, 'r'), (1, .52, 's'), (1, .6, 'd'), (1, .67, 's'), (1, .75, 'g'), (1, .83, 's'), (1, .92, 'd')])
    for s in (1, -1):
        [bracket(A, (s*2.45, z), (s*3.0, z), AH-.09, .8, .045) for z in (-39.4, -37.8, -36.2, -29.2, -27.4, -25.6)]; g = [(s*(x-.07), z) for x, z in GA]; lines_on(A, g, AH, every=1.35, h=.98)
        ready_box(A, s*2.15, AH, -24.8, .8, .6, .38, s*pi/2); ready_box(A, s*2.5, AH, -28.8, .8, .6, .38, s*pi/2); ready_box(A, s*2.5, AH, -36.0, .8, .6, .38, s*pi/2); mushroom(A, s*2.1, AH, -40.4, .2, .6); A.stairs((s*3.1, U(3.0, -33.6)+.02, -34.6), (s*2.75, AH, -33.0), .55); lifebuoy_(A, s*2.52, 3.0, -31.6, s)
    lines_on(A, [(-1.95, -41.85), (1.95, -41.85)], AH, every=1.2, h=.98); lines_on(A, [(-1.65, -21.66), (1.65, -21.66)], AH, every=1.2, h=.98); [A.lathe([(1.4, -.03), (1.4, .06), (0, .06)], 0, AH, z, 'y', 44, 'grey') for z in (-26.6, -37.5)]
    B = P('Flak_House'); B.crease = 26; out.append(B); h = [(1.35, -35.25), (1.7, -34.7), (1.7, -29.6), (1.35, -29.05)]; k = h+[(-x, z) for x, z in h[::-1]]; B.prism(k, AH-.01, TH-.06, 'grey', bottom=False, top=False); footband(B, k, AH); fit(B, h, AH, TH-.1, [(1, .12, 's'), (1, .32, 'd'), (1, .52, 's'), (1, .7, 'r'), (1, .88, 's')])
    p = [(1.5, -35.4), (2.0, -34.8), (2.0, -29.5), (1.5, -28.9)]; t = p+[(-x, z) for x, z in p[::-1]]; deck_plate(B, t, TH, .08); shield(B, t, TH-.09, TH+.72, closed=True, every=1.0); [bracket(B, (s*1.7, z), (s*1.95, z), TH-.08, .4, .045) for s in (1, -1) for z in (-34, -32.2, -30.4)]; [B.lathe([(1.0, -.02), (1.0, .05), (0, .05)], 0, TH, z, 'y', 30, 'grey') for z in (-30.75, -33.75)]


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z0 = -21.0; at = pole(M_, (0, U(0, z0), z0), (0, 13.4, z0+.7), table([(2, .14), (8, .11), (13.4, .05)])); M_.lathe([(.26, 0), (.26, .05), (.16, .1), (0, .1)], 0, U(0, z0), z0, 'y', 16, 'grey'); yard_on(M_, 12.0, at(12.0).z, 1.6, .04); M_.rod((0, 6.2, at(6.2).z-.05), (0, AH, -22.3), .04, 7, 'grey'); [M_.rod((s*1.7, U(1.7, -20.2), -20.2), (0, 7.4, at(7.4).z), .035, 6, 'grey') for s in (1, -1)]
    w = U(0, z0)+.6
    while w < 11.6: c = at(w); M_.tube([(-.15, w, c.z+.06), (-.15, w, c.z+.24), (.15, w, c.z+.24), (.15, w, c.z+.06)], .011, 4, 'rail'); w += .36


def boats(out):
    A = P('Boats'); out.append(A)
    boat_(A, 1, 3.9, 17.9, 7.4, 2.0, U, .62, motor=True); boat_(A, -1, 3.95, 17.9, 7.2, 1.95, U, .72, cover=True); [davits_(A, s, 5.0, 17.9, 2.3, U, 1.05, 2.6) for s in (1, -1)]; [boat_(A, s, 4.35, -9.0+.0, 5.6, 1.55, U, .66, cover=s > 0) for s in ()]
    # the boom that hoisted them, topped up abaft her fore funnel
    for s in (1, -1): x, z = 2.55, 14.2; v = U(2.5, z); A.lathe([(.2, 0), (.2, .06), (.11, .14), (.1, 1.0)], s*x, v, z, 'y', 14, 'grey') if False else None


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); F.lathe([(1.45, -.05), (1.45, .06), (0, .06)], 0, U(0, -45.4), -45.4, 'y', 44, 'grey')
    for sg in (1, -1):
        dc_rail(F, sg, 1.35, 1.5, -53.2, -58.9, U, 6); [smoke_(F, sg*(.42+.0), U(.4, z), z) for z in (-57.6,)]; S_.capstan(F, sg*0.0, -51.4, .5) if sg > 0 else None
        for x, z, r, h in ((2.6, -43.4, .2, .6), (2.7, -47.2, .2, .6), (1.7, -50.4, .18, .5), (.7, -54.6, .18, .5)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (-46.6, -56.0): bitts_(F, sg*(ME(z)-.45), U(ME(z)-.4, z), z)
        reel_(F, sg*2.2, U(2.2, -48.8), -49.0, .3*sg); ready_box(F, sg*2.3, U(2.3, -43.0), -42.6, .8, .6, .38, sg*pi/2); lines_on(F, side([(ME(z)-.12, z) for z in run_(-51.4, -53.0, .8)], sg), lambda x, z: U(x, z)-.01, every=1.4, h=.98)
    hatch(F, 0, U(0, -48.6), -48.6, .8, 1.1); hatch(F, 0, U(0, -53.4), -53.4, .7, .9); S_.staff(F, -59.0, 3.0, -.5)


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(a, b, sag=.5, r=.009, n=10):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail'); [w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], *f(t), 'z', 7, 'dark') for t in (.045, .06, .94, .955)]
    zf, za = 20.25-.035*15, -20.4
    for s in (1, -1):
        span((s*2.9, 19.6, zf-.1), (s*1.5, 12.0, za), .55); span((s*1.4, 19.6, zf-.1), (s*.7, 12.0, za), .6); [w.rod((s*3.1*t, 19.5, zf-.1), (s*(1.2+1.2*t), DH+1.1 if False else FH+.05, 19.0+.3*t), .008, 3, 'rail') for t in (.35, .55, .75, .92)]
        w.rod((s*.06, 18.4, zf), (s*4.6, U(4.6, 16.0), 15.6), .011, 4, 'rail'); w.rod((s*.05, 11.4, za), (s*4.3, U(4.3, -23.4), -24.0), .011, 4, 'rail')
        for z, y, x in ((16.9, 12.4, 1.3), (.5, 11.0, 1.1)): [w.rod((s*x, y, z), (s*4.7, U(4.7, z+e) if z+e < ZB else U(4.7, z+e), z+e), .01, 4, 'rail') for e in (-2.4, 2.6)]
    w.tube([(0, lerp(24.8, U(0, 58.6)+3.0, t)-2.4*t*(1-t), lerp(zf-.2, 59.0, t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); span((0, 25.0, zf-.25), (0, 13.2, za), .7)
