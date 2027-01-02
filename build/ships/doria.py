# Andrea Doria (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The battleship Andrea Doria as rebuilt between 1937 and 1940: ten 320 mm in
two triples and two twins, twelve 135 mm in four triples crowded round the foot of her tower, ten 90 mm in
single stabilised houses along her side, two slim funnels with slanted caps, a round tower stepped like the
Littorios', and a deck cut down abreast her after funnel.

What stands where along her and across her, and how high, is off the US Navy's recognition plate of her class
of 1943 (ONI 202, a side and a plan to one scale); what she looks like close to is traced off the owner's pictures of her (doria_up.py) and photographs of her at
Malta in September 1943 and at anchor, and of the Caio Duilio at sea. What none of them shows is the game's.
Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from doria_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *
import doria_up as up

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = lambda z: L.upper_y(z); FM = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight))
cir = lambda r, z, n=48, e=1.0: [(r*math.sin(a), z+r*e*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
AH, HC, FA = 6.72, 9.5, up.PF+.03                                                        # the roofs of the house abaft the break and of the long one amidships; the floor of her light guns' platforms
TT = [(42.4, 7.72), (28.8, 11.72), (-45.8, 8.45), (-59.9, 5.02)]
S135 = [(8.75, 9.3, 12.0, 0), (7.4, 7.2, 20.0, 0)]
H90 = [(10.9, z) for z in (-23.3, -17.6, -11.9, -6.15, -.4)]; HY = 7.12
def turret320u(b, g): r = rg.turret320(b, g, 2, False, True); up.stands(b); return r
def turret320v(b, g): r = rg.turret320(b, g, 2); up.stands(b); return r
KINDS = {**rg.KINDS, 't320w': (turret320u, 2), 't320x': (turret320v, 2)}
SEATS = [(k, f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (k, (z, v)) in enumerate(zip(('t320t', 't320w', 't320x', 't320t'), TT))]
A37 = [(7.45, FA, 2.5, 1.3)]; S37 = [(5.9, FA, .5, 2.0)]
A20 = [(5.0, HC, -27.6, 1.8), (2.1, 15.27, 7.6, 1.9), (6.4, None, -72.4, 2.2), (8.6, None, 37.2, .8)]
ON = {}
for i, (z, v) in ((1, TT[1]), (2, TT[2])):
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof37_{i+1}{s}'; SEATS.append(('aa37i', nm, sg*3.35, v+2.99, z-5.8 if i == 1 else z+5.8, sg*(1.2 if i == 1 else 1.9))); ON[nm] = f'No.{i+1}'
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S135): SEATS.append(('t135i', f'Second_{s}{i+1}', sg*x, v, z, a))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90', f'Ninety_{s}{i+1}', sg*x, HY, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(S37): SEATS.append(('aa37is', f'Single37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A20): SEATS.append(('aa20i', f'Twin20_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SEATS.append(('aa37is', 'Single37_A', 0, U(0, -79.0)+.06, -79.0, pi))
SHEET = {'main': ['t320t', 't320w', 't320x'], 'sec': ['t135i'], 'on': ON, 'pieces': {}, 'reach': {}, 'aa': [
    ('h90', '90 mm/50 Ansaldo 1939', 90, 2.6, 7000, 'dp', (-.052, 1.309), ['Ten 90 mm/50 in single stabilised houses, five a side along her deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Six 37 mm/54 Breda twins: a pair on the stand over No.2, a pair over No.3, and one a side', 'on the platforms abreast her tower.']),
    ('aa37is', '37 mm/54 Breda', 37, .4, 3500, 'aa1', (-.087, 1.571), ['Three single 37 mm/54: one a side beside those twins, one on her quarterdeck.']),
    ('aa20i', '20 mm/65 Breda twin', 20, .12, 1800, 'aa20', (-.175, 1.571), ['Eight 20 mm/65 Breda twins: her forecastle, the bridge behind her tower, her boat deck and her quarterdeck.'])]}
VIEWS = {'port': ((258, 16, 0), (0, 12, 0), 43), 'top': ((0, 268, 0), (0, 0, 0), 42), 'bow': ((-68, 28, 154), (0, 8, 28), 32), 'quarter': ((74, 34, -160), (0, 6, -32), 32), 'bridge': ((-27, 22, 44), (0, 18, 13), 40), 'bridgeaft': ((27, 28, -14), (0, 18, 10), 44), 'tower': ((-17, 30, 38), (0, 25, 14), 36), 'ahead': ((0, 17, 72), (0, 17, 14), 32),
         'waist': ((40, 27, -32), (2, 10, -8), 44), 'funnel': ((26, 28, 14), (0, 14, -8), 42), 'after': ((-28, 24, -62), (0, 10, -34), 42), 'fcsl': ((25, 20, 104), (0, 7, 66), 42), 'stern': ((-28, 11, -122), (0, 3, -86), 38), 'under': ((-38, -15, -118), (0, -5, -76), 34), 'side': ((38, 17, 34), (6, 9, 8), 46), 'guns': ((22, 19, 66), (0, 10, 36), 38), 'aft': ((20, 16, -84), (0, 7, -52), 42)}
LAMPS = up.LAMPS


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck', 16); dk(low, lambda z: 'wood')
    up.MD = MD
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t320t': 26, 't320w': 26, 't320x': 26, 't135i': 34, 'h90': 34})


def storey(A, o, y0, y1, dv={}, pv=None, rng=None, step=1.7, lip=.1, roof='deck', foot=None):
    """A storey of a deckhouse on her: its walls through `o` (port side, aft to forward), its roof plate, beads, doors `dv` {wall: places}, a row of scuttles at `pv`, what hangs on it."""
    lo = foot or (lambda x, z: y0); A.prism(mirror(o), (lambda x, z: lo(x, z)-.05) if foot else y0-.02, y1-.09, 'grey', top=False, bottom=False); deck_plate(A, mirror(o), y1, lip, mat=roof); A.tube([(x*1.003, lo(x, z)+.06, z) for x, z in mirror(o)], .032, 5, 'grey', closed=True)
    for i, (a, b) in enumerate(zip(o, o[1:])):
        l = math.dist(a, b); d = dv.get(i, ()); v = lo((a[0]+b[0])/2, (a[1]+b[1])/2)+.1; doors(A, a, b, v, d, .68, 1.58) if d else None
        if rng and l > 1.2: wall_gear(A, a, b, v, y1-.15, [(t, .5/l) for t in d], rng)
        n = max(1, round(l/step))
        if pv and l > 1.1: ports(A, a, b, pv, [(j+.5)/n for j in range(n) if not d or min(abs((j+.5)/n-t) for t in d) > .8/l], .15)


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(3.3, -56.0, -7.3, 3.65, -79.4, -5.5, ((-77.6, 1.0, 4.0),), 8.4)])                                                                 # two shafts, since they took the outer pair out of her
    rudder(K, [(-8.6, -82.4), (-6.0, -81.8), (-3.2, -81.6)], [(-8.9, -89.4), (-8.0, -90.5), (-4.0, -90.8), (-1.6, -90.2)], .8); K.lathe([(.45, -4.2), (.45, -2.2)], 0, 0, -83.6, 'y', 20, 'hull')
    bilge_keel(K, L, -26, 30, y=lambda z: -7.7+.5*((z-2)/30)**2, d=.85)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (2.4, 3.6, 5, 6.6, 8.2, 9.6, 11, 12.6, 14.2, 15.8, 17.05)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 92.8, i/100) for i in range(101)]], .07, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -89.6, i/60) for i in range(61)]], .07, 6, 'grey')
        strake(F, sg, ZB+.1, 91.6, lambda z: sh(z)-.4, .04, 90)                                                              # plain plate: the owner's word
        for z in (72, 50, 26, 2, -20, -40, -66, -80):                                                                                         # rungs up her side
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        # her scuttles where the plate has them
        for p in (28, 88, 147, 203, 245, 287, 357, 434, 491, 556, 625, 670, 714, 760, 833, 862): scuttle(F, sg, p/22+25.1, sh(p/22+25.1)-.8)
        for p in (12, 42, 80, 112, 196, 258, 316, 390, 486, 519, 567, 623, 676, 725, 785, 847, 905): scuttle(F, sg, p/22+25.1, 3.35, .15)
        for p in (723, 756, 793, 905): scuttle(F, sg, p/22+25.1, 1.0, .14)
        for p in (192, 260, 290, 368, 455, 547, 572, 679, 710, 745, 777, 827, 893, 955, 1010, 1067, 1126): z = p/20.05-32.39; scuttle(F, sg, z, sh(z)-.85)
        for p in (192, 230, 290, 370, 420, 474, 506, 573, 602, 633, 732, 833, 870, 923, 975, 1033, 1080, 1118): scuttle(F, sg, p/20.05-32.39, 3.35, .15)
        for p in (128, 185, 242, 291, 365, 398, 461, 515, 573, 635, 687, 778, 813, 895, 935, 995, 1058, 1106, 1165, 1189, 1312, 1367, 1425, 1536): scuttle(F, sg, p/22.7-94.4, 3.05, .15) if p > 140 else None
        for p in (258, 271, 345, 391, 440, 511, 540, 607, 687): scuttle(F, sg, p/22.7-94.4, .95, .14)
        one_anchor(F, sg, 83.6, sh(83.6)-1.0, 1.25)
        q = [(sg*(L.half(z, 4.7)+.21), 4.7, z) for z in [lerp(35, 22, i/6) for i in range(7)]]; F.tube(q, .125, 10, 'wood'); [F.cube(.38, .12, .15, a-sg*.11, b-.16, c, 'grey') for a, b, c in q[::3]]                              # a boom housed along her side
        z0, z1 = -39.6, -33.6; x, v = sg*(ME(-36.6)+.5), lo(-36.6)-.55; F.stairs((x, v-.05, z0), (x, v+.03, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def stripes(out):
    """The broad red and white bands across her forecastle that told her own airmen whose she was."""
    A = P('Forecastle_Bands'); out.append(A); m = .62; w = 3.2; z0 = 48.6; N = 14
    def ends(c):
        r = []
        for s in (1, -1):
            x = 6.0*s
            for _ in range(30): x = s*max(0, ME(min(92.8, max(40, c+m*x)))-.42)
            r.append(x)
        return r
    for k in range(16):
        a, b = z0+k*w, z0+(k+1)*w; ea, eb = ends(a), ends(b)
        if b+m*max(eb) > 91.4 or min(abs(e) for e in eb) < .5: break
        V = []
        for c, e in ((a, ea), (b, eb)): V += [(x, U(x, c+m*x)+.03, c+m*x) for x in [lerp(e[1], e[0], i/N) for i in range(N+1)]]
        A.add(V, [(i, N+1+i, N+2+i, i+1) for i in range(N)], 'red' if k % 2 == 0 else 'white')


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 69.6, 83.8; dk = .03
    for sg in (1, -1):
        xc, xh = sg*1.85, sg*3.0; n = 28; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.15, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.56, zc+.7)], .1); F.cable([(xc-sg*.8, U(xc, zc)+.5, zc+.15), (xc-sg*.9, U(xc, zc)+.22, zc-.95), (xc-sg*.45, U(xc, zc)+.16, zc-1.9)], .1)
        F.lathe([(.7, 0), (.7, .18), (.55, .36), (.4, .36), (.38, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.25, .5, .75): x, z = f(t); F.box(.56, .32, 1.1, x, U(x, z)+.18, z, .05, 'grey'); F.beam((x, U(x, z)+.32, z), (x, U(x, z)+.7, z-.45), .09, .09, 'dark')
        for x, z, k in ((xc, zc, .95), (sg*2.0, 75.6, .6)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 38, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.12, .2), (.84, .44), (.72, .8), (.78, 1.12), (.95, 1.38))], .06*k, 5, 'dark')
            F.bolts(16, 1.27*k, x, v+.08*k, z, r=.028)
        F.lathe([(.14, 0), (.11, .85), (0, .87)], sg*3.8, U(3.8, 68), 68.0, 'y', 12, 'grey'); F.handwheel(.32, sg*3.8, U(3.8, 68)+.96, 68.0, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((1.0, 88.2, .3, .72, 0), (2.6, 80.0, .36, .82, 1), (3.9, 77.4, .34, .8, 0), (4.8, 72.2, .38, .86, 0), (5.6, 66.8, .36, .82, 1), (3.0, 64.4, .4, .9, 0), (6.8, 61.6, .38, .86, 0), (4.6, 58.4, .4, .9, 0), (7.8, 55.6, .38, .86, 0), (8.4, 48.0, .4, .9, 1), (9.4, 42.8, .38, .86, 0), (7.6, 34.6, .4, .9, 0), (10.4, 30.8, .38, .86, 0), (7.0, 25.6 if False else 33.0, .36, .82, 0)): fungo(F, sg*x, U(x, z)+(dk if 53 < z < 87 else 0), z, r, h, bool(w))
        for x, z, w, l in ((5.0, 62.6, .95, 1.35), (6.6, 52.8, .95, 1.35), (9.6, 38.8, .95, 1.4), (10.0, 26.6, .95, 1.35)): hatch(F, sg*x, U(x, z)+dk, z, w, l)
        for x, z, a in ((5.0, 75.0, .3), (7.6, 59.0, .25), (10.6, 35.2, pi/2)): hosereel(F, sg*x, U(x, z)+dk, z, sg*a, .42, .66)
        for x, z, a in ((6.2, 69.4, .25), (9.0, 45.4, .1), (10.8, 28.8, 0)): F.box(.85, 1.35, .58, sg*x, U(x, z)+.7, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*7.4, U(7.4, 50.4), 50.4, 0, .64, 1.0); us.paravane(F, sg*8.6, U(8.6, 40)+.48, 40.6, pi); x, z = A20[3][0], A20[3][2]; F.lathe([(.8, -.02), (.8, .05), (0, .05)], sg*x, U(x, z)-.02, z, 'y', 28, 'grey'); shield(F, ring_of(sg*x, z, 1.55, 0, 2*pi, 26)[:26], U(x, z)-.05, U(x, z)+1.0, closed=True, every=1.1)
        q = side([(8.9, 47.4), (6.0, 49.6), (3.0, 51.4), (.02, 52.4)], sg); hh = .7; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .055); F.tube([(a, U(a, b)+hh, b) for a, b in q], .046, 6, 'grey')
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.035)); F.side([(0, 0), (0, hh-.05), (-.09, hh-.05), (-.66, .05), (-.66, 0)], .038, 0, mat='grey'); F.pop()
    for z, w, l in ((86.0, .75, .95), (77.6, .9, 1.3), (66.0, 1.0, 1.4), (61.0, 1.5, 1.5), (58.6, 1.2, 1.4)): hatch(F, 0, U(0, z)+dk, z, w, l)
    for z in (80.6,): v = U(0, z)+dk; F.lathe([(.75, 0), (.75, .1), (.5, .18), (.46, .46), (0, .46)], 0, v, z, 'y', 24, 'grey'); F.box(.92, .66, .74, 0, v+.77, z, .05, 'grey'); [F.cyl(.18, .15, q*.53, v+.79, z, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(91.6), fr(85.6), 1.45); K_.lines(F, fr(81.8), fr(24.6), 1.8); K_.gear(F, tuple(fr(z) for z in (88.6, 74.0, 60.0, 45.0, 31.0)), tuple(fr(z) for z in (71.4, 55.4, 43.0)), (), nets=(), rafts=())
    b = U(0, 91.6); F.tube([(.25, b, 91.6), (.25, b+5.4, 91.8)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .14)], .25, b+5.4, 91.8, 'y', 10, 'grey'); [F.rod((.25+q*.5, b, 90.6), (.25, b+2.2, 91.7), .026, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, the stands of her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 4.86
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z); v1 = y1-.2; A.lathe([(r, y0-.4), (r, v1-.12), (r+.06, v1-.09), (r+.06, v1-.02), (r-.12, v1), (0, v1)], 0, 0, z, 'y', 76, 'grey'); A.ring(r+.02, .045, 0, U(0, z)+.02, z, 'y', 76, 5, 'grey')
        [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
        if i in (0, 3): continue
        fd = 1 if i == 1 else -1; m = lerp(y0, v1, .54); A.ring(r+.012, .03, 0, m, z, 'y', 76, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                for a in (.3, .95, 1.5): A.push(RY(s*a)); A.port(0, v1-.7, r, 'z+', .16); A.port(0, y0+1.5, r, 'z+', .16) if a != .95 else None; A.pop()
                A.push(RY(s*.66)); A.door(0, U(3, z)+.12, r, 'z+', .7, 1.6); A.pop(); A.push(RY(s*1.24)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .4, .33, .12); A.pop(); A.push(RY(s*.98)); A.tube([(-1.0, m+.5, r+.05), (0, m+.48, r+.24), (1.0, m+.5, r+.05)], .15, 9, 'canvas'); A.pop()
                A.push(RY(s*.12)); A.box(.7, .95, .2, .5, U(1, z+4)+1.0, r+.06, .03, 'grey'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for i, (x, v, z, _) in enumerate(S135):
            b = U(x, z)-.25; A.lathe([(2.58, b), (2.58, v-.3), (2.66, v-.2), (2.66, v-.15), (0, v-.15)], s*x, 0, z, 'y', 54, 'grey'); A.ring(2.6, .032, s*x, U(x-2, z)+.05, z, 'y', 54, 5, 'grey')
            if i == 0:
                A.ring(2.595, .026, s*x, lerp(b, v, .55), z, 'y', 54, 5, 'grey')
                for a in (.5, 1.3, 2.1): A.push(T(s*x, 0, z) @ RY(s*a)); A.port(0, b+1.7, 2.58, 'z+', .15); A.pop()
                A.push(T(s*x, 0, z) @ RY(s*1.72)); A.door(0, U(x, z)+.12, 2.58, 'z+', .66, 1.55); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.9)); A.rungs(0, b+.4, v-.2, 2.58, 'z+', .38, .33, .12); A.pop()
        for i, (x, z) in enumerate(H90):                                                                                                   # the round pedestals, each with its foot's flange, its door, its cable trunks
            b = U(x, z)-.12; v = HY-.05; A.lathe([(2.04, b), (2.04, b+.12), (1.96, b+.16), (1.96, v-.12), (2.02, v-.1), (2.02, v), (0, v)], s*x, 0, z, 'y', 50, 'grey')
            for a in (1.2, 1.75, 5.0): A.push(T(s*x, 0, z) @ RY(s*a)); A.box(.24, .26, .16, 0, b+.32, 2.02, .02, 'grey'); A.pop()
        for i in range(4): z = lerp(H90[i][1], H90[i+1][1], .5); x = 12.3; A.box(.5, .78, 1.1, s*x, U(x, z)+.4, z, .04, 'grey'); A.cube(.04, .5, .85, s*(x+.26), U(x, z)+.42, z, 'dark') if i % 2 else None; ready_box(A, s*6.6, U(6.6, z), z, 1.0, .9, .5, s*pi/2)


# ---- the houses down her middle -----------------------------------------------------------------------------------------------------------------------
G1 = [(4.7, -42.8), (5.6, -40.4), (6.9, -36.6), (7.7, -32.6), (8.3, -24.4)]
H1 = [(2.4, -32.8), (5.0, -32.4), (5.6, -31.4), (5.7, -24.4), (5.7, -14.0), (5.7, -3.0), (5.7, 7.0), (5.2, 9.0), (4.0, 10.6)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(41)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')           # the wall her deck is cut down at
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .055, 6, 'grey')
    storey(A, G1, 4, AH, {0: (.5,), 1: (), 2: (.5,), 3: (.2, .55, .85)}, 5.75, None, 1.7, .06, 'deck', foot=lambda x, z: U(x, min(z, ZB-.05)))
    storey(A, H1, 6.7, HC, {1: (), 3: (.3, .75), 4: (.15, .5, .85), 5: (.12, .4, .7, .92), 6: (.2, .55), 7: (.5,)}, 8.5, None, 1.75, .1, foot=lambda x, z: AH if z < ZB+.1 else U(x, z))
    for s in (1, -1):
        A.stairs((s*9.6, U(9.6, ZB-2.4), ZB-2.5), (s*9.6, U(9.6, ZB+.2), ZB+.05), .9); [A.port(s*x, U(x, ZB-.5)+1.55, ZB-.01, 'z-', .16) for x in (11.2, 12.4)]; [A.cube(.13, 2.3, .025, s*x, 5.3, ZB-.01, 'grey') for x in (8.9, 10.8, 13.0)]
        for z, w in ((-20.4, 1.8), (-9.0, 1.6), (-.6, 1.8)): A.push(T(s*5.72, U(5.7, z)+1.45, z) @ RY(s*pi/2)); A.box(w, 1.1, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.44+.14*k, .09, 'dark') for k in range(7)]; A.pop()
        lines_on(A, side([(3.7, -42.9), (5.6, -41.5), (7.15, -38.6), (7.85, -34.0), (8.2, -25.4)], s), AH, every=1.6); lines_on(A, side([(2.5, -32.75), (4.95, -32.35), (5.5, -31.4), (5.6, -24.4), (5.6, -11.9)], s), HC, every=1.5); lines_on(A, side([(5.6, -6.2), (5.6, .1)], s), HC, every=1.5)
        for z in (-28.6, -12.8): A.rungs(s*5.72, (AH if z < ZB else U(5.7, z))+.2, HC-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        x = 6.35; A.stairs((s*x, U(6.3, -16), -16.2), (s*x, HC, -19.4), .7); A.box(.95, .08, 1.0, s*(x-.1), HC-.02, -19.9, .02, 'grey')
        for x, z, r, h in ((4.8, -10.8 if False else -5.0, .38, .85), (3.4, -8.0, .4, .9), (4.6, -14.8, .38, .85), (1.2, -8.2, .36, .8), (4.7, 1.0, .38, .85)): fungo(A, s*x, HC, z, r, h)
        for x, z, r, h in ((6.6, -29.6, .36, .82), (3.4, -39.4, .38, .85), (5.8, -37.4, .36, .82)): fungo(A, s*x, AH, z, r, h)
        cowl(A, s*4.9, HC, -20.6, pi, .32, 1.8); hosereel(A, s*5.0, HC, -17.8, s*pi/2, .4, .6); hatch(A, s*4.3, AH, -36.6, .95, 1.3); hatch(A, s*2.6, HC, .6, .9, 1.25); x, v, z, _ = A20[0]; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey'); ready_box(A, s*4.9, HC, -25.4, .95, .7, .46, s*pi/2)
    lines_on(A, [(-2.3, -32.75), (2.3, -32.75)], HC, every=1.3); lines_on(A, [(-3.5, -42.95), (3.5, -42.95)], AH, every=1.4)


# ---- her boats' and light guns' gear along her decks ------------------------------------------------------------------------------------------
def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((11.6, 15.4, .38, .86), (11.2, 21.6, .36, .82), (12.0, 5.0, .38, .86), (7.0, -21.4, .38, .86), (7.2, -3.2, .36, .82), (12.6, -26.0 if False else -20.6, .34, .78)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((11.6, 8.4, .95, 1.4), (10.6, 23.8, .95, 1.4), (7.2, -14.8 if False else -12.8, .9, 1.3)): hatch(A, s*x, U(x, z), z, w, l)
        for x, z in ((12.2, 12.4), (12.3, 2.6), (11.2, -26.8)): hosereel(A, s*x, U(x, z), z, s*pi/2, .44, .66)
        for x, z in ((11.9, 18.4), (10.4, -28.0)): A.box(1.4, .9, .7, s*x, U(x, z)+.46, z, .05, 'grey', RY(pi/2))
        cowl(A, s*6.6, U(6.6, 2.0), -2.2, 0, .32, 1.8); raft_flat(A, s*11.4, U(11.4, 5.8)+.21, 6.6, 1.5, 2.8, .16)
        for x, z, r, h in ((9.4, -33.2 if False else -32.4, .38, .86), (8.6, -44.0, .38, .86), (8.2, -63.2, .36, .82)): fungo(A, s*x, U(x, z), z, r, h)
        hatch(A, s*9.6, U(9.6, -47.4), -47.4, .95, 1.4); hatch(A, s*7.8, U(7.8, -54.6), -54.8, .95, 1.4); hosereel(A, s*9.6, U(9.6, -55.6), -56.4, s*pi/2, .44, .66)
    K_.lines(A, fr(24.0), fr(ZB+.5), 1.8); K_.gear(A, tuple(fr(z) for z in (16.6, -3.4, -20.4, -46.0, -58.6)), tuple(fr(z) for z in (20.6, -9.0, -50.4)), (), nets=(), rafts=())
    v = U(0, ZB+.2); lines_on(A, [(-13.6, ZB+.16), (-10.2, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(10.2, ZB+.16), (13.6, ZB+.16)], lambda x, z: U(x, z), every=1.5)


def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A); Q = U
    for s in (1, -1):
        x, _, z, _a = A20[2]; A.lathe([(.82, -.02), (.82, .05), (0, .05)], s*x, Q(x, z)-.02, z, 'y', 28, 'grey'); shield(A, ring_of(s*x, z, 1.6, 0, 2*pi, 26)[:26], Q(x, z)-.06, Q(x, z)+1.0, closed=True, every=1.1); ready_box(A, s*(x-2.3), Q(x-2, z), z, .95, .75, .48, s*pi/2)
        for x, z, r, h in ((5.4, -76.6, .38, .86),): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((6.8, -68.8, .95, 1.4), (4.0, -78.4, .95, 1.4)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*6.4, Q(6.4, -78.6), -78.6, s*1.4, .42, .64); None
    A.lathe([(1.0, -.02), (1.0, .05), (0, .05)], 0, Q(0, -79.0)-.0, -79.0, 'y', 32, 'grey'); [ready_box(A, s*1.8, Q(1.8, -79), -79.0+.6, .85, .7, .46, s*pi/2) for s in (1, -1)]
    z, w, l = -68.8, 1.9, 2.5; v = Q(0, z); A.prism(mirror([(w/2, z-l/2), (w/2, z+l/2)]), v-.05, v+.65, 'grey', bottom=False)
    for q in (-1, 1): A.push(T(q*w*.25, v+.8, z) @ RZ(-q*.42)); A.box(w*.56, .06, l*.98, 0, 0, 0, .01, 'grey'); [A.cube(w*.4, .02, .5, 0, .035, e, 'glass') for e in (-.75, 0, .75)]; A.pop(); A.side([(z+q*l*.47-.04, v+.63), (z+q*l*.47+.04, v+.63), (z+q*l*.47+.04, v+1.04), (z+q*l*.47-.04, v+1.04)], .5, 0, mat='grey')
    for z, w, l in ((-73.6, 1.3, 1.6), (-84.4, 1.1, 1.4)): hatch(A, 0, Q(0, z), z, w, l)
    K_.lines(A, fr(ZB-.8), fr(-29.0), 1.6); K_.lines(A, fr(-34.4), fr(-39.8 if False else -37.6), 1.6); K_.lines(A, fr(-45.4), fr(-88.6), 1.8); K_.gear(A, tuple(fr(z) for z in (-68.6, -80.6, -87.4)), tuple(fr(z) for z in (-74.6, -84.8)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-88.8, -90.4, -91.8, -92.7)]+[(0, -93.1)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -92.6))-.01, every=1.2)
    v = Q(0, -91.8); A.tube([(-.4, v, -91.6), (-.4, v+5.8, -92.8)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], -.4, v+5.8, -92.8, 'y', 10, 'brass'); [A.rod((-.4+q*.5, v, -90.7), (-.4, v+2.2, -92.0), .026, 5, 'grey') for q in (-1, 1)]


PARTS = (underwater, on_side, stripes, forecastle, house_, barbettes, gun_seats, up.foot, up.platforms, up.bridge, up.tower, up.foremast, up.funnels, up.after, up.boats, deck_gear, quarterdeck, up.rigging)
