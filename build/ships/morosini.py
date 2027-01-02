# Morosini (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
import morosini_up as up

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = lambda z: L.upper_y(z); FM = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
Q = U
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, bands = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, bo.bands))
TT = [(54.2, 5.3), (38.3, 8.0), (-34.2, 8.0), (-57.7, 5.2)]                               # read off the owner's pictures of her, as all that follows
S135 = [(10.6, None, 25.4, .12), (10.3, None, -1.0, .25), (10.3, None, -38.4, pi-.1), (10.9, None, -46.2, pi-.1)]
H90 = [(10.0, z) for z in (19.0, 14.65, 10.3, 5.95, -7.7, -12.1, -16.5, -20.9)]
A37 = [(5.35, up.C_, 20.7, pi/2), (1.45, 16.15, 7.0, 2.2), (1.45, 16.15, -11.9, 2.2), (1.7, None, -102.4, pi), (5.0, 8.6, -8.0, pi/2)]
def sized(f, k):
    "a mounting drawn smaller, to the size she carries it in the pictures"
    def g(b, g_):
        r = f(b, g_); z = lambda o: o*k if isinstance(o, (int, float)) and not isinstance(o, bool) else type(o)(z(v) for v in o) if isinstance(o, (tuple, list)) else o
        for q in (b, g_): q.V = [tuple(v*k for v in w) for w in q.V]
        return z(r)
    return g
KINDS = {**rg.KINDS, 't457': (sized(rg.KINDS['t457'][0], .74), 2), 'h90d': (sized(rg.KINDS['h90d'][0], .86), 2)}
SEATS = [('t457', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S135): SEATS.append(('t135d', f'Second_{s}{i+1}', sg*x, U(x, z)+.22 if v is None else v, z, sg*a))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90d', f'Ninety_{s}{i+1}', sg*x, 6.72, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t457'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['t135d'], 'aa': [
    ('h90d', '90 mm/50 Ansaldo 1939', 90, 3.5, 6500, 'dp', (-.05, 1.31), ['Her thirty-two 90 mm/50 in sixteen stabilised houses, eight a side down her forecastle deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda 1932', 37, .4, 3500, 'aa2', (-.17, 1.4), ['Her 37 mm/54 Breda twins: a pair by her bridge, a pair on the stage abaft each funnel and a pair at its foot,', 'and a pair at her stern.'])]}
VIEWS = {'port': ((292, 18, 0), (0, 12, 0), 43), 'top': ((0, 302, 0), (0, 0, .01), 42), 'bow': ((-76, 32, 172), (0, 8, 30), 32), 'quarter': ((84, 38, -180), (0, 6, -34), 32), 'bridge': ((-31, 25, 48), (0, 18, 12), 42), 'bridgeaft': ((30, 31, -20), (0, 19, 8), 44), 'tower': ((-19, 33, 38), (0, 26, 12), 38), 'ahead': ((0, 20, 92), (0, 16, 16), 32),
         'waist': ((44, 28, -36), (2, 11, -8), 44), 'funnel': ((30, 30, 20), (0, 15, -4), 44), 'after': ((-32, 26, -62), (0, 11, -28), 42), 'fcsl': ((28, 22, 118), (0, 8, 76), 42), 'stern': ((-34, 14, -132), (0, 4, -92), 40), 'under': ((-44, -17, -134), (0, -6, -84), 34), 'side': ((44, 19, 44), (7, 10, 12), 46), 'guns': ((25, 21, 88), (0, 11, 52), 38), 'aft': ((28, 20, -106), (0, 6, -70), 42)}
LAMPS = up.LAMPS


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck', 16); dk(low, lambda z: 'wood')
    up.MD = U; up.L_H = up.ME_ = lambda z: ME(z)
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
    K_.screws(K, [q(4.9, -58.0, -6.5, 5.3, -81.0, -6.1, ((-79.4, 2.8, 5.6), (-70.0, 3.6, 5.2)), 7.0), q(2.0, -74.0, -6.7, 2.4, -94.8, -6.2, ((-93.0, .7, 3.0),), 8.0)])
    for s in (1, -1): K.push(T(s*3.9, 0, 0)); rudder(K, [(-8.5, -86.0), (-5.6, -83.9), (-3.4, -83.2), (-1.5, -83.4)], [(-8.5, -91.6), (-4.4, -92.5), (-1.5, -92.3)], .8); K.pop()                     # a pair, one before each inner screw
    bilge_keel(K, L, -32, 34, y=lambda z: -7.5+.5*((z-2)/33)**2, d=.9)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (2.8, 4.2, 5.8, 7.4, 9.2, 10.6, 12.2, 13.8, 15, 15.8)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 105.2, i/110) for i in range(111)]], .07, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -102.0, i/70) for i in range(71)]], .07, 6, 'grey'); strake(F, sg, ZB+.1, 104.0, lambda z: sh(z)-.4, .04, 90)
        q = [(sg*L.half(z, 1.35), 1.35, z) for z in [lerp(-62, 88, i/120) for i in range(121)]]; F.tube(q, .05, 6, 'grey')                               # the one ledge along her belt
        for i, z in enumerate((97.6, 96.2, 90.4, 89, 79.8, 78.4, 74, 72.6, 67.2, 65.8, 60.4, 59)): scuttle(F, sg, z, sh(z)-1.0)
        for z in (75.6, 74, 68.6, 67, 61.4, 60, 54.6, 53): scuttle(F, sg, z, 2.0, .15)
        for z in (-66, -69.4, -72.8, -76.2, -80, -84, -87.4, -91, -95.4, -99): scuttle(F, sg, z, lo(z)-.95, .15)
        one_anchor(F, sg, 94.0, sh(94.0)-1.0, 1.2)
        z0, z1 = -52.6, -46.6; x, v = sg*(ME(-49.6)+.5), lo(-49.6)-.55; F.stairs((x, v-.05, z0), (x, v+.03, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]


def stripes(out): A = P('Bands'); out.append(A); bands(A, 46.0, 103.4, 3.1)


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
        for x, z, r, h, w in ((1.0, 101.2, .3, .72, 0), (2.7, 92.4, .36, .82, 1), (4.0, 90.0, .34, .8, 0), (4.9, 84.6, .38, .86, 0), (5.7, 79.2, .36, .82, 1), (3.1, 76.4, .4, .9, 0), (6.8, 73.4, .38, .86, 0), (7.6, 67.6, .38, .86, 0), (8.6, 61.6, .4, .9, 0), (9.0, 51.6, .38, .86, 1), (9.4, 44.8, .4, .9, 0), (9.8, 37.6, .38, .86, 0), (8.2, 32.4, .38, .86, 0)): fungo(F, sg*x, U(x, z)+(dk if 46.5 < z < 101 else 0), z, r, h, bool(w))
        for x, z, w, l in ((5.2, 75.0, .95, 1.35), (7.6, 64.4, .95, 1.35), (8.8, 48.0, .95, 1.4), (10.4, 41.0, .95, 1.35), (9.2, 34.8, .95, 1.4)): hatch(F, sg*x, U(x, z)+(dk if z > 46.5 else 0), z, w, l)
        for x, z, a in ((5.0, 87.4, .3), (7.8, 70.6, .25), (9.9, 55.4, pi/2), (11.6, 35.0, pi/2)): hosereel(F, sg*x, U(x, z)+(dk if z > 46.5 else 0), z, sg*a, .42, .66)
        for x, z, a in ((6.3, 81.6, .25), (9.4, 58.4, .1), (11.4, 38.6, 0)): F.box(.85, 1.35, .58, sg*x, U(x, z)+.7, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*7.4, U(7.4, 49.8), 49.8 if False else 46.0, 0, .64, 1.0); us.paravane(F, sg*8.0, U(8.0, 54)+.48, 54.0, pi); raft_flat(F, sg*10.6, U(10.6, 47.6)+.21, 47.2, 1.5, 2.8, .16)
    for z, w, l in ((98.2, .75, .95), (90.4, .9, 1.3), (78.4, 1.0, 1.4), (73.6, 1.5, 1.5), (47.9, 1.2, 1.4)): hatch(F, 0, U(0, z)+(dk if z > 46.5 else 0), z, w, l)
    v = U(0, 93.4)+dk; F.lathe([(.75, 0), (.75, .1), (.5, .18), (.46, .46), (0, .46)], 0, v, 93.4, 'y', 24, 'grey'); F.box(.92, .66, .74, 0, v+.77, 93.4, .05, 'grey'); [F.cyl(.18, .15, q*.53, v+.79, 93.4, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(103.6), fr(97.6), 1.45); K_.lines(F, fr(93.8), fr(ZB+.5), 1.8); K_.gear(F, tuple(fr(z) for z in (100.4, 86.4, 72.0, 57.0, 43.0, 32.0, -23.4, -38.6)), tuple(fr(z) for z in (83.4, 67.4, 50.4, -32.6)), (), nets=(), rafts=())
    b = U(0, 103.4); F.tube([(.25, b, 103.4), (.25, b+5.4, 103.6)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .14)], .25, b+5.4, 103.6, 'y', 10, 'grey'); [F.rod((.25+q*.5, b, 102.4), (.25, b+2.2, 103.5), .026, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, the drums her other guns stand on ------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 5.2
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 3 else FM)(z); v1 = y1-.16; A.lathe([(r, y0-.5), (r, v1-.12), (r+.06, v1-.08), (r+.06, v1-.02), (r-.1, v1), (0, v1)], 0, 0, z, 'y', 84, 'grey')
        if i in (1, 2):
            for s in (1, -1): A.push(T(0, 0, z) @ RY((0 if i == 1 else pi)+s*1.3)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .4, .33, .12); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, v, z, _ in S135:
            b = U(x, z); t = b+.22; A.lathe([(2.34, b-.25), (2.34, t-.2), (2.42, t-.17), (2.42, t-.14), (0, t-.14)], s*x, 0, z, 'y', 54, 'grey')
        for x, z in H90:                                                                                      # a drum from her deck to her guns' own deck, a broad lip round its head
            b = U(x, z); v = 6.68; A.lathe([(1.86, b-.25), (1.86, v-.42), (2.06, v-.3), (2.06, v-.02), (1.98, v), (0, v)], s*x, 0, z, 'y', 56, 'grey')


def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z in ((8.2, -24.8), (5.8, -28.2)): up.float_(A, T(s*x, 6.55, z) @ RX(-pi/2), 2.6, 1.3)
        for z in (-26.6, -28.5, -30.4, -32.3): up.float_(A, T(s*11.9, U(11.9, z)+.15, z) @ RX(-pi/2) @ RZ(pi/2), 2.3, 1.35)
        for x, z, w, l in ((6.2, -43.6, .95, 1.4), (6.6, -58.6, .95, 1.4)): hatch(A, s*x, U(x, z), z, w, l)
        x, z = 12.7, 13.6; up.open_(A, s*x, U(x, z)+.45, z, 9.4, 2.2, True); [A.beam((s*(x-.8), U(x, z)+.25, z+e), (s*(x+.8), U(x, z)+.25, z+e), .2, .5, 'grey') for e in (-2.6, 2.6)]


def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        x, _, z, _a = A37[3]; b = Q(x, z); A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, b-.02, z, 'y', 32, 'grey')
        for x, z, w, l in ((6.0, -82.6, .95, 1.4), (4.2, -99.0, .8, 1.1)): hatch(A, s*x, Q(x, z), z, w, l)
        A.lathe([(a*.6, b*.6) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*6.6, Q(6.6, -65.4), -65.0, 'y', 30, 'grey')
    K_.lines(A, fr(ZB-.8), fr(-46.4), 1.6); K_.lines(A, fr(-52.8), fr(-101.4), 1.8); K_.gear(A, tuple(fr(z) for z in (-54.4, -75.4, -98.0)), tuple(fr(z) for z in (-60.6, -86.4)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-101.6, -103.2, -104.6, -105.5)]+[(0, -105.8)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -105.4))-.01, every=1.2)
    v = Q(0, -104.4); A.tube([(0, v, -104.6), (0, v+6.0, -106.6)], .05, 8, 'grey'); [A.rod((q*.5, v, -103.6), (0, v+1.9, -105.2), .026, 5, 'grey') for q in (-1, 1)]


def crane(out):
    "her stern crane, its jib laid forward over her side"
    A = P('Stern_Crane'); out.append(A); x0, z0 = 0.0, -100.6; v = Q(x0, z0); A.lathe([(.7, v-.2), (.7, v+.1), (.46, v+.2), (.42, v+1.9), (.5, v+2.0), (.5, v+2.5), (0, v+2.55)], x0, 0, z0, 'y', 30, 'grey')
    a, b = Vector((x0-.3, v+2.1, z0+.4)), Vector((-6.9, v+3.1, -89.2)); n = 14; u = (b-a).normalized(); s_ = u.cross(Vector((0, 1, 0))).normalized(); w_ = s_.cross(u); K = lambda t: (.12+.3*math.sin(pi*min(1, .2+t*.8)))*.8
    c = lambda t, i: a+(b-a)*t+s_*(K(t)*(1 if i in (0, 1) else -1))+w_*(K(t)*.8*(1 if i in (0, 3) else -1))
    for i in range(4): A.tube([tuple(c(t/n, i)) for t in range(n+1)], .047, 6, 'grey')
    for k in range(n):
        for i in range(4): j = (i+1) % 4; (A.rod(tuple(c(k/n, i)), tuple(c((k+1)/n, j)), .023, 4, 'grey') if (k+i) % 2 else A.rod(tuple(c(k/n, j)), tuple(c((k+1)/n, i)), .023, 4, 'grey')); A.rod(tuple(c(k/n, i)), tuple(c(k/n, j)), .021, 4, 'grey')
    A.cyl(.27, .15, b.x, b.y-.05, b.z, 'x', 20, .02, 'dark'); A.lathe([(.16, 0), (.16, 2.55)], -6.6, Q(6.4, -90.0), -90.0, 'y', 12, 'grey')


PARTS = (underwater, on_side, stripes, forecastle, barbettes, gun_seats, up.houses, up.bridge, up.tower, up.foremast, up.funnels, up.columns, up.mainmast, up.after, up.boats, up.quarter, deck_gear, quarterdeck, crane, up.rigging)
