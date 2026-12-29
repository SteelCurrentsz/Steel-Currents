"""Steel Currents: Naval Battles. The battleship Musashi as she joined the fleet in 1942: nine
46 cm in three triples, all four of her 15.5 cm triples, six 12.7 cm twins and four of her twelve
25 mm triples in round blast shields, one raked funnel, a tower built like a castle and not a
pagoda, and an aircraft deck over a hangar right aft.

Her plans were burnt. What stands where along her is worked out from two photographs of the
Yamato on her trials in October 1941, the slant of each allowed for; her bridge, her forecastle
and her after end are drawn with the Musashi's own photographs of 1942 and the Yamato's at Kure in
September 1941 to look at, and with sizes published of the class. What no photograph shows is the
game's. Metres: x to port, z ahead of her middle, y over her waterline. The girders of her
catapults and her big searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from musashi_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn, ijn_fine as jf
import random
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z)                                                        # the edge of her weather deck
def U(x, z): return MD(x, z)
D1, D2, D3 = 11.7, 15.6, 19.6                                                       # the roofs of her houses: round everything, round the tower and funnel, the searchlights'
B1, B2, B3, B4, TOP = 22.6, 25.6, 28.7, 31.4, 37.4                                  # up her tower: the platform round its foot, the flag deck, the roof of the compass bridge, the lookouts' balconies, its head
TT = [(53.2, 8.0), (30.5, 11.95), (-63.5, 9.4)]
KINDS = {**jn.KINDS, **jf.KINDS}
S15 = [(0, 15.9, 14.6, 0), (0, 12.7, -47.0, pi), (12.0, 9.4, -19.5, 0), (-12.0, 9.4, -19.5, 0)]
HAG = [(8.75, 13.1, -8.6), (7.5, 15.95, -19.5), (8.75, 13.1, -30.4)]
A3 = [('aa25ts', 7.8, D1, 5.0, 1.2), ('aa25t', 6.9, D2, 1.6, 1.4), ('aa25ts', 14.4, None, -5.4, 1.57), ('aa25ts', 14.2, None, -33.4, 1.57), ('aa25t', 4.6, D2+.2, -36.2, 1.9), ('aa25t', 3.0, 18.9, -42.2, 2.6)]
SEATS = [('t46', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]+[('t155', f'Second_{i+1}', x, v, z, a) for i, (x, v, z, a) in enumerate(S15)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z) in enumerate(HAG): SEATS.append(('h127s', f'Flak_{s}{i+1}', sg*x, v+.03, z, sg*1.57))
    for i, (k, x, v, z, a) in enumerate(A3): SEATS.append((k, f'Triple25_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+(.3 if v is None else .03), z, sg*a))

SHEET = {'main': ['t46'], 'sec': ['t155'], 'aa': [
    ('h127s', '12.7 cm Type 89', 127, 4.0, 6800, 'ha', (-.14, 1.57), ['Six 12.7 cm/40 Type 89 twins in round blast shields, three a side abreast her funnel, the middle', 'pair a deck higher over the wing 15.5 cm.'], 'dp'),
    (('aa25ts', 'aa25t'), '25 mm Type 96', 25, .16, 3000, 'aa', (-.175, 1.396), ['Twelve triple 25 mm Type 96, as she was completed: the six the big guns would sweep in round', 'shields, before her tower and along her deck, the rest open, up her towers.'])]}
FIT = dict(seed=63, dense=1.3, bridges=('Tower_Foot', 'Tower', 'Compass_Bridge', 'Tower_Head', 'After_Tower'))
VIEWS = {'bow': ((-86, 34, 196), (0, 9, 36), 32), 'quarter': ((92, 40, -200), (0, 7, -40), 32), 'port': ((330, 20, 0), (0, 14, 0), 46), 'stbd': ((-330, 20, 0), (0, 14, 0), 46), 'top': ((0, 340, 0), (0, 0, .01), 45), 'abeam': ((-190, 30, -10), (0, 24, -14), 22),
         'bridge': ((-38, 24, 40), (0, 28, 0), 40), 'bridgeaft': ((34, 34, -30), (0, 27, -3), 44), 'tower': ((-24, 38, 28), (0, 33, 0), 34), 'towertop': ((-16, 44, 26), (0, 39, 0), 38), 'towerhead': ((0, 14, 110), (0, 27, 0), 24), 'fcsl': ((30, 24, 134), (0, 7, 84), 42), 'side': ((44, 22, 22), (6, 12, -8), 46),
         'waist': ((-48, 30, -52), (-3, 14, -22), 42), 'funnel': ((34, 38, -36), (0, 22, -23), 44), 'after': ((-30, 32, -78), (0, 17, -42), 42), 'aircraft': ((40, 34, -152), (0, 6, -104), 44), 'stern': ((-34, 12, -160), (0, 3, -118), 38), 'under': ((-52, -18, -150), (0, -5, -100), 34), 'recess': ((60, 9, -128), (14, 6, -106), 26), 'ahead': ((0, 13, 128), (0, 23, 0), 30), 'anchors': ((-34, 10, 150), (-3, 5, 116), 26)}
LAMPS = []
REC = (-97.0, -116.5)                                                                # the long openings in her sides that her boats are run in through


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; recess_cut(H); out.append(H); dk(top, lambda z: 'grey' if z > 92 or z < -78 else 'wood', 16); dk(low, lambda z: 'grey'); LAMPS.clear()
    for f in (recesses, underwater, on_side, forecastle, houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t46': 32, 't155': 34, 'h127s': 34, 'aa25ts': 34})


# ---- her sides aft: the recess a deck high her boats go in through ---------------------------------------------------------------------------
def in_rec(q): z = sum(v[2] for v in q)/len(q); y = sum(v[1] for v in q)/len(q); return REC[1] < z < REC[0] and L.main_y(z) < y < lerp(L.main_y(z), FC(z), 6/8) and all(abs(v[0]) > 1 for v in q)


def recess_cut(H):
    n = len(H.F); keep = [i for i, f in enumerate(H.F) if not in_rec([H.V[k] for k in f])]; H.cut_ = sorted({(round(H.V[k][2], 4)) for i, f in enumerate(H.F) if in_rec([H.V[k] for k in f]) for k in f}, reverse=True)
    for name, v in list(vars(H).items()):
        if isinstance(v, list) and len(v) == n and name not in ('V', 'cut_'): setattr(H, name, [v[i] for i in keep])
    global RZS; RZS = H.cut_


def recesses(out):
    A = P('Boat_Recesses'); out.append(A); lo = lambda z: L.main_y(z); hi = lambda z: lerp(L.main_y(z), FC(z), 6/8); IN = lambda z: L.half(z, lo(z))-3.6; zz = None
    for s in (1, -1):
        e = lambda z, y: (s*L.half(z, y), y, z); i = lambda z, y: (s*IN(z), y, z); G = lambda a, b, m: A.loft([a, b], m, caps=False) if False else None
        def strip(p, q, m, flip): V = p+q; k = len(p); F = [(j, j+1, k+j+1, k+j) for j in range(k-1)]; A.add(V, [f[::-1] if flip else f for f in F], m)
        R = RZS; strip([e(z, lo(z)) for z in R], [i(z, lo(z)) for z in R], 'grey', s < 0); strip([i(z, lo(z)) for z in R], [i(z, hi(z)) for z in R], 'grey', s < 0); strip([i(z, hi(z)) for z in R], [e(z, hi(z)) for z in R], 'grey', s < 0)
        for z, fl in ((R[0], s > 0), (R[-1], s < 0)):
            ys = [lerp(L.main_y(z), FC(z), j/8) for j in range(7)]; V = [e(z, y) for y in ys]+[i(z, ys[-1]), i(z, ys[0])]; A.add(V, [tuple(range(9))[::-1] if fl else tuple(range(9))], 'grey')
        q = [e(z, lo(z)+.02) for z in R]+[e(z, hi(z)-.02) for z in R[::-1]]; A.tube([(x+s*.02, y, z) for x, y, z in q], .055, 6, 'grey', closed=True)
        for z in [lerp(R[0], R[-1], t) for t in (.2, .4, .6, .8)]: x = L.half(z, lo(z)+1)-.35; A.beam((s*x, lo(z), z), (s*x, hi(z), z), .2, .2, 'grey')                       # the pillars that hold the deck up over it
        for z, c in ((lerp(R[0], R[-1], .3), True), (lerp(R[0], R[-1], .72), True)): x = L.half(z, lo(z))-2.05; us.launch(A, s*x, lo(z)+.32, z, 8.6, 2.1, 1.15, cover=c); [A.box(1.7, .3, .24, s*x, lo(z)+.17, z+k, .03, 'dark') for k in (-2.2, 2.2)]
        for t in (.1, .5, .9): z = lerp(R[0], R[-1], t); A.push(T(s*(IN(z)+.02), lo(z)+.1, z) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop(); lamp_(A, s*(IN(z)+.06), hi(z)-.35, z+1.2, s*pi/2) if False else A.box(.1, .16, .26, s*(IN(z)+.06), hi(z)-.4, z+1.0, .02, 'grey')
        A.tube([(s*(IN(z)+.12), hi(z)-.22, z) for z in R], .05, 6, 'grey'); lines_on(A, side([(L.half(z, lo(z))-.14, z) for z in R[::-1]], s), lambda x, z: lo(z), every=1.5)


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(9.6, -66.0, -6.6, 10.4, -92.0, -6.7, ((-89.6, 7.0, 11.0), (-79.0, 8.6, 11.2)), 9.0), q(3.6, -78.0, -7.6, 3.7, -103.6, -7.0, ((-101.2, .9, 4.4),), 10.0)])
    rudder(K, [(-10.2, -109.3), (-8.4, -108.7), (-6.0, -108.4), (-3.4, -108.8)], [(-10.1, -115.2), (-6.4, -116.4), (-3.3, -116.0)], 1.15); K.lathe([(.62, -4.8), (.62, -2.2)], 0, 0, -110.9, 'y', 22, 'hull')                       # her main rudder, and the small one ahead of it
    rudder(K, [(-10.1, -92.6), (-8.4, -92.2), (-6.2, -92.1)], [(-10.0, -96.4), (-8.0, -97.0), (-6.2, -96.8)], .8); K.lathe([(.45, -7.4), (.45, -5.4)], 0, 0, -93.8, 'y', 20, 'hull')
    bilge_keel(K, L, -48, 34, y=lambda z: -8.6+.5*((z+7)/42)**2, d=1.0)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.16):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.5):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.66, -.3), (.74, .04), (.66, .2), (.46, .14), (.4, -.3)], 0, .55, 0, 'z', 24, 'grey'); F.lathe([(.44, .08), (0, .07)], 0, .55, 0, 'z', 16, 'black'); F.beam((0, .6, .18), (0, -1.05, .32), .26, .24, 'dark'); F.side([(.12, -1.35), (.64, -1.3), (.64, -.95), (.12, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .44) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (8.6, 9.8, 10.4, 11.6, 13, 14.6, 16.2, 17.8, 19.2, 20.2)]], .12, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 130.8, i/110) for i in range(111)]], .08, 6, 'grey')                                             # the edge of her deck; the gutter's lip under it
        strake(F, sg, ZB+.1, 129.6, lambda z: sh(z)-.4, .05, 90); strake(F, sg, -96.4, 124, lambda z: L.main_y(z), .035, 80); strake(F, sg, -80, 60, lambda z: 2.3, .035, 60); strake(F, sg, ZB, 60, .55, .05, 80) if False else None
        for i in range(48):                                                                                                                                      # the butts of her plates, one strake's between the next one's
            z = -94+4.4*i; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(L.main_y(z), sh(z)-.4, k/4) for k in range(5)]], .022, 5, 'grey'); z += 2.2; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.2, L.main_y(z), k/5) for k in range(6)]], .022, 5, 'grey')
        for z in (-90, -72, -52, -36, -8, 12, 30, 48, 66, 84, 101):
            v = 1.0; h1 = sh(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for i in range(17): z = 70.2+2.7*i; (scuttle(F, sg, z, sh(z)-1.5) if i % 6 != 4 else None)
        for i in range(13): z = 73.0+2.9*i; (scuttle(F, sg, z, L.main_y(z)-1.3) if i % 5 != 3 else None)
        for i in range(10): z = -94.6+2.3*i; (scuttle(F, sg, z, sh(z)-1.5) if i % 5 != 3 else None)
        for i in range(17): z = -121+2.5*i; (scuttle(F, sg, z, L.main_y(z)-1.4) if i % 6 != 5 else None)
        for z in (104, 92, 80, 62, 40, 22, 4, -14, -34, -56, -74, -88):                                                                                  # waste pipes
            t = sh(z); F.tube([(sg*(L.half(z, t-.7)-.05), t-.7, z)]+[(sg*(L.half(z, v)+.07), v, z) for v in [lerp(t-.8, 1.4, k/8) for k in range(9)]], .055, 6, 'grey')
        for z in (74, 58, 46, 18, -28, -44, -58, -82):                                                                                                       # eyes for the stages, bitts' leads
            F.push(T(sg*(L.half(z, sh(z)-1.0)), sh(z)-1.0, z) @ RY(sg*pi/2)); F.box(.34, .26, .1, 0, 0, .02, .03, 'grey'); F.pop()
        one_anchor(F, sg, 117.4, 6.3)
        for z in (126.0, 121.6): e = ME(z); F.push(T(sg*(e+.02), sh(z)+.05, z) @ RY(-sg*math.atan2(ME(z-.5)-ME(z+.5), 1))); [F.tube([(sg*-.12, 0, k*.95), (sg*-.12, .42, k*.8), (sg*-.1, .66, k*.5), (sg*-.06, .6, k*.24)], .13, 8, 'grey') for k in (-1, 1)]; F.beam((sg*-.1, .06, -1.0), (sg*-.1, .06, 1.0), .3, .16, 'grey'); F.pop()
    v = 7.7; z = F0-L.stem((v+T0)/FT)+.1; F.lathe([(.78, 0), (.78, .05), (.62, .09), (.25, .13), (0, .14)], 0, v, z, 'z', 36, 'brass')                                  # the crest at her stem, a metre and a half across
    for i in range(16): a = 2*pi*i/16; F.push(T(0, v, z+.06) @ RZ(a)); F.box(.16, .5, .05, 0, .45, .0, .02, 'brass'); F.pop()


def barbette(A, i, y0):
    (z, y1), r = TT[i], 7.3; A.lathe([(r, y0-.5), (r, y1-.12), (r+.07, y1-.09), (r+.07, y1-.02), (r-.15, y1), (0, y1)], 0, 0, z, 'y', 88, 'grey'); A.ring(r+.02, .05, 0, y0+.05, z, 'y', 88, 5, 'grey')
    if y1-y0 > 1.3: [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), y1-.14, z+(r+.005)*math.cos(a)), .24, .02, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
    if y1-y0 > 2.5: A.ring(r+.012, .028, 0, lerp(y0, y1, .5), z, 'y', 88, 5, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for i in range(9):                                                                                                                            # the straps between the ribbed plates of her steel deck forward
        x = -4.8+1.2*i; zz = [z for z in [lerp(93, 126, k/20) for k in range(21)] if ME(z) > abs(x)+.6]; F.tube([(x, U(x, z)+.004, z) for z in zz], .018, 4, 'dark') if len(zz) > 2 else None
    for sg in (1, -1):
        zh, xh, zc, xc = 115.6, sg*2.5, 95.6, sg*2.6; n = 34; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.4, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.16, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.6, zc+.85)], .12)
        F.lathe([(.8, 0), (.8, .22), (.6, .4), (.42, .4), (.42, .02), (0, .02)], xh, U(xh, zh), zh+.2, 'y', 28, 'grey')
        for t in (.18, .4, .62): x, z = f(t); F.box(.62, .36, 1.2, x, U(x, z)+.2, z, .05, 'grey'); F.beam((x, U(x, z)+.36, z), (x, U(x, z)+.76, z-.5), .1, .1, 'dark')
        F.box(1.5, .05, 20.4, (xh+xc)/2, U(2.5, 105.8)+.03, 105.8, .02, 'dark', RX(-math.atan2(U(2.5, 116)-U(2.5, 96), 20)))
        x, z = xc, zc; v = U(x, z); F.lathe([(1.45, -.03), (1.45, .1), (1.2, .18), (.98, .34), (.72, .52), (.66, 1.05), (.76, 1.4), (1.05, 1.58), (1.05, 1.76), (.85, 1.9), (0, 1.92)], x, v, z, 'y', 38, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.7*math.cos(a), v+.45, z+.7*math.sin(a)), (x+.8*math.cos(a), v+1.36, z+.8*math.sin(a)), .1, .1, 'grey')
        F.lathe([(.16, 0), (.12, .9), (0, .92)], x+sg*1.8, U(x, z-1.8), z-1.8, 'y', 12, 'grey'); F.handwheel(.32, x+sg*1.8, U(x, z-1.8)+1.0, z-1.8, ax='y', mat='dark', knob=False)
        for z0, w, back, hh in ((92.0, 10.2, 8.5, .75), (68.4, 13.8, 9.5, 1.15)):                                                                       # her two breakwaters, their knees behind
            w = min(w, ME(z0-back)-1.4); q = side([(w, z0-back), (w*.55, z0-back*.42), (.9, z0-.7), (.02, z0)], sg); F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .06); F.tube([(a, U(a, b)+hh, b) for a, b in q], .05, 6, 'grey')
            for (a, b), (c, d) in zip(q, q[1:]):
                for t in (.15, .38, .62, .85):
                    if math.dist((a, b), (c, d)) > 2: x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.04)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.8, .05), (-.8, 0)], .04, 0, mat='grey'); F.pop()
        for z, w, r, hh in ((112.2, 4.4, .36, 1.0), (108.6, 5.9, .32, .9), (102.0, 7.0, .4, 1.05), (99.0, 5.2, .34, .95), (88.0, 5.2, .44, 1.15), (85.4, 8.6, .36, 1.0), (80.8, 4.0, .4, 1.05), (77.6, 11.0, .36, 1.0), (74.8, 7.2, .46, 1.2), (71.4, 3.0, .36, 1.0), (58.8, 14.4, .4, 1.1), (45.4, 15.4, .4, 1.1), (39.2, 9.8, .44, 1.15), (36.6, 14.8, .36, 1.0), (30.2, 12.4, .42, 1.1), (122.4, 2.0, .28, .85)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*9.0, U(9, 82.6), 82.6, 0, .34, 1.8); cowl(F, sg*10.8, U(10.8, 63), 63.0, 0, .36, 1.9); cowl(F, sg*11.6, U(11.6, 40), 40.4, 0, .38, 2.0)
        for x, z, w, l in ((6.4, 105.2, .95, 1.4), (3.4, 89.6, 1.1, 1.6), (8.4, 78.8, .95, 1.4), (11.8, 66.4, .95, 1.4), (12.2, 52.0, 1.0, 1.5), (13.0, 33.8, .95, 1.4)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((7.4, 96.6, .3), (12.4, 73.2, pi/2), (13.8, 48.4, pi/2), (10.6, 25.6, pi/2)): hosereel(F, sg*x, U(x, z), z, sg*a, .46, .7)
        us.paravane(F, sg*13.0, U(13, 57)+.5, 58.0, pi); [F.box(1.6, 1.0, .8, sg*x, U(x, z)+.5, z, .05, 'grey', RY(pi/2)) for x, z in ((13.6, 62.6), (12.4, 44.2), (13.2, 27.4))]; valve(F, sg*8.8, U(8.8, 70)+.75, 70.6, 0, .14, .1, .7)
        for x, z, a in ((9.6, 88.4, .2), (12.8, 38.0, 0)): F.box(1.2, .8, .6, sg*x, U(x, z)+.42, z, .04, 'grey', RY(a))
        K_.davit_boat(F, sg, fr(70.6), True, 9.0, -.35); K_.davit_boat(F, sg, fr(21.0), True, 9.0, -.35)
        raft_flat(F, sg*10.4, U(10.4, 24)+.24, 29.4, 1.5, 2.9, .18); raft_flat(F, sg*14.6, U(14.6, 31)+.24, 29.8, 1.5, 2.9, .18)
    for z, w, l in ((101.2, 1.1, 1.6), (119.4, .9, 1.1), (86.2, 1.2, 1.7), (76.4, 1.1, 1.6), (64.6, 1.1, 1.6)): hatch(F, 0, U(0, z), z, w, l)
    F.box(2.2, 1.1, 1.6, 0, U(0, 97)+.55, 97.4, .08, 'grey'); [F.box(.3, .3, .1, q*.6, U(0, 97)+.7, 98.24, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(129.8), fr(120.0), 1.5); K_.lines(F, fr(117.6), fr(74.6), 1.8); K_.lines(F, fr(66.6), fr(25.0), 1.8)
    K_.gear(F, tuple(fr(z) for z in (106.0, 90.4, 64.2, 44.0, 26.6)), tuple(fr(z) for z in (102.6, 87.6, 61.0, 40.4, 23.6)), (), nets=(), rafts=())
    b = U(0, 129.4); F.tube([(0, b, 129.4), (0, b+7.4, 129.8)], .06, 8, 'grey'); F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, b+7.4, 129.8, 'y', 10, 'grey'); [F.rod((q*.6, b, 128.2), (0, b+3.0, 129.5), .03, 5, 'grey') for q in (-1, 1)]
    barbette(F, 0, FC(53.2)); barbette(F, 1, FC(30.5))


# ---- her houses: the long one everything stands on, drawn in abreast her funnel to let the wing turrets round ------------------------------------------
H1 = [(3.4, -51.0), (5.6, -49.6), (6.6, -44.0), (9.2, -36.4), (9.6, -27.6), (5.4, -25.6), (5.4, -12.8), (9.4, -10.8), (10.0, -4.0), (10.0, 5.0), (9.2, 10.0), (7.2, 16.4), (5.6, 24.4), (2.0, 25.6)]
H2 = [(3.0, -28.6), (4.7, -27.8), (4.9, -24.6), (4.9, -12.6), (5.6, -9.8), (5.6, 3.6), (4.6, 7.2), (2.2, 8.0)]                                  # the next, round her uptakes and the foot of her tower
P2 = [(5.8, -28.0), (5.9, -23.6), (8.3, -21.6), (8.9, -20.4), (8.9, -18.6), (8.3, -17.4), (5.9, -15.2), (6.2, -11.6), (5.8, -9.4), (6.2, -5.2), (8.4, -1.2), (8.8, 1.6), (8.2, 4.2), (5.6, 6.2)]                   # and the deck standing out round it


def houses_(out):
    A = P('Deckhouses'); out.append(A); o = mirror(H1); A.prism(o, lambda x, z: U(x, z)-.06, D1-.05, 'grey', top=False, bottom=False); deck_plate(A, o, D1, .1)
    for v in (lambda x, z: U(x, z)+.12, lambda x, z: 10.2): A.tube([(x*1.002, v(x, z), z) for x, z in o], .035, 5, 'grey', closed=True)
    A.prism(mirror(H2), D1-.02, D2-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(3.1, -28.75)]+P2+[(4.7, 7.7), (2.3, 8.5)]), D2, .1); lines_on(A, whole([(5.6, 6.3), (4.6, 7.6), (2.25, 8.38)]), D2, every=1.3); A.tube([(x*1.003, D1+.08, z) for x, z in mirror(H2)], .035, 5, 'grey', closed=True); A.tube([(x*1.003, 13.7, z) for x, z in mirror(H2)], .026, 5, 'grey', closed=True)
    rng = random.Random(12)
    for i, dv in ((0, (.5,)), (2, (.2, .7)), (3, (.3,)), (5, (.12, .5, .88)), (7, (.4,)), (8, (.25, .8)), (9, (.6,)), (10, (.4,)), (11, (.3, .75))):
        a, b = H1[i], H1[i+1]; y0 = U((a[0]+b[0])/2, (a[1]+b[1])/2)+.12; doors(A, a, b, y0, dv, .74, 1.66); wall_gear(A, a, b, y0, D1-.15, [(t, .55/math.dist(a, b)) for t in dv], rng)
        n = max(2, round(math.dist(a, b)/1.9)); ports(A, a, b, 10.75, [(k+.5)/n for k in range(n) if min(abs((k+.5)/n-t) for t in dv) > .8/math.dist(a, b)], .16)
    for i, dv in ((0, (.5,)), (2, (.15, .85)), (4, (.3, .75)), (5, (.5,))): a, b = H2[i], H2[i+1]; doors(A, a, b, D1+.1, dv, .72, 1.62); wall_gear(A, a, b, D1+.1, D2-.15, [(t, .55/math.dist(a, b)) for t in dv], rng); n = max(2, round(math.dist(a, b)/1.8)); ports(A, a, b, 14.6, [(k+.5)/n for k in range(n)], .16)
    for sg in (1, -1):
        for q in (P2[:8], P2[8:]): lines_on(A, side(q, sg), D2, every=1.3) if q is P2[:8] else None
        shield(A, side(P2[9:], sg), D2-.1, D2+1.02, every=1.1); plated(A, side(P2[9:], sg), D2-.06, D2+.96, 1.5)
        for x, z, xi in ((8.7, 1.2, 5.6), (8.0, -1.8, 5.6), (6.2, -5.0, 5.6), (7.4, 4.6, 5.2)): bracket(A, (sg*xi, z), (sg*x, z), D2-.1, 1.5, .06)
        lines_on(A, side([(9.3, -10.7), (9.9, -4.0), (9.9, 5.0), (9.1, 10.0), (7.4, 15.4)], sg), D1, every=1.5); lines_on(A, side([(5.5, -49.4), (6.5, -44.0), (9.1, -36.4), (9.5, -27.7)], sg), D1, every=1.5)
        # the round-backed trunks that draw her boiler rooms' air down beside her tower and beside her after tower
        for x, z0, z1, h, d in ((11.7, 1.0, 8.6, 3.5, 1), (10.9, -44.6, -38.0, 3.2, -1)):
            y0 = U(x, z0)-.05; w = 1.35; n = 12; R = h-.35; Z = lambda t: (z0 if d > 0 else z1)+d*(z1-z0-R) ; prof = [((z0 if d > 0 else z1), y0), ((z0 if d > 0 else z1), y0+h)]+[(Z(0)+d*R*math.sin(a), y0+h-R+R*math.cos(a)) for a in [pi/2*k/n for k in range(n+1)]]+[(Z(0)+d*R, y0)]
            A.side(prof, 2*w, sg*x, mat='grey'); [A.tube([(sg*(x+e*w), y+(.0 if y > y0 else .02), z) for z, y in prof], .035, 5, 'grey') for e in (-1, 1)]; [A.tube([(sg*(x-w), prof[k][1], prof[k][0]), (sg*(x+w), prof[k][1], prof[k][0])], .02, 4, 'grey') for k in (3, 6, 9, 12)]
            zf = z0 if d > 0 else z1; A.push(T(sg*x, y0+h*.52, zf-d*.02) @ RY(0 if d < 0 else pi)); A.box(2*w-.3, h-.9, .1, 0, 0, .02, .03, 'grey'); [A.cube(2*w-.5, .05, .06, 0, -h*.5+.75+.24*k, .09, 'dark') for k in range(int((h-1.2)/.24))]; A.pop(); A.beam((sg*(x-w), y0+1.4, z0+1.5), (sg*9.4, y0+1.4, z0+1.5), .8, .9, 'grey') if d > 0 else None
            fit_trunk(A, sg, x, w, y0, h, R, z0, z1, d)
        for x, z, r, h in ((7.6, 13.0, .4, 1.1), (4.6, 21.6, .4, 1.05), (3.2, 24.0, .32, .9), (8.8, 1.0, .36, 1.0), (7.0, -34.8, .4, 1.1), (4.8, -46.6, .38, 1.05), (8.4, -36.6, .34, .95)): mushroom(A, sg*x, D1, z, r, h) if z < 18 else None
        cowl(A, sg*6.2, D1, 11.8, 0, .32, 1.7); cowl(A, sg*8.2, D1, -13.0+.8, pi, .3, 1.6) if False else None; hosereel(A, sg*6.4, D1, 9.4, sg*pi/2, .42, .66); hosereel(A, sg*5.8, D1, -40.4, sg*pi/2, .42, .66); hatch(A, sg*8.6, D1, -1.6, .95, 1.4); hatch(A, sg*7.6, D1, -38.2, .95, 1.4); hatch(A, sg*4.0, D1, 11.2, .9, 1.3)
        for x, z in ((9.2, 9.0), (9.4, 2.15), (6.0, -43.0)): ready_box(A, sg*x, D1, z, 1.0, .75, .5, sg*pi/2)
        x, z = 9.1, -2.6; ladderway(A, sg*7.2, -6.6, D1+.03, -4.6, D2-.06) if False else None
        A.stairs((sg*10.75, U(10.7, -3.6), -5.6), (sg*10.75, D1, -1.6), .82); A.box(1.0, .08, 1.0, sg*10.5, D1-.02, -1.1, .02, 'grey'); A.rungs(sg*9.62, U(9.6, -31)+.2, D1-.1, -31.6, 'x+' if sg > 0 else 'x-', .42, .33, .11); A.rungs(sg*5.6, D1+.2, D2-.1, 2.2, 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # the stands of her four 15.5 cm
    for i, (x, v, z, a) in enumerate(S15):
        if i == 0:                                                                                                                                # the block under the forward one, over the crews' shelter
            q = [(3.7, 8.6), (3.7, 14.6), (3.3, 16.2), (1.9, 17.3)]; A.prism(mirror(q), D1-.02, 13.95, 'grey', top=False, bottom=False); deck_plate(A, mirror(q), 14.0, .1); A.tube([(x_*1.003, D1+.07, z_) for x_, z_ in mirror(q)], .032, 5, 'grey', closed=True); ports(A, q[0], q[1], 13.3, (.18, .42, .82), .15); doors(A, q[0], q[1], D1+.1, (.62,), .66, 1.55); ports(A, q[2], q[3], 13.3, (.5,), .15); wall_gear(A, q[0], q[1], D1+.1, 13.9, [(.62, .1)], rng); [A.rungs(s_*3.72, D1+.2, 13.95, 9.4, 'x+' if s_ > 0 else 'x-', .4, .33, .11) for s_ in (1, -1)]
        r = 2.85 if i == 0 else 2.95; b = 14.0 if i == 0 else D1 if i < 2 else U(x, z)-.1; prof = [(r+.25, b-.03), (r+.25, b+.1), (r, b+.35), (r, v-.75), (3.0, v-.2), (3.02, v-.09), (0, v-.09)] if v-b > 1.2 else [(3.15, b-.1), (3.15, v-.2), (3.02, v-.09), (0, v-.09)]
        A.lathe(prof, x, 0, z, 'y', 60, 'grey'); [A.ring(r+.012, .026, x, b+(v-b)*t, z, 'y', 60, 5, 'grey') for t in ((.4, .62) if v-b > 1.4 else ())]
        if i < 2: [A.beam((x+(r+.004)*math.sin(q), b+.36, z+(r+.004)*math.cos(q)), (x+(r+.004)*math.sin(q), v-.78, z+(r+.004)*math.cos(q)), .16, .02, 'grey') for q in [2*pi*(k+.5)/8 for k in range(8)]] if v-b > 1.6 else None
        


def waist(out):
    A = P('Gun_Stands'); out.append(A)
    for sg in (1, -1):
        for i, (x, v, z) in enumerate(HAG):                                                                                                    # each 12.7 cm's pan on its flared stem
            r, b = 2.35, (D1 if i != 1 else D2); deep = v-b
            prof = [(.7, b-1.5), (1.95, b-.12), (1.95, v-.55), (r-.12, v-.14), (r, v-.1), (r, v), (0, v)] if i != 1 else [(1.25, b-.02), (1.25, v-.3), (r-.25, v-.13), (r, v-.1), (r, v), (0, v)]
            A.lathe(prof, sg*x, 0, z, 'y', 52, 'grey'); A.lathe([(r-.03, .004), (0, .004)], sg*x, v, z, 'y', 52, 'deck'); shield(A, ring_of(sg*x, z, r, 0, 2*pi, 30)[:-1], v-.05, v+.17, closed=True, every=1.2)
            if i != 1: A.push(T(sg*x, b+.05, z) @ RY(sg*(.5 if i == 0 else 2.6))); A.door(0, 0, 1.94, 'z+', .55, 1.1) if deep > 1.6 else A.box(.7, .8, .1, 0, .5, 1.95, .03, 'grey'); A.pop()
            else: [bracket(A, (sg*4.9, q), (sg*8.5, q), D2-.1, .85, .06) for q in (z-1.3, z, z+1.3)]
        for k, x, v, z, _ in A3:
            y = U(x, z) if v is None else v
            if v is None: A.lathe([(1.7, -.1), (1.7, .28), (1.55, .3), (0, .3)], sg*x, y, z, 'y', 44, 'grey'); ready_box(A, sg*(x-2.4), y, z+.4, .9, .7, .5, sg*pi/2); ready_box(A, sg*(x-2.4), y, z-1.0, .9, .7, .5, sg*pi/2)
            elif k == 'aa25ts': A.lathe([(1.45, 0), (1.45, .05), (1.3, .07)], sg*x, y-.03, z, 'y', 40, 'grey')
            else: A.lathe([(1.1, 0), (1.1, .05), (1.0, .07)], sg*x, y-.03, z, 'y', 30, 'grey')
        lockers(A, sg*6.9, D2, 1.6, 1.95, 4, (.3 if sg > 0 else pi+.3), (pi-.3 if sg > 0 else 2*pi-.3), .6, .55) if False else [A.locker(sg*x, D2, z, .8, .7, .45, sg*a, 'grey') for x, z, a in ((8.3, -.4, 1.5), (8.4, 3.2, 1.6), (6.2, 4.9, .6))]
        for x, z, r, h in ((14.8, 9.0, .4, 1.1), (13.8, 14.0, .36, 1.0), (15.2, -1.4, .36, 1.0), (15.6, -11.0, .32, .9), (15.4, -28.4, .32, .9), (12.6, -29.4, .4, 1.1), (13.4, -38.8, .4, 1.1), (12.8, -46.4, .42, 1.1), (9.0, -47.8, .36, 1.0), (13.0, -52.0, .36, 1.0), (12.4, -60.0, .4, 1.05), (11.8, -70.0, .36, 1.0), (9.2, -75.4, .42, 1.1), (4.0, -77.2, .36, 1.0)): mushroom(A, sg*x, U(x, z), z, r, h)
        cowl(A, sg*12.8, U(12.8, 11), 11.4, 0, .36, 1.9); cowl(A, sg*11.8, U(11.8, -49), -49.2, pi, .36, 1.9); cowl(A, sg*10.2, U(10, -72.6), -72.8, pi, .34, 1.8)
        for x, z, w, l in ((13.4, 3.4, .95, 1.4), (12.4, -8.4, .95, 1.4), (12.2, -36.0, .95, 1.4), (12.8, -42.6, 1.0, 1.5), (12.0, -56.0, .95, 1.4), (7.6, -76.0, .95, 1.4)): hatch(A, sg*x, U(x, z), z, w, l)
        for x, z in ((14.6, 6.0), (14.8, -40.6), (13.6, -63.0)): hosereel(A, sg*x, U(x, z), z, sg*pi/2, .46, .7)
        for x, z in ((15.4, 12.4), (15.6, -44.2), (13.8, -66.8)): A.box(1.6, 1.0, .8, sg*x, U(x, z)+.5, z, .05, 'grey', RY(pi/2))
        raft_flat(A, sg*13.0, U(13, 17.4)+.24, 17.6, 1.6, 3.0, .18); raft_flat(A, sg*14.0, U(14, -49.6)+.24, -56.6, 1.6, 3.0, .18)
    barbette(A, 2, FC(-63.5)); K_.lines(A, fr(17.0), fr(-38.8 if False else -78.0), 1.8)
    K_.gear(A, tuple(fr(z) for z in (10.6, -8.4, -26.6, -46.0, -60.6, -75.0)), tuple(fr(z) for z in (7.2, -12.0, -30.4, -50.4, -64.6)), (), nets=(), rafts=())


# ---- her tower -------------------------------------------------------------------------------------------------------------------------
BK = [(2.6, -6.4), (4.4, -5.6), (4.9, -3.6), (4.9, 2.2), (4.0, 4.8), (1.8, 5.8)]                                                                        # its foot
O1 = [(2.2, -7.4), (5.2, -7.0), (6.2, -5.0), (6.2, -.6), (5.6, 1.8), (4.8, 3.2)]                                                                        # the platform round it
TM = [(1.8, -5.0), (3.2, -4.3), (3.75, -1.6), (3.7, 1.6), (2.9, 4.0), (1.2, 5.2)]                                                                         # the shaft over it
BW = [(2.4, -3.6), (3.7, -3.2), (4.3, -1.0), (4.3, 2.0), (3.4, 5.0), (1.4, 6.6)]                                                                           # her compass bridge, standing out all round
O2 = [(1.8, -8.0), (4.4, -7.6), (5.9, -5.6), (5.9, -3.4), (4.4, -2.2)]                                                                                    # the flag deck behind it
TU = [(1.9, -4.4), (3.0, -3.8), (3.45, -1.4), (3.4, 1.2), (2.55, 3.4), (1.1, 4.3)]                                                                          # the shaft again, up to its head
OT = [(2.0, -4.9), (3.4, -4.3), (3.95, -1.6), (3.85, 1.6), (2.95, 4.2), (1.25, 5.3)]
CTW = (0, 5.3, 3.15, 2.5)                                                                                                                              # her conning tower: x, z, half its breadth and length
r3 = lambda o, y, k=1.0, zc=0.0: [(x*k, y, zc+(z-zc)*k) for x, z in mirror(o)]


def walls(B, o, y0, y1, seed, dv=(), lights=(), seams=(), i=None, back=None):
    """A flat-sided storey of her tower: its plating, the beads round it, doors and scuttles, what is clipped to it. dv: [(side of the outline, share along it)]."""
    B.prism(mirror(o), y0, y1, 'grey', top=False, bottom=False); [B.tube([(x*1.004, v, z) for x, z in mirror(o)], .028, 5, 'grey', closed=True) for v in (y0+.06, *seams)]; rng = random.Random(seed)
    for k, t in dv: doors(B, o[k], o[k+1], y0+.1, (t,), .66, 1.6)
    for k in range(len(o)-1):
        l = math.dist(o[k], o[k+1])
        if l > 1.3: wall_gear(B, o[k], o[k+1], y0+.1, min(y1, y0+2.6), [(t, .5/l) for q, t in dv if q == k], rng)
        for v in lights: n = max(1, round(l/1.35)); ports(B, o[k], o[k+1], v, [(j+.5)/n for j in range(n) if not any(q == k and abs((j+.5)/n-t) < .7/l and v-y0 < 2 for q, t in dv)], .15) if l > .9 else None


def fit_trunk(A, sg, x, w, y0, h, R, z0, z1, d):
    """What is on an air trunk: angle-iron ribs up its sides and over its round back, the laps and rivets of its plates, a door, a row of louvres, rungs, a grab rail, its drain and its lamp."""
    zf = z0 if d > 0 else z1; Z0 = zf+d*(z1-z0-R); top = lambda z: y0+h if (z-Z0)*d <= 0 else y0+h-R+math.sqrt(max(0, R*R-(z-Z0)**2)); L_ = z1-z0; zs = [zf+d*L_*t for t in (.14, .3, .46, .62, .78, .9)]
    for e in (-1, 1):
        X = sg*(x+e*w); o = sg*e; ax = 'x' if o > 0 else '-x'
        for z in zs: A.beam((X+o*.03, y0+.02, z), (X+o*.03, top(z)-.05, z), .06, .05, 'grey')
        for v in (y0+1.15, y0+2.25):
            far = Z0+d*math.sqrt(max(0, R*R-max(0, v-(y0+h-R))**2))-d*.08; A.beam((X+o*.012, v, zf+d*.05), (X+o*.012, v, far), .03, .07, 'grey'); n = max(4, int(abs(far-zf)/.3)); [A.lathe([(.017, 0), (.012, .014), (0, .017)], X+o*.024, v+q, zf+d*.05+(far-zf)*(j+.5)/n, ax, 5, 'grey') for j in range(n) for q in (-.075, .075)]
        A.beam((X+o*.03, y0+.12, zf+d*.05), (X+o*.03, y0+.12, z1-.05 if d > 0 else z0+.05), .05, .1, 'grey')
        zd = (zs[0]+zs[1])/2+d*.02; A.push(T(X, y0+.1, zd) @ RY(o*pi/2)); A.door(0, 0, .03, 'z+', .6, 1.45); A.pop()
        zl = (zs[2]+zs[3])/2; A.push(T(X+o*.03, y0+1.72, zl) @ RY(o*pi/2)); A.box(.84, .78, .07, 0, 0, .02, .015, 'grey'); [A.cube(.7, .035, .05, 0, -.27+.09*j, .07, 'dark', RX(.5)) for j in range(7)]; A.pop()
        zp = (zs[1]+zs[2])/2; A.push(T(X, y0+1.75, zp) @ RY(o*pi/2)); A.lathe([(.2, 0), (.2, .05), (.16, .07), (.16, .02), (0, .02)], ax='z', seg=16, mat='grey'); A.lathe([(.155, .03), (0, .03)], ax='z', seg=14, mat='glass'); A.pop()
        zr = (zs[3]+zs[4])/2; [A.tube([(X, y0+.35+.33*j, zr-.17), (X+o*.13, y0+.35+.33*j, zr-.17), (X+o*.13, y0+.35+.33*j, zr+.17), (X, y0+.35+.33*j, zr+.17)], .014, 4, 'rail') for j in range(int((top(zr)-y0-.5)/.33))]
        A.tube([(X, y0+.95, zs[4]+d*.12), (X+o*.09, y0+.95, zs[4]+d*.12), (X+o*.09, y0+.95, zs[5]-d*.1), (X, y0+.95, zs[5]-d*.1)], .015, 5, 'rail'); A.box(.12, .2, .14, X+o*.06, y0+2.6, zd, .02, 'grey'); A.lathe([(.06, 0), (.06, .1), (0, .13)], X+o*.12, y0+2.58, zd, ax, 10, 'glass')
        A.tube([(X+o*.06, y0+.05, zs[2]-d*.1), (X+o*.06, top(zs[2])-.2, zs[2]-d*.1)], .035, 6, 'grey')
    for z in zs: A.beam((sg*(x-w)-sg*.04, top(z)+.012, z), (sg*(x+w)+sg*.04, top(z)+.012, z), .06, .05, 'grey') if (z-Z0)*d <= R*.6 else None
    [A.lathe([(.05, 0), (.05, .1), (.02, .1), (0, .12)], sg*(x+q), y0+h, zf+d*.5, 'y', 8, 'grey') for q in (-1.0, 1.0)]



def drum(B, x, y0, z, r, h, cone, n=36, lid=False):
    """A round lookout's box corbelled out of her tower: a cone under it, a lip, a bead."""
    B.lathe([(0, -cone), (r*.3, -cone+.02), (r*.86, -.22), (r, -.05), (r, h)]+([(r*.8, h+.02), (0, h+.02)] if lid else []), x, y0, z, 'y', n, 'grey'); [B.ring(r+.012, .024, x, y0+v, z, 'y', n, 5, 'grey') for v in (0, h*.55, h)]
    if not lid: B.lathe([(r-.05, h), (r-.05, .02), (0, .02)], x, y0, z, 'y', n, 'grey'); B.ring(r-.02, .035, x, y0+h, z, 'y', n, 5, 'grey')


def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); walls(B, BK, D2-.03, B1-.1, 31, ((2, .25), (2, .8), (0, .5)), (17.3, 20.6), (18.6, 21.0)); B.prism([(x*.996, z*.996) for x, z in mirror(BK)], B1-.16, B1-.03, 'grey', bottom=False)
    x, z, a, b = CTW; ov = lambda y, k=1.0: [(q, y, z+w) for q, w in [(p*k, r*k) for p, r in oval(a, b, 56, .25)]]
    B.loft([ov(D2-.02, 1.06), ov(18.4, 1.03), ov(18.5), ov(21.9), ov(22.1, .97)], 'grey', caps=False); B.prism([(q, w) for q, _, w in ov(0, .97)], 22.08, 22.1, 'grey'); [B.tube(ov(v, k), .035, 5, 'grey', closed=True) for v, k in ((D2+.1, 1.063), (18.5, 1.006), (20.4, 1.004), (21.92, 1.004))]
    for i in range(0, 56, 5):                                                                                                                    # its armour's joints, and the slits they steered by if the bridge was gone
        q, y, w = ov(0)[i]; n = math.atan2(q/a, (w-z)/b)
        if abs(n) < 2.2: B.push(T(q, 21.15, w) @ RY(n)); B.box(.62, .34, .1, 0, 0, .02, .03, 'grey'); B.cube(.44, .15, .03, 0, 0, .075, 'black'); B.pop(); B.push(T(q, 19.6, w) @ RY(n+.05)); B.cube(.1, 1.9, .02, .42, 0, .0, 'grey'); B.pop()
    for q in (-1.5, 0, 1.5): B.lathe([(.32, 0), (.32, .5), (.42, .55), (.42, .95), (.3, 1.05), (0, 1.07)], q, 22.1, z+(.5 if q else 1.2), 'y', 20, 'grey'); B.cube(.4, .2, .03, q, 22.86, z+(.93 if q else 1.63), 'glass')
    for s in (1, -1):
        B.push(T(s*3.16, D2+.1, z-.6) @ RY(s*pi/2)); B.door(0, 0, .1, 'z+', .66, 1.6); B.pop(); B.rungs(s*3.34, D2+2.0, 21.9, z+.4, 'x+' if s > 0 else 'x-', .4, .33, .12)
        # louvres in the sides of the foot, and the pipes that run up past it
        B.push(T(s*4.9, 18.0, -.2) @ RY(s*pi/2)); B.box(2.2, 1.6, .1, 0, 0, .02, .03, 'grey'); [B.cube(2.0, .04, .06, 0, -.68+.17*k, .09, 'dark') for k in range(9)]; B.pop()
        for dz in (0, .32): B.tube([(s*4.98, D2+.05, -2.6-dz), (s*4.98, B1-.15, -2.6-dz)], .09, 8, 'grey'); [B.box(.16, .06, .3, s*4.95, v, -2.6-dz, .01, 'grey') for v in (16.8, 18.8, 20.8)]
        for k, (xx, zz, aa) in enumerate(((5.3, -4.4, 1.6), (5.1, 3.4, 1.0))): B.locker(s*xx, D2, zz, .9, .8, .45, s*aa, 'grey')
        ladderway(B, s*5.55, -7.2, D2+.03, -5.2, D2+3.6) if False else None; hosecoil(B, s*4.93, D2+1.4, 1.2, s*pi/2)
    B.prism([(1.2, -7.6), (1.7, -7.0), (1.7, -5.6), (-1.7, -5.6), (-1.7, -7.0), (-1.2, -7.6)], D2, B2-.1, 'grey', bottom=False)              # the trunk of the lift up her after face
    flat(B, O1, B1, 1.05, mid=-1.0); scoop(B, O1, B1-.1, 1.7, 1.15, lambda x, z: (4.88, max(min(z, 2.0), -3.4)) if x > 4.9 else (min(x, 2.6), -6.3), .05)
    glasses(B, 5.6, B1, 1.0, 1.4); glasses(B, -5.6, B1, 1.0, -1.4); [lamp60(B, s*5.5, B1, -4.6, s*1.8) for s in (1, -1)]; [glasses(B, s*5.7, B1, -1.6, s*1.57) for s in (1, -1)]


def tower(out):
    B = P('Tower'); out.append(B); walls(B, TM, B1-.02, B2+.4, 32, ((2, .3), (0, .5)), (B1+1.55,), (24.4,)); walls(B, TU, B3-.02, TOP-1.1, 33, ((2, .2), (0, .5)), (B3+1.7, 32.9, 34.9), (30.5, 32.2, 34.0, 35.6))
    for v in (30.9, 33.6):                                                                                                                              # the shutters over the windows of her plotting rooms
        for s in (1, -1): x, z, a = wallspot(TU[3], TU[4], .5); B.push(T(s*x, v, z) @ RY(s*a)); B.box(1.1, .62, .08, 0, 0, .02, .02, 'grey'); [B.cube(.42, .4, .02, q*.26, 0, .07, 'glass') for q in (-1, 1)]; B.cube(1.2, .05, .3, 0, .38, .14, 'grey'); B.pop()
    # the round shaft of the lift and the stair up her after face, the ladders that zigzag from stage to stage of it
    zc = -5.6; B.lathe([(1.5, B2-.1), (1.5, TOP-1.6), (1.36, TOP-1.5), (0, TOP-1.45)], 0, 0, zc, 'y', 44, 'grey'); [B.ring(1.512, .028, 0, v, zc, 'y', 44, 5, 'grey') for v in (27.4, 29.4, 31.4, 33.4, 35.2)]; ST = (B2, 29.0, 31.6, 34.2, TOP-.6)
    for a in (1.3, -1.3, 2.4, -2.4):
        for v in (27.0, 30.0, 32.8): B.push(T(0, v, zc) @ RY(a)); B.port(0, 0, 1.5, 'z+', .14); B.pop()
    for i, (y0, y1) in enumerate(zip(ST, ST[1:])):
        d = 1 if i % 2 else -1; q = [(-1.7, zc-1.1), (-1.7, zc-2.5), (1.7, zc-2.5), (1.7, zc-1.1)]
        if i: B.prism([(1.7, zc-2.5), (1.7, zc-1.1), (-1.7, zc-1.1), (-1.7, zc-2.5)], y0-.07, y0, 'dark'); lines_on(B, q, y0, every=1.15); [bracket(B, (s*1.0, zc-1.0), (s*1.0, zc-2.45), y0-.07, .9, .05) for s in (1, -1)]; B.push(T(0, y0+.02, zc) @ RY(pi+d*.45)); B.door(0, 0, 1.5, 'z+', .58, 1.5); B.pop()
        with B.at(T(d*(-1.1), 0, zc-2.05) @ RY(d*pi/2)): ladderway(B, 0, 0, y0+.03, 1.75, y1-.05, .56)
    for s in (1, -1):
        B.tube([(s*1.62, D2+.1, zc-1.35), (s*1.62, TOP-1.8, zc-.9)], .06, 7, 'grey'); B.tube([(s*2.6, B3, -4.24), (s*2.6, TOP-1.3, -4.24)], .07, 7, 'grey'); [B.box(.2, .06, .14, s*2.6, v, -4.2, .01, 'grey') for v in (30, 32, 34)]
        # her high-angle directors, each on a deep cone at the side of the compass bridge's foot
        x, z, y = 4.95, -2.2, B2+.05; B.lathe([(.5, -3.3), (1.15, -1.9), (1.62, -.5), (1.72, -.1), (1.72, 0), (0, 0)], s*x, y, z, 'y', 42, 'grey'); [B.ring(1.735 if v > -.2 else 1.63, .026, s*x, y+v, z, 'y', 42, 5, 'grey') for v in (-.05, -.5)]; ha_director(B, s*x, y, z, s*1.7); B.beam((s*3.2, y-1.0, z), (s*4.6, y-1.2, z), .5, .9, 'grey')
        x, z = 4.3, 1.5; B.lathe([(0, -1.6), (.35, -1.55), (.8, -.6), (.95, -.1), (.95, .8), (.82, 1.25), (.5, 1.5), (0, 1.58)], s*x, B1+1.7, z, 'y', 32, 'grey'); [B.ring(.965, .022, s*x, B1+1.7+v, z, 'y', 32, 5, 'grey') for v in (0, .8)]; B.push(T(s*x, B1+2.15, z) @ RY(s*.9)); B.box(.6, .34, .1, 0, 0, .94, .02, 'grey'); B.cube(.44, .2, .02, 0, 0, 1.0, 'glass'); B.pop()
    # the flag deck behind the compass bridge, open at the rail, its lockers of flags
    for s in (1, -1):
        o = side(O2, s); full = side(O2+[(1.6, -2.4), (1.6, -8.0)], s); B.prism(full, B2-.1, B2, 'deck'); B.tube([(x, B2-.02, z) for x, z in full], .035, 5, 'grey', closed=True); lines_on(B, o, B2, h=1.05, wires=3, every=1.1); [B.rod((s*x, B2-.1, z), (s*xi, B2-1.7, zi), .07, 8, 'grey') for x, z, xi, zi in ((5.5, -5.4, 3.4, -3.8), (4.2, -7.3, 2.2, -5.0), (5.6, -3.8, 3.6, -2.4))]
        flagbag(B, s*3.6, B2, -6.6, 1.7); lamp60(B, s*5.2, B2, -6.0, s*2.0); B.rungs(s*3.3, B1+.2, B2, -3.9, 'x+' if s > 0 else 'x-', .4, .33, .11)
    B.prism([(1.6, -8.0), (1.6, -7.05), (-1.6, -7.05), (-1.6, -8.0)], B2-.1, B2, 'deck'); lines_on(B, [(-1.8, -8.0), (1.8, -8.0)], B2, h=1.05, wires=3, every=1.1)


def compass_bridge(out):
    """Her compass bridge: armoured plate flared out from the shaft all round, a slot of windows right under its roof, and on the roof the round boxes of her lookouts."""
    B = P('Compass_Bridge'); out.append(B); B.loft([r3(TM, B2-.85, 1.004), r3(BW, B2+.75), r3(BW, B3-1.02)], 'grey', caps=False); B.prism(mirror(BW), B3-1.04, B3-.1, 'black', top=False, bottom=False) if False else None; o = whole(BW); IN = [(x-.12, z-(.1 if z > 4 else -.08 if z < -3 else 0)) for x, z in BW]
    B.prism(mirror(IN), B2+.65, B2+.75, 'deck', bottom=False)
    B.prism(mirror(IN), B3-1.1, B3-.35, 'black', top=False, bottom=False); B.prism(mirror(BW), B3-.36, B3-.1, 'grey', top=False); B.prism(mirror(BW), B3-1.12, B3-1.02, 'grey', bottom=False); deck_plate(B, mirror(BW), B3, .1)
    windows(B, whole(IN), B3-.68, .66, .54, .5, .3); [B.tube([(x*1.004, v, z*1.004) for x, z in mirror(BW)], .032, 5, 'grey', closed=True) for v in (B2+.75, B2+1.5, B3-1.02, B3-.36)]; f = o[1:-1]; shield(B, f, B3-.1, B3+.95, every=1.0); plated(B, f, B3-.06, B3+.9, 1.4); windscreen(B, [q for q in f if q[1] > .5], B3+.95)
    for k in range(1, 5): a, b = BW[k], BW[k+1]; n = max(1, round(math.dist(a, b)/1.3)); lit(B, a, b, B2+1.15, 1.3, .14)
    for i in range(len(BW)-1):                                                                                                                          # the straps over the joints of its plates, down the flare too
        a, b = BW[i], BW[i+1]; c, d = TM[i], TM[i+1]
        for t in ((.5,) if math.dist(a, b) < 2 else (.33, .67)):
            for s in (1, -1): p, q = (lerp(a[0], b[0], t), lerp(a[1], b[1], t)), (lerp(c[0], d[0], t), lerp(c[1], d[1], t)); B.beam((s*q[0]*1.002, B2-.8, q[1]*1.002), (s*p[0]*1.002, B2+.75, p[1]*1.002), .14, .03, 'grey')
    for s in (1, -1):
        drum(B, s*1.85, B3+.55, 4.7, 1.12, 1.5, .62); glasses(B, s*1.85, B3+.6, 4.9, s*.35); B.lathe([(.9, 0), (.9, .55)], s*1.85, B3, 4.7, 'y', 32, 'grey')
        x, z = 3.95, 1.2; B.lathe([(1.02, -.5), (1.06, 0), (1.06, 1.25), (.98, 1.6), (.72, 1.95), (.36, 2.12), (0, 2.16)], s*x, B3+.4, z, 'y', 34, 'grey'); [B.ring(1.072, .022, s*x, B3+.4+v, z, 'y', 34, 5, 'grey') for v in (0, .6, 1.25)]; B.push(T(s*x, B3+1.35, z) @ RY(s*1.2)); B.box(.62, .4, .1, 0, 0, 1.04, .02, 'grey'); B.cube(.46, .24, .02, 0, 0, 1.1, 'glass'); B.pop()
        rf15(B, s*3.7, B3, -1.7, s*1.57); sight95(B, s*2.9, B3, 3.0, s*.8) if False else None; voicepipes(B, s*.75, B3, 5.4, 0, 3, 1.0); stand_box(B, s*3.6, B3, -.3, s*pi/2, 1)
        # the curved balconies at the back of her tower a floor up, the lookouts' glasses in them
        q = [(3.3, -4.6), (4.5, -4.5), (5.2, -3.4), (5.2, -1.5), (4.6, -.5), (3.4, -.2)]; full = side(q, s); B.prism(full, B4-.1, B4, 'deck'); shield(B, full, B4-.1, B4+1.05, every=.9); plated(B, full, B4-.06, B4+1.0, 1.3); lo = [(lerp(3.35, x, .3), lerp(-2.3, z, .55)) for x, z in q]; B.loft([[(s*x*.99, B4-.1, z) for x, z in q], [(s*x, B4-1.5, z) for x, z in lo]], 'grey', caps=False)
        glasses(B, s*4.7, B4, -2.5, s*1.57); glasses(B, s*4.4, B4, -3.9, s*2.4); glasses(B, s*4.4, B4, -1.1, s*.9); B.push(T(s*3.2, B4+.02, -2.6) @ RY(s*1.7)); B.door(0, 0, .26, 'z+', .6, 1.5); B.pop()
    # the tall periscope between them
    B.lathe([(.62, 0), (.62, .1), (.42, .2), (.38, 1.9), (.62, 2.1), (.74, 2.3), (.74, 3.3), (.6, 3.5), (0, 3.55)], 0, B3, 5.0, 'y', 28, 'grey'); [B.ring(.752, .02, 0, B3+v, 5.0, 'y', 28, 5, 'grey') for v in (2.36, 3.2)]; B.box(.5, .4, .12, 0, B3+2.8, 5.74, .03, 'grey'); B.cube(.34, .24, .02, 0, B3+2.8, 5.81, 'glass')
    for s in (1, -1): B.lathe([(.17, 0), (.17, .34), (.24, .38), (.24, .5), (0, .5)], s*.7, B3+2.75, 5.0, 'x' if s > 0 else '-x', 14, 'grey')
    B.tube([(0, B3+.8, 4.3), (0, B3+2.0, 4.6)], .05, 6, 'grey')


def tower_head(out):
    """The head of her tower: the upper lookout behind its slot of windows, the screen round its roof on a row of knees, the great rangefinder turning on its drum and the director over that."""
    B = P('Tower_Head'); out.append(B); Y0 = TOP-1.12; B.loft([r3(TU, Y0-.04), r3(TU, Y0), r3(OT, TOP-.12)], 'grey', caps=False) if False else None
    B.prism(mirror(TU), Y0-.02, TOP-.1, 'grey', top=False, bottom=False); windows(B, whole(TU[1:]), TOP-.62, .7, .56, .42, .16); deck_plate(B, mirror(OT), TOP, .1); o = whole(OT); shield(B, o, TOP-.1, TOP+1.12, every=.95); plated(B, o, TOP-.06, TOP+1.06, 1.35); windscreen(B, [q for q in o if q[1] > 1.0], TOP+1.12)
    scoop(B, OT, TOP-.1, .5, .55, lambda x, z: min([(lerp(a[0], b[0], t/12), lerp(a[1], b[1], t/12)) for a, b in zip(TU, TU[1:]) for t in range(13)], key=lambda q: math.dist(q, (x, z))), .04); B.tube([(x*1.02, Y0, z*1.02) for x, z in mirror(TU)], .04, 5, 'grey', closed=True)
    # the rangefinder's drum and the fifteen metres of it, her air search set on its arms, the director over all
    z = -.1; B.lathe([(2.72, 0), (2.72, .1), (2.5, .22), (2.5, .95), (2.62, 1.02), (2.62, 1.22), (0, 1.22)], 0, TOP, z, 'y', 56, 'grey'); [B.ring(2.515, .024, 0, TOP+v, z, 'y', 56, 5, 'grey') for v in (.4, .75)]; B.bolts(34, 2.6, 0, TOP+.1, z, r=.026)
    y = TOP+2.0; B.box(4.6, 1.5, 3.4, 0, y, z, .22, 'grey'); [B.box(.12, 1.56, 3.46, q*1.5, y, z, .03, 'grey') for q in (-1, 1)]; arm_rf(B, 0, y, z+.5, 15.3, .62)
    for q in (-1, 1):
        B.box(1.5, 1.24, 1.24, q*3.0, y, z+.5, .1, 'grey'); [B.box(.1, 1.5, 1.5, q*x, y, z+.5, .03, 'grey') for x in (3.9, 5.2, 6.35)]; B.tube([(q*2.4, y+.74, z), (q*2.4, y+.95, z+.2), (q*6.2, y+.95, z+.3), (q*6.2, y+.66, z+.3)], .02, 5, 'rail'); B.push(T(q*1.0, y-.62, z-1.72) @ RY(pi)); B.door(0, 0, 0, 'z+', .56, 1.2); B.pop()
        [B.rod((q*x, y+.6, z+.5), (q*x, y+1.05, z+.5), .045, 6, 'grey') for x in (4.0, 6.0)]; radar21(B, q*5.0, y+1.05, z+.5, 3.0, 1.7)
    Y = y+.75; B.lathe([(1.95, 0), (1.95, .1), (1.72, .2), (1.72, .42), (0, .42)], 0, Y, z-.2, 'y', 48, 'grey')
    with B.at(T(0, Y+.4, z-.2) @ Matrix.Scale(1.14, 4)): main_director(B, 0, 0, 0)
    B.tube([(-1.5, Y+.4, z-1.4), (-1.5, Y+6.0, z-1.6)], .05, 8, 'grey'); B.lathe([(.12, 0), (.12, .2), (.05, .3), (0, .32)], -1.5, Y+6.0, z-1.6, 'y', 10, 'grey'); B.rod((-1.5, Y+2.6, z-1.5), (-.9, Y+1.8, z-.6), .025, 5, 'grey')
    for s in (1, -1):
        # the round lookouts' boxes hung high on her sides, and the yards that come out over them
        drum(B, s*3.95, 34.3, -2.2, 1.12, 1.55, 1.9); glasses(B, s*3.95, 34.34, -2.2, s*1.6); B.beam((s*3.0, 34.2, -2.2), (s*3.6, 34.0, -2.2), .5, .6, 'grey')
        a, b = (s*3.7, TOP-.55, -3.2), (s*7.9, TOP-.35, -3.8); B.tube([a, b], .1, 9, 'grey'); B.tube([(s*3.4, TOP-1.7, -3.2), (lerp(a[0], b[0], .55), lerp(a[1], b[1], .55)-.08, lerp(a[2], b[2], .55))], .06, 7, 'grey'); B.lathe([(.14, 0), (.14, .34), (.06, .46), (.03, 1.5), (0, 1.5)], *b, 'y', 10, 'dark')
        for t in (.35, .5, .65, .8, .94): B.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], lerp(a[0], b[0], t), lerp(a[1], b[1], t)-.09, lerp(a[2], b[2], t), 'y', 8, 'dark')
        B.lathe([(.12, 0), (.12, .32), (.05, .42), (0, .43)], lerp(a[0], b[0], .3), lerp(a[1], b[1], .3)+.08, lerp(a[2], b[2], .3), 'y', 10, 'dark'); c, d = (s*3.3, 33.6, -3.6), (s*6.0, 33.9, -4.4); B.tube([c, d], .07, 8, 'grey'); B.beam((s*3.3, 33.2, -3.6), lerp3(c, d, .5), .06, .1, 'grey'); [B.lathe([(.03, 0), (.05, -.05), (.05, -.12), (0, -.16)], *lerp3(c, d, t), 'y', 8, 'dark') for t in (.55, .75, .95)]
        glasses(B, s*3.35, TOP, 1.6, s*1.2); glasses(B, s*2.4, TOP, 3.8, s*.5); glasses(B, s*3.4, TOP, -2.8, s*2.0); B.rungs(s*3.12, 34.6, TOP-.2, -3.0, 'x+' if s > 0 else 'x-', .38, .33, .11); voicepipes(B, s*.8, TOP, 4.4, 0, 2, .9)
        for v in (31.2, 33.8): B.tube([(s*3.48, v, -1.0), (s*3.46, v, 1.0)], .03, 5, 'rail')


def lerp3(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------
FN = [(D3-3.98, 4.6, 6.4, -20.6), (19.6, 4.25, 5.8, -20.9), (23.4, 3.75, 5.05, -21.6), (27.0, 3.35, 4.5, -22.35), (29.2, 3.2, 4.3, -22.8), (31.6, 3.1, 4.2, -23.3)]                              # height, half breadth, half length, its middle: raked aft as it rises
fat = lambda y: tuple(table([(q[0], q[k]) for q in FN])(y) for k in (1, 2, 3))
def fring(y, k=1.0, e=0.0, tilt=0.0, n=60): a, b, c = fat(y); return [(x*k+e*x/a, y+tilt*q, c+q*k+e*q/b) for x, q in oval(a, b, n, .3)]


def funnel(out):
    A = P('Funnel'); out.append(A); y1 = 31.6; tl = -.05; A.loft([fring(v) for v in (D2-.02, 17.4, 19.6, 21.5, 23.4, 25.2, 26.9)], 'grey', caps=False); A.loft([fring(26.9), fring(27.0, 1.02), fring(27.1, 1.02), fring(27.12, .96)], 'grey', caps=False)
    A.loft([fring(27.0, .955), fring(28.4, .955, 0, tl*.5), fring(30.6, .955, 0, tl), fring(30.65, 1.0, 0, tl), fring(y1-.1, 1.0, 0, tl), fring(y1, .97, 0, tl), fring(y1-.05, .92, 0, tl), fring(28.6, .9)], 'black', caps=False); A.prism([(x, z) for x, _, z in fring(28.6, .9)], 28.55, 28.6, 'black')
    for v in (17.0, 18.6, 20.2, 21.8, 23.4, 25.2): A.tube(fring(v, 1, .008), .026, 5, 'grey', closed=True)
    N = 60; B0, B1_ = fring(D2+.1, 1, .004), fring(26.9, 1, .004)
    for i in range(2, N, 4): A.tube([fring(v, 1, .006)[i] for v in (D2+.1, 18, 20.5, 23, 25, 26.8)], .02, 4, 'grey')
    # the flange that runs round it aslant, low in front and high behind, where the outer casing ends
    q = [(x, 24.6+.12*(fat(24.6)[2]-z)+.0, z) for x, _, z in fring(24.6, 1.0, .02)]; o = [(x+.42*x/fat(24.6)[0], y+.02, z+.42*(z-fat(24.6)[2])/fat(24.6)[1]) for x, y, z in q]; A.loft([q, o, [(x, y-.1, z) for x, y, z in o], [(x, y-.32, z) for x, y, z in q]], 'grey', caps=False); A.tube(o, .035, 5, 'grey', closed=True)
    a, b, c = fat(y1-.35)
    for e in [lerp(-3.4, 3.4, i/9) for i in range(10)]: w = a*max(0, 1-(abs(e)/b)**2.3)**(1/2.3)*.9; A.beam((-w, y1-.35+tl*e, c+e), (w, y1-.35+tl*e, c+e), .05, .2, 'black')
    for x in (-2.0, -1.0, 0, 1.0, 2.0): w = b*max(0, 1-(abs(x)/a)**2.3)**(1/2.3)*.9; A.beam((x, y1-.35-tl*w, c-w), (x, y1-.35+tl*w, c+w), .05, .2, 'black')
    at = lambda i, v, d: (lambda p, m: (p[0]+d*(p[0]/m[0]), p[1], p[2]+d*(p[2]-m[2])/m[1]))(fring(v)[i % N], fat(v))
    for i, rr, tp in ((0, .2, 30.4), (3, .24, 32.3), (57, .24, 32.3), (6, .16, 28.0), (54, .16, 28.0), (9, .22, 32.0), (51, .22, 32.0), (13, .14, 26.4), (47, .14, 26.4), (28, .2, 32.2), (32, .2, 32.2), (24, .15, 27.8), (36, .15, 27.8), (30, .13, 24.6)):              # steam pipes up it, most of them abaft
        tp_ = min(tp, 31.6); pts = [at(i, v, rr+.05) for v in (D2+.1, 18, 20.5, 23, 25.2, 27, 28.8, 30.6) if v < tp-.3]+([at(i, tp_, rr+.05)] if tp <= 31.6 else [at(i, 31.6, rr+.05), (at(i, 31.6, rr+.05)[0], tp, at(i, 31.6, rr+.05)[2]-.1)]); k = sum(1 for p in pts if p[1] < 25.5)
        A.tube(pts[:k], rr, 10, 'grey'); A.tube(pts[k-1:], rr, 10, 'black'); p = pts[-1]; A.ring(rr+.01, .025, *p, 'y', 10, 4, 'black'); [A.box(rr*2+.1, .07, rr*2+.12, *at(i, v, rr*.8), .01, 'grey') for v in (17.6, 19.4, 21.0, 22.6)]
    for i in (15, 45):
        for k in range(30): v = D2+.7+.36*k; p, m = at(i, v, 0), at(i, v, .13); s = 1 if p[0] > 0 else -1; A.tube([(p[0], v, p[2]-.2), (m[0], v, m[2]-.2), (m[0], v, m[2]+.2), (p[0], v, p[2]+.2)], .016, 4, 'rail')
    for s in (1, -1): p = at(18 if s > 0 else 42, 26.4, .25); p = (s*abs(p[0]), p[1], p[2]); A.lathe([(.14, 0), (.14, .42), (.22, .7), (.22, .8), (0, .8)], *p, 'y', 14, 'brass'); A.tube([(p[0]-s*.3, 25.6, p[2]), p], .05, 7, 'grey')
    p = fring(26.0, 1, .02); [A.rod(p[i], (p[i][0]*1.12, 27.0, p[i][2]+(p[i][2]+22.1)*.1), .03, 5, 'grey') for i in range(0, N, 5)]; g = fring(27.05, 1.0, .72); f = fring(27.05, 1.0, .02); A.loft([f, g, [(x, y-.05, z) for x, y, z in g], [(x, y-.05, z) for x, y, z in f]], 'grey', caps=False); lines_on(A, [(x, z) for x, _, z in fring(27.05, 1.0, .68)]+[(fring(27.05, 1.0, .68)[0][0], fring(27.05, 1.0, .68)[0][2])], 27.05, h=.95, wires=3, every=1.4)


def lamps(out):
    """Her eight great searchlights, four a side about the funnel, each in its own pan on a stem from the house below."""
    A = P('Searchlight_Pans'); out.append(A)
    for s in (1, -1):
        for x, y, z in ((5.3, 19.4, -13.4), (6.1, 21.2, -16.2), (5.9, 21.0, -26.4), (5.2, 19.2, -29.4)):
            r = 1.12; b = D2 if z > -28 else D1; A.lathe([(.62, b-.02), (.55, b+.3), (.55, y-1.0), (r-.1, y-.16), (r, y-.1), (r, y), (0, y)], s*x, 0, z, 'y', 32, 'grey'); shield(A, ring_of(s*x, z, r, 0, 2*pi, 20)[:-1], y-.05, y+.42, closed=True, every=.9); LAMPS.append(('sl_jpn110', s*x, y+.02, z, s)); fx = fat(y-1.2); A.beam((s*(x-.4), y-1.3, z), (s*(fx[0]*max(0, 1-(abs(z-fx[2])/fx[1])**2.3)**(1/2.3) if abs(z-fx[2]) < fx[1]*.98 else 2.2), y-1.3, max(min(z, fx[2]+fx[1]*.9), fx[2]-fx[1]*.9)), .22, .3, 'grey'); A.rungs(s*(x+.56), b+.3, y-1.0, z, 'x+' if s > 0 else 'x-', .36, .33, .11)
        q = [(5.0, -13.2), (5.9, -14.0), (6.4, -16.0)]; q = q


# ---- her after tower ----------------------------------------------------------------------------------------------------------------------------
AZ = -36.6
A1 = [(2.0, -40.4), (3.4, -39.6), (3.8, -37.6), (3.8, -33.4), (3.0, -31.0), (1.2, -30.4)]; AP = [(2.4, -40.6), (5.2, -40.2), (6.3, -38.2), (6.3, -34.6), (5.2, -32.4), (2.4, -31.0)]
AQ = [(1.4, -44.2), (3.6, -44.0), (4.7, -42.6), (4.7, -40.8), (3.6, -38.6), (3.4, -35.0), (2.6, -33.6), (1.2, -33.2)]


def after_tower(out):
    A = P('After_Tower'); out.append(A); y0, y1, y2, y3 = D2+.2, 18.9, 22.0, 23.0; walls(A, A1, D1-.02, y0-.1, 41, ((2, .3), (0, .5)), (13.3,), (14.2,)); flat(A, AP, y0, 1.02, mid=AZ); scoop(A, AP, y0-.1, 1.5, 1.2, lambda x, z: (3.78, max(min(z, -33.6), -37.4)) if x > 3.9 else (min(x, 2.2), -40.2 if z < -36 else -30.9), .05)
    ov = lambda a, b, v, c=AZ, n=48: [(x, v, c+q) for x, q in oval(a, b, n, .28)]; A.loft([ov(2.5, 2.9, y0-.02), ov(2.35, 2.7, y1-.1)], 'grey', caps=False); A.loft([ov(2.1, 2.3, y1), ov(2.0, 2.15, y3-.9), ov(2.5, 2.6, y3-.1)], 'grey', caps=False)
    for a, b, v in ((2.51, 2.91, y0+.06), (2.44, 2.82, 17.4), (2.11, 2.31, y1+.06), (2.07, 2.24, 20.6), (2.02, 2.17, y3-.9)): A.tube(ov(a, b, v), .03, 5, 'grey', closed=True)
    flat(A, AQ, y1, 1.02, mid=-38.6); scoop(A, AQ, y1-.1, 1.3, 1.15, lambda x, z: (min(x, 2.3), max(min(z, -34.6), -38.6)), .05)
    for s in (1, -1):
        for t in (.9, 1.57, 2.2):
            for v, a, b in ((17.9, 2.42, 2.78), (20.9, 2.06, 2.22)): A.push(T(s*a*math.sin(t), v, AZ+b*math.cos(t)) @ RY(s*t)); A.port(0, 0, .0, 'z+', .15); A.pop()
        for v, a, b, t in ((y0+.08, 2.49, 2.88, 1.25), (y1+.08, 2.1, 2.3, 1.9)): A.push(T(s*a*math.sin(t), v, AZ+b*math.cos(t)) @ RY(s*t)); A.door(0, 0, .02, 'z+', .62, 1.56); A.pop()
        for x, z, a in ((5.7, -34.2, 1.6), (4.8, -39.4, 2.6)): A.locker(s*x, y0, z, .8, .72, .45, s*a, 'grey')
        for x, z, a in ((4.3, -43.2, 2.4), (3.2, -36.6, 1.6), (1.4, -43.6, pi)): A.locker(s*x, y1, z, .8, .72, .45, s*a, 'grey')
        glasses(A, s*3.0, y1, -34.6, s*1.2); A.rod((s*3.9, y1-.1, -42.8), (s*2.0, y0+.6, -39.0), .09, 8, 'grey'); A.rod((s*1.4, y1-.1, -43.6), (s*1.2, y0+.2, -39.2), .09, 8, 'grey'); A.rungs(s*3.82, D1+.2, y0-.1, -35.0, 'x+' if s > 0 else 'x-', .4, .33, .11); ladderway(A, s*4.5, -36.4, y0+.03, -38.0, y1-.06, .6) if False else A.rungs(s*2.46, y0+.2, y1-.1, AZ-.6, 'x+' if s > 0 else 'x-', .4, .33, .11)
        tower_gear(A, 0, AZ, 2.2, y1+.1, y3-1.0, (s*2.6,), random.Random(5+s))
    # the ten-metre rangefinder and the after director over it
    A.lathe([(2.5, 0), (2.5, .1), (2.3, .2), (2.3, .5), (2.42, .56), (2.42, .7), (0, .7)], 0, y3-.1, AZ, 'y', 52, 'grey'); y = y3+1.35; A.box(3.8, 1.4, 3.0, 0, y, AZ, .2, 'grey'); arm_rf(A, 0, y, AZ-.4, 10.6, .5, pi)
    for q in (-1, 1): [A.box(.1, 1.24, 1.24, q*x, y, AZ-.4, .03, 'grey') for x in (2.9, 4.0)]; A.push(T(q*1.0, y-.6, AZ+1.5)); A.door(0, 0, 0, 'z+', .56, 1.2); A.pop(); lines_on(A, side([(2.2, AZ-2.0), (2.5, AZ), (2.2, AZ+2.0)], q), y3-.08, h=.9, wires=2, every=1.2) if False else None
    A.lathe([(1.8, 0), (1.8, .1), (1.6, .18), (1.6, .36), (0, .36)], 0, y+.7, AZ, 'y', 44, 'grey'); main_director(A, 0, y+1.05, AZ, pi)


MZ = -30.0
def mainmast(out):
    """Her mainmast: one pole leaning a little aft, and two long legs that rake away over the after tower and spread like a V, tied to it and to each other, to carry the wireless clear of the funnel's smoke."""
    M_ = P('Mainmast'); out.append(M_); y0 = D1+.0; f, h = (0, y0, MZ), (0, 40.6, MZ-5.0); us.pole(M_, f, h, table([(y0, .4), (24, .34), (33, .24), (40.6, .12)]), 18); on = lambda y: lerp3(f, h, (y-y0)/(h[1]-y0)); [M_.ring(.36-.004*(v-14), .03, *on(v), 'y', 18, 5, 'grey') for v in (14, 17, 20, 23.4, 26.2, 29.2)]
    a = {s: (Vector((s*.75, 20.4, MZ-1.9)), Vector((s*6.4, 38.0, MZ-16.4))) for s in (1, -1)}; at = lambda s, t: a[s][0].lerp(a[s][1], t)
    y = 20.3; M_.prism([(1.5, MZ-2.7), (1.5, MZ-.4), (-1.5, MZ-.4), (-1.5, MZ-2.7)], y-.14, y, 'grey'); lines_on(M_, [(-1.5, MZ-.4), (-1.5, MZ-2.7), (1.5, MZ-2.7), (1.5, MZ-.4)], y, every=1.1)
    for s in (1, -1):
        M_.rod((s*1.2, y-.14, MZ-2.4), (0, 17.2, MZ-1.0), .08, 8, 'grey'); p, q = a[s]; n = 6
        for k in range(n): u, w = p.lerp(q, k/n), p.lerp(q, (k+1)/n); r0 = lerp(.27, .1, k/n); M_.tube([u, w], r0, 14, 'grey'); M_.ring(r0+.03, .035, *u, 'y', 14, 5, 'grey')
        M_.lathe([(.12, 0), (.12, .2), (.05, .3), (0, .32)], *q, 'y', 10, 'dark'); M_.rod(at(s, .97)+Vector((-s*.9, 0, -.5)), at(s, .97)+Vector((s*.9, 0, .5)), .05, 7, 'grey')
        for t, v in ((.4, 28.0), (.62, 32.2)): M_.rod(on(v), tuple(at(s, t)), .085, 9, 'grey')
        M_.rod(on(28.0), tuple(at(s, .62)), .05, 7, 'grey'); M_.rod(on(24.2), tuple(at(s, .4)), .05, 7, 'grey')
        for k in range(1, 40): t = k/42; c = at(s, t); M_.tube([(c.x-.16, c.y+.18, c.z+.12), (c.x-.16, c.y+.32, c.z+.2), (c.x+.16, c.y+.32, c.z+.2), (c.x+.16, c.y+.18, c.z+.12)], .013, 4, 'rail')
        for t in (.5, .72, .86): c = at(s, t); M_.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], c.x+s*.22, c.y-.1, c.z, 'y', 8, 'dark')
    for t in (.4, .62): M_.rod(tuple(at(1, t)), tuple(at(-1, t)), .085, 9, 'grey')
    for u, w in ((.4, .62),): M_.rod(tuple(at(1, u)), tuple(at(-1, w)), .045, 6, 'grey'); M_.rod(tuple(at(-1, u)), tuple(at(1, w)), .045, 6, 'grey')
    v = y0+.4
    while v < 32: c = on(v); M_.tube([(-.2, v, c[2]+.3), (-.2, v, c[2]+.5), (.2, v, c[2]+.5), (.2, v, c[2]+.3)], .014, 4, 'rail'); v += .36
    c = on(33.2); M_.lathe([(.12, -.8), (.5, -.1), (.62, 0), (.62, .1), (0, .1)], c[0], c[1], c[2], 'y', 20, 'grey'); [M_.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, w, on(w)[2]+.25, 'y', 10, 'dark') for w in (30.4, 36.4, 38.6)]; us.yard_on(M_, 35.4, on(35.4)[2], 2.2, .055, (.4, .7, .92))


# ---- boats, and the deck over her hangar -----------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 12.6, 20.4-6.2; v = U(x, z)
        K_.davit_boat(A, s, fr(-55.0), True, 9.0, -.35)
        a, b = Vector((s*6.0, D1+.4, -26.6)), Vector((s*7.6, 25.4, -37.6))                                                                       # her boat booms, hinged at the house's side and topped up aft
        A.lathe([(.45, 0), (.45, .1), (.28, .2), (.28, .7), (0, .7)], a.x, D1, a.z, 'y', 16, 'grey') if False else None


CZ, CX = -106.4, 10.6


def aircraft_deck(out):
    """Her aircraft deck: steel, the rails her aeroplanes are wheeled along, turntables where they cross, the hatch her hangar's lift comes up by; the columns her catapults turn on, at either edge."""
    A = P('Aircraft_Deck'); out.append(A); y = lambda x, z: U(x, z)
    for s in (1, -1):
        b = y(CX, CZ); A.lathe([(1.75, -.05), (1.75, .08), (1.45, .2), (1.4, .75), (1.55, .85), (1.55, 1.0), (0, 1.0)], s*CX, b, CZ, 'y', 44, 'grey'); A.bolts(26, 1.62, s*CX, b+.08, CZ, r=.026)
        for e in (-.6, .6): A.tube([(s*4.6+e, y(4.6, z)+.05, z) for z in [lerp(-80.0, -118.4, k/10) for k in range(11)]], .05, 4, 'dark'); A.tube([(s*x, y(x, -92.0+e)+.05, -92.0+e) for x in (.6, 2.4, 4.6, 7.0, 9.4)], .05, 4, 'dark')
        for z in (-84.6, -92.0, -106.4, -115.6): A.lathe([(1.5, 0), (1.5, .07), (1.4, .1), (0, .1)], s*4.6, y(4.6, z), z, 'y', 40, 'grey'); A.ring(1.25, .04, s*4.6, y(4.6, z)+.1, z, 'y', 40, 5, 'dark')
        for z in (-88.0, -99.4): A.lathe([(.3, 0), (.3, .06), (.12, .1), (.1, .7), (.16, .74), (0, .8)], s*8.4, y(8.4, z), z, 'y', 12, 'grey')
        for x, z, r, h in ((10.6, -82.6, .36, 1.0), (8.4, -80.8, .4, 1.05), (7.4, -96.6, .32, .9), (7.8, -119.4, .3, .85)): mushroom(A, s*x, y(x, z), z, r, h)
        hatch(A, s*11.4, y(11.4, -86.4), -86.4, .95, 1.4); hatch(A, s*7.6, y(7.6, -102.0), -101.0, .95, 1.4); hosereel(A, s*9.8, y(9.8, -96), -96.2, s*pi/2, .42, .66); A.box(1.4, .9, .7, s*11.6, y(11.6, -90)+.45, -90.4, .05, 'grey', RY(pi/2))
        lines_on(A, side([(ME(z)-.12, z) for z in [lerp(-94.6, -79.0, k/5) for k in range(6)]], s), lambda x, z: y(x, z)-.01, every=1.9)
        for x, z in ((1.9, -100.0), (1.9, -110.0)): A.tube([(s*x, y(x, z)+.04, z-4.6), (s*x, y(x, z)+.04, z+4.6)], .035, 4, 'dark')
    # the seams of its plates
    for z in [-82-3.0*k for k in range(13)]: w = ME(z)-.4; A.tube([(x, y(x, z)+.003, z) for x in [lerp(-w, w, k/10) for k in range(11)]], .014, 4, 'grey')
    z0, z1 = -121.2, -112.4; w = 3.0; A.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: y(x, z)-.02, lambda x, z: y(x, z)+.16, 'grey'); A.tube([(x, y(x, z)+.17, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .05, 5, 'grey', closed=True); [A.box(2*w-.2, .05, .14, 0, y(0, z)+.17, z, .01, 'dark') for z in (-114.6, -116.8, -119.0)]; [A.box(.3, .1, .5, q*w, y(3, z)+.2, z, .02, 'dark') for q in (-1, 1) for z in (-113.6, -116.8, -120.0)]


def fantail(out):
    """Right aft, a deck lower: the doors of her hangar, the crane that lifts her aeroplanes in over the stern, her ensign's staff."""
    F = P('Fantail'); out.append(F); y = lambda x, z: L.deck(x, z, True); z = ZB; b0, b1 = y(0, z-.1), FC(z); w = L.half(z, b1); w0 = L.half(z, L.main_y(z))
    V = [(-w0, L.main_y(z)-.02, z), (w0, L.main_y(z)-.02, z)]+[(w*(1-k/8), L.deck(w*(1-k/8), z, False)+.01, z) for k in range(17)]; F.add(V, [tuple(range(19))[::-1]], 'grey')
    o = [(-3.3, b0+.02), (3.3, b0+.02), (3.3, b1-.35), (-3.3, b1-.35)]; F.tube([(x, v, z-.03) for x, v in o], .07, 6, 'grey', closed=True); F.box(6.5, b1-b0-.5, .06, 0, (b0+b1)/2-.15, z-.02, .02, 'dark'); [F.cube(6.4, .035, .05, 0, b0+.3+.26*k, z-.07, 'grey') for k in range(11)]                                     # the roller door of the hangar
    for s in (1, -1):
        F.push(T(s*5.4, b0+.05, z-.01) @ RY(pi)); F.door(0, 0, 0, 'z+', .72, 1.65); F.port(-s*1.5, 1.6, 0, 'z+', .16); F.pop(); F.rungs(s*4.3, b0+.2, b1, z-.02, 'z-', .42, .33, .12); F.box(.3, .4, .16, s*3.8, b0+1.7, z-.1, .03, 'grey')
        F.tube([(s*(w-.02), v, z-.02) for v in (b0, b1)], .05, 6, 'grey'); bitt(F, s*6.6, y(6.6, -125.0), -125.0, 0, .18, .64, .92); mushroom(F, s*4.6, y(4.6, -127.6), -127.6, .28, .8); hosereel(F, s*6.2, y(6, -123.2), -123.4, 0, .4, .6)
    q = [(L.half(e, L.main_y(e))-.16, e) for e in (-122.6, -124.4, -126.4, -128.2, -129.6, -130.6)]; F_ = [(-x, e) for x, e in q]+[(0, -131.2)]+[(x, e) for x, e in q[::-1]]; lines_on(F, F_[::-1], lambda x, z: y(x, z)-.01, every=1.4); lines_on(F, [(-w+.3, ZB+.15), (w-.3, ZB+.15)], FC(ZB)+.0, every=1.6)
    F.tube([(x, y(x, e)+.03, e) for x, e in [(L.half(e, L.main_y(e)), e) for e in (-122.2, -124, -126, -128, -129.6, -130.8)]+[(0, -131.42)]+[(-L.half(e, L.main_y(e)), e) for e in (-130.8, -129.6, -128, -126, -124, -122.2)]], .07, 6, 'grey')
    us.lattice_crane(F, 0, y(0, -126.2)-.02, -126.2, 0, 11.5, 13.0) if False else crane(F, 0, y(0, -125.8), -125.8)
    zz = -130.2; v = y(0, zz); F.tube([(0, v, zz), (0, v+7.0, zz-1.6)], .06, 8, 'grey'); F.lathe([(.1, 0), (.1, .1), (0, .14)], 0, v+7.0, zz-1.6, 'y', 10, 'grey'); [F.rod((e*.6, v, zz+.9), (0, v+2.6, zz-.6), .03, 5, 'grey') for e in (-1, 1)]


def crane(F, x, y, z):
    """The aeroplane crane: a turning post, an A of lattice stood up over it, the jib laid forward along her deck's middle and held by its wires."""
    F.lathe([(1.3, -.03), (1.3, .1), (1.05, .2), (.95, 1.0), (1.1, 1.1), (1.1, 1.3), (0, 1.3)], x, y, z, 'y', 40, 'grey'); F.bolts(22, 1.18, x, y+.1, z, r=.024); H = 14.4; top = (x, y+H, z)
    F.box(1.9, 1.5, 1.7, x, y+2.1, z-.4, .08, 'grey'); [F.cube(.5, .36, .03, x+q*.5, y+2.3, z-1.26, 'glass') for q in (-1, 1)]; F.box(.7, .8, .9, x+1.2, y+1.8, z-.3, .05, 'grey')
    c = [(x+q*.95, z+e*.8) for q, e in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; pt = lambda k, t: (lerp(c[k % 4][0], x, t*.9), lerp(y+1.3, y+H, t), lerp(c[k % 4][1], z, t*.9))
    for k in range(4): F.tube([pt(k, 0), pt(k, 1)], .07, 7, 'grey')
    n = 7
    for i in range(n):
        for k in range(4): F.rod(pt(k, (i+1)/n), pt(k+1, (i+1)/n), .035, 5, 'grey'); F.rod(pt(k+i, i/n), pt(k+i+1, (i+1)/n), .03, 5, 'grey')
    F.lathe([(.34, 0), (.34, .3), (.2, .36), (0, .37)], *top, 'y', 16, 'grey'); [F.cyl(.26, .1, x+q*.2, y+H-.15, z, 'x', 16, .02, 'dark') for q in (-1, 1)]
    a, b = Vector((x, y+2.9, z+.9)), Vector((x, FC(ZB)+5.0, z+15.0)); L_ = (b-a); side_v = Vector((1, 0, 0)); up = L_.cross(side_v).normalized()*-1; up = up if up.y > 0 else -up
    J = lambda t, u, w: a+L_*t+side_v*(u*lerp(.62, .2, abs(2*t-.7)/1.3))+up*(w*lerp(.62, .16, abs(2*t-.7)/1.3))
    m = 12
    for u, w in ((1, 1), (1, -1), (-1, -1), (-1, 1)): F.tube([tuple(J(k/m, u, w)) for k in range(m+1)], .05, 6, 'grey')
    Q = ((1, 1), (1, -1), (-1, -1), (-1, 1))
    for i in range(m):
        for k in range(4): p, q = Q[k], Q[(k+1) % 4]; F.rod(tuple(J((i+1)/m, *p)), tuple(J((i+1)/m, *q)), .022, 4, 'grey'); F.rod(tuple(J(i/m, *(p if i % 2 else q))), tuple(J((i+1)/m, *(q if i % 2 else p))), .022, 4, 'grey')
    [F.rod((x+q*.2, y+H, z), tuple(b+Vector((q*.15, .2, -.4))), .018, 4, 'rail') for q in (-1, 1)]; F.rod(tuple(b), (b.x, b.y-2.6, b.z), .016, 4, 'rail'); F.box(.22, .42, .26, b.x, b.y-2.7, b.z, .04, 'dark'); F.tube([(b.x, b.y-2.9, b.z), (b.x, b.y-3.2, b.z+.1), (b.x, b.y-3.34, b.z-.04), (b.x, b.y-3.2, b.z-.14)], .03, 6, 'dark')


def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins:
            c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        aerial((s*7.9, TOP-.2, -3.8), (s*6.4, 38.0, MZ-16.4), 1.2); aerial((s*6.0, TOP-.5, -3.6), (s*4.6, 32.6, MZ-11.9), .8); aerial((s*6.4, 38.0, MZ-16.4), (s*1.2, U(0, -78)+1.0, -79.0), 1.6)
        for t in (.35, .5, .65, .8): x, y, z = lerp(3.7, 7.9, t), lerp(TOP-.55, TOP-.35, t)-.2, lerp(-3.2, -3.8, t); w.rod((s*x, y, z), (s*(3.4+2.2*t), B2+1.0, -7.3+1.2*t), .009, 3, 'rail')
        w.rod((s*.2, 39.6, MZ-4.9), (s*2.2, D2+.1, -28.2), .014, 4, 'rail')
    a, b = (-1.5, TOP+8.6, -1.9), (0, U(0, 129.4)+7.2, 129.8); w.tube([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)-4.2*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
