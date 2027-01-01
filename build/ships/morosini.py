"""Steel Currents: Naval Battles. The battleship Francesco Morosini, which her navy laid down in 1915 with three
sisters, stopped the next spring and broke up on the slip: here finished and rebuilt as the thirties rebuilt the
Cavours and the Dorias. Eight 457 mm in four twins, sixteen 135 mm in eight, thirty-two 90 mm in sixteen
stabilised houses down her sides, a round tower, two slim funnels with slanted caps, a catapult on her quarterdeck.

Nobody ever drew her so, and no such ship was built: her hull is on the class's published sizes (morosini_lines.py),
her turrets are the Littorios' house with two broad slots for three, and her upperworks are drawn for the game in
the manner of the ships her navy did rebuild (regia.py, doria.py, roma.py). Metres: x to port, z ahead of her
middle, y over her waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
import doria as do
import borgia as bo
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from morosini_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = lambda z: L.upper_y(z); FM = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
Q = U
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, bands = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, bo.bands))
HC, HD = 10.2, 12.9                                                                   # the roofs of her long house and of the one on it
PF, WH, GL = 14.3, 18.29, 21.3                                                         # her tower: its platform, her wheelhouse, the gallery over that
TZ, KT = 12.6, 1.16                                                                    # its middle; how much broader it is than a light cruiser's
TT = [(58.0, 8.4), (38.6, 12.3), (-36.0, 10.1), (-56.6, 5.6)]
S135 = [(9.9, None, 27.8, .25), (5.25, HC+.3, 22.5, .3), (5.25, HC+.3, -20.4, 1.95), (9.6, None, -29.2, 2.6)]
H90 = [(11.25, 19.1-5.51*i) for i in range(8)]
A37 = [(5.0, PF, 7.4, 1.8), (4.7, 14.0, -2.6, 1.57), (7.3, None, -72.8, 2.3)]
CZ, CV = -90.5, 6.9
KINDS = rg.KINDS
SEATS = [('t457', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S135): SEATS.append(('t135d', f'Second_{s}{i+1}', sg*x, U(x, z)+.22 if v is None else v, z, sg*a))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90d', f'Ninety_{s}{i+1}', sg*x, U(x, z)+.42, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t457'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['t135d'], 'aa': [
    ('h90d', '90 mm/50 Ansaldo 1939', 90, 3.5, 6500, 'dp', (-.05, 1.31), ['Her thirty-two 90 mm/50 in sixteen stabilised houses, eight a side down her forecastle deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda 1932', 37, .4, 3500, 'aa2', (-.17, 1.4), ['Her 37 mm/54 Breda twins: a pair on her tower\'s platform, a pair in tubs between her funnels,', 'and a pair on her quarterdeck.'])]}
FIT = dict(seed=66, dense=1.25, bridges=('Tower_Foot', 'Bridge', 'Tower', 'After_Tower'))
VIEWS = {'port': ((292, 18, 0), (0, 12, 0), 43), 'top': ((0, 302, 0), (0, 0, .01), 42), 'bow': ((-76, 32, 172), (0, 8, 30), 32), 'quarter': ((84, 38, -180), (0, 6, -34), 32), 'bridge': ((-31, 25, 48), (0, 18, 12), 42), 'bridgeaft': ((30, 31, -20), (0, 19, 8), 44), 'tower': ((-19, 33, 38), (0, 26, 12), 38), 'ahead': ((0, 20, 92), (0, 16, 16), 32),
         'waist': ((44, 28, -36), (2, 11, -8), 44), 'funnel': ((30, 30, 20), (0, 15, -4), 44), 'after': ((-32, 26, -62), (0, 11, -28), 42), 'fcsl': ((28, 22, 118), (0, 8, 76), 42), 'stern': ((-34, 14, -132), (0, 4, -92), 40), 'under': ((-44, -17, -134), (0, -6, -84), 34), 'side': ((44, 19, 44), (7, 10, 12), 46), 'guns': ((25, 21, 88), (0, 11, 52), 38), 'aft': ((28, 20, -106), (0, 6, -70), 42)}
F1, F2 = 1.9, -8.0; AZ = -15.4; AL = 17.4                                                  # her funnels; her after tower, the lamps on it
LAMPS = [('sl_eu120', sg*1.9, AL+.07, AZ+1.1, sg) for sg in (1, -1)]+[('sl_eu120', sg*3.55, 16.7+.07, F1+.6, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 66 else 'wood', 16); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t457': 26, 't135d': 34, 'h90d': 40})


def placed(f, y0, z0, y1, z1, k=1.0, ky=1.0):
    """A part drawn for another ship of hers, set down here `k` times as broad and `ky` times as tall about (y0, z0)."""
    def g(out):
        t = []; f(t)
        m = lambda q: (q[0]*k, (q[1]-y0)*ky+y1, (q[2]-z0)*k+z1)
        mv = lambda o: m(o) if isinstance(o, tuple) and len(o) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o) else [mv(v) for v in o] if isinstance(o, list) else o
        for p in t: p.V = [m(q) for q in p.V]; p.rec = [tuple(mv(v) for v in r) for r in p.rec]                                  # and what is noted of her walls and decks for her fitting out goes with it
        out.extend(t)
    g.__name__ = f.__name__; return g


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.7, -52.0, -6.5, 6.7, -76.4, -6.3, ((-74.8, 3.6, 7.2), (-64.6, 4.8, 6.6)), 7.4), q(2.9, -69.0, -6.7, 3.3, -90.2, -6.3, ((-88.6, .9, 4.3),), 9.0)])
    rudder(K, [(-8.8, -94.8), (-6.6, -94.2), (-4.4, -94.0), (-2.6, -94.1)], [(-8.8, -101.4), (-5.4, -102.4), (-1.6, -102.2)], .95); K.lathe([(.55, -4.2), (.55, -1.6)], 0, 0, -96.6, 'y', 20, 'hull'); rudder(K, [(-8.9, -80.6), (-7.6, -80.1), (-6.0, -80.0)], [(-8.8, -84.8), (-7.2, -85.3), (-4.4, -85.2)], .6)
    bilge_keel(K, L, -32, 34, y=lambda z: -7.5+.5*((z-2)/33)**2, d=.9)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (2.8, 4.2, 5.8, 7.4, 9.2, 11, 13, 15, 16.8, 18.1)]], .1, 8, 'hull'); rng = random.Random(15); bt = 2.9; b0, b1 = -58, 60
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 105.2, i/110) for i in range(111)]], .07, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -102.0, i/70) for i in range(71)]], .07, 6, 'grey')
        strake(F, sg, ZB+.1, 104.0, lambda z: sh(z)-.4, .04, 90); strake(F, sg, -100, 100, lambda z: lo(z)-.02 if z > ZB else lo(z)-.45, .03, 100); strake(F, sg, b0, b1, bt, .055, 80); strake(F, sg, b0, b1, .35, .04, 80)               # her belt, a doubled plate's edges
        for e in (b0, b1): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, bt, i/6) for i in range(7)]], .045, 6, 'grey')
        for i in range(56):
            z = -99+3.7*i
            if z > 97: break
            for a, b in (((sh(z)-.4, lo(z)+.05),) if z > ZB+.5 else ())+((lo(z)-.1 if z > ZB else lo(z)-.45, bt if b0 < z < b1 else .25),): z_ = z+(1.85 if b < 4 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .018, 5, 'grey') if a > b+.3 else None
        for z in (84, 62, 44, 22, 0, -24, -50, -68, -90):
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        z = -97.0                                                                                                                                     # her scuttles, two rows the length of her and a third at her ends
        while z < 96:
            z += rng.choice((2.9, 3.2, 3.5, 2.9, 4.8))
            if z > ZB+1.5 and z < 93: scuttle(F, sg, z, sh(z)-1.0)
            if z < 89: scuttle(F, sg, z+.8, lo(z)-(.85 if z > ZB else 1.0), .15)
        for z in (68, 71.4, 74.6, 78, 81.2, 84.6, 88, -62.4, -65.6, -69, -72.2, -76, -79.6, -84): scuttle(F, sg, z, 1.5, .14)
        for z in (74, 54, 36, 16, 4, -14, -32, -54, -76): t = sh(z) if z > ZB else lo(z); b_ = bt+.15 if b0 < z < b1 else 1.0; F.tube([(sg*(L.half(z, t-.55)-.05), t-.55, z)]+[(sg*(L.half(z, v)+.065), v, z) for v in [lerp(t-.65, b_, k/7) for k in range(8)]], .052, 6, 'grey') if t-.7 > b_ else None
        one_anchor(F, sg, 95.6, sh(95.6)-2.1, 1.2)
        q = [(sg*(L.half(z, 5.6)+.21), 5.6, z) for z in [lerp(50, 37, i/6) for i in range(7)]]; F.tube(q, .125, 10, 'wood'); [F.cube(.38, .12, .15, a-sg*.11, b-.16, c, 'grey') for a, b, c in q[::3]]
        z0, z1 = -52.6, -46.6; x, v = sg*(ME(-49.6)+.5), lo(-49.6)-.55; F.stairs((x, v-.05, z0), (x, v+.03, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        for z in (57, 53.6, -39, -42): h = 5.6 if z > ZB else 3.5; F.push(T(sg*(L.half(z, h)+.01), h, z) @ RY(sg*pi/2)); F.ring(.32, .026, 0, 0, 0, 'z', 20, 4, 'grey'); F.pop()


def stripes(out): A = P('Bands'); out.append(A); bands(A, 67.6, 103.4, 3.1)


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 82.0, 95.8; dk = .03
    for sg in (1, -1):
        xc, xh = sg*1.9, sg*3.1; n = 28; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.58, zc+.72)], .105); F.cable([(xc-sg*.8, U(xc, zc)+.5, zc+.15), (xc-sg*.9, U(xc, zc)+.22, zc-.95), (xc-sg*.45, U(xc, zc)+.16, zc-1.9)], .105)
        F.lathe([(.74, 0), (.74, .19), (.58, .38), (.42, .38), (.4, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.25, .5, .75): x, z = f(t); F.box(.58, .33, 1.15, x, U(x, z)+.18, z, .05, 'grey'); F.beam((x, U(x, z)+.33, z), (x, U(x, z)+.72, z-.46), .09, .09, 'dark')
        for x, z, k in ((xc, zc, 1.0), (sg*2.1, 88.4, .62)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 38, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.12, .2), (.84, .44), (.72, .8), (.78, 1.12), (.95, 1.38))], .06*k, 5, 'dark')
            F.bolts(16, 1.27*k, x, v+.08*k, z, r=.028)
        F.lathe([(.14, 0), (.11, .85), (0, .87)], sg*3.9, U(3.9, 80), 80.0, 'y', 12, 'grey'); F.handwheel(.32, sg*3.9, U(3.9, 80)+.96, 80.0, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((1.0, 101.2, .3, .72, 0), (2.7, 92.4, .36, .82, 1), (4.0, 90.0, .34, .8, 0), (4.9, 84.6, .38, .86, 0), (5.7, 79.2, .36, .82, 1), (3.1, 76.4, .4, .9, 0), (6.8, 73.4, .38, .86, 0), (7.6, 67.6, .38, .86, 0), (8.6, 61.6, .4, .9, 0), (9.0, 51.6, .38, .86, 1), (9.4, 44.8, .4, .9, 0), (9.8, 37.6, .38, .86, 0), (8.2, 32.4, .38, .86, 0)): fungo(F, sg*x, U(x, z)+(dk if 68 < z < 101 else 0), z, r, h, bool(w))
        for x, z, w, l in ((5.2, 75.0, .95, 1.35), (7.6, 64.4, .95, 1.35), (8.8, 48.0, .95, 1.4), (10.4, 41.0, .95, 1.35), (9.2, 34.8, .95, 1.4)): hatch(F, sg*x, U(x, z)+(dk if z > 68 else 0), z, w, l)
        for x, z, a in ((5.0, 87.4, .3), (7.8, 70.6, .25), (9.9, 55.4, pi/2), (11.6, 35.0, pi/2)): hosereel(F, sg*x, U(x, z)+(dk if z > 68 else 0), z, sg*a, .42, .66)
        for x, z, a in ((6.3, 81.6, .25), (9.4, 58.4, .1), (11.4, 38.6, 0)): F.box(.85, 1.35, .58, sg*x, U(x, z)+.7, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*7.4, U(7.4, 49.8), 49.8 if False else 46.0, 0, .64, 1.0); us.paravane(F, sg*8.0, U(8.0, 54)+.48, 54.0, pi); raft_flat(F, sg*10.6, U(10.6, 47.6)+.21, 47.2, 1.5, 2.8, .16)
        q = side([(8.9, 65.4), (6.0, 67.6), (3.0, 69.4), (.02, 70.4)], sg); hh = .74; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .055); F.tube([(a, U(a, b)+hh, b) for a, b in q], .046, 6, 'grey')
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.035)); F.side([(0, 0), (0, hh-.05), (-.09, hh-.05), (-.66, .05), (-.66, 0)], .038, 0, mat='grey'); F.pop()
    for z, w, l in ((98.2, .75, .95), (90.4, .9, 1.3), (78.4, 1.0, 1.4), (73.6, 1.5, 1.5), (47.9, 1.2, 1.4)): hatch(F, 0, U(0, z)+(dk if z > 68 else 0), z, w, l)
    v = U(0, 93.4)+dk; F.lathe([(.75, 0), (.75, .1), (.5, .18), (.46, .46), (0, .46)], 0, v, 93.4, 'y', 24, 'grey'); F.box(.92, .66, .74, 0, v+.77, 93.4, .05, 'grey'); [F.cyl(.18, .15, q*.53, v+.79, 93.4, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(103.6), fr(97.6), 1.45); K_.lines(F, fr(93.8), fr(ZB+.5), 1.8); K_.gear(F, tuple(fr(z) for z in (100.4, 86.4, 72.0, 57.0, 43.0, 32.0, -23.4, -38.6)), tuple(fr(z) for z in (83.4, 67.4, 50.4, -32.6)), (), nets=(), rafts=())
    b = U(0, 103.4); F.tube([(.25, b, 103.4), (.25, b+5.4, 103.6)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .14)], .25, b+5.4, 103.6, 'y', 10, 'grey'); [F.rod((.25+q*.5, b, 102.4), (.25, b+2.2, 103.5), .026, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, what her other guns stand on ------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 6.5
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 3 else FM)(z); v1 = y1-.2; A.lathe([(r, y0-.5), (r, v1-.14), (r+.07, v1-.1), (r+.07, v1-.02), (r-.14, v1), (0, v1)], 0, 0, z, 'y', 84, 'grey'); A.ring(r+.02, .05, 0, U(0, z)+.02, z, 'y', 84, 5, 'grey')
        [A.beam(((r+.005)*math.sin(a), y0+.02, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.16, z+(r+.005)*math.cos(a)), .22, .02, 'grey') for a in [2*pi*(k+.5)/18 for k in range(18)]]
        if i in (0, 3): continue
        m = lerp(y0, v1, .54); A.ring(r+.012, .032, 0, m, z, 'y', 84, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if i == 1 else pi)):
            for s in (1, -1):
                for a in (.24, .72, 1.2, 1.68): A.push(RY(s*a)); A.port(0, v1-.75, r, 'z+', .16); A.port(0, y0+1.5, r, 'z+', .16) if i == 1 and a != .72 else None; A.pop()
                A.push(RY(s*.5)); A.door(0, y0+.16, r, 'z+', .7, 1.6); A.pop(); A.push(RY(s*.98)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .4, .33, .12); A.pop(); A.push(RY(s*.1)); A.box(.7, .95, .2, .5, y0+1.1, r+.06, .03, 'grey'); A.pop()
                if i == 1: A.push(RY(s*.72)); A.tube([(-1.1, m+.5, r+.02), (0, m+.48, r+.26), (1.1, m+.5, r+.02)], .16, 9, 'canvas'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, v, z, _ in S135:
            b = U(x, z) if v is None else HC; t = b+.22 if v is None else v; A.lathe([(2.34, b-.25), (2.34, t-.2), (2.42, t-.17), (2.42, t-.14), (0, t-.14)], s*x, 0, z, 'y', 54, 'grey'); A.ring(2.36, .03, s*x, b+.04, z, 'y', 54, 5, 'grey')
        for i, (x, z) in enumerate(H90):                                                                                                   # low round pedestals, each with its foot's flange, its trunks
            b = U(x, z); v = b+.37; A.lathe([(2.4, b-.25), (2.4, b+.1), (2.3, b+.14), (2.3, v-.1), (2.36, v-.08), (2.36, v), (0, v)], s*x, 0, z, 'y', 54, 'grey')
            for a in (1.2, 1.75, 5.0): A.push(T(s*x, 0, z) @ RY(s*a)); A.box(.24, .2, .16, 0, b+.24, 2.36, .02, 'grey'); A.pop()
        for i in range(7): z = lerp(H90[i][1], H90[i+1][1], .5); x = 13.55; A.box(.46, .72, 1.0, s*x, U(x, z)+.37, z, .04, 'grey'); A.cube(.04, .46, .78, s*(x+.24), U(x, z)+.39, z, 'dark') if i % 2 else None; ready_box(A, s*8.55, U(8.5, z), z, 1.0, .9, .5, s*pi/2)
        x, z = 11.2, 31.6; ready_box(A, s*x, U(x, z), z, 1.0, .9, .5, s*.6); ready_box(A, s*10.4, U(10.4, -33), -33.2, 1.0, .9, .5, s*2.6)


# ---- the houses down her middle -----------------------------------------------------------------------------------------------------------------------
H1 = [(4.6, -23.2), (7.2, -22.6), (7.9, -20.6), (7.9, -10.0), (7.9, 2.0), (7.9, 14.0), (7.9, 23.6), (7.2, 25.6), (4.6, 26.8), (2.4, 30.6)]
H2 = [(1.9, -18.6), (2.8, -18.0), (3.1, -16.4), (3.1, -8.0), (3.1, 2.0), (3.1, 7.2)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(52)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')                                  # the wall her deck is cut down at
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .055, 6, 'grey')
    storey(A, H1, 7.0, HC, {0: (.5,), 2: (.25, .75), 3: (.2, .55, .85), 4: (.15, .5, .85), 5: (.3, .75), 7: (.5,), 8: (.5,)}, 9.0, rng, 1.75, .1, foot=lambda x, z: U(x, z)); storey(A, H2, HC, HD, {1: (.5,), 2: (.3, .8), 3: (.35, .85), 4: (.45,)}, 11.95, rng, 1.6, .1)
    for s in (1, -1):
        A.stairs((s*9.4, U(9.4, ZB-2.4), ZB-2.5), (s*9.4, U(9.4, ZB+.2), ZB+.05), .9); [A.port(s*x, U(x, ZB-.5)+1.5, ZB-.01, 'z-', .16) for x in (3.4, 5.0, 11.2, 12.4)]; A.door(s*7.4, U(7.4, ZB-.5)+.12, ZB-.01, 'z-', .7, 1.6); [A.cube(.13, 2.3, .025, s*x, 5.8, ZB-.01, 'grey') for x in (2.2, 4.2, 6.4, 8.3, 10.6, 13.0)]
        for z, w in ((-15.4, 1.7), (-4.4, 1.6), (7.6, 1.8), (17.6, 1.6)): A.push(T(s*7.92, U(7.9, z)+1.5, z) @ RY(s*pi/2)); A.box(w, 1.05, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.42+.135*k, .09, 'dark') for k in range(7)]; A.pop()
        for z, w in ((-11.6, 1.4), (4.8, 1.5)): A.push(T(s*3.12, HC+1.25, z) @ RY(s*pi/2)); A.box(w, 1.0, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.4+.13*k, .09, 'dark') for k in range(7)]; A.pop()
        lines_on(A, side([(4.7, -23.1), (7.1, -22.5), (7.8, -20.6), (7.8, -7.0)], s), HC, every=1.6); lines_on(A, side([(7.8, 4.4), (7.8, 23.6), (7.1, 25.5), (4.6, 26.7), (2.5, 30.4)], s), HC, every=1.6); lines_on(A, side([(3.0, -16.2), (3.0, -4.6)], s), HD, every=1.4)
        for z in (-9.2, 9.6): A.rungs(s*7.92, U(7.9, z)+.2, HC-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        A.rungs(s*3.12, HC+.2, HD-.1, -13.6, 'x+' if s > 0 else 'x-', .4, .33, .11); x = 8.4; A.stairs((s*x, U(x, 14.4), 13.6 if False else 17.2), (s*x, HC, 13.8), .66) if False else None; A.stairs((s*3.65, HC, 5.4), (s*3.65, HD, 2.6), .62) if False else None
        for x, z, r, h in ((4.6, -15.6, .38, .85), (6.9, 10.6, .38, .85), (6.7, 16.2, .38, .85), (4.2, 6.2, .36, .82), (3.4, 28.0, .36, .82), (7.0, -15.2, .36, .82)): fungo(A, s*x, HC, z, r, h)
        hatch(A, s*6.2, HC, 13.4, .95, 1.3); hatch(A, s*6.4, HC, -12.8 if False else -17.0, .95, 1.3) if False else None; cowl(A, s*5.2, HC, 9.6, 0, .32, 1.8); cowl(A, s*4.2, HC, -13.0, pi, .32, 1.8); hosereel(A, s*7.0, HC, 7.8, s*pi/2, .4, .6); hosereel(A, s*6.9, HC, -11.6, s*pi/2, .4, .6); ready_box(A, s*7.2, HC, 18.8, .95, .7, .46, s*pi/2); ready_box(A, s*7.2, HC, -16.6, .95, .7, .46, s*pi/2)
    lines_on(A, [(-4.6, -23.1), (4.6, -23.1)], HC, every=1.5); lines_on(A, [(-2.4, 30.45), (2.4, 30.45)], HC, every=1.4); lines_on(A, [(-1.8, -18.5), (1.8, -18.5)], HD, every=1.1)
    # the old armoured control tower ahead of the new one, kept
    round_(A, 0, 21.2, [(2.05, HC-.02), (2.05, 13.6), (2.12, 13.64), (2.12, 14.5), (2.0, 14.62), (0, 14.62)], 48, beads=((2.05, HC+.08), (2.12, 13.66), (2.12, 14.48)))
    for a in (0, .55, -.55, 1.1, -1.1, 1.65, -1.65): A.push(T(0, 14.05, 21.2) @ RY(a)); A.box(.7, .2, .06, 0, 0, 2.12, .02, 'grey'); A.cube(.54, .09, .03, 0, 0, 2.155, 'black'); A.pop()
    A.push(T(0, 0, 21.2) @ RY(2.6)); A.door(0, HC+.1, 2.05, 'z+', .62, 1.5); A.pop(); A.push(T(0, 0, 21.2) @ RY(-2.2)); A.rungs(0, HC+.2, 14.6, 2.05, 'z+', .36, .33, .12); A.pop()
    round_(A, 0, 21.2, [(.62, 14.6), (.62, 14.9), (.5, 15.0), (.48, 15.3), (.7, 15.36), (.7, 15.5), (0, 15.5)], 26); director152(A, 0, 15.5, 21.2, 0)


# ---- her tower's foot and the platform round it ------------------------------------------------------------------------------------------------------------------------
FO = [(2.9, 6.6), (4.1, 7.2), (4.3, 9.0), (4.3, 13.4), (3.7, 16.0), (2.4, 17.6), (1.1, 18.2)]
PO = smooth([(2.4, 4.9), (5.6, 5.1), (6.7, 6.4), (6.9, 9.0), (6.7, 12.4), (5.9, 15.6), (4.1, 18.2), (2.2, 19.2), (.9, 19.4)], 2)
def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); rng = random.Random(29); storey(B, FO, HC, PF-.13, {1: (.5,), 2: (.3, .8), 3: (.55,), 4: (.5,)}, 12.7, rng, 1.35, .02); f = whole(PO); deck_plate(B, mirror(PO), PF, .12); shield(B, f, PF-.12, PF+1.15, every=1.1); plated(B, f, PF-.08, PF+1.1, 1.45); lines_on(B, [(-2.4, 4.9), (2.4, 4.9)], PF, every=1.1)
    for s in (1, -1):
        for z in (6.0, 8.4, 10.8, 13.2): bracket(B, (s*4.2, z), (s*max(a for a, c in PO if abs(c-z) < 1.7)*.985, z), PF-.12, 1.0, .055)
        for x, z, a, b in ((5.2, 16.4, 3.4, 15.6), (3.0, 18.4, 2.0, 17.3)): bracket(B, (s*a, b), (s*x, z), PF-.12, .9, .055)
        pillar(B, s*5.6, HC, PF-.12, 5.8, .1); pillar(B, s*6.1, HC, PF-.12, 9.4, .1)
        x, v, z, _ = A37[0]; B.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v-.02, z, 'y', 32, 'grey'); [ready_box(B, s*a, PF, b, .95, .8, .46, c) for a, b, c in ((2.6, 5.6, pi), (6.1, 10.6, s*pi/2))]
        voicepipes(B, s*5.4, PF, 14.4, -s*pi/2, 3); sight(B, s*5.8, PF, 12.2, s*1.35); glasses(B, s*4.0, PF, 17.2, s*.7); B.box(1.2, .85, .5, s*1.6, PF+.45, 18.5, .04, 'grey', RY(s*.25)); signal12(B, s*6.1, PF, 13.4 if False else 9.0+4.2, s*1.5, 1.25) if False else None; glasses(B, s*5.6, PF, 5.9, s*2.2)
        # the after wings' screens end at a gap for the ladder up from the boat deck
        B.rungs(s*3.0, HC+.2, PF+1.0, 6.55, 'z-', .38, .33, .14)
        # the 135 mm battery's director, a drum on its own column before the tower's shoulder
        x, z = 5.7, 17.4; round_(B, s*x, z, [(1.35, HC-.02), (1.35, HC+.3), (1.0, HC+.55), (.95, 15.7), (1.35, 16.25), (1.5, 16.35), (1.5, 16.45), (0, 16.45)], 40, beads=((1.0, 11.8), (.98, 14.0))); director152(B, s*x, 16.45, z, s*pi/2); c = ring_of(s*x, z, 1.9, 0, 2*pi, 28); B.prism(c, 16.33, 16.4, 'dark'); stanchions(B, [(a, 16.4, b) for a, b in c+c[:1]], h=.9, wires=2, every=1.1); B.push(T(s*x, 0, z) @ RY(s*2.2)); B.rungs(0, HC+.8, 16.4, 1.0, 'z+', .36, .33, .14); B.pop()


bridge = placed(bo.bridge, bo.PF, bo.TZ, PF, TZ, KT, (GL-PF)/(bo.GL-bo.PF))


# ---- her tower's head: a cone, three drums one over the other, the rangefinders' ears on the lowest, the high-angle directors on her shoulders, the set --------------------------------------
D1, D2, D3 = 25.6, 29.0, 31.6
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 58; c = TZ
    for i, (yb, y0, y1, r) in enumerate(((GL-.02, 22.6, D1, 2.9), (D1-.02, 26.5, D2, 2.25), (D2-.02, 29.5, D3, 1.75))):
        B.lathe([(r-.45, yb), (r-.38, y0-.4), (r-.03, y0), (r, y0+.06), (r, y1-.05), (r-.05, y1), (0, y1)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .028, 0, y, c, 'y', n, 5, 'grey') for y in (y0+.08, y1-.07)]
        for k in range(14):
            a = 2*pi*(k+.5)/14
            if i or abs(abs((a+pi) % (2*pi)-pi)-1.75) > .5: B.beam((r*1.002*math.sin(a), y0+.12, c+r*1.002*math.cos(a)), (r*1.002*math.sin(a), y1-.12, c+r*1.002*math.cos(a)), .12, .02, 'grey')
        for a in (0, .42, -.42, .84, -.84, 2.4, -2.4):
            with B.at(T(0, y0+(y1-y0)*.62, c) @ RY(a)):
                if a == 0: B.box(.62, .42, .3, 0, 0, r+.05, .04, 'grey'); B.cube(.44, .22, .03, 0, 0, r+.21, 'glass'); B.cube(.72, .04, .38, 0, .25, r+.1, 'grey')
                elif abs(a) == .42: B.lathe([(.24, -.02), (.24, .12), (.19, .15), (.19, .08), (0, .08)], 0, 0, r, 'z', 18, 'grey'); B.lathe([(.18, .09), (0, .09)], 0, 0, r, 'z', 14, 'glass')
                else: B.port(0, .04, r, 'z+', .15)
        B.push(T(0, yb+.1 if i == 0 else y0+.1, c) @ RY(pi)); B.door(0, 0, r-.36 if i == 0 else r, 'z+', .54, 1.4); B.pop()
    for ya, yb_, r0, r1, l1, sc_ in ((22.95, D1-.15, 1.9, 4.6, 1.15, 1), (26.75, D2-.3, 1.5, 3.3, .8, 2)):                                                                      # the two pairs of ears
        for s in (1, -1):
            with B.at(T(0, 0, c) @ RY(s*1.75)):
                o = lambda k: [(x, z) for x, z in rrect(-l1+k, r0, l1-k, r1-k, .4, 5)]; R_ = [[(x, y, z) for x, z in o(k)] for y, k in ((ya-.42, .36), (ya, .05), (ya+.1, 0), (yb_-.1, 0), (yb_, .06))]; B.loft([q[::-1] for q in R_][::-1], 'grey'); [B.tube([(x, y, z) for x, z in o(0)], .024, 5, 'grey', closed=True) for y in (ya+.12, yb_-.12)]
                h = yb_-ya; zz = r1-.72; B.box(.06, h*.55, .8, -s*(l1+.01), ya+h*.45, zz, .02, 'grey'); B.cube(.04, h*.36, .54, -s*(l1+.05), ya+h*.45, zz, 'black'); B.cube(.3, .05, .92, -s*(l1+.13), ya+h*.76, zz, 'grey'); B.port(0, ya+h*.48, r1, 'z+', .15)
    for r, y in ((2.86, D1), (2.2, D2), (1.7, D3)): m = 26; q = [(r*math.sin(a), y, c+r*math.cos(a)) for a in [2*pi*k/m for k in range(m)]]; stanchions(B, q+[q[0]], h=.8, wires=2, every=.95)
    B.push(T(0, 0, c) @ RY(pi-.5)); B.rungs(0, GL+.2, D1, 2.9, 'z+', .34, .33, .14); B.rungs(.1, D1+.2, D2, 2.25, 'z+', .34, .33, .14); B.pop(); gufo(B, 0, D3, c)
    for s in (1, -1):
        # a high-angle director each side of the tower's root, on a bracketed stage behind the gallery
        x, z = 4.15, 9.6; round_(B, s*x, z, [(.9, GL-1.9), (1.15, GL-1.2), (1.75, GL-.35), (1.8, GL-.1), (1.8, GL+.02), (0, GL+.02)], 40, beads=((1.8, GL-.08),)); director90(B, s*x, GL+.02, z, s*pi/2); [B.beam((s*3.0, v, 11.0), (s*(x-.4), v, z), .2, .3, 'grey') for v in (GL-1.0,)]
        B.beam((s*2.1, D3-.7, c-.9), (s*4.2, D3-.6, c-1.3), .08, .1, 'grey') if False else None


# ---- her foremast behind it, a lattice yard for her signals -----------------------------------------------------------------------------------------------------------------------------------------------
MZ = 7.0
def foremast(out):
    M = P('Foremast'); out.append(M); pole(M, (0, PF, MZ), (0, 34.4, MZ), lambda y: .34 if y < 24 else .27); pole(M, (0, 34.2, MZ), (0, 47.6, MZ), lambda y: lerp(.18, .06, (y-34.2)/13.4)); [M.ring(.36, .028, 0, y, MZ, 'y', 20, 5, 'grey') for y in (16.4, 20.6, 25.4, 28.8, 33.0)]; M.rungs(0, PF+.3, 34.0, MZ-.32, 'z-', .36, .33, .12)
    for v, z1 in ((22.4, TZ-3.0), (D1+.1, TZ-2.6), (D2+.1, TZ-2.0)): o = [(.5, MZ-.8), (.58, MZ+.6), (.5, z1)]; deck_plate(M, mirror(o), v, .08); [lines_on(M, side(o, s), v, h=.95, wires=3, every=.9) for s in (1, -1)]; [M.beam((s*.45, v-.16, MZ-.5), (s*.45, v-.16, z1), .08, .2, 'grey') for s in (1, -1)]
    v = 30.4
    for s in (1, -1):
        for z in (MZ-.32, MZ+.32): M.tube([(s*.3, v-.02, z), (s*6.6, v+.12, MZ+(z-MZ)*.3)], .048, 6, 'grey'); M.tube([(s*.3, v-1.1, MZ), (s*3.7, v-.35, z), (s*6.4, v+.05, MZ)], .038, 5, 'grey')
        for k in range(6): x = 1.2+k*.86; w = .32*(1-.7*x/6.6); M.rod((s*x, v+.02, MZ-w), (s*x, v+.02, MZ+w), .02, 4, 'grey'); M.rod((s*x, v+.02, MZ), (s*(x+.4), v-.92+.15*x, MZ), .02, 4, 'grey')
        for x in (2.2, 3.5, 4.8, 6.3): M.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], s*x, v-.03, MZ, 'y', 8, 'dark')
    M.lathe([(.3, 33.4), (.75, 34.0), (1.2, 34.25), (1.25, 34.3), (1.25, 34.36), (0, 34.36)], 0, 0, MZ, 'y', 32, 'grey'); shield(M, ring_of(0, MZ, 1.23, 0, 2*pi, 26)[:26], 34.3, 35.5, closed=True, every=.9)
    yard_on(M, 40.6, MZ, 4.4, .07); yard_on(M, 45.2, MZ, 2.3, .045, drops=(.5, .9)); [[M.box(.22, .32, .22, q*.29, y, MZ, .03, 'dark') for q in (-1, 1)] or None for y in (36.6, 38.0, 39.4)]; M.lathe([(.08, 0), (.18, .08), (.2, .26), (.1, .4), (0, .44)], 0, 47.5, MZ, 'y', 14, 'dark')


# ---- her funnels, the lamps' stages on the fore one, the light guns' tubs between them -------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); capped_funnel(A, F1, (2.25, 2.1), (3.1, 2.9), HD, 22.2, 25.0, 1.86, 2.6, hoops=7); capped_funnel(A, F2, (2.2, 2.05), (2.9, 2.7), HD, 20.6, 23.2, 1.82, 2.42, hoops=6)
    B = P('Lamp_Stages'); out.append(B)
    for s in (1, -1):
        y, z = 16.7, F1+.6; o = [(1.6, z-1.9), (3.4, z-1.8), (4.6, z-1.0), (4.9, z), (4.6, z+1.0), (3.4, z+1.8), (1.6, z+1.9)]; q = o if s > 0 else [(-a, b) for a, b in o]; k = q if s > 0 else q[::-1]; B.prism(k, y-.1, y, 'grey', top=False); B.prism(k, y-.002, y, 'deck', bottom=False); u = q[1:-1]; shield(B, u, y-.1, y+.5, every=1.0); lines_on(B, u, y+.45, h=.55, wires=2, every=1.1); plated(B, u, y-.06, y+.46, 1.2)
        for e in (-1.2, 0, 1.2): bracket(B, (s*2.0, z+e*.7), (s*4.55, z+e), y-.1, 1.3, .055)
        B.lathe([(.72, 0), (.72, .05), (0, .05)], s*3.55, y, z, 'y', 30, 'grey')
        x, v, z, _ = A37[1]; c = ring_of(s*x, z, 1.95, 0, 2*pi, 32)[:32]; B.lathe([(1.15, HC-.02), (1.15, 12.9), (1.3, 13.1), (1.85, v-.4), (1.95, v-.05), (1.95, v), (0, v)], s*x, 0, z, 'y', 40, 'grey'); shield(B, c, v-.12, v+1.0, closed=True, every=1.05); B.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v, z, 'y', 32, 'grey'); [B.ring(1.165, .026, s*x, yy, z, 'y', 40, 5, 'grey') for yy in (HC+.06, 11.6)]
        B.push(T(s*x, 0, z) @ RY(s*2.4)); B.door(0, HC+.08, 1.15, 'z+', .54, 1.4); B.pop(); B.push(T(s*x, 0, z) @ RY(s*.3)); B.rungs(0, HC+.2, v+.9, 1.95, 'z+', .34, .33, .14); B.pop(); [ready_box(B, s*x+1.52*math.sin(a), v, z+1.52*math.cos(a), .62, .6, .32, a) for a in (s*-1.2, s*-2.0)]


# ---- her after tower: a drum, her second control on it, two lamps, her mainmast ----------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    B = P('After_Tower'); out.append(B); B.crease = 28; n = 50; z = AZ-.6
    B.lathe([(2.0, HD-.02), (2.0, HD+.12), (1.85, HD+.3), (1.8, 14.7), (2.2, 15.2), (2.25, 15.3), (2.25, AL-.1)], 0, 0, z, 'y', n, 'grey'); [B.ring(r+.012, .028, 0, y, z, 'y', n, 5, 'grey') for r, y in ((1.8, 14.65), (2.25, 15.32), (2.25, AL-.35))]
    for k in range(12): a = 2*pi*(k+.5)/12; B.beam((2.253*math.sin(a), 15.4, z+2.253*math.cos(a)), (2.253*math.sin(a), AL-.4, z+2.253*math.cos(a)), .12, .02, 'grey')
    for s in (1, -1):
        for a in (.3, .9, 1.5, 2.1, 2.7): B.push(T(0, 0, z) @ RY(s*a)); B.port(0, 16.35, 2.25, 'z+', .15); B.port(0, 14.0, 1.82, 'z+', .14) if a in (.9, 2.1) else None; B.pop()
        B.push(T(0, 0, z) @ RY(s*1.5)); B.door(0, HD+.3, 1.84, 'z+', .58, 1.35); B.pop(); B.push(T(0, 0, z) @ RY(s*2.45)); B.rungs(0, HD+.5, AL, 2.2, 'z+', .34, .33, .14) if s > 0 else jbox(B, 0, 13.9, 1.82, 0); B.pop()
    o = smooth([(1.0, z-3.2), (2.3, z-2.9), (3.1, z-1.7), (3.2, z), (3.2, z+2.0), (2.6, z+3.0), (1.0, z+3.3)], 3); f = whole(o); deck_plate(B, mirror(o), AL, .1); shield(B, f, AL-.75, AL+.5, every=1.0); plated(B, f, AL-.7, AL+.44, 1.3); lines_on(B, f, AL+.46, h=.55, wires=2, every=1.2); shield(B, [(-1.0, z-3.2), (1.0, z-3.2)], AL-.75, AL+.5, every=1.0)
    for s in (1, -1): B.lathe([(.72, 0), (.72, .05), (0, .05)], s*1.9, AL, AZ+1.1, 'y', 30, 'grey'); glasses(B, s*2.6, AL, z-.6, s*1.7); voicepipes(B, s*.9, AL, z-2.8, s*2.7, 2, .9)
    round_(B, 0, z-1.3, [(1.0, AL), (1.0, AL+.12), (.72, AL+.3), (.7, AL+1.6), (1.0, AL+1.9), (1.0, AL+2.0), (0, AL+2.0)], 34, beads=((.72, AL+.9),)); director152(B, 0, AL+2.0, z-1.3, pi)
    zm = z+.9; pole(B, (0, AL, zm), (0, 29.6, zm), lambda y: .36 if y < 24 else .3); B.lathe([(.7, AL), (.7, AL+.12), (.45, AL+.4)], 0, 0, zm, 'y', 24, 'grey'); B.rungs(0, AL+.3, 29.0, zm+.3, 'z+', .34, .33, .1); [B.ring(.38, .026, 0, y, zm, 'y', 18, 5, 'grey') for y in (20, 23, 26)]
    B.lathe([(.3, 28.6), (.7, 29.1), (1.1, 29.3), (1.15, 29.35), (1.15, 29.42), (0, 29.42)], 0, 0, zm, 'y', 28, 'grey'); shield(B, ring_of(0, zm, 1.13, 0, 2*pi, 24)[:24], 29.35, 30.4, closed=True, every=.9); pole(B, (0, 29.4, zm), (0, 41.4, zm), lambda y: lerp(.18, .055, (y-29.4)/12)); yard_on(B, 32.6, zm, 3.8, .06); yard_on(B, 38.6, zm, 2.4, .045, drops=(.45, .85)); B.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 41.4, zm, 'y', 12, 'dark')
    B.tube([(0, 25.6, zm-.3), (0, 28.6, zm-3.2)], .05, 6, 'wood'); B.rod((0, 29.2, zm-.2), (0, 28.6, zm-3.2), .014, 4, 'rail')                                                                    # her ensign's gaff
    # a derrick each side abaft the after funnel, its lattice boom laid ahead over her boats
    for s in (1, -1):
        x, zz = s*3.75, -12.2; B.lathe([(.5, HC-.02), (.5, HC+.12), (.3, HC+.3), (.26, 17.2), (.32, 17.3), (.32, 17.5), (0, 17.6)], x, 0, zz, 'y', 22, 'grey'); a, b = Vector((x+s*.3, HC+1.3, zz+.3)), Vector((s*6.5, 13.9, -2.0)); n = 12; w = lambda t: .1+.15*math.sin(pi*min(1, t*1.05))**.6; d = (b-a).normalized(); s_ = d.cross(Vector((0, 1, 0))).normalized(); u_ = s_.cross(d); R_ = [[tuple(a+(b-a)*(i/n)+s_*(p*w(i/n))+u_*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [B.tube([r[k] for r in R_], .036, 6, 'grey') for k in range(4)]
        for i in range(n):
            for k in range(4): B.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .018, 4, 'grey'); B.rod(R_[i][k], R_[i][(k+1) % 4], .018, 4, 'grey')
        B.box(.5, .6, .5, x+s*.1, HC+1.25, zz+.15, .05, 'grey'); B.lathe([(.22, -.05), (.22, .05), (0, .05)], b.x, b.y+.05, b.z, 'x', 18, 'dark'); [B.rod((x+q*.08, 17.4, zz), (b.x+q*.08, b.y+.16, b.z), .016, 4, 'rail') for q in (-1, 1)]; [B.rod((b.x+q*.07, b.y, b.z), (b.x+q*.07, b.y-1.0, b.z), .013, 4, 'rail') for q in (-1, 1)]; B.lathe([(0, 0), (.11, -.05), (.16, -.24), (.11, -.42), (.04, -.48), (.04, -.62), (0, -.62)], b.x, b.y-.95, b.z, 'y', 14, 'dark')


# ---- her boats and the gear along her decks ---------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1): cradle(A, s*6.35, HC, 1.6, 8.6, .55); us.launch(A, s*6.35, HC+.5, 1.6, 9.2, 2.5, 1.45, cover=s > 0); cradle(A, s*6.2, HC, -8.4, 8.0, .5); seabee(A, s*6.2, HC+.45, -8.2, 8.6, 2.2, 1.4) if s > 0 else us.launch(A, s*6.2, HC+.45, -8.4, 8.4, 2.3, 1.35, cover=True); K_.davit_boat(A, s, fr(-61.0), s > 0, 7.4, -.5)


def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((12.0, 24.0, .38, .86), (8.6, 25.0, .36, .82), (12.6, -24.4, .38, .86), (8.6, -24.6, .36, .82), (10.8, -40.6, .38, .86), (7.6, -30.6, .36, .82), (10.6, -48.4, .38, .86), (9.6, -53.0, .4, .9), (8.0, -57.4 if False else -70.0, .38, .86), (8.0, -66.0, .4, .9)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((12.2, 22.6 if False else 31.8, .95, 1.4), (9.8, -25.6, .95, 1.4), (11.6, -41.0 if False else -32.8, .95, 1.4), (11.0, -51.2, .95, 1.4), (9.4, -59.0, .95, 1.4), (7.2, -68.6, .95, 1.4)): hatch(A, s*x, U(x, z), z, w, l)
        for x, z in ((12.9, 29.8), (12.8, -26.6), (11.2, -46.2), (9.4, -64.0)): hosereel(A, s*x, U(x, z), z, s*pi/2, .44, .66)
        for x, z in ((12.4, 34.4), (10.9, -55.4)): A.box(1.4, .9, .7, s*x, U(x, z)+.46, z, .05, 'grey', RY(pi/2))
        cowl(A, s*8.6, U(8.6, 30.6), 30.6, 0, .34, 1.9); cowl(A, s*8.0, U(8, -26.4), -27.0, pi, .34, 1.9); raft_flat(A, s*9.4, U(9.4, -48)+.21, -45.6, 1.5, 2.8, .16); raft_flat(A, s*8.6, U(8.6, -70)+.21, -69.6 if False else -56.6, 1.5, 2.8, .16) if False else None
    v = U(0, ZB+.2); lines_on(A, [(-13.4, ZB+.16), (-10.1, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(10.1, ZB+.16), (13.4, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(-8.7, ZB+.16), (8.7, ZB+.16)], lambda x, z: U(x, z), every=1.5)


# ---- her quarterdeck: her light guns, the fixed girder of her catapult, the crane on her port quarter -----------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        x, _, z, _a = A37[2]; b = Q(x, z); A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, b-.02, z, 'y', 32, 'grey'); shield(A, ring_of(s*x, z, 1.7, 0, 2*pi, 30)[:30], b-.06, b+1.05, closed=True, every=1.05); [ready_box(A, s*x+1.36*math.sin(a), b, z+1.36*math.cos(a), .66, .6, .34, a) for a in (.5, -.5)]
        for x, z, r, h in ((4.6, -70.6, .4, .9), (5.0, -77.6, .38, .86), (7.6, -83.4, .38, .86), (6.4, -88.0, .36, .82), (5.4, -93.6, .34, .78), (3.6, -99.4, .32, .74)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((6.0, -80.6, .95, 1.4), (5.0, -91.0, .9, 1.3)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*7.2, Q(7.2, -85.6), -85.6, s*1.4, .42, .64); cable_drum(A, s*2.8, Q(2.8, -76.0), -75.6, 0, .6, .95); raft_flat(A, s*8.0, Q(8, -79)+.21, -79.8, 1.4, 2.6, .15) if s < 0 else None
        A.lathe([(a*.7, b*.7) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*4.0, Q(4, -96.8), -96.6, 'y', 30, 'grey')
    z, w, l = -71.0, 1.9, 2.5; v = Q(0, z); A.prism(mirror([(w/2, z-l/2), (w/2, z+l/2)]), v-.05, v+.65, 'grey', bottom=False)
    for q in (-1, 1): A.push(T(q*w*.25, v+.8, z) @ RZ(-q*.42)); A.box(w*.56, .06, l*.98, 0, 0, 0, .01, 'grey'); [A.cube(w*.4, .02, .5, 0, .035, e, 'glass') for e in (-.75, 0, .75)]; A.pop(); A.side([(z+q*l*.47-.04, v+.63), (z+q*l*.47+.04, v+.63), (z+q*l*.47+.04, v+1.04), (z+q*l*.47-.04, v+1.04)], .5, 0, mat='grey')
    hatch(A, 0, Q(0, -75.6), -75.6, 1.3, 1.6)
    K_.lines(A, fr(ZB-.8), fr(-46.4), 1.6); K_.lines(A, fr(-52.8), fr(-101.4), 1.8); K_.gear(A, tuple(fr(z) for z in (-50.4 if False else -54.4, -67.4, -82.0, -98.4)), tuple(fr(z) for z in (-60.6, -86.4)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-101.6, -103.2, -104.6, -105.5)]+[(0, -105.8)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -105.4))-.01, every=1.2)
    v = Q(0, -104.4); A.tube([(-1.15, v, -104.2), (-1.15, v+5.0, -105.4)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], -1.15, v+5.0, -105.4, 'y', 10, 'brass'); [A.rod((-1.15+q*.5, v, -103.3), (-1.15, v+1.9, -104.6), .026, 5, 'grey') for q in (-1, 1)]


def catapult_bed(out):
    """What her catapult's girder is bolted down on: three trestles of plate along her middle."""
    A = P('Catapult_Bed'); out.append(A)
    for z in (-82.4, -87.8, -93.2, -98.4):
        v = Q(0, z); A.box(2.5, .1, 1.1, 0, v+.05, z, .02, 'grey'); A.bolts(12, .52, 0, v+.1, z, r=.03)
        for s in (1, -1): A.front([(s*1.1, v+.1), (s*.62, CV-.36), (s*.4, CV-.36), (s*.7, v+.1)][::-s], .5, z, mat='grey'); A.front([(s*1.1, v+.1), (s*.62, CV-.36), (s*.4, CV-.36), (s*.7, v+.1)][::s], .5, z, mat='grey') if False else None
        A.beam((-.9, lerp(v, CV, .45), z), (.9, lerp(v, CV, .45), z), .12, .16, 'grey'); A.box(1.5, .12, .7, 0, CV-.3, z, .02, 'grey')


def crane(out):
    A = P('Stern_Crane'); out.append(A); x0, z0 = 8.0, -77.6; v = Q(x0, z0); A.lathe([(.95, v-.2), (.95, v+.1), (.7, v+.2), (.62, v+.9), (.7, v+1.0), (.7, v+1.12), (0, v+1.12)], x0, 0, z0, 'y', 30, 'grey'); A.bolts(14, .84, x0, v+.1, z0, r=.028)
    A.lathe([(.42, v+1.1), (.36, v+3.4), (.24, v+6.8), (.3, v+6.9), (.3, v+7.15), (0, v+7.2)], x0, 0, z0, 'y', 22, 'grey'); a, b = Vector((x0, v+1.9, z0-.4)), Vector((x0+1.6, v+12.6, z0-7.4)); n = 14; u = (b-a).normalized(); s_ = u.cross(Vector((0, 1, 0))).normalized(); w_ = s_.cross(u); K = lambda t: (.12+.34*math.sin(pi*min(1, .12+t*.88)))*.86
    c = lambda t, i: a+(b-a)*t+s_*(K(t)*(1 if i in (0, 1) else -1))+w_*(K(t)*.8*(1 if i in (0, 3) else -1))
    for i in range(4): A.tube([tuple(c(t/n, i)) for t in range(n+1)], .047, 6, 'grey')
    for k in range(n):
        for i in range(4): j = (i+1) % 4; (A.rod(tuple(c(k/n, i)), tuple(c((k+1)/n, j)), .023, 4, 'grey') if (k+i) % 2 else A.rod(tuple(c(k/n, j)), tuple(c((k+1)/n, i)), .023, 4, 'grey')); A.rod(tuple(c(k/n, i)), tuple(c(k/n, j)), .021, 4, 'grey')
    for q in (-1, 1): A.rod((x0+q*.1, v+7.0, z0), tuple(b+s_*q*.1+w_*.1), .02, 4, 'rail')
    A.cyl(.27, .15, b.x, b.y-.05, b.z, 'x', 20, .02, 'dark'); [A.rod((b.x+q*.05, b.y-.3, b.z), (b.x+q*.05, b.y-2.2, b.z), .014, 4, 'rail') for q in (-1, 1)]; A.lathe([(0, 0), (.13, .06), (.15, .2), (.1, .34), (0, .36)], b.x, b.y-2.55, b.z, 'y', 14, 'dark')


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.017: R.rod(a, b, r, 4, 'rail'); zm = AZ+.3
    for s in (1, -1):
        w((s*4.2, 40.6, MZ), (s*2.3, 38.6, zm)); w((s*2.4, 40.6, MZ), (s*1.2, 38.6, zm)); w((s*4.2, 40.6, MZ), (s*6.4, PF+1.2, 6.4)); w((s*2.2, 45.2, MZ), (s*4.1, 40.6, MZ)); w((s*3.6, 32.6, zm), (s*7.0, HC, -22.4)); w((s*2.3, 38.6, zm), (s*3.6, 32.6, zm)); w((s*.1, 33.8, MZ), (s*7.7, HC, -5.6)); w((s*.1, 28.6, zm), (s*4.4, HC, -23.0))
        for x, a in ((6.3, 5.2), (4.8, 4.4), (3.5, 3.4)): w((s*x, 30.3, MZ), (s*a, PF+1.0, 5.3))
    w((0, 47.0, MZ), (0, 41.0, zm))


PARTS = (underwater, on_side, stripes, forecastle, house_, barbettes, gun_seats, tower_foot, bridge, tower, foremast, funnels, after_tower, boats, deck_gear, quarterdeck, catapult_bed, crane, rigging)
