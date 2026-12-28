"""Steel Currents: Naval Battles. KMS Beowulf, a large cruiser of the Kriegsmarine's last plans that was never laid
down: eight 30.5 cm in two quadruple turrets, sixteen 12.8 cm in eight twins, eight tubes, sixteen 3.7 cm, ten
fourfold and four twin 2 cm, two Arados.

She has no photographs. What the game has always given her is kept: her length, where her guns stand, the shape
she shows against the sky -- a tall flat-fronted bridge block, a tower that narrows as it goes up, one raked
funnel with a lamp in a niche either side of it, a long hangar with a barrel roof. *Worked out*: everything on her
walls and decks, after the ships her navy did build (kriegsmarine.py, bismarck.py, hipper.py). Metres: z from her
middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js), and so is her
catapult's girder."""
from common import *
from hullform import FT
from beowulf_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in, capstan
import hipper, panzer
from panzer import rangetube, hood_, window, span
from hipper import fo, jib, raft, hooded, nightsight, post_ball, siren_, X_

CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
bk.on = on; hipper.on = on
D1, D2 = 8.65, 12.0                                                                     # the low deck round her, the deck of the bridge block and the hangar
B3, B4 = 14.05, 16.4                                                                    # her wing passage, the roof of the armoured bridge
T1, T2, T3, T4, TS, TB = 16.75, 18.75, 19.75, 22.0, 26.1, 30.0                            # up her tower
FL, AD, MP = 14.15, 13.5, 20.8                                                          # her funnel's platform, the after house's roof, the platform on her mainmast

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(58.35, 7.6), (-62.35, 7.55)]
S12 = [(9.32, .56, None, 0), (9.32, -6.93, 9.05, 0), (9.32, -14.05, None, pi)]
S12C = [(0, 45.5, 9.65, 0), (0, -49.4, 9.35, pi)]
S37 = [(7.55, 43.5, None, .55), (6.8, 29.7, D2, pi/2), (2.85, -4.9, FL, 2.4), (2.85, -101.6, None, pi)]
S4 = [(6.75, 38.3, 8.85, .8), (5.3, -44.2, 8.6, 2.6), (4.5, -90.5, None, 2.9)]
S2 = [(7.95, 22.1, D2, pi/2), (6.4, -32.4, 12.55, pi/2)]
TUBES = [(10.0, -34.4)]


def seats():
    S = [('t305', f'Turret_{i+1}', 0, y, z, 0 if z > 0 else pi) for i, (z, y) in enumerate(TT)]
    for i, (x, z, v, a) in enumerate(S12C): S.append(('dp128', f'Five_C{i+1}', 0, v, z, a))
    for sg, s in ((1, 'P'), (-1, 'S')):
        d = lambda x, z, v: on(x, z) if v is None else v
        for i, (x, z, v, a) in enumerate(S12): S.append(('dp128', f'Five_{s}{i+1}', sg*x, d(x, z, v)+.12, z, a))
        for i, (x, z, v, a) in enumerate(S37): S.append(('aa37m', f'Flak37_{s}{i+1}', sg*x, d(x, z, v)+.06, z, sg*a if a != pi else pi))
        for i, (x, z, v, a) in enumerate(S4): S.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, d(x, z, v)+.06, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20z', f'Flak20_{s}{i+1}', sg*x, d(x, z, v)+.03, z, sg*a))
        for i, (x, z) in enumerate(TUBES): S.append(('tt4g', f'Tubes_{s}{i+1}', sg*x, on(x, z)+.12, z, 0))
    return S


SEATS = seats()
SHEET = {'main': ['t305'], 'sec': ['dp128'], 'names': ['Anton', 'Dora'], 'aa': [
    ('aa37m', '3.7 cm Flak M42', 37, .6, 3500, 'aa37', (-.17, 1.57), ['Her eight 3.7 cm twins: before her bridge, on its wings, on her funnel\'s platform and right aft.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 2000, 'aa20q', (-.17, 1.57), ['Six fourfold 2 cm about her decks. (Four more ride on the roofs of her turrets and are drawn with them.)']),
    ('aa20z', '2 cm C/38 twin', 20, .12, 2000, 'aa2', (-.17, 1.57), ['And four twins, two on her bridge and two abaft her hangar.'])]}
VIEWS = {'plan': ((-900, 15, -4), (0, 19, -4), 6.6), 'bow': ((92, 32, 188), (0, 8, 32), 32), 'quarter': ((-94, 38, -196), (0, 8, -32), 32), 'port': ((350, 20, 0), (0, 12, 0), 41), 'stbd': ((-350, 20, 0), (0, 12, 0), 41), 'top': ((0, 350, 0), (0, 0, .01), 41),
         'bridge': ((34, 26, 70), (0, 15, 28), 42), 'towr': ((22, 32, 58), (0, 23, 22), 38), 'towr2': ((-24, 34, -6), (0, 21, 20), 42), 'fun': ((28, 27, -18), (0, 15, 2), 44), 'mid': ((44, 26, 6), (0, 9, -10), 50), 'mid2': ((-44, 26, -40), (0, 9, -12), 46), 'side': ((54, 10, 8), (8, 9, 8), 48), 'after': ((30, 26, -76), (0, 13, -36), 44), 'after2': ((-26, 27, -4), (0, 13, -32), 46), 'step': ((28, 18, -94), (0, 7, -58), 44),
         'fcsl': ((24, 22, 118), (0, 8, 76), 42), 'bow2': ((24, 9, 152), (0, 5, 106), 36), 'stern': ((28, 18, -148), (0, 4, -100), 38), 'qdk': ((-20, 20, -132), (0, 6, -92), 44), 'under': ((38, -17, -150), (0, -6, -98), 32), 'low': ((32, 8, 58), (4, 12, 30), 46), 'gun': ((17, 15, 82), (0, 9, 60), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 103 else 'deck'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t305': 28, 'dp128': 28})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(4.98*m, FR(-72.0), 3.0*m, 4.98*m, FR(-95.6), 2.83*m, ((FR(-93.2), 2.6*m, 5.4*m),), 11.0)])
    Y = -6.4; R = []
    for z in [lerp(-86, -97.6, i/12) for i in range(13)]: t = (z+86)/-11.6; w = .36*max(0, 1-t)**.6+.07; h = L.y(L.foot(FR(z)))+.3; b = min(-8.35+max(0, t-.55)*5, h-.05); R.append([(w, b, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, b, z)])
    K.loft(R, 'hull'); rudder(K, [(-7.2, -101.0), (-5.0, -100.9), (-2.6, -101.6)], [(-7.2, -106.6), (-5.0, -107.1), (-1.6, -107.3)], .95, x=0); K.lathe([(.5, -3.2), (.5, -1.2)], 0, 0, -102.6, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 34, y=lambda z: -7.35+.0010*abs(z)**1.72, d=.85)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, L.z(L.stem((y+8.5)/FT))+.02) for y in [lerp(-7.8, 8.9, i/22) for i in range(23)]], .1, 8, 'hull'); zz = [lerp(-118.4, 118.0, i/150) for i in range(151)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.045, z) for z in zz[2:-2]], 1, mat='grey', sq=(.055, .09))
        q = [(sg*(L.half(z, 3.35)+.03), 3.35, z) for z in [lerp(-74, 70, i/72) for i in range(73)]]; F.tube(q, 1, mat='grey', sq=(.16, .12))                        # the head of her belt
        q = [(sg*(L.half(z, v)+.03), v, z) for z, v in [(lerp(70, 104, i/26), 3.35+1.7*(i/26)**1.6) for i in range(27)]]; F.tube(q, 1, mat='grey', sq=(.11, .11))
        for z0, z1, n, v in ((-112, 98, 80, 4.6), (-108, -76, 13, 2.3), (74, 100, 10, 2.6)): [side_port(F, L, sg, z, L.sheer(z)-6.15+v, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (88, 40, 6, -40, -88):
            v = .8
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z0, z1 in ((-91, -103), (56, 43)): v = 4.9; q = [(sg*(L.half(z, v)+.24), v, z) for z in [lerp(z0, z1, i/7) for i in range(8)]]; F.tube(q, .14, 10, 'wood'); [F.cube(.4, .12, .16, a-sg*.13, b-.17, c, 'grey') for a, b, c in q[::3]]
        for z in range(-100, 104, 12): F.tube([(sg*(L.half(z, 5.0)-.05), 5.0, z), (sg*(L.half(z, 5.0)+.1), 4.9, z), (sg*(L.half(z, 3.6)+.1), 3.6, z)], .045, 6, 'grey')
        x, v = sg*(ME(20)+.5), 5.2; F.stairs((x, v-.05, 24.5), (x, v+.03, 16.5), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (25, 20.5, 16)]
        z = 108.6; v = L.sheer(z)-1.3; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)      # her anchor in its clew
        with F.at(T(sg*(x+.12), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.62, -.24), (.73, -.1), (.73, .04), (.55, .13), (.48, .02), (.48, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.48, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.5, .16), .24, .22, 'dark'); F.box(1.5, .33, .3, 0, -1.55, .18, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.5), (.34, -1.5), (.3, -.76), (.2, -.45), (.07, -.76)], .24, q*.58, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); X, Z = 2.5, 86.0
    for sg in (1, -1):
        h, w = (sg*2.7, 107.2), (sg*X, Z+1.4); n = 30; F.cable([(lerp(h[0], w[0], i/n), on(2.6, lerp(h[1], w[1], i/n))+.14, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*(X-.4), on(2.4, Z-1.5)+.3, Z-1.5), (sg*1.8, on(1.8, Z-2.6)+.22, Z-2.9)], .1)
        F.cable([(lerp(sg*(ME(107.9)-.25), h[0], i/3), on(3, 107.6)+.16, 107.7-.12*i) for i in range(4)], .1); F.lathe([(.6, 0), (.6, .16), (.44, .3), (.28, .3), (.28, .02), (0, .02)], sg*1.8, on(1.8, Z-3.2), Z-3.2, 'y', 24, 'grey'); capstan(F, sg*X, Z, .98)
        for z in (104.4, 99.8, 93.6): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.5, .33, 1.0, xx, on(2.6, z)+.18, z, .04, 'grey'); F.beam((xx, on(2.6, z)+.3, z), (xx, on(2.6, z)+.65, z-.4), .08, .08, 'dark')
        for z, x in ((96.6, 1.2), (83.0, 5.0)): F.lathe([(.14, 0), (.11, .78), (0, .8)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.3, sg*x, on(x, z)+.89, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((110.6, 1.0, .3, .9), (92.2, 4.0, .42, 1.05), (88.4, 5.6, .45, 1.1), (80.2, 6.6, .42, 1.05), (76.0, 3.6, .4, 1.0), (72.4, 7.9, .42, 1.05), (64.6, 9.0, .42, 1.05), (52.0, 9.6, .4, 1.0), (101.2, .9, .3, .85)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((4.4, 80.6), (6.4, 75.0), (2.2, 78.4), (8.6, 56.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        paravane_(F, sg*8.6, on(8.6, 67.0)+.56, 68.0, 0.0); F.locker(sg*6.4, on(6.4, 78.0), 78.2, 1.4, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*5.0, on(5, 74.2), 74.4, .3*sg, .72, 1.1); cable_drum(F, sg*8.6, on(8.6, 49.4), 49.6, 0, .62, 1.0); cable_drum(F, sg*7.2, on(7.2, 49.4), 49.6, 0, .62, 1.0)
        for k in range(3): raft(F, sg*7.6, on(7.6, 70.6)+.05+.42*k, 70.6, 1.6, 2.1)
        x, z = sg*(ME(100.6)-.65), 100.6; v = on(4, z); F.lathe([(.18, 0), (.18, .08), (.11, .28), (.1, .85), (0, .85)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.2, z), (x+sg*.2, v+2.6, z), (x+sg*.8, v+2.8, z), (x+sg*1.3, v+2.7, z)], .08, 9, 'grey')
    q = [(8.9, 77.2), (6.2, 78.7), (3.1, 80.4), (0, 82.0)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; top = lambda a, b: on(a, b)+1.25-.03*abs(a); F.wall(q, lambda a, b: on(a, b)-.05, top, .055); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')    # her breakwater
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, .95), (-.11, .95), (-.9, .06), (-.9, 0)], .045, 0, mat='grey'); F.pop()
    for x, z, w, l in ((0, 90.6, 1.4, 1.7), (0, 93.8, 1.3, 1.5)): v = on(0, z); F.loft([[(-w*.5, v+.02, z-l*.5), (w*.5, v+.02, z-l*.5), (w*.5, v+.55, z-l*.5), (0, v+.92, z-l*.5), (-w*.5, v+.55, z-l*.5)], [(-w*.5, v+.02, z+l*.5), (w*.5, v+.02, z+l*.5), (w*.5, v+.55, z+l*.5), (0, v+.92, z+l*.5), (-w*.5, v+.55, z+l*.5)]], 'grey'); [F.cube(.03, .32, .32, q_*(w*.5+.01), v+.3, z+e*l*.25, 'glass') for q_ in (-1, 1) for e in (-1, 1)]
    F.lathe([(.48, -.38), (.54, -.24), (.54, .24), (.48, .38), (.35, .28), (.35, -.28), (.48, -.38)], 0, on(0, 117.2)+.36, 117.3, 'z', 24, 'grey'); a, b = 116.2, on(0, 116.2); F.tube([(0, b, a), (0, b+5.0, a+.2)], .05, 8, 'grey'); [F.rod((q*.46, b, a-.8), (0, b+2.2, a+.08), .026, 5, 'grey') for q in (-1, 1)]; F.lathe([(.08, 0), (.08, .08), (0, .13)], 0, b+5.0, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(46.8), FR(116.8), 1.8); K_.gear(F, [FR(z) for z in (112.4, 100, 87, 72, 58)], [FR(z) for z in (108.6, 90, 69, 55)])


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 5.35
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.28, R, R+.05); fd = 1 if z > 0 else -1; v = on(R, z); A.lathe([(R+.12, v-.3), (R+.12, v+.28), (R+.07, v+.28)], 0, 0, z, 'y', 72, 'dark')
        for s in (1, -1): ready_box(A, s*6.9, on(6.9, z-fd*5.6), z-fd*5.6, 1.1, .8, .5, 0); A.box(1.0, .5, .7, s*4.6, on(4.6, z+fd*7.0)+.25, z+fd*7.0, .03, 'grey')
        o = lambda r, y: [(r*math.cos(t), y, z+r*math.sin(t)) for t in [2*pi*k/72 for k in range(72)]]; A.tube(o(R+.06, v+.75), .03, 5, 'grey', closed=True)
    for x, z, v, _ in S12C:                                                                                 # the drums her centreline 12.8 cm stand on
        A.lathe([(2.2, on(0, z)-.1), (2.2, v-.3), (2.32, v-.2), (2.32, v-.12), (0, v-.12)], 0, 0, z, 'y', 48, 'grey'); A.bolts(30, 2.26, 0, v-.13, z, r=.026); A.port(0, 7.8, 2.2, 'z+', .16) if False else None
        for s in (1, -1): A.push(T(0, 0, z) @ RY(s*.8+(0 if z > 0 else pi))); trunk(A, 2.2, on(0, z), v-.9, 0, .7, .4); A.pop(); A.push(T(0, 0, z) @ RY(s*1.5)); A.rungs(0, D1+.1 if z < 0 else 6.8, v-.4, 2.2, 'z+', .4, .33, .12); A.pop()


# ---- the low deck round her bridge, the uptakes' house abaft it, the after deck -----------------------------------------------------
F1 = [(4.55, 5.2), (5.3, 5.2), (7.8, 8.3), (7.8, 39.3), (4.25, 45.7), (2.1, 46.4)]
MH = [(4.55, -17.4), (4.55, 5.2)]
A1 = [(2.1, -49.6), (4.6, -48.9), (4.9, -47.2), (4.9, -42.4), (5.95, -40.4), (5.95, -37.8)]


def tub(p, x, z, r, y, h=1.1, open_=None, sg=1):
    """A round tub of plate for a light gun, its shell boxes round the outside; `open_`: the bearing of the way in."""
    a = [2*pi*k/28 for k in range(29)]; a = [t for t in a if open_ is None or abs((t-open_+pi) % (2*pi)-pi) > .32]
    if open_ is not None: k = max(range(len(a)-1), key=lambda i: a[i+1]-a[i]); a = a[k+1:]+[t+2*pi for t in a[:k+1]]
    shield(p, [(x+r*math.sin(t), z+r*math.cos(t)) for t in a], y-.02, y+h, closed=open_ is None, every=.95)


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); H = mirror(F1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in H], .045, 5, 'dark', closed=True); footband(A, H, on)
    deck_plate(A, mirror([(2.3, 28.8), (8.0, 28.8), (8.0, 39.45), (4.4, 45.95), (2.3, 46.6)]), D1, .1, 'wood')
    fit(A, F1, on, D1-.1, [(1, .25, 's'), (1, .5, 'd'), (1, .8, 's'), (2, .06, 'G'), (2, .14, 'G'), (2, .22, 's'), (2, .29, 'd'), (2, .36, 's'), (2, .43, 'l'), (2, .5, 's'), (2, .56, 'd'), (2, .63, 'h'), (2, .69, 's'), (2, .75, 'g'), (2, .81, 's'), (2, .87, 'd'), (2, .94, 's'), (3, .14, 's'), (3, .34, 'b'), (3, .55, 'd'), (3, .8, 's'), (4, .5, 'g')])
    # the house of her uptakes between the bridge and the hangar, its louvres in two storeys, a deck over it wider than its walls
    H = mirror(MH); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); footband(A, H, on); deck_plate(A, mirror([(4.75, -17.5), (4.75, -10.2), (6.9, -10.2), (6.9, -9.2), (7.3, -8.6), (7.3, -5.2), (6.9, -4.6), (6.9, -3.6), (4.75, -3.6), (4.75, 5.1)]), D1, .1, 'wood')
    fit(A, MH, on, D1-.1, [(0, .05, 'd'), (0, .13, 's'), (0, .2, 'g'), (0, .28, 's'), (0, .4, 'd'), (0, .5, 's'), (0, .92, 's')])
    for sg in (1, -1):
        S_ = lambda q: side(q, sg)
        for z in (-1.4, 1.0, 3.4):
            for v in (6.9, 7.6, 8.25): A.push(T(sg*4.57, v, z) @ RY(sg*pi/2)); A.box(2.0, .09, .22, 0, 0, .1, .02, 'grey'); A.box(2.0, .05, .3, 0, -.12, .12, .015, 'dark'); A.pop()
        for z in (9.6, 13.6):                                                                       # the great air intakes low in the bridge block's side
            for v in (6.75, 7.2, 7.65, 8.1): A.push(T(sg*7.82, v, z) @ RY(sg*pi/2)); A.box(3.0, .07, .34, 0, 0, .15, .02, 'grey'); A.box(2.9, .28, .03, 0, -.2, .02, .01, 'dark'); A.pop()
            [A.beam((sg*7.84, 6.5, z+e), (sg*7.84, 8.35, z+e), .08, .1, 'grey') for e in (-1.55, 1.55)]
        for x, z in ((6.8, -9.9), (6.8, -4.0), (5.6, -10.0), (5.6, -3.8)): A.beam((sg*x, on(x, z), z), (sg*x, D1-.1, z), .14, .14, 'grey'); A.rod((sg*x, D1-.8, z), (sg*(x-.8), D1-.12, z), .035, 5, 'grey')
        for z in (-16.0, -13.0, -11.2, 2.2): bracket(A, (sg*4.55, z), (sg*4.73, z), D1-.1, .4, .05)
        # the drum of her middle 12.8 cm, a door low in it
        x, z, v, _ = S12[1]; A.lathe([(2.2, on(x, z)-.05), (2.2, v-.45), (2.5, v-.2), (2.55, v-.1), (2.55, v), (0, v)], sg*x, 0, z, 'y', 48, 'grey'); A.lathe([(2.24, on(x, z)+.1), (2.24, on(x, z)+.02)], sg*x, 0, z, 'y', 48, 'dark'); A.bolts(32, 2.45, sg*x, v, z, r=.026); A.push(T(sg*x, on(x, z)+.12, z) @ RY(sg*2.3)); A.door(0, 0, 2.19, 'z+', .7, 1.6); A.pop(); A.push(T(sg*x, 0, z) @ RY(sg*.7)); A.rungs(0, on(x, z)+.3, v-.5, 2.2, 'z+', .4, .33, .12); A.port(0, 7.9, 2.2, 'z+', .15) if False else None; A.pop(); A.port(sg*(x+2.2), 7.8, z, X_(sg), .16)
        for i in (0, 2): x, z = S12[i][:2]; A.lathe([(2.5, -.1), (2.5, .06), (2.4, .12), (0, .12)], sg*x, on(x, z), z, 'y', 48, 'grey'); A.bolts(30, 2.44, sg*x, on(x, z)+.08, z, r=.025)
        # her Vierling's tub run out over the wall on a drum, the 3.7 cm's on the deck before it
        x, z, v, _ = S4[0]; A.lathe([(1.5, on(x, z)-.05), (1.5, v-.7), (1.95, v-.2), (1.98, v-.1), (1.98, v), (0, v)], sg*x, 0, z, 'y', 44, 'grey'); tub(A, sg*x, z, 1.95, v, 1.1, open_=sg*-2.3); [ready_box(A, sg*(x-2.4*math.sin(t)), D1, z-2.4*math.cos(t), .9, .85, .5, sg*t) for t in (.35, 1.0)]; A.port(sg*(x+1.5), 7.6, z, X_(sg), .15)
        x, z = S37[0][:2]; v = on(x, z); A.lathe([(.95, -.06), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(A, sg*x, z, 1.9, v, 1.15, open_=sg*-2.7); ready_box(A, sg*(x+1.0), v, z+2.5, .95, .8, .5, 0); ready_box(A, sg*(x-2.0), v, z+1.6, .95, .8, .5, sg*-.9)
        A.stairs((sg*8.35, on(8.3, 34.8), 35.8), (sg*8.35, D1, 32.8), .7); deck_plate(A, S_([(7.9, 32.9), (8.75, 32.9), (8.75, 31.2), (7.9, 31.2)]), D1-.003, .09); bracket(A, (sg*7.8, 32.0), (sg*8.7, 32.0), D1-.1, .7, .05)
        for x, z, r, hh in ((6.9, 33.8, .34, .9), (3.6, 43.2, .32, .85), (5.8, 41.2, .32, .85), (4.2, -11.2, .3, .8), (4.1, 3.6, .3, .8)): mushroom(A, sg*x, D1, z, r*.8, hh)
        ready_box(A, sg*3.0, D1, 42.0, 1.0, .8, .48, .4*sg); cable_drum(A, sg*3.5, D1, 40.2, 0, .62, .95); hosereel(A, sg*7.0, D1, 31.0, sg*pi/2, .34, .52); A.locker(sg*2.8, D1, 38.4, 1.3, .8, .5, 0, 'grey')
        # the tall narrow panels her block is built of show down its side
        for z in (16.2, 19.6, 22.4, 25.0, 29.4, 33.4, 37.0): A.beam((sg*7.815, 6.4, z), (sg*7.815, D2-.15 if z < 29.5 else D1-.12, z), .02, .1, 'grey')
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((6.75, 38.3, 2.6), (8.0, 32.0, 1.4))]+[(0, 45.5, 2.7)]
    rails(A, [(7.85, 29.2), (7.85, 39.35), (4.3, 45.8), (2.4, 46.4), (-2.4, 46.4), (-4.3, 45.8), (-7.85, 39.35), (-7.85, 29.2)], D1, holes=holes, closed=False, every=1.6); [lines_on(A, side([(4.65, -10.4), (4.65, -17.3)], s), D1, every=1.5) for s in (1, -1)]; [lines_on(A, side([(4.65, 5.0), (4.65, -3.4)], s), D1, every=1.5) for s in (1, -1)]
    # the after deck, before Dora
    H = mirror(A1); A.prism(H, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); footband(A, H, on); deck_plate(A, mirror([(2.3, -49.9), (4.8, -49.1), (5.1, -47.3), (5.1, -42.3), (6.15, -40.3), (6.15, -37.8)]), D1, .1, 'wood'); fit(A, A1, on, D1-.1, [(0, .5, 's'), (1, .5, 's'), (2, .15, 's'), (2, .4, 'd'), (2, .65, 'g'), (2, .88, 's'), (3, .5, 's'), (4, .5, 'd')])
    for sg in (1, -1):
        x, z, v, _ = S4[1]; A.lathe([(1.5, on(x, z)-.05), (1.5, D1-.7), (1.95, D1-.2), (1.98, D1-.1), (1.98, D1+.02), (0, D1+.02)], sg*x, 0, z, 'y', 44, 'grey'); tub(A, sg*x, z, 1.95, D1, 1.1, open_=sg*-1.2); ready_box(A, sg*3.2, D1, -46.4, .95, .8, .5, sg*.3); ready_box(A, sg*3.1, D1, -43.4, .95, .8, .5, 0)
        A.stairs((sg*6.75, on(6.7, -44.2), -44.6), (sg*6.65, D1, -41.4), .7); deck_plate(A, side([(6.0, -41.5), (7.1, -41.5), (7.1, -39.4), (6.1, -39.4)], sg), D1-.003, .09); lines_on(A, side([(7.05, -41.4), (7.05, -39.5), (6.2, -39.5)], sg), D1, every=1.0); bracket(A, (sg*5.95, -40.2), (sg*7.0, -40.2), D1-.1, .7, .05); lines_on(A, side([(4.7, -46.6), (4.7, -49.0), (2.5, -49.8)], sg), D1, every=1.2)
        for z in (-38.6, -41.6, -47.6): A.locker(sg*(5.6 if z < -42 else 6.5), on(5.6, z), z, 1.0, .85, .5, sg*pi/2, 'grey')


# ---- her bridge: the tall block with its flat front, the wing passage, the armoured bridge in the head of it ----------------------------
G1 = [(5.3, 5.3), (7.8, 8.4), (7.8, 29.6), (2.45, 37.2), (0, 37.25)]                                         # up to the boat deck
G2 = [(4.8, 16.0), (4.8, 33.7), (2.45, 37.2), (0, 37.25)]                                                   # from there to the roof
WP = [(5.05, 18.4), (6.05, 19.0), (6.05, 28.4), (5.15, 30.2), (5.05, 34.0), (4.75, 34.2)]                               # the wing passage


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; o = mirror(G1); B.prism(o, D1-.01, D2-.06, 'grey', bottom=False, top=False); footband(B, mirror([(7.8, 28.9), (7.8, 29.6), (2.45, 37.2), (0, 37.25)]), D1) if False else None
    deck_plate(B, mirror([(5.4, 5.0), (8.0, 8.3), (8.0, 29.75), (4.9, 34.1), (0, 34.1)]), D2, .1, 'wood'); fit(B, G1, D1, D2-.1, [(0, .5, 's'), (1, .05, 's'), (1, .14, 'g'), (1, .22, 's'), (1, .3, 's'), (1, .4, 'g'), (1, .49, 's'), (1, .58, 's'), (1, .67, 'g'), (1, .77, 's'), (1, .86, 's'), (1, .95, 's'), (2, .12, 's'), (2, .32, 'd'), (2, .52, 's'), (2, .7, 'g'), (2, .88, 's'), (3, .35, 's'), (3, .72, 'd')])
    u = mirror(G2); B.prism(u, D2-.02, B4-.06, 'grey', bottom=False, top=False); footband(B, u, D2); fit(B, G2, D2, B3-.1, [(0, .05, 's'), (0, .16, 'd'), (0, .3, 's'), (0, .42, 'g'), (0, .55, 'd'), (0, .67, 's'), (0, .78, 'g'), (0, .9, 's'), (1, .3, 's'), (1, .7, 's')]); [B.tube([(x*1.003, v, z) for x, z in u], .026, 5, 'grey', closed=True) for v in (13.0, 14.55, 15.05)]
    # the front is stiffened by a doubling strake at each deck, bolted through; rungs, pipes and lamps on it
    fr = [(7.8, 29.6), (2.45, 37.2), (-2.45, 37.2), (-7.8, 29.6)]
    for v in (9.95, 11.3): B.tube([(x*1.004, v, z+.02) for x, z in fr], 1, mat='grey', sq=(.05, .2)); [[B.lathe([(.03, 0), (0, .03)], lerp(a[0], b[0], (k+.5)/n)*1.007, v, lerp(a[1], b[1], (k+.5)/n)+.045, 'z', 6, 'grey') for k in range(n)] for a, b, n in ((fr[0], fr[1], 14), (fr[1], fr[2], 8), (fr[2], fr[3], 14))]
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); B.rungs(sg*1.6, D1+.4, B4-.3, 37.25, 'z+', .42, .33, .12); [B.tube([(sg*x, D1+.2, 37.3), (sg*x, v, 37.3), (sg*x, v+.12, 37.24)], r, 7, 'grey') for x, r, v in ((.7, .06, 13.9), (.9, .04, 12.4))]
        # the armoured bridge's lights: a row of deep square ports round the head of the block
        for i, n in ((0, 0), (1, 4), (2, 3)):
            for k in range(n):
                t = (k+.5)/n if i == 1 else 1-(k+.5)/n*.98
                with B.at(wall_at(B, 15.55, G2, i, t, sg)): B.box(.66, .62, .06, 0, 0, .01, .02, 'grey'); B.cube(.5, .44, .03, 0, 0, .035, 'glass'); B.cube(.76, .045, .24, 0, .36, .1, 'grey'); [B.lathe([(.022, 0), (0, .024)], e*.29, c*.27, .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]
        for z in (32.6, 30.9, 29.2):
            with B.at(T(sg*4.8, 15.55, z) @ RY(sg*pi/2)): B.box(.62, .56, .06, 0, 0, .01, .02, 'grey'); B.cube(.46, .4, .03, 0, 0, .035, 'glass'); B.cube(.7, .04, .2, 0, .33, .08, 'grey')
        # the wing passage along her side under its long bulwark, drawn out to a gallery abreast the tower
        w = [(4.8, 16.0)]+WP; deck_plate(B, S_(w+[(4.8, 34.0)]), B3, .1); shield(B, S_([(4.85, 17.6)]+WP), B3-.12, B3+1.5, every=1.0); B.tube([(a, B3-.12, b) for a, b in S_(WP)], .03, 5, 'grey'); windscreen(B, S_(WP[2:]), B3+1.5, .15, .26)
        for z in (19.4, 21.4, 23.4, 25.4, 27.6): bracket(B, (sg*4.8, z), (sg*6.0, z), B3-.12, 1.2, .06)
        for z in (30.6, 32.4): bracket(B, (sg*4.8, z), (sg*5.05, z), B3-.12, .5, .05)
        for z, a in ((27.4, 1.0), (24.2, pi/2), (20.4, 2.1)): target_post(B, sg*5.5, B3, z, sg*a)
        voicepipes(B, sg*4.95, B3, 26.0, sg*pi/2, 3); phone(B, sg*4.82, B3+.9, 28.6, sg*pi/2); stand_box(B, sg*5.0, B3, 22.6, sg*pi/2, 0); duckboard(B, sg*5.45, B3, 22.4, .7, 5.2); speaker(B, sg*4.9, B3+1.75, 19.4, sg*pi/2); lookout(B, sg*5.6, B3, 28.9, sg*.8); [lifebuoy_(B, sg*6.08, B3+.8, z, sg) for z in (21.4, 26.2)]
        B.push(T(sg*6.1, B3+.55, 24.0) @ RY(sg*pi/2)); B.box(2.4, .7, .42, 0, 0, .12, .04, 'grey'); B.cube(.46, .46, .02, sg*-.8, .02, .34, 'glass'); B.cube(2.2, .04, .02, 0, -.18, .34, 'dark'); B.pop()     # her side light
        # sponsons at the edge of the boat deck: the 3.7 cm forward, a pair of 2 cm abreast the tower
        x, z = sg*S37[1][0], S37[1][1]; g = [(6.2, 27.6), (8.2, 27.7), (8.65, 28.6), (8.65, 30.6), (8.1, 31.6), (6.6, 31.75), (5.9, 31.0)]; deck_plate(B, S_(g+[(5.9, 28.4)]), D2+.003, .1); shield(B, S_(g), D2-.45, D2+1.1, every=.95); B.tube([(a, D2-.45, b) for a, b in S_(g)], .03, 5, 'grey'); B.lathe([(.95, -.02), (.95, .06), (0, .06)], x, D2, z, 'y', 32, 'grey'); [bracket(B, (sg*7.8, q), (sg*8.6, q), D2-.12, 1.0, .06) for q in (28.4, 29.4)]; bracket(B, (sg*6.6, 31.2), (sg*7.6, 31.6), D2-.12, .9, .05)
        x, z = sg*S2[0][0], S2[0][1]; g = [(7.0, 19.9), (8.7, 20.0), (9.35, 20.9), (9.35, 23.3), (8.7, 24.2), (7.0, 24.3)]; deck_plate(B, S_(g), D2+.003, .1); shield(B, S_(g[1:-1]), D2-.45, D2+1.1, every=.95); B.tube([(a, D2-.45, b) for a, b in S_(g[1:-1])], .03, 5, 'grey'); B.lathe([(.6, -.02), (.6, .03), (0, .03)], x, D2, z, 'y', 28, 'grey'); [bracket(B, (sg*7.8, q), (sg*9.25, q), D2-.12, 1.3, .06) for q in (20.7, 22.1, 23.5)]
        ready_box(B, sg*6.4, D2, 25.4, .95, .85, .5, sg*pi/2); ready_box(B, sg*6.4, D2, 26.6, .95, .85, .5, sg*pi/2); ready_box(B, sg*6.0, D2, 20.6, .85, .75, .45, sg*pi/2); B.locker(sg*5.4, D2, 18.4, 1.1, .8, .45, sg*pi/2, 'grey'); hosereel(B, sg*5.0, D2, 23.6, sg*pi/2, .32, .5); mushroom(B, sg*5.6, D2, 32.0, .26, .75)
        B.stairs((sg*7.3, D2, 26.9), (sg*7.3, D2+.02, 26.9), .1) if False else B.stairs((sg*5.35, D2, 14.6), (sg*5.35, B3-.02, 17.5), .62); deck_plate(B, S_([(4.8, 17.6), (5.75, 17.6), (5.75, 18.8), (4.8, 18.8)]), B3-.004, .08)
        lines_on(B, S_([(5.6, 5.2), (7.9, 8.4), (7.9, 14.2)]), D2, every=1.5); lines_on(B, S_([(7.9, 24.5), (7.9, 27.4)]), D2, every=1.4); lines_on(B, S_([(5.8, 31.9), (4.95, 33.9)]), D2, every=1.2)
    # the roof: the glasses' heads, hatches, her front rangefinder on its base drawn to a point forward
    deck_plate(B, mirror([(4.95, 15.9), (4.95, 33.8), (2.55, 37.35), (0, 37.4)]), B4, .1); shield(B, [(3.6, 35.9), (2.5, 37.3), (-2.5, 37.3), (-3.6, 35.9)], B4, B4+.42, every=1.2)
    for x, z in ((1.7, 35.4), (-1.7, 35.4), (0, 36.2), (3.0, 34.0), (-3.0, 34.0)): B.lathe([(.27, -.04), (.27, .06), (.18, .1), (.16, .42), (.22, .46), (.22, .68), (.16, .74), (0, .76)], x, B4+.02, z, 'y', 16, 'grey'); B.cube(.23, .12, .03, x, B4+.6, z+.21, 'glass')
    [hatch(B, q*3.6, B4, 31.8, .85, 1.1) for q in (-1, 1)]; [mushroom(B, q*4.1, B4, z, .26, .7) for q in (-1, 1) for z in (29.8, 26.4)]; [lines_on(B, side([(4.85, 25.6), (4.85, 33.7), (3.7, 35.6)], q), B4, every=1.4) for q in (1, -1)]
    b = [(0, 26.3), (1.7, 26.5), (2.6, 27.5), (2.6, 29.2), (1.6, 30.7), (.4, 31.7), (0, 31.75)]; b = b+[(-x, z) for x, z in b[1:-1][::-1]]; bb = lambda k, v: [(x*k, v, 28.6+(z-28.6)*k) for x, z in b]; B.loft([bb(1, B4-.02), bb(1, B4+.95), bb(.95, B4+1.05), bb(.6, B4+1.06)], 'grey'); B.tube(bb(1.004, B4+.95), .03, 5, 'grey', closed=True); footband(B, [(x, z) for x, _, z in bb(1, 0)], B4)
    ranger(B, 0, B4+1.06, 28.4)


def lifebuoy_(p, x, y, z, sg): p.push(T(x, y, z) @ RY(sg*pi/2)); p.lathe([(.33+.07*math.cos(2*pi*k/8), .07*math.sin(2*pi*k/8)) for k in range(9)], 0, 0, .1, 'z', 20, 'canvas'); p.pop()


def ranger(B, x, y, z, fd=1, arm=4.05):
    """A rangefinder's house on its drum: eight-sided, flat-roofed, with an arm out of either side and a lookout's hood on top."""
    with B.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        B.lathe([(1.75, 0), (1.75, .2), (1.55, .3), (1.55, .95), (1.85, 1.1), (0, 1.1)], ax='y', seg=44, mat='grey'); B.bolts(28, 1.7, 0, .2, 0, r=.026); o = mirror([(1.0, -1.95), (1.9, -1.35), (2.1, -.4), (2.1, .6), (1.5, 1.75), (.6, 2.15)]); r = lambda k, v: [(a*k, v, c*k) for a, c in o]
        B.loft([r(.97, 1.1), r(1, 1.16), r(1, 3.0), r(.96, 3.1), r(.5, 3.2)], 'smooth'); [B.tube(r(1.004, v), .028, 5, 'grey', closed=True) for v in (1.2, 1.7, 2.95)]; rangetube(B, 0, 2.05, .1, arm, .3, box=(4.6, .95, 1.2))
        for a, c in o: B.beam((a*1.004, 1.2, c*1.004), (a*1.004, 2.95, c*1.004), .05, .05, 'grey')
        for q in (-1, 1): B.port(q*2.1, 2.6, -.2, X_(q), .12); B.rungs(q*2.1, 1.3, 3.0, -.9 if q > 0 else -.8, X_(q), .36, .3, .1); B.push(T(q*1.05, 1.98, 1.95) @ RY(q*.42)); B.box(.5, .42, .08, 0, 0, .0, .02, 'grey'); B.cube(.36, .28, .03, 0, 0, .05, 'glass'); B.cube(.56, .04, .18, 0, .25, .06, 'grey'); B.pop()
        B.push(T(0, 1.25, -1.95) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.4); B.pop(); B.lathe([(.3, 0), (.3, .1), (.2, .16), (.18, .5), (.25, .55), (.25, .8), (0, .88)], .5, 3.14, -.5, 'y', 16, 'grey'); B.cube(.24, .12, .03, .5, 3.82, -.26, 'glass'); [B.lathe([(.12, 0), (.12, .2), (.2, .24), (.2, .32), (0, .38)], e, 3.12, .9, 'y', 12, 'grey') for e in (-.9, .9)]


# ---- her tower ---------------------------------------------------------------------------------------------------------------------
def tq(y): return table([(D2, 3.75), (17.0, 3.5), (21.0, 2.92), (25.2, 2.34), (TB, 2.1)])(y)
TZ0, TZ1 = 19.8, 25.15


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; rng = random.Random(41); ring = lambda v, e=0.0: [(q*x, v, z) for q, x, z in [(1, tq(v)-.75+e, TZ0-e), (1, tq(v)+e, TZ0+.7), (1, tq(v)+e, TZ1-.7), (1, tq(v)-.75+e, TZ1+e), (-1, tq(v)-.75+e, TZ1+e), (-1, tq(v)+e, TZ1-.7), (-1, tq(v)+e, TZ0+.7), (-1, tq(v)-.75+e, TZ0-e)]]
    # the shaft: four-square with its corners cut off, narrowing as it goes up, laid in strakes
    lv = [B4-.05, 17.0, 21.0, 25.2, TB]; B.loft([ring(v) for v in lv], 'grey', caps=False); [B.tube(ring(v, .012), .024, 5, 'grey', closed=True) for v in [17.9, 20.9, 22.9, 23.9, 24.9, 25.9, 26.9, 27.9, 28.9]]; w0 = lambda v, sg, z=22.4: (sg*tq(v), v, z)
    lean = math.atan2(tq(17)-tq(25), 8.0)
    for sg in (1, -1):
        on_ = lambda v, z: T(sg*tq(v), v, z) @ RZ(sg*lean) @ RY(sg*pi/2)
        for z in (20.9, 22.5, 24.1):                                                                           # rivets up her frames
            for v in [17.2+.32*k for k in range(38)]: B.lathe([(.017, 0), (0, .02)], sg*tq(v), v, z, 'x' if sg > 0 else '-x', 5, 'grey')
        for v, z, k in ((17.5, 21.4, 'd'), (17.6, 23.6, 'p'), (21.5, 22.0, 'p'), (22.4, 23.4, 'd'), (24.3, 21.3, 'p'), (24.3, 23.7, 'p'), (26.4, 22.5, 'p'), (28.3, 21.4, 'p'), (28.3, 23.8, 'p')):
            with B.at(on_(v, z)): B.door(0, -.75, 0, 'z+', .62, 1.5) if k == 'd' else B.port(0, 0, 0, 'z+', .16)
        for z, r_ in ((20.75, .07), (20.98, .045), (24.6, .05)): B.tube([(sg*(tq(v)+r_+.02), v, z) for v in (B4+.1, 21.0, 25.2, TB-1.2)], r_, 7, 'grey')
        jbox(B, sg*tq(23.4), 23.4, 21.0, sg*pi/2, .3, .4, .7, 3); B.rungs(sg*.62, B4+.4, TB-.6, TZ0, 'z-', .4, .34, .13); [B.port(sg*1.3, v, TZ1, 'z+', .15) for v in (21.6, 24.0)]
        S_ = lambda q: side(q, sg)
        # the round wings low on the shaft, out over the passage: the lookouts' stations
        a = [(4.6+2.15*math.cos(t), 22.6+2.45*math.sin(t)) for t in [lerp(-pi/2, pi/2, k/12) for k in range(13)]]; g = [(3.2, 20.1)]+a+[(3.2, 25.1)]; deck_plate(B, S_(g), T1, .1); f = [(3.55, 20.12)]+a+[(3.55, 25.08)]; shield(B, S_(f), T1-.12, T1+1.3, every=.95); B.loft([[(x, T1-.1, z) for x, z in S_(g)], [((x-sg*3.2)*.45+sg*3.2, B3+1.9, 22.6+(z-22.6)*.5) for x, z in S_(g)]], 'grey', caps=False); windscreen(B, S_(a[5:]), T1+1.3, .15, .26)
        for z, t in ((23.8, .7), (22.5, pi/2), (21.2, 2.3)): target_post(B, sg*5.7, T1, z, sg*t)
        lookout(B, sg*5.0, T1, 24.2, sg*.3); voicepipes(B, sg*3.62, T1, 23.0, sg*pi/2, 2); phone(B, sg*3.6, T1+.9, 21.9, sg*pi/2); duckboard(B, sg*4.9, T1, 22.5, 1.1, 2.8)
        # over them the broad wings of her fighting bridge, square, swept back to the gallery abaft the tower
        g = [(2.6, 25.3), (6.3, 25.3), (6.65, 24.9), (6.65, 20.4), (6.0, 19.4), (3.55, 16.2), (2.6, 15.6)]; deck_plate(B, S_(g), T2, .1); shield(B, S_([(3.1, 25.27)]+g[1:-1]+[(2.5, 15.62)]), T2-.3, T2+1.3, every=1.0); B.tube([(x, T2-.3, z) for x, z in S_(g[1:-1])], .035, 5, 'grey'); windscreen(B, S_(g[1:4]), T2+1.3, .15, .26); windscreen(B, S_([(3.1, 25.27), (6.3, 25.3)]), T2+1.3, .15, .26)
        for z in (20.6, 22.4, 24.4): bracket(B, (sg*tq(18.4), z), (sg*6.4, z), T2-.3, 1.55, .07); B.beam((sg*3.3, T2-.2, z), (sg*6.5, T2-.2, z), .1, .2, 'grey')
        for z, x in ((18.4, 4.4), (16.8, 3.2)): bracket(B, (sg*1.8, z), (sg*x, z), T2-.12, .9, .05)
        nightsight(B, sg*6.0, T2+1.75, 23.4, sg); B.lathe([(.42, 0), (.36, .1), (.24, .3), (.22, 1.2), (0, 1.2)], sg*6.0, T2, 23.4, 'y', 18, 'grey') if True else None
        for z, t, x in ((21.4, 1.9, 5.9), (24.6, .5, 4.6), (18.8, 2.4, 4.7)): target_post(B, sg*x, T2, z, sg*t)
        pelorus(B, sg*5.2, T2, 24.5); stand_box(B, sg*3.7, T2, 22.4, sg*pi/2, 1); voicepipes(B, sg*3.35, T2, 24.3, sg*pi/2, 3); duckboard(B, sg*5.0, T2, 22.4, 1.6, 3.4); signal12(B, sg*4.9, T2, 19.6, sg*1.9, 1.25); flagbag(B, sg*3.5, T2, 17.9, 1.2); speaker(B, sg*2.9, T2+1.7, 19.75, sg*2.6); phone(B, sg*6.58, T2+.6, 21.6, sg*-pi/2); mushroom(B, sg*2.2, T2, 17.0, .22, .65)
        # the plotting house on the wing against the shaft, glazed, the sights' gallery on its roof
        h = [(2.4, 24.95), (4.35, 24.95), (4.75, 24.5), (4.75, 20.9), (2.4, 20.5)]; H1 = T4-.9; B.prism(S_(h), T2-.02, H1-.05, 'grey', bottom=False, top=False); footband(B, S_(h), T2); deck_plate(B, S_([(2.2, 25.2), (4.9, 25.2), (5.05, 25.0), (5.05, 20.4), (2.2, 20.2)]), H1, .09)
        for x in (2.95, 3.85): B.push(T(sg*x, T2+1.45, 24.96)); window(B, .66, .56); B.pop()
        for z in (24.0, 23.0, 22.0): B.push(T(sg*4.76, T2+1.45, z) @ RY(sg*pi/2)); window(B, .72, .56); B.pop()
        B.push(T(sg*4.75, T2+.12, 21.3) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .6, 1.45); B.pop(); shield(B, S_([(2.5, 25.15), (4.85, 25.15), (5.0, 25.0), (5.0, 20.5), (4.4, 20.35)]), H1-.02, H1+1.15, every=.95); windscreen(B, S_([(2.5, 25.15), (4.85, 25.15), (5.0, 25.0), (5.0, 20.5)]), H1+1.15, .14, .24)
        for z, t in ((24.3, .8), (22.8, pi/2), (21.3, 2.2)): target_post(B, sg*4.35, H1, z, sg*t)
        lookout(B, sg*3.5, H1, 24.6, sg*.3); B.rungs(sg*4.76, T2+.3, H1+.1, 20.95+.5, X_(sg), .36, .32, .11) if False else None
        # ladders between the wings, abaft the shaft
        B.stairs((sg*2.0, B4, 14.9+1.4), (sg*2.0, T2-.02, 18.9), .6) if False else B.rungs(sg*3.2, B4+.2, T1, 19.95, 'z-', .4, .33, .12)
        for v, z, x0, x1 in ((T2+.9, 16.4, 3.4, 7.4), (TB-.15, 18.6, 3.4, 6.8)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .07, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.2), v-1.0, z), .035, 6, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.3, .45, .6, .75, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
        post_ball(B, sg*6.5, 17.0, D2, 14.9, 1.95, rng, sg)
    shield(B, [(2.55, 15.63), (-2.55, 15.63)], T2-.3, T2+1.3, every=1.0); deck_plate(B, mirror([(2.62, 15.6), (2.62, 19.9)]), T2, .1); B.loft([[(x, T2-.1, z) for x, z in ((2.6, 19.8), (2.6, 15.7), (-2.6, 15.7), (-2.6, 19.8))], [(x, T2-1.0, z) for x, z in ((2.0, 19.8), (1.9, 17.4), (-1.9, 17.4), (-2.0, 19.8))]], 'grey', caps=False); deck_plate(B, mirror([(3.2, 25.05), (3.2, 26.2), (2.3, 26.9), (0, 27.0)]), T2-.004, .1) if False else None
    # the lamp's stage standing out before the tower, boat-shaped on its two knees
    g = [(1.3, 25.05), (1.75, 25.9), (1.85, 27.0), (1.5, 28.4), (.8, 29.1), (0, 29.35)]; o = mirror(g); deck_plate(B, o, TS, .1, 'dark'); f = g+[(-a, b) for a, b in g[:-1][::-1]]; shield(B, f, TS-.35, TS+1.05, every=.95); B.loft([[(x*.98, TS-.33, z) for x, z in f], [(x*.55, TS-.85, 25.3+(z-25.3)*.6) for x, z in f], [(x*.4, TS-1.5, 25.1+(z-25.1)*.1) for x, z in f]], 'grey', caps=False); LAMPS.append((0, TS+.02, 27.35, 0))
    for q in (-1, 1): bracket(B, (q*1.0, 25.1), (q*.8, 28.4), TS-.35, 1.2, .07); target_post(B, q*1.25, TS, 25.9, q*.9)
    # her foretop
    p_ = [(2.6, 17.7), (3.7, 18.2), (4.25, 19.4), (4.3, 23.4), (3.9, 25.1), (2.9, 26.2), (1.2, 26.7), (0, 26.75)]; platform(B, p_, TB, 1.4, 23.5); m = mirror(p_); B.loft([[(x*.99, TB-.3, z) for x, z in m], [(x*.74, TB-.8, 22.4+(z-22.4)*.76) for x, z in m], [(x*.5, TB-1.7, 22.4+(z-22.4)*.62) for x, z in m]], 'grey', caps=False)
    for sg in (1, -1):
        for z in (20.4, 22.4, 24.4): bracket(B, (sg*tq(29), z), (sg*4.15, z), TB-.12, 1.4, .06)
        for x, z, t in ((3.4, 24.6, .8), (3.7, 22.3, pi/2), (3.4, 19.9, 2.4)): target_post(B, sg*x, TB, z, sg*t)
        lookout(B, sg*2.2, TB, 25.6, sg*.4); voicepipes(B, sg*3.9, TB, 23.4, sg*-pi/2, 2); phone(B, sg*4.2, TB+.6, 21.2, sg*-pi/2); ready_box(B, sg*2.6, TB, 18.8, .7, .6, .36, 0)
    zc = 22.6; g = [(1.3, 20.9), (2.0, 21.6), (2.0, 23.5), (1.3, 24.3)]; r2 = lambda k, v: [(x*k, v, zc+(z-zc)*k) for x, z in mirror(g)]; Tq = TB+1.75; B.loft([r2(1, TB), r2(1, Tq-.2), r2(.92, Tq), r2(.6, Tq+.05)], 'grey'); B.tube(r2(1.004, Tq-.2), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB); B.push(T(0, TB+.12, 20.9) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop(); [B.port(q*2.0, TB+1.1, zc, X_(q), .14) for q in (-1, 1)]
    B.lathe([(1.9, 0), (1.75, .1), (1.75, .4), (0, .4)], 0, Tq, zc, 'y', 44, 'grey'); cupola(B, 0, Tq+.35, zc, 4.6, False); y = Tq+.35+2.5; o = mirror([(1.2, zc-1.2), (1.2, zc+.7), (.85, zc+1.1)]); B.prism(o, y, y+2.3, 'smooth', bottom=False); deck_plate(B, [(a*1.04, zc+(b-zc)*1.04) for a, b in o], y+2.35, .07); [B.tube([(a*1.004, u, b) for a, b in o], .025, 5, 'grey', closed=True) for u in (y+.12, y+.9, y+1.65, y+2.25)]
    mattress(B, 0, y+1.3, zc+1.55, 4.4, 1.95); [B.beam((q*1.0, y+u, zc+.8), (q*1.0, y+u, zc+1.5), .08, .1, 'grey') for q in (-1, 1) for u in (.7, 1.9)]; B.push(T(0, y+.12, zc-1.2) @ RY(pi)); B.door(0, 0, 0, 'z+', .58, 1.35); B.pop(); [B.rungs(q*1.2, y+.2, y+2.25, zc-.5, X_(q), .38, .3, .11) for q in (-1, 1)]; [lines_on(B, [(q*1.1, zc+.6), (q*1.1, zc-1.1), (q*.1, zc-1.1)], y+2.38, h=.7, wires=2, every=.85) for q in (-1, 1)]
    B.lathe([(.16, 0), (.16, .08), (.09, .12), (.08, .9), (.28, .95), (.28, 1.0), (.05, 1.02), (.05, 1.6), (0, 1.65)], 0, y+2.35, zc+.2, 'y', 14, 'grey')
    # the signals' platform hung abaft the foretop round her foremast
    zp = 16.6; o = [(2.6, 18.0), (2.6, 16.2), (1.4, 15.5), (-1.4, 15.5), (-2.6, 16.2), (-2.6, 18.0)]; deck_plate(B, o[::-1], TB-.02, .09, 'dark'); lines_on(B, o, TB-.02, every=1.0); [B.beam((q*1.4, TB-.12, 18.4), (q*1.0, TB-.12, 15.6), .09, .14, 'grey') for q in (-1, 1)]; [B.rod((q*1.2, TB-.15, 16.0), (q*1.3, TB-2.4, 19.7), .07, 8, 'grey') for q in (-1, 1)]
    pole(B, (0, B4, zp), (0, 45.0, zp), table([(B4, .3), (25, .25), (34, .17), (40, .11), (45, .05)]), 18); yard_on(B, 38.2, zp-.1, 3.0, .06); B.rungs(0, TB, 40.0, zp-.18, 'z-', .34, .34, .12); [B.lathe([(.27, -.06), (.32, -.05), (.32, .05), (.27, .06)], 0, v, zp, 'y', 18, 'grey') for v in (T2, 23.4, 26.8)]; [B.tube([(q*1.3, v, TZ0), (q*.16, v-.08, zp+.1)], .06, 8, 'grey') for q in (-1, 1) for v in (23.4, 26.8)]
    [lines_on(B, side([(4.85, 24.9), (4.85, 16.0), (.4, 16.0)], q), B4, every=1.4) for q in (1, -1)]


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
FA, FZ = -3.95, 5.0


def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 26; ring = lambda w, v, za=FA, zf=FZ, e=2.3: [(x, v, z) for x, z in fo(w, za, zf, e=e)]; W = 2.32
    A.loft([ring(2.75, D1-.05, FA-.35, FZ+.2, 2.6), ring(2.75, 11.4, FA-.35, FZ+.2, 2.6), ring(W+.12, 11.9, FA-.1, FZ+.06), ring(W, 12.2), ring(W, 19.6), ring(W+.02, 19.65)], 'grey', caps=False); A.tube(ring(2.77, 11.4, FA-.36, FZ+.22, 2.6), .035, 5, 'grey', closed=True); A.tube(ring(2.77, D1+.1, FA-.36, FZ+.22, 2.6), .05, 5, 'dark', closed=True)
    A.loft([ring(W+.02, 19.65), ring(W+.6, 19.8, FA-.6, FZ+.6, 2.9), ring(W+.6, 20.0, FA-.6, FZ+.6, 2.9), ring(W-.1, 20.08, FA+.1, FZ-.1)], 'grey', caps=False)
    sh = [(x, z) for x, _, z in ring(W+.5, 0, FA-.5, FZ+.5, 2.8)]; [A.lathe([(.03, 0), (.03, .72), (0, .75)], x, 20.0, z, 'y', 6, 'rail') for x, z in sh[::2]]; [A.tube([(x, 20+h, z) for x, z in sh], .018, 4, 'rail', closed=True) for h in (.36, .72)]
    for x, z in sh[1::3]: bracket(A, (x*.8, .5+(z-.5)*.86), (x*.99, .5+(z-.5)*.99), 19.82, .55, .04)
    N = len(fo(1, 0, 1)); rise = lambda z: 20.95+max(0, z-FA)*.135; base = fo(W-.12, FA+.12, FZ-.12); rim = fo(W-.28, FA+.35, FZ-.3, e=2.15); C = [[(x, 20.05, z) for x, z in base], [(x, 20.6, z) for x, z in base], [(x, rise(z), z) for x, z in rim]]; A.loft(C, 'black', caps=False)
    inn = [[(x*.955, rise(z)+.02, .5+(z-.5)*.97) for x, z in rim], [(x*.95, 19.9, .5+(z-.5)*.965) for x, z in rim]]; A.loft([C[-1], inn[0], inn[1]], 'black', caps=False); A.add(inn[1], [tuple(range(N)), tuple(range(N))[::-1]], 'black'); A.tube([(x, rise(z)+.03, z) for x, z in rim], .055, 7, 'black', closed=True)
    for z in (-2.2, -.4, 1.4, 3.2): A.beam((-1.95, rise(z)-.1, z), (1.95, rise(z)-.1, z), .06, .2, 'dark'); A.tube([(-2.0, rise(z), z), (-1.2, rise(z)+.55, z), (1.2, rise(z)+.55, z), (2.0, rise(z), z)], .035, 6, 'dark')
    A.beam((0, rise(FA+.6)-.1, FA+.6), (0, rise(FZ-.6)-.1, FZ-.6), .06, .2, 'dark'); A.tube([(0, rise(-3), -3.4), (0, rise(-2.2)+.55, -2.2), (0, rise(3.2)+.55, 3.2), (0, rise(4.4), 4.5)], .03, 6, 'dark')
    for v in (13.2, 17.0, 18.4): r = ring(W+.012, v); A.tube(r, .028, 5, 'grey', closed=True); [A.lathe([(.018, 0), (0, .02)], x, v+.08, z, 'x' if x > 0 else '-x', 5, 'grey') for x, _, z in r if abs(x) > .5 and not -2.2 < z < 2.9]
    # a lamp in a niche either side: a bowl of plate swelling out of the casing, an arched hood of plate behind the lamp
    zl = .4
    for sg in (1, -1):
        cx, R0 = 3.55, 2.3; lv = [(11.5, .35), (11.75, .95), (12.2, 1.45), (12.85, 1.9), (13.6, 2.18), (14.4, R0), (15.4, R0)]; Rn = [[(sg*(cx+r*math.cos(t)*1.02), v, zl+r*math.sin(t)) for t in [lerp(-pi*.72, pi*.72, k/26) for k in range(27)]] for v, r in lv]
        V = [p_ for r in Rn for p_ in r]; n = 27; fc = [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(len(Rn)-1) for k in range(n-1)]; A.add(V, fc if sg < 0 else [f[::-1] for f in fc], 'grey'); V2 = [(sg*(cx+(abs(x)-cx)*.985), v, zl+(z-zl)*.985) for r in Rn[-3:] for x, v, z in r]; f2 = [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(2) for k in range(n-1)]; A.add(V2, [f[::-1] for f in f2] if sg < 0 else f2, 'grey')
        A.tube(Rn[-1], .045, 6, 'grey'); A.tube(Rn[-2], .03, 5, 'grey'); deck_plate(A, side([(2.2, zl-1.75)]+[(cx+R0*.985*math.cos(t), zl+R0*.985*math.sin(t)) for t in [lerp(-pi*.62, pi*.62, k/22) for k in range(23)]]+[(2.2, zl+1.75)], sg), 14.02, .06, 'dark'); LAMPS.append((sg*4.35, 14.04, zl, sg))
        for t in (-1.6, -.8, 0, .8, 1.6): A.tube([(sg*(cx+r*math.cos(t)*1.025), v, zl+r*math.sin(t)*1.005) for v, r in lv], .022, 5, 'grey')
        ar = [(zl-1.75, 14.0), (zl-1.75, 16.6)]+[(zl+1.75*math.cos(t), 16.6+1.75*math.sin(t)) for t in [lerp(pi, 0, k/14) for k in range(1, 14)]]+[(zl+1.75, 16.6), (zl+1.75, 14.0)]                                          # the alcove's hood
        for x0, x1 in ((W-.2, W+.62),): m = len(ar); V = [(sg*x, v, z) for x in (x0, x1) for z, v in ar]; f = [(k, k+1, m+k+1, m+k) for k in range(m-1)]; A.add(V+[(sg*x, v+(.05 if v > 14.1 else 0), zl+(z-zl)*1.03) for x in (x0, x1) for z, v in ar], [q for q in f]+[tuple(j+2*m for j in q[::-1]) for q in f]+[tuple(q[::-1]) for q in f], 'grey'); A.tube([(sg*x1, v, z) for z, v in ar], .05, 6, 'grey')
        A.add([(sg*(W+.03), v, z) for z, v in ar], [tuple(range(len(ar))), tuple(range(len(ar)))[::-1]], 'dark'); [A.rod((sg*(W+.05), v, zl-1.6), (sg*(W+.05), v, zl+1.6), .03, 5, 'grey') for v in (15.0, 16.0)]
        # the pipes up her sides, ladders, the wire to her siren
        for z, r, top in ((-2.4, .15, 19.5), (-2.85, .09, 19.4), (3.3, .13, 19.5), (3.75, .08, 19.2)): x = W if -1.65 < z < 2.7 else W*math.sqrt(max(0, 1-((z-(FA+2.3 if z < 0 else FZ-2.3))/2.3)**2)); A.tube([(sg*(x+.04+r), 12.2, z), (sg*(x+.04+r), top, z)], r, 9, 'grey'); [A.cube(.16, .07, r*2+.12, sg*(x+r*.5), v, z, 'grey') for v in (13.0, 15.0, 17.0, 18.8)]
        A.rungs(sg*W, 12.4, 19.5, 2.75, X_(sg), .4, .33, .13); siren_(A, sg*.8, 17.2, FZ+.55)
        # the platform abaft and below it: round tubs for the 3.7 cm on fanned knees
        x, z = S37[2][:2]; A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, FL, z, 'y', 32, 'grey'); ready_box(A, sg*3.4, FL, -2.55, .8, .7, .4, sg*pi/2) if False else None; target_post(A, sg*1.0, FL, -6.2, pi-sg*.2) if sg > 0 else None
    c = [(1.0, -6.6), (2.0, -6.95), (3.2, -6.95), (4.35, -6.35), (4.95, -5.2), (4.85, -3.9), (4.1, -3.0), (2.4, -2.7)]; o = c+[(-x, z) for x, z in c[::-1]]; deck_plate(A, o, FL, .11, 'dark'); f = c[:7]; f = [(-x, z) for x, z in f[::-1]]+f; shield(A, f, FL-.35, FL+1.1, every=.95); A.tube([(x, FL-.35, z) for x, z in f], .035, 5, 'grey')
    A.loft([[(x*.97, FL-.33, z) for x, z in f], [(x*.72, FL-.9, -3.0+(z+3.0)*.72) for x, z in f], [(x*.5, FL-2.1, -2.9+(z+2.9)*.34) for x, z in f]], 'grey', caps=False)
    for t in [lerp(-1.9, 1.9, k/12) for k in range(13)]:
        s_, c_ = math.sin(t), math.cos(t); rr = min(4.6/max(.05, abs(s_)), 4.0/max(.05, abs(c_)), 4.4); p0 = (1.9*s_, -2.3-1.3*max(0, c_)); p1 = (rr*s_, -2.8-rr*max(-.05, c_)*.98); bracket(A, p0, p1, FL-.36, 1.9, .05) if p1[1] > -6.9 else bracket(A, p0, (rr*s_*.93, -6.6), FL-.36, 1.9, .05)
    A.rungs(0, D1+.3, FL-.4, FA-.36, 'z-', .42, .33, .12); A.rungs(0, FL+.2, 19.6, FA, 'z-', .42, .33, .12); [A.tube([(q*.6, 12.1, FA-.04), (q*.6, 19.5, FA-.04)], .11, 9, 'grey') for q in (-1, 1)]
    for sg in (1, -1): cowl(A, sg*3.6, D1, 3.9, sg*.7, .28, 1.6); cowl(A, sg*3.6, D1, -3.4, sg*2.4, .28, 1.6); A.locker(sg*3.7, D1, 1.0, 1.4, .85, .5, sg*pi/2, 'grey'); hosereel(A, sg*3.5, D1, -1.4, sg*pi/2, .32, .5)


# ---- her boats ----------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for sg in (1, -1):
        x, z = sg*5.35, 10.9; km.seabee(A, x, D2+.95, z, 9.6, 2.55, 1.4); cradle(A, x, D2, z, 9.6, .95); x, z = sg*1.65, 10.8; A.whaleboat(x, D2+.5, z, 8.4, 2.1, 1.0, yaw=0, cover=sg < 0, gripes=(-2.5, 2.5)); [A.side([(z+e-.1, D2), (z+e+.1, D2), (z+e+.08, D2+.8), (z+e-.08, D2+.8)], 1.5, x, mat='grey') for e in (-2.5, 2.5)]
        mushroom(A, sg*3.4, D2, 14.9, .28, .8); A.beam((sg*3.45, D2+.04, 6.4), (sg*3.45, D2+.04, 15.4), .1, .08, 'grey')
    # abaft the funnel: the admiral's barge to starboard, two dinghies to port, low on the deck
    x, z = -2.6, -10.4; km.seabee(A, x, D1+.85, z, 11.4, 2.75, 1.5); cradle(A, x, D1, z, 11.4, .85)
    for x in (.95, 3.3): z = -9.6; A.whaleboat(x, D1+.42, z, 6.6, 1.75, .85, yaw=0, cover=x < 2, gripes=(-1.9, 1.9)); [A.side([(z+e-.08, D1), (z+e+.08, D1), (z+e+.06, D1+.65), (z+e-.06, D1+.65)], 1.3, x, mat='grey') for e in (-1.9, 1.9)]
    # the boat derricks: two booms hinged at the tower's foot, laid down aft on their rests
    for sg in (1, -1): A.box(.5, .7, .5, sg*1.1, D2+3.1, 16.0-.25, .05, 'grey'); A.tube([(sg*1.1, D2+3.2, 15.6), (sg*3.3, D2+2.95, 10.6), (sg*3.4, D2+2.6, 6.0)], .15, 12, 'grey'); [A.lathe([(.18, -.06), (.2, 0), (.18, .06)], *p_, 'z', 12, 'grey') for p_ in ((sg*3.31, D2+2.93, 10.4), (sg*3.39, D2+2.62, 6.4))]; A.box(.2, .3, .24, sg*3.4, D2+2.35, 6.0, .03, 'dark'); A.rod((sg*3.3, D2+3.1, 7.0), (sg*1.0, T2-.4, 16.0), .02, 5, 'rail'); A.beam((sg*3.4, D2, 6.7), (sg*3.4, D2+2.4, 6.7), .13, .13, 'grey'); A.beam((sg*3.1, D2+2.42, 6.7), (sg*3.7, D2+2.42, 6.7), .12, .12, 'grey')


# ---- her crane ------------------------------------------------------------------------------------------------
def crane_(out):
    C = P('Crane'); out.append(C); x, z = -8.35, -24.7; y = on(8.35, z); C.push(T(x, y, z) @ RY(-.27)); C.lathe([(.95, 0), (.95, .12), (.72, .2), (.62, .5), (.6, 2.9), (.85, 3.05), (.85, 3.2), (0, 3.2)], ax='y', seg=36, mat='grey'); C.bolts(20, .88, 0, .12, 0, r=.026)
    C.box(2.0, .24, 2.3, 0, 3.3, -.1, .04, 'grey'); C.lathe([(.36, 3.4), (.33, 7.6), (.4, 7.7), (.4, 7.95), (0, 8.0)], ax='y', seg=26, mat='grey'); [C.ring(.37, .03, 0, v, 0, 'y', 26, 5, 'grey') for v in (4.6, 5.8, 7.0)]; C.push(T(0, 0, 0)); C.rungs(0, 3.6, 7.5, -.35, 'z-', .36, .32, .11); C.pop()
    for q in (-1, 1): C.cyl(.36, .9, q*.0, 4.1, -.95, 'x', 22, .02, 'dark') if q > 0 else None; C.cyl(.46, .06, q*.48, 4.1, -.95, 'x', 22, .01, 'grey'); C.side([(-1.3, 3.4), (-.55, 3.4), (-.7, 4.3), (-1.2, 4.3)], .06, q*.56, mat='grey'); C.box(.5, .55, .6, q*.75, 3.75, .55, .04, 'grey'); C.side([(-.2, 3.4), (.9, 3.4), (.75, 4.0), (.1, 4.3)], .08, q*.34, mat='grey'); C.lathe([(.26, -.03), (.26, .03), (.2, .025), (.2, -.025), (.26, -.03)], q*.18, 8.05, 0, 'x', 20, 'dark')
    J = [(.55, 3.75), (3.8, 5.0), (8.2, 6.85), (9.7, 7.55), (10.6, 7.6), (11.4, 7.2), (14.0, 5.5), (16.4, 3.95)]; jib(C, J, [.24, .33, .38, .4, .4, .36, .28, .2], [.5, .42, .38, .36, .34, .32, .28, .22])
    for q in (-1, 1):
        for t in (.12, .32, .52, .72, .9): a, b = J[1], J[3]; zz, vv = lerp(a[0], b[0], t), lerp(a[1], b[1], t); ww = lerp(.42, .36, t); C.push(T(q*(ww+.012), vv, zz) @ RY(q*pi/2) @ RZ(q*-.41)); C.plate(rrect(-.45, -.17, .45, .17, .16, 5), .012, c=0, mat='black'); C.tube([(u, v, .02) for u, v in rrect(-.47, -.19, .47, .19, .17, 5)], .025, 5, 'grey', closed=True); C.pop()
        C.rod((q*.18, 8.2, .1), (q*.16, 8.05, 9.9), .017, 4, 'rail'); C.rod((q*.18, 7.95, -.1), (q*.3, 4.4, -.95), .017, 4, 'rail'); C.lathe([(.27, -.03), (.27, .03), (.2, .025), (.2, -.025), (.27, -.03)], q*.16, 8.0, 10.2, 'x', 20, 'dark'); C.rod((q*.15, 8.1, 10.4), (q*.1, 4.2, 16.5), .015, 4, 'rail')
    C.box(.26, .42, .22, 0, 3.5, 16.5, .04, 'dark'); C.tube([(0, 3.3, 16.5), (.09, 3.16, 16.5), (0, 3.04, 16.5), (-.1, 3.15, 16.5)], .03, 6, 'dark'); C.pop(); X = lambda e: x+math.sin(-.27)*e*-1*-1
    a, b = x-math.sin(.27)*-15.6, z+math.cos(.27)*15.6


# ---- the hangar, the catapult before it, the after house over its after end --------------------------------------------------
HA = [(6.0, -30.4), (6.0, -17.6), (0, -17.55)]
HB = [(3.0, -42.0), (6.0, -37.8), (6.0, -30.4)]
CAT = (1.9, 13.0, -14.2)


def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 24; base = lambda x, z: on(x, z)-.06
    o = mirror([(3.0, -42.0), (6.0, -37.8), (6.0, -17.6), (0, -17.55)]); A.prism(o, base, D2-.06, 'grey', bottom=False, top=False); footband(A, mirror([(6.0, -37.7), (6.0, -17.6), (4.7, -17.55)]), on) if False else None; A.tube([(x*1.002, on(x, z)+.05, z) for x, z in o], .045, 5, 'dark', closed=True)
    fit(A, HA, on, 10.6, [(0, .06, 's'), (0, .16, 'd'), (0, .26, 's'), (0, .36, 'g'), (0, .47, 's'), (0, .57, 's'), (0, .68, 'd'), (0, .78, 'g'), (0, .88, 's'), (0, .96, 'l')]); fit(A, HB, on, 11.4, [(1, .2, 's'), (1, .45, 'd'), (1, .7, 's'), (1, .9, 'b')])
    # the hall's roof: an eave of plate, a shallow barrel between, ribbed; the big doors at its fore end
    n = 14; sec = lambda z: [(5.2*math.cos(t), D2+1.35*math.sin(t)**.8 if 0 < t < pi else D2, z) for t in [pi*k/n for k in range(n+1)]]; A.loft([sec(z) for z in (-30.4, -17.7)], 'grey'); [A.tube([(x, y+.012, z) for x, y, z in sec(z)], .035, 5, 'grey') for z in (-29.4, -27.0, -24.6, -22.2, -19.8, -17.8)]; deck_plate(A, mirror([(6.2, -30.5), (6.2, -17.4), (5.1, -17.4), (5.1, -30.5)])[:4], D2, .1); deck_plate(A, mirror([(6.2, -30.5), (6.2, -17.4)]), D2-.02, .08)
    A.push(T(0, 0, -17.55)); [A.cube(1.46, 3.0, .08, -4.5+1.5*i, 10.25, .05, 'grey') for i in range(7)]; [A.beam((-5.2, v, .1), (5.2, v, .1), .1, .1, 'grey') for v in (8.8, 11.75)]; [A.cube(.06, 2.9, .1, -5.25+1.5*i, 10.25, .1, 'dark') for i in range(8)]; [A.cube(.12, 2.6, .1, -4.5+1.5*i, 10.25, .1, 'grey') for i in range(7)]; A.pop()
    for sg in (1, -1):
        S_ = lambda q: side(q, sg); lines_on(A, S_([(6.1, -17.5), (6.1, -30.4)]), D2, every=1.6)
        for z in (-19.0, -21.6, -24.2, -26.8, -29.4): bracket(A, (sg*6.0, z), (sg*6.18, z), D2-.1, .4, .05)
        for zc in (-19.8, -24.0, -28.2): A.push(T(sg*6.02, 11.2, zc) @ RY(sg*pi/2)); A.box(3.0, .1, .16, 0, .1, .06, .02, 'grey'); A.box(3.0, .1, .16, 0, -.4, .06, .02, 'grey'); A.pop()
        A.push(T(sg*6.02, 9.4, -22.6) @ RY(sg*pi/2)); [A.beam((a, v, .03), (b, w, .03), .06, .05, 'grey') for a, v, b, w in ((-1.7, -1.1, 1.7, -1.1), (1.7, -1.1, 1.7, 1.1), (1.7, 1.1, -1.7, 1.1), (-1.7, 1.1, -1.7, -1.1))]; A.pop()                                         # the plate that lifts out for engines
        for z in (-18.6, -26.0): A.tube([(sg*6.06, on(6, z)+.1, z), (sg*6.06, 11.7, z)], .06, 7, 'grey')
        # the twin 2 cm's sponson at the after end, the bulwark that runs aft from it
        g = [(5.6, -30.6), (7.0, -30.7), (7.75, -31.4), (7.75, -33.6), (7.1, -34.4), (5.6, -34.5)]; v = S2[1][2]; deck_plate(A, S_(g), v, .1); shield(A, S_(g[1:-1]), v-.6, v+1.1, every=.95); A.tube([(a, v-.6, b) for a, b in S_(g[1:-1])], .03, 5, 'grey'); A.lathe([(.6, -.02), (.6, .03), (0, .03)], sg*S2[1][0], v, S2[1][1], 'y', 28, 'grey'); [bracket(A, (sg*6.0, z), (sg*7.65, z), v-.12, 1.6, .06) for z in (-31.4, -32.5, -33.6)]; ready_box(A, sg*5.9, v, -31.0, .7, .6, .36, 0)
    # the drum of her catapult beside the boats
    x, y, z = CAT; A.lathe([(2.2, D1-.02), (2.2, D1+.12), (1.95, D1+.25), (1.95, y-.75), (2.2, y-.45), (2.2, y-.18), (2.0, y-.08), (1.8, y), (0, y)], x, 0, z, 'y', 52, 'grey'); A.bolts(32, 2.1, x, y-.18, z, r=.026); A.bolts(30, 2.08, x, D1+.12, z, r=.026)
    for t in [2*pi*(k+.5)/12 for k in range(12)]: A.push(T(x, 0, z) @ RY(t)); A.side([(1.94, D1+.25), (2.18, D1+.25), (1.99, D1+1.1), (1.94, D1+1.1)], .04, 0, mat='grey'); A.pop()
    for a in (0.6, -2.4): A.push(T(x, 0, z) @ RY(a)); A.rungs(0, D1+.4, y-.6, 1.95, 'z+', .4, .33, .13); A.pop()
    A.push(T(x, D1+.14, z) @ RY(2.0)); A.door(0, 0, 1.94, 'z+', .64, 1.55); A.pop(); A.ring(1.965, .03, x, 10.8, z, 'y', 52, 5, 'grey')


def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; h = [(3.0, -42.0), (6.0, -37.8), (6.0, -34.2), (4.7, -34.2), (4.7, -30.5), (0, -30.45)]; o = mirror(h); A.prism(o, D2-.06, AD-.06, 'grey', bottom=False, top=False); deck_plate(A, o, AD, .1); A.tube([(x*1.002, D2, z) for x, z in o], .028, 5, 'grey', closed=True); fit(A, h, D1, AD-.4, [(0, .2, 's'), (0, .5, 'd'), (0, .8, 's')]); fit(A, h, D2, AD-.05, [(4, .3, 's'), (4, .7, 's')])
    A.push(T(0, D1+.12, -42.0) @ RY(pi)); A.door(0, 0, 0, 'z+', .72, 1.65); A.pop(); [A.port(q*1.6, 11.2, -42.0, 'z-', .17) for q in (-1, 1)]; [A.tube([(x*1.002, v, z) for x, z in mirror(h[:2])], .026, 5, 'grey') for v in (9.95,)]
    s = [(4.75, -33.8), (5.95, -34.3), (5.95, -37.75), (2.98, -41.92)]; s = s+[(-x, z) for x, z in s[::-1]]; shield(A, s, AD-.1, AD+1.25, every=1.05); windscreen(A, [q for q in s if q[1] < -37], AD+1.25, .16, .28)
    for sg in (1, -1):
        for x, z, t in ((3.6, -40.2, 2.5), (5.2, -37.4, 2.0), (5.2, -35.4, pi/2)): target_post(A, sg*x, AD, z, sg*t)
        lookout(A, sg*2.4, AD, -40.9, sg*2.8); signal12(A, sg*4.5, AD, -36.4, sg*1.9, 1.25); voicepipes(A, sg*4.9, AD, -38.6, sg*-2.2, 2); A.locker(sg*3.9, AD, -31.4, 1.1, .85, .5, 0, 'grey'); flagbag(A, sg*4.0, AD, -33.0, 1.2); lines_on(A, side([(4.55, -33.6), (4.55, -30.6), (.6, -30.6)], sg), AD, every=1.4); mushroom(A, sg*2.6, AD, -31.8, .26, .75); [ready_box(A, sg*3.6, AD, -38.6, .8, .7, .4, sg*.7)]
        A.stairs((sg*2.6, D2, -28.4), (sg*2.6, AD, -30.35), .62) if False else A.rungs(sg*3.6, D2+.2, AD-.05, -30.45, 'z+', .4, .3, .12)
        for z in (-37.0, -35.6): A.push(T(sg*6.02, 10.6, z) @ RY(sg*pi/2)); A.box(1.0, 1.3, .08, 0, 0, .02, .02, 'grey'); [A.cube(.86, .05, .1, 0, -.45+.18*k, .07, 'dark') for k in range(6)]; A.pop()
    c = [(0, -33.6), (1.0, -34.0), (1.75, -35.2), (1.95, -37.0), (1.95, -38.6), (1.4, -39.8), (0, -40.0)]; r_ = lambda v, k: [(x*k, v, -37.4+(z+37.4)*k) for x, z in c+[(-a, b) for a, b in c[1:-1][::-1]]]; A.loft([r_(AD, 1), r_(AD+1.55, 1), r_(AD+1.68, .95), r_(AD+1.72, .6)], 'grey'); A.tube(r_(AD+1.55, 1.004), .035, 5, 'grey', closed=True); A.tube(r_(AD+.08, 1.01), .05, 5, 'dark', closed=True)
    for i, t in ((1, .5), (2, .3), (2, .75), (3, .5), (4, .5), (5, .5)):
        for sg in (1, -1):
            x, z, w = wallspot(c[i], c[i+1], t)
            with A.at(T(sg*x, AD+1.12, z) @ RY(sg*w)): A.box(.56, .2, .13, 0, 0, .02, .03, 'grey'); A.cube(.44, .08, .03, 0, 0, .085, 'black'); A.cube(.66, .04, .17, 0, .15, .06, 'grey')
    ranger(A, 0, AD+1.72, -37.7, -1, 3.75); pole(A, (0, AD+4.8, -38.4), (0, 24.6, -38.4), table([(18, .16), (24.6, .05)]), 12)


# ---- her mainmast -----------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); zm = -31.2; pole(N, (0, D2+1.0, zm), (0, 22.2, zm), table([(D2, .34), (22.2, .28)]), 20); N.lathe([(.6, 0), (.6, .1), (.42, .2), (.38, .5), (0, .5)], 0, AD, zm, 'y', 26, 'grey')
    for q in (-1, 1): a, b = (q*2.35, AD, -33.6), (q*.2, 21.2, zm-.15); N.tube([a, b], .2, 14, 'grey'); N.lathe([(.4, 0), (.4, .08), (.27, .16), (.25, .4)], a[0], a[1], a[2], 'y', 20, 'grey'); [N.lathe([(.235, -.05), (.26, 0), (.235, .05)], *(lerp(p_, q_, t) for p_, q_ in zip(a, b)), 'y', 14, 'grey') for t in (.25, .5, .75)]
    N.beam((-1.6, 16.3, -32.95), (1.6, 16.3, -32.95), .1, .14, 'grey'); [N.beam((q*1.55, 16.3, -32.95), (0, 16.4, zm), .1, .12, 'grey') for q in (-1, 1)]
    # the lamps' platform run out aft on struts
    o = [(1.1, -29.4), (1.5, -30.4), (1.6, -32.0), (3.0, -33.2), (3.2, -34.6), (2.6, -35.9), (0, -36.4)]; m = mirror(o); deck_plate(N, m, MP, .11, 'dark'); lines_on(N, [(x*.98, z) for x, z in o]+[(-x*.98, z) for x, z in o[:-1][::-1]]+[(x*.98, z) for x, z in o[:1]], MP, h=1.05, every=1.0)
    for q in (-1, 1): N.beam((q*.5, MP-.18, -29.6), (q*1.7, MP-.18, -36.0), .1, .18, 'grey'); N.rod((q*.2, MP-2.4, zm-.3), (q*1.6, MP-.2, -35.4), .085, 8, 'grey'); N.rod((q*.2, MP-1.4, zm-.2), (q*1.4, MP-.2, -33.6), .07, 8, 'grey'); LAMPS.append((q*1.6, MP+.02, -34.5, q)); target_post(N, q*1.1, MP, -30.3, q*.5); N.beam((q*2.9, MP-.16, -33.3), (q*.3, MP-.16, -31.6), .08, .14, 'grey')
    N.beam((-2.9, MP-.17, -34.4), (2.9, MP-.17, -34.4), .09, .16, 'grey'); N.rungs(0, AD+.6, MP+.4, zm+.33, 'z+', .4, .34, .14); pole(N, (0, 21.6, zm+.42), (0, 47.5, zm+.42), table([(21.6, .25), (32, .2), (41, .12), (47.5, .05)]), 14); [N.cube(.32, .14, .62, 0, u, zm+.2, 'grey') for u in (21.8,)]
    N.rungs(0, 22.6, 36.0, zm+.62, 'z+', .34, .34, .12); N.lathe([(.35, 0), (.8, .5), (.85, .52), (.85, 1.55), (.8, 1.55), (.8, .56), (0, .56)], 0, 35.4, zm+.42, 'y', 28, 'grey'); N.ring(.86, .03, 0, 36.95, zm+.42, 'y', 28, 5, 'grey'); yard_on(N, 34.8, zm+.32, 4.6, .08); yard_on(N, 43.6, zm+.38, 1.6, .045); N.tube([(0, 31.0, zm+.2), (0, 35.6, zm-5.4)], .07, 8, 'grey'); [N.rod((q*2.4, 34.8, zm+.3), (0, 32.8, zm+.36), .035, 6, 'grey') for q in (-1, 1)]; N.rod((0, 35.2, zm-5.0), (0, 38.4, zm+.3), .014, 4, 'rail')


# ---- along her waist, her quarterdeck -----------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((46.8, 4.6), (-18.4, -27.4), (-41.0, -52)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (42.0, 24.0, -21, -46)], [FR(z) for z in (38.0, 12.0, -23.6, -49)])
    for sg in (1, -1):
        for x, z, r, hh in ((10.0, 34.0, .4, 1.0), (10.6, 14.0, .4, 1.0), (10.6, 26.4, .38, .95), (10.6, -19.6, .4, 1.0), (8.4, -46.6, .38, .95), (7.3, 3.9, .36, .9)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((9.5, 27.0), (9.6, 9.0), (7.6, -21.0), (8.2, -49.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        F.locker(sg*8.6, on(8.6, 18.0), 18.0, 1.5, .9, .55, sg*pi/2, 'grey'); F.locker(sg*6.7, on(6.7, -28.2), -28.2, 1.3, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*8.6, on(8.6, 22.0), 22.0, pi/2, .6, .95); [ready_box(F, sg*6.9, on(6.9, z), z, 1.0, .8, .48, sg*pi/2) for z in (.4, -3.0, -14.6, -16.0)]
        x, z = TUBES[0]; F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, on(x, z), z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, on(x, z)+.08, z, r=.024)
        for k in range(3): raft(F, sg*7.4, on(7.4, -54)+.05+.42*k, -53.4, 1.5, 2.0)


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((9.2, -58.0, .42, 1.05), (7.4, -71.4, .42, 1.05), (6.6, -80.0, .4, 1.0), (4.6, -84.6, .38, .95), (3.0, -95.6, .38, .95), (4.8, -97.4, .36, .95), (1.8, -109.4, .34, .9), (8.4, -66.0, .4, 1.0)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((2.4, -78.8, 1.6), (5.0, -76.6, 1.4), (1.8, -96.6, 1.5), (6.2, -86.4, 1.4)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*2.3, -86.6, .74); F.locker(sg*6.2, on(6.2, -83.4), -83.4, 1.5, .9, .55, sg*pi/2, 'grey'); cable_drum(F, sg*4.6, on(4.6, -80.4), -80.6, 0.0, .72, 1.05); cable_drum(F, sg*3.0, on(3, -106.8), -106.8, 0.0, .55, .85)
        x, z = S4[2][:2]; v = on(x, z); F.lathe([(.95, -.08), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(F, sg*x, z, 1.95, v, 1.1, open_=sg*-.4); [ready_box(F, sg*(x-2.5*math.sin(t)), on(x, z), z-2.5*math.cos(t), .95, .8, .48, sg*t) for t in (.9, 1.9)]
        x, z = S37[3][:2]; v = on(x, z); F.lathe([(.95, -.08), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey'); tub(F, sg*x, z, 1.85, v, 1.15, open_=sg*.5); ready_box(F, sg*1.4, on(1.4, -104.4), -104.6, .9, .75, .45, 0)
        F.lathe([(.14, 0), (.11, .78), (0, .8)], sg*5.6, on(5.6, -89), -88.6, 'y', 12, 'grey') if False else None
        for z in (-110.6, -112.2): x = sg*(ME(z)-.75); F.box(.5, .1, 1.1, x, on(3, z)+.06, z, .02, 'grey'); [F.cyl(.24, .8, x, on(3, z)+.35, z+e, 'x', 16, .02, 'dark') for e in (-.28, .28)]
    z = -82.0; v = on(0, z); F.loft([[(-.75, v, z-1.4), (.75, v, z-1.4), (.75, v+.48, z-1.4), (0, v+.9, z-1.4), (-.75, v+.48, z-1.4)], [(-.75, v, z+1.4), (.75, v, z+1.4), (.75, v+.48, z+1.4), (0, v+.9, z+1.4), (-.75, v+.48, z+1.4)]], 'wood')
    for q in (-1, 1):
        for e in (-.9, -.3, .3, .9): F.push(T(q*.375, v+.695, z+e) @ RZ(q*-.51)); F.cube(.48, .03, .46, 0, .0, 0, 'wood'); F.cube(.36, .03, .34, 0, .02, 0, 'glass'); F.pop()
    F.cable([(1.3+i*.27, on(2, -100)+.14, -94.6-i*.0-i*.42) for i in range(9)], .085) if False else None
    K_.lines(F, FR(-52), FR(-112.4), 1.8); K_.gear(F, [FR(z) for z in (-60, -74, -87, -99, -110)], [FR(z) for z in (-66, -80, -106)]); o = [(ME(z)-.12, z) for z in (-112.4, -114.6, -116.4, -117.7, -118.4)]; lines_on(F, o+[(0, -118.8)]+[(-x, z) for x, z in o[::-1]], on, every=1.6)
    a = -117.4; F.tube([(0, on(0, a), a), (0, on(0, a)+6.0, a-1.5)], .06, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.2, a-.5), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .16)], 0, on(0, a)+6.0, a-1.5, 'y', 10, 'grey')


# ---- her rigging ----------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); zf, zm = 16.6, -30.78
    span(w, (0, 44.2, zf), (0, 46.6, zm), .7); span(w, (0, 36.4, 22.8), (0, on(0, 114)+4.8, 116.4), 1.5); span(w, (0, 24.0, -38.4), (0, on(0, -116)+5.8, -118.9), 1.3); span(w, (0, 24.2, -38.4), (0, 41.6, zm), .4)
    for q in (-1, 1):
        for a, b in ((4.4, 6.6), (3.0, 4.6)): span(w, (q*a, 34.9, zm), (q*b, TB-.05, 18.6), .9)
        span(w, (q*2.8, 38.2, zf), (q*2.0, 34.9, zm), .6); w.rod((q*.2, 34.2, zm-.2), (q*4.4, AD+.05, -33.4), .018, 4, 'rail'); w.rod((q*.15, 37.0, zf-.1), (q*2.4, 20.0, 5.2), .015, 4, 'rail'); w.rod((q*.15, 41.0, zf), (q*3.6, TB+1.4, 18.4), .013, 4, 'rail')
        for t in (.45, .6, .75, .9): w.rod((q*6.8*t, TB-.25, 18.6), (q*(3.6+2.0*(t-.45)), T2+1.3, 17.6+t), .008, 3, 'rail'); w.rod((q*4.5*t, 34.7, zm), (q*(3.6+1.2*(t-.45)), AD+.9, -33.0), .008, 3, 'rail')


PARTS = [underwater, sides, forecastle, barbettes, deck_one, bridge, tower_, funnel, boats, crane_, hangar, after_house, mainmast, waist, quarterdeck, rigging]
