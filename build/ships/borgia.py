"""Steel Currents: Naval Battles. The light cruiser Cesare Borgia, a ship her navy never built: twelve 152 mm in
four triples, twenty 75 mm dual-purpose guns in houses and shields down her sides, fourteen 37 mm twins and
two quadruple banks of tubes, on the hull the studies for the Costanzo Ciano class were growing towards.

She is drawn for the game out of what her navy did build. The Garibaldi, off the US Navy's recognition plate of
her (ONI 202, June 1943, a side and a plan to one scale) and photographs of the Duca degli Abruzzi, gives her the
long forecastle deck broken down abreast the funnels, the round tower stepped up out of a many-sided
platform, the capped funnels, the lamps' platform between them, the after block with the pole mast; the
Littorios give her the round houses of her light battery, the sawn-off drums of her tower and the turntable on
her quarterdeck; the "Gufo" set's two horns are over her director, as the Scipione Africano's were.
Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
import doria as do
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from borgia_lines import L, STATIONS, STERN, F0, T0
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
scuttle, strake, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
HC, AH, A2 = 10.0, 7.35, 9.95                                                       # the roofs of her fore house, of her after one, and of the block that stands on that
PF, WH, GL, D1, D2 = 12.85, 16.5, 19.25, 22.35, 25.1                                    # her tower: its platform, the wheelhouse's floor, the gallery over it, the roofs of the two drums
TZ = 25.0
TT = [(52.0, 8.1), (39.4, 11.15), (-45.0, 8.35), (-57.8, 5.2)]
S75 = [(8.85, z) for z in (29.4, 23.2, 17.0, 10.8, 4.6, -1.6)]
P75 = [(7.7, 8.5, 35.8), (4.45, 8.35, -25.6), (7.7, 5.85, -36.4), (7.6, 5.85, -45.2)]
TX, TB = 8.05, -17.2
A37 = [(6.4, None, 66.6, .7), (4.35, HC, 31.4, 1.0), (4.9, PF, 18.9, 1.5), (5.1, 12.4, 3.4, 1.57), (4.2, HC, -3.4, 1.8), (4.1, A2, -34.2, 1.9), (6.0, None, -72.6, 2.4)]
KINDS = rg.KINDS; CZ, CV = -87.0, 5.35
SEATS = [('t152m', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(S75): SEATS.append(('s75r', f'Seventyfive_{s}{i+1}', sg*x, U(x, z)+.12, z, 0 if i < 3 else pi))
    for i, (x, v, z) in enumerate(P75): SEATS.append(('s75p', f'Pedestal_{s}{i+1}', sg*x, v, z, sg*(1.37 if i == 0 else 1.76)))
    SEATS.append(('tt4i', f'Tubes_{s}', sg*TX, U(TX, TB)+.02, TB, 0))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t152m'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['s75r', 's75p'], 'secpieces': {'s75p': 'dp2'}, 'aa': [
    ('aa37i', '37 mm/54 Breda 1932', 37, .4, 3500, 'aa2', (-.17, 1.4), ['Her fourteen 37 mm/54 Breda twins: a pair on her forecastle, five pairs up and down her fore upperworks,', 'one on the block round her mainmast, and a pair on her quarterdeck.'])]}
FIT = dict(seed=77, dense=1.3, bridges=('Tower_Foot', 'Bridge', 'Tower', 'After_Block'))
VIEWS = {'port': ((290, 16, 0), (0, 11, 0), 43), 'top': ((0, 306, 0), (0, 0, .01), 42), 'bow': ((-72, 28, 172), (0, 7, 30), 32), 'quarter': ((80, 34, -178), (0, 6, -34), 32), 'bridge': ((-27, 22, 54), (0, 17, 23), 40), 'bridgeaft': ((27, 28, -4), (0, 16, 20), 44), 'tower': ((-15, 27, 44), (0, 22, 25), 38), 'ahead': ((0, 18, 84), (0, 14, 24), 32),
         'waist': ((40, 25, -40), (2, 8, -14), 44), 'funnel': ((27, 28, 22), (0, 13, 0), 44), 'after': ((-28, 24, -66), (0, 9, -36), 42), 'fcsl': ((25, 20, 116), (0, 7, 76), 42), 'stern': ((-30, 13, -132), (0, 4, -92), 40), 'under': ((-40, -15, -132), (0, -4, -84), 34), 'side': ((38, 17, 48), (6, 9, 18), 46), 'guns': ((22, 19, 78), (0, 9, 46), 38), 'aft': ((24, 18, -106), (0, 6, -70), 42)}
LZ, LV = 13.6, 14.4; AZ = -30.4; AL = 14.3                                              # the lamps' platform between her tower and her funnel; her after block and the lamps on it
LAMPS = [('sl_eu120', sg*3.3, LV+.07, LZ, sg) for sg in (1, -1)]+[('sl_eu120', sg*1.9, AL+.07, AZ-1.3, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 58 else 'wood', 14); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152m': 26, 's75r': 40, 's75p': 34})


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.2, -52.0, -4.5, 6.4, -74.4, -4.45, ((-72.8, 3.5, 6.6), (-63.6, 4.2, 6.1)), 5.8), q(2.8, -69.0, -4.8, 3.2, -89.0, -4.6, ((-87.4, .9, 4.1),), 8.4)])
    rudder(K, [(-6.5, -94.4), (-4.6, -93.9), (-3.4, -93.8), (-1.9, -93.9)], [(-6.5, -100.0), (-3.6, -100.8), (-.8, -100.9)], .7); K.lathe([(.45, -2.9), (.45, -.8)], 0, 0, -96.4, 'y', 20, 'hull'); bilge_keel(K, L, -34, 34, y=lambda z: -5.3+.5*((z-2)/34)**2, d=.8)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (2.4, 3.6, 5, 6.6, 8.2, 9.6, 11, 12.6, 14.2, 15.4, 16.1)]], .09, 8, 'hull'); rng = random.Random(5)
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 106.6, i/110) for i in range(111)]], .065, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -103.8, i/70) for i in range(71)]], .065, 6, 'grey')
        strake(F, sg, ZB+.1, 105.4, lambda z: sh(z)-.4, .036, 90); strake(F, sg, -102, 101, lambda z: lo(z)-.02 if z > ZB else lo(z)-.42, .028, 100); strake(F, sg, -62, 58, 3.15, .045, 80); strake(F, sg, -62, 58, .4, .034, 80)               # her belt, a doubled plate's edges
        for e in (-62, 58): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, 3.15, i/6) for i in range(7)]], .04, 6, 'grey')
        for i in range(56):
            z = -100+3.7*i
            if z > 98: break
            for a, b in (((sh(z)-.4, lo(z)+.05),) if z > ZB+.5 else ())+((lo(z)-.1 if z > ZB else lo(z)-.45, 3.15 if -62 < z < 58 else .25),): z_ = z+(1.85 if b < 4 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .017, 5, 'grey') if a > b+.3 else None
        for z in (84, 62, 42, 20, 0, -24, -50, -70, -92):
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .015, 4, 'rail'); v += .36
        z = -98.0                                                                                                                                     # her scuttles, two rows the length of her and a third at her ends
        while z < 97:
            z += rng.choice((2.7, 3.1, 3.4, 2.7, 4.6))
            if z > ZB+1.5 and z < 94: scuttle(F, sg, z, sh(z)-1.05)
            if (z < 90) and abs(z-83) > 1: scuttle(F, sg, z+.7, lo(z)-.95, .15)
        for z in (72, 75.4, 78.6, 82, 86, 88.6, -66, -69.4, -73, -76.2, -80, -84.6, -88): scuttle(F, sg, z, 1.7, .14)
        for z in (74, 56, 38, 18, 2, -14, -34, -54, -78): t = sh(z) if z > ZB else lo(z); b_ = 3.3 if -62 < z < 58 else 1.0; F.tube([(sg*(L.half(z, t-.55)-.05), t-.55, z)]+[(sg*(L.half(z, v)+.06), v, z) for v in [lerp(t-.65, b_, k/7) for k in range(8)]], .048, 6, 'grey') if t-.7 > b_ else None
        one_anchor(F, sg, 96.4, sh(96.4)-1.9, 1.0)
        q = [(sg*(L.half(z, 5.3)+.19), 5.3, z) for z in [lerp(37, 25, i/6) for i in range(7)]]; F.tube(q, .11, 10, 'wood'); [F.cube(.34, .11, .14, a-sg*.1, b-.15, c, 'grey') for a, b, c in q[::3]]
        z0, z1 = -53.4, -47.6; x, v = sg*(ME(-50.4)+.45), lo(-50.4)-.5; F.stairs((x, v-.05, z0), (x, v+.03, z1), .75); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.4, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        for z in (50, 47, -40, -43): F.push(T(sg*(L.half(z, 5.6 if z > 0 else 3.9)+.01), 5.6 if z > 0 else 3.9, z) @ RY(sg*pi/2)); F.ring(.3, .025, 0, 0, 0, 'z', 20, 4, 'grey'); F.pop()


# ---- the bands across her forecastle and her counter, for her own airmen ----------------------------------------------------------------------------
def bands(A, z0, z1, w=2.9, m=.62, N=14):
    def ends(c):
        r = []
        for s in (1, -1):
            x = 5.0*s
            for _ in range(30): x = s*max(0, ME(min(106, max(-104.6, c+m*x)))-.4)
            r.append(x)
        return r
    k = 0
    while True:
        a, b = z0+k*w, z0+(k+1)*w; ea, eb = ends(a), ends(b); k += 1
        if b+m*eb[0] > z1 or min(abs(e) for e in eb) < .5: break
        if a+m*ea[1] < -104.4: continue
        V = []
        for c, e in ((a, ea), (b, eb)): V += [(x, U(x, c+m*x)+.03, c+m*x) for x in [lerp(e[1], e[0], i/N) for i in range(N+1)]]
        A.add(V, [(i, N+1+i, N+2+i, i+1) for i in range(N)], 'red' if k % 2 else 'white')


def stripes(out): A = P('Bands'); out.append(A); bands(A, 73.0, 104.4); bands(A, -102.6, -89.6, 2.3, .5)


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 83.4, 96.6; dk = .03
    for sg in (1, -1):
        xc, xh = sg*1.65, sg*2.6; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.05, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.14, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.5, zc+.64)], .088); F.cable([(xc-sg*.7, U(xc, zc)+.45, zc+.15), (xc-sg*.8, U(xc, zc)+.2, zc-.85), (xc-sg*.4, U(xc, zc)+.14, zc-1.7)], .088)
        F.lathe([(.62, 0), (.62, .16), (.5, .32), (.36, .32), (.34, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.25, .5, .75): x, z = f(t); F.box(.5, .28, 1.0, x, U(x, z)+.16, z, .05, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.4), .08, .08, 'dark')
        for x, z, k in ((xc, zc, .84), (sg*1.8, 89.2, .54)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 36, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.12, .2), (.84, .44), (.72, .8), (.78, 1.12), (.95, 1.38))], .055*k, 5, 'dark')
            F.bolts(16, 1.27*k, x, v+.08*k, z, r=.026)
        F.lathe([(.13, 0), (.1, .85), (0, .87)], sg*3.4, U(3.4, 82), 82.0, 'y', 12, 'grey'); F.handwheel(.3, sg*3.4, U(3.4, 82)+.95, 82.0, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((.9, 102.0, .28, .68, 0), (2.3, 93.4, .34, .78, 1), (3.5, 91.0, .32, .76, 0), (4.3, 86.4, .36, .82, 0), (5.0, 80.4, .34, .8, 1), (2.8, 78.4, .36, .84, 0), (5.9, 75.4, .36, .82, 0), (4.0, 72.4, .38, .86, 0), (7.6, 61.4, .36, .82, 0), (8.2, 56.6, .38, .86, 1), (8.6, 47.6, .36, .82, 0), (8.0, 41.2, .36, .82, 0)): fungo(F, sg*x, U(x, z)+(dk if 70 < z < 101 else 0), z, r, h, bool(w))
        for x, z, w, l in ((4.6, 77.0, .95, 1.3), (6.2, 70.6, .95, 1.35), (8.4, 52.4, .95, 1.4), (8.8, 44.2, .95, 1.35)): hatch(F, sg*x, U(x, z)+dk, z, w, l)
        for x, z, a in ((4.4, 88.6, .3), (6.8, 72.6, .25), (9.0, 49.8, pi/2)): hosereel(F, sg*x, U(x, z)+dk, z, sg*a, .42, .64)
        for x, z, a in ((5.6, 83.0, .25), (7.4, 59.2, .1)): F.box(.8, 1.3, .55, sg*x, U(x, z)+.68, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*6.2, U(6.2, 63.4), 63.2, 0, .6, .95); us.paravane(F, sg*7.6, U(7.6, 55)+.46, 54.6, pi)
        x, _, z, _a = A37[0]; b = U(x, z); F.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], sg*x, b-.02, z, 'y', 32, 'grey'); shield(F, ring_of(sg*x, z, 1.78, 0, 2*pi, 30)[:30], b-.06, b+1.05, closed=True, every=1.05); [ready_box(F, sg*x+1.42*math.sin(a), b, z+1.42*math.cos(a), .7, .62, .36, a) for a in (pi+.55, pi-.55)]
        q = side([(8.3, 57.4), (5.6, 60.6), (2.8, 63.0), (.02, 64.2)], sg); hh = .72; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .055); F.tube([(a, U(a, b)+hh, b) for a, b in q], .044, 6, 'grey')
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.035)); F.side([(0, 0), (0, hh-.05), (-.09, hh-.05), (-.62, .05), (-.62, 0)], .038, 0, mat='grey'); F.pop()
    for z, w, l in ((99.0, .7, .9), (91.2, .85, 1.2), (78.8, .95, 1.3), (74.2, 1.3, 1.4), (69.0, 1.1, 1.4), (61.2, 1.0, 1.3)): hatch(F, 0, U(0, z)+(dk if z > 72 else 0), z, w, l)
    v = U(0, 94.2)+dk; F.lathe([(.68, 0), (.68, .1), (.46, .18), (.42, .42), (0, .42)], 0, v, 94.2, 'y', 24, 'grey'); F.box(.84, .6, .68, 0, v+.7, 94.2, .05, 'grey'); [F.cyl(.16, .14, q*.48, v+.72, 94.2, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(104.8), fr(98.6), 1.4); K_.lines(F, fr(94.6), fr(ZB+.5), 1.8); K_.gear(F, tuple(fr(z) for z in (101.4, 87.4, 74.0, 58.0, 42.0, 14.0, -5.0)), tuple(fr(z) for z in (85.0, 68.4, 47.0, 26.0)), (), nets=(), rafts=())
    b = U(0, 104.6); F.tube([(.22, b, 104.6), (.22, b+5.0, 104.8)], .046, 8, 'grey'); F.lathe([(.075, 0), (.075, .1), (0, .14)], .22, b+5.0, 104.8, 'y', 10, 'grey'); [F.rod((.22+q*.45, b, 103.6), (.22, b+2.1, 104.7), .024, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets; what her 75 mm stand on ----------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 3.12
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z); v1 = y1-.15; A.lathe([(r, y0-.4), (r, v1-.12), (r+.05, v1-.09), (r+.05, v1-.02), (r-.12, v1), (0, v1)], 0, 0, z, 'y', 64, 'grey'); A.ring(r+.02, .04, 0, U(0, z)+.02, z, 'y', 64, 5, 'grey')
        if i in (0, 3): continue
        with A.at(T(0, 0, z) @ RY(0 if i == 1 else pi)):
            m = lerp(y0, v1, .55); A.ring(r+.012, .028, 0, m, 0, 'y', 64, 5, 'grey')
            for k in range(12): a = 2*pi*(k+.5)/12; A.beam(((r+.005)*math.sin(a), y0+.05, (r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, (r+.005)*math.cos(a)), .17, .02, 'grey')
            for s in (1, -1):
                for a in (.32, 1.0): A.push(RY(s*a)); A.port(0, v1-.7, r, 'z+', .15); A.port(0, y0+1.45, r, 'z+', .15) if a < .5 and v1-y0 > 2.9 else None; A.pop()
                A.push(RY(s*.68)); A.door(0, y0+.12, r, 'z+', .66, 1.5); A.pop(); A.push(RY(s*1.3)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .38, .33, .12); A.pop(); A.push(RY(s*.14)); A.box(.6, .85, .18, .1, y0+1.0, r+.05, .03, 'grey'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for i, (x, z) in enumerate(S75):
            b = U(x, z); A.lathe([(1.72, b-.25), (1.72, b+.03), (1.62, b+.06), (0, b+.06)], s*x, 0, z, 'y', 46, 'grey')
            if i < 5: zz = z-3.1; A.box(.46, .7, 1.0, s*9.6, U(9.6, zz)+.36, zz, .04, 'grey'); ready_box(A, s*6.35, U(6.3, zz), zz, .95, .85, .48, s*pi/2)
        for i, (x, v, z) in enumerate(P75):
            b = U(x, z) if i != 1 else AH; A.lathe([(1.2, b-.2), (1.2, b+.1), (1.0, b+.18), (.95, v-.14), (1.25, v-.1), (1.25, v), (0, v)], s*x, 0, z, 'y', 40, 'grey'); A.bolts(20, 1.1, s*x, b+.1, z, r=.022)
            c = ring_of(s*x, z, 1.72, 0, 2*pi, 28); A.prism(c, v-.1, v-.04, 'dark'); A.tube([(a, v-.07, d) for a, d in c], .03, 5, 'grey', closed=True); q = [(a, v-.04, d) for a, d in c]; k = 14 if s > 0 else 0; q = q[k:]+q[:k]; stanchions(A, q[4:26], h=.85, wires=2, every=1.0)
            for a in (.4, 1.45, 2.5, 3.55, 4.6, 5.65): A.push(T(s*x, 0, z) @ RY(a)); A.side([(.95, v-.75), (1.66, v-.12), (.95, v-.12)], .04, 0, mat='grey'); A.pop()
            A.push(T(s*x, 0, z) @ RY(s*2.6)); A.rungs(0, b+.3, v, 1.05, 'z+', .34, .33, .5) if v-b > .9 else None; A.pop(); ready_box(A, s*(x-2.3), b, z+(1.6 if i else -.2), .9, .75, .46, s*pi/2)


# ---- her houses ----------------------------------------------------------------------------------------------------------------------------------------
H1 = [(3.6, -7.4), (5.0, -6.6), (5.7, -5.0), (5.7, 4.0), (5.7, 13.0), (5.7, 22.0), (5.7, 30.0), (4.9, 32.6), (3.2, 34.0)]
H2 = [(2.6, -41.4), (4.7, -40.8), (5.5, -39.0), (5.5, -31.0), (5.5, -23.6), (3.5, -21.4), (3.5, -9.02)]
B2 = [(1.9, -37.4), (4.5, -36.8), (5.0, -36.0), (5.0, -32.0), (3.2, -31.0), (2.7, -28.0), (1.7, -27.2)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(44)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')                                  # the wall her deck is cut down at
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .05, 6, 'grey')
    storey(A, H1, 7.1, HC, {1: (), 2: (.5,), 3: (.12, .5, .88), 4: (.3, .8), 5: (.2, .7), 6: (.35, .85), 7: (.5,)}, 8.95, rng, 1.7, .1, foot=lambda x, z: U(x, z)); storey(A, H2, 4.5, AH, {1: (.5,), 3: (.25, .75), 4: (.3, .8), 5: (), 6: (.2, .55, .85)}, 6.2, rng, 1.7, .1, 'wood', foot=lambda x, z: U(x, min(z, ZB-.02)))
    storey(A, B2, AH, A2, {1: (.4,), 3: (.35,), 5: (.5,)}, 8.9, rng, 1.5, .1)
    for s in (1, -1):
        A.stairs((s*8.1, U(8.1, ZB-2.4), ZB-2.5), (s*8.1, U(8.1, ZB+.2), ZB+.05), .85); [A.port(s*x, U(x, ZB-.5)+1.45, ZB-.01, 'z-', .15) for x in (5.0, 6.2, 9.6)]; A.door(s*6.9, U(6.9, ZB-.5)+.12, ZB-.01, 'z-', .68, 1.6); [A.cube(.12, 2.3, .025, s*x, 5.9, ZB-.01, 'grey') for x in (4.4, 5.6, 7.5, 8.9, 10.2)]
        for z, w in ((-3.0, 1.5), (8.4, 1.7), (14.2, 1.5), (20.0, 1.7)): A.push(T(s*5.72, U(5.7, z)+1.3, z) @ RY(s*pi/2)); A.box(w, 1.0, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.4+.13*k, .09, 'dark') for k in range(7)]; A.pop()
        for z in (-26.4, -34.0): A.push(T(s*5.52, U(5.5, z)+1.4, z) @ RY(s*pi/2)); A.box(1.5, .95, .1, 0, 0, .02, .03, 'grey'); [A.cube(1.3, .04, .06, 0, -.36+.12*k, .09, 'dark') for k in range(7)]; A.pop()
        lines_on(A, side([(5.6, -4.9), (5.6, 1.2)], s), HC, every=1.4); lines_on(A, side([(5.6, 5.6), (5.6, 29.9)], s), HC, every=1.6); lines_on(A, side([(3.6, -7.3), (4.95, -6.5), (5.6, -4.9)], s), HC, every=1.2)
        lines_on(A, side([(2.65, -41.3), (4.65, -40.7), (5.4, -38.9), (5.4, -27.6)], s), AH, every=1.6); lines_on(A, side([(5.4, -23.7), (3.4, -21.3), (3.4, -9.2)], s), AH, every=1.6); lines_on(A, side([(1.95, -37.3), (4.45, -36.7), (4.9, -36.0)], s), A2, every=1.0)
        A.rungs(s*5.72, U(5.7, 6.2)+.2, HC-.1, 6.4, 'x+' if s > 0 else 'x-', .42, .33, .11); A.rungs(s*5.52, U(5.5, -30)+.2, AH-.1, -29.6, 'x+' if s > 0 else 'x-', .42, .33, .11); A.stairs((s*6.3, U(6.2, 24.4), 24.4), (s*6.3, HC, 21.4), .66); A.box(.9, .08, 1.0, s*6.15, HC-.02, 20.9, .02, 'grey')
        for x, z, r, h in ((4.6, 13.6, .36, .82), (4.7, 9.4, .38, .85), (3.6, -5.6, .36, .82), (3.0, 1.2, .36, .82), (4.8, 27.6, .34, .8)): fungo(A, s*x, HC, z, r, h)
        for x, z, r, h in ((2.7, -11.0, .36, .82), (2.8, -15.0, .34, .8), (4.7, -30.6, .34, .8), (3.2, -39.4, .36, .82)): fungo(A, s*x, AH, z, r, h)
        hatch(A, s*3.0, HC, 14.6, .9, 1.25); hatch(A, s*4.4, AH, -28.8, .85, 1.2); hosereel(A, s*4.9, HC, 24.6, s*pi/2, .4, .6); hosereel(A, s*2.9, AH, -17.8, s*pi/2, .38, .56); cowl(A, s*4.6, HC, 11.4, 0, .3, 1.7); raft_flat(A, s*4.5, HC+.2, 6.6, 1.3, 2.4, .15)
        x, v, z, _ = A37[1]; A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v-.02, z, 'y', 32, 'grey'); shield(A, ring_of(s*x, z, 1.62, -2.3 if s > 0 else -.9, .9 if s > 0 else 2.3, 18), v-.02, v+1.0, every=1.0) if False else None
        x, v, z, _ = A37[4]; A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v-.02, z, 'y', 32, 'grey'); ready_box(A, s*(x-1.9), HC, z+.6, .85, .7, .42, s*pi/2)
        x, v, z, _ = A37[5]; A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v-.02, z, 'y', 32, 'grey'); ready_box(A, s*(x-2.2), A2, z-1.4, .85, .7, .42, s*pi/2)
    lines_on(A, [(-3.6, -7.3), (3.6, -7.3)], HC, every=1.2); lines_on(A, [(-2.6, -41.3), (2.6, -41.3)], AH, every=1.3); lines_on(A, [(-1.9, -37.3), (1.9, -37.3)], A2, every=1.0)


# ---- her tower's foot and the many-sided platform round it ------------------------------------------------------------------------------------------------------
PP = [(2.6, 15.6), (5.2, 16.4), (6.1, 17.8), (6.2, 20.2), (5.9, 23.4), (5.0, 27.4), (3.0, 30.2), (1.2, 31.2)]
def tub_wall(q): return q
def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); n = 56; c = TZ
    B.lathe([(3.55, HC-.02), (3.55, PF-.1)], 0, 0, c, 'y', n, 'grey'); [B.ring(3.565, .03, 0, y, c, 'y', n, 5, 'grey') for y in (HC+.08, 11.5, PF-.25)]; storey(B, [(1.6, 16.8), (2.3, 17.4), (2.3, 21.0), (2.3, 22.6)], HC, PF-.02, {1: (.5,)}, 11.8, random.Random(3), 1.4, .02)
    for s in (1, -1):
        for a in (.25, .75, 1.25): B.push(T(0, 0, c) @ RY(s*a)); B.port(0, 11.85, 3.55, 'z+', .16); B.pop()
        B.push(T(0, 0, c) @ RY(s*.5)); B.door(0, HC+.1, 3.55, 'z+', .66, 1.55); B.pop(); B.push(T(0, 0, c) @ RY(s*1.55)); B.rungs(0, HC+.3, PF, 3.55, 'z+', .38, .33, .13); B.pop(); B.push(T(0, 0, c) @ RY(s*1.0)); jbox(B, 0, 11.0, 3.56, 0); hosecoil(B, .75, 10.9, 3.56, 0); B.pop()
        for z in (24.6, 26.4): B.box(.9, .7, .5, s*4.4, HC+.36, z, .04, 'grey', RY(pi/2)) if z < 25 else None
    f = whole(PP); deck_plate(B, mirror(PP), PF, .12); shield(B, f, PF-.12, PF+1.12, every=1.1); plated(B, f, PF-.08, PF+1.06, 1.45); lines_on(B, [(-2.6, 15.6), (2.6, 15.6)], PF, every=1.1)
    for s in (1, -1):
        for x, z in ((5.6, 18.6), (5.7, 22.6), (4.7, 26.4), (2.6, 29.4)): u = Vector((x, 0, z-c)); r_ = 3.5/u.length; bracket(B, (s*x*r_ if z > 21 else s*2.2, c+(z-c)*r_ if z > 21 else z), (s*x*1.02, z+.2*(z > 25)), PF-.1, .9, .05)
        for x, z in ((5.5, 17.6), (5.6, 21.6)): pillar(B, s*x, HC if x < 5.7 else HC, PF-.1, z, .085); 
        x, v, z, _ = A37[2]; B.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v-.02, z, 'y', 32, 'grey'); ready_box(B, s*2.9, PF, 17.2, .9, .72, .42, s*pi/2); ready_box(B, s*3.4, PF, 20.7, .9, .72, .42, s*.9)
        voicepipes(B, s*4.6, PF, 25.2, -s*pi/2, 3); sight(B, s*4.9, PF, 23.6, s*1.35); glasses(B, s*3.3, PF, 28.4, s*.6); flagbag(B, s*2.0, PF, 16.5, 1.2) if False else None; B.box(1.1, .82, .46, s*1.6, PF+.43, 29.7, .04, 'grey', RY(s*.35)); signal12(B, s*5.6, PF, 21.8, s*1.5, 1.25)


# ---- the bridge: the cone, the wheelhouse in its overhanging ring, the wings, the gallery round the top of it -----------------------------------------------------------------
RW = 3.95
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 28; n = 60; c = TZ; R = RW; w0, w1 = WH+1.12, WH+1.92
    B.lathe([(3.3, PF-.02), (3.3, 13.0), (2.95, 15.6), (2.95, 15.7), (R-.15, 16.25), (R, 16.45), (R, w0)], 0, 0, c, 'y', n, 'grey'); [B.ring(r_+.012, .03, 0, y, c, 'y', n, 5, 'grey') for r_, y in ((3.3, PF+.06), (3.13, 14.3), (2.95, 15.65), (R, 16.47), (R, w0))]
    B.lathe([(R, w0), (R-.14, w0)], 0, 0, c, 'y', n, 'grey'); B.lathe([(R-.14, w0-.02), (R-.14, w1+.02)], 0, 0, c, 'y', n, 'black'); B.lathe([(R-.14, w1), (R, w1), (R, GL-.4), (4.6, GL-.12)], 0, 0, c, 'y', n, 'grey'); B.ring(R+.012, .03, 0, w1, c, 'y', n, 5, 'grey')
    arc = lambda r, a0, a1, k: [(r*math.sin(a), c+r*math.cos(a)) for a in [lerp(a0, a1, i/k) for i in range(k+1)]]; windows(B, arc(R-.1, 2.1, -2.1, 34), (w0+w1)/2, .74, .62, .74, .13); B.wall(arc(R-.06, 4.18, 2.1, 16), w0-.05, w1+.05, .05)
    for k in range(16): B.push(T(0, 0, c) @ RY(2*pi*(k+.5)/16)); B.cube(.14, 1.0, .02, 0, 16.98, R+.003, 'grey'); B.pop()
    for s in (1, -1):
        for a in (.35, 1.0, 1.7): B.push(T(0, 0, c) @ RY(s*a)); B.port(0, 13.95, 3.18, 'z+', .15); B.port(0, 15.1, 3.03, 'z+', .13) if a == 1.0 else None; B.pop()
        B.push(T(0, 0, c) @ RY(s*2.3)); B.door(0, PF+.1, 3.32, 'z+', .64, 1.5); B.pop(); B.push(T(0, 0, c) @ RY(s*2.75)); B.rungs(0, PF+.3, WH+.6, 3.35, 'z+', .36, .33, .14); B.pop(); B.push(T(0, 0, c) @ RY(s*1.35)); jbox(B, 0, 13.6, 3.2, 0); B.pop()
        # the wing: a plate out from the wheelhouse's side, a screen round it, its repeater, its lamp, the sidelight in its box under the edge of it
        o = [(2.2, 21.2), (4.6, 20.9), (6.6, 22.4), (7.0, 24.2), (6.6, 25.9), (4.9, 26.9), (3.3, 27.0)]; q = o if s > 0 else [(-x, z) for x, z in o]; u = q[1:-1]; k = q if s > 0 else q[::-1]; B.prism(k, WH-.1, WH, 'grey', top=False); B.prism(k, WH-.002, WH, 'deck', bottom=False); shield(B, u, WH-.1, WH+1.1, every=1.0); plated(B, u, WH-.06, WH+1.04, 1.3); windscreen(B, u[1:-1], WH+1.1, .14, .24)
        for z in (22.4, 24.2, 25.8): bracket(B, (s*3.0, lerp(z, c, .4)), (s*6.5, z), WH-.1, 1.1, .05)
        B.rod((s*3.1, 13.6, 24.2), (s*6.0, WH-.12, 24.2), .06, 7, 'grey'); pelorus(B, s*5.9, WH, 24.9); signal12(B, s*5.3, WH, 22.2, s*1.5, 1.25); voicepipes(B, s*4.5, WH, 25.9, -s*2.6, 2, 1.0); glasses(B, s*5.9, WH, 23.4, s*1.2); B.push(T(0, 0, c) @ RY(s*1.75)); B.door(0, WH+.1, R, 'z+', .62, 1.55); B.pop()
        B.box(.42, .6, .62, s*7.12, WH+.4, 24.2, .04, 'grey'); B.cube(.04, .36, .42, s*7.34, WH+.42, 24.2, 'glass'); B.cube(.5, .04, .74, s*7.16, WH+.73, 24.2, 'grey')
    o = [(2.6, 20.2), (3.3, 20.6)]+[(4.75*math.sin(a), c+4.75*math.cos(a)) for a in [lerp(2.2, 0, i/18) for i in range(19)]][:-1]+[(.25, c+4.76)]; f = whole(o); deck_plate(B, mirror(o), GL, .1); shield(B, f, GL-.1, GL+1.15, every=1.0); plated(B, f, GL-.06, GL+1.1, 1.3); windscreen(B, f[6:-6], GL+1.15, .16, .26); lines_on(B, [(-2.6, 20.2), (2.6, 20.2)], GL, every=1.0)
    for s in (1, -1): glasses(B, s*3.6, GL, 26.6, s*.95); glasses(B, s*1.9, GL, 28.6, s*.35); voicepipes(B, s*4.0, GL, 25.0, -s*pi/2, 3, 1.0); sight(B, s*3.7, GL, 23.2, s*1.6); flagbag(B, s*2.0, GL, 20.9, 1.2) if False else None; stand_box(B, s*1.0, GL, 28.9, 0, 1)
    pelorus(B, 0, GL, 28.9); B.beam((-2.4, GL-.24, 20.6), (-2.4, GL-.24, 22.6), .14, .28, 'grey'); B.beam((2.4, GL-.24, 20.6), (2.4, GL-.24, 22.6), .14, .28, 'grey'); B.rungs(0, WH+.2, GL-.05, c-R, 'z-', .38, .33, .13)


# ---- her tower's head: the drum with the rangefinders' ears, the director over it, the "Gufo" set's horns ------------------------------------------------------------------------------
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 54; c = TZ
    for i, (yb, y0, y1, r) in enumerate(((GL-.02, 20.0, D1, 2.3), (D1-.02, 22.9, D2, 1.78))):
        B.lathe([(r-.35, yb), (r-.3, y0-.35), (r-.03, y0), (r, y0+.06), (r, y1-.05), (r-.05, y1), (0, y1)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .026, 0, y, c, 'y', n, 5, 'grey') for y in (y0+.08, y1-.07)]
        for k in range(12):
            a = 2*pi*(k+.5)/12
            if i or abs(abs((a+pi) % (2*pi)-pi)-1.75) > .55: B.beam((r*1.002*math.sin(a), y0+.12, c+r*1.002*math.cos(a)), (r*1.002*math.sin(a), y1-.12, c+r*1.002*math.cos(a)), .11, .02, 'grey')
        for a in (0, .45, -.45, .9, -.9, 2.5, -2.5):
            with B.at(T(0, y0+(y1-y0)*.62, c) @ RY(a)):
                if a == 0: B.box(.56, .4, .28, 0, 0, r+.05, .04, 'grey'); B.cube(.4, .2, .03, 0, 0, r+.2, 'glass'); B.cube(.66, .04, .36, 0, .23, r+.1, 'grey')
                elif abs(a) == .45: B.lathe([(.22, -.02), (.22, .12), (.17, .15), (.17, .08), (0, .08)], 0, 0, r, 'z', 18, 'grey'); B.lathe([(.16, .09), (0, .09)], 0, 0, r, 'z', 14, 'glass')
                else: B.port(0, .04, r, 'z+', .14)
        B.push(T(0, yb+.1 if i == 0 else y0+.1, c) @ RY(pi)); B.door(0, 0, r-.28 if i == 0 else r, 'z+', .52, 1.35); B.pop()
    y0, y1 = 20.35, D1-.15
    for s in (1, -1):
        with B.at(T(0, 0, c) @ RY(s*1.75)):
            o = lambda k: [(x, z) for x, z in rrect(-.92+k, 1.5, .92-k, 3.55-k, .42, 5)]; R_ = [[(x, y, z) for x, z in o(k)] for y, k in ((y0-.42, .36), (y0, .05), (y0+.1, 0), (y1-.1, 0), (y1, .06))]; B.loft([q[::-1] for q in R_][::-1], 'grey'); [B.tube([(x, y, z) for x, z in o(0)], .024, 5, 'grey', closed=True) for y in (y0+.12, y1-.12)]
            B.box(.06, 1.2, .8, -s*.93, y0+.95, 2.8, .02, 'grey'); B.cube(.04, .8, .54, -s*.97, y0+.95, 2.8, 'black'); B.cube(.3, .05, .9, -s*1.05, y0+1.62, 2.8, 'grey'); B.port(0, y0+1.0, 3.55, 'z+', .14)
    # an open ledge between the drums, the men's way round it
    q = [(2.26*math.sin(a), D1, c+2.26*math.cos(a)) for a in [2*pi*k/26 for k in range(26)]]; stanchions(B, q+[q[0]], h=.8, wires=2, every=.95); q = [(1.72*math.sin(a), D2, c+1.72*math.cos(a)) for a in [2*pi*k/22 for k in range(22)]]; stanchions(B, q+[q[0]], h=.75, wires=2, every=.95)
    B.push(T(0, 0, c) @ RY(pi-.5)); B.rungs(0, GL+.2, D2, 2.3, 'z+', .34, .33, .14); B.pop()
    # the set: a turning post, two boxes side by side, each with a horn's square mouth
    y = D2; B.lathe([(.62, 0), (.62, .12), (.42, .2), (.36, .7), (.46, .76), (.46, .92), (0, .92)], 0, y, c, 'y', 26, 'grey'); B.box(2.5, .1, .5, 0, y+.98, c, .02, 'grey')
    for x in (-.66, .66):
        G = [[(x+sx*w/2, y+1.62+sy*h/2, z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z, w, h in ((c-.62, .34, .34), (c-.2, .42, .42), (c+.62, 1.12, 1.12), (c+.68, 1.16, 1.16))]; B.loft(G[:3]+G[3:], 'grey', caps=False); B.add(G[0], [(3, 2, 1, 0)], 'grey'); B.tube(G[3], .03, 5, 'grey', closed=True); B.add([(a, b, z-.36) for a, b, z in [(x+sx*.42, y+1.62+sy*.42, c+.6) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], [(0, 1, 2, 3)], 'black')
        for t in (-.28, 0, .28): B.rod((x+t, y+1.08, c+.66), (x+t, y+2.16, c+.66), .014, 4, 'rail'); B.rod((x-.54, y+1.62+t, c+.66), (x+.54, y+1.62+t, c+.66), .014, 4, 'rail')
        B.box(.4, .36, .3, x, y+1.62, c-.72, .03, 'dark'); [B.beam((x+q*.3, y+1.02, c), (x+q*.24, y+1.36, c), .06, .1, 'grey') for q in (-1, 1)]
    for s in (1, -1): B.beam((s*1.6, D2-.6, c-.9), (s*3.9, D2-.5, c-1.3), .08, .1, 'grey'); B.rod((s*1.7, D2-1.3, c-.8), (s*3.0, D2-.55, c-1.15), .028, 5, 'grey'); B.lathe([(.05, 0), (.14, .1), (.16, .28), (.1, .44), (0, .48)], s*3.85, D2-.45, c-1.3, 'y', 12, 'glass')


# ---- her foremast: three light legs behind her tower --------------------------------------------------------------------------------------------------------------------------
MZ = 18.7
def foremast(out):
    M = P('Foremast'); out.append(M); pole(M, (0, PF, MZ-.6), (0, 30.8, MZ), lambda y: .24 if y < 22 else .2); [M.tube([(s*2.2, PF, MZ+1.5), (s*.16, 29.4, MZ)], .13, 10, 'grey') for s in (1, -1)]; pole(M, (0, 30.6, MZ), (0, 40.6, MZ), lambda y: lerp(.14, .05, (y-30.6)/10)); M.rungs(0, PF+.3, 30.4, MZ-.62, 'z-', .32, .33, .1) if False else None
    for y in (16.4, 20.0, 23.6, 27.2):
        t = (y-PF)/(29.4-PF); x, z = lerp(2.2, .16, t), lerp(MZ+1.5, MZ, t); zp = lerp(MZ-.6, MZ, (y-PF)/(30.8-PF)); M.rod((-x, y, z), (x, y, z), .05, 6, 'grey'); [M.rod((s*x, y, z), (0, y, zp), .045, 6, 'grey') for s in (1, -1)]; t2 = min(1, (y+3.6-PF)/(29.4-PF)); M.rod((-x, y, z), (lerp(2.2, .16, t2), min(y+3.6, 29.4), lerp(MZ+1.5, MZ, t2)), .03, 5, 'grey')
        M.rungs(0, y-3.2, y+.2, zp-.24, 'z-', .32, .33, .1)
    v = 29.3; o = ring_of(0, MZ, .95, 0, 2*pi, 22); M.prism(o, v, v+.06, 'dark'); shield(M, o[:22], v, v+1.0, closed=True, every=.9)
    v = 24.6                                                                                                                                             # the lattice arms her signals go up to
    for s in (1, -1):
        for z in (MZ-.28, MZ+.28): M.tube([(s*.2, v-.02, z), (s*5.4, v+.1, MZ+(z-MZ)*.3)], .042, 6, 'grey'); M.tube([(s*.3, v-.95, MZ), (s*3.0, v-.3, z), (s*5.2, v+.04, MZ)], .034, 5, 'grey')
        for k in range(5): x = 1.1+k*.82; w = .28*(1-.7*x/5.4); M.rod((s*x, v+.02, MZ-w), (s*x, v+.02, MZ+w), .02, 4, 'grey'); M.rod((s*x, v+.02, MZ), (s*(x+.4), v-.8+.15*x, MZ), .02, 4, 'grey')
        for x in (1.9, 3.1, 4.2, 5.2): M.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], s*x, v-.03, MZ, 'y', 8, 'dark')
    yard_on(M, 35.2, MZ, 3.8, .06); yard_on(M, 38.8, MZ, 2.0, .04, drops=(.5, .9)); [[M.box(.2, .3, .2, q*.26, y, MZ, .03, 'dark') for q in (-1, 1)] or None for y in (32.0, 33.2, 34.3)]; M.lathe([(.07, 0), (.16, .08), (.18, .24), (.1, .36), (0, .4)], 0, 40.5, MZ, 'y', 14, 'dark')


# ---- her funnels, the lamps' platform before the fore one, the light guns' beside it ------------------------------------------------------------------------------------------------
F1, F2 = 6.4, -13.6
def funnels(out):
    A = P('Funnels'); out.append(A); capped_funnel(A, F1, (2.05, 1.9), (3.05, 2.85), HC, 18.4, 20.9, 1.68, 2.55); capped_funnel(A, F2, (1.95, 1.8), (2.7, 2.5), AH, 16.9, 19.2, 1.58, 2.25, hoops=7)
    B = P('Lamp_Platform'); out.append(B); o = smooth([(1.2, 9.7), (2.6, 10.2), (4.3, 11.6), (4.7, 13.4), (4.4, 15.0), (3.2, 15.9), (1.0, 16.1)], 3); f = whole(o); deck_plate(B, mirror(o), LV, .1); shield(B, f, LV-.1, LV+.55, every=1.0); lines_on(B, f, LV+.5, h=.5, wires=2, every=1.2); plated(B, f, LV-.06, LV+.5, 1.3); lines_on(B, [(-1.2, 9.7), (1.2, 9.7)], LV, every=.9)
    for s in (1, -1):
        B.tube([(s*3.2, HC, 12.0), (s*2.9, LV-.1, 12.6)], .14, 10, 'grey'); B.tube([(s*3.2, HC, 15.4), (s*2.9, LV-.1, 14.8)], .12, 9, 'grey'); B.lathe([(.72, 0), (.72, .05), (0, .05)], s*3.3, LV, LZ, 'y', 30, 'grey')
        for y in (11.4, 12.9): t = (y-HC)/(LV-HC); x = lerp(3.2, 2.9, t); za, zb = lerp(12.0, 12.6, t), lerp(15.4, 14.8, t); B.rod((s*x, y, za), (s*x, y, zb), .05, 6, 'grey'); B.rod((-x, y, za), (x, y, za), .05, 6, 'grey') if s > 0 else None; B.rod((s*x, y, za), (s*lerp(3.2, 2.9, t+.33), y+1.4, lerp(15.4, 14.8, t+.33)), .036, 5, 'grey')
        B.beam((s*2.7, LV-.24, 10.6), (s*2.7, LV-.24, 15.6), .16, .28, 'grey'); [bracket(B, (s*2.7, z), (s*4.4, z), LV-.1, .7, .05) for z in (11.9, 13.4, 14.8)]; glasses(B, s*1.6, LV, 15.2, s*.3); sight(B, s*2.4, LV, 11.4, s*1.6)
        # the gangway aft along the funnel's side to the light guns' tub, the tub on its drum
        x, v, z, _ = A37[3]; B.lathe([(1.15, HC-.02), (1.15, 11.4), (1.3, 11.6), (1.85, 12.15), (1.95, v-.05), (1.95, v), (0, v)], s*x, 0, z, 'y', 40, 'grey'); c = ring_of(s*x, z, 1.95, 0, 2*pi, 32)[:32]; shield(B, c, v-.12, v+1.0, closed=True, every=1.05); B.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, v, z, 'y', 32, 'grey'); [B.ring(1.165, .026, s*x, y, z, 'y', 40, 5, 'grey') for y in (HC+.06, 11.0)]
        B.push(T(s*x, 0, z) @ RY(s*2.4)); B.door(0, HC+.08, 1.15, 'z+', .54, 1.2); B.pop(); B.push(T(s*x, 0, z) @ RY(s*3.0)); B.rungs(0, HC+.2, v+.9, 1.95, 'z+', .34, .33, .14); B.pop(); [ready_box(B, s*x+1.52*math.sin(a), v, z+1.52*math.cos(a), .62, .6, .32, a) for a in (s*-1.2, s*-2.0)]
    for z in (10.3, 12.4): B.rungs(1.7, HC+.2, LV, z, 'z+', .36, .33, .1) if z > 12 else None
    lines_on(B, [(-4.4, 0)], HC) if False else None


# ---- the block round her mainmast: her after control, two lamps, her pole mast ----------------------------------------------------------------------------------------------------------
def after_block(out):
    B = P('After_Block'); out.append(B); B.crease = 28; z = AZ; n = 46; c = z-.8
    B.lathe([(1.75, A2-.02), (1.75, 12.4), (1.9, 12.6), (2.35, 13.2), (2.4, 13.3), (2.4, AL-.05)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .026, 0, y, c, 'y', n, 5, 'grey') for r, y in ((1.75, A2+.06), (1.75, 11.3), (1.75, 12.4), (2.4, 13.32))]
    for s in (1, -1):
        for a in (.35, 1.1, 1.85): B.push(T(0, 0, c) @ RY(s*a)); B.port(0, 11.8, 1.75, 'z+', .14); B.port(0, 13.75, 2.4, 'z+', .13); B.pop()
        B.push(T(0, 0, c) @ RY(s*2.4)); B.door(0, A2+.1, 1.75, 'z+', .6, 1.45) if s > 0 else B.rungs(0, A2+.2, AL, 1.8, 'z+', .34, .33, .6) if False else jbox(B, 0, 11.2, 1.76, 0); B.pop()
    o = smooth([(1.0, z-4.0), (2.6, z-3.6), (3.35, z-2.2), (3.3, z-.4), (2.7, z+1.0), (1.0, z+1.5)], 3); f = whole(o); deck_plate(B, mirror(o), AL, .1); shield(B, f, AL-.1, AL+.55, every=1.0); lines_on(B, f, AL+.5, h=.5, wires=2, every=1.2); plated(B, f, AL-.06, AL+.5, 1.3); lines_on(B, [(-1.0, z-4.0), (1.0, z-4.0)], AL, every=.9)
    for s in (1, -1):
        B.lathe([(.72, 0), (.72, .05), (0, .05)], s*1.9, AL, z-1.3, 'y', 30, 'grey'); [B.push(T(0, 0, c) @ RY(s*a)) or B.side([(2.38, AL-.8), (3.05, AL-.1), (2.38, AL-.1)], .05, 0, mat='grey') for a in ()]; glasses(B, s*2.2, AL, z+.3, s*1.2); voicepipes(B, s*.9, AL, z-3.4, s*2.8, 2, .9)
        for a in (.5, 1.57, 2.6): B.push(T(0, 0, c) @ RY(s*a-pi/2)); B.side([(2.36, AL-.75), (2.95, AL-.1), (2.36, AL-.1)], .05, 0, mat='grey') if False else None; B.pop()
    round_(B, 0, c-.6, [(.9, AL), (.9, AL+.1), (.62, AL+.24), (.6, AL+.9), (.8, AL+1.0), (.8, AL+1.08), (0, AL+1.08)], 30); director152(B, 0, AL+1.08, c-.6, pi)
    zm = z+2.6; pole(B, (0, AH, zm), (0, 27.6, zm), lambda y: .34 if y < 18 else .27); [B.tube([(s*2.0, A2 if False else AH, zm+3.2), (s*.2, 21.0, zm)], .13, 10, 'grey') for s in (1, -1)]; B.lathe([(.7, AH), (.7, AH+.12), (.4, AH+.4)], 0, 0, zm, 'y', 24, 'grey'); B.rungs(0, AH+.4, 26.6, zm+.3, 'z+', .34, .33, .1); [B.ring(.33, .026, 0, y, zm, 'y', 18, 5, 'grey') for y in (11, 15, 19, 23)]
    for y in (11.2, 15.4): t = (y-AH)/(21-AH); x, zz = lerp(2.0, .2, t), lerp(zm+3.2, zm, t); B.rod((-x, y, zz), (x, y, zz), .05, 6, 'grey'); [B.rod((s*x, y, zz), (0, y, zm), .042, 6, 'grey') for s in (1, -1)]
    B.lathe([(.27, 26.2), (.7, 26.7), (1.1, 26.9), (1.15, 26.95), (1.15, 27.0), (0, 27.0)], 0, 0, zm, 'y', 28, 'grey'); shield(B, ring_of(0, zm, 1.13, 0, 2*pi, 24)[:24], 26.95, 28.0, closed=True, every=.9); pole(B, (0, 27.4, zm), (0, 39.0, zm), lambda y: lerp(.17, .055, (y-27.4)/11.6)); yard_on(B, 30.6, zm, 3.6, .06); yard_on(B, 36.4, zm, 2.3, .045, drops=(.45, .85)); B.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 39.0, zm, 'y', 12, 'dark')
    B.tube([(0, 23.6, zm-.3), (0, 26.4, zm-3.0)], .05, 6, 'wood'); B.rod((0, 27.0, zm-.2), (0, 26.4, zm-3.0), .014, 4, 'rail')
    # the boom for her boats, laid ahead over them
    a, b = Vector((0, 10.9, zm+.42)), Vector((0, 11.6, -16.9)); n = 12; w = lambda t: .12+.16*math.sin(pi*min(1, t*1.05))**.6; u = (b-a).normalized(); up = Vector((1, 0, 0)).cross(u)*-1; R_ = [[tuple(a+(b-a)*(i/n)+Vector((p*w(i/n), 0, 0))+up*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [B.tube([r[k] for r in R_], .038, 6, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): B.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .018, 4, 'grey'); B.rod(R_[i][k], R_[i][(k+1) % 4], .018, 4, 'grey')
    B.box(.55, .7, .45, 0, 10.86, zm+.36, .05, 'grey'); [B.lathe([(.22, -.03), (.22, .03), (0, .03)], q*.1, b.y+.05, b.z, 'x', 18, 'dark') for q in (-1, 1)]; [B.rod((q*.2, 22.6, zm+.3), (q*.1, b.y+.16, b.z), .016, 4, 'rail') for q in (-1, 1)]; [B.rod((q*.07, b.y, b.z), (q*.07, b.y-1.1, b.z), .013, 4, 'rail') for q in (-1, 1)]; B.lathe([(0, 0), (.11, -.05), (.16, -.24), (.11, -.42), (.04, -.48), (.04, -.62), (0, -.62)], 0, b.y-1.05, b.z, 'y', 14, 'dark')


# ---- her boats, the gear along her decks --------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*2.0, AH, -20.6, 7.6, .5); seabee(A, s*2.0, AH+.45, -20.6, 8.2, 2.1, 1.3) if s > 0 else us.launch(A, s*2.0, AH+.45, -20.6, 8.0, 2.2, 1.3, cover=True)
        K_.davit_boat(A, s, fr(-29.4), s > 0, 7.0, -.5)


def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z in ((7.6, 26.3), (7.6, 20.1), (7.4, 13.9), (7.4, 7.7), (7.4, 1.5)): fungo(A, s*x, U(x, z), z, .3, .74) if z in (26.3, 13.9, 1.5) else hatch(A, s*x, U(x, z), z, .8, 1.1)
        for x, z, r, h in ((8.6, 33.0, .34, .8), (9.6, -5.4, .36, .82), (6.4, -7.2, .34, .8), (4.6, -11.2, .34, .8), (9.9, -24.4, .34, .8), (9.0, -40.6, .36, .82), (8.6, -49.8, .36, .82), (6.6, -52.2, .36, .82), (7.4, -61.6, .38, .86), (5.0, -65.6, .36, .82)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((7.4, -5.0, .9, 1.3), (4.7, -13.8, .85, 1.2), (7.4, -33.0 if False else -25.6, .9, 1.3), (6.4, -48.6, .95, 1.4), (6.0, -62.6, .95, 1.4)): hatch(A, s*x, U(x, z), z, w, l)
        for x, z in ((9.9, 32.2), (9.7, -7.4), (9.2, -42.8 if False else -33.4), (7.8, -58.4)): hosereel(A, s*x, U(x, z), z, s*pi/2, .42, .64)
        # by her tubes: the spares' lockers against the house, a hoist, the bank's own rail
        A.box(.6, .62, 6.6, s*3.86, U(3.9, -16.6)+.36, -16.8, .04, 'grey'); [A.cube(.64, .5, .06, s*3.86, U(3.9, -16.6)+.36, -19.6+1.1*k, 'dark') for k in range(6)]; A.lathe([(2.35, -.02), (2.35, .03), (0, .03)], s*TX, U(TX, TB)-.02, TB, 'y', 50, 'dark'); A.ring(2.3, .04, s*TX, U(TX, TB)+.03, TB, 'y', 50, 5, 'grey')
        x, z = 9.9, -22.6; v = U(x, z); A.lathe([(.3, 0), (.3, .1), (.16, .2), (.13, 2.6), (.1, 3.0), (0, 3.05)], s*x, v, z, 'y', 16, 'grey'); A.tube([(s*x, v+2.7, z), (s*(x-.2), v+3.5, z+.7), (s*(x-.6), v+3.75, z+1.8)], .06, 8, 'grey'); A.rod((s*(x-.6), v+3.7, z+1.8), (s*(x-.6), v+2.5, z+1.8), .014, 4, 'rail')
        cowl(A, s*6.6, U(6.5, 31.8), 32.2, 0, .3, 1.6); raft_flat(A, s*8.4, U(8.4, -54)+.2, -54.6, 1.4, 2.6, .15); A.box(1.3, .85, .65, s*9.4, U(9.4, -31)+.44, -30.8 if False else -40.8+.0, .05, 'grey', RY(pi/2)) if False else None
    K_.gear(A, tuple(fr(z) for z in (-24.0, -50.6, -64.0)), tuple(fr(z) for z in (-11.6, -34.4, -55.6)), (), nets=(), rafts=()); lines_on(A, [(-10.5, ZB+.16), (-8.7, ZB+.16)], lambda x, z: U(x, z), every=1.2); lines_on(A, [(8.7, ZB+.16), (10.5, ZB+.16)], lambda x, z: U(x, z), every=1.2); lines_on(A, [(-7.5, ZB+.16), (-3.6, ZB+.16)], lambda x, z: U(x, z), every=1.3); lines_on(A, [(3.6, ZB+.16), (7.5, ZB+.16)], lambda x, z: U(x, z), every=1.3)


# ---- her quarterdeck, the turntable on it, the crane that lifts her aircraft in --------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        x, _, z, _a = A37[6]; b = Q(x, z); A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, b-.02, z, 'y', 32, 'grey'); shield(A, ring_of(s*x, z, 1.7, 0, 2*pi, 30)[:30], b-.06, b+1.05, closed=True, every=1.05); [ready_box(A, s*x+1.36*math.sin(a), b, z+1.36*math.cos(a), .66, .6, .34, a) for a in (.5, -.5)]
        for x, z, r, h in ((3.0, -69.4, .36, .82), (6.4, -77.6, .36, .82), (3.4, -78.0, .34, .8), (6.0, -82.6, .34, .8), (5.4, -88.2, .34, .8), (4.6, -92.0, .32, .76), (3.4, -97.4, .3, .72)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((5.2, -80.0, .9, 1.3), (4.6, -85.6, .85, 1.2)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*5.9, Q(5.9, -85.4), -85.0, s*1.4, .4, .6); cable_drum(A, s*4.6, Q(4.6, -76.4), -76.6, 0, .55, .9); us.capstan(A, s*2.6, Q(2.6, -99), -99.6, .5) if hasattr(us, 'capstan') and False else A.lathe([(a*.6, b*.6) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*2.5, Q(2.5, -99.8)+.03, -99.6, 'y', 28, 'grey')
    z, w, l = -68.0, 1.7, 2.3; v = Q(0, z); A.prism(mirror([(w/2, z-l/2), (w/2, z+l/2)]), v-.05, v+.6, 'grey', bottom=False)
    for q in (-1, 1): A.push(T(q*w*.25, v+.74, z) @ RZ(-q*.42)); A.box(w*.56, .06, l*.98, 0, 0, 0, .01, 'grey'); [A.cube(w*.4, .02, .46, 0, .035, e, 'glass') for e in (-.7, 0, .7)]; A.pop(); A.side([(z+q*l*.47-.04, v+.58), (z+q*l*.47+.04, v+.58), (z+q*l*.47+.04, v+.96), (z+q*l*.47-.04, v+.96)], .45, 0, mat='grey')
    hatch(A, 0, Q(0, -72.0), -72.0, 1.2, 1.5); hatch(A, 0, Q(0, -102.0)+.03, -102.0, .8, 1.0)
    K_.lines(A, fr(ZB-.8), fr(-27.0), 1.6); K_.lines(A, fr(-33.4), fr(-47.2), 1.6); K_.lines(A, fr(-53.8), fr(-103.0), 1.8); K_.gear(A, tuple(fr(z) for z in (-79.0, -94.4, -101.6)), tuple(fr(z) for z in (-83.6, -97.0)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-103.2, -104.6, -105.8, -106.7)]+[(0, -107.1)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -106.6))-.01, every=1.2)
    v = Q(0, -105.8); A.tube([(-.4, v, -105.6), (-.4, v+5.4, -106.7)], .046, 8, 'wood'); A.lathe([(.075, 0), (.075, .1), (0, .14)], -.4, v+5.4, -106.7, 'y', 10, 'brass'); [A.rod((-.4+q*.45, v, -104.7), (-.4, v+2.0, -106.0), .024, 5, 'grey') for q in (-1, 1)]


catapult_seat = bind(ro.catapult_seat_low)
def stern_crane(out):
    A = P('Stern_Crane'); out.append(A); x0, z0 = 1.6, -98.4; v = Q(x0, z0); A.lathe([(.85, v-.2), (.85, v+.1), (.62, v+.2), (.55, v+.8), (.62, v+.9), (.62, v+1.0), (0, v+1.0)], x0, 0, z0, 'y', 30, 'grey'); A.bolts(14, .74, x0, v+.1, z0, r=.026)
    A.lathe([(.38, v+1.0), (.32, v+3.2), (.22, v+6.6), (.27, v+6.7), (.27, v+6.95), (0, v+7.0)], x0, 0, z0, 'y', 22, 'grey'); a, b = Vector((x0, v+1.7, z0+.36)), Vector((x0-5.6, v+13.6, z0+3.6)); n = 14; u = (b-a).normalized(); s_ = u.cross(Vector((0, 1, 0))).normalized(); w_ = s_.cross(u); K = lambda t: (.12+.32*math.sin(pi*min(1, .12+t*.88)))*.84
    c = lambda t, i: a+(b-a)*t+s_*(K(t)*(1 if i in (0, 1) else -1))+w_*(K(t)*.8*(1 if i in (0, 3) else -1))
    for i in range(4): A.tube([tuple(c(t/n, i)) for t in range(n+1)], .045, 6, 'grey')
    for k in range(n):
        for i in range(4): j = (i+1) % 4; (A.rod(tuple(c(k/n, i)), tuple(c((k+1)/n, j)), .022, 4, 'grey') if (k+i) % 2 else A.rod(tuple(c(k/n, j)), tuple(c((k+1)/n, i)), .022, 4, 'grey')); A.rod(tuple(c(k/n, i)), tuple(c(k/n, j)), .02, 4, 'grey')
    for q in (-1, 1): A.rod((x0+q*.1, v+6.8, z0), tuple(b+s_*q*.1+w_*.1), .02, 4, 'rail')
    A.cyl(.27, .15, b.x, b.y-.05, b.z, 'x', 20, .02, 'dark'); [A.rod((b.x+q*.05, b.y-.3, b.z), (b.x+q*.05, b.y-2.2, b.z), .014, 4, 'rail') for q in (-1, 1)]; A.lathe([(0, 0), (.13, .06), (.15, .2), (.1, .34), (0, .36)], b.x, b.y-2.55, b.z, 'y', 14, 'dark')


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail'); zm = AZ+2.6
    for s in (1, -1):
        w((s*3.6, 35.2, MZ), (s*2.2, 36.4, zm)); w((s*2.0, 35.2, MZ), (s*1.1, 36.4, zm)); w((s*3.6, 35.2, MZ), (s*5.7, PF+1.2, 17.0)); w((s*1.9, 38.8, MZ), (s*3.6, 35.2, MZ)); w((s*3.4, 30.6, zm), (s*5.3, AH, -39.0)); w((s*2.2, 36.4, zm), (s*3.4, 30.6, zm)); w((s*.1, 34.4, MZ), (s*5.5, HC, 9.0)); w((s*.1, 25.6, zm), (s*5.3, AH, -23.4)); w((s*5.2, 24.6, MZ), (s*4.2, PF+1.0, 16.4)); w((s*4.2, 24.6, MZ), (s*3.4, PF+1.0, 16.2)); w((s*3.1, 24.6, MZ), (s*2.8, PF+1.0, 16.0))
    w((0, 40.0, MZ), (0, 38.6, zm))


PARTS = (underwater, on_side, stripes, forecastle, house_, barbettes, gun_seats, tower_foot, bridge, tower, foremast, funnels, after_block, boats, deck_gear, quarterdeck, catapult_seat, stern_crane, rigging)
