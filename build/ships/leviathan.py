"""Steel Currents: Naval Battles. HMS Leviathan, a British super heavy cruiser that never was: sixteen 8-inch in four quadruple
turrets, twelve 6-inch in six twins that can shoot at aircraft, eight 3-inch singles, two fourfold banks of 21-inch tubes, on a
cruiser's hull brought up to 210 m.

*Invented*, on her navy's practice. The Admiralty did talk of such a ship: the big cruisers Churchill asked for in 1940, and a sketch of
one of them (Tzoli's) was looked at for how such a ship is laid out: two funnels well apart, turrets superfiring at both ends, the
smaller guns abreast them. Her hull is leviathan_lines.py. *Carried over*: her bridge tower, her directors, her masts, her funnels and
her cranes from the Vanguard, which was being drawn in the same years, a deck lower than hers; her 8-inch turrets are the Fiji's
6-inch triple brought up to the bigger gun and widened for a fourth (`quad` in royalnavy.py); her 6-inch are the 5.25-inch twin
brought up to theirs. *Made up here*: her 3-inch mounting, her decks, the bays of her tubes, her after superstructure. Metres: z from
her middle, y from her waterline. A part drawn as the Vanguard's is drawn at that ship's own places and levels and moved to hers in one
piece (`Q_`). Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from leviathan_lines import L, STATIONS, STERN, DR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck, tube_house
from kriegsmarine import *
from royalnavy import *
import guns as light
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
from kgv import breakwater, dct, starfish, ladder, raft_wall, raft_, panes, front, both, slab, trunk_, lobe, X_

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
OF = [0.0, 0.0]          # how far along her, and up, the part in hand is moved
def on(x, z): return MD(x, z+OF[0])-OF[1]


def Q_(name, dz=0.0, dy=0.0):
    p = P(name); OF[0], OF[1] = dz, dy; p.push(T(0, dy, dz)); return p


bk.on = on
SH = lambda z: MD(ME(z), z)
FR = lambda z: L.f(z)
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
D1, D2 = 9.3, 12.0          # her superstructure's two decks
S2, S3, B1, B2, OB = 11.8, 14.5, 16.8, 19.5, 22.1          # the Vanguard's own levels, for what is drawn as hers
DT, DU, DY = 2.5, 4.0, -2.5          # how far ahead of the Vanguard's place her tower stands, how far her mainmast; how far both are lowered
K8, K6 = 1.2, 1.12          # how much bigger her turrets are than the ones they are drawn from


# ---- her mountings ------------------------------------------------------------------------------------------
def scaled(k, f):
    def h(b, g):
        M_ = Matrix.Scale(k, 4); b.push(M_); g.push(M_); r = f(b, g); b.pop(); g.pop(); return tuple(v*k for v in r)
    return h


def qf3e(b, g):
    """Her 3-inch, alone in a small gunhouse with a round back: a slot up its face and over its roof, a sight's hood either hand."""
    ty, tz, l_ = 1.52, .12, 4.1; yb, yt = .34, 2.2
    b.lathe([(0, 0), (1.34, 0), (1.34, .05), (1.24, .09), (1.2, .12), (1.2, yb), (0, yb)], ax='y', seg=48, mat='grey'); b.bolts(28, 1.29, 0, .05, 0, r=.016); b.ring(1.21, .014, 0, .22, 0, 'y', 48, 5, 'grey')
    arc = [(1.22*math.cos(a), -.12-1.2*math.sin(a)) for a in [pi/2*k/8 for k in range(8)]]; base = [(.92, 1.18), (1.22, .72)]+arc; roof = [(.86, .92), (1.12, .6)]+[(x*.93, -.12+(z+.12)*.93) for x, z in arc]
    V = shell_(b, base, roof, yb-.03, [2.06, yt]+[yt]*len(arc), bead=.016, bolts=0)
    o = [(x*1.03, z*1.03 if z > 0 else z*1.02) for x, z in roof[1:]]; b.prism([(x, z) for x, z in o]+[(-x, z) for x, z in o[::-1]], yt, yt+.035, 'grey')
    for z in (.2, -.6): b.box(2*(1.04 if z > 0 else .94), .02, .1, 0, yt+.04, z, .006, 'grey')
    # the slot: black within, a coaming either hand of it that runs back over her roof
    w = .27; b.add([(-w, .82, 1.2), (w, .82, 1.2), (w, 2.07, .935), (-w, 2.07, .935)], [(0, 1, 2, 3)], 'black'); b.add([(-w, 2.075, .95), (w, 2.075, .95), (w, yt+.045, .55), (-w, yt+.045, .55)], [(0, 1, 2, 3)], 'black'); b.add([(-w, yt+.045, .56), (w, yt+.045, .56), (w, yt+.045, -.1), (-w, yt+.045, -.1)], [(0, 1, 2, 3)], 'black')
    for q in (1, -1): C = [(1.12, .62), (1.24, .62), (1.24, .84), (1.1, 1.5), (1.04, 2.1), (.6, yt+.16), (-.12, yt+.16), (-.12, yt+.02), (.55, yt+.0), (.9, 2.02), (1.12, .8)]; b.side(C, .05, q*(w+.03), mat='grey'); b.tube([(q*(w+.03), y, z) for z, y in C[1:7]], .02, 5, 'grey')
    b.box(2*w+.1, .16, .1, 0, .74, 1.17, .02, 'grey'); b.beam((-w-.05, yt+.09, -.12), (w+.05, yt+.09, -.12), .05, .12, 'grey')
    for q in (1, -1):
        b.push(T(q*.68, yt+.03, .28)); b.box(.36, .24, .42, 0, .11, 0, .04, 'grey'); b.box(.24, .1, .03, 0, .14, .215, .008, 'glass'); b.box(.3, .03, .34, 0, .245, 0, .01, 'grey'); b.pop()
        b.lathe([(.07, 0), (.07, .1), (.13, .12), (.13, .19), (.08, .23), (0, .24)], q*.55, yt+.03, -.75, 'y', 12, 'grey')
        with b.at(T(*[(a+c)/2 for a, c in zip((q*.92, 1.3, 1.1), (q*1.18, 1.3, .7))]) @ RY(q*.99)): b.box(.3, .26, .05, 0, .12, 0, .02, 'grey'); b.cube(.2, .1, .02, 0, .14, .03, 'black'); b.box(.34, .025, .12, 0, .27, .05, .008, 'grey')
        for k in range(4): b.tube([(q*1.17, .62+.36*k, -.3), (q*1.31, .62+.36*k, -.33), (q*1.23, .62+.36*k, -.62), (q*1.1, .62+.36*k, -.58)], .012, 5, 'rail')
        b.tube([(q*1.0, yt+.03, .1), (q*1.0, yt+.15, .06), (q*.92, yt+.15, -.5), (q*.86, yt+.03, -.56)], .012, 5, 'rail'); b.box(.05, .9, .5, q*1.215, 1.2, .12, .015, 'grey'); [b.cyl(.02, .08, q*1.245, y, .37, 'y', 7, .003, 'dark') for y in (.9, 1.5)]
    with b.at(T(0, 0, -1.3) @ RY(pi)): b.door(0, .44, .0, 'z+', .56, 1.35)
    g.cyl(.36, .48, 0, ty, tz+.36, 'x', 28, .02, 'grey'); g.box(.42, .46, .55, 0, ty, tz+.55, .05, 'grey'); g.lathe([(0, .7), (.2, .7), (.2, 1.02), (.17, 1.08), (0, 1.08)], 0, ty, tz, 'z', 24, 'grey'); g.ring(.203, .014, 0, ty, tz+.96, 'z', 24, 5, 'grey')
    barrel(g, 0, ty, tz, [(.15, 1.0), (.145, 2.0), (.12, 2.06), (.082, l_-.42), (.078, l_-.3), (.105, l_-.22), (.105, l_-.04)], .039, l_, 24); g.ring(.148, .009, 0, ty, tz+1.98, 'z', 20, 4, 'grey'); g.cyl(.045, .6, .17, ty+.14, tz+.95, 'z', 12, .008, 'grey')
    slate(b, g); return ty, tz


KINDS = {**rn.KINDS, 'bl8q': (scaled(K8, lambda b, g: rn.turret6t(b, g, False, True)), 4), 'qf6dp': (scaled(K6, rn.qf525), 2), 'qf3e': (qf3e, 1), 'tt4b': (lambda b, g: tubes533(b, g, 4, True), 4)}
TT = [('A', 63.3, 8.15, 0), ('B', 50.34, 10.95, 0), ('X', -47.17, 9.95, pi), ('Y', -59.95, 7.12, pi)]
SC, SD = (40.34, 12.6), (-36.95, 12.4)          # the 6-inch on her middle line, over B and over X
SF, SA = (10.3, 13.6, 8.9), (9.9, -30.6, 8.9)          # those abreast her tower, those abreast her mainmast
QS = [(7.95, 32.0, D1), (8.1, 21.2, D1), (9.0, -.6, D1), (9.0, -7.6, D1)]          # her 3-inch
TU = (10.3, -20.7)          # her tubes
SEATS = [('bl8q', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]+[('qf6dp', 'Six_C', 0, SC[1], SC[0], 0), ('qf6dp', 'Six_D', 0, SD[1], SD[0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('qf6dp', f'Six_{s}1', sg*SF[0], SF[2]+.06, SF[1], 0)); SEATS.append(('qf6dp', f'Six_{s}2', sg*SA[0], SA[2]+.06, SA[1], pi)); SEATS.append(('tt4b', f'Tubes_{s}', sg*TU[0], MD(*TU)+.05, TU[1], pi))
    for i, (x, z, y) in enumerate(QS): SEATS.append(('qf3e', f'Three_{s}{i+1}', sg*x, y+.03, z, sg*pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl8q'], 'sec': ['qf6dp'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('qf3e', '76 mm/62 DP', 76, 1, 6500, 'dp', (-.26, 1.48), ['Her eight 3-inch singles, dual-purpose, each in a little gunhouse: two a side abreast her tower, two a side', 'between her funnels.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 18, 0), 5.2), 'bow': ((90, 32, 164), (0, 8, 28), 32), 'quarter': ((-92, 38, -168), (0, 8, -28), 32), 'port': ((300, 18, 0), (0, 12, 0), 42), 'top': ((0, 310, 0), (0, 0, .01), 40), 'bridge': ((34, 28, 72), (0, 15, 24), 36), 'brsd': ((46, 22, 28), (0, 15, 20), 42), 'brbk': ((-34, 38, -14), (0, 16, 16), 40),
         'mid': ((46, 30, -4), (0, 10, -4), 46), 'after': ((34, 28, -74), (0, 10, -32), 40), 'aftp': ((40, 17, -40), (0, 10, -30), 42), 'under': ((42, -16, -140), (0, -4, -86), 34), 'fcsl': ((26, 24, 112), (0, 8, 78), 40), 'stern': ((32, 18, -136), (0, 6, -90), 34), 'nose': ((26, 9, 132), (0, 4, 94), 36), 'tub': ((34, 13, -26), (9, 8, -20), 34), 'gun8': ((18, 16, 82), (0, 10, 62), 34), 'gun6': ((24, 15, 26), (9, 10, 16), 34), 'gun3': ((17, 13, -9), (9, 10, -7.6), 34)}
LAMPS = [(5.35, 19.75+DY, 11.6+DT, 1)]
LV = (5.35, 19.75, 11.6)


def build():
    out = []; H = P('Hull'); H.crease = 40; out.append(H); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood' if z < 70 else 'deck')
    for f in (underwater, sides, forecastle, barbettes, lower, tower, bridge, directors, foremast, funnels, midships, cranes, after, bays, mainmast, quarterdeck, rigging): OF[:] = [0, 0]; f(out)
    OF[:] = [0, 0]; return out, stand(out, SEATS, KINDS, crease_by={'bl8q': 28, 'qf6dp': 28, 'qf3e': 30, 'tt4b': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = 1/FT; q = lambda y: (y-L.base)/FT; K_Z = Deck(L, .02); K_Z.Z = lambda z: z; K_Z.y = lambda h: h*FT+L.base
    K_Z.screws(K, [(7.0*m, -57.0, q(-4.9), 7.2*m, -77.6, q(-4.85), ((-75.6, 4.4*m, 7.4*m),), -7.0), (3.9*m, -60.0, q(-5.0), 4.2*m, -90.4, q(-5.05), ((-88.6, 1.0*m, 4.2*m),), -7.0)])
    rudder(K, [(-7.1, -93.6), (-5.0, -93.4), (-2.6, -94.6)], [(-7.1, -99.4), (-4.7, -100.3), (-2.2, -100.5)], .75, x=0); K.lathe([(.5, -3.2), (.5, -1.7)], 0, 0, -96.6, 'y', 22, 'hull')
    bilge_keel(K, L, -44, 28, y=lambda z: -6.3+.0013*abs(z+6)**1.72, d=.8)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = zz_(-103.7, 104.0, 150); stem = lambda y: L.z(L.stem((y-L.base)/FT)); tip = SH(104)
    F.tube([(0, y, stem(y)+.02) for y in zz_(-6.6, tip-.1, 26)], .09, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), SH(z)+.012, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-3]], 1, mat='grey', sq=(.06, .1))
        # her degaussing cable in its casing, its clips; the top of her belt along her middle, its butts
        F.tube([(sg*(L.half(z, SH(z)-1.2)+.05), SH(z)-1.2, z) for z in zz[3:-6]], 1, mat='grey', sq=(.16, .09))
        for z in range(-98, 98, 3): v = SH(z)-1.2; F.beam((sg*(L.half(z, v)+.06), v-.14, z), (sg*(L.half(z, v)+.06), v+.14, z), .1, .13, 'grey')
        b = [z for z in zz if -54 < z < 58]; F.tube([(sg*(L.half(z, 2.7)+.04), 2.7, z) for z in b], 1, mat='grey', sq=(.12, .1)); [F.beam((sg*(L.half(z, v0)+.02), v0, z), (sg*(L.half(z, v1)+.02), v1, z), .06, .04, 'grey') for z in range(-50, 56, 6) for v0, v1 in ((.1, 1.4), (1.4, 2.7))]
        for z0, z1, n, d in ((-98, -56, 20, .75), (-50, 40, 36, .75), (44, 92, 20, .8), (-98, -58, 16, 2.9), (56, 90, 14, 3.1), (-14, 34, 16, 2.7)): [side_port(F, L, sg, z, SH(z)-d, .15) for z in zz_(z0, z1, n-1)]
        for z in (86, 56, 23, -3.4, -26, -50, -82):                                                        # rungs up her side
            v = .8
            while v < SH(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z in range(-92, 94, 12): F.tube([(sg*(L.half(z, 2.4)-.05), 2.4, z), (sg*(L.half(z, 2.4)+.12), 2.3, z), (sg*(L.half(z, 1.1)+.12), 1.1, z)], .045, 6, 'grey')
        for z in (31.2, 24.4, -26.6, -44.4): F.beam((sg*(L.half(z, 4.4)+.14), 4.6, z), (sg*(L.half(z, 1.2)+.14), 1.1, z), .26, .45, 'grey')
        for z0, z1 in ((9.2, 2.4), (-45.6, -52.4)):                                                    # her accommodation ladders, down
            v = SH(z0)-.1; F.stairs((sg*(L.half(z1, 1.2)+.62), 1.1, z1), (sg*(ME(z0)+.62), v, z0), .75); o = side([(ME(z0)-.02, z0-.1), (ME(z0)+1.1, z0-.1), (ME(z0)+1.1, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.03, .07); lines_on(F, [(sg*(ME(z0)+1.05), z0-.1), (sg*(ME(z0)+1.05), z0+1.25)], v+.03, h=.95, every=1.2)
        for z0, z1 in ((60, 46), (-58, -72)): F.tube([(sg*(L.half(z, 4.3)+.22), 4.3, z) for z in zz_(z0, z1, 8)], .12, 10, 'wood'); [F.cube(.4, .12, .14, sg*(L.half(z, 4.3)+.1), 4.13, z, 'grey') for z in zz_(z0-1.4, z1+1.4, 3)]
        z = 92.6; v = SH(z)-2.6; x = L.half(z, v); a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)          # her anchors
        with F.at(T(sg*(x+.1), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
            F.lathe([(.72, -.3), (.88, -.1), (.88, .05), (.68, .16), (.58, .02), (.58, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.58, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .14), (0, -1.55, .22), .28, .26, 'dark'); F.box(1.8, .4, .34, 0, -1.6, .24, .05, 'dark')
            for q in (-1, 1): F.side([(.06, -1.54), (.4, -1.54), (.35, -.75), (.22, -.45), (.08, -.75)], .28, q*.7, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); Z = 79.0
    def cable(x0, z0, x1, z1): n = 32; F.cable([(lerp(x0, x1, i/n), on(lerp(x0, x1, i/n), lerp(z0, z1, i/n))+.13, lerp(z0, z1, i/n)) for i in range(n+1)], .1)
    for x0, z0, x1 in ((2.1, 89.8, 1.7), (-2.1, 89.8, -1.7)):
        cable(x0, z0, x1, Z+.9); capstan(F, x1, Z, .84); F.lathe([(.62, 0), (.62, .16), (.45, .3), (.28, .3), (.28, .02), (0, .02)], x1*.9, on(x1, Z-2.6), Z-2.6, 'y', 24, 'grey')
        F.lathe([(.9, -.02), (.95, .1), (.76, .2), (.54, .2), (.5, .02), (0, .02)], x0, on(x0, z0+.6), z0+.6, 'y', 28, 'grey')
        for t in (.25, .62): z = lerp(z0, Z, t); xx = lerp(x0, x1, t); F.box(.5, .34, 1.0, xx, on(xx, z)+.19, z, .04, 'grey'); F.beam((xx, on(xx, z)+.32, z), (xx, on(xx, z)+.7, z-.42), .09, .09, 'dark')
    for sg in (1, -1):
        for x, z, r, hh in ((.9, 98.6, .26, .8), (2.0, 96.4, .26, .8), (4.7, 83.0, .36, .9), (5.4, 76.0, .38, .95), (3.9, 71.4, .34, .85), (6.5, 66.4, .38, .9), (7.8, 60.4, .36, .9), (8.8, 54.0, .38, .9), (6.2, 57.2, .34, .85), (10.2, 47.6, .38, .9), (10.8, 42.0, .34, .85), (11.9, 36.0, .36, .9), (11.9, 27.4, .34, .85)): mushroom(F, sg*x, on(x, z), z, r*.85, hh)
        for x, z in ((2.9, 68.9), (6.9, 63.0), (9.4, 50.6), (11.2, 32.4)): hatch(F, sg*x, on(x, z), z, 1.0, 1.4)
        for x, z, a in ((5.9, 71.0, 0), (6.9, 57.4, sg*pi/2), (9.4, 44.6, sg*.4), (11.4, 38.8, 0), (12.0, 24.4, 0)): ready_box(F, sg*x, on(x, z), z, 1.1, .85, .5, a)
        cable_drum(F, sg*6.2, on(6.2, 73.4), 73.4, sg*.4, .55, .85); hosereel(F, sg*8.0, on(8, 63.6), 63.6, sg*pi/2, .34, .5)
        x, z = sg*(ME(84.6)-.6), 84.6; v = on(4, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.2, z), (x+sg*.2, v+2.7, z), (x+sg*.8, v+2.9, z), (x+sg*1.3, v+2.8, z)], .075, 9, 'grey')
        for k in range(3): z0, z1 = 40.0+.5*(k % 2), 51.0-.4*(k % 3); F.tube([(sg*(8.0+.3*k), on(8, z)+.28+.13*(k % 2), z) for z in (z0, z1)], .11, 9, 'wood')          # spare spars
        for z in (41.6, 45.4, 49.2): F.box(1.2, .2, .2, sg*8.3, on(8, z)+.1, z, .03, 'grey')
        paravane_(F, sg*(ME(33)-1.5), on(11, 33)+.62, 33.0, 0.0); paravane_(F, sg*(ME(29)-1.5), on(11, 29)+.62, 29.0, 0.0)
        breakwater(F, [(7.2, 69.6), (3.2, 73.4), (1.2, 75.8), (0, 76.2)], 1.15, sg); breakwater(F, [(9.7, 54.4), (6.4, 56.6)], .95, sg)
        x0, x1 = ME(60.0)-.75, ME(55.6)-.75; F.tube([(sg*x0, on(x0, 60.0)+.42, 60.0), (sg*x1, on(x1, 55.6)+.42, 55.6)], .1, 10, 'grey'); [F.box(.34, .4, .16, sg*(ME(z)-.75), on(ME(z)-.75, z)+.18, z, .02, 'grey') for z in (59.4, 57.8, 56.2)]          # the post she streams her paravanes from, laid on its chocks
    capstan(F, 0, 84.4, .6)
    for x, z, w, l in ((0, 87.8, 1.2, 1.7), (0, 72.0, 1.3, 1.6)): hatch(F, x, on(x, z), z, w, l)
    a, b = 103.6, on(0, 103.6); F.tube([(0, b, a), (0, b+6.4, a+.32)], .055, 8, 'grey'); [F.rod((q*.32, b, a-1.0), (0, b+2.4, a+.1), .025, 5, 'grey') for q in (1, -1)]
    K_.gear(F, [FR(z) for z in (100.4, 91, 79, 62, 44)], [FR(z) for z in (97.4, 81.6, 64, 40)])
    for sg in (1, -1): rails(F, [(sg*(ME(z)-.14), z) for z in zz_(-3.6, 103.4, 78)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(9.8), 9.8, 1.0)])


# ---- the rings under her turrets ----------------------------------------------------------------------------------------------
def ring_(A, R, b, y, z, x=0, rungs=True):
    A.lathe([(R, b-.4), (R, y-.1), (R+.04, y-.08), (R+.04, y-.02), (R-.1, y), (0, y)], x, 0, z, 'y', 72, 'grey'); A.lathe([(R+.05, b-.3), (R+.05, b+.22), (R, b+.24)], x, 0, z, 'y', 72, 'dark')


def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.0
    for n_, z, y1, r_ in TT:
        b = on(0, z); y = y1-.02; ring_(A, R, b, y, z)
        for k in range(8): a = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(a), b, z+(R+.004)*math.sin(a)), ((R+.004)*math.cos(a), y-.1, z+(R+.004)*math.sin(a)), .14, .02, 'grey')
        if y1-b < 2.5: continue
        with A.at(T(0, 0, z) @ RY(0 if z > 0 else pi)):
            for v in (.36, .72): A.ring(R+.02, .024, 0, lerp(b, y1, v), 0, 'y', 72, 4, 'grey')
            for s in (1, -1):
                for a in (.5, .95, 1.5): trunk(A, R, b, y1-1.0, s*a, .56, .45)
                A.push(RY(s*1.8)); A.rungs(0, b+.3, y1-.5, R, 'z+', .42, .33, .11); A.pop(); A.push(RY(s*2.2)); A.door(0, b+.2, R-.02, 'z+', .66, 1.5); A.pop()
                for a in (.16, 1.2): A.push(RY(s*a)); A.port(0, b+2.3, R, 'z+', .14); A.pop()
    # the taller ones of the two 6-inch on her middle line, through both her decks
    for (z, y), b, f in ((SC, D1, 1), (SD, D2, -1)):
        ring_(A, 2.7, b, y-.02, z); A.push(T(0, 0, z) @ RY(0 if f > 0 else pi))
        for v in (y-.35,): A.ring(2.72, .022, 0, v, 0, 'y', 64, 4, 'grey')
        if y-b > 2:
            for s in (1, -1): A.push(RY(s*.9)); A.door(0, b+.15, 2.68, 'z+', .62, 1.5); A.pop(); A.push(RY(s*1.6)); A.rungs(0, b+.3, y-.3, 2.7, 'z+', .4, .33, .11); A.pop(); [(A.push(RY(s*a)), A.port(0, b+1.6, 2.7, 'z+', .14), A.pop()) for a in (.3, 1.25)]
        A.pop()


# ---- her superstructure's lower decks ---------------------------------------------------------------------------------------
F1 = [(8.6, 4.6), (8.6, 9.4), (9.6, 18.6), (9.9, 23.0), (9.6, 32.6), (7.2, 38.6), (4.9, 43.6), (3.2, 45.0)]
F2 = [(5.0, 4.9), (5.0, 12.7), (5.4, 16.5), (6.0, 22.5), (7.0, 24.5), (7.0, 29.5), (5.2, 33.7), (3.2, 36.2)]
A1 = [(3.6, -43.0), (6.6, -40.6), (8.4, -36.4), (8.4, -26.2), (5.9, -25.2), (5.9, -16.2), (8.4, -15.2), (8.4, -11.7)]
A2 = [(2.6, -40.1), (4.6, -38.0), (4.6, -33.4), (5.7, -31.4), (5.7, -15.4), (6.7, -14.4), (6.7, -11.8)]
W6F = [(8.6, 9.0), (9.2, 9.0)]+lobe(SF[0], SF[1], 2.8, -2.0, 1.9, 22)+[(9.4, 17.6), (9.0, 17.6)]          # the low houses her side 6-inch stand on
W6A = [(8.2, -35.4), (8.6, -35.4)]+lobe(SA[0], SA[1], 2.8, -1.9, 2.0, 22)+[(8.6, -26.4), (8.2, -26.4)]


def held(B, M, f):
    """Something drawn in a frame of its own."""
    B.push(M); f(); B.pop()


def tier(B, h, y0, y1, dk='deck', over=.12, foot=True):
    """One deck of a house: its wall, the band round its foot, the deck on it with its lip."""
    o = both(h); B.prism(o, (lambda x, z: on(x, z)-.06) if callable(y0) else y0-.02, y1-.06, 'grey', bottom=False, top=False); footband(B, o, y0) if foot else None
    zc = (h[0][1]+h[-1][1])/2; q = [(x+over if x > .1 else x, z+(over*.6 if z > zc else -over*.6 if z < zc and z <= h[0][1]+.01 else 0)) for x, z in h]; deck_plate(B, both(q), y1, .11, dk); B.tube([(x*1.002, y1-.32, z) for x, z in o], .026, 4, 'grey', closed=True); return o


def lowhouse(B, W, sg, x, z, y):
    """The low house out to her side that a 6-inch stands on, its turret's ring let into it."""
    o = side(W, sg); B.prism(o, lambda x_, z_: on(x_, z_)-.06, y-.06, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, side([(x_+(.1 if x_ > 9 else 0), z_) for x_, z_ in W], sg), y, .1); B.lathe([(2.7, -.02), (2.7, .03), (0, .03)], sg*x, y, z, 'y', 56, 'grey')
    n = len(W); fit(B, W, on, y-.1, [(5, .5, 's'), (9, .5, 'g'), (13, .5, 's'), (17, .5, 'd'), (n-5, .5, 's')], sg=(sg,))


def lower(out):
    B = P('Superstructure_Fore'); out.append(B); B.crease = 26; tier(B, F1, on, D1); tier(B, F2, D1, D2)
    fit(B, F1, on, D1-.1, [(2, .2, 's'), (2, .6, 'd'), (3, .12, 's'), (3, .3, 'g'), (3, .5, 's'), (3, .68, 'd'), (3, .86, 's'), (4, .15, 's'), (4, .4, 'd'), (4, .62, 's'), (4, .85, 'g'), (5, .2, 's'), (5, .5, 's'), (5, .8, 's'), (6, .5, 's')])
    fit(B, F2, D1, D2-.1, [(0, .1, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .72, 'g'), (0, .9, 's'), (1, .3, 's'), (1, .7, 's'), (2, .15, 's'), (2, .4, 'd'), (2, .65, 's'), (2, .85, 'g'), (4, .15, 's'), (4, .38, 'g'), (4, .6, 'd'), (4, .84, 's'), (5, .3, 's'), (5, .7, 's'), (6, .5, 's')])
    [B.port(x, D1+1.5, 36.2, 'z+', .16) for x in (-2.0, 2.0)]; B.port(0, on(0, 45)+1.5, 45.0, 'z+', .16)
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((9.5, 17.8), (9.8, 23.0), (9.5, 32.5), (7.1, 38.5), (4.8, 43.5), (3.1, 44.9), (.1, 44.9))], D1, every=1.5); lines_on(B, [(sg*x, z) for x, z in ((6.0, 21.6), (6.95, 24.5), (6.95, 29.5), (5.15, 33.7), (3.15, 36.1), (.1, 36.1))], D2, every=1.4)
        for x, z, a in ((8.3, 26.6, sg*pi/2), (6.6, 35.6, sg*.7), (3.7, 38.2, sg*.3), (7.0, 17.6, sg*pi/2)): ready_box(B, sg*x, D1, z, .95, .85, .45, a)
        ready_box(B, sg*6.1, D2, 26.4, .9, .85, .45, sg*pi/2); [mushroom(B, sg*x, y, z, r, .75) for x, y, z, r in ((8.9, D1, 24.8, .24), (5.4, D1, 40.4, .24), (4.7, D2, 32.8, .22), (4.2, D2, 6.4, .24))]
        raft_wall(B, wall_at(B, 8.0, F1, 3, .5+.09, sg), 1.3, 2.2); raft_wall(B, wall_at(B, 10.6, F2, 1, .5, sg), 1.2, 2.0)
        B.stairs((sg*11.2, on(11, 21.4), 21.0), (sg*9.5, D1, 24.2), .7) if False else B.stairs((sg*8.2, on(8, 38.6), 38.9), (sg*7.3, D1, 35.9), .7); B.rungs(sg*6.5, D1+.3, D2-.1, 23.4, X_(sg), .42, .33, .12)
        [B.lathe([(1.36, -.02), (1.36, .035), (0, .035)], sg*x, y, z, 'y', 40, 'grey') for x, z, y in QS]
        lowhouse(B, W6F, sg, *SF); ready_box(B, sg*8.6, D1, 6.4, 1.0, .85, .5, 0); trunk_(B, sg, 5.0, 8.4, D1, 11.6)
        for x, z, y in QS[:2]: B.lathe([(.5, on(x, z)), (.5, D1-.5), (1.3, D1-.12)], sg*x, 0, z, 'y', 28, 'grey') if False else None


# ---- between her funnels: her boats on their deck, her other 3-inch ----------------------------------------------------------------
MB = [(10.6, -11.6), (10.6, 4.5)]


def midships(out):
    B = P('Boat_Deck'); out.append(B); B.crease = 28; o = both(MB); B.prism(o, lambda x, z: on(x, z)-.06, D1-.07, 'grey', bottom=False, top=False); footband(B, o, on); deck_plate(B, both([(10.72, -11.6), (10.72, 4.5)]), D1-.01, .1)
    fit(B, MB, on, D1-.1, [(0, .06, 's'), (0, .16, 'd'), (0, .28, 's'), (0, .39, 'G'), (0, .52, 's'), (0, .63, 'd'), (0, .74, 's'), (0, .85, 'g'), (0, .95, 's')])
    t = [(4.7, -11.71), (3.6, 4.81)]; q = both(t); B.prism(q, D1-.02, D2-.06, 'grey', bottom=False, top=False); footband(B, q, D1); deck_plate(B, both([(x+.1, z) for x, z in t]), D2, .1); fit(B, t, D1, D2-.1, [(0, .1, 's'), (0, .24, 'd'), (0, .4, 's'), (0, .55, 'g'), (0, .7, 'd'), (0, .85, 's')])
    def boat(x, v, z, l, b, hh, yw, kind, cover=False):
        launch(B, x, v+.5, z, l, b, hh, yw, cover=cover, cabin=kind == 'cabin')
        with B.at(T(x, 0, z) @ RY(yw)):
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, v+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, v+.05, l*e), (s*b*.47, v+(.95 if hh > 1.2 else .7), l*e), .13, .13, 'wood') for s in (1, -1)]
    boat(1.7, D2, -1.8, 10.4, 2.7, 1.5, 0, 'cabin'); boat(-1.7, D2, -1.8, 10.4, 2.7, 1.5, 0, 'open', True)
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((6.9, -11.7), (10.6, -11.7), (10.6, 4.6), (8.8, 4.6))], D1, every=1.6)
        for z in (-4.1,): ready_box(B, sg*9.6, D1, z, 1.0, .85, .5, sg*pi/2); ready_box(B, sg*7.0, D1, z, 1.0, .85, .5, sg*pi/2)
        for x, z in ((5.6, -9.8), (7.4, 3.2), (9.9, -10.4), (5.7, -3.0)): mushroom(B, sg*x, D1, z, .24, .75)
        B.stairs((sg*11.4, on(11, -13.4), -14.6), (sg*10.0, D1, -11.6), .7); B.rungs(sg*4.2, D1+.3, D2-.1, -7.0, X_(sg), .4, .33, .12)
        # a whaler at her davits on the upper deck, abreast her after funnel
        z, x = 1.2, 12.55; v = on(12, z)+.5; B.whaleboat(sg*x, v, z, 7.8, 2.0, 1.0, cover=sg < 0, gripes=(-2.2, 2.2)); [B.box(1.6, .4, .22, sg*x, v-.3, z+e, .02, 'wood') for e in (-2.2, 2.2)]
        for e in (-3.1, 3.1): a = sg*(ME(z+e)-.42); d = on(13, z+e); B.lathe([(.24, 0), (.24, .1), (.15, .3), (.14, .9), (0, .9)], a, d, z+e, 'y', 14, 'grey'); B.tube([(a, d+.2, z+e), (a, d+2.4, z+e), (a-sg*.12, d+3.0, z+e), (a-sg*.5, d+3.35, z+e), (a-sg*1.35, d+3.45, z+e)], .09, 10, 'grey'); B.rod((a-sg*1.35, d+3.4, z+e), (sg*x, v+.9, z+e*.92), .018, 5, 'rail')


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; tier(B, A1, on, D1); tier(B, A2, D1, D2)
    fit(B, A1, on, D1-.1, [(0, .5, 's'), (1, .2, 's'), (1, .55, 'd'), (1, .85, 's'), (4, .12, 's'), (4, .3, 'd'), (4, .48, 'g'), (4, .7, 's'), (4, .88, 'd'), (6, .5, 's')])
    fit(B, A2, D1, D2-.1, [(0, .5, 's'), (1, .2, 's'), (1, .55, 'd'), (1, .85, 's'), (3, .06, 's'), (3, .16, 'd'), (3, .28, 's'), (3, .4, 'g'), (3, .52, 's'), (3, .64, 'd'), (3, .78, 's'), (3, .92, 's'), (5, .5, 's')])
    [B.port(s*2.2, on(0, -43)+1.5, -43.0, 'z-', .16) for s in (1, -1)]; B.door(0, on(0, -43.0)+.16, -43.0, 'z-', .7, 1.6); B.door(0, D1+.16, -40.1, 'z-', .7, 1.6)
    # the house on it that her after directors and her mainmast's searchlight party use
    h = [(1.95, -32.8), (1.95, -22.0)]; o = tier(B, h, D2, 16.0, over=.05); fit(B, h, D2, 14.4, [(0, .1, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .7, 'g'), (0, .88, 's')]); [B.port(s*1.95, 15.0, z, X_(s), .14) for s in (1, -1) for z in (-31.2, -28.6, -26.0, -23.4)]; rails(B, [(x*.98, z) for x, z in o], 16.0, every=1.2)
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((6.5, -40.5), (8.3, -36.4), (8.3, -35.6))], D1, every=1.5); lines_on(B, [(sg*x, z) for x, z in ((5.8, -25.1), (5.8, -16.3))], D1, every=1.5) if False else None
        lines_on(B, [(sg*x, z) for x, z in ((3.0, -39.4), (4.5, -37.9), (4.5, -33.4), (5.6, -31.4), (5.6, -15.5), (6.6, -14.4), (6.6, -11.9))], D2, every=1.5)
        for x, z, a in ((7.3, -37.6, sg*pi/2), (4.7, -40.6, sg*.7)): ready_box(B, sg*x, D1, z, .95, .85, .45, a)
        for x, z, a in ((3.6, -34.6, sg*pi/2), (5.0, -27.0, sg*pi/2), (4.9, -23.4, sg*pi/2)): ready_box(B, sg*x, D2, z, .95, .85, .45, a)
        for x, z in ((3.4, -29.6), (4.3, -19.0), (3.2, -17.0)): mushroom(B, sg*x, D2, z, .25, .8)
        raft_wall(B, wall_at(B, 10.6, A2, 3, .22, sg), 1.2, 2.0); raft_wall(B, wall_at(B, 8.0, A1, 2, .12, sg), 1.3, 2.0) if False else None
        B.rungs(sg*5.7, D1+.3, D2-.1, -29.8, X_(sg), .42, .33, .12); lowhouse(B, W6A, sg, *SA); B.stairs((sg*6.0, on(6, -44.4), -45.0), (sg*5.6, D1, -41.9), .65); signal12(B, sg*4.9, D2, -20.6, sg*1.6, 1.3)
        B.lathe([(.28, 0), (.28, .1), (.18, .2), (.18, 1.5), (0, 1.6)], sg*4.6, D2, -13.0, 'y', 18, 'grey')


def after_directors(out):
    B = P('Directors_Aft'); out.append(B); B.crease = 28
    B.lathe([(1.75, 15.98), (1.75, 16.9), (1.62, 17.0), (1.62, 17.3), (0, 17.3)], 0, 0, -30.4, 'y', 48, 'grey'); B.lathe([(1.83, 16.0), (1.83, 16.2), (1.75, 16.22)], 0, 0, -30.4, 'y', 44, 'dark'); dct(B, 17.35, -30.4, -1)
    tube_house(B, -24.4, 16.0, 19.2, 1.25, rings=(17.4, 18.4), door=pi/2, rungs=pi); mk37rn(B, 0, 19.2, -24.4, pi)
    for sg in (1, -1):
        x, z = sg*5.05, -16.6; tube_house(B, z, D2, 15.8, .82, rings=(13.4, 14.8), door=sg*pi/2, rungs=sg*2.4, ports_=((sg*pi/2, 14.4),), x=x); domed(B, x, 15.8, z, sg*pi/2, .98)
        o = ring_of(x, z, 1.4, n=24)[:-1]; deck_plate(B, o, 15.55, .07); lines_on(B, o+[o[0]], 15.55, h=.9, every=1.0); [held(B, T(x, 0, z) @ RY(a), lambda: B.side([(.8, 15.5), (1.36, 15.5), (1.36, 15.4), (.8, 14.7)], .05, 0, mat='grey')) for a in [2*pi*k/6 for k in range(6)]]


# ---- the bays of her tubes ---------------------------------------------------------------------------------------------------------
def bays(out):
    B = P('Tube_Bays'); out.append(B); B.crease = 28
    for sg in (1, -1):
        x, z = sg*TU[0], TU[1]; b = on(*TU); B.lathe([(1.5, b-.2), (1.5, b+.05), (0, b+.05)], x, 0, z, 'y', 44, 'grey'); B.ring(3.0, .03, x, b+.03, z, 'y', 64, 4, 'dark')
        # two spare torpedoes on their racks along the house's wall, the davit that hoists them, the overhead rail
        for k in range(2):
            v = b+.95+.75*k; X = sg*6.3; B.lathe([(0, -3.2), (.05, -3.18), (.2, -2.6), (.267, -2.2), (.267, 2.6), (.22, 3.0), (.12, 3.2), (0, 3.25)], X, v, z-.2, 'z', 20, 'smooth'); [B.box(.5, .1, .16, X-sg*.12, v-.3, z-.2+e, .02, 'grey') for e in (-1.9, 0, 1.9)]; [B.tube([(X+.29*math.cos(t), v+.29*math.sin(t), z-.2+e) for t in [2*pi*i/18 for i in range(18)]], .022, 4, 'dark', closed=True) for e in (-1.9, 1.9)]
        B.beam((sg*7.2, D1-.35, z-4.2), (sg*7.2, D1-.35, z+4.2), .1, .16, 'grey'); [B.beam((sg*5.9, D1-.25, z+e), (sg*7.3, D1-.27, z+e), .1, .14, 'grey') for e in (-3.6, 0, 3.6)]; B.box(.2, .3, .4, sg*7.2, D1-.56, z-1.2, .03, 'dark')
        for e, a in ((-5.6, 0), (5.2, 0)): ready_box(B, sg*7.4, on(7, z+e), z+e, .8, .8, .5, a) if abs(e) < 5.5 else None
        # hinged rails at her side before the bank, laid flat for firing: their stanchions' shoes
        for k in range(7): zz = z-4.5+1.5*k; B.box(.16, .08, .16, sg*(ME(zz)-.2), on(12, zz)+.03, zz, .015, 'dark')


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q)
    for sg in (1, -1):
        for x, z, r, hh in ((11.4, -39.4, .32, .75), (10.0, -45.6, .34, .8), (8.6, -53.4, .36, .8), (10.2, -56.4, .34, .8), (6.4, -66.8, .36, .8), (8.0, -71.4, .34, .8), (4.3, -74.4, .34, .8), (3.4, -81.4, .32, .75), (4.6, -88.4, .28, .75), (3.2, -93.6, .28, .75)): mushroom(Q, sg*x, on(x, z), z, r*.85, hh)
        for x, z, a in ((7.2, -63.6, 0), (9.0, -66.8, 0), (5.6, -77.4, 0), (10.8, -42.4, sg*.6), (9.7, -50.0, sg*pi/2)): ready_box(Q, sg*x, on(x, z), z, 1.1, .85, .5, a)
        for x, z in ((3.8, -71.2), (2.8, -77.6), (5.4, -59.8), (9.4, -61.4), (10.9, -48.0), (5.0, -91.0), (12.2, -34.6)): hatch(Q, sg*x, on(x, z), z, 1.0, 1.4)
        x, z = sg*(ME(-79)-.6), -79.0; v = on(6, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.4, z), (x+sg*.2, v+2.9, z), (x+sg*.9, v+3.1, z), (x+sg*1.4, v+3.0, z)], .08, 9, 'grey')
        hosereel(Q, sg*8.4, on(8.4, -69.4), -69.4, sg*pi/2, .34, .5); cable_drum(Q, sg*4.6, on(4.6, -85.6), -85.6, 0, .55, .85)
        Q.box(1.3, .85, 1.0, sg*2.1, on(2, -88.4)+.42, -88.4, .06, 'grey'); [Q.cyl(.32, .28, sg*2.1+e, on(2, -88.4)+.76, -88.4, 'x', 18, .02, 'grey') for e in (-.8, .8)]
        [Q.cyl(.27, .95, sg*3.4, on(3.4, -98)+.36, -97.4-.65*i, 'x', 16, .03, 'grey') for i in range(3)]                          # smoke floats
    capstan(Q, 0, -91.6, .75); hatch(Q, 0, on(0, -74.6), -74.6, 1.3, 1.6); z = -83.6; b = on(0, z); Q.box(2.3, 2.0, 2.3, 0, b+.95, z, .08, 'grey'); Q.door(0, b+.12, z-1.15, 'z-', .7, 1.55); [Q.port(s*1.15, b+1.3, z, X_(s), .15) for s in (1, -1)]; Q.tube([(.55, b+1.9, z+.45), (.55, b+4.2, z+.45)], .14, 12, 'grey'); Q.lathe([(.14, 0), (.28, .1), (.28, .38), (.17, .47), (0, .5)], .55, b+4.1, z+.45, 'y', 18, 'grey')
    a, b = -103.6, on(0, -103.6); Q.tube([(0, b, a), (0, b+7.2, a-.35)], .06, 8, 'grey'); [Q.rod((q*.55, b, a+.5), (0, b+2.7, a-.12), .03, 5, 'grey') for q in (1, -1)]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], 0, b+7.2, a-.35, 'y', 12, 'grey')
    K_.gear(Q, [FR(z) for z in (-101.6, -93, -80, -63, -42)], [FR(z) for z in (-91, -82, -53)])
    for sg in (1, -1):
        rails(Q, [(sg*(ME(z)-.14), z) for z in zz_(-103.8, -26.4, 60)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8, holes=[(sg*ME(-45.0), -45.0, 1.0)]); rails(Q, [(sg*(ME(z)-.14), z) for z in zz_(-15.2, -3.6, 9)], lambda x, z: MD(x, z)-.01, closed=False, every=1.8)
    w = ME(-103.9)-.42; rails(Q, [(w, -104.15), (-w, -104.15)], lambda x, z: MD(x, z)-.01, closed=False, every=1.6)


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = Q_('Rigging', 0, DY); out.append(w); f, m = FM+DT-.4, MM+DU-.4
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in (1, -1):
        for a, b in ((4.4, 3.0), (2.4, 1.6)): span((q*a, 41.65, f-.1), (q*b, 45.25, m+.1), .5)
        span((q*2.4, 44.65, f-.1), (q*1.0, 45.25, m+.1), .5); span((q*5.4, 37.65, f-.1), (q*3.4, 38.45, m+.1), .8)
        for t in (.4, .55, .7, .85): w.rod((q*6.6*t, 37.5, f), (q*(3.6+2.0*(t-.4)), S3+1.0, 20.2+DT), .008, 3, 'rail')
        w.rod((q*.3, 34.4, MM+DU), (q*5.4, S3+.05, -20.2+DU), .016, 4, 'rail'); w.rod((q*.3, 40.0, FM+DT), (q*2.9, OB+.05, 10.2+DT), .014, 4, 'rail')
    span((0, 43.4, MM+DU-.3), (0, on(0, -103.6)+7.0, -103.95), 1.2); span((0, 47.0, FM+DT), (0, 47.6, MM+DU+4.6), .5)


# ---- the tower of her bridge ---------------------------------------------------------------------------------------
T1 = [(2.9, 9.9), (2.9, 19.6), (4.9, 21.6), (5.2, 22.6), (5.2, 29.8), (3.6, 33.0)]
P5 = [(3.1, 9.75), (3.1, 19.4), (5.2, 21.3), (5.6, 22.4), (5.6, 30.0), (3.85, 33.5)]


def tower(out):
    B = Q_('Bridge_Tower', DT, DY); out.append(B); B.crease = 24; o = both(T1); B.prism(o, S3-.02, OB-.06, 'grey', bottom=False, top=False); footband(B, o, S3); [B.tube([(x*1.003, v, z) for x, z in o], .03, 4, 'grey', closed=True) for v in (B1, B2)]
    fit(B, T1, S3, B1-.1, [(0, .12, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .72, 'g'), (0, .9, 's'), (3, .12, 's'), (3, .32, 'd'), (3, .55, 's'), (3, .8, 's'), (4, .3, 's'), (4, .7, 's')]); fit(B, T1, B1, B2-.1, [(0, .1, 's'), (0, .35, 's'), (0, .6, 's'), (0, .85, 'g'), (3, .15, 's'), (3, .4, 's'), (3, .65, 'd'), (3, .88, 's'), (4, .3, 's'), (4, .7, 's')]); fit(B, T1, B2, OB-.1, [(0, .15, 's'), (0, .5, 's'), (0, .85, 's'), (3, .12, 's'), (3, .3, 's')])
    for v, xs in ((S3+1.5, (-2.4, -.8, .8, 2.4)), (B1+1.6, (-2.4, -.8, .8, 2.4))): [B.port(x, v, 33.0, 'z+', .17) for x in xs]
    # the lower bridge under the open one: a row of windows right round her front
    panes(B, T1, B2+1.45, ((3, 0), (4, 4)), .56, .56); front(B, 33.0, B2+1.45, [-3.0, -2.14, -1.28, -.43, .43, 1.28, 2.14, 3.0], .56, .56)
    for t in (.5, .62, .74, .86):
        for sg in (1, -1):
            with B.at(wall_at(B, B2+1.45, T1, 3, t+.04, sg)): B.box(.68, .68, .05, 0, 0, .01, .02, 'grey'); B.cube(.56, .56, .03, 0, 0, .03, 'glass'); B.cube(.76, .04, .16, 0, .4, .08, 'grey')
    for sg in (1, -1):
        # galleries at two levels along the tower's side, each on knees; the lamp's stand; lockers and signal gear on them
        for y, h in ((B1, [(2.85, 18.4), (4.4, 18.4), (6.4, 21.0), (6.8, 22.4), (6.8, 28.6), (5.15, 30.0)]), (B2, [(2.85, 19.0), (4.2, 19.0), (6.0, 21.2), (6.3, 22.4), (6.3, 27.0), (5.15, 28.2)])):
            deck_plate(B, side(h, sg), y, .09); lines_on(B, [(sg*(x-.06), z) for x, z in h[1:-1]], y, h=1.0, every=1.2) if y == B2 else shield(B, side(h[1:-1], sg), y-.2, y+1.05, every=1.1)
            for z in (23.0, 25.0, 27.0): bracket(B, (sg*5.2, z), (sg*(6.7 if y == B1 else 6.2), z), y-.08, 1.2, .06)
        ready_box(B, sg*5.6, B1, 26.0, .9, .85, .42, sg*pi/2); lookout(B, sg*6.2, B1, 23.2, sg*1.4); lookout(B, sg*6.0, B1, 27.6, sg*.9); signal12(B, sg*5.8, B2, 23.0, sg*1.4, 1.35); target_post(B, sg*5.7, B2, 25.6, sg*1.3); target_post(B, sg*6.1, B1, 25.4-.8, sg*1.5)
        B.rungs(sg*2.9, S3+.3, OB-.1, 17.6, X_(sg), .42, .33, .12); B.rungs(sg*5.2, B1+.3, B2-.1, 27.9, X_(sg), .42, .33, .12); trunk_(B, sg, 2.9, 13.4, S3, B2-.3); trunk_(B, sg, 2.9, 19.0, S3, 18.6) if False else None
        x, z = sg*LV[0], LV[2]; v = LV[1]; B.lathe([(.4, v-1.6), (1.2, v-.3), (1.25, v-.1), (1.25, v), (0, v)], x, 0, z, 'y', 36, 'grey'); B.lathe([(1.2, .004), (0, .004)], x, v, z, 'y', 30, 'deck'); shield(B, ring_of(x, z, 1.25, n=26)[:-1], v-.1, v+.42, closed=True, every=1.0); B.prism(side([(2.8, z-.8), (4.6, z-1.0), (4.6, z+1.0), (2.8, z+.8)], sg), v-.12, v-.01, 'grey'); [B.rod((sg*4.6, v-.3, z+e), (sg*2.88, v-2.0, z+e*.8), .05, 6, 'grey') for e in (-.7, .7)]
        flagbag(B, sg*4.9, S3, 19.4+.8, 1.6)


def bridge(out):
    B = Q_('Open_Bridge', DT, DY); out.append(B); B.crease = 24; slab(B, P5, OB, 'deck'); knees(B, [T1[0], T1[1]], OB-.1, .2, 1.6, .5)
    r = lambda h, d: [(x-d, z) for x, z in h]
    # her open bridge: a high screen round its fore part, glass let into it and a wind deflector along its lip; a lower one round the after part
    fr = P5[2:]; [shield(B, side(h, sg), OB-.35, y, every=1.1) for sg in (1, -1) for h, y in ((P5[:3], OB+1.2), (fr, OB+1.75))]; shield(B, [(3.85, 33.5), (-3.85, 33.5)], OB-.35, OB+1.75, every=1.1); shield(B, [(-3.1, 9.75), (3.1, 9.75)], OB-.2, OB+1.2, every=1.1)
    w = P5[3:]+[(-x, z) for x, z in P5[3:][::-1]]; windscreen(B, w, OB+1.75, .2, .3)
    deck_plate(B, both([(5.2, 27.4), (5.2, 30.0), (3.6, 33.1)]), OB+.42, .08); B.beam((-5.2, OB+.21, 27.4), (5.2, OB+.21, 27.4), .04, .42, 'grey')
    n = 9
    for i in range(n): x = lerp(-3.3, 3.3, i/(n-1)); B.push(T(x, OB+2.0, 33.42)); B.box(.66, .5, .04, 0, 0, 0, .015, 'grey'); B.cube(.56, .4, .02, 0, 0, .02, 'glass'); B.pop()
    B.box(1.5, 1.1, .9, 0, OB+.97, 30.2, .05, 'grey'); B.box(1.3, .06, .8, 0, OB+1.56, 30.2, .02, 'dark'); [voicepipes(B, sg*1.6, OB+.42, 32.4, 0, 4) for sg in (1, -1)]; [phone(B, sg*2.6, OB+1.4, 33.3, pi) for sg in (1, -1)]
    for sg in (1, -1):
        for x, z, a in ((4.3, 30.6, sg*.8), (3.0, 31.9, sg*.35), (4.7, 28.3, sg*1.4)): target_post(B, x*sg, OB+.42, z, a)
        lookout(B, sg*4.9, OB, 25.4, sg*1.5); lookout(B, sg*4.7, OB, 23.0, sg*1.8); ready_box(B, sg*4.2, OB, 21.8, .8, .8, .42, sg*2.2); speaker(B, sg*5.4, OB+1.4, 26.4, -sg*pi/2); duckboard(B, sg*4.1, OB, 25.2, 1.2, 2.8); duckboard(B, sg*2.0, OB+.42, 31.4, 1.6, 2.2)
        # a signal lamp's little stand off either fore corner
        x, z = sg*4.8, 32.35; B.lathe([(.15, OB-1.1), (.6, OB-.12), (.62, OB), (0, OB)], x, 0, z, 'y', 24, 'grey'); shield(B, [(x+.62*math.cos(t), z+.62*math.sin(t)) for t in zz_(-.75 if sg > 0 else pi/2-.9+.33, pi/2+.9-.33 if sg > 0 else pi+.75, 12)], OB-.1, OB+.9, every=.8); signal12(B, x, OB, z, sg*.5, 1.2)
        flagbag(B, sg*2.0, OB, 12.6, 1.4); mushroom(B, sg*2.2, OB, 16.6, .2, .7)

# ---- her directors -------------------------------------------------------------------------------------------------
def mk37rn(p, x, y, z, yaw=0.0):
    """The high-angle director with its two headlamps of radar: a slab-sided cab, its rangefinder through it, a small dish over all."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.25, 0), (1.25, .08), (1.12, .14), (1.12, .34), (0, .34)], ax='y', seg=40, mat='grey'); p.bolts(18, 1.19, 0, .08, 0, r=.02)
        q = [(-1.5, .34), (1.0, .34), (1.35, .85), (1.2, 1.9), (.75, 2.3), (-1.2, 2.3), (-1.5, 2.0)]; p.loft([[(e, b, a) for a, b in q] for e in (-1.3, 1.3)], 'grey'); [p.tube([(e, b, a) for a, b in q], .028, 5, 'grey', closed=True) for e in (-1.3, 1.3)]; [p.tube([(-1.3, b, a), (1.3, b, a)], .022, 5, 'grey') for a, b in q[2:6]]
        for e in (-.8, 0, .8): p.push(T(e, 1.42, 1.285) @ RX(-.14)); p.box(.46, .4, .05, 0, 0, 0, .02, 'grey'); p.cube(.34, .28, .02, 0, 0, .03, 'glass'); p.box(.52, .035, .16, 0, .25, .06, .01, 'grey'); p.pop()
        p.lathe([(.2, -2.4), (.26, -2.36), (.26, -1.95), (.2, -1.86), (.2, 1.86), (.26, 1.95), (.26, 2.36), (.2, 2.4), (0, 2.4)], 0, 1.35, -.15, 'x', 22, 'grey'); [p.cyl(.13, .12, s*2.16, 1.35, .12, 'z', 16, .01, 'grey') for s in (1, -1)]; [p.cyl(.095, .03, s*2.16, 1.35, .19, 'z', 14, .004, 'glass') for s in (1, -1)]
        for s in (1, -1):
            p.lathe([(0, -.42), (.3, -.36), (.56, -.1), (.62, .08), (.62, .16), (.5, .38), (.28, .52), (0, .57)], s*.78, 2.95, .35, 'z', 28, 'grey'); p.ring(.63, .02, s*.78, 2.95, .47, 'z', 28, 5, 'grey'); p.beam((s*.78, 2.28, .1), (s*.78, 2.6, .2), .16, .22, 'grey')
            p.door(0, .5, -1.5, 'z-', .6, 1.4) if s > 0 else None; p.rungs(s*1.3, .5, 2.2, -.7, X_(s), .36, .3, .1); p.lathe([(.12, 0), (.12, .14), (.2, .17), (.2, .26), (0, .3)], s*.85, 2.3, -1.0, 'y', 14, 'grey')
        p.beam((-.8, 2.95, .1), (.8, 2.95, .1), .1, .12, 'grey'); p.rod((0, 2.28, -.35), (0, 3.55, -.35), .07, 10, 'grey'); p.lathe([(0, 0), (.24, .03), (.46, .12), (.5, .18), (.5, .2), (.24, .08), (0, .05)], 0, 3.75, -.3, 'z', 24, 'dark'); p.rod((0, 3.75, -.28), (0, 3.75, .1), .02, 5, 'dark')


def domed(p, x, y, z, yaw=0.0, r=1.12):
    """The barrage director under its folding hood: a drum with a round port ahead, a ribbed dome that lies back."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*.8, 0), (r*.8, .15), (r, .2), (r, 1.25), (r+.04, 1.28), (r+.04, 1.36), (r-.03, 1.36)], ax='y', seg=40, mat='grey'); p.lathe([(r*.98*math.cos(t), 1.34+r*.98*math.sin(t)) for t in [pi/2*i/8 for i in range(9)]], ax='y', seg=36, mat='grey')
        for i in range(7): a = lerp(-1.2, 1.2, i/6); p.tube([(r*math.cos(t), 1.36+r*math.sin(t)*math.cos(a), r*math.sin(t)*math.sin(a)) for t in [pi*j/16 for j in range(17)]], .022, 5, 'grey')
        p.push(T(0, .95, r)); p.lathe([(.46, -.2), (.46, .06), (.36, .1), (.34, .04), (0, .04)], ax='z', seg=26, mat='grey'); p.lathe([(.33, .05), (0, .05)], ax='z', seg=22, mat='glass'); p.pop(); p.push(RY(pi)); p.door(0, .25, r-.02, 'z+', .56, 1.0); p.pop(); [p.box(.14, .34, .3, s*(r+.03), .8, .1, .03, 'grey') for s in (1, -1)]


def directors(out):
    B = Q_('Directors', DT, DY); out.append(B); B.crease = 28
    tube_house(B, 25.0, OB, 25.1, 1.78, rings=(23.2, 24.2), door=pi, rungs=2.4, ports_=((1.5, 24.0), (-1.5, 24.0))); dct(B, 25.1, 25.0)
    B.lathe([(1.95, OB), (1.95, OB+.22), (1.8, OB+.24)], 0, 0, 25.0, 'y', 44, 'dark')
    h = [(1.75, 16.5), (1.45, 19.8)]; o = both(h); B.loft([[(x, OB-.02, z) for x, z in o], [(x*.88, 25.6, 18.2+(z-18.2)*.86) for x, z in o]], 'grey'); footband(B, o, OB, .2); B.lathe([(1.15, 25.55), (1.3, 25.9), (1.3, 26.35), (0, 26.35)], 0, 0, 18.2, 'y', 40, 'grey'); B.door(0, OB+.15, 16.45, 'z-', .62, 1.55); [B.port(s*1.52, 23.9, 18.2, X_(s), .15) for s in (1, -1)]; [B.rod((-.2, OB+.5+.33*k, 19.9-.09*k*.33), (.2, OB+.5+.33*k, 19.9-.09*k*.33), .014, 5, 'rail') for k in range(10)]; mk37rn(B, 0, 26.35, 18.2)
    lines_on(B, [(1.1, 16.6), (-1.1, 16.6)], 25.6, h=.7, every=1.0)
    after_directors(out)


# ---- her foremast --------------------------------------------------------------------------------------------------
FM, FS = 10.9, 31.0


def foremast(out):
    M_ = Q_('Foremast', DT, DY); out.append(M_); M_.crease = 28; M_.tube([(0, OB, FM), (0, 40.3, FM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, OB, FM, 'y', 28, 'grey'); leg = lambda q, v: (q*lerp(2.35, .34, (v-OB)/16.4), v, lerp(14.6, 11.4, (v-OB)/16.4))
    for q in (1, -1):
        M_.tube([leg(q, OB), leg(q, 38.5)], .27, 20, 'grey'); M_.lathe([(.55, 0), (.55, .1), (.36, .2), (0, .2)], leg(q, OB)[0], OB, 14.6, 'y', 22, 'grey'); ladder(M_, lambda v: (leg(q, v)[0], leg(q, v)[2]), OB+.5, 34.0, .25, 1)
        for v in (25.4, 28.4, 35.4): x, y, z = leg(q, v); M_.tube([(x, y, z), (0, y, FM)], .06, 8, 'grey')
    [M_.tube([leg(1, v), leg(-1, v)], .05, 8, 'grey') for v in (25.4, 28.4)]; ladder(M_, lambda v: (0, FM), OB+.4, 39.8, .4, -1)
    starfish(M_, FM, FS, [(1.3, 8.6), (2.3, 9.8), (2.4, 12.4), (1.7, 14.4), (0, 15.0)])
    # the platform ahead of her with the height-finder's dish; the offices on the starfish
    o = [(2.1, 11.2), (2.1, 13.8), (1.2, 15.2)]; deck_plate(M_, both(o), 33.4, .09, 'deck'); lines_on(M_, both(o)+[o[0]], 33.4, h=.95, every=1.0); [held(M_, T(0, 33.32, FM) @ RY(a), lambda: M_.side([(.3, 0), (3.4, 0), (3.4, -.1), (.4, -1.5)], .06, 0, mat='grey')) for a in (-.4, 0, .4)]
    M_.lathe([(.5, 0), (.5, .5), (.35, .6), (.35, 1.0), (0, 1.0)], 0, 33.4, 13.7, 'y', 24, 'grey'); M_.box(.5, .6, .5, 0, 34.7, 13.7, .05, 'grey')
    with M_.at(T(0, 34.75, 14.05)):
        M_.lathe([(0, 0), (.4, .05), (.8, .2), (1.12, .42), (1.16, .42), (.82, .16), (.4, 0), (0, -.05)], ax='z', seg=36, mat='dark'); M_.rod((0, 0, 0), (0, 0, .75), .03, 6, 'dark'); [M_.rod((1.0*math.cos(a), 1.0*math.sin(a), .34), (0, 0, .75), .014, 4, 'dark') for a in (.6, 2.5, 4.7)]
    M_.box(1.7, 1.9, 1.6, 0, FS+1.0, 9.4, .05, 'grey'); [M_.port(s*.85, FS+1.3, 9.4, X_(s), .14) for s in (1, -1)]
    # her topmast, its yards, her lattice arms fore and aft, the cheese at her head
    o = [(1.5, 9.3), (1.5, 12.2)]; deck_plate(M_, both(o), 40.0, .08, 'deck'); lines_on(M_, both(o)+[o[0]], 40.0, h=.95, every=.9); [M_.beam((0, 38.8, FM), (q*1.35, 39.95, FM+e), .06, .1, 'grey') for q in (1, -1) for e in (-1.2, 1.0)]
    r = table([(39, .3), (43, .22), (47.2, .13)]); pole(M_, (0, 39.6, FM), (0, 47.2, FM), r); ladder(M_, lambda v: (0, FM), 40.4, 46.6, .24, -1)
    for v, h in ((37.6, 6.6), (41.6, 5.4), (44.6, 3.4)): yard_on(M_, v, FM-.4, h, .08); [M_.rod((q*h*.55, v, FM-.4), (0, v-1.5, FM), .03, 6, 'grey') for q in (1, -1)]
    for v, f in ((37.9, -5.6), (41.2, -5.2), (45.2, 4.9), (41.4, 4.9)): M_.beam((0, v, FM), (0, v+.35, FM+f), .07, .12, 'grey'); M_.rod((0, v-1.2, FM), (0, v+.2, FM+f*.7), .025, 5, 'grey'); [M_.rod((q*.5, v+.3, FM+f*.94), (-q*.0, v+.3, FM+f*.94), .02, 4, 'dark') for q in (1, -1)]; M_.lathe([(.05, -.4), (.07, 0), (.05, .4), (0, .44)], 0, v+.5, FM+f, 'y', 10, 'dark')
    y = 47.5; M_.lathe([(.4, -.35), (.4, -.1), (0, -.1)], 0, y, FM, 'y', 20, 'grey'); c = [(1.25*math.cos(t), .1+.75*math.sin(t)) for t in zz_(pi, 2*pi, 14)]; [deck_plate(M_, [(x, FM+.35+z) for x, z in c], y+e, .03, 'dark') for e in (0, .42)]; M_.wall([(x, FM+.35+z) for x, z in c], y, y+.42, .03, 'dark'); M_.rod((0, y+.1, FM), (0, y+1.3, FM-.25), .03, 5, 'dark')

# ---- her funnels ---------------------------------------------------------------------------------------------------
FU = [(6.35+DT, S3), (-12.0, S3)]; FW, FL = 2.25, 2.95


def eggs(w, l, z, n=30): return [(w*abs(math.cos(t))**.86*(1 if math.cos(t) > 0 else -1), z+l*abs(math.sin(t))**.92*(1 if math.sin(t) > 0 else -1)) for t in [2*pi*i/n for i in range(n)]]


def funnels(out):
    B = Q_('Funnels', 0, DY); out.append(B); B.crease = 34; TOP = table([(-1.0, 28.1), (-.6, 28.45), (0, 29.5), (.55, 30.6), (.72, 30.6), (.9, 29.4), (1.0, 28.9)])
    for k, (z, y0) in enumerate(FU):
        o = lambda d: eggs(FW+d, FL+d, z); lv = lambda d, v: [(x, v, zz) for x, zz in o(d)]; n = len(o(0)); top = lambda d, e=0.0: [(x, TOP(max(-1, min(1, (zz-z)/FL)))+e, zz) for x, zz in o(d)]
        B.loft([lv(.36, y0-.02), lv(.36, y0+1.9), lv(.04, y0+2.3)], 'grey', caps=False); footband(B, o(.36), y0); B.tube(lv(.37, y0+1.9), .035, 5, 'grey', closed=True)
        B.loft([lv(0, y0+2.2), lv(0, 27.6), top(0, -.35), top(.1, -.28), top(.1, 0), top(-.12, 0), lv(-.14, 27.4), lv(-.14, 26.2)], 'grey', caps=False); c = lv(-.13, 26.25); B.add(c, [tuple(range(n))], 'black'); B.add(c, [tuple(range(n))[::-1]], 'black'); B.tube(top(.11, -.04), .05, 6, 'dark', closed=True)
        for v in (18.4, 21.6, 24.8): B.tube(lv(.02, v), 1, mat='grey', closed=True, sq=(.14, .06))
        for i in range(0, n, 3): x, _, zz = lv(.006, 0)[i]; B.beam((x, y0+2.4, zz), (x, 27.5, zz), .07, .02, 'grey')
        B.tube(lv(.16, 26.7), .02, 5, 'rail', closed=True); [B.rod(lv(0, 26.7)[i], lv(.16, 26.7)[i], .015, 4, 'rail') for i in range(0, n, 3)]
        for e in (-.7, -.35, 0, .35): zz = z+e*FL; w = FW*math.sqrt(1-e*e)-.12; B.tube([(-w, TOP(e)-.1, zz), (0, TOP(e)+.12, zz), (w, TOP(e)-.1, zz)], .04, 6, 'dark')
        for s in (1, -1):
            B.push(T(s*(FW+.0), 0, z+.6)); B.rungs(0, y0+2.5, 27.6, 0, X_(s), .42, .34, .13); B.pop(); B.lathe([(.3, -.02), (.3, .07), (.22, .09), (0, .09)], s*(FW-.02), 23.2, z-.6, 'x' if s > 0 else '-x', 20, 'grey')
            zz = z-FL-.12 if k == 0 else z+FL+.12; B.tube([(s*.85, y0+.2, zz), (s*.85, 27.0, zz), (s*.85, 27.6, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.2, .16), (.2, .4), (.14, .42)], s*.85, 27.5, zz, 'y', 14, 'grey')
        # the siren platforms before each: gratings on brackets, the horns on the upper
        f = 1
        for v, w in ((20.4, 1.5), (23.6, 1.3)) if k else ((24.4, 1.3),):
            h = [(w, z+FL*.62), (w, z+FL+1.2)]; deck_plate(B, both(h), v, .07, 'dark'); lines_on(B, [(w-.05, z+FL*.8), (w-.05, z+FL+1.15), (-w+.05, z+FL+1.15), (-w+.05, z+FL*.8)], v, h=.95, every=.9); [B.beam((q*w*.8, v-1.1, z+FL*.72), (q*w*.8, v-.05, z+FL+1.0), .06, .1, 'grey') for q in (1, -1)]
        for s in (1, -1): B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], s*.55, (24.4 if not k else 23.6)+.75, z+FL+.25, 'z', 16, 'brass')

# ---- her cranes ----------------------------------------------------------------------------------------------------
def cranes(out):
    """Her two boat cranes: a pivot by her fore funnel, a plated jib that climbs aft, bends and reaches in over her boats."""
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        C = Q_(f'Crane_{s}', DT, -.1); out.append(C); C.crease = 28; A, E, H = Vector((sg*6.3, 14.3, .2)), Vector((sg*4.5, 20.9, -6.4)), Vector((sg*2.75, 22.3, -11.2))
        C.lathe([(1.0, 9.4-.02), (1.0, 13.0), (1.14, 13.1), (1.14, 13.3), (0, 13.3)], A.x, 0, A.z, 'y', 36, 'grey'); [C.ring(1.01, .024, A.x, v, A.z, 'y', 36, 4, 'grey') for v in (10.6, 11.9)]; C.push(T(A.x, 0, A.z) @ RY(sg*1.2)); C.door(0, 9.4+.15, .98, 'z+', .6, 1.45); C.rungs(.7, 9.4+.3, 13.0, .74, 'z+', .3, .33, .1); C.pop()
        yw = math.atan2(E.x-A.x, E.z-A.z)
        with C.at(T(A.x, 13.3, A.z) @ RY(yw)): C.box(1.5, .3, 1.8, 0, .15, 0, .04, 'grey'); [C.side([(-.8, .3), (.6, .3), (.35, 1.35), (-.3, 1.35)], .1, q*.55, mat='grey') for q in (1, -1)]; C.cyl(.3, .95, 0, .75, -.55, 'x', 20, .02, 'dark'); C.cyl(.14, 1.35, 0, 1.0, .05, 'x', 14, .01, 'dark'); C.box(1.0, .8, .6, 0, .7, -1.1, .05, 'grey')
        sec = [(A, .34, .3), (A.lerp(E, .3), .36, .55), (A.lerp(E, .75), .32, .62), (E, .3, .72), (E.lerp(H, .5), .24, .5), (H, .16, .24)]; X_a = Vector((math.cos(yw), 0, -math.sin(yw)))
        R = []
        for i, (c, w, h) in enumerate(sec): d = ((sec[min(i+1, 5)][0]-sec[max(i-1, 0)][0])).normalized(); up = X_a.cross(d)*-1; up = up if up.y > 0 else -up; R.append([tuple(c+X_a*w*a+up*h*b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        C.loft(R, 'grey'); [C.tube([r[j] for r in R], .035, 5, 'grey') for j in range(4)]; [C.tube(r, .03, 5, 'grey', closed=True) for r in R]
        for a, b, n in ((A, E, 5), (E, H, 3)):                                                             # the holes that lighten its webs
            for i in range(n): c = a.lerp(b, (i+.6)/(n+.2)); w = .37 if a is A else .3; [C.lathe([(.2 if a is A else .13, 0), (0, 0)], *(c+X_a*q*w), 'y', 16, 'dark', r=RY(yw) @ RZ(-q*pi/2)) if False else None for q in (1, -1)]
        [C.lathe([(.3, -.03), (.3, .03), (.24, .02), (.24, -.02), (.3, -.03)], 0, 0, 0, 'x', 20, 'dark', r=T(*(H+Vector((0, -.05, -.1)))) @ RY(yw) @ T(q*.1, 0, 0)) for q in (1, -1)]
        for q in (-.12, .12): C.rod(tuple(A+X_a*q+Vector((0, .9, 0))), tuple(E+X_a*q+Vector((0, .95, 0))), .016, 5, 'rail'); C.rod(tuple(E+X_a*q+Vector((0, .95, 0))), tuple(H+X_a*q+Vector((0, .25, 0))), .016, 5, 'rail')
        C.rod(tuple(H+Vector((0, -.2, -.15))), tuple(H+Vector((0, -1.7, -.15))), .02, 5, 'rail'); C.box(.24, .4, .2, H.x, H.y-1.85, H.z-.15, .04, 'dark'); C.tube([(H.x, H.y-2.05, H.z-.15), (H.x+.1, H.y-2.2, H.z-.15), (H.x, H.y-2.33, H.z-.15), (H.x-.11, H.y-2.22, H.z-.15)], .03, 6, 'dark')

# ---- her mainmast --------------------------------------------------------------------------------------------------
MM = -22.2


def mainmast(out):
    M_ = Q_('Mainmast', DU, DY); out.append(M_); M_.crease = 28; M_.tube([(0, S3, MM), (0, 41.0, MM)], .42, 26, 'grey'); M_.lathe([(.8, 0), (.8, .12), (.5, .24), (0, .24)], 0, S3, MM, 'y', 28, 'grey'); lg = lambda q, v: (q*lerp(3.7, .34, (v-S3)/21), v, lerp(-24.6, -22.6, (v-S3)/21))
    for q in (1, -1):
        M_.tube([lg(q, S3), lg(q, 35.5)], .26, 20, 'grey'); M_.lathe([(.52, 0), (.52, .1), (.34, .2), (0, .2)], lg(q, S3)[0], S3, -24.6, 'y', 20, 'grey'); [M_.tube([lg(q, v), (0, v, MM)], .055, 8, 'grey') for v in (19.8, 24.6, 29.6)]
    [M_.tube([lg(1, v), lg(-1, v)], .05, 8, 'grey') for v in (19.8, 24.6, 29.6)]; ladder(M_, lambda v: (0, MM), S3+.4, 40.6, .4, -1)
    starfish(M_, MM, 26.0, [(1.0, -25.0), (1.7, -24.0), (1.7, -21.8), (1.0, -20.9)]); starfish(M_, MM, 34.5, [(1.3, -25.0), (2.0, -24.0), (2.0, -21.4), (1.3, -20.3)]); M_.beam((0, 33.4, MM-.3), (0, 34.4, -27.6), .1, .14, 'grey'); M_.rod((0, 34.3, -27.4), (0, 26.2, -24.9), .02, 5, 'rail'); M_.box(1.4, 1.5, 1.3, 0, 35.3, -23.6, .05, 'grey')
    o = [(1.5, -23.8), (1.5, -20.8)]; deck_plate(M_, both(o), 43.6, .08, 'deck'); lines_on(M_, both(o)+[o[0]], 43.6, h=.95, every=.9); r = table([(40, .32), (44, .24), (48, .16)]); pole(M_, (0, 40.4, MM), (0, 48.0, MM), r); ladder(M_, lambda v: (0, MM), 41.0, 47.4, .26, -1); [M_.beam((0, 42.3, MM), (q*1.35, 43.55, MM+e), .06, .1, 'grey') for q in (1, -1) for e in (-1.3, 1.1)]
    for v, h in ((38.4, 4.6), (45.2, 3.4)): yard_on(M_, v, MM-.4, h, .075); [M_.rod((q*h*.55, v, MM-.4), (0, v-1.5, MM), .03, 6, 'grey') for q in (1, -1)]
    for v, f in ((42.6, -5.0), (47.6, -4.2), (45.4, 6.2), (47.2, 4.6)): M_.beam((0, v, MM), (0, v+.4, MM+f), .07, .12, 'grey'); M_.rod((0, v-1.3, MM), (0, v+.2, MM+f*.7), .025, 5, 'grey'); [M_.lathe([(.05, -.4), (.07, 0), (.05, .4), (0, .44)], q*.4, v+.6, MM+f*.96, 'y', 10, 'dark') for q in (1, -1)]; M_.beam((-.45, v+.38, MM+f*.96), (.45, v+.38, MM+f*.96), .05, .05, 'grey')
    # the frame of her long-range radar right at her head: two bays of rods on a turning post
    M_.lathe([(.34, 0), (.34, .3), (.2, .4), (0, .4)], 0, 48.0, MM, 'y', 20, 'grey'); y = 49.3
    for s in (-1, 1):
        for z in (-.35, .35): M_.tube([(s*.25, y-.85, MM+z), (s*2.1, y-.85, MM+z), (s*2.1, y+.85, MM+z), (s*.25, y+.85, MM+z)], .035, 5, 'dark', closed=True)
        for x in (.7, 1.17, 1.64): M_.beam((s*x, y-.85, MM-.35), (s*x, y+.85, MM-.35), .03, .03, 'dark'); [M_.rod((s*x-.2, y+e, MM+.4), (s*x+.2, y+e, MM+.4), .018, 4, 'dark') for e in (-.55, .55)]; [M_.rod((s*x, y+e, MM-.35), (s*x, y+e, MM+.4), .016, 4, 'dark') for e in (-.55, .55)]
        for v in (-.45, 0, .45): M_.beam((s*.25, y+v, MM-.35), (s*2.1, y+v, MM-.35), .025, .025, 'dark')
    M_.rod((0, 48.3, MM), (0, y+1.0, MM), .07, 10, 'grey'); [M_.beam((-.3, y+e, MM), (.3, y+e, MM), .08, .5, 'grey') for e in (-.6, .6)]
