"""Steel Currents: Naval Battles. The battleship Roma as she joined the fleet in June 1942: nine
381 mm in three triples, twelve 152 mm in four, twelve 90 mm in single stabilised houses, a round
tower stepped like a chessman's, two funnels with slanted caps, and a deck cut down aft for her
catapult.

What stands where along her and across her is off the US Navy's recognition plate of her class of
February 1943 (ONI 202, a side and a plan to one scale), and its heights are checked against a
photograph of her own side of 1942 with the lens worked out from the plate; what she looks like
close to is off photographs of her and her sisters at La Spezia, at sea and from their decks. What
neither shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline. The
girder of her catapult and her big searchlights are the game's own (seaplaneFits.js,
shared/lampSeats.js)."""
from regia import *
import regia as rg
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from roma_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z)                                                        # the edge of her weather deck
def U(x, z): return MD(x, z)
HC, FA, FB = 10.0, 12.4, 13.3                                                       # the roof of her long house; the floors of her two gun platforms, amidships and round her tower
AH, BH = 1.1, 1.12                                                                  # their screens
TT = [(52.2, 8.6), (30.8, 12.9), (-60.2, 10.9)]
KINDS = rg.KINDS
S15 = [(10.8, 8.35, 20.6, 0), (10.0, 7.85, -51.2, pi)]
S15T = 2.78                                                                          # the stands on their roofs
H90 = [(10.5, -21.3), (11.5, -14.4), (12.1, -7.5), (12.7, -.95), (11.7, 4.95), (10.8, 10.5)]
HY = 9.2
A37 = [(8.4, -3.2, 1.5), (8.35, 1.3, 1.45)]                                            # her 37 mm twins on the midships platform
F37 = [(7.0, 90.0, .8), (3.2, 106.6, .3)]                                              # and the singles on her forecastle
A20 = [(6.2, -13.2, FA, 2.0), (6.5, 4.4, FA, 1.0), (7.0, 9.4, FB, 1.5), (4.9, -40.6, HC, 1.9), (7.4, -73.6, None, 2.2)]
SEATS = [('t381f', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t381t', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t381t', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
ON = {}
for i, (z, v) in ((1, TT[1]), (2, TT[2])):
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof37_{i+1}{s}'; SEATS.append(('aa37i', nm, sg*2.45, v+4.18, z-9.1 if i == 1 else z+9.1, sg*(1.2 if i == 1 else 1.9))); ON[nm] = f'No.{i+1}'
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S15):
        n = 2*i+(1 if sg > 0 else 2); SEATS.append(('t152i', f'Second_{n}', sg*x, v, z, a)); nm = f'Roof20_{n}'; SEATS.append(('aa20i', nm, sg*x, v+S15T+.03, z, sg*(1.2 if i == 0 else 1.9)))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90', f'Ninety_{s}{i+1}', sg*x, HY, z, sg*pi/2))
    for i, (x, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, FA+.03, z, sg*a))
    for i, (x, z, a) in enumerate(F37): SEATS.append(('aa37is', f'Single37_{s}{i+1}', sg*x, U(x, z)+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(A20): SEATS.append(('aa20i', f'Twin20_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))

SHEET = {'main': ['t381f', 't381t'], 'sec': ['t152i'], 'on': ON, 'aa': [
    ('h90', '90 mm/50 Ansaldo 1939', 90, 2.6, 7000, 'dp', (-.052, 1.309), ['Twelve 90 mm/50 in single stabilised houses, six a side in a curved row along her deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Eight 37 mm/54 Breda twins: a pair in the stand on No.2\'s roof, a pair on No.3\'s, and two a side', 'on her midships platform.']),
    ('aa37is', '37 mm/54 Breda', 37, .4, 3500, 'aa1', (-.087, 1.571), ['Four single 37 mm/54 on her forecastle.']),
    ('aa20i', '20 mm/65 Breda twin', 20, .12, 1800, 'aa20', (-.175, 1.571), ['Fourteen 20 mm/65 Breda twins: one on the roof of each 152 mm, the rest on her platforms, her', 'after house and her quarterdeck.'])]}
FIT = dict(seed=43, dense=1.3, bridges=('Tower_Foot', 'Bridge', 'Tower', 'After_Tower'))
VIEWS = {'ear': ((9, 41, 22), (3.5, 31, 11.5), 24), 'back': ((-14, 27, -12), (0, 19, 9), 30), 'brk': ((22, 14, -104), (4, 5, -68), 34), 'bow': ((-86, 34, 196), (0, 9, 36), 32), 'quarter': ((92, 40, -200), (0, 7, -40), 32), 'port': ((330, 20, 0), (0, 14, 0), 43), 'stbd': ((-330, 20, 0), (0, 14, 0), 43), 'top': ((0, 340, 0), (0, 0, .01), 42),
         'bridge': ((-32, 24, 44), (0, 20, 10), 40), 'bridgeaft': ((30, 30, -16), (0, 20, 8), 44), 'tower': ((-20, 34, 34), (0, 28, 11), 36), 'towertop': ((16, 40, 32), (0, 32, 10), 36), 'ahead': ((0, 20, 70), (0, 20, 10), 34), 'fcsl': ((30, 24, 134), (0, 7, 84), 42), 'side': ((44, 22, 32), (6, 10, 2), 46),
         'waist': ((46, 30, -36), (3, 12, -10), 42), 'funnel': ((30, 34, -34), (0, 18, -10), 44), 'after': ((-30, 28, -58), (0, 14, -30), 42), 'boats': ((26, 26, -62), (0, 11, -40), 42), 'aircraft': ((36, 28, -140), (0, 5, -96), 44), 'stern': ((-34, 12, -152), (0, 3, -112), 38), 'under': ((-46, -18, -146), (0, -5, -94), 34), 'anchors': ((-34, 10, 146), (-3, 5, 104), 26), 'belt': ((-60, 6, 90), (-14, 2, 46), 26)}

LAMPS = [('sl_eu120', sg*x, y, z, sg) for x, y, z in ((2.1, 24.0, 6.3), (2.15, 18.2, -15.0), (2.2, 18.7, -29.0)) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck', 16); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t381f': 28, 't381t': 28, 't152i': 28, 'h90': 34})


def solid(p, sg, o, y0, y1, mat='grey', top='deck'): p.prism(side(o, sg), y0, y1, mat, top=False, bottom=False); p.prism(side(o, sg), y1, y1+.001, top, bottom=False)


def round_(p, x, z, prof, n=48, mat='grey', beads=()): p.lathe(prof, x, 0, z, 'y', n, mat); [p.ring(r+.012, .026, x, y, z, 'y', n, 5, 'grey') for r, y in beads]


# ---- below her waterline ---------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.6, -50.0, -6.6, 8.6, -75.2, -6.7, ((-73.0, 5.8, 9.4),), 8.0), q(3.0, -68.0, -7.6, 3.7, -96.0, -6.9, ((-93.8, .9, 4.2),), 9.0)])
    rudder(K, [(-9.3, -104.6), (-7.0, -103.8), (-5.0, -103.6), (-1.6, -103.9)], [(-9.2, -110.6), (-6.0, -111.6), (-1.6, -111.2)], 1.05); K.lathe([(.55, -3.4), (.55, -1.2)], 0, 0, -106.0, 'y', 22, 'hull')                             # her main rudder, and the two small ones in the wash of the wing screws
    for s in (1, -1):
        with K.at(T(s*7.2, 0, 0)): rudder(K, [(-8.6, -79.4), (-7.2, -78.9), (-3.6, -78.7)], [(-8.5, -83.0), (-6.8, -83.6), (-3.6, -83.4)], .55, x=0); K.lathe([(.36, -5.0), (.36, -3.0)], 0, 0, -80.6, 'y', 18, 'hull')
    bilge_keel(K, L, -34, 38, y=lambda z: -8.2+.5*((z-2)/36)**2, d=.9)


# ---- her belt: thick plates standing out from her side, a sloping shelf along their head ---------------------------------------------
BZ = (60.5, -72.0)
def bw(z): t = min((BZ[0]-z)/7, (z-BZ[1])/16, 1); return .1+.36*max(0, t)**.7


def belt(out):
    A = P('Belt'); A.crease = 30; out.append(A); zz = [lerp(*BZ, i/76) for i in range(77)]; hb = lambda z: 3.95-.35*max(0, (-40-z)/32)
    for s in (1, -1):
        rows = [[(s*(L.half(z, hb(z)+.02)-.03), hb(z)+.02, z), (s*(L.half(z, hb(z)-1.25)+bw(z)), hb(z)-1.25, z), (s*(L.half(z, .6)+bw(z)), .6, z), (s*(L.half(z, -1.4)+bw(z)), -1.4, z), (s*(L.half(z, -3.2)+bw(z)*.8), -3.2, z), (s*(L.half(z, -4.2)-.04), -4.2, z)] for z in zz]; m = 6
        A.add([p for r in rows for p in r], [((i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) if s < 0 else (i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1)) for i in range(76) for j in range(m-1)], 'hull')
        for r, fl in ((rows[0], s > 0), (rows[-1], s < 0)): z = r[0][2]; V = r+[(s*(L.half(z, y)-.05), y, z) for y in (-3.2, -1.4, .6, hb(z)-1.25)]; A.add(V, [tuple(range(len(V)))[::-1] if fl else tuple(range(len(V)))], 'hull')
        for j in (1,): A.tube([r[j] for r in rows], .05, 6, 'grey')
        for i in range(3, 76, 4): r = rows[i]; A.tube([(x+s*.006, y, z) for x, y, z in r[:4]], .02, 4, 'grey')                          # the joints of its plates


# ---- on her side ----------------------------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.16):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.35):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.7, -.3), (.8, .02), (.74, .2), (.56, .24), (.44, .12), (.4, -.3)], 0, .75, 0, 'z', 26, 'grey'); F.lathe([(.44, .08), (0, .07)], 0, .75, 0, 'z', 16, 'black'); F.beam((0, .75, .2), (0, -1.05, .32), .26, .24, 'dark'); F.side([(.12, -1.35), (.64, -1.3), (.64, -.95), (.12, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .44) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; st = [(v-T0, F0-L.stem(v/FT)) for v in (4.6, 5.8, 7.2, 8.6, 10, 11.6, 13.2, 14.8, 16.4, 18.0, 19.4, 20.2)]; F.tube([(0, h, z+.02) for h, z in st], .12, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 119.6, i/110) for i in range(111)]], .075, 6, 'grey'); lo = lambda z: L.main_y(z); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -113.6, i/60) for i in range(61)]], .075, 6, 'grey')
        strake(F, sg, ZB+.1, 118.6, lambda z: sh(z)-.42, .045, 90); strake(F, sg, -113, 112, lambda z: min(lo(z), sh(z)-2.5)-.02 if z > ZB else lo(z)-.5, .032, 90)
        for i in range(46):                                                                                                               # the butts of her plates, one strake's between the next one's
            z = -64+3.95*i
            if z > 116: continue
            y0 = 3.95 if z < 62 else .3; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(lo(z)-.2, sh(z)-.42, k/4) for k in range(5)]], .02, 5, 'grey'); z += 1.9; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(y0, lo(z)-.2, k/5) for k in range(6)]], .02, 5, 'grey') if lo(z)-.2 > y0+.2 and z < 111 else None
        for i in range(11): z = -72+-3.9*i; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.3, lo(z)-.5, k/5) for k in range(6)]], .02, 5, 'grey')
        for z in (-104, -88, -60, -40, -26, -2, 22, 44, 66, 84, 100):                                                                      # rungs up her side
            v = 1.0 if z > 62 or z < -73 else 4.2; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        rng = random.Random(8)
        for i in range(62):                                                                                                               # her two rows of scuttles, as the plate has them: close, with gaps
            z = -65+2.62*i
            if z < 101 and i % 7 != 5: scuttle(F, sg, z, sh(z)-1.05)
            if z < 98 and i % 9 not in (4, 5) and abs(z+31) > 1.5: scuttle(F, sg, z+1.1, (lo(z) if z < 62 else sh(z)-2.9)+.45)
        for i in range(17): z = -72-2.4*i; scuttle(F, sg, z, lo(z)-1.0) if i % 6 != 3 else None
        for z in (92, 78, 60, 38, 16, -8, -26, -44, -58):                                                                                  # waste pipes
            t = sh(z); b_ = 4.1 if z < 61 else 1.4; F.tube([(sg*(L.half(z, t-.7)-.05), t-.7, z)]+[(sg*(L.half(z, v)+.07), v, z) for v in [lerp(t-.8, b_, k/8) for k in range(9)]], .055, 6, 'grey')
        for z in (72, 56, 40, -30, -46): F.push(T(sg*(L.half(z, sh(z)-.75)), sh(z)-.75, z) @ RY(sg*pi/2)); F.box(.34, .26, .1, 0, 0, .02, .03, 'grey'); F.pop()
        one_anchor(F, sg, 104.2, sh(104.2)-2.3)
        q = [(sg*(L.half(z, 5.3)+.22), 5.3, z) for z in [lerp(34, 20, i/6) for i in range(7)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.4, .12, .16, a-sg*.12, b-.17, c, 'grey') for a, b, c in q[::3]]                                   # a boom housed along her side
        z0, z1 = -24.5, -31.0; x, v = sg*(ME(-27)+.5), sh(-27)-.7; F.stairs((x, v-.05, z0), (x, v+.03, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .09, .11, 'grey') for e in (z0-.5, (z0+z1)/2, z1+.5)]           # her ladder triced up
        # the five-pointed star on her bow
        z = 117.35; v = 8.55; x = L.half(z, v); a = math.atan2(L.half(z-.3, v)-L.half(z+.3, v), .6); b = math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6); r5 = [((.72 if k % 2 == 0 else .29)*math.sin(pi*k/5), (.72 if k % 2 == 0 else .29)*math.cos(pi*k/5)) for k in range(10)]
        with F.at(T(sg*(x+.03), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            for k in range(10): p, q = r5[k], r5[(k+1) % 10]; F.add([(p[0], p[1], 0), (q[0], q[1], 0), (0, 0, .14)], [(0, 1, 2) if (p[0]*q[1]-q[0]*p[1]) > 0 else (1, 0, 2)], 'brass')


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------
def stripes(out):
    """The broad red and white bands across her forecastle that told her own airmen whose she was."""
    A = P('Forecastle_Bands'); out.append(A); m = .62; w = 3.55; z0 = 65.0; N = 14
    def ends(c):
        r = []
        for s in (1, -1):
            x = 6.0*s
            for _ in range(30): x = s*max(0, ME(min(119.5, max(60, c+m*x)))-.42)
            r.append(x)
        return r
    for k in range(15):
        a, b = z0+k*w, z0+(k+1)*w; ea, eb = ends(a), ends(b)
        if b+m*max(eb) > 117 or min(abs(e) for e in eb) < .5: break
        V = []
        for c, e in ((a, ea), (b, eb)): V += [(x, U(x, c+m*x)+.03, c+m*x) for x in [lerp(e[1], e[0], i/N) for i in range(N+1)]]
        A.add(V, [(i, N+1+i, N+2+i, i+1) for i in range(N)], 'red' if k % 2 == 0 else 'white')


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 79.8, 104.0
    for sg in (1, -1):
        xc, xh = sg*2.1, sg*4.75; n = 32; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.3, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.17, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.62, zc+.8)], .115); F.cable([(xc-sg*.9, U(xc, zc)+.55, zc+.2), (xc-sg*1.0, U(xc, zc)+.25, zc-1.0), (xc-sg*.5, U(xc, zc)+.18, zc-2.1)], .115)
        F.lathe([(.85, 0), (.85, .2), (.66, .42), (.46, .42), (.44, .02), (0, .02)], xh, U(xh, zh), zh+.2, 'y', 28, 'grey')                                                                                # the hawse pipe's lip, the hood over it at her deck's edge
        e_ = [(sg*(ME(z)-.1), U(ME(z), z)+.02, z) for z in [104.4+1.5*math.cos(pi*k/12) for k in range(13)]]; F.tube([(x-sg*.5*math.sin(pi*k/12), y+.42*math.sin(pi*k/12), z) for k, (x, y, z) in enumerate(e_)], .16, 8, 'grey')
        for t in (.2, .45, .7): x, z = f(t); F.box(.62, .36, 1.2, x, U(x, z)+.2, z, .05, 'grey'); F.beam((x, U(x, z)+.36, z), (x, U(x, z)+.76, z-.5), .1, .1, 'dark')
        for x, z, k in ((xc, zc, 1.0), (sg*2.1, 85.7, .72)):                                                                                # her capstans, fluted, white with dark ribs, slots for the bars round the head
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 40, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.12, .2), (.84, .44), (.72, .8), (.78, 1.12), (.95, 1.38))], .06*k, 5, 'dark')
            F.bolts(16, 1.27*k, x, v+.08*k, z, r=.03)
        F.lathe([(.16, 0), (.12, .9), (0, .92)], sg*4.2, U(4.2, 78), 78.2, 'y', 12, 'grey'); F.handwheel(.34, sg*4.2, U(4.2, 78)+1.02, 78.2, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((1.2, 109.8, .34, .8, 0), (2.7, 101.0, .42, .9, 1), (1.7, 97.6, .38, .85, 0), (4.0, 95.4, .42, .9, 0), (6.2, 93.4, .36, .8, 0), (2.3, 92.6, .46, 1.0, 1), (5.2, 87.4, .44, .95, 0), (7.6, 84.6, .4, .9, 0), (4.4, 82.6, .4, .9, 0), (6.6, 77.4, .46, 1.0, 1), (9.6, 74.2, .4, .9, 0), (2.4, 75.0, .46, 1.0, 0), (5.0, 70.6, .42, .9, 0), (10.6, 66.4, .44, .95, 1), (8.0, 63.4, .4, .9, 0), (12.0, 55.6, .42, .9, 0), (10.4, 47.6, .42, .95, 0), (13.4, 44.0, .4, .9, 0), (11.2, 37.6, .44, .95, 0), (14.0, 33.0, .4, .9, 0)): fungo(F, sg*x, U(x, z)+(.03 if z > 64 else 0), z, r, h, bool(w))
        for x, z, w, l in ((1.6, 105.2, .9, 1.2), (3.4, 89.4, 1.0, 1.4), (8.6, 80.4, .95, 1.4), (6.4, 66.6, 1.0, 1.5), (12.4, 60.2, .95, 1.4), (12.6, 40.6, .95, 1.4)): hatch(F, sg*x, U(x, z)+.03, z, w, l)
        for x, z, a in ((8.0, 87.6, .3), (11.4, 69.8, .25), (13.2, 50.8, pi/2), (13.6, 37.0, pi/2)): hosereel(F, sg*x, U(x, z)+.03, z, sg*a, .46, .7)
        for x, z, a in ((9.0, 76.8, .25), (12.0, 63.4, .15), (13.6, 47.2, 0), (13.9, 29.4, 0)): F.box(.9, 1.5, .62, sg*x, U(x, z)+.78, z, .04, 'grey', RY(sg*(pi/2+a))); F.cube(.03, 1.2, .5, sg*(x+.33), U(x, z)+.8, z, 'dark') if False else None
        for x, z in ((10.4, 58.6), (12.4, 34.2)): cable_drum(F, sg*x, U(x, z), z, 0, .72, 1.1)
        us.paravane(F, sg*12.6, U(12.6, 53)+.5, 54.0, pi)
        for x, z, _ in F37: F.lathe([(.86, -.02), (.86, .05), (0, .05)], sg*x, U(x, z)-.02, z, 'y', 32, 'grey'); ready_box(F, sg*(x-1.4), U(x, z)+.03, z-.9, .85, .7, .48, sg*.4); ready_box(F, sg*(x-1.5), U(x, z)+.03, z+.6, .85, .7, .48, sg*.4)
        w0 = 11.2; q = side([(w0, 66.6), (7.2, 69.2), (3.0, 71.6), (.02, 73.0)], sg); hh = .8; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .06); F.tube([(a, U(a, b)+hh, b) for a, b in q], .05, 6, 'grey')              # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.04)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.75, .05), (-.75, 0)], .04, 0, mat='grey'); F.pop()
    for z, w, l in ((111.6, .8, 1.0), (94.8, 1.0, 1.4), (88.4, 1.0, 1.3), (76.6, 1.1, 1.5), (68.0, 1.1, 1.6), (41.6, 1.1, 1.5)): hatch(F, 0, U(0, z)+.03, z, w, l)
    for z in (102.6, 98.8): v = U(0, z)+.03; F.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, v, z, 'y', 26, 'grey'); F.box(1.0, .72, .8, 0, v+.84, z, .05, 'grey'); [F.cyl(.2, .16, q*.58, v+.86, z, 'x', 18, .02, 'dark') for q in (-1, 1)]; F.box(1.1, .06, .9, 0, v+1.23, z, .02, 'grey')                       # the cable stoppers' gear between the chains
    K_.lines(F, fr(118.6), fr(107.0), 1.5); K_.lines(F, fr(102.0), fr(66.0), 1.8); K_.lines(F, fr(65.0), fr(24.6), 1.8)
    K_.gear(F, tuple(fr(z) for z in (110.6, 97.4, 80.8, 62.0, 44.0, 27.4)), tuple(fr(z) for z in (94.0, 77.6, 58.8, 41.0)), (), nets=(), rafts=())
    b = U(0, 118.2); F.tube([(.3, b, 118.2), (.3, b+6.6, 118.5)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .1), (0, .14)], .3, b+6.6, 118.5, 'y', 10, 'grey'); [F.rod((.3+q*.6, b, 117.0), (.3, b+2.6, 118.3), .03, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets and her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 6.72
    for i, (z, y1) in enumerate(TT):
        y0 = FC(z); v1 = y1-.2; A.lathe([(r, y0-.5), (r, v1-.12), (r+.07, v1-.09), (r+.07, v1-.02), (r-.15, v1), (0, v1)], 0, 0, z, 'y', 88, 'grey'); A.ring(r+.02, .05, 0, y0+.05, z, 'y', 88, 5, 'grey'); h = v1-y0
        [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .24, .02, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
        if i == 0: continue
        fd = 1 if i == 1 else -1; m = lerp(y0, v1, .47); A.ring(r+.012, .03, 0, m, z, 'y', 88, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            # the gallery round its fore side, on knees, with its rail; its doors and scuttles; canvas rolls hung on it
            a0, a1 = -1.95, 1.95; n = 40; an = [lerp(a0, a1, k/n) for k in range(n+1)]; R1 = r+.95; v = m+.05
            A.add([(q*math.sin(a), y_, q*math.cos(a)) for y_ in (v, v-.07) for q in (r-.02, R1) for a in an], [(k, n+1+k, n+2+k, k+1) for k in range(n)]+[(2*n+2+k, 2*n+3+k, 3*n+4+k, 3*n+3+k) for k in range(n)]+[(n+1+k, 3*n+3+k, 3*n+4+k, n+2+k) for k in range(n)], 'grey')
            stanchions(A, [(R1*.995*math.sin(a), v, R1*.995*math.cos(a)) for a in an[::2]], h=1.0, wires=3, every=1.2); [A.push(RY(lerp(a0, a1, k/12))) or A.side([(r-.03, v-.07), (R1-.05, v-.07), (r-.03, v-.75)], .05, 0, mat='grey') or A.pop() for k in range(13)] if False else None
            for k in range(13):
                with A.at(RY(lerp(a0+.05, a1-.05, k/12))): A.side([(r-.03, v-.07), (R1-.05, v-.07), (r-.03, v-.75)], .05, 0, mat='grey')
            for s in (1, -1):
                for a in (.32, .9, 1.5):
                    with A.at(RY(s*a)): A.port(0, v1-.75, r, 'z+', .16); A.port(0, y0+.95, r, 'z+', .16)
                with A.at(RY(s*.62)): A.door(0, v+.05, r-.0, 'z+', .7, 1.6)
                with A.at(RY(s*1.22)): A.door(0, y0+.14, r-.0, 'z+', .7, 1.6)
                with A.at(RY(s*2.12)): A.rungs(0, y0+.2, v1-.1, r, 'z+', .42, .33, .12)
                with A.at(RY(s*1.02)): A.tube([(-1.1, v+.62, R1+.05), (0, v+.6, R1+.26), (1.1, v+.62, R1+.05)], .17, 9, 'canvas')
            with A.at(RY(0)): A.rungs(0, y0+.2, v, r, 'z+', .42, .33, .12) if False else None


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, v, z, a in S15: b = U(x, z)-.25; A.lathe([(2.86, b), (2.86, v-.3), (2.96, v-.2), (2.96, v-.15), (0, v-.15)], s*x, 0, z, 'y', 60, 'grey'); A.ring(2.88, .035, s*x, U(x-2, z)+.05, z, 'y', 60, 5, 'grey')
        for i, (x, z) in enumerate(H90):                                                                                                   # the round pedestals, each with its foot's flange, its door, its cable trunks
            b = U(x, z)-.12; v = HY-.38; A.lathe([(2.05, b), (2.05, b+.3), (1.92, b+.36), (1.92, v-.35), (2.02, v-.28), (2.02, v), (0, v)], s*x, 0, z, 'y', 52, 'grey'); A.ring(1.93, .026, s*x, lerp(b, v, .55), z, 'y', 52, 5, 'grey')
            with A.at(T(s*x, 0, z) @ RY(s*(.45 if i % 2 else 2.6))): A.box(.78, 1.05, .1, 0, b+.95, 1.93, .04, 'grey'); A.cube(.6, .2, .04, 0, b+1.2, 1.99, 'dark')
            for a in (1.2, 1.75, 5.0): A.push(T(s*x, 0, z) @ RY(s*a)); A.tube([(0, b+.32, 1.97), (0, v-.3, 1.97)], .05, 6, 'grey'); A.box(.24, .32, .14, 0, b+.9, 1.98, .02, 'grey'); A.pop()
        for i in range(5): (x0, z0), (x1, z1) = H90[i], H90[i+1]; x, z = lerp(x0, x1, .5)+1.6, lerp(z0, z1, .5); A.box(.5, .8, 1.15, s*x, U(x, z)+.4, z, .04, 'grey'); A.cube(.04, .5, .9, s*(x+.26), U(x, z)+.42, z, 'dark') if i % 2 else None


# ---- the long house her upperworks stand on ------------------------------------------------------------------------------------------------
H1 = [(3.6, -47.6), (6.6, -42.6), (6.8, -41.4), (6.8, -24.6), (6.8, -9.0), (6.9, 4.0), (6.9, 14.2), (6.2, 16.0), (4.0, 17.4)]
def house_(out):
    A = P('Deckhouse'); out.append(A); o = mirror(H1); A.prism(o, lambda x, z: U(x, z)-.06, HC-.05, 'grey', top=False, bottom=False); deck_plate(A, o, HC, .1); rng = random.Random(21)
    for v in (lambda x, z: U(x, z)+.1, lambda x, z: 8.9): A.tube([(x*1.002, v(x, z), z) for x, z in o], .035, 5, 'grey', closed=True)
    for i, dv in ((0, (.5,)), (2, (.12, .45, .85)), (3, (.2, .62, .9)), (4, (.3, .72)), (5, (.35, .8)), (7, (.5,))):
        a, b = H1[i], H1[i+1]; l = math.dist(a, b); y0 = U((a[0]+b[0])/2, (a[1]+b[1])/2)+.1; doors(A, a, b, y0, dv, .72, 1.62); wall_gear(A, a, b, y0, HC-.15, [(t, .55/l) for t in dv], rng); n = max(2, round(l/1.75)); ports(A, a, b, 9.0 if False else y0+1.55, [(k+.5)/n for k in range(n) if min(abs((k+.5)/n-t) for t in dv) > .85/l], .16)
    for s in (1, -1):
        for z, w in ((-34.6, 1.8), (-16.8, 1.6), (.8, 1.5)): A.push(T(s*6.82, U(6.8, z)+1.55, z) @ RY(s*pi/2)); A.box(w, 1.2, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.48+.14*k, .09, 'dark') for k in range(8)]; A.pop()
        q = side([(6.68, -41.4), (6.68, -17.2)], s); lines_on(A, q, HC, every=1.5); lines_on(A, side([(3.7, -47.3), (6.5, -42.5)], s), HC, every=1.4)
        for z in (-28.6, 7.4): A.rungs(s*6.82, U(6.8, z)+.2, HC-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        x = 7.45; A.stairs((s*x, U(7, -38), -36.0), (s*x, HC, -39.4), .74); A.box(.95, .08, 1.0, s*(x-.1), HC-.02, -39.9, .02, 'grey')
        for x, z, r, h in ((5.6, -23.2, .4, .9), (3.0, -26.0, .44, .95), (5.4, -19.6, .38, .85)): fungo(A, s*x, HC, z, r, h)
        cowl(A, s*5.9, HC, -26.4, pi, .34, 1.8); hosereel(A, s*5.8, HC, -22.0, s*pi/2, .42, .62); ready_box(A, s*6.0, HC, -39.0, 1.0, .75, .5, s*pi/2); hatch(A, s*4.4, HC, -21.2, .95, 1.3)
        x, z, v, _ = A20[3][0], A20[3][1], HC, 0; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey')
        # the pillars under her midships platform and its struts
        for x, z in ((9.0, -14.2), (9.4, -9.4), (9.2, -3.4), (9.2, 1.6), (7.7, 5.4), (9.2, -11.8)): pillar(A, s*x, U(x, z), FA-.1, z, .1)
        for x, z in ((8.0, 8.4), (8.1, 14.8)): pillar(A, s*x, U(x, z), FB-.1, z, .1)
    lines_on(A, [(-3.6, -47.35), (3.6, -47.35)], HC, every=1.3)


# ---- her midships gun platform: an S along either side, cut away in the middle for her after funnel ------------------------------------------------
PA = smooth([(3.75, -5.4), (3.75, -14.4), (4.4, -15.7), (5.9, -16.1), (7.3, -15.2), (7.9, -13.4), (9.3, -12.5), (10.0, -10.7), (9.7, -8.7), (8.0, -7.2), (8.5, -5.4), (9.8, -4.3), (10.15, -2.9), (9.75, -1.0), (10.15, .9), (9.8, 2.6), (8.5, 3.8), (7.9, 5.0), (7.8, 6.05)], 3)
def platform_a(out):
    A = P('Gun_Platform'); out.append(A); i0 = next(i for i, q in enumerate(PA) if q[1] > -5.4 and i > 6) if False else 0; o = PA+[(-x, z) for x, z in reversed(PA)]; deck_plate(A, o, FA, .1)
    k = next(i for i, q in enumerate(PA) if q[1] <= -14.39); f = PA[k:]
    for s in (1, -1): q = side(f, s); shield(A, q, FA-.1, FA+AH, every=1.1); plated(A, q, FA-.06, FA+AH-.06, 1.5); lines_on(A, side([(3.87, -5.4), (3.87, -14.3)], s), FA, every=1.3)
    for a, b in ((7.7, 1.6), (-1.6, -7.7)): shield(A, [(a, 6.05), (b, 6.05)], FA-.1, FA+AH, every=1.1)
    lines_on(A, [(3.7, -5.52), (-3.7, -5.52)], FA, every=1.2)
    # the round house of her uptakes under it, the girders that carry it, knees along its rim
    B = [(3.4, -14.0), (4.6, -13.0), (4.9, -8.0), (5.2, 2.0), (4.8, 5.2), (3.4, 6.6)]; A.prism(mirror(B), HC-.02, FA-.09, 'grey', top=False, bottom=False); A.tube([(x*1.003, HC+.06, z) for x, z in mirror(B)], .034, 5, 'grey', closed=True); rng = random.Random(5)
    for i, dv in ((1, (.4,)), (2, (.2, .6)), (3, (.5,))): a, b = B[i], B[i+1]; l = math.dist(a, b); doors(A, a, b, HC+.1, dv, .68, 1.6); wall_gear(A, a, b, HC+.1, FA-.12, [(t, .5/l) for t in dv], rng); n = max(1, round(l/1.7)); ports(A, a, b, HC+1.62, [(j+.5)/n for j in range(n) if min(abs((j+.5)/n-t) for t in dv) > .8/l], .15)
    lx, lz = [q[0] for q in f], [q[1] for q in f]
    for s in (1, -1):
        for z in (-13.2, -11.4, -9.4, -7.4, -5.0, -3.2, -1.2, .8, 2.6, 4.8):
            x = max(a for a, c in zip(lx, lz) if abs(c-z) < 1.0)-.12; A.push(T(0, 0, z)); q = [(s*4.6, FA-.1), (s*x, FA-.1), (s*x, FA-.24), (s*(x-1.2), FA-.42), (s*4.6, FA-.95)]; q = q[::-1] if s > 0 else q; A.plate(q, .06, m=Matrix.Identity(4), c=0, mat='grey'); A.pop()
        for x, z, _ in A37: A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, FA-.02, z, 'y', 32, 'grey')
        for x, z, a in ((6.6, -5.0, .3), (6.3, -1.0, 1.57), (6.3, 2.8, 1.57), (5.2, -14.9, .2), (5.0, 5.3, 0)): ready_box(A, s*x, FA, z, 1.05, .85, .5, s*a)
        for x, z in ((5.8, .9), (5.8, -3.2)): A.locker(s*x, FA, z, .9, .6, .5, s*pi/2, 'grey')
        voicepipes(A, s*7.0, FA, -1.0, s*1.4, 3); stand_box(A, s*7.0, FA, 3.4, s*1.2, 1); sight(A, s*6.9, FA, -6.6, s*1.4); hosecoil(A, s*4.98, FA+1.0, -4.0, s*pi/2) if False else None; A.stairs((s*5.75, HC, -9.2), (s*5.75, FA, -11.8), .62) if False else None
        nets(A, [(lerp(9.85, 9.55, t)-.45, lerp(-3.9, 2.2, t)) for t in (0, .25, .5, .75, 1)], FA+AH, s) if False else None
        A.rungs(s*4.98, HC+.2, FA-.1, -6.6, 'x+' if s > 0 else 'x-', .4, .33, .11); x, z, v, _ = A20[0]; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey'); x, z, v, _ = A20[1]; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey')
        # hammocks lashed along the inside of the screen
        for i in range(9): z = lerp(-13.4, -8.4, i/8) if i < 4 else lerp(-3.6, 3.0, (i-4)/4)


def sight(p, x, y, z, yaw=0.0):
    """The light guns' control sight: a man's shoulder yoke on a pillar, a ring and a small telescope."""
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.3, 0), (.3, .05), (.12, .1), (.09, 1.15), (.15, 1.2), (.15, 1.34), (0, 1.34)], ax='y', seg=16, mat='grey'); p.box(.34, .2, .4, 0, 1.44, .02, .03, 'grey'); p.cyl(.05, .5, .1, 1.62, .06, 'z', 12, .008, 'dark'); p.tube([(-.24, 1.4, -.1), (-.3, 1.36, -.42), (.3, 1.36, -.42), (.24, 1.4, -.1)], .025, 6, 'dark'); [p.ring(r, .006, -.1, 1.72, .1, 'z', 14, 3, 'dark') for r in (.11, .055)]


# ---- the foot of her tower, the platform round it -----------------------------------------------------------------------------------------------
TZ = 11.5
PB = smooth([(2.4, 7.3), (5.6, 7.35), (7.5, 7.5), (8.55, 8.6), (8.7, 10.0), (8.0, 11.4), (7.9, 12.4), (8.1, 14.2), (7.6, 15.8), (6.2, 16.6), (3.4, 17.2)], 3)
def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); o = [(2.6, 7.0), (4.4, 7.4), (5.2, 9.0), (5.2, 14.0), (4.4, 16.0), (2.0, 16.9)]; B.prism(mirror(o), HC-.02, FB-.09, 'grey', top=False, bottom=False); B.tube([(x*1.003, HC+.06, z) for x, z in mirror(o)], .034, 5, 'grey', closed=True); rng = random.Random(9)
    for i, dv in ((1, ()), (2, (.3, .75)), (3, ()), (4, (.6,))): a, b = o[i], o[i+1]; l = math.dist(a, b); doors(B, a, b, HC+.1, dv, .68, 1.6); wall_gear(B, a, b, HC+.1, FB-.15, [(t, .5/l) for t in dv], rng); n = max(1, round(l/1.6)); ports(B, a, b, HC+1.75, [(j+.5)/n for j in range(n) if not dv or min(abs((j+.5)/n-t) for t in dv) > .8/l], .15)
    deck_plate(B, mirror(PB), FB, .1); f = whole(PB); shield(B, f, FB-.1, FB+BH, every=1.1); plated(B, f, FB-.06, FB+BH-.06, 1.5); lines_on(B, [(-2.4, 7.3), (2.4, 7.3)], FB, every=1.2); knees(B, PB, 5.15)
    for s in (1, -1):
        x, z, v, _ = A20[2]; B.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey'); ready_box(B, s*6.9, FB, 12.2, 1.0, .8, .48, s*pi/2); ready_box(B, s*5.6, FB, 7.95, 1.0, .8, .48, 0); B.stairs((s*6.0, HC, 5.2), (s*6.0, FB-.02, 7.5), .62) if False else None
        voicepipes(B, s*6.6, FB, 14.9, s*.7, 3); sight(B, s*6.4, FB, 11.0, s*1.3); stand_box(B, s*3.6, FB, 16.2, s*.2, 1); B.box(1.5, 1.05, .55, s*2.6, FB+.55, 16.3, .04, 'grey', RY(s*.25)); hosecoil(B, s*4.4, FB+1.2, 12.4, s*pi/2) if False else None
        # the wing boxes at its fore corners, as the plate draws them
        with B.at(T(s*6.95, FB+.2, 16.35) @ RY(s*.55)): B.box(1.7, .95, .8, 0, .32, .28, .06, 'grey'); B.cube(1.4, .05, .7, 0, .82, .28, 'dark')
        x, z = 5.75, 13.9; round_(B, s*x, z, [(1.25, FB), (1.25, FB+.1), (.98, FB+.3), (.92, 15.4), (1.2, 15.78), (1.2, 15.9), (0, 15.9)], 36, beads=((.93, 14.6),)); B.rungs(s*(x+.92), FB+.3, 15.6, z, 'x+' if s > 0 else 'x-', .36, .33, .1); B.beam((s*4.0, 15.5, 13.2), (s*5.0, 15.5, 13.8), .6, .5, 'grey')


def knees(p, o, inner, drop=.9):
    """Tapered brackets under a platform's rim, in to the house that carries it."""
    L_ = [0]
    for a, b in zip(o, o[1:]): L_.append(L_[-1]+math.dist(a, b))
    s = .7
    while s < L_[-1]:
        i = max(j for j in range(len(o)-1) if L_[j] <= s); t = (s-L_[i])/(L_[i+1]-L_[i]); x, z = lerp(o[i][0], o[i+1][0], t), lerp(o[i][1], o[i+1][1], t); xi, zi = min(inner, x*.62), lerp(z, TZ, .3)
        if x > 3: [bracket(p, (q*xi, zi), (q*x*.985, z), FB-.1, drop, .05) for q in (1, -1)]
        s += 1.55


# ---- her bridges: the armoured round of her conning tower, two wheelhouses one over the other, their wings -------------------------------------------
Y1, Y2, Y3 = 17.3, 19.65, 22.1                                                      # the floors of the lower bridge and the upper one, the roof of that
cir = lambda r, z=TZ, n=48, e=1.0: [(r*math.sin(a), z+r*e*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
LB = [(2.4, 6.9), (4.1, 7.9), (4.7, 9.4), (4.85, 11.2), (4.55, 13.0), (3.75, 14.7), (2.4, 15.9), (.9, 16.4)]
UB = [(2.5, 6.8), (4.2, 7.2), (4.95, 8.2), (5.15, 9.6), (5.15, 11.5), (4.75, 12.5), (4.1, 13.0), (3.95, 14.2), (3.15, 15.5), (1.85, 16.4), (.6, 16.75)]
UW = [(2.3, 7.6), (3.4, 8.6), (3.75, 11.0), (3.75, 13.6), (2.95, 14.95), (1.7, 15.85), (.55, 16.15)]                       # the glass of it, set in under the brow
def band(p, o, y0, y1, k=1.0, k1=1.0, c=TZ, mat='grey', n=None): p.loft([[(x*q, y, c+(z-c)*q) for x, z in mirror(o)] for y, q in ((y0, k), (y1, k1))], mat, caps=False)


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 26; e = 1.06; zc = 11.2; f = lambda r, y: [(x, y, z) for x, z in cir(r, zc, 56, e)]
    B.loft([f(4.62, FB), f(4.62, 14.7), f(4.5, 14.74), f(4.42, 16.2)], 'grey', caps=False); [B.tube(f(r+.012, y), .032, 5, 'grey', closed=True) for r, y in ((4.63, FB+.06), (4.62, 14.7), (4.44, 15.9))]
    for a in (.25, .8, 1.35, 1.9, 2.5):                                                                                                       # its scuttles, straps, doors
        for s in (1, -1):
            with B.at(T(0, 0, zc) @ RY(s*a)): R_ = 4.62*math.hypot(math.sin(a), e*math.cos(a)); B.port(0, 14.1, R_, 'z+', .16) if a != 1.9 else B.door(0, FB+.1, R_-.0, 'z+', .7, 1.62); B.port(0, 15.45, R_*.957, 'z+', .15)
    for i in range(14): a = 2*pi*(i+.5)/14; B.push(T(0, 0, zc) @ RY(a)); R_ = 4.62*math.hypot(math.sin(a), e*math.cos(a)); B.cube(.2, 1.3, .03, 0, 14.02, R_+.004, 'grey'); [B.lathe([(.022, .015), (.018, .03), (0, .034)], q*.065, 13.5+.21*k, R_, 'z', 5, 'grey') for q in (-1, 1) for k in range(6)]; B.pop()
    B.prism([(x, z) for x, _, z in f(4.42, 0)], 16.19, 16.2, 'grey', bottom=False); B.prism([(x*.9, zc+(z-zc)*.92) for x, z in mirror(LB)], 16.14, 16.15, 'grey', top=False)
    # the lower bridge: plating flared out over the round, a band of windows, its roof
    n_ = len(mirror(LB)); B.loft([[(x*.9, 16.15, zc+(z-zc)*.92) for x, z in mirror(LB)], [(x, Y1+.1, z) for x, z in mirror(LB)], [(x, Y1+1.12, z) for x, z in mirror(LB)]], 'grey', caps=False)
    IN = [(x-.12, z-(.1 if z > 13 else 0 if z > 9 else -.14)) for x, z in LB]; B.prism(mirror(IN), Y1+1.05, Y1+1.12, 'grey', bottom=False); B.prism(mirror(IN), Y1+1.05, Y2-.3, 'black', top=False, bottom=False); B.prism(mirror(LB), Y2-.42, Y2-.12, 'grey', top=False); windows(B, whole(IN)[3:-3], Y1+1.58, .72, .6, .66, .24); [B.tube([(x*1.003, y, z) for x, z in mirror(LB)], .034, 5, 'grey', closed=True) for y in (Y1+.1, Y1+1.12, Y2-.42)]
    back = [LB[2], LB[1], LB[0], (-LB[0][0], LB[0][1]), (-LB[1][0], LB[1][1]), (-LB[2][0], LB[2][1])][::-1]; B.wall(back, Y1+1.08, Y2-.2, .05); [B.port(q*3.25, Y1+1.62, 7.4-.03, 'z-', .15) for q in (-1, 1)]; B.door(0, Y1+.12, 6.9, 'z-', .7, 1.62)
    for i in range(len(LB)-1): a, b = LB[i], LB[i+1]; [B.tube([(s*x*1.002, y, z) for x, y, z in ((lerp(a[0], b[0], .5)*.9, 16.2, zc+(lerp(a[1], b[1], .5)-zc)*.92), (lerp(a[0], b[0], .5), Y1+.1, lerp(a[1], b[1], .5)), (lerp(a[0], b[0], .5), Y1+1.08, lerp(a[1], b[1], .5)))], .022, 4, 'grey') for s in (1, -1)]
    # the upper bridge: its floor on beams, a deep screen that bellies out, its wings shut in, the wheelhouse's windows under a broad round roof
    deck_plate(B, mirror(UB), Y2, .12); full = whole(UB)
    B.loft([[(x*.955, Y2-.02, zc+(z-zc)*.965) for x, z in mirror(UB)], [(x, Y2+.42, z) for x, z in mirror(UB)], [(x, Y2+1.2, z) for x, z in mirror(UB)]], 'grey', caps=False); B.loft([[(x*.985, Y2+.02, zc+(z-zc)*.985) for x, z in mirror(UB)], [(x*.985, Y2+1.2, zc+(z-zc)*.985) for x, z in mirror(UB)]][::-1], 'grey', caps=False); [B.tube([(x, y, z) for x, z in mirror(UB)], .038, 5, 'grey', closed=True) for y in (Y2+1.2, Y2+.42)]; plated(B, full, Y2+.46, Y2+1.16, 1.35)
    B.prism(mirror(UW), Y2, Y2+1.2, 'grey', top=False, bottom=False); B.prism(mirror([(x-.05, z-.05 if z > 10 else z+.12) for x, z in UW]), Y2+1.18, Y3-.2, 'black', top=False, bottom=False); windows(B, whole(UW)[2:-2], Y2+1.66, .78, .66, .74, .2); B.prism(mirror(UW[:3]+[(3.7, 11.0), (1.0, 11.0)]), Y2+1.1, Y3-.2, 'grey', top=False, bottom=False) if False else None
    for s in (1, -1):  ports(B, UW[1], UW[2], Y2+1.6, (.3, .7), .15) if s > 0 else None; B.push(T(s*3.77, Y2+.1, 12.2) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .64, 1.62); B.pop()
    back = [UW[2], UW[1], UW[0], (-UW[0][0], UW[0][1]), (-UW[1][0], UW[1][1]), (-UW[2][0], UW[2][1])][::-1]; B.wall(back, Y2+1.05, Y3-.12, .05); B.door(0, Y2+.12, UW[0][1], 'z-', .7, 1.62); [B.port(q*1.5, Y2+1.62, UW[0][1], 'z-', .15) for q in (-1, 1)]
    RF = [(2.6, 6.9), (4.0, 8.0), (4.5, 10.0), (4.5, 13.2), (3.6, 15.1), (2.1, 16.45), (.7, 16.85)]; B.prism(mirror(RF), Y3-.22, Y3-.08, 'grey', top=False); deck_plate(B, mirror(RF), Y3, .1); lines_on(B, whole(RF[1:]), Y3, every=1.1); q = [(x, z) for x, z in whole(RF) if z > 9]; B.tube([(x*1.005, Y3-.15, z) for x, z in mirror(RF)], .06, 6, 'grey', closed=True)
    for s in (1, -1):
        # the shut wing: a rounded box with its scuttle, the lamp in a hood on its outer face, the lookout's glasses over it
        w = [(3.9, 7.7), (4.75, 8.1), (5.0, 9.3), (5.0, 11.4), (4.6, 12.2), (3.9, 12.6)]; q = side(w, s); B.prism(q, Y2+1.15, Y2+1.95, 'grey', bottom=False); B.tube([(x, Y2+1.95, z) for x, z in q], .032, 5, 'grey'); [B.push(T(s*5.0, Y2+1.55, z) @ RY(s*pi/2)) or B.port(0, 0, 0, 'z+', .16) or B.pop() for z in (9.8, 10.9)] if False else None
        for z in (9.7, 10.9): B.push(T(s*5.0, Y2+1.55, z) @ RY(s*pi/2)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.box(.62, .7, .8, s*5.42, Y2+.86, 10.4, .05, 'grey'); B.cube(.05, .46, .54, s*5.75, Y2+.86, 10.4, 'black'); B.box(.5, .5, .6, s*5.35, Y2+.1, 8.9, .04, 'dark'); B.cube(.04, .32, .4, s*5.62, Y2+.1, 8.9, 'glass'); B.box(.6, .05, .75, s*5.45, Y2+1.26, 10.4, .02, 'grey')
        glasses(B, s*4.45, Y2, 13.0, s*.9); glasses(B, s*2.6, Y2, 15.5, s*.4); voicepipes(B, s*4.5, Y2, 9.0, -s*pi/2, 3, 1.0); lamp60(B, s*4.6, Y3, 9.6, s*1.7) if False else None
        # the rooms' louvres abaft, the ladders up
        B.push(T(s*3.0, Y1+.75, 7.25) @ RY(s*2.6)); B.box(1.0, .7, .08, 0, 0, .0, .02, 'grey'); [B.cube(.86, .035, .05, 0, -.26+.1*k, .06, 'dark') for k in range(6)]; B.pop()
        B.rungs(s*1.2, FB+.2, Y3-.1, 6.86, 'z-', .4, .33, .14) if s > 0 else None
        pillar(B, s*4.3, FB, Y1+.1, 7.9, .08); [bracket(B, (s*3.6, z), (s*4.9, z), Y2-.12, .7, .05) for z in (8.6, 10.2, 11.8)]
    for s in (1, -1): glasses(B, s*3.4, Y3, 13.6, s*.8); stand_box(B, s*1.6, Y3, 15.4, 0, 1); signal12(B, s*4.0, Y3, 11.4, s*1.5, 1.25)
    pelorus(B, 0, Y3, 15.9); voicepipes(B, .7, Y3, 15.8, pi, 3, .9)


# ---- her tower: a cone, a neck, two drums with the rangefinders' ears, the director's drum over all ---------------------------------------------------
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 60
    B.lathe([(2.72, Y2), (2.72, 22.3), (2.62, 23.4), (2.45, 24.3), (2.38, 24.5), (2.1, 24.56), (2.02, 25.2)], 0, 0, TZ, 'y', n, 'grey'); [B.ring(r+.012, .03, 0, y, TZ, 'y', n, 5, 'grey') for r, y in ((2.72, 22.36), (2.63, 23.3), (2.4, 24.46), (2.02, 25.12))]
    DR = ((26.35, 28.35, 3.0, 25.25), (28.85, 31.35, 3.02, 28.4), (31.75, 33.35, 3.06, 31.4))                                                        # each drum: foot, head, radius, where it is corbelled from
    for i, (y0, y1, r, yb) in enumerate(DR):
        rb = 2.02 if i == 0 else 2.55; B.lathe([(rb, yb-.06), (rb, yb)]+([(r-.06, y0-.12)] if i < 2 else [(r-.35, y0-.22), (r-.04, y0-.1)])+[(r, y0), (r, y1-.05), (r-.05, y1), (0, y1)], 0, 0, TZ, 'y', n, 'grey'); [B.ring(r+.012, .03, 0, y, TZ, 'y', n, 5, 'grey') for y in (y0+.02, y1-.06)]
        for k in range(16):                                                                                                                   # its plates' butts
            a = 2*pi*(k+.5)/16
            if i == 2 or abs(math.sin(a)) < .86: B.beam((r*1.002*math.sin(a), y0+.05, TZ+r*1.002*math.cos(a)), (r*1.002*math.sin(a), y1-.1, TZ+r*1.002*math.cos(a)), .13, .02, 'grey')
        if i == 2: continue
        for s in (1, -1):
            # the ear: a square box out of the drum's side, its foot swept in to the cone, a dark shutter on its fore face, a door behind
            x0, x1 = 2.2, 5.0; zz = (-1.35, 1.35); e_ = .12; h = y1-y0; box_ = lambda k, y: [(s*x, y, TZ+z) for x, z in side([(x0, zz[0]+k), (x1-.16-k, zz[0]+k), (x1-k, zz[0]+.16+k), (x1-k, zz[1]-.16-k), (x1-.16-k, zz[1]-k), (x0, zz[1]-k)], 1)]
            R = [[(s*x, yb+.02 if i == 0 else y0-.32, TZ+z) for x, z in ((1.6, -1.0), (2.2, -1.0), (2.3, -.9), (2.3, .9), (2.2, 1.0), (1.6, 1.0))], box_(0, y0-.05), box_(0, y0+.05), box_(0, y1-.1), box_(.1, y1+.02), box_(.5, y1+.05)]
            if i == 0: R[0] = [(s*x, yb+.35, TZ+z) for x, z in ((1.7, -.95), (2.75, -.95), (2.9, -.8), (2.9, .8), (2.75, .95), (1.7, .95))]
            else: R[0] = [(s*x, y0-.42, TZ+z) for x, z in ((1.7, -1.1), (3.7, -1.1), (3.9, -.95), (3.9, .95), (3.7, 1.1), (1.7, 1.1))]
            B.loft(R if s > 0 else [q[::-1] for q in R], 'grey'); [B.tube([(q[0]*1.003, y, q[2]) for q in (box_(0, y))], .026, 5, 'grey') for y in (y0+.02, y1-.1)]
            for d in (1, -1):
                with B.at(T(s*4.2, y0+h*.52, TZ+d*1.36) @ RY(0 if d > 0 else pi)): B.box(.78 if d > 0 else .66, h*.62, .06, 0, 0, .01, .02, 'grey'); B.cube(.56, h*.44, .03, 0, 0, .05, 'black') if d > 0 else [B.cube(.09, .05, .05, .3, q*h*.2, .04, 'dark') for q in (-1, 1)]; B.cube(.9, .04, .22, 0, h*.34, .08, 'grey')
            B.box(.06, h*.7, 1.9, s*5.0, y0+h*.5, TZ, .02, 'grey'); [B.lathe([(.024, 0), (.02, .022), (0, .026)], s*5.03, y0+h*(.22+.56*t), TZ+q*.86, 'x' if s > 0 else '-x', 5, 'grey') for q in (-1, 1) for t in (0, .33, .67, 1)]
            B.tube([(s*4.98, y0+.3, TZ-1.1), (s*5.18, y0+.3, TZ-1.1), (s*5.18, y1-.4, TZ-1.1), (s*4.98, y1-.4, TZ-1.1)], .022, 5, 'rail')
        for a in (.0, .42, -.42, .8, -.8):                                                                                                                       # what looks out ahead: a sight between two hooded ports
            with B.at(T(0, y0+(y1-y0)*.66, TZ) @ RY(a)):
                if abs(a) == .42: B.lathe([(.26, -.02), (.26, .12), (.2, .16), (.2, .09), (0, .09)], 0, 0, r, 'z', 20, 'grey'); B.lathe([(.19, .1), (0, .1)], 0, 0, r, 'z', 16, 'glass')
                elif a == 0: B.box(.52, .4, .3, 0, 0, r+.06, .04, 'grey'); B.cube(.34, .2, .03, 0, 0, r+.22, 'glass'); B.box(.2, .5, .5, 0, -.42, r+.2, .03, 'dark')
                else: B.port(0, .05, r, 'z+', .16)
        for a in (2.5, -2.5, pi):
            with B.at(T(0, y0+.12, TZ) @ RY(a)): B.door(0, 0, r, 'z+', .56, 1.45) if a == pi else B.port(0, 1.1, r, 'z+', .15)
    # the cap: a low dome with its windows, the post through it
    y = 33.35; B.lathe([(2.2, 0), (2.16, .34), (1.98, .56), (1.5, .74), (.7, .84), (0, .86)], 0, y-.005, TZ, 'y', 44, 'grey'); B.ring(2.21, .03, 0, y+.03, TZ, 'y', 44, 5, 'grey')
    for k in range(9): a = 2*pi*k/9; B.push(T(0, y+.2, TZ) @ RY(a)); B.box(.5, .24, .08, 0, 0, 2.15, .02, 'grey'); B.cube(.38, .13, .02, 0, 0, 2.2, 'black'); B.pop()
    B.lathe([(.5, .8), (.5, 1.05), (.34, 1.15), (.3, 1.7), (.42, 1.78), (.42, 2.1), (.26, 2.25), (0, 2.28)], 0, y, TZ+.2, 'y', 22, 'grey'); B.box(.5, .3, .5, 0, y+1.98, TZ+.42, .04, 'dark'); whip9(B, -.9, y+.7, TZ-.5, 3.4)
    q = [(2.95*math.sin(a), y, TZ+2.95*math.cos(a)) for a in [2*pi*k/28 for k in range(28)]]; stanchions(B, q+[q[0]], h=.75, wires=2, every=1.0)
    # the finder's loop before the cone, on its bracket; rungs and pipes up her after side; the lookouts' glasses round the cone's foot
    B.side([(2.2, 23.0), (3.5, 23.35), (3.5, 23.5), (2.2, 23.5)], .7, 0, mat='grey') if False else None
    with B.at(T(0, 0, TZ)):
        B.box(.9, .1, 1.1, 0, 23.0, 3.0, .03, 'grey'); [B.rod((q*.35, 23.0, 3.45), (q*.3, 22.15, 2.66), .035, 5, 'grey') for q in (-1, 1)]; B.lathe([(.16, 0), (.16, .5), (.1, .56), (0, .56)], 0, 23.05, 3.05, 'y', 14, 'grey'); B.ring(.52, .035, 0, 24.15, 3.05, 'z', 30, 6, 'dark'); [B.tube([(q*.42, 23.05, 3.5), (q*.62, 24.1, 3.55), (q*1.05, 24.4, 2.4)], .02, 5, 'rail') for q in (-1, 1)]
        for a in (.62, -.62, 1.3, -1.3, 2.1, -2.1): B.push(RY(a)); B.port(0, 23.55, 2.6, 'z+', .16); B.pop()
        for a in (.36, -.36): B.push(RY(a)); B.box(.42, .34, .1, 0, 23.75, 2.62, .02, 'grey'); B.cube(.3, .2, .03, 0, 23.75, 2.69, 'glass'); B.pop()
        with B.at(RY(2.75)): B.rungs(0, Y3+.2, 25.0, 2.62, 'z+', .38, .33, .12)
        for a in (2.35, -2.35, -2.9): B.tube([(2.78*math.sin(a), Y3, 2.78*math.cos(a)), (2.5*math.sin(a), 24.4, 2.5*math.cos(a)), (2.12*math.sin(a), 25.2, 2.12*math.cos(a))], .05, 6, 'grey')
        for a in (.95, -.95, 1.75, -1.75): B.push(RY(a)); hosecoil(B, 0, 22.9, 2.7, 0) if False else None; B.pop()
    for s in (1, -1):                                                                                                                                          # the arm out either side of the upper drum, its lamp and insulator
        B.beam((s*2.6, 31.55, TZ-1.7), (s*5.4, 31.6, TZ-2.0), .1, .12, 'grey'); B.rod((s*2.9, 30.9, TZ-1.6), (s*4.6, 31.55, TZ-1.95), .035, 5, 'grey'); B.tube([(s*5.35, 31.6, TZ-2.0), (s*5.35, 32.9, TZ-2.0)], .03, 5, 'grey'); B.lathe([(.05, 0), (.17, .12), (.2, .34), (.12, .56), (0, .6)], s*5.35, 32.9, TZ-2.0, 'y', 12, 'glass')


# ---- her foremast and the searchlights' platform behind her tower ----------------------------------------------------------------------------------
MZ = 4.3
def foremast(out):
    M = P('Foremast'); out.append(M); pole(M, (0, HC, MZ), (0, 32.2, MZ), lambda y: .34 if y < 20 else .28); pole(M, (0, 32.0, MZ), (0, 47.6, MZ), lambda y: lerp(.19, .07, (y-32)/15.6)); [M.ring(.36, .03, 0, y, MZ, 'y', 20, 5, 'grey') for y in (12.6, 16, 19, 22, 27, 30)]; M.rungs(0, HC+.3, 32.0, MZ-.32, 'z-', .38, .33, .12)
    # the signal deck low behind her bridge, its flag lockers, and the lamps' platform over it
    o = [(1.6, 2.4), (2.7, 3.0), (2.9, 5.0), (2.7, 7.0)]; deck_plate(M, mirror(o), 18.5, .1); q = whole(o); shield(M, q[:0] or side(o, 1), 18.4, 19.5, every=1.0); shield(M, side(o, -1), 18.4, 19.5, every=1.0); lines_on(M, [(-1.6, 2.4), (1.6, 2.4)], 18.5, every=1.0)
    for s in (1, -1): flagbag(M, s*1.75, 18.5, 5.9, 1.5); M.rod((s*.3, 16.6, MZ), (s*2.4, 18.4, 4.2), .06, 7, 'grey'); lamp60(M, s*2.2, 18.5, 3.7, s*2.0); M.beam((s*2.4, 18.3, 6.8), (s*2.5, 18.3, 8.2), .2, .24, 'grey')
    a = smooth([(1.1, 2.0), (2.6, 2.5), (3.7, 4.0), (3.9, 6.0), (3.6, 8.0), (2.9, 9.0)], 3); v = 23.95; deck_plate(M, mirror(a), v, .1)
    for s in (1, -1): q = side(a, s); shield(M, q, v-.1, v+1.0, every=.95); plated(M, q, v-.06, v+.94, 1.3); [bracket(M, (s*.3, z), (s*3.4, z), v-.1, .95, .06) for z in (3.9, 5.0)]; M.beam((s*1.9, v-.25, 5.0), (s*1.9, v-.25, 9.6), .16, .3, 'grey'); M.rod((s*.3, 21.6, MZ), (s*2.8, v-.1, 5.6), .06, 7, 'grey'); M.lathe([(.7, 0), (.7, .04)], s*2.1, v, 6.3, 'y', 30, 'grey')
    lines_on(M, [(-1.1, 2.0), (1.1, 2.0)], v, every=1.0)
    # the arms out from that platform with the manoeuvring lights
    for s in (1, -1): M.beam((s*3.5, v-.2, 6.2), (s*5.2, v-.2, 6.6), .12, .14, 'grey'); M.box(.55, .5, .5, s*5.3, v+.05, 6.65, .05, 'dark'); M.cube(.03, .3, .3, s*5.6, v+.05, 6.65, 'glass')
    # her crosstree platform high up the mast: a lattice of arms, the lookout's box
    v = 32.2; M.prism([(.8, MZ-1.0), (.8, MZ+1.0), (-.8, MZ+1.0), (-.8, MZ-1.0)], v-.06, v, 'dark'); shield(M, [(.8, MZ-1.0), (.8, MZ+1.0), (-.8, MZ+1.0), (-.8, MZ-1.0)], v-.06, v+1.05, closed=True, every=1.0)
    for s in (1, -1):
        for z in (MZ-.35, MZ+.35): M.tube([(s*.8, v-.02, z), (s*6.6, v+.1, MZ+(z-MZ)*.3)], .05, 6, 'grey'); M.tube([(s*.4, v-1.1, MZ), (s*3.6, v-.36, z), (s*6.4, v+.04, MZ)], .04, 5, 'grey')
        for k in range(6): x = 1.5+k*.85; w = .35*(1-.7*x/6.6); M.rod((s*x, v+.02, MZ-w), (s*x, v+.02, MZ+w), .02, 4, 'grey'); M.rod((s*x, v+.02, MZ), (s*(x+.4), v-.95+.15*x, MZ), .022, 4, 'grey')
        for x in (2.2, 3.6, 5.0, 6.3): M.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], s*x, v-.03, MZ, 'y', 8, 'dark')
        whip9(M, s*6.4, v+.1, MZ, 2.6)
    yard_on(M, 41.2, MZ, 5.9, .08); yard_on(M, 45.6, MZ, 2.6, .05, drops=(.5, .9))
    for y in (33.8, 35.4, 37.0): [M.box(.24, .34, .24, q*.32, y, MZ, .03, 'dark') for q in (-1, 1)]; M.beam((-.32, y-.1, MZ), (.32, y-.1, MZ), .06, .06, 'grey')
    M.lathe([(.1, 0), (.22, .1), (.24, .3), (.12, .46), (0, .5)], 0, 47.5, MZ, 'y', 14, 'dark'); [M.lathe([(.05, 0), (.15, .1), (.16, .3), (.1, .42), (0, .44)], s*5.7, 41.3, MZ, 'y', 12, 'glass') for s in (1, -1)]


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); N = 56
    for zc, yb, yr, yt in ((-4.5, FA, 22.7, 25.4), (-18.9, HC, 21.4, 24.1)):
        a = lambda y: lerp(2.72, 2.55, (y-yb)/(yr-yb)); b = lambda y: lerp(3.82, 3.6, (y-yb)/(yr-yb)); ring = lambda y, k=1.0, e=0.0: [(x*k+e*x/a(y), y, zc+q*k+e*q/b(y)) for x, q in oval(a(y), b(y), N, .32)]
        if yb == HC:                                                                                                                                      # the after one's foot swells out aft over her uptakes
            sw = lambda t: [(x*(1+.12*t), HC+2.6*(1-t)**1.6, zc+q*(1+.1*t)-(1.9*t if q < 0 else 0)*abs(q)/3.8) for x, q in oval(a(yb), b(yb), N, .32)]; A.loft([sw(1), sw(.85), sw(.65), sw(.4), sw(.2), sw(0)], 'grey', caps=False); A.tube(sw(1), .05, 6, 'grey', closed=True)
        else: A.loft([ring(yb-.02, 1.05), ring(yb+.55, 1.05), ring(yb+.75, 1.0)], 'grey', caps=False); A.tube(ring(yb+.55, 1.052), .035, 5, 'grey', closed=True)
        lv = [lerp(yb+(2.55 if yb == HC else .7), yr, i/6) for i in range(7)]; A.loft([ring(y) for y in lv], 'grey', caps=False)
        for y in lv[1:-1]: A.tube(ring(y, 1, .006), .026, 5, 'grey', closed=True)
        for i in range(0, N, 4): A.tube([ring(y, 1, .006)[i] for y in (lv[0], yr-.3)], .02, 4, 'grey')
        A.loft([ring(yr-.3), ring(yr-.12, 1, .16), ring(yr, 1, .2), ring(yr+.08, 1, .16), ring(yr+.08, .9)], 'grey', caps=False); A.tube(ring(yr-.02, 1, .2), .055, 6, 'grey', closed=True)                                                           # the collar round its mouth
        # the cap: a hood that slants up from its after edge, rounded over, plumb in front, open behind over the uptakes
        ca, cb = 2.22, 3.2; H = yt-yr; zt = lambda q: min(1, max(0, (q+cb)/(2*cb*.86)))**.62; hood = lambda y0, k: [(x*k, y0, zc+q*k) for x, q in oval(ca, cb, N, .25)]
        lip = [(x*(.985-.1*zt(q)), yr+.1+(H-.1)*zt(q)*(1-.06*(abs(x)/ca)**2.4), zc+q*.985-.12*zt(q)) for x, q in oval(ca, cb, N, .25)]; inn = [(x*.955, y-.04, zc+(z-zc)*.955) for x, y, z in lip]; lowr = [(x*.9, yr+.12, zc+(z-zc)*.9) for x, y, z in lip]
        md = [tuple(lerp(p, q, .55) for p, q in zip(u, v)) for u, v in zip(hood(yr+.02, 1.0), lip)]; A.loft([hood(yr-.05, 1.0), hood(yr+.12, 1.0), md, lip], 'black', caps=False); A.loft([lip, inn, lowr], 'black', caps=False); A.add([(x, y, z) for x, y, z in lowr], [tuple(range(N))[::-1]], 'black') if False else A.prism([(x, z) for x, _, z in lowr], yr+.05, yr+.12, 'black', bottom=False); A.tube(lip, .05, 6, 'black', closed=True)
        top = lambda q: yr+.1+(H-.1)*zt(q)
        for e in (-1.1, 0, 1.1): A.tube([(e, top(q)-.12, zc+q*.95) for q in (-2.9, -1.6, -.4, .9, 2.1, 3.0)], .045, 5, 'black')                                                                                                        # bars over the opening
        for q in (-1.9, -.7, .6, 1.9): w = ca*math.sqrt(max(0, 1-(abs(q)/cb)**2.4))*.9; A.beam((-w, top(q)-.16, zc+q*.95), (w, top(q)-.16, zc+q*.95), .05, .1, 'black')
        at = lambda i, y, e: ring(y, 1, e)[i % N]
        for i, r_, y1 in ((12, .13, yr+1.0), (16, .13, yr+1.0), (9, .1, yr-1.2), (19, .1, yr-1.2), (40, .16, yr+.9), (44, .16, yr+.9), (37, .11, yr-.8), (47, .11, yr-.8), (42, .09, yr-2.2)):                                                 # steam pipes up her fore and after faces
            pts = [at(i, y, r_+.04) for y in (lv[0]+.02, lerp(lv[0], yr, .4), lerp(lv[0], yr, .75), min(y1, yr-.35))]
            if y1 > yr: pts += [at(i, yr-.1, r_+.28), at(i, y1, r_+.28)]
            A.tube(pts, r_, 10, 'grey'); [A.box(r_*2+.1, .06, r_*2+.12, *at(i, lerp(lv[0], yr, t), r_*.7), .01, 'grey') for t in (.2, .5, .8)]; A.ring(r_+.01, .022, *pts[-1], 'y', 10, 4, 'black')
        for s, i in ((1, 0), (-1, 28)):
            for k in range(int((yr-.5-lv[0])/.36)): y = lv[0]+.3+.36*k; p, m = at(i, y, 0), at(i, y, .13); A.tube([(p[0], y, p[2]-.2), (m[0], y, m[2]-.2), (m[0], y, m[2]+.2), (p[0], y, p[2]+.2)], .016, 4, 'rail')
            p = at(i, yr-2.6, .0); A.push(T(p[0], p[1], p[2]-1.4) @ RY(s*pi/2)); A.box(.8, .6, .08, 0, 0, .03, .03, 'grey'); A.cube(.6, .05, .1, 0, .2, .08, 'grey'); A.pop()
            q = at(i, yr-.9, .5); A.lathe([(.05, 0), (.06, .12), (.1, .2), (.22, .5), (.24, .52), (.2, .48), (0, .3)], q[0]-s*.45, q[1], q[2]+1.2, 'x' if s > 0 else '-x', 16, 'brass')                                                       # sirens


# ---- the lamps' bridge on the fore side of her after funnel, on its two legs ----------------------------------------------------------------------------
def lamp_bridge(out):
    A = P('Lamp_Bridge'); out.append(A); v = 18.15; o = smooth([(2.4, -17.4), (3.5, -17.0), (3.7, -15.6), (3.6, -14.3), (2.7, -13.4), (.8, -13.2)], 3); deck_plate(A, mirror(o), v, .1); q = whole(o); shield(A, q, v-.1, v+1.0, every=1.0); plated(A, q, v-.06, v+.94, 1.35)
    for s in (1, -1):
        A.tube([(s*3.0, HC, -11.6), (s*2.6, v-.12, -14.0)], .15, 10, 'grey'); A.tube([(s*3.0, HC, -14.6), (s*2.9, v-.12, -15.6)], .12, 9, 'grey'); A.lathe([(.7, 0), (.7, .04)], s*2.15, v, -15.0, 'y', 30, 'grey')
        ys = [lerp(HC, v-.2, t) for t in (.22, .48, .74)]; g = lambda y: (lerp(3.0, 2.6, (y-HC)/(v-HC)), lerp(-11.6, -14.0, (y-HC)/(v-HC))); h = lambda y: (lerp(3.0, 2.9, (y-HC)/(v-HC)), lerp(-14.6, -15.6, (y-HC)/(v-HC)))
        for i, y in enumerate(ys): a, b = g(y), h(y); A.rod((s*a[0], y, a[1]), (s*b[0], y, b[1]), .06, 6, 'grey'); c = h(ys[i+1]) if i < 2 else (2.9, -15.5); A.rod((s*a[0], y, a[1]), (s*c[0], ys[i+1] if i < 2 else v-.2, c[1]), .045, 6, 'grey')
        A.box(.3, .3, 2.4, s*2.5, v-.28, -15.0, .03, 'grey'); A.locker(s*.8, v, -13.7, .9, .7, .45, 0, 'grey')
    for y in (HC+2.0, HC+4.4): t = (y-HC)/(v-HC); x, z = lerp(3.0, 2.6, t), lerp(-11.6, -14.0, t); A.rod((-x, y, z), (x, y, z), .06, 6, 'grey'); A.rod((-x, y, z), (lerp(3.0, 2.6, t+.25), y+2.0, lerp(-11.6, -14.0, t+.25)), .04, 5, 'grey')
    # the gangway from it to the fore funnel, on a light truss
    z0, z1 = -13.2, -8.25; A.prism([(.6, z0), (.6, z1), (-.6, z1), (-.6, z0)], v-.06, v, 'dark'); [A.beam((s*.6, v-.12, z0), (s*.6, v-.12, z1), .06, .16, 'grey') for s in (1, -1)]; [lines_on(A, side([(.6, z0), (.6, z1)], s), v, every=1.1) for s in (1, -1)]; [A.rod((s*.55, v-.15, lerp(z0, z1, .3)), (s*.3, v-1.6, -8.25), .035, 5, 'grey') for s in (1, -1)]
    A.rungs(0, HC+.2, v, -14.98, 'z-', .4, .33, .1) if False else None


# ---- her directors ----------------------------------------------------------------------------------------------------------------------------------
def directors(out):
    A = P('Directors'); out.append(A)
    for s in (1, -1):
        x, z = 7.6, -10.3; round_(A, s*x, z, [(1.9, FA), (1.9, FA+.12), (1.35, FA+.45), (1.02, FA+1.2), (.98, 14.7), (1.15, 15.4), (1.62, 15.95), (1.72, 16.0), (1.72, 16.06), (0, 16.06)], 44, beads=((1.0, 14.1), (1.72, 16.0))); director90(A, s*x, 16.06, z, s*pi/2)
        with A.at(T(s*x, 0, z) @ RY(s*2.4)): A.door(0, FA+.12, 1.02, 'z+', .56, 1.5) if False else A.rungs(0, FA+.5, 15.6, 1.0, 'z+', .36, .33, .16)
        director152(A, s*5.75, 15.9, 13.9, s*pi/2)
        c = ring_of(s*x, z, 2.25, .0, 2*pi, 32); A.prism(c, 15.9, 15.96, 'dark'); stanchions(A, [(a, 15.96, b) for a, b in c+c[:1]], h=.9, wires=2, every=1.2)


# ---- her after tower: a column on a flared foot, a round house corbelled out of it, the lamps, the pole over all --------------------------------------------
AZ = -31.3
def after_tower(out):
    B = P('After_Tower'); out.append(B); B.crease = 28; n = 52
    B.lathe([(3.1, HC-.02), (2.75, HC+.35), (2.4, HC+1.1), (2.2, HC+2.2), (2.2, 13.6), (2.35, 13.75), (2.75, 14.1), (2.75, 15.75), (3.0, 16.0), (3.25, 16.35), (3.25, 18.1), (3.2, 18.2), (0, 18.2)], 0, 0, AZ, 'y', n, 'grey'); [B.ring(r+.012, .03, 0, y, AZ, 'y', n, 5, 'grey') for r, y in ((2.2, HC+2.4), (2.75, 14.15), (2.75, 15.7), (3.25, 16.4), (3.25, 18.05))]
    for a in [2*pi*(k+.5)/12 for k in range(12)]: B.push(T(0, 0, AZ) @ RY(a)); B.cube(.14, 1.5, .02, 0, 14.93, 2.752, 'grey'); B.cube(.14, 1.6, .02, 0, 17.23, 3.252, 'grey'); B.pop()
    for s in (1, -1):
        for a in (.0, .55, 1.1, 1.65, 2.2, 2.75): B.push(T(0, 0, AZ) @ RY(s*a+.13)); B.port(0, 17.35, 3.25, 'z+', .16); B.port(0, 15.0, 2.75, 'z+', .15) if a in (.55, 1.65, 2.75) else None; B.pop()
        with B.at(T(0, 0, AZ) @ RY(s*1.35)): B.door(0, HC+1.0+.4, 2.24, 'z+', .66, 1.6)
        with B.at(T(0, 0, AZ) @ RY(s*2.55)): B.rungs(0, HC+1.2, 13.6, 2.22, 'z+', .38, .33, .12)
    # its open top: a platform that runs out ahead with the lamps on it and out abaft with the rangefinder
    v = 18.65; o = smooth([(1.0, AZ-4.4), (2.0, AZ-3.8), (2.6, AZ-2.6), (3.5, AZ-1.8), (3.7, AZ+.4), (3.7, AZ+2.4), (3.3, AZ+3.5), (1.4, AZ+3.9)], 3); B.prism([(x, z) for x, z in cir(2.9, AZ, n)], 18.1, v-.1, 'grey', top=False, bottom=False); deck_plate(B, mirror(o), v, .1); q = whole(o); shield(B, q, v-.1, v+1.02, every=1.0); plated(B, q, v-.06, v+.96, 1.35); lines_on(B, [(-1.0, AZ-4.4), (1.0, AZ-4.4)], v, every=1.0)
    for s in (1, -1):
        for x, z in ((3.4, AZ+2.2), (3.4, AZ-.6), (2.2, AZ-3.2), (1.6, AZ+3.6)): u = Vector((x, 0, z-AZ)).normalized(); bracket(B, (s*u.x*2.9, AZ+u.z*2.9), (s*x, z), v-.1, .75, .05)
        B.lathe([(.7, 0), (.7, .04)], s*2.2, v, AZ+2.3, 'y', 30, 'grey'); glasses(B, s*3.0, v, AZ-.6, s*1.6); glasses(B, s*2.0, v, AZ-2.9, s*2.4); voicepipes(B, s*2.9, v, AZ+.6, -s*pi/2, 2, .9)
    rf15(B, 0, v, AZ-3.4, pi, 3.0)
    # the mast through it: a thick post with its lantern boxes, the crosstree, the topmast
    z = AZ-.4; pole(B, (0, v, z), (0, 25.4, z), lambda y: .5 if y < 22 else .42); B.lathe([(1.0, v), (1.0, v+.9), (.75, v+1.3), (.5, v+1.5)], 0, 0, z, 'y', 28, 'grey')
    for y, w in ((21.6, 1.5), (23.3, 1.3)): B.lathe([(w*.5, y-.35), (w*.72, y-.05), (w*.72, y), (0, y)], 0, 0, z, 'y', 24, 'grey'); shield(B, ring_of(0, z, w*.72, 0, 2*pi, 20)[:20], y-.05, y+.8, closed=True, every=.9)
    B.lathe([(.5, 25.2), (.62, 25.3), (.62, 25.75), (.5, 25.8), (0, 25.8)], 0, 0, z, 'y', 22, 'grey'); yard_on(B, 25.0, z, 3.0, .07); pole(B, (0, 25.7, z), (0, 32.7, z), lambda y: lerp(.15, .06, (y-25.7)/7)); yard_on(B, 31.1, z, 2.7, .055, drops=(.45, .85)); B.rungs(0, v+1.5, 25.0, z-.46, 'z-', .36, .33, .12)
    for s in (1, -1): B.rod((s*.5, 23.4, z), (s*2.4, 25.0, z), .035, 5, 'grey'); lamp60(B, s*.0, 21.6, z, 0) if False else None; B.box(.4, .45, .4, s*.0+s*.62, 24.4, z+.1, .04, 'dark')
    B.lathe([(.06, 0), (.16, .1), (.16, .3), (.08, .42), (0, .44)], 0, 32.7, z, 'y', 12, 'dark'); B.tube([(0, 26.6, z), (0, 29.4, z-2.6)], .05, 6, 'wood')                                                                                       # her ensign's gaff


# ---- her boats, the post and the boom that lift them ------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*1.75, HC, -40.2, 9.4, .55); seabee(A, s*1.75, HC+.5, -40.2, 9.8, 2.5, 1.5, 0.0) if s > 0 else us.launch(A, s*1.75, HC+.5, -40.2, 9.8, 2.6, 1.5, cover=True)
        z, x = -30.6, 0; K_.davit_boat(A, s, fr(-31.0), True, 7.6, -.5); K_.davit_boat(A, s, fr(-41.4), s > 0, 7.6, -.5)
    # the post at the after end of the house, square at its foot, the boom laid ahead over the boats
    z = -46.4; A.box(1.3, .5, 1.3, 0, HC+.24, z, .06, 'grey'); A.lathe([(.48, 0), (.48, .3), (.4, .4), (.38, 5.4), (.5, 5.5), (.5, 5.8), (.3, 5.95), (0, 6.0)], 0, HC+.4, z, 'y', 28, 'grey'); [A.ring(.41, .03, 0, HC+y, z, 'y', 24, 5, 'grey') for y in (2.0, 3.6, 5.0)]; A.rungs(0, HC+.7, 15.6, z-.39, 'z-', .36, .33, .12)
    a, b = Vector((0, 11.4, z+.5)), Vector((0, 14.6, z+11.4)); n = 11
    for x, y in ((-.26, .22), (.26, .22), (-.26, -.22), (.26, -.22)): k = .45; A.tube([tuple(a+Vector((x, y, 0))), tuple(b+Vector((x*k, y*k, 0)))], .045, 6, 'grey')
    for i in range(n): t0, t1 = i/n, (i+1)/n; w0, w1 = .26*(1-.55*t0), .26*(1-.55*t1); p0, p1 = a.lerp(b, t0), a.lerp(b, t1); d = 1 if i % 2 else -1; [A.rod((p0.x+q*w0, p0.y-d*w0*.85, p0.z), (p1.x+q*w1, p1.y+d*w1*.85, p1.z), .022, 4, 'grey') for q in (-1, 1)]; [A.rod((p0.x-d*w0, p0.y+q*w0*.85, p0.z), (p1.x+d*w1, p1.y+q*w1*.85, p1.z), .02, 4, 'grey') for q in (-1, 1)]
    A.cyl(.26, .2, 0, b.y-.05, b.z, 'x', 18, .02, 'dark'); [A.rod((q*.06, b.y-.2, b.z), (q*.05, 12.9, b.z), .014, 4, 'rail') for q in (-1, 1)]; A.box(.2, .36, .2, 0, 12.75, b.z, .03, 'dark'); [A.rod((q*.2, 15.95, z), (q*.08, b.y+.1, b.z), .02, 4, 'rail') for q in (-1, 1)]; A.lathe([(.5, 0), (.5, .1), (.28, .2), (.28, .75), (.5, .85), (.5, .95), (0, .95)], 1.5, HC, z+.1, 'y', 22, 'grey')


# ---- the gear along her weather deck ----------------------------------------------------------------------------------------------------------------------------
def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((13.2, 24.6, .4, .9), (8.6, 24.0, .42, .95), (14.2, 15.0, .36, .85), (13.9, -17.8, .38, .85), (9.0, -25.4, .42, .95), (13.0, -26.4, .38, .85), (9.2, -31.8, .4, .9), (12.0, -36.2, .42, .95), (8.8, -42.6, .4, .9), (12.8, -45.4, .38, .85), (7.4, -52.4, .36, .85), (13.0, -57.4, .4, .9), (9.4, -61.2, .4, .9), (11.6, -65.4, .38, .85), (4.6, -67.2, .4, .9)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((9.6, -28.4, 1.0, 1.4), (12.2, -20.4, .95, 1.4), (13.2, -49.6, .95, 1.4), (12.2, -61.8, 1.0, 1.5), (13.2, 18.2, .95, 1.4)): hatch(A, s*x, U(x, z), z, w, l) if (x, z) != (13.2, -49.6) else None
        for x, z in ((14.4, 8.0), (14.6, -4.4), (13.4, -23.6), (12.6, -59.4), (14.0, 26.4)): hosereel(A, s*x, U(x, z), z, s*pi/2, .46, .68) if ME(z)-x > .7 else None
        for x, z in ((8.0, -37.0+.9), (13.4, -33.8+.0), (12.4, -63.4)): A.box(1.5, .95, .75, s*x, U(x, z)+.48, z, .05, 'grey', RY(pi/2)) if x != 8.0 else None
        cowl(A, s*8.4, U(8.4, -45.6), -45.6, pi, .36, 1.9); cowl(A, s*9.2, U(9.2, 25.8), 25.8, 0, .36, 1.9); cable_drum(A, s*9.6, U(9.6, -39.2), -39.4, 0, .72, 1.1); raft_flat(A, s*9.4, U(9.4, -35)+.22, -35.6, 1.5, 2.9, .17); raft_flat(A, s*8.7, U(9, -64)+.22, -64.6, 1.6, 3.0, .17)
    K_.lines(A, fr(23.6), fr(-26.4), 1.8); K_.lines(A, fr(-46.6), fr(-68.2), 1.8); K_.gear(A, tuple(fr(z) for z in (12.4, -9.6, -24.2, -46.4, -63.0)), tuple(fr(z) for z in (15.4, -12.8, -58.8)), (), nets=(), rafts=())
    # the rail across the break of her deck, the ladders down it
    e = ME(ZB+.2)-.2; v = U(0, ZB+.2); lines_on(A, [(-e, ZB+.16), (-8.2, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(-6.9, ZB+.16), (6.9, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(8.2, ZB+.16), (e, ZB+.16)], lambda x, z: U(x, z), every=1.5)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------------------------
Q = lambda x, z: MD(x, z)
CZ, CV = -105.4, 5.2                                                                    # her catapult's turntable: where it stands, the top of its drum
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; xs = [lerp(-1, 1, i/16) for i in range(17)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in xs]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')                 # the wall her deck is cut down at, its stiffeners
    for x in (-13.0, -9.6, -6.4, -1.6, 1.6, 6.4, 9.6, 13.0): A.cube(.14, L.upper_y(ZB)-L.main_y(ZB)-.3, .025, x, (L.upper_y(ZB)+L.main_y(ZB))/2+.1, ZB-.01, 'grey')
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .06, 6, 'grey')
    for s in (1, -1):
        A.stairs((s*7.55, Q(7.5, ZB-2.4), ZB-2.5), (s*7.55, U(7.5, ZB+.2), ZB+.05), 1.0)
        for x in (3.4, 5.6, 10.0, 12.0): A.port(s*x, Q(x, ZB-.5)+1.55, ZB-.01, 'z-', .17)
        for x in (4.5, 11.0): A.door(s*x, Q(x, ZB-.5)+.14, ZB-.01, 'z-', .74, 1.64)
        A.rungs(s*9.0, Q(9, ZB-.5)+.3, U(9, ZB+.2)-.1, ZB, 'z-', .42, .33, .11)
        x, z, _, _ = A20[4]; A.lathe([(.82, -.02), (.82, .05), (0, .05)], s*x, Q(x, z)-.02, z, 'y', 28, 'grey'); shield(A, ring_of(s*x, z, 1.75, 0, 2*pi, 26)[:26], Q(x, z)-.06, Q(x, z)+1.0, closed=True, every=1.1); ready_box(A, s*(x-2.5), Q(x-2, z), z, 1.0, .8, .5, s*pi/2)
        for x, z, r, h in ((10.4, -76.0, .4, .9), (4.4, -77.2, .42, .9), (8.8, -80.4, .38, .85), (5.0, -84.2, .4, .9), (8.6, -87.4, .38, .85), (3.6, -89.8, .4, .85), (6.6, -93.8, .38, .85), (5.2, -99.0, .36, .8), (3.6, -110.8, .34, .75)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((10.0, -83.4, 1.0, 1.4), (2.0, -73.6, 1.1, 1.6), (6.2, -90.0, 1.0, 1.5), (6.8, -97.0, .95, 1.3)): hatch(A, s*x, Q(x, z), z, w, l)
        for x, z in ((9.8, -90.0), (8.4, -78.2+.0), (6.4, -103.6)): hosereel(A, s*x, Q(x, z), z, s*1.4, .44, .66) if x != 8.4 else None
        for z, k in ((-113.4, .7),): x = 2.9; v = Q(x, z); A.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*x, v, z, 'y', 32, 'grey')
        A.box(1.6, .9, .7, s*8.6, Q(8.6, -86)+.46, -84.2, .05, 'grey', RY(pi/2)) if False else None; raft_flat(A, s*9.6, Q(9.6, -79)+.22, -78.8, 1.6, 3.0, .17)
    for z, w, l in ((-81.4, 2.0, 2.6),):                                                                                                                          # a skylight, the plate's two square hatches
        v = Q(0, z); A.prism(mirror([(w/2, z-l/2), (w/2, z+l/2)]), v-.05, v+.7, 'grey', bottom=False); [A.push(T(q*w*.25, v+.86, z) @ RZ(-q*.42)) or A.box(w*.52, .06, l*.96, 0, 0, 0, .01, 'grey') or A.pop() for q in (-1, 1)] if False else None
        for q in (-1, 1): A.push(T(q*w*.25, v+.86, z) @ RZ(-q*.42)); A.box(w*.56, .06, l*.98, 0, 0, 0, .01, 'grey'); [A.cube(w*.4, .02, .5, 0, .035, e, 'glass') for e in (-.8, 0, .8)]; A.pop()
        for q in (-1, 1): A.side([(z+q*l*.47-.04, v+.68), (z+q*l*.47+.04, v+.68), (z+q*l*.47+.04, v+1.1), (z+q*l*.47-.04, v+1.1)], .5, 0, mat='grey')
    hatch(A, 0, Q(0, -88.6), -88.6, 1.6, 1.6)
    K_.lines(A, fr(ZB-.6), fr(-112.6), 1.8); K_.gear(A, tuple(fr(z) for z in (-74.6, -87.2, -99.6, -110.2)), tuple(fr(z) for z in (-77.8, -96.4, -107.4)), (), nets=(), rafts=())
    q = [(x, z) for x, z in [(ME(z)-.12, z) for z in (-112.6, -115.0, -117.0, -118.6, -119.6)]]+[(0, -120.1)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -119.8))-.01, every=1.3)
    v = Q(0, -118.6); A.tube([(-.5, v, -118.4), (-.5, v+6.4, -119.4)], .055, 8, 'grey'); A.lathe([(.09, 0), (.09, .1), (0, .14)], -.5, v+6.4, -119.4, 'y', 10, 'grey'); [A.rod((-.5+q*.5, v, -117.4), (-.5, v+2.2, -118.7), .028, 5, 'grey') for q in (-1, 1)]


def catapult_seat(out):
    A = P('Catapult_Seat'); out.append(A); v = Q(0, CZ); A.lathe([(2.3, v-.25), (2.3, v+.12), (2.05, v+.2), (1.75, v+.3), (1.7, CV-.32), (1.95, CV-.2), (1.95, CV), (0, CV)], 0, 0, CZ, 'y', 52, 'grey'); A.ring(1.97, .035, 0, CV-.06, CZ, 'y', 52, 5, 'grey'); A.bolts(28, 2.17, 0, v+.12, CZ, r=.03)
    for k in range(10): A.push(T(0, 0, CZ) @ RY(2*pi*(k+.5)/10)); A.side([(1.7, v+.25), (2.2, v+.15), (1.7, CV-.35)], .05, 0, mat='grey'); A.pop()
    R = 9.6; q = [(R*math.sin(a), CZ+R*math.cos(a)) for a in [lerp(-.5, .5, i/20) for i in range(21)]]; A.tube([(x, Q(x, z)+.05, z) for x, z in q], 1, mat='grey', sq=(.16, .1))                                                                      # the rail its fore end runs on


# ---- the crane at her stern: a post in its bearing, a long lattice jib laid ahead over the catapult -------------------------------------------------------------------------
def stern_crane(out):
    A = P('Stern_Crane'); out.append(A); x0, z0 = 1.9, -116.9; v = Q(x0, z0); A.lathe([(.95, v-.2), (.95, v+.1), (.7, v+.2), (.62, v+.9), (.7, v+1.0), (.7, v+1.12), (0, v+1.12)], x0, 0, z0, 'y', 30, 'grey'); A.bolts(14, .84, x0, v+.1, z0, r=.028)
    A.lathe([(.42, v+1.1), (.36, v+3.6), (.24, v+7.4), (.3, v+7.5), (.3, v+7.75), (0, v+7.8)], x0, 0, z0, 'y', 22, 'grey'); a, b = Vector((x0, v+1.9, z0+.4)), Vector((x0-2.5, v+17.2, z0+7.3)); n = 15; u = (b-a).normalized(); s_ = u.cross(Vector((0, 1, 0))).normalized(); w_ = s_.cross(u); K = lambda t: (.12+.34*math.sin(pi*min(1, .12+t*.88)))*.9
    c = lambda t, i: a+(b-a)*t+s_*(K(t)*(1 if i in (0, 1) else -1))+w_*(K(t)*.8*(1 if i in (0, 3) else -1))
    for i in range(4): A.tube([tuple(c(t/n, i)) for t in range(n+1)], .05, 6, 'grey')
    for k in range(n):
        for i in range(4): j = (i+1) % 4; (A.rod(tuple(c(k/n, i)), tuple(c((k+1)/n, j)), .024, 4, 'grey') if (k+i) % 2 else A.rod(tuple(c(k/n, j)), tuple(c((k+1)/n, i)), .024, 4, 'grey')); A.rod(tuple(c(k/n, i)), tuple(c(k/n, j)), .022, 4, 'grey')
    for q in (-1, 1): A.rod((x0+q*.12, v+7.6, z0), tuple(b+s_*q*.1+w_*.1), .022, 4, 'rail')
    A.cyl(.3, .16, b.x, b.y-.05, b.z, 'x', 20, .02, 'dark'); [A.rod((b.x+q*.05, b.y-.3, b.z), (b.x+q*.05, b.y-2.6, b.z), .014, 4, 'rail') for q in (-1, 1)]; A.lathe([(0, 0), (.14, .06), (.16, .2), (.1, .34), (0, .36)], b.x, b.y-2.95, b.z, 'y', 14, 'dark')
    A.box(1.1, .9, 1.0, x0+1.7, Q(x0+1.6, z0)+.48, z0+1.9, .06, 'grey'); A.cyl(.3, 1.3, x0+1.7, Q(x0+1.6, z0)+.95, z0+1.9, 'x', 18, .02, 'dark'); A.locker(x0-2.6, Q(0, z0), z0+.6, 1.0, .8, .5, 0, 'grey')


# ---- her wires ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.018: R.rod(a, b, r, 4, 'rail'); az = AZ-.4
    for s in (1, -1):
        w((s*5.6, 41.2, MZ), (s*2.6, 31.1, az)); w((s*3.6, 41.2, MZ), (s*1.6, 31.1, az)); w((s*5.6, 41.2, MZ), (s*2.2, FA+AH, 6.0)); w((s*4.4, 41.2, MZ), (s*2.4, 19.6, 5.0)); w((s*2.6, 45.6, MZ), (s*5.8, 41.2, MZ)); w((s*2.6, 31.1, az), (s*3.4, HC, -45.6)); w((s*5.0, 41.2, MZ), (s*2.0, U(2, 100)+.1, 100.6)) if False else None
        w((s*.1, 44.0, MZ), (s*5.8, FA, 5.8)); w((s*.1, 30.4, az), (s*6.4, HC, -36.4)); w((s*6.2, 32.2, MZ), (s*5.35, 31.6, TZ-2.0))
    w((0, 46.6, MZ), (0, 32.0, az))


PARTS = (underwater, belt, on_side, stripes, forecastle, house_, barbettes, gun_seats, platform_a, tower_foot, bridge, tower, foremast, funnels, lamp_bridge, directors, after_tower, boats, deck_gear, quarterdeck, catapult_seat, stern_crane, rigging)
