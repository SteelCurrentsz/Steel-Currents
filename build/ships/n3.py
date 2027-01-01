"""Steel Currents: Naval Battles. The N3, the 18-inch battleship the Admiralty drew beside the G3 in 1921 and never ordered, as she
might have stood after a modernisation: nine 18-inch in three triples, sixteen 5.25-inch in eight twins, eight eight-barrelled
pom-poms and thirty-eight Oerlikons.

*Off a side view and a deck plan* set to one scale (Tzoli's, of the design as it might have been modernised in 1938): her hull
(n3_lines.py), where her turrets, her tower, her funnel, her two tripods, her 5.25-inch, her pom-poms, her cranes and the ends of
her houses stand and how high. *Carried over*: her tower, her bridge and her directors from the King George V (as lion.py has
them), which that scheme gave her; her funnel, her tripods and her conning tower from the Rodney; her ground tackle from the G3.
Her turret is the Rodney's 16-inch brought up to the 18-inch's size, for no drawing of the 18-inch triple's house was to be had.
*Worked out*: the fittings of her walls. The scheme's hangar is left out, and the
catapult it put before it stands on the roof of X turret instead, as the Nelson class carried theirs, with one Walrus on it; her
boats lie where they would have been. Everything in metres: z from her middle, y from her waterline. A part drawn as another ship's is
drawn at that ship's own places and levels and moved to hers in one piece (`Q_`). Her big searchlights are the game's own
(shared/lampSeats.js)."""
from common import *
from hullform import FT
from n3_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, ov, shield
from kgv import dct, hacs4, starfish, ladder, capsule, raft_wall, raft_, panes, front, lobe, both, slab, X_, trunk_, crane_rn
from rodney import grown, aerial

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
OF = [0.0, 0.0]          # how far along her, and up, the part in hand is moved
def on(x, z): return MD(x, z+OF[0])-OF[1]
def me(z): return ME(z+OF[0])


def Q_(name, dz=0.0, dy=0.0):
    p = P(name); OF[0], OF[1] = dz, dy; p.push(T(0, dy, dz)); return p


bk.on = on
SH = lambda z: MD(ME(z), z); FR_ = lambda z: L.f(z)
S, N1, SG, LB, UB, CP, CR = 9.2, 11.9, 16.8, 19.14, 21.8, 22.4, 24.95          # shelter deck, No 1 platform, signal deck, lower and upper bridge, compass platform and its roof
SD, CT, NV = 10.45, 12.7, 15.15          # the Rodney's shelter deck, conning tower platform and navigating deck
HU, HS = 12.2, 12.6          # the roofs of her upper after house and of the block on her quarterdeck
KT, K18 = -16.8, 1.13          # her tower from the King George V's place to hers; how much bigger her turret is than the 16-inch
ZF, ZM, ZA = -57.9, -40.6, -112.0          # her funnel, her fore tripod, her after one


# ---- her mountings ------------------------------------------------------------------------------------------
def turret18(b, g):
    M_ = Matrix.Scale(K18, 4); b.push(M_); g.push(M_); r = turret16(b, g); b.pop(); g.pop(); return tuple(v*K18 for v in r)


def turret18x(b, g):
    """X's: her catapult's turntable where the floats lie on the others (the catapult is the game's own, render/seaplaneFits.js)."""
    M_ = Matrix.Scale(K18, 4); b.push(M_); g.push(M_); r = turret16(b, g, 'bare'); b.pop(); g.pop(); y = 2.71*K18
    b.lathe([(1.5, y-.1), (1.5, y+.1), (1.4, y+.14), (1.4, y+.3), (1.25, y+.34), (0, y+.34)], 0, 0, CZ, 'y', 48, 'grey'); b.bolts(28, 1.45, 0, y+.1, CZ, r=.024); return tuple(v*K18 for v in r)


CZ = 2.0          # how far ahead of X turret's middle her catapult's turntable is
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1'], 'bl18': (turret18, 3), 'bl18x': (turret18x, 3)}
TT = [(52.5, 7.75), (31.5, 10.85), (-16.6, 7.05)]
S5 = [(8.7, 22.4, None, 0), (7.6, 14.6, S, 0), (8.9, -74.1, S, pi), (10.4, -84.6, None, pi)]
PM = [(6.7, 9.3, N1+.35, 0), (9.0, -62.6, S+.35, 0), (3.55, -48.8, HU+.35, 0), (3.75, -119.4, S+.35, pi)]
SEATS = [('bl18x' if i == 2 else 'bl18', f'Turret_{i+1}', 0, y, z, pi if i == 2 else 0) for i, (z, y) in enumerate(TT)]
OE = [(2.7, 84.4, None), (5.2, 79.8, None), (4.4, 75.8, None), (9.6, 63.8, None), (12.0, 48.4, None), (13.1, 32.6, None), (14.0, 25.0, None), (14.4, 4.4, None), (14.6, -3.2, None), (14.6, -10.8, None), (14.6, -28.6, None), (14.6, -36.0, None),
      (5.7, 14.6+KT, LB+.75), (7.4, 1.4, N1), (7.4, -106.4, HS), (7.4, -110.6, HS), (3.7, -66.6, HU), (2.0, -66.6+ZM+68.2, 21.7), (10.6, -69.2, S)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, y, a) in enumerate(S5): SEATS.append(('qf525', f'Five_{s}{i+1}', sg*x, y+.06 if y else MD(x, z)+.1, z, a))
    for i, (x, z, y, a) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.02, z, a))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])

SHEET = {'main': ['bl18', 'bl18x'], 'sec': ['qf525'], 'names': ['A', 'B', 'X'], 'aa': [
    ('pom8', '2-pdr Mk VIII octuple', 40, .5, 3400, 'pompom', (-.17, 1.40), ['Her eight eight-barrelled pom-poms: a pair before her tower, a pair before her funnel, a pair', 'abreast it, and a pair right aft.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her thirty-eight single Oerlikons: along her decks, about her tower and her fore tripod, and on', 'the block on her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.9), 'bow': ((96, 34, 188), (0, 8, 34), 32), 'quarter': ((-100, 40, -192), (0, 8, -34), 32), 'port': ((345, 20, 0), (0, 12, 0), 42), 'stbd': ((-345, 20, 0), (0, 12, 0), 42), 'top': ((0, 355, 0), (0, 0, .1), 44),
         'brsd': ((46, 24, 20), (0, 18, 4), 42), 'brbk': ((-34, 38, -34), (0, 17, 0), 40), 'brfr': ((10, 22, 56), (0, 17, 8), 40), 'mid': ((46, 34, -38), (0, 11, -56), 46), 'mid2': ((-46, 36, -104), (0, 11, -76), 46), 'after': ((34, 28, -140), (0, 9, -106), 42), 'nose': ((30, 14, 144), (0, 4, 106), 36),
         'fcsl': ((24, 24, 126), (0, 7, 86), 40), 'stern': ((34, 18, -164), (0, 4, -104), 34), 'under': ((40, -18, -156), (0, -5, -98), 40), 'top_': ((20, 42, 30), (0, 26, 2), 34), 'xt': ((28, 26, -36), (0, 9, -12), 44), 'five': ((26, 20, 40), (4, 9, 17), 44)}
LAMPS = [(3.05, 20.0+HU-SD, -49.1-11.6, 1), (1.75, 18.1, -72.2+ZM+68.2, 1)]


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 106 else 'deck')
    underwater(out); sides(out); forecastle(out); OF[:] = [0, 0]; barbettes(out); before(out); conning(out); tower(out); bridge(out); tower_back(out); tops(out); funnel_(out, 'Funnel', ZF, 3.3, True); OF[:] = [0, 0]
    houses(out); tubs(out); boats(out); cranes(out); tripod(out, 'Fore_Tripod', ZM, -1.3); tripod(out, 'After_Tripod', ZA, -3.2); after(out); OF[:] = [0, 0]; quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl18': 28, 'bl18x': 28, 'qf525': 28, 'pom8': 30, 'aa1': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT
    K_.screws(K, [(4.0*m, FR_(-76.0), 10.6, 4.8*m, FR_(-102.6), 11.8, ((FR_(-100.4), 1.8*m, 5.2*m),), 24.0)])
    rudder(K, [(-9.9, -111.0), (-7.7, -110.8), (-4.2, -110.7)], [(-9.9, -117.4), (-7.1, -118.3), (-3.3, -118.5)], .85, x=0); K.lathe([(.6, -5.4), (.6, -3.0)], 0, 0, -112.9, 'y', 22, 'hull'); bilge_keel(K, L, -48, 34, y=lambda z: -8.45+.0011*abs(z)**1.6, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-124.0, 124.0, i/172) for i in range(173)]; stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(-9.8, SH(124.0)-.22, i/24) for i in range(25)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .055, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-4]], 1, mat='grey', sq=(.06, .1))
        F.tube([(sg*(L.half(z, SH(z)-2.1)+.05), SH(z)-2.1, z) for z in zz[4:-5]], 1, mat='grey', sq=(.2, .1))          # her degaussing cable in its casing
        for z in range(-117, 117, 3): v = SH(z)-2.1; F.beam((sg*(L.half(z, v)+.06), v-.16, z), (sg*(L.half(z, v)+.06), v+.16, z), .1, .14, 'grey')
        for z0, z1, n, d in ((-118, -86, 14, 1.05), (-82, 54, 53, 1.05), (58, 112, 20, 1.1), (-116, -88, 12, 3.1), (-82, 52, 40, 3.1), (56, 110, 18, 3.3)): [side_port(F, L, sg, z, SH(z)-d, .17) for z in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        for z in (98, 62, 24, -20, -56, -99):                                                          # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-108, 108, 12): F.tube([(sg*(L.half(z, 3.6)-.05), 3.6, z), (sg*(L.half(z, 3.6)+.12), 3.5, z), (sg*(L.half(z, 1.5)+.12), 1.5, z)], .05, 6, 'grey')
        for z in (3.0, -50.0): F.beam((sg*(L.half(z, 4.4)+.12), 4.5, z), (sg*(L.half(z, .8)+.14), .6, z), .3, .56, 'grey')
        for z0, z1 in ((17.0, 9.6), (-88.0, -95.4)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.15, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.05), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=1.0, every=.7) if True else None
            F.box(.8, .1, .9, sg*(L.half(z1, 1.0)+.62), 1.1, z1-.4, .02, 'wood')
        F.tube([(sg*(L.half(z, 4.2)+.24), 4.2, z) for z in [lerp(50, 33, i/8) for i in range(9)]], .14, 10, 'wood'); [F.cube(.42, .12, .14, sg*(L.half(z, 4.2)+.1), 4.02, z, 'grey') for z in (48, 41.5, 35)]          # her boat boom
        for z in ((110.6,) if sg > 0 else (110.6, 115.4)):                                                 # her anchors: one to port, two to starboard
            v = SH(z)-1.8; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.74, -.24), (.9, -.1), (.9, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.7, .34, .34, 0, -1.8, .22, .05, 'dark')
                for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
        # her torpedo tube's door, low in her bow
        with F.at(T(sg*(L.half(82.0, -5.6)+.02), -5.6, 82.0) @ RY(sg*1.36)): F.lathe([(.48, -.1), (.48, .05), (.4, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.44, .03, 0, 0, .06, 'z', 24, 5, 'hull')
    F.lathe([(.5, -.4), (.58, -.26), (.58, .26), (.5, .4), (.36, .32), (.36, -.32), (.5, -.4)], 0, SH(124.0)+.42, 124.2, 'z', 24, 'grey')


# ---- her forecastle ------------------------------------------------------------------------------------------------
def breakwater(F, q, hh, sg, lean=.8):
    q = [(sg*a, b) for a, b in q]; top = lambda a, b: on(a, b)+hh; F.wall(q, lambda a, b: on(a, b)-.05, top, .05); F.tube([(a, top(a, b), b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.dist((a, b), (c, d)); nx, nz = (d-b)/l, -(c-a)/l; s_ = -1 if nz > 0 else 1; k_ = max(1, int(l/1.3))
        for i in range(k_): t = (i+.5)/k_; x, z = lerp(a, c, t), lerp(b, d, t); F.beam((x, on(x, z)+hh*.92, z), (x+nx*s_*lean, on(x, z)+.02, z+nz*s_*lean), .05, .1, 'grey')


def forecastle(out):
    F = Q_('Forecastle', -8.2); out.append(F); cx = lambda x, z: min(x, me(z)-.75)
    # her cables: two to starboard, one to port, from the hawse to the cable holders, each on its iron deck strip
    for sg, x0, z0, x1 in ((1, 1.35, 117.0, 1.9), (-1, 1.0, 121.0, .2), (-1, 1.75, 116.2, 2.4)):
        z1 = 101.0; n = 30; at = lambda t: (sg*lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([(at(i/n)[0], on(1, at(i/n)[1])+.15, at(i/n)[1]) for i in range(n+1)]+[(sg*(x1-.1)+(0 if x1 > 1 else .5), on(2, 98.6)+.3, 99.0), (sg*(x1-.5) if x1 > 1 else .6, on(2, 98)+.1, 98.2)])
        F.lathe([(.7, -.02), (.74, .1), (.6, .2), (.45, .2), (.4, .02), (0, .02)], sg*(x0+.05), on(x0, z0+.6), z0+.6, 'y', 28, 'grey'); capstan(F, sg*x1+(0 if x1 > 1 else -.6), 99.6, .92); xx = sg*(x1-.5) if x1 > 1 else .6; F.lathe([(.34, -.02), (.34, .16), (.26, .2), (.2, .2), (.2, .02), (0, .02)], xx, on(1, 97.6), 97.6, 'y', 20, 'grey')
        for z in (112.6, 107.4): x, _ = at((z0-z)/(z0-z1)); F.box(.5, .36, 1.0, x, on(1, z)+.2, z, .04, 'grey'); F.beam((x, on(1, z)+.34, z), (x, on(1, z)+.74, z-.44), .09, .09, 'dark')
        a = [at(t) for t in (0, .25, .5, .75, .97)]; o = [(x+.45, on(x, z)+.02, z) for x, z in a]+[(x-.45, on(x, z)+.02, z) for x, z in a[::-1]]; F.add(o, [tuple(range(10))[::-1]], 'deck')
    for sg in (1, -1):
        for x, z, r, hh in ((.95, 124.4, .22, .75), (3.2, 104.4, .34, .85), (4.0, 97.2, .36, .9), (4.6, 92.0, .4, .95), (6.0, 86.6, .4, .95), (6.6, 79.6, .4, .95), (8.6, 75.6, .36, .9), (9.0, 64.6, .36, .85), (9.2, 55.0, .36, .85), (11.6, 45.2, .36, .85), (13.2, 27.0, .36, .85), (12.8, 18.6, .36, .85), (12.4, 7.6, .36, .8), (11.8, -7.6, .36, .85), (6.4, -13.6, .34, .8)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((3.2, 94.0), (6.4, 76.2), (8.6, 53.2), (12.6, 36.6), (13.0, 22.6), (10.8, -9.6)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((3.4, 89.6, 0), (6.6, 84.0-1.2, 0), (3.2, 80.2, 0), (10.6, 62.0, sg*pi/2), (12.4, 42.6, 0), (13.2, 30.6, 0), (12.6, 8.4+1.6, sg*pi/2), (13.2, .6, 0), (13.0, -6.2, 0)): ready_box(F, sg*x, on(x, z), z, 1.2, .9, .55, a)
        for x, z, a in ((6.2, 73.2, sg*.35), (10.4, 53.0, sg*.7), (10.8, 38.6, sg*.5), (11.8, -11.4, 0)): cable_drum(F, sg*x, on(x, z), z, a, .6, .9)
        x, z = sg*(me(100.0)-.6), 100.0; v = on(4, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.8, z), (x+sg*.8, v+3.0, z), (x+sg*1.3, v+2.9, z)], .085, 9, 'grey')
        # spare spars lashed either hand of A, and of X
        for zc, xs in ((58.6, 7.6), (-2.6, 9.0)):
            for k in range(4): z0, z1 = zc-5.0+.5*(k % 2), zc+5.0-.4*(k % 3); F.tube([(sg*(xs+.3*k), on(xs, z)+.3+.14*(k % 2), z) for z in (z0, z1)], .12, 9, 'wood')
            for z in (zc-3.8, zc, zc+3.8): F.box(1.5, .2, .2, sg*(xs+.45), on(xs, z)+.1, z, .03, 'grey')
        paravane_(F, sg*(me(46)-1.6), on(11, 46)+.62, 46.6, 0.0); hosereel(F, sg*8.4, on(8.4, 78.6), 78.6, sg*pi/2, .34, .5); hosereel(F, sg*12.6, on(12.6, 14.8), 14.8, sg*pi/2, .34, .5)
        breakwater(F, [(8.3, 81.6), (1.5, 90.0), (0, 90.0)], 1.05, sg, 1.0); breakwater(F, [(6.3, 71.6), (1.9, 76.0), (0, 76.0)], .5, sg, .4); breakwater(F, [(12.6, 34.6+3.2), (6.6, 47.6)], .95, sg)
    F.box(1.1, .6, 7.6, 0, on(0, 83)+.3, 83.0, .08, 'grey'); [F.tube([(e, on(0, 83)+.75+.12*(k % 2), 79.2+.3*k), (e, on(0, 83)+.75+.12*(k % 2), 86.8-.3*k)], .1, 9, 'wood') for k, e in enumerate((-.38, -.12, .14, .4))]          # spars over a long locker
    hatch(F, 0, on(0, 94.6), 94.6, 1.2, 1.6); hatch(F, 0, on(0, 107.0), 107.0, .8, 1.1); F.box(1.2, .8, 1.5, -1.9, on(0, 103)+.4, 95.4, .06, 'grey')
    OF[:] = [0, 0]; F.pop(); a, b = 122.0, on(0, 122.0); F.tube([(0, b, a), (0, b+6.4, a+.35)], .055, 8, 'grey'); [F.rod((q*.3, b, a-1.0), (0, b+2.4, a+.12), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR_(z) for z in (117.0, 104.0, 90, 68, 47, 14, -18)], [FR_(z) for z in (113.0, 95.6, 74.4, 42, 9.0)])
    zz = [lerp(-28.0, 122.2, i/92) for i in range(93)]
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(17.6), 17.6, .9)])


# ---- the rings under her turrets -----------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 5.15*K18
    for z, y1 in TT:
        b = on(0, z); y = y1-.21; A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.06, b-.3), (R+.06, b+.26), (R, b+.28)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .16, .02, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                if y1-b > 3:
                    for a in (.34, .72, 1.2, 1.9, 2.5): trunk(A, R, b, y1-(.8 if a < 1 else 1.1), s*a, .62, .5)
                    A.push(RY(s*1.6)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.22, R-.02, 'z+', .68, 1.55); A.pop(); A.ring(R+.02, .026, 0, lerp(b, y1, .55), 0, 'y', 80, 4, 'grey')
                    for a in (.1, 1.0): A.push(RY(s*a)); A.port(0, b+2.2, R, 'z+', .15); A.pop()
                for a, h in ((.8, .55), (2.3, .55)): r = R+1.2; A.lathe([(.2, 0), (.2, .3), (.34, .33), (.34, .46), (.2, .52), (0, .54)], s*r*math.sin(a), on(r*math.sin(a), z+r*math.cos(a)), r*math.cos(a), 'y', 18, 'grey')


# ---- the house between her tower and B turret: the wings her upper 5.25-inch stand on, her pom-poms' stands, No 1 platform -----------------
WG = [(3.7, 10.2), (5.4, 10.5)]+lobe(7.6, 14.6, 2.75, -1.25, 1.85)+[(4.6, 18.6), (3.7, 18.9)]
BK = [(3.62, 10.0), (3.7, 10.6), (3.7, 17.2), (2.9, 19.0), (1.3, 19.9)]


def before(out):
    A = P('Bridge_House'); out.append(A); A.crease = 26
    for sg in (1, -1):
        o = side(WG, sg); A.prism(o, lambda x, z: on(x, z)-.06, S-.06, 'grey', bottom=False, top=False); footband(A, o, on); deck_plate(A, side([(x+(.1 if x > 4 else 0), z) for x, z in WG], sg), S, .1); A.lathe([(2.5, -.02), (2.5, .05), (0, .05)], sg*7.6, S, 14.6, 'y', 56, 'grey')
        rails(A, [(sg*(x+.05), z) for x, z in WG[1:-1]], S, closed=False, every=1.4, holes=[(sg*7.6, 14.6, 3.0)]); b = on(8.7, 22.4); A.lathe([(2.5, b-.2), (2.5, b+.1), (0, b+.1)], sg*8.7, 0, 22.4, 'y', 56, 'grey')
        # the round stand of a pom-pom, from her deck up
        x, z, v, _ = PM[0]; A.lathe([(2.5, on(x, z)-.1), (2.5, v-.02), (2.46, v), (0, v)], sg*x, 0, z, 'y', 56, 'grey'); A.lathe([(2.58, on(x, z)-.1), (2.58, on(x, z)+.24), (2.5, on(x, z)+.26)], sg*x, 0, z, 'y', 52, 'dark'); shield(A, ring_of(sg*x, z, 2.5, 0, 2*pi, 44)[:-1], v-.02, v+1.05, closed=True, every=1.1)
        A.ring(2.51, .03, sg*x, S, z, 'y', 52, 5, 'grey'); [(A.push(T(sg*x, 0, z) @ RY(sg*a)), A.port(0, h, 2.5, 'z+', .16), A.pop()) for a in (.9, 1.6, 2.3) for h in (on(x, z)+1.6, S+1.5)]; A.push(T(sg*x, 0, z) @ RY(sg*1.95)); A.rungs(0, on(x, z)+.3, v-.2, 2.5, 'z+', .42, .33, .12); A.pop()
    n = len(WG); fit(A, WG, on, S-.1, [(i, .5, 's') for i in (4, 8, 12, 16)]+[(n-3, .3, 'd'), (n-3, .7, 's')])
    o = both(BK); A.prism(o, lambda x, z: on(x, z)-.06, N1-.06, 'grey', bottom=False, top=False); footband(A, o, on); fit(A, BK, S, N1-.1, [(1, .12, 's'), (1, .3, 'd'), (1, .5, 's'), (1, .7, 'g'), (1, .88, 's'), (2, .5, 's'), (3, .5, 's')]); fit(A, BK, on, S-.1, [(3, .5, 's')])
    PL = [(4.05, 9.55), (4.05, 17.4), (3.15, 19.3), (1.45, 20.3)]; deck_plate(A, both(PL), N1+.012, .1); knees(A, [(3.7, 10.8), (3.7, 17.0)], N1-.1, .32, .5, 1.3); [shield(A, [(q*x, z) for x, z in PL[1:]], N1-.35, N1+1.12, every=1.1) for q in (1, -1)]; shield(A, [(-1.45, 20.3), (1.45, 20.3)], N1-.35, N1+1.12, every=1.1); [lines_on(A, [(q*4.0, 12.0), (q*4.0, 17.2)], N1, every=1.3) for q in (1, -1)]
    A.port(0, S+1.5, 19.9, 'z+', .17); A.port(0, on(0, 20)+1.6, 19.9, 'z+', .17); A.lathe([(1.0, 14.2), (1.0, 14.9), (1.12, 15.0), (1.12, 15.5), (0, 15.5)], 0, 0, 15.6, 'y', 36, 'grey'); A.cyl(.14, 2.9, 0, 15.2, 15.6, 'x', 16, .015, 'grey')


# ---- her after houses: the platform round her funnel, the long house on it, the block and the low house on her quarterdeck ------------------------
HL = [(5.2, -80.9), (8.4, -80.2), (11.0, -78.4), (12.0, -74.6), (12.2, -66.0), (11.7, -61.6), (6.2, -41.6), (3.8, -38.4)]
HP = [(2.4, -78.6), (4.3, -76.8), (5.0, -74.4), (5.0, -43.6), (3.2, -39.0)]
HB = [(8.2, -115.7), (8.9, -114.8), (8.9, -104.6), (8.2, -103.8)]
HQ = [(4.0, -123.0), (5.9, -121.6), (6.7, -115.6)]


def houses(out):
    A = P('After_Houses'); out.append(A); A.crease = 26; o = both(HL); A.prism(o, lambda x, z: on(x, z)-.06, S-.06, 'grey', bottom=False, top=False); footband(A, o, on); deck_plate(A, both(grown(HL, .1)), S, .1, 'wood')
    fit(A, HL, on, S-.1, [(0, .4, 'd'), (1, .5, 's'), (2, .5, 's'), (3, .1, 's'), (3, .3, 'd'), (3, .5, 's'), (3, .7, 'g'), (3, .9, 's'), (4, .5, 's'), *[(5, .04+.092*i, k) for i, k in enumerate('sgsdssgsdsg')], (6, .5, 's')]); A.door(0, on(0, -38)+.12, -38.4, 'z+', .7, 1.6); [A.port(q*2.2, on(2, -38)+1.65, -38.4, 'z+', .17) for q in (1, -1)]; A.door(0, on(0, -81)+.12, -80.9, 'z-', .7, 1.6)
    o = both(HP); A.prism(o, S-.02, HU-.06, 'grey', bottom=False, top=False); footband(A, o, S); deck_plate(A, both(grown(HP, .1)), HU, .1); A.tube([(x*1.002, S+2.5, z) for x, z in o], .03, 4, 'grey', closed=True)
    fit(A, HP, S, HU-.1, [(0, .5, 's'), (1, .5, 's'), *[(2, .02+.0525*i, k) for i, k in enumerate('dsgssdsgssdsgssdsgs')], (3, .3, 's'), (3, .7, 's')]); A.door(0, S+.12, -78.6, 'z-', .66, 1.6); A.port(0, S+1.6, -39.0, 'z+', .17)
    for sg in (1, -1):
        run = lambda q, y: rails(A, [(sg*x, z) for x, z in q], y, closed=False, every=1.5)
        run([(5.0, -80.75), (8.35, -80.1), (10.9, -78.35), (11.9, -74.6), (12.1, -66.1)], S); run([(8.4, -50.0), (6.1, -41.7), (3.75, -38.6), (.3, -38.6)], S); run([(.3, -78.5), (2.35, -78.5), (4.2, -76.75), (4.9, -74.3), (4.9, -52.0)], HU)
        for z in (-66.4, -71.2): raft_wall(A, T(sg*5.0, S+1.5, z) @ RY(sg*pi/2), 1.35, 2.3, False)
        for x, z, a in ((11.0, -66.6, sg*pi/2), (6.0, -68.8, sg*pi/2), (6.0, -56.6, sg*pi/2), (5.9, -52.4, sg*pi/2), (9.4, -78.4, 0)): ready_box(A, sg*x, S, z, 1.0, .85, .5, a)
        for x, z in ((10.4, -58.6), (8.6, -53.4), (6.6, -78.8), (11.0, -71.8)): mushroom(A, sg*x, S, z, .26, .75)
        for x, z in ((4.1, -64.4), (4.1, -60.6), (4.0, -54.6)): mushroom(A, sg*x, HU, z, .28, .7)
        ready_box(A, sg*3.9, HU, -71.0-.0, .9, .8, .45, sg*pi/2) if False else None; A.box(1.7, .5, 2.4, sg*1.6, HU+.25, -65.6, .05, 'grey'); A.box(1.3, .06, 2.0, sg*1.6, HU+.53, -65.6, .02, 'dark')          # skylights over her engine room
        A.push(T(sg*9.0, 0, -51.8+.0) @ RY(sg*1.303)); A.rungs(0, on(9, -52)+.3, S-.1, .0, 'z+', .42, .33, .12); A.pop(); A.rungs(sg*5.0, S+.3, HU-.1, -61.0, X_(sg), .42, .33, .12); A.stairs((sg*5.6, S, -58.6), (sg*5.3, HU, -56.4), .6) if False else None
        # her high-angle directors, each on its trunk before the after main director
        A.lathe([(.95, HU-.02), (.95, 14.1), (1.06, 14.2), (1.06, 14.35), (0, 14.35)], sg*3.2, 0, -69.6, 'y', 36, 'grey'); A.lathe([(1.03, HU), (1.03, HU+.22), (.95, HU+.24)], sg*3.2, 0, -69.6, 'y', 34, 'dark'); hacs4(A, sg*3.2, 14.35, -69.6, sg*.0)
        A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*3.7, HU, -66.6, 'y', 24, 'grey'); A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*10.6, S, -69.2, 'y', 24, 'grey'); A.lathe([(2.5, -.02), (2.5, .05), (0, .05)], sg*8.9, S, -74.1, 'y', 56, 'grey')
    # the block on her quarterdeck, its low house abaft it
    B = P('Quarterdeck_Block'); out.append(B); B.crease = 26; o = both(HB); B.prism(o, lambda x, z: on(x, z)-.06, HS-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, both(grown(HB, .1)), HS, .1); [B.tube([(x*1.002, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (S,)]
    fit(B, HB, on, S-.1, [(1, .1, 's'), (1, .28, 'g'), (1, .46, 's'), (1, .64, 'd'), (1, .84, 's')]); fit(B, HB, S, HS-.1, [(1, .5, 's'), (1, .62, 's')])
    o = both(HQ); B.prism(o, lambda x, z: on(x, z)-.06, S-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, both([(x+.1, z) for x, z in HQ[:-1]]+[(6.8, -115.72)]), S, .1, 'wood'); fit(B, HQ, on, S-.1, [(0, .5, 's'), (1, .2, 's'), (1, .5, 'd'), (1, .8, 's')]); [B.port(x, on(0, -123)+1.6, -123.0, 'z-', .17) for x in (-2.4, 0, 2.4)]
    U = [(2.6, -109.6), (3.2, -108.8), (3.2, -105.8), (2.6, -105.0)]; o = both(U); B.prism(o, HS-.02, 14.2, 'grey', bottom=False); B.tube([(x, 14.2, z) for x, z in o], .035, 5, 'grey', closed=True); footband(B, o, HS); fit(B, U, HS, 14.1, [(1, .2, 'p'), (1, .5, 'p'), (1, .8, 'p')]); B.door(0, HS+.12, -105.0, 'z+', .62, 1.4); [B.port(q*1.6, HS+1.1, -105.0, 'z+', .15) for q in (1, -1)]; lines_on(B, [(x*.97, z) for x, z in o]+[(o[0][0]*.97, o[0][1])], 14.2, h=.95, every=1.2)
    x0, x1 = -6.4, 6.4; z = -103.8; b = on(0, z)                               # the wide doors of the boat store in it, looking forward, a shutter in leaves each side of a post
    for q in (1, -1):
        c, w = q*3.7, 5.2; B.box(w+.4, 4.3, .1, c, b+2.2, z+.03, .03, 'grey'); [B.beam((c-w/2, b+.25+.3*i, z+.1), (c+w/2, b+.25+.3*i, z+.1), .05, .04, 'grey') for i in range(14)]; [B.beam((c-w/2+w*i/4, b+.1, z+.12), (c-w/2+w*i/4, b+4.2, z+.12), .08, .08, 'grey') for i in range(5)]; B.box(w+.6, .3, .36, c, b+4.5, z+.16, .05, 'grey')
        for t in (.2, .8): raft_wall(B, wall_at(B, 10.9, HB, 1, t, q), 1.5, 2.6)
        rails(B, [(q*x, z_) for x, z_ in ((.2, -115.6), (8.15, -115.6), (8.8, -114.7), (8.8, -104.7), (8.1, -103.9), (.2, -103.9))], HS, closed=False, every=1.5); [B.lathe([(.55, -.02), (.55, .03), (0, .03)], q*7.4, HS, z_, 'y', 24, 'grey') for z_ in (-106.4, -110.6)]
        B.rungs(q*8.9, on(8, -112)+.3, HS-.1, -112.6, X_(q), .42, .33, .12); [ready_box(B, q*x, HS, z_, .95, .85, .48, a) for x, z_, a in ((5.6, -106.2, 0), (5.6, -112.4, q*pi/2))]; rails(B, [(q*x, z_) for x, z_ in ((.2, -122.9), (3.95, -122.9), (5.85, -121.5), (6.6, -115.9))], S, closed=False, every=1.4)


# ---- the tubs of her pom-poms ----------------------------------------------------------------------------------------------------------------
def tubs(out):
    B = P('Pom_Pom_Tubs'); out.append(B); B.crease = 28
    for sg in (1, -1):
        for (x, z, v, _), y, r in ((PM[1], S, 2.6), (PM[2], HU, 2.35), (PM[3], S, 2.45)):
            B.lathe([(r, y-.02), (r, v-.02), (r-.04, v), (0, v)], sg*x, 0, z, 'y', 52, 'grey'); shield(B, ring_of(sg*x, z, r, 0, 2*pi, 44)[:-1], v-.02, v+1.05, closed=True, every=1.1)
        # the sponson that carries the fore pair out past the long house
        x, z, v, _ = PM[2]; B.lathe([(1.2, S-.02), (1.2, 10.6), (2.33, HU-.25), (2.35, HU-.1), (2.35, HU)], sg*x, 0, z, 'y', 48, 'grey')
        for i in range(12): a = 2*pi*i/12; B.beam((sg*x+1.22*math.cos(a), 10.65, z+1.22*math.sin(a)), (sg*x+2.33*math.cos(a), HU-.26, z+2.33*math.sin(a)), .05, .08, 'grey')


# ---- her boats: her launches on her quarterdeck where her cranes plumb them, her cutters at their davits -------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for x, z, l, b, h, kind in ((6.6, -94.6, 13.6, 3.1, 1.7, 'cabin'), (-6.6, -94.6, 13.6, 3.1, 1.7, 'cabin'), (2.9, -94.2, 12.6, 2.9, 1.5, 'open'), (-2.9, -94.2, 12.6, 2.9, 1.5, 'open')):
        D = on(x, z); launch(B, x, D+.6, z, l, b, h, 0, cover=False, cabin=kind == 'cabin')
        for e in (-.32, 0, .32): B.box(b*.86, .24, .26, x, D+.11, z+l*e, .02, 'wood'); [B.beam((x+s*b*.42, D+.05, z+l*e), (x+s*b*.47, D+1.0, z+l*e), .14, .14, 'wood') for s in (1, -1)]
    B.lathe([(.2, 0), (.2, 1.5), (.24, 1.55), (.24, 1.62), (.17, 1.62), (.17, 1.2)], 6.6, on(6, -93)+2.2, -93.0, 'y', 16, 'grey')          # a steam pinnace's funnel, hinged
    for s, z, cov in ((1, -56.0, False), (-1, -56.0, True)):
        v = on(13, z)+.55; x = 13.6; B.whaleboat(s*x, v, z, 8.4, 2.4, 1.1, cover=cov, gripes=(-2.4, 2.4)); [B.box(1.9, .42, .24, s*x, v-.32, z+e, .02, 'wood') for e in (-2.4, 2.4)]
        for e in (-3.3, 3.3): a = s*(ME(z+e)-.6); d = on(14, z+e); B.lathe([(.26, 0), (.26, .1), (.16, .3), (.15, .9), (0, .9)], a, d, z+e, 'y', 14, 'grey'); B.tube([(a, d+.2, z+e), (a, d+2.6, z+e), (a-s*.14, d+3.2, z+e), (a-s*.6, d+3.6, z+e), (a-s*2.1, d+3.75, z+e)], .1, 10, 'grey'); B.cube(.14, .26, .14, a-s*2.1, d+3.6, z+e, 'dark'); B.rod((a-s*2.1, d+3.5, z+e), (s*x, v+1.0, z+e*.92), .02, 5, 'rail')


def cranes(out):
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{s}'); out.append(C); C.crease = 28; b = on(4.6, -84.6); C.lathe([(1.3, b-.1), (1.3, b+1.6), (0, b+1.6)], sg*4.6, 0, -84.6, 'y', 40, 'grey'); C.push(T(sg*4.6, b+1.6, -84.6) @ RY(pi-sg*.06)); crane_rn(C, 0, 0, 0, .12); C.pop()


# ---- the after faces of her tower, which on the King George V stood against her hangars ------------------------------------------------------------
def tower_back(out):
    B = Q_('Tower_Back', KT); out.append(B); b = on(0, 11.2)
    def face(y, z, w, ports, doors, grills=(), rows=1):
        for x in doors: B.door(x, y+.14, z, 'z-', .66, 1.6)
        for q in (1, -1): [B.port(q*x, y+1.62, z, 'z-', .16) for x in ports]; [B.box(.62, .8, .06, q*x, y+1.5, z-.03, .02, 'grey') for x in grills]; [B.box(.5, .05, .06, q*x, y+1.2+.14*k, z-.07, .01, 'dark') for x in grills for k in range(5)]
        for v in (y+2.15, y+2.24): B.tube([(-w+.3, v, z-.05), (w-.3, v, z-.05)], .022, 5, 'grey')
        for q in (1, -1): [B.box(.2, .3, .1, q*x, y+1.2, z-.05, .02, 'grey') or B.tube([(q*x, y+1.35, z-.05), (q*x, y+2.15, z-.05)], .014, 4, 'grey') for x in (w-.9, w*.5)]
    face(b, 11.15, 7.4, (1.2, 2.6, 5.2, 6.6), (-3.8, 3.8), ()); face(S, 11.15, 7.4, (1.2, 3.8, 5.2, 6.6), (0,), (2.5,)); face(N1, 11.15, 5.6, (1.6, 4.4), (-3.0, 3.0), ()); face(14.33, 11.15, 5.6, (1.2, 2.4, 4.8), (), (3.6,)); face(SG, 11.4, 4.6, (1.2, 3.6), (-2.4, 2.4), ()); face(LB, 12.1, 3.55, (1.0, 2.8), (0,), ()) if False else face(LB, 12.1, 3.55, (1.9, 2.9), (0,), ())
    for q in (1, -1):
        B.rungs(q*6.0, b+.3, N1-.1, 11.15, 'z-', .42, .33, .12); B.rungs(q*5.0, N1+.3, SG-.2, 11.15, 'z-', .42, .33, .12); B.tube([(q*7.0, b, 11.05), (q*7.0, N1-.2, 11.05)], .09, 10, 'grey'); B.tube([(q*.55, N1, 11.04), (q*.55, SG-.2, 11.04)], .1, 10, 'grey')
        rails(B, [(q*x, 11.28) for x in (5.7, 6.5, 7.3)], N1, closed=False, every=1.2) if False else None
        with B.at(T(q*4.2, 13.9, 11.12) @ RY(pi)): pass


# ---- her conning tower ---------------------------------------------------------------------------------------------
def conning(out):
    C = Q_('Conning_Tower', 15.7+14.1, N1-CT); out.append(C); C.crease = 28; z = -14.1; o = lambda k: [(2.15*k*math.cos(t), z+2.95*k*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]
    C.loft([[(x, v, zz) for x, zz in o(k)] for v, k in ((CT-.02, 1.0), (14.55, 1.0), (14.72, .97), (NV-.05, .97))], 'grey', caps=False); C.prism(o(.97), NV-.06, NV, 'grey', bottom=False); C.tube([(x, 14.6, zz) for x, zz in o(1.004)], .04, 5, 'grey', closed=True); footband(C, o(1), CT)
    for t in (.4, .9, 1.57, 2.24, 2.74, -.5, -2.6):                       # the sighting slits, the plates' joints, bolts along the lid
        x, zz = 2.15*math.cos(t), z+2.95*math.sin(t); n = math.atan2(math.cos(t)/2.15, math.sin(t)/2.95); C.push(T(x, 14.1, zz) @ RY(n)); C.box(.86, .24, .1, 0, 0, .0, .03, 'grey'); C.cube(.66, .09, .04, 0, 0, .05, 'black'); C.pop()
    for t in (0, .65, 1.25, 1.9, 2.5, pi): x, zz = 2.155*math.cos(t), z+2.955*math.sin(t); C.beam((x, CT+.05, zz), (x, 13.7, zz), .12, .03, 'grey')
    [C.bolt(2.0*math.cos(t), NV, z+2.78*math.sin(t), .035, ax='y', mat='grey') for t in [2*pi*(i+.5)/40 for i in range(40)]]; C.door(0, CT+.1, z-2.93, 'z-', .66, 1.6); C.rungs(1.0, CT+1.9, NV, z-2.7, 'z-', .4, .3, .1)
    C.pop(); OF[:] = [0, 0]


# ---- her tower, as the King George V's -----------------------------------------------------------------------------
T1 = [(7.4, 11.15), (7.4, 14.0), (8.9, 14.4), (8.9, 20.4), (3.75, 25.7), (3.6, 26.9)]
T2 = [(5.6, 11.15), (5.6, 20.8), (2.5, 26.9)]
P2 = [(1.7, 5.7), (5.9, 10.9), (6.75, 13.6), (6.95, 19.6), (2.75, 27.05)]
T3 = [(4.6, 11.4), (4.6, 21.3), (2.5, 26.9)]
P3 = [(4.6, 10.95), (5.3, 11.4), (5.3, 19.6), (4.6, 22.0), (4.0, 24.2)]
T4 = [(3.55, 12.1), (3.55, 24.4), (2.7, 28.6)]
P4 = [(4.4, 12.6), (4.7, 13.4), (4.75, 19.4), (4.0, 24.0)]
CB = [(3.15, 23.0), (3.45, 24.5), (2.7, 28.62)]


def tower(out):
    B = Q_('Tower', KT); out.append(B); B.crease = 24; o = both(T1)
    B.prism(o, lambda x, z: on(x, z)-.06, N1-.06, 'grey', bottom=False, top=False); footband(B, o, on); slab(B, [(x*1.015, z+(.05 if z > 26 else -.0)) for x, z in T1], N1); [B.tube([(x*1.002, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (S,)]
    fit(B, T1, on, S-.1, [(0, .5, 's'), (2, .08, 's'), (2, .24, 'd'), (2, .4, 's'), (2, .58, 'd'), (2, .74, 's'), (2, .92, 'h'), (3, .12, 's'), (3, .3, 's'), (3, .5, 'g'), (3, .7, 's'), (3, .88, 's'), (4, .5, 's')]); fit(B, T1, S, N1-.1, [(0, .5, 's'), (2, .1, 's'), (2, .5, 's'), (2, .9, 's'), (3, .1, 's'), (3, .92, 's')])
    for sg in (1, -1):
        for t in (.3, .62): raft_wall(B, wall_at(B, 9.9, T1, 3, t, sg), 1.5, 2.6)
        # lashed hammocks in their netting along her side's rail
        for i in range(17): x, z, w_ = wallspot(T1[2], T1[3], .06+.055*i); B.push(T(sg*(x-.02), N1+.72, z) @ RY(sg*w_)); B.cyl(.13, .62, 0, 0, 0, 'y', 9, .03, 'canvas'); B.pop()
        for v in (N1+.5, N1+1.0): B.tube([(sg*8.98, v, 14.8), (sg*8.98, v, 20.0)], .022, 5, 'rail')
        for x, z in (): B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*x, N1, z, 'y', 24, 'grey')
        lines_on(B, [(sg*x, z) for x, z in ((7.3, 11.3), (7.3, 14.0), (8.8, 14.45), (8.8, 20.35), (3.7, 25.65), (3.55, 26.85))], N1, every=1.4)
        for x, z, a in ((6.3, 17.4, sg*pi/2), (6.3, 12.6, sg*pi/2), (6.2, 21.2, sg*.8)): ready_box(B, sg*x, N1, z, .95, .85, .48, a)
        B.stairs((sg*8.35, S if False else on(8, 11.6), 9.0+1.6), (sg*8.35, S, 13.6), .7) if False else B.rungs(sg*8.9, on(8.9, 17)+.3, N1-.1, 16.6, X_(sg), .42, .33, .12)
        paravane_(B, sg*8.0, N1+.55, 22.0-.4, -sg*.72, 3.0) if False else None
    # the tower itself
    o = both(T2); B.prism(o, N1-.01, SG-.06, 'grey', bottom=False, top=False); footband(B, o, N1); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (14.33,)]
    fit(B, T2, N1, 14.2, [(0, .07, 's'), (0, .18, 'd'), (0, .3, 's'), (0, .42, 's'), (0, .54, 'g'), (0, .66, 's'), (0, .78, 'd'), (0, .9, 's'), (1, .12, 's'), (1, .32, 's'), (1, .55, 's'), (1, .78, 's')]); fit(B, T2, 14.4, SG-.1, [(0, .08, 's'), (0, .24, 's'), (0, .42, 's'), (0, .58, 'g'), (0, .74, 's'), (0, .9, 's'), (1, .85, 'g')])
    panes(B, T2, 15.7, ((1, 0),))
    for t in (.2, .42, .62):
        for sg in (1, -1):
            with B.at(wall_at(B, 15.75, T2, 1, t, sg)): B.box(1.05, .5, .05, 0, 0, .01, .02, 'grey'); B.cube(.9, .36, .03, 0, 0, .03, 'black'); B.cube(1.15, .04, .2, 0, .3, .1, 'grey')
    for x in (-1.2, 1.2): B.port(x, 13.4, 26.9, 'z+', .16); B.port(x, 15.6, 26.9, 'z+', .16)
    for sg in (1, -1):
        # the big rounded sponson that stands off the tower before the signal deck, a lamp's platform on it
        x, z = sg*4.5, 22.4; B.lathe([(.02, 13.6), (.55, 14.1), (.95, 14.9), (.95, SG-.1), (0, SG-.1)], x, 0, z, 'y', 28, 'grey')
        B.rungs(sg*5.6, N1+.3, SG-.1, 14.2, X_(sg), .42, .33, .12); trunk_(B, sg, 5.6, 18.6, N1, SG-.3); trunk_(B, sg, 5.6, 12.0, N1, 15.4)


def bridge(out):
    B = Q_('Bridge', KT); out.append(B); B.crease = 24
    # her signal deck, right aft round the foot of her foremast, screened to a man's chest
    slab(B, P2, SG); r = lambda h, d=.05: [(x-d, z) for x, z in h]; f = both(P2); shield(B, P2[::-1][0:0]+[(-x, z) for x, z in P2[::-1]][0:0]+P2, SG-.35, SG+1.15, every=1.15); shield(B, [(-x, z) for x, z in P2], SG-.35, SG+1.15, every=1.15); shield(B, [(1.7, 5.7), (-1.7, 5.7)], SG-.35, SG+1.15, every=1.1); shield(B, [(2.75, 27.05), (-2.75, 27.05)], SG-.35, SG+1.15, every=1.1)
    for sg in (1, -1):
        for a, b in (((5.6, 13.2), (6.6, 13.2)), ((5.6, 15.6), (6.75, 15.6)), ((5.6, 18.0), (6.85, 18.0)), ((5.4, 20.4), (6.3, 20.6)), ((4.4, 10.95), (4.7, 9.9)), ((2.4, 11.1), (2.6, 8.2))): bracket(B, (sg*a[0], a[1]), (sg*b[0], b[1]), SG-.1, 1.5, .07)
        signal12(B, sg*6.0, SG, 20.0, sg*1.2, 1.35); signal12(B, sg*6.0, SG, 12.4, sg*1.8, 1.35); flagbag(B, sg*3.0, SG, 9.6, 1.9)
        for z, a in ((17.4, sg*1.5), (22.6, sg*.9)): target_post(B, sg*(6.2 if z < 20 else 4.6), SG, z, a)
        pomdir(B, sg*5.75, SG+.0, 15.6, sg*pi/2); lookout(B, sg*3.3, SG, 25.0, sg*.5); ready_box(B, sg*5.0, SG, 11.8, .9, .8, .45, 0)
        B.rungs(sg*4.6, SG+.3, LB-.1, 13.4, X_(sg), .42, .33, .12)
    o = both(T3); B.prism(o, SG-.01, LB-.06, 'grey', bottom=False, top=False); footband(B, o, SG); fit(B, T3, SG, LB-.1, [(0, .08, 's'), (0, .2, 'd'), (0, .34, 's'), (0, .48, 's'), (0, .6, 'g'), (0, .74, 's'), (0, .88, 'd'), (1, .15, 's'), (1, .4, 's'), (1, .65, 's'), (1, .88, 's')]); [B.port(x, SG+1.6, 26.9, 'z+', .16) for x in (-1.4, 0, 1.4)]
    # the lower bridge: its galleries, a round stand each side for an Oerlikon, the great wedge of her bridge's front leaning out over the tower
    slab(B, P3, LB); [shields(B, [(q*x, z) for x, z in P3], LB-.3, LB+1.15, [(q*5.7, 14.6, 1.42)], False, every=1.1) for q in (1, -1)]; lines_on(B, [(-4.5, 11.0), (4.5, 11.0)], LB, every=1.3)
    for sg in (1, -1):
        x, z = sg*5.7, 14.6; v = LB+.75; B.lathe([(.55, v-1.35), (1.0, v-.95), (1.45, v-.55), (1.45, v), (0, v)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.4, .004), (0, .004)], x, v, z, 'y', 30, 'deck'); shield(B, ring_of(x, z, 1.45, -.2 if sg > 0 else pi-.2+.4-.0, 0, 20) if False else [(x+1.45*math.cos(t), z+1.45*math.sin(t)) for t in [lerp(-1.9, 1.9, i/20) if sg > 0 else pi+lerp(-1.9, 1.9, i/20) for i in range(21)]], v-.1, v+1.05, every=1.0)
        lookout(B, sg*4.7, LB, 21.0, sg*1.2); lookout(B, sg*4.2, LB, 23.2, sg*.8); target_post(B, sg*4.9, LB, 18.6, sg*1.5); target_post(B, sg*4.6, LB, 12.4, sg*2.2); ready_box(B, sg*4.0, LB, 16.8, .8, .8, .42, sg*pi/2)
        for z in (12.6, 17.0, 19.0): bracket(B, (sg*4.6, z), (sg*5.2, z), LB-.1, 1.0, .06)
    o = both(T4); B.prism(o, LB-.01, UB-.06, 'grey', bottom=False, top=False); footband(B, o, LB)
    w = lambda k: [(2.7*k[0], k[1], k[2]), (-2.7*k[0], k[1], k[2])]; a, b, c, d = (2.5, SG+1.3, 26.9), (2.7, LB+.05, 28.6), (3.55, LB+.05, 24.4), (3.45, SG+1.3, 24.2)
    B.add([a, b, c, d]+[(-x, y, z) for x, y, z in (a, b, c, d)], [(0, 1, 5, 4), (0, 3, 2, 1), (4, 5, 6, 7), (1, 2, 6, 5), (0, 4, 7, 3), (3, 7, 6, 2)], 'grey'); B.tube([(-2.7, LB+.05, 28.6), (2.7, LB+.05, 28.6)], .035, 5, 'grey'); [B.tube([(sg*2.7, LB+.05, 28.6), (sg*3.55, LB+.05, 24.4)], .03, 5, 'grey') for sg in (1, -1)]
    fit(B, T4, LB, UB-.1, [(0, .08, 's'), (0, .18, 'd'), (0, .3, 's'), (0, .42, 'g'), (0, .55, 's'), (0, .68, 'd'), (0, .82, 's'), (0, .94, 's')]); panes(B, T4, LB+1.55, ((1, 4),), .56, .46); front(B, 28.6, LB+1.55, [-2.0, -1.0, 0, 1.0, 2.0], .56, .46)
    B.beam((0, LB+.35, 28.6), (0, LB+.35, 30.4), .1, .1, 'grey'); B.lathe([(.12, 0), (.12, .26), (0, .32)], 0, LB+.4, 30.2, 'y', 12, 'dark'); B.rod((0, LB-.6, 28.2), (0, LB+.3, 30.1), .035, 6, 'grey')
    # the upper bridge deck: screened galleries abaft the closed compass platform, the captain's cabin, the air defence officers' sights
    slab(B, P4, UB); shield(B, P4, UB-.3, UB+1.2, every=1.1); shield(B, [(-x, z) for x, z in P4], UB-.3, UB+1.2, every=1.1); lines_on(B, [(-4.3, 12.65), (4.3, 12.65)], UB, every=1.2)
    o = both(CB); B.prism(o, UB-.08, CR-.05, 'grey', bottom=False, top=False); deck_plate(B, [(x*.98, z) for x, z in o], CP, .05); lid = [(x*1.05, z+(.18 if z > 25 else -.1)) for x, z in o]; deck_plate(B, lid, CR+.05, .12)
    B.loft([[(x*k, v, 25.9+(z-25.9)*k) for x, z in lid] for v, k in ((CR+.05, .98), (CR+.3, .9))], 'grey'); [B.beam((x, CR+.33, 23.3), (x, CR+.33, 28.2), .1, .06, 'grey') for x in (-2.2, -.75, .75, 2.2)]
    B.tube([(x*1.004, CP+.72, z) for x, z in CB[1:]]+[(-x*1.004, CP+.72, z) for x, z in CB[1:][::-1]], .035, 5, 'grey'); panes(B, CB, CP+1.5, ((0, 1), (1, 5)), .66, .82); front(B, 28.62, CP+1.5, [-2.15, -1.29, -.43, .43, 1.29, 2.15], .66, .82); [B.door(s*1.9, UB+.2, 23.0, 'z-', .66, 1.65) for s in (1, -1)]
    h = [(1.8, 14.6), (1.8, 18.3)]; o = both(h); B.prism(o, UB-.01, UB+2.3, 'grey', bottom=False); deck_plate(B, [(x*1.06, 16.45+(z-16.45)*1.05) for x, z in o], UB+2.35, .08); footband(B, o, UB, .18); [B.port(s*1.8, UB+1.5, z, X_(s), .15) for s in (1, -1) for z in (15.4, 17.4)]; B.door(0, UB+.15, 14.6, 'z-', .62, 1.6); B.locker(0, UB+2.35, 16.5, 1.6, 1.2, .8, 0, 'grey')
    for sg in (1, -1):
        for x, z, a in ((3.7, 15.0, 1.6), (3.7, 17.6, 1.5), (3.8, 21.2, 1.1)): target_post(B, sg*x, UB, z, sg*a)
        lookout(B, sg*3.8, UB, 19.4, sg*1.4); voicepipes(B, sg*2.0, UB, 19.0, sg*.3, 3); phone(B, sg*1.82, UB+1.3, 16.4, sg*pi/2); speaker(B, sg*1.85, UB+2.0, 14.9, sg*pi/2); duckboard(B, sg*3.1, UB, 17.0, 1.1, 3.0); ready_box(B, sg*2.6, UB, 22.4, .8, .8, .42, 0)


# ---- her directors -------------------------------------------------------------------------------------------------
def tops(out):
    B = Q_('Directors', KT); out.append(B); B.crease = 28
    B.lathe([(1.75, UB), (1.75, 23.9), (1.62, 24.0), (1.62, 24.35), (0, 24.35)], 0, 0, 20.9, 'y', 48, 'grey'); B.lathe([(1.85, UB), (1.85, UB+.22), (1.75, UB+.24)], 0, 0, 20.9, 'y', 44, 'dark'); [B.ring(1.76, .024, 0, v, 20.9, 'y', 44, 4, 'grey') for v in (22.9,)]; B.push(T(0, 0, 20.9) @ RY(pi)); B.door(0, UB+.15, 1.73, 'z+', .62, 1.5); B.pop(); dct(B, 24.5, 20.9)
    # the block her two high-angle directors stand on, their round trunks let into its shoulders
    h = [(2.6, 12.15), (2.6, 14.35)]; o = both(h); B.prism(o, UB-.02, 25.6, 'grey', bottom=False); B.tube([(x, 25.6, z) for x, z in o], .035, 5, 'grey', closed=True); [B.port(s*x, 23.4, 12.15, 'z-', .15) for s in (1, -1) for x in (.8, 1.9)]; [B.port(s*1.4, 24.6, 14.35, 'z+', .15) for s in (1, -1)]; B.door(0, UB+.15, 12.15, 'z-', .62, 1.6)
    for sg in (1, -1):
        x = sg*3.4; B.lathe([(.1, 22.1), (.6, 22.5), (1.0, 23.3), (1.12, 24.2), (1.12, 27.0), (1.24, 27.1), (1.24, 27.3), (0, 27.3)], x, 0, 13.35, 'y', 40, 'grey'); [B.ring(1.13, .022, x, v, 13.35, 'y', 40, 4, 'grey') for v in (24.4, 25.8)]; hacs4(B, x, 27.3, 13.35); B.push(T(x, 0, 13.35) @ RY(sg*pi/2)); B.rungs(0, 24.2, 27.0, 1.12, 'z+', .4, .33, .12); B.pop()
    lines_on(B, [(2.5, 12.25), (-2.5, 12.25)], 25.6, h=.95, every=1.1); lines_on(B, [(2.2, 14.25), (-2.2, 14.25)], 25.6, h=.95, every=1.1); B.lathe([(.9, 25.6), (.9, 26.6), (1.05, 26.7), (1.05, 27.4), (0, 27.4)], 0, 0, 13.2, 'y', 32, 'grey'); [B.rod((s*.35, 27.4, 13.2), (s*.35, 28.0, 13.2), .03, 5, 'grey') for s in (-1, 1)]; B.cyl(.1, 1.0, 0, 28.0, 13.2, 'x', 12, .01, 'dark')


# ---- her funnel ----------------------------------------------------------------------------------------------------
FZ, FT1 = -46.3, 24.3          # where the Rodney's stands, whose make it is, and how high it reaches on that ship's levels


def funnel_(out, name, zf, l, back):
    B = Q_(name, zf-FZ, HU-SD); out.append(B); B.crease = 30; w = 2.2; O = lambda d, v: [(x, v, zz) for x, zz in capsule(w+d, l+d, FZ)]; n = len(O(0, 0))
    yc = 13.6; B.loft([O(.45, SD-.02), O(.45, yc), O(.04, yc+.5)], 'grey', caps=False); footband(B, [(x, zz) for x, _, zz in O(.45, 0)], SD); B.tube(O(.46, yc), .035, 5, 'grey', closed=True)
    B.loft([O(0, yc+.3), O(0, FT1-.55), O(.12, FT1-.48), O(.12, FT1-.24), O(.22, FT1-.18), O(.22, FT1), O(-.12, FT1), O(-.14, FT1-2.6)], 'grey', caps=False); c = O(-.13, FT1-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.23, FT1-.08), .05, 6, 'dark', closed=True)
    for v in (15.6, 18.2, 21.8): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .07))
    for i in range(0, n, 5): q = O(.006, 0)[i]; B.beam((q[0], yc+.5, q[2]), (q[0], FT1-.6, q[2]), .08, .02, 'grey')
    B.tube(O(.16, FT1-1.5), .02, 5, 'rail', closed=True); [B.rod(O(0, FT1-1.5)[i], O(.16, FT1-1.5)[i], .015, 4, 'rail') for i in range(0, n, 4)]
    for e in (-.96, -.6, -.2, .2, .6, .96):                                       # its cage
        h = .9*math.sqrt(max(0, 1-(e*.97)**2)); ww = math.sqrt(max(.05, w*w-max(0, abs(e*l)-(l-w))**2)); B.tube([(ww*math.cos(t), FT1+h*math.sin(t), FZ+e*l) for t in [pi*j/10 for j in range(11)]], .035, 5, 'dark')
    for x in (-1.2, 0, 1.2): B.tube([(x, FT1+.9*math.sqrt(max(0, 1-(e*.97)**2))*math.sqrt(max(0, 1-(x/w)**2)), FZ+e*l) for e in [lerp(-1, 1, i/16) for i in range(17)]], .03, 5, 'dark')
    for s in (1, -1):
        B.port(s*w, 22.8, FZ-.3, X_(s), .24); B.rungs(s*w, yc+.6, FT1-.5, FZ+1.1, X_(s), .42, .34, .13)
        for x, zz, h in ((s*1.35, FZ+l+.0, 23.2), (s*2.35, FZ-1.6, 21.6), (s*2.35, FZ+.2, 22.4)): B.tube([(x, SD+.3, zz), (x, h, zz), (x+s*.05, h+.5, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.2, .16), (.2, .4), (.14, .42)], x+s*.05, h+.45, zz, 'y', 14, 'grey')
    if back: B.push(T(0, 0, 3.3-l)); lamp_stage(B); B.pop()
    o = [(1.3, -43.1), (1.3, -41.9), (-1.3, -41.9), (-1.3, -43.1)]; deck_plate(B, o, 21.4, .08); rails(B, [(1.25, -43.0), (1.25, -41.95), (-1.25, -41.95), (-1.25, -43.0)], 21.4, closed=False, every=1.0); [B.rod((s*1.1, 21.35, -42.0), (s*1.0, 20.2, -43.1), .04, 6, 'grey') for s in (1, -1)]; [B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.6, 22.3, -42.9, 'z', 16, 'brass') for s in (1, -1)]


def lamp_stage(B):
    """The broad platform round the after funnel's back for two forty-four inch lamps, the trunks that hold it up."""
    v = 20.0; hf = [(0, -51.2), (2.4, -51.2), (4.5, -50.2), (4.7, -48.6), (3.9, -46.9), (2.2, -46.4)]; pl = hf+[(-x, z) for x, z in hf[1:][::-1]]; deck_plate(B, pl, v, .1); shield(B, pl[1:], v-.25, v+1.05, closed=False, every=1.1); shield(B, [(-2.4, -51.2), (2.4, -51.2)], v-.25, v+1.05, every=1.1)
    for s in (1, -1):
        for x, zz in hf[1:-1]: r = math.hypot(x, zz-FZ); B.push(T(0, v-.1, FZ) @ RY(math.atan2(s*x, zz-FZ))); B.side([(2.3, 0), (r, 0), (r, -.12), (2.4, -1.7)], .07, 0, mat='grey'); B.pop()
        B.box(1.5, 2.3, 1.6, s*2.2, 14.75, -49.7-.0, .06, 'grey') if False else None; B.prism(side([(1.2, -51.4), (2.6, -51.4), (2.6, -49.4), (1.2, -49.4)], s), SD-.02, 13.2, 'grey', bottom=False); [B.box(1.0, .6, .06, s*1.9, 11.2+.75*k, -51.42, .02, 'dark') for k in range(3)]
        ready_box(B, s*1.0, v, -50.6, .8, .8, .42, 0)
        B.prism(side([(1.3, -50.9), (2.4, -50.9), (2.4, -49.8), (1.3, -49.8)], s), 14.6, 16.6, 'grey'); [B.beam((s*x, 13.2, zz), (s*x, 14.6, zz), .09, .09, 'grey') for x in (1.36, 2.34) for zz in (-50.84, -49.86)]; [B.beam((s*1.36, 13.2, zz), (s*2.34, 14.6, zz), .06, .06, 'grey') for zz in (-50.84, -49.86)]; [B.beam((s*1.4, 14.9+.25*i, -50.94), (s*2.3, 14.9+.25*i, -50.94), .05, .04, 'dark') for i in range(6)]; [B.beam((s*x, 16.6, -50.3), (s*x, v-.1, -50.3), .08, .08, 'grey') for x in (1.5, 2.2)]


# ---- her two tripods -----------------------------------------------------------------------------------------------
MM, MS = -68.2, 30.6


def tripod(out, name, zm, dy, fd=1):
    M_ = P(name); M_.push(T(0, dy, zm) @ RY(0 if fd > 0 else pi) @ T(0, 0, -MM)); out.append(M_); M_.crease = 28; M_.tube([(0, SD, MM), (0, MS+1.2, MM)], .46, 28, 'grey'); M_.lathe([(.85, 0), (.85, .12), (.55, .26), (0, .26)], 0, SD, MM, 'y', 28, 'grey'); lg = lambda q, v: (q*lerp(2.5, .3, (v-SD)/(28.0-SD)), v, lerp(-73.0+1.2, -68.75, (v-SD)/(28.0-SD)))
    for q in (1, -1): M_.tube([lg(q, SD), lg(q, 28.0)], .33, 20, 'grey'); M_.lathe([(.62, 0), (.62, .1), (.4, .2), (0, .2)], lg(q, SD)[0], SD, lg(q, SD)[2], 'y', 22, 'grey')
    ladder(M_, lambda v: (0, MM), 15.0, MS-.2, .44, 1); starfish(M_, MM, MS, [(1.0, -73.0), (2.4, -71.4), (3.0, -68.6), (2.2, -66.6), (.9, -65.8)])
    # the hut at her foot: the derrick's winches, the office over it, vents
    h = [(1.3, -71.0), (1.3, -67.2)]; o = both(h); M_.prism(o, SD-.02, 14.3, 'grey', bottom=False); M_.tube([(x, 14.3, z) for x, z in o], .035, 5, 'grey', closed=True); footband(M_, o, SD); fit(M_, h, SD, 12.5, [(0, .3, 'd'), (0, .72, 'g')]); fit(M_, h, 12.5, 14.2, [(0, .3, 'p'), (0, .72, 'p')]); [mushroom(M_, q*.8, 14.3, -70.2, .24, .6) for q in (1, -1)]
    # abaft her struts the platform for two forty-four inch lamps; before the mast, higher, the one for two Oerlikons
    v = 19.4; hf = [(1.0, -69.6), (2.7, -70.2), (3.4, -71.6), (3.2, -73.2), (2.0, -74.1), (0, -74.3)]; pl = hf+[(-x, z) for x, z in hf[:-1][::-1]]; deck_plate(M_, pl, v, .1); shield(M_, hf[1:]+[(-x, z) for x, z in hf[1:-1][::-1]], v-.3, v+1.05, every=1.05)
    for q in (1, -1):
        for x, z in ((3.2, -71.8), (2.4, -73.7)): a = lg(q, 16.8); r = math.hypot(q*x-a[0], z-a[2]); M_.push(T(a[0], v-.1, a[2]) @ RY(math.atan2(q*x-a[0], z-a[2]))); M_.side([(-.3, 0), (r, 0), (r, -.12), (0, -2.4)], .07, 0, mat='grey'); M_.pop()
    v = 23.0; hf = [(.6, -68.7), (2.6, -68.3), (3.3, -67.2), (3.0, -65.8), (1.9, -65.0), (0, -64.8)][::-1]; pl = hf+[(-x, z) for x, z in hf[1:][::-1]]; deck_plate(M_, pl, v, .1); shield(M_, [(-x, z) for x, z in hf[1:][::-1]]+hf, v-.3, v+1.05, every=1.05); [M_.lathe([(.5, -.02), (.5, .03), (0, .03)], q*2.0, v, -66.6, 'y', 22, 'grey') for q in (1, -1)]
    for q in (1, -1, 0): r = 3.0 if q == 0 else 3.2; M_.push(T(0, v-.1, MM) @ RY(q*1.05)); M_.side([(.3, 0), (r, 0), (r, -.12), (.4, -2.0)], .07, 0, mat='grey'); M_.pop()
    pomdir(M_, 0, v, -65.9, 0) if False else None
    # her topmast and its yards
    zt = MM-3.3+.0; zt = -69.3; r = table([(MS-1.6, .2), (38, .14), (49.0, .05)]); pole(M_, (0, MS-2.0, zt), (0, 49.0, zt), r); [M_.box(.7, .36, 1.5, 0, v_, MM-.55, .05, 'grey') for v_ in (MS-1.6, MS+1.0)]; ladder(M_, lambda v_: (0, zt), MS+1.6, 42, .17, -1)
    yard_on(M_, MS-.4, MM+1.2, 6.9, .1); yard_on(M_, 37.0, zt-.2, 3.6, .06); yard_on(M_, 40.6, zt-.2, 2.8, .05); [M_.rod((q*4.0, MS-.4, MM+1.2), (q*.42, MS-2.6, MM), .035, 6, 'grey') for q in (1, -1)]; M_.lathe([(.55, 0), (.55, .2), (.75, .35), (.75, 1.7), (.6, 1.8), (0, 1.8)], 0, MS+.02, MM+1.35, 'y', 26, 'grey'); [M_.beam((.76*math.cos(a), MS+.4, MM+1.35+.76*math.sin(a)), (.76*math.cos(a), MS+1.7, MM+1.35+.76*math.sin(a)), .04, .03, 'dark') for a in [2*pi*i/14 for i in range(14)]]
    M_.beam((0, 33.0, zt), (0, 37.8, zt-4.4), .1, .1, 'grey'); aerial(M_, zt, 47.4); M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 49.0, zt, 'y', 14, 'dark')
    M_.pop()


# ---- her after director --------------------------------------------------------------------------------------------
def after(out):
    B = Q_('After_Director', 5.2, HU-SD); out.append(B); B.crease = 28; z = -80.9
    B.lathe([(1.75, SD-.02), (1.75, 13.6), (1.62, 13.65), (1.62, 14.0), (0, 14.0)], 0, 0, z, 'y', 48, 'grey'); B.lathe([(1.85, SD), (1.85, SD+.24), (1.75, SD+.26)], 0, 0, z, 'y', 44, 'dark'); B.ring(1.77, .024, 0, 12.2, z, 'y', 44, 4, 'grey'); dct(B, 14.3, z, -1)
    B.push(T(0, 0, z) @ RY(pi)); B.door(.5, SD+.15, 1.7, 'z+', .62, 1.55); B.pop(); [(B.push(T(0, 0, z) @ RY(a)), B.port(0, 12.0, 1.75, 'z+', .15), B.pop()) for a in (1.9, -1.9)]
    # the round post for the pom-poms' director, before it
    B.lathe([(.8, SD), (.8, 14.6), (1.3, 15.2), (1.36, 15.3), (1.36, 15.4), (0, 15.4)], 0, 0, -77.2, 'y', 36, 'grey'); shield(B, ring_of(0, -77.2, 1.34, 0, 2*pi, 28)[:-1], 15.35, 16.4, closed=True, every=1.1); pomdir(B, 0, 15.4, -77.2, pi)


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        b = on(10.4, -84.6); Q.lathe([(2.5, b-.2), (2.5, b+.1), (0, b+.1)], sg*10.4, 0, -84.6, 'y', 56, 'grey')
        for x, z, a in ((12.8, -30.6, 0), (12.6, -44.0, 0), (13.4, -68.0, 0), (12.6, -78.8, 0), (10.2, -90.6, sg*.3), (9.6, -101.4, 0)): ready_box(Q, sg*x, on(x, z), z, 1.1, .85, .5, a)
        for x, z, r, h in ((11.6, -33.4, .36, .85), (12.2, -40.4, .36, .85), (12.6, -48.0, .36, .8), (13.6, -72.6, .34, .7), (11.6, -92.6, .36, .85), (9.8, -98.6, .36, .85), (7.7, -118.6, .32, .75), (.6, -88.0, .34, .8), (.6, -101.0, .34, .8)): mushroom(Q, sg*x, on(x, z), z, r*.85, h)
        for x, z in ((10.6, -36.6), (13.6, -62.6), (9.4, -95.4)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.5)
        x, z = sg*(ME(-103)-.7), -103.0; v = on(9, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        hosereel(Q, sg*13.0, on(13, -38.0), -38.0, sg*pi/2, .34, .5)
    a, b = -123.6, on(0, -123.6); e = .78; Q.tube([(e, b, a), (e, b+8.0, a-.5)], .065, 8, 'grey'); [Q.rod((x, b+.0, a-.1), (e, b+2.9, a-.2), .03, 5, 'grey') for x in (.2, 1.4)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], e, b+8.0, a-.5, 'y', 12, 'grey')
    K_.gear(Q, [FR_(z) for z in (-119.6, -108, -91, -64, -42)], [FR_(z) for z in (-117.6, -99.6, -60.4)])
    zz = [lerp(-123.6, -28.0, i/62) for i in range(63)]
    for sg in (1, -1): rails(Q, [(sg*(ME(z)-.14), z) for z in zz], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-87.4), -87.4, .9)])


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); d, e_ = -1.3, -3.2
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = ZM-1.1, ZA-1.1
    for q in (1, -1):
        for a, b in ((3.2, 3.2), (1.7, 1.7)): span((q*a, 37.05+d, f-.2), (q*b, 37.05+e_, m-.2), 1.8)
        span((q*2.4, 40.65+d, f-.2), (q*2.4, 40.65+e_, m-.2), 1.9); span((q*2.4, 40.65+d, f-.2), (q*.6, 29.0, 13.35+KT), 1.0) if False else None
        for z, y in ((f, d), (m, e_)): w.rod((q*.2, 39.0+y, z), (q*2.2, MS+.05+y, z-2.0), .014, 4, 'rail')
        for t in (.5, .66, .82): w.rod((q*6.9*t, MS-.5+d, ZM+1.2), (q*(2.6+1.6*(t-.4)), HU+1.0, ZM-3.0), .008, 3, 'rail'); w.rod((q*6.9*t, MS-.5+e_, ZA+1.2), (q*(4.0+4.0*(t-.4)), HS+1.0, ZA+4.0), .008, 3, 'rail')
        for e in (-1, 1): w.rod((q*2.0, FT1-.7+HU-SD, ZF+e*1.6), (q*4.8, HU+.05, ZF+e*5.0), .012, 3, 'rail')
    span((0, 48.4+d, f), (0, 48.4+e_, m), 2.0); span((0, 48.2+e_, m), (.78, on(0, -123.6)+7.8, -124.1), .4); span((0, 42.0+d, f), (0, 28.6, 13.2+KT), 1.6); span((0, 28.4, 13.2+KT), (0, on(0, 119.6)+1.8, 119.8), 2.4); w.rod((0, on(0, 119.8), 119.8), (0, on(0, 119.8)+1.9, 119.8), .04, 6, 'grey')
