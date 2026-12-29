"""Steel Currents: Naval Battles. A Tribal-class destroyer of 1936, as the Cossack and the Eskimo went to war: four twin 4.7-inch in
broad gunhouses, one quadruple bank of tubes, a four-barrelled pom-pom before her tripod mainmast and two four-barrelled
half-inch machine guns between her funnels; a tall bridge with a director and a rangefinder stepped up abaft it.

Off photographs of the class (the Cossack in 1938 above all) and pictures of an older model of one, turned round and set beside
her. Her lines are in tribal_lines.py; what she shares with the H-class in rndd.py and hclass.py, whose waist and boats these
are. Metres: x to port, z ahead of her middle, y over her waterline."""
from rndd import *
from tribal_lines import L, STATIONS, STERN, F0, T0
import yukikaze as yk
import hclass as hc

P.port_seg = 14; P.door_seg = 3
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME; fr = lambda z: F0-z; ZB = L.zb
FC = lambda z: L.upper_y(z); MY = lambda z: L.main_y(z); H = lambda h: h-T0
def U(x, z): return MD(x, z)
S_ = Ship(L, U, ME, F0)
BD, SP, CP, CT, AP, XD, PD = H(11.25), H(11.05), H(13.85), H(15.0), H(7.95), H(9.15), H(11.45)     # B gun's deck, the signal deck, the compass platform, its bulwark, the machine guns' platform, X gun's deck, the pom-pom's
ZA, ZBG, ZX, ZY, ZT, ZP, D = 37.9, 27.7, -35.2, -43.4, -13.2, -21.9, -3.9                      # her guns, her tubes, her pom-pom; how far aft of the H-class's her machinery stands
SEATS = [('qf47t', 'Gun_1', 0, U(0, ZA)+.05, ZA, 0), ('qf47t', 'Gun_2', 0, BD+.05, ZBG, 0), ('qf47t', 'Gun_3', 0, XD+.05, ZX, pi), ('qf47t', 'Gun_4', 0, U(0, ZY)+.05, ZY, pi),
         ('qr4', 'Tubes_1', 0, U(0, ZT)+.12, ZT, pi), ('pom4', 'Pom', 0, PD+.02, ZP, 0), ('vick05', 'MG_P', 3.3, AP+.04, 2.5+D, 1.3), ('vick05', 'MG_S', -3.3, AP+.04, 2.5+D, -1.3)]
SHEET = {'main': ['qf47t'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [('pom4', '2-pdr Mk VIII quad', 40, .7, 2800, 'pom', (-.17, 1.4), ['Her four-barrelled pom-pom, on its own platform before her mainmast.']),
    ('vick05', '0.5" Vickers quad', 12.7, .1, 1400, 'mg', (-.175, 1.4), ['Her two four-barrelled half-inch machine guns, on the platform between her funnels.'])]}
FIT = dict(seed=53, dense=1.25, bridges=('Bridge', 'Compass_Platform'))
VIEWS = {'bow': ((-42, 16, 92), (0, 4, 17), 32), 'bowp': ((38, 15, 90), (0, 4, 18), 32), 'quarter': ((42, 18, -92), (0, 3, -15), 32), 'port': ((146, 9, 0), (0, 7, 0), 46), 'stbd': ((-146, 9, 0), (0, 7, 0), 46), 'top': ((0, 156, 0), (0, 0, .01), 43),
         'bridge': ((15, 16, 42), (0, 8, 20), 38), 'bridgeaft': ((-15, 17, 1), (0, 8.4, 15), 42), 'fcsl': ((13, 14, 62), (0, 5.4, 42), 44), 'gun': ((8, 9.4, 41), (0, 6.6, 31), 42), 'waist': ((19, 14, 13), (0, 4, 0), 46), 'mid': ((-17, 14, -2), (0, 4, -13), 46), 'after': ((15, 13, -16), (0, 5, -28), 44), 'aftb': ((-14, 11, -51), (0, 4, -34), 44),
         'stern': ((-11, 10, -68), (0, 2, -49), 44), 'under': ((-20, -7, -70), (0, -2, -48), 34), 'funnel': ((-11, 16, 11), (0, 8, 2), 44)}
LAMPS = []


def aft_(f, out, d, **k):
    """One of the H-class's builders, with her own decks and heights, `d` metres further along."""
    n = len(out); G = {**f.__globals__, 'L': L, 'U': lambda x, z: U(x, z+d), 'ME': lambda z: ME(z+d), 'MY': lambda z: MY(z+d), 'FC': lambda z: FC(z+d), 'H': H, 'AP': AP, 'P': P, **k}; types.FunctionType(f.__code__, G, f.__name__, f.__defaults__)(out)
    def mv(v): return (v[0], v[1], v[2]+d) if isinstance(v, (tuple, Vector)) and len(v) == 3 and all(isinstance(c, float) or isinstance(c, int) for c in v) else type(v)(mv(c) for c in v) if isinstance(v, (tuple, list)) else v
    for p in out[n:]: p.V = [mv(tuple(v)) for v in p.V]; p.rec = [mv(r) for r in p.rec]


def build():
    out = []; Hu = P('Hull'); top, low, dk = L.shell(Hu, STATIONS, STERN, rows=30); Hu.crease = 40; out.append(Hu); dk(top, lambda z: 'deck', 12); dk(low, lambda z: 'deck'); LAMPS.clear()
    for f in (underwater, on_side, break_, forecastle, gun_house, bridge, compass, foremast): f(out)
    aft_(hc.funnels, out, D); waist(out); aft_(hc.platform, out, D, carley=lambda *a: None); lamp(out); aft_(hc.boats, out, D)
    for f in (after_house, mainmast, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'qf47t': 30, 'qr4': 32, 'vick05': 34, 'pom4': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); shaft(K, L, 1.6, -3.1, -30.0, 2.15, -3.2, -51.4, -50.0)
    rudder(K, [(H(.45), -53.4), (H(1.3), -52.9), (H(2.2), -52.6), (H(2.45), -52.6)], [(H(.45), -54.7), (H(1.2), -55.3), (H(2.5), -55.6)], .3); K.lathe([(.24, H(2.0)), (.24, H(3.2))], 0, 0, -53.8, 'y', 16, 'hull'); bilge_keel(K, L, -19, 19, y=lambda z: -2.95+.0012*z*z, d=.42)


def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); S_.strake(F, 56.0, ZB, lambda z: FC(z)-.02, .035, .0); S_.strake(F, ZB-2.9, -56.4, lambda z: MY(z)-.02, .045, .0); S_.strake(F, 53.6, -55.0, lambda z: 1.2, .02)
    S_.seams(F, ZB+.4, 52, FC, .3, 3.2); S_.seams(F, -54, ZB-4, MY, .3, 3.6)
    for sg in (1, -1):
        for z in run_(12.6, 50.5, 2.1): S_.scuttle(F, sg, z, 3.75, .15) if int(z*10) % 7 else None
        for z in run_(12.6, 47.0, 2.1): S_.scuttle(F, sg, z, 1.75, .15) if int(z*10) % 5 else None
        for z in run_(-53.0, -20.0, 2.0): S_.scuttle(F, sg, z, 1.45, .14) if int(z*10) % 6 else None
        for z in (35.0, 21.6, 2.2, -10.6, -23.0): F.tube([(sg*(L.half(z, v)+.05), v, z) for v in run_((FC(z) if z > ZB else MY(z))-.1, .5, .4)], .045, 6, 'grey')
    S_.ladder(F, 24.4, .5, FC(24)-.2); S_.ladder(F, -12.4, .5, MY(-13)-.2); S_.ladder(F, -45.5, .7, MY(-46)-.2); S_.anchor(F, 51.0, 3.7, .75)
    for sg in (1, -1): guard(F, sg, -51.6, 1.0, 2.5, 1.0, L, U)
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.012) for h in (.95, 1.8, 3.96, 5.6, 7.4, 9.3)], .055, 7, 'hull')


def break_(out): f = types.FunctionType(yk.break_.__code__, {**yk.break_.__globals__, 'ZB': ZB, 'L': L, 'MY': MY, 'FC': FC, 'U': U, 'P': P}); f(out)


def forecastle(out):
    F = P('Forecastle'); out.append(F); S_.tackle(F, 50.6, 45.6, 1.15, .85, .55); F.lathe([(1.62, -.05), (1.62, .06), (0, .06)], 0, U(0, ZA), ZA, 'y', 48, 'grey')
    for sg in (1, -1):
        for z, w, r, h in ((48.2, 1.7, .18, .55), (43.6, 2.4, .2, .6), (34.4, 3.6, .2, .6), (25.0, 4.2, .22, .65), (14.6, 4.4, .22, .65), (53.4, .7, .15, .45)): mushroom(F, sg*w, U(w, z), z, r, h)
        for x, z in ((1.8, 41.0), (4.0, 21.6), (4.0, 31.6)): hatch(F, sg*x, U(x, z), z, .7, .95)
        reel_(F, sg*2.4, U(2.4, 44.6), 44.8, .2*sg); reel_(F, sg*4.1, U(4.1, 27.4), 27.8, pi/2); hosereel(F, sg*4.0, U(4.0, 29.8), 29.8, sg*pi/2, .3, .44)
        for z in (51.4, 40.0, 24.0, 13.4): e = ME(z); bitts_(F, sg*(e-.5), U(e-.5, z), z) if z < 51 else None; F.box(.16, .15, .62, sg*(e-.12), U(e, z)+.08, z+.9, .03, 'grey')
        for z in (29.0, 23.2, 18.4): F.locker(sg*3.7, U(3.7, z), z, 1.15, .84, .5, sg*pi/2, 'grey')
        lifebuoy_(F, sg*(ME(25.6)-.1), U(4, 25.6)+.6, 25.6, sg); shell_racks(F, [(sg*1.7, 35.2), (sg*2.8, 36.4)], U(1.7, 35.5)-.01); paravane_(F, sg*4.35, U(4.3, 17.6)+.45, 17.2, 0, 2.6); [F.box(.4, .3, .1, sg*4.35, U(4.3, 17.6)+.14, 17.2+e, .02, 'grey') for e in (-.7, .7)]
    hatch(F, 0, U(0, 48.8), 48.4, .65, .85); q = [(3.7, 41.6), (1.9, 43.2), (0, 43.7)]; q += [(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+.55, .035); F.tube([(a, U(a, b)+.55, b) for a, b in q], .03, 5, 'grey'); [F.side([(43.6-abs(x)*.55, U(x, 43)), (42.8-abs(x)*.55, U(x, 43)), (43.6-abs(x)*.55, U(x, 43)+.5)], .05, x, mat='grey') for x in (-2.6, -1.3, 0, 1.3, 2.6)]
    K_.lines(F, fr(56.3), fr(ZB+.2), 1.4, h=.98); F.push(T(.42, 0, 0)); S_.staff(F, 56.4, 3.4, .3); F.pop()


GH = [(1.7, 11.9), (1.7, 14.0), (2.3, 14.2), (2.3, 18.5), (3.0, 20.4), (3.0, 30.0), (2.0, 32.3)]                                   # the house B gun and her bridge stand on
GP = [(2.3, 19.0), (3.1, 19.3), (3.1, 23.6), (3.7, 25.0), (4.05, 26.7), (4.05, 28.7), (3.8, 30.2), (3.0, 31.7), (2.3, 32.7)]              # its roof, swelling out round the gun
BL = [(2.3, 32.65), (2.35, 33.5), (2.05, 34.7)]                                                                                       # the plate before it, tilted up against A gun's blast
def gun_house(out):
    A = P('Gun_House'); A.crease = 26; out.append(A); lo = lambda x, z: U(x, z)-.03; m = GH+[(-x, z) for x, z in GH[::-1]]; A.prism(m, lo, BD-.08, 'grey', bottom=False, top=False); footband(A, m, U); A.prism([(1.7, 9.4), (1.7, ZB+.2), (-1.7, ZB+.2), (-1.7, 9.4)], lambda x, z: MY(z)-.03, FC(12)+.02, 'grey', bottom=False)
    fit(A, GH, U, BD-.12, [(3, .3, 's'), (4, .06, 'd'), (4, .18, 's'), (4, .3, 'g'), (4, .43, 's'), (4, .55, 'd'), (4, .68, 's'), (4, .8, 's'), (4, .92, 's'), (5, .5, 's')]); A.push(T(0, U(0, 32.3)+.08, 32.32)); A.door(-.6, 0, 0, 'z+', .68, 1.6); A.port(.55, 1.4, 0, 'z+', .15); A.pop()
    o = GP+[(-x, z) for x, z in GP[::-1]]; deck_plate(A, o, BD, .1); A.lathe([(1.62, -.03), (1.62, .06), (0, .06)], 0, BD, ZBG, 'y', 44, 'grey')
    for d in (0, .06):
        V = [(q*x, BD-d+.62*((z-32.65)/2.05)**1.3, z) for x, z in BL for q in (1, -1)]; F = [(0, 1, 3, 2), (2, 3, 5, 4)]; A.add(V, F if d else [f[::-1] for f in F], 'deck' if not d else 'grey')
    A.tube([(q*x, BD-.03+.62*((z-32.65)/2.05)**1.3, z) for q, r in ((1, BL), (-1, BL[::-1])) for x, z in r], .045, 6, 'grey'); [A.side([(31.9, BD-.1), (31.9, BD-.75), (33.0, BD-.02), (34.55, BD+.47), (34.55, BD+.53)], .06, x, mat='grey') for x in (-1.6, -.55, .55, 1.6)]
    for sg in (1, -1):
        g = [(sg*(x-.07), z) for x, z in GP[1:]]; lines_on(A, g, BD, every=1.2, h=.98); shell_racks(A, [(sg*(x-.3), z) for x, z in GP[2:8]], BD, .7); [bracket(A, (sg*3.0, z), (sg*(3.95 if 25.6 < z < 29.6 else 3.5), z), BD-.1, .7, .05) for z in (25.0, 25.9, 26.8, 27.7, 28.6, 29.5)]
        ready_box(A, sg*2.5, BD, 23.4, .8, .7, .4, sg*.75); mushroom(A, sg*1.6, BD, 23.9, .24, .55); A.rungs(sg*3.0, U(3.0, 20.6)+.3, BD+.8, 21.2, X_(sg), .4, .33, .12); [A.tube([(sg*3.05, U(3.0, z), z), (sg*3.05, BD-.1, z)], .07, 8, 'grey') for z in (24.7, 21.9)]
        [A.tube([(sg*3.95, U(3.9, z), z), (sg*3.95, BD-.1, z)], .06, 8, 'grey') for z in (26.8, 28.8)]; A.tube([(sg*3.04, U(3.0, 22.6)+1.0, 29.6), (sg*3.04, U(3.0, 22.6)+1.0, 21.8)], .03, 5, 'grey')


SW = [(2.4, 11.4), (3.4, 12.6), (3.45, 13.6), (3.45, 17.4), (3.0, 18.4), (2.5, 18.95), (2.05, 19.1)]                                       # the signal deck round her bridge
BB = [(2.09, 12.3), (2.09, 20.45), (.56, 22.5)]                                                                                       # her bridge's own walls
def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B); o = SW+[(-x, z) for x, z in SW[::-1]]; deck_plate(B, o, SP, .1)
    m = BB+[(-x, z) for x, z in BB[::-1]]; B.prism([(x, z) for x, z in m], SP-.02, lambda x, z: CP+.02 if z < 21 else H(14.4), 'grey', bottom=False, top=False); footband(B, m, BD)
    # the sloped front over the wheelhouse: its roof rises from its nose back to the platform's screen
    a, b, c = BB[1], BB[2], (2.09, 20.45); nose = H(14.4)
    for q in (1, -1): V = [(q*2.09, CP, 20.45), (q*.56, nose, 22.5), (q*2.09, CT, 20.45)]; B.add(V, [(0, 1, 2)[::q]], 'grey')
    V = [(-2.09, CT, 20.45), (2.09, CT, 20.45), (.56, nose, 22.5), (-.56, nose, 22.5)]; B.add(V, [(0, 1, 2, 3)[::-1]], 'grey'); B.add([(x, y-.03, z) for x, y, z in V], [(0, 1, 2, 3)], 'grey'); B.tube([(2.09, CT, 20.45), (.56, nose, 22.5), (-.56, nose, 22.5), (-2.09, CT, 20.45)], .03, 5, 'grey')
    # the slits of glass in her bullet-proof wheelhouse, each with its hinged shutter; the knuckle line that runs back from its nose
    for t in (.16, .4, .64, .86):
        x, z, W = wallspot(BB[1], BB[2], t)
        for s in (1, -1): B.push(T(s*x, H(13.05), z) @ RY(s*W)); B.box(.46, .3, .06, 0, 0, 0, .02, 'grey'); B.cube(.36, .2, .03, 0, 0, .02, 'glass'); B.box(.46, .035, .24, 0, .2, .12, .01, 'grey', RX(.35)); [B.cyl(.014, .06, e, .17, .02, 'x', 6, .002, 'dark') for e in (-.16, .16)]; B.pop()
    B.box(.62, .3, .06, 0, H(13.05), 22.52, .02, 'grey'); B.cube(.52, .2, .03, 0, H(13.05), 22.54, 'glass'); B.box(.62, .035, .24, 0, H(13.25), 22.64, .01, 'grey', RX(.35))
    for s in (1, -1): B.tube([(s*.58, H(13.8), 22.53), (s*2.12, H(13.3), 20.45)], .028, 5, 'grey'); B.tube([(s*2.11, SP+.95, 20.4), (s*2.11, SP+.95, 12.4)], .022, 5, 'grey')
    B.tube([(-.58, H(13.8), 22.54), (.58, H(13.8), 22.54)], .028, 5, 'grey')
    fit(B, BB, SP, CP-.1, [(0, .1, 'd'), (0, .24, 's'), (0, .38, 'g'), (0, .5, 's'), (0, .64, 'd'), (0, .78, 's')])
    B.push(T(0, SP, 12.28) @ RY(pi)); B.door(-.9, .1, 0, 'z+', .68, 1.6); [B.port(e, 1.4, 0, 'z+', .15) for e in (.1, .9)]; B.pop()
    for sg in (1, -1):
        s = side(SW, sg); shield(B, s, SP-.11, SP+1.12, every=.9); lifebuoy_(B, sg*3.34, SP+.6, 15.7, sg)
        # flag lockers and the Carley's box on her after corners, the lattice of posts under her wings
        B.push(T(sg*3.05, SP+.68, 12.1) @ RY(sg*2.2)); B.box(1.0, 1.25, .42, 0, .1, .28, .02, 'grey'); [B.cube(1.02, .04, .03, 0, v, .5, 'dark') for v in (-.2, .1, .4)]; B.box(1.06, .06, .5, 0, .76, .28, .02, 'grey'); B.pop()
        flagbag(B, sg*2.75, SP, 14.9, 1.3) if False else B.locker(sg*2.72, SP, 14.6, 1.2, .8, .42, sg*pi/2, 'grey')
        for x, z in ((3.1, 17.4), (3.15, 15.4)): B.tube([(sg*x, U(x, z), z), (sg*x, SP-.1, z)], .055, 8, 'grey')
        B.tube([(sg*3.2, FC(13), 12.9), (sg*3.2, SP-.1, 12.9)], .06, 8, 'grey'); [bracket(B, (sg*2.0, z), (sg*3.2, z), SP-.1, .6, .05) for z in (17.0, 15.6, 14.2)]
        # the searchlight sponson high on her wall, on two bent posts
        c = (2.45, 15.3); r = .66; o = [(2.05, 14.55)]+[(c[0]+r*math.sin(t), c[1]+r*math.cos(t)*1.15) for t in [lerp(pi*.93, .07*pi, i/10) for i in range(11)]]+[(2.05, 16.05)]; v = H(13.3); deck_plate(B, side(o, sg), v, .07); shield(B, side(o, sg), v-.1, v+1.08, every=.7); [B.tube([(sg*2.9, v-.08, 15.3+e), (sg*2.92, v-.7, 15.3+e), (sg*2.7, v-1.1, 15.3+e), (sg*2.1, v-1.5, 15.3+e)], .045, 7, 'grey') for e in (-.22, .22)]; signal_(B, sg*2.55, v, 15.3, sg*pi/2)
        lookout(B, sg*2.8, SP, 17.6, sg*1.1); target_post(B, sg*2.75, SP, 16.6, sg*.9); ready_box(B, sg*2.6, SP, 18.2, .6, .6, .34, sg*.9); hosecoil(B, sg*2.12, SP+1.0, 19.6, sg*pi/2)
        B.rungs(sg*2.15, FC(16)+.3, SP+.0, 17.8, X_(sg), .38, .32, .1)
        # the voice pipe trunks and the intakes up her walls
        B.box(.34, 1.9, .34, sg*2.95, FC(19)+1.0, 18.9, .03, 'grey'); B.box(.42, .4, .42, sg*2.95, FC(19)+2.1, 18.9, .04, 'grey'); B.box(.3, .34, .5, sg*2.24, H(13.35), 18.3, .03, 'grey'); B.beam((sg*2.14, SP+.2, 18.3), (sg*2.14, H(13.25), 18.3), .1, .16, 'grey'); smoke_(B, sg*2.45, U(2.4, 16.2), 16.2)


def compass(out):
    B = P('Compass_Platform'); B.crease = 24; out.append(B); o = [(2.09, 12.3), (2.09, 20.45), (-2.09, 20.45), (-2.09, 12.3)]; deck_plate(B, o, CP, .08, 'wood')
    w = [(-2.09, 20.45), (-2.09, 12.32), (2.09, 12.32), (2.09, 20.45)][::-1]; shield(B, w, CP-.08, CT, every=.9); windscreen(B, [(-2.09, 20.45), (2.09, 20.45)][::-1], CT, .16, .26, .7); windscreen(B, [(2.09, 20.4), (2.09, 17.0)], CT, .14, .22, .8); windscreen(B, [(-2.09, 17.0), (-2.09, 20.4)], CT, .14, .22, .8)
    dct(B, 0, CP+1.3, 16.6); B.lathe([(1.08, 0), (1.0, .1), (.95, 1.3), (0, 1.3)], 0, CP, 16.6, 'y', 40, 'grey'); [B.port(.97*math.sin(t), CP+.7, 16.6+.97*math.cos(t), t, .13) for t in (.9, -.9, 2.4)]
    # abaft and above it the rangefinder in its open tub, on a taller trunk
    v = CP+2.35; B.lathe([(.9, 0), (.82, .1), (.78, 1.7), (1.28, 2.15), (1.32, 2.25), (1.32, 2.35), (0, 2.35)], 0, CP, 13.85, 'y', 40, 'grey'); shield(B, ring_of(0, 13.85, 1.32, 0, 2*pi, 32)[:-1], v-.05, v+.82, closed=True, every=.8); finder9(B, 0, v, 13.85); B.rungs(0, CP+.2, v+.6, 13.02, 'z-', .36, .32, .1); B.door(.79, CP+.1, 13.85, 'x+', .56, 1.4)
    # the asdic hut, the chart table under its hood, binnacle, pelorus, voice pipes, the torpedo sights at her wings
    B.box(1.5, 1.25, .95, -.95, CP+.63, 18.35, .03, 'grey') if False else None; B.box(1.15, .95, .6, 1.2, CP+.48, 19.95, .03, 'grey'); B.box(1.2, .06, .8, 1.2, CP+1.0, 19.9, .02, 'canvas'); voicepipes(B, -.45, CP, 20.1, 0, 4, 1.1); voicepipes(B, .3, CP, 20.1, 0, 2, 1.1)
    with B.at(T(0, CP, 18.9)): B.prism([(.55, -.5), (.55, .5), (-.55, .5), (-.55, -.5)], 0, .16, 'wood'); B.lathe([(.24, .16), (.24, .2), (.17, .26), (.15, 1.0), (.22, 1.06), (.22, 1.18), (.16, 1.36), (.06, 1.46), (0, 1.47)], ax='y', seg=20, mat='brass'); [B.lathe([(0, -.1), (.07, -.07), (.1, 0), (.07, .07), (0, .1)], q*.32, 1.1, 0, 'y', 12, 'dark') for q in (1, -1)]
    for sg in (1, -1): pelorus(B, sg*1.7, CP, 17.7); target_post(B, sg*1.72, CP, 19.4, sg*.5); lookout(B, sg*1.6, CP, 16.6, sg*1.2) if False else stand_box(B, sg*1.75, CP, 16.7, sg*pi/2, 0); signal_(B, sg*1.7, CP, 14.9, sg*1.6); ready_box(B, sg*1.75, CP, 12.9, .55, .5, .3, sg*pi/2); B.rungs(sg*1.3, SP+.3, CP+1.1, 12.28, 'z-', .36, .32, .1)
    duckboard(B, 0, CP+.01, 19.5, 2.4, .8)


def foremast(out):
    """Her tripod: the mast at the foot of the break, its two legs stepped aft, the direction finder's loops at her head."""
    M_ = P('Foremast'); out.append(M_); z0, rk = 10.0, .06; a0 = MY(9.9); at = pole(M_, (0, a0, z0), (0, H(28.6), z0-rk*(H(28.6)-a0)), table([(2, .19), (12, .17), (17, .12), (24.6, .045)])); M_.lathe([(.36, 0), (.36, .06), (.24, .12), (0, .12)], 0, a0, z0, 'y', 20, 'grey')
    j = at(14.8)
    for sg in (1, -1):
        f = Vector((sg*1.75, MY(7.6), 7.5)); M_.tube([f, (sg*.1, 14.8, j.z-.05)], .13, 12, 'grey'); M_.lathe([(.26, 0), (.26, .05), (0, .05)], f.x, f.y, f.z, 'y', 14, 'grey'); lg = lambda t: f.lerp(Vector((sg*.1, 14.8, j.z-.05)), t); [M_.rod(lg(t), at(lg(t).y), .035, 6, 'grey') for t in (.42, .7)]
        [M_.tube([(sg*1.75*(1-t)+sg*.1*t, lerp(f.y, 14.8, t), lerp(f.z, j.z, t)), (0, lerp(f.y, 14.8, t), lerp(f.z, j.z, t))], .03, 5, 'grey') for t in (.42, .7)]
    for v, h in ((18.6, 3.1), (15.6, 1.9), (22.0, 1.2)): yard_on(M_, v, at(v).z+.1, h, .05 if v < 20 else .035)
    w = a0+.6
    while w < 22.6: c = at(w); M_.tube([(-.16, w, c.z+.12), (-.16, w, c.z+.3), (.16, w, c.z+.3), (.16, w, c.z+.12)], .011, 4, 'rail'); w += .36
    v = 13.9; c = at(v); o = [(-.6, c.z-.5), (-.6, c.z+.8), (.6, c.z+.8), (.6, c.z-.5)][::-1]; deck_plate(M_, o, v, .06); lines_on(M_, o, v, h=.8, every=.8, wires=2); M_.lathe([(.13, 0), (.13, .22), (.08, .3), (0, .3)], 0, v+.03, c.z+.55, 'y', 14, 'glass')
    t = at(H(28.6)); M_.ring(.36, .025, 0, t.y+.38, t.z, 'z', 26, 6, 'grey'); M_.ring(.36, .025, 0, t.y+.38, t.z, 'x', 26, 6, 'grey'); c = at(20.2); M_.tube([(0, 20.2, c.z), (0, 21.2, c.z-1.9)], .028, 6, 'grey')


def waist(out):
    F = P('Waist'); out.append(F); F.lathe([(1.5, -.04), (1.5, .08), (1.4, .12), (0, .12)], 0, U(0, ZT), ZT, 'y', 52, 'grey'); K_.lines(F, fr(ZB-3.0), fr(-45.0), 1.5, h=.98)
    for sg in (1, -1):
        for x, z, w, l in ((2.9, 4.3, .7, .95), (3.1, -11.0, .7, .95), (3.6, -19.6, .7, .95)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, r, h in ((4.6, 2.0, .18, .55), (2.2, 8.8, .2, .6), (4.6, -10.4, .18, .55), (4.5, -15.4, .18, .55), (4.4, -24.0, .18, .55), (4.2, -31.0, .2, .6)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (7.6, -8.6, -22.0): bitts_(F, sg*(ME(z)-.48), U(ME(z)-.48, z), z)
        hosereel(F, sg*4.5, U(4.5, -12.6), -12.6, sg*pi/2, .3, .44); reel_(F, sg*4.1, U(4.1, -26.4), -26.4, 0); lifebuoy_(F, sg*(ME(-14)-.1), U(4, -14)+.6, -14.0, sg); F.locker(sg*2.9, U(2.9, -9.4), -9.6, 1.0, .7, .45, sg*pi/2, 'grey')
        F.box(.5, .22, 6.6, sg*4.7, U(4.7, -17.0)+.2, -17.2, .06, 'wood') if sg > 0 else None
    # the davit that lifts her torpedoes in, abaft her after funnel
    x, z = -2.9, -9.6; v = U(x, z); F.lathe([(.24, 0), (.24, .06), (.15, .16), (.14, 1.1), (0, 1.1)], x, v, z, 'y', 16, 'grey'); F.tube([(x, v+.9, z), (x+.2, v+2.0, z-.2), (x+.8, v+2.7, z-.8), (x+1.5, v+2.9, z-1.5)], .1, 9, 'grey'); F.rod((x, v+1.0, z), (x+1.1, v+2.75, z-1.1), .03, 5, 'grey')


def lamp(out):
    """Her great lamp, on a pedestal in the middle of the machine guns' platform."""
    B = P('Lamp_Stand'); out.append(B); z = 2.55+D; v = AP+1.35; B.lathe([(.8, AP), (.8, AP+.08), (.55, AP+.18), (.5, v-.3), (.95, v-.04), (.95, v), (0, v)], 0, 0, z, 'y', 30, 'grey'); lines_on(B, ring_of(0, z, .92, 0, 2*pi, 16), v, h=.8, every=.7, wires=2); B.rungs(0, AP+.1, v+.6, z+.5, 'z+', .36, .3, .1); LAMPS.append((0, v, z, 1))


HA = [(1.2, -40.0), (2.2, -39.3), (2.6, -37.9), (2.6, -23.0), (2.3, -20.6), (1.3, -18.5)]
GA = [(2.3, -40.4), (3.1, -39.3), (3.9, -37.6), (4.1, -36.2), (4.1, -34.2), (3.7, -32.6), (3.0, -31.0), (2.9, -21.6), (2.5, -20.2), (1.45, -18.3)]
BA = [(2.3, -40.35), (2.35, -41.2), (2.05, -42.4)]
def after_house(out):
    A = P('After_House'); A.crease = 26; out.append(A); m = HA+[(-x, z) for x, z in HA[::-1]]; A.prism(m, lambda x, z: U(x, z)-.03, XD-.06, 'grey', bottom=False, top=False); footband(A, m, U); o = GA+[(-x, z) for x, z in GA[::-1]]; deck_plate(A, o, XD, .09); A.lathe([(1.62, -.03), (1.62, .06), (0, .06)], 0, XD, ZX, 'y', 48, 'grey')
    fit(A, HA, U, XD-.1, [(1, .5, 's'), (2, .06, 's'), (2, .16, 'd'), (2, .26, 's'), (2, .36, 's'), (2, .46, 'g'), (2, .56, 's'), (2, .66, 'd'), (2, .76, 's'), (2, .88, 's'), (3, .5, 'd'), (4, .5, 's')]); A.push(T(0, U(0, -40.0)+.08, -40.02) @ RY(pi)); A.door(0, 0, 0, 'z+', .68, 1.6); [A.port(e, 1.4, 0, 'z+', .15) for e in (-.8, .8)]; A.pop(); A.push(T(0, U(0, -18.4), -18.48)); [A.port(e, 1.4, 0, 'z+', .15) for e in (-.7, .7)]; A.pop()
    r = lambda z: XD+.42*(max(0, -40.35-z)/2.05)**1.3
    for d in (0, .06):
        V = [(q*x, r(z)-d, z) for x, z in BA for q in (1, -1)]; F = [(0, 1, 3, 2), (2, 3, 5, 4)]; A.add(V, [f[::-1] for f in F] if d else F, 'deck' if not d else 'grey')
    A.tube([(q*x, r(z)-.03, z) for q, w in ((1, BA), (-1, BA[::-1])) for x, z in w], .045, 6, 'grey'); [A.side([(-39.8, XD-.1), (-39.8, XD-.7), (-41.0, XD-.02), (-42.3, XD+.33), (-42.3, XD+.39)], .06, x, mat='grey') for x in (-1.6, -.55, .55, 1.6)]
    for s in (1, -1):
        lines_on(A, [(s*(x-.07), z) for x, z in GA], XD, every=1.3, h=.98); shell_racks(A, [(s*(x-.3), z) for x, z in GA[1:7]], XD, .7); [bracket(A, (s*2.6, z), (s*4.0, z), XD-.09, .8, .05) for z in (-37.0, -36.0, -35.0, -34.0)]; [A.tube([(s*3.95, U(3.9, z), z), (s*3.95, XD-.09, z)], .06, 8, 'grey') for z in (-36.6, -34.2)]
        A.rungs(s*2.6, U(2.6, -30)+.3, XD+.8, -31.6, X_(s), .38, .33, .12); winch_(A, s*3.9, U(3.9, -29.0), -29.0, s*pi/2); lifebuoy_(A, s*2.65, U(2.6, -33.4)+1.7, -33.2, s); A.stairs((s*3.35, U(3.3, -22.6)+.02, -22.6), (s*3.2, XD, -24.9), .55) if False else None
        raft_f(A, s*2.68, U(2.6, -27.2)+1.45, -27.2, s); [A.lathe([(0, -.55), (.16, -.5), (.2, -.4), (.2, .4), (.16, .5), (0, .55)], s*2.9, U(2.9, z)+.25, z, 'z', 16, 'grey') for z in (-38.8, -21.6)]
        for z in (-32.6, -30.0): ready_box(A, s*1.3, XD, z, .8, .65, .4, 0)
        mushroom(A, s*2.2, XD, -28.6, .22, .55)
    # the pom-pom's deckhouse and platform at its fore end, its screen, its rounds' lockers
    h = [(1.9, -27.0), (2.0, -26.6), (2.0, -21.0), (1.5, -20.2)]; m = h+[(-x, z) for x, z in h[::-1]]; A.prism(m, XD-.02, PD-.06, 'grey', bottom=False, top=False); footband(A, m, XD); fit(A, h, lambda x, z: XD, PD-.1, [(1, .2, 'd'), (1, .5, 's'), (1, .8, 's')]); [A.port(e, XD+1.4, -20.17, 'z+', .15) for e in (-.6, .6)]
    o = [(1.95, -27.1), (2.15, -26.4), (2.15, -24.2)]+[(2.25*math.cos(t), ZP+2.25*math.sin(t)) for t in run_(-.29, pi/2, .2)]; o = o+[(-x, z) for x, z in o[::-1] if x > 1e-6]; deck_plate(A, o, PD, .08); k = [p for p in o if p[1] > -24.0]; shield(A, k, PD-.1, PD+1.0, every=.8); [lines_on(A, [(s*2.1, -24.2), (s*2.1, -26.4), (s*1.95, -27.05)], PD, h=.98, every=1.0) for s in (1, -1)]
    [ready_box(A, s*1.6, PD, -25.2, .9, .7, .4, s*pi/2) for s in (1, -1)]; A.rungs(1.0, XD+.2, PD+.8, -27.02, 'z-', .36, .32, .1); [bracket(A, (s*2.0, z), (s*2.2, z), PD-.08, .4, .05) for s in (1, -1) for z in (-22.6, -21.4)]


def raft_f(A, x, y, z, s):
    """A Carley float lashed on edge against the house."""
    from kgv import raft_wall
    raft_wall(A, T(x, y, z) @ RY(s*pi/2), 1.1, 2.1, False)


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z0 = -26.0; at = pole(M_, (0, PD-.02, z0), (0, H(23.4), z0-.4), table([(7, .15), (14, .1), (20, .04)])); M_.lathe([(.3, 0), (.3, .06), (.2, .1), (0, .1)], 0, PD, z0, 'y', 18, 'grey')
    for s in (1, -1): M_.tube([(s*1.5, XD, -28.6), (s*.08, 13.6, at(13.6).z-.05)], .1, 10, 'grey'); M_.lathe([(.22, 0), (.22, .05), (0, .05)], s*1.5, XD, -28.6, 'y', 14, 'grey'); [M_.tube([(s*lerp(1.5, .08, t), lerp(XD, 13.6, t), lerp(-28.6, at(13.6).z-.05, t)), (0, lerp(XD, 13.6, t), at(lerp(XD, 13.6, t)).z)], .03, 5, 'grey') for t in (.4, .68)]
    yard_on(M_, 15.4, at(15.4).z+.08, 1.7, .04); c = at(H(20.4)); M_.tube([(0, H(20.0), at(H(20.0)).z), (0, H(21.4), c.z-2.2)], .028, 6, 'grey'); w = PD+.5
    while w < 15.0: c = at(w); M_.tube([(-.14, w, c.z+.1), (-.14, w, c.z+.26), (.14, w, c.z+.26), (.14, w, c.z+.1)], .011, 4, 'rail'); w += .36


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); F.lathe([(1.62, -.05), (1.62, .06), (0, .06)], 0, U(0, ZY), ZY, 'y', 48, 'grey'); dc_rail(F, 1, 0.0, 0.0, -52.4, -57.1, U, 5)
    for sg in (1, -1):
        dc_thrower(F, sg*3.5, U(3.5, -48.6), -48.6, sg); dc_rack(F, sg*3.55, U(3.5, -46.4), -46.2, 3, pi/2); paravane_(F, sg*2.3, U(2.3, -52.4)+.55, -52.0, sg*.3, 2.6); [F.box(.5, .4, .1, sg*(2.3+.3*e), U(2.3, -52)+.2, -52.0+e, .02, 'grey', RY(sg*.3)) for e in (-.7, .7)]
        for x, z, r, h in ((2.4, -49.6, .18, .5), (1.1, -50.6, .18, .5), (1.6, -46.8, .18, .5)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (-49.8, -54.6): bitts_(F, sg*(ME(z)-.42), U(ME(z)-.4, z), z)
        smoke_(F, sg*1.45, U(1.4, -55.6), -55.3); reel_(F, sg*2.9, U(2.9, -50.4), -50.6, .4*sg); lines_on(F, side([(ME(z)-.12, z) for z in run_(-45.0, -55.8, .9)], sg), lambda x, z: U(x, z)-.01, every=1.3, h=.98); shell_racks(F, [(sg*1.9, -46.0), (sg*2.9, -44.8)], U(2, -45.5)-.01)
    S_.capstan(F, 0.0, -50.4, .5); hatch(F, 0, U(0, -47.4), -47.2, .75, 1.0); F.tube([(.6, U(.5, -56.2), -56.5), (.6, U(.5, -56.2)+3.0, -57.0)], .032, 7, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(a, b, sag=.5, r=.009, n=10):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail'); [w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], *f(t), 'z', 7, 'dark') for t in (.045, .06, .94, .955)]
    zz = lambda y: 10.0-.06*(y-MY(9.9)); zf, za = zz(18.6), -26.2
    for s in (1, -1):
        span((s*2.9, 18.6, zf-.05), (s*1.6, 15.4, za), .6); span((s*1.5, 18.6, zf-.05), (s*.8, 15.4, za), .65); [w.rod((s*3.1*t, 18.5, zf), (s*(2.4+.7*t), SP+1.1, 11.8+.7*t), .007, 3, 'rail') for t in (.3, .5, .7, .9)]
        w.rod((s*.06, 17.0, zz(17.0)), (s*5.0, FC(12), 12.4), .01, 4, 'rail'); w.rod((s*.06, 17.0, zz(17.0)), (s*4.9, U(4.8, 5.4), 5.4), .01, 4, 'rail'); w.rod((s*.05, 14.4, za), (s*2.7, XD+.02, -30.6), .01, 4, 'rail'); w.rod((s*.05, 14.4, za), (s*2.0, PD, -24.4), .01, 4, 'rail')
        for z, y, x in ((4.2, H(14.2), 1.0), (-7.8, H(13.8), .95)): [w.rod((s*x, y, z), (s*4.8, U(4.7, z+e), z+e), .009, 4, 'rail') for e in (-2.4, 2.4)]
    w.tube([(.42*min(1, t*2.2), lerp(23.4, U(0, 56)+3.2, t)-2.2*t*(1-t), lerp(zz(23.4), 56.5, t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail'); span((0, 22.8, zz(22.8)), (0, 19.2, za-.3), .8); w.tube([(.6*min(1, t*2.2), lerp(18.8, U(0, -56)+2.9, t)-1.2*t*(1-t), lerp(za-.3, -56.8, t)) for t in (0, .25, .5, .75, 1)], .008, 4, 'rail')
