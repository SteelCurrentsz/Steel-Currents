"""Steel Currents: Naval Battles. KMS Hildebrand (Remodeled), a large cruiser of the Kriegsmarine's last plans that was never laid down, as the owner's pictures have her: a
battleship's eight 38 cm on a cruiser's hull, sixteen 12.8 cm in eight twins, two banks of four tubes in hollows in her sides, 5.5 cm twins on the roofs of Bruno and Caesar,
by her bridge, up her tower and round her mainmast, fourfold 3 cm and 2 cm all about her.

Her hull (hildebrand_lines.py), her bridge, tower, funnels, boats, masts and the gear on her decks were traced off five pictures through a solved camera each
(hildebrand_up.py draws what stands above her weather deck). She is the Hagen's younger sister: the belt's ledges, the hollows, the anchors, capstans and small gear are drawn
by hagen.py on this narrower hull. *Worked out*: her guns, which are the game's own. Metres: z from her middle, y from her waterline. Her big searchlights are the game's own
(shared/lampSeats.js), and so is her catapult's car."""
from contextlib import contextmanager
from common import *
from decks import Deck
from kriegsmarine import *
from parts import bilge_keel, rudder
import hannover as hv
import hagen as hg
import hagen_up
import hildebrand_up as up
from hannover_up import reel, chest, M_, rail_
from hildebrand_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .012; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; S2_ = (1, -1); DRT = 8.45
POCKET = (-4.15, 6.5, 2.7, 5.0); TUBES = (11.75, 2.73, 1.2)                # the hollows in her sides; where the tubes turn in them

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**hg.KINDS, 'dp128': (hv.less(.92, hg.km.KINDS['dp128'][0]), hg.km.KINDS['dp128'][1])}
TT = [(60.5, 6.65), (43.24, 9.61), (-52.55, 9.61), (-69.0, 6.3)]; RR = 5.2
S12 = [(10.9, 18.0, None, 0), (10.9, 9.4, 7.7, 0), (9.6, -34.4, 7.55, pi), (9.75, -42.8, None, pi)]
S55 = [(7.9, 17.7, 11.74), (3.5, 17.35, 24.62), (6.24, -24.6, 11.42), (5.4, -33.0, 11.35)]
S30 = [(9.5, 42.05, None, .5), (6.05, 34.3, up.DL+.03, .8), (10.75, 36.6, None, .9), (10.7, 29.0, None, pi/2), (6.2, 26.87, up.DT+.01, 1.2), (6.2, 23.47, up.DT+.01, 1.7), (4.83, -29.75, 11.86, 2.0)]
S20 = [(2.85, .45, 15.04, 2.5)]; S20X = [(3.9, -94.0, 2.7, 'P'), (-2.6, -93.7, -2.7, 'S')]; S20C = (0, -.35, 15.95)
up.GUNS.update({'dp128': S12, 'aa55': S55, 'aa30q': S30, 'aa20q': S20})
SEATS = [('t38c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t38c34f', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t38c34f', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t38c34', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, on(x, z)+.25 if v is None else v, z, a))
    for i, (x, z, v) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, v, z, sg*pi/2))
    for i, (x, z, v, a) in enumerate(S30): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.02, z, sg*a))
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, v+.02, z, sg*a))
    SEATS.append(('tt4n', f'Tubes_{s}', sg*TUBES[0], TUBES[1], TUBES[2], 0))
SEATS += [('aa20q', f'Vierling_{s}2', x, on(x, z)+.07, z, a) for x, z, a, s in S20X]+[('aa20q', 'Vierling_C', 0, S20C[2]+.02, S20C[1], pi)]
SHEET = {'main': ['t38c34a', 't38c34f', 't38c34'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('aa55', '5.5 cm Gerät 58 twin', 55, 1.2, 5500, 'aa55', (-.17, 1.57), ['Her 5.5 cm twins: four a side, by her bridge, up her tower, by her after funnel and abaft her mainmast. (Two more ride on', 'the roofs of Bruno and Caesar and are drawn with them.)'], 'dp'),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 2800, 'aa30', (-.17, 1.57), ['Fourteen fourfold 3 cm, from abreast Bruno to her mainmast.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 2000, 'aa20q', (-.17, 1.57), ['And five fourfold 2 cm, abaft her fore funnel and on her quarterdeck.'])]}
VIEWS = {**hg.VIEWS, 'mid': ((52, 34, 26), (0, 12, 2), 46), 'mid2': ((-50, 32, -46), (0, 12, -16), 44), 'fun': ((34, 38, -34), (0, 15, -8), 44), 'after': ((38, 32, -82), (0, 12, -40), 38), 'cat': ((34, 20, -2), (0, 8, -11), 44), 'tubes': ((40, 14, 14), (13, 6, 2), 30)}


HV = ('on', 'ME', 'MD', 'K_', 'L'); HG = HV+('FR', 'FEET', 'DRT', 'POCKET', 'TUBES', 'CORNER')
CORNER = .55
def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; keep = [(m, k, getattr(m, k)) for m, q in ((hv, HV), (hg, HG), (hagen_up, ('MD',))) for k in q]; [setattr(m, k, globals()[k]) for m, k, _ in keep]; out = []
    H = P('Hull'); L.shell(H, STATIONS, STERN, rows=48, camber=CAM, across=12, paint=lambda z: 'wood' if z < 123.4 else 'deck'); H.crease = 40; [hg.pierce(H, s) for s in S2_]; out.append(H)
    underwater(out); sides(out); hg.pockets(out); forecastle(out); barbettes(out); up.lower(out); up.bridge(out); up.tower(out); up.fore_funnel(out); up.after_funnel(out); up.waist(out); up.after(out); up.mainmast(out); deck_gear(out); quarterdeck(out); rigging(out)
    LAMPS.extend(up.LAMPS); [setattr(m, k, v) for m, k, v in keep]; return out, stand(out, SEATS, KINDS, crease_by={'t38c34f': 28, 't38c34a': 28, 't38c34': 28, 'dp128': 28})


# ---- below her waterline: three shafts, twin rudders before the middle screw and one abaft it ------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); Y = -6.75
    for s in S2_:
        hg.bossing(K, s*5.7, -58, -98.3, .7, lambda z, q: hg.roof(q, z)-.55, lambda u: lerp(hg.roof(5.7, -58)+.9, Y, min(1, u*1.35)**.8)); K.lathe([(.56, -3.2), (.68, -2.6), (.7, 0), (.7, .25), (.58, .42), (0, .42)], s*5.7, Y, -98.3, '-z', 30, 'hull')
    Y = -6.85; hg.bossing(K, 0, -88, -106.9, .62, lambda z, q: L.y(L.foot(FR(z)))+.1, lambda u: lerp(-7.75, Y, min(1, u*1.15)**1.3), .56, 1.9); K.lathe([(.46, -3.0), (.6, -2.4), (.62, 0), (.62, .7), (.46, 1.0), (0, 1.0)], 0, Y, -106.9, '-z', 28, 'hull')
    for s in S2_: rudder(K, [(-6.45, -102.8), (-4.9, -102.5), (-2.9, -102.4)], [(-6.45, -105.4), (-4.9, -106.1), (-2.9, -106.3)], .68, x=s*2.75); K.lathe([(.4, -3.4), (.4, -2.2)], s*2.75, 0, -103.8, 'y', 20, 'hull')
    rudder(K, [(-6.85, -111.5), (-4.8, -111.3), (-2.4, -111.2)], [(-6.85, -114.9), (-4.8, -115.7), (-2.4, -116.1)], .86, x=0); K.lathe([(.48, -2.9), (.48, -1.7)], 0, 0, -112.7, 'y', 20, 'hull')
    bilge_keel(K, L, -18.5, 35, y=lambda z: table([(-18.5, -6.3), (-5, -6.55), (10, -6.6), (22, -6.35), (35, -5.7)])(z), d=.85)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-125.7, 125.4, i/160) for i in range(161)]
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .055, 6, 'grey')
        hg.belt(F, s, -81.5, 70.0, lambda z: table([(-81.5, 4.7), (-60, 4.62), (20, 4.6), (48, 4.95), (70, 5.5)])(z), lambda z: table([(-81.5, .9), (0, .6), (70, .5)])(z)); hg.bower(F, s, 108.4, 112.7, 110.5, 105.4, 1.15, 1.9)
        for v, q in ((5.95, (112, 104.8, 102.2, 99, 94.9, 92.2, 89.8, 87.1, 83.6, 80.9, 77.3)), (4.18, (111.9, 110.3, 108.6, 107, 104.5, 102.2, 100.5, 98.7, 96.3, 94.6, 92.9, 90.4, 88.7, 87, 83.4, 80, 77.3, 74.7, 71.9)), (4.31, (-95, -97.6, -100.3, -106.2, -107.9, -110.4, -113.6, -116.1, -118.4, -119.9)), (1.06, (-94.8, -97.5, -100.1, -103.6, -105.9, -107.8, -110, -114, -115.6, -117.3))):
            [side_port(F, L, s, c, v, .115) for c in q]
        # the boom housed at her quarter, the rungs by it, a pair of spars hinged before it hanging to the water's edge
        q = [(s*(L.half(c, 3.41)+.28), 3.41, c) for c in [lerp(-102.8, -109, i/6) for i in range(7)]]; F.tube(q, .12, 10, 'canvas'); [F.cube(.5, .12, .16, a_-s*.2, b_-.16, c_, 'grey') for a_, b_, c_ in q[::3]]
        for z in (-97.5, -103.3, -109.5):
            for i in range(6): v = 4.95-.3*i; x = L.half(z, v); F.tube([(s*(x-.02), v, z-.22), (s*(x+.13), v, z-.22), (s*(x+.13), v, z+.22), (s*(x-.02), v, z+.22)], .018, 4, 'grey')
        k = (s*(L.half(-98.5, 4.4)+2.5), 1.15, -101.1)
        for v in (4.42, 2.15): x = L.half(-98.5, v); F.tube([(s*(x+.1), v, -98.5), k], .1 if v > 4 else .07, 9, 'canvas'); F.lathe([(.16, -.1), (.16, .1)], s*(x+.12), v, -98.5, 'z', 12, 'grey')
        for z in (36, 14, -18, -46): side_port(F, L, s, z, 1.9, .13)
    y = 5.9; z = L.z(L.stem((y+DRT)*FEET))
    with at_k(F, (0, y, z+.1), .62): hg.stem_anchor(F, y)
    hg.quarter_anchor(F, -122.2, 3.2)


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def bits(F, s, z):
    "her bollards, smaller than the Hannover's"
    with at_k(F, (s*(ME(z)-1.0), on(5, z), z), .66): hv.bollards(F, s, z)
@contextmanager
def at_k(F, c, k):
    "draws at `k` of its size about the point c"
    F.push(T(*c) @ Matrix.Diagonal((k, k, k, 1)) @ T(*[-v for v in c])); yield; F.pop()
def nose(F):
    "the round head of her stem: her deck's edge swells into a thick rolled lip where its two sides meet"
    zz = [116, 118, 120, 121.5, 122.7, 123.7, 124.5, 125.1, 125.5, 125.8]; q = [(max(ME(z), 0), z) for z in zz]+[(.12, 125.93)]; q = q+[(-x, z) for x, z in q[::-1]]; n = len(q); R = []
    for i, (x, z) in enumerate(q):
        a, b = q[max(0, i-1)], q[min(n-1, i+1)]; t = Vector((b[0]-a[0], 0, b[1]-a[1])).normalized(); w = Vector((t.z, 0, -t.x)); w = w if w.dot(Vector((x, 0, z-119))) > 0 else -w; r = lerp(.03, .36, max(0, (z-116)/9.9)**1.3); y = L.sheer(min(z, 125.9))+.03-r
        R.append([(x-w.x*r*.55+w.x*r*math.cos(u), y+r*math.sin(u), z-w.z*r*.55+w.z*r*math.cos(u)) for u in [2*pi*j/16 for j in range(16)]])
    hg.body_(F, R, 'grey')
def drum(F, x, z, v, t):
    "the drum a 12.8 cm twin stands on: plain, a flared lip, rungs up it, a lifebuoy on it"
    F.lathe([(2.85, on(x, z)-.25), (2.85, v-.5), (3.08, v-.25), (3.08, v-.1), (0, v-.1)], x, 0, z, 'y', 72, 'grey'); F.lathe([(2.88, on(x, z)-.25), (2.88, on(x, z)+.12), (2.85, on(x, z)+.12)], x, 0, z, 'y', 72, 'dark'); hg.ringbuoy_(F, x, v-1.1, z, 2.87, t*.6); F.push(T(x, 0, z) @ RY(t)); F.rungs(0, on(x, z)+.2, v-.4, 2.86, 'z+', .42, .33, .12); F.pop()
TUB = [(7.6, 39.2), (7.6, 44.9), (9.0, 45.9), (11.0, 44.6), (11.35, 41.2), (10.9, 39.3)]
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for s in S2_:
        hg.striped(F, s*2.9, 94.0, 'green' if s < 0 else 'red'); w = (s*2.9, 94.0); h = (s*2.85, 105.5); n = 40; F.cable([(lerp(h[0], w[0]+s*1.2, i/n), on(3, lerp(h[1], w[1]+.2, i/n))+.16, lerp(h[1], w[1]+.2, i/n)) for i in range(n+1)], .12)
        F.lathe([(.22, -.6), (.33, -.48), (.36, .1), (.28, .6), (0, .68)], s*1.9, on(2, 97.9)+.27, 97.9, 'z', 24, 'grey'); F.cable([(lerp(s*1.9, s*2.2, i/5), on(2, 96.5)+.34, lerp(97.1, 95.2, i/5)) for i in range(6)], .12)
        with at_k(F, (s*(ME(104.8)-.4), on(5, 104.8), 104.8), .62): hg.rollers(F, s, 104.8)
        bits(F, s, 95.4); bits(F, s, 76.0); bits(F, s, 50.5); [(F.tube([(s*(ME(z)-.5), on(5, z)+.06+(b+1)*.36, z+a*.36) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .065, 8, 'wood', closed=True)) for z in (100.05, 98.3)]; F.lathe([(0, -.2), (.2, 0), (0, .2)], s*(ME(99.2)-.7), on(5, 99.2)+.24, 99.2, 'y', 16, 'green' if s < 0 else 'red')
        for x, z in ((3.9, 84.9), (6.0, 73.0), (2.2, 88.8)): hv.scuttle(F, s*x, z)
        for x, z in ((8.4, 70.2), (10.0, 53.5)): mushroom(F, s*x, on(x, z), z, .3, .7)
        # the second, lower plate abreast Anton, swept out and aft
        q = [(s*lerp(4.0, 12.4, i/12), lerp(64.3, 56.0, i/12)) for i in range(13)]; h_ = lambda x: lerp(.5, .3, (abs(x)-4)/8.4); F.wall(q if s < 0 else q[::-1], lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+h_(a), .07); F.tube([(a, on(a, b)+h_(a), b) for a, b in q], .045, 6, 'grey'); [F.side([(b-.05, on(a, b)), (b-.05, on(a, b)+h_(a)-.05), (b-.5, on(a, b))], .04, a, mat='grey') for a, b in q[1:-1:2]]
        # the tub for the 3 cm abreast Bruno: a low many-sided screen open to the low house, a tall locker in its after inner corner
        q = M_(TUB, s); F.wall(q if s < 0 else q[::-1], lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+1.0, .08); F.tube([(a, on(a, b)+1.0, b) for a, b in q], .05, 6, 'grey'); F.box(.9, 2.0, 1.1, s*8.1, on(9, 38.8)+1.0, 38.75, .08, 'grey')
        for x, z, v, _ in S30: F.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, on(x, z), z, 'y', 32, 'grey') if v is None else None
        # barrels, reels and lockers along the low house
        for x, z in ((4.85, 49.9), (7.05, 33.0)): F.lathe([(.38, 0), (.44, .4), (.44, 1.5), (.36, 1.75), (.18, 1.82), (.18, 1.95), (0, 1.97)], s*x, on(x, z), z, 'y', 22, 'bronze')
        reel(F, s*7.95, on(8, 30.0), 30.0, .7, 1.1, 'z'); reel(F, s*8.0, on(8, 13.3), 13.3, .7, 1.1, 'z'); [chest(F, s*x, on(x, z), z, a, 1.3, .8, .9) for x, z, a in ((7.3, 46.9, .25*s), (7.75, 25.9, pi/2), (7.6, 31.7, pi/2), (7.95, 36.3, pi/2-.05*s))]
        x, z, v, _ = S12[1]; drum(F, s*x, z, v, s*1.55)
        for x, z, v, _ in S12: F.lathe([(1.9, on(x, z)-.08), (1.9, on(x, z)+.16), (0, on(x, z)+.16)], s*x, 0, z, 'y', 52, 'dark') if v is None else None
    hg.twin_drums(F, .3, 96.0); z = 102.7; F.box(.9, .1, 2.5, .3, on(0, z)+.04, z, .03, 'dark'); [F.lathe([(.38, .05), (.34, .12), (.34, .74), (.41, .82), (.41, .94), (.3, 1.0), (0, 1.0)], .3, on(0, z), z+e, 'y', 24, 'dark') for e in (-.72, .72)]
    hv.scuttle(F, -.5, 110.8, .9, 1.1); nose(F); F.cable([(lerp(-.2, -1.1, i/20), on(.5, lerp(121.6, 115.4, i/20))+.1, lerp(121.6, 115.4, i/20)) for i in range(21)], .08); chest(F, .3, on(0, 122.1), 122.1, pi/2, 1.2, .25, .3); hv.scuttle(F, 1.2, 82.4, 1.1, 1.3); hg.vents(F, 79.7); hg.breakwater(F, 88.3, 83.0)
    z = 124.9; y = on(0, z); F.tube([(0, y, z), (0, 13.9, z+.5)], .06, 9, 'grey'); [F.rod((s*.5, on(.5, z-1.2), z-1.2), (0, y+2.0, z+.2), .03, 5, 'grey') for s in S2_]; F.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 13.9, z+.5, 'y', 10, 'grey'); K_.lines(F, FR(36), FR(124.2), 1.8)


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, RR, RR+.05); v = up.DL if i == 1 else up.DA if i == 2 else on(5, z); A.lathe([(RR+.1, v-.3), (RR+.1, v+.12), (RR+.03, v+.2)], 0, 0, z, 'y', 72, 'dark')
    for s in S2_:
        for z, y1, v, t in ((TT[1][0], TT[1][1], up.DL, 2.0), (TT[2][0], TT[2][1], up.DA, 1.25)): A.push(T(0, 0, z) @ RY(s*t)); A.rungs(0, v+.2, y1-.5, RR+.02, 'z+', .42, .33, .12); A.pop()


# ---- along her side and aft --------------------------------------------------------------------------------------------------------
def deck_gear(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(36), FR(6.8), 1.8); K_.lines(F, FR(-4.4), FR(-124.3), 1.8)
    for s in S2_:
        for z in (24.6, -13.5, -28.5, -57.5, -69.3, -94.6): bits(F, s, z)
        for x, z in ((12.3, 13.7), (11.2, -38.7), (8.0, -58.5)): hv.scuttle(F, s*x, z)
        for x, z in ((12.4, 32.0), (11.9, -47.5), (9.9, -62.5)): mushroom(F, s*x, on(x, z), z, .28, .5)
        x, z, v, _ = S12[2]; drum(F, s*x, z, v, s*1.55)
        # the grey paint of the deck about her catapult
        V = []; n = 12
        for z in [lerp(-4.4, -19.0, i/n) for i in range(n+1)]: V += [(s*t*(ME(z)-.42), on(t*(ME(z)-.42), z)+.014, z) for t in [j/6 for j in range(7)]]
        f = [(i*7+j, i*7+j+1, (i+1)*7+j+1, (i+1)*7+j) for i in range(n) for j in range(6)]; a = (Vector(V[1])-Vector(V[0])).cross(Vector(V[8])-Vector(V[0])); F.add(V, f if a.y > 0 else [k[::-1] for k in f], 'deck')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for s in S2_:
        hg.twin_drums(F, s*2.2, -99.6, True, .88)
        with at_k(F, (s*(ME(-101.5)-.4), on(5, -101.5), -101.5), .62): hg.rollers(F, s, -101.5)
        reel(F, s*3.9, on(4, -85.0), -85.0, .8, 1.3, 'z'); hv.scuttle(F, s*4.7, -80.5, 1.3, 1.6); hv.scuttle(F, s*1.2, -86.5, 1.0, 1.2); hg.skylight(F, 2.1, -104.2, 1.3, 1.3, .6, .3) if s > 0 else None
        mushroom(F, s*6.4, on(6.4, -84.5), -84.5, .3, .55); [F.lathe([(.28, -.02), (.28, .05), (0, .07)], s*x, on(x, z), z, 'y', 20, 'dark') for x, z in ((4.0, -97.5), (2.6, -111.0), (5.4, -89.5))]
    for x, z, _, _ in S20X: F.lathe([(1.0, -.02), (1.0, .05), (0, .05)], x, on(x, z), z, 'y', 32, 'grey')
    for x, z in ((1.0, -93.0), (1.0, -94.4), (-.4, -93.7)): chest(F, x, on(0, z), z, 0, .95, .8, 1.1)
    z = -82.3; v = on(0, z); F.loft([[(a*w, v+h, z+b*l) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for w, l, h in ((1.35, 1.9, -.05), (1.35, 1.9, .75), (.85, 1.35, 1.15), (.8, 1.3, 1.16))], 'grey', caps=True); hg.skylight(F, 0, -88.6, 1.5, 1.6, .6); F.box(2.2, .75, 1.2, 0, on(0, -79.3)+.36, -79.3, .03, 'wood')
    z = -115.4; v = on(0, z); F.box(.85, .75, 2.1, .6, v+.35, z, .06, 'dark'); F.ring(.38, .035, .6, v+1.05, z-.1, 'y', 24, 6, 'dark'); F.rod((.6, v+.6, z-.1), (.6, v+1.05, z-.1), .04, 7, 'dark'); [F.rod((.6-.38*math.cos(t), v+1.05, z-.1-.38*math.sin(t)), (.6+.38*math.cos(t), v+1.05, z-.1+.38*math.sin(t)), .02, 5, 'dark') for t in (0, pi/3, 2*pi/3)]; F.cable([(lerp(.65, 1.55, i/12), on(1, -118)+.15, lerp(-116.5, -121.0, i/12)) for i in range(13)], .13); F.push(T(1.7, on(1.7, -121.4)+.07, -121.6) @ RY(-.25)); F.box(.7, .22, 1.9, 0, 0, 0, .05, 'grey'); F.pop(); F.box(1.1, .12, 1.3, -.85, on(1, -120.4)+.04, -120.4, .03, 'grey')
    a = -124.6; y = on(0, a); F.tube([(0, y, a), (0, 13.0, -128.25)], .085, 9, 'grey'); [F.rod((s*1.25, on(1.0, a), a+1.7), (0, y+2.7, a-1.1), .05, 6, 'canvas') for s in S2_]; F.lathe([(.11, 0), (.11, .1), (0, .16)], 0, 13.0, -128.25, 'y', 10, 'grey')
    o = [(ME(z)-.12, z) for z in (-124.3, -125.1, -125.6)]; hg.lines_on(F, o+[(0, -125.85)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10, pots=True):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94) if pots else (): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    zm = up.ZM
    for q in S2_:
        # her wireless, from the foretop's yards and stage up to the upper yard; the long span aft to her ensign staff
        for a, v, c, b, u in ((6.2, 29.25, 11.8, 1.5, 38.05), (4.4, 29.25, 11.8, .9, 38.05), (2.2, 30.5, 13.2, .5, 38.6)): span((q*a, v, c), (q*b, u, zm-.1), .5)
        # halyards, in a fan from her lower yard to the after house; stays; two down from the foretop's yard
        for i in range(5): w.rod((q*(5.9-.95*i), 29.05, zm-.25), (q*(3.3-.35*i), 11.5, -32.6-1.15*i), .009, 3, 'rail')
        for t in (.4, .7, .95): w.rod((q*6.25*t, 29.2, 11.8), (q*(3.3+.6*t), 22.6, 13.0), .009, 3, 'rail')
        w.rod((q*4.2, 29.0, zm), (q*3.1, 13.9, -28.1), .011, 3, 'wood'); span((q*1.9, 29.1, zm-.9), (q*2.0, 21.35, -38.2), .15, .01)
    for q in S2_: span((q*.5, 38.3, zm-.6), (q*.06, 12.9, -128.2), 1.0, n=20, pots=q > 0)
