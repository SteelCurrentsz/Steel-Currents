"""KMS Z-57, a destroyer of the Type 1944 that was laid down and never finished: 126 m on diesels, four twin 12.8 cm that
could look up at an aeroplane, a twin 5.5 cm in a drum before her bridge, 3.7 and 3 cm in tubs down both sides and one bank
of tubes between two broad bare funnels. A bridge of plain plate as they built at the end of the war: a wheelhouse with its
corners cut under an open bridge, wings carried aft into round tubs on braced posts, the director on a pedestal over her
compass, a mattress aerial on its own pole before a tripod mast.

Modelled for Steel Currents after the class's published plan. Metres: x to port, z ahead of her middle, y up from her
waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from zerstoerer import *
from z57_lines import L, STATIONS, STERN, F0, T0

P.port_seg = 14; P.door_seg = 3
CAM = .02; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME; fr = lambda z: F0-z
def U(x, z): return MD(x, z)
S_ = Ship(L, U, ME, F0); EY = lambda z: U(ME(z), z)
GT, DT, WD, OB, DP, F1, F2, H2, T2, AH, AT, TR = 6.8, 8.75, 8.25, 10.55, 13.0, 5.35, 7.3, 5.6, 7.2, 4.5, 7.7, 3.3
# the roofs: her gun house, the drum, her wings, her open bridge, the director's stage; her fore funnel's two houses; her after funnel's, the tubs before it; her after house, the tower on it; the trunk between her funnels
ZA, ZB_, ZX, ZY, ZT = 40.6, 34.0, -33.8, -42.9, -3.4
W37, W30, V30 = (3.7, 15.9), (3.5, 4.2), (3.4, -9.2)
KINDS = KINDS
SEATS = [('t128z', 'Gun_A', 0, U(0, ZA)+.12, ZA, 0), ('t128z', 'Gun_B', 0, GT+.12, ZB_, 0), ('t128z', 'Gun_X', 0, AH+.12, ZX, pi), ('t128z', 'Gun_Y', 0, U(0, ZY)+.12, ZY, pi), ('tt4g', 'Tubes_1', 0, TR+.1, ZT, 0), ('aa55', 'Flak55_1', 0, DT+.04, 27.8, 0)]
for sg, s in ((1, 'P'), (-1, 'S')): SEATS += [('aa37m', f'Flak37_{s}', sg*W37[0], WD+.04, W37[1], sg*pi/2), ('aa30q', f'Flak30_{s}1', sg*W30[0], F2+.04, W30[1], sg*pi/2), ('aa30q', f'Flak30_{s}2', sg*V30[0], T2+.04, V30[1], sg*pi/2)]
SHEET = {'main': ['t128z'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('aa55', '5.5 cm Gerät 58', 55, .6, 3800, 'aa55', (-.1, 1.57), ['Her twin 5.5 cm in the drum before her bridge.']),
    ('aa37m', '3.7 cm Flak M42', 37, .35, 2800, 'aa37', (-.175, 1.48), ['Her two twin 3.7 cm in the tubs at the after ends of her wings.']),
    ('aa30q', '3 cm Flak 103/38', 30, .2, 2200, 'aa30', (-.175, 1.48), ['And her four quadruple 3 cm, a pair abreast each funnel.'])]}
FIT = dict(seed=57, dense=1.2, bridges=('Bridge', 'Open_Bridge'))
VIEWS = {'bow': ((-46, 18, 100), (0, 4, 18), 32), 'quarter': ((46, 20, -100), (0, 3, -18), 32), 'port': ((158, 9, 0), (0, 7, 0), 46), 'top': ((0, 165, 0), (0, 0, 0), 46),
         'bridge': ((-18, 18, 44), (0, 9.5, 21), 38), 'bridgeaft': ((17, 19, 2), (0, 9.5, 18), 42), 'fcsl': ((15, 14, 66), (0, 6, 44), 42), 'side': ((24, 9, 22), (3, 6.5, 14), 48), 'waist': ((20, 14, 12), (0, 5, -1), 46),
         'mid': ((-22, 15, -26), (0, 6, -11), 42), 'after': ((18, 13, -52), (0, 5, -28), 40), 'stern': ((-13, 11, -76), (0, 2, -52), 44), 'under': ((-22, -8, -78), (0, -2, -51), 34), 'low': ((16, 5, 40), (0, 8, 22), 46), 'funnel': ((-15, 17, 16), (0, 9, 4), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=38, camber=CAM, across=12, paint=lambda z: 'deck'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in (underwater, on_side, forecastle, gun_house, bridge, open_bridge, mast, fore_funnel, waist, after_funnel, after_house, boats, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t128z': 30, 'tt4g': 32})


def both(h): return h+[(-x, z) for x, z in (h[:-1] if abs(h[-1][0]) < 1e-6 else h)[::-1]]
def arc_(x, z, r, a, b, n=14): return [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(a, b, i/n) for i in range(n+1)]]


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); shaft(K, L, 1.9, -2.75, -32.0, 2.1, -2.75, -51.9, -50.6)
    for sg in (1, -1):
        K.push(T(sg*2.0, 0, 0)); y = L.half; rudder(K, [(-3.7, -55.3), (-2.8, -54.9), (-1.6, -54.8), (-1.0, -54.8)], [(-3.7, -57.2), (-2.6, -57.6), (-1.0, -57.6)], .3); K.lathe([(.2, -1.8), (.2, -.7)], 0, 0, -55.8, 'y', 16, 'hull'); K.pop()
    bilge_keel(K, L, -20, 24, y=lambda z: -2.7)


def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); S_.strake(F, 61.0, -62.2, lambda z: EY(z)-.06, .07, .0); S_.strake(F, 59.0, -60.0, lambda z: .9, .02)
    S_.seams(F, -58, 56, EY, .35, 3.6)
    for sg in (1, -1):
        for z in run_(13.0, 55.0, 2.5): S_.scuttle(F, sg, z, 2.75, .15) if int(z*10) % 7 else None
        for z in run_(-57.0, -22.0, 2.5): S_.scuttle(F, sg, z, 1.35, .14) if int(z*10) % 5 else None
        for z in (26.0, 11.0, -11.0, -27.0): F.tube([(sg*(L.half(z, v)+.05), v, z) for v in run_(EY(z)-.12, .6, .4)], .045, 6, 'grey')
        guard(F, sg, -51.8, 1.2, 2.6, 1.3, L, U)
    S_.ladder(F, 24.0, .5, EY(24)-.2); S_.ladder(F, -7.0, .5, EY(-7)-.2); S_.ladder(F, -49.0, .7, EY(-49)-.2); S_.anchor(F, 56.6, 3.9, .78)
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.012) for h in (2.0, 4.0, 6.0, 8.0, 9.6, 10.4)], .05, 7, 'hull')


def forecastle(out):
    F = P('Forecastle'); out.append(F); S_.tackle(F, 55.0, 50.2, 1.3, .9, .6); F.lathe([(2.45, -.1), (2.45, .06), (0, .06)], 0, U(0, ZA), ZA, 'y', 56, 'grey')
    for sg in (1, -1):
        for z, w, r, h in ((52.6, 1.8, .2, .6), (47.6, 2.4, .2, .6), (37.4, 4.2, .22, .65), (32.0, 4.4, .24, .7), (27.0, 4.7, .24, .7), (19.4, 3.4, .22, .7)): mushroom(F, sg*w, U(w, z), z, r, h)
        hatch(F, sg*1.9, U(1.9, 46.2), 46.0, .75, 1.0); hatch(F, sg*4.1, U(4.1, 29.4), 29.4, .75, 1.0); reel_(F, sg*2.4, U(2.4, 48.6), 49.2, .2*sg); reel_(F, sg*4.2, U(4.2, 25.0), 25.0, 0); hosereel(F, sg*3.6, U(3.6, 35.0), 35.0, sg*pi/2, .32, .46)
        paravane_(F, sg*4.2, U(4.2, 21)+.3, 20.6, 0.0, 2.6); smoke_(F, sg*2.95, U(2.95, 31.2), 31.4); lifebuoy_(F, sg*(ME(20)-.2), U(5, 20)+.55, 20.2, sg)
        for z in (45.4, 30.4, 13.4): e = ME(z); bitts_(F, sg*(e-.55), U(e-.5, z), z); F.box(.18, .16, .7, sg*(e-.12), U(e, z)+.08, z+1.2, .03, 'grey')
    hatch(F, 0, U(0, 52.6), 52.4, .7, .9); q = [(3.3, 46.9), (1.8, 47.9), (0, 48.5)]; q += [(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+.5, .035); F.tube([(a, U(a, b)+.5, b) for a, b in q], .03, 5, 'grey')
    [F.beam((a*.98, U(a, b)+.02, b-.45), (a, U(a, b)+.42, b-.04), .04, .06, 'grey') for a, b in ((2.5, 47.4), (1.2, 48.1), (-1.2, 48.1), (-2.5, 47.4))]
    K_.lines(F, fr(61.4), fr(-54.0), 1.5, h=.98); S_.staff(F, 62.3, 3.0, .4)


GH = [(2.57, 24.9), (2.57, 32.4), (2.35, 34.4), (1.55, 35.8), (0, 36.3)]
GP = [(2.68, 25.0), (2.68, 31.4), (2.9, 32.6), (2.9, 34.6), (1.9, 36.2), (0, 36.75)]
def gun_house(out):
    A = P('Gun_House'); A.crease = 26; out.append(A); m = both(GH); A.prism(m, lambda x, z: U(x, z)-.03, GT-.08, 'grey', bottom=False, top=False); footband(A, m, U)
    fit(A, GH, U, GT-.12, [(0, .28, 'd'), (0, .42, 'g'), (0, .55, 's'), (0, .7, 'r'), (0, .84, 's'), (1, .5, 's'), (2, .5, 's')]); o = both(GP); deck_plate(A, o, GT, .1); [lines_on(A, side([(x-.07, z) for x, z in GP[:4]], s), GT, every=1.3, h=.98) for s in (1, -1)]
    A.lathe([(2.3, -.05), (2.3, .06), (0, .06)], 0, GT, ZB_, 'y', 56, 'grey')
    for sg in (1, -1): [bracket(A, (sg*a, z), (sg*b, z), GT-.1, .7, .05) for a, b, z in ((2.5, 2.82, 33.0), (2.2, 2.7, 34.6))]; ready_box(A, sg*2.2, GT, 30.4, .8, .6, .38, sg*pi/2); ready_box(A, sg*2.45, U(2.9, 28)+.02, 31.0, .7, .6, .4, 0) if False else None; lifebuoy_(A, sg*2.66, GT-1.0, 26.6, sg)
    # the drum her twin 5.5 cm stands in, its shield flared over it
    D_ = P('Flak_Drum'); D_.crease = 30; out.append(D_); z = 27.8; D_.lathe([(2.0, GT-.02), (2.0, DT-.1), (2.12, DT-.02)], 0, 0, z, 'y', 52, 'grey'); D_.lathe([(2.12, DT-.03), (2.12, DT), (0, DT)], 0, 0, z, 'y', 52, 'deck'); D_.lathe([(2.02, 0), (2.02, .16)], 0, GT, z, 'y', 52, 'dark')
    a = [t for t in [2*pi*k/44 for k in range(44)] if abs((t-pi+pi) % (2*pi)-pi) > .35]; a = [t for t in a if t > pi]+[t+2*pi for t in a if t < pi]; shield(D_, [(2.12*math.sin(t), z+2.12*math.cos(t)) for t in a], DT-.04, DT+.92, every=.9)
    for sg in (1, -1): D_.push(T(0, 0, z) @ RY(sg*1.75)); D_.rungs(0, GT+.3, DT+.7, 2.02, 'z+', .42, .33, .12); D_.pop(); D_.push(T(0, 0, z) @ RY(sg*.7)); D_.port(0, GT+1.2, 2.0, 'z+', .15); D_.pop(); [ready_box(D_, sg*1.45*math.sin(t), DT, z+1.45*math.cos(t)-.0, .6, .5, .3, sg*(t+pi)) for t in (2.2,)]
    D_.bolts(26, 1.35, 0, DT+.01, z, r=.025); D_.lathe([(1.3, 0), (1.3, .03), (0, .03)], 0, DT, z, 'y', 40, 'grey')


BB = [(1.7, 14.2), (2.6, 15.1), (2.6, 24.6), (2.3, 25.5)]                                                    # the block under her wings
WG = [(1.5, 12.9), (2.5, 14.15)]+arc_(*W37, 1.72, pi-.35, .72, 16)+[(4.72, 18.0), (4.72, 22.3), (4.1, 23.2), (2.62, 23.5), (2.62, 24.7), (2.2, 25.65)]
WH = [(2.2, 16.6), (2.2, 21.3), (1.55, 22.55), (0, 22.8)]                                                    # her wheelhouse
OP = [(2.5, 18.2), (2.62, 21.4), (1.8, 22.95), (0, 23.25)]                                                   # the open bridge over it
def bridge(out):
    B = P('Bridge'); B.crease = 26; out.append(B); m = both(BB); B.prism(m, lambda x, z: U(x, z)-.03, WD-.08, 'grey', bottom=False, top=False); footband(B, m, U); o = both(WG); deck_plate(B, o, WD, .1)
    fit(B, BB, U, WD-.12, [(1, .06, 's'), (1, .15, 'd'), (1, .27, 'G'), (1, .41, 'h'), (1, .52, 's'), (1, .63, 'd'), (1, .74, 's'), (1, .85, 'l'), (1, .94, 'w'), (0, .5, 'g')])
    for sg in (1, -1):
        s = side(WG[1:-3], sg); shield(B, s, WD-.12, WD+1.08, every=.95); windscreen(B, side(WG[-5:-3], sg), WD+1.08, .14, .24, .8); lines_on(B, side(WG[-3:], sg), WD, every=1.0)
        P4 = (18.2, 20.2, 22.4); [bracket(B, (sg*2.6, z), (sg*4.6, z), WD-.1, .55, .05) for z in P4]; [bracket(B, (sg*2.6, z), (sg*(W37[0]+1.2), z), WD-.1, .8, .05) for z in (15.4, 16.6)]
        for z in P4: B.tube([(sg*4.55, U(4.6, z), z), (sg*4.55, WD-.1, z)], .06, 9, 'grey'); B.lathe([(.14, 0), (.14, .04), (0, .04)], sg*4.55, U(4.6, z), z, 'y', 12, 'grey')
        for a, b in zip(P4, P4[1:]): B.rod((sg*4.55, U(4.6, a)+.15, a), (sg*4.55, WD-.25, b), .03, 6, 'grey'); B.rod((sg*4.55, U(4.6, b)+.15, b), (sg*4.55, WD-.25, a), .03, 6, 'grey')
        B.lathe([(.26, 0), (.26, .06), (.16, .12), (.16, WD-.3-U(3.7, 15.9)), (.5, WD-.1-U(3.7, 15.9))], sg*3.7, U(3.7, 15.9), 15.9, 'y', 20, 'grey')      # the post under her tub
        for z in (19.2, 20.9): B.push(T(sg*4.86, WD+.45, z) @ RZ(-sg*pi/2)); raft_flat(B, 0, 0, 0, 1.25, 1.25, .15); B.pop()                              # her floats on the wing's screen
        target_post(B, sg*3.9, WD, 21.7, sg*.8); lookout(B, sg*4.2, WD, 20.2, sg*pi/2); pelorus(B, sg*3.9, WD, 18.9); ready_box(B, sg*2.52, WD, 18.0, .8, .6, .38, sg*pi/2); ready_box(B, sg*2.52, WD, 20.4, .8, .6, .38, sg*pi/2); duckboard(B, sg*3.9, WD, 20.4, .8, 2.0); voicepipes(B, sg*2.5, WD, 21.3, sg*pi/2, 2, 1.1)
        signal_(B, sg*3.3, WD, 22.6, sg*.6); [ready_box(B, sg*(W37[0]+1.25*math.sin(t)), WD, W37[1]+1.25*math.cos(t), .55, .5, .28, sg*t+pi) for t in (pi-.75, pi+.05)] if sg > 0 else [ready_box(B, -(W37[0]+1.25*math.sin(t)), WD, W37[1]+1.25*math.cos(t), .55, .5, .28, -t+pi) for t in (pi-.75, pi+.05)]
        B.lathe([(1.0, 0), (1.0, .03), (0, .03)], sg*W37[0], WD, W37[1], 'y', 32, 'grey'); B.push(T(sg*2.62, 0, 24.0) @ RY(sg*pi/2)); B.pop(); lifebuoy_(B, sg*4.95, WD+.45, 17.7, sg) if False else None; LAMPS.append((sg*4.05, WD+.02, 23.0-.45, sg)) if False else None
    lines_on(B, [(-1.45, 12.95), (1.45, 12.95)], WD, every=1.0)
    # the wheelhouse, its corners cut, her windows round its front; the plotting room abaft it
    w = both(WH); B.prism(w, WD-.01, OB-.08, 'grey', bottom=False, top=False); footband(B, w, WD); fit(B, WH, WD, OB-.12, [(0, .12, 's'), (0, .3, 'd'), (0, .5, 'g')]); [B.tube([(x, v, z) for x, z in outset(w, .015, True)], .024, 5, 'grey', closed=True) for v in (WD+.88, OB-.4)]
    lit_(B, WD+1.42, w, ((0, 2, .64, .98), (1, 2, .05, .95), (2, 2, .06, .96), (3, 2, .04, .94), (4, 2, .05, .95), (5, 2, .02, .36)), .52, .62); B.push(T(0, WD, 16.58) @ RY(pi)); B.door(-.9, .1, 0, 'z+', .7, 1.62); B.port(.4, 1.5, 0, 'z+', .15); B.port(1.3, 1.5, 0, 'z+', .15); B.pop()
    for s in (1, -1): B.stairs((s*3.2, U(3.2, 12.6)+.02, 12.3), (s*2.6, WD, 14.4), .6) if False else B.rungs(s*1.7, U(1.7, 14.2)+.3, WD-.1, 14.18, 'z-', .42, .33, .12)


def open_bridge(out):
    B = P('Open_Bridge'); B.crease = 24; out.append(B); f = both(OP); o = [(2.3, 16.5)]+OP; deck_plate(B, both(o), OB, .1, 'wood'); shield(B, f, OB-.11, OB+1.14, every=.9); windscreen(B, f[1:-1], OB+1.14, .16, .28, .75); [lines_on(B, side([(2.24, 16.55), (2.42, 18.15)], s), OB, every=.9) for s in (1, -1)]; lines_on(B, [(-2.2, 16.55), (2.2, 16.55)], OB, every=1.1)
    [bracket(B, (sg*2.2, z), (sg*2.55, z), OB-.1, .5, .05) for sg in (1, -1) for z in (18.4, 19.8, 21.2)]
    # the pedestal of her director, its stage with a rail round it, the ladder up
    z = 19.0; B.lathe([(1.05, 0), (1.05, .08), (.86, .16), (.8, 1.9), (1.1, DP-OB-.1)], 0, OB, z, 'y', 32, 'grey'); [B.beam((.8*math.sin(k*pi/4+.2), OB+1.2, z+.8*math.cos(k*pi/4+.2)), (1.5*math.sin(k*pi/4+.2), DP-.1, z+1.5*math.cos(k*pi/4+.2)), .05, .09, 'grey') for k in range(8)]; r = ring_of(0, z, 1.72, n=32); deck_plate(B, r, DP, .09); lines_on(B, r+[r[0]], DP, h=.75, every=1.1, wires=2); B.push(T(0, 0, z)); B.rungs(0, OB+.3, DP, -.95, 'z-', .38, .33, .12); B.pop()
    director_dd(B, 0, DP, z, 0.0)
    for sg in (1, -1): target_post(B, sg*1.55, OB, 21.7, sg*.4); lookout(B, sg*2.2, OB, 20.2, sg*pi/2); voicepipes(B, sg*.62, OB, 22.7, pi-sg*.1, 3, 1.05); duckboard(B, sg*1.6, OB, 20.6, .9, 1.8); speaker(B, sg*2.45, OB+.7, 18.6, -sg*pi/2); stand_box(B, sg*1.8, OB, 17.2, pi, 0)
    pelorus(B, 0, OB, 21.7); LAMPS.extend([(s*4.05, WD+.02, 22.65, s) for s in (1, -1)])


MZ = 11.9
def mast(out):
    M_ = P('Foremast'); out.append(M_); rk = .03; at = pole(M_, (0, U(0, MZ), MZ), (0, 26.0, MZ-rk*21.5), table([(4.4, .22), (12, .2), (18, .12), (26, .05)])); M_.lathe([(.4, 0), (.4, .06), (.26, .12), (0, .12)], 0, U(0, MZ), MZ, 'y', 20, 'grey')
    for s in (1, -1): M_.tube([(s*1.75, U(1.75, 13.6), 13.55), (s*.12, 15.4, at(15.4).z+.05)], .085, 9, 'grey'); M_.lathe([(.2, 0), (.2, .05), (0, .05)], s*1.75, U(1.75, 13.6), 13.55, 'y', 14, 'grey')
    # the pole of her search radar before it, the gangway across to it, the mattress
    p = 16.0; M_.lathe([(.3, 0), (.3, .06), (.17, .12), (.15, 15.7-WD)], 0, WD, p, 'y', 20, 'grey'); o = [(.62, 11.3), (.62, 14.8), (.95, 15.2), (.95, 16.8), (.6, 17.1)]; o = both(o); deck_plate(M_, o, 15.75, .08, 'dark'); [lines_on(M_, side([(.58, 11.4), (.58, 14.8), (.9, 15.2), (.9, 16.7)], s), 15.75, h=.85, every=1.1, wires=2) for s in (1, -1)]
    M_.beam((0, 15.62, 11.6), (0, 15.62, 16.9), .1, .16, 'grey'); M_.rod((0, 13.9, p), (0, 15.6, 13.4), .05, 7, 'grey'); [M_.beam((-.55, 15.66, z), (.55, 15.66, z), .05, .09, 'grey') for z in (13.6, 14.6, 15.4, 16.4)]
    M_.lathe([(.34, 0), (.34, .1), (.22, .2), (.18, .7), (.26, .76), (.26, .86), (0, .86)], 0, 15.75, p, 'y', 20, 'grey'); M_.lathe([(.1, 0), (.1, 2.1), (0, 2.12)], 0, 16.5, p, 'y', 12, 'grey'); mattress(M_, 0, 17.65, p+.3, 3.6, 1.9); [M_.beam((q*.7, v, p+.05), (q*.7, v, p+.32), .06, .08, 'grey') for q in (-1, 1) for v in (17.1, 18.2)]; [M_.beam((-.75, v, p+.05), (.75, v, p+.05), .06, .1, 'grey') for v in (17.1, 18.2)]
    # her crosstrees, the small lattice at her truck, the yards
    v = 19.6; c = at(v); o = both([(.4, c.z-1.0), (.8, c.z-.3), (.8, c.z+.9), (.4, c.z+1.5)]); deck_plate(M_, o, v, .07, 'dark'); lines_on(M_, o+[o[0]], v, h=.8, every=1.0, wires=2); [M_.rod((q*.6, v-.06, c.z+e), (0, v-1.3, at(v-1.3).z), .04, 6, 'grey') for q in (-1, 1) for e in (-.6, 1.0)]
    M_.lathe([(.14, 0), (.14, .5), (0, .52)], 0, v, c.z+.75, 'y', 14, 'grey'); M_.push(T(0, v+.95, c.z+.75)); [M_.beam((-.65, e, .1), (.65, e, .1), .035, .035, 'dark') for e in (-.35, -.12, .12, .35)]; [M_.beam((e, -.4, .1), (e, .4, .1), .035, .035, 'dark') for e in (-.6, -.2, .2, .6)]; M_.pop()
    yard_on(M_, 21.6, at(21.6).z-.08, 2.6, .05); yard_on(M_, 14.2, at(14.2).z-.2, 2.0, .05); M_.lathe([(.1, 0), (.1, .05), (.07, .08), (.07, .24), (0, .3)], 0, 26.0, at(26).z, 'y', 12, 'glass'); [M_.box(.24, .18, .2, 0, w, at(w).z+.24, .03, 'grey') for w in (17.4, 18.4)]
    w = U(0, MZ)+.6
    while w < 21: c = at(w); M_.tube([(-.17, w, c.z-.12), (-.17, w, c.z-.34), (.17, w, c.z-.34), (.17, w, c.z-.12)], .012, 4, 'rail'); w += .36
    c = at(22.4); M_.tube([(0, 22.4, c.z), (0, 23.3, c.z-1.7)], .03, 6, 'grey'); M_.lathe([(.1, 0), (.22, .1), (.24, .3), (.12, .5), (0, .54)], 0, 12.6, p-.42, '-y', 16, 'brass')


FL = [(2.05, 2.9), (2.5, 3.4), (2.5, 9.7), (1.9, 10.4)]
FU = [(1.6, 2.9), (2.05, 3.4), (2.05, 8.4), (1.5, 9.0)]
def fore_funnel(out):
    A = P('Fore_House'); A.crease = 26; out.append(A); m = both(FL); A.prism(m, lambda x, z: U(x, z)-.03, F1-.06, 'grey', bottom=False, top=False); footband(A, m, U); deck_plate(A, both([(2.15, 2.75), (2.62, 3.3), (2.62, 9.8), (1.95, 10.55)]), F1, .08)
    fit(A, FL, U, F1-.1, [(1, .08, 'd'), (1, .24, 'G'), (1, .47, 'G'), (1, .68, 's'), (1, .84, 'd'), (2, .5, 's')]); u = both(FU); A.prism(u, F1-.01, F2-.08, 'grey', bottom=False, top=False); footband(A, u, F1); fit(A, FU, F1, F2-.1, [(1, .12, 'g'), (1, .34, 's'), (1, .55, 'G'), (1, .82, 's')])
    q = [(1.5, 1.7), (2.6, 2.75)]+arc_(*W30, 1.62, pi-.55, -.55, 20)+[(2.2, 6.4), (2.2, 8.5), (1.6, 9.15)]; deck_plate(A, both(q), F2, .09)
    for s in (1, -1):
        shield(A, side(q[1:22], s), F2-.12, F2+1.0, every=.9); lines_on(A, side([(2.12, 6.5), (2.12, 8.5), (1.55, 9.08)], s), F2, every=1.0); x, z = W30; v = U(x, z); A.lathe([(.3, 0), (.3, .06), (.2, .12), (.2, F2-v-.5), (.7, F2-v-.1)], s*x, v, z, 'y', 24, 'grey'); [bracket(A, (s*2.05, z+e), (s*(x+1.0), z+e), F2-.1, .7, .05) for e in (-.75, .75)]
        A.lathe([(1.0, 0), (1.0, .03), (0, .03)], s*x, F2, z, 'y', 32, 'grey'); [ready_box(A, s*(x+1.18*math.sin(t)), F2, z+1.18*math.cos(t), .55, .5, .28, s*(t+pi)) for t in (.2, pi-.2)]; A.push(T(s*(x+1.72), F2+.42, z) @ RZ(-s*pi/2)); raft_flat(A, 0, 0, 0, 1.0, 1.35, .15) if False else None; A.pop(); lifebuoy_(A, s*(x+1.66), F2+.42, z, s)
        for e in (2.55,): A.push(T(s*1.5, F2+.4, 1.98)); A.pop()
        A.rungs(s*1.1, U(1.1, 2.9)+.3, F2-.1, 2.88, 'z-', .42, .33, .12); lines_on(A, side([(2.54, 3.4), (2.54, 9.8)], s), F1, every=1.3, h=.95) if False else None
    lines_on(A, [(-1.45, 1.76), (1.45, 1.76)], F2, every=1.0); lines_on(A, [(-1.5, 9.1), (1.5, 9.1)], F2, every=1.0); [bracket(A, (s*.9, 2.9), (s*.9, 1.8), F2-.1, .7, .05) for s in (1, -1)]
    C = P('Funnel_Fore'); C.crease = 34; out.append(C); funnel_(C, 5.75, 2.3, 1.75, F2-.02, 12.2, .07, .5, cap=0, uptakes=((-.5, 0), (.05, 0), (.55, 0))); [siren_(C, s*.7, 10.0, 8.3) for s in (1, -1)]; [C.beam((s*.7, 9.96, 7.4), (s*.7, 9.96, 8.35), .07, .06, 'grey') for s in (1, -1)]


def thrower_(F, sg, x, z, U):
    """A depth charge thrower on its frame, its charge on the arbor laid out over her side."""
    v = U(x, z); F.box(.8, .06, .72, sg*x, v+.03, z, .01, 'grey'); [F.beam((sg*(x+a), v+.05, z+b), (sg*(x+a*.4), v+.78, z+b*.6), .06, .06, 'grey') for a in (-.32, .32) for b in (-.28, .28)]; [F.beam((sg*(x-.3), v+.42, z+b), (sg*(x+.3), v+.42, z+b), .045, .05, 'grey') for b in (-.22, .22)]
    F.push(T(sg*x, v+.72, z) @ RZ(-sg*.62)); F.lathe([(.16, -.25), (.16, .2), (.2, .24), (.2, .32), (0, .32)], 0, 0, 0, 'y', 16, 'grey'); F.pop(); F.lathe([(0, -.4), (.23, -.4), (.26, -.36), (.26, .36), (.23, .4), (0, .4)], sg*(x+.2), v+1.15, z, 'z', 20, 'dark'); [F.ring(.268, .02, sg*(x+.2), v+1.15, z+e, 'z', 20, 4, 'grey') for e in (-.2, .2)]


THROW = [(5.0, .25), (5.0, -2.2), (4.9, -23.6), (4.85, -25.6)]
def waist(out):
    F = P('Waist'); F.crease = 26; out.append(F); m = both([(2.6, -9.6), (2.85, -9.0), (2.85, 1.9), (2.4, 2.9)]); F.prism(m, lambda x, z: U(x, z)-.03, TR-.05, 'grey', bottom=False, top=False); deck_plate(F, m, TR, .06); footband(F, m, U, h=.16); F.lathe([(1.62, -.04), (1.62, .08), (0, .08)], 0, TR, ZT, 'y', 52, 'grey')
    [F.beam((s*2.88, TR-.02, z), (s*2.88, U(2.9, z), z), .05, .06, 'grey') for s in (1, -1) for z in run_(-8.4, 1.4, 1.4)]; mine_rails(F, lambda z: min(3.7, ME(z)-1.65), .6, -58.8, U)
    for sg in (1, -1):
        [thrower_(F, sg, x, z, U) for x, z in THROW]
        for x, z in ((3.3, .8), (4.5, -11.6), (3.3, -20.4)): hatch(F, sg*(x if x > 4 else 4.9), U(4.6, z), z-3.0 if x < 4 else z, .7, .95)
        for x, z, r, h in ((5.2, 2.2, .2, .6), (5.1, -5.4, .2, .6), (5.0, -14.6, .2, .6), (4.9, -19.0, .2, .6), (4.6, -29.4, .2, .6)): mushroom(F, sg*x, U(x, z), z, r, h)
        hosereel(F, sg*5.0, U(5, -9.6), -9.6, sg*pi/2, .32, .46); reel_(F, sg*4.8, U(4.8, -17.4), -17.4, 0); smoke_(F, sg*4.9, U(4.9, -7.4), -7.4); lifebuoy_(F, sg*(ME(-16)-.22), U(5, -16)+.55, -16, sg)
        for z in (-12.6, -31.0): bitts_(F, sg*(ME(z)-.5), U(ME(z)-.5, z), z)


HA = [(2.35, -21.0), (2.75, -20.5), (2.75, -10.2), (2.3, -9.6)]
def after_funnel(out):
    A = P('Midships_House'); A.crease = 26; out.append(A); m = both(HA); A.prism(m, lambda x, z: U(x, z)-.03, H2-.06, 'grey', bottom=False, top=False); footband(A, m, U); g = both([(2.45, -21.15), (2.87, -20.55), (2.87, -10.1), (2.4, -9.5)]); deck_plate(A, g, H2, .08)
    fit(A, HA, U, H2-.1, [(1, .07, 's'), (1, .15, 'd'), (1, .26, 'w'), (1, .36, 'G'), (1, .5, 'l'), (1, .6, 'h'), (1, .7, 's'), (1, .79, 'g'), (1, .89, 'd')]); A.push(T(0, U(0, -21.0)+.1, -21.02) @ RY(pi)); A.door(-.9, 0, 0, 'z+', .7, 1.62); A.port(.5, 1.6, 0, 'z+', .16); A.port(1.4, 1.6, 0, 'z+', .16); A.pop()
    [lines_on(A, side([(2.4, -21.1), (2.8, -20.55), (2.8, -11.0)], s), H2, every=1.35, h=.97) for s in (1, -1)]; lines_on(A, [(-2.4, -21.1), (2.4, -21.1)], H2, every=1.2, h=.97)
    # the tubs of her after 3 cm, a bridge between them over the house
    x, z = V30; q = [(1.2, -10.7), (2.2, -10.6)]+arc_(x, z, 1.62, pi+.5, .1, 20)+[(2.9, -7.75), (2.2, -8.1)]; deck_plate(A, both(q), T2, .09); lines_on(A, [(-1.6, -10.65), (1.6, -10.65)], T2, every=1.0); lines_on(A, [(-2.1, -8.15), (2.1, -8.15)], T2, every=1.1); [A.tube([(s*1.7, H2, b), (s*1.7, T2-.08, b)], .07, 9, 'grey') for s in (1, -1) for b in (-10.3,)]
    for s in (1, -1):
        shield(A, side(q[1:-1], s), T2-.12, T2+1.0, every=.9); v = U(x, z); A.lathe([(.5, 0), (.5, .08), (.36, .16), (.36, T2-v-.7), (.95, T2-v-.1)], s*x, v, z, 'y', 28, 'grey'); A.push(T(s*x, 0, z) @ RY(s*pi/2)); A.rungs(0, v+.3, T2-.7, .38, 'z+', .36, .33, .12); A.pop(); A.lathe([(1.0, 0), (1.0, .03), (0, .03)], s*x, T2, z, 'y', 32, 'grey')
        [ready_box(A, s*(x+1.18*math.sin(t)), T2, z+1.18*math.cos(t), .55, .5, .28, s*(t+pi)) for t in (.5, pi-.3)]; lifebuoy_(A, s*(x+1.66), T2+.42, z, s); A.beam((s*2.2, T2-.16, -9.8), (0, T2-.16, -9.8), .1, .16, 'grey') if s > 0 else A.beam((-2.2, T2-.16, -9.8), (0, T2-.16, -9.8), .1, .16, 'grey')
        ready_box(A, s*2.1, H2, -19.9, 1.0, .9, .6, 0); cowl(A, s*1.9, H2, -20.2+.0, pi, .2, 1.2) if False else mushroom(A, s*2.35, H2, -11.2, .18, .55); [bracket(A, (s*2.75, b), (s*3.3, b), 4.4, .4, .04) for b in ()]; A.tube([(s*2.85, U(2.9, -19.4)+.1, -19.6), (s*2.85, 4.0, -19.6), (s*2.85, 4.7, -20.2), (s*2.85, H2+.5, -20.2)], .08, 9, 'grey')
    C = P('Funnel_After'); C.crease = 34; out.append(C); funnel_(C, -15.0, 3.05, 1.95, H2-.02, 12.4, .09, .6, cap=0, uptakes=((-.6, 0), (-.2, 0), (.2, 0), (.6, 0)))
    # her after searchlight, on its drum abaft the funnel
    A.lathe([(.5, 0), (.5, .1), (.4, .2), (.4, .9), (.55, 1.04), (.95, 1.14)], 0, H2, -19.6, 'y', 26, 'grey'); o = ring_of(0, -19.6, 1.05, n=26); deck_plate(A, o, H2+1.2, .07, 'dark'); lines_on(A, o+[o[0]], H2+1.2, h=.75, every=1.0, wires=2); LAMPS.append((0, H2+1.22, -19.6, 1)); A.push(T(0, 0, -19.6)); A.rungs(0, H2+.25, H2+1.15, -.42, 'z-', .34, .3, .1); A.pop()


AA = [(1.9, -37.9), (2.4, -37.2), (2.4, -23.0), (1.9, -22.2)]
AG = [(2.0, -38.15), (2.95, -37.2), (2.95, -30.6), (2.5, -29.8), (2.5, -22.9), (1.95, -22.05)]
def after_house(out):
    A = P('After_House'); A.crease = 26; out.append(A); m = both(AA); A.prism(m, lambda x, z: U(x, z)-.03, AH-.06, 'grey', bottom=False, top=False); footband(A, m, U, h=.18); deck_plate(A, both(AG), AH, .09); A.lathe([(2.3, -.05), (2.3, .06), (0, .06)], 0, AH, ZX, 'y', 56, 'grey')
    for s in (1, -1):
        for z in run_(-36.4, -24.2, 1.75): scuttle_ = z
        A.push(T(s*2.4, U(2.4, -25)+.08, -25.4) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.45); A.pop(); A.push(T(s*2.4, U(2.4, -35)+.08, -36.0) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.45); A.pop()
        for z in (-24.0, -27.0, -28.4, -31.2, -32.8): A.push(T(s*2.4, 0, z) @ RY(s*pi/2)); A.port(0, 3.75, 0, 'z+', .15); A.pop()
        [bracket(A, (s*2.4, z), (s*2.88, z), AH-.09, .6, .045) for z in (-36.6, -35.0, -33.4, -31.8)]; lines_on(A, side([(2.0, -38.08), (2.88, -37.2), (2.88, -30.6), (2.44, -29.8), (2.44, -22.95), (1.95, -22.12)], s), AH, every=1.35, h=.97); [smoke_(A, s*2.8, U(2.8, z), z) for z in (-29.6, -30.2)]; ready_box(A, s*2.05, AH, -28.0, .8, .6, .38, s*pi/2) if False else None; lifebuoy_(A, s*2.42, 3.6, -34.3, s); hosereel(A, s*2.85, U(2.85, -26.4), -26.4, s*pi/2, .3, .42)
    [raft_flat(A, 0, AH+.2+v, z, 2.7, 1.35, .17) for z in (-27.0, -28.6) for v in (0, .36)]; [A.beam((-1.2, AH+.05, z+e), (1.2, AH+.05, z+e), .08, .1, 'wood') for z in (-27.0, -28.6) for e in (-.35, .35)]
    B = P('After_Tower'); B.crease = 28; out.append(B); z = -24.3; B.lathe([(1.72, -.02), (1.72, AT-AH-.42), (1.95, AT-AH-.1), (0, AT-AH-.1)], 0, AH, z, 'y', 48, 'grey'); B.lathe([(1.74, 0), (1.74, .2)], 0, AH, z, 'y', 48, 'dark'); o = ring_of(0, z, 1.95, n=36); deck_plate(B, o, AT, .09); lines_on(B, o+[o[0]], AT, h=.6, every=1.1, wires=2); director_dd(B, 0, AT, z, pi)
    for a, y in ((.7, 2.0), (-.7, 2.0), (2.4, 2.0), (-2.4, 2.0)): B.push(T(0, AH, z) @ RY(a)); B.port(0, y, 1.71, 'z+', .16); B.pop()
    B.push(T(0, AH, z) @ RY(pi*.5)); B.door(0, .1, 1.70, 'z+', .66, 1.6); B.pop(); B.push(T(0, 0, z) @ RY(-pi*.5)); B.rungs(0, AH+.3, AT+.1, 1.73, 'z+', .42, .33, .2); B.pop(); [B.tube([(1.735*math.sin(t), AH+1.35, z+1.735*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .022, 4, 'grey', closed=True)]


def boats(out):
    A = P('Boats'); out.append(A); boat_(A, 1, 4.35, 10.0, 6.9, 1.95, U, .8, motor=True); boat_(A, -1, 4.4, 10.0, 6.9, 1.9, U, .95, cover=False); [davits_(A, s, 5.35, 10.0, 2.2, U, 1.0, 2.75) for s in (1, -1)]
    [A.box(.7, .6, .8, s*3.25, U(3.2, 11.6)+.32, 11.9, .04, 'grey') or A.lathe([(.22, -.35), (.22, -.3), (.13, -.28), (.13, .28), (.22, .3), (.22, .35)], s*3.75, U(3.2, 11.6)+.4, 11.9, 'x', 16, 'dark') for s in (1, -1)]                   # their winches


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); F.lathe([(2.45, -.1), (2.45, .06), (0, .06)], 0, U(0, ZY), ZY, 'y', 56, 'grey')
    for sg in (1, -1):
        dc_rail(F, sg, 1.35, 1.5, -54.6, -61.4, U, 8); [smoke_(F, sg*.4, U(.4, z), z) for z in (-60.6,)]
        for x, z, r, h in ((3.2, -40.0, .2, .6), (3.0, -47.6, .2, .6), (1.7, -51.4, .18, .5), (.7, -56.4, .18, .5)): mushroom(F, sg*x, U(x, z), z, r, h)
        for z in (-47.4, -57.6): bitts_(F, sg*(ME(z)-.45), U(ME(z)-.4, z), z)
        reel_(F, sg*2.3, U(2.3, -50.4), -50.4, .3*sg); ready_box(F, sg*3.1, U(3.1, -45.6), -45.4, .8, .6, .38, sg*pi/2); cowl(F, sg*2.7, U(2.7, -39), -38.9, pi, .2, 1.0)
    S_.capstan(F, 0, -52.6, .5); hatch(F, 0, U(0, -50.6), -50.6, .8, 1.1); hatch(F, 0, U(0, -54.6), -54.8, .7, .9); S_.staff(F, -62.0, 3.0, -.5)


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(a, b, sag=.5, r=.009, n=10):
        A_, B_ = Vector(a), Vector(b); f = lambda t: A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail'); [w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], *f(t), 'z', 7, 'dark') for t in (.045, .06, .94, .955)]
    zf = MZ-.03*17
    for s in (1, -1):
        span((s*2.4, 21.6, zf-.1), (s*1.5, 12.7, -14.0), .5); span((s*1.2, 21.6, zf-.1), (s*.7, 12.7, -14.2), .6); [w.rod((s*2.6*t, 21.5, zf-.1), (s*(1.3+.9*t), WD+1.1 if False else WD+.05, 13.9+.5*t), .008, 3, 'rail') for t in (.35, .55, .75, .92)]
        w.rod((s*.06, 19.4, zf+.1), (s*5.5, U(5.5, 7.4), 6.9), .011, 4, 'rail')
        for z, y, x in ((5.4, 10.6, 1.72), (-15.6, 11.0, 1.9)): [w.rod((s*x, y, z), (s*(5.4 if z > 0 else 5.2), U(5.2, z+e), z+e), .01, 4, 'rail') for e in ((3.4, -4.2) if z > 0 else (-2.6, 2.6))]
    w.tube([(0, lerp(25.0, U(0, 62.0)+2.8, t)-2.4*t*(1-t), lerp(zf-.2, 62.4, t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')
