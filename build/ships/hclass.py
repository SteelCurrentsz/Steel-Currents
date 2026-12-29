"""Steel Currents: Naval Battles. The H-class destroyer, as HMS Harvester was completed for the Royal Navy: four single
4.7-inch in open-backed shields, two quadruple banks of tubes, two four-barrelled half-inch machine guns between her funnels, a
rack and two throwers for her depth charges; her wheelhouse with the sloped front that every British destroyer after her had.

Off photographs of her and her sisters and pictures of an older model of her, turned round and set beside her. Her lines are in
hclass_lines.py; what she shares with the Tribals in rndd.py. Metres: x to port, z ahead of her middle, y over her waterline."""
from rndd import *
from hclass_lines import L, STATIONS, STERN, F0, T0
import yukikaze as yk

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME; fr = lambda z: F0-z; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z); H = lambda h: h-T0
def U(x, z): return MD(x, z)
S_ = Ship(L, U, ME, F0)
BD, SP, CP, CT, AP, LT, XD = H(10.87), H(10.66), H(13.5), H(14.66), H(7.68), H(9.4), H(8.74)     # B gun's deck, the signal deck, the compass platform, its bulwark, the machine guns' platform, the lamp's, X gun's deck
SEATS = [('qf47', 'Gun_1', 0, U(0, 33.74)+.05, 33.74, 0), ('qf47', 'Gun_2', 0, BD+.05, 26.82, 0), ('qf47', 'Gun_3', 0, XD+.05, -33.19, pi), ('qf47', 'Gun_4', 0, U(0, -39.89)+.05, -39.89, pi),
         ('qr4', 'Tubes_1', 0, U(0, -10.42)+.12, -10.42, pi), ('qr4', 'Tubes_2', 0, U(0, -21.14)+.12, -21.14, pi), ('vick05', 'MG_P', 3.3, AP+.04, 2.5, 1.3), ('vick05', 'MG_S', -3.3, AP+.04, 2.5, -1.3)]
SHEET = {'main': ['qf47'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [('vick05', '0.5" Vickers quad', 12.7, .1, 1400, 'mg', (-.175, 1.4), ['Her two four-barrelled half-inch machine guns, on the platform between her funnels.'])]}
FIT = dict(seed=47, dense=1.25, bridges=('Bridge', 'Compass_Platform'))
VIEWS = {'bow': ((-38, 15, 82), (0, 4, 15), 32), 'bowp': ((34, 14, 80), (0, 4, 16), 32), 'quarter': ((38, 16, -80), (0, 3, -13), 32), 'port': ((125, 8, 0), (0, 6, 0), 46), 'stbd': ((-125, 8, 0), (0, 6, 0), 46), 'top': ((0, 134, 0), (0, 0, .01), 43),
         'bridge': ((14, 15, 40), (0, 7.6, 20), 38), 'bridgeaft': ((-14, 16, 2), (0, 7.6, 16), 42), 'fcsl': ((12, 13, 54), (0, 5.4, 36), 44), 'gun': ((7, 8.4, 39), (0, 6.4, 30), 40), 'waist': ((18, 13, 16), (0, 4, 3), 46), 'mid': ((-16, 13, -2), (0, 4, -12), 46), 'after': ((14, 11, -20), (0, 4, -31), 44), 'aftb': ((-13, 10, -46), (0, 3.6, -30), 44),
         'stern': ((-10, 9, -60), (0, 1.8, -42), 44), 'under': ((-18, -6, -62), (0, -2, -41), 34), 'funnel': ((-10, 15, 14), (0, 8, 6), 44), 'break': ((13, 9, 4), (3, 4, 14), 44)}
LAMPS = []


def build():
    out = []; Hu = P('Hull'); top, low, dk = L.shell(Hu, STATIONS, STERN, rows=30); Hu.crease = 40; out.append(Hu); dk(top, lambda z: 'deck', 12); dk(low, lambda z: 'deck'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, gun_house, bridge, compass, foremast, funnels, waist, platform, lamp_tower, after_house, mainmast, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'qf47': 30, 'qr4': 32, 'vick05': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); shaft(K, L, 1.5, -2.95, -26.0, 1.98, -3.29, -43.4, -42.2)
    rudder(K, [(H(.42), -45.6), (H(1.6), -45.0), (H(2.55), -44.6), (H(2.75), -44.6)], [(H(.42), -46.9), (H(1.4), -47.4), (H(2.85), -47.75)], .3); K.lathe([(.22, H(2.3)), (.22, H(3.5))], 0, 0, -46.0, 'y', 16, 'hull'); bilge_keel(K, L, -16, 17, y=lambda z: -2.75+.0014*z*z, d=.4); K.box(.5, .5, .9, 0, H(.3), 24.0, .12, 'hull') if False else None


def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); S_.strake(F, 47.9, ZB, lambda z: FC(z)-.02, .035, .0); S_.strake(F, ZB-2.9, -48.4, lambda z: MY(z)-.02, .045, .0); S_.strake(F, 46.6, -47.0, lambda z: 1.15, .02)
    S_.seams(F, 14.8, 44, FC, .3, 3.2); S_.seams(F, -46, 10, MY, .3, 3.6)
    for sg in (1, -1):
        for z in run_(16.0, 43.5, 2.15): S_.scuttle(F, sg, z, 3.35, .15) if int(z*10) % 7 else None
        for z in run_(17.0, 40.0, 2.15): S_.scuttle(F, sg, z, 1.55, .15) if int(z*10) % 5 else None
        for z in run_(-46.0, -25.0, 2.0): S_.scuttle(F, sg, z, 1.35, .14) if int(z*10) % 6 else None
        for z in (31.0, 20.6, 6.2, -6.6, -18.0): x0 = 0; F.tube([(sg*(L.half(z, v)+.05), v, z) for v in run_((FC(z) if z > ZB else MY(z))-.1, .5, .4)], .045, 6, 'grey')
    S_.ladder(F, 22.4, .5, FC(22)-.2); S_.ladder(F, -8.4, .5, MY(-9)-.2); S_.ladder(F, -37.5, .7, MY(-38)-.2); S_.anchor(F, 45.0, 3.4, .7)
    for sg in (1, -1): guard(F, sg, -43.6, .9, 2.3, 1.0, L, U)
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.012) for h in (.95, 1.8, 3.78, 5.6, 7.4, 8.85)], .05, 7, 'hull')


def break_(out): f = types.FunctionType(yk.break_.__code__, {**yk.break_.__globals__, 'ZB': ZB, 'L': L, 'MY': MY, 'FC': FC, 'U': U, 'P': P}); f(out)


def forecastle(out):
    F = P('Forecastle'); out.append(F); S_.tackle(F, 43.8, 39.4, 1.15, .85, .55); F.lathe([(1.35, -.05), (1.35, .06), (0, .06)], 0, U(0, 33.74), 33.74, 'y', 44, 'grey')
    for sg in (1, -1):
        for z, w, r, h in ((41.4, 1.7, .18, .55), (37.0, 2.3, .2, .6), (31.6, 3.0, .2, .6), (24.6, 3.6, .22, .65), (17.6, 3.9, .22, .65), (46.2, .6, .15, .45)): mushroom(F, sg*w, U(w, z), z, r, h)
        for x, z in ((1.7, 36.0), (3.4, 21.6)): hatch(F, sg*x, U(x, z), z, .7, .95)
        reel_(F, sg*2.2, U(2.2, 38.0), 38.2, .2*sg); reel_(F, sg*3.55, U(3.6, 26.0), 26.4, pi/2); hosereel(F, sg*3.3, U(3.3, 29.6), 29.6, sg*pi/2, .3, .44)
        for z in (44.6, 35.2, 22.8, 16.4): e = ME(z); bitts_(F, sg*(e-.5), U(e-.5, z), z) if z < 44 else None; F.box(.16, .15, .62, sg*(e-.12), U(e, z)+.08, z+.9, .03, 'grey')
        # lockers down either side of her gun house, buoys at the rail
        for z in (28.6, 27.2, 25.9): F.locker(sg*3.05, U(3, z), z, 1.15, .84, .5, sg*pi/2, 'grey')
        lifebuoy_(F, sg*(ME(24.2)-.1), U(4, 24.2)+.6, 24.2, sg); shell_racks(F, [(sg*(1.35), 31.6), (sg*2.2, 32.4)], U(1.5, 32)-.01)
        F.beam((sg*(ME(18)-.5), U(4, 18)+.25, 20.8), (sg*(ME(18)-.5), U(4, 18)+.25, 15.4), .12, .12, 'grey')
    hatch(F, 0, U(0, 42.4), 42.2, .65, .85); q = [(3.0, 35.4), (1.6, 36.6), (0, 37.0)]; q += [(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+.42, .035); F.tube([(a, U(a, b)+.42, b) for a, b in q], .028, 5, 'grey')
    K_.lines(F, fr(48.2), fr(ZB+.2), 1.4, h=.98); S_.staff(F, 48.6, 2.8, .3)


GH = [(1.58, 13.1), (1.58, 15.5), (2.09, 15.55), (2.09, 18.5), (2.68, 20.4), (2.68, 28.4), (1.76, 29.9)]                             # the house B gun and her bridge stand on
GP = [(2.1, 19.2), (2.75, 19.4), (2.75, 23.6), (3.2, 24.9), (3.5, 26.4), (3.5, 27.6), (3.2, 28.9), (2.5, 30.2), (1.95, 30.75)]         # its roof, swelling out round the gun
BL = [(1.95, 30.7), (1.85, 31.7), (1.6, 32.85)]                                                                                       # the plate before it, tilted up against A gun's blast
def gun_house(out):
    A = P('Gun_House'); A.crease = 26; out.append(A); lo = lambda x, z: U(x, z)-.03; m = GH+[(-x, z) for x, z in GH[::-1]]; A.prism(m, lo, BD-.08, 'grey', bottom=False, top=False); footband(A, m, U); A.prism([(1.58, 13.1), (1.58, 14.9), (-1.58, 14.9), (-1.58, 13.1)], lambda x, z: MY(z)-.03, U(0, 15)+.1, 'grey', bottom=False)
    fit(A, GH, U, BD-.12, [(3, .3, 's'), (4, .06, 'd'), (4, .18, 's'), (4, .3, 'g'), (4, .43, 's'), (4, .55, 'd'), (4, .68, 's'), (4, .8, 's'), (4, .92, 's'), (5, .5, 's')]); A.push(T(0, U(0, 29.9)+.08, 29.92)); A.door(-.6, 0, 0, 'z+', .68, 1.6); A.port(.55, 1.4, 0, 'z+', .15); A.pop()
    o = GP+[(-x, z) for x, z in GP[::-1]]; deck_plate(A, o, BD, .1); A.lathe([(1.35, -.03), (1.35, .06), (0, .06)], 0, BD, 26.82, 'y', 44, 'grey')
    for d in (0, .06):
        V = [(q*x, BD-d+.62*((z-30.7)/2.15)**1.3, z) for x, z in BL for q in (1, -1)]; F = [(0, 1, 3, 2), (2, 3, 5, 4)]; A.add(V, F if d else [f[::-1] for f in F], 'deck' if not d else 'grey')
    A.tube([(q*x, BD-.03+.62*((z-30.7)/2.15)**1.3, z) for q, r in ((1, BL), (-1, BL[::-1])) for x, z in r], .045, 6, 'grey'); [A.side([(29.85, BD-.1), (29.85, BD-.75), (31.0, BD-.02), (32.7, BD+.5), (32.7, BD+.56)], .06, x, mat='grey') for x in (-1.3, -.45, .45, 1.3)]
    for sg in (1, -1):
        g = [(sg*(x-.07), z) for x, z in GP[1:]]; lines_on(A, g, BD, every=1.2, h=.98); shell_racks(A, [(sg*(x-.3), z) for x, z in GP[2:8]], BD, .7); [bracket(A, (sg*2.68, z), (sg*(3.4 if 25 < z < 28.4 else 3.1), z), BD-.1, .6, .05) for z in (25.0, 25.9, 26.8, 27.7, 28.5)]
        ready_box(A, sg*2.3, BD, 23.2, .8, .7, .4, sg*.75); mushroom(A, sg*1.6, BD, 23.9, .24, .55); A.rungs(sg*2.68, U(2.7, 20.6)+.3, BD+.8, 20.9, X_(sg), .4, .33, .12); [A.tube([(sg*2.8, U(2.7, z), z), (sg*2.8, BD-.1, z)], .07, 8, 'grey') for z in (24.7, 21.9)]
        [A.tube([(sg*(3.42), U(3.4, z), z), (sg*3.42, BD-.1, z)], .06, 8, 'grey') for z in (26.0, 28.0)]; A.tube([(sg*2.72, U(2.7, 22.6)+1.0, 27.8), (sg*2.72, U(2.7, 22.6)+1.0, 21.4)], .03, 5, 'grey')
    winch_(A, 0, BD, 29.9, 0) if False else dan_reel(A, 0, BD, 29.6, 0)


SW = [(2.4, 12.1), (3.25, 13.3), (3.3, 14.0), (3.3, 17.4), (3.0, 18.4), (2.5, 18.95), (2.05, 19.1)]                                       # the signal deck round her bridge
BB = [(2.09, 13.32), (2.09, 20.45), (.56, 22.5)]                                                                                       # her bridge's own walls
def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B); o = SW+[(-x, z) for x, z in SW[::-1]]; deck_plate(B, o, SP, .1)
    m = BB+[(-x, z) for x, z in BB[::-1]]; B.prism([(x, z) for x, z in m], SP-.02, lambda x, z: CP+.02 if z < 21 else H(14.05), 'grey', bottom=False, top=False); footband(B, m, BD)
    # the sloped front over the wheelhouse: its roof rises from its nose back to the platform's screen
    a, b, c = BB[1], BB[2], (2.09, 20.45); nose = H(14.05)
    for q in (1, -1): V = [(q*2.09, CP, 20.45), (q*.56, nose, 22.5), (q*2.09, CT, 20.45)]; B.add(V, [(0, 1, 2)[::q]], 'grey')
    V = [(-2.09, CT, 20.45), (2.09, CT, 20.45), (.56, nose, 22.5), (-.56, nose, 22.5)]; B.add(V, [(0, 1, 2, 3)[::-1]], 'grey'); B.add([(x, y-.03, z) for x, y, z in V], [(0, 1, 2, 3)], 'grey'); B.tube([(2.09, CT, 20.45), (.56, nose, 22.5), (-.56, nose, 22.5), (-2.09, CT, 20.45)], .03, 5, 'grey')
    # the slits of glass in her bullet-proof wheelhouse, each with its hinged shutter; the knuckle line that runs back from its nose
    for t in (.16, .4, .64, .86):
        x, z, W = wallspot(BB[1], BB[2], t)
        for s in (1, -1): B.push(T(s*x, H(12.72), z) @ RY(s*W)); B.box(.46, .3, .06, 0, 0, 0, .02, 'grey'); B.cube(.36, .2, .03, 0, 0, .02, 'glass'); B.box(.46, .035, .24, 0, .2, .12, .01, 'grey', RX(.35)); [B.cyl(.014, .06, e, .17, .02, 'x', 6, .002, 'dark') for e in (-.16, .16)]; B.pop()
    B.box(.62, .3, .06, 0, H(12.72), 22.52, .02, 'grey'); B.cube(.52, .2, .03, 0, H(12.72), 22.54, 'glass'); B.box(.62, .035, .24, 0, H(12.92), 22.64, .01, 'grey', RX(.35))
    for s in (1, -1): B.tube([(s*.58, H(13.45), 22.53), (s*2.12, H(12.95), 20.45)], .028, 5, 'grey'); B.tube([(s*2.11, SP+.95, 20.4), (s*2.11, SP+.95, 13.4)], .022, 5, 'grey')
    B.tube([(-.58, H(13.45), 22.54), (.58, H(13.45), 22.54)], .028, 5, 'grey')
    fit(B, BB, SP, CP-.1, [(0, .1, 'd'), (0, .24, 's'), (0, .38, 'g'), (0, .5, 's'), (0, .64, 'd'), (0, .78, 's')])
    B.push(T(0, SP, 13.3) @ RY(pi)); B.door(-.9, .1, 0, 'z+', .68, 1.6); [B.port(e, 1.4, 0, 'z+', .15) for e in (.1, .9)]; B.pop()
    for sg in (1, -1):
        s = side(SW, sg); shield(B, s, SP-.11, SP+1.12, every=.9); lifebuoy_(B, sg*3.34, SP+.6, 15.7, sg)
        # flag lockers and the Carley's box on her after corners, the lattice of posts under her wings
        B.push(T(sg*2.95, SP+.68, 12.85) @ RY(sg*2.2)); B.box(1.0, 1.25, .42, 0, .1, .28, .02, 'grey'); [B.cube(1.02, .04, .03, 0, v, .5, 'dark') for v in (-.2, .1, .4)]; B.box(1.06, .06, .5, 0, .76, .28, .02, 'grey'); B.pop()
        flagbag(B, sg*2.75, SP, 14.9, 1.3) if False else B.locker(sg*2.72, SP, 14.6, 1.2, .8, .42, sg*pi/2, 'grey')
        for x, z in ((3.1, 17.4), (3.15, 15.4)): B.tube([(sg*x, U(x, z), z), (sg*x, SP-.1, z)], .055, 8, 'grey')
        B.tube([(sg*3.1, MY(13)+.0, 13.6), (sg*3.1, SP-.1, 13.6)], .06, 8, 'grey'); [bracket(B, (sg*2.0, z), (sg*3.2, z), SP-.1, .6, .05) for z in (17.0, 15.6, 14.2)]
        # the searchlight sponson high on her wall, on two bent posts
        c = (2.45, 15.3); r = .66; o = [(2.05, 14.55)]+[(c[0]+r*math.sin(t), c[1]+r*math.cos(t)*1.15) for t in [lerp(pi*.93, .07*pi, i/10) for i in range(11)]]+[(2.05, 16.05)]; v = H(12.95); deck_plate(B, side(o, sg), v, .07); shield(B, side(o, sg), v-.1, v+1.08, every=.7); [B.tube([(sg*2.9, v-.08, 15.3+e), (sg*2.92, v-.7, 15.3+e), (sg*2.7, v-1.1, 15.3+e), (sg*2.1, v-1.5, 15.3+e)], .045, 7, 'grey') for e in (-.22, .22)]; signal_(B, sg*2.55, v, 15.3, sg*pi/2)
        lookout(B, sg*2.8, SP, 17.6, sg*1.1); target_post(B, sg*2.75, SP, 16.6, sg*.9); ready_box(B, sg*2.6, SP, 18.2, .6, .6, .34, sg*.9); hosecoil(B, sg*2.12, SP+1.0, 19.6, sg*pi/2)
        B.stairs((sg*2.35, U(2.4, 15.0)+.02 if False else MY(11)+.02, 11.4), (sg*2.3, U(2.3, 14.7), 13.9), .55); B.stairs((sg*2.5, FC(15)+.02, 16.9), (sg*2.6, SP, 14.6), .5) if False else B.rungs(sg*2.15, FC(16)+.3, SP+.0, 17.8, X_(sg), .38, .32, .1)
        # the voice pipe trunks and the intakes up her walls
        B.box(.34, 1.9, .34, sg*2.95, FC(19)+1.0, 18.9, .03, 'grey'); B.box(.42, .4, .42, sg*2.95, FC(19)+2.1, 18.9, .04, 'grey'); B.box(.3, .34, .5, sg*2.24, H(13.0), 18.3, .03, 'grey'); B.beam((sg*2.14, SP+.2, 18.3), (sg*2.14, H(12.9), 18.3), .1, .16, 'grey'); smoke_(B, sg*2.45, U(2.4, 16.2), 16.2)


def compass(out):
    B = P('Compass_Platform'); B.crease = 24; out.append(B); o = [(2.09, 13.32), (2.09, 20.45), (-2.09, 20.45), (-2.09, 13.32)]; deck_plate(B, o, CP, .08, 'wood')
    w = [(-2.09, 20.45), (-2.09, 13.34), (2.09, 13.34), (2.09, 20.45)][::-1]; shield(B, w, CP-.08, CT, every=.9); windscreen(B, [(-2.09, 20.45), (2.09, 20.45)][::-1], CT, .16, .26, .7); windscreen(B, [(2.09, 20.4), (2.09, 17.0)], CT, .14, .22, .8); windscreen(B, [(-2.09, 17.0), (-2.09, 20.4)], CT, .14, .22, .8)
    dct(B, 0, CP+.75, 15.55); B.lathe([(1.05, 0), (.98, .1), (.95, .75), (0, .75)], 0, CP, 15.55, 'y', 36, 'grey'); finder9(B, 0, CP, 17.55) if False else None
    # the asdic hut, the chart table under its hood, binnacle, pelorus, voice pipes, the torpedo sights at her wings
    B.box(1.5, 1.25, .95, -.95, CP+.63, 18.35, .03, 'grey') if False else None; B.box(1.15, .95, .6, 1.2, CP+.48, 19.95, .03, 'grey'); B.box(1.2, .06, .8, 1.2, CP+1.0, 19.9, .02, 'canvas'); voicepipes(B, -.45, CP, 20.1, 0, 4, 1.1); voicepipes(B, .3, CP, 20.1, 0, 2, 1.1)
    with B.at(T(0, CP, 18.9)): B.prism([(.55, -.5), (.55, .5), (-.55, .5), (-.55, -.5)], 0, .16, 'wood'); B.lathe([(.24, .16), (.24, .2), (.17, .26), (.15, 1.0), (.22, 1.06), (.22, 1.18), (.16, 1.36), (.06, 1.46), (0, 1.47)], ax='y', seg=20, mat='brass'); [B.lathe([(0, -.1), (.07, -.07), (.1, 0), (.07, .07), (0, .1)], q*.32, 1.1, 0, 'y', 12, 'dark') for q in (1, -1)]
    for sg in (1, -1): pelorus(B, sg*1.7, CP, 17.7); target_post(B, sg*1.72, CP, 19.4, sg*.5); lookout(B, sg*1.6, CP, 16.6, sg*1.2) if False else stand_box(B, sg*1.75, CP, 16.7, sg*pi/2, 0); signal_(B, sg*1.65, CP, 13.95, sg*2.0); ready_box(B, sg*1.72, CP, 14.8, .55, .5, .3, sg*pi/2); B.rungs(sg*1.3, SP+.3, CP+1.1, 13.3, 'z-', .36, .32, .1)
    duckboard(B, 0, CP+.01, 19.5, 2.4, .8)


def foremast(out):
    M_ = P('Foremast'); out.append(M_); z0 = 12.35; rk = .115; a0 = MY(12)+.0; at = pole(M_, (0, a0, z0), (0, H(27.0), z0-rk*(H(27.0)-a0)), table([(2, .17), (10, .14), (16, .1), (23.2, .045)])); M_.lathe([(.32, 0), (.32, .06), (.22, .12), (0, .12)], 0, a0, z0, 'y', 20, 'grey')
    for sg in (1, -1): b = at(11.6); M_.tube([(sg*1.35, MY(10)+.0, 10.35), (sg*.08, 11.6, b.z-.05)], .075, 8, 'grey'); M_.lathe([(.17, 0), (.17, .04), (0, .04)], sg*1.35, MY(10), 10.35, 'y', 12, 'grey'); [M_.rod((sg*lerp(1.35, .08, t), lerp(MY(10), 11.6, t), lerp(10.35, b.z-.05, t)), (0, lerp(MY(10), 11.6, t), at(lerp(MY(10), 11.6, t)).z), .025, 5, 'grey') for t in (.45, .72)]
    for v, h in ((17.0, 3.0), (13.4, 1.7)): yard_on(M_, v, at(v).z-.1, h, .05)
    w = a0+.6
    while w < 20.4: c = at(w); M_.tube([(-.16, w, c.z+.1), (-.16, w, c.z+.28), (.16, w, c.z+.28), (.16, w, c.z+.1)], .011, 4, 'rail'); w += .36
    v = 12.6; c = at(v); M_.box(.9, .06, .8, 0, v, c.z+.42, .02, 'grey'); lines_on(M_, [(-.42, c.z+.75), (.42, c.z+.75)], v+.02, h=.6, every=.8, wires=1); M_.lathe([(.13, 0), (.13, .22), (.08, .3), (0, .3)], 0, v+.03, c.z+.5, 'y', 14, 'glass')
    # the direction finder's loops at her head, the gaff
    t = at(H(27.0)); M_.ring(.34, .025, 0, t.y+.36, t.z, 'z', 26, 6, 'grey'); M_.ring(.34, .025, 0, t.y+.36, t.z, 'x', 26, 6, 'grey'); c = at(18.6); M_.tube([(0, 18.6, c.z), (0, 19.4, c.z-1.6)], .028, 6, 'grey')


def funnels(out):
    A = P('Boiler_Casing'); A.crease = 26; out.append(A); lo = lambda x, z: U(x, z)-.03; CH = H(7.35)
    for h in ([(1.3, 4.4), (1.3, 10.6), (.95, 11.0)], [(1.25, -5.4), (1.25, 1.6), (.95, 1.9)]):
        m = h+[(-x, z) for x, z in h[::-1]]; A.prism(m, lo, CH, 'grey', bottom=False); footband(A, m, U); A.tube([(x, CH, z) for x, z in m], .03, 5, 'grey', closed=True)
        for s in (1, -1): [louvres(A, s*1.31, CH-.75, CH-.2, z-.45, z+.45, s, 4, 1) if False else A.box(.05, .5, .8, s*1.31, CH-.5, z, .015, 'dark') for z in run_(h[0][1]+1.0, h[1][1]-.6, 1.6)]; [A.box(.03, .04, .84, s*1.345, CH-.7+.12*k, z, .005, 'grey') for s in (1, -1) for z in run_(h[0][1]+1.0, h[1][1]-.6, 1.6) for k in range(5)]
    for n, z, hl, hw, y1, pp in (('Funnel_Fore', 9.0, 1.5, 1.03, H(15.5), ((.0, .1, .72), (2.4, .1, .95), (-2.4, .1, .95), (3.05, .13, .97))), ('Funnel_After', -2.9, 1.42, .97, H(15.05), ((.15, .13, .86), (2.5, .1, .9), (-2.5, .1, .9)))):
        C = P(n); C.crease = 34; out.append(C); plain_funnel(C, z, hl, hw, CH-.02, y1, .118, .34, pp)
    C = out[-2]; siren_(C, .0, H(12.4), 9.75) if False else None; C.beam((0, H(12.1), 9.4), (0, H(12.1), 10.3), .07, .06, 'grey'); siren_(C, .22, H(12.14), 10.2); siren_(C, -.22, H(12.14), 10.2)
    for s in (1, -1): mushroom(A, s*.85, CH, 5.1, .2, .5); mushroom(A, s*.8, CH, 1.2, .2, .5); cowl(A, s*.8, CH, 6.0, 0, .2, 1.0); cowl(A, s*.8, CH, -5.0+.5, 0, .19, .9) if False else None


def plain_funnel(A, z, hl, hw, y0, y1, rake, tilt, pipes, n=48):
    """The British destroyer's funnel: an oval casing raked aft, a narrow black band and a plain lip, a grating of wire over its mouth."""
    ov = [(hw*math.copysign(abs(math.cos(t))**.85, math.cos(t)), hl*math.copysign(abs(math.sin(t))**.9, math.sin(t))) for t in [2*pi*i/n for i in range(n)]]
    R = lambda k, y, ti=0.0: [(x*k, y+ti*(q/hl)*.5, z+q*(1+(k-1)*hw/hl)-(y-y0)*rake) for x, q in ov]
    A.loft([R(1.16, y0-.03), R(1.14, y0+.16), R(1.05, y0+.36), R(1.0, y0+.55), R(1.0, y1-1.2, tilt*.7)], 'grey', caps=False)
    A.loft([R(1.0, y1-1.2, tilt*.7), R(1.0, y1-.1, tilt), R(1.05, y1-.08, tilt), R(1.05, y1, tilt), R(.97, y1+.01, tilt), R(.95, y1-1.6, tilt)], 'black', caps=False); inn = R(.96, y1-1.58, tilt); A.add(inn, [tuple(range(n)), tuple(range(n))[::-1]], 'black'); A.tube(R(1.008, y1-1.2, tilt*.7), .02, 5, 'grey', closed=True)
    for t in (.25, .5, .75): A.tube(R(1.006, lerp(y0+.5, y1-1.2, t), tilt*.5*t), .018, 5, 'grey', closed=True)
    for i in range(0, n, 6): A.beam(R(1.003, y0+.55)[i], R(1.003, y1-1.22, tilt*.7)[i], .045, .01, 'grey')
    r = R(1.0+.12/hw, lerp(y0, y1, .8), tilt*.6); A.tube(r, .013, 4, 'rail', closed=True); [A.rod(R(1.0, lerp(y0, y1, .8), tilt*.6)[i], r[i], .01, 4, 'rail') for i in range(0, n, 6)]
    yy = lambda q: y1+tilt*q*.5; c = lambda q: z+q*hl-(y1-y0)*rake; wd = lambda q: hw*max(.02, 1-abs(q)**2.2)**(1/2.2)
    for q in (-.7, -.35, 0, .35, .7): A.tube([(-wd(q), yy(q), c(q)), (-wd(q)*.5, yy(q)+.12, c(q)), (wd(q)*.5, yy(q)+.12, c(q)), (wd(q), yy(q), c(q))], .022, 5, 'black')
    for x in (-.45, .45): A.tube([(x*hw, yy(q)+.11*(1-abs(q)**3), c(q)) for q in (-.88, -.45, 0, .45, .88)], .02, 5, 'black')
    for a, r_, t in pipes:
        i = min(range(n), key=lambda i: abs((math.atan2(ov[i][0]/hw, ov[i][1]/hl)-a+pi) % (2*pi)-pi)); P_ = lambda y, e=0.0: tuple(Vector(R(1.0, y)[i])+Vector((math.sin(a), 0, math.cos(a)))*(r_+.05+e)); yt = lerp(y0, y1, t)
        A.tube([P_(y0+.4), P_(lerp(y0, yt, .5)), P_(yt)], r_, 10, 'grey'); A.lathe([(r_, 0), (r_+.05, .08), (r_+.05, .22), (r_, .24)], *P_(yt-.05), 'y', 12, 'grey'); [A.box(r_*2+.08, .05, r_*2+.12, *P_(lerp(y0, y1, e)), .01, 'grey', RY(a)) for e in (.3, .55)]
    v = y0+.7; f = lambda y: z-(y-y0)*rake
    while v < y1-1.3: A.tube([(hw-.02, v, f(v)-.17), (hw+.11, v, f(v)-.17), (hw+.11, v, f(v)+.17), (hw-.02, v, f(v)+.17)], .012, 4, 'rail'); v += .34


def waist(out):
    F = P('Waist'); out.append(F); [F.lathe([(1.5, -.04), (1.5, .08), (1.4, .12), (0, .12)], 0, U(0, z), z, 'y', 52, 'grey') for z in (-10.42, -21.14)]
    K_.lines(F, fr(ZB-3.0), fr(-41.5), 1.5, h=.98)
    for sg in (1, -1):
        for x, z, w, l in ((2.6, 8.2, .7, .95), (2.9, -7.2, .7, .95), (2.9, -17.2, .7, .95), (2.9, -24.6, .7, .95)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, r, h in ((4.2, 5.8, .18, .55), (2.0, 11.6, .2, .6), (4.2, -8.6, .18, .55), (4.1, -14.0, .18, .55), (4.0, -20.0, .18, .55), (3.4, -26.0, .2, .6)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (11.0, -5.6, -19.0): bitts_(F, sg*(ME(z)-.48), U(ME(z)-.48, z), z)
        hosereel(F, sg*4.1, U(4.1, -11.0), -11.6, sg*pi/2, .3, .44); reel_(F, sg*3.9, U(3.9, -23), -22.6, 0); lifebuoy_(F, sg*(ME(-13)-.1), U(4, -13)+.6, -13.0, sg); F.box(.5, .2, 6.2, sg*2.15 if False else sg*4.3, U(4.3, -16.8)+.18, -16.6, .06, 'wood') if sg > 0 else None; F.locker(sg*2.5, U(2.5, -6.0), -6.0, 1.0, .7, .45, sg*pi/2, 'grey')
    # the davit that lifts her torpedoes in, by the fore bank
    x, z = -2.6, -6.4; v = U(x, z); F.lathe([(.24, 0), (.24, .06), (.15, .16), (.14, 1.1), (0, 1.1)], x, v, z, 'y', 16, 'grey'); F.tube([(x, v+.9, z), (x+.2, v+2.0, z-.2), (x+.8, v+2.7, z-.8), (x+1.5, v+2.9, z-1.5)], .1, 9, 'grey'); F.rod((x, v+1.0, z), (x+1.1, v+2.75, z-1.1), .03, 5, 'grey')


PF = [(1.0, .9), (1.9, 1.0), (2.45, 1.5), (4.15, 1.5), (4.3, 1.8), (4.3, 3.3), (4.1, 3.7), (2.5, 3.8), (1.9, 4.3), (1.0, 4.35)]
def platform(out):
    """The machine guns' platform athwart her between her funnels, a galley and a pump room under its wings."""
    B = P('MG_Platform'); B.crease = 26; out.append(B); o = PF+[(-x, z) for x, z in PF[::-1]]; deck_plate(B, o, AP, .08)
    for s in (1, -1):
        shield(B, side(PF[2:8], s), AP-.1, AP+1.0, every=.8); lines_on(B, [(s*1.0, .95), (s*1.9, 1.05), (s*2.4, 1.5)], AP, h=.95, every=.9); lines_on(B, [(s*2.45, 3.75), (s*1.9, 4.25), (s*1.0, 4.3)], AP, h=.95, every=.9)
        h = [(2.55, 1.75), (3.95, 1.75), (3.95, 3.4), (2.55, 3.4)]; m = side(h, s); B.prism(m, lambda x, z: U(x, z)-.03, AP-.06, 'grey', bottom=False, top=False) if False else [B.tube([(s*x, U(x, z), z), (s*x, AP-.08, z)], .06, 8, 'grey') for x, z in h]; B.rod((s*2.55, U(2.5, 2)+.1, 1.75), (s*3.95, AP-.12, 1.75), .028, 5, 'grey'); B.rod((s*3.95, U(3.9, 2)+.1, 1.75), (s*2.55, AP-.12, 1.75), .028, 5, 'grey'); B.lathe([(.72, 0), (.72, .04), (0, .04)], s*3.3, AP, 2.5, 'y', 28, 'grey')
        for z in (1.15, 4.1): B.beam((0, AP-.14, z), (s*(1.8), AP-.14, z), .08, .16, 'grey')
        ready_box(B, s*2.35, AP, 1.95+.0, .6, .5, .32, 0); ready_box(B, s*2.35, AP, 3.35, .6, .5, .32, 0); B.rungs(s*1.0, U(1, 4.4)+.3, AP+.0, 4.4, 'z+', .36, .32, .1); B.box(.75, .8, 1.2, s*3.25, U(3.2, 2.6)+.42, 2.55, .04, 'grey')
    h = [(1.3, 1.8), (1.3, 4.2)]; m = h+[(-x, z) for x, z in h[::-1]]; B.prism(m, lambda x, z: U(x, z)-.03, AP-.07, 'grey', bottom=False, top=False); footband(B, m, U); fit(B, h, U, AP-.1, [(0, .3, 'd'), (0, .75, 's')])
    carley(B, 0, AP+.3, 2.6, 1.3, 2.4)


def lamp_tower(out):
    """Between her tubes: the house with her second steering place, the lamp's platform over it, the rangefinder hut at its fore edge."""
    B = P('Lamp_Tower'); B.crease = 26; out.append(B); h = [(.85, -16.5), (1.1, -16.2), (1.1, -14.5), (.85, -14.2)]; m = h+[(-x, z) for x, z in h[::-1]]; B.prism(m, lambda x, z: U(x, z)-.03, LT-.07, 'grey', bottom=False, top=False); footband(B, m, U); fit(B, h, U, LT-.1, [(1, .5, 'd')]); [B.port(.0, U(0, -14)+v, z, d, .15) for v in (1.4, 2.6) for z, d in ((-14.18, 'z+'), (-16.52, 'z-'))]
    f = [(1.1, -13.35), (1.42, -13.8), (1.5, -14.6), (1.25, -15.3), (1.55, -15.9), (1.6, -16.5), (1.35, -17.0), (.8, -17.3)]; o = f+[(-x, z) for x, z in f[::-1]]; deck_plate(B, o, LT, .08); shield(B, o, LT-.1, LT+.98, closed=True, every=.75); [bracket(B, (s*1.1, z), (s*1.45, z), LT-.08, .55, .05) for s in (1, -1) for z in (-14.6, -16.1)]; [bracket(B, (x, z0), (x, z1), LT-.08, .6, .05) for x in (-.5, .5) for z0, z1 in ((-14.2, -13.45), (-16.5, -17.2))]
    B.box(1.7, 1.5, .85, 0, LT+.72, -13.1, .05, 'grey'); B.box(1.78, .05, .95, 0, LT+1.49, -13.1, .02, 'grey'); [B.cube(.34, .2, .03, e, LT+1.05, -12.66, 'glass') for e in (-.5, 0, .5)]; B.lathe([(.4, 0), (.4, .08), (.24, .16), (.22, .9), (.32, 1.0), (.32, 1.06), (0, 1.06)], 0, LT, -16.05, 'y', 22, 'grey'); LAMPS.append((0, LT+1.06, -16.05, 1)); target_post(B, .9, LT, -14.6, 1.2); target_post(B, -.9, LT, -14.6, -1.2); B.rungs(0, U(0, -16.6)+.3, LT+.9, -16.52, 'z-', .36, .32, .1)
    for s in (1, -1): B.locker(s*1.45, U(1.4, -15.4), -15.4, 1.1, .8, .5, s*pi/2, 'grey'); lifebuoy_(B, s*1.14, U(1, -14.9)+1.9, -14.9 if False else -16.0, s) if False else None


HA = [(1.0, -35.5), (1.75, -34.9), (2.25, -33.8), (2.25, -29.6), (1.05, -27.45)]
GA = [(1.7, -35.9), (2.7, -34.6), (3.3, -33.6), (3.4, -32.6), (3.2, -31.6), (2.7, -30.4), (2.3, -29.4), (1.3, -27.7)]
BA = [(1.7, -35.85), (1.75, -36.8), (1.6, -38.1)]
def after_house(out):
    A = P('After_House'); A.crease = 26; out.append(A); m = HA+[(-x, z) for x, z in HA[::-1]]; A.prism(m, lambda x, z: U(x, z)-.03, XD-.06, 'grey', bottom=False, top=False); footband(A, m, U); o = GA+[(-x, z) for x, z in GA[::-1]]; deck_plate(A, o, XD, .09); A.lathe([(1.35, -.03), (1.35, .06), (0, .06)], 0, XD, -33.19, 'y', 44, 'grey')
    fit(A, HA, U, XD-.1, [(1, .5, 's'), (2, .15, 's'), (2, .38, 'd'), (2, .62, 's'), (2, .85, 'g'), (3, .2, 's'), (3, .5, 'd'), (3, .8, 's')]); A.push(T(0, U(0, -35.5)+.08, -35.52) @ RY(pi)); A.door(0, 0, 0, 'z+', .68, 1.6); A.pop(); A.push(T(0, U(0, -27.4), -27.42)); A.port(.6, 1.4, 0, 'z+', .15); A.port(-.6, 1.4, 0, 'z+', .15); A.box(.8, .5, .3, 0, 1.75, .15, .04, 'grey'); A.pop()
    for d in (0, .06):
        V = [(q*x, XD-d+.55*((-35.85-z)/2.25)**1.3, z) for x, z in BA for q in (1, -1)]; F = [(0, 1, 3, 2), (2, 3, 5, 4)]; A.add(V, [f[::-1] for f in F] if d else F, 'deck' if not d else 'grey')
    A.tube([(q*x, XD-.03+.55*((-35.85-z)/2.25)**1.3, z) for q, r in ((1, BA), (-1, BA[::-1])) for x, z in r], .045, 6, 'grey'); [A.side([(-35.4, XD-.1), (-35.4, XD-.7), (-36.6, XD+.0), (-38.0, XD+.44), (-38.0, XD+.5)], .06, x, mat='grey') for x in (-1.3, -.45, .45, 1.3)]
    for s in (1, -1):
        lines_on(A, [(s*(x-.07), z) for x, z in GA], XD, every=1.2, h=.98); shell_racks(A, [(s*(x-.28), z) for x, z in GA[1:6]], XD, .7); [bracket(A, (s*2.25, z), (s*3.2, z), XD-.09, .7, .05) for z in (-33.4, -32.4, -31.4)]; [A.tube([(s*3.2, U(3.2, z), z), (s*3.2, XD-.09, z)], .06, 8, 'grey') for z in (-33.0, -31.6)]
        # Carley floats and lockers on their frames over her deck abreast the mast
        for z, x, w in ((-28.4, 1.75, 1.0), (-27.4+.2, 1.0, .9)): A.box(w, 1.1, .5, s*x, XD+.62, z+.0, .03, 'grey', RY(-s*.5)); [A.box(w+.03, .04, .53, s*x, XD+.62+e, z, .008, 'dark', RY(-s*.5)) for e in (-.3, .3)]
        A.stairs((s*2.95, U(2.9, -28.2)+.02, -28.0), (s*2.45, XD, -29.8), .52) if False else A.rungs(s*2.25, U(2.2, -30)+.3, XD+.8, -30.2, X_(s), .38, .33, .12); winch_(A, s*3.45, U(3.4, -28.6), -28.4, s*pi/2); smoke_(A, s*1.75, U(1.7, -28.0), -27.9) if False else None; lifebuoy_(A, s*2.3, U(2.2, -31.6)+1.7, -31.4, s); [A.lathe([(0, -.55), (.16, -.5), (.2, -.4), (.2, .4), (.16, .5), (0, .55)], s*2.5, U(2.5, z)+.3+.42*k, z, 'z', 16, 'grey') for k, z in ((0, -34.2),)]
    ready_box(A, 1.3, XD, -30.6, .8, .65, .4, 0); ready_box(A, -1.3, XD, -30.6, .8, .65, .4, 0)


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z0 = -28.5; at = pole(M_, (0, XD-.1, z0), (0, H(21.8), z0-1.05), table([(5, .12), (12, .09), (18, .04)])); yard_on(M_, 14.2, at(14.2).z, 1.5, .035)
    for s in (1, -1): M_.tube([(s*.9, XD, -29.6), (s*.05, 11.0, at(11.0).z)], .055, 7, 'grey')
    c = at(H(19.3)); M_.tube([(0, H(18.8), at(H(18.8)).z), (0, H(20.0), c.z-2.0)], .028, 6, 'grey'); w = XD+.5
    while w < 14.6: c = at(w); M_.tube([(-.14, w, c.z+.06), (-.14, w, c.z+.22), (.14, w, c.z+.22), (.14, w, c.z+.06)], .011, 4, 'rail'); w += .36


def boats(out):
    A = P('Boats'); out.append(A)
    # a whaler to port, her motor boat to starboard abreast her fore funnel, a dinghy abreast the after one, each at its davits
    A.whaleboat(3.35, U(3.3, 9)+1.3, 8.9, 7.0, 1.85, .95, yaw=0, cover=False, gripes=(-2.0, 2.0)); davits_(A, 1, 4.55, 8.9, 2.5, U, 1.2, 2.75); davits_(A, -1, 4.55, 8.5, 2.6, U, 1.2, 2.75); seabee(A, -3.35, U(3.3, 8.5)+1.2, 8.5, 7.4, 2.05, 1.2, 0.0)
    [A.side([(z-.07, U(3.3, z)), (z+.07, U(3.3, z)), (z+.05, U(3.3, z)+h), (z-.05, U(3.3, z)+h)], 1.2, s*3.35, mat='grey') for s, z, h in ((1, 6.9, 1.42), (1, 10.7, 1.42), (-1, 6.6, .85), (-1, 10.4, .85))]
    A.whaleboat(-3.45, U(3.4, -3.2)+1.15, -3.2, 5.0, 1.55, .85, yaw=0, cover=True, gripes=(-1.4, 1.4)); davits_(A, -1, 4.5, -3.2, 1.8, U, 1.05, 2.4); [A.side([(z-.07, U(3.3, z)), (z+.07, U(3.3, z)), (z+.05, U(3.3, z)+1.3), (z-.05, U(3.3, z)+1.3)], 1.0, -3.45, mat='grey') for z in (-4.5, -1.9)]
    carley(A, 3.4, U(3.4, -3.4)+.32, -3.2, 1.4, 2.6); A.box(1.0, .16, 2.0, 3.4, U(3.4, -3.4)+.1, -3.2, .02, 'grey')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); F.lathe([(1.35, -.05), (1.35, .06), (0, .06)], 0, U(0, -39.89), -39.89, 'y', 44, 'grey')
    dc_rail(F, 1, 0.0, 0.0, -44.4, -48.9, U, 5)
    for sg in (1, -1):
        dc_thrower(F, sg*2.95, U(2.95, -37.2), -37.0, sg); dc_rack(F, sg*2.35, U(2.3, -38.6)-.02 if False else U(2.4, -35.0), -36.0, 3, sg*pi/2) if False else dc_rack(F, sg*3.0, U(3, -35.0), -34.9, 3, pi/2)
        paravane_(F, sg*2.05, U(2, -44.6)+.55, -44.2, sg*.32, 2.6); [F.box(.5, .4, .1, sg*(2.05+.32*e), U(2, -44)+.2, -44.2+e, .02, 'grey', RY(sg*.32)) for e in (-.7, .7)]
        for x, z, r, h in ((2.2, -41.6, .18, .5), (1.0, -42.6, .18, .5)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (-41.4, -46.6): bitts_(F, sg*(ME(z)-.42), U(ME(z)-.4, z), z)
        smoke_(F, sg*1.35, U(1.3, -47.6), -47.3); reel_(F, sg*2.6, U(2.6, -42.6), -42.9, .4*sg); shell_racks(F, [(sg*1.6, -41.6), (sg*2.4, -40.6)], U(2, -41)-.01) if False else None
        lines_on(F, side([(ME(z)-.12, z) for z in run_(-41.5, -47.6, .8)], sg), lambda x, z: U(x, z)-.01, every=1.3, h=.98)
    S_.capstan(F, 0.0, -42.6, .5); hatch(F, 0, U(0, -37.6), -37.4, .75, 1.0); S_.staff(F, -48.2, 2.8, -.5) if False else F.tube([(.55, U(.5, -48), -48.3), (.55, U(.5, -48)+2.9, -48.8)], .032, 7, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(a, b, sag=.5, r=.009, n=10):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail'); [w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], *f(t), 'z', 7, 'dark') for t in (.045, .06, .94, .955)]
    zz = lambda y: 12.35-.115*(y-MY(12)); zf, za = zz(17.0), -29.2
    for s in (1, -1):
        span((s*2.8, 17.0, zf-.1), (s*1.4, 14.2, za), .55); span((s*1.4, 17.0, zf-.1), (s*.7, 14.2, za), .6); [w.rod((s*3.0*t, 16.9, zf-.1), (s*(2.2+.6*t), SP+1.1, 12.6+.6*t), .007, 3, 'rail') for t in (.35, .55, .75, .92)]
        for dz in (-1.6, .4): w.rod((s*.06, 15.6, zz(15.6)), (s*4.45, U(4.4, 7) if dz < 0 else MY(10), 9.9+dz), .01, 4, 'rail')
        w.rod((s*.05, 12.8, za+.1), (s*3.9, U(3.9, -27), -26.6), .01, 4, 'rail'); w.rod((s*.05, 12.8, za+.1), (s*3.3, XD+.02, -32.2), .01, 4, 'rail')
        for z, y, x in ((8.1, H(14.0), 1.0), (-3.9, H(13.6), .95)): [w.rod((s*x, y, z), (s*4.4, U(4.4, z+e), z+e), .009, 4, 'rail') for e in (-2.4, 2.4)]
    w.tube([(0, lerp(21.6, U(0, 48)+2.6, t)-2.0*t*(1-t), lerp(zz(21.6), 48.7, t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail'); span((0, 21.0, zz(21.0)), (0, 17.4, za-.1), .7); w.tube([(0, lerp(17.0, U(0, -48)+2.7, t)-1.0*t*(1-t), lerp(za-.2, -48.7, t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail')
