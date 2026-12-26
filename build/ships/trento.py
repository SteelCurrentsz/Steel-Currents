"""Steel Currents: Naval Battles. The heavy cruiser Trento as she fought in 1940 and 1941: eight
203 mm in four twins, twelve 100 mm in twin shields along her waist, her fire control stacked up a
stout mast of five legs before a broad funnel, a second funnel far aft behind a tripod that carries
her searchlights and her boats' long boom, on a hull with one deck from stem to stern.

What stands where along her and across her, and how high, is off the US Navy's recognition plate of
her sister the Trieste of February 1943 (ONI 202, a side and a plan to one scale); what she looks
like close to is off photographs of the two of them at anchor and under way (the Navy's NH 86592,
86003 and 86004, and one from ahead at Shanghai in 1932). What none of them shows is the game's.
Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from trento_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .03; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = lambda z: L.sheer(z)
def U(x, z): return MD(x, z)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight))
cir = lambda r, z, n=48, e=1.0: [(r*math.sin(a), z+r*e*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
HC, B1, B2, NB, NR = 7.65, 8.2, 10.35, 12.1, 14.15                                    # the roofs of her long house and of the two storeys under her bridge; her bridge's floor, its roof
TT = [(51.1, 7.55), (42.7, 10.1), (-47.2, 8.2), (-56.5, 5.35)]; BR = 2.66
MZ, AF, FF = -12.8, -21.0, 15.8                                                      # her mainmast, her after funnel, her fore one
KINDS = rg.KINDS
S100 = [(6.3, 8.4, 22.4, 0), (9.0, None, 10.5, 0), (9.0, None, -19.1, pi)]
A37 = [(6.3, HC+.03, -29.4, 2.6), (4.35, 10.93, -23.7, 2.2)]
A13 = [(4.0, B2+.03, 31.2, 1.2), (2.6, 16.13, -16.2, 1.8)]
SEATS = [('t203i', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S100): SEATS.append(('s100i', f'Second_{s}{i+1}', sg*x, U(x, z)+.04 if v is None else v, z, sg*a if a else 0))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(A13): SEATS.append(('aa13i', f'Twin13_{s}{i+1}', sg*x, v, z, sg*a))
SHEET = {'main': ['t203i'], 'sec': ['s100i'], 'aa': [
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Four 37 mm/54 Breda twins about her after funnel, where her aftermost 100 mm had stood.']),
    ('aa13i', '13.2 mm Breda twin', 13.2, .12, 1400, 'aa13', (-.175, 1.484), ['Four 13.2 mm Breda twins: a pair under her bridge\'s wings, a pair up her mainmast.'])]}
FIT = dict(seed=51, dense=1.25, bridges=('Bridge', 'Fire_Control', 'Bridge_Base'))
VIEWS = {'port': ((270, 16, 0), (0, 11, 0), 43), 'top': ((0, 280, 0), (0, 0, 0), 42), 'bow': ((-66, 26, 160), (0, 8, 30), 32), 'quarter': ((72, 32, -166), (0, 6, -34), 32), 'bridge': ((-26, 19, 62), (0, 14, 32), 36), 'bridgeaft': ((26, 24, 4), (0, 16, 28), 42), 'tower': ((-15, 27, 46), (0, 22, 28), 36), 'ahead': ((0, 15, 84), (0, 15, 30), 28),
         'waist': ((38, 24, -30), (2, 9, -6), 44), 'funnel': ((24, 22, 34), (0, 12, 14), 42), 'after': ((-28, 22, -56), (0, 10, -30), 42), 'mast': ((22, 24, -34), (0, 14, -15), 42), 'fcsl': ((22, 18, 104), (0, 6, 72), 42), 'stern': ((-26, 10, -124), (0, 3, -90), 38), 'under': ((-34, -14, -122), (0, -4, -76), 34), 'side': ((34, 15, 46), (6, 8, 22), 46), 'guns': ((20, 17, 72), (0, 9, 46), 34), 'aft': ((18, 14, -76), (0, 7, -50), 40)}
LAMPS = [('sl_eu120', sg*5.35, 14.82, -15.9, sg) for sg in (1, -1)]+[('sl_eu75', sg*2.95, NR+.07, 25.9, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood' if z < 36 else 'deck'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203i': 28, 's100i': 34})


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
    K_.screws(K, [q(5.0, -47.0, -4.5, 6.1, -67.6, -4.45, ((-66.0, 3.3, 6.3), (-57.6, 4.0, 5.8)), 5.6), q(2.7, -62.5, -4.7, 3.0, -81.0, -4.5, ((-79.6, .8, 3.8),), 8.0)])
    rudder(K, [(-6.35, -85.6), (-4.4, -85.1), (-3.4, -85.0), (-1.5, -85.1)], [(-6.35, -91.0), (-3.6, -91.8), (-.9, -91.9)], .66); K.lathe([(.42, -2.6), (.42, -.9)], 0, 0, -87.4, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 28, y=lambda z: -5.15+.5*((z-1)/30)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
TB = [(-3.0, 3.35), (-7.9, 3.35)]                                                      # where her torpedoes leave her, a pair to a hatch
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (1.8, 2.8, 4.0, 5.4, 6.8, 8.4, 10, 11.6, 13, 13.95)]], .08, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-96.6, 97.9, i/130) for i in range(131)]], .055, 6, 'grey'); strake(F, sg, -95, 96, lambda z: sh(z)-.34, .034, 100); strake(F, sg, -47, 53, 2.85, .055); strake(F, sg, -94, 86, lambda z: sh(z)-2.35, .024, 90)
        for e in (-47, 53): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, 2.85, i/6) for i in range(7)]], .045, 6, 'grey')
        for i in range(47):
            z = -92+4.0*i; t = sh(z)
            if z < 88: F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(t-2.35, t-.34, k/4) for k in range(5)]], .018, 5, 'grey')
            z += 2.0
            if z < 80: F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(2.85 if -47 < z < 53 else .16, sh(z)-2.35, k/4) for k in range(5)]], .018, 5, 'grey')
        # her scuttles where the plate has them: a row under her deck nearly end to end, two more forward, one low down aft
        for z in (-97.0, -95.6, -94.2, -92.7, -91.0, -89.7, -88.3, -86.9, -85.1, -83.2, -81.4, -79.8, -77.7, -75.8, -73.9, -72.0, -70.1, -66.0, -63.7, -61.8, -59.7, -56.5, -54.3, -52.6, -49.9, -47.3, -44.8, -41.6, -40.3, -38.8, -33.3, -31.3, -25.0, -11.8, -9.6, -7.4, -1.9, .8, 3.6, 6.2, 16.1, 20.9, 25.1, 29.4, 31.8, 34.2, 36.6, 38.3, 40.5, 42.4, 44.5, 46.6, 48.5, 50.4, 52.2, 54.0, 55.6, 58.7, 61.6, 64.7): scuttle(F, sg, z, sh(z)-1.3, .15) if abs(z) < 96.4 else None
        for z in (71.0, 73.7, 76.0, 78.7, 81.9, 83.8, 85.8): scuttle(F, sg, z, sh(z)-1.0, .15)
        for z in (54.7, 56.8, 58.6, 62.9, 65.4, 67.9, 70.2, 72.6, 75.0): scuttle(F, sg, z, 2.95, .14)
        for z in (64.4, 66.8, 69.3, 71.6, 73.8, 75.7, 77.3, 79.4, 81.6, 83.6, 85.7, 88.0): scuttle(F, sg, z, 1.45, .14)
        for z in (-93.0, -91.3, -89.3, -87.5, -85.7, -83.8, -82.0, -80.1, -78.3, -76.4, -74.1): scuttle(F, sg, z, 1.45, .14)
        for z in (76.8, 50.6, 27.6, 1.6, -22.6, -58.2, -84.4):                                                                               # rungs up her side
            v = 1.0; h1 = sh(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.19), (sg*(x+.11), v, z-.19), (sg*(x+.11), v, z+.19), (sg*(x-.02), v, z+.19)], .015, 4, 'rail'); v += .36
        for z in (70, 57.4, 44, 30.4, 18.6, 5.4, -15.2, -28.4, -43, -53, -64, -78): t = sh(z); b_ = 3.0 if -47 < z < 53 else 1.2; F.tube([(sg*(L.half(z, t-.6)-.05), t-.6, z)]+[(sg*(L.half(z, v)+.06), v, z) for v in [lerp(t-.7, b_, k/6) for k in range(7)]], .048, 6, 'grey')
        for z, v in TB:                                                                                                                      # the hatches her torpedoes go out by: two round-cornered doors under one brow
            x = L.half(z, v)
            with F.at(T(sg*x, v, z) @ RY(sg*pi/2)):
                F.box(2.5, 1.12, .07, 0, 0, .015, .05, 'grey')
                for q in (-1, 1): F.box(.98, .84, .06, q*.6, 0, .07, .03, 'grey'); F.ring(.33, .024, q*.6, 0, .105, 'z', 22, 5, 'grey'); [F.box(.12, .1, .06, q*.6+e*.36, .42, .09, .012, 'dark') for e in (-1, 1)]; [F.lathe([(.03, 0), (.025, .02), (0, .024)], q*.6+e*.41, w, .1, 'z', 6, 'grey') for e in (-1, 1) for w in (-.3, 0, .3)]
                F.box(2.6, .05, .2, 0, .62, .09, .015, 'grey')
        zg, v = -68.4, 1.0; R = 2.9; o = lambda a: (sg*(L.half(zg+R*math.cos(a), v)+1.5*max(0, math.sin(a))**.8), v, zg+R*math.cos(a)); A_ = [lerp(.02, pi-.02, i/18) for i in range(19)]; F.tube([o(a) for a in A_], .085, 8, 'grey'); F.tube([(o(a)[0]-sg*.34*math.sin(a), v, zg+(R-.34)*math.cos(a)) for a in A_], .042, 6, 'grey')         # the guards over her screws
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.04), v+1.2, lerp(z, zg, .2)), .042, 6, 'grey')
        # her anchor in the notch of her deck's edge: a broad smooth lip let into her side, the shank up over it, the crown and the flukes hanging outboard
        zc = 89.9; n = 20; ed = lambda z: ME(z); V = []
        for i in range(n+1):
            t = i/n; z = lerp(zc+3.3, zc-2.4, t); k = math.sin(pi*t)**.7; t_ = sh(z); V += [(sg*(ed(z)-.75*k-.02), t_+.05, z), (sg*(ed(z)+.02), t_+.05-.05*k, z), (sg*(L.half(z, t_-1.25*k-.02)+.16*k+.012), t_-1.25*k-.03, z), (sg*(L.half(z, t_-1.4*k-.05)-.02), t_-1.4*k-.06, z)]
        f = [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(n) for j in range(3)]; F.add(V, f if sg < 0 else [q[::-1] for q in f], 'grey'); F.tube([V[4*i+2] for i in range(n+1)], .05, 6, 'grey')
        z = zc-.3; x = L.half(z, sh(z)-.7); a = math.atan2(L.half(z-.5, 5.6)-L.half(z+.5, 5.6), 1)
        with F.at(T(sg*(x+.34), sh(z)-.62, z) @ RY(sg*(pi/2-a)) @ RX(.16) @ Matrix.Scale(1.0, 4)):
            F.beam((0, .75, -.28), (0, -.95, 0), .24, .22, 'dark'); F.lathe([(.3, -.62), (.34, -.3), (.34, .3), (.3, .62)], 0, -1.0, .02, 'x', 14, 'dark'); [F.plate([(-.24, 0), (.24, 0), (.2, .85), (0, 1.3), (-.2, .85)], .13, m=T(q*.6, -1.0, .2) @ RZ(-q*.12) @ RX(.1), c=.01, mat='dark') for q in (-1, 1)]; F.ring(.2, .045, 0, .8, -.3, 'x', 14, 6, 'dark')
        q = [(sg*(L.half(z, 4.55)+.2), 4.55, z) for z in [lerp(47, 34, i/6) for i in range(7)]]; F.tube(q, .115, 10, 'wood'); [F.cube(.36, .1, .14, a_-sg*.1, b_-.15, c_, 'grey') for a_, b_, c_ in q[::3]]                                     # her boat boom
        z0, z1 = -39.6, -34.2; x, v = sg*(ME(-37)+.48), sh(-37)-.62; F.stairs((x, v-.05, z0), (x, v+.02, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        # the sponsons of the 100 mm on her deck's edge: a round stage out over her side on its cone
        for x0, _, z, _a in S100[1:]:
            R = 2.42; y = U(x0, z)-.0; e = [(sg*x0+R*math.sin(a), z+R*math.cos(a)) for a in [2*pi*k/48 for k in range(48)]]; F.prism(e, y-.32, y, 'grey', top=False, bottom=False); F.prism(e, y-.002, y, 'deck', bottom=False); F.tube([(a, y-.02, b) for a, b in e], .04, 6, 'grey', closed=True)
            foot = [(sg*(L.half(z+.72*(b-z), y-1.7)-.12+.0) if sg*a > x0-.6 else a, y-1.75, z+.72*(b-z)) for a, b in e]; F.loft([[(a, y-.32, b) for a, b in e], foot][::-1], 'grey', caps=False)


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def stripes(out):
    """The broad red and white bands across her forecastle that told her own airmen whose she was."""
    A = P('Forecastle_Bands'); out.append(A); m = .62; w = 3.0; z0 = 55.5; N = 14
    def ends(c):
        r = []
        for s in (1, -1):
            x = 6.0*s
            for _ in range(30): x = s*max(0, ME(min(97.9, max(50, c+m*x)))-.4)
            r.append(x)
        return r
    for k in range(16):
        a, b = z0+k*w, z0+(k+1)*w; ea, eb = ends(a), ends(b)
        if b+m*max(eb) > 96.6 or min(abs(e) for e in eb) < .5: break
        V = []
        for c, e in ((a, ea), (b, eb)): V += [(x, U(x, c+m*x)+.03, c+m*x) for x in [lerp(e[1], e[0], i/N) for i in range(N+1)]]
        A.add(V, [(i, N+1+i, N+2+i, i+1) for i in range(N)], 'red' if k % 2 == 0 else 'white')


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 77.0, 88.8
    for sg in (1, -1):
        xc, xh = sg*1.75, sg*2.95; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.14, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.5, zc+.62)], .085); F.cable([(xc-sg*.7, U(xc, zc)+.45, zc+.1), (xc-sg*.8, U(xc, zc)+.2, zc-.9), (xc-sg*.4, U(xc, zc)+.15, zc-1.7)], .085)
        for t in (.3, .6): x, z = f(t); F.box(.5, .3, 1.0, x, U(x, z)+.17, z, .04, 'grey'); F.beam((x, U(x, z)+.3, z), (x, U(x, z)+.66, z-.42), .08, .08, 'dark')
        for x, z, k in ((xc, zc, .86), (sg*2.6, 71.4, .6)):                                                                                   # her capstans, fluted, slots for the bars round the head
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 36, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
            F.bolts(14, 1.18*k, x, v+.08*k, z, r=.026)
        for x, z, r, h, w in ((1.0, 93.4, .28, .7, 0), (2.4, 84.4, .34, .8, 1), (3.6, 80.2, .32, .75, 0), (4.4, 74.8, .34, .8, 0), (4.0, 67.8, .36, .85, 1), (5.4, 66.0, .32, .75, 0), (6.0, 59.4, .34, .8, 0), (4.6, 55.8, .36, .85, 0), (7.0, 50.4, .34, .8, 0), (5.2, 47.0, .34, .8, 1), (7.4, 41.8, .32, .75, 0)): fungo(F, sg*x, U(x, z)+(.03 if 57 < z < 92 else 0), z, r, h, bool(w))
        for x, z, w, l in ((4.6, 70.4, .85, 1.2), (5.8, 53.4, .9, 1.3), (7.4, 44.6, .85, 1.2)): hatch(F, sg*x, U(x, z)+.03, z, w, l)
        for x, z, a in ((4.7, 77.8, .3), (6.4, 62.6, .25), (7.9, 38.2, pi/2)): hosereel(F, sg*x, U(x, z)+.03, z, sg*a, .4, .62)
        cable_drum(F, sg*6.6, U(6.6, 56.4), 56.6, 0, .6, .95); us.paravane(F, sg*7.2, U(7.2, 47)+.45, 47.4, pi)
        q = side([(7.0, 53.0), (4.6, 54.6), (2.0, 55.9), (.02, 56.4)], sg); hh = .62; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .042, 6, 'grey')                                 # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.08, hh-.05), (-.58, .05), (-.58, 0)], .035, 0, mat='grey'); F.pop()
    for z, w, l in ((92.6, .7, .9), (82.4, .8, 1.1), (73.9, .9, 1.2)): hatch(F, 0, U(0, z)+.03, z, w, l)
    for z in (86.6,): v = U(0, z)+.03; F.lathe([(.7, 0), (.7, .1), (.48, .18), (.44, .44), (0, .44)], 0, v, z, 'y', 24, 'grey'); F.box(.86, .62, .7, 0, v+.72, z, .04, 'grey'); [F.cyl(.17, .14, q*.5, v+.74, z, 'x', 16, .02, 'dark') for q in (-1, 1)]
    # her catapult laid along her forecastle over the hangar's hatch: two girders on low feet, the rails, the car's stop
    z0, z1 = 59.4, 71.4; g = lambda x, z: U(0, z)+.03; F.box(3.5, .16, 11.6, 0, U(0, 65.4)+.05, 65.4, .03, 'grey', RX(math.atan2(U(0, 60)-U(0, 71), 11)))
    for q in (-1, 1):
        F.beam((q*.62, g(0, z0)+.36, z0), (q*.62, g(0, z1)+.36, z1), .16, .3, 'grey'); F.beam((q*.62, g(0, z0)+.54, z0), (q*.62, g(0, z1)+.54, z1), .24, .05, 'dark')
        for i in range(8): z = lerp(z0+.4, z1-.4, i/7); F.box(.34, .22, .3, q*.62, g(0, z)+.16, z, .02, 'grey')
        for i in range(11): z = lerp(z0+.3, z1-.3, i/10); F.box(.05, .05, .5, q*1.6, g(0, z)+.14, z, .01, 'grey')
    for i in range(9): z = lerp(z0+.2, z1-.2, i/8); F.beam((-.62, g(0, z)+.34, z), (.62, g(0, z)+.34, z), .1, .14, 'grey')
    F.cyl(.17, 1.0, 0, g(0, z1)+.27, z1+.12, 'x', 18, .02, 'dark'); F.cyl(.17, 1.0, 0, g(0, z0)+.27, z0-.12, 'x', 18, .02, 'dark')
    K_.lines(F, fr(96.6), fr(92.8), 1.4); K_.lines(F, fr(87.2), fr(24.6), 1.75)
    K_.gear(F, tuple(fr(z) for z in (94.0, 80.6, 66.0, 50.0, 34.0)), tuple(fr(z) for z in (83.4, 63.4, 47.6)), (), nets=(), rafts=())
    b = U(0, 96.8); F.tube([(.22, b, 96.8), (.22, b+4.6, 97.0)], .045, 8, 'grey'); F.lathe([(.07, 0), (.07, .08), (0, .12)], .22, b+4.6, 97.0, 'y', 10, 'grey'); [F.rod((.22+q*.5, b, 95.9), (.22, b+2.0, 96.9), .025, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, the stands of her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        y0 = FC(z); v1 = y1-.18; A.lathe([(r, y0-.3), (r, v1-.1), (r+.05, v1-.07), (r+.05, v1-.01), (r-.1, v1), (0, v1)], 0, 0, z, 'y', 64, 'grey'); A.ring(r+.02, .04, 0, U(0, z)+.02, z, 'y', 64, 5, 'grey')
        [A.beam(((r+.004)*math.sin(a), y0+.05, z+(r+.004)*math.cos(a)), ((r+.004)*math.sin(a), v1-.12, z+(r+.004)*math.cos(a)), .16, .018, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
        if i in (0, 3):
            for a in (.7, -.7, 2.2, -2.2): A.push(T(0, 0, z) @ RY(a)); A.box(.5, .5, .1, 0, y0+.75, r+.02, .02, 'grey') if i == 0 else None; A.pop()
            continue
        fd = 1 if i == 1 else -1; m = lerp(y0, v1, .52); A.ring(r+.01, .028, 0, m, z, 'y', 64, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                for a in (.35, 1.0): A.push(RY(s*a)); A.port(0, v1-.55, r, 'z+', .15); A.pop()
                A.push(RY(s*.72)); A.door(0, U(1.8, z)+.12, r, 'z+', .66, 1.55); A.pop(); A.push(RY(s*1.5)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .36, .33, .11); A.pop()
                A.push(RY(s*1.12)); A.tube([(-.7, m+.42, r+.05), (0, m+.4, r+.2), (.7, m+.42, r+.05)], .13, 9, 'canvas'); A.box(.6, .8, .2, .3, y0+1.0, r+.06, .03, 'grey'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        x, v, z, _ = S100[0]; b = U(x, z)-.1; A.lathe([(1.6, b), (1.6, b+.22), (1.42, b+.3), (1.42, v-.42), (1.7, v-.2), (1.95, v-.12), (1.95, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.ring(1.44, .026, s*x, lerp(b, v, .55), z, 'y', 48, 5, 'grey'); f = ring_of(s*x, z, 1.88, 0, 2*pi, 28); lines_on(A, [q for q in f if s*q[0] > 5.0], v, every=1.1)
        for a in (.35, 1.2, 2.1): A.push(T(s*x, 0, z) @ RY(s*a)); A.port(0, b+1.75, 1.42, 'z+', .15); A.pop()
        A.push(T(s*x, 0, z) @ RY(s*2.75)); A.door(0, b+.4, 1.42, 'z+', .62, 1.55); A.pop(); A.push(T(s*x, 0, z) @ RY(s*1.65)); A.rungs(0, b+.4, v-.1, 1.44, 'z+', .36, .33, .12); A.pop(); A.box(1.3, .1, 1.9, s*(3.9+.5), v-.06, z, .02, 'grey'); [stanchions(A, [(s*3.7, v, z+q*.95), (s*5.0, v, z+q*.95)], h=1.0, wires=3, every=1.2) for q in (-1, 1)]
        for q in (-1, 1): bracket(A, (s*3.62, z+q*.8), (s*5.0, z+q*.8), v-.1, .6, .05)
        for x, _, z, _a in S100[1:]:                                                                                                            # rails round the sponsons, ready boxes against her house
            v = U(x, z); f = ring_of(s*x, z, 2.36, 0, 2*pi, 32); lines_on(A, [q for q in f if s*q[0] > ME(z)-.5], v, every=1.0)
            for q in (-1.5, -.5, .5, 1.5): ready_box(A, s*4.72, U(4.7, z), z+q, .88, .95, .5, s*pi/2)
        # the 37 mm twins that took the after 100 mm's place: a round stage on its drum, a lower one on a column by her funnel
        x, v, z, _ = A37[0]; v -= .03; b = U(x, z)-.1; A.lathe([(1.5, b), (1.5, b+.2), (1.34, b+.28), (1.34, v-.4), (1.7, v-.2), (2.3, v-.1), (2.3, v), (0, v)], s*x, 0, z, 'y', 52, 'grey'); f = ring_of(s*x, z, 2.22, 0, 2*pi, 36); q = [e for e in f if s*e[0] > 4.35]; shield(A, q, v-.05, v+.95, every=1.1); plated(A, q, v, v+.9, 1.3); A.push(T(s*x, 0, z) @ RY(s*1.4)); A.door(0, b+.4, 1.34, 'z+', .62, 1.5); A.pop(); [A.push(T(s*x, 0, z) @ RY(s*a)) or A.port(0, b+1.5, 1.34, 'z+', .15) or A.pop() for a in (.4, 2.3)] if False else None
        for a in (.4, 2.3): A.push(T(s*x, 0, z) @ RY(s*a)); A.port(0, b+1.55, 1.34, 'z+', .15); A.pop()
        for a in (0, 1.9, 3.0): ready_box(A, s*x+1.75*math.sin(s*a), v, z+1.75*math.cos(a), .75, .6, .42, s*a)
        x, v, z, _ = A37[1]; v -= .03; A.lathe([(.85, HC-.02), (.85, HC+.12), (.5, HC+.24), (.46, v-1.0), (.6, v-.7), (1.35, v-.16), (1.4, v-.1), (1.4, v), (0, v)], s*x, 0, z, 'y', 40, 'grey'); f = ring_of(s*x, z, 1.36, 0, 2*pi, 26)[:26]; shield(A, f, v-.06, v+.92, closed=True, every=1.0); A.push(T(s*x, 0, z) @ RY(s*2.6)); A.rungs(0, HC+.3, v+.9, .6, 'z+', .34, .33, .82) if False else None; A.pop()
        A.rungs(s*x, HC+.3, v+.85, z-1.42, 'z-', .34, .33, .1); [A.tube([(s*x+.5*math.sin(a), HC+.2, z+.5*math.cos(a)), (s*x+.5*math.sin(a), v-1.0, z+.5*math.cos(a))], .035, 5, 'grey') for a in (.4, 1.9)]


# ---- the long house down her middle -----------------------------------------------------------------------------------------------------------------------
H1 = [(2.3, -44.9), (3.9, -43.2), (4.15, -40.8), (4.25, -31.0), (4.3, -14.0), (4.3, 1.0), (4.3, 8.2), (3.65, 9.4), (3.65, 25.6)]
def house_(out):
    A = P('Deckhouse'); out.append(A); storey(A, H1, 5, HC, {0: (.55,), 1: (), 2: (.25, .7), 3: (.12, .45, .8), 4: (.2, .55, .9), 5: (.5,), 7: (.18, .5)}, 6.95, random.Random(31), 1.75, .1, foot=lambda x, z: U(x, z))
    for s in (1, -1):
        for z, w in ((-36.6, 1.5), (-17.6, 1.6), (-9.6, 1.8), (-.6, 1.8), (6.2, 1.4)): x = 4.28; A.push(T(s*x, U(4.3, z)+1.2, z) @ RY(s*pi/2)); A.box(w, .95, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .035, .06, 0, -.36+.12*k, .09, 'dark') for k in range(7)]; A.pop()
        lines_on(A, side([(2.35, -44.8), (3.85, -43.1), (4.1, -40.8), (4.18, -32.4)], s), HC, every=1.5); lines_on(A, side([(4.2, -26.4), (4.22, 8.0), (3.58, 9.3), (3.58, 20.8)], s), HC, every=1.7)
        for z in (-33.8, -12.4, 12.6): x = 4.27 if z < 9 else 3.65; A.rungs(s*x, U(4, z)+.3, HC-.1, z, 'x+' if s > 0 else 'x-', .38, .33, .11)
        x = 4.95; A.stairs((s*x, U(5, -8), 4.4), (s*x, HC, 7.2), .66); A.box(.9, .07, .9, s*(x-.1), HC-.02, 7.7, .02, 'grey')
        for x, z, r, h in ((3.4, -41.6, .34, .8), (3.5, -27.4, .36, .85), (3.6, 3.4, .36, .85), (1.4, 6.6, .4, .9), (3.0, 11.2 if False else 8.6, .32, .75), (1.0, -10.4, .36, .85)): fungo(A, s*x, HC, z, r, h)
        cowl(A, s*3.4, HC, -16.4, pi, .3, 1.7); cowl(A, s*3.4, HC, 24.4, 0, .28, 1.6); hosereel(A, s*3.7, HC, -34.6, s*pi/2, .38, .58); hatch(A, s*1.5, HC, -26.4, .85, 1.2); ready_box(A, s*3.9, HC, -26.9, .9, .65, .42, s*pi/2)
        for z in (-38.4, 2.6): A.box(.8, .7, 1.3, s*3.5, HC+.36, z, .04, 'grey') if z > 0 else None
    lines_on(A, [(-2.2, -44.85), (2.2, -44.85)], HC, every=1.3)


# ---- the two storeys under her bridge ----------------------------------------------------------------------------------------------------------------------------
O1 = [(3.2, 25.4), (4.0, 26.6), (4.15, 28.0), (4.15, 37.4), (3.4, 39.2), (2.3, 40.2)]
O2 = [(2.4, 26.2), (3.5, 26.9), (3.75, 28.2), (3.75, 36.4), (2.9, 37.9), (1.5, 38.7)]
O3 = [(1.5, 28.2), (2.5, 28.7), (2.6, 34.4), (1.7, 35.9), (.6, 36.4)]
def bridge_base(out):
    B = P('Bridge_Base'); out.append(B); rng = random.Random(13); storey(B, O1, 5.6, B1, {1: (), 2: (.18, .62), 3: (.45,)}, 7.35, rng, 1.6, .1, foot=lambda x, z: U(x, z)); storey(B, O2, B1, B2, {0: (.5,), 2: (.28, .82), 4: ()}, 9.75, rng, 1.55, .12); storey(B, O3, B2, NB-.1, {1: (.3, .72)}, None, rng, 1.6, .02)
    lines_on(B, whole(O1[1:-1])[:4], B1, every=1.4); f = whole(O1); k = len(O1); lines_on(B, f[1:k-1], B1, every=1.4); lines_on(B, f[k+1:-1], B1, every=1.4)
    q = whole(O2); shield(B, [(x*1.02, z) for x, z in q[k-2:k+2]], B2-.05, B2+.95, every=1.0); lines_on(B, q[1:k-1], B2, every=1.3); lines_on(B, q[k+1:-1], B2, every=1.3)
    for s in (1, -1):
        for x, z in ((3.45, 28.6), (3.45, 31.6), (3.45, 34.6), (2.7, 37.2)): pillar(B, s*x, B2, NB-.08, z, .06)
        ready_box(B, s*3.2, B1, 27.4, .85, .6, .42, s*2.4) if False else None; raft_ring(B, s*4.45, 8.95+.35, 36.0, s); raft_ring(B, s*4.45, 8.95+.35, 33.4, s)
        for z in (30.4, 35.4): hosecoil(B, s*2.62, B2+1.0, z, s*pi/2)
        B.rungs(s*4.17, U(4, 29)+.3, B1-.1, 29.6, 'x+' if s > 0 else 'x-', .36, .33, .11); B.stairs((s*4.62-s*.5, B1, 25.4+.6), (s*3.3, B2, 26.0+.9), .6) if False else None
        x, v, z, _ = A13[0]; B.lathe([(.62, B2-.14), (.95, B2-.06), (.95, B2), (0, B2)], s*x, 0, z, 'y', 30, 'grey'); f = ring_of(s*x, z, .95, 0, 2*pi, 24); q = [e for e in f if s*e[0] > 3.8]; lines_on(B, q, B2, h=.95, wires=3, every=.7); bracket(B, (s*3.72, z), (s*4.85, z), B2-.08, .7, .06)
        voicepipes(B, s*2.9, B2, 36.6, s*.6, 2, .9); jbox(B, s*2.61, B2+1.1, 32.0, s*pi/2)
        B.push(T(s*4.17, 6.9, 33.0) @ RY(s*pi/2)); B.box(1.5, .8, .1, 0, 0, .02, .03, 'grey'); [B.cube(1.3, .035, .06, 0, -.3+.12*k_, .09, 'dark') for k_ in range(6)]; B.pop()


def raft_ring(p, x, y, z, s, R=.62, r=.2):
    """One of her round life floats hung up on a wall, its net and its beckets."""
    with p.at(T(x, y, z) @ RY(s*pi/2)): p.ring(R, r, 0, 0, 0, 'z', 26, 9, 'canvas'); [p.tube([(R*math.cos(a)*q, R*math.sin(a)*q, .0) for q in (.7, 0)], .016, 4, 'dark') for a in [2*pi*k/8 for k in range(8)]]; p.lathe([(.12, -.03), (.12, .03), (0, .04)], 0, 0, 0, 'z', 12, 'dark'); [p.lathe([(r*1.08, -.05), (r*1.08, .05)], R*math.cos(a), R*math.sin(a), 0, 'x' if abs(math.sin(a)) > .5 else 'y', 10, 'grey') for a in (0, pi/2, pi, -pi/2)]


# ---- her bridge: the wheelhouse across her, shut in on three sides, its open wings, the forward director on its roof ----------------------------------------------------
N1 = [(2.2, 28.2), (3.35, 28.5), (3.5, 29.6), (3.5, 35.2), (2.95, 36.7), (1.75, 37.75), (1.0, 38.05)]
WG = [(3.3, 28.0), (4.5, 28.2), (5.1, 29.0), (5.1, 31.0), (4.5, 31.9), (3.5, 32.1)]
DZ = 34.5
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 28; o = mirror(N1); f = whole(N1); w0, w1 = NB+.98, NB+1.68
    deck_plate(B, o, NB, .1); B.prism(o, NB-.08, w0, 'grey', top=False, bottom=False); IN = [(x-.1, z-(.09 if z > 35 else 0 if z > 30 else -.12)) for x, z in N1]; B.prism(mirror(IN), w0-.06, w0, 'grey', bottom=False); B.prism(mirror(IN), w0-.04, NR-.2, 'black', top=False, bottom=False); B.prism(o, w1, NR-.1, 'grey', top=False); windows(B, whole(IN)[2:-2], (w0+w1)/2, .66, .56, .6, .12)
    RF = [(x*1.035, z+(.12 if z > 35 else 0)) for x, z in N1]; deck_plate(B, mirror(RF), NR, .1); [B.tube([(x*1.003, y, z) for x, z in o], .03, 5, 'grey', closed=True) for y in (NB+.02, w0, w1)]; plated(B, f[1:-1], NB+.04, w0-.04, 1.3); lines_on(B, whole(RF[1:]), NR, every=1.2)
    back = [N1[2], N1[1], N1[0], (-N1[0][0], N1[0][1]), (-N1[1][0], N1[1][1]), (-N1[2][0], N1[2][1])][::-1]; B.wall(back, w0-.05, w1+.05, .05); B.door(0, NB+.12, N1[0][1], 'z-', .7, 1.6); [B.port(q*1.4, NB+1.45, N1[0][1], 'z-', .15) for q in (-1, 1)]
    for q in (-1, 1):                                                                                                                                # the round clear screens in her fore windows
        with B.at(T(q*1.42, (w0+w1)/2, 37.95) @ RY(q*.42)): B.lathe([(.27, 0), (.27, .05), (.22, .07), (.22, .03), (0, .03)], 0, 0, 0, 'z', 20, 'grey')
    joists(B, mirror(N1), NB-.1, 2.6, (29.4, 31.2, 33.0, 34.8), d=.26) if False else None
    for z in (29.4, 31.4, 33.4, 35.4): B.beam((-3.4, NB-.2, z), (3.4, NB-.2, z), .08, .18, 'grey')
    for s in (1, -1):
        w = side(WG, s); B.prism(w, NB-.12, NB-.04, 'grey', top=False); B.prism(w, NB-.05, NB-.04, 'deck', bottom=False); q = side(smooth(WG[:-1]+[(3.6, 32.05)], 3), s); shield(B, q, NB-.12, NB+1.05, every=1.0); plated(B, q, NB-.06, NB+1.0, 1.2); windscreen(B, q if s > 0 else q, NB+1.05) if False else None
        for z in (28.8, 30.0, 31.2): bracket(B, (s*3.72, z), (s*4.95, z), NB-.12, 1.0, .05)
        B.push(T(s*3.5, NB+.0, 30.6) @ RY(s*pi/2)); B.door(0, .02, 0, 'z+', .66, 1.6); B.pop(); [B.push(T(s*3.5, (w0+w1)/2, z) @ RY(s*pi/2)) or B.pop() for z in ()]
        glasses(B, s*4.5, NB-.04, 31.2, s*.9); stand_box(B, s*4.3, NB-.04, 29.0, s*1.4, 1); voicepipes(B, s*3.85, NB-.04, 31.7, s*1.2, 2, .95); lamp60(B, s*4.4, NB-.04, 28.7, s*2.0) if False else None
        B.box(.34, .36, .5, s*5.28, NB+.45, 30.0, .03, 'grey'); B.cube(.03, .24, .34, s*5.46, NB+.45, 30.0, 'glass')                                                       # her sidelights
        glasses(B, s*2.9, NR, 36.0, s*.6); [pillar(B, s*x, NR, NR+.0, z) for x, z in ()]; signal12(B, s*3.1, NR, 30.0, s*1.7, 1.2); flagbag(B, s*2.4, NR, 28.9, .0) if False else None
    pelorus(B, 0, NR, 37.4); voicepipes(B, .6, NR, 37.0, pi, 3, .9); stand_box(B, -.7, NR, 37.1, 0, 1); B.rungs(0, B2+.2, NR-.1, 28.12, 'z-', .38, .33, .12)
    # the forward director: a round house on a broad apron, its long tube of a rangefinder across its after part, hoods and slits round it
    y = NR; B.lathe([(1.75, y-.02), (1.75, y+.2), (2.15, y+.55), (2.2, y+.62), (2.2, y+1.0), (2.12, y+1.0), (2.12, y+.66), (0, y+.66)], 0, 0, DZ, 'y', 52, 'grey'); [B.push(T(0, 0, DZ) @ RY(a)) or B.side([(1.72, y+.1), (2.16, y+.55), (1.72, y+.55)], .04, 0, mat='grey') or B.pop() for a in ()]
    director_(B, 0, y+.66, DZ, 1.55, 2.05, 3.1)


def lamp_stage(out):
    """The stage behind her bridge that her two smaller searchlights stand on, round the trunk of her mast."""
    A = P('Lamp_Stage'); out.append(A); q = smooth([(1.5, 24.9), (3.3, 24.9), (3.75, 25.5), (3.75, 26.9), (3.3, 27.6), (2.3, 28.15)], 3); deck_plate(A, mirror(q), NR, .1); lines_on(A, whole(q)[:len(q)], NR, every=1.0); lines_on(A, whole(q)[len(q):], NR, every=1.0); lines_on(A, [(-1.5, 24.9), (1.5, 24.9)], NR, every=1.0)
    for s in (1, -1): A.lathe([(.6, 0), (.6, .05), (0, .05)], s*2.95, NR, 25.9, 'y', 26, 'grey'); pillar(A, s*3.2, B1, NR-.09, 26.9, .08); pillar(A, s*2.9, B1 if False else HC, NR-.09, 25.1, .08); A.beam((s*.5, NR-.2, 26.2), (s*3.6, NR-.2, 26.2), .08, .2, 'grey'); A.beam((s*.5, NR-.2, 25.2), (s*3.3, NR-.2, 25.2), .08, .2, 'grey'); raft_ring(A, s*3.9, NR+.55, 26.4, s, .5, .15); jbox(A, s*.66, NR+1.0, TZ-.2, s*pi/2)


def director_(p, x, y, z, r, h, half, yaw=0.0, rz=-.5):
    """Her fire control's round house: a plated drum, its roof a little domed, the great tube of its rangefinder through it, slits ahead under brows, a periscope and lids on its head."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r, -.02), (r, h-.1), (r-.06, h-.02), (r*.7, h+.12), (0, h+.2)], ax='y', seg=48, mat='grey'); [p.ring(r+.012, .026, 0, v, 0, 'y', 48, 5, 'grey') for v in (.06, h*.5, h-.1)]
        for k in range(12): a = 2*pi*(k+.5)/12; p.push(RY(a)); p.cube(.13, h-.25, .018, 0, h*.48, r+.004, 'grey'); p.pop()
        for s in (1, -1):
            l = math.sqrt(max(.01, r*r-rz*rz)); p.lathe([(.27, l-.12), (.27, half-.62), (.32, half-.6), (.32, half-.05), (.27, half), (0, half)], 0, h*.62, rz, 'x' if s > 0 else '-x', 22, 'grey'); p.box(.34, .4, .3, s*(half-.32), h*.62, rz+.24, .03, 'grey'); p.cube(.2, .22, .03, s*(half-.32), h*.62, rz+.41, 'glass'); p.lathe([(.4, 0), (.4, .16), (.3, .22)], s*(l-.16), h*.62, rz, 'x' if s > 0 else '-x', 22, 'dark')
            for a in (.32, .85): p.push(RY(s*a)); p.box(.5, .28, .16, 0, h*.72, r+.02, .03, 'grey'); p.cube(.36, .12, .03, 0, h*.72, r+.115, 'black'); p.cube(.6, .04, .22, 0, h*.72+.17, r+.08, 'grey'); p.pop()
            p.push(RY(s*1.75+0)); p.port(0, h*.35, r, 'z+', .13); p.pop()
        p.box(.62, .5, .42, 0, h*.4, r+.08, .05, 'grey'); p.cube(.42, .24, .03, 0, h*.42, r+.305, 'glass'); p.push(RY(pi)); p.door(0, .06, r, 'z+', .56, min(1.4, h-.45)); p.pop()
        p.lathe([(.18, h+.1), (.18, h+.3), (.12, h+.36), (.12, h+.8), (.2, h+.84), (.2, h+1.02), (0, h+1.06)], .35, 0, .3, 'y', 14, 'dark'); p.box(.56, .08, .56, -.45, h+.14, -.2, .02, 'grey'); p.handwheel(.1, -.45, h+.22, -.2, ax='y', mat='dark', knob=False)


# ---- her fire control mast: a trunk and four legs, the lookouts' stage, the control position, the main director over it ------------------------------------------------------
TZ = 27.4; YA, YB, YT = 17.2, 20.0, 23.6
LG = [((2.9, HC, 21.8), (1.0, YB+.2, 25.8))]
SA = smooth([(1.3, 25.2), (2.6, 25.8), (3.0, 27.0), (3.0, 30.2), (2.3, 31.6), (1.2, 32.1)], 3)
CB = [(1.6, 25.3), (2.6, 25.55), (3.0, 26.3), (3.0, 28.5), (2.5, 29.3), (1.0, 29.6)]
def fire_control(out):
    B = P('Fire_Control'); out.append(B); B.crease = 28; rng = random.Random(3)
    B.lathe([(.62, B2-.02), (.62, YA-.1), (.55, YA), (.55, YB)], 0, 0, TZ, 'y', 30, 'grey'); [B.ring(.635, .024, 0, y, TZ, 'y', 30, 5, 'grey') for y in (11.6, 13.4, 15.2, 16.8)]; B.rungs(0, B2+.3, YA-.15, TZ-.64, 'z-', .38, .33, .12); [B.tube([(.72*math.sin(a), B2, TZ+.72*math.cos(a)), (.72*math.sin(a), YA-.1, TZ+.72*math.cos(a))], .05, 6, 'grey') for a in (2.3, -2.3, 1.7)]
    for s in (1, -1):
        a, b = (Vector((s*q[0], q[1], q[2])) for q in LG[0]); B.tube([a, b], .36, 22, 'grey'); B.lathe([(.68, -.05), (.68, .08), (.44, .3)], *a, 'y', 22, 'grey'); u = b-a; [B.lathe([(.39, -.08), (.41, -.06), (.41, .06), (.39, .08)], *(a+u*t), 'y', 22, 'grey') for t in (.32, .66)]
        n = 20
        for k in range(1, n): q = a+u*(k/n); B.tube([(q.x-.16, q.y, q.z-.3), (q.x-.16, q.y, q.z-.5), (q.x+.16, q.y, q.z-.5), (q.x+.16, q.y, q.z-.3)], .014, 4, 'rail')
        for v in (.36, .62): q = a+u*v; B.rod(tuple(q), (0, q.y+.1, TZ), .07, 8, 'grey')
        # the two fore struts, from the lookouts' stage up to the control position's face
        a, b = Vector((s*1.2, YA+.0, 31.35)), Vector((s*.75, YB+1.9, 29.5)); B.tube([a, b], .24, 16, 'grey'); B.lathe([(.4, 0), (.4, .08), (.28, .2)], *a, 'y', 18, 'grey')
        a, b = Vector((s*1.9, NR, 30.6)), Vector((s*1.35, YA-.05, 30.9)); B.tube([a, b], .2, 14, 'grey'); B.lathe([(.36, 0), (.36, .08), (.24, .18)], *a, 'y', 16, 'grey')
    # the lookouts' stage: a screened deck round the trunk, a cabin with windows forward in the middle of it
    f = whole(SA); deck_plate(B, mirror(SA), YA, .1); shield(B, f, YA-.1, YA+1.12, every=1.0); plated(B, f, YA-.06, YA+1.06, 1.25); lines_on(B, [(-1.3, 25.2), (1.3, 25.2)], YA, every=1.0); [B.beam((-2.9, YA-.18, z), (2.9, YA-.18, z), .08, .16, 'grey') for z in (26.2, 27.4, 28.8, 30.2)]
    for s in (1, -1): [B.rod((s*.5, YA-1.3, TZ+q*.3), (s*2.6, YA-.2, TZ+q*1.4), .05, 6, 'grey') for q in (-1, 1)]; glasses(B, s*2.5, YA, 30.4, s*.8); glasses(B, s*2.5, YA, 26.6, s*2.2); voicepipes(B, s*2.6, YA, 28.4, -s*pi/2, 2, .9); lookout(B, s*2.2, YA, 28.0+.6, s*1.5) if False else None
    C = [(1.0, 28.4), (1.25, 28.7), (1.25, 29.9), (.95, 30.3)]; o = mirror(C); y1 = YB-.05-.75; B.prism(o, YA, YA+1.12, 'grey', top=False, bottom=False); IN = [(x-.06, z-(.06 if z > 30 else -.06)) for x, z in C]; B.prism(mirror(IN), YA+1.1, y1-.15, 'black', top=False, bottom=False); windows(B, whole(C)[1:-1], (YA+1.12+y1-.14)/2, .6, .5, .56, .1); deck_plate(B, mirror([(x*1.06, z+.04) for x, z in C]), y1, .12); B.wall([(-1.25, 28.7), (-1.0, 28.4), (1.0, 28.4), (1.25, 28.7)], YA+1.0, y1-.1, .05)
    # the control position: a broad box with chamfered corners, a round-cornered wing out either side of its upper half
    o = mirror(CB); B.prism(o, YB, YT-.08, 'grey', top=False); deck_plate(B, mirror([(x*1.02, z) for x, z in CB]), YT, .1); [B.tube([(x*1.003, y, z) for x, z in o], .03, 5, 'grey', closed=True) for y in (YB+.03, YB+1.25)]; f = whole(CB)
    for i, (a, b) in enumerate(zip(CB, CB[1:])): l = math.dist(a, b); wall_gear(B, a, b, YB+.1, YB+1.25, [], rng) if l > 1.2 else None; ports(B, a, b, YB+.75, (.3, .7) if l > 1.4 else (.5,), .14)
    for q in (-1, 1): B.port(q*.55, YB+2.6, 29.6, 'z+', .14); B.box(.62, .34, .12, q*1.05*.0+q*.0, YB+2.6, 29.62, .03, 'grey') if q > 0 else None
    B.cube(.46, .18, .03, 0, YB+2.6, 29.7, 'black'); B.door(0, YB+.12, 25.3, 'z-', .66, 1.55); B.box(1.4, .08, .9, 0, YB+.02, 24.9, .02, 'grey'); lines_on(B, [(-.7, 25.2), (-.7, 24.5), (.7, 24.5), (.7, 25.2)], YB+.06, h=.95, wires=3, every=.8)
    for s in (1, -1):
        W = smooth([(2.7, 25.9), (3.6, 26.0), (3.95, 26.6), (3.95, 28.0), (3.5, 28.9), (2.6, 29.2)], 3); q = side(W, s); y0 = YB+1.35; B.prism(q, y0, YT+.0-.02, 'grey', top=False); B.prism(q, YT-.02, YT, 'deck', bottom=False); [B.tube([(x, y, z) for x, z in q], .03, 5, 'grey') for y in (y0+.02, YT-1.05, YT)]
        for z in (26.6, 28.0): B.push(T(s*3.95, YT-.62, z) @ RY(s*pi/2)); B.box(.62, .34, .1, 0, 0, .02, .03, 'grey'); B.cube(.46, .18, .03, 0, 0, .075, 'black'); B.cube(.72, .04, .18, 0, .2, .07, 'grey'); B.pop()
        B.push(T(s*3.2, YT-.6, 29.02) @ RY(s*.55)); B.lathe([(.24, 0), (.24, .22), (.3, .26), (.3, .4), (.22, .44), (0, .44)], 0, 0, 0, 'z', 18, 'grey'); B.cube(.3, .1, .03, 0, .05, .45, 'black'); B.pop()                                             # the sights at her corners
        for z in (26.4, 27.4, 28.3): bracket(B, (s*3.0, z), (s*3.85, z), y0, .8, .05)
        lines_on(B, side([(1.5, 25.4), (3.5, 26.05), (3.88, 26.6), (3.88, 28.0), (3.45, 28.8), (1.0, 29.5)], s), YT, every=1.0); B.lathe([(.3, 0), (.3, .06), (.12, .12), (.12, .95), (.26, 1.02), (.3, 1.3), (.2, 1.55), (0, 1.6)], s*3.0, YT, 28.1, 'y', 16, 'dark')                                      # the lookouts' sights under their hoods
        # her signal yard out from under the wing
        a, b = (s*2.9, 21.35, 27.5), (s*7.5, 21.75, 26.9); n = 7; B.tube([a, b], .07, 8, 'grey'); B.tube([(s*2.95, 20.85, 27.4), (s*5.6, 21.5, 27.1)], .04, 6, 'grey'); [B.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], lerp(a[0], b[0], t), lerp(a[1], b[1], t)-.06, lerp(a[2], b[2], t), 'y', 8, 'dark') for t in (.35, .5, .65, .8, .96)]
        for x, z, a in ((3.96, 27.3, pi/2),): B.push(T(s*x, y0+.42, z) @ RY(s*a)); [B.lathe([(.022, 0), (.018, .02), (0, .024)], q*.85, v_, 0, 'z', 5, 'grey') for q in (-1, 1) for v_ in (-.25, 0, .25, .5, .75)]; B.pop()
        B.tube([(s*3.0, YB+.12, 27.0), (s*3.12, YB+.2, 27.0), (s*3.12, y0-.06, 27.0)], .05, 6, 'grey'); B.tube([(s*3.05, YB+.95, 26.4), (s*3.05, YB+.95, 28.4)], .025, 5, 'grey'); jbox(B, s*3.01, YB+.62, 28.05, s*pi/2, .26, .34, .3)
        for x in (.0,): B.push(T(s*1.75, YB+1.05, 29.45) @ RY(s*.2)); B.box(.5, .62, .08, 0, 0, .02, .03, 'grey'); [B.cube(.4, .03, .05, 0, -.2+.1*k, .07, 'dark') for k in range(5)]; B.pop()
        B.push(T(s*1.95, YB+2.45, 29.38) @ RY(s*.2)); B.lathe([(.2, 0), (.2, .1), (.26, .14), (.26, .24), (.18, .27), (0, .27)], 0, 0, 0, 'z', 18, 'grey'); B.cube(.26, .09, .03, 0, .02, .28, 'black'); B.pop()
        for x in (.42, 1.2, 1.9): B.tube([(s*x, y, 29.62-.02-(.2*max(0, x-1))) for y in (YB+.05, YT-.12)], .016, 4, 'grey')
        B.tube([(s*.4, YB+.4, 29.66), (s*2.3, YB+.4, 29.36)], .024, 5, 'grey'); lamp_(B, s*1.3, YB+2.0, 29.6, s*.2); hosecoil(B, s*1.7, YB+1.1, 25.28, pi); B.rungs(s*1.15, YB+.2, YT-.05, 25.3, 'z-', .34, .33, .12) if s > 0 else B.port(-1.15, YB+2.5, 25.3, 'z-', .14)
        phone(B, s*.62, YB+1.3, 25.27, pi) if s > 0 else valve(B, -.65, YB+1.2, 25.27, pi)
        B.box(.6, .1, .6, s*1.9, YT+.05, 28.6, .03, 'grey'); B.handwheel(.11, s*1.9, YT+.14, 28.6, ax='y', mat='dark', knob=False); B.locker(s*1.7, YT, 25.75, .7, .45, .42, pi, 'grey'); voicepipes(B, s*2.4, YT, 28.7, s*.5, 2, .9)
    for k in range(4): z = 25.9+.9*k; B.beam((-2.7, YB-.06, z), (2.7, YB-.06, z), .07, .12, 'grey')
    # the main director on its cone
    B.lathe([(1.3, YT-.02), (1.3, YT+.12), (1.02, YT+.3), (.98, 25.2), (1.15, 25.6), (2.1, 26.35), (2.16, 26.45), (2.16, 26.95), (2.08, 26.95), (2.08, 26.5), (0, 26.5)], 0, 0, TZ, 'y', 48, 'grey'); [B.push(T(0, 0, TZ) @ RY(2*pi*k/8+.2)) or B.side([(.98, 25.1), (2.06, 26.3), (.98, 26.3)], .04, 0, mat='grey') or B.pop() for k in ()]
    for k in range(8): B.push(T(0, 0, TZ) @ RY(2*pi*k/8+.2)); B.side([(1.0, 25.0), (2.04, 26.3), (1.3, 25.72)], .04, 0, mat='grey'); B.pop()
    B.box(.9, 1.2, .5, 0, YT+.72, TZ+1.05, .06, 'grey'); B.cube(.46, .5, .03, 0, YT+.95, TZ+1.32, 'black'); B.rungs(0, YT+.2, 26.3, TZ-1.05, 'z-', .36, .33, .16); director_(B, 0, 26.5, TZ, 1.45, 1.95, 2.55)
    whip9(B, -.9, 28.5, TZ-.7, 3.6); [B.rod((s*2.9, YT+1.0, 25.9), (s*3.0, YT+1.9, 27.3), .02, 4, 'rail') for s in (1, -1)]


# ---- her funnels --------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); N = 56
    for zc, a, b, yb, yr, yt in ((FF, 2.2, 3.9, 11.1, 16.0, 17.35), (AF, 1.8, 2.65, 9.0, 15.5, 17.0)):
        ring = lambda y, k=1.0, e=0.0: [(x*k+e*x/a, y, zc+q*k+e*q/b) for x, q in oval(a, b, N, .3)]; big = zc > 0
        if big:                                                                                                                                                       # the great casing her uptakes come up in: a low plumb skirt, straight slopes in to her funnel
            f0 = [(x*3.42/a, HC-.02, zc+.1+q*7.05/b) for x, q in oval(a, b, N, .62)]; f1 = [(x, HC+.75, z) for x, _, z in f0]; A.loft([f0, f1, ring(yb-.25, 1.08), ring(yb, 1.0)], 'grey', caps=False); A.tube([(x*1.004, HC+.05, z) for x, _, z in f0], .04, 5, 'grey', closed=True); A.tube(f1, .035, 5, 'grey', closed=True); A.tube(ring(yb-.25, 1.085), .035, 5, 'grey', closed=True)
            for i in range(0, N, 4): A.tube([f1[i], ring(yb-.25, 1.082)[i]], .022, 4, 'grey')
            for s in (1, -1):
                for z in (11.6, 20.0): raft_ring(A, s*(3.05 if z > 15 else 3.1), 9.6, z, s, .74, .24)
                for z in (14.6, 17.0): t = .45; x = lerp(3.42, 2.38, t); A.push(T(s*x, lerp(HC+.75, yb-.25, t), z) @ RY(s*pi/2) @ RX(-.42)); A.box(1.2, .8, .1, 0, 0, .0, .03, 'grey'); [A.cube(1.0, .04, .07, 0, -.3+.12*k, .06, 'dark') for k in range(6)]; A.pop()
        else: A.loft([ring(HC-.02, 1.1), ring(HC+.7, 1.1), ring(yb, 1.0)], 'grey', caps=False); A.tube(ring(HC+.7, 1.105), .032, 5, 'grey', closed=True); A.tube(ring(HC+.05, 1.11), .035, 5, 'grey', closed=True)
        lv = [lerp(yb, yr, i/5) for i in range(6)]; A.loft([ring(y) for y in lv], 'grey', caps=False); [A.tube(ring(y, 1, .006), .026, 5, 'grey', closed=True) for y in lv[1:-1]]; [A.tube([ring(y, 1, .006)[i] for y in (lv[0], yr-.2)], .018, 4, 'grey') for i in range(0, N, 4)]
        # the collar, the black cap a step in from it, its sloped lid of plate open over the uptakes, the cage of bars
        A.loft([ring(yr-.2), ring(yr-.06, 1, .12), ring(yr+.06, 1, .12), ring(yr+.08, .92)], 'grey', caps=False); A.tube(ring(yr, 1, .13), .04, 6, 'grey', closed=True); h = yt-yr; A.loft([ring(yr+.06, .955), ring(yr+h*.62, .955), ring(yr+h*.8, .99), ring(yr+h*.84, .99), ring(yr+h*.84, .9), ring(yr+h*.3, .88)], 'black', caps=False); A.tube(ring(yr+h*.82, .995), .035, 5, 'black', closed=True)
        A.prism([(x, z) for x, _, z in ring(0, .885)], yr+h*.28, yr+h*.3, 'black', bottom=False); c = (0, yt, zc)
        for i in range(0, N, 4): p = ring(yr+h*.84, .95)[i]; A.tube([p, (p[0]*.55, yr+h*.97, zc+(p[2]-zc)*.55), c], .032, 5, 'black')
        for k in (.32, .64): A.tube([(p[0]*k*1.02, yr+h*lerp(1.0, .9, k), zc+(p[2]-zc)*k*1.02) for p in ring(0, .95)], .026, 5, 'black', closed=True)
        at = lambda i, y, e: ring(y, 1, e)[i % N]
        for i, r_, y1 in ((12, .13, yr+.8), (16, .13, yr+.8), (9, .09, yr-1.2), (19, .09, yr-1.2), (40, .15, yr+.7), (44, .15, yr+.7), (37, .1, yr-.7), (47, .1, yr-.7)) if big else ((13, .13, yr+.8), (15, .1, yr-.9), (41, .14, yr+.7), (44, .1, yr-.8)):                       # steam pipes up her fore and after faces
            y0 = lv[0]+.02 if big else yb+.1; pts = [at(i, y, r_+.04) for y in (y0, lerp(y0, yr, .4), lerp(y0, yr, .75), min(y1, yr-.3))]
            if y1 > yr: pts += [at(i, yr-.1, r_+.2), at(i, y1, r_+.2)]
            A.tube(pts, r_, 10, 'grey'); [A.box(r_*2+.08, .05, r_*2+.1, *at(i, lerp(y0, yr, t), r_*.7), .01, 'grey') for t in (.2, .5, .8)]; A.ring(r_+.01, .02, *pts[-1], 'y', 10, 4, 'black')
        for s, i in ((1, 0), (-1, 28)):
            for k in range(int((yr-.3-lv[0])/.36)): y = lv[0]+.3+.36*k; p, m = at(i, y, 0), at(i, y, .12); A.tube([(p[0], y, p[2]-.19), (m[0], y, m[2]-.19), (m[0], y, m[2]+.19), (p[0], y, p[2]+.19)], .015, 4, 'rail')
        # the siren's stage on her fore face, its rail
        if big:
            v = 13.6; o = [(1.2, zc+b*.93), (1.1, zc+b+.9), (.7, zc+b+1.1)]; deck_plate(A, mirror(o), v, .06); lines_on(A, whole(o), v, h=.85, wires=2, every=.7); [A.rod((s*.8, v-.05, zc+b+.8), (s*.7, v-.95, zc+b*.99), .04, 5, 'grey') for s in (1, -1)]
            for s in (1, -1): A.lathe([(.06, 0), (.07, .5), (.11, .6), (.11, .9), (.24, 1.05), (.24, 1.12), (.14, 1.2), (0, 1.24)], s*.45, v, zc+b+.55, 'y', 14, 'brass')


# ---- her mainmast: the pole, two after legs, the searchlights' bridge across it, the light guns' stages, the long boom ---------------------------------------------------------------
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); z = MZ; J = 24.2; M_.lathe([(.8, HC-.05), (.8, HC+.1), (.6, HC+.35), (.55, 14), (.46, J-.2), (.46, J)], 0, 0, z, 'y', 30, 'grey'); [M_.ring(.58-.012*k, .028, 0, 9.4+2.1*k, z, 'y', 28, 5, 'grey') for k in range(7)]; M_.rungs(0, HC+.4, J-.2, z+.54, 'z+', .36, .33, .14)
    at = lambda s, t: Vector((s*lerp(2.9, .32, t), lerp(HC, 22.6, t), lerp(-18.0, z-.35, t)))
    for s in (1, -1): M_.tube([at(s, -.002), at(s, 1)], .3, 20, 'grey'); M_.lathe([(.58, -.02), (.58, .1), (.38, .32)], *at(s, 0), 'y', 20, 'grey'); [M_.lathe([(.32, -.08), (.345, -.06), (.345, .06), (.32, .08)], *at(s, t), 'y', 18, 'grey') for t in (.25, .72)]; M_.rod(at(s, .62), (0, at(s, .62).y, z), .06, 7, 'grey')
    # the searchlights' bridge: broad wings with round ends, screened, its girders and the struts under it
    v = 14.75; hw = 6.7; o = smooth([(1.7, -17.6), (3.6, -17.7), (5.4, -17.75), (6.5, -17.0), (6.75, -15.9), (6.5, -14.7), (5.5, -13.95), (3.2, -13.7), (1.2, -12.0), (.6, -11.7)], 3); f = whole(o); deck_plate(M_, mirror(o), v, .1); shield(M_, f, v-.72, v+.42, every=1.05); plated(M_, f, v-.68, v+.36, 1.3); lines_on(M_, f, v+.38, h=.6, wires=2, every=1.2); lines_on(M_, [(-1.7, -17.6), (1.7, -17.6)], v, every=1.1); [M_.tube([(x, v-.72, z_) for x, z_ in f], .035, 5, 'grey')]
    for s in (1, -1):
        for z_ in (-16.9, -14.6): M_.beam((s*.4, v-.4, z_), (s*6.3, v-.3, z_), .1, .5, 'grey'); M_.rod((s*.45, 11.4, MZ-.1), (s*4.9, v-.62, z_), .075, 8, 'grey')
        M_.lathe([(.85, 0), (.85, .05), (0, .05)], s*5.35, v, -15.9, 'y', 30, 'grey'); glasses(M_, s*3.9, v, -14.6, s*1.2); stand_box(M_, s*3.5, v, -16.9, s*2.4, 0); jbox(M_, s*.62, v+1.0, z, s*pi/2); M_.locker(s*3.0, v, -14.4, .8, .55, .45, 0, 'grey')
        # the stage of a 13 mm twin over it, on its column
        x, y, z_, _ = A13[1]; y -= .03; M_.lathe([(.5, v), (.5, v+.08), (.22, v+.2), (.2, y-.5), (.95, y-.1), (1.0, y-.06), (1.0, y), (0, y)], s*x, 0, z_, 'y', 30, 'grey'); fr_ = ring_of(s*x, z_, .97, 0, 2*pi, 22)[:22]; shield(M_, fr_, y-.05, y+.82, closed=True, every=.8); M_.rungs(s*x, v+.1, y+.75, z_-1.02, 'z-', .3, .33, .1); M_.rod((s*x, y-.4, z_), (s*.4, y-.6, z), .05, 6, 'grey')
    # the head of the tripod: the starfish of its yards, the crow's nest, the topmast
    M_.lathe([(.46, 23.6), (.75, 24.0), (1.15, 24.3), (1.2, 24.36), (1.2, 24.42), (0, 24.42)], 0, 0, z, 'y', 36, 'grey'); shield(M_, ring_of(0, z, 1.18, 0, 2*pi, 26)[:26], 24.36, 25.5, closed=True, every=.9); M_.box(.8, .5, .7, 0, 23.0, z+.75, .05, 'dark'); [M_.cyl(.3, .16, q*.3, 23.0, z+1.05, 'x', 18, .02, 'dark') for q in (-1, 1)]
    yard_on(M_, 24.1, z-.1, 5.2, .085); yard_on(M_, 33.6, z-.2, 3.6, .06); yard_on(M_, 38.6, z-.2, 2.2, .05, drops=(.45, .85)); tz = lambda y: z-.2-(y-24)*.012; pole(M_, (0, 24.4, tz(24.4)), (0, 43.6, tz(43.6)), lambda y: lerp(.2, .06, (y-24.4)/19.2)); M_.lathe([(.06, 0), (.16, .08), (.16, .26), (.08, .36), (0, .38)], 0, 43.6, tz(43.6), 'y', 12, 'dark'); M_.lathe([(.2, 0), (.2, .7), (.12, .8), (.12, 1.2), (0, 1.22)], 0, 28.6, tz(28.6), 'y', 14, 'dark')
    for s in (1, -1): [M_.rod((s*.3, 21.8, z), (s*3.2, 24.05, z-.1), .035, 5, 'grey')]; M_.rod((s*.12, 36.0, tz(36)), (s*2.1, 38.6, z-.2), .02, 4, 'rail')
    M_.tube([(0, 26.4, tz(26.4)), (0, 29.6, z-3.6)], .055, 7, 'wood')
    # the boom for her boats: its heel on a bracket low on the mast, laid out ahead over them, topped from the mast's head
    a, b = Vector((0, 10.5, z+.75)), Vector((0, 11.4, z+17.0)); n = 15; w = lambda t: .14+.2*math.sin(pi*min(1, t*1.05))**.6; u = (b-a).normalized(); up = Vector((1, 0, 0)).cross(u)*-1; R_ = [[tuple(a+(b-a)*(i/n)+Vector((p*w(i/n), 0, 0))+up*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [M_.tube([r[k] for r in R_], .042, 6, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .02, 4, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .02, 4, 'grey')
    M_.box(.7, .8, .6, 0, 10.45, z+.55, .05, 'grey'); [M_.lathe([(.26, -.03), (.26, .03), (0, .03)], q*.1, b.y+.05, b.z-.05, 'x', 18, 'dark') for q in (-1, 1)]; [M_.rod((q*.24, 22.4, z+.95), (q*.1, b.y+.18, b.z), .017, 4, 'rail') for q in (-1, 1)]; [M_.rod((q*.07, b.y, b.z), (q*.07, b.y-1.6, b.z), .013, 4, 'rail') for q in (-1, 1)]; M_.lathe([(0, 0), (.12, -.05), (.17, -.26), (.12, -.46), (.04, -.52), (.04, -.68), (0, -.68)], 0, b.y-1.55, b.z, 'y', 14, 'dark')


# ---- abaft her after funnel: the after conning post, its rangefinder's stand ----------------------------------------------------------------------------------------------------------
AO = [(1.3, -40.9), (1.9, -40.2), (1.9, -36.4), (1.2, -35.7)]
def after_post(out):
    A = P('After_Post'); out.append(A); rng = random.Random(17); storey(A, AO, HC, 10.2, {1: (.3, .75)}, 9.4, rng, 1.5, .12); q = whole(AO); shield(A, q+[q[0]] if False else q, 10.1, 11.15, every=1.0); lines_on(A, [(-1.3, -40.9), (1.3, -40.9)], 10.2, every=1.0); rangefinder_(A, 0, 10.2, -37.2, pi); glasses(A, 1.3, 10.2, -39.6, 2.4); glasses(A, -1.3, 10.2, -39.6, -2.4); stand_box(A, .5, 10.2, -40.3, pi, 1); voicepipes(A, -.6, 10.2, -40.2, 0, 3, .95); A.rungs(0, HC+.2, 11.0, -40.95, 'z-', .36, .33, .1)
    # the after director on a mast of four posts, braced: a tub, the round house of it
    z = -33.3; y = 12.0; c = [(sx*lerp(1.0, .72, 1), z+sz*.72) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; f = [(sx*1.05, z+sz*1.05) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; lv = [HC, 9.2, 10.6, y-.2]; pt = lambda k, v: (lerp(f[k][0], c[k][0], (v-HC)/(y-.2-HC)), v, lerp(f[k][1], c[k][1], (v-HC)/(y-.2-HC)))
    for k in range(4):
        A.tube([pt(k, HC-.02), pt(k, y-.15)], .08, 8, 'grey'); A.lathe([(.2, 0), (.2, .05), (0, .05)], *pt(k, HC), 'y', 12, 'grey')
        for v0, v1 in zip(lv, lv[1:]): A.rod(pt(k, v0), pt((k+1) % 4, v1), .032, 5, 'grey'); A.rod(pt((k+1) % 4, v0), pt(k, v1), .032, 5, 'grey'); A.rod(pt(k, v1), pt((k+1) % 4, v1), .045, 6, 'grey')
    A.lathe([(.8, y-.35), (1.75, y-.1), (1.8, y-.04), (1.8, y), (0, y)], 0, 0, z, 'y', 40, 'grey'); shield(A, ring_of(0, z, 1.77, 0, 2*pi, 30)[:30], y-.05, y+.95, closed=True, every=1.0); A.rungs(0, HC+.2, y+.9, z-1.83, 'z-', .36, .33, .1); director_(A, 0, y, z, 1.05, 1.75, 2.1, pi, -.3)


def rangefinder_(p, x, y, z, yaw=0.0): rf15(p, x, y, z, yaw, 2.6)


# ---- her boats and the gear along her decks ---------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*2.15, HC, -3.6, 9.0, .5); seabee(A, s*2.15, HC+.45, -3.6, 9.6, 2.4, 1.45) if s > 0 else us.launch(A, s*2.15, HC+.45, -3.6, 9.4, 2.4, 1.4, cover=True)
        cradle(A, s*2.2, HC, 4.6, 5.6, .4) if s < 0 else None; A.whaleboat(s*2.2, HC+.36, 4.4, 6.2, 1.8, .85, 0.0, True) if s < 0 else None
        K_.davit_boat(A, s, fr(-36.6), True, 7.4, -.5); K_.davit_boat(A, s, fr(31.6), s > 0, 6.4, -.5)
        x, z = 6.4, -12.8; raft_flat(A, s*x, U(x, z)+.2, z, 1.4, 2.6, .16); raft_flat(A, s*6.6, U(6.6, 1.5)+.2, 1.4, 1.4, 2.6, .16)


def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((6.0, 35.2, .34, .8), (7.6, 26.8, .34, .8), (5.6, 17.0, .36, .85), (8.6, 16.0, .32, .75), (5.4, 6.0, .34, .8), (9.0, 4.4, .32, .75), (5.6, -6.6, .36, .85), (9.0, -11.4, .32, .75), (5.5, -23.6, .34, .8), (8.8, -25.4, .32, .75), (5.4, -34.2, .34, .8), (5.0, -46.0, .34, .8), (7.4, -48.0, .32, .75)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((7.2, 28.6 if False else 13.6, .85, 1.2), (6.6, -9.4, .9, 1.3), (6.4, -40.6, .9, 1.3), (6.0, -50.6, .85, 1.2)): hatch(A, s*x, U(x, z), z, w, l)
        for x, z in ((8.6, 6.8), (9.2, -5.0), (8.6, -44.2), (8.4, 28.6)): hosereel(A, s*x, U(x, z), z, s*pi/2, .4, .62)
        for z in (15.2, 18.4, -14.6, -32.4): x = 4.8 if z < 9 else 4.15; A.box(.7, 1.1, 1.4, s*x, U(x, z)+.56, z, .04, 'grey'); A.cube(.03, .8, 1.1, s*(x+.365), U(x, z)+.58, z, 'dark') if z in (15.2, -14.6) else None
        cowl(A, s*5.2, U(5.2, 12.4), 12.6, 0, .3, 1.7); cowl(A, s*5.0, U(5, -41), -42.6, pi, .3, 1.7); cable_drum(A, s*7.6, U(7.6, -28), -34.0+.0, 0, .55, .9) if False else None
        raft_flat(A, s*6.4, U(6.4, -45.6)+.2, -44.4, 1.4, 2.6, .16) if False else None; K_.lines(A, fr(23.4), fr(13.4), 1.7) if s > 0 else None
    K_.lines(A, fr(7.8), fr(-16.4), 1.7); K_.lines(A, fr(-22.0), fr(-33.0), 1.7); K_.lines(A, fr(-40.8), fr(-96.4), 1.75); K_.gear(A, tuple(fr(z) for z in (18.0, 2.0, -13.4, -45.0, -60.0, -74.0, -88.0)), tuple(fr(z) for z in (14.6, -26.0, -52.0, -67.4, -82.0)), (), nets=(), rafts=())


def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((3.4, -62.8, .36, .85), (5.6, -65.6, .32, .75), (2.6, -70.4, .34, .8), (4.8, -74.8, .32, .75), (2.4, -79.6, .36, .85), (3.6, -84.6, .32, .75), (1.8, -89.6, .3, .7)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((4.4, -69.0, .9, 1.3), (3.4, -77.4, .85, 1.2)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*6.0, U(6, -71.6), -71.6, s*pi/2, .4, .62); raft_flat(A, s*5.7, U(5.7, -61)+.2, -61.0, 1.5, 2.8, .16); cable_drum(A, s*2.9, U(2.9, -87.0), -87.0, 0, .55, .9)
        A.lathe([(.8*k, y*.8) for k, y in ((1.0, -.02), (1.0, .08), (.8, .3), (.55, .5), (.52, .9), (.7, 1.25), (.74, 1.55), (.66, 1.62), (0, 1.65))], s*1.5, U(1.5, -83.0), -83.0, 'y', 28, 'grey')
        for x, z, y0 in ((1.2, -92.4, 0),): A.box(.66, .42, 2.6, s*x, U(x, z)+.28, z, .03, 'grey') if False else None
    for z, w, l in ((-64.8, 1.1, 1.5), (-73.2, 1.2, 1.7), (-81.0, 1.1, 1.5), (-90.8, .9, 1.2)): hatch(A, 0, U(0, z), z, w, l)
    v = U(0, -67.6); A.box(1.5, .7, 2.1, 0, v+.34, -68.2, .06, 'grey'); [A.box(1.3, .05, .5, 0, v+.72, -68.2+q*.52, .02, 'glass') for q in (-1, 1)]; A.lathe([(.3, 0), (.3, .06), (.14, .12), (.12, 1.05), (.24, 1.1), (.24, 1.3), (0, 1.36)], 0, U(0, -86.6), -86.6, 'y', 18, 'grey'); A.handwheel(.42, 0, U(0, -86.6)+1.0, -86.9, ax='z', mat='wood', knob=False)
    b = U(0, -96.2); A.tube([(-.22, b, -96.2), (-.22, b+5.2, -97.4)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], -.22, b+5.2, -97.4, 'y', 10, 'brass'); [A.rod((-.22+q*.5, b, -95.4), (-.22, b+2.2, -96.65), .025, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail')
    for s in (1, -1):
        w((s*3.4, 33.6, MZ-.2), (s*2.4, YT+1.0, 26.2)); w((s*2.0, 38.6, MZ-.2), (s*1.0, 28.6, TZ-.6)); w((s*4.9, 24.1, MZ-.1), (s*3.9, HC, -26.0)); w((s*3.4, 33.6, MZ-.2), (s*2.1, 24.4, MZ-.1)); w((s*.1, 37.0, MZ-.35), (s*4.1, HC, -24.6)); w((s*.1, 37.0, MZ-.35), (s*4.1, HC, -1.0)); w((s*3.0, 33.6, MZ-.2), (s*1.6, 14.6, -33.3)); w((s*7.2, 21.75, 26.9), (s*4.4, NB+.9, 28.4)); w((s*6.2, 21.65, 27.1), (s*4.0, NB+.9, 28.3))
    w((0, 42.6, MZ-.4), (0, 29.0, TZ))


PARTS = (underwater, on_side, stripes, forecastle, barbettes, gun_seats, house_, bridge_base, bridge, lamp_stage, fire_control, funnels, mainmast, after_post, boats, deck_gear, quarterdeck, rigging)
